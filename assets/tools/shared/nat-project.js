// The build prefixes the appearance register. Keep all requests local to the active scene.
(() => {
  'use strict';
  const key = location.pathname.split('/tools/')[1]?.split('/')[0].replace(/-sa-ban$/, '');
  const { materials = [], texture, gallery = [], size = 192, groups = {} } = window.natAppearance?.[key] || {};
  const rev = new URL(document.currentScript.src).search;
  const economise = () => navigator.connection?.saveData || /(^|-)2g$/.test(navigator.connection?.effectiveType);

  // Material 0/1 remains reserved for the existing stock colours. No texture on
  // neighbouring context, plans, roof caps, podium, or apartment pick markers.
  const lookup=new Map();
  materials.forEach((m,i)=>m.groups.forEach(k=>lookup.set(k,i)));
  function material(t) {
    if (t.zone === 'metro' || t.zone === 'congtrinh' || t.can && !t.lo ||
        t.z - (t.z0 || 0) < 1.5 || /· mái$|^Khối đế|^Vườn mái/.test(t.name)) return 0;
    const id=lookup.get(t.design || t.da || t.zone) ?? (!t.da ? lookup.get('*') : undefined);
    if (id==null) return 0;
    const {span}=materials[id];
    if (span && (t.z <= (t.base || 9) || t.lo || t.loMH || t.ap)) return 0;
    return id+2;
  }

  function surfaces(gl, prog, units, invalidate) {
    const n = gl.getUniformLocation(prog,'uCladN');
    if (!texture || n == null) return;
    const sampler = gl.getUniformLocation(prog,'uClad');
    const pattern = gl.getUniformLocation(prog,'uPattern[0]');
    const repeat = new Float32Array(materials.flatMap(m => [units(m.span), m.levels]));
    const tex = gl.createTexture();
    let requested = false;
    function bind() {
      gl.activeTexture(gl.TEXTURE1);
      gl.bindTexture(gl.TEXTURE_2D,tex);
      gl.activeTexture(gl.TEXTURE0);
    }
    // Keep the sampler complete while decoding. A failed texture leaves the original model.
    gl.bindTexture(gl.TEXTURE_2D,tex);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
    return (enabled, load) => {
      if (load && !requested && !economise()) {
        requested = true;
        const image = new Image();
        image.decoding = 'async';
        image.onload = () => {
          if (gl.isContextLost() || image.width !== size || image.height !== size * materials.length) return;
          gl.activeTexture(gl.TEXTURE0);
          gl.bindTexture(gl.TEXTURE_2D,tex);
          gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
          gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,image);
          gl.generateMipmap(gl.TEXTURE_2D);
          window.natProject.ready = true;
          invalidate();
        };
        image.src = texture + rev;
      }
      bind();
      gl.uniform1i(sampler,1);
      gl.uniform2fv(pattern,repeat);
      gl.uniform1f(n, enabled && window.natProject.ready ? materials.length : 0);
    };
  }

  // One bounded detail layer. Issue a request only when the camera has settled.
  // Keep the base coverage until every tile of the new layer is available.
  function focus({gl, camera, geo, base, detail, state, quality, load, invalidate}) {
    let timer, busy, pending, last, stopped = false;
    const wanted = () => gl && !gl.isContextLost() && !document.hidden && !economise() &&
      state.base !== 'plan' && state.osm === 'xong' && quality() !== 'low' &&
      !state.mb && !state.de && !state.vt?.on && base.zoom < 19;
    async function update() {
      if (!stopped || !wanted()) return;
      if (busy) { pending = true; return; }
      const {tx:x, ty:y, dist} = camera;
      const distance = dist * geo.mpu, high = quality() === 'high';
      const district=key==='nam-mekong' && distance>790 && distance<1750;
      if (!high && distance > 790 && !district) return;
      const z = district ? 17 : high || distance <= 390 ? 19 : 18;
      if (z <= base.zoom && !district) return;
      const radius = district ? Math.min(616,distance*.52) : Math.min(z === 19 ? 163 : 308, Math.max(95, distance * .46));
      if (last && last.z >= z && Math.hypot(x-last.x,y-last.y)*geo.mpu < last.radius*.54 &&
          (last.ok || performance.now()-last.time < 30000)) return;
      const [lat,lon] = geo.latLon(x,y);
      const corners = [-1,1].flatMap(i=>[-1,1].map(j=>[lat+i*radius/geo.mLat,lon+j*radius/geo.mLon]));
      const next = {};
      busy = true;
      try {
        await load(next,1,36,z,Math.min(z,18),false,corners);
        if (stopped && wanted() && Math.hypot(camera.tx-x,camera.ty-y)*geo.mpu < radius*.5 &&
            next.tex && (next.zoom > base.zoom || district && next.zoom===17) && !next.partial) {
          if (detail.tex) gl.deleteTexture(detail.tex);
          Object.assign(detail,next);
          last = {x,y,z,radius,ok:true};
          invalidate();
        } else {
          if (next.tex) gl.deleteTexture(next.tex);
          last = {x,y,z,radius,time:performance.now()};
        }
      } catch {
        if (next.tex) gl.deleteTexture(next.tex);
        last = {x,y,z,radius,time:performance.now()};
      } finally {
        busy = false;
        if (pending) { pending = false; schedule(false); }
      }
    }
    function schedule(moving) {
      stopped = !moving;
      clearTimeout(timer);
      if (stopped && wanted()) timer = setTimeout(update,460);
    }
    document.addEventListener('visibilitychange',()=>schedule(document.hidden));
    return schedule;
  }

  function photos() {
    const top = document.querySelector('#stage .topbar');
    if (!top) return;
    const all = [...new Set([...materials.map(m=>m.source),...gallery,...Object.values(groups).flatMap(g=>g.images)])];

    if (!all.length) return;
    const btn = document.createElement('button');
    btn.type='button'; btn.id='natPhotos'; btn.className='tb';
    btn.setAttribute('aria-label','Xem phối cảnh và mặt bằng dự án');
    btn.setAttribute('aria-haspopup','dialog');
    btn.innerHTML='<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="3"/><circle cx="8" cy="10" r="2"/><path d="m3 18 5-4 3 2 5-6 6 6"/></svg><span>Phối cảnh</span>';
    top.querySelector('#bNight')?.before(btn);
    if (!btn.isConnected) top.append(btn);
    btn.onclick=()=>{
      const box=document.createElement('dialog');
      box.id='natGallery';
      box.setAttribute('aria-labelledby','natPhotoName');
      box.innerHTML='<header><strong id="natPhotoName"></strong><button type="button" aria-label="Đóng" autofocus>×</button></header><figure><img><figcaption>Đang tải ảnh…</figcaption></figure><footer><button type="button" aria-label="Ảnh trước">‹</button><div aria-live="polite"><b></b><small></small></div><button type="button" aria-label="Ảnh sau">›</button></footer>';
      const img=box.querySelector('img'), caption=box.querySelector('figcaption');
      const [close,prev,next]=box.querySelectorAll('button');
      let i=0;
      const s=window.__blanca?.state;
      const group = (key==='nam-mekong' && s?.ctSel) || s?.daSel || (key==='waterpoint' && location.hash==='#aqua' ? 'aqua1' : key==='nam-mekong' && s?.tab==='metro' ? 'metro' : s?.zone);
      const selected = groups[group];
      const design=s?.loSel && !s.loSel.suy && s.loSel.loai;
      const match=materials.find(m=>m.groups.includes(design || group));
      const slug = url => url.match(/^\/assets\/images\/articles\/([^/]+)\//)?.[1] || '';
      const external=url=>window.natCredits?.[url];
      const name = url => external(url)?.title || window.natPhotoTitles?.[slug(url)] ||
        (key==='nam-mekong' ? 'Nam Mekong Grand Plaza' : key==='global-city-ct2' ? 'Masteri CT2' : top.querySelector('.title b')?.textContent || 'Phối cảnh');
      const start = match?.source || all.find(p=>slug(p)===group);
      const own = key==='nam-mekong' && !s?.daSel && !s?.tatCa &&
        ['all','g1','g2'].includes(group) ? all.filter(x=>x.includes('/nam-mekong/')||x.includes('/nam-mekong-grand-plaza/')) : null;
      // A region can contain projects with no validated image. Never open its neighbour's photo.
      const subset = key==='nam-mekong' && s?.ctSel ? [] : selected ? selected.images : s?.daSel ? all.filter(p=>p===start || slug(p)===group) : own || all;
      const pictures = key==='green-paradise' && s?.loSel
        ? (match ? [match.source] : []) : subset;
      if (!pictures.length) {
        box.querySelector('strong').textContent='Tư liệu dự án';
        caption.textContent=s?.loSel?'Chưa có phối cảnh đối chiếu cho lô này.':'Chưa có phối cảnh đối chiếu cho dự án đang chọn.';
        caption.style.padding='1em';
        img.hidden=prev.hidden=next.hidden=true;
      }
      if (start) i=Math.max(0,pictures.indexOf(start));
      function show(delta) {
        if (!pictures.length) return;
        i=(i+delta+pictures.length)%pictures.length;
        const src=pictures[i], a1=/\/(a1-|ga-s1-)/.test(src);
        box.querySelector('strong').textContent=a1?'Vòng xoay A1 · Ga S1':external(src)?.title||selected?.title||name(src);
        box.querySelector('footer b').textContent=(i+1)+' / '+pictures.length;
        box.querySelector('small').textContent=a1?'Phương án tham vấn · Chưa phải thiết kế được duyệt':
          (external(src)?.author || (key==='one-central' && slug(src) ? 'Sơ đồ vị trí' : 'Tư liệu dự án'))+' · Khối 3D mô phỏng';
        caption.hidden=false;
        caption.textContent='Đang tải ảnh…';
        img.hidden=true; img.alt=box.querySelector('strong').textContent+' · Hình '+(i+1);
        img.onload=()=>{caption.hidden=true;img.hidden=false;};
        img.onerror=()=>{caption.textContent='Không tải được ảnh. Vui lòng thử lại.';};
        img.src=src;
      }
      close.onclick=()=>box.close();
      prev.onclick=()=>show(-1); next.onclick=()=>show(1);
      prev.hidden=next.hidden=pictures.length<2;
      if (key==='norton-park') {
        const link=document.createElement('a');
        link.href='../norton-park-3d/';link.textContent='Mô hình riêng · 4,2 MB';
        link.target='_blank';link.rel='noopener';close.before(link);
      }
      box.addEventListener('keydown',e=>{
        e.stopPropagation();
        if (e.key==='ArrowLeft') show(-1);
        if (e.key==='ArrowRight') show(1);
      });
      box.addEventListener('close',()=>{box.remove();btn.focus();},{once:true});
      box.addEventListener('click',e=>{if(e.target===box)box.close();});
      document.body.append(box); box.showModal(); show(0);
    };
  }

  window.natProject = {key,material,surfaces,focus,ready:false,hasTexture:key!=='nam-mekong' && !!texture,slots:materials.length};
  photos();
})();
