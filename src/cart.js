const asks=['Tu nombre','Localidad de entrega','¿Para cuándo lo necesitas? (opcional)']
function amberCount(){return basket.reduce((sum,l)=>sum+(l.i===5?l.n:0),0)}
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
 const y=dialog.scrollTop,line=basket[k]
 added&&='changed'
 line.n+=Math.min(n,room(basket,line.i,line.n))
 if(line.n<1)basket.splice(k,1)
 if(!basket.length){note='';gift='';who=['','','']}
 save();cart();dialog.scrollTop=y
 if(line.n>0)$(`[data-step="${k}${n>0?'+':'-'}"]`).focus({preventScroll:true})
}
function suggestion(){
 const contains=i=>basket.some(l=>l.i===i)
 const burner=basket.some(l=>l.i>=11)
 if(burner&&!contains(9))return ['Añadir ceras para el quemador','/wax-melts/']
 if(!burner&&contains(9))return ['¿Necesitas un quemador?','/quemadores/']
 if(contains(0)&&!contains(2))return ['Combina las rosas con un nudo · 5,90 €',products[2].url]
 return ['Explora los conjuntos de regalo','/regalos/']
}
function shipping(total){
 return total>FREE?'🚚 Envío gratis · Presentación por confirmar':'Envío según destino dentro de la península · Gratis en pedidos de más de 50 € tras descuentos. Presentación por confirmar.'
}
function progress(total){
 const text=total>FREE?'Tienes el envío gratis':'Te faltan '+money(FREE+1-total)+' para el envío gratis'
 return `<label class="progress">${text}<progress max="${FREE}" value="${Math.min(total,FREE)}"></progress></label>`
}
function cart(){
 let total=basket.reduce((s,l)=>s+l.n*price(l),0)
 const count=amberCount(),off=savings(count),missing=3-count%3
 total-=off
 const discount=off?'Tre Essenze · −15 % en '+Math.floor(count/3)*3+' ámbar · −'+money(off):''
 const [hintText,url]=count%3?['Te falta'+(missing===1?' una ámbar':'n dos ámbar')+' para el 15 % en el trío',products[5].url]:suggestion()
 let rows=basket.map((l,k)=>`<div class="line${added===[l.i,l.j,l.s].join()?' new':''}"><img src="${thumb(l)}" alt=""><div>${label(l)}${products[l.i].note&&'<p class="stock">'+products[l.i].note+'</p>'}<div class="qty"><button aria-label="Restar unidad" data-step="${k}-" onclick="adjust(${k},-1)">−</button>${l.n}<button aria-label="Sumar unidad" data-step="${k}+" onclick="adjust(${k},1)">+</button></div><button class="under" onclick="adjust(${k},-99)">Quitar</button></div><strong>${money(price(l)*l.n)}</strong></div>`).join('')
 show('<h2>Tu cesta</h2>'+(total?progress(total)+rows+(candles(basket)<MAX?'':'<p>'+full+'.</p>')+'<p>'+discount+'</p><a class="under" href="'+url+'">'+hintText+'</a>'+ `<div class="sum">Subtotal sin envío <b>${money(total)}</b></div><p>${shipping(total)}</p>${asks.map((q,k)=>`<label>${q}<input id="who${k}" maxlength="60"${k?'':' autocomplete="name"'}></label>`).join('')}<label>Solicitud de regalo<select id="gift"><option value="">Sin solicitud</option><option>Envoltorio de regalo</option><option>Envío al destinatario</option><option>Envoltorio y envío al destinatario</option></select></label><label>Dedicatoria opcional<textarea maxlength="200" rows="2" placeholder="Escribe aquí tu mensaje"></textarea></label><a class="cta" id="order" target="_blank" rel="noopener">Pedir por WhatsApp</a><button class="under" id="copy">Copiar resumen</button><div role="status" id="status"></div>`:'<p>Tu cesta está vacía.</p>')+'<button class="under" onclick="dialog.close();location.href=\'/#velas\'">Ver la colección</button>'+hint)
 if(!total)return
 $('#gift').value=gift;$('#gift').onchange=e=>{gift=e.target.value;save()}
 asks.forEach((q,k)=>{$('#who'+k).value=who[k];$('#who'+k).oninput=e=>{who[k]=e.target.value;save()}})
 $('textarea').value=note;$('textarea').oninput=e=>{note=e.target.value;save()}
 const summary=()=>['Hola, me gustaría hacer este pedido:',...basket.map(l=>l.n+' × '+label(l)+' · '+money(l.n*price(l))),discount,'Subtotal sin envío · '+money(total),total>FREE&&'Envío gratis',...['Nombre','Localidad','Fecha'].map((q,k)=>who[k].trim()&&q+' · '+who[k].trim()),gift&&'Regalo · '+gift,note.trim()&&'Dedicatoria · '+note.trim()].filter(Boolean).join('\n')
 $('#order').onclick=()=>{$('#order').href='https://wa.me/34614432264?text='+encodeURIComponent(summary())}
 $('#order').href='https://wa.me/34614432264'
 $('#copy').onclick=async()=>{const s=summary()
 try{await navigator.clipboard.writeText(s);$('#status').textContent='Resumen copiado. Todavía no se ha enviado.';$('#status').innerHTML+='<p><a class="under" href="https://www.instagram.com/zagara_esencias/">Abrir Instagram para pegar el resumen</a></p>'}catch{let t=document.createElement('textarea');t.value=s;t.readOnly=true;$('#status').replaceChildren(t);t.select()}}
}
