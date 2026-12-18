// A lightweight projection of existing project data. No floor layouts or stock in this scene.
export function buildThuThiem({read,json,write,inventory,leads,directory,articles,version}) {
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
    const toa=model.khu.map(t=>{
      const f=footprints[t.key], e=f.tam[0]-survey.neoAnh[0], n=survey.neoAnh[1]-f.tam[1];
      if(![e,n,f.rong,f.cao,f.xoay,z].every(Number.isFinite)) throw Error('Khung tháp không hợp lệ '+slug);
      return {ten:t.key,nhan:t.ten,tang:floors,mau:colour,hop:[[e,n,f.rong,f.cao,f.xoay,0,z]]};
    });
    add({id:slug,bai:slug,ten:model.ten,ll:model.neo,loai:'thap',thap:toa.length,tang:toa.map(t=>t.tang),
      toa,quyMo:model.dc,featured:true,saBan:'/'+src+inv.saBanTrang,
      lienKet:inv.inventoryUrl?[{ten:'Bảng tính '+model.ten,href:inv.inventoryUrl}]:[],
      ghiKhoi:'Khối minh họa theo khung tháp. Vị trí ước tính từ hai mốc, có thể lệch vài chục mét. Chưa xác nhận giỏ hàng hiện tại.'});
  }
  for(const d of central){
    if(!config.context.includes(d.bai)||seen.has(d.id))continue;
    add({...d,featured:ready.has(d.bai)});
    const p=directory[d.bai];
    if(p?.saBan==='vung-trung-tam' && p.saBanTrang.endsWith('#da='+d.id))p.saBan='vung-thu-thiem';
  }
  for (const id of config.context) if(!projects.some(p=>p.bai===id))throw Error('Thiếu khối vùng '+id);
  for (const id of ready) if(!projects.some(p=>p.bai===id))throw Error('Cần khai báo khối dự án Thủ Thiêm '+id);
  write(folder+'du-an.json',JSON.stringify({vung:config.ten,neo:config.neo,duAn:projects}));
  const shell=read(root+'vung-trung-tam/index.html')
    .replace(/<title>.*?<\/title>/,'<title>Thủ Thiêm · Sa bàn 3D liên dự án | Nguyễn Anh Tú</title>')
    .replace(/<meta name="description".*?>/,'<meta name="description" content="Khám phá các dự án cùng khu vực Thủ Thiêm trên một sa bàn 3D. Vị trí minh họa.">')
    .replace('Chọn căn, bản tính và tham vấn','Dự án và tham vấn')
    .replace('Anh/chị vẫn chọn căn, thêm vào giỏ và gửi yêu cầu bằng danh sách bên cạnh.', 'Anh/chị có thể chọn dự án từ danh sách để xem thông tin và gửi yêu cầu tư vấn.')
    .replaceAll('Trung tâm TP.HCM',config.ten)
    .replaceAll('Old Money · Thủ Thiêm · Thảo Điền · Thanh Đa','Sa bàn liên dự án')
    .replace('trên nền bản đồ thật','với các vị trí minh họa')
    .replace(/window.SB_VUNG = [^\n]+?;<\/script>/,'window.SB_VUNG = '+JSON.stringify({
      ten:config.ten,phu:'Sa bàn liên dự án',bai:'/tim-nha/',neo:config.neo,duAn:'du-an.json?v='+version,shared:true
    })+';</script>');
  if(!shell.includes('"shared":true'))throw Error('Thiếu cấu hình vùng Thủ Thiêm');
  write(folder+'index.html',shell);
}
