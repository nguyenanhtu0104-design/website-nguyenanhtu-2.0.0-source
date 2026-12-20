'use strict';
// Thủ Thiêm, hệ mét Đông/Bắc như showroom. Cắt ô trong không gian clip trước
// khi chia cho w để tia qua đường chân trời không kéo theo ô sau camera.
window.thuThiemTiles = ({geo,project,width,height,limit,maxZoom}) => {
  const coords=(x,y,n)=>geo.world(Math.atan(Math.sinh(Math.PI*(1-2*y/n)))*180/Math.PI,x/n*360-180);
  function visible(z,x,y,parent=null) {
    const n=2**z, [l,t]=coords(x,y,n),[r,b]=coords(x+1,y+1,n);
    let polygon=[project(l,t),project(r,t),project(r,b),project(l,b)];
    for(const side of [p=>p[2]-.1,p=>p[2]+p[0],p=>p[2]-p[0],p=>p[2]+p[1],p=>p[2]-p[1]]) {
      const out=[];
      let a=polygon[polygon.length-1],da=side(a);
      for(const p of polygon){
        const d=side(p);
        if((d<0)!==(da<0))out.push(a.map((v,i)=>v+(p[i]-v)*da/(da-d)));
        if(d>=0)out.push(p);
        a=p;da=d;
      }
      if(!out.length)return null;
      polygon=out;
    }
    const screen=polygon.map(([a,b,c])=>[a/c,b/c]);
    const center=i=>screen.reduce((v,p)=>v+p[i],0)/polygon.length;
    const distance=Math.hypot(center(0),center(1));
    let area=0;
    screen.forEach(([x,y],i)=>{const p=screen[(i+1)%screen.length];area+=x*p[1]-y*p[0];});
    area=Math.abs(area)*width*height/8;
    if(area<.5)return null;
    // Tính độ phân giải ở cạnh gần nhất, ưu tiên vùng chiếm nhiều điểm ảnh.
    const nearest=Math.min(...polygon.map(p=>p[2]));
    const origin=project(l,t);
    const length=p=>Math.hypot((p[0]-origin[0])*width,(p[1]-origin[1])*height);
    const size=Math.max(length(project(r,t)),length(project(l,b)))/(nearest*2);
    const score=size*Math.min(1,.28+Math.sqrt(area)/175)/(1+.31*distance);
    return {z,x,y,parent,id:z+'/'+x+'/'+y,cx:(l+r)/2,cy:(b+t)/2,w:r-l,h:t-b,score,area,distance};
  }
  const nodes=[];
  const x0=Math.floor((geo.lon0+180)/360*2048),
        y0=Math.floor((1-Math.asinh(Math.tan(geo.lat0*Math.PI/180))/Math.PI)*1024);
  for(let j=y0-2;j<=y0+2;j++)for(let i=x0-2;i<=x0+2;i++){
    const tile=visible(11,i,j);if(tile)nodes.push(tile);
  }
  while(nodes.length<limit){
    let pos=-1,score=218;
    for(let i=0;i<nodes.length;i++){
      if(nodes[i].z<maxZoom && nodes[i].score>score){pos=i;score=nodes[i].score;}
    }
    if(pos<0)break;
    const {x,y,z}=nodes[pos],kids=[];
    for(let v=0;v<2;v++)for(let u=0;u<2;u++){
      const tile=visible(z+1,2*x+u,2*y+v,nodes[pos]);if(tile)kids.push(tile);
    }
    if(!kids.length || nodes.length-1+kids.length>limit)break;
    nodes.splice(pos,1,...kids);
  }
  return nodes.sort((a,b)=>b.area/(1+b.distance)-a.area/(1+a.distance));
};

// Mỗi cảnh có một hàng đợi. Giữ ảnh cũ khi chuyển góc nhìn.
window.createRegionTiles = ({geo,osm,fetchImage,upload,release,invalidate,enabled})=>{
  const cache=new Map(), inFlight=new Set(), failed=new Map();
  let last='', timer, fresh=0, wanted=new Set(), queue=[], jobs=0;
  // Lùi một cấp trong cùng vùng nếu nhà cung cấp thiếu ô ảnh chi tiết.
  function parentOf(t){
    const p=t.parent;
    if(!p || t.z<=osm.zoom+1 || wanted.has(p.id) || !wanted.has(t.id) || !enabled()) return;
    wanted.add(p.id);queue.push(p);
  }
  function pump(){
    while(enabled() && jobs<4 && queue.length) {
      const t=queue.shift();
      if(cache.has(t.id)||inFlight.has(t.id))continue;
      if(failed.get(t.id)>Date.now()){parentOf(t);continue;}
      jobs++;inFlight.add(t.id);
      fetchImage(t).then(img=>{
        if(!wanted.has(t.id)||!enabled())return;
        if(!img)throw Error('Không có ảnh nền');
        const data=upload(img);
        cache.set(t.id,{...t,...data});
        while(cache.size>64){
          const id=cache.keys().next().value;
          release(cache.get(id));cache.delete(id);
        }
        fresh++;invalidate();
      }).catch(()=>{
        parentOf(t);
        failed.set(t.id,Date.now()+30000);
        if(failed.size>80)failed.delete(failed.keys().next().value);
      }).finally(()=>{jobs--;inFlight.delete(t.id);pump();});
    }
  }
  function update(view){
    if(view.key===last)return;
    last=view.key;clearTimeout(timer);queue=[];
    wanted.clear();
    if(!enabled())return;
    timer=setTimeout(()=>{
      if(!enabled())return;
      const tiles=window.thuThiemTiles({geo,...view});
      wanted=new Set(tiles.map(t=>t.id));
      for(const {id} of tiles)if(cache.has(id)){
        const old=cache.get(id);cache.delete(id);cache.set(id,old);
      }
      queue=tiles.filter(t=>!(t.z<=osm.zoom && !osm.partial &&
        2*Math.abs(t.cx-osm.cx)+t.w<=osm.w+.1 && 2*Math.abs(t.cy-osm.cy)+t.h<=osm.h+.1));
      pump();
    },180);
  }
  return {update, get version(){return fresh;},
    list:()=>[...cache.values()].sort((a,b)=>a.z-b.z),
    pause(){clearTimeout(timer);last='';queue=[];wanted.clear();},
    reconnect(){last='';failed.clear();invalidate();}
  };
};
