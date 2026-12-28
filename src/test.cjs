const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs')
let local={}
const storage=a=>({setItem:(k,v)=>a[k]=v,getItem:k=>a[k]})
function open(id,code,search=''){
 const els={},sel=s=>els[s]??={children:[],dataset:{id:String(id)},value:'0',src:'',srcset:'',elements:{v:{value:'0'}},showModal(){this.open=true},focus(){},addEventListener(){},setAttribute(){},removeAttribute(){},querySelectorAll:()=>[],style:{setProperty(){}},getBoundingClientRect:()=>({left:0})}
 sel('.thumbs').children=sel('.view').children=[0,1,2].map(()=>({setAttribute(){},getBoundingClientRect:()=>({left:0})}))
 sel('#panel').textContent='';let querySelector=s=>['.hero','.strip','.asks :invalid'].includes(s)?null:sel(s)
 const picks=['Lavanda','Sandía','Vainilla','Eucalipto'].map(value=>({value,parentNode:{}})),querySelectorAll=s=>id===9&&s==='.waxpick'?picks:[]
 vm.runInNewContext(fs.readFileSync('dist/shop.js','utf8')+'\n'+code,{assert,URL,URLSearchParams,localStorage:storage(local),document:{querySelector,querySelectorAll},window:{addEventListener(){},matchMedia:()=>({matches:true})},location:{search},performance:{now:()=>0},requestAnimationFrame(){},fs,console})
}
open(0,`assert.equal(products.length,23);for(const p of products)for(const photo of p.photos)assert(fs.existsSync('dist'+photo),p.name); $('#more').onclick();$('#add').onclick();assert(panel.innerHTML.includes('27,80'));results('ambar');assert($('#results').innerHTML.includes('>Ámbar'));results('brownie');assert($('#results').innerHTML.includes('Caja Pétalos'))`)
open(2,`$('.buy').elements.v.value='1';$('.buy').onchange();$('#add').onclick();assert(panel.innerHTML.includes('Verde agua'));assert(panel.innerHTML.includes('33,70'))`)
open(9,`$('#add').onclick();assert(panel.innerHTML.includes('43,60'));adjust(0,-2);assert(panel.innerHTML.includes('15,80'))`)
open(5,`$('.buy').elements.v.value='2';$('.buy').onchange();$('#add').onclick();assert(panel.innerHTML.includes('22,70'));assert(panel.innerHTML.includes('Lavanda y vainilla'));console.log('Totals, options, storage, search OK')`)
local={}
for(const [id,v,total] of [[1,0,'4,90'],[6,0,'2,90'],[7,0,'7,90'],[8,0,'4,90'],[8,1,'7,90'],[9,0,'9,90']]){
 local={}
 open(id,`if(${v}){$('.buy').elements.v.value='${v}';$('.buy').onchange()}$('#add').onclick();assert(panel.innerHTML.includes('Subtotal sin envío <b>${total}'))`)
}
// The hand pulls the pieces along, lets them go or throws them, and dragging is not clicking
open(0,`
let t=0,next,spot;performance.now=()=>t;requestAnimationFrame=f=>(next=f,1);cancelAnimationFrame=()=>next=null
const box={addEventListener(k,f){this[k]=f},setPointerCapture(){},setAttribute(){},removeAttribute(){}}
const r=roller(box,{size:()=>100,place:()=>spot=r.at,land:to=>r.go(Math.round(to))})
const send=(kind,x,wait=10)=>box['onpointer'+kind]({type:'pointer'+kind,clientX:x,timeStamp:t+=wait,buttons:kind==='up'?0:1,button:0,pointerType:'mouse'})
const settle=()=>{for(let f;f=next;){next=null;f(t+=16)}return spot},click=()=>{let stopped=false;box.click({preventDefault(){stopped=true},stopImmediatePropagation(){}});return stopped}
send('down',500);send('up',500);assert(!click());assert.equal(spot,undefined)
send('down',500);for(let x=490;x>=370;x-=10)send('move',x);assert.equal(spot.toFixed(2),'1.20');send('up',370,200);assert(click());assert(!click());assert.equal(settle(),1)
send('down',500);for(let x=480;x>=400;x-=20)send('move',x);send('up',400);assert.equal(settle(),6)
send('down',500);send('move',480);send('move',420);box.onpointermove({type:'pointermove',buttons:0,timeStamp:t+=200});assert.equal(settle(),7)
console.log('Rows moved by hand OK')`)
local={}
open(5,`
const fields=[0,1,2].map(value=>({dataset:{item:5},value}))
const form={querySelectorAll:()=>fields,querySelector:()=>({})}
addPack(form)
assert(panel.innerHTML.includes('17,60'))
const k=basket.findIndex(l=>l.i===5)
adjust(k,1);assert(panel.innerHTML.includes('24,50'))
adjust(k,2);assert(panel.innerHTML.includes('35,20'))
adjust(k,-4);assert(panel.innerHTML.includes('13,80'));assert(!panel.innerHTML.includes('−15 %'))
for(const q of ['sin olor','sin aroma','sin perfume','sin fragancia']){
 results(q);assert($('#results').innerHTML.includes('Nudo Eterno'));assert(!$('#results').innerHTML.includes('Ámbar'))
}
for(const q of ['flores','regalos','bodas','velas','cera aromática','azahar','verde','blanca','navidad','quemadores']){
 results(q);assert(!$('#results').innerHTML.includes('Sin coincidencias'),q)
}
assert.deepEqual(products.filter(p=>!p.price).map(p=>p.name).join(),'Scopri Zagara')
results('love');assert(!$('#results').innerHTML.includes('vela-love'))
`)
const data=JSON.parse(fs.readFileSync('dist/shop.js','utf8').split(',scents=')[1].split(',waxScents=')[0])
for(const [slug,name] of data)for(const id of [3,4,5]){
 local={}
 open(id,`$('#add').onclick();assert(panel.innerHTML.toLowerCase().includes('${name.toLowerCase()}'));results('${name}');assert($('#results').innerHTML.includes(products[${id}].url+'?aroma=${slug}'))`,'?aroma='+slug)
}
// A scent is found by its name, by its notes and with the slips of its Italian
open(0,`for(const [q,slug] of [['azahar','zagara'],['jazmin','giardino-bianco'],['eucalipto','bosque-nevado'],['frutti di setta','frutti-di-seta'],["legni d'oro",'legni-d-oro'],['legni doro','legni-d-oro']]){results(q);assert($('#results').innerHTML.includes('/fragancias/'+slug+'/'),q)}`)
console.log('Discounts, search and fragrance routes OK')
open(5,`assert(!progress(5000).includes('Envío gratis'));assert(progress(5001).includes('Envío gratis'))`)
local={}
open(9,`$('#add').onclick();assert(panel.innerHTML.includes('Lavanda + Sandía + Vainilla + Eucalipto'));document.querySelectorAll('.waxpick')[0].value='Fresia';$('#add').onclick()
assert(panel.innerHTML.includes('Fresia + Sandía'));assert.equal(basket.length,2);assert(panel.innerHTML.includes('19,80'))
for(const [q,name] of [['vlea','Rosa de Azahar'],['quemadro','Casita Santorini'],['lavnada','Lavanda especiada'],['jardin de rozas','Jardín de Rosas']]){results(q);assert($('#results').innerHTML.includes(name),q)}
results('zzzzzz');assert($('#results').innerHTML.includes('Sin coincidencias'))`)
open(9,`assert.equal(basket.length,2);adjust(0,-1);assert.equal(basket.length,1);const now=total=>progress(total).match(/--now:([0-9.]+)/)[1];assert.equal([0,1390,2500,4999,5000,5001,9000].map(now).join(),'0,27.8,50,94,94,100,100');assert(progress(5000).includes('0,01'));assert(progress(5001).includes('Envío gratis'))`)
local={zagara6:JSON.stringify({b:[{i:9,j:0,s:'<img>',n:1}]})}
open(9,`assert.equal(basket.length,0)`)
// A fragrance that is no longer made leaves the basket, and the rest stays as it was
local={zagara6:JSON.stringify({b:[{i:9,j:0,s:'Higo y sándalo + Sandía + Vainilla + Eucalipto',n:1},{i:5,j:5,s:'',n:2}],w:['Ana','Calle Real 5','12 de mayo']})}
open(9,`assert.equal(basket.map(l=>l.n+' '+label(l)).join(),'2 Ámbar · Cabaña en el bosque');assert.equal(who.join('|'),'Ana|Calle Real 5|12 de mayo||');console.log('Wax melt scents, typing slips and saved baskets OK')`)
local={}
open(1,`$('#add').onclick();who=['Ana & Luis','Calle Real 5, 2.º A,\\nVigo',' ','ana@correo.es','36201 '];save();restore();cart();$('#order').onclick()
const url=new URL($('#order').href);assert.equal(url.host+url.pathname,'wa.me/34614432264')
const text=url.searchParams.get('text');for(const part of ['1 × Remolino de Seda','4,90','Nombre · Ana & Luis','Dirección · Calle Real 5, 2.º A, Vigo\\nCódigo postal · 36201','Email · ana@correo.es'])assert(text.includes(part),part)
assert(!text.includes('Envío gratis'));assert(!text.includes('Regalo'));assert(!text.includes('Fecha'));basket[0]={i:0,j:0,s:'',n:4};cart();$('#order').onclick();assert(new URL($('#order').href).searchParams.get('text').includes('Envío gratis'));console.log('WhatsApp order OK')`)
// The postcode: five digits of a Spanish province, and a notice when the order would leave the peninsula
local={}
open(1,`$('#add').onclick();const field=/<input id="who4"[^>]*>/.exec(panel.innerHTML)[0];assert(field.includes(' required '))
const code=new RegExp('^(?:'+/pattern="([^"]+)"/.exec(field)[1]+')$')
for(const ok of ['01001','28013','36201','07001','52006'])assert(code.test(ok),ok)
for(const no of ['','2801','280130','00100','53000','99999','2801A','28 01'])assert(!code.test(no),no)
for(const cp of ['07001','35001','38001','51001','52001'])assert(away(cp),cp)
for(const cp of ['28013','08001','36201','50001','07',''])assert(!away(cp),cp)
const write=v=>{$('#who4').value=v;$('#who4').oninput();return $('#far').textContent}
assert.equal(write('28013'),'');assert(write('07001').includes('península'));assert.equal(write('28013'),'');restore();assert.equal(who[4],'28013');console.log('Postcode OK')`)
// Without the data the order neither opens nor is copied
open(1,`$('#add').onclick();const find=document.querySelector,done=[],chat=$('#order').href
document.querySelector=s=>s==='.asks :invalid'?{focus(){done.push('focus')},parentNode:{scrollIntoView(){done.push('scroll')}}}:find(s)
$('#order').onclick({preventDefault(){done.push('stop')}});$('#copy').onclick();assert.equal(done.join(),'focus,scroll,stop,focus,scroll');assert.equal($('#order').href,chat);assert(!$('#status').textContent);console.log('Order without data OK')`)
local={}
open(7,`for(let k=0;k<12;k++)$('#more').onclick();$('#add').onclick();assert.equal(basket[0].n,10);assert(panel.innerHTML.includes(full))
adjust(0,1);assert.equal(basket[0].n,10);update();assert($('#add').disabled);assert.equal($('#add').textContent,'Ya tienes 10 en la cesta');adjust(0,-1);assert(!panel.innerHTML.includes(full));update();assert(!$('#add').disabled);adjust(0,1)
for(const i of [0,1,3,4,5,6,8])assert(put(basket,i,0,'',10),String(i));assert(!put(basket,5,2,'',1))
assert(put(basket,2,0,'',6));assert(!put(basket,2,1,'',5));assert(put(basket,2,1,'',4));cart();assert.equal(panel.innerHTML.split(full).length-1,10)
save();restore();assert.equal(basket.reduce((a,l)=>a+l.n,0),90)`)
local={zagara6:JSON.stringify({b:[{i:0,j:0,s:'',n:12},{i:12,j:0,s:'',n:12},{i:2,j:0,s:'',n:8},{i:2,j:1,s:'',n:6},{i:7,j:0,s:'',n:1}]})}
open(0,`const kept=stock=>{products[12].stock=stock;restore();return basket.map(l=>l.n).join()};assert.equal(kept(null),'10,12,8,2,1');assert.equal(kept(1),'10,1,8,2,1');assert.equal(kept(0),'10,8,2,1')`)
local={}
open(5,`const status={},form={querySelectorAll:()=>[0,1,2].map(value=>({dataset:{item:5},value})),querySelector:()=>status}
basket=[{i:5,j:0,s:'',n:8}];addPack(form);assert(status.textContent.startsWith(full));assert.equal(amberCount(),8)
cart();assert(panel.innerHTML.includes('para el 15 %'));basket[0].n=7;addPack(form);assert.equal(amberCount(),10);assert(!panel.innerHTML.includes('para el 15 %'));console.log('Ten of each candle OK')`)
open(2,`const [,src,srcset]=/<img id=photo[^>]* src="([^"]+)" srcset="([^"]+)"/.exec(fs.readFileSync('dist'+products[2].url+'index.html','utf8')),photo={src,srcset};assert(/crema/.test(src))
knotPhoto(photo,1,'Verde agua');assert(!/crema/.test(photo.src+photo.srcset));assert.equal(photo.alt,'Nudo Eterno · Verde agua')
for(const url of (photo.src+' '+photo.srcset).match(/\\/img\\S+/g))assert(fs.existsSync('dist'+url),url)
knotPhoto(photo,0,'Crema');assert(!/menta/.test(photo.src+photo.srcset));console.log('Knot photo follows its colour OK')`)
local={}
open(12,`products.forEach((p,i)=>{
 if(p.stock==null)return
 const html=fs.readFileSync('dist'+p.url+'index.html','utf8')
 assert(html.includes(p.note));assert.equal(html.includes('id="add"'),p.stock>0,p.name)
 assert(!put([],i,0,'',p.stock+1));if(p.stock)assert(put([],i,0,'',p.stock))
});console.log('Stock OK')`)
