// One gesture recognizer for the project and district WebGL viewers.
window.natTouch = function ({canvas, labels, C, T, maxDist, reduce, project, center, pan, pick, hover, redraw}) {
  const points = new Map();
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const slop = (v, d) => Math.sign(v) * Math.max(0, Math.abs(v) - d);
  let drag = null, pair = null, spin = 0, pulse = 0, glide = null;
  function stop() { spin = 0; glide = null; }
  function cancel() {
    stop();
    const ids = [...points.keys()];
    points.clear();
    pair = drag = null;
    canvas.classList.remove('drag');
    for (const id of ids) {
      if (canvas.hasPointerCapture?.(id)) canvas.releasePointerCapture(id);
    }
  }
  function angle(yaw, pitch) {
    T.yaw = C.yaw = yaw;
    T.pitch = C.pitch = clamp(pitch, .07, 1.54);
    redraw();
  }
  function gesture() {
    const [a, b] = points.values();
    return {x:(a.x+b.x)/2, y:(a.y+b.y)/2, d:Math.max(16, Math.hypot(a.x-b.x, a.y-b.y))};
  }
  // Update both fingers together, even if the browser reported them in separate events.
  function applyPair() {
    if (!pair?.pending) return;
    pair.pending = false;
    const g = gesture();
    const zoom = Math.abs(g.d-pair.d) < 2 ? 1 : pair.d/g.d;
    T.dist = C.dist = clamp(pair.dist*zoom, 28, maxDist);
    const hit = project(g.x, g.y, pair.z);
    if (pair.anchor && hit) {
      center(C.tx+pair.anchor[0]-hit[0], C.ty+pair.anchor[1]-hit[1]);
    } else pan(g.x-pair.x, g.y-pair.y);
    pair.x = g.x;
    pair.y = g.y;
    redraw();
  }
  function begin(e) {
    if (points.has(e.pointerId) || points.size >= 2) return;
    const touch = e.pointerType === 'touch';
    if (points.size && (drag.blocked || !(touch && drag.touch))) return;
    stop();
    hover(null);
    Object.assign(T, C);
    try { canvas.setPointerCapture(e.pointerId); } catch {}
    const x = e.clientX, y = e.clientY;
    points.set(e.pointerId, {x,y});
    if (points.size === 2) {
      drag.moved = true;
      const g = gesture(), z = C.tz || 0;
      pair = {...g, dist:C.dist, z, anchor:project(g.x,g.y,z)};
      return;
    }
    const orbit = touch || e.button === 2 || e.button === 1 || e.ctrlKey || e.shiftKey || e.altKey || e.metaKey;
    const scale = clamp(Math.PI / Math.max(1, canvas.clientWidth), .004, .009);
    const t = performance.now();
    drag = {x,y,t,touch,orbit,scale, moved:false,
      last:t, prev:C.yaw, speed:0, trail:[], label:touch && e.target.closest?.('#labels button'),
      tappable:touch || (e.button===0 && !orbit), ground:orbit ? null : project(x,y)};
  }
  function move(e) {
    const p = points.get(e.pointerId);
    if (!p) {
      if (!points.size && e.pointerType === 'mouse') hover({x:e.clientX,y:e.clientY});
      return;
    }
    const dx = e.clientX-p.x, dy = e.clientY-p.y;
    p.x = e.clientX; p.y = e.clientY;
    if (pair) { pair.pending = true; return; }
    if (!drag || drag.blocked) return;
    const x = p.x-drag.x, y = p.y-drag.y;
    const threshold = drag.touch ? 6 : 4;
    if (!drag.moved) {
      if (Math.hypot(x,y) <= threshold) return;
      drag.moved = true;
      canvas.classList.add('drag');
    }
    if (drag.orbit) {
      // Apply slop once per axis. No dead zone when crossing the start point
      // again, or when immediately reversing at the horizon or overhead limit.
      const sx = drag.turning ? dx : slop(x,threshold);
      const sy = drag.tilting ? dy : slop(y,drag.touch ? 8 : 4);
      if (sx) drag.turning = true;
      if (sy) drag.tilting = true;
      const yaw = C.yaw + sx*(drag.touch ? -drag.scale : .006);
      angle(yaw,C.pitch + sy*(drag.touch ? .0055 : .005));
      const now = performance.now(), elapsed = now-drag.last;
      if (elapsed >= 8) {
        const rate = clamp((yaw-drag.prev)*1000/elapsed, -2.2, 2.2);
        drag.speed = elapsed > 100 ? 0 : .65*rate + .35*drag.speed;
        drag.prev = yaw; drag.last = now;
      }
    } else {
      const hit = drag.ground && project(p.x,p.y);
      if (hit) center(C.tx+drag.ground[0]-hit[0], C.ty+drag.ground[1]-hit[1]);
      else pan(dx,dy);
      const now = performance.now();
      drag.trail.push([now,C.tx,C.ty]);
      while (drag.trail.length>2 && now-drag.trail[0][0]>90) drag.trail.shift();
      redraw();
    }
  }
  function end(e) {
    if (!points.has(e.pointerId)) return;
    if (e.type !== 'pointerup') { cancel(); return; }
    const p = points.get(e.pointerId);
    if (p.x !== e.clientX || p.y !== e.clientY) move(e);
    applyPair();
    points.delete(e.pointerId);
    if (points.size) {
      // A trailing finger must lift before the next orbit or tap.
      pair = null;
      drag.blocked = true;
      return;
    }
    const d = drag, now = performance.now();
    drag = pair = null;
    canvas.classList.remove('drag');
    if (d.blocked) return;
    if (!d.moved && d.tappable && now-d.t < (d.touch ? 600 : 500)) {
      if (d.label) d.label.click();
      else pick(e.clientX,e.clientY,d.touch);
    } else if (!reduce && !d.orbit && d.trail.length>=2) {
      const a=d.trail[0], b=d.trail[d.trail.length-1], dt=(b[0]-a[0])/1000;
      if (dt>.012 && now-b[0]<100) {
        glide = [(b[1]-a[1])/dt,(b[2]-a[2])/dt];
        pulse = now;
      }
    } else if (!reduce && d.touch && d.moved && now-d.last<65 && Math.abs(d.speed)>.22) {
      spin = d.speed;
      pulse = now;
    }
  }
  function step(now) {
    applyPair();
    if (!spin && !glide) return;
    const dt = Math.max(0,now-pulse)/1000;
    if (dt>.15) return stop();
    if (glide) {
      const f = Math.exp(-4.2*dt);
      center(C.tx+glide[0]*(1-f)/4.2,C.ty+glide[1]*(1-f)/4.2);
      glide[0]*=f; glide[1]*=f; pulse=now;
      if (Math.hypot(...glide)<C.dist*.02) stop();
      redraw();
      return;
    }
    const decay = Math.exp(-12*dt);
    angle(C.yaw+spin*(1-decay)/12,C.pitch);
    spin *= decay;
    pulse = now;
    if (Math.abs(spin)<.06) stop();
  }
  canvas.addEventListener('pointerdown',begin);
  canvas.addEventListener('pointermove',move);
  for (const name of ['pointerup','pointercancel','lostpointercapture']) canvas.addEventListener(name,end);
  // Labels float over the scene. A swipe starting on one must also reach the viewer.
  labels?.addEventListener('pointerdown',e=>{
    if (e.pointerType==='touch' && e.target.closest('button')) {
      e.preventDefault();
      begin(e);
    }
  });
  labels?.addEventListener('click',e=>{
    if (e.pointerType==='touch') e.stopPropagation();
  },true);
  window.addEventListener('blur',cancel);
  document.addEventListener('visibilitychange',()=>{if(document.hidden) cancel()});
  return {step,stop,cancel,get active(){return points.size>0},get rotating(){return !!spin || !!glide || (!!drag?.moved && !drag.blocked)}};
};
