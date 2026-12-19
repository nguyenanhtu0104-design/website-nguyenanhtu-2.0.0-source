// Regression tests for NAT 2.105.1. No dependencies, networks, or browser required.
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
// The minimal home keeps Tìm nhà in the main navigation.
assert(!home.includes('class="nat-quick"'));
assert.equal(home.includes('href="/tim-nha/"'),published);
assert(dir.includes('id="tnScene"') && dir.includes('assets/tools/vung-thu-thiem/'));
assert(dir.includes('id="browse"') && dir.includes('id="selectedProject" hidden'));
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
const gestureCode=read('assets/tools/shared/nat-touch.js');
for(const folder of ['casa-blanca','nam-mekong']){
 const source=read('assets/tools/'+folder+'/showroom.js');
 assert(source.includes('gestures = window.natTouch(')&&source.includes('gestures.step(now)'));
 assert(!source.includes('natOrbit'));
}
const tools=path.join(root,'dist/assets/tools');
let testedScenes=0;
for(const folder of fs.readdirSync(tools,{withFileTypes:true}).filter(f=>f.isDirectory())){
 const base=path.join(tools,folder.name);
 for(const file of fs.readdirSync(base).filter(f=>f.endsWith('.html'))){
  const html=fs.readFileSync(path.join(base,file),'utf8');
  if(!html.includes('showroom.js'))continue;
  testedScenes++;
  assert(html.includes('nat-touch.js?v='+cfg.version)&&html.indexOf('nat-touch.js')<html.indexOf('showroom.js'),file);
  assert(html.includes('Một ngón')&&html.includes('Hai ngón'),folder.name);
 }
}
assert(testedScenes>=14);
function rig(reduce=false){
 const listeners={},win={},doc={},C={tx:0,ty:0,tz:0,dist:100,yaw:0,pitch:1},T={...C};
 let now=0,picks=0;
 const canvas={clientWidth:390,addEventListener:(n,f)=>listeners[n]=f,setPointerCapture(){},classList:{add(){},remove(){}}};
 const window={addEventListener:(n,f)=>win[n]=f};
 const document={addEventListener:(n,f)=>doc[n]=f};
 vm.runInNewContext(gestureCode,{window,document,performance:{now:()=>now}});
 const controls=window.natTouch({canvas,C,T,maxDist:500,reduce,
  project:(x,y)=>[C.tx+x*C.dist/100,C.ty+y*C.dist/100],
  center:(x,y)=>{C.tx=T.tx=x;C.ty=T.ty=y},
  pan(){},hover(){},pick(){picks++},redraw(){}});
 const fire=(type,id=1,x=0,y=0,extra={})=>{
  now+=16;
  listeners[type]({type,pointerId:id,pointerType:'touch',target:canvas,button:0,clientX:x,clientY:y,...extra});
 };
 const step=(ms=16)=>controls.step(now+=ms);
 return {C,T,controls,fire,step,picks:()=>picks,win,doc,document};
}
{
 const {C,fire,step,picks,controls,win}=rig();
 fire('pointerdown');fire('pointerup',1,2,1);assert.equal(picks(),1);
 fire('pointerdown');fire('pointermove',1,106,3);
 assert.equal(C.pitch,1);assert(Math.abs(C.yaw+100*Math.PI/390)<1e-9);
 assert.equal(C.tx,0);assert.equal(C.ty,0);
 fire('pointerup',1,106,3);
 const contact=C.yaw;
 for(let i=0;i<30;i++)step();
 assert(C.yaw<contact && contact-C.yaw<.19 && !controls.rotating);
 fire('pointerdown');fire('pointermove',1,3,500);assert.equal(C.pitch,1.54);
 fire('pointermove',1,3,499);assert(C.pitch<1.54);
 fire('pointermove',1,0,-500);assert.equal(C.pitch,.07);
 win.blur();assert(!controls.active);fire('pointerup');assert.equal(picks(),1);
 fire('pointerdown');fire('lostpointercapture');fire('pointerup');assert.equal(picks(),1);
 fire('pointerdown');fire('pointercancel');fire('pointerup');assert.equal(picks(),1);
}
{
 const {C,fire,step,picks,controls}=rig();
 fire('pointerdown',1,50,50);fire('pointerdown',2,150,50);fire('pointerdown',3,90);
 fire('pointermove',1,80,80);fire('pointermove',2,180,80);step();
 assert.deepEqual([C.tx,C.ty,C.yaw,C.pitch,C.dist],[-30,-30,0,1,100]);
 fire('pointermove',1,30,80);fire('pointermove',2,230,80);step();
 assert.equal(C.dist,50);assert.equal(C.tx+130*.5,100);assert.equal(C.ty+80*.5,50);
 const after={...C};
 fire('pointerup',3,90);fire('pointerup',2,230,80);
 fire('pointermove',1,133,100);fire('pointerup',1,133,100);step();
 assert.deepEqual(C,after);assert.equal(picks(),0);assert(!controls.active);
 fire('pointerdown');fire('pointerup');assert.equal(picks(),1);
}
{
 const {C,fire,step,picks}=rig(true);
 fire('pointerdown');fire('pointermove',1,80);fire('pointerup',1,80);
 const yaw=C.yaw;step();assert.equal(C.yaw,yaw);
 fire('pointerdown');fire('pointermove',1,80);fire('pointermove',1,2);
 const crossing=C.yaw;fire('pointermove',1,0);assert(C.yaw>crossing);
 fire('pointermove',1,6);fire('pointerup',1,6);assert(Math.abs(C.yaw-yaw)<1e-9);
 const mouse={pointerType:'mouse'};
 fire('pointerdown',1,0,0,mouse);fire('pointermove',1,25,10,mouse);fire('pointerup',1,25,10,mouse);
 assert.deepEqual([C.tx,C.ty],[-25,-10]);assert(Math.abs(C.yaw-yaw)<1e-9);
 fire('pointerdown',1,0,0,{...mouse,button:2});fire('pointermove',1,25,0,mouse);fire('pointerup',1,25,0,mouse);
 assert.notEqual(C.yaw,yaw);assert.equal(picks(),0);
}
console.log('✓',testedScenes,'scenes: direct orbit, tilt, tap, coast, reduced motion, anchored zoom, pan, 3→2→1, cancel, mouse');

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
