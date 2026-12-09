"""Collect AI source metadata and retain a deduplicated historical archive."""
import argparse
import concurrent.futures
import datetime as dt
import email.utils
import hashlib
import json
import os
from pathlib import Path
import sys
import urllib.parse as up
import urllib.request as ur
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
UTC = dt.timezone.utc

def timestamp(value):
    if not value:
        return None
    try:
        d = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        try:
            d = email.utils.parsedate_to_datetime(value)
        except (ValueError, TypeError, OverflowError):
            return None
    return (d if d.tzinfo else d.replace(tzinfo=UTC)).astimezone(UTC).isoformat(timespec='seconds')

def canonical(value):
    try:
        p = up.urlsplit(value.strip())
        if p.scheme not in ('http','https') or not p.hostname or p.username or p.password:
            return None
        q = [(k,v) for k,v in up.parse_qsl(p.query, keep_blank_values=True) if not k.lower().startswith('utm_') and k.lower() not in ('fbclid','gclid')]
        return up.urlunsplit((p.scheme,p.netloc.lower(),p.path.rstrip('/') or '/',up.urlencode(q),''))
    except ValueError:
        return None

def fetch(url, github=False):
    headers = {'User-Agent':'ai-radar/0.2', 'Accept':'application/vnd.github+json' if github else 'application/rss+xml, application/atom+xml, application/xml, text/xml, */*'}
    if github and os.getenv('GITHUB_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    with ur.urlopen(ur.Request(url, headers=headers), timeout=20) as response:
        body = response.read(8_000_001)
    if len(body)>8_000_000:
        raise ValueError('Response too large')
    return body

def local(tag):
    return tag.rsplit('}',1)[-1]

def child(node,*names):
    for name in names:
        for c in node:
            if local(c.tag)==name and c.text:
                return c.text.strip()
    return None

def entry(title,url,source,published=None):
    url=canonical(url or '')
    title=' '.join((title or '').split())
    if not url or not title:
        return None
    return {'id':hashlib.sha256(url.encode()).hexdigest()[:24], 'title':title, 'url':url, 'source':source['name'], 'kind':source['kind'], 'published_at':timestamp(published)}

def parse_feed(body,source):
    if b'<!DOCTYPE' in body.upper() or b'<!ENTITY' in body.upper():
        raise ValueError('DTD/entity declarations not accepted')
    root=ET.fromstring(body)
    if local(root.tag) not in ('rss','feed','RDF'):
        raise ValueError('Not RSS or Atom')
    out=[]
    for n in root.iter():
        if local(n.tag) not in ('item','entry'):
            continue
        link=next((c.get('href') for c in n if local(c.tag)=='link' and c.get('href') and c.get('rel','alternate')=='alternate'),None) or child(n,'link')
        item=entry(child(n,'title'),up.urljoin(source['url'],link) if link else '',source,child(n,'published','pubDate','date','updated'))
        if item:
            out.append(item)
    return out[:source.get('limit',100)]

def collect(source,now):
    if 'query' not in source:
        return parse_feed(fetch(source['url']),source)
    since=(now.date()-dt.timedelta(days=7)).isoformat()
    query=up.urlencode({'q':source['query']+' created:>='+since,'sort':'stars','order':'desc','per_page':30})
    data=json.loads(fetch('https://api.github.com/search/repositories?'+query,True))
    out=[]
    for r in data['items']:
        item=entry(r['full_name'],r['html_url'],source,r['created_at'])
        if item:
            item['stars_at_discovery']=r['stargazers_count']
            out.append(item)
    return out

def merge(old,batches,now):
    seen={x['id']:x for x in old}
    for batch in batches:
        for item in batch:
            if item['id'] not in seen:
                seen[item['id']]={**item,'first_seen_at':now}
    return sorted(seen.values(),key=lambda x:(x['published_at'] or x['first_seen_at'],x['id']),reverse=True)

def md_text(value):
    return ''.join(('\\'+c) if c in '\\*_[]<>|' or ord(c)==96 else c for c in str(value)).replace('\n',' ')

def render(items):
    lines=['# AI Radar — latest discoveries','','Source-linked metadata; dates are publication dates when available.','','Archive size: **'+str(len(items))+'**','']
    for kind,heading in [('news','Lab announcements'),('release','Software releases'),('project','Emerging GitHub projects'),('paper','Research papers (sample)')]:
        lines.extend(['## '+heading,''])
        group=[x for x in items if x['kind']==kind][:20]
        for x in group:
            date=(x['published_at'] or x['first_seen_at'])[:10]
            link=x['url'].replace(' ','%20').replace('<','%3C').replace('>','%3E').replace('\n','')
            lines.append(f"- {date} · **{md_text(x['source'])}** · [{md_text(x['title'])}](<{link}>)")
        if not group:
            lines.append('_No items collected yet._')
        lines.append('')
    return '\n'.join(lines)+'\n'

def write(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(value,encoding='utf-8')
    tmp.replace(path)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    root=parser.parse_args().root
    sources=json.loads((root/'sources.json').read_text(encoding='utf-8'))
    archive=root/'data/archive.json'
    old=json.loads(archive.read_text(encoding='utf-8')) if archive.exists() else []
    now=dt.datetime.now(UTC)
    results=[]
    feeds=[s for s in sources if 'query' not in s]
    queries=[s for s in sources if 'query' in s]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures=[(s,pool.submit(collect,s,now)) for s in feeds]
        for s,f in futures:
            try:
                items=f.result(); results.append(items); print(f"OK {s['name']}: {len(items)}")
            except Exception as e:
                print(f"WARN {s['name']}: {type(e).__name__}",file=sys.stderr)
    for s in queries:
        try:
            items=collect(s,now); results.append(items); print(f"OK {s['name']}: {len(items)}")
        except Exception as e:
            print(f"WARN {s['name']}: {type(e).__name__}",file=sys.stderr)
    if not results:
        raise SystemExit('All sources failed; archive not modified.')
    items=merge(old,results,now.isoformat(timespec='seconds'))
    write(archive,json.dumps(items,ensure_ascii=False,indent=2)+'\n')
    write(root/'LATEST.md',render(items))
    print(f'New unique items: {len(items)-len(old)}; total: {len(items)}')

if __name__=='__main__':
    main()
