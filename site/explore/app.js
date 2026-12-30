const $=id=>document.getElementById(id);
const V=$('viewport'), W=$('world'), N=$('nodes'), M=$('map'), L=$('list'), F=$('focus'), R=$('ring'), LINKS=$('links');
const reduce=matchMedia('(prefers-reduced-motion: reduce)');
const d=await fetch('data.json').then(r=>{if(!r.ok)throw Error('Sample data could not load');return r.json()});
const original=d.nodes;const data=original.slice();
if(new URLSearchParams(location.search).get('stress')==='400'){document.querySelector('.sample').textContent='SYNTHETIC STRESS TEST · 400 NODES';
 const outfits=original.filter(n=>n.type==='outfit');
 for(let i=0;data.length<400;i++){const n=outfits[i%outfits.length],j=Math.floor(i/outfits.length),col=i%18;data.push({...n,id:'stress-'+i,name:n.name+' · test '+i,x:-900+col*155,y:850+j*195,status:'Synthetic test duplicate; not wardrobe data'});}
}
const byId=new Map(data.map(n=>[n.id,n])), chars=original.filter(n=>n.type==='character');
const characterFor=n=>byId.get(n.character);
for(const c of chars){$('character').add(new Option(c.name,c.id))}
for(const c of [...new Set(original.map(n=>n.category))].sort()) $('category').add(new Option(c,c));
for(const t of ['character','outfit','pose','portrait']) $('type').add(new Option(t[0].toUpperCase()+t.slice(1),t));
let camera={x:0,y:0,z:.85}, state={q:'',character:'',category:'',type:'',mode:'canvas',selected:null}, stack=[], saved=null, filtered=data, nodes=new Map(), raf=0, motion=0, drag=null, pointers=new Map(), lastPinch=null, suppressed=0, frameTimes=[], collect=false, lastFrame=0;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const h=n=>n.type==='character'?n.height*2.2+92:172;
const top=n=>n.type==='character'?-n.height*2.2:n.y;
const width=n=>n.type==='character'?154:114;
function announce(s){$('live').textContent=s;}
function home(){$('app').classList.remove('navigated');const w=V.clientWidth,h=V.clientHeight;const z=w<620?.65:Math.min(.78,(w-130)/1914);camera={z,x:w<620?w*.52:w*.50-880*z,y:h*(w<620?.69:.58)};state.selected=null}
function kind(n){return n.type==='character'?'Identity':n.type==='outfit'?'Outfit':n.type==='pose'?'Pose':'Portrait'}
function thumb(n){
 const t=document.createElement('div');t.className='thumb';
 if(n.asset){let im=document.createElement('img');im.src=n.asset;im.loading='lazy';im.decoding='async';im.alt=n.name;t.append(im)}
 else {let p=document.createElement('div');p.className='placeholder';p.innerHTML=n.type==='pose'?'<div>○<br><span>POSE CONCEPT</span></div>':'<div>◇<br><span>DESIGN SAMPLE</span></div>';t.append(p)}
 return t;
}
function meta(n,detail=false){
 const m=document.createElement('div');m.className='meta';const k=document.createElement('span');k.className='kind';k.textContent=kind(n);const s=document.createElement('strong');s.textContent=n.name;const sm=document.createElement('small');
 sm.textContent=n.type==='character'?(n.height+' cm · '+n.age+' yr · EU '+n.shoe):[n.category,characterFor(n)?.name].filter(Boolean).join(' · ');
 m.append(k,s,sm);
 if(detail){let p=document.createElement('small');p.textContent=n.status;m.append(p)}
 return m;
}
function mkNode(n){
 const b=document.createElement('button');b.className='node '+n.type;b.dataset.id=n.id;b.setAttribute('aria-label',n.name+', '+kind(n)); b.append(thumb(n),meta(n));if(n.type==='character')b.querySelector('.meta small').textContent=n.height+' cm';
 b.style.left=n.x+'px';b.style.top=top(n)+'px';if(n.type==='character'){b.style.height=h(n)+'px';b.firstChild.style.height=n.height*2.2+'px';b.firstChild.style.flex='none'}
 b.addEventListener('click',()=>{if(performance.now()<suppressed)return;openFocus(n.id)});return b;
}
function matches(n){const q=state.q.trim().toLowerCase();return (!state.character||n.character===state.character||n.type==='pose'&&n.cluster===state.character)&&(!state.type||n.type===state.type)&&(!state.category||n.category===state.category)&&(!q||[n.name,n.category,n.type,characterFor(n)?.name,n.status].join(' ').toLowerCase().includes(q))}
function semantic(n){
 // When the user makes an explicit search or type selection, reveal matching nodes at any scale.
 if(state.q||state.type||state.category)return true;
 if(camera.z<.47)return n.type==='character';if(camera.z<.92)return n.type==='character'||n.type==='outfit';return true;
}
function boundsVisible(n,w,hv){let x=camera.x+n.x*camera.z,y=camera.y+top(n)*camera.z;const pad=200;return x+width(n)/2*camera.z>-pad&&x-width(n)/2*camera.z<w+pad&&y+h(n)*camera.z>-pad&&y<hv+pad}
function render(){
 raf=0;let now=performance.now();if(lastFrame&&now-lastFrame<150){frameTimes.push(now-lastFrame);if(frameTimes.length>180)frameTimes.shift()}else frameTimes=[];lastFrame=now;
 W.style.transform='translate3d('+camera.x+'px,'+camera.y+'px,0) scale('+camera.z+')';
 const visible=new Set();for(const n of filtered){if(!semantic(n)||!boundsVisible(n,V.clientWidth,V.clientHeight))continue;visible.add(n.id);if(!nodes.has(n.id)){let b=mkNode(n);N.append(b);nodes.set(n.id,b)}}
 for(const [id,e] of nodes){if(!visible.has(id)){e.remove();nodes.delete(id)}else{const n=byId.get(id),x=camera.x+n.x*camera.z,y=camera.y+top(n)*camera.z;e.tabIndex=(x>=0&&x<=V.clientWidth&&y+h(n)*camera.z>100&&y<V.clientHeight-45)?0:-1}}
 $('zoom').value=Math.round(camera.z*100)+'%';$('level').textContent=camera.z<.47?'IDENTITY':camera.z<.92?'WARDROBE':'DETAIL';drawMap();V.dataset.camera=JSON.stringify(camera);V.dataset.rendered=String(nodes.size);V.dataset.frameTimes=JSON.stringify(frameTimes);
}
function schedule(){if(!raf)raf=requestAnimationFrame(render)}
function stop(){if(motion){cancelAnimationFrame(motion);motion=0}}
function zoomAt(f,x,y){$('app').classList.add('navigated');const z=clamp(camera.z*f,.19,2.7),ratio=z/camera.z;camera.x=x-(x-camera.x)*ratio;camera.y=y-(y-camera.y)*ratio;camera.z=z;schedule()}
function pan(x,y){if(x||y)$('app').classList.add('navigated');camera.x+=x;camera.y+=y;schedule()}
function moveTo(n){$('app').classList.add('navigated');stop();const z=Math.max(camera.z,n.type==='character'?.72:1.02);camera={z,x:V.clientWidth*.5-n.x*z,y:V.clientHeight*.52-(top(n)+h(n)/2)*z};state.selected=n.id;schedule()}
function fit(){$('app').classList.add('navigated');stop();const arr=filtered.length?filtered:original;const left=Math.min(...arr.map(n=>n.x-width(n)/2)),right=Math.max(...arr.map(n=>n.x+width(n)/2)),t=Math.min(...arr.map(top)),b=Math.max(...arr.map(n=>top(n)+h(n)));let w=V.clientWidth,hv=V.clientHeight,z=clamp(Math.min((w-36)/(right-left),(hv-(w<620?195:120))/(b-t)),.19,1);camera={z,x:w/2-(left+right)/2*z,y:hv*.57-(t+b)/2*z};schedule();announce('Fit all references')}
function drawMap(){let ctx=M.getContext('2d'),w=M.width,h=M.height;ctx.clearRect(0,0,w,h);ctx.fillStyle='#21182d';ctx.fillRect(0,0,w,h);let minX=-300,maxX=2160,minY=-650,maxY=750;if(data.length>35){maxY=5500;minX=-950}
 const sx=x=>(x-minX)/(maxX-minX)*w,sy=y=>(y-minY)/(maxY-minY)*h;ctx.strokeStyle='#ba905b';ctx.beginPath();ctx.moveTo(0,sy(0));ctx.lineTo(w,sy(0));ctx.stroke();
 for(const n of filtered){ctx.fillStyle=n.type==='character'?'#e2bc80':n.type==='outfit'?'#a88ed9':'#705d89';ctx.fillRect(sx(n.x)-1,sy(top(n)+hFor(n)/2)-1,n.type==='character'?4:2,n.type==='character'?4:2)}
 let x=sx(-camera.x/camera.z),y=sy(-camera.y/camera.z),x2=sx((V.clientWidth-camera.x)/camera.z),y2=sy((V.clientHeight-camera.y)/camera.z);ctx.strokeStyle='#f4eefc';ctx.strokeRect(x,y,x2-x,y2-y);M.dataset.bounds=JSON.stringify({minX,maxX,minY,maxY});
}
function hFor(n){return h(n)}
function minimap(e){$('app').classList.add('navigated');const b=M.getBoundingClientRect(),p=JSON.parse(M.dataset.bounds);const fx=clamp((e.clientX-b.left)/b.width,0,1),fy=clamp((e.clientY-b.top)/b.height,0,1);stop();camera.x=V.clientWidth/2-(p.minX+fx*(p.maxX-p.minX))*camera.z;camera.y=V.clientHeight/2-(p.minY+fy*(p.maxY-p.minY))*camera.z;schedule()}
M.addEventListener('click',minimap);$('mini').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();fit()}});
function resultList(){L.replaceChildren();const head=document.createElement('div');head.className='list-head';const title=document.createElement('h2');title.textContent='Reference library';const count=document.createElement('span');count.textContent=filtered.length+' results';head.append(title,count);L.append(head);const grid=document.createElement('div');grid.className='list-grid';for(const n of filtered){let b=document.createElement('button');b.className='list-card';b.dataset.id=n.id;b.append(thumb(n),meta(n,true));b.addEventListener('click',()=>openFocus(n.id));grid.append(b)}if(!filtered.length){let p=document.createElement('p');p.className='empty';p.textContent='No references match. Try clearing a filter.';grid.append(p)}L.append(grid)}
function setMode(mode){state.mode=mode;$('app').classList.toggle('hide-chrome',mode==='list');L.hidden=mode!=='list';V.hidden=mode==='list';$('mode').textContent=mode==='list'?'Explore':'List';$('mode').setAttribute('aria-pressed',mode==='list');if(mode==='list')resultList();else schedule()}
function updateFilters(locate=false){filtered=data.filter(matches);$('count').textContent=filtered.length;$('count-label').textContent=filtered.length===1?' reference':' references';announce(filtered.length+' matching references');if(state.mode==='list')resultList();else {if(locate&&filtered.length)moveTo(filtered[0]);schedule()}}
for(const id of ['search','character','category','type']) $(id).addEventListener(id==='search'?'input':'change',()=>{if(saved)exitFocus(false);state[id==='search'?'q':id]=$(id).value;updateFilters(true)});
$('search').addEventListener('keydown',e=>{if(e.key==='Enter'&&filtered[0]){e.preventDefault();if(state.mode==='canvas'){moveTo(filtered[0]);requestAnimationFrame(()=>nodes.get(filtered[0].id)?.focus())}else L.querySelector('button')?.focus()}});
$('mode').onclick=()=>{if(saved)exitFocus(false);setMode(state.mode==='canvas'?'list':'canvas')};
function relation(a,b){if(a.id===b.id)return null;
 if(a.type==='character'&&b.type==='character'&&Math.abs(a.height-b.height)<=5)return {reason:'Adjacent height · '+Math.abs(a.height-b.height)+' cm',score:52};
 if(a.character&&a.character===b.character){if(a.type==='portrait'||b.type==='portrait')return {reason:'Same identity · portrait',score:96};return {reason:'Same character',score:a.type==='character'||b.type==='character'?100:77}}
 if(a.type==='outfit'&&b.type==='outfit'&&a.category===b.category)return {reason:'Same category · '+a.category,score:68};
 if(a.type==='outfit'&&b.type==='pose'&&a.poses?.includes(b.pose)||b.type==='outfit'&&a.type==='pose'&&b.poses?.includes(a.pose))return {reason:'Compatible sample pose',score:84};
 if(a.type==='pose'&&b.type==='pose'&&a.category===b.category)return {reason:'Same pose category',score:60};
 return null;
}
function related(n){const ranked=original.map(b=>({n:b,r:relation(n,b)})).filter(x=>x.r).sort((a,b)=>b.r.score-a.r.score||a.n.id.localeCompare(b.n.id));const result=[];for(const type of ['character','portrait','outfit','pose']){const x=ranked.find(x=>x.n.type===type);if(x)result.push(x)}for(const x of ranked)if(result.length<6&&!result.includes(x))result.push(x);return result}
function focusLayout(){
 if(!saved)return;const mobile=innerWidth<=800;R.replaceChildren();LINKS.replaceChildren();const n=byId.get(stack.at(-1));if(!n)return;
 let center=document.createElement('article');center.className='focus-card';center.tabIndex=0;center.dataset.id=n.id;center.append(thumb(n),meta(n,true));R.append(center);
 const w=F.clientWidth,hv=F.clientHeight,cx=w/2,cy=hv*.48;center.style.left=cx+'px';center.style.top=cy+'px';
 const rel=related(n),rx=Math.min(w*.36,w/2-87),ry=Math.min(hv*.34,hv/2-98);
 rel.forEach(({n:b,r},i)=>{const angle=(-90+i*360/Math.max(1,rel.length))*Math.PI/180;let x=cx+rx*Math.cos(angle),y=cy+ry*Math.sin(angle);
 // On compact desktop, stagger the top/bottom cards horizontally so they never cover the center.
 if(Math.abs(x-cx)<135){x+=i%2===0?-Math.min(160,w*.17):Math.min(160,w*.17)}
 let button=document.createElement('button');button.className='related';button.dataset.id=b.id;button.style.left=x+'px';button.style.top=y+'px';const reason=document.createElement('span');reason.className='reason';reason.textContent=r.reason;button.append(thumb(b),meta(b),reason);button.onclick=()=>openFocus(b.id);R.append(button);
 if(!mobile){let line=document.createElementNS('http://www.w3.org/2000/svg','line');line.setAttribute('x1',cx);line.setAttribute('y1',cy);line.setAttribute('x2',x);line.setAttribute('y2',y);line.setAttribute('stroke','#ae8ac978');line.setAttribute('stroke-width','1.3');LINKS.append(line)}});
 $('history').replaceChildren();stack.forEach((id,i)=>{let b=document.createElement('button');b.textContent=byId.get(id).name;b.onclick=()=>{stack=stack.slice(0,i+1);focusLayout();R.querySelector('.focus-card').focus()};$('history').append(b)});$('back').disabled=stack.length<2;F.scrollTop=0;announce(n.name+' · '+rel.length+' related references');
}
function openFocus(id){stop();if(!saved){saved={camera:{...camera},mode:state.mode,selection:state.selected,origin:id,navigated:$('app').classList.contains('navigated')};stack=[];V.inert=true;L.inert=true;F.hidden=false;$('breadcrumbs').hidden=false;$('app').classList.add('hide-chrome')}stack.push(id);state.selected=id;focusLayout();R.querySelector('.focus-card').focus()}
function exitFocus(restore=true){if(!saved)return;const s=saved;saved=null;stack=[];F.hidden=true;$('breadcrumbs').hidden=true;V.inert=false;L.inert=false;camera={...s.camera};state.selected=s.selection;$('app').classList.toggle('navigated',s.navigated);setMode(s.mode);if(restore){requestAnimationFrame(()=>{if(s.mode==='canvas'){if(nodes.get(s.origin))nodes.get(s.origin).focus({preventScroll:true});else V.focus({preventScroll:true})}else L.querySelector('[data-id="'+s.origin+'"]')?.focus({preventScroll:true})})}announce('Returned to exact canvas position')}
$('exit').onclick=()=>exitFocus();$('back').onclick=()=>{if(stack.length>1){stack.pop();state.selected=stack.at(-1);focusLayout();R.querySelector('.focus-card').focus()}};
const pt=e=>({x:e.clientX,y:e.clientY,t:performance.now()});
function pin(){const [a,b]=[...pointers.values()];return {x:(a.x+b.x)/2,y:(a.y+b.y)/2,d:Math.hypot(a.x-b.x,a.y-b.y)}}
V.addEventListener('pointerdown',e=>{if(saved||state.mode!=='canvas'||e.button!==0&&e.pointerType==='mouse')return;stop();pointers.set(e.pointerId,pt(e));if(pointers.size===1)drag={id:e.pointerId,start:pt(e),last:pt(e),vx:0,vy:0,moved:false};if(pointers.size===2){lastPinch=pin();drag=null;V.classList.add('dragging');suppressed=performance.now()+500;for(const id of pointers.keys())try{V.setPointerCapture(id)}catch{}}});
V.addEventListener('pointermove',e=>{if(!pointers.has(e.pointerId))return;pointers.set(e.pointerId,pt(e));if(pointers.size===2){let p=pin();if(lastPinch&&lastPinch.d>0){pan(p.x-lastPinch.x,p.y-lastPinch.y);zoomAt(p.d/lastPinch.d,p.x,p.y)}lastPinch=p;suppressed=performance.now()+400;return}
 if(!drag||drag.id!==e.pointerId)return;let p=pt(e), dx=p.x-drag.last.x,dy=p.y-drag.last.y;if(!drag.moved&&Math.hypot(p.x-drag.start.x,p.y-drag.start.y)>6){drag.moved=true;V.classList.add('dragging');try{V.setPointerCapture(e.pointerId)}catch{};dx=p.x-drag.start.x;dy=p.y-drag.start.y}
 if(drag.moved){const dt=Math.max(8,p.t-drag.last.t);drag.vx=.45*drag.vx+.55*dx/dt;drag.vy=.45*drag.vy+.55*dy/dt;pan(dx,dy);suppressed=performance.now()+350;}drag.last=p});
function release(e,cancel=false){if(!pointers.has(e.pointerId))return; pointers.delete(e.pointerId);lastPinch=null;V.classList.remove('dragging');if(pointers.size){const [id,p]=[...pointers][0];drag={id,start:p,last:p,vx:0,vy:0,moved:true};return}
 if(drag?.moved){suppressed=performance.now()+350;if(!cancel&&!reduce.matches&&performance.now()-drag.last.t<110){let vx=clamp(drag.vx,-2.7,2.7),vy=clamp(drag.vy,-2.7,2.7),last=performance.now();function tick(t){let dt=Math.min(34,t-last);last=t;pan(vx*dt,vy*dt);let decay=Math.exp(-dt/165);vx*=decay;vy*=decay;if(Math.hypot(vx,vy)>.025)motion=requestAnimationFrame(tick);else motion=0}motion=requestAnimationFrame(tick)}}drag=null;}
V.addEventListener('pointerup',e=>release(e));V.addEventListener('pointercancel',e=>release(e,true));V.addEventListener('lostpointercapture',e=>release(e,true));
V.addEventListener('wheel',e=>{e.preventDefault();stop();let scale=e.deltaMode===1?16:e.deltaMode===2?V.clientHeight:1;if(e.ctrlKey||e.metaKey)zoomAt(Math.exp(-e.deltaY*scale*.002),e.clientX,e.clientY);else pan(-e.deltaX*scale,-e.deltaY*scale)},{passive:false});
$('plus').onclick=()=>{stop();zoomAt(1.25,V.clientWidth/2,V.clientHeight/2)};$('minus').onclick=()=>{stop();zoomAt(.8,V.clientWidth/2,V.clientHeight/2)};$('fit').onclick=fit;$('reset').onclick=()=>{stop();home();schedule();announce('Home view restored')};
document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(saved){exitFocus();e.preventDefault()}return}if(saved||state.mode!=='canvas'||['INPUT','SELECT','BUTTON'].includes(document.activeElement?.tagName))return;let dx=0,dy=0;if(e.key==='ArrowLeft')dx=80;else if(e.key==='ArrowRight')dx=-80;else if(e.key==='ArrowUp')dy=80;else if(e.key==='ArrowDown')dy=-80;else if(e.key==='+'||e.key==='=')zoomAt(1.25,V.clientWidth/2,V.clientHeight/2);else if(e.key==='-')zoomAt(.8,V.clientWidth/2,V.clientHeight/2);else if(e.key==='0')home();else return;e.preventDefault();pan(dx,dy)});
addEventListener('resize',()=>{if(saved)focusLayout();schedule()});
home();updateFilters();setMode('canvas');
// Read-only QA observations, exposed only in this local sample prototype.
window.eidomaQA={get:()=>({camera:{...camera},selected:state.selected,mode:state.mode,stack:stack.slice(),rendered:nodes.size,matching:filtered.length,semantic:$('level').textContent}),startFrames:()=>{collect=true;frameTimes=[];lastFrame=0},stopFrames:()=>{collect=false;return frameTimes.slice()},relations:id=>related(byId.get(id)).map(({n,r})=>({id:n.id,reason:r.reason}))};
