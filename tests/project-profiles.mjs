// Chạy sau node scripts/build.mjs. Mô phỏng DOM tối thiểu để kiểm tra đường đi cùng thẻ.
import assert from 'node:assert/strict';
import vm from 'node:vm';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(p,'utf8'),json=p=>JSON.parse(read(p));
const profiles=json('data/project-profiles.json'),directory=json('dist/tim-nha/projects.json');
const route=read('dist/assets/js/project-route.js'),domain='https://nguyenanhtu.vn';
const storage=new Map(),stocks=new Set();
const tick=()=>new Promise(resolve=>setImmediate(resolve));
const targetFile=href=>'dist'+href.split(/[?#]/)[0].replace(/\/$/,'/index.html');
let picked=0,plans=0;
function visit(path,slug,hrefs=[],pos=0){
  const location=new URL(path,domain),listeners={};
  const node=()=>({style:{},setAttribute(){},hasAttribute:()=>false,
    getBoundingClientRect:()=>({top:1000-pos}),closest:()=>true,click(){}});
  const anchors=hrefs.map(href=>Object.assign(node(),{href:new URL(href,domain).href}));
  const select=()=>({replaceChildren(...opts){this.options=opts}});
  const controls=[select(),select()],message={};
  const p=profiles[slug];
  const panel={open:false,addEventListener:(event,fn)=>listeners.toggle=fn,
    dataset:{stock:p?.stock,group:p?.group||''},querySelectorAll:()=>controls,querySelector:()=>message};
  const summary=slug&&{dataset:{hs:slug},querySelector:s=>s==='.hs-select'?(p.stock?panel:null):s==='[data-hs-scene]'?anchors.find(a=>a.href.includes(p.scene)):anchors.find(a=>a.href.includes('-bang-tinh'))};
  const document={body:{append:b=>{env.back=b}},createElement:node,addEventListener:(e,f)=>listeners[e]=f,
    querySelector:s=>s==='.hs-summary'?summary:null,querySelectorAll:s=>s==='#pBody a'?anchors:s==='#pBody details'?[panel]:[]};
  const env={location,document,URL,URLSearchParams,controls,anchors,panel,listeners,message,
    Option:function(text,value){this.value=value},fetch:async url=>({ok:true,json:async()=>json('dist'+url)}),
    scrollTo:({top})=>env.y=top,scrollY:pos,addEventListener(){},history:{replaceState:(s,t,u)=>env.restore=u},
    sessionStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)}};
  env.top=env.window=env;
  location.assign=location.replace=url=>env.next=new URL(url);
  vm.runInNewContext(route,env);
  env.go=a=>{listeners.click({button:0,target:{closest:()=>a},preventDefault(){}});return env.next};
  return env;
}
for(const [k,p] of Object.entries(profiles)){
  assert(directory[k]?.published,k);
  const path='/cam-nang/'+k+'/',html=read('dist'+path+'index.html');
  assert.deepEqual(Array.from(html.matchAll(/<h2 class="p-sec" id="sec-(\d+)"/g),m=>m[1]),['01','02','03','04'],k);
  assert(html.includes('id="secNav"')&&html.includes('id="asideNav"')&&html.includes('p-facts'),k);
  assert(html.includes('href="/tim-nha/#'+k+'"'),k);
  // Dự án chờ Tú gửi SWOT, chấm điểm: mục 04 ghi "Đang hoàn thiện" (RULE-Norton-Park §7).
  const muc4=html.slice(html.indexOf('id="sec-04"'));
  assert(muc4.includes('swot-grid')||(['setia-edenia','elyse-island','the-aspira','midori-the-nest','midori-the-ten','gladia-khang-dien-keppel-land','gladia-by-the-waters','mt-eastmark-city','mizuki-park','la-home','serena-riverside','acadia-lavila','westique','berkley-residences','sunwah-pearl','metropole-thu-thiem','the-empire-city','suro-collection-saigon','the-river-thu-thiem','eco-retreat','the-harmonie'].includes(k)&&muc4.includes('Đang hoàn thiện')),k);
  const d=html.split('id="sec-02"')[1].split('id="sec-03"')[0];
  assert(d.includes('data-hs="'+k+'"')&&!d.includes('<!-- project-summary -->'),k);
  if(p.jump)assert(d.includes('id="'+p.jump+'"')&&d.includes('href="#'+p.jump+'"'),k);
  for(const row of p.payments||[]){assert.equal(row.slice(1).reduce((a,b)=>a+b),100,k);plans++}
  assert.equal((d.match(/class="np-method"/g)||[]).length,p.payments?.length||0,k);
  const hrefs=Array.from(d.match(/<nav class="np-links"[\s\S]+?<\/nav>\s*<nav class="np-links hs-extra"[\s\S]+?<\/nav>/)[0].matchAll(/href="([^"]+)"/g),m=>m[1]);
  const origin=path+'?nguon=kiemthu#sec-02';
  for(const href of hrefs.filter(x=>x.startsWith('/')).concat('/tim-nha/#'+k)){
    assert(read(targetFile(href)).includes('project-route.js'),href);
    const page=visit(origin,k,hrefs.concat(href),695),destination=page.go(page.anchors.at(-1));
    assert.equal(destination.searchParams.get('hs'),k);
    const tool=visit(destination);
    const dest=tool.go(tool.back);
    assert.equal(dest.hash,'','Không cuộn về đầu mục khi trở về '+k);
    const returned=visit(dest,k,hrefs.concat(href));
    assert.equal(returned.restore,origin,k);assert.equal(returned.y,695,k);
  }
  if(p.stock){
    stocks.add(p.stock);
    const a=visit(origin,k,hrefs,385);a.panel.open=true;await a.listeners.toggle();
    const [tower,unit]=a.controls;
    const group=p.group?.split(',');
    const rows=json('assets/tools/'+p.stock+'/can-ho.json').can.filter(r=>!group||group.includes(r.phanKhu));
    const actual=[];
    for(const o of tower.options.slice(1)){
      tower.value=o.value;tower.onchange();
      for(const c of unit.options.slice(1))actual.push(c.value);
    }
    assert.deepEqual(actual.sort(),rows.map(x=>x.ma).sort(),k);
    const r=rows.at(-1);tower.value=r.toa;tower.onchange();unit.value=r.ma;unit.onchange();
    const scene=a.anchors.find(l=>l.href.includes(p.scene));
    const next=a.go(scene);
    assert.equal(decodeURIComponent(next.hash),'#can='+r.ma,k);
    if(['nam-mekong-grand-plaza','skysolis','global-city'].includes(k))assert.equal(new URL(a.anchors[0].href).searchParams.get('can'),r.ma,k);
    const tool=visit(next),back=visit(tool.go(tool.back),k,hrefs);await tick();
    assert(back.panel.open);assert.equal(back.controls[1].value,r.ma,k);assert.equal(back.y,385);
    picked++;
  }
}
for(const a of json('data/articles.json')){
  if(a.category!=='du-an-chon-loc'||a.status==='published')continue;
  const body=read('dist/cam-nang/'+a.slug+'/index.html');
  assert(!body.includes('hs-summary')&&body.includes('noindex'),a.slug);
}
console.log(Object.keys(profiles).length,'hồ sơ đủ 4 mục,',plans,'lịch đủ 100%,',picked,'bộ chọn trên',stocks.size,'sa bàn. Đạt kiểm tra điều hướng mô phỏng.');
