# Pieces of HTML shared by the pages.
from data import *
from pathlib import Path
from urllib.parse import quote
import dibujos as di,html,json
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
 return f'<p class="stock{"" if n else " none"}">'+'<i></i>'*(n or 1)+('Agotado<span> temporalmente</span>' if n==0 else 'Solo queda 1' if n==1 else f'Solo quedan {n}')+'</p>'
hint='<p class="hint">Sin pago en la web. Confirmamos tu pedido por WhatsApp.</p>'

# Photos
def src(k):return '/img/'+images[k][0]
def img(k,size='(max-width:800px) 45vw, 22vw',eager=False,attrs='',alt=None):
 _,text,w,h,ww=images[k]
 sets=', '.join(f'{src(k)}-{v}.webp {min(w,v)}w' for v in ww)
 if k in focus:attrs+=f'style="object-position:{focus[k]}" '
 return f'<img {attrs}src="{src(k)}-{ww[min(1,len(ww)-1)]}.webp" srcset="{sets}" sizes="{size}" width="{w}" height="{h}" alt="{esc(text if alt is None else alt)}" {"fetchpriority=high" if eager else "loading=lazy"}>'
def vw(size):return f'(max-width:800px) {size[0]:.0f}vw, {size[1]:.0f}vw'

# A picture: the piece cut out on a quiet ground, with the plant of its scent behind it when there is one.
# The burners stand on its edge. Size is the width of the picture in vw, on phones and on computers.
def piece(cut,w,y=0,size=(44,21),eager=False,attrs=''):
 return img('recorte-'+cut,vw((size[0]*w/100,size[1]*w/100)),eager,f'{attrs}class="piece{" stand" if cut.startswith("quemador") else ""}" style="--w:{w}%{f";--y:{y}%" if y else ""}" ')
def plant(j,on=True):return f'<img class="scent{" on" if on else ""}" src="/aromas/{scents[j][0]}.svg" width="600" height="600" alt="" loading="lazy">'
def garden(j=0):return ''.join(plant(k,k==j) for k in range(6))
def shown(i,size=(44,21),eager=False,attrs=''):return piece(*looks[i],size,eager,attrs)
def pic(i,size=(44,21),j=None,swap=False):
 return f'<div class="pic">{plant(j) if j is not None else ""}{shown(i,size)}{img(places[i],vw(size),attrs="class=swap ",alt="") if swap else ""}</div>'

# Products in a row. With a scent, the jars come in front of its plant and are added with it.
def tile(i,j=None):
 name,q=items[i][0],f'?aroma={scents[j][0]}' if j is not None else ''
 add=f'<button class="plus" onclick="{f"take({i},{j})" if j is not None else f"quick({i})"}" aria-label="Añadir {name} a la cesta"></button>' if items[i][4] and left(i)!=0 else ''
 spec=f'<p class="spec">{items[i][5]}</p>' if i<11 else ''
 return f'<article class="tile{" out" if left(i)==0 else ""}"><a href="{path(i)}{q}">{pic(i,j=j,swap=j is None)}{stockline(i)}<h3>{name}</h3></a>{spec}<p class="price">{cost(i)}</p>{add}</article>'
offer='<p class="stock offer">Oferta</p>'
trio=f'''<article class="tile"><a href="/tre-essenze/"><div class="pic three">{piece("ambar",40)*3}</div>{offer}<h3>Tre Essenze</h3></a><p class="spec">Pack de 3 velas ámbar</p><p class="price"><s>20,70 €</s>17,60 €</p></article>'''
def grid(ids,j=None,extra=''):return '<div class="grid">'+''.join(tile(i,j) for i in ids)+extra+'</div>'
def rec(ids,title='También te puede gustar'):return f'<section class="shelf"><h2>{title}</h2>{grid(ids)}</section>'
def head(title,text,trail=''):return f'<section class="top">{trail}<h1>{title}</h1><p>{text}</p></section>'

# The ways into the shop, each one with its picture, and the six scents with their plants
def kinds(own=None):
 return '<nav class="kinds" aria-label="Categorías">'+''.join(f'<a href="{cat(j)}"{" aria-current=page" if j==own else ""}>{img("recorte-"+k,"90px",alt="")}{l}</a>' for j,l,k in [(0,'Escultóricas','rosa'),(1,'En recipiente','esencia'),(2,'Wax melts','ceras'),(7,'Quemadores','quemador-corazon'),(3,'Sin aroma','jardin'),(4,'Regalos','caja'),(5,'Navidad','abeto'),(6,'Bodas','nudo')])+'</nav>'
def plants(own):
 return '<nav class="kinds" aria-label="Aromas">'+''.join(f'<a href="{ar(j)}"{" aria-current=page" if j==own else ""}>{di.icon(s[0])}{s[1]}</a>' for j,s in enumerate(scents))+'</nav>'

# Gift sets: the pieces stand together, each one with its height next to the others.
tall={0:75,2:91,3:80,5:100,7:96}
def group(ids,size=(60,26)):
 grow={1:1.1,2:1,3:.86}[len(ids)]
 return '<div class="group">'+''.join(img('recorte-'+looks[i][0],vw((size[0]//2,size[1]//2)),attrs=f'style="--h:{tall[i]*grow:.0f}" ') for i in ids)+'</div>'
def total(ids):return euro(sum(items[i][4] for i in ids))
def anchor(name):return name.lower().replace(' ','-')
def choose(i,text,k=0):
 return f'<label>{text}<select data-item="{i}">'+''.join(f'<option value="{n}"{" selected" if n==k else ""}>{v}</option>' for n,v in enumerate(variants[i]))+'</select></label>'
def pack(g):
 name,desc,ids=g
 fields=''.join(choose(i,items[i][0]) if i in variants else f'<p data-item="{i}">{items[i][0]}. {items[i][5]}</p>' for i in ids)
 return f'<form class="pack" id="{anchor(name)}" onsubmit="addPack(this);return false">{group(ids,(80,40))}<h3>{name}</h3><p>{desc}</p><div>{fields}</div><button class="cta">Añadir el conjunto · {total(ids)}</button><p role="status"></p></form>'
def third(j):
 return f'<div class="third"><div class="pic">{garden(j)}{shown(5,(80,28),True)}</div>{choose(5,f"Ámbar {j+1}",j)}</div>'

marks=['bruma-de-vainilla','canela-naranja-vainilla','corazon','gota','cabana-en-el-bosque']
waxlist='<section class="shelf"><h2>Todas las fragancias. <span>Para tus wax melts.</span></h2><p class="lead">También puedes pedirlos con las seis fragancias de las velas. Elige la tuya en la ficha de <a href="/wax-melts/ceras-aromaticas/">Caja Pétalos</a>.</p><div class="waxes">'+''.join(f'<div>{di.icon(m)}<h3>{g}</h3><ul>{"".join(f"<li>{esc(n,False)}</li>" for n in names)}</ul></div>' for m,(g,names) in zip(marks,wax_scents))+'</div></section>'
helptext="""<article class="reading"><h1>Ayuda y contacto</h1>
<p class="lead">Prepara tu cesta y envíanos el pedido por WhatsApp. En la web no se realizan cobros. Te confirmamos la disponibilidad, el envío y el importe final antes de preparar nada.</p>
<a class="cta" href="https://wa.me/34614432264">Escribir por WhatsApp</a>
<h2>¿Cómo hago un pedido?</h2><p>En la cesta, pulsa «Pedir por WhatsApp» y envía el mensaje que aparece escrito. Si prefieres Instagram, copia el resumen y pégalo en un mensaje a <a href="https://www.instagram.com/zagara_esencias/">@zagara_esencias</a>. Rellena tu nombre, la localidad y para cuándo lo necesitas. No incluyas datos de pago.</p>
<div class="rows"><details open><summary>Disponibilidad, preparación y envío</summary><p>Enviamos dentro de la península. El envío es gratis si el subtotal tras los descuentos supera los 50 €. Hasta 50 € inclusive, el coste depende del destino. Consulta la disponibilidad y el plazo de elaboración. Máximo 10 unidades de cada vela por pedido.</p></details>
<details><summary>Cambios, devoluciones y roturas</summary><p>Tienes 14 días naturales desde que recibes el pedido para devolverlo sin dar explicaciones, también si son velas de molde. Avísanos por WhatsApp y envíanos las piezas en los 14 días siguientes a tu aviso. El envío de la devolución lo pagas tú.</p><p>Te devolvemos el importe, incluido el envío estándar que pagaste, en un máximo de 14 días desde tu aviso, aunque podemos esperar a recibir las piezas o el justificante de su envío.</p><p>Solo quedan fuera las piezas hechas según tus indicaciones o personalizadas para ti. Elegir un color, un tamaño o un aroma de la tienda no es personalizar. Si algo llega roto o equivocado, mándanos una foto por WhatsApp y lo solucionamos sin coste para ti.</p><p><a href="/aviso-legal/#devoluciones">Ver todas las condiciones de devolución</a></p></details>
<details><summary>Materiales y cuidados</summary><p>Las velas en recipiente llevan cera blanca sin teñir. Consulta la composición y las instrucciones específicas de cada pieza. Coloca la vela sobre una base estable y resistente al calor, lejos de objetos inflamables, niños y animales. Nunca la dejes encendida sin vigilancia.</p></details></div></article>"""
withdrawal=wa("""Hola, quiero desistir de mi compra en Zagara.
Piezas que devuelvo:
Pedido recibido el día:
Nombre:
Dirección:
Fecha de este aviso:""")
def identity():return '<br>'.join(f'{k}: {esc(v,False) if v else "[PENDIENTE]"}' for k,v in holder.items() if v is not None)
legaltext=f"""<article class="reading"><h1>Aviso legal</h1>
<h2>Quién está detrás</h2><p>{identity()}<br>Teléfono y WhatsApp: <a href="tel:+34614432264">614 432 264</a></p>
<h2>Precios y pedidos</h2><p>Los precios de la web incluyen los impuestos. No incluyen el envío, que es gratis si el subtotal tras los descuentos supera los 50 €. En los demás pedidos depende del destino, dentro de la península, y te decimos el importe exacto antes de que confirmes.</p>
<p>En la web no se paga ni se cierra la compra. El pedido queda hecho cuando confirmas por WhatsApp las piezas, el plazo y el importe final.</p>
<h2 id="devoluciones">Devoluciones</h2><p>Tienes 14 días naturales desde que recibes el pedido para devolverlo sin dar explicaciones. Si llega en varios paquetes, cuentan desde el último. Dentro de ese plazo basta con un mensaje claro, por WhatsApp o por correo. Puedes usar este, que ya va escrito, y te confirmaremos que lo hemos recibido.</p>
<p><a href="{withdrawal}">Desistir del contrato aquí</a></p>
<p>Envíanos las piezas en los 14 días siguientes a tu aviso, a la dirección de arriba. El coste de ese envío lo pagas tú. Puedes abrirlas y mirarlas como harías en una tienda. Si las has encendido o dañado, podemos descontar el valor que hayan perdido.</p>
<p>Te devolvemos lo que pagaste, incluido el envío estándar, por el mismo medio de pago y en un máximo de 14 días desde tu aviso. Podemos esperar a recibir las piezas o el justificante de su envío.</p>
<p>No admiten esta devolución las piezas hechas según tus indicaciones o claramente personalizadas, como las que llevan un nombre o una fecha. Te avisaremos antes de que confirmes el pedido. Elegir un color, un tamaño o un aroma de la tienda no es personalizar.</p>
<h2>Piezas rotas o con defectos</h2><p>Si algo llega roto, equivocado o con un defecto, mándanos una foto por WhatsApp y lo solucionamos sin coste para ti. Es aparte de los 14 días anteriores: los productos nuevos tienen una garantía legal de tres años, también las piezas personalizadas.</p>
<h2 id="privacidad">Tus datos</h2><p>Si nos escribes o llamas, el titular usa los datos que nos das para responderte y preparar tu pedido. Los conserva mientras hagan falta para atenderte y durante los plazos que exige la ley. Solo los comparte con la empresa de transporte, si hay un envío, y con quien obligue la ley.</p>
<p>Puedes pedir el acceso, la rectificación, la supresión, la limitación o la portabilidad de tus datos, u oponerte a su uso, en el correo de arriba. También puedes reclamar ante la <a href="https://www.aepd.es/">Agencia Española de Protección de Datos</a>.</p>
<p>Esta web no usa cookies de publicidad ni de análisis. Tu navegador guarda en tu dispositivo la cesta y lo que escribes en ella: nombre, localidad y fecha. No nos llega hasta que envías el mensaje. La web está alojada en GitHub, que puede registrar tu dirección IP por seguridad. WhatsApp e Instagram aplican sus propias condiciones de privacidad.</p></article>"""
