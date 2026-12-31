/* Maps • local only. EPSG:6960, VN-2000 to WGS84 (2), coordinate-frame convention.
   Input northing/easting in metres, no zone prefix. Reference height zero. */
(function(){
'use strict';
const rad=Math.PI/180,a=6378137,f=1/298.257223563,e=f*(2-f),ep=e/(1-e);
const {sin,cos,tan,sqrt,atan2,hypot,abs}=Math;
function convert(x,y,lon,k){
 if(!(x>800000&&x<2800000&&y>=100000&&y<=900000&&lon>=102&&lon<=114&&[.9999,.9996].includes(k)))throw Error('Kiểm tra X Bắc, Y Đông (m), múi chiếu và kinh tuyến trục. Không nhập tiền tố múi.');
 const mu=x/(k*a*(1-e/4-3*e**2/64-5*e**3/256)),u=(1-sqrt(1-e))/(1+sqrt(1-e));
 const p=mu+(1.5*u-27*u**3/32)*sin(2*mu)+(21*u**2/16-55*u**4/32)*sin(4*mu)+151*u**3*sin(6*mu)/96+1097*u**4*sin(8*mu)/512;
 const n=a/sqrt(1-e*sin(p)**2),r=n*(1-e)/(1-e*sin(p)**2),t=tan(p)**2,c=ep*cos(p)**2,d=(y-500000)/(n*k);
 const phi=p-n*tan(p)/r*(d*d/2-(5+3*t+10*c-4*c*c-9*ep)*d**4/24+(61+90*t+298*c+45*t*t-252*ep-3*c*c)*d**6/720);
 const lam=lon*rad+(d-(1+2*t+c)*d**3/6+(5-2*c+28*t-3*c*c+8*ep+24*t*t)*d**5/120)/cos(p);
 const N=a/sqrt(1-e*sin(phi)**2),X=N*cos(phi)*cos(lam),Y=N*cos(phi)*sin(lam),Z=N*(1-e)*sin(phi);
 const [rx,ry,rz]=[-.00928836,.01975479,-.00427372].map(q=>q*rad/3600),s=1+.252906278e-6;
 const A=-191.90441429+s*(X+rz*Y-ry*Z),B=-39.30318279+s*(-rz*X+Y+rx*Z),C=-111.45032835+s*(ry*X-rx*Y+Z);
 let v=phi;
 for(let i=0;i<6;i++)v=atan2(C+e*a*sin(v)/sqrt(1-e*sin(v)**2),hypot(A,B));
 return [v/rad,atan2(B,A)/rad];
}
function parse(str,lon,k){
 let rows=str.trim().split(/\n|;/).filter(x=>x.trim());
 if(!rows.length||rows.length>101)throw Error('Nhập từ 1 đến 100 điểm, mỗi dòng một cặp số.');
 const pts=rows.map((row,i)=>{
 const z=row.trim().split(/\s*,\s*|\s+/);
 if(z.length!==2||z.some(q=>!/^[-+]?\d+(\.\d+)?$/.test(q)))throw Error('Sai cặp số dòng '+(i+1)+'. Dùng dấu chấm thập phân.');
 const [p,l]=k?convert(+z[0],+z[1],lon,k):z.map(Number);
 if(!(p>=7&&p<=25&&l>=100&&l<=118))throw Error('Ngoài miền tọa độ hỗ trợ tại dòng '+(i+1)+'. Kiểm tra thứ tự.');
 return [+p.toFixed(8),+l.toFixed(8)];
 });
 if(pts.length>3&&String(pts[0])===String(pts.at(-1)))pts.pop();
 if(pts.length>100||new Set(pts.map(String)).size!==pts.length)throw Error('Có đỉnh trùng hoặc quá 100 điểm.');
 return pts;
}
// Tangent plane at first vertex on WGS84. Short, local parcel boundaries only.
function metrics(pts){
 const [p,l]=pts[0],g=1-e*sin(p*rad)**2;
 const v=pts.map(([x,y])=>[(y-l)*rad*a*cos(p*rad)/sqrt(g),(x-p)*rad*a*(1-e)/g**1.5]);
 if(v.some(([x,y])=>hypot(x,y)>5000))throw Error('Các đỉnh cách điểm đầu quá 5 km. Kiểm tra đơn vị và tọa độ.');
 const cross=([x,y],[u,v],[b,c])=>(u-x)*(c-y)-(v-y)*(b-x);
 const edges=v.map((x,i)=>[x,v[(i+1)%v.length]]).slice(0,v.length<3?v.length-1:v.length);
 const lens=edges.map(([[x,y],[u,v]])=>hypot(x-u,y-v));
 if(lens.some(x=>x<.01))throw Error('Hai đỉnh quá gần nhau.');
 const hit=(a,b,c,d)=>[0,1].every(i=>Math.max(a[i],b[i])>=Math.min(c[i],d[i])&&Math.max(c[i],d[i])>=Math.min(a[i],b[i]))&&cross(a,b,c)*cross(a,b,d)<=0&&cross(c,d,a)*cross(c,d,b)<=0;
 edges.forEach(([a,b],i)=>{
 const next=edges[(i+1)%edges.length][1];
 if(edges.length>2&&abs(cross(a,b,next))<1e-7&&(a[0]-b[0])*(next[0]-b[0])+(a[1]-b[1])*(next[1]-b[1])>0)throw Error('Hai cạnh chồng nhau.');
 for(let j=i+2;j<edges.length;j++)if(!(i===0&&j===edges.length-1)&&hit(a,b,...edges[j]))throw Error('Ranh tự cắt. Nhập theo thứ tự quanh thửa.');
 });
 const area=abs(edges.reduce((s,[x,y])=>s+cross([0,0],x,y),0))/2;
 if(v.length>=3&&area<.01)throw Error('Ranh không tạo diện tích.');
 return {area,lens,sum:lens.reduce((a,b)=>a+b,0)};
}
if(typeof window==='undefined'){globalThis.parcelTest={convert,parse,metrics};return}
window.natParcel=function(map,view,busy,collapse){
 const root=map.getContainer(),box=document.createElement('div');
 box.id='parcel-nat';box.hidden=true;box.setAttribute('aria-label','Định vị thửa đất');box.setAttribute('role','region');
 box.innerHTML=`<button class="np-close" aria-label="Đóng" type="button">×</button><strong>Định vị thửa đất</strong>
 <p>Nhấn giữ hoặc bấm chuột phải để nối thêm đỉnh, kể cả khi đóng bảng. Xóa trước khi vẽ thửa khác. Nhập theo thứ tự quanh thửa.</p>
 <select aria-label="Hệ tọa độ"><option value="0">WGS84 · Vĩ độ, kinh độ</option><option value=".9999">VN-2000 · múi 3° · k₀ 0,9999</option><option value=".9996">VN-2000 · múi 6° · k₀ 0,9996</option></select>
 <div hidden class="np-vn"><label>Kinh tuyến trục (độ thập phân)<input type="number" step="any" placeholder="107°45′ nhập 107.75"></label>X Bắc, Y Đông (m). Gốc 0°, Đông giả 500.000 m. Kiểm tra thông số trên trích đo. EPSG 6960, quy đổi tham khảo.</div>
 <textarea aria-label="Tọa độ từng đỉnh" rows="3" spellcheck="false" placeholder="Vĩ độ, kinh độ • mỗi dòng một điểm"></textarea>
 <div><button>Đặt ghim / vẽ ranh</button> <button>Lùi 1 điểm</button> <button>Xóa</button></div>
 <p class="np-msg" role="status"></p><div class="np-info"></div>
 <div><button>Về thửa</button> <button>Sao chép liên kết</button></div>
 <p>Đóng bảng để bật lớp quy hoạch. Số đo gần đúng. Ai có liên kết đều thấy tọa độ, chỉ gửi cho người được phép.</p>`;
 root.append(box);L.DomEvent.disableClickPropagation(box);L.DomEvent.disableScrollPropagation(box);
 const $=s=>box.querySelector(s),[close,draw,undo,clear,focus,share]=box.querySelectorAll('button'),mode=$('select'),lon=$('input'),raw=$('textarea'),msg=$('.np-msg'),info=$('.np-info');
 const control=L.control({position:'topleft'});let btn;
 control.onAdd=()=>{btn=L.DomUtil.create('button','np-button leaflet-bar');btn.type='button';btn.title=btn.ariaLabel='Định vị thửa đất';btn.innerHTML='<svg width="21" height="23" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 1a9 9 0 0 0-9 9c0 6 9 13 9 13s9-7 9-13a9 9 0 0 0-9-9"/><circle cx="12" cy="10" r="4" fill="white"/></svg>';L.DomEvent.disableClickPropagation(btn);btn.onclick=()=>open(box.hidden);return btn};
 control.addTo(map);
 function open(b){box.hidden=!b;btn.setAttribute('aria-expanded',String(b));if(b)collapse()}
 close.onclick=()=>open(false);
 map.createPane('natParcelLine').style.zIndex='590';map.getPane('natParcelLine').style.pointerEvents='none';
 let lastHold=0,pts=[],layer=L.layerGroup().addTo(map),dirty=false,touch=null;
 const num=x=>x.toLocaleString('vi-VN',{maximumFractionDigits:2});
 const encode=p=>p.map(q=>q.join(',')).join(';');
 const hash=()=>location.hash.startsWith('#pin=');
 function strip(){if(hash())history.replaceState(history.state,'',location.pathname+location.search)}
 function sync(){mode.value='0';$('.np-vn').hidden=true;raw.placeholder='Vĩ độ, kinh độ • mỗi dòng một điểm';raw.value=encode(pts).replaceAll(';','\n');dirty=false}
 function center(){if(pts.length===1)map.setView(pts[0],19,{animate:false});else if(pts.length)map.fitBounds(pts,{padding:[55,55],maxZoom:19,animate:false})}
 function set(p,zoom=false,keep=false){
  const m=p.length?metrics(p):null;
  if(!keep)strip();
  layer.clearLayers();pts=p;msg.textContent='';info.replaceChildren();sync();
  if(!p.length)return;
  if(p.length>1)(p.length===2?L.polyline:L.polygon)(p,{color:'#ef542e',weight:3,fillOpacity:.14,interactive:false,pane:'natParcelLine'}).addTo(layer);
  p.forEach((ll,i)=>L.marker(ll,{title:'Điểm '+(i+1),icon:L.divIcon({className:'np-pin',html:String(i+1),iconSize:[26,26],iconAnchor:[13,31]})}).addTo(layer).bindPopup('Điểm '+(i+1)+' • WGS84<br>'+ll.join(', ')));
  info.textContent=p.length===1?'Ghim WGS84 · '+p[0].join(', '):p.length===2?'Đoạn 1–2 · '+num(m.sum)+' m':num(m.area)+' m²  •  Chu vi '+num(m.sum)+' m';
  if(p.length>=3){const list=document.createElement('details');list.innerHTML='<summary>Chiều dài '+p.length+' cạnh</summary>';list.append(document.createTextNode(m.lens.map((x,i)=>(i+1)+'–'+((i+1)%p.length+1)+': '+num(x)+' m').join('  ·  ')));info.append(list)}
  if(zoom){collapse();center();open(false)}
 }
 function safe(fn){try{fn()}catch(e){open(true);msg.textContent=e.message}}
 mode.onchange=()=>{$('.np-vn').hidden=!+mode.value;raw.placeholder=+mode.value?'X Bắc, Y Đông • mét':'Vĩ độ, kinh độ';raw.value='';dirty=true};
 raw.oninput=lon.oninput=()=>{dirty=true;msg.textContent='Nhấn Đặt ghim / vẽ ranh để áp dụng.'};
 draw.onclick=()=>safe(()=>set(parse(raw.value,+lon.value,+mode.value),true));
 clear.onclick=()=>set([]);
 undo.onclick=()=>safe(()=>{if(dirty){raw.value=raw.value.trim().split(/[;\n]/).slice(0,-1).join('\n');return}set(pts.slice(0,-1))});
 focus.onclick=()=>{if(pts.length){center();open(false)}};
 share.onclick=async()=>{
  if(dirty||!pts.length){msg.textContent='Hãy đặt ghim hoặc vẽ ranh trước.';return}
  const u=view();u.searchParams.delete('view');u.hash='pin='+encode(pts);
  try{await navigator.clipboard.writeText(u.href);msg.textContent='Đã sao chép vị trí và lớp bản đồ chính.'}catch{prompt('Sao chép liên kết chứa tọa độ',u.href)}
 };
 function add(e){if(dirty){open(true);msg.textContent='Áp dụng hoặc xóa phần nhập dở trước khi thêm đỉnh.';return}if(busy()||e.target.closest('.leaflet-control,.leaflet-popup,.leaflet-marker-icon,#parcel-nat'))return;
  const ll=map.mouseEventToLatLng(e);
  safe(()=>{const n=pts.length;set(parse(encode(pts)+';'+ll.lat+','+ll.lng));if(!n)open(true)})
 }
 function stop(){if(touch)clearTimeout(touch.timer);touch=null}
 root.addEventListener('pointerdown',e=>{if(touch||!e.isPrimary){stop();return}if(e.button!==0||busy()||e.target.closest('#parcel-nat,.leaflet-control'))return;
  touch={x:e.clientX,y:e.clientY,timer:setTimeout(()=>{stop();lastHold=Date.now();add(e)},650)}});
 root.addEventListener('pointermove',e=>{if(touch&&hypot(e.clientX-touch.x,e.clientY-touch.y)>8)stop()});
 for(const t of ['pointerup','pointercancel','pointerleave'])root.addEventListener(t,stop);
 root.addEventListener('contextmenu',e=>{if(e.target.closest('#parcel-nat')||busy())return;e.preventDefault();if(Date.now()-lastHold<850)return;if(e.pointerType==='mouse'||e.button===2&&!e.pointerType&&!e.sourceCapabilities?.firesTouchEvents){stop();add(e)}});
 function read(){if(hash())safe(()=>{const s=location.hash.slice(5);if(s.length>5000)throw Error('Liên kết quá dài.');set(parse(decodeURIComponent(s)),true,true)})}
 window.addEventListener('hashchange',read);read();
};
})();
