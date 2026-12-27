(async()=>{
'use strict';
const $=id=>document.getElementById(id);
const {project:slug,tool,ver}=document.body.dataset;
const params=new URLSearchParams(location.search);
const read=async url=>{const r=await fetch(url+'?v='+ver);if(!r.ok)throw Error(url);return r.json()};
const E=(tag,txt,cls)=>{const n=document.createElement(tag);if(txt!=null)n.textContent=txt;if(cls)n.className=cls;return n};
const uniq=a=>[...new Set(a)],fmt=x=>Number(x).toLocaleString('vi-VN',{maximumFractionDigits:2}),money=x=>Number.isFinite(x)?fmt(Math.round(x))+' đ':'—';
const day=x=>x?x.split('-').reverse().join('/'):'';
const chip=(name,fn,on=false)=>{const b=E('button',name,on?'chip on':'chip');b.type='button';b.onclick=fn;b.setAttribute('aria-pressed',String(on));return b};
const link=(label,url)=>{const a=E('a',label,'chip');a.href=url;return a};
const update=(url,fields)=>{const u=new URL(url,location.origin);for(const [key,val] of Object.entries(fields))if(val!=null&&val!=='')u.searchParams.set(key,val);else u.searchParams.delete(key);return u.href};
try{
 const book=await read('/assets/tools/'+slug+'-mat-bang/catalog.json');
 if(book.slug!==slug)throw Error('Sai dự án');
 const {rows,plans,low,model}=book;
 const typeName=t=>book.typeNames?.[t]||t;
 $('notice').textContent='';$('tools').hidden=false;
 if(book.hub){
   $('choose').textContent='Chọn dự án tại Sala';
   $('filters').hidden=$('pictures').hidden=true;
   for(const k of ['sarene','savila']){
    const title=k==='sarene'?'Sarene':'Savila';
    $('types').append(link('Mặt bằng '+title,'/assets/tools/'+k+'-sala-mat-bang/'),link('Bản tính '+title,'/assets/tools/sala-bang-tinh/?da='+k));
   }
   return;
 }
 const calc=tool==='calc',manual=book.mode==='manual';
 const policies=calc&&!manual?(await read('/assets/tools/'+book.stock+'/chinh-sach.json')).khu:null;
 let current,filter='',method=params.get('pt'),zoom=1;
 const match=(list,x)=>list.find(r=>r.tang===x?.tang&&r.toa===x?.toa)||list.find(r=>r.toa===x?.toa)||list[0];
 const select=(el,arr,v)=>{el.replaceChildren(...arr.map(([a,b])=>new Option(b,a)));el.value=String(v)};
 const choose=(id,values,v)=>select($(id),values.map(a=>[a,a]),v);
 $('choose').textContent=model?'Chọn mẫu thiết kế':low?'Chọn loại nhà':'Chọn loại căn';
 $('wt').hidden=$('wf').hidden=!!model;
 $('wu').firstChild.textContent=model?'Mã mẫu':low?'Mã lô':'Mã căn';
 if(low){$('wt').firstChild.textContent='Dãy';$('wf').firstChild.textContent='Số tầng';if(slug!=='artisan-park')$('wf').hidden=true}
 $('math').hidden=!calc;
 $('dateBox').hidden=manual;
 $('cashBox').hidden=!manual;
 if(manual){
   $('math').querySelector('h2').textContent='Tính vốn và khoản vay theo mẫu';
   $('interestLabel').textContent='Lãi suất giả định (%/năm)';
   $('years').value=$('interest').value='';
 }
 $('date').value=window.BanTinh?.homNay()||'';
 $('print').onclick=()=>window.print();
 function context(){
  const r=current;
  const fields={can:r.ma,tang:r.tang,pt:method||null};
  const sui=slug==='sarene-sala',sav=slug==='savila-sala';
  if(sui||sav){
   const m=r.mau;
   fields.loai=sav?(m==='GV'?m:'P'+m):m.startsWith('1BR')?'1PN':m.endsWith('-ED')?'E'+m[0]:m[0]+m.split('-')[1][0];
  }
  $('other').href=$('pair').href=update(calc?book.plan:book.calc,fields);
  $('pair').textContent=calc?'Xem mặt bằng & layout →':manual?'Tính theo mẫu →':'Tính giá căn →';
  if(book.scene){
   $('scene').hidden=false;
   const u=new URL(book.scene,location.origin);
   if(r.scene)u.hash=r.scene;
   else if(book.stock)u.hash='can='+encodeURIComponent(r.ma);
   else if(slug==='artisan-park')u.hash='ap='+encodeURIComponent(r.ma);
   $('scene').href=u.href;
  }
  $('stock').href=update('/tim-nha/#'+(book.projectIndex||slug),book.stock&&!r.scene?{can:r.ma,hs:slug}:{});
  history.replaceState(history.state,'',update(location.href,fields));
 }
 const coord=(node,attrs)=>{for(const [k,v] of Object.entries(attrs))node.setAttribute(k,v);return node};
 function sheet(img,alt,plan){
  const box=E('div',null,'sheet'),pic=E('img');pic.alt=alt;pic.src=img;box.append(pic);
  if(!plan)return box;
  const ns='http://www.w3.org/2000/svg',svg=coord(document.createElementNS(ns,'svg'),{viewBox:'0 0 '+(plan.w||1000)+' '+(plan.h||1000),preserveAspectRatio:'none','aria-hidden':'true'});
  const r=current;
  const onFloor=rows.filter(v=>v.plan===r.plan&&(low||v.tang===r.tang));
  function shape(tag,attrs,unit){
   if(!unit)return;
   const n=coord(document.createElementNS(ns,tag),attrs);
   if(unit===r)n.setAttribute('class','active');
   n.onclick=()=>{if($('zoom').open)$('zoom').close();filter='';draw(unit)};
   svg.append(n);
  }
  for(const [t,no,poly] of plan.shapes||[])shape('polygon',{points:poly.map(pt=>pt.join(',')).join(' ')},onFloor.find(v=>v.toa===t&&v.so===no));
  for(const u of onFloor){
   if(u.box){const [x,y,width,height]=u.box;shape('rect',{x,y,width,height},u)}
   else if(u.x!=null)shape('circle',{cx:10*u.x,cy:10*u.y,r:14},u);
  }
  box.append(svg);return box;
 }
 function picture(where,img,alt,plan){
  const host=$(where);host.replaceChildren();if(!img)return;
  const pic=sheet(img,alt,plan),b=E('button','Phóng lớn ↗','expand');
  b.onclick=()=>{const full=sheet(img,alt,plan);zoom=1;$('large').replaceChildren(full);$('zoom').showModal();$('large').scrollTo(0,0)};
  pic.firstChild.onclick=b.onclick;host.append(pic,b);
 }
 if(book.gallery?.length){
  $('gallery').hidden=false;
  const list=$('extra');
  select(list,book.gallery.map(([s],i)=>[i,s]),0);
  list.onchange=()=>{const [title,img]=book.gallery[+list.value];picture('exhibit',img,title)};
  $('gallery').ontoggle=()=>{if($('gallery').open)list.onchange()};
 }
 $('close').onclick=()=>$('zoom').close();
 for(const s of ['minus','plus'])$(s).onclick=()=>{zoom=Math.max(1,Math.min(5,zoom+(s==='plus'?.5:-.5)));$('large').firstChild.style.width=100*zoom+'%'};
 const spring=E('input'),springBox=E('label');
 spring.type='checkbox';
 spring.style.cssText='width:1.2em;height:1.2em;margin:0 .6em 0 0;vertical-align:middle;accent-color:#c79b54';
 spring.onchange=calculate;
 const picks=E('div'),chosenCuts=new Map();
 const order=Object.keys(book.typeNames||{}),types=uniq(rows.map(u=>u.loai)).sort((a,b)=>order.indexOf(a)-order.indexOf(b));
 function draw(r){
  if(current?.ma!==r.ma)spring.checked=false;
  current=r;
  $('notice').textContent='';$('find').value='';
  const group=rows.filter(v=>!filter||v.loai===filter);
  $('types').replaceChildren(...['',...types].map(t=>chip(typeName(t)||'Tất cả',()=>{filter=t;draw(match(rows.filter(i=>!t||i.loai===t),r))},filter===t)));
  if(!model){
   choose('tower',uniq(group.map(v=>v.toa)),r.toa);
   const floors=uniq(group.filter(v=>v.toa===r.toa).map(v=>v.tang)).sort((a,b)=>a.localeCompare(b,'vi',{numeric:true}));
   choose('floor',floors,r.tang);
   $('tower').onchange=()=>draw(match(group.filter(v=>v.toa===$('tower').value),r));
   $('floor').onchange=()=>{const units=group.filter(v=>v.toa===r.toa&&v.tang===$('floor').value);draw(units.find(v=>v.so&&v.so===r.so)||units[0])};
  }
  const units=group.filter(v=>model||v.toa===r.toa&&v.tang===r.tang);
  select($('unit'),units.map(u=>[rows.indexOf(u),(u.label||u.ma)+' · '+typeName(u.loai)]),rows.indexOf(r));
  $('unit').onchange=()=>draw(rows[+$('unit').value]);
  const labels=slug==='the-orbis'?['GFA','NSA']:low?['Diện tích sàn','Diện tích đất']:['Tim tường','Thông thủy'];
  const fields=[r.toa&&!low?'Tháp '+r.toa:'',r.tang&&!low?'Tầng '+r.tang:'',book.typeNames?typeName(r.loai)+(r.mau?' · mẫu '+r.mau:''):r.mau||r.loai,r.g?labels[0]+' '+fmt(r.g)+' m²':'',r.n?labels[1]+' '+fmt(r.n)+' m²':'',r.huong?'Hướng '+r.huong:'',r.tam?'diện tích tạm đo, chờ xác nhận':'',r.giaTu?'Giá '+fmt(r.giaTu/1e9)+' – '+fmt(r.giaDen/1e9)+' tỷ, chưa VAT':''].filter(Boolean);
  $('info').replaceChildren(E('b',r.label||r.ma),' · '+fields.join(' · '));
  const plan=plans[r.plan];
  $('plan').querySelector('h2').textContent=low?'Mặt bằng phân lô':'Mặt bằng tầng';
  $('plan').hidden=!Object.keys(plans).length;
  $('levels').replaceChildren();
  if(!model&&!low){
   const levels=uniq(group.filter(v=>v.toa===r.toa&&v.plan).map(v=>v.plan));
   for(const k of levels)$('levels').append(chip(plans[k].title,()=>draw(group.find(v=>v.plan===k&&v.toa===r.toa)),k===r.plan));
  }
  picture('map',plan?.img,'Mặt bằng '+(plan?.title||''),plan);
  $('key').textContent=!plan?'Chưa có bản vẽ tầng cho mã này.':model?plan.title:r.hit||r.box||r.x!=null?'Màu cam là vị trí đã chọn. Chạm vào vị trí khác để đổi căn.':'Chưa xác định vị trí mã này trên mặt bằng.';
  $('layout').querySelector('h2').textContent=model?'Bản vẽ mẫu':low?'Thiết kế nhà':'Layout căn đã chọn';
  picture('drawing',r.layout,r.caption||'Bản vẽ '+r.ma);
  $('desc').textContent=!r.layout?'Chưa có bản vẽ riêng cho mã này.':(r.sample?'Mẫu cùng loại để tham khảo. Chưa khớp chính xác từng căn. ':'')+(r.caption||r.mau||r.loai);
  if($('plan').hidden)$('layout').style.gridColumn='1/-1';
  if(calc){
   $('price').value=r.gia||'';$('sqm').value='';
   const areas=[['n',labels[1],r.n],['g',labels[0],r.g]].filter(a=>a[2]);
   $('basis').hidden=!areas.length;
   select($('area'),areas.map(([k,l,n])=>[k,l+' · '+fmt(n)+' m²']),areas[0]?.[0]);
   $('sqm').parentElement.hidden=!areas.length;
   calculate();
  }
  context();
 }
 $('find').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();lookup()}};
 $('find').onchange=lookup;
 function lookup(){
  const txt=$('find').value.trim().toUpperCase();if(!txt)return;
  const options=rows.filter(u=>[u.ma,u.label].some(s=>s?.toUpperCase()===txt));
  if(!options.length){$('notice').textContent='Không tìm thấy mã trong hồ sơ này.';return}
  filter='';draw(match(options,current));
 }
 function fromRate(){
   const basis=current[$('area').value];
   if(basis)$('price').value=+$('sqm').value>0?Math.round(basis*+$('sqm').value):'';
   calculate();
 }
 $('sqm').oninput=fromRate;
 $('area').onchange=()=>{if($('sqm').value)fromRate()};
 for(const k of ['date','price','interest','years','cash'])$(k).oninput=()=>{if(k==='price')$('sqm').value='';calculate()};
 function stats(items){
  const box=E('div',null,'stats');
  for(const [label,v] of items){const item=E('div',label);item.append(E('strong',money(v)));box.append(item)}
  return box;
 }
 function calculate(){
  const r=current,value=+$('price').value,res=$('result'),priceNote=$('priceNote');
  res.replaceChildren();const note=txt=>res.append(E('p',txt,'muted'));
  if(manual){
    priceNote.textContent=r.gia&&value===r.gia?'Giá theo giỏ hàng ngày '+day(book.date)+', đã gồm VAT. Lệ phí, phí bảo trì và các đợt thanh toán cần hỏi riêng.':'Ước tính theo giá tự nhập. Chưa có chính sách để xác định thuế, phí, chiết khấu và lịch thanh toán.';
    if(!(value>0&&Number.isSafeInteger(value))){note('Nhập giá bằng đồng để tính theo mẫu đang xem.');return}
    const cash=+$('cash').value;
    if(!$('cash').value||cash<0||!Number.isSafeInteger(cash)){note('Nhập số vốn tự có để tính khoản vay.');return}
    const debt=Math.max(0,value-cash);
    res.append(stats([['Giá theo giả định',value],['Cần vay',debt],['Vốn còn lại',Math.max(0,cash-value)]]));
    if(!debt)return;
    if(['interest','years'].some(k=>!$(k).value||!$(k).checkValidity())){note('Nhập lãi suất và thời hạn để ước tính số tiền trả mỗi tháng.');return}
    const rate=+$('interest').value/1200,n=12*+$('years').value;
    const payment=rate?debt*rate/(-Math.expm1(-n*Math.log1p(rate))):debt/n;
    res.append(stats([['Gốc và lãi mỗi tháng',payment],['Tổng lãi',Math.max(0,n*payment-debt)],['Tổng tiền trả ngân hàng',payment*n]]));
    note('Giả định giải ngân một lần, trả đều cuối mỗi tháng, lãi suất cố định suốt thời hạn vay.');
    return;
  }
  springBox.remove();picks.remove();
  const pol=policies[r.k],date=$('date').value;
  if(!pol){note('Chưa có chính sách theo mã này.');return}
  $('cost').textContent=pol.vatKpbt===1||pol.kpbtM2||pol.giaChuaKpbt?'Giá gồm VAT (đồng)':'Giá gồm VAT và bảo trì (đồng)';
  priceNote.textContent=(pol.ma||pol.ten)+' · '+(r.gia?'Giá nguồn '+money(r.gia)+' ngày '+day(book.date)+'. ':'Chưa có giá cho mã này. ')+
    'Bản tính tham khảo theo hồ sơ đã lưu. Cần xác nhận lại điều kiện áp dụng.';
  const extra=pol.xuan2027;
  if(extra){
   springBox.style.cssText='display:block;padding:12px 0;cursor:pointer';
   springBox.replaceChildren(spring,E('strong','Ưu đãi Xuân 2027 · thêm '+fmt(extra.tyLe*100)+'%'),
     E('p','Mô phỏng trên giá còn lại sau các ưu đãi khác. Cần xác nhận thời hạn và cách tính cho từng căn.','muted'));
   res.before(springBox);
  }
  // pol.tuyChon: chiết khấu có điều kiện, trừ lần lượt trước chiết khấu của phương thức
  const cuts=pol.tuyChon||[];
  if(cuts.length){
   picks.className='pick';picks.style.marginTop='14px';
   picks.replaceChildren(...cuts.map(c=>{
    const lab=E('label',c.ten),el=E('select');
    el.replaceChildren(...c.muc.map(([t],i)=>new Option(t,i)));
    el.value=String(chosenCuts.get(c.ten)||0);
    el.onchange=()=>{chosenCuts.set(c.ten,+el.value);calculate()};
    lab.append(el);return lab;
   }));
   res.before(picks);
  }
  const extraCuts=m=>cuts.filter(c=>!c.tru?.includes(m.id)).map(c=>({ten:c.ten,tyLe:c.muc[chosenCuts.get(c.ten)||0][1],luc:'HĐMB'})).filter(c=>c.tyLe>0);
  if(!date||date<pol.tu){note('Ngày áp dụng từ '+day(pol.tu));return}
  if(!(value>0)||!Number.isSafeInteger(value)){note('Nhập giá bán bằng đồng để xem các phương thức.');return}
  if(!r.pt?.length&&book.stock==='salacia-villas-sa-ban'){note('Chưa xác nhận phương thức được áp dụng cho mã này.');return}
  if(!$('interest').value||!$('years').value||!$('interest').checkValidity()||!$('years').checkValidity()){note('Kiểm tra lại lãi suất và thời hạn vay.');return}
  const opt={ngayKy:date,laiSau:+$('interest').value,namVay:+$('years').value,dienTich:r.n};
  const options=BanTinh.ptttHieuLuc(pol,date).filter(p=>!r.pt||r.pt.includes(p.id)).map(p=>BanTinh.phieu(value,r.loai,pol,cuts.length?{...p,ck:[...extraCuts(p),...(p.ck||[])]}:extra&&spring.checked?{...p,ck:[...(p.ck||[]),extra]}:p,opt));
  if(!options.length){note('Không có phương thức phù hợp với mã và ngày đã chọn.');return}
  const chosen=options.find(x=>x.pttt.id===method)||options[0];method=chosen.pttt.id;context();
  const tabs=E('div',null,'chips');
  for(const x of options){
   const b=chip(x.pttt.ten,()=>{method=x.pttt.id;calculate()},x===chosen);
   b.append(E('b',money(x.gia.T)));tabs.append(b);
  }
  res.append(tabs);
  const {gia:g,tienDo:td,canDoi:cd}=chosen;
  if(!Number.isFinite(g.T)||g.P<=0||Math.abs(td.tong-g.T)>2||td.rows.some(a=>a.so<0)){note('Giá nhập không phù hợp với tiến độ của phương thức này.');return}
  if(extra&&spring.checked){
   const base=BanTinh.phieu(value,r.loai,pol,pol.pttt.find(p=>p.id===method),opt);
   res.append(stats([['Tổng khi chưa chọn',base.gia.T],['Ưu đãi Xuân 2027',g.ck.at(-1).so],['Tổng thanh toán giảm',base.gia.T-g.T]]));
  }
  res.append(stats([['Chiết khấu',g.tongCk],[pol.vat?'Sau chiết khấu, trước VAT':'Sau chiết khấu, đã gồm VAT',g.P],...(pol.vat?[['VAT',g.V]]:[]),...(pol.kpbtSau?[]:[['Bảo trì',g.K]]),['Tổng thanh toán',g.T],['Vốn tự có',cd.tuCo]]));
  if(cd.vay?.L)res.append(stats([['Khoản vay',cd.vay.L],['Trả mỗi tháng sau hỗ trợ',cd.vay.traThang],['Tổng lãi ước tính',cd.vay.tongLai]]));
  const table=E('table'),row=(vals,th=false)=>{const tr=E('tr');for(const t of vals)tr.append(E(th?'th':'td',t));table.append(tr)};
  row(['Mốc dự kiến','Nội dung','Số tiền'],true);
  for(const a of td.rows)row([a.chuaNgay?'Theo thông báo':day(a.ngay)||a.ghi||'—',a.ten+(a.nguon==='nh'?' · Ngân hàng':'')+(a.ngay&&a.ghi?' · '+a.ghi:''),a.banGiao&&pol.kpbtSau&&!a.so?'Theo thông báo':money(a.so)]);
  res.append(table);note(pol.nguon||'');
 }
 const wanted=params.get('can'),choices=rows.filter(r=>r.ma===wanted);
 draw(choices.find(r=>r.tang===params.get('tang'))||choices[0]||rows.find(r=>r.gia&&r.layout&&r.plan)||rows[0]);
 if(wanted&&!choices.length)$('notice').textContent='Không có mã này trong hồ sơ. Đang hiển thị mẫu khác.';
}catch(error){$('notice').textContent='Không tải được hồ sơ. Vui lòng tải lại trang.';console.error(error)}
})();
