from lxml import html,etree
from pathlib import Path
import csv,json,re
from urllib.parse import urlparse,urljoin
D=Path('dist')
pages={'/'+f.relative_to(D).as_posix()[:-10]:html.fromstring(f.read_bytes().decode()) for f in D.rglob('index.html')}
root=pages['/'].xpath('//link[@rel="canonical"]/@href')[0].rstrip('/')
titles=set();metas=set();seen=set();types={}
def size(f): # Width and height of a JPEG
 b=f.read_bytes();i=2
 while b[i+1] not in (0xC0,0xC2):i+=2+int.from_bytes(b[i+2:i+4],'big')
 return int.from_bytes(b[i+7:i+9],'big'),int.from_bytes(b[i+5:i+7],'big')
def check(u):
 if u in seen:return
 seen.add(u)
 t=pages[u]
 title=t.findtext('.//title');meta=t.xpath('//meta[@name="description"]/@content')[0]
 assert len(t.xpath('//h1'))==1 and title and title not in titles and meta and meta not in metas,(u,title,meta)
 assert len(title)<=60,(u,len(title),title)
 assert size(D/t.xpath('//meta[@property="og:image"]/@content')[0].removeprefix(root+'/'))==(1200,630),u
 assert t.xpath('//meta[@name="robots"]/@content')==['index, follow'],u
 titles.add(title);metas.add(meta)
 assert t.xpath('//script[@src="https://cloud.umami.is/script.js"][@defer][@data-website-id][@data-exclude-hash="true"][@data-salt-rotation="daily"]/@data-domains')==['zagara.es'],u
 assert t.xpath('//link[@rel="canonical"]/@href|//meta[@property="og:url"]/@content')==[root+u]*2
 for obj in json.loads(t.xpath('//script[@type="application/ld+json"]/text()')[0])['@graph']:
  types[obj['@type']]=types.get(obj['@type'],0)+1
  if obj['@type']=='Product':assert 'offers' not in obj and obj['image']
 for im in t.xpath('//img'):
  assert im.get('width') and im.get('height') and im.get('alt') is not None
 for link in t.xpath('//a/@href'):
  if link.startswith('https://'):continue
  url=urlparse(urljoin(u,link));assert url.path in pages,(u,link)
  if url.fragment:assert pages[url.path].xpath('//*[@id=$id]',id=url.fragment)
  check(url.path)
 assets=t.xpath('//@src[not(starts-with(.,"https://cloud.umami.is/"))]|//link[@rel="stylesheet"]/@href|//link[@rel="preload"]/@href|//meta[@property="og:image"]/@content')
 for ss in t.xpath('//@srcset'):assets.extend(s.split()[0] for s in ss.split(','))
 for f in assets:assert (D/urlparse(urljoin(u,f.removeprefix(root))).path[1:]).is_file(),(u,f)
check('/')
assert seen==set(pages)=={e.text.removeprefix(root) for e in etree.parse('dist/sitemap.xml').xpath('//*[local-name()="loc"]')}
# Google sees every page but the one for wrong addresses
assert html.parse('dist/404.html').xpath('//meta[@name="robots"]/@content')==['noindex']
assert Path('dist/robots.txt').read_text()==f'User-agent: *\nAllow: /\nSitemap: {root}/sitemap.xml\n'
print('Reached',len(seen),'unique pages',types)
# GitHub Pages serves the site under a folder, so a selector such as [href="/..."] never matches there.
assert not re.search(r'\[\w+="/',Path('dist/style.css').read_text())
print('meta range',min(map(len,metas)),max(map(len,metas)))
# Meta reads this file on its own: a mistake here reaches WhatsApp without anyone seeing it
with (D/'catalogo-meta.csv').open(newline='') as f:rows=list(csv.DictReader(f))
assert rows and len({r['id'] for r in rows})==len(rows) and {r['link'] for r in rows}=={'https://wa.me/message/LGC57TFN4HZMI1'}
for r in rows:
 assert r['title'] and r['description'] and r['availability'] in ('in stock','out of stock') and re.fullmatch(r'[1-9]\d*\.\d\d EUR',r['price']),r['id']
 for u in [r['image_link'],*filter(None,r['additional_image_link'].split(','))]:assert u.startswith(root+'/img/') and min(size(D/u.removeprefix(root+'/')))>=500,(r['id'],u)
print('Catalogue for Meta',len(rows),'products')
