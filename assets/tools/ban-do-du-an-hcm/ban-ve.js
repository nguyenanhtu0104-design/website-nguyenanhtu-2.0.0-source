// Danh mục bản vẽ quy hoạch gốc đã gắn tọa độ, chồng lên Maps cùng cách với tờ 16.
// Thêm bản vẽ: thêm một dòng vào BAN_VE (place: HCM | DN | TN), để ô ảnh ở quy-hoach/<dir>/.
// t: cỡ ô ảnh (1024 mặc định, 512 cho lớp cũ); z: mức phóng gốc nhỏ nhất, lớn nhất; b: khung [[nam,tây],[bắc,đông]].
(()=>{
 const HCM=[[10.1994,105.9837],[11.7396,108.0505]],HF=[[10.32,106.32],[11.5,107.62]],TN=[[10.3942,105.4998],[11.7832,106.7487]];
 const TNP='https://www.tayninh.gov.vn/quy-hoach-tong-the/ban-do-hien-trang-phat-trien-ha-tang-va-so-do-phuong-an-phat-trien-tinh-tay-ninh-thoi-ky-2021-20-1099836';
 const a=(u,t)=>'<a href="'+u+'" target="_blank" rel="noopener">'+t+' ↗</a>';
 const hcm=(so,ten,slug,them)=>({place:'HCM',id:'hcm-'+so,name:'Tờ '+so+' · '+ten,dir:'hcm-'+so,z:[8,12],b:HCM,fit:HF,by:'Tờ '+so+': UBND TP.HCM (QĐ 7308) · VIUP–BCG–Nikken',key:'hcm-'+so,
  note:'Ảnh tờ <b>'+so+'</b> trong hồ sơ công bố Quy hoạch tổng thể TP.HCM 2025–2050, tầm nhìn 100 năm (Quyết định 7308). Tờ này cùng khung vẽ với tờ 16 nên dùng chung phép nắn tọa độ, độ chính xác như tờ 16: phần lớn lệch dưới <b>khoảng 100 m</b>. Đã lược bảng ký hiệu, ảnh minh họa và phần Côn Đảo vẽ chèn sai vị trí. '+(them||'')+'Mỗi điểm ảnh khoảng 38 m, không dùng để xác định ranh thửa hay lộ giới. '+a('../ban-do-quy-hoach/#'+slug,'Xem tờ gốc')});
 const tn=(id,ten,dir,key,them,z=13)=>({place:'TN',id,name:'Toàn tỉnh · '+ten,dir,z:[8,z],b:TN,by:'Bản đồ quy hoạch tỉnh Tây Ninh (QĐ 2968)',key,
  note:'Sơ đồ 1:100.000 trong bộ bản đồ điều chỉnh quy hoạch tỉnh Tây Ninh (QĐ 2968), bản có chữ ký và dấu, cổng tỉnh công bố ngày 01/10/2026. '+them+' Dùng cho cái nhìn toàn tỉnh, không dùng để xác định lộ giới hay ranh thửa. '+a(TNP,'Bộ bản đồ gốc')});
 const GEO='Tệp gốc có sẵn tọa độ VN-2000.';
 const BAN_VE=[
  hcm('06','Phát triển không gian','06-phat-trien-khong-gian'),
  hcm('07','Giao thông đường bộ','07-giao-thong-duong-bo'),
  hcm('08','Đường thủy, đường sắt, hàng không','08-giao-thong-thuy-sat-hang-khong'),
  hcm('09','Cấp nước','09-cap-nuoc'),
  hcm('10','Năng lượng và chiếu sáng','10-nang-luong-chieu-sang','Tờ gốc ghi vị trí, công suất trạm và hướng tuyến điện chỉ là định hướng. '),
  hcm('11','Hạ tầng khoa học, chuyển đổi số','11-ha-tang-khcn-chuyen-doi-so'),
  hcm('12','Cao độ nền, thoát nước mưa','12-cao-do-nen-thoat-nuoc-mua'),
  hcm('14','Chất thải rắn, nghĩa trang','14-chat-thai-ran-nghia-trang'),
  hcm('15','Sử dụng đất toàn thành phố','15-su-dung-dat-toan-thanh-pho'),
  {place:'DN',id:'nhon-trach',name:'Nhơn Trạch · Quy hoạch chung 2035–2050',dir:'nhon-trach-qhc',z:[10,14],b:[[10.5781,106.7503],[10.7864,107.0189]],by:'Quy hoạch chung đô thị mới Nhơn Trạch',key:'nhon-trach',
   note:'<b>Bản vẽ cũ, để tham khảo.</b> Sơ đồ định hướng phát triển không gian đô thị sau năm 2035, đồ án Điều chỉnh quy hoạch chung đô thị mới Nhơn Trạch đến 2035, tầm nhìn 2050 (QĐ 455/QĐ-TTg năm 2016). Các phân khu mới duyệt năm 2025–2026 đã thay một phần sơ đồ này. Ảnh gốc nhỏ, mỗi điểm ảnh khoảng 32 m; đối chiếu bờ sông thì một nửa số điểm lệch dưới <b>khoảng 35 m</b>, chỗ xa nhất có thể hơn 100 m. '+a('dong-nai/nhon-trach-qhc-sau-2035.jpg','Ảnh gốc')},
  {place:'DN',id:'long-tan',name:'Nhơn Trạch · Khu đô thị Long Tân (đang lập)',dir:'long-tan-qh04',z:[12,17],b:[[10.7291,106.8310],[10.7668,106.8512]],by:'QH-04 Long Tân: SISP',key:'long-tan',
   note:'<b>Chưa phê duyệt.</b> Tờ QH-04 sử dụng đất, quy hoạch phân khu 1/2.000 Khu đô thị Long Tân, 357,64 ha, 58.000 người. Nhiệm vụ duyệt tại QĐ 3680/QĐ-UBND ngày 29/10/2026, đồ án lấy ý kiến tháng 11/2026. Đối chiếu bờ sông, một nửa số điểm lệch dưới <b>khoảng 12 m</b>. '+a('dong-nai/long-tan-qh04.pdf','PDF gốc')+' · '+a('https://nhontrach.dongnai.gov.vn/vi/news/thong-bao/thuyet-minh-quy-hoach-phan-khu-ty-le-1-2000-khu-do-thi-long-tan-phuong-nhon-trach-thanh-pho-dong-nai-1917.html','Thuyết minh')},
  {place:'DN',id:'dai-phuoc-2',name:'Đại Phước 2 · QĐ 4410',dir:'dai-phuoc-2-4410',z:[11,17],b:[[10.7038,106.7786],[10.7813,106.8441]],by:'SDĐ Đại Phước 2 (QĐ 4410): SISP',key:'dai-phuoc-2',
   note:'Quy hoạch phân khu 1/2.000 Đại Phước 2, duyệt tại <b>QĐ 4410/QĐ-UBND ngày 08/12/2026</b>, 3.082,19 ha, 200.000 người. Bản quét có dấu của các đơn vị trình; ô số và ngày quyết định trên bản vẽ chưa điền rõ. Đối chiếu bờ sông, một nửa số điểm lệch dưới <b>khoảng 30 m</b>. '+a('https://daiphuoc.dongnai.gov.vn/vi/news/quy-hoach-phat-trien/quyet-dinh-phe-duyet-quy-hoach-phan-khu-ty-le-1-2-000-phan-khu-dai-phuoc-2-khu-do-thi-du-lich-sinh-thai-va-dich-vu-hon-hop-ven-song-tai-xa-dai-phuoc-thanh-pho-dong-nai-1983.html','Quyết định')},
  {place:'DN',id:'phuoc-an-1',name:'Phước An 1 · QĐ 1880',dir:'phuoc-an-1-1880',z:[11,17],b:[[10.6536,106.8968],[10.6971,106.9606]],by:'SDĐ Phước An 1 (QĐ 1880): SISP',key:'phuoc-an-1',
   note:'Quy hoạch phân khu 1/2.000 Phước An 1, duyệt tại <b>QĐ 1880/QĐ-UBND ngày 27/10/2025</b>, đính chính tại QĐ 1002 ngày 24/03/2026. Bảng trên bản vẽ ghi 2.400,78 ha, 142.000 người. Tệp công bố để trống ô số và ngày quyết định. Đặt theo cao tốc Bến Lức – Long Thành và đường hiện hữu; diện tích đo lại chênh dưới 1%, vị trí có thể lệch <b>vài chục mét</b>. '+a('https://phuocan.dongnai.gov.vn/vi/van-ban/detail/Phoi-hop-cong-bo-Quy-hoach-phan-khu-ty-le-1-2000-Phan-khu-Phuoc-An-1-tai-xa-Phuoc-An-tinh-Dong-Nai-130/','Trang công bố')},
  {place:'DN',id:'long-thanh',name:'Khu đô thị hỗn hợp Long Thành · QĐ 4356',dir:'long-thanh-4356',t:512,z:[11,16],b:[[10.7746,106.8645],[10.8359,106.9196]],by:'SDĐ Long Thành: Sở Xây dựng Đồng Nai (QĐ 4356)',old:'long-thanh'},
  {place:'DN',id:'long-thanh-tm',name:'Long Thành · Thương mại, dịch vụ · QĐ 2878',dir:'long-thanh-2878',z:[12,17],b:[[10.8001,106.9819],[10.8307,107.0126]],by:'SDĐ Long Thành (QĐ 2878): SISP',key:'long-thanh-2878',
   note:'Quy hoạch phân khu 1/2.000 Khu đô thị thương mại, dịch vụ phường Long Thành, duyệt tại <b>QĐ 2878/QĐ-UBND ngày 18/09/2026</b>, 491,9 ha, khoảng 90.000 người. Đặt theo Đường tỉnh 769, khu tái định cư Lộc An – Bình Sơn và hồ Lộc An; vị trí có thể lệch <b>vài chục mét</b>. '+a('https://sxd.dongnai.gov.vn/vi/news/Quan-ly-Quy-hoach-va-Phat-trien-do-thi/cong-bo-quy-hoach-phan-khu-ty-le-1-2-000-khu-do-thi-thuong-mai-dich-vu-tai-phuong-long-thanh-thanh-pho-dong-nai-14133.html','Trang công bố')},
  {place:'DN',id:'bien-hoa',name:'Phường Biên Hòa (đang lấy ý kiến)',dir:'bien-hoa-su-dung-dat',z:[11,16],b:[[10.9025,106.7616],[10.9657,106.8401]],by:'SDĐ phường Biên Hòa: SISP',key:'bien-hoa',
   note:'<b>Chưa phê duyệt.</b> Quy hoạch phân khu 1/2.000 phường Biên Hòa, 2.146,5 ha, lấy ý kiến từ 19/10/2026. Đối chiếu bờ sông, một nửa số điểm lệch dưới <b>khoảng 10 m</b>. '+a('https://bienhoa.dongnai.gov.vn/vi/news/kinh-te-moi-truong/phuong-bien-hoa-cong-khai-lay-y-kien-nhan-dan-doi-voi-do-an-quy-hoach-phan-khu-ty-le-1-2000-575.html','Trang công bố')},
  {place:'TN',id:'ben-luc',name:'Bến Lức · Sử dụng đất QH-03',dir:'ben-luc-qh03',t:512,z:[9,15],b:[[10.5888,106.3310],[10.7977,106.5604]],by:'QH-03 Bến Lức: hồ sơ quy hoạch chung đô thị Bến Lức',old:'ben-luc'},
  tn('tn-su-dung-dat','Sử dụng đất đến 2030','tay-ninh-su-dung-dat','tn-su-dung-dat','Đặt theo lưới kinh vĩ độ in trên tờ, sai số lưới dưới <b>khoảng 40 m</b>.',14),
  tn('giao-thong','Mạng lưới giao thông','tay-ninh-giao-thong-2968','tn-giao-thong',GEO),
  tn('tn-khong-gian','Tổ chức không gian, phân vùng','tay-ninh-khong-gian','tn-khong-gian',GEO),
  tn('tn-do-thi','Hệ thống đô thị, nông thôn','tay-ninh-do-thi','tn-do-thi',GEO),
  tn('tn-kcn','Khu, cụm công nghiệp','tay-ninh-kcn','tn-kcn',GEO)
 ];
 const by=id=>BAN_VE.find(s=>s.id===id),el=(p,k)=>document.getElementById('bv-'+k+'-'+p);
 function draw(p){
  const s=by(el(p,'pick').value),info=el(p,'info');
  el(p,'on').dataset.sheet=s.id;
  for(const o of document.querySelectorAll('[data-bv-note="'+p+'"]'))o.hidden=o.dataset.id!==s.id;
  info.hidden=!!s.old;
  info.innerHTML=s.old?'':'<p class="note">'+s.note+'</p><a href="quy-hoach/ky-hieu/'+s.key+'.webp" target="_blank" rel="noopener"><img loading="lazy" style="width:100%;background:#fff" src="quy-hoach/ky-hieu/'+s.key+'.webp" alt="Bảng ký hiệu của bản vẽ '+s.name+'"></a>';
 }
 for(const box of document.querySelectorAll('[data-bv]')){
  const p=box.dataset.bv,list=BAN_VE.filter(s=>s.place===p);
  box.innerHTML='<h2 style="margin-top:18px">Chồng bản vẽ lên bản đồ · '+list.length+' tờ</h2><select id="bv-pick-'+p+'" aria-label="Chọn bản vẽ">'+list.map(s=>'<option value="'+s.id+'">'+s.name+'</option>').join('')+'</select>'+
   '<label class="flt"><input type="checkbox" id="bv-on-'+p+'" data-sheet="'+list[0].id+'">Hiện bản vẽ đang chọn</label>'+
   '<div class="qhop"><label for="bv-op-'+p+'">Độ hiện rõ <b id="bv-opv-'+p+'">85%</b></label><input id="bv-op-'+p+'" type="range" min="10" max="100" value="85"></div>'+
   '<details class="grp"><summary>Nguồn và ký hiệu</summary><div id="bv-info-'+p+'"></div></details>';
  const d=box.querySelector('details');
  for(const o of document.querySelectorAll('[data-bv-note="'+p+'"]'))d.append(o);
  draw(p);
 }
 // Gắn vào bản đồ Leaflet. Mỗi lúc chỉ hiện một bản vẽ.
 window.natSheets={
  place:id=>by(id)?.place,
  start(map,q,tick16){
   let now=null;
   const fit=s=>map.fitBounds(s.fit||s.b,{padding:[20,20],animate:false});
   function show(s,p,move){
    if(now&&now!==s)map.removeLayer(now.layer);
    now=s;
    if(s){
     const t=s.t||1024;
     s.layer||=L.tileLayer('quy-hoach/'+s.dir+'/{z}/{x}/{y}.webp',{tileSize:t,zoomOffset:t===1024?-2:-1,minZoom:6,minNativeZoom:s.z[0],maxNativeZoom:s.z[1],maxZoom:19,bounds:s.b,pane:'qh',attribution:s.by});
     s.layer.setOpacity(el(p,'op').value/100).addTo(map);if(move)fit(s);
     if(tick16.checked)tick16.click();
    }
    map.getContainer().classList.toggle('sheetOn',!!s);
   }
   const boxes=['HCM','DN','TN'].filter(p=>el(p,'on'));
   for(const p of boxes){
    el(p,'pick').onchange=()=>{draw(p);el(p,'on').checked=true;show(by(el(p,'pick').value),p,true)};
    el(p,'on').onchange=()=>{const c=el(p,'on').checked;if(c)for(const o of boxes)if(o!==p)el(o,'on').checked=false;if(c)show(by(el(p,'pick').value),p,true);else show(null)};
    el(p,'op').oninput=()=>{const v=el(p,'op').value;el(p,'opv').textContent=v+'%';if(now&&now.place===p)now.layer.setOpacity(v/100)};
   }
   tick16.addEventListener('change',()=>{if(tick16.checked&&now)this.off()});
   this.off=()=>{for(const p of boxes)el(p,'on').checked=false;if(now)show(null)};
   this.open=(id,move=true)=>{const s=by(id);if(!s)return;for(const p of boxes)el(p,'on').checked=p===s.place;el(s.place,'pick').value=id;draw(s.place);show(s,s.place,move)};
   const first=(q.get('sheet')||'').split(',').find(by);
   if(first){this.open(first,false);if(!q.has('view'))setTimeout(()=>fit(by(first)),0)}
  }
 };
})();
