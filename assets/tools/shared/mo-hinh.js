// Lớp mô hình kiến trúc dùng chung cho mọi sa bàn vùng.
// Nền vẫn là ảnh vệ tinh. Mỗi cụm công trình là một tệp .bin nén, dựng sẵn bằng scripts/mo-hinh/,
// chỉ tải khi máy ảnh tới gần. Dùng chung khung WebGL2, máy ảnh, mặt trời với showroom.
window.natMoHinh = (() => {
  'use strict';
  const MAU=[[1,1,1],[.72,.10,.08],[.93,.92,.88],[.10,.12,.15],[.08,.25,.52],[.86,.42,.08],[.45,.47,.48],[.78,.66,.42],[.16,.36,.27]];
  const vs=`#version 300 es
  precision highp float;
  layout(location=0) in vec3 p; layout(location=1) in vec2 ma; layout(location=2) in vec2 uv;
  layout(location=3) in vec3 ip; layout(location=4) in float ir; layout(location=5) in vec3 is; layout(location=6) in float ic;
  uniform mat4 vp,sm; uniform vec3 goc; uniform float ti,ti0; uniform vec4 vl[80];
  out vec3 w; out vec3 kh; out vec2 tc; out float ao; flat out vec4 v; flat out float cay;
  void main(){
    vec3 q=p*ti*is/256.; float c=cos(ir*1e-4),s=sin(ir*1e-4);
    vec3 o=ip*ti0; w=goc+o+vec3(c*q.x-s*q.y,s*q.x+c*q.y,q.z);
    kh=vec3(c*p.x-s*p.y,s*p.x+c*p.y,p.z)*ti; tc=uv; ao=ma.y/255.; v=vl[int(ma.x)];
    cay=fract(sin(dot(ip.xy,vec2(.129,.782)))*437.5);
    if(ic<16. && ic>.5 && v.r>.98 && v.w<.5) v.rgb=vl[63+int(ic)].rgb;
    gl_Position=vp*vec4(w,1.);
    gl_Position.z-=clamp(w.z,0.,.5)*2e-5*gl_Position.w; // tách các lớp lát sát đất, tránh chớp khi nhìn xa
  }`;
  const chung=`#version 300 es
  precision highp float; precision highp sampler2DShadow;
  in vec3 w; in vec3 kh; in vec2 tc; in float ao; flat in vec4 v; flat in float cay;
  uniform sampler2D atlas; uniform vec4 ca; uniform vec3 cb; uniform mediump sampler2DArray lop; uniform float lopM[24];
  // Lớp vật liệu riêng của cụm (nướng bằng Blender): 11 lặp theo mét, 12 ô kính theo uv, 13 lá cây, 14 nước có gạch, 15 vách kính lặp theo mét. Phần lẻ là số lớp.
  float soLop(){ return floor(fract(v.w)*100.+.5); }
  // Mặt cắt theo tầng: bỏ phần cao hơn cb.z trong khung (tâm ca.xy, hướng ca.zw, nửa cạnh cb.xy)
  void cat(){ if(cb.z>0. && w.z>cb.z){ vec2 q=w.xy-ca.xy; if(abs(dot(q,ca.zw))<cb.x && abs(dot(q,vec2(-ca.w,ca.z)))<cb.y)discard; } }`;
  const fsBong=chung+`out vec4 o; void main(){ cat(); if(v.w>1.5&&v.w<2.5&&texture(atlas,tc).a<.45)discard; if(v.w>12.9&&v.w<13.9&&texture(lop,vec3(tc,soLop())).a<.45)discard; o=vec4(1.); }`;
  const fs=chung+`
  uniform sampler2DShadow bong; uniform mat4 sm; uniform vec3 sun,eye; uniform float dem,coBong,nhat;
  out vec4 o;
  float h2(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
  float nn(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
  float toi(vec3 n){
    if(coBong<.5)return 1.;
    vec4 q=sm*vec4(w+n*.35,1.); vec3 c=q.xyz*.5+.5; if(any(lessThan(c,vec3(0.)))||any(greaterThan(c,vec3(1.))))return 1.;
    float t=0.,e=1./2048.; c.z-=.0007;
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)t+=texture(bong,vec3(c.xy+vec2(i,j)*e*1.1,c.z));
    return t/9.;
  }
  void main(){
    cat();
    vec3 n=normalize(cross(dFdx(w),dFdy(w))),mat=normalize(eye-w); if(dot(n,mat)<0.)n=-n;
    vec3 c=v.rgb; float k=v.w,a=1.,bongLoang=0.; vec3 phat=vec3(0.);
    float px=length(fwidth(w));
    bool laCay=(k>1.5&&k<2.5)||(k>12.9&&k<13.9);
    if(k>10.9){
      float L=soLop(); vec3 nl=normalize(cross(dFdx(kh),dFdy(kh))); float S=lopM[int(L)];
      vec2 q=abs(nl.z)>.7?kh.xy:vec2(dot(kh.xy,normalize(vec2(-nl.y,nl.x)+1e-5)),kh.z); q=vec2(q.x,-q.y)/S;
      if(k>11.9&&k<12.9||k>14.9){ vec4 t=texture(lop,vec3(k>14.9?q:tc,L)); float kinh=1.-smoothstep(.6,.9,t.a),s=h2(floor(w.xy*.23)+floor(w.z/3.5)*7.3),f=pow(1.-max(dot(n,mat),0.),3.); vec3 r=reflect(-mat,n),troi=mix(vec3(.34,.37,.36),vec3(.50,.64,.80),smoothstep(-.1,.6,r.z)); if(k>14.9) troi=mix(vec3(.30,.40,.46),troi,smoothstep(-.2,.4,r.z)); vec3 a0=t.rgb*t.rgb; if(k>14.9) a0=mix(a0,a0*vec3(.62,.86,1.05),kinh); c=mix(a0,mix(a0*1.05,troi,(k>14.9?.52:.13)+.5*f),kinh); phat=kinh*a0*(.30+dem*step(k>14.9?.12:.35,s)*vec3(2.6,1.9,1.1)); bongLoang=.5*kinh; }
      else if(k>13.9){ vec4 t=texture(lop,vec3(q+.012*vec2(nn(w.xy*2.),nn(w.yx*2.+5.)),L)); vec2 g=w.xy*1.4; n=normalize(vec3(nn(g)-.5,nn(g+7.)-.5,4.6)); vec3 r=reflect(-mat,n); float f=.06+.7*pow(1.-max(dot(n,mat),0.),4.); c=mix(t.rgb*t.rgb*c,vec3(.55,.72,.86),f)+.35*pow(max(dot(r,sun),0.),60.); bongLoang=.2; phat=c*(.12+dem*.6); }
      else if(k>12.9){ vec4 t=texture(lop,vec3(tc,L)); if(t.a<.42)discard; c*=t.rgb*t.rgb*(.80+.34*(cay-.5))*mix(vec3(1.10,.96,.86),vec3(.88,.98,.92),fract(cay*7.3)); n=normalize(vec3(kh.xy*2.2,max(.22,kh.z-.42)*1.6)+.35*n); }
      else { vec4 t=texture(lop,vec3(q,L)); if(t.a<.35)discard; c*=t.rgb*t.rgb*(px<1.5?.94+.1*nn(w.xy*.35+w.z*.3):.99); if(S>19.)c*=.84+.32*nn(w.xy*.007); }
    }
    else if(k>9.5){ vec4 t=texture(atlas,tc); if(t.a<.01)discard; c=t.rgb*t.rgb; a=t.a; } // ảnh nền nướng sẵn bằng Blender
    else if(k>8.5){ vec4 t=texture(atlas,tc); if(t.a<.4)discard; c=t.rgb*t.rgb; phat=c*1.1; }
    else if(k>7.5){ // cửa sổ: phản chiếu trời, rèm, đèn đêm
      float s=h2(floor(w.xy*.61)+floor(w.z/3.6)*7.3); float f=pow(1.-max(dot(n,mat),0.),3.);
      vec3 r=reflect(-mat,n); vec3 troi=mix(vec3(.30,.33,.34),vec3(.48,.62,.78),smoothstep(-.1,.6,r.z));
      c=mix(c*(.65+.7*s),troi,.16+.5*f); bongLoang=.5; phat=dem*step(.52,s)*vec3(1.15,.72,.34)*(.4+.6*s);
    }
    else if(k>6.5){ c*=.82+.3*smoothstep(.12,.2,abs(fract(dot(w.xy,vec2(1.7,1.1)))-.5))*step(px,.6)+.1*nn(w.xy*3.); if(v.r>.8&&v.b>.9)phat=vec3(.35); }
    else if(k>5.5){ c*=.62+.5*nn(w.xy*.9)+.32*nn(w.xy*5.+w.z*4.); n=normalize(n+.35*(vec3(nn(w.xy*6.),nn(w.yx*6.+9.),.5)-.5)); }
    else if(k>4.5){ vec3 t=texture(atlas,tc).rgb; c=v.r>.98&&v.b>.98?t*t:c; phat=c*(.22+dem*1.3); }
    else if(k>3.5){ vec2 g=abs(fract(w.xy/vec2(1.2,.6)+vec2(.5*mod(floor(w.y/.6),2.),0.))-.5); float r=smoothstep(.5,.47,max(g.x,g.y*1.0)); c*=mix(1.,.86+.14*r,step(px,.35))*(.9+.16*h2(floor(w.xy/vec2(2.4,1.2))))*(.93+.12*nn(w.xy*.18)); }
    else if(k>2.5){ vec2 q=w.xy*1.4; n=normalize(vec3(nn(q)-.5,nn(q+7.)-.5,3.6)); vec3 r=reflect(-mat,n); float f=.08+.8*pow(1.-max(dot(n,mat),0.),4.); c=mix(c,vec3(.55,.70,.85),f)+.35*pow(max(dot(r,sun),0.),60.); bongLoang=.2; phat=c*dem*.35; }
    else if(k>1.5){ vec4 t=texture(atlas,tc); if(t.a<.42)discard; vec3 L=t.rgb*t.rgb; c=L*(.80+.34*(cay-.5))*mix(vec3(.86,1.,.86),vec3(1.12,.98,.70),cay*.7); n=normalize(vec3(kh.xy*2.2,max(.25,kh.z-.42)*1.5)+.25*n); }
    else if(k>.5){ vec3 r=reflect(-mat,n); vec3 troi=mix(vec3(.34,.36,.36),vec3(.55,.68,.82),smoothstep(-.1,.7,r.z)); c=mix(c,troi,.25+.45*pow(1.-max(dot(n,mat),0.),3.)); bongLoang=.6; }
    else c*=.95+.08*nn(w.xy*.8+w.z*.7);
    if(k<1.5 && v.b>.38 && v.b>v.g*2.2){ phat+=c*dem*.9; } // lam tím ga S1 sáng nhẹ ban đêm
    float d=max(dot(n,sun),0.); if(laCay)d=.25+.75*max(dot(n,sun)*.7+.3,0.);
    float t=d>0.?toi(n):0.; if(laCay)t=.35+.65*t;
    vec3 am=mix(vec3(.25,.215,.18),vec3(.36,.43,.55),n.z*.5+.5)*ao;
    vec3 L=am*.95+vec3(1.30,1.17,.96)*d*t*(.55+.45*ao);
    L=mix(L,vec3(.085,.10,.17)*(1.+n.z)*ao+vec3(.10,.07,.04),dem);
    vec3 H=normalize(sun+mat); c=c*L+phat+(1.-dem)*bongLoang*t*pow(max(dot(n,H),0.),90.)*vec3(1.,.9,.7);
    c=c*(1.+c*.10)/(1.+c*.62); c=pow(clamp(c*1.12,0.,1.),vec3(1./2.2));
    o=vec4(c,a*nhat);
  }`;
  const doc=async url=>{
    const r=await fetch(url); if(!r.ok)throw Error(url+' '+r.status);
    let b=await r.arrayBuffer(); const u=new Uint8Array(b,0,2);
    if(u[0]===31&&u[1]===139)b=await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
    return b;
  };
  // Bầu trời ban ngày và ban đêm, vẽ sau cùng ở độ sâu xa nhất. Chỉ phủ phần không có ảnh vệ tinh.
  function troi(gl,mk){
    const p=mk(`#version 300 es
      uniform mat4 inv;out vec3 r;void main(){vec2 q=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);vec4 a=inv*vec4(q,1.,1.),b=inv*vec4(q,-1.,1.);r=a.xyz/a.w-b.xyz/b.w;gl_Position=vec4(q,1.,1.);}`,`#version 300 es
      precision highp float;in vec3 r;uniform vec3 mu;uniform float dem;uniform vec3 sun;out vec4 o;
      float h(vec2 q){return fract(sin(dot(q,vec2(12.98,78.23)))*43758.5);} float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
      void main(){vec3 d=normalize(r);float z=max(d.z,0.);vec3 c=mix(mu,vec3(.30,.52,.80),smoothstep(0.,.42,z));
        vec2 q=d.xy/(z+.09)*1.1;float m=n(q)*.55+n(q*2.3)*.28+n(q*5.1)*.17;c=mix(c,vec3(.97,.97,.96),smoothstep(.52,.86,m)*smoothstep(.015,.16,z)*.62);
        c+=vec3(.5,.42,.28)*pow(max(dot(d,sun),0.),40.)*.5;
        o=vec4(mix(c,mix(mu,vec3(.03,.045,.09),smoothstep(0.,.3,z)),dem),1.);}`), v=gl.createVertexArray();
    const u=n=>gl.getUniformLocation(p,n),I=u('inv'),M=u('mu'),D=u('dem'),S=u('sun');
    return (inv,mu,dem,sun)=>{gl.useProgram(p);gl.bindVertexArray(v);gl.uniformMatrix4fv(I,false,inv);gl.uniform3fv(M,mu);gl.uniform1f(D,dem);gl.uniform3fv(S,sun);gl.depthMask(false);gl.drawArrays(gl.TRIANGLES,0,3);gl.depthMask(true);gl.bindVertexArray(null);};
  }
  const nghich=m=>{const r=new Float32Array(16),a=[];for(let i=0;i<4;i++)a.push([m[i],m[4+i],m[8+i],m[12+i],...[0,1,2,3].map(j=>+(i===j))]);
    for(let i=0;i<4;i++){let k=i;for(let j=i+1;j<4;j++)if(Math.abs(a[j][i])>Math.abs(a[k][i]))k=j;[a[i],a[k]]=[a[k],a[i]];const d=a[i][i];for(let j=0;j<8;j++)a[i][j]/=d;for(let q=0;q<4;q++)if(q!==i){const f=a[q][i];for(let j=0;j<8;j++)a[q][j]-=f*a[i][j];}}
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)r[j*4+i]=a[i][4+j];return r;};
  function tao({gl,W,mk,cum,duong,rev='',invalidate}){
    if(!window.DecompressionStream)return null;
    const ds=cum.map(c=>({...c,x:c.tam[0],y:W(c.tam[1]),st:0})); let P,Pb,U={},Ub={},atlas,sm,fb,tex,lop0,khoa='',hoat=[],bongCum=[],cat=null;
    const catDung=c=>cat&&(cat.da?c.da?.includes(cat.da):c.zone?.includes(cat.zone))?cat:null;
    const N=2048;
    function chuanBi(){
      P=mk(vs,fs);Pb=mk(vs,fsBong); for(const n of['vp','sm','goc','ti','ti0','vl','atlas','bong','sun','eye','dem','coBong','nhat','ca','cb','lop','lopM']){U[n]=gl.getUniformLocation(P,n);Ub[n]=gl.getUniformLocation(Pb,n);}
      lop0=gl.createTexture();gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D_ARRAY,lop0);gl.texImage3D(gl.TEXTURE_2D_ARRAY,0,gl.RGBA,1,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([200,200,200,255]));gl.texParameteri(gl.TEXTURE_2D_ARRAY,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
      atlas=gl.createTexture(); gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,atlas); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([120,140,70,255]));
      const im=new Image(); im.onload=()=>{gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,atlas);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);khoa='';invalidate();}; im.src=duong+'vat-lieu.webp'+rev;
      tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,N,N,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);
      for(const [a,b] of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]])gl.texParameteri(gl.TEXTURE_2D,a,b);
      fb=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,tex,0);gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
    }
    async function nap(c){
      c.st=1;
      try{
        const b=await doc(duong+c.tep+rev),dv=new DataView(b),hl=dv.getUint32(4,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,8,hl))),o=8+hl;
        if(gl.isContextLost())return;
        if(h.anh)napAnh(c,h.anh);
        if(h.lop){c.lop=await napLop(h.lop.tep,h.lop.met.length);c.met=new Float32Array(24).fill(1);c.met.set(h.lop.met);if(gl.isContextLost())return;}
        c.goc=c.dat?[c.dat[0],c.dat[1],0]:[h.tam[0],h.tam[1],0];c.ti=h.ti; const M=new Float32Array(320); h.vl.slice(0,64).forEach((m,i)=>M.set(m,i*4)); MAU.forEach((m,i)=>M.set([...m,0],(63+i)*4)); c.vl=M;
        c.phan=h.phan.map(p=>{
          const vao=gl.createVertexArray();gl.bindVertexArray(vao);
          const buf=(k,off,n)=>{const q=gl.createBuffer();gl.bindBuffer(k,q);gl.bufferData(k,new Uint8Array(b,o+off,n),gl.STATIC_DRAW);};
          buf(gl.ARRAY_BUFFER,p.v,p.nv*12);
          gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,3,gl.SHORT,false,12,0);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,2,gl.UNSIGNED_BYTE,false,12,6);gl.enableVertexAttribArray(2);gl.vertexAttribPointer(2,2,gl.SHORT,true,12,8);
          buf(gl.ELEMENT_ARRAY_BUFFER,p.i,p.ni*p.w);
          if(p.nt){buf(gl.ARRAY_BUFFER,p.t,p.nt*16);
            [[3,3,0],[4,1,6],[5,3,8],[6,1,14]].forEach(([i,n,f])=>{gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.SHORT,false,16,f);gl.vertexAttribDivisor(i,1);});}
          gl.bindVertexArray(null); return {...p,vao,kieu:p.w===4?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT};
        });
        c.tg=h.phan.reduce((s,p)=>s+p.ni/3*(p.nt||1),0);c.st=2;khoa='';invalidate();
      }catch(e){c.st=3;console.warn('Mô hình',c.id,e.message);}
    }
    // Bộ lớp vật liệu: ảnh xếp dọc, mỗi ô vuông là một lớp. Các cụm cùng tệp dùng chung một texture. Điện thoại dùng nửa cỡ.
    const khoLop={};
    function napLop(tep,so){
      return khoLop[tep]||=(async()=>{
        const r=await fetch(duong+tep+rev);if(!r.ok)throw Error(tep+' '+r.status);
        const im=await createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'}),nho=matchMedia('(pointer:coarse)').matches||innerWidth<820,a=im.width,n=nho?a>>1:a;
        const t=gl.createTexture(),A=gl.TEXTURE_2D_ARRAY,manh=[];for(let i=0;i<so;i++)manh.push(await createImageBitmap(im,0,i*a,a,a,{premultiplyAlpha:'none',colorSpaceConversion:'none',resizeWidth:n,resizeHeight:n,resizeQuality:'medium'}));im.close();
        gl.activeTexture(gl.TEXTURE2);gl.bindTexture(A,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texStorage3D(A,Math.log2(n)+1,gl.RGBA8,n,n,so);
        manh.forEach((m,i)=>{gl.texSubImage3D(A,0,0,0,i,n,n,1,gl.RGBA,gl.UNSIGNED_BYTE,m);m.close();});gl.generateMipmap(A);
        const x=gl.getExtension('EXT_texture_filter_anisotropic');if(x)gl.texParameterf(A,x.TEXTURE_MAX_ANISOTROPY_EXT,nho?4:8);
        gl.texParameteri(A,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(A,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.activeTexture(gl.TEXTURE0);return t;
      })().catch(e=>{delete khoLop[tep];throw e;});
    }
    const MET1=new Float32Array(24).fill(1);
    // Ảnh nền của cụm: cỏ, lối đi, quảng trường gộp thành một mặt duy nhất, không ghi độ sâu. Điện thoại dùng nửa cỡ.
    async function napAnh(c,tep){
      try{
        const r=await fetch(duong+tep+rev);if(!r.ok)throw Error(r.status);
        const b=await r.blob(),nho=matchMedia('(pointer:coarse)').matches||innerWidth<820; let im=await createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'});
        if(nho){const n=await createImageBitmap(im,{premultiplyAlpha:'none',resizeWidth:im.width>>1,resizeHeight:im.height>>1,resizeQuality:'medium'}).catch(()=>null);if(n){im.close();im=n;}}
        if(gl.isContextLost())return;
        const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
        gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);im.close();gl.generateMipmap(gl.TEXTURE_2D);
        const x=gl.getExtension('EXT_texture_filter_anisotropic');if(x)gl.texParameteri(gl.TEXTURE_2D,x.TEXTURE_MAX_ANISOTROPY_EXT,nho?4:8);
        for(const [k,v] of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);
        c.anh=t;invalidate();
      }catch(e){console.warn('Ảnh nền',tep,e.message);}
    }
    function veNen(list,ro=1){
      const co=list.filter(c=>c.anh||c.phan.some(p=>p.nen));if(!co.length)return;
      if(co.some(c=>c.keo))co.sort((a,b)=>b.R-a.R); // nền toàn khu vẽ trước, nền chi tiết đè lên
      gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);gl.activeTexture(gl.TEXTURE0);
      for(const c of co){const a=c.keo?ro:1;if(a<.01)continue;gl.uniform1f(U.nhat,a);gl.bindTexture(gl.TEXTURE_2D,c.anh||atlas);ve(U,[c],true,false,true,true);}
      gl.depthMask(true);gl.disable(gl.BLEND);gl.bindTexture(gl.TEXTURE_2D,atlas);
    }
    function ve(u,list,gan,trong,vua=true,nen=false){
      for(const c of list){
        const k=catDung(c); if(k)gl.uniform4f(u.ca,k.x,k.y,Math.cos(k.rot),Math.sin(k.rot)); gl.uniform3f(u.cb,k?k.w/2:0,k?k.h/2:0,k?k.z:-1);
        gl.uniform3fv(u.goc,c.goc);gl.uniform1f(u.ti0,c.ti);gl.uniform4fv(u.vl,c.vl);
        gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D_ARRAY,c.lop||lop0);gl.activeTexture(gl.TEXTURE0);gl.uniform1i(u.lop,2);gl.uniform1fv(u.lopM,c.met||MET1);
        for(const p of c.phan){
          if(!!p.nen!==nen || !!p.trong!==trong || p.nho&&!gan || p.vua&&!vua)continue;
          gl.bindVertexArray(p.vao);gl.uniform1f(u.ti,p.ti);
          if(p.nt)gl.drawElementsInstanced(gl.TRIANGLES,p.ni,p.kieu,0,p.nt);
          else{gl.vertexAttrib3f(3,0,0,0);gl.vertexAttrib1f(4,0);gl.vertexAttrib3f(5,256,256,256);gl.vertexAttrib1f(6,128);gl.drawElements(gl.TRIANGLES,p.ni,p.kieu,0);}
        }
      }
    }
    function veBong(list,sun){
      // Khung bóng ôm các cụm đang hiện, trục nhìn theo tia nắng.
      const x0=Math.min(...list.map(c=>c.x-c.R)),x1=Math.max(...list.map(c=>c.x+c.R)),y0=Math.min(...list.map(c=>c.y-c.R)),y1=Math.max(...list.map(c=>c.y+c.R));
      const m=[(x0+x1)/2,(y0+y1)/2,40],R=Math.hypot(x1-x0,y1-y0)/2+20,f=sun,l=Math.hypot(f[0],f[1])||1,r=[-f[1]/l,f[0]/l,0],u=[f[1]*r[2]-f[2]*r[1],f[2]*r[0]-f[0]*r[2],f[0]*r[1]-f[1]*r[0]],d=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],D=R+140;
      sm=new Float32Array([r[0]/R,u[0]/R,-f[0]/D,0,r[1]/R,u[1]/R,-f[1]/D,0,r[2]/R,u[2]/R,-f[2]/D,0,-d(r,m)/R,-d(u,m)/R,d(f,m)/D,1]);
      const cu=gl.getParameter(gl.VIEWPORT);
      gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,N,N);gl.enable(gl.DEPTH_TEST);gl.depthMask(true);gl.clear(gl.DEPTH_BUFFER_BIT);
      gl.useProgram(Pb);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,atlas);gl.uniform1i(Ub.atlas,0);gl.uniformMatrix4fv(Ub.vp,false,sm);
      gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1.5,3);ve(Ub,list,false,false,false);gl.disable(gl.POLYGON_OFFSET_FILL);
      gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(...cu);
    }
    return {
      // Danh sách phần khối cũ cần ẩn vì mô hình chi tiết đã sẵn sàng
      hien(C,cho){
        hoat=[]; if(!cho)return hoat;
        // Gần tâm nhìn trước. Giới hạn số cụm và số tam giác để máy nhỏ không phải vẽ cả vùng cùng lúc.
        const nho=matchMedia('(pointer:coarse)').matches||innerWidth<820,tran=nho?window.SB_VUNG?.tranNho||window.SB_DA?.tranNho||6e5:16e5,gan=[]; let tg=0;
        for(const c of ds){
          const d=Math.hypot(C.tx-c.x,C.ty-c.y);
          if(d>C.dist*(window.SB_DA?.nhaMau?4:1.1)+c.R+120 || C.dist>c.xa)continue;
          gan.push([Math.max(0,d-c.R)+d*.01,c]);
        }
        gan.sort((p,q)=>p[0]-q[0]);
        // Cụm rất nhẹ (cầu) vẽ trước, không chiếm suất của điện thoại.
        const nhe=gan.filter(g=>g[1].nhe), chon=gan.filter(g=>!g[1].nhe); if(nho)chon.length=Math.min(chon.length,window.SB_DA?.cumNho||4);
        for(const [,c] of [...nhe,...chon]){
          if(c.st===0){if(!P)chuanBi();nap(c);}
          if(c.st!==2)continue;
          tg+=c.tg; if(hoat.length&&tg>tran)break;
          hoat.push(c);
        }
        // Bóng đổ chỉ tính cho các cụm quanh tâm nhìn, để bóng vẫn nét khi vùng có nhiều cụm.
        bongCum=hoat.filter((c,i)=>!c.khongBong&&(!i||Math.hypot(C.tx-c.x,C.ty-c.y)-c.R<Math.max(120,Math.min(C.dist*.7,520))));
        return hoat;
      },
      catTang(c){cat=c;},
      xong:id=>hoat.some(c=>c.id===id),
      draw(vp,eye,sun,dem,C,nhe,nenRo=1){
        if(!hoat.length)return;
        const s=[...sun];if(s[2]<.2)s[2]=.2;const q=Math.hypot(...s);s.forEach((v,i)=>s[i]=v/q);
        const k=bongCum.map(c=>c.id).join()+s.map(v=>v.toFixed(2))+(cat?[cat.da||cat.zone,cat.z,cat.x]:''); if(bongCum.length && k!==khoa && dem<.95 && (!nhe||!khoa)){veBong(bongCum,s);khoa=k;}
        gl.useProgram(P);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tex);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,atlas);
        gl.uniform1i(U.atlas,0);gl.uniform1i(U.bong,1);gl.uniformMatrix4fv(U.vp,false,vp);gl.uniform3fv(U.eye,eye);gl.uniform3fv(U.sun,s);gl.uniform1f(U.dem,dem);gl.uniform1f(U.coBong,sm&&bongCum.length?1:0);if(sm)gl.uniformMatrix4fv(U.sm,false,sm);
        veNen(hoat,nenRo);gl.uniform1f(U.nhat,1);ve(U,hoat,C.dist<620&&!nhe,false,C.dist<1000&&!nhe);
        gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);gl.uniform1f(U.nhat,.55);ve(U,hoat,true,true);gl.depthMask(true);gl.disable(gl.BLEND);
        gl.bindVertexArray(null);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,null);gl.activeTexture(gl.TEXTURE0);
      }
    };
  }
  return {tao,troi,nghich};
})();
