/* Điều hướng hồ sơ và các công cụ Norton Park trong cùng thẻ. */
(() => {
  'use strict';
  const home='/cam-nang/norton-park/', base='/assets/tools/norton-park-';
  const calc=base+'bang-tinh/', plan=base+'mat-bang/', scene=base+'sa-ban/index.html', list='/tim-nha/';
  const here=new URL(location.href), page=here.pathname.replace(/index\.html$/,'');
  const article=page===home, inventory=page===list, model=page===base+'sa-ban/';
  if(inventory && here.hash!=='#norton-park') return;
  const q=here.searchParams, key='nat.norton.return.', valid=/^B[123]\.(?:[1-9]|1[0-9]|12[AB])\.[1-9]\d?$/;
  let id=q.get('np')||'', can=q.get('can')||'', method=q.get('pt')||'';
  if(!/^[a-z0-9-]{8,60}$/.test(id)) id='';
  function read(){
    try{
      const data=JSON.parse(sessionStorage.getItem(key+id)), u=new URL(data.url,location.origin);
      if(u.origin===location.origin && u.pathname===home && Date.now()-data.time<86400000) return data;
    }catch{}
  }
  function save(data){try{sessionStorage.setItem(key+id,JSON.stringify(data))}catch{}}
  function current(){
    if(model){
      can=new URLSearchParams(location.hash.slice(1)).get('can')||'';
      method=document.querySelector('[data-pttt][aria-expanded=true]')?.dataset.pttt||method;
    }
    return {can:valid.test(can)?can:'',pt:/^pt0[1-5]$/.test(method)?method:''};
  }
  function update(code,pt){
    can=code||''; if(pt!==undefined)method=pt;
    const state=current();
    const data=read(); if(data) save({...data,...state});
    return state;
  }
  window.NortonRoute={update,current};
  if(article){
    const data=read();
    if(data){
      can=data.can;method=data.pt;
      history.replaceState({...history.state,natReader:data.entry},'',data.url);
      const restore=()=>{
        for(const i of data.open||[]) {const d=document.querySelectorAll('#pBody details')[i];if(d)d.open=true}
        const anchor=document.querySelectorAll('#pBody a')[data.link];
        const y=anchor?anchor.getBoundingClientRect().top+scrollY-data.offset:data.y;
        window.scrollTo({top:y,behavior:'instant'});
      };
      restore();
      addEventListener('pageshow',async e=>{
        if(!e.persisted){await document.fonts?.ready;requestAnimationFrame(restore)}
      },{once:true});
      try{sessionStorage.removeItem(key+id)}catch{}
    }
    addEventListener('pageshow',e=>{if(e.persisted){const d=read();if(d){can=d.can;method=d.pt}}});
  }
  function route(a){
    const u=new URL(a.href,location.origin);
    if(u.origin!==location.origin)return;
    if(inventory && location.hash!=='#norton-park')return;
    if(!article && u.pathname===home){
      const data=read(); update(can);
      const back=new URL(data?.url||home+'#sec-02',location.origin);
      if(data){back.searchParams.set('np',id);back.hash=''}
      return back;
    }
    if(![calc,plan,scene].includes(u.pathname) && !(u.pathname===list && u.hash==='#norton-park'))return;
    if(article){
      id=Date.now().toString(36)+'-'+Math.random().toString(36).slice(2);
      save({entry:history.state?.natReader||{depth:history.length,internal:document.referrer?.startsWith(location.origin+'/')},
        url:location.pathname+location.search+location.hash,time:Date.now(),y:scrollY,
        link:[...document.querySelectorAll('#pBody a')].indexOf(a),offset:a.getBoundingClientRect().top,
        open:[...document.querySelectorAll('#pBody details')].flatMap((d,i)=>d.open?[i]:[]),...current()});
    }
    const s=current();
    if(id)u.searchParams.set('np',id);
    if(s.can && u.pathname===scene)u.hash='can='+s.can;
    else if(s.can && !u.searchParams.has('can'))u.searchParams.set('can',s.can);
    if(s.pt && !u.searchParams.has('pt'))u.searchParams.set('pt',s.pt);
    return u;
  }
  document.addEventListener('click',e=>{
    if(e.defaultPrevented||e.button!==0||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    const a=e.target.closest('a[href]');if(!a)return;
    const url=route(a);if(!url)return;
    e.preventDefault();
    if(article)location.assign(url.href);
    else window.top.location.replace(url.href);
  });
  if(model){
    const pt=current().pt;
    if(pt){
      const obs=new MutationObserver(()=>{
        const b=document.querySelector('[data-pttt="'+pt+'"]');
        if(b){obs.disconnect();if(b.getAttribute('aria-expanded')==='false')b.click()}
      });
      obs.observe(document.body,{subtree:true,childList:true});setTimeout(()=>obs.disconnect(),10000);
    }
  }
})();
