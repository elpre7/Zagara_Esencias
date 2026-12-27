const asks=['Tu nombre','Localidad de entrega','¿Para cuándo lo necesitas? (opcional)']
function amberCount(){return units(basket,5)}
function savings(n){return Math.floor(n/3)*310}
function addPack(form){
 const next=basket.map(l=>({...l}))
 for(const field of form.querySelectorAll('[data-item]')){
  if(!put(next,Number(field.dataset.item),Number(field.value||0),'',1)){form.querySelector('[role=status]').textContent=full+'. Revisa tu cesta.';return}
 }
 form.querySelector('[role=status]').textContent=''
 basket=next;added='pack';save();cart()
}
function adjust(k,n){
 const y=panel.scrollTop,line=basket[k]
 added&&='changed'
 line.n+=Math.min(n,room(basket,line.i,line.n))
 if(line.n<1)basket.splice(k,1)
 if(!basket.length){who=['','',''];poured=0}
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
function shipping(total){
 return total>FREE?'🚚 Envío gratis':'Envío según destino dentro de la península. Gratis en pedidos de más de 50 € tras descuentos.'
}
// Free shipping: one jar for every 10 €. The wax rises with the basket and a full jar lights up.
let poured=0
const level=(total,k)=>Math.max(0,Math.min(1,(total-k*FREE/5)/(FREE/5+(k>3))))
function progress(total){
 const jars=[0,1,2,3,4].map(k=>{
  const now=level(total,k),before=level(poured,k)
  return `<div><i class="${now<1?'':before<1?'lit new':'lit'}" style="--now:${now};--before:${before};--k:${k}"></i>${k<4?k*10+10+' €':'Gratis'}</div>`
 }).join('')
 poured=total
 return `<div class="free"><p>${total>FREE?'<b>Envío gratis</b> en este pedido':'<b>Te faltan <span>'+money(FREE+1-total)+'</span></b> para el envío gratis'}</p><div class="jars" aria-hidden="true">${jars}</div></div>`
}
function cart(){
 let total=basket.reduce((s,l)=>s+l.n*price(l),0)
 const count=amberCount(),off=savings(count),missing=3-count%3
 total-=off
 const discount=off?'Tre Essenze · −15 % en '+Math.floor(count/3)*3+' ámbar · −'+money(off):''
 const [hintText,url]=count%3&&count+missing<=MAX?['Te falta'+(missing===1?' una ámbar':'n dos ámbar')+' para el 15 % en el trío',products[5].url]:suggestion()
 const rows=basket.map((l,k)=>{
  const p=products[l.i],top=!room(basket,l.i,l.n)
  return `<div class="line${added===[l.i,l.j,l.s].join()?' new':''}">${medal(l.i,l.j)}<div><b>${p.name}</b><span>${p.opts[l.j]||l.s}</span>${p.note}<div class="qty"><button aria-label="Restar unidad" data-step="${k}-" onclick="adjust(${k},-1)">−</button><span>${l.n}</span><button aria-label="Sumar unidad" aria-disabled="${top}" data-step="${k}+" onclick="adjust(${k},1)">+</button></div>${top&&l.i<9?'<p class="hint">'+full+'</p>':''}</div><div><strong>${money(price(l)*l.n)}</strong><button class="remove" onclick="adjust(${k},-99)">Quitar</button></div></div>`
 }).join('')
 if(!total){show('<h2>Tu cesta</h2><p>Tu cesta está vacía.</p><button class="cta" onclick="dialog.close();location.href=\'/#velas\'">Ver la colección</button>');return}
 show(`<h2>Tu cesta</h2>${progress(total)}${rows}${discount?`<p class="saving">${discount}</p>`:''}<a href="${url}">${hintText}</a>
<div class="asks">${asks.map((q,k)=>`<label>${q}<input id="who${k}" maxlength="60"${k?'':' autocomplete="name"'}></label>`).join('')}</div>
<p>${shipping(total)}</p><p class="hint">Sin pago en la web. Confirmamos tu pedido por WhatsApp.</p><button class="link" id="copy">Copiar resumen</button><div role="status" id="status"></div>
<div class="pay"><p>Subtotal sin envío <b>${money(total)}</b></p><a class="cta" id="order" target="_blank" rel="noopener">Pedir por WhatsApp</a></div>`)
 asks.forEach((q,k)=>{$('#who'+k).value=who[k];$('#who'+k).oninput=e=>{who[k]=e.target.value;save()}})
 const summary=()=>['Hola, me gustaría hacer este pedido:',...basket.map(l=>l.n+' × '+label(l)+' · '+money(l.n*price(l))),discount,'Subtotal sin envío · '+money(total),total>FREE&&'Envío gratis',...['Nombre','Localidad','Fecha'].map((q,k)=>who[k].trim()&&q+' · '+who[k].trim())].filter(Boolean).join('\n')
 $('#order').onclick=()=>{$('#order').href='https://wa.me/34614432264?text='+encodeURIComponent(summary())}
 $('#order').href='https://wa.me/34614432264'
 $('#copy').onclick=async()=>{const s=summary()
 try{await navigator.clipboard.writeText(s);$('#status').textContent='Resumen copiado. Todavía no se ha enviado.';$('#status').innerHTML+='<p><a href="https://www.instagram.com/zagara_esencias/">Abrir Instagram para pegar el resumen</a></p>'}catch{let t=document.createElement('textarea');t.value=s;t.readOnly=true;$('#status').replaceChildren(t);t.select()}}
}
