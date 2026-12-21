// Kết nối các bảng tính riêng với bản vẽ, giữ công thức của từng dự án.
(()=>{
 const $=s=>document.querySelector(s),query=new URLSearchParams(location.search);
 const dir=location.pathname.split('/')[3],slug=document.currentScript.dataset.slug;
 const field=()=>$(({'nam-mekong-bang-tinh':'#sU','sala-bang-tinh':'#ma','global-city-bang-tinh':'#can','solaria-rise-bang-tinh':'#can','imperia-sensa-park-bang-tinh':'#unitSel'})[dir]||'#unitInp');
 const nav=document.createElement('nav');
 nav.className='project-counterpart';
 nav.style.cssText='display:flex;gap:8px 20px;align-items:center;justify-content:space-between;flex-wrap:wrap;background:#303329;padding:6px max(12px,calc((100% - 1120px)/2));font:600 14px/1.4 system-ui';
 const back=document.createElement('a'),plan=document.createElement('a');
 back.className='back';back.textContent='← Về hồ sơ';plan.textContent='Mặt bằng & layout →';
 for(const el of [back,plan])el.style.cssText='display:flex;align-items:center;min-height:44px;color:#f4d6a3;text-decoration:none';
 function sync(){
  let target=slug;
  if(dir==='sala-bang-tinh')target=($('#leadDa')?.value||query.get('da')||'sarene')+'-sala';
  if(dir==='global-city-bang-tinh'){
   const projects=['masteri-cosmo-central','masteri-park-place','lumiere-midtown','masteri-grand-view'];
   const idx=Number($('#khu .on')?.dataset.k);
   const sub=projects.includes(query.get('hs'))||['mcc','mpp','lmt','mgv'].includes(query.get('khu'));
   target=idx===4?'global-city-ct2':sub&&projects[idx]?projects[idx]:'global-city';
  }
  const u=new URL('/assets/tools/'+target+'-mat-bang/',location.origin),v=field()?.value?.trim();
  if(v)u.searchParams.set('can',v);
  const t=dir==='celesta-gold-bang-tinh'&&typeof CURT!=='undefined'?(CURT==='4'?'4':'5–24'):$('#tang')?.value;
  if(t)u.searchParams.set('tang',t);
  plan.href=u.href;
  if(!back.hasAttribute('href'))back.href='/cam-nang/'+target+'/'+(/^(masteri-|lumiere-)/.test(target)?'#pBody':'#sec-02');
 }
 sync();nav.append(back,plan);document.body.prepend(nav);
 plan.addEventListener('click',sync);
 addEventListener('beforeprint',()=>nav.style.display='none');
 addEventListener('afterprint',()=>nav.style.display='flex');
 addEventListener('load',async()=>{
  const c=query.get('can');
  if(c){
   if(dir==='imperia-sensa-park-bang-tinh')window.pick(c);
   if(dir==='palm-river-bang-tinh'||dir==='celesta-gold-bang-tinh'){
    window.setMode('code');
    if(dir==='celesta-gold-bang-tinh')window.showPlan(query.get('tang')==='4'?'4':'5');
    $('#codeInp').value=c;window.onCode(c);
   }
   if(dir==='the-gio-bang-tinh'){
    const list=$('#ghSel');list.value=c;
    if(list.value)window.onGH(c);
    else{
     const r=await fetch('/assets/tools/the-gio-sa-ban/can-ho.json').then(res=>res.json()).then(d=>d.can.find(a=>a.ma===c)).catch(()=>null);
     if(r){
      for(const [name,val] of [['unitInp',r.ma],['typeInp',r.loai],['areaInp',r.timTuong],['priceInp','']]){
       const el=$('#'+name);el.value=val??'';el.dispatchEvent(new Event('input',{bubbles:true}));
      }
      $('#gh-info').textContent='Mã trên mặt bằng · Nhập giá của căn để tính.';
     }
    }
   }
  }
  sync();
 });
})();
