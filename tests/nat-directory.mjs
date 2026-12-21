// Run from the source root after build. Test the deployed data and handlers without a live API.
import assert from 'node:assert/strict';
import vm from 'node:vm';
import fs from 'node:fs';
const read=p=>fs.readFileSync('dist/'+p,'utf8');
const page=read('tim-nha/index.html');
const projects=JSON.parse(read('tim-nha/projects.json'));
const codes=Object.keys(projects);
const pub=codes.filter(k=>projects[k].published);
const hub=read('bat-dong-san/du-an-theo-vung/index.html');
for(const key of pub)assert(hub.includes('/cam-nang/'+key+'/'),key);
const mapHTML=read('assets/tools/ban-do-du-an-hcm/index.html');
const maps={
 p:JSON.parse(mapHTML.match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)[1]),
 c:JSON.parse(read('assets/tools/ban-do-du-an-hcm/du-an-cam-nang.json'))
};
for(const [key,p] of Object.entries(projects)){
 if(p.map){
  const [scope,id]=p.map.href.split('#')[1].split('=');
  assert.equal(key,id);
  const pt=maps[scope].projects.find(x=>x.id===id);
  assert(pt&&!!(pt.approx||pt.posApprox)===p.map.approx);
 }
 if(p.saBan&&p.saBanTrang)assert(read('assets/tools/'+p.saBan+'/'+p.saBanTrang.split(/[?#]/)[0]).includes('nat-camera.js'),key);
 assert(fs.existsSync('dist'+p.thumbnail),key);
}
const dir='assets/tools/ban-do-quy-hoach/';
const data=JSON.parse(read(dir+'to.json'));
for(const s of data.to){
 assert(data.khu.some(x=>x.to.includes(s.slug)));
 assert(fs.existsSync('dist/'+dir+'anh/'+s.slug+'.webp'));
 assert.equal(fs.readdirSync('dist/'+dir+'to/'+s.slug,{recursive:true}).filter(x=>x.endsWith('.'+s.ext)).length,s.tiles);
}
for(const html of [mapHTML,read(dir+'index.html'),read('index.html'),page,hub]){
 for(const [,attrs,src] of html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)){
  if(!/src=|json|module/i.test(attrs))new vm.Script(src);
 }
}
console.log('✓',pub.length,'published profiles,',codes.filter(k=>projects[k].map).length,'map IDs and',data.to.length,'planning sheets');
class Element {
 constructor(){this.dataset={};this.value='';this.children=[];this.options=[];this.checked=false}
 append(...children){this.children.push(...children)}
 add(opt){this.options.push(opt)}
 replaceChildren(...children){this.children=children}
 setAttribute(k,v){this[k]=v}
 getAttribute(k){return this[k]}
 removeAttribute(k){delete this[k]}
 querySelector(){return this}
 querySelectorAll(){return []}
 scrollIntoView(){}
 insertRow(){const r=new Element();this.append(r);return r}
 createTHead(){return this.insertRow()}
 createTBody(){return this.insertRow()}
 insertCell(){return this.insertRow()}
}
const els=Object.fromEntries([...page.matchAll(/\bid="([^"]+)"/g)].map(m=>[m[1],new Element()]));
const store=new Map(),location=new URL('https://example.org/tim-nha/?compare=invalid,constructor,'+codes[0]+'&extra=private#'+codes[0]);
let share='';
const ctx=vm.createContext({
 document:{getElementById:id=>els[id],createElement:()=>new Element()},
 URL,URLSearchParams,location,history:{replaceState(_a,_b,url){location.href=new URL(url,location).href}},
 window:{addEventListener(){}},navigator:{clipboard:{writeText:t=>{share=t}}},
 Option:Element,Image:Element,localStorage:{setItem:(k,v)=>store.set(k,v),getItem:k=>store.get(k)},
 fetch:async url=>{assert.equal(url,'/tim-nha/projects.json');return {ok:true,json:async()=>projects}}
});
const run=s=>vm.runInContext(s,ctx);
run(read('assets/js/tim-nha.js'));
await new Promise(resolve=>setImmediate(resolve));
assert.equal(els.projectPicker.options.length,codes.length);
assert.equal(els.projectName.textContent,projects[codes[0]].name,els.checkedAt.textContent);
assert.equal(run('comparison.join()'),codes[0]);
els.tnAll.onclick();
assert.equal(els.grid.children.length,codes.length);
els.grid.children[0].children[1].children[0].onclick();
assert.equal(JSON.parse(store.get('nat-projects-v1')).length,1);
els.tnSaved.checked=true;els.tnSaved.onchange();
assert.equal(els.grid.children.length,1);
els.tnAll.onclick();
els.tnRegion.value=projects[codes[0]].region;els.tnRegion.onchange();
assert.equal(els.grid.children.length,codes.filter(k=>projects[k].region===els.tnRegion.value).length);
els.tnAll.onclick();els.tn3d.checked=true;els.tn3d.onchange();
assert.equal(els.grid.children.length,codes.filter(k=>projects[k].saBan&&projects[k].saBanTrang).length);
els.tnAll.onclick();
for(const k of codes.slice(1,4))run('compare('+JSON.stringify(k)+')');
assert.equal(run('comparison.length'),3);
assert.match(els.tnMessage.textContent,/Đã chọn 3/);
await els.compareShare.onclick();
assert.equal(new URL(share).searchParams.get('compare'),codes.slice(0,3).join(','));
assert(!share.includes('private'));
assert.equal(els.compare1.value,codes[0]);
assert.equal(els.compareShare.disabled,false);
els.compare3.value='';els.compare3.onchange();
assert.equal(run('comparison.length'),2);
els.compare2.value='';els.compare2.onchange();
assert(els.compareShare.disabled&&els.tnCompare.hidden);
els.tnClear.onclick();assert(els.tnCompare.hidden&&!location.searchParams.has('compare'));
console.log('✓ Directory, filters, saved profiles, 3-way comparison, share URL and reset');
for(const p of Object.values(projects)){
 if(!p.map?.metro1)continue;
 assert(!p.map.approx);
 const station=p.map.metro1;
 assert(maps.p.lines.find(l=>l.id==='m1'&&l.status==='van-hanh').stations.some(s=>s[0]===station.name));
 assert(Number.isFinite(station.km)&&station.km>=0);
}
const original=read('assets/js/article.js');
const contrast=original.slice(original.indexOf('  function lum('),original.indexOf('  function improve('));
const {lum,readable}=vm.runInNewContext(contrast+';({lum,readable})');
for(const bg of [[243,241,235],[255,253,248],[234,231,223]]){
 for(const fg of [[237,232,220],[200,153,58],[74,170,127],[176,80,64],[36,53,49]]){
  const result=readable(fg,bg)||fg;
  assert((lum(bg)+.05)/(lum(result)+.05)>=4.5);
 }
}
assert.equal(readable([237,232,220],[26,24,20]),null);
const viewSource=mapHTML.slice(mapHTML.indexOf(' function natView()'),mapHTML.indexOf(' const vmNote='));
const sat={},qh={},view=vm.runInNewContext(viewSource+';natView()',{
 URL,location,layerUI:{save:u=>u.searchParams.set('layers','qa')},document:{getElementById:id=>({value:'65',checked:id==='tod'})},
 map:{getCenter:()=>({lat:10.792,lng:106.722}),getZoom:()=>12.5,hasLayer:x=>x===sat},
 BASES:{'Vệ tinh':sat},QHSDD:qh,lineLayers:{m1:{on:true},m2:{on:false}}
});
assert.equal(view.searchParams.get('layers'),'qa');
assert.equal(view.searchParams.get('base'),'sat');
assert.equal(view.searchParams.get('view'),'10.792000,106.722000,12.5');
assert.equal(view.searchParams.get('lines'),'m1');
assert.equal(view.searchParams.get('qh'),'0');
assert.equal(view.searchParams.get('tod'),'1');
assert(!view.href.includes('private'));
console.log('✓ Metro references, legacy colour calculations and map share state');

const init=mapHTML.slice(mapHTML.indexOf(' var viewParams='),mapHTML.indexOf(' BASES[baseName].addTo'));
const apply=mapHTML.slice(mapHTML.indexOf(" const view=(viewParams.get('view')"),mapHTML.indexOf(' if(location.hash.length>2)setTimeout'));
function restore(search,hash=''){
 const res={};
 const controls={tod:{dispatchEvent(){res.tod=this.checked}}};
 vm.runInNewContext(init+'\n'+apply+'\nres.base=baseName;res.opacity=viewParams.get("opacity");',{
  res,URLSearchParams,location:{search,hash},map:{setView:(xy,z)=>res.coords=[...xy,z]},
  document:{getElementById:id=>controls[id]},Event:class {},closeSide(){},
  lineLayers:{m1:{on:false}},setLine:(id,v)=>res[id]=v
 });
 return res;
}
const legacy='?view=10.8,106.7,12&op=65&base=street&lines=m1&tod=1';
assert.deepEqual(restore(legacy),{base:'Bản đồ đường',opacity:'65',coords:[10.8,106.7,12],m1:true,tod:true});
assert(!restore(legacy,'#p=the-marq').coords);
for(const v of ['90,100,15','10,181,10','10,106,-1','10,106,20','10,,10','NaN,106,12','10,100']){
 assert(!restore('?view='+v).coords,v);
}
assert.equal(restore(legacy+'&opacity=30').opacity,'30');
for(const id of codes)assert.equal(hub.includes('/cam-nang/'+id+'/'),projects[id].published,id);
console.log('✓ Map URL bounds, hash priority, legacy aliases and publication rules');
