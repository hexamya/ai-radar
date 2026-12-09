"""Send fresh announcements to Telegram, persisting successful deliveries."""
import datetime as dt
import html
import json
import os
import re
import time
import urllib.error
import urllib.request
from radar import ROOT, UTC, write

def pending(items,sent,now,max_age=48,limit=15):
    floor=now-dt.timedelta(hours=max_age)
    eligible=[]
    for item in items:
        if item['kind'] not in ('news','release') or item['id'] in sent:
            continue
        try:
            date=dt.datetime.fromisoformat(item['published_at'] or item['first_seen_at'])
        except (ValueError,TypeError):
            continue
        if floor <= date <= now+dt.timedelta(hours=2):
            eligible.append((date,item))
    return [item for _,item in sorted(eligible,key=lambda v:v[0],reverse=True)[:limit]]

def message(item):
    heading='خبر هوش مصنوعی' if item['kind']=='news' else 'انتشار نسخه جدید'
    return (
        '📡 <b>AI Radar | '+heading+'</b>\n\n'
        + '<b>'+html.escape(item['title'][:700])+'</b>\n\n'
        + 'منبع: '+html.escape(item['source'])
        + '\n<a href="'+html.escape(item['url'],quote=True)+'">مشاهده منبع اصلی</a>'
    )

def send(token,chat_id,item):
    body=json.dumps({'chat_id':chat_id,'text':message(item),'parse_mode':'HTML','link_preview_options':{'is_disabled':True}}).encode()
    request=urllib.request.Request('https://api.telegram.org/bot'+token+'/sendMessage',data=body,headers={'Content-Type':'application/json'},method='POST')
    try:
        with urllib.request.urlopen(request,timeout=25) as response:
            result=json.load(response)
    except urllib.error.HTTPError as error:
        raise RuntimeError(f'Telegram HTTP {error.code}') from None
    except Exception:
        raise RuntimeError('Telegram connection or response failure') from None
    if not result.get('ok'):
        raise RuntimeError('Telegram did not accept message')

def main():
    token=os.getenv('TELEGRAM_BOT_TOKEN','').strip()
    chat_id=os.getenv('TELEGRAM_CHAT_ID','').strip()
    if not token or not chat_id:
        print('Telegram secrets not configured; notifications skipped.')
        return
    if not re.fullmatch(r'\d+:[A-Za-z0-9_-]+',token):
        raise SystemExit('Invalid Telegram token format')
    state=ROOT/'data/telegram_sent.json'
    sent=set(json.loads(state.read_text(encoding='utf-8'))) if state.exists() else set()
    items=json.loads((ROOT/'data/archive.json').read_text(encoding='utf-8'))
    queue=pending(items,sent,dt.datetime.now(UTC))
    for item in queue:
        try:
            send(token,chat_id,item)
        except RuntimeError as error:
            raise SystemExit(str(error)) from None
        sent.add(item['id'])
        write(state,json.dumps(sorted(sent),indent=2)+'\n')
        time.sleep(3.2)
    print(f'Telegram: {len(queue)} new messages delivered.')

if __name__=='__main__':
    main()
