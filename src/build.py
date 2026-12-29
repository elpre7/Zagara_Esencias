from sections import *
import re
D=Path('dist')
S=Path('src')
base='https://zagara.es' # The address of the shop
umami='e225c5f2-4aec-4e93-8948-686192e5d8bc' # Its public id in Umami
layout=(S/'index.html').read_text()
def dumps(x):return json.dumps(x,ensure_ascii=False).replace('<','\\u003c')
def jpg(k):return base+src(k)+'.jpg'
def pc(i):return items[i][3].split()[0]
def card(k): # A photo that is not 1200 × 630 has its own cut to share
 cut=src(k)+'-tarjeta.jpg'
 return base+cut if (D/cut[1:]).is_file() else jpg(k)
# What WhatsApp shows with a link, always 1200 × 630: the whole piece on the ground of the shop. Pages without a piece show
# their photo, and the upright ones where the piece would be cut show it on the ground too.
cards={pc(i):'recorte-'+l[0] for i,l in enumerate(looks)}|{'IMG_6148':'recorte-rosa','IMG_6142':'recorte-esencia','IMG_6123':'recorte-abeto'}
ig='https://www.instagram.com/zagara_esencias/'
brand={'@type':'Organization','@id':base+'/#marca','name':'Zagara Esencias del Mediterráneo','alternateName':'Zagara','url':base+'/','logo':base+'/logo.png','sameAs':[ig]}
(D/'aromas').mkdir(exist_ok=True)
for k,v in di.files.items():(D/f'{k}.svg').write_text(v)
(D/'favicon.svg').write_text(di.tab)
pages=[]
# In the head, so that the page is born already dressed
dress=f'''<script>(d=>{{if(d>='{campaign["start"]}'&&d<='{campaign["end"]}')document.documentElement.className='amor'}})(new Date().toLocaleDateString('sv',{{timeZone:'Europe/Madrid'}}))</script>'''
months='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
def day(d):return f'{int(d[8:])} de {months[int(d[5:7])-1]}'
until=f'hasta el {day(campaign["end"])}'
def crumbs(trail):return '<nav class="crumb" aria-label="Ruta de navegación">'+' / '.join(a(x,v) for x,v in [('/','Inicio')]+trail[:-1])+'</nav>'
def page(u,t,d,body,k='portada',trail=[],schema=None):
 assert u not in pages
 k=cards.get(k,k)
 body=body.replace(' €','\u00a0€')
 # What is on screen when the page opens is asked for at once: its main picture or, where there is none, the first four.
 if first not in body:body=re.sub(f'(<img (?!class=swap)[^>]*) {later}>',r'\1>',body,count=4)
 if u!='/404.html':pages.append(u)
 title='Zagara | '+t if u=='/' else t+' | Zagara' # In the tab only the first letters fit
 d={'/regalos/':'Encuentra velas para regalar, desde nudos sin perfume hasta tarros aromáticos. Elige una pieza suelta o un conjunto ya combinado.','/bodas-y-eventos/':'Descubre velas para bodas y eventos. Compara detalles para invitados, colores y diseños y consulta plazos y cantidades con Zagara.'}.get(u,d)
 # A shared link to the home page opens with the words of its first screen. Google keeps the title above, with what people look for.
 told,about=('Zagara | Velas hechas a mano','Inspiradas en el Mediterráneo. Descubre nuestros aromas, ideas para regalar y la historia que empieza en Sicilia.') if u=='/' else (title,d)
 stuff=[brand,{'@type':'WebSite','url':base+'/','name':'Zagara Esencias','inLanguage':'es-ES','publisher':{'@id':brand['@id']}}]
 if schema:stuff.append(schema)
 if trail:stuff.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':j+1,'name':v,'item':base+x} for j,(x,v) in enumerate([('/','Inicio')]+trail)]})
 kind='article' if schema and schema['@type']=='BlogPosting' else 'website'
 content=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#ffffff"><meta name="robots" content="{"noindex" if u=="/404.html" else "index, follow"}">
<title>{esc(title)}</title><meta name="description" content="{esc(d)}"><link rel="canonical" href="{base+u}"><meta property="og:url" content="{base+u}"><meta property="og:title" content="{esc(told)}"><meta property="og:description" content="{esc(about)}"><meta property="og:type" content="{kind}"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Zagara"><meta property="og:image" content="{card(k)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(images[k][1])}"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/inter.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/logo.svg" as="image" crossorigin fetchpriority="high"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">{dress}<link rel="stylesheet" href="/style.css"><script type="application/ld+json">{dumps({'@context':'https://schema.org','@graph':stuff})}</script><script defer src="/shop.js"></script><script defer src="https://cloud.umami.is/script.js" data-website-id="{umami}" data-domains="zagara.es" data-exclude-hash="true" data-salt-rotation="daily"></script></head>{layout.format(body=body,ig=ig)}'''
 f=D/'404.html' if u=='/404.html' else D/u.strip('/')/'index.html';f.parent.mkdir(exist_ok=True,parents=True);f.write_text(content)
def stories(indices,size=(74,29)):
 return '<div class="stories">'+''.join(f'<a href="/diario/{posts[j][1]}/">{photo(posts[j][2],size)}<h3>{posts[j][0]}</h3></a>' for j in indices)+'</div>'

# Home. The pieces of the opening stand in a row on the same table: --d is how far each one is from the middle and --a that distance without its sign.
stars=[(0,1),(5,.97),(7,.98),(3,.92),(1,.97),(2,1)] # product and height
lovestars=[s for s in [(0,.94),(14,1),(9,.6),(22,.84),(7,.98),(4,.62)] if left(s[0])!=0]
def slide(n,i,k,size):
 d=n if n<size/2 else n-size;cut='recorte-'+looks[i][0];wide=k*images[cut][2]/images[cut][3]
 return f'<a class="slide" href="{path(i)}" draggable="false" style="--d:{d};--k:{k}">{img(cut,(76*wide,29*wide),'' if n else first)}</a>'
def deal(n,i):
 verb={3:'Elegir aroma',5:'Elegir aroma',4:'Elegir aroma',9:'Elegir fragancias',2:'Elegir color'}.get(i,'Añadir a la cesta')
 return f'<div{"" if n else " class=on"}><p><b>{items[i][0]}</b> {cost(i)}</p><button class="cta" onclick="quick({i})">{verb}</button>{a(path(i),"Ver la vela" if i<9 else "Ver la pieza","more")}</div>'
def opening(stars,kind):return f'''<div class="lineup {kind}">{''.join(slide(n,*s,len(stars)) for n,s in enumerate(stars))}</div><div class="deals stack {kind}">{''.join(deal(n,s[0]) for n,s in enumerate(stars))}</div>'''
hero=f'''<section class="hero"><h1>{both('Velas hechas a&nbsp;mano','San Valentín hecho a&nbsp;mano')}</h1><p>{both('Inspiradas en el Mediterráneo',f'Un {campaign["off"]} % menos {until}')}</p>{opening(stars,'usual')}{opening(lovestars,'love')}</section>'''
ribbon=f'<aside class="ribbon" aria-label="Promociones"><p class="usual">{a("/tre-essenze/","Tre Essenze: tres velas ámbar por 17,60 €","more")}</p><p class="love">{a(cat(8),f'San Valentín: un {campaign["off"]} % menos {until}',"more")}</p><p>Envío gratis en pedidos de más de 50 €</p></aside>'
lovely=f'''<section class="shelf love"><div class="row"><h2>San Valentín. <span>Con un {campaign["off"]} % menos.</span></h2>{a(cat(8),"Ver las ideas","more")}</div>{grid(sorted(campaign["ids"],key=lambda i:left(i)==0))}</section>'''
shelf=f'''<section class="shelf" id="velas">{kinds()}<h2>La colección. <span>Elige la tuya.</span></h2>{grid([0,5,2,7,3,1,4,6,8,9],extra=trio+tile(10))}{hint}</section>'''
aromas=f'''<section id="aromas"><div class="pic">{garden()}{shown(5,scented((90,41)))}</div>
<div><h2>Aromas. <span>¿A qué huele tu casa ideal?</span></h2><div id="notes">{''.join(f'<button aria-pressed="{str(j==0).lower()}">{s[1]}</button>' for j,s in enumerate(scents))}</div>
<div id="description" class="stack">{''.join(f'<div{"" if j else " class=on"}><p>{s[3]}</p><button class="cta" onclick="take(5,{j})">Añadir Ámbar · {cost(5)}</button>{a(ar(j),"Ver sus tres formatos","more")}</div>' for j,s in enumerate(scents))}</div></div></section>'''
order=sorted(cats[7][3],key=lambda i:left(i)==0)
def turn(n,i): # The last four wait on the left, as ring() in runtime.js leaves them
 return tile(i,size=(54,21)).replace('<article','<article style="--d:%d"'%(n if n<len(order)-4 else n-len(order)),1)
burnerstrip=f'''<section class="shelf"><div class="row"><h2>Quemadores. <span>Para tus wax melts.</span></h2>{a(cat(7),"Ver todos","more")}</div><div class="strip" role="region" aria-label="Quemadores para wax melts">{''.join(turn(*x) for x in enumerate(order))}</div></section>'''
giftwall='<section class="shelf"><h2>Regalos. <span>Uno para cada ocasión.</span></h2><div class="sets">'+''.join(f'<a href="/regalos/#{anchor(g[0])}"><h3>{g[0]}</h3><p>{g[1]}</p><p class="price">{total(g[2])}</p>{group(g[2])}</a>' for g in gifts)+'</div></section>'
def lit(m):
 # The candle lights the story up word by word: --i is the place of each word in its paragraph
 words=m[2].split(' ')
 return f'<p{m[1]} style="--n:{len(words)}">'+' '.join(f'<span style="--i:{i}">{w}</span>' for i,w in enumerate(words))+'</p>'
origin=re.sub(r'<p( class="\w+")?>(.*?)</p>',lambda m:lit([m[0],m[1] or '',m[2]]),(S/'origin.html').read_text()).replace('{candle}',img('recorte-jardin',(37,17),alt=''))
facts='<section class="shelf facts">'+''.join(f'<div>{di.icon(k)}<h3>{t}</h3><p>{d}</p></div>' for k,t,d in [('vela','Hechas a mano','Centro la mecha, vierto la cera y reviso cada pieza.'),('caja','Envío gratis','En pedidos de más de 50 €, dentro de la península.'),('mensaje','Pides por WhatsApp','Sin pago en la web.')])+'</section>'
page('/','Velas artesanales, aromáticas y decorativas','Velas artesanales, figuras sin perfume y wax melts de Zagara. Descubre nuestros aromas, ideas para regalar y la historia que empieza en Sicilia.',
 hero+ribbon+lovely+shelf+aromas+burnerstrip+giftwall+origin
 +f'<section class="shelf"><div class="row"><h2>Diario Mediterráneo. <span>Ideas y cuidados.</span></h2>{a("/diario/","Ver todo","more")}</div>{stories([3,0,4])}</section>'+facts)

# Categories
for j,(slug,title,d,ids) in enumerate(cats):
 u=cat(j);trail=[(u,title)]
 body=head(title,d,crumbs(trail))
 if j==8:body=f'''<section class="top banner">{crumbs(trail)}<h1>{title}</h1><p>{d}</p><p class="love terms">Del {day(campaign["start"])} al {day(campaign["end"])}, un {campaign["off"]} % menos en estas piezas. El descuento ya está en el precio.</p>{group([14,0,9])}</section>'''
 if j==4:body+='<section class="shelf"><h2>Conjuntos. <span>Los precios no incluyen el envío.</span></h2><div class="packs">'+''.join(map(pack,gifts))+'</div></section>'
 body+='<section class="shelf">'+('<h2>Por separado</h2>' if j==4 else '')+grid(sorted(ids,key=lambda i:left(i)==0),extra=trio if j==1 else '')+hint+'</section>'
 if j==2:body+=waxlist+rec([14,12,15,22],'Elige el quemador')
 if j==7:body+=rec([9,10],'Elige la cera')
 if j==8:body+=f'<section class="shelf"><h2>Ideas para acertar</h2>{stories([12,2,6])}</section>'
 page(u,title,d,body+f'<section class="shelf"><h2>Sigue mirando</h2>{kinds(j)}</section>',pc(ids[0]),trail,{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':n+1,'url':base+path(i),'name':items[i][0]} for n,i in enumerate(ids)]})

# Products
# Google cuts the titles that go over 60 characters, so these five say it shorter there. The page keeps the long one.
short={0:'Vela de rosas sin perfume',3:'Vela aromática en vaso de 70 ml',4:'Vela aromática en cristal',6:'Vela de burbujas para la mesa',8:'Velas de Navidad de abeto'}
def options(i):
 if i not in variants:return ''
 def mark(j):return di.icon(scents[j][0]) if i in jars else f'<i style="background:{swatches[j]}"></i>' if i==2 else ''
 return f'<fieldset class="chips"><legend>{"Tamaño" if i==8 else "Color" if i==2 else "Fragancia"}</legend>'+''.join(f'<label><input type="radio" name="v" value="{j}"{"" if j else " checked"}>{mark(j)}<span>{v}{f" · {euro(option_prices[i][j])}" if i in option_prices else ""}</span></label>' for j,v in enumerate(variants[i]))+'</fieldset>'
def waxpick(n):
 start=wax_scents[n][1][0]
 return f'<label>Fragancia {n+1}<select class="waxpick">'+''.join(f'<optgroup label="{g}">'+''.join(f'<option{" selected" if x==start else ""}>{esc(x,False)}</option>' for x in names)+'</optgroup>' for g,names in wax_scents)+'</select></label>'
for i,(name,slug,title,files,p,spec,d,q,answer) in enumerate(items):
 g=next(j for j in [0,1,2,7] if i in cats[j][3]);u=path(i);keys=files.split();trail=[(cat(g),cats[g][1]),(u,name)]
 # The piece first and then its photos, one beside the other
 view=f'<div class="view" tabindex="0" role="region" aria-label="Fotos de {name}"><div class="pic">{garden() if i in jars else ""}{shown(i,scented((90,44)) if i in jars else (90,44),first,"id=photo ")}</div>{"".join(photo(k,(90,44)) for k in keys)}</div>'
 thumbs='<div class="thumbs">'+''.join(f'<button aria-label="{alt}" aria-pressed="{str(n==0).lower()}"><img alt="" width="64" height="64" src="{mini(k)}"></button>' for n,(alt,k) in enumerate([(name,'recorte-'+looks[i][0])]+[(images[k][1],k) for k in keys]))+'</div>'
 fields=options(i)+('<div class="picks">'+''.join(map(waxpick,range(4)))+'</div>' if i==9 else '')
 if i in jars:fields+='<div id="scent" class="stack">'+''.join(f'<p{"" if j else " class=on"}>{s[3]}</p>' for j,s in enumerate(scents))+'</div>'
 buy=f'<form class="buy" onsubmit="return false">{fields}<div class="bar"><div class="qty"><button type="button" aria-label="Restar unidad" id="less">−</button><span id="amount">1</span><button type="button" aria-label="Sumar unidad" id="more">+</button></div><button type="button" id="add" class="cta">Añadir a la cesta</button></div></form>' if p and left(i)!=0 else ''
 guide=[3,9,3,2,2,2,9,11,10,0][i] if i<10 else 0
 links=[('/fragancias/','Comparar todos los aromas')] if g==1 else [(cat(7),'Elegir un quemador')] if i in [9,10] else [(cat(2),'Elegir wax melts')] if g==7 else []
 if i==5:links.append(('/tre-essenze/','Combina tres ámbar y ahorra 3,10 €'))
 links+=[('/ayuda/','Envíos, cuidados y devoluciones'),('/diario/'+posts[guide][1]+'/',posts[guide][0])]
 note='Cera blanca sin teñir.' if g==1 else 'Fotografía ilustrativa. Los seis aromas saldrán de nuestras fragancias para wax melts, que tienes más abajo.' if i==10 else ''
 picks={0:[2,7,1,6],2:[0,6,3,1],9:[18,11,14,10,12,15],10:[11,18,9,5,14,12]}.get(i,[9,10,11,18,22,14,12] if g==7 else [5,3,4,10,2] if g==1 else [0,2,1,6,7])
 body=f'''{crumbs(trail)}<article class="product" data-id="{i}"><div class="photos">{view}{thumbs}</div>
<div class="info"><h1>{name}</h1><p class="subtitle">{title if g!=7 else spec}</p><div class="price"><strong id="price">{cost(i)}</strong>{stockline(i)}</div><p>{d}</p>{buy}<p class="hint">Sin pago en la web. Confirmamos por WhatsApp la disponibilidad, el plazo y el envío.</p>{a(wa("Hola, quiero consultar "+name),'Consultar por WhatsApp','more')}
<div class="rows"><details open><summary>{q}</summary><p>{answer}</p></details>{f"<details open><summary>{spec}</summary><p>{note}</p></details>" if note else ""}{''.join(a(*l) for l in links)}</div></div></article>'''+(waxlist if i in [9,10] else '')+rec([n for n in picks if n!=i and left(n)!=0][:4])
 data={'@type':'Product','name':name+' · '+title,'url':base+u,'description':d,'category':cats[g][1],'image':[jpg(k) for k in keys],'brand':{'@type':'Brand','name':'Zagara'}}
 if i==2:data['color']=variants[i]
 page(u,short.get(i,title)+' · '+name if g!=7 and len(title)+len(name)<57 else title,d.split(' Las ceras se eligen')[0],body,keys[0],trail,data)

# Fragrances
page('/fragancias/','Guía de fragancias para velas y wax melts','Los quince aromas de las velas de Zagara, del azahar de Sicilia al bosque nevado, y las fragancias de los wax melts. Compara sus notas y elige el tuyo.',head('Aromas','Quince para las velas en vaso, tarro o joyero. Las fragancias de los wax melts están más abajo.')+'<section class="shelf"><div class="scents">'+''.join(f'<a href="{ar(j)}"><div class="pic">{plant(j)}</div>{"<p class=stock>Nueva</p>" if j in new else ""}<h2>{s[1]}</h2><p>{s[3]}</p></a>' for j,s in enumerate(scents))+'</div></section>'+waxlist,'field',[('/fragancias/','Fragancias')])
for j,(slug,name,fam,d) in enumerate(scents):
 u=ar(j);trail=[('/fragancias/','Fragancias'),(u,name)]
 body=head(name,d,crumbs(trail))+f'<section class="shelf">{grid(jars,j)}</section><section class="shelf"><h2>Compara con otros aromas</h2>{plants(j)}</section><section class="shelf"><h2>Para probar varios</h2>{grid([9,10],extra=trio)}</section>'
 page(u,name+' · Aroma '+fam.lower(),d,body,pc(jars[0]),trail)

# Journal and help
page('/diario/','Diario Mediterráneo · Ideas y cuidados para velas','Ideas para decorar la mesa, elegir fragancias y regalar velas. Descubre las historias del taller de Zagara y la inspiración que llega de Sicilia.',head('Diario Mediterráneo','Desde la mesa de casa hasta el taller. Ideas para escoger una vela y disfrutar de sus pequeños detalles.')+f'<section class="shelf all">{stories(range(len(posts)),(43,29))}</section>','IMG_2575',[('/diario/','Diario')])
for j,(title,slug,k,ids,d,h,b,h2,b2) in enumerate(posts):
 u='/diario/'+slug+'/';trail=[('/diario/','Diario'),(u,title)]
 refs={4:('https://www.treccani.it/vocabolario/zagara/','Treccani · Zàgara'),5:('https://candles.org/candle-safety-tips/','National Candle Association · Seguridad'),1:('https://candles.org/elements-of-a-candle-wax/','National Candle Association · Ceras')}
 extra='<p>'+a(*refs[j])+'</p>' if j in refs else ''
 if j in tips:
  heading,text,link,label=tips[j]
  extra=f'<h2>{heading}</h2><p>{text}</p><p>{a(link,label)}</p>'+extra
 nxt=posts[[2,5,8,9,8,11,7,3,4,10,6,1,6][j]]
 body=f'''<article class="reading">{crumbs(trail)}<h1>{title}</h1><p class="lead">{d}</p>{photo(k,(90,47),first,frame=5/4)}<h2>{h}</h2><p>{b}</p><h2>{h2}</h2><p>{b2}</p>{extra}<div class="rows">{a('/diario/'+nxt[1]+'/',nxt[0])}</div></article>'''+rec(ids,'En la colección')
 page(u,title,summaries[j],body,k,trail,{'@type':'BlogPosting','headline':title,'image':jpg(k),'url':base+u,'inLanguage':'es-ES','author':{'@id':brand['@id']},'publisher':{'@id':brand['@id']}})
page('/ayuda/','Ayuda, envíos y contacto','Cómo hacer un pedido en Zagara por WhatsApp, envíos dentro de la península, devoluciones y cuidados de las velas.',helptext,'field',[('/ayuda/','Ayuda')])
page('/terminos/','Términos y condiciones','Condiciones de los pedidos en Zagara: disponibilidad, preparación, envío dentro de la península, cambios, devoluciones y roturas.',terms,'field',[('/terminos/','Términos y condiciones')])
page('/privacidad/','Privacidad','Qué datos usa Zagara para preparar tu pedido, con quién los comparte, cuánto tiempo los guarda y cómo pedir verlos, corregirlos o borrarlos.',privacy,'field',[('/privacidad/','Privacidad')])

trail=[(cat(1),cats[1][1]),('/tre-essenze/','Tre Essenze')]
page('/tre-essenze/','Tre Essenze · Trío de velas ámbar','Combina tres velas ámbar de 100 ml con las fragancias que elijas y ahorra un 15 % en la cesta.',head('Tre Essenze','Elige tres aromas. Puedes repetir tu favorito.',crumbs(trail))+f'<form class="trio" onsubmit="addPack(this);return false">{"".join(map(third,range(3)))}<div class="deal"><p>Pack de 3 velas ámbar</p><p class="price"><s>20,70 €</s>17,60 €</p><p class="stock offer">Oferta −15 %</p><button class="cta">Añadir el pack a la cesta</button><p role="status"></p></div></form>'+rec([5,9,3,4],'Para probar primero'),'trio',trail)
page('/404.html','Página no encontrada','Esta página ya no existe. Vuelve a la colección de Zagara.',head('Esta vela se ha apagado','No encontramos la página que buscas. Puedes volver al inicio o mirar la selección del taller.')+rec([0,5,2,3],'Selección del taller'))

(D/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+base+u+'</loc></url>\n' for u in pages)+'</urlset>')
jsdata=[dict(name=t[0],url=path(i),price=t[4],photos=[mini('recorte-'+c) for c in [looks[i][0]]+['nudo-verde']*(i==2)],fit=f'--w:{looks[i][1]}%;--y:{looks[i][2]}%',sale=less(i) if i in campaign['ids'] else 0,label=was(i).replace('<small>','').replace('</small>',''),stock=left(i),note=stockline(i),opts=variants.get(i,[]),prices=option_prices.get(i,[]),terms=' '.join([keywords(i),t[0],t[2],t[5],*variants.get(i,[])])) for i,t in enumerate(items)]
(D/'shop.js').write_text('const products='+dumps(jsdata)+',scents='+dumps(scents)+',waxScents='+dumps([n for _,names in wax_scents for n in names])+',plants='+dumps([di.icon(s[0]) for s in scents])+';\n'+(S/'runtime.js').read_text()+'\n'+(S/'cart.js').read_text())
(D/'style.css').write_bytes((S/'style.css').read_bytes())
print(len(pages),'pages')
