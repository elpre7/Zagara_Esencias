from lxml import html,etree
from pathlib import Path
import json,re
from urllib.parse import urlparse,urljoin
D=Path('dist')
pages={'/'+str(f.relative_to(D))[:-10]:html.fromstring(f.read_bytes().decode()) for f in D.rglob('index.html')}
root=pages['/'].xpath('//link[@rel="canonical"]/@href')[0].rstrip('/')
titles=set();metas=set();seen=set();types={}
def check(u):
 if u in seen:return
 seen.add(u)
 t=pages[u]
 title=t.findtext('.//title');meta=t.xpath('//meta[@name="description"]/@content')[0]
 assert len(t.xpath('//h1'))==1 and title and title not in titles and meta and meta not in metas,(u,title,meta)
 assert 'noindex' in t.xpath('//meta[@name="robots"]/@content')[0]
 titles.add(title);metas.add(meta)
 assert t.xpath('//link[@rel="canonical"]/@href|//meta[@property="og:url"]/@content')==[root+u]*2
 for obj in json.loads(t.xpath('//script[@type="application/ld+json"]/text()')[0])['@graph']:
  types[obj['@type']]=types.get(obj['@type'],0)+1
  if obj['@type']=='Product':assert 'offers' not in obj and obj['image']
 for im in t.xpath('//img'):
  assert im.get('width') and im.get('height') and im.get('alt') is not None
 for link in t.xpath('//a/@href'):
  if link.startswith(('https://','tel:')):continue
  url=urlparse(urljoin(u,link));assert url.path in pages,(u,link)
  if url.fragment:assert pages[url.path].xpath('//*[@id=$id]',id=url.fragment)
  check(url.path)
 assets=t.xpath('//@src|//@poster|//link[@rel="stylesheet"]/@href|//link[@rel="preload"]/@href|//@data-src|//meta[@property="og:image"]/@content')
 for ss in t.xpath('//@srcset'):assets.extend(s.split()[0] for s in ss.split(','))
 for f in assets:assert (D/urlparse(urljoin(u,f.removeprefix(root))).path[1:]).is_file(),(u,f)
check('/')
assert seen==set(pages)=={e.text.removeprefix(root) for e in etree.parse('dist/sitemap.xml').xpath('//*[local-name()="loc"]')}
print('Reached',len(seen),'unique pages',types)
# GitHub Pages serves the site under a folder, so a selector such as [href="/..."] never matches there.
assert not re.search(r'\[\w+="/',Path('dist/style.css').read_text())
print('meta range',min(map(len,metas)),max(map(len,metas)))
