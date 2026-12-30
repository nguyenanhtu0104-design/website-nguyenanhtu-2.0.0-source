'use strict';
window.natLayers=function({map,esc,PO,closeSide,showTab,nearHtml,linkBtn,measuring}){
 const $=id=>document.getElementById('nat-'+id), params=new URLSearchParams(location.search);
 const group=L.layerGroup().addTo(map), outlines=L.layerGroup().addTo(map);
 const area=$('area'),line=$('line'),show=$('show'),stub=$('stub');
 const options={'1':'Lõi đô thị','2':'Đổi mới sáng tạo phía Đông','3A':'Tây – Tây Nam','3B':'Tây Bắc','4':'Công nghiệp và dịch vụ Bình Dương','5A':'Sinh thái Tây Bắc','5B':'Sinh thái Đông Nam','6':'Nhà Bè – Hiệp Phước','7':'Sinh thái biển Cần Giờ','8':'Cảng biển và công nghiệp','9':'Du lịch biển','10':'Côn Đảo'};
 for(const id of '1 2 3A 3B 4 5A 5B 6 7 8 9 10'.split(' '))area.add(new Option('Vùng '+id+' · '+options[id],id));
 area.add(new Option('Long Thành · đề án','LT'));area.add(new Option('Đồng Nai · phân vùng','DN'));
 area.add(new Option('Tây Ninh · Quy hoạch đã duyệt','TN'));area.add(new Option('Đồng Nai · Cụm trung tâm','CC'));area.add(new Option('Hồ sơ phân khu đã duyệt','PK'));
 for(const option of area.options)if(['LT','DN','TN','CC','PK'].includes(option.value))option.hidden=true;
 const books=[...document.querySelectorAll('[data-book]')],places=[...document.querySelectorAll('[data-place]')];
 function book(key){
  for(const b of books)b.hidden=b.dataset.book!==key;
  for(const b of places)b.setAttribute('aria-pressed',String(b.dataset.place===key));
 }
 book('HCM');
 for(const b of places)b.onclick=()=>{
  if(b.getAttribute('aria-pressed')==='true')return;
  for(const id of ['t-on','h-on','k-on']){
   const box=document.getElementById(id);if(box.checked)box.click();
  }
  natSheets.off();
  line.checked=false;area.value='';chosen=tnChoice=pkChoice='';book(b.dataset.place);update(false);
 };
 const pane=map.createPane('natRegions');pane.style.zIndex=355;
 const pen=L.svg({pane:'natRegions'});
 let cards={},points=[],active=[],regions,loading;
 const read=async file=>{const r=await fetch(file+'.json?v=2.177.0');if(!r.ok)throw Error(file);return r.json()};
 function cover(id){
  const c=cards[id];return c?'<a href="/cam-nang/'+esc(id)+'/"><img class="nat-cover" src="'+esc(c.image)+'" alt="'+esc(c.caption+' · '+c.name)+'"></a><small>'+esc(c.caption)+'</small>':'';
 }
 function popup(p){
  const c=cards[p.id];
  return cover(p.id)+(isDN()?'<div class="pp-m">'+esc(placeText(p))+'</div>':'')+'<div class="pp-t">'+esc(c.name)+'</div><div class="pp-m">'+esc(c.sub||c.region)+(c.facts?'<br>'+esc(c.facts):'')+'<br><i>'+esc(p.approx?'Vị trí ước lượng · '+(p.src||p.zone):p.pos||p.zone)+'</i></div><a class="pp-a" href="/cam-nang/'+esc(p.id)+'/">'+(c.published?'Xem hồ sơ dự án':'Trang đang cập nhật')+' →</a><div class="pp-row"><button class="pp-c2" data-rad="'+p.key+'">Vẽ vòng 500 m / 1 km</button>'+linkBtn(p.key)+'</div><details><summary>Ga và tuyến gần đây</summary>'+nearHtml(p.ll)+'</details>';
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
    L.circleMarker(p.ll,{renderer:pinPen,radius:9,color:p.approx?'#875115':'#fff',weight:2,dashArray:p.approx?'3 3':null,fillColor:'#e5b558',fillOpacity:p.approx?.53:1})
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
 const themes=['Đổi mới sáng tạo, hàng không, công nghệ cao','Công nghiệp sinh thái và cửa khẩu','Nông nghiệp công nghệ cao','Thiên nhiên và giải trí sinh thái','Nông nghiệp công nghệ cao và đô thị giáo dục'];
 const colors=['#1ba991','#b785e1','#92b54a','#459be3','#ed9850'];
 const isDN=()=>['LT','DN','CC'].includes(area.value),isLT=()=>area.value==='LT',isCC=()=>area.value==='CC';
 const here=L.layerGroup().addTo(map),names=L.layerGroup().addTo(map);
 map.createPane('natDongNai').style.zIndex=412;
 map.createPane('natPins').style.zIndex=425;
 const dnPen=L.svg({pane:'natDongNai'}),pinPen=L.svg({pane:'natPins'});
 const choice=$('ward'),badge=$('badge');
 let all=[],visible=[],chosen=params.get('sector')||'',request,dataset;
 const decimal=(v,n=3)=>Number(v).toLocaleString('vi-VN',{minimumFractionDigits:n,maximumFractionDigits:n});
 const ok=w=>w.cum.some(r=>r.st==='duyet'),doing=w=>w.cum.some(r=>r.st==='lap');
 const color=w=>isCC()?ok(w)?'#13a889':'#ee902e':isLT()?w.whole?'#13a889':'#ee902e':colors[w.z];
 const fmtName=w=>w.name.replace(/^(Phường|Xã) /,'');
 const eligible=w=>isCC()?w.cum.length>0:isLT()?w.km!==null:true;
 const inSelection=w=>eligible(w)&&(!chosen||chosen===w.code||(isCC()?(chosen==='duyet'&&ok(w))||(chosen==='lap'&&doing(w)):chosen===('z'+w.z)||chosen===(w.whole?'whole':'part')));
 const placeText=p=>{
  const w=all.find(a=>a.code===p.dn);
  if(!w)return 'Ngoài phạm vi đang xem';
  return w.name+(p.approx?' · Ghim ước lượng':'')+(isLT()?p.lt?' · Trong ranh khu kinh tế đặc biệt (dự kiến)':' · Ngoài ranh':'');
 };
 function hideDN(){
  here.clearLayers();names.clearLayers();badge.hidden=$('dn').hidden=true;
  $('lt').setAttribute('aria-pressed','false');$('allDN').setAttribute('aria-pressed','false');$('cc').setAttribute('aria-pressed','false');
 }
 function switchDN(id,mode=''){
  showTab('quy-hoach');line.checked=false;area.value=id;tnChoice=mode;chosen='';$('related').checked=false;
  update(true);
 }
 $('lt').onclick=()=>switchDN('LT');
 $('allDN').onclick=()=>switchDN('DN');
 $('cc').onclick=()=>switchDN('CC');
 document.addEventListener('click',e=>{const b=e.target.closest('.sheetGo');if(!b)return;map.closePopup();closeSide();natSheets.open(b.dataset.go)});
 $('exit').onclick=()=>{chosen='';area.value='';update(false)};
 $('reset').onclick=()=>{chosen='';update(true)};
 $('related').onchange=()=>update(false);
 $('khu').onchange=()=>update(false);
 badge.onclick=()=>{
  showTab('quy-hoach');const side=document.getElementById('side');
  if(innerWidth<=760)side.dataset.sheet=side.dataset.sheet==='peek'?'half':'peek';
  else if(side.classList.contains('closed'))document.getElementById('tg').click();
  document.querySelector('.panes').scrollTop=0;
 };
 const sheetBtn=k=>k?'<button type="button" class="sheetGo" data-go="'+esc(k)+'">Mở bản vẽ sử dụng đất trên Maps</button>':'';
 function cumDetail(r){
  return '<article><strong>'+esc(r.name)+'</strong><div>'+(r.st==='duyet'?'Đã duyệt':'Đang lập')+' · '+esc(r.loai)+'</div><div>'+esc(r.label)+'</div>'+(r.ha?'<div>'+(r.ha>9999?decimal(r.ha/100,1)+' km²':r.ha.toLocaleString('vi-VN')+' ha')+(r.dan?' · '+esc(r.dan):'')+'</div>':'')+
   '<p>'+esc(r.note)+'</p>'+(r.sheet?sheetBtn(r.sheet):'')+'<a target="_blank" rel="noopener" href="'+esc(r.url)+'">'+esc(r.source)+' ↗</a></article>';
 }
 function focusWard(w){
  if(measuring())return;
  if(isCC()){
   L.popup({...PO,maxHeight:Math.max(140,Math.min(330,innerHeight-310))}).setLatLng(w.pt).setContent('<div class="pp-t">'+esc(w.name)+'</div><div class="tnDetails">'+w.cum.map(cumDetail).join('')+'<small>Tô theo địa giới xã, phường. Không phải ranh đồ án.</small></div>').openOn(map);return;
  }
  const v=dataset.xa[w.code];
  const source=w.km!==null?'<p><strong>'+decimal(w.km)+' km²</strong> đề xuất nhập '+(w.whole?'toàn bộ.':'từ địa bàn này, phần tô màu bên trong viền đỏ.')+'<br>'+ranh.dan[w.code].toLocaleString('vi-VN')+' người trong phần nhập.'+(ranh.con[w.code]?' Phần còn lại: '+ranh.con[w.code]+'.':'')+'</p>':'';
  L.popup(PO).setLatLng(w.pt).setContent('<div class="pp-t">'+esc(w.name)+'</div>'+source+'<div class="pp-m">'+themes[w.z]+'</div><b>Chỉ tiêu năm 2030 · cả địa bàn</b><br>'+['Diện tích tự nhiên','Nông nghiệp','Phi nông nghiệp','Đất ở','Khu công nghiệp','Cụm công nghiệp','Thương mại, dịch vụ','Giao thông','Khu vui chơi'].map((n,i)=>v[i]==null?'':n+' · '+decimal(v[i],2)+' ha').filter(Boolean).join('<br>')+'<p>QĐ 4079 · Phụ lục XXVI. Không dùng để tra cứu thửa đất.</p>'+(dataset.raSoat.includes(w.code)?'<b>Đường địa giới đang rà soát.</b>':'')).openOn(map);
 }
 choice.onchange=()=>{chosen=choice.value;update(true);const w=all.find(x=>x.code===chosen);if(w)focusWard(w)};
 function frameDN(){
  const b=L.latLngBounds([]);for(const w of visible)b.extend((isLT()?w.phan:w.layer).getBounds());
  if(b.isValid()){closeSide();map.fitBounds(b,{paddingTopLeft:[32,48],paddingBottomRight:[30,innerWidth<=760?174:60],maxZoom:14,animate:false})}
 }
 function labelDN(){
  names.clearLayers();if(!isDN()||!visible.length)return;
  const occupied=[],bounds=map.getBounds(),small=area.value==='DN'&&map.getZoom()<10&&visible.length>1;
  function tag(pt,name,c){
   if(!bounds.contains(pt))return;
   const xy=map.latLngToContainerPoint(pt),width=name.length*6.7+14;
   if(occupied.some(p=>Math.abs(p.y-xy.y)<23&&Math.abs(p.x-xy.x)<(p.width+width)/2))return;
   occupied.push({x:xy.x,y:xy.y,width});
   L.marker(pt,{interactive:false,keyboard:false,zIndexOffset:-500,icon:L.divIcon({className:'dnName',iconSize:[width,20],html:'<span style="--dn:'+c+'">'+esc(name)+'</span>'})}).addTo(names);
  }
  if(small){
   ['Hàng không','Cửa khẩu','Nông nghiệp','Sinh thái','Đô thị giáo dục'].forEach((n,z)=>{
    const b=L.latLngBounds([]);visible.filter(w=>w.z===z).forEach(w=>b.extend(w.layer.getBounds()));
    if(b.isValid())tag(b.getCenter(),n,colors[z]);
   });
  }else{
   if(isLT()){const [a,,c]=ranh.sanBay;tag([(a[0]+c[0])/2,(a[1]+c[1])/2],'Sân bay Long Thành','#fff');tag(ranh.nhonTrach,'Phường Nhơn Trạch mới','#4b9bff');if($('khu').checked)for(const k of ranh.khu)tag(k.pt,k.nhan||k.ten,'#b57be8')}
   for(const w of visible)tag(isLT()?w.ptLT:w.pt,fmtName(w),color(w));
  }
 }
 map.on('moveend',labelDN);
 let ranh;
 function createWards([top,d,detail,cum,cut]){
  ranh={...cut,shape:cut.outline,line:L.geoJSON(cut.outline,{renderer:dnPen,pane:'natDongNai',interactive:false,smoothFactor:.25,style:{color:'#d3242b',weight:3.2,fill:false}}),nt:L.geoJSON(cut.nhonTrachRanh,{renderer:dnPen,pane:'natDongNai',interactive:false,smoothFactor:.25,style:{color:'#4b9bff',weight:7,fill:true,fillColor:'#4b9bff',fillOpacity:.14}}),bay:L.polygon(cut.sanBay,{renderer:dnPen,pane:'natDongNai',interactive:false,color:'#fff',weight:1.8,dashArray:'6 5',fill:false})};
  ranh.khu.forEach(k=>{
   k.lop=L.geoJSON(k.g,{renderer:dnPen,pane:'natDongNai',smoothFactor:.25,bubblingMouseEvents:false,style:{color:'#fff',weight:2,fillColor:'#8b46c9',fillOpacity:.62}})
    .bindTooltip(esc(k.ten)+' · đã duyệt',{sticky:true}).on('click',e=>{
     if(measuring())return;
     L.popup(PO).setLatLng(e.latlng).setContent('<div class="pp-t">'+esc(k.ten)+'</div><div class="tnDetails"><article><div>Phân khu 1/2.000 đã duyệt · '+esc(k.qd)+'</div><div>'+esc(k.ha)+' · '+esc(k.dan)+'</div><p>'+esc(k.viec)+'</p>'+sheetBtn(k.ve)+'</article></div>').openOn(map);
    });
  });
  dataset=d;
  return topojson.feature(top,top.objects.wards).features.map(f=>{
   const [code,name,pt,z,km,whole]=f.properties;
   const precise=detail[code];
   if(precise)f.geometry=topojson.feature(precise,precise.objects.w).geometry;
   const shape=f.geometry.type==='Polygon'?{coordinates:[f.geometry.coordinates]}:f.geometry;
   const w={code,name,pt,z,km,whole,shape,cum:cum.plans.filter(r=>r.wards.includes(code))};
   w.layer=L.geoJSON(f,{renderer:dnPen,pane:'natDongNai',smoothFactor:.25,bubblingMouseEvents:false})
    .bindTooltip(esc(name),{sticky:true}).on('click',()=>focusWard(w));
   if(cut.parts[code]){
    w.ptLT=cut.pt[code];
    w.phan=L.geoJSON(cut.parts[code],{renderer:dnPen,pane:'natDongNai',smoothFactor:.25,bubblingMouseEvents:false})
     .bindTooltip(esc(name)+' · phần thuộc khu kinh tế đặc biệt',{sticky:true}).on('click',()=>focusWard(w));
   }
   return w;
  }).sort((a,b)=>fmtName(a).localeCompare(fmtName(b),'vi'));
 }
 function drawDN(zoom){
  const lt=isLT(),cc=isCC();
  $('dn').hidden=badge.hidden=false;
  $('lt').setAttribute('aria-pressed',String(lt));$('allDN').setAttribute('aria-pressed',String(!lt&&!cc));$('cc').setAttribute('aria-pressed',String(cc));
  $('title').textContent=cc?'Cụm trung tâm Đồng Nai':lt?'Khu kinh tế đặc biệt Long Thành':'Đồng Nai · Quy hoạch đến 2030';
  $('desc').textContent='';$('relrow').hidden=$('khurow').hidden=!lt;
  if(!all.length){
   $('summary').textContent='Đang tải địa giới Đồng Nai…';group.clearLayers();$('list').textContent='';badge.textContent='Đang tải…';
   if(!request)request=Promise.all([read('dong-nai-4079'),read('chi-tieu-dat-75'),read('long-thanh-dia-gioi'),read('cum-dong-nai'),read('long-thanh-ranh')]).then(createWards);
   request.then(data=>{all=data;if(isDN())drawDN(zoom)}).catch(e=>{request=null;console.error(e);$('summary').textContent=badge.textContent='Lỗi dữ liệu · Chọn lại để thử lại'});
   return;
  }
  if(!all.some(inSelection)||(!lt&&['whole','part'].includes(chosen))||(!cc&&['duyet','lap'].includes(chosen))||((lt||cc)&&chosen.startsWith('z')))chosen='';
  here.clearLayers();visible=all.filter(inSelection);
  const alpha=+$('alpha').value/100;
  for(const w of visible){
   const part=cc?!ok(w):lt&&!w.whole;
   if(lt){
    w.layer.setStyle({color:'#dfe3e8',weight:1,fillOpacity:0,fillColor:'#dfe3e8',dashArray:'3 4'}).addTo(here);
    w.phan.setStyle({color:'#fff',weight:1.1,fillColor:color(w),fillOpacity:Math.max(.12,alpha*1.3)}).addTo(here);
    continue;
   }
   w.layer.setStyle({color:color(w),weight:part?2:lt||cc?1.8:1.2,fillOpacity:part?0:alpha,dashArray:part?'6 5':null,fillColor:color(w)}).addTo(here);
   if(cc&&!part&&doing(w))L.geoJSON(w.layer.toGeoJSON(),{renderer:dnPen,pane:'natDongNai',interactive:false,style:{weight:2.4,dashArray:'6 7',color:'#ee902e',fill:false}}).addTo(here);
  }
  if(lt){ranh.nt.addTo(here);if($('khu').checked)for(const k of ranh.khu)k.lop.addTo(here).bringToFront();ranh.line.addTo(here).bringToFront();ranh.bay.addTo(here).bringToFront()}
  $('summary').textContent=cc?'Xanh là địa bàn có đồ án đã duyệt. Viền cam đứt là địa bàn có đồ án đang lập. Tô theo xã, phường, chưa phải ranh đồ án. Quy hoạch chung Biên Hòa, Trảng Bom, Long Thành, Nhơn Trạch đang tạm dừng theo công văn 10250 ngày 05/12/2026. Rà soát 30/12/2026.':lt?'Khu kinh tế đặc biệt là toàn bộ phường Long Thành mới (dự kiến), hơn 918 km², hơn 367.000 người. Viền đỏ là ranh. Xanh là 5 xã nhập trọn, cam là phần nhập từ 10 xã, phường. Tím là 4 khu đô thị đã duyệt quy hoạch, nhấn để xem chức năng và mở bản vẽ. Viền xanh dương là phường Nhơn Trạch mới, nằm ngoài khu: gần 104 km², hơn 287.000 người. HĐND thành phố thông qua ngày 09/12/2026, đang chờ cấp trung ương quyết định. Ranh nắn từ sơ đồ phương án, có thể lệch khoảng 100 m, không dùng xác định ranh thửa. Rà soát 25/12/2026.':'95 xã, phường · Tầm nhìn 2050. Phân vùng theo QĐ 4079, dựng lại từ địa giới tham khảo. Chọn địa bàn để xem chỉ tiêu đất.';
  $('source').innerHTML=cc?'<span class="tnDetails" style="display:block">'+[...new Set(visible.flatMap(w=>w.cum))].filter(r=>!['duyet','lap'].includes(chosen)||r.st===chosen).sort((a,b)=>a.st.localeCompare(b.st)).map(cumDetail).join('')+'</span>':lt?'<a target="_blank" rel="noopener" href="https://binhan.dongnai.gov.vn/vi/news/hoat-dong-chinh-quyen-nha-nuoc/xa-binh-an-to-chuc-lay-y-kien-nhan-dan-ve-de-an-thanh-lap-don-vi-hanh-chinh-gan-voi-hinh-thanh-khu-kinh-te-dac-biet-long-thanh-1748.html?download=1&id=0#page=1">Sơ đồ đề án ↗</a> · <a target="_blank" rel="noopener" href="https://binhan.dongnai.gov.vn/vi/news/hoat-dong-chinh-quyen-nha-nuoc/xa-binh-an-to-chuc-lay-y-kien-nhan-dan-ve-de-an-thanh-lap-don-vi-hanh-chinh-gan-voi-hinh-thanh-khu-kinh-te-dac-biet-long-thanh-1748.html?download=1&id=0#page=3">Diện tích từng phần ↗</a>':'<a target="_blank" rel="noopener" href="https://sct.dongnai.gov.vn/vi/news/Tin-tuyen-truyen/quyet-dinh-phe-duyet-dieu-chinh-quy-hoach-thanh-pho-dong-nai-thoi-ky-2021-2030-tam-nhin-den-nam-2050-54489.html">Quyết định và phụ lục ↗</a>';
  $('key').textContent='';
  const buttons=cc?[['duyet','Đã duyệt','#13a889'],['lap','Đang lập','#ee902e']]:lt?[['whole','Nhập toàn bộ','#13a889'],['part','Nhập một phần','#ee902e']]:themes.map((s,i)=>['z'+i,s,colors[i]]);
  for(const [id,n,c] of buttons){
   const b=document.createElement('button');b.type='button';b.style.setProperty('--dn',c);
   b.textContent=n+' · '+(cc?new Set(all.flatMap(w=>w.cum.filter(r=>r.st===id))).size+' đồ án':all.filter(w=>eligible(w)&&(lt?w.whole===(id==='whole'):'z'+w.z===id)).length);
   b.setAttribute('aria-pressed',String(id===chosen));b.onclick=()=>{chosen=chosen===id?'':id;update(true)};$('key').append(b);
  }
  choice.textContent='';choice.add(new Option('Tất cả · '+all.filter(eligible).length+' địa bàn',''));
  for(const w of all.filter(eligible))choice.add(new Option(w.name+(lt?' · '+decimal(w.km)+' km²':''),w.code));
  choice.value=all.some(w=>w.code===chosen)?chosen:'';
  badge.textContent=(cc?'Cụm trung tâm':lt?'Long Thành':'Đồng Nai')+' · '+visible.length+' địa bàn ▴';
  for(const p of points)if(p.dn===undefined){
   const hits=all.filter(w=>w.layer.getBounds().contains(p.ll)&&inside(p,w));p.dn=hits.length===1?hits[0].code:'';p.lt=inside(p,ranh);
  }
  active=points.filter(p=>(cards[p.id].published||stub.checked)&&visible.some(w=>w.code===p.dn&&(!lt||p.lt||$('related').checked)));
  if(lt)$('desc').textContent=$('related').checked?'Gồm cả dự án nằm ngoài ranh, trong cùng 15 xã, phường. Nhấn ghim để xem trong hay ngoài.':'Chỉ hiện dự án nằm trong viền đỏ. Ghim ước lượng gần ranh cần đối chiếu lại.';
  showList(zoom);labelDN();
 }

 // Tây Ninh. One polygon per administrative unit; partial plans never imply coverage.
 const isTN=()=>area.value==='TN';
 const tnGroup=L.layerGroup().addTo(map),tnLabels=L.layerGroup().addTo(map);
 const tnPane=map.createPane('natTayNinh');tnPane.style.zIndex=414;
 const tnRenderer=L.svg({pane:'natTayNinh'});
 const tnBox=$('tn'),tnWard=$('tnWard'),tnPlan=$('tnPlan'),tnInfo=$('tnInfo');
 let tnData,tnLoad,tnShown=[],tnChoice=params.get('region')==='TN'?params.get('sector')||'':'';
 const tnType=r=>r.kind==='part'?'Phân khu':'Quy hoạch chung';
 const tnId=r=>r.ref?'qd'+r.ref:'group'+r.wards[0];
 const tnLink=(url,name)=>'<a target="_blank" rel="noopener" href="'+esc(url)+'">'+esc(name)+' ↗</a>';
 function tnDetail(r,w){
  const label=r.ref?'QĐ '+r.ref+'/QĐ-UBND':'Đã công bố';
  return '<article><strong>'+tnType(r)+' · '+esc(r.name)+'</strong><div>'+label+(r.date?' · '+r.date:'')+'</div><div>Khoảng '+r.ha.toLocaleString('vi-VN')+' ha cho cả đồ án</div>'+(r.dan?'<div>Dân số dự báo: '+esc(r.dan)+'</div>':'')+
   (w&&r.topics[w.code]?'<p><b>'+esc(r.topics[w.code])+'</b></p>':'')+
   '<p>'+esc(r.note)+'</p>'+(r.kind==='part'?'<p><b>Chưa có đường ranh phân khu trên nền bản đồ.</b></p>':'')+sheetBtn(r.sheet)+
   tnLink(r.url,r.source)+(r.maps?' · '+tnLink(r.maps,'Bản đồ phân khu'):'')+'</article>';
 }
 function tnFocus(w,pt){
  if(measuring())return;
  const content='<div class="pp-t">'+esc(w.name)+'</div><div class="tnDetails">'+(w.plans.map(r=>tnDetail(r,w)).join('')||'Chưa có hồ sơ trong kho. ')+'<small>Địa giới tham khảo. Cần đối chiếu bản vẽ gốc khi tra cứu thửa đất.</small></div>';
  L.popup({...PO,className:'tnPopup',autoPanPaddingTopLeft:[innerWidth<=760?12:55,innerWidth<=760?26:60],maxWidth:Math.min(315,innerWidth-76),maxHeight:Math.max(120,Math.min(330,innerHeight-310)),autoPanPaddingBottomRight:[24,innerWidth<=760?155:32]}).on('add',()=>map.getContainer().classList.add('tnReading')).on('remove',()=>map.getContainer().classList.remove('tnReading')).setLatLng(pt||w.pt).setContent(content).openOn(map);
 }
 function tnCreate(data){
  data.plans.sort((a,b)=>a.name.localeCompare(b.name,'vi'));
  data.wards=topojson.feature(data.top,data.top.objects.wards).features.map(f=>{
   const [code,name,pt]=f.properties;
   const plans=data.plans.filter(r=>r.wards.includes(code));
   
   const w={code,name,pt,plans,shape:f.geometry.type==='Polygon'?{coordinates:[f.geometry.coordinates]}:f.geometry};
   w.layer=L.geoJSON(f,{renderer:tnRenderer,pane:'natTayNinh',smoothFactor:.25,bubblingMouseEvents:false})
     .bindTooltip(esc(name),{sticky:true}).on('click',e=>tnFocus(w,e.latlng));
   return w;
  }).filter(Boolean).sort((a,b)=>fmtName(a).localeCompare(fmtName(b),'vi'));
  const common=data.plans.filter(r=>r.kind==='common').length;
  for(const [key,label] of [['','Tất cả hồ sơ'],['province','Toàn tỉnh · 96 xã, phường'],['common','Quy hoạch chung · '+common],['part','Phân khu · '+(data.plans.length-common)]])tnPlan.add(new Option(label,key));
  for(const r of data.plans)tnPlan.add(new Option(r.name+' · '+(r.kind==='part'?'phân khu':r.wards.length+' xã, phường'),tnId(r)));
  tnWard.add(new Option('Chọn xã, phường · '+data.wards.length,''));
  for(const w of data.wards)tnWard.add(new Option(w.name+(w.plans.length?'':' · chưa có hồ sơ'),w.code));
  $('tnMaps').innerHTML=data.pics.map(([n,t])=>tnLink('tay-ninh/'+n+'.webp',t+' · tr. '+n)).join('')+tnLink('tay-ninh/trich-2968.pdf','Xem các trang báo cáo (PDF)');
  return data;
 }
 function tnFit(){
  const b=L.latLngBounds([]);for(const w of tnShown)b.extend(w.layer.getBounds());
  if(b.isValid()){closeSide();map.fitBounds(b,{paddingTopLeft:[30,50],paddingBottomRight:[30,innerWidth<=760?185:55],maxZoom:13,animate:false})}
 }
 function tnNames(){
  tnLabels.clearLayers();if(!isTN())return;
  const marks=[];
  for(const w of tnShown){
   if(!map.getBounds().contains(w.pt))continue;
   const p=map.latLngToContainerPoint(w.pt),name=fmtName(w),width=name.length*7.3+16;
   if(marks.some(a=>Math.abs(p.y-a.y)<24&&Math.abs(p.x-a.x)<(a.width+width)/2))continue;
   marks.push({x:p.x,y:p.y,width});
   L.marker(w.pt,{interactive:false,keyboard:false,zIndexOffset:-500,icon:L.divIcon({className:'dnName',iconSize:[width,20],html:'<span style="--dn:'+w.tint+'">'+esc(name)+'</span>'})}).addTo(tnLabels);
  }
 }
 map.on('moveend',tnNames);
 function tnHide(){
  if(tnBox.hidden)return;
  tnGroup.clearLayers();tnLabels.clearLayers();tnBox.hidden=badge.hidden=true;
  $('overTN').setAttribute('aria-pressed','false');$('allTN').setAttribute('aria-pressed','false');tnShown=[];
 }
 function drawTN(zoom){
  hideDN();outlines.clearLayers();tnBox.hidden=badge.hidden=false;
  $('allTN').setAttribute('aria-pressed','true');$('desc').textContent='';
  if(!tnData){
   tnInfo.textContent=badge.textContent='Đang tải Tây Ninh…';active=[];showList(false);
   if(!tnLoad)tnLoad=read('tay-ninh').then(tnCreate);
   const task=tnLoad;
   task.then(data=>{if(tnData)return;tnData=data;if(isTN())drawTN(zoom)}).catch(e=>{
    if(tnLoad===task)tnLoad=null;
    if(isTN())tnInfo.textContent=badge.textContent='Chưa tải được · chọn lại Tây Ninh';console.error(e)
   });
   return;
  }
  const {plans,wards}=tnData;
  const plan=plans.find(r=>tnId(r)===tnChoice),unit=wards.find(w=>w.code===tnChoice);
  if(!unit&&!plan&&!['common','part','province'].includes(tnChoice))tnChoice='';
  tnPlan.value=unit?'':tnChoice;tnWard.value=unit?unit.code:'';
  const province=tnChoice==='province';
  const accepts=r=>province||!tnChoice||unit||r===plan||r.kind===tnChoice;
  tnShown=province?wards:wards.filter(w=>unit?w===unit:w.plans.some(accepts));
  $('overTN').setAttribute('aria-pressed',String(province));
  $('allTN').setAttribute('aria-pressed',String(!province));
  tnGroup.clearLayers();
  for(const w of tnShown){
   const selected=w.plans.filter(accepts),common=selected.find(r=>r.kind==='common');
   if(!selected.length){
    w.tint='#788796';
    w.layer.setStyle({color:w.tint,weight:1,fillOpacity:.035,fillColor:w.tint}).addTo(tnGroup);
    continue;
   }
   w.tint=common?(common.url.startsWith('https:')&&!common.url.includes('vnpt.vn')?'#457de0':'#139b80'):'#da751a';
   w.layer.setStyle({color:w.tint,fillColor:w.tint,weight:common?1.8:2.5,fillOpacity:common?+$('alpha').value/100:0,dashArray:common?null:'7 5'}).addTo(tnGroup);
   if(common&&selected.length>1)L.geoJSON(w.layer.toGeoJSON(),{renderer:tnRenderer,pane:'natTayNinh',interactive:false,style:{weight:2.6,dashArray:'6 7',color:'#da751a',fill:false}}).addTo(tnGroup);
  }
  const count=new Set(tnShown.flatMap(w=>w.plans.filter(accepts))).size;
  badge.textContent='Tây Ninh · '+tnShown.length+' địa bàn ▴';
  tnInfo.innerHTML=unit?'<b>'+esc(unit.name)+'</b>'+(unit.plans.map(r=>tnDetail(r,unit)).join('')||'<p>Chưa có hồ sơ trong kho.</p>'):plan?tnDetail(plan)+'<p>'+tnShown.map(w=>esc(w.name)).join(' · ')+'</p>':'<b>'+count+' hồ sơ · '+tnShown.length+' xã, phường</b><p>Chọn địa bàn để xem quyết định, diện tích và nguồn. Ghim dự án lọc theo địa giới.</p>';
  for(const point of points)if(point.tn===undefined){
   const hits=wards.filter(w=>w.layer.getBounds().contains(point.ll)&&inside(point,w));
   point.tn=hits.length===1?hits[0].code:'';
  }
  active=points.filter(p=>(cards[p.id].published||stub.checked)&&tnShown.some(w=>w.code===p.tn));
  $('desc').textContent='Ghim theo địa bàn, chưa xác nhận thuộc phân khu.';
  showList(zoom);tnNames();
 }
 tnPlan.onchange=()=>{tnChoice=tnPlan.value;update(true)};
 tnWard.onchange=()=>{tnChoice=tnWard.value;update(true);if(tnChoice&&tnShown.length===1)tnFocus(tnShown[0])};
 $('tnReset').onclick=()=>{tnChoice='';update(true)};
 $('tnExit').onclick=()=>{tnChoice='';area.value='';update(false)};
 $('allTN').onclick=()=>switchDN('TN');
 $('overTN').onclick=()=>switchDN('TN','province');

 // TP.HCM: hồ sơ phân khu đã duyệt, tô theo địa giới phường, xã. Thêm hồ sơ trong phan-khu-hcm.json.
 const isPK=()=>area.value==='PK',pkBox=$('pk'),pkPick=$('pkPlan'),pkGroup=L.layerGroup().addTo(map),pkNames=L.layerGroup().addTo(map);
 let pkData,pkLoad,pkShown=[],pkChoice=params.get('region')==='PK'?params.get('sector')||'':'';
 function pkDetail(r){
  return '<article><strong>'+esc(r.name)+'</strong><div>Đã duyệt · '+esc(r.loai)+'</div><div>'+esc(r.label)+'</div>'+(r.ha?'<div>'+r.ha.toLocaleString('vi-VN')+' ha'+(r.dan?' · '+esc(r.dan):'')+'</div>':'')+'<p>'+esc(r.note)+'</p><a target="_blank" rel="noopener" href="'+esc(r.url)+'">'+esc(r.source)+' ↗</a></article>';
 }
 function pkCreate(d){
  for(const w of d.wards){
   w.plans=d.plans.filter(r=>r.wards.includes(w.code));w.shape=w.g;
   w.layer=L.geoJSON(w.g,{renderer:dnPen,pane:'natDongNai',smoothFactor:.25,bubblingMouseEvents:false}).bindTooltip(esc(w.name),{sticky:true})
    .on('click',e=>{if(!measuring())L.popup({...PO,maxHeight:Math.max(140,Math.min(330,innerHeight-310))}).setLatLng(e.latlng).setContent('<div class="pp-t">'+esc(w.name)+'</div><div class="tnDetails">'+w.plans.map(pkDetail).join('')+'<small>Tô theo địa giới phường, xã. Không phải ranh đồ án.</small></div>').openOn(map)});
  }
  pkPick.add(new Option('Tất cả · '+d.plans.length+' đồ án',''));
  for(const n of new Set(d.plans.map(r=>r.nhom))){
   const g=document.createElement('optgroup');g.label=n;for(const r of d.plans)if(r.nhom===n)g.append(new Option(r.name,r.id));pkPick.append(g);
  }
  return d;
 }
 function pkLabel(){
  pkNames.clearLayers();if(!isPK())return;
  const used=[];
  for(const w of pkShown){
   if(!map.getBounds().contains(w.pt))continue;
   const p=map.latLngToContainerPoint(w.pt),name=fmtName(w),width=name.length*7+14;
   if(used.some(a=>Math.abs(p.y-a.y)<23&&Math.abs(p.x-a.x)<(a.width+width)/2))continue;
   used.push({x:p.x,y:p.y,width});
   L.marker(w.pt,{interactive:false,keyboard:false,zIndexOffset:-500,icon:L.divIcon({className:'dnName',iconSize:[width,20],html:'<span style="--dn:#13a889">'+esc(name)+'</span>'})}).addTo(pkNames);
  }
 }
 map.on('moveend',pkLabel);
 function pkHide(){
  if(pkBox.hidden)return;
  pkGroup.clearLayers();pkNames.clearLayers();pkBox.hidden=badge.hidden=true;pkShown=[];$('pkBtn').setAttribute('aria-pressed','false');
 }
 function drawPK(zoom){
  hideDN();outlines.clearLayers();pkBox.hidden=badge.hidden=false;$('pkBtn').setAttribute('aria-pressed','true');
  if(!pkData){
   badge.textContent=$('pkInfo').textContent='Đang tải…';active=[];showList(false);
   if(!pkLoad)pkLoad=read('phan-khu-hcm').then(pkCreate);
   pkLoad.then(d=>{if(pkData)return;pkData=d;if(isPK())drawPK(zoom)}).catch(e=>{pkLoad=null;console.error(e);if(isPK())$('pkInfo').textContent=badge.textContent='Lỗi dữ liệu · Chọn lại để thử lại'});
   return;
  }
  const plan=pkData.plans.find(r=>r.id===pkChoice);if(!plan)pkChoice='';
  pkPick.value=pkChoice;
  const plans=plan?[plan]:pkData.plans;
  pkShown=pkData.wards.filter(w=>w.plans.some(r=>plans.includes(r)));pkGroup.clearLayers();
  for(const w of pkShown)w.layer.setStyle({color:'#13a889',weight:1.8,fillColor:'#13a889',fillOpacity:+$('alpha').value/100}).addTo(pkGroup);
  badge.textContent='TP.HCM · '+pkShown.length+' địa bàn ▴';
  $('pkInfo').innerHTML=[...new Set(plans.map(r=>r.nhom))].map(n=>(plan?'':'<h3 class="sub">'+esc(n)+'</h3>')+plans.filter(r=>r.nhom===n).map(pkDetail).join('')).join('')+(plan?'<p>'+pkShown.map(w=>esc(w.name)).join(' · ')+'</p>':'');
  active=points.filter(p=>(cards[p.id].published||stub.checked)&&pkShown.some(w=>w.layer.getBounds().contains(p.ll)&&inside(p,w)));
  $('desc').textContent='Ghim theo địa bàn, chưa xác nhận thuộc phân khu.';
  showList(zoom);pkLabel();
 }
 $('pkBtn').onclick=()=>{if(isPK()){area.value='';pkChoice='';update(false);return}showTab('quy-hoach');line.checked=false;area.value='PK';pkChoice='';update(true)};
 pkPick.onchange=()=>{pkChoice=pkPick.value;update(true)};

 function fit(){
  if(isPK()){
   const b=L.latLngBounds([]);for(const w of pkShown)b.extend(w.layer.getBounds());
   if(b.isValid()){closeSide();map.fitBounds(b,{paddingTopLeft:[30,50],paddingBottomRight:[30,innerWidth<=760?185:55],maxZoom:14,animate:false})}
   return;
  }
  if(isTN()){tnFit();return}
  if(isDN()){frameDN();return}
  const r=regions?.find(v=>v.id===area.value);
  const b=r?r.layer.getBounds():line.checked&&regions?L.latLngBounds(regions.filter(v=>!v.id.startsWith('LT')&&v.id!=='10').map(v=>v.layer.getBounds()).flatMap(b=>[b.getNorthEast(),b.getSouthWest()])):L.latLngBounds(active.map(p=>p.ll));
  if(b.isValid()){closeSide();map.fitBounds(b,{padding:[35,35],maxZoom:15})}
 }
 function refresh(zoom=false){
  if(isPK()){tnHide();drawPK(zoom);return}
  pkHide();
  if(isTN()){drawTN(zoom);return}
  tnHide();
  if(isDN()){outlines.clearLayers();drawDN(zoom);return}
  hideDN();const id=area.value;
  outlines.clearLayers();
  if((id||line.checked)&&!regions){
   $('desc').textContent='Đang tải đường ranh…';group.clearLayers();
   if(!loading)loading=read('vung-06');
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
   if(r.id.startsWith('LT')||(!line.checked&&r.id!==id))continue;
   r.layer.setStyle({color:r.color,weight:r.id===id?3:1.6,dashArray:partial?'6 5':null,fillOpacity:partial?.035:(id&&r.id!==id?.065:+$('alpha').value/100)}).addTo(outlines);
  }
  $('desc').innerHTML=selected?esc(selected.name)+' · '+selected.wards.length+' đơn vị quy đổi. Lọc theo điểm tham chiếu.':'';
  active=points.filter(p=>(cards[p.id].published||stub.checked)&&(!selected||inside(p,selected)));
  if(id==='7')$('desc').innerHTML+=' Khu lấn biển có thể nằm ngoài đường bờ của lớp địa giới. <a href="/cam-nang/vinhome-green-paradise/">Xem Vinhomes Green Paradise</a>';
  showList(zoom);
 }
 function showList(zoom){
  $('total').textContent=!Object.keys(cards).length?'Chưa tải được hồ sơ dự án. Vui lòng tải lại.':active.length+' dự án · '+active.filter(p=>p.approx).length+' vị trí ước lượng';
  $('list').textContent='';
  for(const p of active){
   const c=cards[p.id],btn=document.createElement('button');
   btn.innerHTML='<img loading="lazy" alt="" src="'+esc(c.image)+'"><span>'+esc(c.name)+'<small>'+esc(isDN()?placeText(p):p.approx?'Vị trí ước lượng':c.region)+(c.published?'':' · Đang cập nhật')+'</small></span>';
   btn.onclick=()=>open(p,true);$('list').append(btn);
  }
  markers();if(zoom)fit();
 }
 function update(zoom){map.closePopup();refresh(zoom)}
 area.onchange=()=>{if(isDN()||isTN()){switchDN(area.value);return}update(!!area.value||line.checked)};
 line.onchange=()=>{if(isPK()||isDN()||isTN()||!line.checked)area.value='';update(line.checked)};
 show.onchange=()=>update(false);stub.onchange=()=>update(false);
 $('alpha').oninput=()=>refresh();$('fit').onclick=()=>{area.value='';line.checked=true;update(true)};
 $('clear').onclick=()=>{area.value='';line.checked=false;update(false)};

 async function load(P,C){
  try{
   cards=await read('ho-so').catch(e=>{console.error(e);return {}});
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
   if(isPK())line.checked=false;
   if(isDN()||isTN()){line.checked=false;$('related').checked=params.get('partial')==='1'}
   if(area.value||line.checked||params.get('qh')==='1'){
    book(isTN()?'TN':isDN()?'DN':'HCM');showTab('quy-hoach');
   }
   const sheet=(params.get('sheet')||'').split(',')[0];
   if(natSheets.place(sheet)&&!area.value){book(natSheets.place(sheet));showTab('quy-hoach')}
   if(params.has('shade'))$('alpha').value=params.get('shade');
   refresh(!params.has('view')&&(!!area.value||line.checked));
  }catch(e){$('total').textContent='Chưa tải được hồ sơ. Vui lòng tải lại.';console.error(e)}
 }
 function save(u){const sheets=[...document.querySelectorAll('[data-sheet]:checked')].map(b=>b.dataset.sheet);if(sheets.length)u.searchParams.set('sheet',sheets.join(','));if(isTN()&&tnChoice)u.searchParams.set('sector',tnChoice);if(isPK()&&pkChoice)u.searchParams.set('sector',pkChoice);if(isDN()){if($('related').checked)u.searchParams.set('partial','1');if(chosen)u.searchParams.set('sector',chosen)}for(const [k,v] of Object.entries({region:area.value,pins:+show.checked,drafts:+stub.checked,regions:+line.checked,shade:$('alpha').value}))u.searchParams.set(k,v)}
 return {load,save,cover};
};
