// Chạy sau build. Đối chiếu đường dẫn, mã, ảnh và các tiến độ có giá trong nguồn.
import assert from 'node:assert/strict';
import {existsSync,readFileSync} from 'node:fs';
import vm from 'node:vm';
const read=p=>readFileSync(p,'utf8'),json=p=>JSON.parse(read(p));
const file=url=>'dist'+url.split(/[?#]/)[0].replace(/\/$/,'/index.html');
const profiles={...json('data/project-profiles.json'),...json('data/project-tools-extra.json')};
let plans=0,manual=0,schedules=0,hubs=0,total=0;
for(const [slug,p] of Object.entries(profiles)){
 const page=read('dist/cam-nang/'+slug+'/index.html');
 assert.equal(page.includes('data-hs-plan'),!!(p.plan||p.staticPlan),slug);
 if(slug==='habitat'||p.projectIndex)assert(page.includes('noindex')&&page.includes('hs-tools'),slug);
 if(slug==='solaria-rise')assert(!page.includes('noindex')&&page.includes('hs-tools'),slug);
 assert(!page.includes('&amp;amp; layout'),slug);
 if(!p.plan)continue;
 const dir='/assets/tools/'+slug+'-mat-bang/';
 const b=json('dist'+dir+'catalog.json');
 assert.equal(b.plan,dir);assert.equal(b.slug,slug);
 for(const u of [b.plan,b.calc]){
  assert(page.includes('href="'+u.replaceAll('&','&amp;')+'"'),u);
  const html=read(file(u));assert(html.includes('project-route.js'),u);
  assert(html.includes(u===b.plan||b.mode?'project-tool.js':'project-calculator.js'),u);
 }
 if(b.hub){hubs++;continue}
 plans++;assert(b.rows.length,slug);
 if(p.mode==='manual')manual++;
 for(const href of new Set([...b.rows.map(r=>r.layout),...Object.values(b.plans).map(m=>m.img),...(b.gallery||[]).map(v=>v[1])].filter(Boolean)))assert(existsSync(file(href)),href);
 const d='dist/assets/tools/';
 const stock=p.stock&&json(d+p.stock+'/can-ho.json').can.filter(r=>!p.group||p.group.split(',').includes(r.phanKhu));
 if(stock)assert.deepEqual(b.rows.map(r=>r.ma),stock.map(r=>r.ma),slug);
 for(const r of b.rows){
  if(r.plan)assert(b.plans[r.plan],slug+r.ma);
  if(r.hit)assert(b.plans[r.plan].shapes.some(([t,n])=>t===r.toa&&n===r.so),slug+r.ma);
  if(r.x!=null)assert(r.x>=0&&r.x<=100&&r.y>=0&&r.y<=100,slug+r.ma);
  if(r.sample)assert(r.layout,r.ma);
  if(r.gia)assert(r.gia>0,r.ma);
 }
 if(p.mode!=='policy')continue;
 const scope={};
 vm.runInNewContext(read(d+(p.stock==='casa-blanca'?'casa-blanca':'nam-mekong')+'/ban-tinh.js'),scope);
 const pol=json(d+p.stock+'/chinh-sach.json').khu;
 for(const r of b.rows.filter(v=>v.gia)){
  const c=pol[r.k],opt={ngayKy:'2026-12-21',laiSau:10.5,namVay:20};
  const opts=scope.BanTinh.ptttHieuLuc(c,opt.ngayKy).filter(a=>!r.pt||r.pt.includes(a.id));
  assert(opts.length,r.ma);total++;
  for(const m of opts){
   const {gia,tienDo}=scope.BanTinh.phieu(r.gia,r.loai,c,m,opt);
   assert(gia.T>0&&Math.abs(gia.T-tienDo.tong)<=2,slug+' '+r.ma+' '+m.id);
   assert(tienDo.rows.every(a=>Number.isFinite(a.so)||(!!a.moc&&a.so==null)),r.ma);schedules++;
  }
 }
}
assert.equal(plans,25);assert.equal(hubs,1);assert.equal(manual,3);
console.log({plans,hubs,manual,total,schedules});
