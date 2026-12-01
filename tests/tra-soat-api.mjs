// Kiểm thử /api/tra-soat không cần mạng: giả lập Resend, Google Sheet, WhatsApp.
// Chạy: node tests/tra-soat-api.mjs
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const { onRequestPost } = await import(path.join(ROOT, 'functions/api/tra-soat.js'));
const sent = [];
globalThis.fetch = async (u, o = {}) => { sent.push({ u: String(u), body: o.body && String(o.body).startsWith('{') ? JSON.parse(o.body) : null }); return new Response(JSON.stringify({ ok: true })); };
const env = { RESEND_API_KEY: 'k', MAIL_FROM: 'Tú <a@b.vn>', NOTIFY_TO: 'tu@b.vn', SHEET_WEBHOOK_URL: 'https://sheet/exec', SHEET_SECRET: 's', WHATSAPP_PHONE: '+84', WHATSAPP_APIKEY: 'k' };
const call = async (b) => (await onRequestPost({ request: new Request('https://nguyenanhtu.vn/api/tra-soat', { method: 'POST', headers: { origin: 'https://nguyenanhtu.vn' }, body: JSON.stringify(b) }), env })).json();
const base = { name: 'Nguyễn Văn A', phone: '0901234567', email: 'a@x.vn', consent: true, t: 9000, nc: 'tach-thua', ma: 'TS-20261201-AB12', ketLuan: 'kho', tomTat: 'Tách thửa', chiPhi: [2100000, 5500000], link: 'eyJ2IjoiMS4wIn0abc',
  so: { phuong: 'Thủ Đức', to: '50', thua: '579', dt: '120', md: 'ODT' }, ct: { soThua: '2', rong: '3' } };
let fail = 0; const ok = (c, m) => { console.log((c ? '  ✓ ' : '  ✗ ') + m); if (!c) fail++; };
const j = await call(base);
ok(j.ok && j.id === 'TS-20261201-AB12' && j.emailed, 'hợp lệ: ghi nhận, gửi bản sao cho khách');
const sh = sent.find((x) => x.u.includes('sheet')).body;
ok(sh.loai === 'tra-soat' && sh.project === 'Tra soát nhà đất' && sh.area === 'Thủ Đức', 'ghi Sheet vào tab "Tra soát nhà đất"');
ok(sent.some((x) => x.u.includes('callmebot')) && sent.filter((x) => x.u.includes('resend')).length === 2, 'báo Tú qua email + WhatsApp');
ok((await call({ ...base, phone: '123' })).error === 'phone', 'chặn số điện thoại sai');
ok((await call({ ...base, consent: false })).error === 'consent', 'bắt buộc đồng ý');
ok((await call({ ...base, nc: 'x' })).error === 'nhu_cau', 'chặn nhu cầu lạ');
ok((await call({ ...base, so: { phuong: 'Thủ Đức' } })).error === 'so', 'bắt buộc chỉ số sổ');
const n0 = sent.length; ok((await call({ ...base, website: 'x' })).ok && sent.length === n0, 'bot (honeypot) bị bỏ qua');
if (fail) { console.log(`✗ ${fail} lỗi`); process.exit(1); } else console.log('✓ /api/tra-soat: ĐẠT');
