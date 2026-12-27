from sections import *
from pathlib import Path
import json,html
from urllib.parse import quote
D=Path('dist')
S=Path('src')
base='https://zagara-mediterranea-esencias.sjladovic.chatgpt.site'
images=json.loads((S/'images.json').read_text())
layout=(S/'index.html').read_text()
esc=html.escape
def dumps(x):return json.dumps(x,ensure_ascii=False).replace('<','\\u003c')
def src(k):return '/img/'+images[k][0]
def jpg(k):return base+src(k)+'.jpg'
def img(k,size='(max-width:800px) 45vw, 22vw',eager=False,id=''):
 n,alt,w,h,ww=images[k]
 sets=', '.join(f'{src(k)}-{v}.webp {min(w,v)}w' for v in ww)
 opts='fetchpriority="high"' if eager else 'loading="lazy"'
 spot=f' style="object-position:{focus[k]}"' if k in focus and not id else ''
 return f'<img {id}{spot} src="{src(k)}-{ww[min(1,len(ww)-1)]}.webp" srcset="{sets}" sizes="{size}" width="{w}" height="{h}" alt="{esc(alt)}" {opts}>'
def path(i):return ('/wax-melts/' if i in (9,10) else '/quemadores/' if i>=11 else '/velas/')+items[i][1]+'/'
def cat(i):return '/'+cats[i][0]+'/'
def euro(p):return ('%.2f €'%(p/100)).replace('.',',')
def cost(i):return ('Desde ' if items[i][4]==min(option_prices.get(i,[0])) else '')+euro(items[i][4]) if items[i][4] else 'Próximamente'
def left(i):return stock.get(items[i][1])
def stocknote(i):
 n=left(i)
 return '' if n is None else 'Agotado temporalmente' if n==0 else 'Solo queda 1' if n==1 else f'Solo quedan {n}'
def stockline(i):return f'<p class="stock">{stocknote(i)}</p>' if stocknote(i) else ''
def a(url,title):return f'<a href="{url}">{title}</a>'
def pc(i):return items[i][3].split()[0]
def packphotos(ids):return '<div class="packphotos">'+''.join(img(pc(i),'(max-width:800px) 45vw, 20vw') for i in ids)+'</div>'
giftsection='<section class="collection"><h2>Un regalo para cada ocasión</h2><p>Elige las piezas y añade tu dedicatoria en la cesta. Los importes corresponden a las velas. Presentación y envío por confirmar.</p><div class="offers">'+''.join(pack(*g,packphotos(g[2])) for g in gifts)+'</div></section>'
def second(i):
 keys=items[i][3].split()
 return f'<img class="second" src="{src(keys[1])}-440.webp" width="{images[keys[1]][2]}" height="{images[keys[1]][3]}" alt="" loading="lazy">' if len(keys)>1 else ''
def cards(ids,suffix=""):
 return '<div class="grid">'+''.join(f'<a href="{path(i)}{suffix}" class="tile{" out" if left(i)==0 else ""}"><div class="frame">{img(pc(i))}{second(i)}<span aria-hidden="true">→</span></div><h3>{items[i][0]}</h3><div class="spec">{items[i][5]}</div>{cost(i)}{stockline(i)}</a>' for i in ids)+'</div>'
def rec(ids,title='También te puede gustar',suffix=''):return f'<section class="collection"><h2>{title}</h2>{cards(ids,suffix)}</section>'
def taglinks(ids):return '<div class="tags">'+''.join(a(cat(i),cats[i][1]) for i in ids)+'</div>'
ig='https://www.instagram.com/zagara_esencias/'
def wa(text):return 'https://wa.me/34614432264?text='+quote(text)
brand={'@type':'Organization','@id':base+'/#marca','name':'Zagara Esencias del Mediterráneo','alternateName':'Zagara','url':base+'/','logo':base+'/logo.png','telephone':'+34614432264','sameAs':[ig]}
pages=[]
def page(u,t,d,body,k='rose',trail=[],schema=None):
 assert u not in pages
 if u!='/404.html':pages.append(u)
 title=t+' | Zagara'
 d={'/regalos/':'Encuentra velas para regalar, desde nudos sin perfume hasta tarros aromáticos. Elige un formato y prepara una dedicatoria personal.','/bodas-y-eventos/':'Descubre velas para bodas y eventos. Compara detalles para invitados, colores y diseños y consulta plazos y cantidades con Zagara.'}.get(u,d)
 stuff=[brand,{'@type':'WebSite','url':base+'/','name':'Zagara Esencias','inLanguage':'es-ES','publisher':{'@id':brand['@id']}}]
 if schema:stuff.append(schema)
 if trail:
  parts=[('/','Inicio')]+trail
  stuff.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':j+1,'name':v,'item':base+x} for j,(x,v) in enumerate(parts)]})
  body='<nav class="crumb" aria-label="Ruta de navegación">'+' / '.join(a(x,v) for x,v in parts[:-1])+' / <span aria-current="page">'+parts[-1][1]+'</span></nav>'+body
 kind='article' if schema and schema['@type']=='BlogPosting' else 'website'
 content=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>{esc(title)}</title><meta name="description" content="{esc(d)}"><link rel="canonical" href="{base+u}"><meta property="og:url" content="{base+u}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(d)}"><meta property="og:type" content="{kind}"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Zagara"><meta property="og:image" content="{jpg(k)}"><meta property="og:image:alt" content="{esc(images[k][1])}"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/serif.woff2" as="font" type="font/woff2" crossorigin><link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css"><script type="application/ld+json">{dumps({'@context':'https://schema.org','@graph':stuff})}</script><script defer src="/shop.js"></script></head>{layout.format(body=body,ig=ig)}'''
 f=D/'404.html' if u=='/404.html' else D/u.strip('/')/'index.html';f.parent.mkdir(exist_ok=True,parents=True);f.write_text(content)
def intro(t,d):return f'<div class="intro"><h1>{t}</h1><p>{d}</p></div>'
def storycards(indices):
 return '<div class="stories">'+''.join(f'<a href="/diario/{posts[j][1]}/">{img(posts[j][2],"(max-width:800px) 90vw, 29vw")}<h3>{posts[j][0]}</h3></a>' for j in indices)+'</div>'
def waxpick(n):
 groups=[('Las fragancias de nuestras velas',[s[1] for s in scents])]+wax_scents
 start=wax_scents[n][1][0]
 return f'<label>Fragancia{" "+str(n+1)}<select class="waxpick">'+''.join(f'<optgroup label="{g}">'+''.join(f'<option{" selected" if x==start else ""}>{esc(x,False)}</option>' for x in names)+'</optgroup>' for g,names in groups)+'</select></label>'
waxpicks=''.join(map(waxpick,range(4)))
def ar(i):return '/fragancias/'+scents[i][0]+'/'
origin=(S/'origin.html').read_text()
hero=f'''<section class="hero"><div id="cover">{img('rose','(max-width:800px) 100vw, 68vw',True)}</div><div class="copy"><h1>Velas artesanales inspiradas en el Mediterráneo</h1><div class="headline">Un jardín <br><i>de cera</i></div><a id="discover" class="cta" href="{path(0)}">Descubrir las rosas</a></div><div id="dots"></div><button id="pause"></button></section>'''
listing=f'''<section class="collection" id="velas"><div class="row"><h2>La colección</h2><button class="under" onclick="searchShop()">Buscar en la colección</button></div><div class="tags">{''.join(a(cat(i),l) for i,l in enumerate(['Escultóricas','En recipiente','Wax melts','Sin aroma','Regalos','Navidad','Bodas','Quemadores']))}</div><div class="grid paths">{''.join(f'<a href="{cat(j)}">{img(pc(i))}<h3>{l}</h3></a>' for j,i,l in [(0,1,'Decorativas'),(1,4,'Aromáticas'),(2,9,'Wax melts'),(7,11,'Quemadores')])}</div>{promos}<h2>Selección del taller</h2>{cards([0,5,2,3])}<div class="tags">{a(cat(4),'Preparar un regalo')}{a(cat(6),'Detalles para eventos')}{a('/ayuda/','Cómo pedir')}</div><p class="hint">Sin pago en la web · Confirmamos tu pedido por WhatsApp</p></section>'''
aromas=f'''<section class="split" id="aromas">{img('field','(max-width:800px) 100vw, 50vw')}<div><small>Guía de fragancias</small><h2>¿A qué huele<br><i>tu casa ideal?</i></h2><div id="notes"></div><p id="description" aria-live="polite">{"".join(f'<span{"" if j else " class=on"}><a class="under" href="/fragancias/{s[0]}/">{s[1]}</a><br>{s[3]}</span>' for j,s in enumerate(scents))}</p><a class="under" href="/fragancias/">Comparar las fragancias</a></div></section>'''
offer='<i>Tre Essenze · −15 % en tres ámbar</i> <b>—</b> <i>🚚 Envío gratis en pedidos de más de 50 €</i>'
ribbon=f'<aside class="ribbon" aria-label="Promociones"><span>{offer}</span>'+f'<span aria-hidden="true">{offer}</span>'*9+'</aside>'
page('/','Velas artesanales, aromáticas y decorativas','Velas artesanales, figuras sin perfume y wax melts de Zagara. Descubre nuestros aromas, ideas para regalar y la historia que empieza en Sicilia.',ribbon+hero+listing+aromas+origin+'<section class="collection workshop"><small>Desde mi taller</small><h2>De la cera a tu mesa</h2><p>Centro la mecha y vierto la cera. Cuando se enfría, reviso la superficie y los detalles de cada pieza. En las figuras, el dibujo aparece al retirar el molde.</p>'+a('/ayuda/','Materiales y cuidados')+'</section>'+'<section class="collection"><div class="row"><h2>Diario Mediterráneo</h2><a class="under" href="/diario/">Ver el diario</a></div>'+storycards([3,0,4])+'</section>')
for j,(slug,title,d,ids) in enumerate(cats):
 u=cat(j)
 post=[9,2,0,3,6,10,7,0][j]
 body=intro(title,d)+(giftsection if j==4 else promos if j in [1,2] else "")+'<section class="collection block">'+cards(sorted(ids,key=lambda i:left(i)==0))+f'<p class="hint">Sin pago en la web · Confirmamos tu pedido por WhatsApp</p><h2>Para seguir explorando</h2>'+a('/diario/'+posts[post][1]+'/',posts[post][0])+taglinks([i for i in range(8) if i!=j])+'</section>'
 if j==7:body+=rec([9,10],'Elige la cera')
 page(u,title,d,body,pc(ids[0]),[(u,title)],{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':n+1,'url':base+path(i),'name':items[i][0]} for n,i in enumerate(ids)]})
for i,(name,slug,title,files,p,spec,d,q,answer) in enumerate(items):
 g=next(j for j in [0,1,2,7] if i in cats[j][3]);u=path(i);keys=files.split()
 gallery=img(keys[0],'(max-width:800px) 90vw,44vw',True,'id="photo"')
 if len(keys)>1:
  gallery+='<div class="thumbs">'+''.join(f'''<button onclick="viewPhoto({j})" aria-label="{images[k][1]}" aria-pressed="{str(j==0).lower()}" data-src="{src(k)}-{images[k][4][-1]}.webp"><img alt="" width="62" height="65" src="{src(k)}-440.webp"></button>''' for j,k in enumerate(keys))+'</div>'
 opts=variants.get(i,[])
 typ='Tamaño' if i==8 else 'Color' if i==2 else 'Fragancia'
 select=(f'<label>{typ}<select id="variant">'+''.join(f'<option value="{j}">{v}'+(' · '+euro(option_prices[i][j]) if i in option_prices else '')+'</option>' for j,v in enumerate(opts))+'</select></label>') if opts else ''
 if i==9:select+=waxpicks
 action='<div class="qty"><button aria-label="Restar unidad" id="less">−</button><span id="amount">1</span><button aria-label="Sumar unidad" id="more">+</button></div><button id="add" class="cta">Añadir a la cesta</button>' if p and left(i)!=0 else ''
 related=''.join(a(ar(j),swatch(s)+s[1]) for j,s in enumerate(scents) if i in jars)
 guide=[3,9,3,2,2,2,9,11,10,0][i] if i<10 else 0
 info='<p class="spec">Cera blanca sin teñir · '+a('/fragancias/','Comparar aromas')+'</p>' if g==1 else ''
 if i==5:info+='<p>'+a('/tre-essenze/','Combina tres ámbar y ahorra 3,10 €')+'</p>'
 if i==10:info+='<p>Fotografía ilustrativa. Los seis aromas saldrán de nuestras fragancias para wax melts, que tienes más abajo.</p>'
 if i in [9,10]:info+=a(cat(7),'Elegir un quemador')
 if g==7:info+=a(cat(2),'Elegir wax melts')
 picks={0:[2,7,1,6],2:[0,6,3,1],9:[18,11,14,10,12,15],10:[11,18,9,5,14,12]}.get(i,[9,10,11,18,22,14,12] if g==7 else [5,3,4,10,2] if g==1 else [0,2,1,6,7])
 body=f'''<article class="product" data-id="{i}"><div>{gallery}</div><div><small>{spec}</small><h1>{name}</h1><p class="subtitle">{title}</p><p>{d}</p><strong id="price">{cost(i)}</strong>{stockline(i)}{info}{select}{action}<p class="hint">Sin pago en la web. Confirmamos por WhatsApp la disponibilidad, el plazo y el envío.</p><a href="{wa("Hola, quiero consultar "+name)}" class="under">Consultar por WhatsApp</a><div class="tags">{a('/ayuda/','Envíos, cuidados y devoluciones')}</div><details open><summary>{q}</summary><p>{answer}</p></details><div class="tags">{related}{a('/diario/'+posts[guide][1]+'/',posts[guide][0])}</div></div></article>'''+(waxlist if i in [9,10] else '')+rec([n for n in picks if n!=i and left(n)!=0][:4])
 data={'@type':'Product','name':name+' · '+title,'url':base+u,'description':d,'category':cats[g][1],'image':[jpg(k) for k in keys],'brand':{'@type':'Brand','name':'Zagara'}}
 if typ=='Color':data['color']=opts
 page(u,title+' · '+name if g!=7 and len(title)+len(name)<57 else title,d.split(' Las ceras se eligen')[0],body,keys[0],[(cat(g),cats[g][1]),(u,name)],data)
def aromaList(ids):return '<div class="scentlist">'+''.join(f'<a href="{ar(i)}">{swatch(scents[i])}<small>{scents[i][2]}</small><h3>{scents[i][1]}</h3><p>{scents[i][3]}</p></a>' for i in ids)+'</div>'
page('/fragancias/','Guía de fragancias para velas y wax melts','Compara seis fragancias de Zagara. Descubre qué distingue a la lavanda especiada de la lavanda con vainilla y qué formatos se han elaborado con cada aroma.',intro('Guía de fragancias','Elige la nota que más te apetece hoy. En cada aroma encontrarás los formatos que hemos preparado con él, sujetos a disponibilidad.')+aromaList(range(6))+waxlist+taglinks([1,2,3]),'field',[('/fragancias/','Fragancias')])
for j,(slug,name,fam,d,_) in enumerate(scents):
 u=ar(j)
 body=intro(swatch(scents[j])+name,d)+rec(jars,'Formatos elaborados con este aroma','?aroma='+slug)+promos+f'<section class="collection"><h2>Compara con otros aromas</h2>{aromaList([(j+2)%6,(j+4)%6])}</section>'
 page(u,name+' · Aroma '+fam.lower(),d,body,pc(jars[0]),[('/fragancias/','Fragancias'),(u,name)])
page('/diario/','Diario Mediterráneo · Ideas y cuidados para velas','Ideas para decorar la mesa, elegir fragancias y regalar velas. Descubre las historias del taller de Zagara y la inspiración que llega de Sicilia.',intro('Diario Mediterráneo','Desde la mesa de casa hasta el taller. Ideas para escoger una vela y disfrutar de sus pequeños detalles.')+'<section class="collection block">'+storycards(range(len(posts)))+'</section>','IMG_2575',[('/diario/','Diario')])
for j,(title,slug,k,ids,d,h,b,h2,b2) in enumerate(posts):
 u='/diario/'+slug+'/'
 refs={4:('https://www.treccani.it/vocabolario/zagara/','Treccani · Zàgara'),5:('https://candles.org/candle-safety-tips/','National Candle Association · Seguridad'),1:('https://candles.org/elements-of-a-candle/wax/','National Candle Association · Ceras')}
 extra='<p class="under">'+a(*refs[j])+'</p>' if j in refs else ''
 if j in tips:
  heading,text,link,label=tips[j]
  extra=f'<h2>{heading}</h2><p>{text}</p><p class="under">{a(link,label)}</p>'+extra
 nxt=posts[[2,5,8,9,8,11,7,3,4,10,6,1][j]]
 body=f'''<article class="reading"><h1>{title}</h1><p class="lead">{d}</p>{img(k,'(max-width:800px) 90vw,720px',True)}<h2>{h}</h2><p>{b}</p><h2>{h2}</h2><p>{b2}</p>{extra}<p class="under">{a('/diario/'+nxt[1]+'/',nxt[0])}</p></article>'''+rec(ids,'En la colección')
 page(u,title,summaries[j],body,k,[('/diario/','Diario'),(u,title)],{'@type':'BlogPosting','headline':title,'image':jpg(k),'url':base+u,'inLanguage':'es-ES','author':{'@id':brand['@id']},'publisher':{'@id':brand['@id']}})
page('/ayuda/','Ayuda, envíos y contacto','Cómo hacer un pedido en Zagara por WhatsApp, envíos dentro de la península, devoluciones y cuidados de las velas.',helptext,'field',[('/ayuda/','Ayuda')])
page('/tre-essenze/','Tre Essenze · Trío de velas ámbar','Combina tres velas ámbar de 100 ml con las fragancias que elijas y ahorra un 15 % en la cesta.',intro('Tre Essenze','Elige tres aromas. Puedes repetir tu favorito.')+'<section class="split">'+img(pc(5),'(max-width:800px) 90vw, 45vw',True)+pack('Pack de 3 velas ámbar','<span class="deal"><s>20,70 €</s> <b>17,60 €</b> <i>Oferta −15 %</i></span>',[5]*3)+'</section>'+rec([5,9],'Para probar primero'),pc(5),[(cat(1),cats[1][1]),('/tre-essenze/','Tre Essenze')])
page('/404.html','Página no encontrada','Esta página ya no existe. Vuelve a la colección de Zagara.',intro('Esta vela se ha apagado','No encontramos la página que buscas. Puedes volver al inicio o mirar la selección del taller.')+rec([0,5,2,3],'Selección del taller'))
(D/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+base+u+'</loc></url>\n' for u in pages)+'</urlset>')
jsdata=[dict(name=t[0],url=path(i),price=t[4],image=src(pc(i))+'-440.webp',label=cost(i)+(' · '+stocknote(i) if stocknote(i) else ''),stock=left(i),note=stocknote(i),opts=variants.get(i,[]),prices=option_prices.get(i,[]),terms=' '.join([keywords(i),t[0],t[2],t[5],*variants.get(i,[])])) for i,t in enumerate(items)]
cart=(S/'cart.js').read_text()
(D/'shop.js').write_text('const products='+dumps(jsdata)+',scents='+dumps(scents)+',waxScents='+dumps([s[1] for s in scents]+[n for _,names in wax_scents for n in names])+';\n'+(S/'runtime.js').read_text()+'\n'+cart)
(D/'style.css').write_bytes((S/'style.css').read_bytes())
print(len(pages),'pages')
