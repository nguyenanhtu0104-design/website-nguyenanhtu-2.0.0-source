'use strict';
// Sơ đồ định hướng khi chưa có ô ảnh thật. Không dùng để tính ranh, cự ly hoặc vị trí từng căn.
// Trục đường và sông lược vẽ từ sơ đồ SDĐ đô thị (QĐ 7308), ô 13/6524/3849 của website.
// Chi tiết khu Sala theo ảnh sala-dai-quang-minh/04, chuẩn hóa 1000 × 562, hai mốc từ georef.json.
window.drawThuThiemPlan = function(canvas, geo, span) {
  const g=canvas.getContext('2d'), scale=canvas.width/span;
  const world=(lat,lon)=>{
    const [x,y]=geo.world(lat,lon);
    return [canvas.width/2+(x-geo.wx0)*scale,canvas.height/2-(y-geo.wy0)*scale];
  };
  const path=(s,color,width)=>{
    const p=new Path2D(s);
    if(width){g.strokeStyle=color;g.lineWidth=width;g.stroke(p);}
    else {g.fillStyle=color;g.fill(p);}
  };
  const river='#15576b', park='#306453', city='#364d4f', road='#a59b81';
  g.fillStyle=city;g.fillRect(0,0,canvas.width,canvas.height);
  g.save();
  const ll=(x,y)=>world(180/Math.PI*Math.atan(Math.sinh(Math.PI*(1-2*(3849+y/512)/8192))),
    (6524+x/512)/8192*360-180);
  const [x,y]=ll(0,0), [u,v]=ll(512,512);
  g.setTransform((u-x)/512,0,0,(v-y)/512,x,y);
  g.lineJoin=g.lineCap='round';
  path('M110 115 Q133 76 210 47 L287 26 353 120 482 125 Q439 145 428 240 Q416 371 317 360 Q84 320 110 115Z',park);
  path('M140 135 L205 86 265 60 341 111 420 114 398 173 352 193 344 255 290 273 218 274 185 242 151 185Z','#425857');
  const water='M385 -70 C314 -4 281 42 223 43 C138 44 112 105 111 171 C108 269 167 305 246 335 C336 377 422 365 433 213 Q436 107 536 161';
  path(water,'#447981',35);path(water,river,30);
  path('M218 48 Q233 134 263 153 L274 159 255 179 248 233 M259 157 Q337 123 355 101 L404 114 436 158','#247389',5);
  path('M250 169 Q274 142 273 175 L252 198 Q229 198 250 169Z',river);
  const routes='M-10 279 C57 197 165 249 284 190 L530 62 M193 -10 L270 121 Q287 142 286 191 L326 281 360 424 M470 -10 L225 98 C134 135 177 262 239 277 Q286 300 332 293 M79 59 L188 123 M82 224 L99 281 158 365';
  path(routes,'#293e40',6.6);path(routes,road,3.8);path(routes,'#675f52',1.5);
  g.restore();

  // Căn chỉnh theo hai mốc trên sơ đồ Sala.
  const [ax,ay]=world(10.773404,106.722687),[bx,by]=world(10.776623,106.72863);
  const dx=(bx-ax)/(627-52),dy=(by-ay)/(627-52);
  g.save();g.setTransform(dx,dy,-dy,dx,ax-52*dx+255*dy,ay-52*dy-255*dx);
  g.lineJoin=g.lineCap='round';
  path('M-18 94 L77 90 131 72 286 5 449 -9 546 14 675 65 806 38 876 157 851 382 820 476 691 527 487 562 180 558 16 478Z',park);
  path('M-45 98 Q56 120 123 70 L195 1 Q152 136 217 212 L90 550 48 555 86 241 -35 235Z','#42735f');
  path('M126 48 Q164 156 189 183 Q215 263 143 358 Q107 459 150 556',river,21);
  path('M747 548 Q864 514 845 396 L990 396 1035 497 998 550Z',river);
  path('M565 -37 Q550 101 672 72 L752 50 Q827 46 872 157 Q877 241 999 229',river,18);
  const block=(a,b,w,h,tone='#445957')=>{
    g.fillStyle=tone;g.fillRect(a,b,w,h);
    g.strokeStyle='#758380';g.lineWidth=1.4;g.strokeRect(a+2,b+2,w-4,h-4);
  };
  for(const [a,b,w,h] of [[230,37,105,97],[450,9,84,123],[545,88,82,46],[648,93,115,42],
     [237,153,96,62],[348,153,83,62],[452,153,82,62],[548,153,77,62],[649,151,113,64],[777,151,48,64],
     [234,290,194,50],[451,290,173,50],[649,290,175,50],[243,362,184,23],[648,360,174,25],
     [221,401,205,66],[454,401,163,33],[646,400,170,77],[210,484,214,53]]) {
    block(a,b,w,h);
    g.fillStyle='#566967';
    for(let i=a+8;i<a+w-14;i+=22)for(let j=b+6;j<b+h-8;j+=20)g.fillRect(i,j,Math.min(17,a+w-i-6),Math.min(12,b+h-j-4));
  }
  const streets='M220 143 H827 M340 33 V221 M441 0 V529 M540 0 V218 M640 83 V495 M773 132 V214 M217 349 H842 M211 392 H828 M212 475 H430 M210 300 L181 554 M835 371 L830 492 M218 219 L190 300 M196 413 L128 464';
  path(streets,'#283e3d',11);path(streets,'#a7a895',6);
  path('M837 446 L840 184 Q839 112 742 96 L651 100 M191 300 L189 448',road,8);
  path('M-40 225 H1010 M-40 283 H1010','#d2bb92',5);
  path('M-40 254 H1010','#435051',47);
  path('M-40 240 H1010 M-40 268 H1010','#bfa16c',13);
  path('M-40 254 H1010','#3e6852',9);
  block(347,31,87,104,'#59857b');block(447,359,176,28,'#9e8058');
  g.font='bold 21px system-ui,sans-serif';g.textAlign='center';g.textBaseline='middle';
  g.lineWidth=6;g.strokeStyle='#283936';g.fillStyle='#fff0cd';
  g.strokeText('MAI CHÍ THỌ',468,254);g.fillText('MAI CHÍ THỌ',468,254);
  g.restore();
};

// Dùng cùng khảm ảnh và hệ mét với WebGL. Tách khỏi canvas chọn căn của region.js.
window.mountRegionMap = function({stage,plan,span,state,projects,geo,osm}) {
  const box=document.createElement('div'), cv=document.createElement('canvas');
  box.className='r-map';cv.setAttribute('aria-label','Bản đồ 2D Thủ Thiêm');
  box.append(cv);stage.append(box);
  const markers=projects.map(d=>{
    const b=document.createElement('button');
    b.type='button';b.dataset.da=d.id;b.setAttribute('aria-label',d.ten);
    b.title=d.ten;box.append(b);return b;
  });
  let key;
  function draw(){
    const w=box.clientWidth,h=box.clientHeight;
    const next=[w,h,state.daSel,state.tatCa,state.base,state.osm].join('/');
    if(!w || !h || next===key)return;
    key=next;
    const selected=projects.find(d=>d.id===state.daSel);
    const focus=selected?[selected]:state.tatCa?projects:projects.filter(d=>d.featured);
    const bounds=i=>{const a=focus.map(d=>d.tam[i]);return [Math.min(...a),Math.max(...a)]};
    const [x0,x1]=bounds(0),[y0,y1]=bounds(1);
    const k=Math.min(w/(x1-x0+440),h/(y1-y0+410),1.25);
    const px=x=>w/2+(x-(x0+x1)/2)*k,py=y=>h/2+(y-(y0+y1)/2)*k;
    const ratio=Math.min(2,devicePixelRatio||1);
    cv.width=Math.round(w*ratio);cv.height=Math.round(h*ratio);
    const g=cv.getContext('2d');g.scale(ratio,ratio);
    g.drawImage(plan,px(geo.wx0-span/2),py(geo.wy0-span/2),span*k,span*k);
    if(state.base==='osm' && osm.image)
      g.drawImage(osm.image,px(osm.cx-osm.w/2),py(2*geo.wy0-osm.cy-osm.h/2),osm.w*k,osm.h*k);
    const show=new Set(focus);
    markers.forEach((b,i)=>{
      const d=projects[i],x=px(d.tam[0]),y=py(d.tam[1]);
      b.hidden=!show.has(d);if(b.hidden)return;
      b.textContent=d.featured||selected?d.ten:'';
      b.style.left=x+'px';b.style.top=y+'px';
      b.setAttribute('aria-pressed',String(d===selected));
    });
  }
  new ResizeObserver(draw).observe(box);
  draw();return draw;
};
