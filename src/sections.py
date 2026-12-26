from data import *

def keywords(i):
 groups=['decorativa decorativas figuras escultóricas','aromática aromáticas perfumadas tarros recipientes','ceras aromáticas perfumadas wax melts','sin olor sin aroma sin perfume sin fragancia','regalo regalos regalar','navidad navideñas','boda bodas eventos invitados detalles','quemadores difusor']
 tags=['vela velas' if i<11 else '']
 tags.extend(groups[j] for j,c in enumerate(cats) if i in c[3])
 if i in [0,1,4,5,6,7,10,20,21,24]:tags.append('blanco blanca blancos blancas marfil')
 if i in [2,4]:tags.append('verde verdes')
 if i in [0,9,15,21]:tags.append('flor flores')
 if i==12:tags.extend(['muestras kit descubrimiento regalo seis olores',*(s[1] for s in scents)])
 if i==11:tags.extend(n for _,names in wax_scents for n in names)
 return ' '.join(tags)

def pack(name,desc,ids):
 trio=ids==[7,7,7]
 html=f'<form class="pack" onsubmit="addPack(this);return false"><h3>{name}</h3><p>{desc}</p>'
 for j,i in enumerate(ids):
  label=(f'Ámbar {j+1}' if trio else items[i][0])
  if i in variants:
   html+=f'<label>{label}<select data-item="{i}">'+''.join(f'<option value="{k}"'+(' selected' if trio and j==k else '')+f'>{v}</option>' for k,v in enumerate(variants[i]))+'</select></label>'
  else:html+=f'<p data-item="{i}">{label} · {items[i][5]}</p>'
 total='17,60' if trio else ('%.2f'%(sum(items[i][4] for i in ids)/100)).replace('.',',')
 return html+f'<button class="cta">Añadir el conjunto · {total} €</button><p role="status"></p></form>'

promos="""<div class="offers">
<a href="/wax-melts/scopri-zagara/"><small>Scopri Zagara</small><h3>Seis aromas en casa</h3>Prueba seis muestras de cera para quemador por 6,90 €.</a>
<a href="/tre-essenze/"><small>Tre Essenze</small><h3>Tres ámbar a tu gusto</h3>Elige tres fragancias por 17,60 €. Puedes repetir tu favorita.</a></div>"""
waxlist='<section class="collection"><h2>Todas las fragancias para wax melts</h2><p>También puedes pedirlos con las seis fragancias de las velas. Indica tus favoritas al consultar.</p><div class="scentlist">'+''.join(f'<div><h3>{g}</h3><p>{" · ".join(names).replace("&","&amp;")}</p></div>' for g,names in wax_scents)+'</div></section>'
giftsection='<section class="collection"><h2>Un regalo para cada ocasión</h2><p>Elige las piezas y añade tu dedicatoria en la cesta. Los importes corresponden a las velas. Presentación y envío por confirmar.</p><div class="offers">'+''.join(pack(*g) for g in gifts)+'</div></section>'
helptext="""<article class="reading"><h1>Ayuda y contacto</h1>
<p>Estás en la tienda de prueba de Zagara. Puedes preparar una cesta y copiar el resumen. No se envían pedidos ni se realizan cobros.</p>
<h2>¿Cómo consulto mi selección?</h2><p>Copia el resumen y pégalo en un mensaje a <a class="under" href="https://www.instagram.com/zagara_esencias/">@zagara_esencias</a>. También puedes llamar al <a class="under" href="tel:+34614432264">614 432 264</a>. Indica la localidad y para cuándo lo necesitas. No incluyas datos de pago.</p>
<details open><summary>Disponibilidad, preparación y envío</summary><p>En esta prueba, el envío es gratis si el subtotal tras los descuentos supera los 50 €. Hasta 50 € inclusive, el coste depende del destino. Consulta la disponibilidad y el plazo de elaboración. Si es para un evento, incluye fecha y cantidad.</p></details>
<details><summary>Presentación y regalos</summary><p>Puedes solicitar envoltorio o entrega directa y escribir una dedicatoria. Confirmaremos las opciones y su coste antes del pedido.</p></details>
<details><summary>Cambios, devoluciones y roturas</summary><p>En esta prueba no se formalizan compras. Consulta las <a class="under" href="/aviso-legal/#devoluciones">condiciones de devolución</a>. Para una incidencia con una pieza, escríbenos por Instagram con una foto y la referencia.</p></details>
<details><summary>Materiales y cuidados</summary><p>Las velas en recipiente llevan cera blanca sin teñir. Consulta la composición y las instrucciones específicas de cada pieza. Coloca la vela sobre una base estable y resistente al calor, lejos de objetos inflamables, niños y animales. Nunca la dejes encendida sin vigilancia.</p></details></article>"""
legaltext="""<article class="reading"><h1>Aviso legal y privacidad</h1>
<h2>Quién está detrás</h2><p>Titular: [PENDIENTE: nombre y apellidos]<br>NIF: [PENDIENTE]<br>Dirección: [PENDIENTE]<br>Correo: [PENDIENTE]<br>Teléfono: <a class="under" href="tel:+34614432264">614 432 264</a></p>
<h2>Tus datos</h2><p>Si nos escribes o llamas, el titular usa tus datos solo para responderte y preparar tu pedido. Los conserva el tiempo necesario para atenderte y cumplir las obligaciones legales. No los cede a terceros, salvo a la empresa de transporte si hay un envío o cuando lo exija la ley.</p>
<p>Puedes pedir el acceso, la rectificación, la supresión, la limitación o la portabilidad de tus datos, u oponerte a su uso, en el correo indicado arriba. También puedes reclamar ante la <a class="under" href="https://www.aepd.es/">Agencia Española de Protección de Datos</a>.</p>
<p>Esta web no usa cookies de publicidad ni de análisis. Tu navegador guarda la cesta y la dedicatoria solo en tu dispositivo. Si abres Instagram, se aplican sus condiciones de privacidad.</p>
<h2 id="devoluciones">Devoluciones</h2><p>Si compras a distancia, tienes 14 días naturales desde que recibes el pedido para devolverlo sin dar explicaciones. Avísanos por correo o teléfono dentro de ese plazo. Te devolveremos el importe, incluido el envío estándar inicial. Las piezas personalizadas no admiten esta devolución. Si algo llega roto o defectuoso, escríbenos y lo resolvemos.</p></article>"""
