# Pieces of HTML shared by the pages.
from data import *
from pathlib import Path
from urllib.parse import quote
import papeles as pa,html,json
images=json.loads(Path('src/images.json').read_text())
esc=html.escape

def keywords(i):
 groups=['decorativa decorativas figuras escultóricas','aromática aromáticas perfumadas tarros recipientes','ceras aromáticas perfumadas wax melts','sin olor sin aroma sin perfume sin fragancia','regalo regalos regalar','navidad navideñas','boda bodas eventos invitados detalles','quemadores difusor']
 tags=['vela velas' if i<9 else '']
 tags.extend(groups[j] for j,c in enumerate(cats) if i in c[3])
 if i in [0,1,2,3,4,5,8,18,19,22]:tags.append('blanco blanca blancos blancas marfil')
 if i==2:tags.append('verde verdes')
 if i in [0,7,13,19]:tags.append('flor flores')
 if i==10:tags.append('muestras kit descubrimiento regalo seis olores')
 if i==9:tags.extend(n for _,names in wax_scents for n in names)
 return ' '.join(tags)

def a(url,title,kind=''):return f'<a{f" class={chr(34)}{kind}{chr(34)}" if kind else ""} href="{url}">{title}</a>'
def path(i):return ('/wax-melts/' if i in (9,10) else '/quemadores/' if i>=11 else '/velas/')+items[i][1]+'/'
def cat(j):return '/'+cats[j][0]+'/'
def ar(j):return '/fragancias/'+scents[j][0]+'/'
def wa(text):return 'https://wa.me/34614432264?text='+quote(text)
def euro(p):return ('%.2f €'%(p/100)).replace('.',',')
def cost(i):return ('<small>Desde</small> ' if items[i][4]==min(option_prices.get(i,[0])) else '')+euro(items[i][4]) if items[i][4] else 'Próximamente'
def left(i):return stock.get(items[i][1])
# One lit flame for every unit left, an unlit one when there are none.
def stockline(i):
 n=left(i)
 if n is None:return ''
 return f'<p class="stock{"" if n else " none"}">'+'<i></i>'*(n or 1)+('Agotado temporalmente' if n==0 else 'Solo queda 1' if n==1 else f'Solo quedan {n}')+'</p>'
hint='<p class="hint">Sin pago en la web. Confirmamos tu pedido por WhatsApp.</p>'

# Photos
def src(k):return '/img/'+images[k][0]
def img(k,size='(max-width:800px) 45vw, 22vw',eager=False,attrs=''):
 _,alt,w,h,ww=images[k]
 sets=', '.join(f'{src(k)}-{v}.webp {min(w,v)}w' for v in ww)
 if k in focus and not attrs:attrs=f'style="object-position:{focus[k]}" '
 return f'<img {attrs}src="{src(k)}-{ww[min(1,len(ww)-1)]}.webp" srcset="{sets}" sizes="{size}" width="{w}" height="{h}" alt="{esc(alt)}" {"fetchpriority=high" if eager else "loading=lazy"}>'

# A piece on its paper. Size is the width of the paper in vw, on phones and on computers.
def tint(ground):return f'--p:{ground};--t:{pa.on(ground)}'
def disc(slug,attrs='loading=lazy'):return f'<img class="disc" src="/papeles/{slug}.svg" width="1000" height="1000" alt="" {attrs}>'
def piece(cut,w,y=0,size=(44,21),eager=False,attrs=''):
 return img('recorte-'+cut,f'(max-width:800px) {size[0]*w/100:.0f}vw, {size[1]*w/100:.0f}vw',eager,f'{attrs}class="piece" style="--w:{w}%{f";--y:{y}%" if y else ""}" ')
def medal(i,size=(44,21),eager=False,paper='',width=0,ring='',attrs=''):
 own,cut,w,y=looks[i]
 return f'<div class="paper">{ring or disc(paper or own,"" if eager else "loading=lazy")}{piece(cut,width or w,y,size,eager,attrs)}</div>'
def motif(m):return f'<svg class="motif" viewBox="-50 -50 100 100" aria-hidden="true">{m}</svg>'

# Products in a row. With a scent, the jars come on its paper and are added with it.
def tile(i,j=None):
 name,q=items[i][0],f'?aroma={scents[j][0]}' if j is not None else ''
 add=f'<button class="plus" onclick="{f"take({i},{j})" if j is not None else f"quick({i})"}" aria-label="Añadir {name} a la cesta"></button>' if items[i][4] and left(i)!=0 else ''
 spec=f'<p class="spec">{items[i][5]}</p>' if i<11 else ''
 return f'<article class="tile{" out" if left(i)==0 else ""}"><a href="{path(i)}{q}">{medal(i,paper=scents[j][0] if j is not None else "")}{stockline(i)}<h3>{name}</h3></a>{spec}<p class="price">{cost(i)}{add}</p></article>'
trio=f'''<article class="tile"><a href="/tre-essenze/"><div class="paper three">{disc("tre-essenze")}{piece("ambar",37)*3}</div><h3>Tre Essenze</h3></a><p class="spec">Pack de 3 velas ámbar</p><p class="price"><s>20,70 €</s>17,60 €</p></article>'''
def grid(ids,j=None,extra=''):return '<div class="grid">'+''.join(tile(i,j) for i in ids)+extra+'</div>'
def rec(ids,title='También te puede gustar'):return f'<section class="shelf"><h2>{title}</h2>{grid(ids)}</section>'
def tags(links):return '<div class="tags">'+''.join(a(*l) for l in links)+'</div>'
def band(t,d,ground,extra='',trail='',kind=''):
 return f'<section class="band tint edge {kind}" style="{tint(ground)}"><div>{trail}<h1>{t}</h1><p>{d}</p></div>{extra}</section>'

# Gift sets: the pieces stand together on one paper, each one with its height next to the others.
tall={0:41,2:50,3:44,5:55,7:53}
def group(ids,slug,size=(60,26)):
 grow={1:1.4,2:1.08,3:.88}[len(ids)]
 return f'<div class="group">{disc(slug)}<div>'+''.join(img('recorte-'+looks[i][1],f'(max-width:800px) {size[0]//2}vw, {size[1]//2}vw',attrs=f'style="--h:{tall[i]*grow:.0f}" ') for i in ids)+'</div></div>'
sets=[(g,s) for g,s in zip(gifts,['esencia','ambar','rosa','joyero'])]
def total(ids):return euro(sum(items[i][4] for i in ids))
def anchor(name):return name.lower().replace(' ','-')
def choose(i,text,k=0):
 return f'<label>{text}<select data-item="{i}">'+''.join(f'<option value="{n}"{" selected" if n==k else ""}>{v}</option>' for n,v in enumerate(variants[i]))+'</select></label>'
def pack(g,slug):
 name,desc,ids=g
 fields=''.join(choose(i,items[i][0]) if i in variants else f'<p data-item="{i}">{items[i][0]}. {items[i][5]}</p>' for i in ids)
 return f'<form class="pack tint" id="{anchor(name)}" style="{tint(pa.ground(slug))}" onsubmit="addPack(this);return false">{group(ids,slug,(80,40))}<h3>{name}</h3><p>{desc}</p><div>{fields}</div><button class="cta">Añadir el conjunto · {total(ids)}</button><p role="status"></p></form>'
def third(j):
 return f'<div class="third tint" style="{tint(pa.ground(scents[j][0]))}">{medal(5,(38,30),True,paper=scents[j][0])}{choose(5,f"Ámbar {j+1}",j)}</div>'

marks=[pa.blossom(pa.cocoa,pa.gold),pa.slice_(pa.brass,pa.linen),pa.heart(pa.cocoa),pa.drop(pa.olive),pa.fir(pa.forest)]
waxlist='<section class="shelf"><h2>Todas las fragancias para wax melts</h2><p class="lead">También puedes pedirlos con las seis fragancias de las velas. Elige la tuya en la ficha de <a href="/wax-melts/ceras-aromaticas/">Caja Pétalos</a>.</p><div class="waxes">'+''.join(f'<div>{motif(m)}<h3>{g}</h3><ul>{"".join(f"<li>{esc(n,False)}</li>" for n in names)}</ul></div>' for m,(g,names) in zip(marks,wax_scents))+'</div></section>'
helptext="""<article class="reading"><h1>Ayuda y contacto</h1>
<p class="lead">Prepara tu cesta y envíanos el pedido por WhatsApp. En la web no se realizan cobros. Te confirmamos la disponibilidad, el envío y el importe final antes de preparar nada.</p>
<a class="cta" href="https://wa.me/34614432264">Escribir por WhatsApp</a>
<h2>¿Cómo hago un pedido?</h2><p>En la cesta, pulsa «Pedir por WhatsApp» y envía el mensaje que aparece escrito. Si prefieres Instagram, copia el resumen y pégalo en un mensaje a <a href="https://www.instagram.com/zagara_esencias/">@zagara_esencias</a>. Rellena tu nombre, la localidad y para cuándo lo necesitas. No incluyas datos de pago.</p>
<div class="rows"><details open><summary>Disponibilidad, preparación y envío</summary><p>Enviamos dentro de la península. El envío es gratis si el subtotal tras los descuentos supera los 50 €. Hasta 50 € inclusive, el coste depende del destino. Consulta la disponibilidad y el plazo de elaboración. Máximo 10 unidades de cada vela por pedido.</p></details>
<details><summary>Cambios, devoluciones y roturas</summary><p>Tienes 14 días naturales desde que recibes el pedido para pedir la devolución por WhatsApp. Envíanos las piezas sin usar en los 14 días siguientes. El envío de la devolución lo paga el cliente.</p><p>Te devolvemos el importe, incluido el envío estándar que pagaste, en un máximo de 14 días desde tu aviso, aunque podemos esperar a recibir las piezas.</p><p>No aceptamos devoluciones de las velas de molde (las figuras decorativas, sin vaso) ni de las piezas hechas a medida. Si algo llega roto o equivocado, mándanos una foto por WhatsApp y lo solucionamos sin coste para ti.</p></details>
<details><summary>Materiales y cuidados</summary><p>Las velas en recipiente llevan cera blanca sin teñir. Consulta la composición y las instrucciones específicas de cada pieza. Coloca la vela sobre una base estable y resistente al calor, lejos de objetos inflamables, niños y animales. Nunca la dejes encendida sin vigilancia.</p></details></div></article>"""
