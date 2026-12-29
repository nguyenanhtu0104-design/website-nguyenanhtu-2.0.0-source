// Sau khi build, chạy node tests/nat-project.mjs từ thư mục gốc.
import assert from 'node:assert/strict';
import {readFileSync, readdirSync, statSync} from 'node:fs';
import vm from 'node:vm';
import {gzipSync} from 'node:zlib';

const read=p=>readFileSync(p,'utf8');
const config=JSON.parse(read('site.config.json'));
const data=JSON.parse(read('data/scene-appearance.json'));
const root='dist/assets/tools/';
const js=read(root+'shared/nat-project.js');
const seen=new Set();
let count=0;
for (const dir of readdirSync(root,{withFileTypes:true}).filter(d=>d.isDirectory())) {
  const folder=root+dir.name+'/';
  for(const f of readdirSync(folder).filter(f=>f.endsWith('.html'))) {
    const doc=read(folder+f);
    if(!doc.includes('showroom.js?'))continue;
    const key=dir.name.replace(/-sa-ban$/,'');
    const record=data[key];
    assert(record,'Chưa khai báo sa bàn '+key);
    seen.add(key);
    const tag='nat-project.js?v='+config.version;
    assert.equal(doc.split(tag).length,2,key);
    assert(doc.indexOf(tag)<doc.indexOf('showroom.js?'),key);
    assert.equal(doc.includes('quang-truong.js?'),key==='nam-mekong');
    const window={};
    const document={currentScript:{src:'https://local.test/'+tag},querySelector:()=>null};
    vm.runInNewContext(js,{window,document,location:{pathname:'/assets/tools/'+dir.name+'/'+f},URL});
    const app=window.natProject;
    assert.equal(app.key,key);
    const ids=new Set();
    for(const [i,m] of (record.materials||[]).entries()){
      count++;
      assert.equal(m.uv.length,8,key);
      assert(m.uv.every((v,j)=>v>=0 && v<=(j%2?216:384)),key);
      assert(m.span>=0 && m.levels>=1,key);
      for(const g of m.groups){
        assert(!ids.has(g),key+' · '+g);
        ids.add(g);
        const block={zone:g==='*'?'main':g,z0:0,z:70};
        assert.equal(app.material(block),i+2,key+' · '+g);
        assert.equal(app.material({...block,z:1}),0,key);
        assert.equal(app.material({...block,can:'A1'}),0,key);
      }
    }
    assert.equal(app.material({zone:'congtrinh',z:100}),0,key);
    assert.equal(app.material({zone:'duan',da:'unregistered',z:90}),0,key);
    if(record.texture)assert(statSync('dist'+record.texture).size<200*1024,key);
  }
}
assert.deepEqual([...seen].sort(),Object.keys(data).sort());
const directory=Object.values(JSON.parse(read('dist/tim-nha/projects.json')));
for(const p of directory.filter(p=>p.saBan))assert(seen.has(p.saBan.replace(/-sa-ban$/,'')),p.name);
console.log('PASS',seen.size,'sa bàn,',count,'mẫu vật liệu,',directory.filter(p=>p.saBan).length,'liên kết. JS gzip',gzipSync(js).length,'byte.');
