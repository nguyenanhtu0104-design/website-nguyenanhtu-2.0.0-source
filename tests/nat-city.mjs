// Chạy sau build. Kiểm tra liên kết, cùng hệ trục, đường bao tầng và giao khối.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {gzipSync} from 'node:zlib';
const read=f=>readFileSync('dist/'+f,'utf8'),root='assets/tools/nam-mekong/';
const window={},source=read(root+'thanh-pho.js');
vm.runInNewContext(source,{window});
const {natCity:city,natNest:nest}=window;
const projects=JSON.parse(read(root+'du-an-nen.json')).duAn;
const places=JSON.parse(read(root+'cong-trinh.json')).congTrinh;
const catalog=Object.values(JSON.parse(read('tim-nha/projects.json'))).filter(p=>p.nenTang==='tp-moi-binh-duong');
const ids=new Set(projects.map(d=>d.id));
assert.equal(ids.size,projects.length);
assert.equal(places.filter(c=>c.ngoaiVung).length,2);
assert.equal(nest.floors.length,9);
assert.equal(Math.max(...nest.floors.map(b=>b.den)),25);
assert(!source.includes('data:image/')&&!source.includes('new Image('));
assert(read(root+'nam-mekong.html').indexOf('thanh-pho.js?')>0);
assert(!read('assets/tools/norton-park-sa-ban/index.html').includes('thanh-pho.js?'));
for(const p of catalog.filter(p=>p.saBan)){
  assert.equal(p.saBan,'nam-mekong');
  const tag=p.saBanTrang.split('#')[1]||'';
  assert(!tag||['artisan','tatca','cum=sora','cum=midori','cum=sycamore'].includes(tag)
    ||tag.startsWith('da=')&&ids.has(tag.slice(3)),p.name);
}
const ref=JSON.parse(read(root+'georef.json')).neo;
const r=ref.lat*Math.PI/180, mx=111412.84*Math.cos(r)-93.5*Math.cos(3*r);
const my=111132.92-559.82*Math.cos(2*r)+1.175*Math.cos(4*r);
const geo={world:(lat,lon)=>[ref.planX+(lon-ref.lon)*mx,540-ref.planY+(lat-ref.lat)*my]};
for (const c of places) {
  const [x,y]=geo.world(...c.ll);
  assert(Math.hypot(x-c.tam[0],540-y-c.tam[1])<.12,c.id);
}
const point=id=>places.find(p=>p.id===id);
assert.deepEqual(point('becamex').ll,[10.97611,106.67043]);
assert(point('becamex').ngoaiVung && !point('wtc').ngoaiVung);
assert(point('wtc').tam[1]+9000<point('becamex').tam[1]);
let all=[];
for(const d of projects){
  assert(d.nguon&&d.ghiKhoi&&d.goc.length===3);
  const [x,y]=geo.world(...d.ll);
  assert(Math.hypot(x-d.tam[0],540-y-d.tam[1])<3,d.id);
  const solids=city.masses(d,geo,(points,obj)=>({...obj,points}));
  assert(solids.length>0);
  for(const t of solids){
    assert(t.z>t.z0&&t.da===d.id);
    if(t.points){
      assert.equal(d.id,'the-nest');
      for(const [u,v] of t.points)assert(Math.hypot(x-u,540-y-v)<150);
    }else{
      assert(t.w>0&&t.h>0&&Number.isFinite(t.rot));
      all.push(t);
    }
  }
}
for(const c of places)for(const [x,y,w,h,a,z0,z] of c.khoi){
  assert(w>0&&h>0&&z>z0);
  assert(Math.hypot(c.tam[0]-x,c.tam[1]-y)<300);
  all.push({x,y,w,h,rot:a*Math.PI/180,z0,z,da:c.id});
}
// Kiểm tra các trục phân cách của hai hình chữ nhật. Các cánh cùng một tháp có thể ghép lồng vào nhau.
const span=(t,a)=>(Math.abs(t.w*Math.cos(t.rot-a))+Math.abs(t.h*Math.sin(t.rot-a)))/2;
for(const [i,a] of all.entries())for(const b of all.slice(i+1)){
  if(a.da===b.da&&!a.house||a.z0>=b.z||b.z0>=a.z)continue;
  const depth=Math.min(...[a.rot,b.rot,a.rot+Math.PI/2,b.rot+Math.PI/2].map(r=>
    span(a,r)+span(b,r)-Math.abs(Math.cos(r)*(a.x-b.x)-Math.sin(r)*(a.y-b.y))));
  assert(depth<.2,a.da+' / '+b.da+' '+depth);
}
assert.equal(city.edges([[0,0,1,2,10],[1,0,2,2,10]]).length,4);
const step=city.edges([[0,0,1,2,10],[1,0,2,2,20]]);
assert.equal(step.filter(s=>Math.min(s.a,s.b)>0).length,1);
console.log('PASS',projects.length+2,'cụm và dự án,',places.length,'mốc,',all.length,'khối chữ nhật,',gzipSync(source).length,'byte gzip');
