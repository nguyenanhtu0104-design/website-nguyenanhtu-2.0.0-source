// Thành phố mới Bình Dương. XY của dữ liệu là Đông/Nam, mét. Trong bộ dựng,
// trục Y hướng Bắc. Mọi hạng mục dùng chung camera, phép chiếu và địa hình.
// Thân công trình, ID chọn, bóng và mặt cắt do showroom vẽ. Lớp dưới chỉ
// bổ sung cấu kiện, không nạp ảnh và không tạo thêm canvas WebGL.
window.natCity = (() => {
  'use strict';
  const pi=Math.PI, rad=a=>a*pi/180, {sin,cos,hypot}=Math;
  const milk=[.91,.90,.85], white=[.94,.95,.94], cream=[.82,.76,.64],
    stone=[.63,.63,.59], sand=[.82,.70,.55], bronze=[.59,.39,.24], bronze2=[.79,.60,.41],
    dark=[.13,.18,.20], slate=[.29,.34,.37], zinc=[.52,.56,.57],
    wall=[.30,.40,.45], ink=[.10,.19,.24], glass=[.20,.36,.44],
    blue=[.08,.31,.46], rail=[.29,.48,.53], hedge=[.20,.37,.16],
    grass=[.36,.52,.26], pool=[.10,.63,.70], magenta=[.67,.06,.32];
  const tones={
    'the-ten':[cream,bronze],'the-glory':[white,slate],'the-nest':[cream,bronze],
    'sora-1':[milk,stone],'sora-2':[white,zinc],'sora-3':[cream,sand],
    'orchard-grand':[sand,bronze],'orchard-heights':[cream,slate],
    'orchard-hill':[stone,bronze2],'orchard-collection':[milk,bronze]
  };

  function masses(d,geo,polygon) {
    const item={zone:'duan',khoi:'da',da:d.id,name:d.ten,mau:1};
    if (d.id==='the-nest') {
      const nest=window.natNest, [cx,cy]=geo.world(...nest.neo);
      const height=f=>Math.min(f,nest.cao.soTangDe)*nest.cao.de+
        Math.max(0,f-nest.cao.soTangDe)*nest.cao.tang;
      return nest.floors.map(({dinh,tu,den,ten})=>polygon(
        dinh.map(([u,v])=>[cx+u-480,540-cy+v-270]),
        {...item,z0:height(tu-1),z:height(den),col:tu<5?stone:wall,name:ten}));
    }
    const out=d.kienTruc.map(([x,y,w,h,a,z0,z],index)=>({...item,x,y,w,h,z0,z,rot:rad(a),
      ...(d.nhaThap?{col:d.id==='orchard-mansion'?bronze:cream,house:true,index}:{col:z0===0&&z<20?stone:wall})}));
    if (d.day) {
      const villa=d.id==='orchard-mansion', orchard=d.id==='the-orchard';
      for(const [x,y,len,angle] of d.day) {
        const rot=rad(angle), count=Math.max(1,Math.round(len/(villa?18:orchard?8.3:9.2)));
        for(let j=0;j<count;j++){
          const u=((j+.5)/count-.5)*len;
          out.push({...item,x:x+cos(rot)*u,y:y-sin(rot)*u,w:len/count-(villa?4:orchard?1:.65),
            h:villa?17:13,z0:0,z:villa?11.4:10.4,rot,col:villa?bronze:cream,house:true,index:j});
        }
      }
    }
    return out;
  }

  // Extrude only exposed spans. Split at changes in the top storey. This removes
  // internal walls between adjacent strips of the G1/G2 floor plan.
  function edges(rects) {
    const lines=[];
    for(let axis=0;axis<2;axis++){
      const xs=[...new Set(rects.flatMap(r=>[r[axis],r[axis+2]]))].sort((a,b)=>a-b);
      const ys=[...new Set(rects.flatMap(r=>[r[1-axis],r[3-axis]]))].sort((a,b)=>a-b);
      const depth=Array.from({length:xs.length},()=>new Float32Array(ys.length));
      for(const r of rects) {
        const end=xs.indexOf(r[axis+2]),j0=ys.indexOf(r[1-axis]),j1=ys.indexOf(r[3-axis]);
        for(let i=xs.indexOf(r[axis]);i<end;i++)for(let j=j0;j<j1;j++)
          depth[i][j]=Math.max(depth[i][j],r[4]);
      }
      for(let j=0;j<ys.length;j++){
        let last;
        for(let i=0;i<xs.length-1;i++){
          const a=depth[i][j-1]||0,b=depth[i][j];
          if(a===b){last=null;continue}
          if(last && a===last.a && b===last.b){last.r=xs[i+1];continue}
          lines.push(last={axis,l:xs[i],r:xs[i+1],y:ys[j],a,b});
        }
      }
    }
    return lines;
  }

  const vs='#version 300 es\n'+
  'layout(location=0) in vec3 pos;layout(location=1) in vec3 normal;'+
  'layout(location=2) in vec3 origin;layout(location=3) in vec3 size;'+
  'layout(location=4) in vec4 tint;layout(location=5) in vec2 rot;'+
  'uniform mat4 vp;out vec3 world;out vec3 n;out vec4 finish;out vec2 local;'+
  'void main(){mat2 m=mat2(rot.x,rot.y,-rot.y,rot.x);vec3 p=pos*size;'+
  'world=origin+vec3(m*p.xy,p.z);n=vec3(m*normal.xy,normal.z);finish=tint;'+
  'local=vec2(dot(p.xy,vec2(-normal.y,normal.x)),p.z);gl_Position=vp*vec4(world,1.);}';
  const fs=String.raw`#version 300 es
  precision highp float;
  in vec3 world;in vec3 n;in vec4 finish;in vec2 local;
  uniform vec3 sun;uniform vec3 eye;uniform float night;
  out vec4 frag;
  void main(){
    float lit=max(0.,dot(n,sun));
    vec3 c=finish.rgb*(.67+.2*n.z+.37*lit);
    if(finish.w>0. && n.z<.1){
      vec3 sight=normalize(eye-world);
      vec2 moduv=vec2(local.x/1.55,local.y/finish.w);
      vec2 width=max(vec2(.005),fwidth(moduv));
      vec2 f=abs(fract(moduv)-.5);
      vec2 r=1.-smoothstep(vec2(.452,.424)-.5*width,vec2(.468,.445)+.5*width,f);
      float bay=fract(sin(dot(floor(moduv),vec2(19.42,6.58)))*135.31);
      float glancing=pow(1.-clamp(abs(dot(n,sight)),0.,1.),3.);
      float band=.5+.5*sin(world.z*.072+dot(world.xy,n.xy)*.18);
      c*=.78+.20*bay+.12*band;
      c+=vec3(.17,.22,.24)*(.22+glancing+.22*lit);
      c=mix(c,c*.5+.14,(1.-r.x*r.y)*.83);
      c=mix(c,mix(vec3(.026,.065,.09),vec3(1.,.75,.43),step(.78,bay)*r.x*r.y),night);
    } else c*=mix(vec3(1.),vec3(.27,.33,.44),night);
    frag=vec4(c,1.);
  }`;

  function renderer({gl,mk,mesh,W,towers,projects,landmarks,art,plans,sites,metro}){
    const program=mk(vs,fs), uniforms={};
    for(const name of ['vp','sun','eye','night'])uniforms[name]=gl.getUniformLocation(program,name);
    const cube=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,cube);
    // Add the underside for projecting balconies, eaves and canopies.
    const vertices=new Float32Array(mesh.length+36);vertices.set(mesh);
    for(let j=0;j<6;j++)vertices.set([mesh[6*j],mesh[6*j+1],0,0,0,-1],mesh.length+6*j);
    gl.bufferData(gl.ARRAY_BUFFER,vertices,gl.STATIC_DRAW);
    const foliage=gl.createBuffer(), leaf=[];
    for(let j=0;j<6;j++){
      const a=j*pi/3,b=a+pi/3;
      const dot=(t,r,z)=>[r*cos(t),r*sin(t),z,cos(t)*.88,sin(t)*.88,z-.38];
      const p=dot(a,.52,.36),q=dot(b,.52,.36),r=dot(a,.35,.79),s=dot(b,.35,.79);
      leaf.push(...p,...q,...r,...q,...s,...r,...r,...s,...[0,0,1,0,0,1],...q,...p,...[0,0,0,0,0,-1]);
    }
    gl.bindBuffer(gl.ARRAY_BUFFER,foliage);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(leaf),gl.STATIC_DRAW);
    const layers=new Map(), stats={shapes:0,visible:0,calls:0,bytes:0};
    let layer,detail=false;
    function batch(data,isTree){
      const vao=gl.createVertexArray();gl.bindVertexArray(vao);
      gl.bindBuffer(gl.ARRAY_BUFFER,isTree?foliage:cube);
      for(let i=0;i<2;i++){
        gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,3,gl.FLOAT,false,24,i*12);
      }
      const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
      gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);
      for(const [i,n,offset] of [[2,3,0],[3,3,12],[4,4,24],[5,2,40]]){
        gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,48,offset);
        gl.vertexAttribDivisor(i,1);
      }
      gl.bindVertexArray(null);
      stats.bytes+=data.length*4;stats.shapes+=data.length/12;
      return {vao,buffer,num:data.length/12,verts:isTree?leaf.length/6:36};
    }
    function shape(x,y,z,w,h,t,a,col,finish=0,tree=false){
      if(w<.005||h<.005||t<.005)return;
      layer[tree?2:detail?1:0].push(x,y,z,w,h,t,...col,finish,cos(a),sin(a));
    }
    // All dimensions use metres. Local u and v axes rotate with each building.
    function frame(x,y,a) {
      const c=cos(a),s=sin(a);
      const at=(u,v)=>[x+u*c-v*s,y+u*s+v*c];
      function box(u,v,z,w,h,t,col,g=0,r=0){
        shape(...at(u,v),z,w,h,t,a+r,col,g);
      }
      box.child=(u,v,r=0)=>frame(...at(u,v),a+r);
      box.tree=(u,v,z=0,r=2)=>{
        const [X,Y]=at(u,v),j=.5+.5*sin(X*23+Y*17),h=r*(1.9+.5*j);
        shape(X,Y,z,.12*r,.12*r,h*.72,a,bronze);
        shape(X,Y,z+h*.38,2*r,1.87*r,1.57*r,a+j,[.18+.12*j,.36+.14*j,.17+.04*j],0,true);
      };
      box.line=(n,u,v,du,dv,z,r)=>{
        for(let i=0;i<n;i++)box.tree(u+du*i,v+dv*i,z,r*(.94+.1*cos(i*1.84)));
      };
      box.garden=(u,v,z,w,h)=>{
        box(u,v,z,w,h,.42,stone);box(u,v,z+.42,w-.36,h-.36,.24,hedge);
      };
      box.pool=(u,v,z,w,h)=>{
        box(u,v,z,w+2.8,h+2.8,.24,cream);
        box(u,v,z+.24,w+.8,h+.8,.12,milk);
        box(u,v,z+.36,w,h,.04,pool);
      };
      return box;
    }
    const atBox=t=>frame(t.x,W(t.y),t.rot||0);
    const sides=(b,w,h,fn)=>{
      fn(b.child(0,-h/2),w,0);fn(b.child(w/2,0,pi/2),h,1);
      fn(b.child(0,h/2,pi),w,2);fn(b.child(-w/2,0,-pi/2),h,3);
    };
    function fine(cb){detail=true;cb();detail=false}
    function screen(b,w,z,top,n,post,depth,colour){
      for(let j=0;j<=n;j++)b(w*(j/n-.5),-depth/2,z,post,depth,top-z,colour);
    }
    function lintels(b,w,z,top,step,col,depth=.62,thick=.23){
      for(let f=z;f<top-.05;f+=step)b(0,-depth/2,f,w+.1,depth,thick,col);
    }
    function house(b,w,h,z,style,j) {
      const isAP=style==='artisan',villa=style==='orchard-mansion',haruka=style==='haruka';
      const storeys=isAP&&z>13?4:3,dz=(z-.65)/storeys, facade=b.child(0,-h*.5);
      const rim=isAP?milk:villa?bronze2:haruka?cream:white;
      const beam=j%3===0?bronze:j%3===1?slate:cream;
      facade(0,-.08,0,w-.32,.21,z-.5,ink,dz);
      for(const sign of [-1,1])facade(sign*(w/2-.16),-.57,0,.29,1.31,z,rim);
      facade(0,-.71,z-.52,w+.16,1.56,.53,rim);
      for(let k=1;k<storeys;k++){
        facade(0,-.63,k*dz,w,1.5,.28,rim);
        facade(0,-1.25,k*dz+.28,w-.56,.09,.86,rail);
        if(j%3===1)facade(w*.23,-.8,k*dz+.27,.18,1.25,dz-.26,beam);
      }
      if(isAP && j%3===2) {
        for(const sign of [-1,1])for(let i=0;i<6;i++)
          facade(sign*(i+.5)*w/12,-.57,z-.1,w/12+.02,1.29,(6-i)*.16,bronze);
      }else if(villa)b(0,0,z, w*.65,h*.58,1.7,slate);
      b(0,0,z+.39,w-.55,h-.55,.1,haruka?bronze:slate);
      fine(()=>{
        for(let k=1;k<storeys;k++){
          facade(0,-1.29,k*dz+1.15,w-.4,.15,.09,dark);
          if(j%3!==2)facade(-w*.22,-1.1,k*dz+1.18,w*.31,.4,.28,hedge);
        }
        facade(0,-.3,0,.12,.26,z-.4,beam);
        if(j%2===1)facade.tree(w*.2,-3,.16,1.7);
      });
    }
    function front(b,w,lo,hi,skin,step,phase=0) {
      if(w<.42||hi-lo<.32)return;
      const nam=skin==='nmk',nest=skin==='the-nest',hill=skin.startsWith('orchard');
      const [rim,trim]=nam?[sand,bronze]:tones[skin]||[milk,stone];
      const glory=skin==='the-glory', sora=skin.startsWith('sora-'), ten=skin==='the-ten';
      const n=Math.max(1,Math.round(w/(nam?4.6:glory?3.65:sora?4.1:5.2)));
      b(0,-.075,lo,w,.20,hi-lo,nam?[.24,.20,.19]:hill?[.14,.18,.18]:nest?[.22,.21,.20]:glory?[.12,.20,.24]:ink,step);
      if(w<1.9){b(0,-.23,lo,w,.32,hi-lo,rim);return}
      screen(b,w,lo,hi,n,nam?.46:glory?.37:hill?.61:.53,nam?.82:glory?.9:.88,rim);
      if(!nam && w>=6){
        const bay=w/n;
        for(let j=0;j<n;j++){
          const u=-w/2+(j+.5)*bay;
          if(nest){
            if(j%3===0)for(const sign of [-1,1])b(u+sign*bay*.36,-.69,lo,.31,1.56,hi-lo+.56,cream);
            else b(u,-.61,lo,.17,1.25,hi-lo,bronze);
          }else if(sora){
            if(j%3===0)b(u,-.52,lo,bay*.55,1.3,hi-lo,milk);
            if(skin==='sora-3' && j%3===1)b(u,-.56,lo,.35,1.45,hi-lo+.86,bronze2);
          }else if(hill && j%3===1)b(u,-.63,lo,bay*.38,1.4,hi-lo,trim);
          else if(ten && j%2===1) b(u,-.71,lo,bay*.33,1.52,hi-lo,cream);
          else if(glory && j%4===0) b(u,-.69,lo,.31,1.39,hi-lo,white);
        }
      }
      if(glory&&w>6)for(const sign of [-1,1])b(sign*(w/2-.37),-.52,lo,1.05,1.28,hi-lo,milk);
      if((sora||hill)&&w>8)for(const sign of [-1,1])
        b(sign*(w/2-1.66),-.46,lo,1.26,1.45,hi-lo+.54,rim);
      b(0,-.38,hi-.2,w+.32,.96,.24,rim);
      for(let j=0;j<n;j++)if((j+phase)%3===0){
        const bay=w/n, u=-w/2+(j+.5)*bay;
        b(u,-.25,lo,.16,.52,hi-lo,trim);
        if(nam||nest)b(u-bay*.42,-.45,lo,.18,.93,hi-lo,trim);
      }
      const start=lo+step;
      fine(()=>{
        for(let z=start;z<=hi+.05;z+=step){
          const depth=glory?1.7:nam?1.17:sora?1.21:1.38;
          b(0,-depth*.5,z-.29,w+.15,depth,glory?.32:.28,rim);
          if(w>3.2){
            b(0,-depth+.12,z-step+.03,w-.23,.11,.84,nam?[.29,.26,.24]:nest||hill?[.21,.23,.22]:[.19,.32,.36]);
            b(0,-depth+.10,z-step+.87,w-.2,.16,.12,glory?milk:trim);
            if(nest && z<lo+step*2 && w>8)b(0,-.68,z-.46,w,1.59,.65,bronze);
            if(nam && w>5 && Math.round(z/step+phase)%4===1)b(w*.15,-1.1,z-step+1,w*.36,.43,.47,hedge);
            if(sora && w>9)b(0,-.78,z-1.01,w,.99,.38,milk);
          }
        }
      });
    }
    function mekong(key){
      const s=sites[key], b=frame(s.tam[0],W(s.tam[1]),rad(s.xoay));
      for(const {axis,l,r,y,a,b:sideB} of edges(plans[key].lat)){
        const u=axis?y:(l+r)/2,v=axis?(l+r)/2:y;
        const f=b.child((u-.5)*s.rong,(.5-v)*s.cao,axis?(a>sideB?pi/2:-pi/2):(a>sideB?0:pi));
        const w=(r-l)*(axis?s.cao:s.rong);
        if(w<.36)continue;
        const lo=10+Math.max(0,Math.min(a,sideB)-2)*3.6,hi=10+(Math.max(a,sideB)-2)*3.6;
        front(f,w,lo,hi,'nmk',3.6);
        if(lo===10) {
          f(0,-.18,.12,w,.46,9.9,ink,5);
          screen(f,w,0,10,Math.ceil(w/5.8),.43,.96,bronze2);
          f(0,-.6,4.86,w,1.55,.43,sand);
          f(0,-.76,9.67,w,1.74,.4,cream);
        }
        f(0,-.18,hi,w+.12,.58,1.38,bronze2);
        if(w>8 && Math.max(a,sideB)<30)f.garden(0,1.5,hi+2.91,w-1,1.75);
      }
    }
    function nest(t){
      const p=t.bao;
      const sign=p.reduce((s,[x,y],j)=>s+x*p[(j+1)%p.length][1]-y*p[(j+1)%p.length][0],0)>0?1:-1;
      for(let i=0;i<p.length;i++){
        const [x,y]=p[i],[u,v]=p[(i+1)%p.length],w=hypot(u-x,v-y);
        const b=frame(t.x+(x+u)/2,W(t.y)+(y+v)/2,Math.atan2(sign*(v-y),sign*(u-x)));
        if(w>1.2)front(b,w,t.z0+.04,t.z-.01,'the-nest',t.z0===0?3.6:3.3,i);
        if(w>4 && (t.z>=83||Math.abs(t.z-53.7)<.2)){
          b(0,-.25,t.z,w+.4,1,.67,milk);
          if(i%2===0)screen(b,w,t.z,t.z+2.6,Math.ceil(w/3),.24,.4,cream);
        }
      }
    }
    function project(d,items) {
      const k=d.id,b=frame(d.tam[0],W(d.tam[1]),rad(d.xoay));
      if(k==='the-nest'){
        items.forEach(nest);
        const east=items.find(t=>t.z>82);
        if(east){
          const g=frame(east.x,W(east.y),rad(11.5));
          g(0,0,east.z,24,5,.58,bronze);
          g(0,-6,east.z,26,6,.73,bronze);
          for(const side of [-1,1]){
            const crown=g.child(28*side,12);
            for(let j=-2;j<=2;j++){
              const h=5.8-j*j*.66;
              crown(j*3,0,east.z,1.18,8,h,milk);
              crown(j*3,0,east.z+h,3,9,.57,cream);
            }
          }
          g.line(8,-39,-20,10,0,.22,2.4);
          g.garden(0,-21,.18,34,3);
          g(-8,-22,5.4,23,6,.55,sand);
          for(const u of [-16,0])g(u,-24,.05,.62,.62,5.4,cream);
        }
        return;
      }
      if(d.day||d.nhaThap){
        for(const t of items)house(atBox(t),t.w,t.h,t.z,k,t.index);
        for(const [x,y,w,a] of d.day||[]){
          const row=frame(x,W(y),rad(a));row(0,-8,.06,w,2,.1,stone);
          row.line(Math.floor(w/14),-w/2+6,-9,14,0,.1,2.1);
        }
        return;
      }
      items.forEach((t,i)=>{
        const f=atBox(t),{w,h,z0,z}=t;
        if(!z0&&z<18){
          sides(f,w,h,(g,len)=>{
            g(0,-.16,.3,len,.38,z-.35,ink,z/3);
            screen(g,len,.18,z,Math.ceil(len/5),.58,1.4,tones[k][0]);
            lintels(g,len,.6,z,z/3,tones[k][0],1.28,.41);
            g(0,-.6,z-.25,len+1.3,1.5,.38,cream);
          });
          f(0,0,z+.01,w-.3,h-.3,.08,stone);
          f.line(Math.floor(w/9),-w/2+5,-h/2-5,9,0,.13,2.6);
          return;
        }
        const floors=k==='sora-3'?39:k==='the-ten'||k==='orchard-collection'?10:24;
        const btm=z0||.06, step=(z-btm)/(floors-Math.round(btm/3.7));
        sides(f,w,h,(g,len,s)=>{
          front(g,len,btm,z,k,step,s+i);
          if(k.startsWith('orchard')||k==='sora-3'){
            for(const x of [-1,1])g(x*(len/2-1.3),-.7,btm,1.3,1.48,z-btm+1.3,tones[k][1]);
            g(0,-.83,z-2,len,1.82,1.05,tones[k][1]);
            if(k==='orchard-hill')g(0,-.74,z*.53,len,1.7,1.14,cream);
          }
        });
        f(0,0,z,w+.5,h+.6,.5,milk);
        f(0,0,z+.52,w-1,h-1,.15,stone);
        f(0,0,z+.7,w*.42,h*.46,2.34,cream);
        if(k==='sora-1'||k==='sora-2'){
          for(let j=0;j<9;j++)f(0,0,z+.73+j*.32,w+2-j*1.48,h+2-j*1.47,.34,j?zinc:milk);
          for(let j=-1;j<=1;j++)f(j*w*.16,0,z+3.7,w*.14,2.42,.85,milk);
        }
        if(k==='sora-3'){
          sides(f,w,h,(s,len)=>{s(0,-.22,z+2.7,len+.65,1.18,.87,cream);screen(s,len,z,z+2.75,6,.47,.84,stone)});
        }
        if(k==='the-ten'||k==='the-glory')f.garden(0,h*.28,z+.68,w*.7,1.2);
      });
      if(k==='the-glory'){
        b.pool(0,-7,11.12,45,23);b.pool(-22,9,11.12,10,7);
        for(let j=0;j<20;j++){
          const a=j*pi/10;
          b(21*cos(a),-7+11*sin(a),11.58,5.83,.95,.18,milk,0,Math.atan2(11*cos(a),-21*sin(a)));
        }
        for(const side of [-1,1]){
          b.garden(side*30,-7,11.12,4,39);
          b.line(6,side*30,-21,0,6,11.8,2.8);
          for(let j=0;j<9;j++)b(side*25.9,-19+j*3.5,11.18,3.38,1.45,.26,cream);
        }
        b.garden(0,-29,11.12,64,6);
        b.line(8,-28,-29,8,0,11.6,2.3);
        for(let j=0;j<8;j++)b(-18+j*5,-7+6*sin(j*.53),11.59,5.6,2.9,.25,bronze2,0,.47*cos(j*.53));
      }else if(k==='the-ten'){
        b.pool(-34,-3,4.1,23,8);b.garden(38,-4,4.1,29,24);
        for(const side of [-1,1]){
          b.garden(side*37,-28,4.1,47,5.3);
          b.line(9,side*37-21,-28,5,0,4.8,2.25);
          b.garden(side*37,9,4.11,40,2.5);
          b.line(6,side*37-18,9,7,0,4.8,2.2);
        }
        b.garden(-54,-1,4.1,4,26);
        b.line(6,22,-14,6,0,4.6,2.4);b.line(7,-44,-18,6,0,4.4,2.2);
      }else if(k==='sora-1'||k==='sora-2'){
        const g=atBox(items[0]);g.pool(k==='sora-1'?-20:-14,-9,11.13,18,7);
        g.garden(16,-13,11.14,23,4);g.line(4,10,-13,5,0,11.69,1.8);
      }else if(k.startsWith('orchard')&&k!=='orchard-collection'){
        const y=-items[0].h/2+6;b.pool(0,y,10.13,24,5);b.line(4,-34,y,5,0,10.13,1.9);
      }
    }
    function office(t,which,i) {
      const b=atBox(t),{w,h,z0,z}=t;
      const admin=which==='hanh-chinh',becamex=which==='becamex',base=z0===0;
      const shell=admin?cream:becamex?milk:zinc;
      const pane=admin?[.07,.16,.22]:becamex?[.04,.35,.54]:[.07,.14,.17];
      const levels=base?3:admin?18:becamex?17:i===1?26:12;
      const step=(z-z0)/levels;
      if(admin&&i===4){
        b(0,0,z,w+2,h+2,.62,milk);
        for(let j=0;j<6;j++)b(0,0,z0+.6+j*1.1,w+.5,h+.5,.49,j%2?sand:cream);
        for(const x of [-42,0,42])b(x,0,z+.65,22,17,1.2,stone);
        return;
      }
      if(!admin&&z0>75){
        b(0,0,z,w,h,.5,slate);
        for(const x of [-w*.25,w*.25])b(x,0,z+.55,w*.33,h*.5,1.36,zinc);
        return;
      }
      sides(b,w,h,(s,len,j)=>{
        s(0,-.15,z0,len,.37,z-z0,pane,step);
        if(base) {
          lintels(s,len,.6,z,step,shell,1.02,.58);
          screen(s,len,.21,z,Math.round(len/(admin?5:7)),admin?1.6:.68,1.38,shell);
          if(!admin&&!becamex)for(let m=0;m<9;m++)s(0,-.53,5+m*1.24,len,1,.38,cream);
          return;
        }
        if(admin) {
          if(i!==3){
            screen(s,len,z0,z,Math.round(len/7.3),1.55,2.02,milk);
            for(const sign of [-1,1])s(sign*(len/2-.7),-.6,z0,2.62,1.8,z-z0,cream);
          } else lintels(s,len,z0,z,step*2,slate,.57,.54);
          s(0,-.8,z-2.1,len+2,2.4,1.9,cream);
        }else if(becamex){
          if(j%2===0)screen(s,len,z0,z+3,5,1.52,1.99,milk);
          else screen(s,len,z0,z,7,.21,.64,slate);
          lintels(s,len,z0,z,step,slate,.56,.38);
          s(0,-.6,z-1.28,len+1,1.45,1.62,cream);
          if(j===3){s(0,-.97,z+1.15,22,.34,1.03,[.8,.14,.12]);}
        }else{
          // Two offset glazed volumes. Alternating modules distinguish the vertical fins.
          const count=Math.round(len/3.7);
          for(let m=0;m<=count;m++){
            const unit=m%3===1?1.11:.52;
            s((m/count-.5)*len,-unit*.5,z0,m%3?.19:.46,unit+.17,z-z0,m%3?slate:zinc);
          }
          for(let m=1;m<=levels;m++){
            const y=z0+step*m;
            s(0,-.29,y-.29,len+.28,.75,m%4===0?.47:.14,m%4===0?zinc:slate);
            if(m%3===1)s(-len*.25+len*.25*(m%4),-.55,y-1.6,len*.19,.16,1.27,wall);
          }
          s(0,-.26,z-1.4,len+.85,.9,1.37,dark);
        }
        fine(()=>lintels(s,len,z0,z,step,admin?slate:dark,.43,.16));
      });
      if(base){
        b(0,0,z,w+.9,h+.9,.45,cream);
        const ent=admin?b:becamex?b.child(0,0,-pi/2):b.child(0,0,pi/2);
        const v=admin?h/2:w/2;
        ent(0,-v-3.5,6,24,8,.62,milk);
        for(const s of [-1,1])ent(s*10,-v-6,0,.71,.71,6,stone);
        for(let j=0;j<4;j++)ent(0,-v-4,1-j*.22,25+j,8+j*2,.23,stone);
        for(const s of [-1,1])ent.line(5,s*16,-v-4,3*s,0,.08,2.31);
      }
    }
    function landmark(d,items) {
      const k=d.id,at=(x,y,a)=>frame(x,W(y),rad(a));
      if(['wtc','becamex','hanh-chinh'].includes(k)){
        items.forEach((t,i)=>office(t,k,i));
        if(k==='hanh-chinh'){
          const b=at(...d.tam,-56.9);
          for(const s of [-1,1]){
            b.garden(s*54,-75,.15,19,36);
            b.garden(s*24,-75,.15,26,34);
            b.line(10,s*65,-41,0,-8,.2,3.5);
          }
          b(0,-86,.13,14,90,.07,cream);
          for(let j=0;j<12;j++)b(0,-41-j*7,.21,14,.38,.07,stone);
        }
        return;
      }
      if(k==='expo'){
        for(const t of items){
          const b=atBox(t);
          if(t.w<80)continue;
          for(let j=0;j<9;j++)for(let m=0;m<3;m++){
            b((j-4)*12,(m-1)*19,15.05,11.5,18.1,.19,slate);
            fine(()=>{for(let n=0;n<5;n++)b((j-4)*12-5+n*2.45,(m-1)*19,15.25,.09,18,.06,zinc)});
          }
          sides(b,t.w,t.h,(s,w)=>{
            s(0,-.4,12,w+1,.9,2,milk);
            s(0,-.25,1,w,.53,9,wall,4.5);
            screen(s,w,0,12,Math.round(w/7),1,.88,white);
          });
        }
        return;
      }
      if(k==='aeon-sora'){
        const b=at(...d.tam,-35.2);
        b(-5,0,11.05,118,96,.75,white);
        b(-39,-46,6,17,.88,4.14,magenta);
        // Các dải mái tôn, khe kỹ thuật và diềm của sảnh lớn.
        for(let j=0;j<20;j++)b(-54+j*1.55,6,14.06,.09,62,.16,zinc);
        for(let j=0;j<33;j++)b(-19+j*2.04,19,16.06,.12,28,.14,zinc);
        for(let j=0;j<3;j++){
          b(-44+j*5,26,14.22,3.4,9,1.17,stone);
          b(-44+j*5,26,15.43,2.8,7,.13,slate);
        }
        for(let j=0;j<16;j++)b(-75.3,-41+j*3.48,12.82,9,.12,.17,zinc);
        b(-76.8,-15,10.46,.54,57,1.49,bronze);
        b(-77.18,-16,8.39,.47,15,3.8,magenta);
        for(let j=0;j<16;j++)b(31,-47.4+j*2.6,19.05,42,.18,.16,zinc);
        sides(b.child(-4,1),110,87,(s,w,j)=>{
          s(0,-.42,0,w,.96,11,j===0||j===3?glass:stone,5.45);
          screen(s,w,0,11,Math.round(w/6),.44,1.27,milk);
          s(0,-.85,5.2,w,1.9,.38,zinc);
        });
        const entry=b.child(-59,-15,-pi/2);
        entry(0,-5,11.87,57,25,.92,white);
        entry(-2,-4,.14,56,18,.15,cream);
        for(const u of [-24,0,24])entry(u,-15,.14,.7,.7,11.82,white);
        entry(-13,-1,7.4,13,.45,2.82,magenta);
        for(let j=0;j<13;j++)entry(-28+j*4.66,-4,.21,.31,.42,11.6,milk);
        entry(0,-6,11.28,58,23,.54,slate);
        entry(0,-17,11.94,58,1.22,.84,milk);
        entry(12,-17,11.88,17,.32,1.44,glass);
        for(const s of [-1,1])entry.line(6,s*20,-18,s*1.6,-5,.09,2.52);
        for(let j=0;j<8;j++){
          b(-93,-36+j*9,.15,28,4.8,.17,grass);
          b.line(5,-106,-36+j*9,6.4,0,.35,1.65);
        }
        for(let j=0;j<8;j++)b(21,5+j*2.7,16.2,21,1.9,.21,zinc);
        return;
      }
      if(k==='aeon-canary'){
        for(const t of items){
          const b=atBox(t);
          b(0,0,18.04,t.w,t.h,.21,stone);
          sides(b,t.w,t.h,(s,w)=>{
            s(0,-.18,16.26,w,.46,1.9,milk);
            s(0,-.19,5.1,w,.5,.71,cream);
            s(0,-.19,11.7,w,.5,.71,cream);
          });
        }
        const b=at(...d.tam,12.4);
        for(const [x,y,w] of [[-31,66,17],[-22,-64,47],[6,-171,48]]) {
          b(x,y,0,w,19,19.46,cream);
          b(x,y,15.4,w+1,20,3.8,bronze);
          b(x-w*.5-.16,y,12,.5,13,4,magenta);
          b(x-w*.5-.41,y,0,.88,18,10,glass,4.98);
        }
        for(let j=0;j<5;j++)for(let m=0;m<2;m++){
          b(-68+m*21,36+j*16,3.6,20,14.8,.23,zinc);
          b(-68+m*21,36+j*16,.1,.42,.42,3.5,stone);
        }
        for(let j=0;j<45;j++)b(-6,-175+j*6.4,18.31,21,.16,.06,white);
        for(let j=0;j<40;j++){
          const a=j*pi/80;
          b(-4-21*cos(a),64+24*sin(a),.3,2.1,.4,15,glass,5,pi/2-a);
          b(-4-21*cos(a),64+24*sin(a),15.3,2.1,.9,1.02,milk,0,pi/2-a);
        }
        for(let j=0;j<17;j++) {
          const entry=b.child(-34,-145+j*7.2);
          entry(0,0,0,.63,.62,16.5,cream);
          entry(.1,0,6.7,.78,6.93,4.31,glass,4.3);
        }
        b(-9,-193,14.6,52,20,3.8,stone);
        b(-35.2,-193,13.4,.44,17,4.4,magenta);
        for(let j=0;j<10;j++)b(-4,-105+j*18,18.43,14,2.9,.63,zinc);
        b.line(25,-82,100,0,-11,.1,3.3);
      }
    }

    function station() {
      const [x,y]=metro.vongXoay.tam,b=frame(x,W(y),0);
      const axis=rad(metro.ga.find(g=>g.loai==='trung-tam').xoay);
      const railAxis=b.child(0,0,axis),z=metro.catNgang.caoRay;
      for(const delta of [-3.1,-1.7,1.7,3.1])railAxis(0,delta,z+.07,454,.16,.16,slate);
      for(const s of [-1,1])railAxis(0,5.31*s,z,448,.24,.86,stone);
      for(let j=0;j<96;j++){
        const a=j*pi/48;
        const f=b.child(0,0,a);
        f(41.66,0,30.73,.59,2.84,.34,[.57,.54,.83]);
        if(j%3===0)f(35.77,0,7,.63,.48,22,cream);
        for(const r of [150,166])f(r,0,.14,.16,2.8,.03,cream);
      }
      // Paired staircases at the station and the metal hoops on the passenger bridge.
      for(const side of [-1,1]){
        const g=b.child(0,0,axis+side*pi/2);
        for(let j=0;j<26;j++)g(40+j*.53,8,.24, .58,5.9,(26-j)*.26,cream);
        g(45,-8,.28,7,5.5,7,glass,3.5);
        g(45,-8,7.25,8.3,6.8,.39,milk);
      }
      const c=b.child(0,0,Math.atan2(y-270,480-x));
      for(let r=47;r<140;r+=7){
        for(const s of [-1,1])c(r,4.96*s,9.27,.22,.32,2.7,milk);
        c(r,0,14.95,.22,2.7,.17,milk);
      }
    }
    const groups=new Map();
    for(const t of towers){
      const id=t.da||t.ct||t.zone;
      if(!groups.has(id))groups.set(id,[]);
      groups.get(id).push(t);
    }
    const chunks=[];
    function add(id,x,y,range,create){
      chunks.push({id,x,y:W(y),range,create});
    }
    for(const d of projects)add(d.id,...d.tam,d.day||d.nhaThap?600:720,()=>project(d,groups.get(d.id)||[]));
    for(const d of landmarks)add(d.id,...d.tam,d.id==='aeon-canary'?940:800,()=>landmark(d,groups.get(d.id)||[]));
    for(const id of ['g1','g2'])add(id,...sites[id].tam,745,()=>mekong(id));
    if(metro?.vongXoay)add('a1',...metro.vongXoay.tam,1050,station);
    if(art){
      const rows=art.day.map(r=>r.tam),lots=new Map(art.lo.map(l=>[l.ma,l]));
      for(let j=0;j<art.day.length;j+=6){
        const set=art.day.slice(j,j+6);
        add('ap-'+j,...set[0].tam,485,()=>{
         for(const r of set){
          const a=rad(r.xoay),[x,y]=r.tam;
          const facing=rows.reduce((s,[u,v])=>{
            const dx=u-x,dy=y-v,l=hypot(dx,dy);
            if(l<1||l>50)return s;
            return s+(-sin(a)*dx+cos(a)*dy)/(l*l);
          },0);
          for(const t of groups.get('artisan')||[]){
            if(t.z0!==0||!t.ap)continue;
            const lot=lots.get(t.ap);
            if(lot?.lo!==r.ten)continue;
            house(frame(t.x,W(t.y),a+(facing<0?pi:0)),t.w,t.h,t.z,'artisan',lot.so);
          }
         }
        });
      }
    }
    function draw(vp,eye,sun,night,C,focus,moving,low,bo) {
      stats.visible=stats.calls=0;
      if(C.dist>1750||low)return;
      let bound=false;
      const active=new Set();
      for(const ch of chunks){
        if(bo?.(ch.id))continue;
        const dist=hypot(C.tx-ch.x,C.ty-ch.y);
        const landmark=ch.id==='hanh-chinh'||ch.id==='wtc';
        if((dist>C.dist*.87+215 && !(landmark && dist<995))||dist>(landmark?1010:ch.range)||C.dist>ch.range*1.89)continue;
        if(focus && (ch.id==='g1'||ch.id==='g2') && focus!==ch.id)continue;
        if(moving && (C.dist>540||dist>C.dist*.54 || ch.id.startsWith('ap-')))continue;
        active.add(ch.id);
        if(!layers.has(ch.id)){
          if(moving)continue;
          layer=[[],[],[]];ch.create();
          layers.set(ch.id,layer.map((a,i)=>a.length?batch(a,i===2):null));layer=null;
        }
        if(!bound){
          gl.useProgram(program);gl.uniformMatrix4fv(uniforms.vp,false,vp);
          gl.uniform3fv(uniforms.eye,eye);gl.uniform3fv(uniforms.sun,sun);
          gl.uniform1f(uniforms.night,night);bound=true;
        }
        const parts=layers.get(ch.id);
        for(let i=0;i<parts.length;i++){
          const part=parts[i];
          if(!part || i===1&&(moving||C.dist>880||dist>420) || i===2&&moving)continue;
          gl.bindVertexArray(part.vao);gl.drawArraysInstanced(gl.TRIANGLES,0,part.verts,part.num);
          stats.visible+=part.num;stats.calls++;
        }
      }
      if(bound)gl.bindVertexArray(null);
      // Evict distant detail when browsing the entire city on a memory-limited device.
      if(!moving && stats.bytes>2600000)for(const [id,parts] of layers) {
        if(active.has(id))continue;
        for(const p of parts)if(p){
          gl.deleteVertexArray(p.vao);gl.deleteBuffer(p.buffer);
          stats.bytes-=48*p.num;stats.shapes-=p.num;
        }
        layers.delete(id);
        if(stats.bytes<1500000)break;
      }
    }
    return {draw,stats};
  }
  return {masses,renderer,edges};
})();
