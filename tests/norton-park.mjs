// node tests/norton-park.mjs — đối chiếu dữ liệu và phép tính, không giả lập kết quả dựng 3D.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
const read=p=>readFileSync('assets/tools/'+p,'utf8');
const stock=JSON.parse(read('norton-park-sa-ban/can-ho.json'));
const policies=JSON.parse(read('norton-park-sa-ban/chinh-sach.json')).khu;
const layout=JSON.parse(read('norton-park-sa-ban/layout.json')).khu.b;
const source=read('norton-park-bang-tinh/index.html').split('<script>').find(x=>x.includes('function onCode')).split('</script>')[0];
const nodes={}, callbacks=[];
const doc={
  getElementById:id=>nodes[id]??={style:{},value:'',innerHTML:'',textContent:''},
  querySelectorAll:()=>[],addEventListener:()=>{}
};
const box=vm.createContext({document:doc,URLSearchParams,location:{search:'?can=B2.12A.12&pt=pt04'},
 fetch:async()=>({ok:true,json:async()=>stock}),addEventListener:(e,fn)=>callbacks.push(fn)});
box.window=box;
vm.runInContext(read('nam-mekong/ban-tinh.js'),box);
vm.runInContext(source+'\nglobalThis.statusNP=st;',box);
for(const fn of callbacks)fn();
const tick=()=>new Promise(resolve=>setImmediate(resolve));
await tick();
const st=box.statusNP;
assert.equal(st.unit,'B2.12A.12');assert.equal(st.pt,3);
let cases=0,blank=0;
assert.equal(stock.can.length,645);
assert.equal(new Set(stock.can.map(c=>c.ma)).size,645);
for(const u of stock.can){
  assert(layout.some(x=>x.mau.includes(u.mau)),u.ma);
  box.onCode(u.ma);await tick();
  assert.equal(st.unit,u.ma);assert.equal(st.area,u.timTuong,u.ma);assert.equal(st.loc.use,u.thongThuy,u.ma);
  if(!u.gia){assert.equal(st.price,0);assert.equal(nodes.priceInp.value,'');blank++;continue}
  const pol=policies[u.khuCs||u.phanKhu];
  for(const [i,pt] of pol.pttt.entries()){
    const result=box.compute(i),expected=box.BanTinh.tinhGia(u.gia,pol,pt,0,u.loai);
    assert.equal(result.D,expected.T,u.ma+' '+pt.id);
    assert.equal(result.A,expected.P);
    cases++;
  }
}
box.onCode('B2.5.3');box.onCode('B1.1.3');await tick();assert.equal(st.price,0);
box.onPPM({value:'50000000'});assert.equal(st.price,Math.round(76.39*50e6));
box.onCode('B2.5.3');box.onPrice({value:'1230000000'});await tick();assert.equal(st.price,1230000000);
box.onCode('B3.25.222');assert.equal(st.unit,'');assert.equal(st.price,0);
console.log(stock.can.length,'căn khớp mã và diện tích,',blank,'căn chưa có giá,',cases,'tổng thanh toán khớp sa bàn.');

// Kiểm tra đường đi trong cùng thẻ bằng DOM tối thiểu.
const js=readFileSync('assets/js/norton-park.js','utf8'), origin='https://nguyenanhtu.vn';
const home='/cam-nang/norton-park/',base='/assets/tools/norton-park-';
const data=new Map();
function visit(path, pos=0){
  const location=new URL(path,origin), details=[{open:false}], link={getBoundingClientRect:()=>({top:825-pos})};
  const env={location,URL,URLSearchParams,scrollY:pos,addEventListener(){},scrollTo:({top})=>env.y=top,
    MutationObserver:class{observe(){}},setTimeout(){},
    sessionStorage:{getItem:k=>data.get(k),setItem:(k,v)=>data.set(k,v),removeItem:k=>data.delete(k)},
    document:{querySelectorAll:s=>s==='#pBody a'?[link]:details,querySelector:()=>null,addEventListener:(k,f)=>env[k]=f},
    history:{replaceState:(state,title,url)=>env.restored=url}};
  env.top=env.window=env;
  location.assign=location.replace=url=>env.next=new URL(url);
  vm.runInNewContext(js,env);
  env.go=href=>{
    link.href=href;env.next=null;
    env.click({button:0,target:{closest:()=>link},preventDefault(){}});
    return env.next;
  };
  env.details=details;
  return env;
}
for(const pos of [410,725]){
  const original=home+'?test=abc#sec-02', a=visit(original,pos);
  a.details[0].open=true;
  assert.equal(a.go('https://example.org/'),null);
  const plan=visit(a.go(base+'mat-bang/'));
  plan.NortonRoute.update('B2.5.3');
  const calc=visit(plan.go(base+'bang-tinh/'));
  assert.equal(calc.location.searchParams.get('can'),'B2.5.3');
  calc.NortonRoute.update('B2.5.3','pt04');
  const inv=visit(calc.go('/tim-nha/#norton-park'));
  const scene=visit(inv.go(base+'sa-ban/index.html'));
  assert.equal(scene.location.hash,'#can=B2.5.3');
  assert.equal(scene.location.searchParams.get('pt'),'pt04');
  const back=visit(scene.go(home));
  assert.equal(back.restored,original);assert.equal(back.y,pos);assert(back.details[0].open);
  assert.equal(back.NortonRoute.current().can,'B2.5.3');
}
assert.equal(visit(base+'mat-bang/').go(home).href,origin+home+'#sec-02');
console.log('Đạt kiểm tra điều hướng mô phỏng, mã căn, phương thức, mục đang mở và vị trí đọc.');
