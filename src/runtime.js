const $=s=>document.querySelector(s),dialog=$('dialog'),panel=$('#panel')
const money=n=>(n/100).toLocaleString('es-ES',{style:'currency',currency:'EUR'})
const hint='<p class="hint">Precios orientativos · Tienda de prueba sin cobros</p>'
const entries=products.flatMap((p,i)=>!p.price?[]:(p.opts.length?p.opts:['']).map((opt,j)=>({name:p.name+(opt?' · '+opt:''),price:i===11&&j===1?1000:p.price,img:i===4&&j===1?'/img/vela-nudo-menta-440.webp':p.image,i,j})))
let basket=entries.map(()=>0),note='',gift=''
function updateCount(){
 $('#count').textContent=basket.reduce((a,b)=>a+b,0)
}
function restore(){
 try{
  const v=JSON.parse(localStorage.getItem('zagara2'))
  if(Array.isArray(v?.b)&&v.b.length<=entries.length&&v.b.every(x=>Number.isInteger(x)&&x>=0&&x<=99)){
   basket=entries.map((_,k)=>v.b[k]||0)
   gift=String(v.g||"")
   note=String(v.n||'').slice(0,200)
  }
 }catch{}
 updateCount()
}
function save(){
 updateCount()
 try{localStorage.setItem('zagara2',JSON.stringify({b:basket,n:note,g:gift}))}catch{}
}
restore()
function track(event){
 try{let m=JSON.parse(sessionStorage.getItem('zg-preview')||'{}');m[event]=(m[event]||0)+1;sessionStorage.setItem('zg-preview',JSON.stringify(m))}catch{}
}
function show(html){panel.innerHTML=html;if(!dialog.open)dialog.showModal();dialog.scrollTop=0;$('.close').focus({preventScroll:true})}
dialog.onclick=e=>{if(e.clientX<dialog.getBoundingClientRect().left&&e.clientX>0)dialog.close()}
function metrics(){
 let m={};try{m=JSON.parse(sessionStorage.getItem('zg-preview')||'{}')}catch{}
 show('<h2>Pruebas de esta pestaña</h2><p>Solo se cuentan acciones en esta sesión. No se envían datos a terceros.</p>'+Object.entries({visitas:'Páginas vistas',fichas:'Fichas vistas',buscar:'Búsquedas abiertas',anadir:'Acciones de añadir',cesta:'Aperturas de cesta',resumen:'Solicitudes de resumen',consulta:'Clics de consulta'}).map(([k,t])=>'<p>'+t+' · '+(m[k]||0)+'</p>').join('')+'<button class="under" onclick="sessionStorage.removeItem(\'zg-preview\');metrics()">Reiniciar contadores</button>')
}
track('visitas')
if(location.hash==='#metricas')metrics()
window.addEventListener('hashchange',()=>{if(location.hash==='#metricas')metrics()})
function clean(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
function results(query){
 const q=clean(query).trim().replace(/sin (olor|fragancia|perfume|aroma)s?/g,'sinperfume')
 const exact=scents.find(s=>clean(s[1]).replaceAll(',', '')===q.replaceAll(',', ''))
 const words=q.replaceAll(',', '').split(/\s+/).filter(w=>!['de','para','con','y','en','un','una'].includes(w))
 const links=[['azahar origen sicilia','/#origen','La flor de azahar y el origen de Zagara'],['regalos regalo regalar','/regalos/','Conjuntos de regalo'],['boda bodas eventos','/bodas-y-eventos/','Bodas y eventos'],['trio tre essenze descuento','/tre-essenze/','Tre Essenze · Trío ámbar'],['fragancias aromas olores','/fragancias/','Guía de fragancias'],...scents.map(s=>[s[1],'/fragancias/'+s[0]+'/',s[1]])]
 let html=q?links.filter(([t])=>words.every(w=>clean(t).includes(w))).map(([,u,l])=>'<a class="line" href="'+u+'">'+l+'</a>').join(''):''
 products.forEach((p,i)=>{
  const terms=clean(p.terms).replace('sin perfume','sinperfume')
  if(!words.every(w=>terms.includes(w)))return
  const notes=words.filter(w=>scents.some(s=>clean(s[1]).split(/[, ]+/).includes(w)))
  const matches=(exact?[exact]:scents).filter(s=>s[4].includes(i)&&notes.every(w=>clean(s[1]).includes(w)))
  if(notes.length&&[5,6,7].includes(i)&&!matches.length)return
  const suffix=notes.length&&matches.length===1?'?aroma='+matches[0][0]:''
  html+='<a href="'+p.url+suffix+'" class="line"><img src="'+p.image+'" alt="">'+p.name+' · '+p.label+'</a>'
 })
 $('#results').innerHTML=html||'<p>Sin coincidencias. Prueba «rosas», «sin aroma» o «lavanda».</p><a class="under" href="/ayuda/">Consultar al taller</a>'
}
function searchShop(){track('buscar');show('<h2>Buscar en la colección</h2><input aria-label="Buscar por nombre" type="search" placeholder="Nombre o descripción" oninput="results(this.value)"><div id="results"></div>');results('');$('input').focus()}
if($('.hero')){
 const slides=[['Un jardín','de cera','Descubrir las rosas',0],['Pliegues','de seda','Ver Remolino de Seda',1],['Luz al','atardecer','Descubrir Love',3]]
 let current=0,x0
 function hero(n){
 current=n;let [a,b,l,i]=slides[n],p=products[i],photo=$('#cover img')
 photo.removeAttribute('srcset');photo.src=p.image.replace('440.webp','820.webp');photo.alt=p.name
 $('.headline').innerHTML=a+' <br><i>'+b+'</i>';$('#discover').textContent=l;$('#discover').href=p.url
 ;[...$('#dots').children].forEach((el,j)=>el.setAttribute('aria-pressed',j===n))
 }
 $('#dots').innerHTML=slides.map((s,i)=>`<button aria-pressed="${!i}" aria-label="Mostrar ${products[s[3]].name}"></button>`).join('')
 ;[...$('#dots').children].forEach((b,j)=>b.onclick=()=>hero(j))
 $('.hero').ontouchstart=e=>x0=e.touches[0].clientX
 $('.hero').ontouchend=e=>{let dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>75)hero((current+(dx<0?1:2))%3)}
 function scent(i){[...$('#notes').children].forEach((b,j)=>b.setAttribute('aria-pressed',i===j));let [slug,n,,d]=scents[i];$('#description').innerHTML=`<a class="under" href="/fragancias/${slug}/">${n}</a><br>${d}`}
 $('#notes').innerHTML=scents.map(s=>'<button>'+s[2]+'</button>').join('');[...$('#notes').children].forEach((b,i)=>b.onclick=()=>scent(i));scent(0)
 let video=$('video')
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window)new IntersectionObserver(([e])=>{if(e.isIntersecting)video.play().catch(()=>{});else video.pause()},{threshold:.35}).observe(video)
}
function viewPhoto(j){
 let buttons=[...$('.thumbs').children],photo=$('#photo')
 photo.removeAttribute('srcset');photo.src=buttons[j].dataset.src;photo.alt=buttons[j].getAttribute('aria-label')
 buttons.forEach((b,k)=>b.setAttribute('aria-pressed',j===k))
 if($('.product').dataset.id==='4'&&j<2){$('#variant').value=String(j);update()}
}
let update
if($('.product')){
 track('fichas');$('[data-contact]').onclick=()=>track('consulta')
 let i=Number($('.product').dataset.id),qty=1,key
 const chosen=scents.find(s=>s[0]===new URLSearchParams(location.search).get('aroma')&&s[4].includes(i))
 if(chosen){
  const j=products[i].opts.findIndex(v=>clean(v)===clean(chosen[1]))
  if(j>=0)$('#variant').value=String(j)
 }
 if($('#variant'))$('#variant').onchange=()=>{let j=Number($('#variant').value);if(i===4)viewPhoto(j);else update?.()}
 if($('#add')){
 update=()=>{key=entries.findIndex(e=>e.i===i&&e.j===Number($('#variant')?.value||0));qty=Math.min(99-basket[key],Math.max(1,qty));$('#price').textContent=money(entries[key].price);$('#amount').textContent=qty;$('#add').textContent=qty?'Añadir a la cesta · '+money(qty*entries[key].price-(i===7?savings(amberCount()+qty)-savings(amberCount()):0)):'Máximo en la cesta';$('#add').disabled=!qty}
 $('#less').onclick=()=>{qty--;update()};$('#more').onclick=()=>{qty++;update()};$('#add').onclick=()=>{basket[key]+=qty;track('anadir');save();track('cesta');cart()};update()
 dialog.addEventListener('close',update)
 }
}
window.addEventListener('pageshow', event=>{
 if(event.persisted){restore();update?.()}
})
