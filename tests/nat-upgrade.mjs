// Regression tests for NAT 2.102.0. No dependencies, networks, or browser required.
// Run after build. VM gesture/theme checks cover control logic, not visual rendering or GPU.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import {fileURLToPath} from 'node:url';
const root=path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const cfg=JSON.parse(read('site.config.json'));
const home=read('dist/index.html'), dir=read('dist/tim-nha/index.html'), sitemap=read('dist/sitemap.xml');
const published=cfg.timNha?.congBo!==false;
const zone=JSON.parse(read('data/categories.json')).find(x=>x.layout==='zones');
const count=new Set(zone.items.flatMap(x=>(x.projects||[]).map(y=>y.article))).size;
assert.equal((home.match(/class="chapter"/g)||[]).length,5);
assert(home.includes(`${zone.items.length} vùng · ${count} dự án`));
const quick=home.match(/<nav class="nat-quick"[\s\S]*?<\/nav>/)[0];
const links=[...quick.matchAll(/href="([^"]+)"/g)].map(m=>m[1]);
assert.equal(links.length,published?7:6);
for(const link of links) assert(fs.existsSync(path.join(root,'dist',link,'index.html')),link);
assert.equal(links.includes('/tim-nha/'),published);
assert.equal((dir.match(/rel="canonical"/g)||[]).length,1);
assert(dir.includes('rel="canonical" href="https://nguyenanhtu.vn/tim-nha/"'));
assert.equal(/<meta name="robots" content="[^"]*noindex/.test(dir),!published);
const locations=[...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1]);
assert.equal(new Set(locations).size,locations.length);
assert.equal(locations.includes('https://nguyenanhtu.vn/tim-nha/'),published);
const articles=new Map(JSON.parse(read('data/articles.json')).map(a=>[a.slug,a]));
const profileLinks=dir.match(/<details><summary>Hồ sơ dự án có thể đọc không cần sa bàn<\/summary>[\s\S]*?<\/details>/);
assert.equal(!!profileLinks,published);
if(profileLinks) for(const m of profileLinks[0].matchAll(/href="\/cam-nang\/([^/]+)\/"/g)) assert.equal(articles.get(m[1])?.status,'published');
console.log('✓ Route, sitemap, publication flag, project count and static directory');
const theme=read('templates/partials/theme-head.html').match(/<script>([\s\S]*)<\/script>/)[1];
function themeCase(stored,classes=[],systemLight=false){
 const root={classList:classes,dataset:{}}, events={}, media={}, choice={parentElement:{hidden:true},addEventListener:(n,f)=>events[n]=f};
 const meta={}, values=new Map([['nat-reading-theme',stored]]);
 const doc={documentElement:root,querySelector:()=>meta,getElementById:()=>choice,addEventListener:(n,f)=>events[n]=f};
 const m={matches:systemLight,addEventListener:(n,f)=>media[n]=f};
 vm.runInNewContext(theme,{document:doc,localStorage:{getItem:k=>values.get(k),setItem:(k,v)=>values.set(k,v)},matchMedia:()=>m,addEventListener:(n,f)=>events[n]=f});
 events.DOMContentLoaded?.();
 return {root,events,media,choice,meta,values,m};
}
let t=themeCase(null);assert.equal(t.root.dataset.natTheme,'dark');
t.choice.value='light';t.events.change();assert.equal(t.root.dataset.natTheme,'light');assert.equal(t.values.get('nat-reading-theme'),'light');
t=themeCase('light');assert.equal(t.choice.value,'light');assert.equal(t.root.dataset.natTheme,'light');
t.choice.value='system';t.events.change();assert.equal(t.root.dataset.natTheme,'dark');t.m.matches=true;t.media.change();assert.equal(t.root.dataset.natTheme,'light');
t=themeCase('light',['theme-norton-park']);assert.equal(t.root.dataset.natTheme,undefined);assert(t.choice.parentElement.hidden);
console.log('✓ Theme defaults, preference persistence, OS change and custom skin exclusion');
for(const folder of ['casa-blanca','nam-mekong']){
 const source=read('assets/tools/'+folder+'/showroom.js');
 const start=source.indexOf('// NAT 2.102.0: explicit touch');
 const end=source.indexOf("canvas.addEventListener('pointerleave'",start);
 assert(start>=0&&end>start);
 const listeners={},buttonEvents={},stats={picks:0,pans:0};
 const button={setAttribute(){},addEventListener(n,f){buttonEvents[n]=f;}};
 const canvas={addEventListener:(n,f)=>listeners[n]=f,setPointerCapture(){},classList:{add(){},remove(){}}};
 const C={tx:0,ty:0,dist:100,yaw:0,pitch:1},T={...C};
 const env={document:{querySelector:()=>({append(){}}),createElement:()=>button},canvas,C,T,ptrs:new Map(),down:null,hai:null,dirty:false,hoverReq:null,quan:null,vetKeo:[],reduce:true,XA_NHAT:7900,performance:{now:()=>10},tiaMatDat:(x,y)=>[x,y],keoTheoDiem:()=>stats.pans++,datTam(){},clickAt:()=>stats.picks++,$:()=>({hidden:false})};
 vm.createContext(env);vm.runInContext(source.slice(start,end),env);
 const fire=(type,id=1,x=0,y=0,extra={})=>listeners[type]({type,pointerId:id,pointerType:'touch',button:0,clientX:x,clientY:y,...extra});
 fire('pointerdown');fire('pointerup');assert.equal(stats.picks,1);
 fire('pointerdown');fire('pointermove',1,20);fire('pointermove',1,40);fire('pointerup');assert.equal(stats.picks,1);assert(stats.pans>0);
 buttonEvents.click();const yaw=C.yaw;fire('pointerdown');fire('pointermove',1,25);fire('pointerup');assert.notEqual(C.yaw,yaw);assert.equal(stats.picks,1);
 fire('pointerdown');fire('pointerdown',2,50);fire('pointerdown',3,100);assert.equal(env.ptrs.size,2);const before=C.dist;fire('pointermove',2,80);assert(C.dist<before);fire('pointerup',3);fire('pointerup',2);fire('pointerup',1);assert.equal(stats.picks,1);
 fire('pointerdown');fire('lostpointercapture');fire('pointerup');assert.equal(env.ptrs.size,0);assert.equal(stats.picks,1);
 fire('pointerdown',1,0,0,{pointerType:'mouse',button:2});fire('pointerup',1,0,0,{pointerType:'mouse',button:2});assert.equal(stats.picks,1);
 console.log('✓ '+folder+': tap, pan, orbit, pinch, third pointer, capture loss, right click');
}

const projects=JSON.parse(read('dist/tim-nha/projects.json'));
for(const [slug,p] of Object.entries(projects)){
 assert.equal(p.profileStatus,articles.get(slug).status);
 assert.equal(p.regionStatus,articles.get(p.regionSlug).status);
 assert.equal(p.region,articles.get(p.regionSlug).title);
 if(p.saBan&&p.saBanTrang)assert(fs.existsSync(path.join(root,'dist/assets/tools',p.saBan,p.saBanTrang.split('#')[0])),slug);
}
assert(dir.includes('id="compare3"'));
assert(locations.includes('https://nguyenanhtu.vn/nghien-cuu/phat-trien-do-thi/'));
const hub=read('dist/nghien-cuu/phat-trien-do-thi/index.html');
const hubMeta=JSON.parse(read('data/pages.json')).find(x=>x.path==='nghien-cuu/phat-trien-do-thi');
for(const slug of hubMeta.groups.flatMap(x=>x.items)){
 assert.equal(articles.get(slug).status,'published');
 assert(hub.includes('/cam-nang/'+slug+'/'));
 assert(read('dist/cam-nang/'+slug+'/index.html').includes('href="/nghien-cuu/phat-trien-do-thi/"'));
}
console.log('✓ Comparison metadata, project/region references, 15 published hub articles and backlinks');

const mapSource=read('assets/tools/ban-do-du-an-hcm/index.html');
const mapStart=mapSource.indexOf('// NAT: chia sẻ riêng khung nhìn');
const mapEnd=mapSource.indexOf('if(location.hash.length>2)setTimeout',mapStart);
assert(mapStart>=0&&mapEnd>mapStart);
async function mapCase(url){
 const state={setView:[],events:[],added:[],removed:[],copied:null};
 const button={textContent:'Chia sẻ bản đồ',addEventListener(n,fn){state.click=fn}};
 const qh={checked:false,dispatchEvent(e){state.events.push(e.type)}};
 const op={value:'85',dispatchEvent(e){state.events.push(e.type)}};
 const map={setView(...args){state.setView.push(args)},on(){},removeLayer(layer){state.removed.push(layer)},getCenter(){return {lat:10.8,lng:106.7}},getZoom(){return 12}};
 const sat={addTo(){state.added.push('sat')}},street={addTo(){state.added.push('street')}};
 const env={URL,URLSearchParams,location:new URL(url),map,BASES:{'Vệ tinh':sat,'Bản đồ đường':street},baseName:'Vệ tinh',
  document:{getElementById:id=>({'shareView':button,'qh-on':qh,'qh-op':op}[id])},Event:class{constructor(type){this.type=type}},navigator:{clipboard:{writeText:async t=>state.copied=t}},setTimeout(){},window:{prompt(){}}};
 vm.runInNewContext(mapSource.slice(mapStart,mapEnd),env);
 await state.click.call(button);
 return {state,qh,op,link:new URL(state.copied)};
}
let mc=await mapCase('https://nguyenanhtu.vn/assets/tools/ban-do-du-an-hcm/?view=10.8,106.7,12&qh=1&op=65&base=street');
assert.equal(mc.state.setView.length,1);assert(mc.qh.checked);assert.equal(mc.op.value,'65');assert.equal(mc.link.searchParams.get('base'),'street');assert.equal(mc.link.searchParams.get('view'),'10.80000,106.70000,12');
mc=await mapCase('https://nguyenanhtu.vn/assets/tools/ban-do-du-an-hcm/?view=10.8,106.7,12#p=the-marq');assert.equal(mc.state.setView.length,0);
mc=await mapCase('https://nguyenanhtu.vn/assets/tools/ban-do-du-an-hcm/?view=900,106.7,12');assert.equal(mc.state.setView.length,0);
console.log('✓ Map view share/restore, invalid bounds, legacy hash precedence (VM)');
