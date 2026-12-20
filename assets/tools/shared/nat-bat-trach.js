'use strict';
// Tám cung theo thứ tự Bắc, Đông Bắc, Đông, Đông Nam, Nam, Tây Nam, Tây, Tây Bắc.
// Mỗi hàng liệt kê chỉ số hướng cho tám sao theo thứ tự trong stars.
// Đối chiếu One World Feng Shui, The Eight Mansions, Foundation Toolbox, trang 6.
window.natBatTrach = (() => {
  const names=['Bắc','Đông Bắc','Đông','Đông Nam','Nam','Tây Nam','Tây','Tây Bắc'];
  const trigrams=['Khảm','Cấn','Chấn','Tốn','Ly','Khôn','Đoài','Càn'];
  const codes=[1,8,3,4,9,2,7,6];
  const stars=['Sinh khí','Thiên y','Diên niên','Phục vị','Họa hại','Ngũ quỷ','Lục sát','Tuyệt mệnh'];
  const rows={
    1:[3,2,4,0,6,1,7,5], 2:[1,6,7,5,2,3,4,0],
    3:[4,0,3,2,5,7,1,6], 4:[0,4,2,3,7,5,6,1],
    6:[6,1,5,7,3,2,0,4], 7:[7,5,1,6,0,4,3,2],
    8:[5,7,6,1,4,0,2,3], 9:[2,3,0,4,1,6,5,7]
  };
  const wrap=a=>(a%360+360)%360;
  const sector=a=>Math.floor((wrap(a)+22.5)/45)%8;
  const star=(code,i)=>rows[code]?.indexOf(i) ?? -1;
  function kua(year,sex){
    if(!Number.isInteger(year)||year<1900||year>2099||!['m','f'].includes(sex))return 0;
    const n=(sex==='m'?11-year%9:year%9+4)%9||9;
    return n===5?(sex==='m'?2:8):n;
  }
  // Trục Y thế giới hướng lên. Không dùng góc tháp, góc đường hay góc trên ảnh chụp.
  function azimuth(a,b,frame){
    const dx=b[0]-a[0],dy=b[1]-a[1];
    if(!(Math.hypot(dx,dy)>1e-6))return null;
    return frame.bearingFor(-Math.atan2(dx,dy));
  }
  const point=(angle,r)=>[Math.sin(angle*Math.PI/180)*r,-Math.cos(angle*Math.PI/180)*r];
  function dial(){
    let html='<circle r="140" fill="#111e20" stroke="#a18b63"/>';
    for(let j=0;j<72;j++){
      const r=j%9===0?131:j%3===0?134:136;
      html+='<path transform="rotate('+5*j+')" d="M0 -139V-'+r+'" stroke="#dfc698"/>';
    }
    for(let i=0;i<8;i++){
      const a=i*45,[x,y]=point(a,89);
      const arc='M'+point(a-22.5,127)+'A127 127 0 0 1 '+point(a+22.5,127)+
        'L'+point(a+22.5,49)+'A49 49 0 0 0 '+point(a-22.5,49)+'Z';
      html+='<g class="bt-slice" data-dir="'+i+'"><path d="'+arc+'"/>'+
        '<text x="'+x+'" y="'+(y-7)+'">'+['B','ĐB','Đ','ĐN','N','TN','T','TB'][i]+'</text>'+
        '<text x="'+x+'" y="'+(y+11)+'"></text></g>';
    }
    return '<svg class="bt-dial" viewBox="-142 -142 284 284" text-anchor="middle" aria-hidden="true">'+html+
      '<circle r="46" fill="#0c1416" stroke="#8e7d58"/><g class="bt-hand" fill="#ffda8d"><path d="M0 -65L-7 -46H7Z"/><path d="M0 -125L-5 -134H5Z"/></g>'+
      '<text class="bt-deg" y="1"></text><text class="bt-name" y="19"></text></svg>';
  }
  function mount({stage,flat,frame,heading,context,ground,freeze}){
    const toggle=document.createElement('button');
    toggle.type='button';toggle.id='btToggle';toggle.className='bb';toggle.textContent='Bát trạch';
    toggle.setAttribute('aria-expanded','false');toggle.setAttribute('aria-controls','btBox');
    if(flat)stage.append(toggle);else stage.querySelector('#bNorth').after(toggle);
    let timer=0,lastRender=0,previous=-1;
    let box,pad,mode='live',compact=false,first,manual=0,lastKey,unit,code=0,reading,slices;
    const q=selector=>box.querySelector(selector);
    const group=c=>[1,3,4,9].includes(c)?'Đông tứ mệnh':'Tây tứ mệnh';
    function setup(){
      box=document.createElement('section');box.id='btBox';box.hidden=true;
      box.setAttribute('aria-label','La bàn Bát trạch');
      box.innerHTML=`
        <header><b>Bát trạch</b><button type="button" data-mini aria-label="Thu gọn">−</button><button type="button" data-exit aria-label="Đóng Bát trạch">×</button></header>
        <div class="bt-body">
          <div class="bt-profile"><select aria-label="Cung mệnh" data-kua><option value="0">Chọn cung mệnh</option>${codes.map((n,i)=>'<option value="'+n+'">'+trigrams[i]+' · '+group(n)+'</option>').join('')}</select>
          <button type="button" data-birth aria-expanded="false">Năm sinh</button></div>
          <div class="bt-birth" hidden>
            <div class="bt-row"><input data-year type="number" min="1900" max="2099" inputmode="numeric" placeholder="Năm âm lịch" aria-label="Năm sinh âm lịch">
            <select data-sex aria-label="Giới tính"><option value="">Giới tính</option><option value="m">Nam</option><option value="f">Nữ</option></select></div>
            <small data-guide>Năm âm lịch, tính từ Tết. Dữ liệu chỉ dùng trên máy.</small>
          </div>
          ${dial()}
        </div>
        <div class="bt-read"><span data-bt-mode></span><strong data-value></strong></div>
        <div class="bt-body">
          <div class="bt-row"><button type="button" data-live>${flat?'Bắc':'Góc nhìn'}</button><button type="button" data-measure>Đo 2 điểm</button><button type="button" data-enter>Nhập độ</button></div>
          <label data-angle hidden>Phương vị (°)<input type="number" min="0" max="359.99" step="any" inputmode="decimal" placeholder="0 – 359,99"></label>
          <small data-note></small>
          <small>Tham khảo phong thủy · Bắc địa lý 0°</small>
        </div>`;
      pad=document.createElement('div');pad.id='btMeasure';pad.hidden=true;
      pad.innerHTML='<div><span role="status"></span><button type="button">Hủy</button></div><i></i>';
      stage.append(box,pad);slices=[...box.querySelectorAll('.bt-slice')];
      q('[data-exit]').onclick=close;
      q('[data-mini]').onclick=()=>{setCompact(!compact);box.scrollTop=0};
      q('[data-birth]').onclick=()=>{
        const area=q('.bt-birth');area.hidden=!area.hidden;
        q('[data-birth]').setAttribute('aria-expanded',String(!area.hidden));
        if(!area.hidden)q('[data-year]').focus();box.scrollTop=0;
      };
      q('[data-kua]').onchange=()=>{
        box.scrollTop=0;q('.bt-birth').hidden=true;q('[data-birth]').setAttribute('aria-expanded','false');
        q('[data-year]').value='';q('[data-sex]').value='';q('[data-guide]').textContent='Năm âm lịch, tính từ Tết. Dữ liệu chỉ dùng trên máy.';
        profile(+q('[data-kua]').value);
      };
      function birth(){
        const c=kua(q('[data-year]').valueAsNumber,q('[data-sex]').value);
        q('[data-guide]').textContent=c?'Cung '+trigrams[codes.indexOf(c)]+' · '+group(c):'Nhập năm âm lịch 1900–2099 và chọn giới tính.';
        profile(c);
      }
      q('[data-year]').oninput=birth;q('[data-sex]').onchange=birth;
      q('[data-live]').onclick=()=>{setMode('live');box.scrollTop=0};
      q('[data-measure]').onclick=begin;
      q('[data-enter]').onclick=()=>{setMode('input');q('[data-angle] input').focus();box.scrollTop=box.scrollHeight};
      q('[data-angle] input').oninput=e=>{manual=e.target.valueAsNumber;update()};
      pad.querySelector('button').onclick=cancel;
      pad.onclick=pick;
      box.onkeydown=e=>{if(e.key!=='Escape')e.stopPropagation()};
      document.addEventListener('keydown',e=>{
        if(!isOpen())return;
        if(!pad.hidden&&e.key.startsWith('Arrow')){e.preventDefault();e.stopImmediatePropagation();return}
        if(e.key!=='Escape')return;
        e.preventDefault();e.stopImmediatePropagation();
        if(!pad.hidden)cancel();else close();
      },true);
      new ResizeObserver(()=>{if(!pad.hidden)cancel()}).observe(stage);
      profile(0);
    }
    function profile(n){
      code=n;q('[data-kua]').value=String(n);
      slices.forEach((s,i)=>{
        const idx=star(code,i);
        s.dataset.tone=idx<0?'neutral':idx<4?'good':'bad';
        s.lastElementChild.textContent=idx<0?trigrams[i]:stars[idx];
      });
      reading=null;update();
    }
    function setCompact(val){
      compact=val;reading=null;box.classList.toggle('bt-mini',val);
      q('[data-mini]').textContent=val?'＋':'−';q('[data-mini]').setAttribute('aria-label',val?'Mở rộng':'Thu gọn');update();
    }
    function setMode(next){
      mode=next;reading=null;
      const input=q('[data-angle] input');
      q('[data-angle]').hidden=mode!=='input';
      if(next==='input'){manual=NaN;input.value=''}
      for(const [key,m] of [['live','live'],['measure','measured'],['enter','input']])
        q('[data-'+key+']').setAttribute('aria-pressed',String(mode===m));
      q('[data-note]').textContent=mode==='live'
        ?(flat?'Bản đồ 2D giữ Bắc ở trên. Đo 2 điểm để tra hướng.':'Kim chỉ hướng nhìn. Đo từ trong căn ra cửa để tra hướng cửa.')
        :mode==='input'?'Nhập góc đã biết theo chiều kim đồng hồ từ Bắc.':'Hướng từ điểm 1 ra điểm 2, phụ thuộc mặt bằng và vị trí chạm.';
      update();
    }
    function isOpen(){return toggle.getAttribute('aria-expanded')==='true'}
    function update(){
      if(!isOpen())return;
      const a=mode==='live'?(flat?0:frame.bearingFor(heading())):manual;
      const valid=Number.isFinite(a)&&a>=0&&a<360;
      const direction=valid?sector(a):-1;
      const degrees=valid?(Math.min(3599,Math.floor(a*10+1e-8))/10).toFixed(1).replace('.',',')+'°':'—';
      if(reading===degrees)return;
      const changed=reading==null || direction!==previous;
      reading=degrees;previous=direction;
      const idx=star(code,direction);
      const title=mode==='live'?(flat?'Bản đồ 2D':'Hướng nhìn'):mode==='input'?'Nhập tay':'Đo 1 → 2';
      if(changed)q('[data-bt-mode]').textContent=unit?unit+' · '+title:title;
      const value=q('[data-value]');
      value.textContent=valid?degreeText():'Nhập góc từ 0° đến dưới 360°';
      function degreeText(){return degrees+' '+names[direction]+(idx<0?'':' · '+stars[idx])}
      if(changed)value.dataset.tone=idx<0?'neutral':idx<4?'good':'bad';
      if(compact)return;
      if(changed)slices.forEach((s,i)=>s.classList.toggle('bt-current',i===direction));
      q('.bt-deg').textContent=degrees;
      if(changed)q('.bt-name').textContent=valid?names[direction]:'';
      if(changed)q('.bt-hand').style.display=valid?'':'none';
      if(valid)q('.bt-hand').setAttribute('transform','rotate('+a+')');
    }
    function refresh(){
      if(!isOpen())return;
      const {key,label}=context();
      if(key!==lastKey){
        lastKey=key;unit=label;manual=0;q('[data-angle] input').value='';
        pad.hidden=true;box.hidden=false;first=null;setMode('live');
      }else update();
    }
    function begin(){
      freeze();first=null;pad.querySelector('i').hidden=true;
      pad.querySelector('span').textContent='1 / 2 · Chạm điểm đầu bên trong căn';
      box.hidden=true;pad.hidden=false;
      pad.querySelector('button').focus({preventScroll:true});
    }
    function cancel(){
      first=null;pad.hidden=true;box.hidden=false;q('[data-measure]').focus({preventScroll:true});update();
    }
    function pick(e){
      if(e.target!==pad)return;
      const el=pad.querySelector('span'),r=pad.getBoundingClientRect();
      const a=ground(e.clientX,e.clientY);
      if(!a||!a.every(Number.isFinite)){el.textContent='Chọn điểm nằm trên mặt bằng hoặc nền bản đồ.';return}
      if(!first){
        first={a,x:e.clientX,y:e.clientY};
        const dot=pad.querySelector('i');dot.hidden=false;
        dot.style.left=(first.x-r.left)+'px';dot.style.top=(first.y-r.top)+'px';
        el.textContent='2 / 2 · Chạm điểm phía ngoài, theo hướng cần đo';
        return;
      }
      const angle=flat?wrap(Math.atan2(e.clientX-first.x,first.y-e.clientY)*180/Math.PI):azimuth(first.a,a,frame);
      if(angle===null||Math.hypot(first.x-e.clientX,first.y-e.clientY)<12){
        el.textContent='Hai điểm quá gần. Chọn điểm thứ hai xa hơn.';return;
      }
      manual=angle;cancel();setMode('measured');box.scrollTop=0;
    }
    function close(){
      pad.hidden=box.hidden=true;first=null;
      toggle.setAttribute('aria-pressed','false');toggle.setAttribute('aria-expanded','false');
      toggle.focus({preventScroll:true});
    }
    toggle.onclick=()=>{
      if(isOpen()){close();return}
      if(!box)setup();
      toggle.setAttribute('aria-expanded','true');toggle.setAttribute('aria-pressed','true');
      box.hidden=false;box.scrollTop=0;lastKey=null;setCompact(false);refresh();
    };
    stage.addEventListener('click',e=>{
      if(isOpen()&&pad.hidden&&e.target.closest('.nat-cam'))close();
    });
    // Camera vẫn vẽ theo khung hình. Chỉ đọc lại góc khi kim đang theo camera.
    // Luôn cập nhật lần cuối khi người dùng ngừng kéo.
    function onFrame(){
      if(mode!=='live'||!box||box.hidden||timer)return;
      const delay=lastRender+(compact?125:80)-performance.now();
      if(delay<=0)paintHeading();
      else timer=setTimeout(paintHeading,delay);
    }
    function paintHeading(){
      timer=0;
      if(mode!=='live'||box.hidden)return;
      lastRender=performance.now();
      update();
    }
    return {update:onFrame,refresh};
  }
  return {mount,kua,sector,azimuth,star};
})();
