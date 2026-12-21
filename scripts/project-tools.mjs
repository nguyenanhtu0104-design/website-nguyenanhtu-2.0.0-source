// Các trang con chỉ đọc trường công khai từ dữ liệu sa bàn và bản tính tương ứng.
import fs from 'node:fs';
import path from 'node:path';
import {profileCalculator} from './project-profiles.mjs';
const prefix='/assets/tools/';
const norm=s=>String(s).replace(/^0+(?=\d)/,'');
const field=(html,key)=>JSON.parse(html.match(new RegExp('const '+key+'=(.*?);\\s*\\n'))[1]);
export function catalog(slug,p,json,rd){
 const dir=p.stock||p.calculator.split('?')[0]+'-bang-tinh',base='assets/tools/'+dir+'/';
 const img=f=>f?.startsWith('/')?f:f?'/'+base+f:null;
 const rows=[],plans={},book={slug,rows,plans,date:p.period,stock:p.stock,scene:p.scene&&prefix+p.scene,mode:p.mode,price:p.price,
   plan:prefix+slug+'-mat-bang/',calc:profileCalculator(p)};
 const read=name=>json(base+name+'.json');
 if(p.stock){
  const stock=read('can-ho'),maps=read('mat-bang'),layouts=read('layout').khu;
  book.low=['salacia-villas-sa-ban','waterpoint-sa-ban'].includes(dir);
  if(slug==='blanca-city'){
   book.gallery=[];
   for(const [k,v] of Object.entries(maps)){
    const title=k==='beacon'?'Beacon':'Beachtro';
    book.gallery.push([title+' · Tầng '+v.tenTang,img(v.anh)]);
    for(const a of layouts[k]||[])book.gallery.push([title+' · '+a.ten+' · '+a.thongThuy+' m² thông thủy',img(a.anh)]);
   }
  }
  book.date=stock.capNhat;book.scope=stock.phamVi;
  for(const c of stock.can){
   const k=c.phanKhu;
   if(p.group&&!p.group.split(',').includes(k))continue;
   const m=maps[k],ds=layouts[k]||[],has=arr=>arr?.some(n=>norm(n)===norm(c.tang));
   const f=m?.mb?m.mb.find(a=>has(a.tang)):has(m?.tangDung)?m:null;
   const key=f?k+'-'+f.anh:null;
   if(f&&!plans[key])plans[key]={img:img(f.anh),title:f.ten||f.tenTang,w:f.rong||m.rong,h:f.cao||m.cao,
     shapes:f.can.filter(a=>a.poly).map(a=>[a.toa,a.so,a.poly])};
   const exact=ds.find(l=>c.mau&&l.mau?.includes(c.mau))||ds.find(l=>l.truc?.includes(c.toa+'-'+c.can));
   const lay=exact||ds.filter(l=>l.loai===(c.loai==='Studio'?'STU':c.loai)).sort((a,b)=>Math.abs(a.timTuong-c.timTuong)-Math.abs(b.timTuong-c.timTuong))[0];
   rows.push({ma:c.ma,toa:c.toa,tang:c.tang,so:c.can,loai:c.loai,mau:c.mau,huong:c.huong,g:c.timTuong,n:c.thongThuy,
     k,gia:c.gia,pt:c.pt,plan:key,hit:!!f?.can.find(a=>a.toa===c.toa&&a.so===c.can),
     layout:img(lay?.anh),caption:lay?.ten,sample:!!lay&&(!exact||lay.kieu==='minh-hoa')});
  }
  if(p.projectIndex){
   book.projectIndex=p.projectIndex;
   book.scope='Quỹ đại lý của phân khu này gồm '+rows.length+' mã trong giỏ The Global City. Cần xác nhận lại tình trạng từng căn.';
  }
  return book;
 }
 if(slug==='sala-dai-quang-minh')return {...book,hub:true,scope:'Chọn Sarene hoặc Savila để xem bản vẽ theo từng tháp.'};
 if(slug==='the-orbis'){
  plans.typical={img:'/assets/images/articles/the-orbis/06-1800.webp',title:'Tháp 2 · Tầng 25–58'};
  const groups=[['1BR-1','1BR-1B','1BR-1C','1BR-1D'],['2BR-1','2BR-1B'],['2BR-3','2BR-3B'],['3BR-2C'],['3BR-2D','3BR-2D H'],['4BR-1H'],['4BR-2']];
  const text=rd('content/articles/the-orbis.html').replace(/<[^>]*>/g,' ');
  for(const [,ma,g,n] of text.matchAll(/(\dBR-[\dA-Z]+(?: H)?)\*?\s+(\d+,\d+)\s+(\d+,\d+)/g)){
   const j=groups.findIndex(a=>a.includes(ma));
   rows.push({ma,loai:ma.split('-')[0],g:+g.replace(',','.'),n:+n.replace(',','.'),plan:'typical',
     layout:j<0?null:'/assets/images/articles/the-orbis/'+String(j+7).padStart(2,'0')+'-1800.webp'});
  }
  return {...book,model:true,scope:'Mã mẫu theo GFA và NSA. Mặt bằng Tháp 2 dùng để đối chiếu, chưa xác định vị trí từng mẫu trên tầng.'};
 }
 if(slug==='vinhome-green-paradise'){
  const d=JSON.parse(rd('assets/tools/green-paradise-sa-ban/index.html').match(/window.SB_DA = (.*?);\s*<\/script>/)[1]);
  const gallery=new Map();
  for(const v of Object.values(d.loMinhHoa))for(const [i,src] of (v.anhs||[]).entries()){
   if(!gallery.has(src))gallery.set(src,v.ten+' · Trang '+(i+1));
  }
  book.gallery=Array.from(gallery,([src,title])=>[title,src]);
  for(const v of Object.values(d.loMinhHoa))for(const a of v.layout||[]){
   if(a.ma&&a.anh&&!rows.some(r=>r.ma===a.ma))rows.push({ma:a.ma,loai:a.ten,caption:v.ten,layout:a.anh});
  }
  return {...book,model:true,low:true,scope:'Mẫu thiết kế theo tài liệu dự án. Chưa có bảng đối chiếu từng lô với giá và lịch thanh toán.'};
 }
 const html=rd(base+'index.html'),constant=k=>field(html,k);
 if(slug==='solaria-rise'){
  const d=read('sr');
  book.date=d.capNhat;
  for(const a of [...d.canMau,...d.can]){
   const toa=a.thap,tang=String(a.tang),so=a.ma.split('.')[1];
   const group=d.matBang.thap[toa].tang.find(([t])=>t===tang)?.[1];
   const key=toa+'|'+group,m=d.matBang.nhom[key];
   const pt=a.loai==='DUP'?null:m?.can.find(v=>v.ch===so);
   if(m)plans[key]={img:img(m.anh),title:'Tầng '+group};
   rows.push({ma:a.ma,toa,tang,so,loai:a.loai,g:a.timTuong,n:a.thongThuy,gia:a.gia2,layout:img(d.mau[a.loai]?.anh),
      plan:pt?key:null,x:pt?100*pt.x/m.w:undefined,y:pt?100*pt.y/m.h:undefined,sample:true});
  }
  book.scope='Tháp B, C, D · 30 mã trong giỏ và 2 căn mẫu. Căn hai tầng chỉ có mẫu thiết kế tham khảo.';
 }else if(slug==='palm-river'){
  const groups=constant('GM'),pu=constant('PU'),imgs=constant('PLANIMG'),layouts=constant('UNITS'),prices=constant('PRICED');
  for(const [key,grp] of Object.entries(groups)){
   plans[key]={img:imgs[key],title:grp.name};
   const floors=grp.floors.flatMap(n=>n===12?[n,'12A','12S']:[n]);
   for(const f of floors)for(const [i,[type,g,n,x,y,g2,n2]] of Object.entries(pu[key])){
    if(!/^\d+$/.test(i))continue;
    const ma=[grp.tw,String(f).padStart(2,'0'),i.padStart(2,'0')].join('-'),sale=prices.find(a=>a.c===ma);
    const lay=layouts.find(a=>a.name===type);
    rows.push({ma,toa:grp.tw,tang:String(f),so:i,loai:type,plan:key,x,y,layout:lay?.img,sample:true,
      g:sale?.g??+(g+(g2||0)).toFixed(2),n:sale?.s??+(n+(n2||0)).toFixed(2),gia:sale?.ex});
   }
  }
  book.scope='Tháp T3 và T4. Duplex dùng mã tầng dưới. Giá chỉ có cho các mã trong bảng giá mẫu.';
 }else if(slug==='celesta-gold'){
  for(const [key,pts] of Object.entries(constant('PLAN'))){
   plans[key]={img:img('mat-bang-tang-'+(key==='4'?'4':'5-24')+'.webp'),title:key==='4'?'Tầng 4':'Tầng 5–24'};
   for(const [ma,a] of Object.entries(pts)){
    const code=a.ty.toLowerCase(),file=['1br-1','1br-2','2bs-1d','2bl-2am','3br-1','3br-2','4br-1a','4br-1b'].find(s=>s===code)
      ||(code.startsWith('2bl-2am')?'2bl-2am':code==='1br-2m'?'1br-2':null);
    rows.push({ma,toa:ma.split('.')[0],tang:key==='4'?'4':'5–24',loai:a.ty,plan:key,x:a.x,y:a.y,g:a.g,n:a.n,layout:file?img('mau-'+file+'.webp'):null,sample:!!file&&file!==code});
   }
  }
  book.scope='Mã trục theo nhóm tầng. Chọn đúng nhóm trước khi tính, đơn giá do người xem nhập.';
 }else if(slug==='imperia-sensa-park'){
  const plan=constant('PLAN'),s=rd(base+'tinh.js');
  for(const [,ma,pn,g,n,gia] of s.matchAll(/\['([AB]-[\dA-Z]+-[\dA-Z]+)',(\d+),([\d.]+),([\d.]+),(\d+)\]/g)){
   const [toa,tang,num]=ma.split('-'),a=plan[toa+'.'+num];
   plans[toa]={img:img('mat-bang-thap-'+toa.toLowerCase()+'.webp'),title:'Tầng điển hình · '+toa};
   const file=pn==='3'?(+g>100?'3pn-dac-biet':'3pn'):(+g>=80?'2pn-lon':'2pn');
   rows.push({ma,toa,tang,loai:pn+'PN',g:+g,n:+n,gia:+gia,plan:toa,x:a?.x,y:a?.y,layout:img('mau-'+file+'.webp'),sample:true});
  }
  book.scope='Quỹ căn trong bảng tính Sensa. Vị trí tham khảo trên tầng điển hình.';
 }else if(slug==='artisan-park'){
  const units=json('assets/tools/nam-mekong/artisan.json').lo;
  plans.site={img:img('mat-bang-tong-the.webp'),title:'Mặt bằng phân lô'};
  for(const [,ma,x,y] of html.split('const UNIT_COORDS = {')[1].split('};')[0].matchAll(/'([^']+)':\s*\[([\d.]+),\s*([\d.]+)\]/g)){
   const a=units.find(i=>i.ma===ma)?.q;
   if(a)rows.push({ma,toa:ma.split('.')[0],tang:String(a.tang),loai:a.loaiCan,g:a.san,n:a.dat,gia:a.gia,plan:'site',x:+x,y:+y});
  }
  book.low=true;book.scope='Sơ đồ phân lô theo quỹ đại lý. Mã trên sơ đồ không xác nhận còn bán.';
 }else if(slug==='global-city-ct2'){
  const d=read('ct2');book.date=d.capNhat;
  for(const [key,a] of Object.entries(d.matBang))plans[key]={img:img(a.anh),w:a.w,h:a.h,title:a.ten};
  for(const a of d.can)for(const t of a.tang){
   rows.push({ma:a.id,label:a.ch,toa:'B',tang:String(t),loai:a.loai,g:a.timTuong,n:a.thongThuy,
    plan:a.nhom,box:a.o,layout:img(a.mau||d.mau[a.loai]),sample:!a.mau,caption:d.view[a.view]});
  }
  book.scope='Tòa B · Giá khảo sát theo khoảng, chưa có giá chốt từng căn.';
 }
 return book;
}
export function buildTools({profiles,bySlug,rd,json,write,esc,version,dist}){
 const shell=rd('templates/project-tool.html');
 const css=rd('assets/tools/norton-park-mat-bang/index.html').match(/<style>([\s\S]*?)<\/style>/)[1];
 write('assets/css/plan-base.css',css.replace(/url\([^)]*norton-pattern.webp\)[^,]*,/,''));
 for(const [slug,p] of Object.entries(profiles)){
  if(!p.plan)continue;
  const book=catalog(slug,p,json,rd),{rows,plans,plan,calc}=book;
  if(!book.hub&&!rows.length)throw Error('Thiếu mã '+slug);
  const keys=new Set();
  for(const u of rows){
   const key=[u.toa,u.tang,u.ma].join('|');
   if(keys.has(key)||!u.ma||!u.loai)throw Error('Sai mã '+slug+' '+key);
   keys.add(key);
  }
  for(const img of new Set([...Object.values(plans).map(a=>a.img),...rows.map(a=>a.layout),...(book.gallery||[]).map(a=>a[1])].filter(Boolean))){
   if(!fs.existsSync(path.join(dist,img.split('?')[0])))throw Error(slug+' thiếu '+img);
  }
  write(plan.slice(1)+'catalog.json',JSON.stringify(book));
  function page(type,other){
   const data={slug,title:esc(bySlug.get(slug).title),type,label:type==='plan'?'Mặt bằng &amp; layout':'Bản tính mẫu',other:esc(other),otherTitle:type==='plan'?'Bản tính mẫu':'Mặt bằng &amp; layout',
     version,period:book.date.split('-').reverse().join('/'),note:esc(book.scope||p.title),
     engine:type==='calc'&&p.mode==='policy'?'<script defer src="'+prefix+(p.stock==='casa-blanca'?'casa-blanca':'nam-mekong')+'/ban-tinh.js?v='+version+'"></script>':''};
   return (slug==='habitat'||p.projectIndex?shell.replaceAll('#sec-02','#pBody'):shell).replace(/\{\{(\w+)\}\}/g,(_,key)=>data[key]);
  }
  write(plan.slice(1)+'index.html',page('plan',calc));
  if(p.mode)write(calc.slice(1)+'index.html',page('calc',plan));
 }
}
