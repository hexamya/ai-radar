import datetime as dt
import unittest
from unittest.mock import patch
import radar
import notify

class RadarTests(unittest.TestCase):
    def setUp(self):
        self.source={'name':'Test','kind':'news','url':'https://example.org/feed'}
    def test_rss(self):
        items=radar.parse_feed(b'<rss><channel><item><title>New model</title><link>https://example.org/a?utm_source=x</link><pubDate>Tue, 08 Dec 2026 10:00:00 GMT</pubDate></item></channel></rss>',self.source)
        self.assertEqual(items[0]['url'],'https://example.org/a')
        self.assertEqual(items[0]['published_at'],'2026-12-08T10:00:00+00:00')
    def test_atom(self):
        items=radar.parse_feed(b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Release</title><link rel="alternate" href="/release"/><updated>2026-12-08T12:00:00Z</updated></entry></feed>',self.source)
        self.assertEqual(items[0]['url'],'https://example.org/release')
    def test_dedup(self):
        item=radar.entry('A','https://example.org/a',self.source)
        old=radar.merge([],[[item,item]],'2026-12-08T12:00:00+00:00')
        self.assertEqual(len(old),1)
        self.assertEqual(radar.merge(old,[[item]],'2026-12-09T12:00:00+00:00'),old)
    def test_bad_feed(self):
        with self.assertRaises(ValueError):
            radar.parse_feed(b'<html/>',self.source)
    def test_bad_url(self):
        self.assertIsNone(radar.canonical('javascript:alert(1)'))
    def test_report(self):
        item=radar.entry('A [test]','https://example.org/a',self.source)
        report=radar.render(radar.merge([],[[item]],'2026-12-08T12:00:00+00:00'))
        self.assertIn('Archive size: **1**',report)

class NotifyTests(unittest.TestCase):
    def test_pending_filters(self):
        now=dt.datetime(2026,12,9,12,tzinfo=radar.UTC)
        items=[{'id':i,'kind':k,'published_at':date,'first_seen_at':now.isoformat()} for i,k,date in [('fresh','news','2026-12-09T11:00:00+00:00'),('sent','release','2026-12-09T10:00:00+00:00'),('old','news','2026-12-01T10:00:00+00:00'),('paper','paper','2026-12-09T10:00:00+00:00')]]
        self.assertEqual([x['id'] for x in notify.pending(items,{'sent'},now)],['fresh'])
    def test_escaping(self):
        self.assertIn('&lt;bad&gt;',notify.message({'kind':'news','title':'<bad>','source':'A&B','url':'https://example.org/?a=1&b=2'}))
    def test_missing_secrets(self):
        with patch.dict('os.environ',{'TELEGRAM_BOT_TOKEN':'','TELEGRAM_CHAT_ID':''}):
            notify.main()

class MetadataTests(unittest.TestCase):
    def test_description_and_media(self):
        src={'name':'Test','kind':'news','url':'https://example.org/feed'}
        raw=b'<rss xmlns:media="http://search.yahoo.com/mrss/"><channel><item><title>A</title><link>https://example.org/a</link><description><![CDATA[<p>A new <b>model</b>.</p>]]></description><media:thumbnail url="https://example.org/a.jpg?x=1"/></item></channel></rss>'
        item=radar.parse_feed(raw,src)[0]
        self.assertEqual(item['description'],'A new model.')
        self.assertEqual(item['image_url'],'https://example.org/a.jpg?x=1')
    def test_html_image(self):
        src={'name':'Test','kind':'news','url':'https://example.org/feed'}
        raw=b'<rss><channel><item><title>A</title><link>https://example.org/a</link><description><![CDATA[<img src="/a.png"><p>Details</p>]]></description></item></channel></rss>'
        self.assertEqual(radar.parse_feed(raw,src)[0]['image_url'],'https://example.org/a.png')
    def test_backfill(self):
        old={'id':'a','published_at':None,'first_seen_at':'2026-12-01'}
        item={'id':'a','description':'Details','image_url':'https://example.org/a.jpg'}
        merged=radar.merge([old],[[item]],'2026-12-09')[0]
        self.assertEqual(merged['description'],'Details')
        self.assertEqual(merged['first_seen_at'],'2026-12-01')
    def test_article_allowlist(self):
        self.assertTrue(radar.allowed_article('https://openai.com/news/a'))
        self.assertFalse(radar.allowed_article('https://openai.com.evil.example/a'))
        self.assertFalse(radar.allowed_article('https://127.0.0.1/a'))
    def test_photo_and_fallback(self):
        item={'kind':'news','title':'Example','description':'Details','source':'Test','url':'https://example.org/a','image_url':'https://example.org/a.jpg'}
        with patch.object(notify,'request_telegram') as req:
            notify.send('token','chat',item)
            self.assertEqual(req.call_args.args[1],'sendPhoto')
            self.assertIn('Details',req.call_args.args[2]['caption'])
        with patch.object(notify,'request_telegram',side_effect=[notify.TelegramHTTPError(400),None]) as req:
            notify.send('token','chat',item)
            self.assertEqual(req.call_args.args[1],'sendMessage')
    def test_english_message(self):
        item={'kind':'release','title':'Example','description':'A release','source':'Test','url':'https://example.org/a'}
        msg=notify.message(item)
        self.assertIn('Software Release',msg)
        self.assertIn('Read original article',msg)
        self.assertIn('A release',msg)
