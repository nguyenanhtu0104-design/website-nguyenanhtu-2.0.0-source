// Sau khi build, kiểm tra phép đổi phương vị với cả nền Bắc ở trên và ảnh đã xoay.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const read=p=>readFileSync('dist/assets/tools/'+p,'utf8');
const window={};
vm.runInNewContext(read('shared/nat-camera.js'),{window});
const close=(a,b)=>assert(Math.abs(a-b)<1e-7,a+' khác '+b);
for(const id of ['nam-mekong','casa-blanca']){
  const code=read(id+'/showroom.js');
  const geo=vm.runInNewContext(code.slice(code.indexOf('const geo = {'),code.indexOf('function sunNow()'))+';geo',
    {PLAN_H:540,rad:x=>x*Math.PI/180});
  const ref=JSON.parse(read(id+'/georef.json'));
  assert(geo.init(ref));
  const frame=window.natMapFrame(geo);
  close(frame.yawN*180/Math.PI,-ref.huong.bacSoVoiTrucDocAnh);
  for(let a=0;a<360;a++){
    const yaw=frame.yawFor(a);
    const [lat,lon]=geo.latLon(geo.wx0-Math.sin(yaw)*200,geo.wy0+Math.cos(yaw)*200);
    const measured=Math.atan2((lon-geo.lon0)*geo.mLon,(lat-geo.lat0)*geo.mLat);
    close(Math.sin(measured-a*Math.PI/180),0);
    close(Math.cos(measured-a*Math.PI/180),1);
    for(const n of [-5,0,3])close((frame.bearingFor(yaw+2*n*Math.PI)-a+540)%360,180);
  }
}
console.log('PASS Bắc địa lý · 720 phương vị, kiểm tra ngược qua kinh độ và vĩ độ.');
