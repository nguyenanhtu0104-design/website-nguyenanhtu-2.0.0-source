// Bản vẽ ngay trong bài lấy từ đúng danh mục của trang con.
import {catalog} from './project-tools.mjs';
const choice={
 'park-village':['V96-C00.11','V96-D00.08','V96-B00.08','V96-A00.01'],
 'the-aqua':['AQU-D04.06','AQU-D15.09','AQU-D22.11'],
 'rivera-nagomi':['RIC-A14.02','RIC-B16.07','RIC-C09.02','RIC-D18.02'],
 'water-point':['AQU-D04.06','V96-A00.01','RIC-A14.02'],
 'the-gio-riverside':['B-4.01','B-4.04','B-4.10'],
 'the-orbis':['1BR-1','2BR-1','3BR-2C','4BR-1H'],
 'habitat':['C1.01.06','C1.01.05','C1.01.07','C2.03.02'],
 'global-city':['CT4-A-17-16','CT5-A1-21-12A','CT7-A-21-03','CT8-A-19-08'],
 'blanca-city':['E51005','E51818'],
 'artisan-park':['G1A.01'],
 'nam-mekong-grand-plaza':['G1.3.CH01','G1.3.CH18','G1.3.CH07']
};
export function plates(slug,p,json,rd,esc){
 const codes=choice[slug];if(!codes)return '';
 const b=catalog(slug,p,json,rd),sizes=json('data/project-plates.json');
 const units=codes.map(code=>{
  const u=b.rows.find(v=>v.ma===code);
  if(!u)throw Error('Cần cập nhật bản vẽ trong bài '+slug+' · '+code);
  return u;
 });
 const fmt=n=>n.toLocaleString('vi-VN',{maximumFractionDigits:2});
 const villa=b.low,orbis=slug==='the-orbis',pv=slug==='park-village';
 const make=(src,title,caption,u)=>{
   const file=src.split('?')[0],size=sizes[file];
   if(!size)throw Error('Chưa kiểm tra kích thước '+file);
   const [w,h]=size;
   const key=src.match(/articles\/(the-orbis\/\d+)-/);
   const image=key?'<img data-img="'+key[1]+'" alt="'+esc(title)+'">':
    '<img loading="lazy" decoding="async" width="'+w+'" height="'+h+'" src="'+esc(src)+'" srcset="'+esc(src)+' '+w+'w" alt="'+esc(title)+'">';
   let actions='';
   if(u){
     const query=new URLSearchParams({can:u.ma});if(u.tang)query.set('tang',u.tang);
     const a=(url,label)=>'<a href="'+esc(url+(url.includes('?')?'&':'?')+query)+'">'+label+' →</a>';
     actions='<div class="nat-steps">'+a(b.plan,'Xem bản vẽ')+a(b.calc,b.mode==='manual'?'Ước tính vốn':'Bản tính')+'</div>';
   }
   return '<figure class="nat-plate nat-drawing">'+image+'<figcaption><b>'+esc(title)+'</b>'+esc(caption)+actions+'</figcaption></figure>';
 };
 const area=u=>[u.n?(villa?'Đất ':orbis?'NSA ':'Thông thủy ')+fmt(u.n)+' m²':'',u.g?(villa?'Sàn ':orbis?'GFA ':'Tim tường ')+fmt(u.g)+' m²':''].filter(Boolean).join(' · ');
 const separate=['water-point','global-city'].includes(slug);
 const first=units[0],floor=b.plans[first.plan];
 let html='<section class="nat-examples" aria-label="Bản vẽ minh họa"><h3>'+(villa?'Sơ đồ phân lô':'Mặt bằng và thiết kế căn hộ')+'</h3>';
 if(!separate&&floor){
   const title=orbis?floor.title:villa?'Mặt bằng phân lô · '+(pv?'Park Village':slug==='the-aqua'?'The Aqua · khu 1':slug==='rivera-nagomi'?'Rivera Nagomi':'Artisan Park'):'Tháp '+first.toa+' · Tầng '+first.tang;
   html+=make(floor.img,title,orbis?'Mặt bằng tham khảo, chưa ghép vị trí từng mẫu.':'Mở trang mặt bằng để chọn mã. Sơ đồ không xác nhận tình trạng còn bán.');
 }
 if(pv)html+='<p class="p-p">Bốn lô dưới đây thuộc giỏ ERA ngày 04/12/2026. So diện tích đất với diện tích sàn để biết phần nào thay đổi khi chuyển từ mẫu VB sang VC.</p>';
 if(slug==='artisan-park')html+='<p class="p-p">Sơ đồ thể hiện vị trí lô. Chưa có bản vẽ từng tầng theo mã nhà.</p>';
 html+='<div class="nat-samples">';
 for(const u of units){
   if(!u.layout)continue;
   const title=(u.sample?'Mẫu tham khảo · ':'')+(u.mau&&villa?u.mau+' · ':'')+u.ma;
   html+=make(u.layout,title,area(u),u);
 }
 return html+'</div></section>';
}

