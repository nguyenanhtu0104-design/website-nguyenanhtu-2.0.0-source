// Kiểm thử cổng vào Maps/3D (PROJECT_RULES §21): chạy sau build, không cần mạng.  node tests/cong-vao.mjs
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
const DIST = new URL('../dist', import.meta.url).pathname, HOST = 'https://nguyenanhtu.vn';
let dem = new Map(); globalThis.caches = { default: { match: async (r) => dem.get(r.url)?.clone(), put: async (r, v) => { dem.set(r.url, v); } } };
let mang = []; globalThis.fetch = async (u, o) => { mang.push({ u: String(u), b: JSON.parse(o.body) }); return new Response('{"ok":true}'); };
const kho = await import('../functions/kho/[[tep]].js'), api = await import('../functions/api/cong/[viec].js'), ro = await import('../functions/api/ro-hang.js'), C = await import('../functions/_cong.js');
const env = { SHEET_SECRET: 'thu', SHEET_WEBHOOK_URL: 'https://sheet.test/', RESEND_API_KEY: 'k', MAIL_FROM: 'a', NOTIFY_TO: 'tu@test', ASSETS: { fetch: async (r) => { const f = path.join(DIST, decodeURIComponent(new URL(r.url).pathname)); return fs.existsSync(f) ? new Response(fs.readFileSync(f)) : new Response('', { status: 404 }); } } };
class May { constructor(ip) { this.ip = ip; this.c = {}; }
  h() { return { cookie: Object.entries(this.c).map(([k, v]) => k + '=' + v).join('; '), 'cf-connecting-ip': this.ip, origin: HOST }; }
  nhan(r) { const s = r.headers.get('set-cookie'); if (s) { assert.match(s, /HttpOnly; Secure; SameSite=Lax/); const [, k, v] = s.match(/^([^=]+)=([^;]*)/); this.c[k] = v; } return r; }
  async lay(p, h = {}) { return this.nhan(await kho.onRequestGet({ request: new Request(HOST + '/kho/assets/tools/' + p, { headers: { ...this.h(), ...h } }), env })); }
  async goi(v, b = {}, h = {}) { const cho = []; const r = this.nhan(await api.onRequestPost({ request: new Request(HOST + '/api/cong/' + v, { method: 'POST', headers: { ...this.h(), ...h }, body: JSON.stringify(b) }), env, params: { viec: v }, waitUntil: (p) => cho.push(p) })); await Promise.all(cho); return { s: r.status, ...(await r.json()) }; } }
const phieu = (z, o) => ({ ten: 'Khách Thử', zalo: z, vai: 'o', khuVuc: 'TP.HCM', dongY: true, lienHe: false, t: 5000, trang: 'Maps', ...o });
const T = (d) => d + '-sa-ban/index.html.txt', gio = Date.now;

const a = new May('1.1.1.1');
for (const f of [T('skysolis'), 'skysolis-sa-ban/mat-bang.json', 'ban-do-du-an-hcm/index.html.txt']) assert.equal((await a.lay(f)).status, 401, f);
assert.equal((await ro.onRequestGet({ request: new Request(HOST + '/api/ro-hang?da=skysolis'), env, waitUntil() {} })).status, 401);
for (const [o, l] of [[{ ten: 'a' }, 'ten'], [{ zalo: '0123' }, 'zalo'], [{ zalo: '0999999999' }, 'zalo'], [{ vai: '' }, 'vai'], [{ dongY: false }, 'dong-y'], [{ website: 'x' }, 'thu-lai'], [{ t: 10 }, 'thu-lai']]) assert.equal((await a.goi('vao', phieu('0912345678', o))).error, l);
assert.equal((await a.goi('vao', phieu('0912345678'), { origin: 'https://xau.test' })).s, 403);
assert.equal((await a.goi('vao', phieu('+84 912 345 678'))).ok, true);
assert.equal(mang.length, 1); assert.equal(mang[0].b.phone, '0912345678'); assert.match(mang[0].b.consent, /KHÔNG đồng ý liên hệ/); assert.match(mang[0].b.calc, /xem-them\/#v=/);
const dau = a.c.cong;
// 5 dự án thì dừng; dữ liệu dự án chưa mở thì không đọc được; dùng lại cookie cũ không đếm lại
const ds = ['skysolis', 'norton-park', 'the-gio', 'habitat', 'eaton-park'];
assert.equal((await a.lay('skysolis-sa-ban/mat-bang.json')).status, 403);
for (const d of ds) assert.equal((await a.lay(T(d))).status, 200, d);
assert.equal((await a.lay('skysolis-sa-ban/mat-bang.json')).status, 200);
assert.equal((await a.lay(T('skysolis'))).status, 200);
assert.equal((await a.lay(T('the-marq'))).status, 403);
a.c.cong = dau; assert.equal((await a.lay(T('the-marq'))).status, 403, 'cookie cũ');
assert.equal((await a.goi('da', { da: 'metronas' })).s, 403);
assert.equal((await a.lay('ban-do-du-an-hcm/index.html.txt')).status, 200, 'Maps vẫn mở trong 10 phút');
a.c.cong = dau.slice(0, -2) + 'xx'; assert.equal((await a.lay(T('skysolis'))).status, 401, 'vé giả'); a.c.cong = dau;
// hết 10 phút; cùng máy không mở lại trong ngày; cùng số mở được trên 2 máy
Date.now = () => gio() + 601000;
assert.equal((await a.lay(T('skysolis'))).status, 401);
assert.equal((await a.goi('vao', phieu('0912345679'))).error, 'da-dung');
assert.equal((await new May('2.2.2.2').goi('vao', phieu('0912345678'))).ok, true); assert.equal((await new May('2.2.2.3').goi('vao', phieu('0912345678'))).error, 'da-dung');
mang = mang.slice(0, 1);
await a.goi('ket'); await a.goi('ket'); assert.equal(mang.filter((x) => /Hết lượt, đã xem: skysolis/.test(x.b.doc || '')).length, 1);
// nhắn Zalo → mở tiếp ngay 60 phút, tổng 15 dự án, một lần mỗi ngày; Tú nhận email; khách tiềm năng dùng link 24 giờ
mang = []; const cuXin = a.c.cong; let x = await a.goi('xin'); assert.deepEqual([x.ok, x.con, x.toiDa, x.tiep], [true, 3600, 15, true]);
assert.equal((await a.lay(T('the-marq'))).status, 200, 'xem tiếp ngay'); const tiepC = a.c.cong; a.c.cong = cuXin; x = await a.goi('xin'); assert.equal(x.con, undefined, 'dùng lại cookie cũ không được mở lần hai'); a.c.cong = tiepC;
Date.now = () => gio() + 601000 + 3601000; assert.equal((await a.lay(T('skysolis'))).status, 401); x = await a.goi('xin'); assert.equal(x.con, undefined); assert.equal(mang[0].b.to[0], 'tu@test');
const v = mang[0].b.text.match(/#v=(\S+)/)[1];
assert.equal((await a.goi('mo', { v })).ok, true); for (const d of [...ds, 'the-marq', 'the-orbis']) assert.equal((await a.lay(T(d))).status, 200, d);
assert.equal((await new May('3').goi('mo', { v })).ok, true); assert.equal((await new May('4').goi('mo', { v })).ok, true); assert.equal((await new May('5').goi('mo', { v })).error, 'qua-may');
assert.equal((await a.goi('mo', { v: v + 'x' })).ok, false);
Date.now = () => gio() + 100000000; assert.equal((await a.lay('skysolis-sa-ban/mat-bang.json')).status, 401); assert.equal((await a.goi('mo', { v })).ok, false); Date.now = gio;
// máy của Tú
const tu = new May('9.9.9.9'); mang = []; assert.equal((await tu.goi('chu-gui')).ok, true); assert.equal(mang[0].b.to[0], 'tu@test');
const k = mang[0].b.text.match(/#k=(\S+)/)[1]; assert.equal((await new May('8').goi('chu', { k: v })).ok, false);
assert.equal((await tu.goi('chu', { k })).ok, true); for (let i = 0; i < 2; i++) for (const d of [...ds, 'the-marq', 'the-orbis', 'metronas']) assert.equal((await tu.lay(T(d))).status, 200);
// ngày sau khách cũ vào thẳng, không hỏi form
{ const c = new May('3.1.1.1'); await c.goi('vao', phieu('0977111222')); const z = c.c.cong; Date.now = () => gio() + 26 * 3600000; dem = new Map();
  assert.equal((await c.lay(T('skysolis'))).status, 200); assert.equal((await c.lay(T('habitat'))).status, 200); assert.notEqual(c.c.cong, z); Date.now = gio; }
// Tú nhập số của mình ở form → mã 6 số qua email, nhập ngay trên máy; mã sai và thử nhiều lần bị chặn
{ const d = new May('8.1.1.1'); mang = []; let r = await d.goi('vao', phieu('0978618149', { vai: '' })); assert.equal(r.error, 'chu'); assert.equal(d.c.cong, undefined);
  const ma = mang[0].b.subject.slice(0, 6); assert.match(ma, /^\d{6}$/); assert.ok(!JSON.stringify(r).includes(ma));
  assert.equal((await d.goi('chu-ma', { phieu: r.phieu, ma: ma === '111111' ? '222222' : '111111' })).error, 'ma-sai'); assert.equal((await d.goi('chu-ma', { phieu: r.phieu, ma })).ok, true); assert.equal((await d.lay(T('habitat'))).status, 200);
  const e = new May('8.2.2.2'); for (let i = 0; i < 5; i++) await e.goi('chu-ma', { phieu: r.phieu, ma: '00000' + i }); assert.equal((await e.goi('chu-ma', { phieu: r.phieu, ma })).error, 'qua-nhieu');
  // máy khác cùng mạng được xem, nhưng không tự thành máy của Tú
  const cung = new May('8.1.1.1'); assert.equal((await cung.lay(T('habitat'))).status, 200); assert.equal((await cung.goi('chu-ip')).ok, false); cung.ip = '8.3.3.3'; assert.equal((await cung.lay(T('habitat'))).status, 401); }
// IP của Tú: miễn cả khi thiếu khoá ký; IPv6 theo mạng /64
{ const e2 = { ASSETS: env.ASSETS, CONG_IP_CHU: '5.5.5.5, 2001:ee0:1:2::9' };
  const thu = async (ip) => (await kho.onRequestGet({ request: new Request(HOST + '/kho/assets/tools/' + T('skysolis'), { headers: { 'cf-connecting-ip': ip } }), env: e2 })).status;
  assert.deepEqual([await thu('5.5.5.5'), await thu('2001:0ee0:0001:0002:aa:bb:cc:dd'), await thu('5.5.5.6'), await thu('2001:ee0:1:3::9')], [200, 200, 503, 503]);
  env.CONG_IP_CHU = '5.5.5.5'; const lap = new May('5.5.5.5'); assert.equal((await new May('5.5.5.6').goi('chu-ip')).ok, false); assert.equal((await lap.goi('chu-ip')).ok, true);
  lap.ip = '42.1.1.1'; assert.equal((await lap.lay(T('habitat'))).status, 200, 'đổi mạng vẫn được'); delete env.CONG_IP_CHU; }
// bản tính mở không cần form, giới hạn theo mạng
const cc = fs.readdirSync(path.join(DIST, 'kho/assets/tools')).filter((d) => d.endsWith('-mat-bang')), quet = new May('7.7.7.7'); let duoc = 0;
for (const d of cc) if ((await quet.lay(d + '/catalog.json')).status === 200) duoc++;
assert.equal(duoc, 20); assert.equal((await quet.lay(cc[0] + '/catalog.json')).status, 200);
assert.equal((await quet.lay(cc[0] + '/catalog.json', { 'sec-fetch-site': 'cross-site' })).status, 403);
for (const x of ['../../../index.html.txt', 'skysolis-sa-ban/khong-co.json', 'shared/nat-touch.js']) assert.notEqual((await tu.lay(x)).status, 200);
// mạng gửi nhiều form; thiếu khoá ký thì đóng
let n = 0; for (let i = 0; i < 14; i++) if ((await new May('6.6.6.6').goi('vao', phieu('09870000' + (10 + i)))).ok) n++; assert.equal(n, 10);
const giu = env.SHEET_SECRET; delete env.SHEET_SECRET; const giu2 = env.RESEND_API_KEY; delete env.RESEND_API_KEY; assert.equal((await tu.lay(T('skysolis'))).status, 503); env.SHEET_SECRET = giu; env.RESEND_API_KEY = giu2;
// bản build không sót dữ liệu
const sot = []; const tim = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const f = path.join(d, e.name); e.isDirectory() ? tim(f) : e.name.endsWith('.json') && sot.push(f); } }; tim(path.join(DIST, 'assets/tools')); assert.equal(sot.length, 0);
for (const f of ['skysolis-sa-ban/index.html', 'ban-do-du-an-hcm/index.html', 'nam-mekong/nam-mekong.html']) { const h = fs.readFileSync(path.join(DIST, 'assets/tools', f), 'utf8'); assert.ok(h.length < 4000 && h.includes('data-cong="trang"') && !h.includes('SB_DA'), f); }
console.log('✓ Cổng vào Maps/3D: ĐẠT (lượt 10 phút, 5 dự án, một lượt mỗi ngày, mở thêm 24 giờ, máy của Tú, giới hạn quét)');
