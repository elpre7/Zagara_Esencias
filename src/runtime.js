const $=s=>document.querySelector(s),dialog=$('dialog'),panel=$('#panel')
const money=n=>(n/100).toLocaleString('es-ES',{style:'currency',currency:'EUR'})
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
 $('#count').textContent=basket.reduce((a,l)=>a+l.n,0)||''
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

// Each piece on its paper: [paper, colour of the page, colour of its text, photo]. The first look is the general one.
// The jars have one more for each scent and the knot one for each colour.
const look=(i,j=-1)=>products[i].looks[j+1]??products[i].looks[0]
const sheet=name=>'/papeles/'+name+'.svg'
const medal=(i,j)=>`<div class="paper"><img class="disc" src="${sheet(look(i,j)[0])}" alt=""><img class="piece" src="${look(i,j)[3]}" alt="" style="${products[i].fit}"></div>`
const paint=(el,ground,text)=>el.setAttribute('style',`--p:${ground};--t:${text}`)
function paintPage(ground,text){paint($('body'),ground,text);$('[name=theme-color]').content=ground}

function show(html,kind=''){
 panel.innerHTML=html;dialog.className=kind;dialog.setAttribute('aria-label',$('#panel h2').textContent)
 if(!dialog.open)dialog.showModal()
 panel.scrollTop=0;$('.close').focus({preventScroll:true})
}
const calm=()=>window.matchMedia('(prefers-reduced-motion: reduce)').matches
dialog.addEventListener('close',()=>{if(added){added=null;if(!calm())$('#count').animate({transform:['scale(1)','scale(1.6)','scale(1)']},400)}})
dialog.onclick=e=>{if(e.target===dialog)dialog.close()}
$('#menu').onclick=e=>{if(e.target.closest('a'))$('#menu').hidePopover()}

// Adding from a picture: straight to the basket or, when there is something to choose, one tap more.
function take(i,j){put(basket,i,j,'',1);added=[i,j,''].join();save();cart()}
function quick(i){
 const p=products[i]
 if(scentCount(i))return location.href=p.url
 if(!p.opts.length)return take(i,0)
 show(`<h2>${p.name}</h2><p>${i===2?'Elige el color':i===8?'Elige el tamaño':'Elige el aroma'}</p><div class="choices">${p.opts.map((o,j)=>`<button onclick="take(${i},${j})">${medal(i,j)}<span>${o}</span><b>${money(p.prices[j]??p.price)}</b></button>`).join('')}</div>`,'short')
}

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
 $('#results').innerHTML=html||'<p>Sin coincidencias. Prueba «rosas», «sin aroma» o «lavanda».</p><a href="/ayuda/">Consultar al taller</a>'
}
function matches(query){
 const q=clean(query).trim().replace(/sin (olor|fragancia|perfume|aroma)s?/g,'sinperfume')
 const exact=scents.find(s=>clean(s[1]).replaceAll(',', '')===q.replaceAll(',', ''))
 const words=q.replaceAll(',', '').split(/\s+/).filter(w=>!['de','para','con','y','en','un','una'].includes(w))
 const links=[['azahar origen sicilia','/#origen','La flor de azahar y el origen de Zagara'],['regalos regalo regalar','/regalos/','Conjuntos de regalo'],['boda bodas eventos','/bodas-y-eventos/','Bodas y eventos'],['trio tre essenze descuento','/tre-essenze/','Tre Essenze, trío ámbar'],['fragancias aromas olores','/fragancias/','Guía de fragancias'],...scents.map(s=>[s[1],'/fragancias/'+s[0]+'/',s[1]])]
 let html=q?links.filter(([t])=>words.every(w=>clean(t).includes(w))).map(([,u,l])=>'<a class="line" href="'+u+'">'+l+'</a>').join(''):''
 products.forEach((p,i)=>{
  const terms=clean(p.terms).replace('sin perfume','sinperfume')
  if(!words.every(w=>terms.includes(w)))return
  const notes=words.filter(w=>scents.some(s=>clean(s[1]).split(/[, ]+/).includes(w)))
  const found=(exact?[exact]:scents).filter(s=>p.opts.includes(s[1])&&notes.every(w=>clean(s[1]).includes(w)))
  if(notes.length&&p.opts.includes(scents[0][1])&&!found.length)return
  const one=notes.length&&found.length===1?scents.indexOf(found[0]):-1
  html+=`<a href="${p.url+(one<0?'':'?aroma='+scents[one][0])}" class="line">${medal(i,one)}<div><b>${p.name}</b><span>${p.label}</span>${p.note}</div></a>`
 })
 return html
}
function searchShop(){show('<h2>Buscar en la colección</h2><input aria-label="Buscar por nombre" type="search" placeholder="Nombre, color o aroma" oninput="results(this.value)"><div id="results"></div>');results('');$('#panel input').focus()}

if($('.hero')){
 // The papers roll like oranges: at is where the wheel is and goal where it is heading. A spring takes one to the other.
 const hero=$('.hero'),wheel=$('.wheel'),slides=[...wheel.children],deals=[...$('.deals').children],dots=[...$('#dots').children],n=slides.length
 const wrap=d=>((d+n/2)%n+n)%n-n/2
 let at=0,goal=0,speed=0,frame=0,last=0,timer,drag=null,seen=true,playing=true
 const place=()=>slides.forEach((s,k)=>{const d=wrap(k-at);s.style.setProperty('--d',d.toFixed(4));s.style.visibility=Math.abs(d)<1.9?'':'hidden'})
 function roll(now){
  const dt=Math.min(.03,(now-last)/1000);last=now
  speed+=((goal-at)*44-speed*13)*dt;at+=speed*dt
  if(Math.abs(goal-at)+Math.abs(speed)<.002){at=goal;speed=0;frame=0}else frame=requestAnimationFrame(roll)
  place()
 }
 function go(to){
  goal=to
  const now=(goal%n+n)%n,ground=slides[now].style
  slides.forEach((s,k)=>s.inert=k!==now);deals.forEach((d,k)=>d.className=k===now?'on':'');dots.forEach((d,k)=>d.setAttribute('aria-pressed',k===now))
  paintPage(ground.getPropertyValue('--p'),ground.getPropertyValue('--t'))
  if(calm()){at=goal;place()}else if(!frame){last=performance.now();frame=requestAnimationFrame(roll)}
 }
 function play(on){
  playing=on;clearInterval(timer);$('#pause').classList.toggle('paused',!on);$('#pause').setAttribute('aria-label',on?'Pausar':'Reanudar')
  if(on)timer=setInterval(()=>{if(seen&&!document.hidden&&!dialog.open&&!drag&&!hero.matches(':focus-within')&&!wheel.matches(':hover'))go(goal+1)},5000)
 }
 dots.forEach((b,k)=>b.onclick=()=>{play(false);go(goal+wrap(k-goal))})
 $('#pause').onclick=()=>play(!playing)
 wheel.onpointerdown=e=>{if(!e.button)drag={x:e.clientX,at,t:e.timeStamp,v:0,moved:false}}
 wheel.onpointermove=e=>{
  if(!e.buttons)drag=null
  if(!drag)return
  const dx=e.clientX-drag.x
  if(!drag.moved){
   if(Math.abs(dx)<7)return
   Object.assign(drag,{moved:true,x:e.clientX,at});wheel.setPointerCapture(e.pointerId);cancelAnimationFrame(frame);frame=0;play(false)
   return
  }
  const before=at;at=drag.at-dx/slides[0].offsetWidth/1.2
  drag.v=.7*drag.v+.3*(at-before)/Math.max(.004,(e.timeStamp-drag.t)/1000);drag.t=e.timeStamp;place()
 }
 // A finger that stops before letting go does not throw the wheel.
 const drop=e=>{if(!drag)return;const d=drag;drag=null;if(d.moved){if(e.timeStamp-d.t>90)d.v=0;speed=d.v;go(Math.max(Math.round(d.at)-1,Math.min(Math.round(d.at)+1,Math.round(at+d.v*.22))));wheel.dataset.moved=1}}
 wheel.onpointerup=drop;wheel.onpointercancel=drop
 wheel.addEventListener('click',e=>{
  if(wheel.dataset.moved){delete wheel.dataset.moved;e.preventDefault();return}
  if(!e.target.closest('a')){play(false);go(goal+(e.clientX<innerWidth/2?-1:1))}
 },true)
 wheel.ondragstart=()=>false
 place();play(!calm())
 const notes=[...$('#notes').children]
 notes.forEach((b,j)=>b.onclick=()=>{
  $('#aromas').style.cssText=b.style.cssText
  notes.forEach((o,k)=>o.setAttribute('aria-pressed',k===j));[...$('#description').children].forEach((d,k)=>d.className=k===j?'on':'')
  ;[...document.querySelectorAll('#aromas .disc')].forEach((d,k)=>d.toggleAttribute('data-on',k===j))
 })
 const video=$('video'),film=$('#film')
 let wanted=!calm()
 film.onclick=()=>{wanted=video.paused;if(wanted)video.play();else video.pause()}
 video.onplay=video.onpause=()=>{film.classList.toggle('paused',video.paused);film.setAttribute('aria-label',video.paused?'Reproducir el vídeo':'Pausar el vídeo')}
 film.classList.add('paused')
 const eye=new IntersectionObserver(all=>all.forEach(e=>{
  if(e.target===hero)seen=e.isIntersecting
  else if(!e.isIntersecting)video.pause()
  else if(wanted)video.play().catch(()=>{})
 }),{threshold:.3})
 eye.observe(hero);eye.observe(video)
}
function slide(way){const s=$('.strip');s.scrollBy({left:way*s.clientWidth*.75,behavior:calm()?'auto':'smooth'})}

// Photo 0 is the piece on its paper; the others are the real photos, shown whole.
function viewPhoto(j){
 const buttons=[...$('.thumbs').children],shot=$('#shot'),view=$('.view')
 buttons.forEach((b,k)=>b.setAttribute('aria-pressed',j===k))
 if(!j)return view.removeAttribute('data-shot')
 shot.hidden=false;shot.src=buttons[j].dataset.src;shot.alt=buttons[j].getAttribute('aria-label')
 shot.decode().catch(()=>{}).then(()=>{if(buttons[j].getAttribute('aria-pressed')==='true')view.setAttribute('data-shot','')})
}
// The knot's photo follows the colour chosen. Both photos come in the same widths.
function knotPhoto(photo,j,text){
 const name='vela-nudo-'+['crema','menta'][j]
 if(photo.src.includes(name))return
 photo.srcset=photo.srcset.replace(/vela-nudo-[a-z]+/g,name)
 photo.src=photo.src.replace(/vela-nudo-[a-z]+/,name)
 photo.alt='Nudo Eterno · '+text
}
// In the packs, each jar takes the paper of its scent and the knot its colour.
const follow=s=>{
 const i=Number(s.dataset.item),j=Number(s.value),third=s.closest('.third')
 if(i===2)knotPhoto(s.form.querySelector('[src*="vela-nudo-"]'),j,products[2].opts[j])
 if(third){paint(third,look(i,j)[1],look(i,j)[2]);third.querySelector('.disc').src=sheet(look(i,j)[0])}
}
const packs=[...document.querySelectorAll('.pack select,.trio select')]
packs.forEach(s=>s.onchange=()=>follow(s))
let update
if($('.product')){
 const i=Number($('.product').dataset.id),form=$('.buy')
 let qty=1
 const option=()=>Number(form.elements.v?.value||0)
 const wax=()=>[...document.querySelectorAll('.waxpick')].map(e=>e.value).join(' + ')
 if($('#add')){
  const chosen=scents.findIndex(s=>s[0]===new URLSearchParams(location.search).get('aroma'))
  if(chosen>=0&&products[i].opts.includes(scents[chosen][1]))form.elements.v.value=String(chosen)
  // Paper, colours and photo of the option chosen
  const dress=()=>{
   const j=option(),[paper,ground,text]=look(i,j)
   if(products[i].looks.length<2)return
   paintPage(ground,text);$('.view .disc').src=sheet(paper);viewPhoto(0)
   if(i===2)for(const p of [$('#photo'),$('.thumbs img')])knotPhoto(p,j,products[2].opts[j])
   else[...$('#scent').children].forEach((p,k)=>p.className=k===j?'on':'')
  }
  update=()=>{
   const line={i,j:option()},have=basket.find(l=>l.i===i&&l.j===line.j&&l.s===wax())?.n||0,most=room(basket,i,have)
   qty=Math.min(most,Math.max(1,qty))
   $('#more').setAttribute('aria-disabled',qty===most)
   $('#price').textContent=money(price(line));$('#amount').textContent=qty
   if(qty)$('#add').innerHTML='Añadir<span> a la cesta</span> · '+money(qty*price(line)-(i===5?savings(amberCount()+qty)-savings(amberCount()):0))
   else $('#add').textContent='Ya tienes '+units(basket,i)+' en la cesta'
   $('#add').disabled=!qty
  }
  form.onchange=()=>{dress();update()}
  $('#less').onclick=()=>{qty--;update()};$('#more').onclick=()=>{qty++;update()}
  $('#add').onclick=()=>{put(basket,i,option(),wax(),qty);added=[i,option(),wax()].join();save();cart()}
  dialog.addEventListener('close',update)
  dress();update()
 }
}
// From the shelf to its page and back, the paper travels.
function travel(change,url){
 if(!change||!url)return
 const papers=[...document.querySelectorAll('.paper')],name=(p,v)=>p.style.viewTransitionName=v
 const seen=p=>{const r=p.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth}
 const paper=papers.find(p=>p.closest('a')?.href.split('?')[0]===url.split('?')[0]&&seen(p))
 if(!paper)return
 papers.forEach(p=>name(p,'none'));name(paper,'paper')
 Promise.allSettled([change.ready,change.finished]).then(()=>papers.forEach(p=>name(p,'')))
}
window.addEventListener('pageswap',e=>travel(e.viewTransition,e.activation?.entry.url))
window.addEventListener('pagereveal',e=>travel(e.viewTransition,window.navigation?.activation?.from?.url))
window.addEventListener('pageshow',event=>{
 if(event.persisted)restore()
 // Without the page cache, Back restores the options chosen but not their photos.
 else{packs.forEach(follow);$('.buy')?.onchange?.()}
 update?.()
})
