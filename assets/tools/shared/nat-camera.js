// Kinh tuyến của nền bản đồ. Với ảnh quy hoạch đã khớp bản đồ, phép chiếu
// đổi hệ trục ảnh sang hệ Đông/Bắc. Không đọc góc tháp hoặc hướng mặt tiền.
window.natMapFrame = function(geo) {
  const [x,y]=geo.world(geo.lat0,geo.lon0);
  const [nx,ny]=geo.world(geo.lat0+.001,geo.lon0);
  const length=Math.hypot(nx-x,ny-y);
  if(!(length>0 && Number.isFinite(length))) return null;
  const north=[(nx-x)/length,(ny-y)/length];
  const yawN=-Math.atan2(...north);
  const rad=Math.PI/180;
  return {north,yawN,
    yawFor:bearing=>yawN-bearing*rad,
    bearingFor:yaw=>(((yawN-yaw)/rad)%360+360)%360
  };
};

// Camera controls shared by both renderers. Only camera coordinates are saved.
window.natCamera = function ({canvas,C,fly,homeView,onQuality,stop,region,frame,facadeView}) {
  document.getElementById('compass').onclick=()=>document.getElementById('bNorth').click();
  const top=canvas.parentElement.querySelector('.topbar');
  const button=document.createElement('button');
  button.type='button';button.className='tb nat-cam';button.textContent='Góc nhìn';
  button.setAttribute('aria-expanded','false');button.setAttribute('aria-controls','natCamera');
  top.append(button);
  const panel=document.createElement('section');
  panel.id='natCamera';panel.hidden=true;panel.setAttribute('aria-label','Điều khiển góc nhìn');
  panel.innerHTML=`<div><button data-mode="building">Kiến trúc</button><button data-mode="env">Nắng</button></div>
  <div><button data-view="plan">Từ trên cao</button><button data-view="perspective">Góc nghiêng</button></div>
  <label>Hướng nhìn <input type="range" min="0" max="359" step="1" data-axis="yaw"><output></output></label>
  <label>Nghiêng <input type="range" min="4" max="88" step="1" data-axis="pitch"></label>
  <label>Đồ họa <select><option value="auto">Tự động</option><option value="low">Tiết kiệm</option><option value="high">Chi tiết</option></select></label>
  <div><button data-view="save">Lưu góc</button><button data-view="restore">Mở lại</button></div>
  <div><button data-view="home">Toàn cảnh</button><button data-view="close">Đóng</button></div>
  <small>Vuốt một ngón để xoay hoặc nghiêng. Kéo hai ngón để di chuyển, chụm hoặc mở để thu phóng.</small>
  <small role="status"></small>`;
  if(facadeView){
    const btn=document.createElement('button');
    btn.type='button';btn.textContent='Mặt đứng';
    btn.onclick=e=>{e.stopPropagation();stop();facadeView();close()};
    panel.firstElementChild.prepend(btn);
    const note=document.createElement('small');
    note.textContent='Mặt đứng minh họa. Chế độ Tiết kiệm dùng khối đơn giản.';
    panel.append(note);
  }
  top.parentElement.append(panel);
  const key='nat.camera.1:'+location.pathname;
  const status=panel.querySelector('[role=status]');
  const fields=['tx','ty','tz','yaw','pitch','dist'];
  const inputs=[...panel.querySelectorAll('[data-axis]')];
  const deg=180/Math.PI;
  function sync(){
    const map=frame();
    for(const el of inputs){
      if(el.dataset.axis==='yaw'){
        el.disabled=!map;
        const angle=map ? Math.round(map.bearingFor(C.yaw))%360 : 0;
        el.value=String(angle);
        const label=map ? angle+'° '+['B','ĐB','Đ','ĐN','N','TN','T','TB'][Math.round(angle/45)%8] : '—';
        panel.querySelector('output').value=label;
        el.setAttribute('aria-valuetext',label);
      }else el.value=String(Math.round(C.pitch*deg));
    }
  }
  function close(){panel.hidden=true;button.setAttribute('aria-expanded','false')}
  button.onclick=()=>{if(!panel.hidden)return close();sync();panel.hidden=false;status.textContent='';button.setAttribute('aria-expanded','true')};
  for(const input of inputs)input.oninput=()=>{
    stop();
    const val=Number(input.value);
    if(input.dataset.axis==='pitch')fly({pitch:val/deg},true);
    else if(frame()) fly({yaw:frame().yawFor(val)},true);
    sync();
  };
  const quality=panel.querySelector('select');
  quality.onchange=()=>onQuality(quality.value);
  if(!region&&!window.SB_DA?.minhHoaToanKhu&&document.querySelector('[data-rail=cart]')){
    const cart=document.createElement('button');cart.type='button';cart.textContent='Rổ giá';cart.dataset.mode='cart';panel.firstElementChild.append(cart);
  }
  panel.querySelectorAll('button').forEach(b=>b.type='button');
  panel.onclick=e=>{
    const b=e.target.closest('button');if(!b)return;
    const view=b.dataset.view,mode=b.dataset.mode;
    stop();
    if(view==='save'){
      try{localStorage.setItem(key,JSON.stringify(fields.map(k=>C[k])));status.textContent='Đã lưu góc nhìn trên máy.'}
      catch{status.textContent='Trình duyệt chặn lưu.'}return;
    }
    if(view==='restore'){
      try{
        const point=JSON.parse(localStorage.getItem(key));
        if(!Array.isArray(point)||point.length!==6||!point.every(v=>Number.isFinite(v)&&Math.abs(v)<1e7))throw Error();
        fly(Object.fromEntries(fields.map((k,i)=>[k,point[i]])));
      }catch{status.textContent='Chưa có góc nhìn đã lưu cho sa bàn này.';return}
    }
    if(view==='plan' && frame()){document.getElementById('bNorth').click();fly({pitch:1.54})}
    if(view==='perspective')fly({pitch:.62});
    if(view==='home')fly(homeView());
    if(mode){
      const labels=document.getElementById('bLabels');
      if(labels&&(labels.getAttribute('aria-pressed')==='true')!==(mode==='building'))labels.click();
      if(mode==='building')fly({pitch:.62});
      else document.querySelector('[data-rail="'+mode+'"]')?.click();
    }
    close();if(view==='close')button.focus();
  };
  document.addEventListener('keydown',e=>{if(!panel.hidden&&e.key==='Escape'){close();button.focus()}},true);
  canvas.addEventListener('pointerdown',close);
  canvas.parentElement.addEventListener('click',e=>{if(!panel.contains(e.target)&&!button.contains(e.target))close()});
  panel.addEventListener('keydown',e=>{if(e.key.startsWith('Arrow'))e.stopPropagation()});
};

// The existing detail pane stays available without moving the viewport on a tap.
window.natUnitBadge = function (code, card, reduce) {
  let button = document.getElementById('natUnit');
  if (!code || !card) {
    button?.remove();
    return;
  }
  if (!button) {
    button = document.createElement('button');
    button.type = 'button';
    button.id = 'natUnit';
    document.getElementById('stage').append(button);
  }
  button.textContent = code + '  ·  Chi tiết ›';
  button.onclick = () => {
    const pane = document.getElementById('pane');
    pane.scrollTop += card.getBoundingClientRect().top-pane.getBoundingClientRect().top-8;
    card.tabIndex = -1;
    card.focus({preventScroll:true});
    document.getElementById('panel').scrollIntoView({block:'start',behavior:reduce?'auto':'smooth'});
  };
};
