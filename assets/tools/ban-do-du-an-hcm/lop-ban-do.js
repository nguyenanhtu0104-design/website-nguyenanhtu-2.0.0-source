'use strict';
window.natLayers=function({map,esc,PO,closeSide,showTab,nearHtml,linkBtn,measuring}){
 const $=id=>document.getElementById('nat-'+id), params=new URLSearchParams(location.search);
 const group=L.layerGroup().addTo(map), outlines=L.layerGroup().addTo(map);
 const area=$('area'),line=$('line'),show=$('show'),stub=$('stub');
 const options={'1':'Lõi đô thị','2':'Đổi mới sáng tạo phía Đông','3A':'Tây – Tây Nam','3B':'Tây Bắc','4':'Công nghiệp và dịch vụ Bình Dương','5A':'Sinh thái Tây Bắc','5B':'Sinh thái Đông Nam','6':'Nhà Bè – Hiệp Phước','7':'Sinh thái biển Cần Giờ','8':'Cảng biển và công nghiệp','9':'Du lịch biển','10':'Côn Đảo'};
 for(const id of '1 2 3A 3B 4 5A 5B 6 7 8 9 10'.split(' '))area.add(new Option('Vùng '+id+' · '+options[id],id));
 area.add(new Option('Long Thành · phạm vi đề án','LT'));
 const pane=map.createPane('natRegions');pane.style.zIndex=355;
 const pen=L.svg({pane:'natRegions'});
 let cards={},points=[],active=[],regions,loading;
 const read=async file=>{const r=await fetch(file+'.json?v=2.117.0');if(!r.ok)throw Error(file);return r.json()};
 function cover(id){
  const c=cards[id];return c?'<a href="/cam-nang/'+esc(id)+'/"><img class="nat-cover" src="'+esc(c.image)+'" alt="'+esc(c.caption+' · '+c.name)+'"></a><small>'+esc(c.caption)+'</small>':'';
 }
 function popup(p){
  const c=cards[p.id];
  return cover(p.id)+'<div class="pp-t">'+esc(c.name)+'</div><div class="pp-m">'+esc(c.sub||c.region)+(c.facts?'<br>'+esc(c.facts):'')+'<br><i>'+esc(p.approx?'Vị trí ước lượng · '+(p.src||p.zone):p.pos||p.zone)+'</i></div><a class="pp-a" href="/cam-nang/'+esc(p.id)+'/">'+(c.published?'Xem hồ sơ dự án':'Trang đang cập nhật')+' →</a><div class="pp-row"><button class="pp-c2" data-rad="'+p.key+'">Vẽ vòng 500 m / 1 km</button>'+linkBtn(p.key)+'</div><details><summary>Ga và tuyến gần đây</summary>'+nearHtml(p.ll)+'</details>';
 }
 function open(p,fly){
  closeSide();if(fly)map.setView(p.ll,Math.max(15,map.getZoom()),{animate:false});
  L.popup(PO).setLatLng(p.ll).setContent(popup(p)).openOn(map);
 }
 function inRing([y,x],r){
  let hit=false;
  for(let i=0,j=r.length-1;i<r.length;j=i++){
   const [a,b]=r[i],[c,d]=r[j];
   if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)hit=!hit;
  }return hit;
 }
 function inside(p,r){return r.shape.coordinates.some(poly=>inRing(p.ll,poly[0])&&!poly.slice(1).some(h=>inRing(p.ll,h)))}
 function markers(){
  group.clearLayers();if(!show.checked)return;
  const bins=[];
  for(const p of active){

   const xy=map.latLngToLayerPoint(p.ll), bin=bins.find(b=>xy.distanceTo(b.xy)<38);
   if(bin)bin.items.push(p);else bins.push({xy,items:[p]});
  }
  for(const {items} of bins){
   const p=items[0];
   if(items.length===1){
    L.circleMarker(p.ll,{radius:9,color:p.approx?'#875115':'#fff',weight:2,dashArray:p.approx?'3 3':null,fillColor:'#e5b558',fillOpacity:p.approx?.53:1})
    .bindTooltip(esc(cards[p.id].name)+(p.approx?' · ước lượng':'')).on('click',()=>{if(!measuring())open(p,false)}).addTo(group);
   }else{
    const b=L.latLngBounds(items.map(x=>x.ll)),center=b.getCenter();
    L.marker(center,{title:items.length+' dự án',icon:L.divIcon({className:'nat-cluster',iconSize:[34,34],html:String(items.length)})})
     .on('click',()=>{
      if(measuring())return;
      if(map.getZoom()<17&&map.distance(b.getNorthEast(),b.getSouthWest())>25)map.fitBounds(b.pad(.2),{maxZoom:17});
      else {const div=document.createElement('div');for(const x of items){const btn=document.createElement('button');btn.className='pp-c2';btn.textContent=cards[x.id].name;btn.onclick=()=>open(x,false);div.append(btn)}L.popup(PO).setLatLng(center).setContent(div).openOn(map)}
     }).addTo(group);
   }
  }
 }
 map.on('zoomend',markers);
 for(const key of ['cn-on','c-on'])document.getElementById(key).addEventListener('change',()=>{
  if(document.getElementById(key).checked){show.checked=false;markers()}
 });
 show.addEventListener('change',()=>{
  if(show.checked)for(const key of ['cn-on','c-on']){
   const cb=document.getElementById(key);
   if(cb.checked){cb.checked=false;cb.dispatchEvent(new Event('change'))}
  }
 });
 const keys=[
  ['1','Trung tâm','Tài chính và dịch vụ quốc tế',['1'],'#ffc85c',[10.773,106.67]],
  ['2','Đông','Đổi mới sáng tạo và công nghệ cao',['2'],'#50acff',[10.916,106.846]],
  ['3','Tây','Đô thị, y tế và giáo dục',['3A','3B'],'#fb7f97',[10.89,106.448]],
  ['4','Bắc','Công nghiệp và logistics Bình Dương',['4'],'#ce93ff',[11.186,106.72]],
  ['5','Nam','Cảng biển, thương mại tự do và năng lượng',['8'],'#39dcbd',[10.547,107.079]]
 ].map(([id,name,topic,parts,color,ll])=>({id,name,topic,parts,color,ll}));
 const labels=L.layerGroup().addTo(map);
 let pole=['all',...keys.map(k=>k.id)].includes(params.get('poles'))?params.get('poles'):'';
 function activate(value){
  pole=value;area.value='';line.checked=false;showTab('du-an');
  update(true);
 }
 for(const k of [{id:'all',name:'Tất cả',color:'#eee'},...keys]){
  const btn=document.createElement('button');btn.type='button';btn.dataset.pole=k.id;
  btn.style.setProperty('--key',k.color);btn.textContent=(k.id==='all'?'':k.id+' · ')+k.name;
  btn.onclick=()=>activate(k.id);$('buttons').append(btn);
  const quick=btn.cloneNode(true);quick.onclick=btn.onclick;$('quick').append(quick);
 }
 $('launch').onclick=()=>activate(pole?'':'all');
 $('go').onclick=()=>activate('all');
 function paintKeys(){
  $('launch').setAttribute('aria-pressed',String(!!pole));
  $('quick').hidden=!pole;
  $('related-row').hidden=area.value!=='LT';
  for(const btn of [...$('buttons').children,...$('quick').children])btn.setAttribute('aria-pressed',String(btn.dataset.pole===pole));
  const k=keys.find(k=>k.id===pole);
  $('info').textContent=k?k.topic+' · Lọc theo vùng '+k.parts.join(' và ')+'.':pole?'Chọn một cực để lọc danh sách dự án.':'';
 }
 function drawLabels(){
  if(map.getZoom()>12||pole!=='all')return;
  for(const k of keys){
   if(pole!=='all'&&pole!==k.id)continue;
   const wide=map.getZoom()>=10,w=wide?106:32;
   L.marker(k.ll,{title:k.name+' · '+k.topic,zIndexOffset:950,
    icon:L.divIcon({className:'nat-key',iconSize:[w,28],html:'<div class="nat-pole-label" style="--key:'+k.color+'">'+k.id+(wide?' · '+k.name:'')+'</div>'})})
    .on('click',()=>{if(!measuring())activate(k.id)}).addTo(labels);
  }
 }
 map.on('zoomend',()=>{labels.clearLayers();if(pole)drawLabels()});
 function pick(r){
  if(measuring())return;
  if(pole){const k=keys.find(v=>v.parts.includes(r.id));if(k)activate(k.id);return}
  area.value=r.id.startsWith('LT')?'LT':r.id;refresh(true);
 }
 map.on('click',e=>{
  if(measuring()||(!pole&&!line.checked)||!regions||e.originalEvent?.target?.tagName!=='CANVAS'||e.sourceTarget!==map)return;
  const hit=regions.find(r=>!r.id.startsWith('LT')&&inside({ll:[e.latlng.lat,e.latlng.lng]},r));
  if(hit)pick(hit);
 });
 function fit(){
  let b=L.latLngBounds(active.map(p=>p.ll));
  if(regions&&(pole||area.value||line.checked)){
   b=L.latLngBounds([]);
   for(const r of regions){
    const keep=pole?keys.some(k=>(pole==='all'||pole===k.id)&&k.parts.includes(r.id)):
      area.value==='LT'?r.id.startsWith('LT'):area.value?r.id===area.value:!r.id.startsWith('LT')&&r.id!=='10';
    if(keep)b.extend(r.layer.getBounds());
   }
  }
  if(b.isValid()){closeSide();map.fitBounds(b,{paddingTopLeft:[32,40],paddingBottomRight:[28,innerWidth<=760?145:38],maxZoom:15,animate:false})}
 }
 function refresh(zoom=false){
  const id=area.value,lt=id==='LT';
  outlines.clearLayers();labels.clearLayers();paintKeys();
  if((pole||id||line.checked)&&!regions){
   $('desc').textContent='Đang tải đường ranh…';group.clearLayers();
   if(!loading)loading=read('vung-06');
   loading.then(data=>{
    if(!regions)regions=data.map(r=>{
     const layer=L.geoJSON(r.shape,{bubblingMouseEvents:false,renderer:pen,pane:'natRegions',smoothFactor:.55})
      .bindTooltip(esc(r.name),{sticky:true})
      .on('click',()=>pick(r));
     return {...r,layer};
    });
    refresh(zoom);
   }).catch(()=>{loading=null;$('desc').textContent='Chưa tải được ranh. Bỏ chọn để thử lại.'});
   return;
  }
  const selected=regions?.find(r=>r.id===id);
  for(const r of regions||[]){
   if(pole){
    const target=keys.find(k=>k.parts.includes(r.id));
    if(!target)continue;
    const on=pole==='all'||pole===target.id;
    r.layer.setTooltipContent(target.name+' · '+target.topic);
    r.layer.setStyle({weight:on?2:1,color:target.color,opacity:on?1:.35,dashArray:'5 3',fillOpacity:on?+$('alpha').value/100:.035}).addTo(outlines);
    continue;
   }
   r.layer.setTooltipContent(esc(r.name));
   const partial=r.id==='LT?';
   if(r.id.startsWith('LT')?!lt:(!line.checked&&r.id!==id))continue;
   r.layer.setStyle({color:r.color,weight:r.id===id?3:1.6,dashArray:partial?'6 5':null,fillOpacity:partial?.035:(id&&r.id!==id?.065:+$('alpha').value/100)}).addTo(outlines);
  }
  $('desc').innerHTML=lt?'Đề án Long Thành · Xanh là 5 xã đề xuất nhập toàn bộ. Nét đứt bao 10 địa bàn chỉ nhập một phần, chưa xác định phần ranh cắt. Chỉ lọc ghim trong phần xanh. <a target="_blank" rel="noopener" href="https://longthanh.dongnai.gov.vn/vi/news/kinh-te-moi-truong/phuong-long-thanh-to-chuc-lay-y-kien-nhan-dan-tren-dia-ban-doi-voi-de-an-thanh-lap-don-vi-hanh-chinh-gan-voi-hinh-thanh-khu-kinh-te-dac-biet-long-thanh-655.html?download=1&id=0#page=26">Bản vẽ đề án ↗</a>':selected?esc(selected.name)+' · '+selected.wards.length+' đơn vị quy đổi. Lọc theo điểm tham chiếu.':'';
  if(pole)drawLabels();
  const chosen=keys.find(k=>k.id===pole);
  const related=lt&&$('related').checked;
  const partialZone=lt&&regions.find(r=>r.id==='LT?');
  if(related)$('desc').innerHTML=$('desc').innerHTML.replace('Chỉ lọc ghim trong phần xanh.','Ghim trong nét đứt chỉ để đối chiếu, chưa xác định thuộc đề án.');
  const matches=r=>chosen?chosen.parts.includes(r.id):keys.some(k=>k.parts.includes(r.id));
  active=points.filter(p=>(!pole||regions.some(r=>matches(r)&&inside(p,r)))&&(cards[p.id].published||stub.checked)&&(!selected||inside(p,selected)||(related&&inside(p,partialZone))));
  if(id==='7')$('desc').innerHTML+=' Khu lấn biển có thể nằm ngoài đường bờ của lớp địa giới. <a href="/cam-nang/vinhome-green-paradise/">Xem Vinhomes Green Paradise</a>';
  if(lt)$('desc').innerHTML+=' <a href="/cam-nang/vung-ve-tinh-san-bay-long-thanh/">Xem vùng vệ tinh sân bay</a>';
  $('total').textContent=active.length+' dự án · '+active.filter(p=>p.approx).length+' vị trí ước lượng';
  $('list').textContent='';
  for(const p of active){
   const c=cards[p.id],btn=document.createElement('button');
   btn.innerHTML='<img loading="lazy" alt="" src="'+esc(c.image)+'"><span>'+esc(c.name)+'<small>'+esc(related&&inside(p,partialZone)?'Chưa rõ thuộc đề án'+(p.approx?' · ước lượng':''):p.approx?'Vị trí ước lượng':c.region)+(c.published?'':' · Đang cập nhật')+'</small></span>';
   btn.onclick=()=>open(p,true);$('list').append(btn);
  }
  markers();if(zoom)fit();
 }
 function update(zoom){map.closePopup();refresh(zoom)}
 $('related').onchange=()=>update(false);
 area.onchange=()=>{pole='';if(area.value==='LT')line.checked=false;update(true)};
 line.onchange=()=>{pole='';if(!line.checked&&area.value!=='LT')area.value='';update(line.checked)};
 show.onchange=()=>update(false);stub.onchange=()=>update(false);
 $('alpha').oninput=()=>refresh();$('fit').onclick=fit;
 $('clear').onclick=()=>{pole='';area.value='';line.checked=false;update(true)};
 $('hcm').onclick=()=>{pole='';showTab('du-an');area.value='';line.checked=true;update(true)};
 $('lt').onclick=()=>{pole='';showTab('du-an');area.value='LT';line.checked=false;update(true)};
 async function load(P,C){
  try{
   cards=await read('ho-so');
   const seen=new Set();
   for(const [code,arr] of [['p',P],['c',C]])for(const p of arr){
    if(!cards[p.id]||seen.has(p.id)||!Number.isFinite(p.lat)||!Number.isFinite(p.lng))continue;
    seen.add(p.id);points.push({...p,ll:[p.lat,p.lng],key:code+'='+p.id,approx:p.approx||p.posApprox});
   }
   points.sort((a,b)=>cards[a.id].name.localeCompare(cards[b.id].name,'vi'));
   for(const [s,c] of Object.entries(cards))if(!seen.has(s)){
    $('missing').hidden=false;const a=document.createElement('a');a.href='/cam-nang/'+s+'/';a.textContent=c.name;$('pending').append(a);
   }
   if(!area.value&&params.has('region'))area.value=params.get('region');
   if(params.has('partial'))$('related').checked=params.get('partial')==='1';
   if(params.has('pins'))show.checked=params.get('pins')!=='0';
   if(params.has('drafts'))stub.checked=params.get('drafts')==='1';
   if(params.has('regions'))line.checked=params.get('regions')==='1';
   if(params.has('shade'))$('alpha').value=params.get('shade');
   if(pole){area.value='';line.checked=false}
   refresh(!params.has('view')&&!!(pole||area.value));
  }catch(e){$('total').textContent='Chưa tải được hồ sơ. Vui lòng tải lại.';console.error(e)}
 }
 function save(u){if(pole)u.searchParams.set('poles',pole);if(area.value==='LT'&&$('related').checked)u.searchParams.set('partial','1');for(const [k,v] of Object.entries({region:area.value,pins:+show.checked,drafts:+stub.checked,regions:+line.checked,shade:$('alpha').value}))u.searchParams.set(k,v)}
 return {load,save,cover};
};
