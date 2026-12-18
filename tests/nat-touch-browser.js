// Paste into the console on a standalone, loaded viewer. Synthetic input, no external calls.
(async () => {
  const b = window.__blanca, canvas = document.getElementById('gl');
  const {C,T} = b;
  const r = canvas.getBoundingClientRect(), x = r.x+r.width/2, y = r.y+r.height/2;
  const check = (ok, msg) => { if (!ok) throw Error(msg); };
  const event = (type,id,dx=0,dy=0) => canvas.dispatchEvent(new PointerEvent('pointer'+type,{
    pointerId:id, pointerType:'touch', clientX:x+dx, clientY:y+dy, button:0, bubbles:true
  }));
  const frame = () => new Promise(resolve => requestAnimationFrame(resolve));
  const pause = ms => new Promise(resolve => setTimeout(resolve,ms));
  const close = (a,b) => Math.abs(a-b)<1e-5;
  const home = {...C}, scroll = window.scrollY;
  try {
    check(getComputedStyle(canvas).touchAction==='none', 'Canvas must own touch gestures');
    b.fly({...home,pitch:.9},true);
    event('down',1);
    const yaw=C.yaw;
    event('move',1,100,2);
    await frame();
    check(C.yaw-yaw<-.2 && close(C.pitch,.9),'Horizontal orbit');
    check(close(C.tx,home.tx)&&close(C.ty,home.ty)&&close(C.dist,home.dist),'Fixed orbit center');
    event('move',1,100,60);
    check(C.pitch>1,'Tilt');
    event('cancel',1);
    const before=C.yaw;
    const anchor=b.tiaMatDat(x,y,C.tz);
    event('down',1,-50);
    event('down',2,50);
    event('move',1,-35,10);
    event('move',2,65,10);
    await frame(); await frame();
    check(close(C.dist,home.dist)&&(!close(C.tx,home.tx) || !close(C.ty,home.ty)),'Two-finger pan');
    event('move',1,-60,10);
    event('move',2,90,10);
    await frame(); await frame();
    const actual=b.tiaMatDat(x+15,y+10,C.tz);
    check(close(C.dist,Math.max(28,home.dist*2/3)),'Pinch');
    check(Math.hypot(actual[0]-anchor[0],actual[1]-anchor[1]) < .01*C.dist,'Pinch midpoint');
    event('up',2,90,10);
    event('move',1,35,60);
    event('up',1,35,60);
    await pause(400);
    check(close(C.yaw,before)&&close(C.pitch,1.186),'No spin after pinch');
    check(window.scrollY===scroll,'No page scroll');
    check(!canvas.parentElement.classList.contains('nat-moving'),'Restored after release');
    b.fly({yaw:home.yaw+4*Math.PI+.2},true);
    b.fly(home);
    check(Math.abs(T.yaw-C.yaw)<.21,'Preset takes short arc');
    check(!canvas.getContext('webgl2').getError(),'WebGL2 error');
    return 'PASS';
  } finally {
    event('cancel',1); event('cancel',2);
    b.fly(home,true);
  }
})()
