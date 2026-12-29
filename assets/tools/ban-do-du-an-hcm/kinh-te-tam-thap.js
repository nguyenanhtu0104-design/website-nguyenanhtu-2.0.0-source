// Lớp "Kinh tế tầm thấp" (TP.HCM): 17 vùng, 5 nhóm chức năng. Dữ liệu: kinh-te-tam-thap.json.
window.natTamThap=({map,esc,PO,closeSide,showTab,linkBtn,nearHtml,measuring,timKiem})=>{
 const $=id=>document.getElementById(id),btn=$('k-btn'),than=$('k-than'),on=$('k-on');
 map.createPane('tamThap').style.zIndex=408;
 const lop=L.layerGroup().addTo(map),pen=L.svg({pane:'tamThap'}),an=new Set();let J,hen;
 const nhom=v=>J.nhom.find(g=>g.id===v.id[0]);
 const tai=()=>hen||=fetch('kinh-te-tam-thap.json?v=2.166.0').then(r=>{if(!r.ok)throw Error(r.status);return r.json()}).then(d=>{
  J=d;
  for(const v of J.vung){
   const g=nhom(v);
   v.g=L.layerGroup();
   v.p=L.polygon(v.ranh,{renderer:pen,pane:'tamThap',color:g.mau,weight:2.5,fillColor:g.mau,fillOpacity:.42,smoothFactor:.4,bubblingMouseEvents:false}).addTo(v.g)
    .bindTooltip(v.id+' · '+esc(v.ten)+' · '+esc(g.ten),{sticky:true}).on('click',e=>{if(!measuring())mo(v,e.latlng)});
   L.marker(v.pt,{interactive:false,keyboard:false,icon:L.divIcon({className:'kLab',html:'<b style="background:'+g.mau+'">'+v.id+'</b>',iconSize:[30,20]})}).addTo(v.g);
  }
  $('k-nhom').innerHTML=J.nhom.map(g=>'<label class="flt"><input type="checkbox" data-kn="'+g.id+'" checked><span class="qk" style="background:'+g.mau+'"></span>'+g.id+' · '+esc(g.ten)+'<em>'+J.vung.filter(v=>v.id[0]===g.id).length+' vùng</em></label>'+
   '<p class="note">'+esc(g.uu)+'. '+esc(g.viec)+(g.cao?' Độ cao: '+esc(g.cao[0].toLowerCase()+g.cao.slice(1)):'')+'</p><div class="kDs">'+J.vung.filter(v=>v.id[0]===g.id).map(v=>'<button type="button" data-kv="'+v.id+'">'+v.id+' '+esc(v.ten)+'</button>').join('')+'</div>').join('');
  for(const c of $('k-nhom').querySelectorAll('[data-kn]'))c.onchange=()=>{c.checked?an.delete(c.dataset.kn):an.add(c.dataset.kn);ve()};
  for(const b of $('k-nhom').querySelectorAll('[data-kv]'))b.onclick=()=>den(b.dataset.kv);
 }).catch(e=>{hen=null;$('k-tt').textContent='Không tải được dữ liệu. Bấm lại để thử.';throw e});
 // Bảng chú giải ngay trên bản đồ, dùng chung khung với bản vẽ quy hoạch
 const chuGiai=()=>'<h4>Vùng phục vụ</h4>'+J.nhom.filter(g=>!an.has(g.id)).map(g=>'<div class="cgR"><i style="background:'+g.mau+'"></i><span>'+g.id+' · '+esc(g.ten)+'<small>'+esc(g.uu)+'. '+esc(g.viec)+'</small></span></div>').join('')+'<p>Định hướng dùng vùng trời, không đổi loại đất bên dưới.</p>';
 function mo(v,ll){
  const g=nhom(v),ds=a=>a.map(esc).join(', ');
  L.popup(PO).setLatLng(ll||v.pt).setContent('<div class="pp-t">'+v.id+' · '+esc(v.ten)+'</div><span class="pp-b" style="background:'+g.mau+';color:#111">'+esc(g.ten)+'</span><div class="pp-m"><b>Định hướng:</b> '+esc(g.viec)+'<br><b>'+esc(g.uu)+'</b>'+(g.cao?'<br><b>Độ cao:</b> '+esc(g.cao):'')+'<br><b>Diện tích trên sơ đồ:</b> khoảng '+String(v.km2).replace('.',',')+' km²'+
   (v.chinh.length?'<br><b>Phủ phần lớn:</b> '+ds(v.chinh):'')+(v.phan.length?'<br><b>Phủ một phần:</b> '+ds(v.phan):'')+(v.ghiChu?'<br>'+esc(v.ghiChu):'')+'<br><i>Đây là định hướng dùng vùng trời, không đổi loại đất và không phải giấy phép bay. Ranh gần đúng.</i></div><div class="pp-row">'+linkBtn('k='+v.id)+'</div>').openOn(map);
 }
 function ve(){
  lop.clearLayers();btn.setAttribute('aria-pressed',String(on.checked));than.hidden=!on.checked;
  if(on.checked&&J){for(const v of J.vung)if(!an.has(v.id[0]))v.g.addTo(lop)}
  window.natChuGiaiLop?.(on.checked&&J&&an.size<J.nhom.length?{ten:'Chú giải kinh tế tầm thấp',html:chuGiai()}:null);
 }
 const bat=async v=>{on.checked=v;if(!v){map.closePopup();return ve()}ve();await tai();ve()};
 const khung=()=>map.fitBounds(L.latLngBounds(J.vung.flatMap(v=>v.ranh)),{paddingTopLeft:[60,20],paddingBottomRight:[matchMedia('(max-width:760px)').matches?20:300,20]});
 on.onchange=()=>{bat(on.checked).catch(()=>{})};
 btn.onclick=()=>{const v=!on.checked;bat(v).then(()=>{if(v){closeSide();khung()}}).catch(()=>{})};
 async function den(id){
  try{await bat(true)}catch{return}
  showTab('quy-hoach');if(id==='tat-ca'){closeSide();return khung()}
  const v=J.vung.find(x=>x.id===id);if(!v)return;
  if(an.delete(v.id[0])){$('k-nhom').querySelector('[data-kn="'+v.id[0]+'"]').checked=true;ve()}
  closeSide();map.fitBounds(v.p.getBounds(),{padding:[40,40],maxZoom:14});setTimeout(()=>mo(v),350);
 }
 timKiem({k:'k=tat-ca',t:'Kinh tế tầm thấp',s:'TP.HCM · 17 vùng'},'kinh te tam thap uav drone taxi bay evtol logistics du lich an ninh y te hanh khach');
 return {den};
};
