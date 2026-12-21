const el=id=>document.getElementById(id);
const format=t=>new Date(t).toLocaleString('vi-VN',{timeZone:'Asia/Ho_Chi_Minh'});
const selector=el('projectPicker'),root=el('inventoryTools');
let projects={},slug=root.dataset.project;
const pageSize=9;
let limit=pageSize, returnY=0;
function togglePanel(id,control,open){
 el(id).hidden=!open;
 el(control).setAttribute('aria-expanded',String(open));
}
function showCompare(open){
 togglePanel('projectCompare','tnOpen',open);
 if(open)el('projectCompare').scrollIntoView({block:'start'});
}
function showroom(p){
 return p.saBan&&p.saBanTrang?'/assets/tools/'+p.saBan+'/'+p.saBanTrang:'';
}
function isCalculator(p){return /-bang-tinh\//.test(p.inventoryUrl||'')}

const savedKey='nat-projects-v1';
let saved=new Set(),comparison=[];
try{const ids=JSON.parse(localStorage.getItem(savedKey)||'[]');if(Array.isArray(ids))saved=new Set(ids.filter(v=>typeof v==='string'))}catch{}
const node=(tag,text)=>{const n=document.createElement(tag);n.textContent=text;return n};
function action(label,fn,pressed){
 const b=node('button',label);b.type='button';b.onclick=fn;
 if(pressed!==undefined)b.setAttribute('aria-pressed',String(pressed));return b;
}
function metroDistance(p){
 const m=p.map?.metro1;
 return m?'Ga '+m.name+' · '+(m.km<.1?'dưới 0,1':'khoảng '+m.km.toLocaleString('vi-VN'))+' km (bản đồ '+m.asOf+')':'';
}
function related(p,key){
 const nav=el('tnLinks');if(!nav)return;
 const anchor=(title,url)=>{const a=node('a',title);a.href=url;return a};
 const links=[];
 if(key==='norton-park')links.push(anchor('Bản tính mẫu','/assets/tools/norton-park-bang-tinh/'),anchor('Mặt bằng','/assets/tools/norton-park-mat-bang/'));
 if(p.profileCalculator)links.push(anchor('Bản tính mẫu',p.profileCalculator));
 if(p.map)links.push(anchor(p.map.approx?'Vị trí ước lượng':'Vị trí và metro',p.map.href));
 if(p.regionStatus==='published')links.push(anchor(p.region,'/cam-nang/'+p.regionSlug+'/'));
 for(const d of p.developers||[])links.push(anchor(d.name,'/cam-nang/'+d.slug+'/'));
 if(p.assess)links.push(anchor('Tự đánh giá','/danh-gia-du-an/?du-an='+key));
 links.push(anchor('Bản tính tài chính','/ban-tinh-tai-chinh/'));
 if(p.map?.metro1)links.push(node('small','Metro số 1, đường chim bay từ điểm tham chiếu đến ga gần nhất. '+metroDistance(p)));
 nav.replaceChildren(...links);
}
const choices=[1,2,3].map(i=>el('compare'+i));
function loadChoices(){
 for(const select of choices){
  select.replaceChildren(new Option('Chọn dự án',''));
  for(const [key,p] of Object.entries(projects).sort((a,b)=>byStar(a[1],b[1])))select.add(new Option(p.name,key));
  select.onchange=()=>{
   comparison=[...new Set(choices.map(s=>s.value).filter(k=>Object.hasOwn(projects,k)))];
   drawComparison();syncActions();
  };
 }
}
function drawComparison(message=''){
 const box=el('tnCompare');if(!box)return;
 el('tnN').textContent=comparison.length?' ('+comparison.length+')':'';
 const address=new URL(location.href);
 if(comparison.length)address.searchParams.set('compare',comparison.join(','));else address.searchParams.delete('compare');
 if(address.href!==location.href&&/^https?:$/.test(address.protocol))history.replaceState(null,'',address);
 choices.forEach((s,i)=>{
  s.value=comparison[i]||'';
  for(const o of s.options)o.disabled=!!o.value&&o.value!==s.value&&comparison.includes(o.value);
 });
 el('compareShare').disabled=comparison.length<2;
 el('tnClear').disabled=!comparison.length;
 box.hidden=comparison.length<2;el('tnMessage').textContent=message||(comparison.length===1?'Chọn thêm một hoặc hai dự án để đối chiếu.':'Số liệu theo từng hồ sơ. Các kỳ cập nhật có thể khác nhau.');
 if(comparison.length<2){el('tnTable').replaceChildren();return}
 const table=node('table',''),head=table.createTHead().insertRow();
 head.append(node('th','Dự án'));
 for(const key of comparison){
  const p=projects[key],h=node('th',''),a=node(p.published?'a':'span',p.name);if(p.published)a.href='/cam-nang/'+key+'/';h.scope='col';h.append(a,document.createElement('br'),action('Bỏ chọn',()=>compare(key)));head.append(h);
 }
 const body=table.createTBody();
 const link=(href,label)=>{const a=node('a',label);a.href=href;return a};
 const rows=[['Vùng',p=>p.regionStatus==='published'?link('/cam-nang/'+p.regionSlug+'/',p.region):p.region],
  ['Hồ sơ',(p,k)=>p.published?link('/cam-nang/'+k+'/','Đọc hồ sơ'):'Đang cập nhật'],['Metro số 1 · đường chim bay đến ga gần nhất',metroDistance],['Nhà phát triển liên quan',p=>p.developers?.map(d=>d.name).join(', ')],
  ['Quy mô và thông số',p=>p.facts?.map(f=>f.n+' '+f.l).join('\n')],
  ['Sa bàn 3D',p=>p.saBan&&p.saBanTrang?link('/assets/tools/'+p.saBan+'/'+p.saBanTrang,p.saBan.startsWith('vung-')?'Sa bàn vùng':'Mở sa bàn'):'Chưa có'],
  ['Quỹ đại lý',p=>p.quyDaiLy==null?'':p.quyDaiLy+' căn'],['Sơ cấp',p=>p.primaryCount==null?'':p.primaryCount+' căn'],
  ['Thứ cấp',p=>p.secondaryCount==null?'':p.secondaryCount+' căn'],
  ['Giá chào bình quân',p=>p.meanAskingVnd==null?'':p.meanAskingVnd.toLocaleString('vi-VN')+' đ/căn'],
  ['Ngày dữ liệu',p=>p.snapshotDate|| (p.updatedAt?format(p.updatedAt):'')],['Phạm vi dữ liệu',p=>p.ghiChu]];
 for(const [name,get] of rows){
  const values=comparison.map(k=>get(projects[k],k));
  const tr=body.insertRow(),h=node('th',name);h.scope='row';tr.append(h);
  for(const value of values)tr.insertCell().append(value||'Chưa cập nhật');
 }
 el('tnTable').replaceChildren(table);
}
function compare(key){
 if(comparison.includes(key))comparison=comparison.filter(k=>k!==key);
 else if(comparison.length<3)comparison.push(key);
 else {drawComparison('Đã chọn 3 dự án. Bỏ một dự án để thay thế.');showCompare(true);return}
 drawComparison();syncActions();
 if(comparison.length>1)showCompare(true);
}
function syncActions(){
 for(const b of root.querySelectorAll('[data-compare]')){
  const on=comparison.includes(b.dataset.compare);b.setAttribute('aria-pressed',String(on));b.textContent=on?'Đã chọn':'So sánh';
 }
}

function paint(){
 const p=projects[slug];
 el('browse').hidden=!!p;
 el('selectedProject').hidden=!p;
 drawComparison();
 if(!p){
  el('blancaFrame').removeAttribute('src');
  drawDirectory();
  return;
 }
 related(p,slug);
 el('invStamp').textContent=p.updatedAt?'Nguồn cập nhật '+format(p.updatedAt)+' (giờ Việt Nam)':p.snapshotDate?'Bảng giá ngày '+p.snapshotDate.split('-').reverse().join('/')+' · chưa có giờ nguồn':'Chưa có thời điểm cập nhật từ nguồn';
 try{const t=localStorage.getItem('inventory.check.'+slug);el('checkedAt').textContent=t?'Lần kiểm tra: '+format(t):''}catch{}
 const a=el('invSource');a.hidden=!p.inventoryUrl;
 if(p.inventoryUrl)a.href=p.inventoryUrl;else a.removeAttribute('href');
 a.textContent=isCalculator(p)?'Bảng tính dự án ↗':'Mở giỏ hàng gốc ↗';
 el('invMissing').textContent=p.inventoryUrl&&!isCalculator(p)?'':'Chưa có giỏ hàng được xác nhận.';
 let sb=showroom(p);
 const isWpChild=p.saBan==='waterpoint-sa-ban'&&slug!=='water-point';
 if(sb && slug!=='norton-park' && p.saBan!=='vung-thu-thiem'){
  const q=new URLSearchParams(location.search),code=q.get('can');
  if(q.get('hs')===slug && code && /^[A-Z0-9.-]{2,35}$/.test(code)){
   const scene=new URL(sb,location.origin);scene.hash='can='+code;
   sb=scene.pathname+scene.search+scene.hash;
  }
 }
 if(isWpChild)el('invMissing').textContent='Sa bàn chung Waterpoint. Mở mục Chi tiết trong hồ sơ để chọn mã thuộc riêng phân khu này.';
 const frame=el('blancaFrame');
 let back=el('np-back');
 if(back)back.hidden=slug!=='norton-park';
 if(slug==='norton-park' && sb){
  if(!window.NortonRoute) import('./norton-park.js?v=2.112.1');
  const scene=new URL(sb,location.origin), q=new URLSearchParams(location.search);
  const code=q.get('can');
  if(/^B[123][.](?:[1-9]|1[0-9]|12[AB])[.][1-9]\d?$/.test(code)) scene.hash='can='+code;
  for(const k of ['pt','np'])if(q.has(k))scene.searchParams.set(k,q.get(k));
  sb=scene.pathname+scene.search+scene.hash;
  if(!back){
   back=node('a','← Về bài Norton Park');back.id='np-back';back.href='/cam-nang/norton-park/#sec-02';
   el('selectedProject').prepend(back);
  }
  back.textContent='← Về bài Norton Park'+(scene.hash?' · '+code:'');
  el('invMissing').textContent='645 căn theo thiết kế. Chưa có xác nhận tình trạng từng căn.';
 }
 el('blancaZones').hidden=!sb;
 frame.hidden=!sb||p.saBan==='vung-thu-thiem';
 if(frame.hidden)frame.removeAttribute('src');
 else if(frame.getAttribute('src')!==sb)frame.src=sb;
 frame.title=p.name+' · sa bàn 3D, giỏ hàng và tư vấn';
 el('saBanMo').href=sb;
 el('saBanMo').textContent=isWpChild?'Mở sa bàn chung Waterpoint ↗':p.saBan==='vung-thu-thiem'?'Xem trên sa bàn 3D Thủ Thiêm ↗':'Mở sa bàn 3D toàn màn hình ↗';
 el('sandboxArtisan').hidden=slug!=='artisan-park';
 el('profile').hidden=!p.published;
 el('profile').href='/cam-nang/'+slug+'/';
 el('projectName').textContent=p.name;

}
async function refresh(clicked){
 const btn=el('invRefresh');btn.disabled=true;el('tnError').hidden=true;
 try{
 const r=await fetch('/tim-nha/projects.json',{cache:'no-store'});if(!r.ok)throw Error();
 const next=await r.json();
 if(!next||!Object.keys(next).length)throw Error();
 projects=next;
 if(selector){
 const regionBefore=el('tnRegion').value;
 selector.replaceChildren();el('tnRegion').replaceChildren(new Option('Tất cả khu vực',''));
 loadChoices();
 for(const region of [...new Set(Object.values(projects).map(p=>p.region))].sort((a,b)=>a.localeCompare(b,'vi')))el('tnRegion').add(new Option(region,region));
 if(regionBefore&&Object.values(projects).some(p=>p.region===regionBefore))el('tnRegion').value=regionBefore;
 const query=new URLSearchParams(location.search);
 comparison=[...new Set((query.get('compare')||'').split(','))].filter(k=>Object.hasOwn(projects,k)).slice(0,3);

 for(const [key,p] of Object.entries(projects).sort((a,b)=>byStar(a[1],b[1])))selector.add(new Option(p.name,key));
 slug=Object.hasOwn(projects,location.hash.slice(1))?location.hash.slice(1):'';selector.value=slug;
 }
 if(selector){el('missingList').replaceChildren(...Object.values(projects).filter(p=>!p.inventoryUrl||isCalculator(p)).map(p=>{const li=document.createElement('li');li.textContent=p.name;return li}));}
 if(clicked)try{localStorage.setItem('inventory.check.'+slug,new Date().toISOString())}catch{}
 paint();
 if(!clicked && comparison.length>=2)showCompare(true);
 if(clicked)el('checkedAt').textContent='Đã kiểm tra danh mục lúc '+format(Date.now())+'.';
 }catch{el('tnError').hidden=false;el('checkedAt').textContent='Chưa tải được danh mục. Vui lòng thử lại.'}
 finally{btn.disabled=false}
}
el('invRefresh').onclick=()=>refresh(true);
function navigate(key,write=true){
 const from=slug;
 if(!from&&key)returnY=window.scrollY||0;
 slug=Object.hasOwn(projects,key)?key:'';
 selector.value=slug;
 if(write){
  const url=new URL(location.href);url.hash=slug;
  history.replaceState(null,'',url);
 }
 if(from!==slug){
  el('consign').reset?.();
  el('tnConsign').open=false;el('draft').value='';
  el('sendBox').hidden=true;el('checkedAt').textContent='';
 }
 showCompare(false);paint();
 window.scrollTo?.({top:slug?0:returnY,behavior:'instant'});
}
if(selector)selector.onchange=()=>navigate(selector.value);
refresh(false);
const form=el('consign');
if(form)form.onsubmit=async e=>{
 e.preventDefault();if(!projects[slug]){el('checkedAt').textContent='Hãy tải lại danh mục trước khi tạo phiếu.';return}const f=new FormData(form);const msg=['Ký gửi '+projects[slug].name,'Nhu cầu: '+f.get('purpose'),'Căn: '+f.get('unit'),'Giá mong muốn: '+(f.get('price')||'Trao đổi'),'Liên hệ: '+f.get('contact')].join('\n');
 el('draft').value=msg;el('sendBox').hidden=false;
 try{await navigator.clipboard.writeText(msg);el('sendStatus').textContent='Đã sao chép. Mở Zalo, dán và gửi cho Nguyễn Anh Tú.'}catch{el('sendStatus').textContent='Sao chép nội dung bên dưới, mở Zalo và gửi cho Nguyễn Anh Tú.'}
};

// Dự án có dấu sao đứng trước; trong mỗi nhóm xếp theo tên (tiếng Việt).
function byStar(a,b){return (!!b.star-!!a.star)||a.name.localeCompare(b.name,'vi')}
function inventorySummary(items){
 const stats=el('tnStats');if(!stats)return;
 const known=items.filter(([,p])=>[p.quyDaiLy,p.primaryCount,p.secondaryCount,p.meanAskingVnd].some(Number.isFinite));
 el('tnCoverage').textContent=known.length+' / '+items.length+' mục có số liệu về số căn hoặc giá chào.';
 const table=node('table',''),head=table.createTHead().insertRow();
 for(const h of ['Dự án','Quỹ đại lý','Sơ cấp','Thứ cấp','Giá chào TB (đ/căn)','Ngày dữ liệu'])head.append(node('th',h));
 const body=table.createTBody();
 for(const [k,p] of known){
  const row=body.insertRow(),title=node('th','');title.scope='row';
  title.append(action(p.name,()=>{selector.value=k;selector.onchange()}));row.append(title);
  for(const v of [p.quyDaiLy,p.primaryCount,p.secondaryCount,p.meanAskingVnd])row.insertCell().textContent=Number.isFinite(v)?v.toLocaleString('vi-VN'):'—';
  row.insertCell().textContent=p.snapshotDate||p.updatedAt?.slice(0,10)||'—';
 }
 stats.querySelector('.tn-scroll').replaceChildren(...(known.length?[table]:[]));
}
function drawDirectory(){
 const grid=el('grid');if(!grid)return;
 const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/gi,'d').toLowerCase();
 const q=norm(el('findProject').value.trim());
 const cards=[],visible=[];
 const region=el('tnRegion').value,only3d=el('tn3d').checked,onlySaved=el('tnSaved').checked;
 const n=Number(!!region)+Number(only3d);
 el('filterCount').textContent=n?' ('+n+')':'';
 el('tnScene').hidden=onlySaved||!!(region&&!norm(region).includes('thu thiem'))||!!(q&&!['thu thiem','sarene','savila'].some(v=>v.includes(q)));
 const rank=k=>k==='sarene-sala'?2:k==='savila-sala'?1:0;
 for(const [key,p] of Object.entries(projects).sort(([a],[b])=>rank(b)-rank(a)||byStar(projects[a],projects[b]))){
  if((region&&region!==p.region)||(only3d&&!showroom(p))||(onlySaved&&!saved.has(key)))continue;
  if(!norm(p.name+' '+p.region+' '+key.replaceAll('-',' ')).includes(q))continue;
  visible.push([key,p]);
  const card=document.createElement('button');card.className='property';card.type='button';card.setAttribute('aria-pressed',String(key===slug));
  const photo=new Image();photo.loading='lazy';photo.decoding='async';if(p.thumbnailNho){photo.srcset=p.thumbnailNho+' 640w, '+p.thumbnail+' 1200w';photo.sizes='(max-width:600px) 100vw, 300px';}photo.src=p.thumbnail;photo.alt=p.imageCaption+' · '+p.name;card.append(photo);
  function line(tag,value,parent=card){const child=document.createElement(tag);child.textContent=value;parent.append(child);return child;}
  const copy=line('span','');copy.className='tn-copy';
  line('strong',p.name,copy);
  line('small',p.region.replace(/^Vùng /,''),copy);
  if(p.meanAskingVnd!=null)line('span','Giá chào TB '+(p.meanAskingVnd/1e9).toLocaleString('vi-VN',{maximumFractionDigits:2})+' tỷ/căn',copy);
  card.onclick=()=>navigate(key);
  const wrap=node('div',''),actions=node('div','');wrap.className='tn-card';actions.className='tn-actions';
  const save=action(saved.has(key)?'Đã lưu':'Lưu',()=>{
   if(saved.has(key))saved.delete(key);else saved.add(key);
   save.textContent=saved.has(key)?'Đã lưu':'Lưu';save.setAttribute('aria-pressed',String(saved.has(key)));
   if(onlySaved)drawDirectory();
   try{localStorage.setItem(savedKey,JSON.stringify([...saved]))}catch{el('resultCount').textContent='Trình duyệt chỉ cho phép lưu trong lần xem này.'}
  },saved.has(key));
  save.setAttribute('aria-label','Lưu '+p.name);
  const cmp=action(comparison.includes(key)?'Đã chọn':'So sánh',()=>compare(key),comparison.includes(key));cmp.dataset.compare=key;cmp.setAttribute('aria-label','So sánh '+p.name);
  actions.append(save,cmp);
  if(showroom(p)){
   const scene=node('a','Sa bàn 3D ↗');scene.href=showroom(p);
   scene.setAttribute('aria-label','Sa bàn 3D '+p.name);actions.append(scene);
  }
  wrap.hidden=cards.length>=limit;
  wrap.append(card,actions);cards.push(wrap);
 }
 inventorySummary(visible);
 el('tnMore').hidden=cards.length<=limit;
 grid.replaceChildren(...cards);el('resultCount').textContent=cards.length?cards.length+' dự án':onlySaved?'Chưa có dự án đã lưu phù hợp.':'Không tìm thấy dự án phù hợp.';
}
if(selector){
 const filter=()=>{limit=pageSize;drawDirectory()};
 el('findProject').oninput=filter;
 for(const id of ['tnRegion','tn3d','tnSaved'])el(id).onchange=filter;
 el('filterOpen').onclick=()=>togglePanel('filters','filterOpen',el('filters').hidden);
 el('tnMore').onclick=()=>{limit+=pageSize;drawDirectory()};
 el('tnOpen').onclick=()=>showCompare(el('projectCompare').hidden);
 el('tnClose').onclick=()=>{showCompare(false);el('tnOpen').focus()};
 el('tnBack').onclick=()=>navigate('');
 el('tnRetry').onclick=()=>refresh(false);
 el('tnAll').onclick=()=>{el('tnRegion').value=el('findProject').value='';el('tn3d').checked=el('tnSaved').checked=false;filter()};
 el('compareShare').onclick=async()=>{
  if(comparison.length<2)return;
  const url=new URL(location.pathname,location.origin);url.searchParams.set('compare',comparison.join(','));url.hash=comparison[0];
  try{await navigator.clipboard.writeText(url.href);el('tnMessage').textContent='Đã sao chép liên kết so sánh.'}
  catch{prompt('Sao chép liên kết so sánh',url.href)}
 };
 el('tnClear').onclick=()=>{comparison=[];drawComparison();syncActions()};
 window.addEventListener('hashchange',()=>{const k=location.hash.slice(1);navigate(k,false)});
}
