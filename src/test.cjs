const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs')
let local={},sent=[]
const storage=a=>({setItem:(k,v)=>a[k]=v,getItem:k=>a[k],removeItem:k=>delete a[k]})
function open(id,code,search=''){
 const els={},sel=s=>els[s]??={children:[],dataset:{id:String(id)},value:'0',src:'',srcset:'',elements:{v:{value:'0'}},showModal(){this.open=true},focus(){},addEventListener(){},setAttribute(){},removeAttribute(){},scrollIntoView(){},setCustomValidity(v){this.wrong=v},querySelectorAll:()=>[],style:{setProperty(){}},getBoundingClientRect:()=>({left:0})}
 sel('.thumbs').children=sel('.view').children=[0,1,2].map(()=>({setAttribute(){},getBoundingClientRect:()=>({left:0})}))
 sel('#panel').textContent='';let querySelector=s=>['.hero','.strip','.asks :invalid'].includes(s)?null:sel(s)
 const picks=['Lavanda','Sandía','Vainilla','Eucalipto'].map(value=>({value,parentNode:{}})),querySelectorAll=s=>id===9&&s==='.waxpick'?picks:[]
 vm.runInNewContext(fs.readFileSync('dist/shop.js','utf8')+'\n'+code,{assert,URL,URLSearchParams,localStorage:storage(local),sent,navigator:{clipboard:{writeText:async()=>{}}},document:{querySelector,querySelectorAll,hidden:false,addEventListener(k,f){this[k]=f}},window:{umami:{track:(...e)=>sent.push(e)},addEventListener(k,f){this[k]=f},matchMedia:()=>({matches:true})},location:{search,hash:'',pathname:'/',href:'https://zagara.es/'},history:{replaceState(a,b,url){sent.url=url}},performance:{now:()=>0},requestAnimationFrame(){},fs,console})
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
// What a row measures in the stylesheet has to be there: without it every piece lands on the same spot
{const css=fs.readFileSync('dist/style.css','utf8'),js=fs.readFileSync('dist/shop.js','utf8')
for(const [row,rule] of [['ring(strip','.strip{'],["ring($('.lineup')",'.hero{']]){
 const used=js.split(row)[1].split('turn(')[0].match(/getPropertyValue\('(--\w+)'\)/)
 assert(used&&css.split('\n').some(l=>l.trim().startsWith(rule)&&l.includes(used[1]+':')),row)
}}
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
const data=JSON.parse(fs.readFileSync('dist/shop.js','utf8').split(',scents=')[1].split(',waxGroups=')[0])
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
assert.equal(write('28013'),'Madrid');const said=write('07001');assert(said.startsWith('No enviamos a Baleares'));assert.equal($('#lack').textContent,'Solo enviamos dentro de la península')
for(const cp of ['35001','38001','51001','52001']){write(cp);assert($('#who4').wrong,cp);assert.equal($('#who4+small').textContent,'');assert.equal($('#far').className,'no')}
write('41003');assert.equal($('#who4').wrong,'');assert.equal($('#lack').textContent,'')
assert.equal(write('24004'),'León');assert.equal(write('2400'),'')
assert.equal(provinces.length,52);for(const [cp,name] of [['01001','Álava'],['15001','A Coruña'],['26001','La Rioja'],['35001','Las Palmas'],['41003','Sevilla'],['48001','Bizkaia'],['50001','Zaragoza'],['52006','Melilla'],['00245',''],['53000',''],['2801','']])assert.equal(province(cp),name,cp)
for(const [cp,says,kind] of [['00245','no existe','wrong'],['99999','no existe','wrong'],['245','5 cifras',''],['28013','','']]){write(cp);assert($('#who4+small').textContent.includes(says),cp);assert.equal($('#who4').className,kind,cp)}
restore();assert.equal(who[4],'28013');console.log('Postcode OK')`)
// Each field takes only what it is for, with an example in grey
local={}
open(1,`$('#add').onclick();const tag=k=>new RegExp('<(?:input|textarea) id="who'+k+'"[^>]*>').exec(panel.innerHTML)[0],fits=k=>{const r=new RegExp('^(?:'+/pattern="([^"]+)"/.exec(tag(k))[1]+')$','v');return v=>r.test(v)}
for(const k of [0,1,3,4])assert(/ placeholder="[^"]+"/.test(tag(k)),String(k))
for(const ok of ['Inés Alcázar Vega','Ana & Luis','Mª José Ruiz '])assert(fits(0)(ok),ok);for(const no of ['Pedo',' Ana ','   '])assert(!fits(0)(no),no)
for(const ok of ['ana@correo.es','a.b+c@mail.correo.com'])assert(fits(3)(ok),ok);for(const no of ['ana','ana@','ana@correo','@correo.es','ana@correo.','ana@correo.e'])assert(!fits(3)(no),no)
const type=(k,v)=>{const f=$('#who'+k);f.value=v;f.oninput();return f}
for(const ok of ['Calle Real 5, Vigo','Cortijo El Olivar s/n, Carmona','C/ Sol, S/N, Lugo'])assert.equal(type(1,ok).wrong,'',ok);for(const no of ['','caca','caca 5','Calle Real, Vigo'])assert(type(1,no).wrong,no)
assert.equal(type(4,'28 7a94').value,'28794');assert.equal(type(4,'287941').value,'28794');assert.equal(who[4],'28794')
assert(/^20\\d\\d-\\d\\d-\\d\\d$/.test(today()))
const day=value=>$('#grid').onclick({target:{closest:()=>({value})}})
const text=()=>{$('#order').onclick();return new URL($('#order').href).searchParams.get('text')}
day('2099-05-12');assert(text().includes('Fecha · martes, 12 de mayo de 2099'),text());assert.equal($('#who2').textContent,'mar, 12 de mayo de 2099');$('#none').onclick();assert(!text().includes('Fecha'));assert.equal($('#who2').textContent,'Elige un día')
for(const [old,kept] of [['12 de mayo',''],['el sábado',''],['2020-05-12',''],[today(),today()],['2099-05-12','2099-05-12']]){who[2]=old;cart();assert.equal(who[2],kept,old)}
console.log('Fields OK')`)
// The calendar: whole months, no day gone by to pick and none of the months before
local={}
open(1,`$('#add').onclick();const RealDate=Date;Date=class extends RealDate{constructor(...a){a.length?super(...a):super(2026,11,29,23,30)}}
const box=$('#days'),days=()=>[...$('#grid').innerHTML.matchAll(/value="([^"]+)"[^>]*?tabindex="(-?\\d)"([^>]*)>(\\d+)</g)].map(m=>({value:m[1],stop:m[2]==='0',off:m[3].includes('disabled'),now:m[3].includes('aria-current'),n:Number(m[4])}))
box.hidden=true;$('#grid').style.setProperty=(k,v)=>box.first=v;const month=()=>{box.hidden=true;$('#who2').onclick()}
month();assert.equal(box.hidden,false);assert.equal(days().length,31);assert.equal(days().filter(d=>!d.off).map(d=>d.n).join(),'29,30,31');assert.equal(days().find(d=>d.now).n,29);assert.equal(days().find(d=>d.stop).n,29);assert.equal(box.first,2);assert.equal($('#before').disabled,true);assert.equal($('#month').textContent,'diciembre de 2026')
$('#after').onclick();assert.equal($('#month').textContent,'enero de 2027');assert.equal(days().length,31);assert(days().every(d=>!d.off));assert.equal(box.first,5);assert.equal($('#before').disabled,false)
$('#after').onclick();assert.equal(days().length,28);assert.equal(box.first,1);$('#before').onclick();$('#before').onclick();assert.equal($('#before').disabled,true)
const key=(value,key)=>$('#grid').onkeydown({key,target:{value},preventDefault(){}})
key('2026-12-31','ArrowRight');assert.equal(days().find(d=>d.stop).value,'2027-01-01');key('2027-01-02','ArrowUp');assert.equal(days().find(d=>d.stop).value,'2027-01-01');key('2027-01-05','ArrowUp');assert.equal(days().find(d=>d.stop).value,'2026-12-29')
$('#grid').onclick({target:{closest:()=>({value:'2027-01-14'})}});assert.equal(box.hidden,true);assert.equal(who[2],'2027-01-14');month();assert.equal($('#month').textContent,'enero de 2027');assert($('#grid').innerHTML.includes('aria-label="jueves, 14 de enero de 2027" aria-pressed="true"'))
$('#who2').onclick();assert.equal(box.hidden,true);console.log('Calendar OK')`)
// The button waits for the data and says which are missing
local={}
open(1,`const all=document.querySelectorAll,lack=ids=>{document.querySelectorAll=s=>s==='.asks :invalid'?ids.map(k=>({id:'who'+k})):all(s);let off;$('#order').setAttribute=(k,v)=>off=v;cart();return off+' '+$('#lack').textContent}
$('#add').onclick();assert.equal(lack([0,3,1,4]),'true Completa tus datos para pedir');assert.equal(lack([3,1,4]),'true Completa tu email, dirección y código postal');assert.equal(lack([4]),'true Completa tu código postal');assert.equal(lack([]),'false ');console.log('Order button OK')`)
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
// Umami hears what is added, from where and after how long on screen, and what is ordered. Never who orders nor the order number
local={};sent.length=0
open(1,`let t=0;performance.now=()=>t
const last=()=>JSON.stringify(sent.at(-1)),who1=['Ana Ruiz','Calle Real 5','2099-05-12','ana@correo.es','36201']
t=9000;document.hidden=true;document.visibilitychange();t=60000;document.hidden=false;document.visibilitychange();t=63400
$('#more').onclick();$('#add').onclick();assert.equal(last(),'["anadir_cesta",{"producto":"Remolino de Seda","unidades":2,"origen":"ficha","segundos":12}]')
t=90000;window.pageshow({persisted:true});t=95000;$('#add').onclick();assert(last().includes('"segundos":5}'),last())
take(5,2);assert.equal(last(),'["anadir_cesta",{"producto":"'+products[5].name+'","unidades":1,"origen":"listado"}]')
const fields=[0,1,2].map(value=>({dataset:{item:5},value})),pack=h3=>({querySelectorAll:()=>fields,querySelector:s=>s==='h3'?h3:{}})
addPack(pack(null));assert.equal(last(),'["anadir_cesta",{"producto":"Tre Essenze","unidades":3,"origen":"conjunto"}]')
addPack(pack({textContent:'Un conjunto'}));assert(last().includes('"producto":"Un conjunto"'))
basket=[{i:1,j:0,s:'',n:2},{i:5,j:0,s:'',n:3}];who=who1;save();openCart();assert.equal(last(),'["abrir_cesta",{"unidades":5}]')
$('#order').onclick();assert.equal(last(),'["pedir_whatsapp",{"unidades":5}]');$('#copy').onclick();assert.equal(last(),'["copiar_resumen",{"unidades":5}]')
const all=JSON.stringify(sent);assert(!/importe|27[.,]4/.test(all));for(const secret of [...who1,orderNumber()])assert(!all.includes(secret),secret)
const before=sent.length,find=document.querySelector;document.querySelector=s=>s==='.asks :invalid'?{focus(){},parentNode:{scrollIntoView(){}}}:find(s)
$('#order').onclick({preventDefault(){}});$('#copy').onclick();assert.equal(sent.length,before);document.querySelector=find
for(const broken of [undefined,{track(){throw Error('no')}},{track:()=>Promise.reject(Error('no'))}]){window.umami=broken;$('#order').href='';$('#order').onclick();assert($('#order').href.includes('?text='))}
console.log('Visit counting OK')`)
// A burner offers the waxes: on its page they go along with it, and in the basket they are asked for once
local={};sent.length=0
open(13,`const box=$('#melts'),chosen=v=>v.map(value=>({value})),offered=()=>panel.innerHTML.includes('id="waxes"'),asks=()=>$('#add').innerHTML.match(/· (.+)$/)[1].replace(/\\s/g,' ')
assert.equal(asks(),'17,90 €');assert.equal(box.hidden,true);assert(!box.innerHTML)
$('#extra').checked=true;$('.buy').onchange();assert.equal(asks(),'27,80 €');assert.equal(box.hidden,false);assert.equal(box.innerHTML.split('class="waxpick"').length-1,4)
assert.equal([...box.innerHTML.matchAll(/<option selected>([^<]+)/g)].map(m=>m[1]).join(),'Lavanda,Frutos del bosque,Vainilla,Eucalipto');assert.equal(box.innerHTML.split('<option').length-1,4*waxScents.length)
box.querySelectorAll=()=>chosen(['Rosas','Fresa ácida','Vainilla','Navideña']);$('#more').onclick();assert.equal(asks(),'45,70 €');$('#add').onclick()
assert.equal(basket.map(l=>l.n+' '+label(l)).join('|'),'2 Calabaza floral|1 Caja Pétalos · Rosas + Fresa ácida + Vainilla + Navideña');assert.equal(panel.innerHTML.split('class="line new"').length-1,2);assert(!offered());assert.equal($('#extra').checked,false)
assert.equal(JSON.stringify(sent.map(e=>[e[1].producto,e[1].unidades,e[1].origen])),'[["Calabaza floral",2,"ficha"],["Caja Pétalos",1,"quemador"]]')
save();restore();assert.equal(basket.length,2)
basket=[];take(17,0);assert(offered());assert(!panel.innerHTML.includes('/wax-melts/'));$('#waxes').onchange({target:{checked:true}});assert.equal($('#waxbox').hidden,false);assert($('#waxbox').innerHTML.includes('Añadir · 9,90'))
$('#waxbox').querySelectorAll=()=>chosen(['Lavanda','Sandía','Vainilla','Eucalipto']);added=null;melt($('#waxbox'),'cesta');save();cart();assert.equal(basket.length,2);assert(!offered());assert.equal(sent.at(-1)[1].origen,'cesta')
basket=[{i:5,j:0,s:'',n:2},{i:17,j:0,s:'',n:1}];cart();assert(offered());assert(panel.innerHTML.includes('para el 15 %'));basket=[{i:0,j:0,s:'',n:1}];cart();assert(!offered());basket=[{i:9,j:0,s:'Lavanda + Sandía + Vainilla + Eucalipto',n:1}];cart();assert(!offered());assert(panel.innerHTML.includes('¿Necesitas un quemador?'))
for(const p of products.slice(11)){const html=fs.readFileSync('dist'+p.url+'index.html','utf8');assert.equal(html.includes('id="extra"'),p.stock!==0,p.name);assert(!/id="extra"[^>]*checked/.test(html))}
console.log('Waxes with the burner OK')`)
// What sending costs and how it is paid is said beside the button of each piece and again in the basket, with the same words
local={}
open(1,`$('#add').onclick();for(const text of [shipping,paying])assert(panel.innerHTML.includes(text)&&text.length>40,text)
for(const p of products.filter(p=>p.price&&p.stock!==0)){const html=fs.readFileSync('dist'+p.url+'index.html','utf8').replaceAll('\u00a0',' ');for(const text of [shipping,paying])assert(html.includes(text),p.name)}
basket[0].n=10;basket.push({i:0,j:0,s:'',n:1});cart();assert(!panel.innerHTML.includes(shipping));assert(panel.innerHTML.includes(paying));console.log('Shipping and payment OK')`)
// Each piece shows two that go with it and two like it, never itself nor one sold out. What is sold out asks to be told
open(0,`const at=(html,title)=>html.split('<h2>'+title+'</h2>')[1].split('</section>')[0]
for(const p of products){const html=fs.readFileSync('dist'+p.url+'index.html','utf8'),pairs=['Combina con','Parecidos'].map(t=>[...at(html,t).matchAll(/<article class="tile">.*?href="([^"]+)"/g)].map(m=>m[1])),all=pairs.flat()
 assert.equal(pairs.map(x=>x.length).join(),'2,2',p.name);assert.equal(new Set([...all,p.url]).size,5,p.name);for(const u of all)assert(products.find(x=>x.url===u).stock!==0,p.name)
 const can=p.price&&p.stock!==0,asks=/class="cta" href="https:\\/\\/wa\\.me\\/34614432264\\?text=([^"]+)">Avísame/.exec(html)
 assert.equal(!!asks,!can,p.name);if(asks)assert(decodeURIComponent(asks[1]).includes('«'+p.name+'»'),p.name)}
console.log('What goes with each piece OK')`)
// The basket fits in a link and comes back as it was. Nobody's data goes in it, and the basket that was here is not lost
local={}
open(1,`$('#add').onclick();who=['Ana Ruiz','Calle Real 5','','ana@correo.es','36201'];put(basket,2,1,'',2);put(basket,5,10,'',3);put(basket,8,1,'',1);put(basket,9,0,"Santa's Cookies + Orange & Spices + Jazmín y sándalo + Melocotón",1);put(basket,12,0,'',2);save();cart()
const text=packed(),was=JSON.stringify(basket);assert(/^[\\w.-]+$/.test(text),text);for(const w of ['ana','ruiz','calle','36201'])assert(!text.includes(w),w)
assert.equal(JSON.stringify(unpacked(text)),was);for(const x of waxScents)assert.equal(waxScents.filter(w=>plain(w)===plain(x)).length,1,x);assert.equal(new Set(products.map(ident)).size,products.length)
let given;navigator.clipboard.writeText=async t=>given=t;$('#keep').onclick();assert.equal(given,'https://zagara.es/#cesta='+text)
const visit=t=>{location.hash='#cesta='+t;panel.innerHTML='';comeBack()}
visit(text);assert.equal(JSON.stringify(basket),was);assert(panel.innerHTML.includes('Subtotal'));assert(!panel.innerHTML.includes('Ya no queda todo'));assert.equal(sent.url,'/')
visit('vela-espiral..3');assert.equal(JSON.stringify(basket),was);assert(panel.innerHTML.includes('ya tienes otra cesta'));$('#stay').onclick();assert.equal(JSON.stringify(basket),was)
visit('vela-espiral..3');$('#use').onclick();assert.equal(basket.map(l=>l.n+' '+label(l)).join(),'3 Remolino de Seda');assert.equal(who[0],'Ana Ruiz')
basket=[];visit('vela-espiral..3_santorini..1_no-existe..1');assert.equal(basket.length,1);assert(panel.innerHTML.includes('Ya no queda todo'))
basket=[];visit('vela-espiral..2_santorini..1_vela-rosas-artesanal..1');panel.innerHTML='';visit('vela-rosas-artesanal..1_santorini..1_vela-espiral..2');assert(!panel.innerHTML.includes('otra cesta'));assert(panel.innerHTML.includes('Ya no queda todo'))
basket=[];visit('vela-espiral..50_taza-cafe..9');assert.equal(basket.map(l=>l.n).join(),'10,1');assert(panel.innerHTML.includes('Ya no queda todo'))
basket=[];for(const bad of ['santorini..1','vela-nudo-decorativa..1','vela-nudo-decorativa.rojo.1','ceras-aromaticas..1.lavanda','vela-espiral..-1','vela-espiral..1e9x','__','.'])visit(bad),assert.equal(basket.length,0,bad)
panel.innerHTML='';for(const bad of ['<img src=x>','%E0%A4%A','']){location.hash='#cesta='+bad;comeBack()}assert.equal(panel.innerHTML,'');console.log('Basket in a link OK')`)
// The order number lasts as long as the basket, also after opening the shop again
local={}
open(1,`$('#add').onclick();const text=()=>{$('#order').onclick();return new URL($('#order').href).searchParams.get('text')},id=()=>/^Pedido · (Z-\\d{4}-[2-9A-HJ-NP-Z]{4})$/m.exec(text())[1]
const first=id();assert.equal(id(),first);who[0]='Ana';save();cart();assert.equal(id(),first);restore();cart();assert.equal(id(),first)
adjust(0,1);const second=id();assert.notEqual(second,first);assert.equal(id(),second);adjust(0,-9);assert.equal(order.join(''),'')`)
local={zagara6:JSON.stringify({b:[{i:1,j:0,s:'',n:1}],w:['Ana']})}
open(1,`assert.equal(order.join(''),'');cart();assert(/^Z-/.test(orderNumber()));const kept=orderNumber();restore();assert.equal(orderNumber(),kept);console.log('Order number OK')`)
