// Cloudflare Pages Function: POST /api/tra-soat
// Nhận hồ sơ tra soát nhà đất (chỉ số sổ + nhu cầu + kết quả tự tính), báo Tú qua email và WhatsApp,
// ghi CRM (Google Sheet, tab "Tra soát nhà đất" tự tạo theo cột project), gửi bản sao cho khách nếu có email.
// Không nhận ảnh sổ, tên chủ sổ hay CCCD — khách gửi ảnh qua Zalo. PROJECT_RULES §20.
// Dùng lại biến môi trường của /api/lead: RESEND_API_KEY, MAIL_FROM, NOTIFY_TO, SHEET_WEBHOOK_URL,
// SHEET_SECRET, WHATSAPP_PHONE, WHATSAPP_APIKEY, SITE_URL. Không cần biến mới.

const NHU_CAU = { 'tra-soat': 'Tra soát trước khi mua', 'tach-thua': 'Tách thửa', 'hop-thua': 'Hợp thửa', 'chuyen-muc-dich': 'Chuyển mục đích', 'xay-dung': 'Xin phép xây dựng', 'hoan-cong': 'Hoàn công' };
const KET_LUAN = { 'lam-duoc': 'Làm được', 'co-dieu-kien': 'Làm được có điều kiện', kho: 'Khó / chưa đạt', thieu: 'Chưa đủ dữ liệu' };
const SO_KEYS = ['phuong', 'to', 'thua', 'thuaCu', 'dt', 'md', 'dtO', 'thoiHan', 'namCap', 'nguon', 'soNha', 'nhaTT', 'san', 'tang', 'mt', 'sau', 'duong', 'loGioi', 'theChap'];
const SO_NHAN = { phuong: 'Phường/xã', to: 'Tờ', thua: 'Thửa', thuaCu: 'Thửa cũ', dt: 'Diện tích m²', md: 'Mục đích', dtO: 'Đất ở m²', thoiHan: 'Thời hạn', namCap: 'Năm cấp', nguon: 'Nguồn gốc', soNha: 'Sổ ghi nhà', nhaTT: 'Nhà thực tế', san: 'Sàn m²', tang: 'Tầng', mt: 'Mặt tiền', sau: 'Chiều sâu', duong: 'Đường vào', loGioi: 'Lộ giới', theChap: 'Thế chấp' };

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const clip = (s, n) => String(s ?? '').replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').trim().slice(0, n);
const validEmail = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
function normPhone(v) {
  let d = String(v || '').replace(/[^\d+]/g, '');
  if (d.startsWith('+84')) d = '0' + d.slice(3);
  else if (d.startsWith('84') && d.length === 11) d = '0' + d.slice(2);
  return d;
}
function allowedOrigin(origin, siteUrl, requestUrl) {
  try {
    const site = new URL(siteUrl);
    return new Set([site.origin, `${site.protocol}//www.${site.host.replace(/^www\./, '')}`, new URL(requestUrl).origin]).has(origin);
  } catch { return false; }
}
function cleanObj(o, keys, n) {
  const r = {};
  if (!o || typeof o !== 'object') return r;
  for (const k of keys || Object.keys(o).slice(0, 20)) if (o[k] != null && o[k] !== '') r[k] = clip(o[k], n || 80);
  return r;
}
async function sendMail(env, { to, subject, html, text, replyTo }) {
  if (!env.RESEND_API_KEY || !env.MAIL_FROM || !to) return { ok: false };
  const body = { from: env.MAIL_FROM, to: [to], subject, html, text };
  if (replyTo) body.reply_to = replyTo;
  const res = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' }, body: JSON.stringify(body) });
  return { ok: res.ok };
}
async function sendWhatsApp(env, text) {
  if (!env.WHATSAPP_PHONE || !env.WHATSAPP_APIKEY) return { ok: false };
  const res = await fetch('https://api.callmebot.com/whatsapp.php?phone=' + encodeURIComponent(env.WHATSAPP_PHONE) + '&text=' + encodeURIComponent(text.slice(0, 1500)) + '&apikey=' + encodeURIComponent(env.WHATSAPP_APIKEY));
  return { ok: res.ok };
}
async function appendSheet(env, row) {
  if (!env.SHEET_WEBHOOK_URL) return { ok: false };
  const res = await fetch(env.SHEET_WEBHOOK_URL, { method: 'POST', redirect: 'follow', headers: { 'content-type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ secret: env.SHEET_SECRET, ...row }) });
  if (!res.ok) return { ok: false };
  try { const j = await res.json(); return { ok: !!j.ok }; } catch { return { ok: false }; }
}
const table = (rows) => `<table cellpadding="6" style="border-collapse:collapse;width:100%">${rows.map(([k, v]) => `<tr><td style="color:#5b6770;vertical-align:top;width:38%">${esc(k)}</td><td><b>${esc(v)}</b></td></tr>`).join('')}</table>`;
const wrap = (inner) => `<div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.6;color:#1f2933;max-width:640px">${inner}</div>`;

export async function onRequestPost({ request, env }) {
  let b;
  try { b = await request.json(); } catch { return json({ ok: false, error: 'bad_json' }, 400); }
  const siteUrl = env.SITE_URL || 'https://nguyenanhtu.vn';
  const origin = request.headers.get('origin');
  if (origin && !allowedOrigin(origin, siteUrl, request.url)) return json({ ok: false, error: 'origin' }, 403);
  if (b.website || Number(b.t) < 3000) return json({ ok: true }); // chống bot

  const name = clip(b.name, 80), phone = normPhone(b.phone), email = clip(b.email, 120);
  if (name.length < 2) return json({ ok: false, error: 'name' }, 400);
  if (!/^0\d{9}$/.test(phone)) return json({ ok: false, error: 'phone' }, 400);
  if (b.consent !== true) return json({ ok: false, error: 'consent' }, 400);
  if (email && !validEmail(email)) return json({ ok: false, error: 'email' }, 400);
  const nc = NHU_CAU[b.nc] ? b.nc : '';
  if (!nc) return json({ ok: false, error: 'nhu_cau' }, 400);

  const so = cleanObj(b.so, SO_KEYS, 80), ct = cleanObj(b.ct, null, 120);
  if (!so.phuong || !so.to || !so.thua || !so.dt) return json({ ok: false, error: 'so' }, 400);
  const ma = /^TS-\d{8}-[A-Z0-9]{4}$/.test(String(b.ma || '')) ? b.ma : 'TS-' + Date.now().toString(36).toUpperCase();
  const kl = KET_LUAN[b.ketLuan] || '–';
  const tomTat = clip(b.tomTat, 1200);
  const tok = /^[A-Za-z0-9_-]{10,4000}$/.test(String(b.link || '')) ? b.link : '';
  const link = new URL('/tra-soat-nha-dat/', siteUrl).toString() + (tok ? '#s=' + tok : '');
  const cp = Array.isArray(b.chiPhi) && b.chiPhi.length === 2 ? b.chiPhi.map(Number).filter((x) => isFinite(x)) : null;
  const tien = (x) => (x >= 1e9 ? (Math.round(x / 1e7) / 100).toLocaleString('vi-VN') + ' tỷ' : Math.round(x / 1e6).toLocaleString('vi-VN') + ' triệu');
  const cpTxt = cp && cp.length === 2 ? `${tien(cp[0])} – ${tien(cp[1])}` : 'chưa ước tính';
  const soTxt = SO_KEYS.filter((k) => so[k]).map((k) => `${SO_NHAN[k]}: ${so[k]}`).join(' · ');
  const ctTxt = Object.entries(ct).map(([k, v]) => `${k}: ${v}`).join(' · ');

  const row = {
    loai: 'tra-soat', time: new Date().toISOString(), id: ma, name, phone, email, channel: 'zalo',
    project: 'Tra soát nhà đất', area: so.phuong, doc: NHU_CAU[nc], purpose: NHU_CAU[nc], budget: ct.gia ? ct.gia + ' tỷ' : '',
    calc: `${kl} · chi phí ${cpTxt}\n${soTxt}${ctTxt ? '\n' + ctTxt : ''}`,
    score: 50, temp: 'Ấm', visits: 0, interactions: 1, projectsViewed: 0,
    source: '', medium: '', campaign: '', page: clip(b.page, 200),
    consent: 'Đã đồng ý (' + new Date().toISOString() + ')',
  };
  const rows = [['Mã hồ sơ', ma], ['Tên', name], ['Zalo', phone], ['Email', email || '(không có)'], ['Nhu cầu', NHU_CAU[nc]], ['Kết luận sơ bộ', kl], ['Chi phí đã ước tính', cpTxt], ...SO_KEYS.filter((k) => so[k]).map((k) => [SO_NHAN[k], so[k]]), ...Object.entries(ct).map(([k, v]) => [k, v])];
  const notify = {
    subject: `📑 Tra soát: ${name} – ${NHU_CAU[nc]} – ${so.phuong}`,
    html: wrap(`${table(rows)}<p style="margin:14px 0"><a href="https://zalo.me/${esc(phone)}" style="background:#0b5d56;color:#fff;text-decoration:none;padding:10px 14px;border-radius:4px;font-weight:700">Mở Zalo của khách</a> <a href="${esc(link)}" style="background:#b8894a;color:#fff;text-decoration:none;padding:10px 14px;border-radius:4px;font-weight:700">Mở bản tra soát</a></p><p><b>Việc cần làm:</b> xin ảnh sổ (cả trang bổ sung) qua Zalo, tra lịch sử, tình trạng, quy hoạch rồi trả bản đầy đủ.</p><pre style="white-space:pre-wrap;background:#f4f6f7;padding:10px 12px;border-radius:4px">${esc(tomTat)}</pre>`),
    text: [...rows.map(([k, v]) => `${k}: ${v}`), '', tomTat, '', `Bản tra soát: ${link}`, `Zalo: https://zalo.me/${phone}`].join('\n'),
  };
  const cust = email ? {
    subject: `Hồ sơ tra soát ${ma} – ${NHU_CAU[nc]}`,
    html: wrap(`<p><b>Chào ${esc(name)},</b></p><p>Tú đã nhận hồ sơ tra soát <b>${esc(ma)}</b> (${esc(NHU_CAU[nc])}, ${esc(so.phuong)}). Kết luận sơ bộ từ phần tự tính: <b>${esc(kl)}</b>.</p><p><a href="${esc(link)}" style="color:#0b5d56">Mở lại bản tra soát</a> để xem 8 trang kết quả và xuất PDF.</p><p>Để Tú tra cứu lịch sử, tình trạng và quy hoạch, bạn gửi ảnh sổ (cả trang bổ sung) qua Zalo 0978 618 149, kèm mã hồ sơ. Có thể che số CCCD và mã QR.</p><p>Kết quả tự động dựa trên quy định chung, không phải văn bản xác nhận của cơ quan nhà nước.</p><p style="margin-top:22px">Nguyễn Anh Tú<br>Project Director · ERA Vietnam<br><a href="${esc(siteUrl)}" style="color:#0b5d56">nguyenanhtu.vn</a></p>`),
    text: [`Chào ${name},`, '', `Tú đã nhận hồ sơ tra soát ${ma} (${NHU_CAU[nc]}, ${so.phuong}). Kết luận sơ bộ: ${kl}.`, `Mở lại bản tra soát: ${link}`, '', 'Gửi ảnh sổ qua Zalo 0978 618 149 kèm mã hồ sơ để Tú tra cứu đầy đủ.', '', 'Nguyễn Anh Tú · ERA Vietnam'].join('\n'),
  } : null;

  const out = await Promise.allSettled([
    appendSheet(env, row),
    env.NOTIFY_TO ? sendMail(env, { to: env.NOTIFY_TO, ...notify }) : Promise.resolve({ ok: false }),
    sendWhatsApp(env, [`📑 Tra soát: ${name} – ${phone}`, `${NHU_CAU[nc]} · ${so.phuong} · tờ ${so.to} thửa ${so.thua} · ${so.dt} m²`, `${kl} · chi phí ${cpTxt}`, `Mã ${ma} · Zalo: https://zalo.me/${phone}`].join('\n')),
    cust ? sendMail(env, { to: email, replyTo: env.NOTIFY_TO, ...cust }) : Promise.resolve({ ok: false }),
  ]);
  const ok = (i) => out[i].status === 'fulfilled' && out[i].value.ok;
  if (!ok(0) && !ok(1) && !ok(2)) return json({ ok: false, error: 'storage' }, 502);
  return json({ ok: true, id: ma, emailed: ok(3) });
}

export async function onRequest() {
  return json({ ok: false, error: 'method_not_allowed' }, 405);
}
