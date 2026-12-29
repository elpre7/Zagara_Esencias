function amberCount(){return units(basket,5)}
function savings(n){return Math.floor(n/3)*310}
const summed=()=>({unidades:basket.reduce((s,l)=>s+l.n,0)})
function openCart(){track('abrir_cesta',summed());cart()}
function addPack(form){
 const next=basket.map(l=>({...l}))
 for(const field of form.querySelectorAll('[data-item]')){
  if(!put(next,Number(field.dataset.item),Number(field.value||0),'',1)){form.querySelector('[role=status]').textContent=full+'. Revisa tu cesta.';return}
 }
 form.querySelector('[role=status]').textContent=''
 basket=next;added=[];save()
 track('anadir_cesta',{producto:form.querySelector('h3')?.textContent||'Tre Essenze',unidades:form.querySelectorAll('[data-item]').length,origen:'conjunto'})
 cart()
}
function adjust(k,n){
 const y=panel.scrollTop,line=basket[k]
 added&&=[]
 line.n+=Math.min(n,room(basket,line.i,line.n))
 if(line.n<1)basket.splice(k,1)
 if(!basket.length){who=who.map(()=>'');filled=0}
 save();cart();panel.scrollTop=y
 if(line.n>0)$(`[data-step="${k}${n>0?'+':'-'}"]`).focus({preventScroll:true})
}
function suggestion(){
 const contains=i=>basket.some(l=>l.i===i)
 const burner=basket.some(l=>l.i>=11)
 if(burner&&!contains(9))return []
 if(!burner&&contains(9))return ['¿Necesitas un quemador?','/quemadores/']
 if(contains(0)&&!contains(2))return ['Combina las rosas con un nudo, 5,90 €',products[2].url]
 return ['Explora los conjuntos de regalo','/regalos/']
}
// The basket also fits in a link, to come back to it another day or on another phone. After the # go the pieces, each with its
// option, its units and its scents, and never who orders. Browsers keep that part to themselves: no server gets it.
const plain=s=>clean(s).replace(/[^a-z0-9]+/g,'-'),ident=p=>p.url.split('/').at(-2)
const packed=(lines=basket)=>lines.map(l=>[ident(products[l.i]),plain(products[l.i].opts[l.j]||''),l.n,...l.s?l.s.split(' + ').map(plain):[]].join('.')).join('_')
function unpacked(text){
 const lines=[]
 for(const part of text.split('_')){
  const [id,option,n,...smells]=part.split('.'),i=products.findIndex(p=>ident(p)===id),opts=products[i]?.opts||[]
  const l={i,j:opts.length?opts.findIndex(o=>plain(o)===option):0,s:smells.map(x=>waxScents.find(w=>plain(w)===x)).join(' + '),n:Number(n)}
  if(valid(l)&&(l.n=Math.min(l.n,room(lines,i,0)))>0)put(lines,i,l.j,l.s,l.n)
 }
 return lines
}
// Whoever comes back finds the basket open. If there is another one here, it is asked which one stays: none is lost in silence.
function comeBack(){
 const text=/^#cesta=([\w.-]+)$/.exec(location.hash)?.[1]
 if(!text)return
 history.replaceState(null,'',location.pathname+location.search)
 const lines=unpacked(text),had=text.split('_').reduce((sum,part)=>sum+Number(part.split('.')[2]||0),0),less=lines.reduce((sum,l)=>sum+l.n,0)<had
 const use=()=>{basket=lines;added=null;save();cart(less&&'Ya no queda todo lo que guardaste. Esta es la cesta con lo disponible.');update?.()}
 if(!lines.length)return show('<h2>Cesta guardada</h2><p>Las piezas de esta cesta ya no están disponibles.</p><button class="cta" onclick="dialog.close();location.href=\'/#velas\'">Ver la colección</button>','short')
 const same=(a,b)=>a.split('_').sort().join()===b.split('_').sort().join()
 if(!basket.length||same(packed(),packed(lines)))return use()
 show(`<h2>Cesta guardada</h2><p>En este navegador ya tienes otra cesta. Elige con cuál sigues.</p><ul>${lines.map(l=>`<li>${l.n} × ${label(l)}</li>`).join('')}</ul><button class="cta" id="use">Abrir la cesta guardada</button><p><button class="link" id="stay">Seguir con la que tengo</button></p>`,'short')
 $('#use').onclick=use;$('#stay').onclick=()=>cart()
}
// The first two digits of a postcode are its province, from 01 to 52. Its name beside the code shows a slip at once.
const provinces='Álava,Albacete,Alicante,Almería,Ávila,Badajoz,Baleares,Barcelona,Burgos,Cáceres,Cádiz,Castellón,Ciudad Real,Córdoba,A Coruña,Cuenca,Girona,Granada,Guadalajara,Gipuzkoa,Huelva,Huesca,Jaén,León,Lleida,La Rioja,Lugo,Madrid,Málaga,Murcia,Navarra,Ourense,Asturias,Palencia,Las Palmas,Pontevedra,Salamanca,Santa Cruz de Tenerife,Cantabria,Segovia,Sevilla,Soria,Tarragona,Teruel,Toledo,Valencia,Valladolid,Bizkaia,Zamora,Zaragoza,Ceuta,Melilla'.split(',')
const province=code=>/^\d{5}$/.test(code)&&provinces[code.slice(0,2)-1]||''
// Balearic and Canary Islands, Ceuta and Melilla: orders stay within the peninsula, so a postcode from there stops them.
const away=code=>/^(07|35|38|51|52)\d{3}$/.test(code)
// An address a parcel can reach: a number, or s/n where there is none, and more than a couple of words around it.
const reachable=a=>/\d|\bs\/?n\b/i.test(a)&&a.trim().split(/\s+/).length>2
// The date is kept as the calendar gives it, 2027-05-12, and told in words.
const iso=d=>d.toLocaleDateString('sv'),today=()=>iso(new Date()),noon=d=>new Date(d+'T12:00')
const spoken=(d,weekday='long')=>d&&noon(d).toLocaleDateString('es-ES',{weekday,day:'numeric',month:'long',year:'numeric'})
// The calendar of the shop. The one of some phones lets a day gone by be picked: here those do not answer.
function calendar(pick){
 const field=$('#who2'),box=$('#days'),grid=$('#grid')
 // One month, and in it the day where the keyboard stands
 function draw(d){
  const now=today(),at=iso(d)<now?now:iso(d),y=d.getFullYear(),m=d.getMonth()
  $('#month').textContent=d.toLocaleDateString('es-ES',{month:'long',year:'numeric'})
  $('#before').disabled=iso(new Date(y,m,0,12))<now
  $('#before').onclick=()=>draw(new Date(y,m-1,1,12));$('#after').onclick=()=>draw(new Date(y,m+1,1,12))
  grid.style.setProperty('--first',(new Date(y,m,1,12).getDay()+6)%7+1)
  grid.innerHTML=Array.from({length:new Date(y,m+1,0,12).getDate()},(_,k)=>iso(new Date(y,m,k+1,12))).map((s,k)=>`<button type="button" value="${s}" aria-label="${spoken(s)}" aria-pressed="${s===who[2]}" tabindex="${s===at?0:-1}"${s===now?' aria-current="date"':''}${s<now?' disabled':''}>${k+1}</button>`).join('')
 }
 function fold(shut){box.hidden=shut;field.setAttribute('aria-expanded',!shut)}
 const choose=day=>{pick(day);fold(true);field.focus({preventScroll:true})}
 field.onclick=()=>{
  if(!box.hidden)return fold(true)
  draw(noon(who[2]||today()));$('#none').hidden=!who[2];fold(false);box.scrollIntoView({block:'nearest',behavior:calm()?'auto':'smooth'})
 }
 grid.onclick=e=>{const day=e.target.closest('button');if(day)choose(day.value)}
 grid.onkeydown=e=>{
  const step={ArrowLeft:-1,ArrowRight:1,ArrowUp:-7,ArrowDown:7}[e.key],d=noon(e.target.value)
  if(!step)return
  e.preventDefault();d.setDate(d.getDate()+step)
  if(iso(d)>=today()){draw(d);$('#grid [tabindex="0"]').focus()}
 }
 $('#none').onclick=()=>choose('')
 // Escape folds the calendar and leaves the basket open.
 box.onkeydown=e=>{if(e.key==='Escape'){e.preventDefault();fold(true);field.focus()}}
}
// Free shipping: a ring that closes as the basket grows, around a flame. It keeps a gap until the order gets there.
let filled=0
function progress(total){
 const now=total>FREE?100:Math.min(94,100*total/FREE),before=filled
 filled=now
 return `<div class="line free${now<100?'':before<100?' full lit':' full'}" style="--now:${now};--before:${before}"><div><svg viewBox="0 0 84 84" aria-hidden="true"><linearGradient id="gold" x1="1" x2="0" y2="1"><stop stop-color="#efcf83"/><stop offset="1" stop-color="#d29a35"/></linearGradient><circle cx="42" cy="42" r="37.5"/><circle cx="42" cy="42" r="37.5" pathLength="100" stroke="url(#gold)"/></svg><i></i></div><p>${now<100?'Te faltan <b>'+money(FREE+1-total)+'</b> para el envío gratis':'<b>Envío gratis</b> en este pedido'}</p></div>`
}
function cart(notice){
 let total=basket.reduce((s,l)=>s+l.n*price(l),0)
 const count=amberCount(),off=savings(count),missing=3-count%3
 total-=off
 const discount=off?'Tre Essenze · −15 % en '+Math.floor(count/3)*3+' ámbar · −'+money(off):''
 const [hintText,url]=count%3&&count+missing<=MAX?['Te falta'+(missing===1?' una ámbar':'n dos ámbar')+' para el 15 % en el trío',products[5].url]:suggestion()
 // A burner without waxes: they are offered here, and their scents are chosen without leaving the basket
 const bare=basket.some(l=>l.i>=11)&&!basket.some(l=>l.i===9)
 const rows=basket.map((l,k)=>{
  const p=products[l.i],top=!room(basket,l.i,l.n)
  return `<div class="line${added?.includes([l.i,l.j,l.s].join())?' new':''}">${thumb(l.i,l.j)}<div><b>${p.name}</b><span>${plant(l.i,l.j)}${p.opts[l.j]||l.s}</span>${p.note}<div class="qty"><button aria-label="Restar unidad" data-step="${k}-" onclick="adjust(${k},-1)">−</button><span>${l.n}</span><button aria-label="Sumar unidad" aria-disabled="${top}" data-step="${k}+" onclick="adjust(${k},1)">+</button></div>${top&&l.i<9?'<p class="hint">'+full+'</p>':''}</div><div><strong>${money(price(l)*l.n)}</strong><button class="remove" onclick="adjust(${k},-99)">Quitar</button></div></div>`
 }).join('')
 if(!total){show('<h2>Tu cesta</h2><p>Tu cesta está vacía.</p><button class="cta" onclick="dialog.close();location.href=\'/#velas\'">Ver la colección</button>','short');return}
 // Baskets from before the calendar kept the date in free words. Those, and a day gone by, start over.
 if(!/^\d{4}-\d\d-\d\d$/.test(who[2])||who[2]<today())who[2]=''
 show(`<h2>Tu cesta</h2>${notice?`<p>${notice}</p>`:''}${progress(total)}${rows}${discount?`<p class="saving">${discount}</p>`:''}${bare?`<div><label class="extra"><input type="checkbox" id="waxes">${thumb(9)}<span><b>Añade las ceras</b>4 fragancias · ${money(products[9].price)}</span></label><div class="picks" id="waxbox" hidden></div></div>`:''}${url?`<a href="${url}">${hintText}</a>`:''}
<div class="asks"><label>Tu nombre y apellidos<input id="who0" required pattern=".*\\S\\s+\\S.*" maxlength="80" autocomplete="name" placeholder="Inés Alcázar Vega"><small>Escribe tu nombre y apellidos</small></label>
<label>Tu email<input id="who3" type="email" required pattern=".+@.+[.][^.]{2,}" maxlength="160" autocomplete="email" placeholder="ines@ejemplo.es"><small>Escribe un email como ines@ejemplo.es</small></label>
<label>Dirección de entrega (calle, número y localidad)<textarea id="who1" rows="2" required maxlength="160" autocomplete="street-address" placeholder="Calle del Azahar 12, 2.º B, Sevilla"></textarea><small>Escribe calle, número (o s/n) y localidad</small></label>
<div id="code"><label>Código postal<input id="who4" required inputmode="numeric" pattern="(0[1-9]|[1-4][0-9]|5[0-2])[0-9]{3}" autocomplete="postal-code" placeholder="41003"><small></small></label><p id="far" role="status"></p></div>
<div><p id="when">¿Para cuándo lo necesitas? (opcional)</p><button type="button" id="who2" aria-labelledby="when who2" aria-expanded="false" aria-controls="days"></button><div id="days" hidden><div><b id="month" aria-live="polite"></b><button type="button" class="icon" id="before" aria-label="Mes anterior"></button><button type="button" class="icon" id="after" aria-label="Mes siguiente"></button></div><div aria-hidden="true">${[...'LMXJVSD'].map(d=>`<span>${d}</span>`).join('')}</div><div id="grid"></div><button type="button" class="link" id="none">Quitar fecha</button></div></div></div>
${total>FREE?'':`<p>${shipping}</p>`}<p class="hint">${paying}</p><p class="hint">Zagara usa tus datos solo para tu pedido. Puedes pedir verlos, corregirlos o borrarlos. <a href="/privacidad/">Privacidad</a> · <a href="/terminos/">Términos y condiciones</a></p><div class="links"><button class="link" id="keep">Guardar la cesta para luego</button><button class="link" id="copy">Copiar resumen</button></div><div role="status" id="status"></div>
<div class="pay"><p>Subtotal sin envío <b>${money(total)}</b></p><a class="cta" id="order" target="_blank" rel="noopener" aria-describedby="lack">Pedir por WhatsApp</a><p class="hint" id="lack"></p></div>`)
 // The button stays grey until the order can be sent, and says what it waits for.
 const names=['nombre','dirección','','email','código postal']
 const check=()=>{
  const code=who[4].trim(),place=province(code),far=away(code),whole=code.length===5
  $('#far').textContent=far?'No enviamos a '+place:place
  $('#far').className=far?'no':place&&'ok'
  $('#who4').setCustomValidity(far?'?':'')
  $('#who4+small').textContent=far?'':whole?'Ese código postal no existe':'Escribe las 5 cifras del código postal'
  $('#who4').className=whole&&!place?'wrong':''
  $('#who1').setCustomValidity(reachable(who[1])?'':'?')
  $('#who2').textContent=spoken(who[2],'short')||'Elige un día';$('#who2').className=who[2]?'':'blank'
  const lack=[...document.querySelectorAll('.asks :invalid')].map(f=>names[f.id.at(-1)])
  $('#order').setAttribute('aria-disabled',lack.length>0)
  $('#lack').textContent=far?'Solo enviamos dentro de la península':lack.length>3?'Completa tus datos para pedir':lack.length?'Completa tu '+new Intl.ListFormat('es').format(lack):''
 }
 // Writing a value back moves the cursor, so only when it changes.
 who.forEach((v,k)=>{
  if(k===2)return
  const field=$('#who'+k),write=v=>{if(field.value!==v)field.value=v}
  field.value=v.trim()
  field.oninput=()=>{if(k===4)write(field.value.replace(/\D/g,'').slice(0,5));who[k]=field.value;save();check();if(k===4&&who[4].length===5)$('#code').scrollIntoView({block:'nearest'})}
  field.onchange=()=>write(field.value.trim())
 })
 if(bare)$('#waxes').onchange=e=>{
  unfold($('#waxbox'),e.target.checked,`<button type="button" class="cta" onclick="added=null;melt($('#waxbox'),'cesta');save();cart()">Añadir · ${money(products[9].price)}</button>`)
  if(e.target.checked)$('#waxbox').scrollIntoView({block:'nearest',behavior:calm()?'auto':'smooth'})
 }
 calendar(day=>{who[2]=day;save();check()})
 check()
 const summary=()=>['Hola, me gustaría hacer este pedido:','Pedido · '+orderNumber(),...basket.map(l=>l.n+' × '+label(l)+' · '+money(l.n*price(l))),discount,'Subtotal sin envío · '+money(total),total>FREE&&'Envío gratis',...[['Nombre',who[0]],['Dirección',who[1]],['Código postal',who[4]],['Fecha',spoken(who[2])],['Email',who[3]]].map(([q,v])=>v.trim()&&q+' · '+v.trim().replace(/[\s,]*\n\s*/g,', '))].filter(Boolean).join('\n')
 // An order needs a name, an email, an address and its postcode. The first one missing gets the cursor, and each one says what it lacks.
 const ready=()=>{
  const missing=$('.asks :invalid')
  if(!missing)return true
  $('.asks').className='asks tried'
  missing.focus({preventScroll:true});missing.parentNode.scrollIntoView({behavior:calm()?'auto':'smooth'})
 }
 $('#order').onclick=e=>{if(!ready())return e.preventDefault();$('#order').href='https://wa.me/34614432264?text='+encodeURIComponent(summary());track('pedir_whatsapp',summed())}
 $('#order').href='https://wa.me/34614432264'
 // What cannot be copied by itself stays on screen, chosen, to be copied by hand.
 const copy=async(text,done)=>{
  try{await navigator.clipboard.writeText(text);$('#status').innerHTML=done}catch{let t=document.createElement('textarea');t.value=text;t.readOnly=true;$('#status').replaceChildren(t);t.select()}
  $('#status').scrollIntoView({block:'nearest',behavior:calm()?'auto':'smooth'})
 }
 $('#copy').onclick=()=>{if(!ready())return;track('copiar_resumen',summed());return copy(summary(),'Resumen copiado. Todavía no se ha enviado.<p><a href="https://www.instagram.com/zagara_esencias/">Abrir Instagram para pegar el resumen</a></p>')}
 // Phones open their own menu to send the link anywhere. Elsewhere it is copied.
 $('#keep').onclick=async()=>{
  const url=new URL('/#cesta='+packed(),location.href).href
  if(navigator.share&&window.matchMedia('(pointer:coarse)').matches)try{return await navigator.share({title:'Mi cesta de Zagara',url})}catch(e){if(e.name==='AbortError')return}
  return copy(url,'Enlace copiado. Pégalo donde quieras: al abrirlo vuelve esta cesta, sin tus datos.')
 }
}
comeBack();window.addEventListener('hashchange',comeBack)
