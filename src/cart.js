function amberCount(){return basket.reduce((sum,n,k)=>sum+(entries[k].i===7?n:0),0)}
function savings(n){return Math.floor(n/3)*310}
function addPack(form){
 const next=basket.slice()
 for(const field of form.querySelectorAll('[data-item]')){
  const k=entries.findIndex(e=>e.i===Number(field.dataset.item)&&e.j===Number(field.value||0))
  if(k<0||++next[k]>99){form.querySelector('[role=status]').textContent='Revisa las cantidades de tu cesta. Máximo de 99 por variante.';return}
 }
 form.querySelector('[role=status]').textContent=''
 basket=next;save();track('anadir');track('cesta');cart()
}
function adjust(i,n){
 const y=dialog.scrollTop
 basket[i]=Math.min(99,Math.max(0,basket[i]+n))
 if(!basket.some(Boolean)){note='';gift=''}
 save();cart();dialog.scrollTop=y
}
function suggestion(){
 const contains=i=>entries.some((e,k)=>e.i===i&&basket[k])
 const burner=entries.some((e,k)=>e.i>=13&&basket[k])
 if(burner&&!contains(11)&&!contains(12))return ['Añadir ceras para el quemador','/wax-melts/']
 if(!burner&&(contains(11)||contains(12)))return ['¿Necesitas un quemador?','/quemadores/']
 if(contains(0)&&!contains(4))return ['Combina las rosas con un nudo · 5,90 €',products[4].url]
 return ['Explora los conjuntos de regalo','/regalos/']
}
function shipping(total){
 return total>5000?'🚚 Envío gratis · Presentación por confirmar':'Envío según destino · Gratis en pedidos de más de 50 € tras descuentos. Presentación por confirmar.'
}
function cart(){
 let total=basket.reduce((s,n,i)=>s+n*entries[i].price,0)
 const count=amberCount(),off=savings(count),missing=3-count%3
 total-=off
 const discount=off?'Tre Essenze · −15 % en '+Math.floor(count/3)*3+' ámbar · −'+money(off):''
 const [label,url]=count%3?['Te falta'+(missing===1?' una ámbar':'n dos ámbar')+' para el 15 % en el trío',products[7].url]:suggestion()
 let rows=basket.map((n,i)=>n?`<div class="line"><img src="${entries[i].img}" alt=""><div>${entries[i].name}<div class="qty"><button aria-label="Restar unidad" onclick="adjust(${i},-1)">−</button>${n}<button aria-label="Sumar unidad" onclick="adjust(${i},1)">+</button></div><button class="under" onclick="adjust(${i},-99)">Quitar</button></div><strong>${money(entries[i].price*n)}</strong></div>`:'').join('')
 show('<h2>Tu cesta</h2>'+(total?rows+'<p>'+discount+'</p><a class="under" href="'+url+'">'+label+'</a>'+ `<div class="sum">Subtotal sin envío <b>${money(total)}</b></div><p>${shipping(total)}</p><label>Solicitud de regalo<select id="gift"><option value="">Sin solicitud</option><option>Envoltorio de regalo</option><option>Envío al destinatario</option><option>Envoltorio y envío al destinatario</option></select></label><label>Dedicatoria opcional<textarea maxlength="200" rows="2" placeholder="Escribe aquí tu mensaje"></textarea></label><button class="cta" id="copy">Copiar resumen</button><div role="status" id="status"></div>`:'<p>Tu cesta está vacía.</p>')+'<button class="under" onclick="dialog.close();location.href=\'/#velas\'">Ver la colección</button>'+hint)
 if(!total)return
 $('#gift').value=gift;$('#gift').onchange=e=>{gift=e.target.value;save()}
 $('textarea').value=note;$('textarea').oninput=e=>{note=e.target.value;save()}
 $('#copy').onclick=async()=>{track('resumen');let s=['Zagara · Simulación',...basket.map((n,i)=>n?n+' × '+entries[i].name+' · '+money(n*entries[i].price):'').filter(Boolean),discount,'Subtotal sin envío · '+money(total),shipping(total),gift,note].filter(Boolean).join('\n')
 try{await navigator.clipboard.writeText(s);$('#status').textContent='Resumen copiado. No se ha enviado ningún pedido.';$('#status').innerHTML+='<p><a class="under" href="https://www.instagram.com/zagara_esencias/">Abrir Instagram para pegar el resumen</a></p>'}catch{let t=document.createElement('textarea');t.value=s;t.readOnly=true;$('#status').replaceChildren(t);t.select()}}
}
