const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs')
let local={}
const storage=a=>({setItem:(k,v)=>a[k]=v,getItem:k=>a[k]})
function open(id,code,search=''){
 const els={},sel=s=>els[s]??={children:[],dataset:{id:String(id)},value:'0',showModal(){this.open=true},focus(){},addEventListener(){},setAttribute(){},removeAttribute(){}}
 sel('.thumbs').children=[0,1,2].map(n=>({dataset:{src:n},setAttribute(){},getAttribute(){return 'photo'}}))
 sel('#panel').textContent='';let querySelector=s=>s==='.hero'||s==='#pause'?null:sel(s)
 const picks=['Lavanda','Sandía','Vainilla','Eucalipto'].map(value=>({value,parentNode:{}})),querySelectorAll=s=>id===9&&s==='.waxpick'?picks:[]
 vm.runInNewContext(fs.readFileSync('dist/shop.js','utf8')+'\n'+code,{assert,URL,URLSearchParams,localStorage:storage(local),document:{querySelector,querySelectorAll},window:{addEventListener(){},matchMedia:()=>({matches:true})},location:{search},fs,console})
}
open(0,`assert.equal(products.length,23);for(let p of products)assert(fs.existsSync('dist'+p.image)); $('#more').onclick();$('#add').onclick();assert(panel.innerHTML.includes('27,80'));results('ambar');assert($('#results').innerHTML.includes('>Ámbar'));results('brownie');assert($('#results').innerHTML.includes('Caja Pétalos'))`)
open(2,`$('#variant').value='1';$('#variant').onchange();$('#add').onclick();assert(panel.innerHTML.includes('Verde agua'));assert(panel.innerHTML.includes('33,70'))`)
open(9,`$('#add').onclick();assert(panel.innerHTML.includes('43,60'));adjust(0,-2);assert(panel.innerHTML.includes('15,80'))`)
open(5,`$('#variant').value='2';$('#variant').onchange();$('#add').onclick();assert(panel.innerHTML.includes('22,70'));assert(panel.innerHTML.includes('Lavanda y vainilla'));console.log('Totals, options, storage, search OK')`)
local={}
for(const [id,v,total] of [[1,0,'4,90'],[6,0,'2,90'],[7,0,'7,90'],[8,0,'4,90'],[8,1,'7,90'],[9,0,'9,90']]){
 local={}
 open(id,`if(${v}){$('#variant').value='${v}';$('#variant').onchange()}$('#add').onclick();assert(panel.innerHTML.includes('Subtotal sin envío <b>${total}'))`)
}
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
console.log('Discounts, search and fragrance routes OK')
open(5,`assert(!shipping(5000).includes('🚚'));assert(shipping(5001).includes('🚚'))`)
local={}
open(9,`$('#add').onclick();assert(panel.innerHTML.includes('Lavanda + Sandía + Vainilla + Eucalipto'));document.querySelectorAll('.waxpick')[0].value='Fresia';$('#add').onclick()
assert(panel.innerHTML.includes('Fresia + Sandía'));assert.equal(basket.length,2);assert(panel.innerHTML.includes('19,80'))
for(const [q,name] of [['vlea','Rosa de Azahar'],['quemadro','Casita Santorini'],['lavnada','Lavanda especiada'],['jardin de rozas','Jardín de Rosas']]){results(q);assert($('#results').innerHTML.includes(name),q)}
results('zzzzzz');assert($('#results').innerHTML.includes('Sin coincidencias'))`)
open(9,`assert.equal(basket.length,2);adjust(0,-1);assert.equal(basket.length,1);const lit=total=>progress(total).split('class="lit').length-1;assert.equal([0,999,1000,4999,5000,5001,9000].map(lit).join(),'0,0,1,4,4,5,5');assert(progress(5000).includes('0,01'));assert(progress(5001).includes('Envío gratis'))`)
local={zagara6:JSON.stringify({b:[{i:9,j:0,s:'<img>',n:1}]})}
open(9,`assert.equal(basket.length,0);console.log('Wax melt scents, typing slips and saved baskets OK')`)
local={}
open(1,`$('#add').onclick();gift='Envoltorio de regalo';who=['Ana & Luis','Vigo',' '];save();restore();cart();$('#order').onclick()
const url=new URL($('#order').href);assert.equal(url.host+url.pathname,'wa.me/34614432264')
const text=url.searchParams.get('text');for(const part of ['1 × Remolino de Seda','4,90','Nombre · Ana & Luis','Localidad · Vigo','Regalo · Envoltorio'])assert(text.includes(part),part)
assert(!text.includes('Envío gratis'));assert(!text.includes('Fecha'));basket[0]={i:0,j:0,s:'',n:4};cart();$('#order').onclick();assert(new URL($('#order').href).searchParams.get('text').includes('Envío gratis'));console.log('WhatsApp order OK')`)
local={}
open(7,`for(let k=0;k<12;k++)$('#more').onclick();$('#add').onclick();assert.equal(basket[0].n,10);assert(panel.innerHTML.includes(full))
adjust(0,1);assert.equal(basket[0].n,10);assert(!put(basket,2,0,'',1));products[12].stock=null;assert(put(basket,12,0,'',1));update();assert($('#add').disabled)
adjust(0,-1);assert(!panel.innerHTML.includes(full));assert(put(basket,2,0,'',1));save()`)
local={zagara6:JSON.stringify({b:[{i:0,j:0,s:'',n:8},{i:12,j:0,s:'',n:12},{i:2,j:0,s:'',n:6},{i:7,j:0,s:'',n:1}]})}
open(0,`products[12].stock=null;restore();assert.equal(basket.map(l=>l.n).join(),'8,12,2');products[12].stock=1;restore();assert.equal(basket.map(l=>l.n).join(),'8,1,2');products[12].stock=0;restore();assert.equal(basket.map(l=>l.n).join(),'8,2');console.log('Ten candles per order OK')`)
open(2,`const photo={src:'/img/vela-nudo-crema-820.webp',srcset:[440,820,1152].map(w=>'/img/vela-nudo-crema-'+w+'.webp '+w+'w').join(', ')}
const select={value:'1',selectedOptions:[{text:'Verde agua'}],form:{querySelector:()=>photo}}
knotPhoto(select);assert(!/crema/.test(photo.src+photo.srcset));assert.equal(photo.alt,'Nudo Eterno · Verde agua')
for(const url of (photo.src+' '+photo.srcset).match(/\\/img\\S+/g))assert(fs.existsSync('dist'+url),url)
select.value='0';knotPhoto(select);assert(!/menta/.test(photo.src+photo.srcset));console.log('Knot photo follows its colour OK')`)
local={}
open(12,`products.forEach((p,i)=>{
 if(p.stock==null)return
 const html=fs.readFileSync('dist'+p.url+'index.html','utf8')
 assert(html.includes(p.note));assert.equal(html.includes('id="add"'),p.stock>0,p.name)
 assert(!put([],i,0,'',p.stock+1));if(p.stock)assert(put([],i,0,'',p.stock))
});console.log('Stock OK')`)
