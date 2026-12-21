// Chạy sau build. Kiểm tra cấu trúc và ảnh, chưa thay thế bước biên tập.
import assert from 'node:assert/strict';
import {existsSync,readFileSync} from 'node:fs';
const read=path=>readFileSync(path,'utf8');
const keys=['norton-park',...Object.keys(JSON.parse(read('data/project-profiles.json'))),...Object.keys(JSON.parse(read('data/project-tools-extra.json')))];
let pictures=0,drawings=0;
for(const slug of keys){
  const html=read('dist/cam-nang/'+slug+'/index.html');
  const body=html.split('id="pBody"')[1].split('</article>')[0];
  assert.deepEqual([...body.matchAll(/id="sec-(\d+)"/g)].map(m=>m[1]),['01','02','03','04'],slug);
  assert.doesNotMatch(body,/<!-- project-(?:plates|links) -->|<img [^>]*data-img=/,slug);
  const images=body.match(/<img [^>]+>/g)||[];
  assert(images.length>0,slug);
  for(const tag of images){
    const src=tag.match(/ src="([^"?]+)/)?.[1];
    assert(src&&existsSync('dist'+src)&&/ alt="[^"]+"/.test(tag),slug+' '+src);
  }
  pictures+=images.length;
  const examples=[...body.matchAll(/class="nat-steps">(.+?)<\/div>/g)];
  for(const block of examples){
    const urls=[...block[1].matchAll(/href="([^"]+)"/g)].map(m=>new URL(m[1].replaceAll('&amp;','&'),'https://nguyenanhtu.vn'));
    assert.equal(urls.length,2,slug);
    assert(urls[0].searchParams.get('can'),slug);
    assert.equal(urls[0].searchParams.get('can'),urls[1].searchParams.get('can'),slug);
    for(const u of urls)assert(existsSync('dist'+u.pathname+'index.html'),slug+' '+u.pathname);
  }
  if(body.includes('class="nat-examples"'))drawings++;
  if(slug==='park-village'){
    assert(images.length>=12 && images.filter(i=>i.includes('/articles/park-village/')).length>=5);
    assert(examples.length>=4);
    assert(body.includes('V96-C00.11')&&body.includes('V96-C00.03'));
  }
}
assert(keys.length>=33&&drawings>=11);
console.log('✓ '+keys.length+' bài · '+pictures+' hình trong bài · '+drawings+' bài dùng bản vẽ từ trang mặt bằng');
