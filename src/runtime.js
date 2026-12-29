const $=s=>document.querySelector(s),dialog=$('dialog'),panel=$('#panel')
const money=n=>(n/100).toLocaleString('es-ES',{style:'currency',currency:'EUR'})
const FREE=5000
// Umami counts visits and orders. Never send it a name, an email, an address, a date, an order number or what the order costs.
// When it fails or is blocked, the shop goes on.
function track(name,data){try{window.umami?.track(name,data)?.catch?.(()=>{})}catch{}}
// Products 0 to 8 are candles: up to 10 of each one, adding up its colours and scents.
// Wax melts and burners only have the 99 per line limit.
const MAX=10,full='Máximo 10 de cada vela'
const units=(lines,i)=>lines.reduce((sum,l)=>sum+(l.i===i?l.n:0),0)
const room=(lines,i,n)=>Math.min((products[i].stock??99)-n,i<9?MAX-units(lines,i):99)
// Basket line: i product, j option, s wax melt scents, n units.
// The email and the postcode go last in who, so the baskets already saved keep each answer in its place.
const waxScents=waxGroups.flatMap(([,names])=>names)
let basket=[],who=['','','','',''],order=['',''],added=null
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
  if(Array.isArray(v?.b)){
   order=[0,1].map(k=>String(v.o?.[k]||''))
   basket=[]
   for(const l of v.b.filter(valid)){l.n=Math.min(l.n,room(basket,l.i,0));if(l.n)basket.push(l)}
   who=who.map((_,k)=>String(v.w?.[k]||'').slice(0,160))
  }
 }catch{}
 updateCount()
}
function save(){
 updateCount()
 if(!basket.length)order=['','']
 try{localStorage.setItem('zagara6',JSON.stringify({b:basket,w:who,o:order}))}catch{}
}
restore()
// The number that tells one order from another: month, day and four signs that are not mistaken for others.
// It stays the same while the basket does, so asking twice for the same order gives the same number.
function orderNumber(){
 const now=JSON.stringify(basket)
 if(order[0]!==now){
  const d=new Date(),two=n=>String(n).padStart(2,'0'),signs='23456789ABCDEFGHJKLMNPQRSTUVWXYZ'
  order=[now,'Z-'+two(d.getMonth()+1)+two(d.getDate())+'-'+[0,0,0,0].map(()=>signs[Math.floor(Math.random()*signs.length)]).join('')]
  save()
 }
 return order[1]
}

// A piece in its small picture, the knot in its colour. Beside the name of a scent goes its plant.
const thumb=(i,j)=>`<div class="pic"><img class="piece" src="${products[i].photos[j]??products[i].photos[0]}" alt="" style="${products[i].fit}"></div>`
const plant=(i,j)=>products[i].opts[j]===scents[j]?.[1]?plants[j]:''
// Of several things in the same place, only one shows.
const pick=(list,j)=>[...list].forEach((c,k)=>c.classList.toggle('on',k===j))

function show(html,kind=''){
 panel.innerHTML=html;dialog.className=kind;dialog.setAttribute('aria-label',$('#panel h2').textContent)
 if(!dialog.open)dialog.showModal()
 panel.scrollTop=0;$('.close').focus({preventScroll:true})
}
const calm=()=>window.matchMedia('(prefers-reduced-motion: reduce)').matches
dialog.addEventListener('close',()=>{if(added){added=null;if(!calm())$('#count').animate({transform:['scale(1)','scale(1.6)','scale(1)']},400)}})
// It closes from outside, and also when a link inside leads to another part of the same page.
dialog.onclick=e=>{const a=e.target.closest('a');if(e.target===dialog||a?.hash&&a.pathname===location.pathname)dialog.close()}
$('#menu').onclick=e=>{if(e.target.closest('a'))$('#menu').hidePopover()}

// Adding from a picture: straight to the basket or, when there is something to choose, one tap more.
function take(i,j){put(basket,i,j,'',1);added=[[i,j,''].join()];save();track('anadir_cesta',{producto:products[i].name,unidades:1,origen:'listado'});cart()}
// The box of waxes beside a burner: its four scents, each one from a family, and what puts them in the basket.
const waxPicks=()=>waxGroups.slice(0,scentCount(9)).map(([,[first]],n)=>`<label>Fragancia ${n+1}<select class="waxpick">${waxGroups.map(([group,names])=>`<optgroup label="${group}">${names.map(x=>`<option${x===first?' selected':''}>${x}</option>`).join('')}</optgroup>`).join('')}</select></label>`).join('')
const picked=box=>[...box.querySelectorAll('.waxpick')].map(e=>e.value).join(' + ')
function unfold(box,open,more=''){
 box.hidden=!open
 if(open&&!box.innerHTML)box.innerHTML=waxPicks()+more
}
function melt(box,origin){
 const scents=picked(box)
 put(basket,9,0,scents,1);(added??=[]).push([9,0,scents].join())
 track('anadir_cesta',{producto:products[9].name,unidades:1,origen:origin})
}
function quick(i){
 const p=products[i]
 if(scentCount(i))return location.href=p.url
 if(!p.opts.length)return take(i,0)
 show(`<h2>${p.name}</h2><p>${i===2?'Elige el color':i===8?'Elige el tamaño':'Elige el aroma'}</p><div class="choices">${p.opts.map((o,j)=>`<button onclick="take(${i},${j})">${plant(i,j)||thumb(i,j)}<span>${o}</span><b>${money(p.prices[j]??p.price)}</b></button>`).join('')}</div>`,'short')
}

function clean(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f'’]/g,'')}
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
const vocabulary=[...new Set(clean(products.map(p=>p.terms).join(' ')+' '+scents.flat().join(' ')).split(/[^a-z]+/).filter(w=>w.length>3))]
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
 const links=[['azahar origen sicilia','/#origen','La flor de azahar y el origen de Zagara'],['regalos regalo regalar','/regalos/','Conjuntos de regalo'],['boda bodas eventos','/bodas-y-eventos/','Bodas y eventos'],['trio tre essenze descuento','/tre-essenze/','Tre Essenze, trío ámbar'],['fragancias aromas olores','/fragancias/','Guía de fragancias'],...scents.map(s=>[s.slice(1).join(' '),'/fragancias/'+s[0]+'/',s[1]])]
 let html=q?links.filter(([t])=>words.every(w=>clean(t).includes(w))).map(([,u,l])=>'<a class="line" href="'+u+'">'+l+'</a>').join(''):''
 products.forEach((p,i)=>{
  const terms=clean(p.terms).replace('sin perfume','sinperfume')
  if(!words.every(w=>terms.includes(w)))return
  const notes=words.filter(w=>scents.some(s=>clean(s[1]).split(/[, ]+/).includes(w)))
  const found=(exact?[exact]:scents).filter(s=>p.opts.includes(s[1])&&notes.every(w=>clean(s[1]).includes(w)))
  if(notes.length&&p.opts.includes(scents[0][1])&&!found.length)return
  const one=notes.length&&found.length===1?scents.indexOf(found[0]):-1
  html+=`<a href="${p.url+(one<0?'':'?aroma='+scents[one][0])}" class="line">${thumb(i)}<div><b>${p.name}</b><span>${p.label}</span>${p.note}</div></a>`
 })
 return html
}
function searchShop(){show('<h2>Buscar en la colección</h2><input aria-label="Buscar por nombre" type="search" placeholder="Nombre, color o aroma" oninput="results(this.value)"><div id="results"></div>');results('');$('#panel input').focus()}

// Rows that move by hand. at is where they are and goal where they are heading, counted in pieces: the hand pulls them
// along and a spring takes them to their place. size is how far apart two pieces are.
function roller(box,{size,place,land,touch}){
 let speed=0,frame=0,last,drag=null,moved=false
 const r={at:0,goal:0,go(goal){r.goal=goal;if(!frame){last=performance.now();frame=requestAnimationFrame(roll)}},stop(){cancelAnimationFrame(frame);frame=0}}
 function roll(now){
  const dt=Math.min(.03,(now-last)/1000);last=now
  speed+=((r.goal-r.at)*80-speed*17.9)*dt;r.at+=speed*dt
  if(Math.abs(r.goal-r.at)+Math.abs(speed)<.002){r.at=r.goal;speed=0;frame=0}else frame=requestAnimationFrame(roll)
  place(!frame)
 }
 // What is pressed on the move stays under the finger until it lets go.
 box.onpointerdown=e=>{moved=false;if(!e.button&&(touch||e.pointerType==='mouse')){drag={x:e.clientX,t:e.timeStamp,v:0};r.stop()}}
 box.onpointermove=e=>{
  if(!e.buttons)drop(e)
  if(!drag)return
  if(!moved){
   if(Math.abs(e.clientX-drag.x)<7)return
   moved=true;Object.assign(drag,{x:e.clientX,t:e.timeStamp,from:r.at});box.setPointerCapture(e.pointerId);box.setAttribute('data-held','')
   return
  }
  const before=r.at;r.at=drag.from-(e.clientX-drag.x)/size()
  drag.v=.7*drag.v+.3*(r.at-before)/Math.max(.004,(e.timeStamp-drag.t)/1000);drag.t=e.timeStamp;place()
 }
 // A hand that stops before letting go does not throw them.
 function drop(e){
  if(drag&&!moved)r.go(r.goal)
  if(drag&&moved){box.removeAttribute('data-held');speed=e.type==='pointercancel'||e.timeStamp-drag.t>90?0:drag.v;land(r.at+speed*.25,drag.from)}
  drag=null
 }
 box.onpointerup=box.onpointercancel=drop
 box.addEventListener('click',e=>{if(moved){moved=false;e.preventDefault();e.stopImmediatePropagation()}},true)
 box.ondragstart=()=>false
 return r
}

const one=(to,from)=>Math.max(Math.round(from)-1,Math.min(Math.round(from)+1,Math.round(to)))
// Pictures that a finger scrolls also follow the mouse, one at a time. Past the ends they give way a little and come back.
function rail(row){
 const items=[...row.children],left=t=>t.getBoundingClientRect().left
 const size=()=>(left(items.at(-1))-left(items[0]))/(items.length-1),end=()=>row.scrollWidth-row.clientWidth
 const r=roller(row,{size,land:(to,from)=>go(one(to,from)),place(done){
  const x=r.at*size(),at=Math.max(0,Math.min(end(),x))
  row.style.scrollSnapType=done?'':'none';row.scrollLeft=at;row.style.setProperty('--over',(at-x)*.3+'px')
 }})
 const go=to=>r.go(Math.max(0,Math.min(items.length-1,to)))
 row.addEventListener('scroll',()=>{if(!row.style.scrollSnapType)r.at=r.goal=row.scrollLeft/size()})
 return go
}
// A row without ends: after the last piece comes the first. --d is how many places each one is from its spot, back how many
// go before it, and turn hears which one arrives and whether a hand brought it. Gives back how to call the next one.
function ring(row,{back,size,turn,near=Math.round}){
 const items=[...row.children],n=items.length,wrap=d=>((d+back)%n+n)%n-back
 const place=()=>items.forEach((t,k)=>t.style.setProperty('--d',wrap(k-r.at).toFixed(4)))
 const r=roller(row,{touch:true,size,place,land:(to,from)=>go(near(to,from),true)})
 function go(to,hand=false){turn((to%n+n)%n,hand);r.go(to)}
 row.addEventListener('focusin',e=>{if(e.target.matches(':focus-visible'))go(r.goal+wrap(items.findIndex(t=>t.contains(e.target))-r.goal),true)})
 // Two fingers sideways on a trackpad push it too.
 let rest
 row.addEventListener('wheel',e=>{
  if(Math.abs(e.deltaX)<=Math.abs(e.deltaY))return
  e.preventDefault();r.stop();r.at+=e.deltaX/size();place()
  clearTimeout(rest);rest=setTimeout(()=>go(Math.round(r.at+Math.sign(e.deltaX)*.3),true),120)
 },{passive:false})
 place()
 return ()=>go(r.goal+1)
}

if($('.hero')){
 const hero=$('.hero'),aromas=$('#aromas'),strip=$('.strip'),shelf=strip.parentElement,notes=[...$('#notes').children],text=$('#description')
 const again=box=>{const wait=box.querySelector('.on').getAnimations().find(a=>a.animationName==='wait');if(wait)wait.currentTime=0}
 let scent=0
 function smell(j,hand=false){
  scent=j;aromas.classList.toggle('hand',hand);text.ariaLive=hand?'polite':'off'
  notes.forEach((b,k)=>b.setAttribute('aria-pressed',k===j));pick(text.children,j);pick(aromas.querySelectorAll('.scent'),j)
 }
 notes.forEach((b,j)=>b.onclick=()=>smell(j,true))
 const pieces=ring($('.lineup'),{back:$('.lineup').children.length/2,near:one,size:()=>$('.slide').offsetWidth*getComputedStyle(hero).getPropertyValue('--g'),turn(j,hand){hero.classList.toggle('hand',hand);pick($('.deals').children,j)}})
 const burners=ring(strip,{back:4,size:()=>strip.children[0].offsetWidth+parseFloat(getComputedStyle(strip).getPropertyValue('--g')),turn(j,hand){shelf.classList.toggle('hand',hand);pick(strip.children,j)}})
 pick(strip.children,0)
 // Pieces, scents and burners pass by themselves: the stylesheet keeps the time of each one and here comes the next.
 for(const [box,next] of [[hero,pieces],[aromas,()=>smell((scent+1)%notes.length)],[shelf,burners]]){
  box.classList.add('live')
  box.addEventListener('animationend',e=>{if(e.animationName==='wait')next()})
  new IntersectionObserver(([e])=>box.classList.toggle('away',!e.isIntersecting),{threshold:.3}).observe(box)
 }
 // Whoever is choosing among the burners finds them still, and whoever comes down to the text of a scent has all its time.
 for(const type of ['pointerdown','pointermove'])strip.addEventListener(type,()=>{shelf.classList.add('hand');again(shelf)})
 new IntersectionObserver(([e])=>{if(e.isIntersecting)again(aromas)},{threshold:.6}).observe(text)
}

// The knot's photo follows the colour chosen. Both photos come in the same widths.
function knotPhoto(photo,j,text){
 const name='vela-nudo-'+['crema','menta'][j]
 if(photo.src.includes(name))return
 photo.srcset=photo.srcset.replace(/vela-nudo-[a-z]+/g,name)
 photo.src=photo.src.replace(/vela-nudo-[a-z]+/,name)
 photo.alt='Nudo Eterno · '+text
}
// In the packs, each jar takes the plant of its scent and the knot its colour.
const follow=s=>{
 const i=Number(s.dataset.item),j=Number(s.value),third=s.closest('.third')
 if(i===2)knotPhoto(s.form.querySelector('[src*="vela-nudo-"]'),j,products[2].opts[j])
 if(third)pick(third.querySelectorAll('.scent'),j)
}
const packs=[...document.querySelectorAll('.pack select,.trio select')]
packs.forEach(s=>s.onchange=()=>follow(s))
let update
// Seconds that the page of a piece has been on screen. The time in other tabs does not count.
let shown=0,from=null
function clock(){const now=performance.now();if(from!==null)shown+=now-from;from=document.hidden?null:now;return Math.round(shown/1000)}
if($('.product')){
 clock();document.addEventListener('visibilitychange',clock)
 const i=Number($('.product').dataset.id),form=$('.buy'),view=$('.view'),shots=[...$('.thumbs').children],gallery=rail(view)
 shots.forEach((b,k)=>b.onclick=()=>gallery(k))
 view.addEventListener('scroll',()=>{const now=Math.round(view.scrollLeft/view.clientWidth);shots.forEach((b,k)=>b.setAttribute('aria-pressed',k===now))})
 let qty=1
 const option=()=>Number(form.elements.v?.value||0)
 const wax=()=>scentCount(i)?picked(document):'',extra=$('#extra')
 if($('#add')){
  const chosen=scents.findIndex(s=>s[0]===new URLSearchParams(location.search).get('aroma'))
  if(chosen>=0&&products[i].opts.includes(scents[chosen][1]))form.elements.v.value=String(chosen)
  // The option chosen shows in the picture: the plant of its scent or the colour of the knot
  const dress=()=>{
   const j=option()
   if(i===2)for(const p of [$('#photo'),$('.thumbs img')])knotPhoto(p,j,products[2].opts[j])
   else if($('#scent')){pick($('#scent').children,j);pick(view.querySelectorAll('.scent'),j)}
   else return
   gallery(0)
  }
  update=()=>{
   const line={i,j:option()},have=basket.find(l=>l.i===i&&l.j===line.j&&l.s===wax())?.n||0,most=room(basket,i,have)
   qty=Math.min(most,Math.max(1,qty))
   $('#more').setAttribute('aria-disabled',qty===most)
   if(extra)unfold($('#melts'),extra.checked)
   $('#price').textContent=money(price(line));$('#amount').textContent=qty
   if(qty)$('#add').innerHTML='Añadir<span> a la cesta</span> · '+money(qty*price(line)+(extra?.checked?products[9].price:0)-(i===5?savings(amberCount()+qty)-savings(amberCount()):0))
   else $('#add').textContent='Ya tienes '+units(basket,i)+' en la cesta'
   $('#add').disabled=!qty
  }
  form.onchange=()=>{dress();update()}
  $('#less').onclick=()=>{qty--;update()};$('#more').onclick=()=>{qty++;update()}
  $('#add').onclick=()=>{put(basket,i,option(),wax(),qty);added=[[i,option(),wax()].join()];track('anadir_cesta',{producto:products[i].name,unidades:qty,origen:'ficha',segundos:clock()});if(extra?.checked){melt($('#melts'),'quemador');extra.checked=false}save();cart()}
  dialog.addEventListener('close',update)
  dress();update()
 }
}
// From the shelf to its page and back, the picture travels.
function travel(change,url){
 if(!change||!url)return
 const seen=p=>{const r=p.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth}
 const pic=[...document.querySelectorAll('.tile .pic')].find(p=>p.closest('a').href.split('?')[0]===url.split('?')[0]&&seen(p)),both=[pic,$('.view')]
 if(!pic)return
 both.forEach((p,k)=>p?.style.setProperty('view-transition-name',k?'none':'picture'))
 Promise.allSettled([change.ready,change.finished]).then(()=>both.forEach(p=>p?.style.removeProperty('view-transition-name')))
}
window.addEventListener('pageswap',e=>travel(e.viewTransition,e.activation?.entry.url))
window.addEventListener('pagereveal',e=>travel(e.viewTransition,window.navigation?.activation?.from?.url))
// Some browsers only ask for a picture when it is already on screen. Once the page has opened, the rest come by themselves.
window.addEventListener('load',()=>document.querySelectorAll('[loading]:not(.swap)').forEach(p=>p.loading='eager'))
// A link to a folded text unfolds it.
for(const type of ['load','hashchange'])window.addEventListener(type,()=>$('details:target')?.setAttribute('open',''))
window.addEventListener('pageshow',event=>{
 if(event.persisted){restore();clock();shown=0}
 // Without the page cache, Back restores the options chosen but not their photos.
 else{packs.forEach(follow);$('.buy')?.onchange?.()}
 update?.()
})
