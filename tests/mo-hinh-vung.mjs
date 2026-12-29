// Kiểm tra mô hình chi tiết theo vùng: tệp đọc được, đúng vị trí, không vượt dung lượng.
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
const ds=JSON.parse(readFileSync('data/mo-hinh-vung.json','utf8')); let so=0,tong=0;
for(const [vung,v] of Object.entries(ds)){
  if(!v.cum)continue;
  const trang=readFileSync(`dist/assets/tools/${vung}/${vung}.html`,'utf8');
  assert(trang.indexOf('shared/mo-hinh.js?')>0 && trang.indexOf('shared/mo-hinh.js?')<trang.indexOf('showroom.js?'));
  const goc='dist/assets/tools/'+vung+'/',ma=(f,k)=>existsSync(goc+f)?new Set(JSON.parse(readFileSync(goc+f,'utf8'))[k].map(d=>d.id)):new Set();
  const DA=ma('du-an-nen.json','duAn'),CT=ma('cong-trinh.json','congTrinh');
  for(const c of v.cum){
    for(const x of c.da||[])assert(DA.has(x),c.id+' sai mã dự án '+x); for(const x of c.ct||[])assert(CT.has(x),c.id+' sai mã công trình '+x);
    const f='dist/assets/tools/shared/mo-hinh/'+c.tep; assert(existsSync(f),f);
    const z=readFileSync(f); assert(z.length<500*1024,c.id+' quá 500 KB');
    const b=gunzipSync(z); assert.equal(b.toString('latin1',0,4),'NATM');
    const n=b.readUInt32LE(4),h=JSON.parse(b.toString('utf8',8,8+n)),o=8+n; let tg=0;
    assert(h.vl.length<=63,'quá bảng vật liệu');
    assert(Math.hypot(h.tam[0]-c.tam[0],540-h.tam[1]-c.tam[1])<30,c.id+' lệch tâm');
    for(const p of h.phan){
      assert(o+p.i+p.ni*p.w<=b.length); tg+=p.ni/3*(p.nt||1);
      for(let i=0;i<p.ni;i++){const x=p.w===4?b.readUInt32LE(o+p.i+i*4):b.readUInt16LE(o+p.i+i*2);if(x>=p.nv)assert.fail(c.id+' '+p.ten);}
      for(let i=0;i<p.nv;i++)assert(b[o+p.v+i*12+6]<h.vl.length);
      if(p.nt){assert(o+p.t+p.nt*16<=b.length);for(let i=0;i<p.nt;i++){const q=o+p.t+i*16;assert(Math.hypot(b.readInt16LE(q)*h.ti,b.readInt16LE(q+2)*h.ti)<c.R+60,c.id+' '+p.ten+' ngoài cụm');}}
    }
    assert(tg<450000,c.id+' quá nhiều tam giác'); so++; tong+=z.length;
  }
}
console.log('PASS',so,'mô hình,',Math.round(tong/1024),'KB');
