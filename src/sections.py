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
# What sending costs, when it arrives and how it is paid, said beside the buttons to add and to order
def both(xs):return ', '.join(xs[:-1])+' y '+xs[-1] if len(xs)>1 else xs[0]
shipping=(f'Envío {delivery} dentro de la península.' if delivery else 'Envío según destino dentro de la península.')+' Gratis en pedidos de más de 50 € tras descuentos.'
payment=payment or 'acordamos contigo la forma de pago'
paying='Sin pago en la web. '+(f'Llega {arrival}. ' if arrival else '')+'Por WhatsApp te confirmamos '+both(['la disponibilidad']+['el plazo']*(not arrival)+['el envío']*(not delivery))+f', y {payment}.'

# Pictures. Size is the width of each one in hundredths of the screen, on phones and on computers. The densest phones ask
# for a third less: those dots are too small to be seen. They are asked for later, except the main one of the page.
later,first='loading=lazy','fetchpriority=high'
def src(k):return '/img/'+images[k][0]
def mini(k):return src(k)+'-mini.webp'
def img(k,size,load=later,attrs='',alt=None):
 _,text,w,h,ww=images[k];phone,desk=size
 sets=', '.join(f'{src(k)}-{v}.webp {v}w' for v in ww)
 return f'<img {attrs}src="{src(k)}-{ww[1]}.webp" srcset="{sets}" sizes="(max-width:800px) and (min-resolution:2.5dppx) {phone*.67:.0f}vw, (max-width:800px) {phone:.0f}vw, {desk:.0f}vw" width="{w}" height="{h}" alt="{esc(text if alt is None else alt)}" {load}>'
# A photo fills its frame, and the wide ones lose their sides.
def photo(k,size,load=later,attrs='',alt=None,frame=4/5):
 wide=max(1,images[k][2]/images[k][3]/frame)
 if k in focus:attrs+=f'style="object-position:{focus[k]}" '
 return img(k,(size[0]*wide,size[1]*wide),load,attrs,alt)

# A picture: the piece cut out on a quiet ground, with the plant of its scent behind it when there is one.
def piece(cut,w,y=0,size=(43,21),load=later,attrs=''):
 return img('recorte-'+cut,(size[0]*w/100,size[1]*w/100),load,f'{attrs}class="piece" style="--w:{w}%{f";--y:{y}%" if y else ""}" ')
def plant(j,on=True):return f'<img class="scent{" on" if on else ""}" src="/aromas/{scents[j][0]}.svg" width="600" height="600" alt="" {"" if on else later}>'
def garden(j=0):return ''.join(plant(k,k==j) for k in range(len(scents)))
def shown(i,size,load=later,attrs=''):return piece(*looks[i],size,load,attrs)
# Under the mouse, the piece in a real place, framed so that it stays where it is and only the ground changes
def scene(cut,size=(43,21)):return photo('escena-'+cut,size,attrs='class=swap ',alt='')
def scented(size):return size[0]*.78,size[1]*.78 # In front of its plant, a jar is smaller
def pic(i,size,j):
 if j is not None:return f'<div class="pic">{plant(j)}{shown(i,scented(size))}</div>'
 return f'<div class="pic">{shown(i,size)}{scene(looks[i][0],size)}</div>'

# Products in a row. With a scent, the jars come in front of its plant and are added with it.
def tile(i,j=None,size=(43,21)):
 name,q=items[i][0],f'?aroma={scents[j][0]}' if j is not None else ''
 add=f'<button class="plus" onclick="{f"take({i},{j})" if j is not None else f"quick({i})"}" aria-label="Añadir {name} a la cesta"></button>' if items[i][4] and left(i)!=0 else ''
 spec=f'<p class="spec">{items[i][5]}</p>' if i<11 else ''
 return f'<article class="tile{" out" if left(i)==0 else ""}"><a href="{path(i)}{q}">{pic(i,size,j)}{stockline(i)}<h3>{name}</h3></a>{spec}<p class="price">{cost(i)}</p>{add}</article>'
offer='<p class="stock offer">Oferta</p>'
trio=f'''<article class="tile"><a href="/tre-essenze/"><div class="pic three">{piece("ambar",40)*3}{scene("trio")}</div>{offer}<h3>Tre Essenze</h3></a><p class="spec">Pack de 3 velas ámbar</p><p class="price"><s>20,70 €</s>17,60 €</p></article>'''
def grid(ids,j=None,extra=''):return '<div class="grid">'+''.join(tile(i,j) for i in ids)+extra+'</div>'
def rec(ids,title):return f'<section class="shelf"><h2>{title}</h2>{grid(ids)}</section>'
def head(title,text,trail=''):return f'<section class="top">{trail}<h1>{title}</h1><p>{text}</p></section>'

# The ways into the shop, each one with its picture, and the scents with their plants
def kinds(own=None):
 def icon(k):return f'<img src="{mini(k)}" width="{images[k][2]}" height="{images[k][3]}" alt="" {later}>'
 return '<nav class="kinds" aria-label="Categorías">'+''.join(f'<a href="{cat(j)}"{" aria-current=page" if j==own else ""}>{icon("recorte-"+k)}{l}</a>' for j,l,k in [(0,'Escultóricas','rosa'),(1,'En recipiente','esencia'),(2,'Wax melts','ceras'),(7,'Quemadores','quemador-blanco'),(3,'Sin aroma','jardin'),(4,'Regalos','caja'),(5,'Navidad','abeto'),(6,'Bodas','nudo')])+'</nav>'
def plants(own):
 return '<nav class="kinds" aria-label="Aromas">'+''.join(f'<a href="{ar(j)}"{" aria-current=page" if j==own else ""}>{di.icon(s[0])}{s[1]}</a>' for j,s in enumerate(scents))+'</nav>'

# Gift sets: the pieces stand together, each one with its height next to the others.
tall={0:75,3:80,4:80,5:100,7:96}
def group(ids):
 def one(i):
  k='recorte-'+looks[i][0];h=tall[i]*{1:1.1,2:1,3:.72}[len(ids)];wide=h/100*images[k][2]/images[k][3]
  return img(k,(48*wide,23*wide),attrs=f'style="--h:{h:.0f}" ')
 return '<div class="group">'+''.join(map(one,ids))+'</div>'
def total(ids):return euro(sum(items[i][4] for i in ids))
def anchor(name):return name.lower().replace(' ','-')
def choose(i,text,k=0):
 return f'<label>{text}<select data-item="{i}">'+''.join(f'<option value="{n}"{" selected" if n==k else ""}>{v}</option>' for n,v in enumerate(variants[i]))+'</select></label>'
def pack(g):
 name,desc,ids=g
 fields=''.join(choose(i,items[i][0]) if i in variants else f'<p data-item="{i}">{items[i][0]}. {items[i][5]}</p>' for i in ids)
 return f'<form class="pack" id="{anchor(name)}" onsubmit="addPack(this);return false">{group(ids)}<h3>{name}</h3><p>{desc}</p><div>{fields}</div><button class="cta">Añadir el conjunto · {total(ids)}</button><p role="status"></p></form>'
def third(j):
 return f'<div class="third"><div class="pic">{garden(j)}{shown(5,scented((30,28)),first)}</div>{choose(5,f"Ámbar {j+1}",j)}</div>'

marks=['bruma-de-vainilla','canela-naranja-vainilla','corazon','gota','cabana-en-el-bosque']
waxlist='<section class="shelf"><h2>Todas las fragancias. <span>Para tus wax melts.</span></h2><p class="lead">Elige las tuyas en la ficha de <a href="/wax-melts/ceras-aromaticas/">Caja Pétalos</a>.</p><div class="waxes">'+''.join(f'<div>{di.icon(m)}<h3>{g}</h3><ul>{"".join(f"<li>{esc(n,False)}</li>" for n in names)}</ul></div>' for m,(g,names) in zip(marks,wax_scents))+'</div></section>'
helptext="""<article class="reading"><h1>Ayuda y contacto</h1>
<p class="lead">Prepara tu cesta y envíanos el pedido por WhatsApp. En la web no se realizan cobros. Te confirmamos la disponibilidad, el envío y el importe final antes de preparar nada.</p>
<a class="cta" href="https://wa.me/34614432264">Escribir por WhatsApp</a>
<h2>¿Cómo hago un pedido?</h2><p>En la cesta, pulsa «Pedir por WhatsApp» y envía el mensaje que aparece escrito. Si prefieres Instagram, copia el resumen y pégalo en un mensaje a <a href="https://www.instagram.com/zagara_esencias/">@zagara_esencias</a>. Rellena tu nombre y apellidos, tu email, la dirección con su código postal y para cuándo lo necesitas. No incluyas datos de pago.</p>
<h2>¿Cómo se paga?</h2><p>No pagas en la web. Cuando te confirmamos el pedido, PAGO por WhatsApp.</p>
<h2>Materiales y cuidados</h2><p>Las velas en recipiente llevan cera blanca sin teñir. Consulta la composición y las instrucciones específicas de cada pieza. Coloca la vela sobre una base estable y resistente al calor, lejos de objetos inflamables, niños y animales. Nunca la dejes encendida sin vigilancia.</p>
<div class="rows"><a href="/terminos/">Términos, envíos y devoluciones</a><a href="/privacidad/">Privacidad</a></div></article>""".replace('PAGO',payment)

# Waiting for the owner, and never to be made up. Who sells (name, NIF, address and email) goes at the top of both pages.
# The terms also have to say whether the prices include VAT, and the line about the moulded candles may change.
terms="""<article class="reading"><h1>Términos y condiciones</h1>
<p class="lead">En la web no se realizan cobros. Te confirmamos la disponibilidad, el envío y el importe final antes de preparar nada.</p>
<h2>Disponibilidad, preparación y envío</h2><p>Enviamos dentro de la península. El envío es gratis si el subtotal tras los descuentos supera los 50 €. Hasta 50 € inclusive, COSTE. CUANDO Máximo 10 unidades de cada vela por pedido.</p>
<h2>Pago</h2><p>No pagas en la web. Cuando te confirmamos el pedido y su importe final, PAGO por WhatsApp.</p>
<h2>Cambios, devoluciones y roturas</h2><p>Tienes 14 días naturales desde que recibes el pedido para pedir la devolución por WhatsApp. Envíanos las piezas sin usar en los 14 días siguientes. El envío de la devolución lo paga el cliente.</p><p>Te devolvemos el importe en un máximo de 14 días desde tu aviso.</p><p>No aceptamos devoluciones de las velas de molde (las figuras decorativas, sin vaso) ni de las piezas hechas a medida. Si algo llega roto o equivocado, mándanos una foto por WhatsApp y lo solucionamos.</p>
<div class="rows"><a href="/privacidad/">Privacidad</a><a href="/ayuda/">Ayuda y contacto</a></div></article>""".replace('PAGO',payment).replace('COSTE','cuesta '+delivery if delivery else 'el coste depende del destino').replace('CUANDO',f'Llega {arrival}. Consulta la disponibilidad.' if arrival else 'Consulta la disponibilidad y el plazo de elaboración.')
privacy="""<article class="reading"><h1>Privacidad</h1>
<p class="lead">Zagara usa tus datos solo para tu pedido, o para avisarte si nos lo pides. Puedes pedir verlos, corregirlos o borrarlos.</p>
<h2>Qué datos usamos</h2><p>Zagara Esencias usa tu nombre y apellidos, teléfono, email, dirección y la fecha que nos des solo para preparar, enviar y atender tu pedido. La base legal es el contrato de compra, y sin esos datos no podemos cumplirlo.</p><p>Si nos pides que te avisemos cuando vuelva una pieza, usamos tu teléfono solo para ese aviso, porque nos lo has pedido. Lo borramos después de avisarte, o cuando nos digas que ya no te interesa.</p>
<h2>Con quién los compartimos</h2><p>Solo los compartimos con la empresa de transporte, o si la ley nos obliga. Los guardamos mientras dure el pedido y el tiempo que exija la ley. El mensaje nos llega por WhatsApp o Instagram, que aplican sus propias condiciones.</p>
<h2>Tus derechos</h2><p><a href="https://wa.me/34614432264">Escríbenos por WhatsApp</a> para ver, corregir, borrar o llevarte tus datos, o para limitar su uso u oponerte. También puedes reclamar ante la <a href="https://www.aepd.es/">Agencia Española de Protección de Datos</a>.</p>
<h2>Visitas</h2><p>Contamos las visitas con Umami, sin cookies. Vemos qué páginas se abren, desde qué país y tipo de dispositivo, y cuántas piezas se añaden a la cesta o se piden. Umami usa tu dirección IP y los datos de tu navegador para distinguir unas visitas de otras, con un código que cambia cada día, y para calcular el lugar aproximado. No guarda la IP en esas estadísticas. No le enviamos tu nombre, teléfono, email, dirección, fecha, número de pedido ni importe.</p>
<h2>Cookies y alojamiento</h2><p>Esta web no usa cookies. La cesta y lo que escribes en ella se quedan en tu navegador hasta que la vacías. Si la guardas en un enlace, el enlace lleva solo las piezas, nunca tus datos. Cloudflare, donde está alojada la web, registra la dirección IP de las visitas por seguridad.</p>
<div class="rows"><a href="/terminos/">Términos y condiciones</a><a href="/ayuda/">Ayuda y contacto</a></div></article>"""
