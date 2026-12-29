// Sa bàn A4 và A1. Toạ độ theo chan-thap.json và metro.json.
// Tầng trệt theo tien-ich-tang-1.webp. Ga S1 theo ga-s1-bao-cao.webp,
// a1-toan-canh.webp và a1-quang-truong-ga.webp. Kích thước tiểu cảnh
// ước lượng từ phối cảnh, không dùng cho phép đo hay chọn căn.
window.natPlaza = function (gl, compile, metro, W) {
  const ga = metro?.ga.find(g => g.loai==='trung-tam');
  if (!ga || !metro.vongXoay) return;
  const vertices=[], tau=2*Math.PI;
  const [cx,cy]=ga.tam, R=metro.vongXoay.banKinh;
  const stone=[.8,.78,.72], pale=[.94,.92,.84], teak=[.74,.49,.29],
    hedge=[.26,.42,.17], lawn=[.53,.65,.27], water=[.14,.61,.67], slate=[.32,.4,.41];
  const point=(x,y,r,a,z)=>[x+r*Math.cos(a),W(y)+r*Math.sin(a),z];
  function quad(a,b,c,d,rgb,k=1) {
    for(const p of [a,b,c,a,c,d]) vertices.push(...p,rgb[0]*k,rgb[1]*k,rgb[2]*k);
  }
  // Curved strips, including vertical risers and sloped edges, share a single static mesh.
  function strip(x,y,r0,z0,r1,z1,col,start=0,end=tau,n=24) {
    for(let i=0;i<n;i++){
      const a=start+(end-start)*i/n, b=start+(end-start)*(i+1)/n;
      const k=z0===z1 ? 1 : .78+.2*Math.cos(a+.5);
      quad(point(x,y,r0,a,z0),point(x,y,r0,b,z0),point(x,y,r1,b,z1),point(x,y,r1,a,z1),col,k);
    }
  }
  function disc(x,y,r,z,h,col,n=12) {
    strip(x,y,0,z+h,r,z+h,col,0,tau,n);
    strip(x,y,r,z,r,z+h,col,0,tau,n);
  }
  function tree(x,y,z,r) {
    strip(x,y,.17,z,.14,z+2.8,[.46,.35,.25],0,tau,5);
    strip(x,y,.4,z+2,r,z+2+r*.65,hedge,0,tau,7);
    strip(x,y,r,z+2+r*.65,.06,z+2+r*1.65,[.47,.64,.22],0,tau,7);
  }
  // Vòng xoay. Chừa đường hiện hữu ở ngoài vành quảng trường và các khe tiếp cận.
  const ring=(a,b,r0,z0,r1,z1,col,n=28)=>strip(cx,cy,r0,z0,r1,z1,col,a,b,n);
  const bridge=Math.atan2(cy-270,480-cx);
  const plaza=R*.74;
  // Vành đá, bồn cây và đường lát chia múi quanh lõi kính.
  const angle=ga.xoay*Math.PI/180;
  ring(0,tau,35.5,7.15,35.5,29.3,[.22,.39,.45],80);
  for(let j=0;j<4;j++) ring(0,tau,35.5,9+5*j,36,9.35+5*j,pale,80);
  ring(0,tau,0,.17,plaza,.17,stone,80);
  ring(0,tau,39,.21,49,.21,slate,80);
  ring(0,tau,49,.23,50,.23,pale,80);
  ring(0,tau,135,.23,139,.23,[.62,.53,.46],96);
  for(const [a,b] of [[bridge+.13,bridge+1.33],[bridge+1.69,bridge+3.02],
      [bridge+3.26,bridge+4.56],[bridge+4.87,bridge+tau-.15]]) {
    ring(a,b,52,.24,78,.24,pale);
    ring(a,b,77,.28,84,.28,hedge);
    ring(a,b,77,.28,77,.76,slate);
    ring(a,b,77,.76,79,.76,hedge);
    ring(a,b,79,.76,79,.28,slate);
    ring(a,b,84,.24,98,.24,pale);
    ring(a,b,99,.24,103,.24,lawn);
    for(let j=0;j<5;j++){
      const r=54+j*3, z=1.8-.31*j;
      ring(a,b,r,z,r+3,z,pale);
      ring(a,b,r+3,z,r+3,z-.31,slate);
    }
    for (let r=86;r<109;r+=4) ring(a,b,r,.32,r+.22,.32,slate);
    for (let j=0;j<24;j++){
      const t=a+j*(b-a)/24;
      ring(t,t+.002,52,.31,107,.31,[.49,.48,.47],1);
    }
    for(let j=0;j<8;j++){
      const t=a+(j+.5)*(b-a)/8;
      tree(cx+81*Math.cos(t),cy-81*Math.sin(t),.26,3.4);
      tree(cx+108*Math.cos(t),cy-108*Math.sin(t),.25,2.7);
      tree(cx+136*Math.cos(t),cy-136*Math.sin(t),.26,2.4);
      ring(t-.006,t+.006,85,.32,135,.32,slate,1);
    }
    // Dãy mái thấp bám cung tròn trong phối cảnh. Không nối kín qua lối đi.
    for(let j=0;j<4;j++){
      const t=a+j*(b-a)/4, e=t+(b-a)/4-.017;
      ring(t,e,112,.25,112,4.5,slate,7);
      ring(t,e,130,.25,130,4.5,slate,7);
      ring(t,e,111,4.5,131,4.5,teak,7);
      ring(t,e,112,4.58,130,4.58,j%2?lawn:stone,7);
      ring(t,e,111,4.6,112,4.6,pale,7);
      ring(t,e,130,4.6,131,4.6,pale,7);
      for(let h=0;h<9;h++) {
        const col=t+h*(e-t)/9;
        ring(col,col+.003,130.2,.26,130.2,4.5,pale,1);
        if(j%2===0)ring(col,col+.003,112,4.61,130,4.61,teak,1);
      }
    }
  }
  // Mặt nước chia nhịp theo trục ray trong hình tham vấn.
  for(const a of [angle,angle+Math.PI]) {
    ring(a-.16,a+.16,114,4.72,129,4.72,water,18);
    for(let j=-2;j<=2;j++)ring(a+j*.065,a+j*.065+.008,113,4.74,130,4.74,pale,1);
  }
  // Giếng trời, vành mái và cầu dẫn bọc kính về phía G1–G2.
  ring(0,tau,36,29.95,44.3,30.45,pale,80);
  ring(0,tau,42,30.46,44.3,30.46,slate,80);
  ring(0,tau,9.5,24,9.5,27,slate,48);
  const axis=(r,d,h)=>[cx+r*Math.cos(bridge)-d*Math.sin(bridge),W(cy)+r*Math.sin(bridge)+d*Math.cos(bridge),h];
  for(let r=54;r<plaza;r+=26){
    disc(cx+r*Math.cos(bridge),cy-r*Math.sin(bridge),1.1,.2,10,stone);
  }
  for(let j=0;j<12;j++){
    const a=Math.PI*j/12,b=Math.PI*(j+1)/12;
    const arch=(r,t)=>axis(r,5*Math.cos(t),10.2+5*Math.sin(t));
    quad(arch(39,a),arch(39,b),arch(plaza,b),arch(plaza,a),[.34,.63,.68],.75+.23*Math.sin(a));
    for(let r=43;r<plaza;r+=7)
      quad(arch(r,a),arch(r,b),arch(r+.65,b),arch(r+.65,a),[.21,.32,.36]);
  }
  quad(axis(39,-5,10.2),axis(39,5,10.2),axis(plaza,5,10.2),axis(plaza,-5,10.2),slate);
  // Frame the glazed link in crossing diagonals, not another layer of imagery.
  for(let r=43;r+7<plaza;r+=7)for(let j=0;j<12;j++){
    const a=Math.PI*j/12,b=Math.PI*(j+1)/12;
    const node=(k,t)=>axis(k,5.08*Math.cos(t),10.2+5.08*Math.sin(t));
    const x=j%2?r:r+7,y=j%2?r+7:r;
    quad(node(x,a),node(y,b),node(y+.22,b),node(x+.22,a),pale);
  }
  for(let j=0;j<3;j++)ring(0,tau,38.8-j*.54,30.56,39.1-j*.54,30.56,hedge,96);
  for(let j=0;j<48;j++){
    const a=j*tau/48;
    ring(a,a+.007,15.7,30.51,37.7,30.51,[.50,.64,.34],1);
  }
  // Vành trên, phễu lấy sáng và bậc ngồi quanh ga.
  ring(0,tau,40.1,30.84,42.36,31.18,pale,96);
  ring(0,tau,14.9,30.99,10.1,28.84,pale,80);
  ring(0,tau,10.1,28.84,7.6,25.92,[.72,.76,.83],80);
  ring(0,tau,7.6,25.92,6.4,21.3,[.54,.59,.66],80);
  for (let j=0;j<18;j++){
    const t=tau*j/18;
    ring(t,t+.26,68,1.04,69,1.04,teak,6);
    ring(t,t+.26,69,.66,69,1.04,slate,6);
    for(let r=72;r<=75;r+=1.45)
      ring(t,t+.26,r,.32,r+.2,.32,slate,6);
  }
  // Sân chung. Phép chiếu từ mặt bằng tiện ích 920 × 540 vào 5 góc ranh A4.
  const ground=(x,y)=>[394.4+.307*x-.0551*y,172.52+.05333*x+.2899*y];
  const [px,py]=ground(330,324);
  disc(px,py,19.7,.23,.11,stone,48);
  disc(px,py,16.3,.34,.14,pale,48);
  disc(px,py,9.9,.48,.44,slate,48);
  disc(px,py,9.25,.92,.06,water,48);
  strip(px,py,7,.99,7.24,.99,pale,48);
  disc(px,py,1.2,1,1.8,pale);
  for(let j=0;j<44;j++){
    const a=j*tau/44;
    const spout=(r,z)=>point(px,py,r,a,z);
    for(let i=0;i<7;i++){
      const u=i/7,v=(i+1)/7,h=q=>1.1+8*q*(1-q);
      const p=spout(7-u*4,h(u)),q=spout(7-v*4,h(v));
      quad(p,q,[q[0]+.11,q[1]+.08,q[2]],[p[0]+.11,p[1]+.08,p[2]],[.78,.92,.97]);
    }
  }
  for(const [x,y,r] of [[228,272,7.4],[444,349,6.4],[287,406,5.3],[413,411,5.3]]){
    const p=ground(x,y);
    disc(...p,r,.22,.2,[.68,.44,.52],20);
    disc(...p,r*.66,.42,.35,lawn,20);
    tree(...p,.77,r*.4);
  }
  for(const p of [[211,253],[250,231],[260,265],[237,308],[274,298],[264,367],[369,396],[392,377],[433,388],[462,325],[445,441],[241,427]])
    tree(...ground(...p),.27,2.6);

  const program=compile(`#version 300 es
    layout(location=0) in vec3 position;
    layout(location=1) in vec3 colour;
    uniform mat4 vp;
    out vec3 v; out vec3 world;
    void main(){v=colour;world=position;gl_Position=vp*vec4(position,1.);}`,
    `#version 300 es
    precision highp float;
    in vec3 v; in vec3 world;
    uniform vec2 centre;
    uniform float night;
    out vec4 o;
    void main(){
      float radius=length(world.xy-centre);
      float grain=fract(52.982*fract(dot(floor(world.xy*3.),vec2(.06711,.00584))));
      float k=.93+.06*grain;
      if(world.z<2.){
        k*=.77+.23*smoothstep(35.,57.,radius);
        k*=.8+.2*smoothstep(0.,6.,abs(radius-81.));
        k*=.84+.16*smoothstep(0.,5.,abs(radius-112.));
      }
      o=vec4(v*k*mix(vec3(1.),vec3(.31,.38,.49),night),1.);
    }`);
  const matrix=gl.getUniformLocation(program,'vp'), light=gl.getUniformLocation(program,'night');
  const centre=gl.getUniformLocation(program,'centre');
  const vao=gl.createVertexArray(), buffer=gl.createBuffer(), count=vertices.length/6;
  gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
  gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW);
  vertices.length=0;
  for(let i=0;i<2;i++){
    gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,3,gl.FLOAT,false,24,12*i);
  }
  gl.bindVertexArray(null);
  return (vp,night)=>{
    gl.useProgram(program);gl.bindVertexArray(vao);
    gl.uniform2f(centre,cx,W(cy));gl.uniformMatrix4fv(matrix,false,vp);gl.uniform1f(light,night);
    gl.drawArrays(gl.TRIANGLES,0,count);gl.bindVertexArray(null);
  };
};
