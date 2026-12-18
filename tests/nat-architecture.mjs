// Run after build. The shared scene should link to the detailed viewers without embedding them.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {gzipSync} from 'node:zlib';
const read=p=>readFileSync(p,'utf8');
const root='dist/assets/tools/vung-thu-thiem/';
const shell=read(root+'index.html'), data=read(root+'du-an.json');
const {duAn}=JSON.parse(data), ids=new Set(duAn.map(d=>d.id));
assert(shell.includes('"shared":true'));
assert(read('dist/tim-nha/index.html').includes('/assets/tools/vung-thu-thiem/'));
assert.equal(ids.size,duAn.length);
const {projects}=JSON.parse(read('assets/lead/lead-data.json'));
const ready=Object.keys(projects).filter(k=>projects[k].ready&&projects[k].region==='thu-thiem');
assert.deepEqual([...new Set(duAn.filter(d=>d.featured).map(d=>d.bai))].sort(),ready.sort());
for(const [id,count] of [['sarene-sala',4],['savila-sala',2]]){
  const d=duAn.find(d=>d.id===id);
  assert.equal(d.toa.length,count);
  assert(read('dist'+d.saBan).includes('/assets/tools/vung-thu-thiem/#da='+id));
  for(const t of d.toa){
    const box=t.hop[0];
    assert(box.every(Number.isFinite)&&box[2]>0&&box[3]>0&&box[6]>box[5]);
  }
}
const links=Object.values(JSON.parse(read('dist/tim-nha/projects.json'))).filter(p=>p.saBan==='vung-thu-thiem');
assert(links.length>=7);
for(const p of links)assert(ids.has(p.saBanTrang.split('#da=')[1]));
assert(!/can-ho\.json|mat-bang\.json|chinh-sach\.json/.test(shell+data));
assert(gzipSync(data).length<32768);
assert(read('dist/assets/tools/casa-blanca/showroom.js').includes('uFacade'));
console.log('PASS Thủ Thiêm',ids.size,'điểm,',ready.length,'dự án tư vấn,',links.length,'liên kết vùng,',gzipSync(data).length,'byte gzip');
