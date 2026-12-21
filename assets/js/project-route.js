// Điều hướng trong cùng thẻ. Chỉ lưu ngữ cảnh đọc, không lưu thông tin người mua.
(() => {
  'use strict';
  if (window.top !== window) return;
  const page = new URL(location.href);
  const params = page.searchParams;
  const summary = document.querySelector('.hs-summary')||document.querySelector('.hs-tools');
  const home = summary?.dataset.hs;
  const get = s => document.querySelector(s);
  const defaults = {
    'solaria-rise-bang-tinh':'solaria-rise','habitat-sa-ban':'habitat',
    'nam-mekong-bang-tinh':'nam-mekong-grand-plaza','artisan-park-bang-tinh':'artisan-park',
    'skysolis-bang-tinh':'skysolis','celesta-gold-bang-tinh':'celesta-gold',
    'palm-river-bang-tinh':'palm-river','imperia-sensa-park-bang-tinh':'imperia-sensa-park',
    'the-gio-bang-tinh':'the-gio-riverside','waterpoint-sa-ban':'water-point',
    'salacia-villas-sa-ban':'salasia-phu-my',
    'global-city-bang-tinh':({ct2:'global-city-ct2',mcc:'masteri-cosmo-central',mpp:'masteri-park-place',lmt:'lumiere-midtown',mgv:'masteri-grand-view'})[params.get('khu')]||'global-city',
    'sala-bang-tinh':({sarene:'sarene-sala',savila:'savila-sala'})[params.get('da')]||'sala-dai-quang-minh'
  };
  const dir=page.pathname.match(/^\/assets\/tools\/([a-z0-9-]+)\//)?.[1];
  const slug=home||params.get('hs')||document.body.dataset?.project||defaults[dir];
  if (!slug || !/^[a-z0-9-]+$/.test(slug) || slug==='norton-park') return;
  const path='/cam-nang/'+slug+'/';
  const key='nat.hs.'+slug;
  function read(){
    try{
      const d=JSON.parse(sessionStorage.getItem(key)),u=new URL(d.url,location.origin);
      if(u.origin===location.origin && u.pathname===path && Date.now()-d.time<86400000)return d;
    }catch{}
  }
  function write(d){try{sessionStorage.setItem(key,JSON.stringify(d))}catch{}}
  const prior=params.get('hs')===slug?read():null;
  const state=prior||{url:path+(/^(habitat$|masteri-|lumiere-)/.test(slug)?'#pBody':'#sec-02'),time:Date.now()};
  const links=()=>[...document.querySelectorAll('#pBody a')];
  const panels=()=>[...document.querySelectorAll('#pBody details')];
  let back;
  if(!home){
    const u=new URL(state.url,location.origin);
    if(prior){u.searchParams.set('hs',slug);u.hash=''}
    back=get('.project-counterpart .back')||get('a.tb.back')||get('a#back')||get('a.back[href^="/cam-nang/"]');
    if(!back){
      back=document.createElement('a');
      back.textContent='← Về hồ sơ';
      back.style.cssText='position:fixed;bottom:calc(14px + env(safe-area-inset-bottom));left:12px;z-index:9050;background:#17231f;color:#f3d7a5;border:1px solid #938260;border-radius:22px;padding:11px 15px;font:600 14px/1.4 system-ui;text-decoration:none';
      document.body.append(back);
      addEventListener('beforeprint',()=>back.hidden=true);
      addEventListener('afterprint',()=>back.hidden=false);
    }
    back.href=u.href;
    back.setAttribute('aria-label','Về hồ sơ '+(state.title||slug));
    if(prior && dir && dir.endsWith('-bang-tinh') && state.methodDir===dir && state.method!=null && !params.has('pt')){
      addEventListener('load',()=>requestAnimationFrame(()=>{
        const tabs=document.querySelectorAll('.pt-tab');
        if(tabs.length)tabs[state.method]?.click();
        else get('[data-pt="'+state.method+'"]')?.click();
      }),{once:true});
    }
    if(prior && page.pathname==='/ban-tinh-tai-chinh/')get('[data-tab="loan"]')?.click();
  }
  function restore(){
    if(!prior||!home)return;
    const a=links()[prior.link];
    if(a)window.scrollTo({top:a.getBoundingClientRect().top+scrollY-prior.offset,behavior:'instant'});
    else if(Number.isFinite(prior.y))window.scrollTo({top:prior.y,behavior:'instant'});
  }
  if(home && prior){
    history.replaceState({...history.state,natReader:state.entry},'',state.url);
    const all=panels();
    for(const i of prior.open||[])if(all[i])all[i].open=true;
    restore();
    // Ảnh tải chậm phía trên có thể đẩy liên kết khỏi vị trí đã lưu.
    let stopped=false;
    const watcher=window.ResizeObserver?new ResizeObserver(()=>{if(!stopped)restore()}):null;
    watcher?.observe(get('#pBody')||document.body);
    function stop(){stopped=true;watcher?.disconnect()}
    for(const ev of ['touchstart','pointerdown','wheel','keydown','pagehide'])addEventListener(ev,stop,{once:true,passive:true});
    // Căn sau khi trình duyệt xử lý xong neo URL và bố cục trang.
    addEventListener('pageshow',async e=>{
      if(!e.persisted){
        // Một số trình duyệt vẫn cuộn theo neo sau sự kiện pageshow.
        for(const delay of [120,360,800])setTimeout(()=>{if(!stopped)restore()},delay);
        setTimeout(stop,3000);
        await document.fonts?.ready;
        requestAnimationFrame(()=>{if(!stopped)restore()});
      }
    },{once:true});
  }
  const picker=summary?.querySelector('.hs-select');
  if(picker){
    picker.hidden=false;
    const info=picker.querySelector('[role=status]');
    const [tower,unit]=picker.querySelectorAll('select');
    const scene=summary.querySelector('[data-hs-scene]');
    const calc=summary.querySelector('[data-hs-calc]');
    const paired=!!calc;
    const floorLink=get('[data-hs-plan]');
    async function init(){
      if(!picker.open || picker.dataset.started)return;
      picker.dataset.started='1';
      info.textContent='Đang tải danh sách căn…';
      try{
        const res=await fetch('/assets/tools/'+picker.dataset.stock+'/can-ho.json');
        if(!res.ok)throw Error();
        const data=await res.json();
        const groups=picker.dataset.group.split(',').filter(Boolean);
        const rows=data.can.filter(r=>!groups.length||groups.includes(r.phanKhu));
        if(!rows.length)throw Error();
        const set=(el,values,placeholder)=>el.replaceChildren(new Option(placeholder,''),...values.map(v=>new Option(v,v)));
        const initial=rows.find(r=>r.ma===state.can);
        set(tower,[...new Set(rows.map(r=>r.toa))],'Chọn tháp / dãy');
        tower.value=initial?.toa||'';
        const apply=()=>{
          const r=rows.find(i=>i.ma===unit.value);
          state.can=r?.ma||'';
          const u=new URL(scene.href);
          u.hash=r?'can='+encodeURIComponent(r.ma):'';
          scene.href=u.href;
          if(calc && paired){
            const c=new URL(calc.href);
            if(r)c.searchParams.set('can',r.ma);else c.searchParams.delete('can');
            calc.href=c.href;
          }
          if(floorLink){
            const f=new URL(floorLink.href);if(r)f.searchParams.set('can',r.ma);else f.searchParams.delete('can');floorLink.href=f.href;
          }
          if(calc && r && slug==='sarene-sala'){
            const m=r.mau,cc=new URL(calc.href);
            cc.searchParams.set('loai',m.startsWith('1BR')?'1PN':m.endsWith('-ED')?'E'+m[0]:m[0]+m.split('-')[1][0]);calc.href=cc.href;
          }
          const date=data.capNhat?.split('-').reverse().join('/')||'';
          info.textContent=r?r.ma+' · '+(r.mau||r.loai||'')+' · '+(paired?'Mở sa bàn hoặc bản tính theo mã.':'Mở sa bàn để xem vị trí.')+(!r.gia?' Chưa có giá theo mã.':'') :
            rows.length.toLocaleString('vi-VN')+' mã theo dữ liệu '+date+'. Kiểm tra tình trạng còn bán với tư vấn viên.';
        };
        const fill=code=>{
          set(unit,rows.filter(r=>r.toa===tower.value).map(r=>r.ma),'Chọn căn');
          unit.disabled=!tower.value;
          unit.value=code||'';
          apply();
        };
        tower.onchange=()=>fill('');
        unit.onchange=apply;
        fill(initial?.ma);
        if(prior)restore();
      }catch{
        picker.querySelector('.hs-options').hidden=true;
        info.textContent='Chưa tải được mã căn. Anh chị có thể mở sa bàn trực tiếp.';
      }
    }
    picker.addEventListener('toggle',init);
    init();
  }
  document.addEventListener('click',e=>{
    if(e.defaultPrevented||e.button!==0||e.ctrlKey||e.shiftKey||e.metaKey||e.altKey)return;
    const a=e.target.closest('a[href]');
    if(!a || a.hasAttribute('download'))return;
    const dest=new URL(a.href,location.href);
    if(dest.origin!==location.origin)return;
    if(!home && prior && dir?.endsWith('-bang-tinh')){
      const n=[...document.querySelectorAll('.pt-tab')].findIndex(t=>t.classList.contains('active'));
      const idx=n>=0?n:Number(get('#leadPt')?.value)-1;
      if(Number.isInteger(idx)&&idx>=0&&idx<12){state.method=idx;state.methodDir=dir}
    }
    if(!home && (a===back||dest.pathname===path)){
      e.preventDefault();
      if(prior){
        const hash=new URLSearchParams(location.hash.slice(1));
        const now=new URL(location.href).searchParams;
        const field=({'nam-mekong-bang-tinh':'#sU','sala-bang-tinh':'#ma','global-city-bang-tinh':'#can','solaria-rise-bang-tinh':'#can','imperia-sensa-park-bang-tinh':'#unitSel'})[dir]||'#unitInp';
        state.can=hash.get('can')||get(field)?.value||now.get('can')||state.can;
        state.tang=get('#tang')?.value||now.get('tang')||state.tang;
        state.pt=now.get('pt')||state.pt;
        write(state);
      }
      const ret=new URL(state.url,location.origin);
      if(prior){ret.searchParams.set('hs',slug);ret.hash=''}
      location.replace(ret.href);
      return;
    }
    if(!/^\/(?:assets\/tools\/|tim-nha\/|ban-tinh-tai-chinh\/|danh-gia-du-an\/)/.test(dest.pathname))return;
    if(dest.pathname===location.pathname||dest.pathname.includes('norton-park')||dest.hash==='#norton-park')return;
    if(home){
      if(!a.closest('#pBody'))return;
      Object.assign(state,{time:Date.now(),title:get('h1')?.textContent.split('—')[0].trim(),entry:history.state?.natReader||{depth:history.length,internal:document.referrer?.startsWith(location.origin+'/')},
        url:location.pathname+location.search+location.hash,
        y:scrollY,offset:a.getBoundingClientRect().top,link:links().indexOf(a),open:panels().flatMap((d,i)=>d.open?[i]:[])});
    }else if(!prior)return;
    if(page.pathname==='/tim-nha/' && location.hash!=='#'+slug)return;
    if(home && (a.hasAttribute('data-hs-plan')||a.hasAttribute('data-hs-calc'))){
      if(state.can&&!dest.searchParams.has('can')&&(!picker?.open||!picker.dataset.started))dest.searchParams.set('can',state.can);
      if(state.tang)dest.searchParams.set('tang',state.tang);
      if(state.pt)dest.searchParams.set('pt',state.pt);
    }
    if(state.can && !dest.searchParams.has('can') && (
       (slug==='nam-mekong-grand-plaza' && dest.pathname==='/assets/tools/nam-mekong-bang-tinh/') ||
       (slug==='global-city' && dest.pathname==='/assets/tools/global-city-bang-tinh/' && !dest.searchParams.has('khu')) ||
       (slug==='skysolis' && dest.pathname==='/assets/tools/skysolis-bang-tinh/')))dest.searchParams.set('can',state.can);
    if(dest.searchParams.has('pt'))state.pt=dest.searchParams.get('pt');
    if(dest.searchParams.has('can'))state.can=dest.searchParams.get('can');
    if(home && state.can && dest.pathname==='/tim-nha/' && dest.hash==='#'+slug)
      dest.searchParams.set('can',state.can);
    write(state);
    dest.searchParams.set('hs',slug);
    e.preventDefault();
    if(home)location.assign(dest.href);else location.replace(dest.href);
  });
})();
