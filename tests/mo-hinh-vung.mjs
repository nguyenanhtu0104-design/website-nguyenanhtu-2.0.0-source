// Kiểm tra mô hình chi tiết theo vùng: tệp đọc được, đúng vị trí, không vượt dung lượng.
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
const ds=JSON.parse(readFileSync('data/mo-hinh-vung.json','utf8')); let so=0,tong=0;
for(const [vung,v] of Object.entries(ds)){
  if(!v.cum)continue;
  const trang=readFileSync(`dist/assets/tools/${vung}/${vung==='nam-mekong'?vung:'index'}.html`,'utf8');
  assert(trang.indexOf('shared/mo-hinh.js?')>0 && trang.indexOf('shared/mo-hinh.js?')<trang.indexOf('showroom.js?'));
  const goc='dist/assets/tools/'+vung+'/',ma=(f,k)=>existsSync(goc+f)?new Set(JSON.parse(readFileSync(goc+f,'utf8'))[k].map(d=>d.id)):new Set();
  const DA=ma(vung==='nam-mekong'?'du-an-nen.json':'du-an.json','duAn'),CT=ma('cong-trinh.json','congTrinh');
  for(const c of v.cum){
    for(const x of c.da||[])assert(DA.has(x),c.id+' sai mã dự án '+x); for(const x of c.ct||[])assert(CT.has(x),c.id+' sai mã công trình '+x);
    const f='dist/assets/tools/shared/mo-hinh/'+c.tep; assert(existsSync(f),f);
    const z=readFileSync(f); assert(z.length<500*1024,c.id+' quá 500 KB');
    const b=gunzipSync(z); assert.equal(b.toString('latin1',0,4),'NATM');
    const n=b.readUInt32LE(4),h=JSON.parse(b.toString('utf8',8,8+n)),o=8+n; let tg=0;
    assert(h.vl.length<=63,'quá bảng vật liệu');
    const goc=c.dat||h.tam; // dat: đặt lại vị trí khi dùng mô hình của vùng khác
    assert(Math.hypot(goc[0]-c.tam[0],540-goc[1]-c.tam[1])<30,c.id+' lệch tâm');
    for(const p of h.phan){
      assert(o+p.i+p.ni*p.w<=b.length); tg+=p.ni/3*(p.nt||1);
      for(let i=0;i<p.ni;i++){const x=p.w===4?b.readUInt32LE(o+p.i+i*4):b.readUInt16LE(o+p.i+i*2);if(x>=p.nv)assert.fail(c.id+' '+p.ten);}
      for(let i=0;i<p.nv;i++)assert(b[o+p.v+i*12+6]<h.vl.length);
      if(p.nt){assert(o+p.t+p.nt*16<=b.length);for(let i=0;i<p.nt;i++){const q=o+p.t+i*16;assert(Math.hypot(b.readInt16LE(q)*h.ti,b.readInt16LE(q+2)*h.ti)<c.R+60,c.id+' '+p.ten+' ngoài cụm');}}
    }
    assert(tg<450000,c.id+' quá nhiều tam giác'); so++; tong+=z.length;
  }
}
// Mặt bằng từng tầng: ảnh có thật, mã không trùng, vị trí căn nằm trong đường bao
let soCan=0; const ma=new Set();
for(const f of ['nam-mekong/du-an-nen','vung-trung-tam/du-an','altus-city-sa-ban/du-an'])for(const d of JSON.parse(readFileSync('assets/tools/'+f+'.json')).duAn.filter(d=>d.canBoc)){
  const goc=d.canBoc[0]==='/'?'.':'assets/tools/'+f.split('/')[0]+'/', v=JSON.parse(readFileSync(goc+d.canBoc.split('?')[0])); assert.equal(v.da,d.id);
  if(goc==='.'||v.lo&&v.da==='the-alto'){let n=0;for(const g of v.nhom)for(const t in g.can)n+=Object.keys(g.can[t]).length*g.tang.length;assert.equal(n,v.tongCan,d.id+' sai tổng căn');}
  const trong=(x,y,P)=>{let o=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const [a,b]=P[i],[c,e]=P[j];if((b>y)!==(e>y)&&x<(c-a)*(y-b)/(e-b)+a)o=!o;}return o;};
  for(const m of Object.values(v.mau||{}))assert(readFileSync(goc+m.anh.split('?')[0]).length>1000);
  for(const g of v.nhom){ assert(readFileSync(goc+g.anh.split('?')[0]).length<900*1024,g.anh);
    for(const t of g.tang){ assert(v.cao[t]>0,d.id+' thiếu cao độ tầng '+t);
      for(const toa in g.can)for(const so in g.can[toa]){ const c=g.can[toa][so], k=v.maMau.replace('{toa}',toa).replace('{tang2}',String(t).padStart(2,'0')).replace('{tang}',v.nhanTang?.[toa]?.[t]??t).replace('{so}',so);
        assert(!ma.has(k),'trùng mã '+k); ma.add(k); soCan++; assert(Object.values(g.vien).some(P=>trong(c.x/100*g.rong,c.y/100*g.cao,P)),k+' ngoài đường bao'); } } }
}
console.log('PASS mặt bằng tầng',soCan,'vị trí căn');
console.log('PASS',so,'mô hình,',Math.round(tong/1024),'KB');
