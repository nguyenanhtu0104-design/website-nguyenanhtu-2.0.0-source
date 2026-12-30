import {createHash} from 'node:crypto';

// Only the small list of valid tower/floor/number combinations travels with the map.
// This also lets a saved request be checked without loading a second project's data.
function floorDirectory({json,write,folder,src,slug,model,footprints}) {
  const book=json(src+'can-ho.json'), plans=json(src+'mat-bang.json');
  const layouts=json(src+'layout.json').khu, policy=json(src+'chinh-sach.json');
  const calculator=model.tinhTay;
  if(calculator!=='/assets/tools/sala-bang-tinh/?da='+slug.replace(/-sala$/,'') ||
     !['sarene-sala','savila-sala'].includes(slug)) throw Error('Kiểm tra bảng tính '+slug);
  // These two sources currently contain a directory only. Require an explicit
  // stock/policy adapter before publishing any future price or live status.
  if(Object.keys(policy.khu).length || book.can.some(u=>u.gia!=null || u.tinhTrang!=null))
    throw Error('Cần đối chiếu nguồn giỏ hàng và chính sách mới của '+slug);
  const keys=new Set(), index=[], groups=[], types={};
  for(const {key} of model.khu) for(const plan of plans[key].mb) {
    const frame=footprints[key], p=plan.khung;
    if(['rong','cao','xoay','tam'].some(k=>String(p[k])!==String(frame[k]))) throw Error('Sai khung '+slug+key);
    const toa=key.toUpperCase(), numbers=plan.can.map(c=>c.so);
    index.push([toa,plan.tang,numbers]);
    groups.push({toa,tang:plan.tang,anh:'/'+src+plan.anh,rong:plan.rong,cao:plan.cao,
      shapes:plan.can.map(({so,poly})=>({so,poly}))});
    for(const t of plan.tang) for(const c of plan.can) {
      const ma=toa+'-'+t.padStart(2,'0')+'-'+c.so;
      if(keys.has(ma)||c.toa!==toa||c.poly.length<3) throw Error('Sai hình căn '+slug+ma);
      keys.add(ma);
    }
  }
  const units=book.can.map(({ma,phanKhu,toa,tang,can,mau,thongThuy})=>{
    const calc=model.tinhLoai[mau], layout=layouts[phanKhu].find(x=>x.mau.includes(mau));
    if(!keys.delete(ma)||phanKhu!==toa.toLowerCase()||ma!==toa+'-'+tang.padStart(2,'0')+'-'+can ||
       !layout||!calc||!Number.isFinite(thongThuy)) throw Error('Kiểm tra mã, mẫu và diện tích '+slug+ma);
    const type=phanKhu+'-'+mau;
    types[type]={ten:layout.ten,anh:'/'+src+layout.anh,calc};
    return {ma,toa,tang,can,type,thongThuy};
  });
  if(keys.size || !units.length)throw Error('Thiếu căn '+slug);
  const payload=JSON.stringify({id:slug,calculator,cao:model.cao,groups,types,units,
    date:book.capNhat,scope:book.phamVi,policyDate:policy.capNhat});
  const detail=slug+'.'+createHash('sha256').update(payload).digest('hex').slice(0,16)+'.json';
  write(folder+detail,payload);
  return {detail,index};
}

export function buildThuThiem({read,json,write,inventory,leads,directory,articles,version,moHinh}) {
  const root='assets/tools/', folder=root+'vung-thu-thiem/';
  const config=json(folder+'region.json');
  const central=json(root+'vung-trung-tam/du-an.json').duAn;
  const projects=[], ready=new Set(Object.keys(leads).filter(id=>leads[id].ready && leads[id].region===config.region));
  const seen=new Set();
  function add(item) {
    if(!item.id || seen.has(item.id) || !item.ll?.every(Number.isFinite) || item.ll.length!==2) throw Error('Sai mã hoặc tọa độ vùng '+item.id);
    seen.add(item.id);
    item.profile=articles.get(item.bai)?.status==='published';
    projects.push(item);
  }
  for (const [slug,colour] of Object.entries(config.models)) {
    if (!ready.has(slug)) continue;
    const inv=inventory[slug], src=root+inv.saBan+'/';
    const model=JSON.parse(read(src+inv.saBanTrang).match(/window[.]SB_DA\s*=\s*([^\n]+?);\s*<\/script>/)[1]);
    const footprints=json(src+'chan-thap.json').khoi;
    const survey=json(src+'georef.json').giai;
    if(!survey || survey.xoayDo!==0 || survey.metTrenPx!==1 || String(survey.neo)!==String(model.neo)) throw Error('Cần kiểm tra lại hệ tọa độ '+slug);
    const floors=Math.max(...model.tang.map(Number));
    const z=model.cao.de*model.cao.soTangDe+(floors-model.cao.soTangDe)*model.cao.tang;
    const plans=json(src+'mat-bang.json');
    const toa=model.khu.map(t=>{
      const f=footprints[t.key], e=f.tam[0]-survey.neoAnh[0], n=survey.neoAnh[1]-f.tam[1];
      if(![e,n,f.rong,f.cao,f.xoay,z].every(Number.isFinite)) throw Error('Khung tháp không hợp lệ '+slug);
      const shapes=plans[t.key].bao;
      if(shapes.length!==1 || shapes[0].den!==floors || shapes[0].dinh.length<3) throw Error('Kiểm tra đường bao '+slug+t.key);
      const outline=shapes[0].dinh.map(([x,y])=>[+(x-survey.neoAnh[0]).toFixed(2),+(y-survey.neoAnh[1]).toFixed(2)]);
      return {ten:t.key,nhan:t.ten,tang:floors,mau:colour,outline,hop:[[e,n,f.rong,f.cao,f.xoay,0,z]]};
    });
    if(!directory[slug])throw Error('Thiếu dự án trong Tìm nhà '+slug);
    Object.assign(directory[slug],{saBan:'vung-thu-thiem',saBanTrang:'index.html#da='+slug});
    add({id:slug,bai:slug,ten:model.ten,ll:model.neo,loai:'thap',thap:toa.length,tang:toa.map(t=>t.tang),
      ...floorDirectory({json,write,folder,src,slug,model,footprints}),
      toa,cao:model.cao,quyMo:model.dc,featured:true,saBan:'/'+src+inv.saBanTrang,
      lienKet:inv.inventoryUrl?[{ten:'Bảng tính '+model.ten,href:inv.inventoryUrl}]:[],
      ghiKhoi:'Khối minh họa theo đường bao tầng điển hình. Vị trí đặt theo ranh công trường trên ảnh vệ tinh. Chưa xác nhận giỏ hàng hiện tại.'});
  }
  for(const d of central){
    if(!config.context.includes(d.bai)||seen.has(d.id))continue;
    const chinh=config.noiBat?.includes(d.id);
    add({...d,featured:ready.has(d.bai)||!!chinh,...(chinh?{ghiKhoi:d.uocLuong}:{})});
    const p=directory[d.bai];
    if(p?.saBan==='vung-trung-tam' && p.saBanTrang.endsWith('#da='+d.id))p.saBan='vung-thu-thiem';
  }
  for (const id of config.context) if(!projects.some(p=>p.bai===id))throw Error('Thiếu khối vùng '+id);
  for (const id of ready) if(!projects.some(p=>p.bai===id))throw Error('Cần khai báo khối dự án Thủ Thiêm '+id);
  write(folder+'du-an.json',JSON.stringify({vung:config.ten,neo:config.neo,duAn:projects}));
  const shell=read(root+'vung-trung-tam/index.html')
    .replace('</head>',`<link rel="stylesheet" href="region.css?v=${version}">\n</head>`)
    .replace('<script defer src="../nam-mekong/showroom.js',`${moHinh?`<script>window.SB_MO_HINH=${JSON.stringify({cum:moHinh.cum,duong:'../shared/mo-hinh/',rev:'?v='+version})}</script>\n<script defer src="../shared/mo-hinh.js?v=${version}"></script>\n`:''}<script defer src="region-tiles.js?v=${version}"></script>\n<script defer src="region-map.js?v=${version}"></script>\n<script defer src="region.js?v=${version}"></script>\n<script defer src="../nam-mekong/showroom.js`)
    .replace(/<title>.*?<\/title>/,'<title>Thủ Thiêm · Sa bàn 3D liên dự án | Nguyễn Anh Tú</title>')
    .replace(/<meta name="description".*?>/,'<meta name="description" content="Các dự án Thủ Thiêm và Old Money, cầu, công viên hai bờ sông Sài Gòn và Trung tâm Hành chính trên một sa bàn 3D. Phần chưa xây dựng theo phương án công bố.">')
    .replace('Chọn căn, bản tính và tham vấn','Dự án và tham vấn')
    .replace('Anh/chị vẫn chọn căn, thêm vào giỏ và gửi yêu cầu bằng danh sách bên cạnh.', 'Anh/chị có thể chọn dự án từ danh sách để xem thông tin và gửi yêu cầu tư vấn.')
    .replaceAll('Trung tâm TP.HCM',config.ten)
    .replaceAll('Old Money · Thủ Thiêm · Thảo Điền · Thanh Đa',config.phu||'Sa bàn liên dự án')
    .replace('trên nền bản đồ thật','với các vị trí minh họa')
    .replace(/window.SB_VUNG = [^\n]+?;<\/script>/,'window.SB_VUNG = '+JSON.stringify({
      ten:config.ten,phu:config.phu||'Sa bàn liên dự án',bai:'/tim-nha/',neo:config.neo,duAn:'du-an.json?v='+version,shared:true,...(config.congTrinh?{congTrinh:config.congTrinh+'?v='+version}:{}),...(config.home?{home:config.home}:{})
    })+';</script>');
  if(!shell.includes('"shared":true'))throw Error('Thiếu cấu hình vùng Thủ Thiêm');
  write(folder+'index.html',shell);
}
