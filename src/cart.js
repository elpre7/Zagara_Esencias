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
 basket=next;added='pack';save()
 track('anadir_cesta',{producto:form.querySelector('h3')?.textContent||'Tre Essenze',unidades:form.querySelectorAll('[data-item]').length,origen:'conjunto'})
 cart()
}
function adjust(k,n){
 const y=panel.scrollTop,line=basket[k]
 added&&='changed'
 line.n+=Math.min(n,room(basket,line.i,line.n))
 if(line.n<1)basket.splice(k,1)
 if(!basket.length){who=who.map(()=>'');filled=0}
 save();cart();panel.scrollTop=y
 if(line.n>0)$(`[data-step="${k}${n>0?'+':'-'}"]`).focus({preventScroll:true})
}
function suggestion(){
 const contains=i=>basket.some(l=>l.i===i)
 const burner=basket.some(l=>l.i>=11)
 if(burner&&!contains(9))return ['Añadir ceras para el quemador','/wax-melts/']
 if(!burner&&contains(9))return ['¿Necesitas un quemador?','/quemadores/']
 if(contains(0)&&!contains(2))return ['Combina las rosas con un nudo, 5,90 €',products[2].url]
 return ['Explora los conjuntos de regalo','/regalos/']
}
// Balearic and Canary Islands, Ceuta and Melilla: a whole postcode from there is right, but orders stay within the peninsula.
const away=code=>/^(07|35|38|51|52)\d{3}$/.test(code)
// An address a parcel can reach: a number, or s/n where there is none, and more than a couple of words around it.
const reachable=a=>/\d|\bs\/?n\b/i.test(a)&&a.trim().split(/\s+/).length>2
// The date is kept as the calendar gives it, 2027-05-12, and told in words.
const today=()=>new Date().toLocaleDateString('sv')
const spoken=d=>d&&new Date(d+'T12:00').toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long',year:'numeric'})
// Free shipping: a ring that closes as the basket grows, around a flame. It keeps a gap until the order gets there.
let filled=0
function progress(total){
 const now=total>FREE?100:Math.min(94,100*total/FREE),before=filled
 filled=now
 return `<div class="line free${now<100?'':before<100?' full lit':' full'}" style="--now:${now};--before:${before}"><div><svg viewBox="0 0 84 84" aria-hidden="true"><linearGradient id="gold" x1="1" x2="0" y2="1"><stop stop-color="#efcf83"/><stop offset="1" stop-color="#d29a35"/></linearGradient><circle cx="42" cy="42" r="37.5"/><circle cx="42" cy="42" r="37.5" pathLength="100" stroke="url(#gold)"/></svg><i></i></div><p>${now<100?'Te faltan <b>'+money(FREE+1-total)+'</b> para el envío gratis':'<b>Envío gratis</b> en este pedido'}</p></div>`
}
function cart(){
 let total=basket.reduce((s,l)=>s+l.n*price(l),0)
 const count=amberCount(),off=savings(count),missing=3-count%3
 total-=off
 const discount=off?'Tre Essenze · −15 % en '+Math.floor(count/3)*3+' ámbar · −'+money(off):''
 const gift=basket.reduce((s,l)=>s+l.n*(listed(l)-price(l)),0),lovely=gift?'San Valentín · −'+OFF+' % ya aplicado · −'+money(gift):''
 const [hintText,url]=count%3&&count+missing<=MAX?['Te falta'+(missing===1?' una ámbar':'n dos ámbar')+' para el 15 % en el trío',products[5].url]:suggestion()
 const rows=basket.map((l,k)=>{
  const p=products[l.i],top=!room(basket,l.i,l.n)
  return `<div class="line${added===[l.i,l.j,l.s].join()?' new':''}">${thumb(l.i,l.j)}<div><b>${p.name}</b><span>${plant(l.i,l.j)}${p.opts[l.j]||l.s}</span>${p.note}<div class="qty"><button aria-label="Restar unidad" data-step="${k}-" onclick="adjust(${k},-1)">−</button><span>${l.n}</span><button aria-label="Sumar unidad" aria-disabled="${top}" data-step="${k}+" onclick="adjust(${k},1)">+</button></div>${top&&l.i<9?'<p class="hint">'+full+'</p>':''}</div><div><strong>${told(l,l.n)}</strong><button class="remove" onclick="adjust(${k},-99)">Quitar</button></div></div>`
 }).join('')
 if(!total){show('<h2>Tu cesta</h2><p>Tu cesta está vacía.</p><button class="cta" onclick="dialog.close();location.href=\'/#velas\'">Ver la colección</button>','short');return}
 // Baskets from before the calendar kept the date in free words. Those, and a day gone by, start over.
 if(!/^\d{4}-\d\d-\d\d$/.test(who[2])||who[2]<today())who[2]=''
 show(`<h2>Tu cesta</h2>${progress(total)}${rows}${[discount,lovely].map(t=>t&&`<p class="saving">${t}</p>`).join('')}<a href="${url}">${hintText}</a>
<div class="asks"><label>Tu nombre y apellidos<input id="who0" required pattern=".*\\S\\s+\\S.*" maxlength="80" autocomplete="name" placeholder="Inés Alcázar Vega"><small>Escribe tu nombre y apellidos</small></label>
<label>Tu email<input id="who3" type="email" required pattern=".+@.+[.][^.]{2,}" maxlength="160" autocomplete="email" placeholder="ines@ejemplo.es"><small>Escribe un email como ines@ejemplo.es</small></label>
<label>Dirección de entrega (calle, número y localidad)<textarea id="who1" rows="2" required maxlength="160" autocomplete="street-address" placeholder="Calle del Azahar 12, 2.º B, Sevilla"></textarea><small>Escribe calle, número (o s/n) y localidad</small></label>
<div><label>Código postal<input id="who4" required inputmode="numeric" pattern="(0[1-9]|[1-4][0-9]|5[0-2])[0-9]{3}" autocomplete="postal-code" placeholder="41003"><small>Escribe un código postal de 5 cifras</small></label><p id="far" role="status"></p></div>
<label>¿Para cuándo lo necesitas? (opcional)<input id="who2" type="date" min="${today()}"><small>Elige una fecha a partir de hoy</small></label></div>
${total>FREE?'':'<p>Envío según destino dentro de la península. Gratis en pedidos de más de 50 € tras descuentos.</p>'}<p class="hint">Sin pago en la web. Confirmamos tu pedido por WhatsApp.</p><p class="hint">Zagara usa tus datos solo para tu pedido. Puedes pedir verlos, corregirlos o borrarlos. <a href="/privacidad/">Privacidad</a> · <a href="/terminos/">Términos y condiciones</a></p><button class="link" id="copy">Copiar resumen</button><div role="status" id="status"></div>
<div class="pay"><p>Subtotal sin envío <b>${money(total)}</b></p><a class="cta" id="order" target="_blank" rel="noopener">Pedir por WhatsApp</a></div>`)
 const check=()=>{
  $('#far').textContent=away(who[4].trim())?'Solo enviamos dentro de la península. No llegamos a Baleares, Canarias, Ceuta ni Melilla.':''
  $('#who1').setCustomValidity(reachable(who[1])?'':'?')
  $('#who2').className=who[2]?'':'blank'
 }
 // Writing a value back moves the cursor and empties a half-written date, so only when it changes.
 who.forEach((v,k)=>{
  const field=$('#who'+k),write=v=>{if(field.value!==v)field.value=v}
  field.value=v.trim()
  field.oninput=()=>{if(k===4)write(field.value.replace(/\D/g,'').slice(0,5));who[k]=field.value;save();check()}
  field.onchange=()=>write(field.value.trim())
 })
 check()
 const summary=()=>['Hola, me gustaría hacer este pedido:','Pedido · '+orderNumber(),...basket.map(l=>l.n+' × '+label(l)+' · '+money(l.n*price(l))),discount,lovely,'Subtotal sin envío · '+money(total),total>FREE&&'Envío gratis',...[['Nombre',who[0]],['Dirección',who[1]],['Código postal',who[4]],['Fecha',spoken(who[2])],['Email',who[3]]].map(([q,v])=>v.trim()&&q+' · '+v.trim().replace(/[\s,]*\n\s*/g,', '))].filter(Boolean).join('\n')
 // An order needs a name, an email, an address and its postcode. The first one missing gets the cursor, and each one says what it lacks.
 const ready=()=>{
  const missing=$('.asks :invalid')
  if(!missing)return true
  $('.asks').className='asks tried'
  missing.focus({preventScroll:true});missing.parentNode.scrollIntoView({behavior:calm()?'auto':'smooth'})
 }
 $('#order').onclick=e=>{if(!ready())return e.preventDefault();$('#order').href='https://wa.me/34614432264?text='+encodeURIComponent(summary());track('pedir_whatsapp',summed())}
 $('#order').href='https://wa.me/34614432264'
 $('#copy').onclick=async()=>{if(!ready())return;const s=summary();track('copiar_resumen',summed())
 try{await navigator.clipboard.writeText(s);$('#status').textContent='Resumen copiado. Todavía no se ha enviado.';$('#status').innerHTML+='<p><a href="https://www.instagram.com/zagara_esencias/">Abrir Instagram para pegar el resumen</a></p>'}catch{let t=document.createElement('textarea');t.value=s;t.readOnly=true;$('#status').replaceChildren(t);t.select()}}
}
