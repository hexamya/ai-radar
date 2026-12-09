"""Send fresh announcements to Telegram, persisting successful deliveries."""
import datetime as dt
import html
import json
import os
import re
import time
import urllib.error
import urllib.request
from radar import ROOT, UTC, write, shorten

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

def message(item,photo=False):
    heading='AI News' if item['kind']=='news' else 'Software Release'
    title=shorten(item['title'],240)
    source=shorten(item['source'],80)
    description=shorten(item.get('description'),420 if photo else 600)
    parts=['📡 <b>AI Radar | '+heading+'</b>','<b>'+html.escape(title)+'</b>']
    if description:
        parts.append(html.escape(description))
    else:
        parts.append('No description available from the source.')
    date=(item.get('published_at') or '')[:10]
    footer='Source: '+html.escape(source)
    if date:
        footer+=' · '+html.escape(date)
    footer+='\n<a href="'+html.escape(item['url'],quote=True)+'">Read original article ↗</a>'
    parts.append(footer)
    return '\n\n'.join(parts)

class TelegramHTTPError(RuntimeError):
    def __init__(self,code):
        super().__init__(f'Telegram HTTP {code}')
        self.code=code

def request_telegram(token,method,payload):
    body=json.dumps(payload).encode()
    request=urllib.request.Request('https://api.telegram.org/bot'+token+'/'+method,data=body,headers={'Content-Type':'application/json'},method='POST')
    try:
        with urllib.request.urlopen(request,timeout=25) as response:
            result=json.load(response)
    except urllib.error.HTTPError as error:
        raise TelegramHTTPError(error.code) from None
    except Exception:
        raise RuntimeError('Telegram connection or response failure') from None
    if not result.get('ok'):
        raise RuntimeError('Telegram did not accept message')

def send(token,chat_id,item):
    image=item.get('image_url')
    common={'chat_id':chat_id,'parse_mode':'HTML'}
    if image:
        try:
            request_telegram(token,'sendPhoto',{**common,'photo':image,'caption':message(item,photo=True)})
            return
        except TelegramHTTPError as error:
            if error.code not in (400,413):
                raise
            print('Telegram rejected photo; using text fallback.')
    request_telegram(token,'sendMessage',{**common,'text':message(item),'link_preview_options':{'is_disabled':False}})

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
