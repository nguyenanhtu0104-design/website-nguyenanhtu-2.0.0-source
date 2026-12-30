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
assert.deepEqual([...new Set(duAn.filter(d=>d.featured).map(d=>d.bai))].sort(),[...new Set([...ready,...(JSON.parse(read('assets/tools/vung-thu-thiem/region.json')).noiBat||[]).map(i=>duAn.find(d=>d.id===i).bai)])].sort());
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

// Exercise the same geometry functions used by the built WebGL viewer.
import vm from 'node:vm';
const folder='dist/assets/tools/casa-blanca/';
const code=read(folder+'showroom.js');
function section(start,end){
  const i=code.indexOf(start),j=code.indexOf(end,i);
  assert(i>=0&&j>i,start);
  return code.slice(i,j);
}
const blancaData=name=>JSON.parse(read(folder+name+'.json'));
const ctx={plan:blancaData('chan-thap'),floor:blancaData('mat-bang'),geo:blancaData('georef'),lots:blancaData('geometry')};
vm.runInNewContext([
  section('const PLAN_W','let TOWERS ='),
  section('function buildUnits','const lab ='),
  section('const IVORY=','function createDetailLayer'),
  section('function architectureLevel','function drawScene'),
  'const GEO=geo,U=[],W=y=>PLAN_H-y; CHAN=plan; MB=floor; buildUnits(lots);',
  'const TOWERS=dungThap();this.api={U,TOWERS,architectureLevel,towerDetails,villaDetails};'
].join('\n'),ctx,{timeout:2000});
const {U,TOWERS,architectureLevel,towerDetails,villaDetails}=ctx.api;
assert.equal(U.length,939);
assert.equal(architectureLevel(1000,false,'auto'),0);
assert.equal(architectureLevel(205,true,'auto'),1);
assert.equal(architectureLevel(205,false,'auto'),2);
assert.equal(architectureLevel(30,false,'low'),0);
const untouched=JSON.stringify([TOWERS,U]);
function valid(x,y,z,w,d,h,col,angle=0){
  assert([x,y,z,w,d,h,...col,angle].every(Number.isFinite));
  assert(w>0&&d>0&&h>0&&z>=0);
}
for(const id of ['beacon','beachtro','b123','b567']){
  let coarse=0,detail=0;
  towerDetails(id,(...args)=>{valid(...args);coarse++},(...args)=>{valid(...args);detail++});
  assert(coarse>0&&detail>coarse&&detail<5000,id);
  console.log(id,coarse,'main parts,',detail,'close-up parts');
}
let count=0;
villaDetails((...args)=>{valid(...args);count++},451,357);
assert(count>0&&count<10000);
assert.equal(JSON.stringify([TOWERS,U]),untouched);
console.log('PASS Blanca City • geometry, detail levels and unchanged building data');

// During motion, retain IDs, preserve the villa prefix and include boxes crossing screen edges.
const clip={
  staticData:new Float32Array(4*12),stateData:new Float32Array([0,1,0,2,2,3,5,4]),
  visibleData:new Float32Array(4*12),visibleState:new Float32Array(8),
  U:[{},{}],nInst:4,motionStat:{},motionDyn:{},gl:{bindBuffer(){},bufferSubData(){}}
};
for(const [i,x] of [-3,0,1.2,2].entries())clip.staticData.set([x,0,.6,.6,0,.5],i*12);
vm.runInNewContext(section('function visibleSubset','const U_ =')+'this.cull=visibleSubset;',clip);
const identity=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1];
assert.deepEqual({...clip.cull(identity)},{count:2,villas:1});
assert.deepEqual([...clip.visibleState.slice(0,4)],[0,2,2,3]);
console.log('PASS Blanca City • visibility, edges and picking IDs');
