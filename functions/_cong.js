// Phần dùng chung của cổng vào Maps và sa bàn 3D (PROJECT_RULES §21). Không phải địa chỉ công khai.
// Không cần biến môi trường mới: khoá ký lấy từ CONG_SECRET, hoặc SHEET_SECRET, hoặc RESEND_API_KEY đã có.
//   CONG_KV   (tuỳ chọn) KV namespace để nhớ lượt chắc hơn; không có thì dùng bộ đệm Cloudflare theo từng cụm máy chủ.
//   CONG_IP_CHU (tuỳ chọn) IP được miễn giới hạn, cách nhau dấu phẩy. Chỉ đặt trên Cloudflare, không ghi vào kho mã.
//   CONG_DOT  (tuỳ chọn) đổi giá trị này để huỷ mọi lượt xem, link mở thêm và máy đã miễn.

export const LUOT_GIAY = 600, LUOT_DU_AN = 5;          // một lượt: 10 phút hoặc 5 dự án
export const MO_GIAY = 86400, MO_DU_AN = 20, MO_MAY = 3; // link Tú gửi: 24 giờ, 20 dự án, tối đa 3 máy
export const TIEP_GIAY = 3600, TIEP_DU_AN = 15;        // khách bấm nhắn Zalo: xem tiếp ngay 60 phút, tổng 15 dự án, mỗi ngày một lần
export const SO_MAY_NGAY = 2;                          // một số Zalo mở lượt trên tối đa 2 máy mỗi ngày
export const NHO_GIAY = 90 * 86400;                    // nhớ khách 90 ngày, ngày sau quay lại không phải điền form
export const LINK_GIAY = 7 * 86400;                    // link mở thêm phải dùng trong 7 ngày
export const FORM_MOI_GIO = 10;                        // số lượt cấp cho một mạng trong một giờ
export const MO_CHUNG_MOI_GIO = 20;                    // số dự án một mạng được đọc cho bản tính, bài viết trong một giờ

const enc = new TextEncoder(), dec = new TextDecoder();
const b64 = (u) => { let s = ''; for (const c of u) s += String.fromCharCode(c); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
const unb64 = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
export const giay = () => Math.floor(Date.now() / 1000);
export const ngayVN = () => new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10);
export const maNgau = (n = 12) => b64(crypto.getRandomValues(new Uint8Array(n)));
export const clip = (s, n) => String(s ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, n);
export const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const json = (o, status = 200, headers = {}) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...headers } });

const goc = (env) => env.CONG_SECRET || env.SHEET_SECRET || env.RESEND_API_KEY || '';
export const coKhoa = (env) => !!goc(env);
async function hmac(env, s) {
  if (!goc(env)) throw Error('Chưa có khoá ký');
  const k = await crypto.subtle.importKey('raw', enc.encode('cong-v1|' + (env.CONG_DOT || '') + '|' + goc(env)), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(s)));
}
export const bam = async (env, s) => b64((await hmac(env, 'bam|' + s)).slice(0, 12));
export async function ky(env, loai, o) {
  const than = b64(enc.encode(JSON.stringify(o)));
  return than + '.' + b64(await hmac(env, loai + '|' + than));
}
export async function doc(env, loai, s) {
  try {
    const [than, ky2, du] = String(s || '').split('.');
    if (!than || !ky2 || du !== undefined) return null;
    const a = await hmac(env, loai + '|' + than), b = unb64(ky2);
    if (a.length !== b.length) return null;
    let khac = 0; for (let i = 0; i < a.length; i++) khac |= a[i] ^ b[i];
    return khac ? null : JSON.parse(dec.decode(unb64(than)));
  } catch { return null; }
}

// Trí nhớ ngắn hạn phía máy chủ. Lỗi thì coi như chưa có gì: cookie đã ký vẫn giữ hạn 10 phút.
const khoaDem = (k) => new Request('https://nguyenanhtu.vn/__cong/' + encodeURIComponent(k));
export async function nho(env, k) {
  try {
    if (env.CONG_KV) return await env.CONG_KV.get(k, 'json');
    const r = await caches.default.match(khoaDem(k)); return r ? await r.json() : null;
  } catch { return null; }
}
export async function ghi(env, k, v, ttl) {
  try {
    if (env.CONG_KV) await env.CONG_KV.put(k, JSON.stringify(v), { expirationTtl: Math.max(60, ttl) });
    else await caches.default.put(khoaDem(k), new Response(JSON.stringify(v), { headers: { 'content-type': 'application/json', 'cache-control': 'max-age=' + ttl } }));
  } catch { /* bỏ qua */ }
}

export function cookie(request, ten) {
  for (const p of (request.headers.get('cookie') || '').split(';')) { const i = p.indexOf('='); if (i > 0 && p.slice(0, i).trim() === ten) return p.slice(i + 1).trim(); }
  return '';
}
export const datCookie = (ten, v, tuoi) => `${ten}=${v}; Path=/; Max-Age=${tuoi}; HttpOnly; Secure; SameSite=Lax`;
export const veCookie = async (env, ve) => datCookie('cong', await ky(env, 've', ve), NHO_GIAY);

export async function mang(request, env) { return bam(env, 'ip|' + (request.headers.get('cf-connecting-ip') || 'x')); }
export const toiDa = (ve) => ve.m ? MO_DU_AN : ve.t ? TIEP_DU_AN : LUOT_DU_AN;

// IPv4 so đúng địa chỉ; IPv6 so 4 nhóm đầu (mạng /64) vì đuôi địa chỉ của máy tự đổi
const mangIP = (s) => {
  s = String(s || '').trim().toLowerCase(); if (!s.includes(':')) return s;
  const [a, b] = s.split('::'), t = a ? a.split(':') : [];
  if (b !== undefined) { const d = b ? b.split(':') : []; while (t.length + d.length < 8) t.push('0'); t.push(...d); }
  return t.slice(0, 4).map((x) => x.replace(/^0+(?=.)/, '')).join(':');
};
export function ipChu(request, env) {
  const ip = mangIP(request.headers.get('cf-connecting-ip'));
  return !!ip && String(env.CONG_IP_CHU || '').split(',').map(mangIP).filter(Boolean).includes(ip);
}

// Trạng thái người xem: { chu } máy của Tú · { ve, con } còn lượt · { ve, het:'gio' } hết giờ · {} chưa có lượt
export async function nguoiXem(request, env) {
  if (ipChu(request, env)) return { chu: true };
  if (!coKhoa(env)) return {};
  const kMang = 'ipchu:' + await bam(env, 'ip|' + mangIP(request.headers.get('cf-connecting-ip') || 'x'));
  if (await doc(env, 'chu', cookie(request, 'cong_chu'))) {
    if (!await nho(env, kMang)) await ghi(env, kMang, 1, 7 * 86400);   // máy đã miễn đang ở mạng nào thì mạng đó được miễn 7 ngày
    return { chu: true };
  }
  if (await nho(env, kMang)) return { chu: true, mang: true };
  const ve = await doc(env, 've', cookie(request, 'cong'));
  if (!ve || !ve.s) return {};
  if (ve.x <= giay() && ve.g !== ngayVN()) return { cu: ve };  // khách cũ sang ngày mới
  const luu = await nho(env, 've:' + ve.s);               // chặn dùng lại cookie cũ để đếm lại từ đầu
  if (Array.isArray(luu)) ve.d = [...new Set([...luu, ...ve.d])];
  const con = ve.x - giay();
  return con > 0 ? { ve, con } : { ve, con: 0, het: 'gio' };
}
// Khách cũ sang ngày mới: cấp lượt mới, không hỏi lại form. Trả về null nếu số này đã đủ máy trong ngày.
export async function luotMoi(env, cu) {
  if (!cu.p || !await demNgay(env, cu.p)) return null;
  return { ve: { ...cu, s: maNgau(), x: giay() + LUOT_GIAY, g: ngayVN(), d: [], m: 0, t: 0 }, con: LUOT_GIAY, doi: true, moi: true };
}
export async function demNgay(env, p) {
  const k = 'ngay:' + p + ':' + ngayVN(), n = Number(await nho(env, k)) || 0;
  if (n >= SO_MAY_NGAY) return false;
  await ghi(env, k, n + 1, 86400); return true;
}
// Ghi nhận một dự án vào lượt. Trả về false khi đã đủ số dự án.
export async function themDuAn(env, nx, da) {
  if (nx.chu || nx.ve.d.includes(da)) return true;
  if (nx.ve.d.length >= toiDa(nx.ve)) return false;
  nx.ve.d.push(da); nx.doi = true;
  await ghi(env, 've:' + nx.ve.s, nx.ve.d, 86400);
  return true;
}
export const tomTat = (nx) => nx.chu ? { chu: true } : nx.ve ? { con: nx.con, n: nx.ve.d.length, toiDa: toiDa(nx.ve), mo: !!nx.ve.m, tiep: !!nx.ve.t, ten: nx.ve.n || '', ma: nx.ve.s.slice(0, 6).toUpperCase(), het: nx.het || null } : { het: 'chua' };

// Tên dự án chung cho sa bàn, bản đồ và mặt bằng
const CUNG = { 'casa-blanca': 'blanca-city', 'norton-park-3d': 'norton-park', 'nam-mekong': 'nam-mekong-grand-plaza', 'grand-marina-saigon': 'grand-marina', 'salasia-phu-my': 'salacia-villas', 'gladia-khang-dien-keppel-land': 'gladia-heights', 'vinhome-green-paradise': 'green-paradise', 'the-gio-riverside': 'the-gio', 'water-point': 'waterpoint', 'habitat-binh-duong': 'habitat', artisan: 'artisan-park' };
export function maDuAn(s) { const k = String(s || '').toLowerCase().replace(/[^a-z0-9-]/g, '').replace(/-(sa-ban|mat-bang|bang-tinh)$/, '').slice(0, 60); return CUNG[k] || k; }
// Trang gồm nhiều dự án: không đếm khi mở trang, chỉ đếm khi chọn dự án
export const TRANG_NHIEU = /^(vung-[a-z-]+|nam-mekong|ban-do-du-an-hcm|ban-do-quy-hoach)$/;
// Dữ liệu bản tính, mặt bằng và bộ chọn căn trong bài cần: mở không cần form, giới hạn theo mạng
export const MO_CHUNG = /(^|\/)(can-ho|chinh-sach|catalog|sr|ct2)\.json$/;

export async function guiThu(env, { subject, html, text }) {
  if (!env.RESEND_API_KEY || !env.MAIL_FROM || !env.NOTIFY_TO) return false;
  try {
    const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' }, body: JSON.stringify({ from: env.MAIL_FROM, to: [env.NOTIFY_TO], subject, html, text }) });
    return r.ok;
  } catch { return false; }
}
export async function ghiSheet(env, row) {
  if (!env.SHEET_WEBHOOK_URL) return false;
  try {
    const r = await fetch(env.SHEET_WEBHOOK_URL, { method: 'POST', redirect: 'follow', headers: { 'content-type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ secret: env.SHEET_SECRET, ...row }) });
    return r.ok && !!(await r.json()).ok;
  } catch { return false; }
}
