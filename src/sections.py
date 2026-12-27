from data import *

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

def swatch(s):return f'<i class="swatch" style="background:linear-gradient(135deg,{s[4]})"></i>'
def pack(name,desc,ids,photos=''):
 trio=ids==[5,5,5]
 html=f'<form class="pack" onsubmit="addPack(this);return false">{photos}<h3>{name}</h3><p>{desc}</p>'
 for j,i in enumerate(ids):
  label=(f'Ámbar {j+1}' if trio else items[i][0])
  if i in variants:
   html+=f'<label>{label}<select data-item="{i}">'+''.join(f'<option value="{k}"'+(' selected' if trio and j==k else '')+f'>{v}</option>' for k,v in enumerate(variants[i]))+'</select></label>'
  else:html+=f'<p data-item="{i}">{label} · {items[i][5]}</p>'
 total='17,60' if trio else ('%.2f'%(sum(items[i][4] for i in ids)/100)).replace('.',',')
 return html+f'<button class="cta">Añadir el conjunto · {total} €</button><p role="status"></p></form>'

promos="""<div class="offers">
<a href="/wax-melts/scopri-zagara/"><small>Próximamente · Scopri Zagara</small><h3>Seis aromas en casa</h3>Un kit con seis muestras de cera para quemador.</a>
<a href="/tre-essenze/"><small>Tre Essenze</small><h3>Tres ámbar a tu gusto</h3>Elige tres fragancias por 17,60 €. Puedes repetir tu favorita.</a></div>"""
waxlist='<section class="collection"><h2>Todas las fragancias para wax melts</h2><p>También puedes pedirlos con las seis fragancias de las velas. Elige la tuya en la ficha de <a class="under" href="/wax-melts/ceras-aromaticas/">Caja Pétalos</a>.</p><div class="scentlist">'+''.join(f'<div><h3>{g}</h3><p>{" · ".join(names).replace("&","&amp;")}</p></div>' for g,names in wax_scents)+'</div></section>'
helptext="""<article class="reading"><h1>Ayuda y contacto</h1>
<p>Prepara tu cesta y envíanos el pedido por WhatsApp. En la web no se realizan cobros. Te confirmamos la disponibilidad, el envío y el importe final antes de preparar nada.</p>
<h2>¿Cómo hago un pedido?</h2><p>En la cesta, pulsa «Pedir por WhatsApp» y envía el mensaje que aparece escrito. Si prefieres Instagram, copia el resumen y pégalo en un mensaje a <a class="under" href="https://www.instagram.com/zagara_esencias/">@zagara_esencias</a>. También puedes llamar al <a class="under" href="tel:+34614432264">614 432 264</a>. Rellena tu nombre, la localidad y para cuándo lo necesitas. No incluyas datos de pago.</p>
<details open><summary>Disponibilidad, preparación y envío</summary><p>El envío es gratis si el subtotal tras los descuentos supera los 50 €. Hasta 50 € inclusive, el coste depende del destino. Consulta la disponibilidad y el plazo de elaboración. Si es para un evento, incluye fecha y cantidad.</p></details>
<details><summary>Presentación y regalos</summary><p>Puedes solicitar envoltorio o entrega directa y escribir una dedicatoria. Confirmaremos las opciones y su coste antes del pedido.</p></details>
<details><summary>Cambios, devoluciones y roturas</summary><p>Tienes 14 días naturales desde que recibes el pedido para devolverlo, sin dar explicaciones. Escríbenos por WhatsApp antes de que acabe ese plazo y envíanos las piezas sin usar en los 14 días siguientes. Te devolvemos el importe, incluido el envío estándar que pagaste, en un máximo de 14 días desde tu aviso, aunque podemos esperar a recibir las piezas. El envío de vuelta corre por tu cuenta.</p><p>Las piezas hechas a medida o personalizadas para ti no admiten esta devolución. Si algo llega roto o equivocado, mándanos una foto por WhatsApp y lo solucionamos sin coste para ti.</p></details>
<details><summary>Materiales y cuidados</summary><p>Las velas en recipiente llevan cera blanca sin teñir. Consulta la composición y las instrucciones específicas de cada pieza. Coloca la vela sobre una base estable y resistente al calor, lejos de objetos inflamables, niños y animales. Nunca la dejes encendida sin vigilancia.</p></details>
<details><summary>Privacidad</summary><p>Tu navegador guarda las cantidades, las opciones de regalo, la dedicatoria, tu nombre, la localidad y la fecha en este dispositivo. Al quitar todas las piezas se borran. Puedes borrar los datos del sitio en tu navegador. Copiar el resumen usa el portapapeles. Al pedir por WhatsApp, todos estos datos se incluyen en el mensaje. Si abres WhatsApp o Instagram se aplican sus condiciones de privacidad.</p></details></article>"""
