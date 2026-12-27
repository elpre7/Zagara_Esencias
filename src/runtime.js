const $=s=>document.querySelector(s),dialog=$('dialog'),panel=$('#panel')
const money=n=>(n/100).toLocaleString('es-ES',{style:'currency',currency:'EUR'})
const hint='<p class="hint">Sin pago en la web · Confirmamos tu pedido por WhatsApp</p>'
const FREE=5000
// Products 0 to 8 are candles: up to 10 of each one, adding up its colours and scents.
// Wax melts and burners only have the 99 per line limit.
const MAX=10,full='Máximo 10 de cada vela'
const units=(lines,i)=>lines.reduce((sum,l)=>sum+(l.i===i?l.n:0),0)
const room=(lines,i,n)=>Math.min((products[i].stock??99)-n,i<9?MAX-units(lines,i):99)
// Basket line: i product, j option, s wax melt scents, n units.
let basket=[],who=['','',''],added=null
const price=l=>products[l.i].prices[l.j]??products[l.i].price
const label=l=>[products[l.i].name,products[l.i].opts[l.j],l.s].filter(Boolean).join(' · ')
const thumb=l=>l.i===2&&l.j===1?'/img/vela-nudo-menta-440.webp':products[l.i].image
const scentCount=i=>i===9?4:0
function put(lines,i,j,s,n){
 const found=lines.find(l=>l.i===i&&l.j===j&&l.s===s)
 if(n>room(lines,i,found?.n||0))return false
 if(found)found.n+=n;else lines.push({i,j,s,n})
 return true
}
function valid(l){
 const p=products[l?.i],s=l?.s?String(l.s).split(' + '):[]
 return p?.price&&(p.opts.length?p.opts[l.j]:l.j===0)&&Number.isInteger(l.n)&&l.n>0&&l.n<=99&&s.length===scentCount(l.i)&&s.every(x=>waxScents.includes(x))
}
function updateCount(){
 $('#count').textContent=basket.reduce((a,l)=>a+l.n,0)
}
function restore(){
 try{
  const v=JSON.parse(localStorage.getItem('zagara6'))
  if(Array.isArray(v?.b)&&v.b.every(valid)){
   basket=[]
   for(const l of v.b){l.n=Math.min(l.n,room(basket,l.i,0));if(l.n)basket.push(l)}
   who=who.map((_,k)=>String(v.w?.[k]||'').slice(0,60))
  }
 }catch{}
 updateCount()
}
function save(){
 updateCount()
 try{localStorage.setItem('zagara6',JSON.stringify({b:basket,w:who}))}catch{}
}
restore()
function show(html){panel.innerHTML=html;dialog.setAttribute('aria-label',$('#panel h2').textContent);if(!dialog.open)dialog.showModal();dialog.scrollTop=0;$('.close').focus({preventScroll:true})}
const calm=()=>window.matchMedia('(prefers-reduced-motion: reduce)').matches
const fade=(el,ms)=>calm()?null:el.animate({opacity:[0,1]},{duration:ms,easing:'ease-out'})
dialog.addEventListener('close',()=>{if(added){added=null;if(!calm())$('#count').animate({transform:['scale(1)','scale(1.7)','scale(1)']},450)}})
window.addEventListener('scroll',()=>document.body.classList.toggle('scrolled',scrollY>70),{passive:true})
dialog.onclick=e=>{if(e.clientX<dialog.getBoundingClientRect().left&&e.clientX>0)dialog.close()}
function clean(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
// Typing slips: same word with one or two letters changed, missing or swapped.
function slips(a,b){
 let old,prev=[...Array(b.length+1).keys()]
 for(let i=1;i<=a.length;i++){
  const row=[i]
  for(let j=1;j<=b.length;j++){
   const same=a[i-1]===b[j-1]
   row[j]=Math.min(prev[j]+1,row[j-1]+1,prev[j-1]+(same?0:1))
   if(!same&&i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])row[j]=Math.min(row[j],old[j-2]+1)
  }
  old=prev;prev=row
 }
 return prev[b.length]
}
const vocabulary=[...new Set(clean(products.map(p=>p.terms).join(' ')+' '+scents.map(s=>s[1]).join(' ')).split(/[^a-z]+/).filter(w=>w.length>3))]
function correct(query){
 return clean(query).split(/\s+/).map(w=>{
  if(w.length<4||vocabulary.some(v=>v.includes(w)))return w
  const limit=w.length<7?1:2
  const [best,d]=vocabulary.map(v=>[v,slips(w,v)]).sort((a,b)=>a[1]-b[1])[0]
  return d<=limit?best:w
 }).join(' ')
}
function results(query){
 let html=matches(query)
 if(!html){
  const fixed=correct(query)
  if(fixed!==clean(query)&&(html=matches(fixed)))html='<p>Resultados para «'+fixed+'»</p>'+html
 }
 $('#results').innerHTML=html||'<p>Sin coincidencias. Prueba «rosas», «sin aroma» o «lavanda».</p><a class="under" href="/ayuda/">Consultar al taller</a>'
}
function matches(query){
 const q=clean(query).trim().replace(/sin (olor|fragancia|perfume|aroma)s?/g,'sinperfume')
 const exact=scents.find(s=>clean(s[1]).replaceAll(',', '')===q.replaceAll(',', ''))
 const words=q.replaceAll(',', '').split(/\s+/).filter(w=>!['de','para','con','y','en','un','una'].includes(w))
 const links=[['azahar origen sicilia','/#origen','La flor de azahar y el origen de Zagara'],['regalos regalo regalar','/regalos/','Conjuntos de regalo'],['boda bodas eventos','/bodas-y-eventos/','Bodas y eventos'],['trio tre essenze descuento','/tre-essenze/','Tre Essenze · Trío ámbar'],['fragancias aromas olores','/fragancias/','Guía de fragancias'],...scents.map(s=>[s[1],'/fragancias/'+s[0]+'/',s[1]])]
 let html=q?links.filter(([t])=>words.every(w=>clean(t).includes(w))).map(([,u,l])=>'<a class="line" href="'+u+'">'+l+'</a>').join(''):''
 products.forEach((p,i)=>{
  const terms=clean(p.terms).replace('sin perfume','sinperfume')
  if(!words.every(w=>terms.includes(w)))return
  const notes=words.filter(w=>scents.some(s=>clean(s[1]).split(/[, ]+/).includes(w)))
  const found=(exact?[exact]:scents).filter(s=>p.opts.includes(s[1])&&notes.every(w=>clean(s[1]).includes(w)))
  if(notes.length&&p.opts.includes(scents[0][1])&&!found.length)return
  const suffix=notes.length&&found.length===1?'?aroma='+found[0][0]:''
  html+='<a href="'+p.url+suffix+'" class="line"><img src="'+p.image+'" alt=""><div>'+p.name+' · '+p.label+p.note+'</div></a>'
 })
 return html
}
function searchShop(){show('<h2>Buscar en la colección</h2><input aria-label="Buscar por nombre" type="search" placeholder="Nombre o descripción" oninput="results(this.value)"><div id="results"></div>');results('');$('input').focus()}
if($('.hero')){
 const slides=[['Un jardín','de cera','Descubrir las rosas',0],['Pliegues','de seda','Ver Remolino de Seda',1],['Luz para','tu hogar','Descubrir Jardín de Rosas',7]]
 let current=0,x0,timer
 const dots=()=>[...$('#dots').children]
 function hero(n){
  current=n
  const [a,b,l,i]=slides[n],p=products[i],old=$('#cover img:last-of-type'),photo=old.cloneNode()
  const at=w=>p.image.replace('440.webp',w+'.webp')
  photo.srcset=at(820)+' 820w, '+at(1152)+' 1152w';photo.src=at(820);photo.alt=p.name
  photo.decode().catch(()=>{}).then(()=>{
   if(current!==n)return
   $('#cover').append(photo)
   const gone=()=>{while($('#cover img')!==photo&&$('#cover').contains(photo))$('#cover img').remove()}
   const shown=fade(photo,1100);if(shown)shown.onfinish=gone;else gone()
   $('.headline').innerHTML=a+' <br><i>'+b+'</i>';$('#discover').textContent=l;$('#discover').href=p.url
   fade($('.headline'),900)
   dots().forEach((el,j)=>el.setAttribute('aria-pressed',j===n))
  })
 }
 function play(on){
  clearInterval(timer);$('.hero').classList.toggle('still',!on)
  if(on)timer=setInterval(()=>{if(!document.hidden&&!dialog.open&&!$('.hero').matches(':hover,:focus-within'))hero((current+1)%3)},6500)
  $('#pause').textContent=on?'Pausar':'Reanudar'
 }
 $('#dots').innerHTML=slides.map((s,i)=>`<button aria-pressed="${!i}" aria-label="Mostrar ${products[s[3]].name}"></button>`).join('')
 dots().forEach((b,j)=>b.onclick=()=>{play(false);hero(j)})
 $('#pause').onclick=()=>play($('.hero').classList.contains('still'))
 play(!calm())
 $('.hero').ontouchstart=e=>x0=e.touches[0].clientX
 $('.hero').ontouchend=e=>{let dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>75){play(false);hero((current+(dx<0?1:2))%3)}}
 function scent(i){[...$('#notes').children].forEach((b,j)=>b.setAttribute('aria-pressed',i===j));[...$('#description').children].forEach((d,j)=>d.className=i===j?'on':'')}
 $('#notes').innerHTML=scents.map(s=>'<button><i class="swatch" style="background:linear-gradient(135deg,'+s[4]+')"></i>'+s[2]+'</button>').join('');[...$('#notes').children].forEach((b,i)=>b.onclick=()=>scent(i));scent(0)
 let video=$('video')
 if(!calm()&&'IntersectionObserver' in window)new IntersectionObserver(([e])=>{if(e.isIntersecting)video.play().catch(()=>{});else video.pause()},{threshold:.35}).observe(video)
}
function viewPhoto(j){
 let buttons=[...$('.thumbs').children],photo=$('#photo')
 photo.removeAttribute('srcset');photo.src=buttons[j].dataset.src;fade(photo,450);photo.alt=buttons[j].getAttribute('aria-label')
 buttons.forEach((b,k)=>b.setAttribute('aria-pressed',j===k))
 if($('.product').dataset.id==='2'&&j<2){$('#variant').value=String(j);update()}
}
// In the gift sets, the knot photo follows the colour chosen. Both photos come in the same widths.
const knots=[...document.querySelectorAll('.pack [data-item="2"]')]
function knotPhoto(select){
 const photo=select.form.querySelector('[src*="vela-nudo-"]'),name='vela-nudo-'+['crema','menta'][select.value]
 if(photo.src.includes(name))return
 photo.onload=()=>fade(photo,450)
 photo.srcset=photo.srcset.replace(/vela-nudo-[a-z]+/g,name)
 photo.src=photo.src.replace(/vela-nudo-[a-z]+/,name)
 photo.alt='Nudo Eterno · '+select.selectedOptions[0].text
}
knots.forEach(s=>s.onchange=()=>knotPhoto(s))
let update
if($('.product')){
 let i=Number($('.product').dataset.id),qty=1
 const option=()=>Number($('#variant')?.value||0)
 const chosen=scents.find(s=>s[0]===new URLSearchParams(location.search).get('aroma'))
 if(chosen){
  const j=products[i].opts.findIndex(v=>clean(v)===clean(chosen[1]))
  if(j>=0)$('#variant').value=String(j)
 }
 if($('#variant'))$('#variant').onchange=()=>{if(i===2)viewPhoto(option());update?.()}
 if($('#add')){
 const picks=()=>[...document.querySelectorAll('.waxpick')]
 const wax=()=>picks().map(e=>e.value).join(' + ')
 update=()=>{
  const line={i,j:option()},have=basket.find(l=>l.i===i&&l.j===line.j&&l.s===wax())?.n||0,most=room(basket,i,have)
  qty=Math.min(most,Math.max(1,qty))
  $('#more').setAttribute('aria-disabled',qty===most)
  $('#price').textContent=money(price(line));$('#amount').textContent=qty
  $('#add').textContent=qty?'Añadir a la cesta · '+money(qty*price(line)-(i===5?savings(amberCount()+qty)-savings(amberCount()):0)):'Ya tienes '+units(basket,i)+' en la cesta'
  $('#add').disabled=!qty
 }
 document.querySelectorAll('.waxpick').forEach(e=>e.onchange=update)
 $('#less').onclick=()=>{qty--;update()};$('#more').onclick=()=>{qty++;update()}
 $('#add').onclick=()=>{put(basket,i,option(),wax(),qty);added=[i,option(),wax()].join();save();cart()};update()
 dialog.addEventListener('close',update)
 }
}
window.addEventListener('pageshow', event=>{
 if(event.persisted)restore()
 // Without the page cache, Back restores the chosen colour but not its photo.
 else{knots.forEach(knotPhoto);if($('.product')?.dataset.id==='2'&&$('#variant').value==='1')viewPhoto(1)}
 update?.()
})
