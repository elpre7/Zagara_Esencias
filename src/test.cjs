const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs')
let local={},session={}
const storage=a=>({setItem:(k,v)=>a[k]=v,getItem:k=>a[k]})
function open(id,code,search=''){
 const els={},sel=s=>els[s]??={children:[],dataset:{id:String(id)},value:'0',showModal(){this.open=true},focus(){},addEventListener(){},setAttribute(){},removeAttribute(){}}
 sel('.thumbs').children=[0,1,2].map(n=>({dataset:{src:n},setAttribute(){},getAttribute(){return 'photo'}}))
 let querySelector=s=>s==='.hero'?null:sel(s)
 vm.runInNewContext(fs.readFileSync('dist/shop.js','utf8')+'\n'+code,{assert,URLSearchParams,localStorage:storage(local),sessionStorage:storage(session),document:{querySelector},window:{addEventListener(){}},location:{hash:'',search},fs,console})
}
open(0,`assert.equal(products.length,25);for(let p of products)assert(fs.existsSync('dist'+p.image)); for(let e of entries)assert(fs.existsSync('dist'+e.img));$('#more').onclick();$('#add').onclick();assert(panel.innerHTML.includes('27,80'));results('ambar');assert($('#results').innerHTML.includes('>Ámbar'));results('brownie');assert($('#results').innerHTML.includes('Wax melts'))`)
open(4,`$('#variant').value='1';$('#variant').onchange();$('#add').onclick();assert(panel.innerHTML.includes('Verde agua'));assert(panel.innerHTML.includes('33,70'))`)
open(11,`$('#variant').value='1';$('#variant').onchange();$('#add').onclick();assert(panel.innerHTML.includes('43,60'));adjust(0,-2);assert(panel.innerHTML.includes('15,80'))`)
open(7,`$('#variant').value='2';$('#variant').onchange();$('#add').onclick();assert(panel.innerHTML.includes('22,70'));assert(panel.innerHTML.includes('Lavanda y vainilla'));console.log('Totals, options, storage, search OK')`)
local={}
for(const [id,v,total] of [[1,0,'4,90'],[8,0,'2,90'],[9,0,'7,90'],[10,0,'4,90'],[10,1,'7,90'],[11,1,'9,90']]){
 local={}
 open(id,`if(${v}){$('#variant').value='${v}';$('#variant').onchange()}$('#add').onclick();assert(panel.innerHTML.includes('Subtotal sin envío <b>${total}'))`)
}
local={}
open(7,`
const fields=[0,1,2].map(value=>({dataset:{item:7},value}))
const form={querySelectorAll:()=>fields,querySelector:()=>({})}
addPack(form)
assert(panel.innerHTML.includes('17,60'))
const k=entries.findIndex(e=>e.i===7)
adjust(k,1);assert(panel.innerHTML.includes('24,50'))
adjust(k,2);assert(panel.innerHTML.includes('35,20'))
adjust(k,-4);assert(panel.innerHTML.includes('13,80'));assert(!panel.innerHTML.includes('−15 %'))
for(const q of ['sin olor','sin aroma','sin perfume','sin fragancia']){
 results(q);assert($('#results').innerHTML.includes('Nudo Eterno'));assert(!$('#results').innerHTML.includes('Ámbar'))
}
for(const q of ['flores','regalos','bodas','velas','cera aromática','azahar','verde','blanca','navidad','quemadores']){
 results(q);assert(!$('#results').innerHTML.includes('Sin coincidencias'),q)
}
assert.equal(products.filter(p=>!p.price).length,2)
`)
const data=JSON.parse(fs.readFileSync('dist/shop.js','utf8').split(',scents=')[1].split(';\n')[0])
for(const [slug,name,,,ids] of data)for(const id of ids){
 local={}
 open(id,`$('#add').onclick();assert(panel.innerHTML.toLowerCase().includes('${name.toLowerCase()}'));results('${name}');assert($('#results').innerHTML.includes(products[${id}].url+'?aroma=${slug}'))`,'?aroma='+slug)
}
console.log('Discounts, search and fragrance routes OK')
open(7,`assert(!shipping(5000).includes('🚚'));assert(shipping(5001).includes('🚚'))`)
