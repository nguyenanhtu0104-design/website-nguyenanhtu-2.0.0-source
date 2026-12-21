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
 const read=async file=>{const r=await fetch(file+'.json?v=2.114.0');if(!r.ok)throw Error(file);return r.json()};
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
 // The main Leaflet canvas can capture background clicks above the SVG.
 map.on('click',e=>{
  if(measuring()||!line.checked||!regions||e.originalEvent?.target?.tagName!=='CANVAS'||e.sourceTarget!==map)return;
  const hit=regions.find(r=>!r.id.startsWith('LT')&&inside({ll:[e.latlng.lat,e.latlng.lng]},r));
  if(hit&&area.value!==hit.id){area.value=hit.id;refresh(true)}
 });
 function fit(){
  const r=regions?.find(v=>v.id===area.value);
  const b=r?r.layer.getBounds():line.checked&&regions?L.latLngBounds(regions.filter(v=>!v.id.startsWith('LT')&&v.id!=='10').map(v=>v.layer.getBounds()).flatMap(b=>[b.getNorthEast(),b.getSouthWest()])):L.latLngBounds(active.map(p=>p.ll));
  if(b.isValid()){closeSide();map.fitBounds(b,{padding:[35,35],maxZoom:15})}
 }
 function refresh(zoom=false){
  const id=area.value,lt=id==='LT';
  outlines.clearLayers();
  if((id||line.checked)&&!regions){
   $('desc').textContent='Đang tải đường ranh…';group.clearLayers();
   loading??=read('vung-06');
   loading.then(data=>{
    if(!regions)regions=data.map(r=>{
     const layer=L.geoJSON(r.shape,{renderer:pen,pane:'natRegions',smoothFactor:.55})
      .bindTooltip(esc(r.name),{sticky:true})
      .on('click',()=>{if(measuring())return;area.value=r.id.startsWith('LT')?'LT':r.id;refresh(true)});
     return {...r,layer};
    });
    refresh(zoom);
   }).catch(()=>{loading=null;$('desc').textContent='Chưa tải được ranh. Bỏ chọn để thử lại.'});
   return;
  }
  const selected=regions?.find(r=>r.id===id);
  for(const r of regions||[]){
   const partial=r.id==='LT?';
   if(r.id.startsWith('LT')?!lt:(!line.checked&&r.id!==id))continue;
   r.layer.setStyle({color:r.color,weight:r.id===id?3:1.6,dashArray:partial?'6 5':null,fillOpacity:partial?.035:(id&&r.id!==id?.065:+$('alpha').value/100)}).addTo(outlines);
  }
  $('desc').innerHTML=lt?'Đề án Long Thành · Xanh là 5 xã đề xuất nhập toàn bộ. Nét đứt bao 10 địa bàn chỉ nhập một phần, chưa xác định phần ranh cắt. Chỉ lọc ghim trong phần xanh. <a target="_blank" rel="noopener" href="https://longthanh.dongnai.gov.vn/vi/news/kinh-te-moi-truong/phuong-long-thanh-to-chuc-lay-y-kien-nhan-dan-tren-dia-ban-doi-voi-de-an-thanh-lap-don-vi-hanh-chinh-gan-voi-hinh-thanh-khu-kinh-te-dac-biet-long-thanh-655.html?download=1&id=0#page=26">Bản vẽ đề án ↗</a>':selected?esc(selected.name)+' · '+selected.wards.length+' đơn vị quy đổi. Lọc theo điểm tham chiếu.':'';
  active=points.filter(p=>(cards[p.id].published||stub.checked)&&(!selected||inside(p,selected)));
  if(id==='7')$('desc').innerHTML+=' Khu lấn biển có thể nằm ngoài đường bờ của lớp địa giới. <a href="/cam-nang/vinhome-green-paradise/">Xem Vinhomes Green Paradise</a>';
  if(lt)$('desc').innerHTML+=' <a href="/cam-nang/vung-ve-tinh-san-bay-long-thanh/">Xem vùng vệ tinh sân bay</a>';
  $('total').textContent=active.length+' dự án · '+active.filter(p=>p.approx).length+' vị trí ước lượng';
  $('list').replaceChildren();
  for(const p of active){
   const c=cards[p.id],btn=document.createElement('button');
   btn.innerHTML='<img loading="lazy" alt="" src="'+esc(c.image)+'"><span>'+esc(c.name)+'<small>'+esc(p.approx?'Vị trí ước lượng':c.region)+(c.published?'':' · Đang cập nhật')+'</small></span>';
   btn.onclick=()=>open(p,true);$('list').append(btn);
  }
  markers();if(zoom)fit();
 }
 function update(zoom){map.closePopup();refresh(zoom)}
 area.onchange=()=>{if(area.value==='LT')line.checked=false;update(true)};
 line.onchange=()=>{if(!line.checked&&area.value!=='LT')area.value='';update(line.checked)};
 show.onchange=()=>update(false);stub.onchange=()=>update(false);
 $('alpha').oninput=()=>refresh();$('fit').onclick=fit;
 $('clear').onclick=()=>{area.value='';line.checked=false;update(true)};
 $('hcm').onclick=()=>{showTab('du-an');area.value='';line.checked=true;update(true)};
 $('lt').onclick=()=>{showTab('du-an');area.value='LT';line.checked=false;update(true)};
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
   if(params.has('pins'))show.checked=params.get('pins')!=='0';
   if(params.has('drafts'))stub.checked=params.get('drafts')==='1';
   if(params.has('regions'))line.checked=params.get('regions')==='1';
   if(params.has('shade'))$('alpha').value=params.get('shade');
   refresh(!params.has('view')&&!!area.value);
  }catch(e){$('total').textContent='Chưa tải được hồ sơ. Vui lòng tải lại.';console.error(e)}
 }
 function save(u){for(const [k,v] of Object.entries({region:area.value,pins:+show.checked,drafts:+stub.checked,regions:+line.checked,shade:$('alpha').value}))u.searchParams.set(k,v)}
 return {load,save,cover};
};
