// Run after build. Direction order is N, NE, E, SE, S, SW, W, NW.
import assert from 'node:assert/strict';
import {readFileSync,readdirSync,existsSync} from 'node:fs';
import vm from 'node:vm';
const root='dist/assets/tools/', read=p=>readFileSync(root+p,'utf8');
const window={};
for(const id of ['camera','bat-trach'])vm.runInNewContext(read('shared/nat-'+id+'.js'),{window});
const {sector,kua,azimuth,star}=window.natBatTrach;
for(const [year,m,f] of [[1900,1,8],[1985,6,9],[1990,1,8],[1995,2,1],[1999,1,8],[2000,9,6],[2004,2,1],[2024,3,3]]){
  assert.equal(kua(year,'m'),m,year+' male');
  assert.equal(kua(year,'f'),f,year+' female');
}
for(const y of [0,1899,2100,NaN,2000.1])assert.equal(kua(y,'f'),0);
assert.equal(kua(2000,''),0);
// Independent table indexed by direction. 0 Sinh khí, 1 Thiên y, 2 Diên niên,
// 3 Phục vị, 4 Họa hại, 5 Ngũ quỷ, 6 Lục sát, 7 Tuyệt mệnh.
const expected={1:'35102746',2:'70456312',3:'16320475',4:'07231564',
  6:'61547203',7:'42765130',8:'53674021',9:'24013657'};
for(let d=0;d<8;d++){
  const a=d*45;
  assert.equal(sector(a-22.5),d);assert.equal(sector(a+22.4999),d);
  assert.equal(sector(a+22.5),(d+1)%8);
  for(const [key,values] of Object.entries(expected))assert.equal(star(+key,d),+values[d],key+'/'+d);
  for(const k of [0,.6196,-1.56]){
    const geo={lat0:0,lon0:0,world:(lat,lon)=>[lat*Math.sin(k)+lon*Math.cos(k),lat*Math.cos(k)-lon*Math.sin(k)]};
    const frame=window.natMapFrame(geo), angle=a*Math.PI/180;
    const p=geo.world(Math.cos(angle),Math.sin(angle));
    assert(Math.abs((azimuth([0,0],p,frame)-a+540)%360-180)<1e-6);
  }
}
assert.equal(azimuth([0,0],[0,0],{}),null);
let count=0;
for(const d of readdirSync(root))for(const f of ['index.html','blanca.html','nam-mekong.html']){
  const p=d+'/'+f;
  if(!existsSync(root+p)||!read(p).includes('nat-camera.js'))continue;
  const html=read(p);count++;
  assert(html.includes('nat-bat-trach.js?v='+JSON.parse(readFileSync('site.config.json')).version),p);
  assert(html.indexOf('nat-bat-trach.js')<html.indexOf('showroom.js'),p);
}
assert.equal(count,29);
console.log('PASS Bát trạch · 64 cung và hướng, biên góc, năm âm lịch, hệ tọa độ và 29 sa bàn.');
