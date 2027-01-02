'use strict';
// One active directory, one floor texture. Both are scoped to the selected project.
window.createRegionUnits = function({getYaw=()=>0,state,gl,canvas,esc,daCua,moDuAn,render,syncHash,fly,toggleCart,
  W,rad,NHOM,drawFloorTexture,tiaMatDat,trongDaGiac,invalidate}) {
  let request, book, plane, selected, image, texture, modal, error='';
  const active=()=>daCua(state.daSel);
  const unitKey=ma=>'unit:'+state.daSel+':'+ma;
  const has=k=>state.cart.some(c=>c.k===k);
  // The same polygon coordinates drive the 2D fallback on devices without WebGL.
  let flatUV;
  const flat=gl ? null : document.createElement('div');
  if(flat) {
    canvas.parentElement.classList.add('r-flat');
    flat.className='r-plan';
    canvas.parentElement.append(flat);
    flat.onclick=e=>{
      if(!plane || e.target.tagName!=='CANVAS') return;
      const r=e.target.getBoundingClientRect();
      if(flatUV) pickUnit(...flatUV((e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height));
    };
  }
  function entry(k) {
    if(typeof k!=='string') return null;
    const [kind,id,ma,...extra]=k.split(':'), d=daCua(id);
    if(!d || extra.length) return null;
    if(kind==='da' && ma===undefined) return {k,label:d.ten,sub:'nhờ tư vấn gửi giỏ hàng, bảng giá'};
    if(kind!=='unit'||!d.detail||!ma) return null;
    const [tower,floor,no]=ma.split('-');
    if(!/^[A-Z]-\d{2}-\d{2}$/.test(ma) ||
       !d.index.some(([t,fs,ns])=>t===tower && fs.includes(String(+floor)) && ns.includes(no))) return null;
    return {k,label:d.ten+' · '+ma,sub:'Cần xác nhận tình trạng, giá và chính sách'};
  }
  function reopen(c) {
    return c.k.startsWith('unit:')?`<button class="chip" data-r-open="${esc(c.k)}">Xem căn</button>`:'';
  }
  function close() {
    if(modal) { modal.close(); modal.remove(); modal=null; }
  }
  function release() {
    if(image) { image.onload=image.onerror=null; image.removeAttribute('src'); image=null; }
    if(texture) { gl.deleteTexture(texture); texture=null; }
    flatUV=null; flat?.replaceChildren();
    plane=selected=null;
    invalidate();
  }
  function clear() {
    close(); release();
    request?.abort(); request=book=null; error='';
    state.phieu=null; state.daToa=null;
  }
  function suffix() {
    if(selected) return '&can='+selected.ma;
    if(plane) return '&toa='+plane.g.toa.toLowerCase()+'&tang='+plane.floor;
    return '';
  }
  async function load(d,tower,code,floor) {
    if(!d?.detail || d!==active()) return;
    clear();
    const task=request=new AbortController();
    render();
    const timeout=setTimeout(()=>task.abort(),12000);
    try {
      const res=await fetch(d.detail,{signal:task.signal});
      if(!res.ok) throw Error();
      const data=await res.json();
      if(request!==task || active()!==d) return;
      if(data.id!==d.id || !Array.isArray(data.units) || !Array.isArray(data.groups)) throw Error();
      const unit=code && data.units.find(u=>u.ma===code);
      if(code && !unit) { error='Mã căn không thuộc '+d.ten+'.'; return; }
      const t=unit?.toa || tower?.toUpperCase();
      const f=unit?.tang || floor || data.groups.find(g=>g.toa===t)?.tang[0];
      if(!data.groups.some(g=>g.toa===t && g.tang.includes(f))) { error='Tầng hoặc tháp không có trong danh mục.'; return; }
      book=data;
      choose(t,f,unit?.ma);
    } catch {
      if(request===task) { release(); book=null; error='Chưa tải được danh mục. Chọn lại tháp để thử lại.'; }
    } finally {
      clearTimeout(timeout);
      if(request===task) { request=null; syncHash(); render(); }
    }
  }
  function choose(t,f,ma) {
    const d=active();
    if(!book || book.id!==d?.id) return;
    const g=book.groups.find(o=>o.toa===t && o.tang.includes(f));
    if(!g) return;
    const key=t.toLowerCase(), [e,n,w,h,rotation]=d.toa.find(o=>o.ten===key).hop[0];
    const {tang,de,soTangDe}=book.cao, z=soTangDe*de+(+f-soTangDe)*tang;
    const same=g===plane?.g;
    if(!same) { release(); error=''; }
    state.blocks=true; state.daToa=key;
    selected=book.units.find(u=>u.ma===ma && u.toa===t && u.tang===f);
    plane={x:d.tam[0]+e,y:W(d.tam[1]-n),w,h,rot:rad(rotation),z,g,floor:f,group:NHOM['region:'+d.id+':'+key]};
    refit();
    if(!same && (gl || flat)) {
      const im=image=new Image();
      im.onload=()=>{ if(image===im) paint(); };
      im.onerror=()=>{ if(image===im) { error='Ảnh tầng chưa tải được. Vẫn có thể chọn mã căn bên dưới.'; render(); } };
      im.src=g.anh;
    }
    syncHash();
  }
  function refit(yaw=getYaw()) {
    if(!plane) return;
    const ratio=canvas.clientWidth/(canvas.clientHeight || 1);
    const {x,y,z,rot,w,h}=plane;
    // Căn khung theo hình chiếu của sàn, giữ phương vị khi chuyển tháp.
    const c=Math.abs(Math.cos(rot-yaw)), s=Math.abs(Math.sin(rot-yaw));
    fly({tx:x,ty:y,tz:z,pitch:1.49,yaw,dist:1.95*Math.max((w*c+h*s)/(ratio||1),w*s+h*c)});
  }
  function paint() {
    if(!image?.naturalWidth || !plane) return;
    const {g}=plane, scale=Math.min(1,1024/Math.max(g.rong,g.cao));
    const cv=document.createElement('canvas');
    cv.width=Math.round(g.rong*scale); cv.height=Math.round(g.cao*scale);
    const ctx=cv.getContext('2d');
    ctx.scale(cv.width/g.rong,cv.height/g.cao);
    ctx.drawImage(image,0,0,g.rong,g.cao);
    ctx.globalCompositeOperation='source-atop';
    for(const {so,poly} of g.shapes) {
      const on=selected?.can===so;
      ctx.beginPath();
      poly.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y)); ctx.closePath();
      ctx.fillStyle=on?'rgba(250,181,53,.62)':'rgba(22,130,110,.14)';
      ctx.strokeStyle=on?'#e39200':'#146557'; ctx.lineWidth=g.rong*(on ? .007 : .003);
      ctx.fill();ctx.stroke();
      const center=i=>poly.reduce((v,p)=>v+p[i],0)/poly.length;
      const x=center(0), y=center(1), r=g.rong*.034;
      ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fillStyle=on?'#ffce6b':'#113b35';ctx.fill();
      ctx.fillStyle=on?'#231603':'#fff';ctx.textAlign='center';ctx.textBaseline='middle';
      ctx.font='bold '+r+'px sans-serif';ctx.fillText(so,x,y);
    }
    if(flat) {
      // Tọa độ canvas hướng xuống. Xoay ảnh theo tháp trên nền Bắc ở trên.
      const {rot}=plane, c=Math.cos(rot),s=Math.sin(rot);
      const k=Math.max(cv.width/plane.w,cv.height/plane.h);
      const w=plane.w*k,h=plane.h*k,out=document.createElement('canvas');
      out.width=Math.ceil(w*Math.abs(c)+h*Math.abs(s));
      out.height=Math.ceil(w*Math.abs(s)+h*Math.abs(c));
      const g2=out.getContext('2d');
      g2.translate(out.width/2,out.height/2);
      g2.rotate(-rot);
      g2.drawImage(cv,-w/2,-h/2,w,h);
      flatUV=(u,v)=>{
        const dx=(u-.5)*out.width,dy=(v-.5)*out.height;
        return [.5+(dx*c-dy*s)/w,.5+(dx*s+dy*c)/h];
      };
      out.setAttribute('aria-label','Mặt bằng '+active().ten+' · Tháp '+g.toa+' · Tầng '+plane.floor);
      flat.replaceChildren(out);return;
    }
    texture ||= gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D,texture); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,cv);
    gl.generateMipmap(gl.TEXTURE_2D);invalidate();
  }
  function select(ma) {
    selected=book.units.find(u=>u.ma===ma && u.toa===plane.g.toa && u.tang===plane.floor);
    state.tab='duan'; state.phieu=null; paint();syncHash();render();
  }
  function hit(x,y) {
    if(!plane || !texture) return false;
    const p=tiaMatDat(x,y,plane.z+.08);
    if(!p) return false;
    const {rot,w,h}=plane, dx=p[0]-plane.x, dy=p[1]-plane.y, c=Math.cos(rot),s=Math.sin(rot);
    const u=.5+(c*dx+s*dy)/w, v=.5-(-s*dx+c*dy)/h;
    if(u<0||u>1||v<0||v>1) return false;
    pickUnit(u,v);
    return true;
  }
  function pickUnit(u,v) {
    const g=plane.g;
    const found=g.shapes.find(a=>trongDaGiac(u*g.rong,v*g.cao,a.poly));
    if(found) select(g.toa+'-'+plane.floor.padStart(2,'0')+'-'+found.so);
  }
  function draw(vp) { if(plane && texture) drawFloorTexture(vp,plane,texture,plane.z); }

  function details(kind) {
    if(!selected || active()?.id!==book.id) return;
    close();
    const u=selected, type=book.types[u.type], title=active().ten+' · '+u.ma;
    const box=modal=document.createElement('dialog');
    box.className='r-dialog'; box.setAttribute('aria-label',title);
    box.innerHTML=`<header><b>${esc(title)}</b><button type="button" class="chip" autofocus>Đóng ×</button></header>`;
    box.querySelector('button').onclick=close;
    box.oncancel=e=>{e.preventDefault();close();};
    document.body.append(box);box.showModal();
    if(kind==='layout') {
      const img=new Image(); img.alt='Mặt bằng '+title; img.src=type.anh;
      box.append(img);return;
    }
    const url=new URL(book.calculator,location.origin);
    url.searchParams.set('can',u.ma); url.searchParams.set('loai',type.calc);
    const frame=document.createElement('iframe'), note=document.createElement('div');
    note.className='r-note';
    note.innerHTML=`Tham khảo tháng 12/2026 · Giá tự nhập · Đóng sẽ xóa dữ liệu nhập. <a target="_blank" rel="noopener" href="${esc(url.href)}">Mở riêng ↗</a>`;
    frame.title='Bảng tính '+title;
    frame.style.visibility='hidden';
    frame.setAttribute('aria-busy','true');
    const loading=document.createElement('p');
    loading.className='r-note';loading.textContent='Đang mở bảng tính…';box.append(loading);
    frame.onload=()=>{
      if(modal!==box) return;
      loading.remove();frame.removeAttribute('aria-busy');
      try {
        const doc=frame.contentDocument, el=id=>doc.getElementById(id);
        if(el('leadDa').value!==url.searchParams.get('da') || el('ma').value!==u.ma ||
            el('loai').value!==type.calc || !frame.contentWindow.SalaTinh) throw Error();
        for(const id of ['da','svW','back']) el(id).style.display='none';
        el('loai').disabled=true; el('ma').readOnly=true;
        el('dt').value=String(u.thongThuy).replace('.',','); el('dt').readOnly=true;
        el('dt').dispatchEvent(new Event('input',{bubbles:true}));
        frame.style.visibility='visible';
        if(kind==='policy') Array.from(doc.querySelectorAll('h2')).find(h=>h.textContent.includes('Chính sách'))?.scrollIntoView();
      } catch {
        frame.remove(); note.prepend('Không xác nhận được bảng tính trong khung. ');
      }
    };
    url.searchParams.set("vung","1");frame.src=url.href;box.append(note,frame);
  }

  function html(d) {
    const inBook=plane && book?.id===d.id, unit=inBook && selected;
    const warning=error?`<p class="small" role="alert">${esc(error)}</p>`:'';
    const links=`<div class="r-links">${d.saBan?`<a href="${esc(d.saBan)}" target="_top">Sa bàn riêng ↗</a>`:''}${d.profile?`<a href="/cam-nang/${esc(d.bai)}/" target="_top">Hồ sơ dự án ↗</a>`:''}${(d.lienKet||[]).map(l=>`<a href="${esc(l.href)}" target="_top">${esc(l.ten)} ↗</a>`).join('')}</div>`;
    if(!inBook) return `<div class="r-panel"><h2>${esc(d.ten)}</h2><p class="mute small">${request?'Đang tải mặt bằng…':'Chọn tháp để xem tầng và căn ngay trên bản đồ.'}</p>${warning}
      ${Array.isArray(d.toa)&&d.toa.length?`<div class="r-row">${d.toa.map(t=>`<button class="chip" data-r-tower="${esc(t.ten)}">Tháp ${esc(t.ten.toUpperCase())}</button>`).join('')}</div>`:''}
      <button class="btn block" data-dachon="${esc(d.id)}">${has('da:'+d.id)?'Bỏ yêu cầu giỏ hàng':'Hỏi giỏ hàng '+esc(d.ten)}</button>
      <p class="mute small">${esc(d.ghiKhoi)}</p>${links}</div>`;
    const {g,floor}=plane, type=unit && book.types[unit.type];
    const list=book.units.filter(u=>u.toa===g.toa && u.tang===floor);
    const options=(items,value,label)=>items.map(x=>`<option value="${esc(x)}" ${x===value?'selected':''}>${esc(label+x)}</option>`).join('');
    const floors=book.groups.filter(a=>a.toa===g.toa).flatMap(a=>a.tang);
    return `<div class="r-panel"><div class="r-title"><b>${esc(d.ten)}</b><button class="lk" data-da="${esc(d.id)}">Về dự án ↑</button></div>
      <div class="r-controls">
        <select data-r-select="tower" aria-label="Tháp">${options(d.toa.map(t=>t.ten.toUpperCase()),g.toa,'Tháp ')}</select>
        <select data-r-select="floor" aria-label="Tầng">${options(floors,floor,'Tầng ')}</select>
        <select data-r-select="unit" aria-label="Căn"><option value="">Căn</option>${options(list.map(u=>u.ma),unit?.ma,'')}</select>
      </div>${warning}
      ${unit?`<div class="r-title"><b>${esc(type.ten)} · ${unit.thongThuy.toLocaleString('vi-VN')} m²</b><button class="lk" data-r-view="layout">Mặt bằng</button></div>
      <div class="r-row"><button class="btn primary" data-r-save>${has(unitKey(unit.ma))?'Bỏ chọn':'Hỏi căn này'}</button>
      <button class="btn" data-r-view="calc">Bảng tính</button><button class="btn" data-r-view="policy">Chính sách</button></div>`
      :`<p class="small mute">Chạm số căn trên mặt bằng hoặc chọn mã căn.</p>`}
      ${g.toa==='D'?'<div class="small">Tháp D có căn ghép, cần xác nhận lại tầng.</div>':''}
      <div class="small mute">Chưa xác nhận giá và tình trạng bán. Chính sách trong bảng tính chỉ để tham khảo.</div>
      <details><summary class="small">Danh mục ngày ${esc(book.date.split('-').reverse().join('/'))}</summary><p class="small mute">${esc(book.scope)}.</p></details>${links}</div>`;
  }
  document.addEventListener('click',e=>{
    const b=e.target.closest('[data-r-tower],[data-r-open],[data-r-view],[data-r-save]');
    if(!b) return;
    const {rTower,rOpen,rView}=b.dataset;
    if(rOpen && entry(rOpen)) { const [,id,ma]=rOpen.split(':'); moDuAn(id,null,ma); }
    else if(rTower) load(active(),rTower);
    else if(rView) details(rView);
    else if(selected) { const c=entry(unitKey(selected.ma)); if(c) toggleCart(c.k,c.label,c.sub); }
  });
  document.addEventListener('change',e=>{
    const {value,dataset}=e.target;
    if(!plane || !dataset.rSelect) return;
    if(dataset.rSelect==='unit') {select(value);return;}
    const t=dataset.rSelect==='tower'?value:plane.g.toa;
    const floors=book.groups.filter(g=>g.toa===t).flatMap(g=>g.tang);
    const f=dataset.rSelect==='floor'?value:plane.floor;
    choose(t,floors.includes(f)?f:floors[0]);render();
  });
  return {clear,refit,entry,reopen,load,html,suffix,hit,draw,get plane(){return plane;}};
};
