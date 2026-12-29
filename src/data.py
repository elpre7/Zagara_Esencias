# Prices in cents are indicative. No stock or sales feed is connected.
items=[
('Rosa de Azahar','vela-rosas-artesanal','Vela artesanal de rosas sin perfume','rose garden IMG_6148 azahar',1390,'Sin fragancia','Una esfera de pequeñas rosas en tono marfil. La luz lateral dibuja una sombra bajo cada pétalo.','¿Tiene aroma a azahar?','El nombre recuerda a la flor que inspira la marca. Esta vela se elabora sin perfume, para que puedas llevarla a la mesa. Si buscas ese aroma, elige la fragancia Zagara en una vela de vaso.'),
('Remolino de Seda','vela-espiral','Vela decorativa en espiral','twirl',490,'Sin fragancia','Un pliegue continuo sube desde la base hasta la mecha. Vista de perfil, la misma vela cambia de forma al girarla.','¿Cómo combinarla?','Prueba con dos piezas, una a cada lado de un centro bajo. Gira cada espiral en una dirección distinta.'),
('Nudo Eterno','vela-nudo-decorativa','Vela nudo decorativa sin aroma','IMG_2575 IMG_2585 IMG_6011 knot',590,'Sin fragancia','Una cinta de cera se entrelaza en un nudo redondeado. En crema se funde con el lino natural. En verde agua destaca sobre madera clara.','¿Cómo puedo comparar los colores?','Selecciona el tono para ver la vela sobre musgo. La foto con la caja es una idea de presentación.'),
('Esencia','vela-vaso-cristal','Vela aromática en vaso de cristal de 70 ml','IMG_5749 IMG_6142 IMG_5746',550,'Vaso de 70 ml','Cera blanca en un vaso transparente con el sello de Zagara. El cristal deja entrar los colores del cielo al caer la tarde.','¿Qué indican los 70 ml?','La capacidad del vaso. El peso de la cera se mide por separado. Puedes elegir entre quince fragancias.'),
('Joyero de Cristal','vela-joyero-cristal','Vela aromática en joyero de cristal','IMG_6140',950,'Cristal estriado con tapa','El dibujo del joyero continúa desde la base hasta el pequeño remate de la tapa. Sus estrías proyectan reflejos sobre el tocador.','¿Qué fragancia elegir para regalar?','Si le gustan las flores, empieza por Giardino Bianco. Para un aroma de invierno, mira Canela, naranja y vainilla.'),
('Ámbar','vela-aromatica-ambar','Vela aromática en tarro ámbar de 100 ml','amber IMG_6147',690,'Tarro de 100 ml con tapa dorada','La luz atraviesa el vidrio ámbar y deja un reflejo cálido en la mesa. La cera del interior es blanca.','¿Qué incluye la referencia?','El tarro ámbar con su tapa. La rosa y las perlas de una de las fotos son una idea de combinación.'),
('Cuatro Perlas','vela-burbujas','Vela de burbujas para decorar la mesa','IMG_5913',290,'Una vela de 4 perlas juntas','Una sola vela, como 4 perlas juntas. En la foto hay tres velas y el precio es de una.','¿Cómo queda en una mesa pequeña?','Su silueta baja permite mantener despejada la vista. Una vela junto al nombre de cada invitado sirve como detalle personal.'),
('Jardín de Rosas','vela-cilindrica-rosas','Vela ovalada con rosas en relieve','IMG_5991 dusk',790,'Sin fragancia','Pequeñas flores recorren los laterales de esta vela. La imagen muestra cómo se iluminan los pétalos superiores al encenderla.','¿Es la misma pieza que Rosa de Azahar?','Esta vela tiene paredes rectas y una parte superior plana. Rosa de Azahar tiene forma de ramo redondeado.'),
('Árbol de los Deseos','velas-abeto-plisado','Velas de abeto plisado para Navidad','IMG_6209 IMG_6123',490,'Dos tamaños','Cada rama termina en un pliegue de cera marfil. Juntos, los dos tamaños forman un pequeño paisaje de invierno.','¿Se venden en pareja?','Las fotos muestran cómo quedan juntos. El precio es por unidad, así que puedes elegir el tamaño pequeño, el grande o uno de cada.'),
('Caja Pétalos','ceras-aromaticas','Wax melts artesanales para quemador','escena-caja petals F9F6B318 melting',990,'Caja de 100 g con 4 fragancias','Corazones, aros y nubes de cera para perfumar la casa con un quemador. Elige las cuatro fragancias de tu caja.','¿Qué formas vienen en la caja?','Caja Pétalos lleva 100 g de cera con 4 fragancias. Las fotos muestran ejemplos de distintas tandas. Consulta las formas de la selección actual.')]
variants={2:['Crema','Verde agua'],8:['Pequeño','Grande']}
# Price per option, in cents, when it changes with the variant.
option_prices={8:[490,790]}
cats=[
('velas-decorativas','Velas decorativas artesanales','Elige la forma que mejor encaje en tu mesa. Las rosas crean volumen, los nudos aportan color y las espirales dan movimiento.',[0,2,1,6,7,8]),
('velas-aromaticas','Velas aromáticas en recipiente','Compara el vaso transparente de 70 ml, el tarro ámbar de 100 ml y el joyero de cristal. Dentro de cada ficha encontrarás sus combinaciones de aromas.',[3,5,4]),
('wax-melts','Wax melts y ceras aromáticas','Para descubrir una fragancia sin elegir un nuevo vaso cada vez. Elige las cuatro fragancias de tu caja de cera perfumada para quemador.',[9]),
('velas-sin-aroma','Velas sin aroma para la mesa','Para una comida en la que quieres que destaquen los aromas de los platos. Nuestras velas de molde se elaboran sin perfume.',[0,2,7,1,6,8]),
('regalos','Velas artesanales para regalar','Si desconoces sus aromas favoritos, escoge una vela sin perfume. Si conoces sus gustos, combina un recipiente con una fragancia.',[4,0,2,5,9,7,3]),
('navidad','Velas de Navidad para la mesa','Alterna espirales y abetos plisados o combina el marfil de las perlas con una pieza verde. Para la cena, descubre también la selección sin aroma.',[8,1,6,2]),
('bodas-y-eventos','Velas para bodas y celebraciones','¿Un detalle por invitado o una composición por mesa? Para consultar una propuesta indica la fecha, la cantidad, el destino y el color. Confirma los plazos antes de reservar.',[2,0,3,6])]
# slug, name, family, description. The basket of each customer keeps the place of its scent in this list, so the new ones go at the end.
scents=[('bruma-de-vainilla','Bruma de vainilla','Floral','La suavidad floral de la fresia se une a la calidez de la vainilla, con el toque elegante de Alpine Glam.'),
('rocio-silvestre','Rocío silvestre','Verde','La frescura del lino blanco se combina con el aroma natural de la hierba recién cortada.'),
('lavanda-y-vainilla','Lavanda y vainilla','Suave','La lavanda aporta la nota herbal y la vainilla redondea el conjunto. Una combinación para quienes prefieren una flor con fondo dulce.'),
('canela-naranja-vainilla','Canela, naranja y vainilla','Especiado','La piel de naranja recién cortada se mezcla con la canela. La vainilla deja un fondo dulce, como el de una cocina en invierno.'),
('lavanda-especiada','Lavanda especiada','Herbal','La delicadeza de la lavanda se une a la calidez de la canela, con un sutil toque de naranja.'),
('cabana-en-el-bosque','Cabaña en el bosque','Amaderado','Suave y delicada. Las naranjas y las especias se combinan con cedro, jazmín y sándalo.'),
('naranja-y-canela','Naranja y canela','Especiado','La fruta y la especia, sin nada más. La naranja aporta la viveza y la canela, el punto cálido.'),
('bosque-nevado','Bosque nevado','Fresco','El frescor del eucalipto se une a la madera del cedro y a la limpieza del lino blanco. Un paseo por el bosque en invierno.'),
('brisa-silvestre','Brisa silvestre','Afrutado','Los frutos del bosque se suavizan con los polvos de bebé y la frescura del lino blanco. Afrutada, limpia y delicada.'),
('zagara','Zagara','De azahar','La flor de azahar, la que da nombre a la marca. En Sicilia llaman zàgara a la flor del naranjo y del limonero.'),
('giardino-bianco','Giardino Bianco','Floral','Jardín Blanco. Azahar, fresia y jazmín andaluz, como un ramo de flores claras recién cortadas.'),
('brezza-di-sicilia','Brezza di Sicilia','Marino','Brisa de Sicilia. La brisa marina se mezcla con la madera del cedro y la flor de azahar, como un paseo junto al mar.'),
('bucato-al-sole','Bucato al sole','Limpio','Sábanas al Sol. Lino blanco, azahar y polvos de bebé, el olor de la ropa limpia recién tendida.'),
('frutti-di-seta','Frutti di Seta','Afrutado','Frutos de Seda. Los frutos del bosque se envuelven en polvos de bebé y fresia. Afrutada, suave y con un toque floral.'),
('legni-d-oro','Legni d’Oro','Amaderado','Maderas de Oro. La calidez del ámbar y el sándalo se une al cedro, con la flor del jazmín andaluz.')]
new=range(6,15) # The ones marked as new in the last catalogue
# The fragrances of the wax melts are others, each one on its own
wax_scents=[('Florales',['Lavanda','Fresia','Orquídea','Flor de tiaré','Talco floral','Jazmín y sándalo','Rosas']),
('Frutales',['Frutos del bosque','Black Cherry','Fresa ácida','Sandía','Melon Fresh','Melocotón']),
('Dulces y gourmand',['Vainilla','Black Vanilla','Salted Caramel',"Santa's Cookies",'Gominolas','Candy Cane','Apple Cake','Brownie','Candy']),
('Frescas y limpias',['Eucalipto','Hierba cortada','White Lino','Sea Breeze','Alpine Glam']),
('Amaderadas y especiadas',['Cedarwood','Orange Cinnamon','Orange & Spices','Hoguera de otoño','Winter Essence','Navideña'])]
# Every jar candle comes in all the scents
jars=[3,5,4]
for i in jars:variants[i]=[s[1] for s in scents]
# Where the piece sits in each photo, for the frames that crop it. The rest stay centred.
focus={'twirl':'50% 98%','amber':'50% 86%','field':'78% 50%','IMG_5746':'50% 92%','IMG_5749':'50% 62%','IMG_5991':'50% 74%','IMG_6123':'50% 74%','IMG_6011':'50% 95%','IMG_6148':'50% 60%','garden':'50% 40%'}
# title, slug, cover, related products, introduction and two sections
posts=[
('Qué son los wax melts y cómo se usan','como-usar-wax-melts','E5B61CDB',[9,5],'Un wax melt es una pieza de cera perfumada sin mecha. No se enciende: se funde con el calor de un quemador y así libera su aroma.','Cómo se usan, paso a paso','Coloca una o dos piezas en el platillo del quemador, sin llenarlo. Si funciona con una vela pequeña, enciéndela debajo. Si es eléctrico, conéctalo. En cuanto la cera se funda empezarás a notar la fragancia. Al terminar, apaga el quemador y deja que la cera se endurezca antes de tocarlo. Puedes volver a fundir la misma cera hasta que deje de oler.','Lo que conviene evitar','No pongas la cera directamente sobre una llama ni le añadas agua. No dejes el quemador encendido sin vigilancia y mantén las piezas fuera del alcance de niños y mascotas: por su forma y su olor pueden parecer golosinas.'),
('Cera de soja y parafina, ¿en qué se diferencian?','soja-o-parafina','IMG_6142',[3,5],'La cera de soja se obtiene del aceite de las semillas de soja. La parafina procede del refino del petróleo. En Zagara trabajamos con cera de soja, y aquí te contamos en qué fijarte al comparar.','Cómo leer una etiqueta','«Con soja» no significa «solo soja»: muchas velas llevan una mezcla. Si te importa la composición, pregunta qué porcentaje tiene y si lleva otras ceras o aditivos. El color blanco no sirve de pista, porque las dos pueden serlo.','Qué influye en la duración','La cantidad de cera, el grosor de la mecha y la forma del recipiente. Por eso los mililitros engañan: indican lo que cabe en el vaso, no la cera que lleva. Para comparar dos velas, mira el peso neto en gramos.'),
('Cómo elegir una vela aromática para cada estancia','elegir-vela-aromatica','IMG_5749',[3,4,5],'No hay un aroma perfecto para toda la casa. Piensa en qué momento vas a encender la vela y qué quieres sentir al entrar en la habitación.','Para el salón','Si te gusta el olor a repostería, prueba Canela, naranja y vainilla. Si prefieres un fondo de madera, elige Cabaña en el bosque. Las dos comparten la naranja y las especias, pero la primera es más dulce.','Para el dormitorio, el baño y el comedor','En el dormitorio encaja Lavanda y vainilla, suave y dulce. En el baño, Rocío silvestre recuerda a ropa limpia y hierba recién cortada. En el comedor, deja que huela la comida: usa velas sin aroma en la mesa y guarda la perfumada para la sobremesa.'),
('Cómo vestir una mesa con velas sin aroma','mesa-velas-sin-aroma','IMG_2575',[2,0],'En la mesa, una vela perfumada compite con la comida. Una vela sin aroma acompaña sin estorbar, y su forma hace de centro de mesa.','Elige según la vajilla','Sobre platos lisos lucen las piezas con relieve, como Rosa de Azahar. Si la vajilla ya tiene dibujo, un Nudo Eterno en crema equilibra el conjunto. Siéntate antes de decidir el sitio: tienes que ver a quien está enfrente y poder pasar una fuente sin mover nada.','Como detalle para los invitados','Pon una vela apagada en cada puesto para que se la lleven a casa. Si vas a encenderlas, usa un plato resistente al calor debajo y aléjalas de servilletas y flores.'),
('Qué significa Zàgara en Sicilia','significado-zagara','field',[0,7],'En Sicilia, la palabra zàgara nombra la flor de los cítricos, sobre todo el azahar del naranjo y del limonero. Viene del árabe zahr, que significa «flor».','Por qué elegí este nombre','Cuando pienso en la isla recuerdo el mar, las callejuelas y ese aroma que cambia al doblar una esquina. Elegí Zagara para conservar ese recuerdo en el taller.','Una flor también en la forma','El nombre no significa que todas las velas huelan a azahar. Rosa de Azahar, por ejemplo, evoca la flor con el relieve de sus pétalos y se elabora sin fragancia. Si buscas ese aroma, elige la fragancia Zagara en una vela de vaso.'),
('Cómo cuidar una vela artesanal','cuidados-velas','IMG_5991',[0,4],'Con unos pocos gestos, una vela arde mejor, ensucia menos y es más segura. Lee siempre su etiqueta y, si es una figura sin vaso, ponla sobre un plato que recoja la cera.','Antes y durante','Recorta la mecha a unos 6 mm con la cera fría: la llama será más estable y soltará menos humo. Si la vela va en vaso, la primera vez espera a que se funda toda la superficie, para que no se forme un hueco en el centro. No la tengas encendida más de cuatro horas seguidas ni la pongas en una corriente de aire.','Al apagarla','Apágala antes de salir o de dormir y espera a que se enfríe para moverla. No uses agua: la cera caliente puede salpicar. Si el vaso tiene una grieta, no vuelvas a encenderla.'),
('Regalos artesanales por menos de 15 €','regalos-menos-de-15-euros','IMG_6011',[2,7,3,5],'Por menos de 15 € puedes regalar dos velas en lugar de una. Estas son dos parejas que combinan bien. Los precios no incluyen el envío.','Dos figuras en marfil · 13,80 €','Un Nudo Eterno en crema y un Jardín de Rosas. Comparten color y se diferencian en el relieve. Como no llevan perfume, aciertas aunque no conozcas sus gustos.','Dos velas con aroma · 12,40 €','Una Esencia de 70 ml y una Ámbar de 100 ml. Puedes elegir la misma fragancia para las dos o una distinta para cada habitación. Si dudas, Lavanda y vainilla es una opción suave.'),
('Velas para una boda mediterránea','velas-boda-mediterranea','garden',[0,2,3],'Una vela puede decorar las mesas o ser el recuerdo que se lleva cada invitado. Decide primero cuál de las dos cosas quieres, porque cambia el número de piezas y el presupuesto.','Haz una prueba con una mesa','Monta un puesto completo con plato, copa, servilleta y una vela apagada, y hazle una foto. Repite con otro color. Así verás si prefieres el contraste del verde agua o la suavidad del crema.','Qué necesitamos para darte un precio','La fecha, el lugar de entrega, cuántas piezas, qué modelo y color, y si las quieres con envoltorio. Si vais a encenderlas, pregunta antes si el sitio de la celebración permite velas con llama.'),
('El aroma del azahar y los recuerdos de Sicilia','azahar-sicilia','IMG_5746',[3,5],'Antes de ver el árbol, a veces ya se percibe la flor. Esa pequeña distancia entre el perfume y su origen es uno de los recuerdos que asocio a Sicilia.','La flor y la fruta no huelen igual','El azahar es la flor blanca del naranjo, con un olor dulce y delicado. La piel de naranja recién cortada es más viva y cítrica. Vienen del mismo árbol y evocan cosas distintas.','Qué vela elegir','Si buscas el azahar, elige Zagara: es la flor, sin nada más. En Giardino Bianco la acompañan la fresia y el jazmín andaluz. Si prefieres la fruta, Canela, naranja y vainilla tiene el olor de la piel recién cortada. Las tres están disponibles en vaso, en tarro ámbar y en joyero de cristal.'),
('Cómo combinar velas decorativas','combinar-velas-decorativas','twirl',[1,2,0],'Para que un grupo de velas quede bien, basta con que compartan algo: el color o la forma. Elige una pieza protagonista y deja que las demás la acompañen.','Mismo color, formas distintas','Junta un Remolino de Seda con un Nudo Eterno en crema y una Rosa de Azahar. El tono claro las une y cada relieve se ve distinto. Tres piezas suelen quedar mejor que dos, con un poco de espacio entre ellas.','Misma forma, colores distintos','En una balda larga, prueba dos Nudos Eternos, uno en crema y otro en verde agua. Mira el resultado desde la puerta: si una vela se pierde contra la pared, ponla delante de algo más oscuro o cámbiala de sitio.'),
('Una mesa de Navidad en marfil y verde','mesa-navidad','IMG_6123',[8,2,6],'Dos abetos de distinta altura ya parecen un pequeño bosque. Con ellos y un toque de verde tienes una mesa de Navidad sencilla, sin llenarla de adornos.','Cómo montarla','Coloca un Árbol de los Deseos grande y otro pequeño a un lado del centro. Añade un Nudo Eterno verde agua para dar color y una vela Cuatro Perlas en marfil para repetir el tono de los abetos. Deja libre el espacio para las fuentes.','Un detalle para llevar a casa','Pon una vela pequeña junto a la tarjeta con el nombre de cada invitado. Decora la mesa y es un recuerdo de la cena. Las figuras se elaboran sin perfume, así que no se mezclan con el olor de la comida.'),
('Del molde a la mesa en el taller de Zagara','como-hacemos-velas','IMG_6148',[0,2,7],'Cada vela empieza por el molde. En Rosa de Azahar hay que conservar el borde de cada pétalo. En Nudo Eterno, los cruces de la cinta.','Una pieza cada vez','Preparamos el molde, centramos la mecha y vertemos la cera. Después toca esperar a que se enfríe. El tiempo cambia con el tamaño de la pieza y la temperatura del taller, y no conviene tener prisa: si se desmolda antes de tiempo, se pierde el detalle.','La última mirada','Al sacar la vela revisamos los bordes, la base y la mecha. La miramos con luz lateral, que es la que mejor muestra el relieve. Como se hacen a mano, puede haber pequeñas diferencias entre una pieza y otra.')]
summaries=[
'Descubre qué son los wax melts, cómo se usan paso a paso en un quemador y qué conviene evitar para disfrutar de su aroma con seguridad.',
'Compara el origen de la cera de soja y la parafina. Aprende a leer una etiqueta y a distinguir el peso de la cera de la capacidad del vaso.',
'Qué vela aromática elegir para el salón, el dormitorio, el baño o el comedor, y cuándo es mejor usar una vela sin perfume.',
'Ideas para decorar la mesa con velas sin perfume, combinar nudos y rosas con la vajilla y mantener espacio para servir.',
'Conoce el origen siciliano del nombre Zagara, su relación con la flor del naranjo y el recuerdo de la isla que inspiró la marca.',
'Cómo recortar la mecha, qué hacer la primera vez que enciendes una vela en vaso y cómo apagarla con cuidado.',
'Dos combinaciones de velas artesanales por menos de 15 € antes de envío. Compara una pareja de figuras sin aroma y dos formatos perfumados.',
'Organiza los detalles para invitados de una boda mediterránea. Compara colores, calcula piezas y prepara tu consulta al taller.',
'Descubre la diferencia entre el aroma del azahar y el de la piel de naranja en este recorrido por los recuerdos de Sicilia.',
'Combina velas decorativas por color o por forma. Dos ideas con espirales, rosas y nudos en crema o verde agua para decorar una balda.',
'Ideas para una mesa navideña en verde y marfil con abetos de cera, velas de perlas y pequeños detalles para los invitados.',
'Entra en el taller de Zagara y descubre el proceso de moldeado, enfriado y revisión de los pétalos y los nudos de cera.']

items.append(('Scopri Zagara','scopri-zagara','Kit de seis aromas en wax melts','E5B61CDB F9F6B318',0,'6 muestras de 5 g · 30 g',
 'Muy pronto podrás probar en casa seis de nuestras fragancias para wax melts, con una muestra de cada una. Necesitas un quemador, que se vende aparte.',
 '¿Cuándo estará disponible?','Lo estamos preparando. Escríbenos por WhatsApp si quieres que te avisemos.'))
cats[2][3].append(10)
burners=[
 ('Casita Santorini','santorini',1490,
  'Una casita blanca con cúpula azul, como las de las islas griegas. Tiene ventanas pequeñas y un arco en la base'),('Pila de libros pastel','libros-pastel',2290,
  'Una pila de libros en blanco, verde menta y rosa, con títulos en los lomos y estrellas caladas por detrás. Para una estantería o un rincón de lectura'),
 ('Calabaza floral','calabaza-floral',1790,
  'Una calabaza de tono cálido cubierta de margaritas blancas, con su tallo en la tapa. Pensada para el otoño, pero alegre todo el año'),('Buzón Cupido','buzon-cupido',1590,
  'Un buzón rosa con lazo, matasellos y un sello de Cupido en el frente. Un detalle para San Valentín o para alguien que guarda cartas'),
 ('Taza de café','taza-cafe',1690,
  'Una taza acanalada en tono caramelo con el borde claro. Queda bien junto a la cafetera o en la mesa del desayuno'),('Buzón Polo Norte','polo-norte',1590,
  'Un buzón azul con copos de nieve en relieve y el letrero «North Pole Mail». Para la carta a los Reyes y las tardes de invierno'),
 ('Tarro de mermelada de uva','mermelada-uva',1790,
  'Un tarro violeta con una uva sonriente en la etiqueta y una tapa decorada. El más divertido para la cocina'),('Blanco sencillo','blanco',990,
  'Un modelo blanco de líneas suaves, con orificios redondos y sin dibujos. El más discreto y el de menor precio'),
 ('Abejas y flores','abejas-flores',1390,
  'Un cilindro blanco con abejas y flores caladas. Un diseño sencillo que recuerda al campo'),('Casita gallinero','gallinero',1390,
  'Una casita color crema con tablas en relieve, tejado rosado, un corazón calado y el cartel «The Hen House». Para una cocina de estilo rústico'),
 ('Vaso Pumpkin Spice Latte','pumpkin-spice',1490,
  'Un vaso de café de otoño con calabazas en la etiqueta y una tapa que imita la nata montada. Para quien espera septiembre todo el año'),('Corazón escultórico','corazon',1490,
  'Un corazón abierto de líneas curvas en blanco, que deja ver el centro. Una pieza moderna para el salón o el dormitorio')]
for name,slug,p,d in burners:
 # Its other sides and, the last one, with the waxes
 views=[f'quemador-{slug}-2']+[f'quemador-{slug}-3']*(slug!='blanco')+['quemador-'+slug]
 items.append((name,slug,'Quemador para wax melts · '+name,' '.join(views),p,'Quemador para cera aromática',
  d+'. Las ceras se eligen aparte. Consulta las medidas antes de elegirlo.',
  '¿Qué incluye?','El precio corresponde al quemador. Las ceras y los accesorios de la fotografía no están incluidos. Sigue las instrucciones del fabricante para este modelo.'))
# Buying: what is not decided stays empty, and then the shop says that it is told by WhatsApp. Never to be made up.
delivery='' # What sending costs up to 50 €, such as '4,90 €'
arrival='' # When it arrives, such as 'en 3 a 5 días laborables'
payment='acordamos contigo la forma de pago' # No closed list for now: any way that suits both. A phrase with its verb
# Units left, by slug. Products that are not here have no limit. To restock, delete the entry.
stock={'santorini':0,'blanco':0,'abejas-flores':0,'polo-norte':1,'buzon-cupido':1,'taza-cafe':1,'corazon':1,'calabaza-floral':2,'libros-pastel':3}
cats.append(('quemadores','Quemadores para wax melts','De una casita de cúpula azul a un tarro de mermelada. Elige un quemador y combínalo con tus aromas favoritos. Las ceras se venden aparte.',list(range(11,len(items)))))
# Cut-out photo of each piece, with its width as a percentage of the picture and how much it moves up or down.
looks=[('rosa',74,0),('remolino',54,-2),('nudo',56,-6),('esencia',56,0),('joyero',84,0),('ambar',56,0),('perlas',86,0),('jardin',56,-3),('abeto',72,0),('caja',76,0),('ceras',74,0)]
for (_,slug,*_),w in zip(burners,[58,65,64,55,72,54,60,59,54,61,49,65]):
 looks.append(('quemador-'+slug,w,0))
# Colour of the wax in each option of the knot
swatches=['#f1dfb0','#6cbfa8']
gifts=[
 ('Piccolo Pensiero','Un detalle de agradecimiento',[3]),
 ('Dolce Momento','Para estrenar casa con dos aromas',[3,5]),
 ('Giardino di Zagara','Para una cena, dos figuras sin perfume',[0,7]),
 ('Sicilia','Para combinar luz, aroma y color',[3,5,4])]
# Below each piece: what goes with it and what looks like it, by number. The first two of each list that are not sold out.
burning=[20,12,13,22,17,21,15] # Burners for whoever looks at the waxes
goes={0:[2,7],1:[2,0],2:[0,1],3:[2,7],4:[0,2],5:[2,0],6:[2,0],7:[0,2],8:[2,6],9:burning,10:burning}|{i:[9,10] for i in range(11,23)}
alike={0:[1,6],1:[7,6],2:[7,6],3:[5,4],4:[3,5],5:[3,4],6:[1,7],7:[1,6],8:[1,0],9:[5,10],10:[9,5],
 11:[20,13,22],12:[17,15,20],13:[21,20,15],14:[22,16,20],15:[21,12,17],16:[14,20,22],17:[12,15,13],18:[22,20,15],19:[13,20,22],20:[13,12,17],21:[15,13,17],22:[20,14,15]}
tips={
0:('Cuatro aromas para comparar','La Caja Pétalos te permite escoger cuatro fragancias. Dedica una tarde a cada una y anota qué percibes primero y qué aroma elegirías para repetir.','/quemadores/','Ver los quemadores'),
1:('Desde mi taller','En invierno observo cómo se enfría la cera en el vaso. Compruebo la superficie a la mañana siguiente y reviso que la mecha siga centrada. Cada formato necesita su propia prueba.','/ayuda/','Preguntas sobre materiales'),
2:('Dos formas de entender la lavanda','Si lo que te gusta es el olor de la planta, empieza por Lavanda especiada. Si te recuerda a un postre y buscas ese punto cremoso, compara con Lavanda y vainilla. Para probar ambas en casa, elige dos Esencia de 70 ml, una de cada.','/fragancias/','Comparar todos los aromas'),
3:('Una mesa para cuatro','Prueba con un nudo crema en cada extremo y una Rosa de Azahar en el centro. Mira el conjunto desde la silla para comprobar que puedes ver a la persona de enfrente.','/velas-sin-aroma/','Ver las piezas sin perfume'),
4:('El nombre y la fragancia','La flor de azahar da nombre a la marca. Para saber cómo huele cada pieza, consulta sus notas, porque el nombre de la forma también puede evocar una flor. Rosa de Azahar, por ejemplo, se elabora sin perfume.','/#origen','Volver al origen de Zagara'),
5:('Antes de volver a encenderla','Espera a que la cera se enfríe. Retira los restos sueltos y revisa el recipiente. Si ves una grieta en el cristal, deja de usarlo. Sigue las indicaciones de la etiqueta de cada vela.','/ayuda/','Consultar los cuidados'),
7:('Un mensaje para pedir presupuesto','«Nos casamos el día ___ en ___. Buscamos ___ detalles, uno por pareja, en color ___. ¿Podéis confirmar una muestra, el coste con presentación y la fecha de entrega?» Si eliges una pieza por mesa, cuenta las mesas en vez de los invitados.','/bodas-y-eventos/','Ver detalles para invitados')}
