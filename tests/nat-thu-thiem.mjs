// Run after build: node tests/nat-thu-thiem.mjs
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {gzipSync} from 'node:zlib';
import vm from 'node:vm';
const root='dist/assets/tools/vung-thu-thiem/';
const read=p=>readFileSync(p,'utf8'), json=p=>JSON.parse(read(p));
const projects=json(root+'du-an.json').duAn;
const daCua=id=>projects.find(p=>p.id===id);
const context={Image:class {removeAttribute(){}},window:{},document:{addEventListener(){}},AbortController,setTimeout,clearTimeout};
vm.runInNewContext(read(root+'region.js'),context);
const state={cart:[]}, noop=()=>{};
const region=context.window.createRegionUnits({state,daCua,gl:{},render:noop,invalidate:noop,syncHash:noop,
  fly:noop,canvas:{clientWidth:390,clientHeight:470},W:x=>540-x,rad:x=>x*Math.PI/180,NHOM:{}});
const calc=read('dist/assets/tools/sala-bang-tinh/giao-dien.js');
const VT=vm.runInNewContext(calc.match(/var VT = (\[.*?\]);/)[1]);
const unique=new Set(), codes=new Set();
for(const [slug,count] of [['sarene',480],['savila',56]]) {
  const id=slug+'-sala', d=daCua(id), book=json(root+d.detail);
  const source=json('assets/tools/'+slug+'-sa-ban/can-ho.json').can;
  assert.equal(book.id,id);
  assert.equal(book.units.length,count);
  assert.equal(book.calculator,'/assets/tools/sala-bang-tinh/?da='+slug);
  assert(gzipSync(read(root+d.detail)).length<16000);
  for(const g of book.groups) assert(existsSync('dist'+g.anh.split('?')[0]));
  for(const u of book.units) {
    const key='unit:'+id+':'+u.ma, type=book.types[u.type];
    const ref=source.find(c=>c.ma===u.ma);
    assert.equal(u.thongThuy,ref.thongThuy);
    assert.equal(u.type,ref.phanKhu+'-'+ref.mau);
    assert(existsSync('dist'+type.anh.split('?')[0]));
    assert(calc.split(slug+': { ten:')[1].split('}] }')[0].includes("id: '"+type.calc+"'"));
    if(slug==='savila') assert.equal(VT.find(([n])=>n===u.toa+'-'+u.can)[1],type.calc);
    assert(!unique.has(key));unique.add(key);codes.add(u.ma);
    assert.equal(region.entry(key).label,d.ten+' · '+u.ma);
    assert(book.groups.find(g=>g.toa===u.toa && g.tang.includes(u.tang)).shapes.some(s=>s.so===u.can));
  }
}
assert.equal(unique.size,536);
assert.equal(unique.size-codes.size,56);
for(const k of ['unit:savila-sala:D-24-01','unit:sarene-sala:A-99-01','unit:savila-sala:A-05-01:x',
  'unit:metropole-crest:A-05-01','da:nam-mekong','can:A-05-01','da:sarene-sala:']) assert.equal(region.entry(k),null);
const a=daCua('sarene-sala'), b=daCua('savila-sala');
a.tam=[0,0]; b.tam=[100,100]; // Projected centers are normally assigned by the renderer.
let finish;
context.fetch=path=>path===a.detail?new Promise(resolve=>{finish=resolve}):Promise.resolve({ok:true,json:()=>json(root+path)});
state.daSel=a.id;
const old=region.load(a,'a','A-05-01');
state.daSel=b.id;
await region.load(b,'b','B-11-01');
finish({ok:true,json:()=>json(root+a.detail)});
await old;
assert.equal(region.suffix(),'&can=B-11-01');
assert(region.plane.g.anh.includes('savila-sa-ban'));
context.fetch=async()=>({ok:true,json:()=>json(root+a.detail)});
await region.load(b,'b','B-11-01');
assert.equal(region.plane,null);
assert.equal(region.suffix(),'');
console.log('PASS Thủ Thiêm · 536 căn, 56 mã trùng giữa dự án, kiểm tra URL, ảnh, mẫu, bảng tính và phản hồi đến trễ.');

// Khung dùng chung ở cả WebGL và chế độ 2D. Kiểm tra đúng thứ tự nạp và dữ liệu nền dự phòng.
const shell=read(root+'index.html'), viewer=read(root+'../nam-mekong/showroom.js');
assert(shell.includes('src="region-map.js?v=') && shell.indexOf('src="region-map.js')<shell.indexOf('showroom.js'));
const maps={window:{}};
vm.runInNewContext(read(root+'region-map.js'),maps);
assert.equal(typeof maps.window.mountRegionMap,'function');
const anchors=[], roads=[];
maps.Path2D=class {constructor(s){roads.push(s)}};
const pen=new Proxy({}, {get:(o,k)=>o[k]||noop});
maps.window.drawThuThiemPlan({width:2048,height:2048,getContext:()=>pen},{
  wx0:480,wy0:270,world:(lat,lon)=>{anchors.push([lat,lon]);return [480+(lon-106.721)*109000,270+(lat-10.775)*111000];}
},4096);
for(const slug of ['sarene','savila']){
  assert.deepEqual(anchors.slice(-2),json(root+'../'+slug+'-sa-ban/georef.json').moc.map(m=>m.ll));
}
assert(roads.length>6);
assert.match(viewer,/state\.hideLabels=false;\s*state\.base='osm';/);
assert.match(viewer,/drawRegionMap=window\.mountRegionMap\([\s\S]+?loadOsm\(\);/);
console.log('PASS Thủ Thiêm · sơ đồ dự phòng, hai mốc Sala và nạp bản đồ mặc định cho 3D và 2D.');
