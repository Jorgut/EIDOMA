const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm');
class E{constructor(){this.children=[];this.attrs={};this.style={};this.dataset={};this.listeners={};this.classList={toggle:()=>{},add:()=>{},remove:()=>{}};this.textContent='';}append(...nodes){this.children.push(...nodes)}replaceChildren(...nodes){this.children=nodes}setAttribute(k,v){this.attrs[k]=v}addEventListener(k,v){this.listeners[k]=v}cloneNode(){return new E()}showModal(){this.open=true}close(){this.open=false}setPointerCapture(){}}
const els=new Map(),get=id=>{if(!els.has(id))els.set(id,new E());return els.get(id)};
const doc={getElementById:get,createElement:()=>new E(),createElementNS:()=>new E(),querySelector:get,addEventListener(){}};
const html=fs.readFileSync(__dirname+'/explore.html','utf8'), script=html.split('<script>')[1].split('</script>')[0], ctx=vm.createContext({document:doc,innerWidth:1400,Image:E,Date,Math,URL,Blob,setTimeout});
vm.runInContext(script,ctx);const run=s=>vm.runInContext(s,ctx);
assert.equal(run('data.length'),22);assert.equal(get('cards').children.length,22);
assert.equal(run('new Set(data.map(x=>x.id)).size'),22);
assert.equal(run('data.filter(d=>d.kind==="角色").length'),5);
run('select("dasha")');assert.equal(run('focus'),'dasha');assert.equal(get('cards').children.length,7);assert.equal(get('edges').children.length,6);
get('add').onclick();run('select("suit-professional")');get('add').onclick();run('select("standing")');get('add').onclick();get('export').onclick();
const recipe=JSON.parse(get('out').value);assert.equal(recipe.items['角色'].id,'dasha');assert.equal(recipe.items['服装'].id,'suit-professional');assert.equal(recipe.items['姿势'].id,'standing');assert.equal(recipe.characterIdentityLocked,true);assert.ok(!get('out').value.includes('base64'));
get('close').onclick();get('clear').onclick();assert.equal(run('Object.keys(recipe).length'),0);
get('grid').onclick();assert.equal(get('list').children.length,22);
get('query').oninput({target:{value:'Masha'}});assert.equal(get('list').children.length,1);
get('query').oninput({target:{value:''}});get('exp').onclick();get('plus').onclick();assert.equal(run('z'),1.15);get('center').onclick();assert.equal(run('z'),1);
console.log('PASS: 22 unique assets; focus graph (6 edges), recipe slots and export, clear, grid search, zoom/reset. DOM stub only, not visual browser QA.');
