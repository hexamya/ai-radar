"""Collect AI source metadata and retain a deduplicated historical archive."""
import argparse
import concurrent.futures
import datetime as dt
import email.utils
import hashlib
from html.parser import HTMLParser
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

class HTMLMetadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts=[]
        self.images=[]
        self.meta={}
        self.hidden=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in ('script','style'):
            self.hidden+=1
        if tag=='meta':
            name=(a.get('property') or a.get('name') or '').lower()
            if name and a.get('content'):
                self.meta.setdefault(name,a['content'])
        if tag=='img':
            src=a.get('data-src') or a.get('src')
            if src:
                self.images.append(src)
        if tag in ('p','div','br','li','h1','h2','h3','ul','ol'):
            self.parts.append(' ')
    def handle_endtag(self,tag):
        if tag in ('script','style') and self.hidden:
            self.hidden-=1
        if tag in ('p','div','li','h1','h2','h3'):
            self.parts.append(' ')
    def handle_data(self,data):
        if not self.hidden:
            self.parts.append(data)

def shorten(value,limit=600):
    value=' '.join((value or '').split())
    if len(value)<=limit:
        return value
    return value[:limit-1].rsplit(' ',1)[0]+'…'

def parse_html(value):
    parser=HTMLMetadata()
    parser.feed(value or '')
    return parser

def image_url(value,base):
    if not value:
        return None
    try:
        url=up.urljoin(base,value.strip())
        p=up.urlsplit(url)
        if p.scheme not in ('http','https') or not p.hostname or p.username or p.password or any(c.isspace() for c in url):
            return None
        if p.path.lower().endswith(('.svg','.gif','.mp4','.webm','.ico')):
            return None
        return url
    except ValueError:
        return None

def feed_metadata(node,base):
    raw=child(node,'description','summary','encoded','content') or ''
    parsed=parse_html(raw)
    description=shorten(''.join(parsed.parts))
    candidates=[]
    for n in node.iter():
        tag=local(n.tag)
        mime=(n.get('type') or '').lower()
        medium=(n.get('medium') or '').lower()
        url=n.get('url') or n.get('href')
        if tag=='thumbnail' or (tag=='content' and (medium=='image' or mime.startswith('image/'))) or (tag in ('enclosure','link') and mime.startswith('image/')):
            candidates.append(url)
        if tag=='image':
            candidates.append(url or child(n,'url'))
    candidates.extend(parsed.images)
    return description or None,next((u for v in candidates if (u:=image_url(v,base))),None)

# Article metadata requests are limited to the configured publishers.
ARTICLE_HOSTS={'openai.com','www.openai.com','deepmind.google','www.deepmind.google','blog.google','huggingface.co','github.com'}
def allowed_article(url):
    try:
        p=up.urlsplit(url)
        return p.scheme=='https' and p.hostname in ARTICLE_HOSTS and p.port in (None,443) and not p.username and not p.password
    except ValueError:
        return False

class PublisherRedirect(ur.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        if not allowed_article(newurl):
            raise ValueError('Redirect outside allowed publishers')
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def page_metadata(url):
    if not allowed_article(url):
        return None,None
    opener=ur.build_opener(PublisherRedirect())
    req=ur.Request(url,headers={'User-Agent':'ai-radar/0.3','Accept':'text/html'})
    with opener.open(req,timeout=10) as res:
        parser=parse_html(res.read(1_000_000).decode('utf-8',errors='replace'))
        base=res.geturl()
    m=parser.meta
    desc=shorten(''.join(parse_html(m.get('og:description') or m.get('description') or m.get('twitter:description') or '').parts))
    image=next((u for key in ('og:image:secure_url','og:image','twitter:image','twitter:image:src') if (u:=image_url(m.get(key),base))),None)
    return desc or None,image

def enrich_recent(items,now):
    floor=(now-dt.timedelta(hours=48)).isoformat()
    candidates=[x for x in items if x['kind']=='news' and (x['published_at'] or x['first_seen_at'])>=floor and not x.get('page_metadata_checked') and (not x.get('description') or not x.get('image_url')) and allowed_article(x['url'])][:20]
    def enrich(item):
        try:
            description,image=page_metadata(item['url'])
            if not item.get('description') and description:
                item['description']=description
            if not item.get('image_url') and image:
                item['image_url']=image
        except Exception as exc:
            print(f"WARN page metadata {item['source']}: {type(exc).__name__}",file=sys.stderr)
        item['page_metadata_checked']=True
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(enrich,candidates))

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
            item['description'],item['image_url']=feed_metadata(n,item['url'])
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
            item['description']=shorten(r.get('description')) or None
            out.append(item)
    return out

def merge(old,batches,now):
    seen={x['id']:x for x in old}
    for batch in batches:
        for item in batch:
            if item['id'] not in seen:
                seen[item['id']]={**item,'first_seen_at':now}
            else:
                for field in ('description','image_url'):
                    if item.get(field) and not seen[item['id']].get(field):
                        seen[item['id']][field]=item[field]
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
            if x.get('description'):
                lines.append('  - '+md_text(x['description']))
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
    enrich_recent(items,now)
    write(archive,json.dumps(items,ensure_ascii=False,indent=2)+'\n')
    write(root/'LATEST.md',render(items))
    print(f'New unique items: {len(items)-len(old)}; total: {len(items)}')

if __name__=='__main__':
    main()
