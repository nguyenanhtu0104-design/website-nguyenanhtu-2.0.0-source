// POST /api/cong/<việc>: cấp và quản lý lượt xem Maps, sa bàn 3D (PROJECT_RULES §21)
//   vao: gửi form, nhận lượt · da: ghi nhận dự án vừa chọn · ket: hết lượt · xin: nhắn Zalo, mở tiếp ngay và báo email cho Tú
//   mo: dùng link mở thêm · chu-gui: gửi mã miễn giới hạn tới email của Tú · chu, chu-ma, chu-ip: đặt máy của Tú
import { ipChu, LUOT_GIAY, TIEP_GIAY, demNgay, MO_GIAY, MO_MAY, LINK_GIAY, FORM_MOI_GIO, coKhoa, nguoiXem, themDuAn, tomTat, veCookie, datCookie, maDuAn, mang, nho, ghi, giay, ngayVN, maNgau, bam, ky, doc, clip, esc, json, guiThu, ghiSheet } from '../../_cong.js';

const SDT_CHU = '0978618149';                             // Tú tự nhập số của mình ở form thì nhận mã miễn giới hạn
const VAI = { o: 'Mua ở', dautu: 'Đầu tư', moigioi: 'Môi giới', khac: 'Khác' };
const site = (env, request) => (env.SITE_URL || new URL(request.url).origin).replace(/\/$/, '');
const dt = (v) => { let d = String(v || '').replace(/[^\d+]/g, ''); if (d.startsWith('+84')) d = '0' + d.slice(3); else if (d.startsWith('84') && d.length === 11) d = '0' + d.slice(2); return d; };
const linkMo = async (env, request, ve, p) => site(env, request) + '/xem-them/#v=' + await ky(env, 'mo', { i: maNgau(8), p, n: ve.n, e: giay() + LINK_GIAY });
const dong = (ve, them) => ({
  time: new Date().toISOString(), id: 'X' + ve.s.slice(0, 6).toUpperCase(), name: ve.n, phone: ve.z || '', email: '', channel: 'zalo',
  project: 'Lượt xem Maps và 3D', budget: '', temp: 'Mới', visits: 0, interactions: 0, projectsViewed: ve.d.length,
  source: 'cong-vao', medium: 'maps-3d', campaign: '', purpose: VAI[ve.v] || '', consent: ve.c || '', score: ve.v === 'moigioi' ? 5 : 20, ...them,
});
// Gửi mã 6 số và link miễn giới hạn tới email của Tú. Trả về phiếu đã ký để đối chiếu mã.
async function guiMa(env, request) {
  const i = maNgau(8), ma = String(crypto.getRandomValues(new Uint32Array(1))[0] % 1000000).padStart(6, '0'), e = giay() + 1800;
  const link = site(env, request) + '/may-cua-toi/#k=' + await ky(env, 'chu-link', { e });
  const ok = await guiThu(env, {
    subject: `${ma} là mã miễn giới hạn Maps và 3D`,
    html: `<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.6"><p>Nhập mã này vào trang đang mở:</p><p style="font-size:30px;font-weight:700;letter-spacing:6px;margin:8px 0">${ma}</p><p>Hoặc <a href="${esc(link)}">bấm vào đây để miễn cho máy này</a>.</p><p style="color:#666;font-size:13px">Hết hạn sau 30 phút. Đừng đưa mã hay link cho người khác. Nếu anh không yêu cầu, hãy bỏ qua thư này.</p></div>`,
    text: `Mã: ${ma}\nHoặc mở link này trên máy cần miễn:\n${link}\nHết hạn sau 30 phút, đừng đưa cho người khác.`,
  });
  return ok ? ky(env, 'chu-ma', { i, e, h: await bam(env, 'ma|' + i + '|' + ma) }) : '';
}
async function demMang(request, env, loai, toiDa) {
  const k = loai + ':' + await mang(request, env) + ':' + Math.floor(giay() / 3600), n = await nho(env, k) || 0;
  if (n >= toiDa) return false;
  await ghi(env, k, n + 1, 3600); return true;
}

export async function onRequestPost(ctx) {
  const { request, env, params } = ctx, viec = params.viec;
  let nguon; try { nguon = new URL(request.headers.get('origin')).host; } catch { nguon = ''; }
  if (nguon !== new URL(request.url).host) return json({ ok: false, error: 'nguon' }, 403);
  if (!coKhoa(env)) return json({ ok: false, error: 'chua-cau-hinh' }, 503);
  let b; try { b = await request.json(); } catch { b = null; }
  if (!b || typeof b !== 'object') return json({ ok: false, error: 'du-lieu' }, 400);
  const nx = await nguoiXem(request, env);

  if (viec === 'vao') {
    if (nx.chu || (nx.ve && !nx.het)) return json({ ok: true, ...tomTat(nx) });
    if (b.website || !(Number(b.t) >= 1500)) return json({ ok: false, error: 'thu-lai' }, 400);
    const n = clip(b.ten, 60), z = dt(b.zalo), v = VAI[b.vai] ? b.vai : '';
    if (n.length < 2) return json({ ok: false, error: 'ten' }, 400);
    if (!/^0[35789]\d{8}$/.test(z) || /^0(\d)\1{8}$/.test(z)) return json({ ok: false, error: 'zalo' }, 400);
    if (z === SDT_CHU) {
      if (!await demMang(request, env, 'chu', 5)) return json({ ok: false, error: 'qua-nhieu' }, 429);
      const phieu = await guiMa(env, request); return json({ ok: false, error: phieu ? 'chu' : 'email', phieu }, phieu ? 200 : 502);
    }
    if (!v) return json({ ok: false, error: 'vai' }, 400);
    if (b.dongY !== true) return json({ ok: false, error: 'dong-y' }, 400);
    const p = await bam(env, 'sdt|' + z);
    if (nx.ve && nx.ve.g === ngayVN()) return json({ ok: false, error: 'da-dung' }, 429);
    if (!await demMang(request, env, 'form', FORM_MOI_GIO)) return json({ ok: false, error: 'qua-nhieu' }, 429);
    if (!await demNgay(env, p)) return json({ ok: false, error: 'da-dung' }, 429);
    const lh = b.lienHe === true;
    const ve = { s: maNgau(), p, n, z, v, k: clip(b.khuVuc, 40), x: giay() + LUOT_GIAY, g: ngayVN(), d: [], m: 0, c: 'Đồng ý cấp lượt xem ' + ngayVN() + (lh ? '; đồng ý liên hệ tư vấn' : '; KHÔNG đồng ý liên hệ tư vấn') };
    const trang = clip(b.trang, 100);
    ctx.waitUntil((async () => ghiSheet(env, dong(ve, { area: ve.k, doc: 'Vào xem: ' + (trang || '-'), page: clip(b.duong, 120), calc: 'Link mở thêm 24 giờ: ' + await linkMo(env, request, ve, p) })))());
    return json({ ok: true, con: LUOT_GIAY }, 200, { 'set-cookie': await veCookie(env, ve) });
  }

  if (viec === 'da') {
    if (nx.chu) return json({ ok: true, chu: true });
    if (!nx.ve || nx.het) return json({ ok: false, ...tomTat(nx) }, 401);
    const da = maDuAn(b.da); if (!da) return json({ ok: false, error: 'du-lieu' }, 400);
    if (!await themDuAn(env, nx, da)) return json({ ok: false, ...tomTat(nx), het: 'da' }, 403);
    return json({ ok: true, ...tomTat(nx) }, 200, nx.doi ? { 'set-cookie': await veCookie(env, nx.ve) } : {});
  }

  if (viec === 'ket') {                                    // một dòng tổng kết cho mỗi lượt
    if (!nx.ve || nx.chu) return json({ ok: true });
    const k = 'ket:' + nx.ve.s;
    if (!nx.ve.m && nx.ve.d.length && !await nho(env, k)) {
      await ghi(env, k, 1, 86400);
      ctx.waitUntil(ghiSheet(env, dong(nx.ve, { area: nx.ve.k, doc: 'Hết lượt, đã xem: ' + nx.ve.d.join(', '), page: '' })));
    }
    return json({ ok: true });
  }

  if (viec === 'xin') {
    if (!nx.ve || nx.chu || !nx.ve.p) return json({ ok: false, error: 'chua-co-luot' }, 400);
    const ve = nx.ve, k = 'xin:' + ve.s, ma = ve.s.slice(0, 6).toUpperCase();
    const tiep = !ve.m && !ve.t && !await nho(env, 'tiep:' + ve.s);
    if (!tiep && await nho(env, k)) return json({ ok: true, ma });
    const link = await linkMo(env, request, ve, ve.p), da = ve.d.join(', ') || 'chưa chọn dự án nào';
    const tin = `Chào anh/chị ${ve.n}, Tú gửi link xem thêm 24 giờ: ${link}`;
    const ok = await guiThu(env, {
      subject: `🔑 ${ve.n} nhắn Zalo để xem tiếp Maps/3D (mã ${ma})`,
      html: `<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.6"><p><b>${esc(ve.n)}</b>${ve.z ? ' · ' + esc(ve.z) : ''} · ${esc(VAI[ve.v] || '')}${ve.k ? ' · ' + esc(ve.k) : ''}<br>Đã xem: ${esc(da)}<br>${esc(ve.c || '')}</p><p>${tiep ? 'Khách đã được mở tiếp 60 phút, anh không cần làm gì. Khách tiềm năng thì gửi thêm link 24 giờ:' : 'Khách đã dùng hết phần mở tiếp hôm nay. Muốn mở 24 giờ, anh gửi khách tin này:'}</p><p style="background:#f5f0e4;padding:12px;border-radius:8px;word-break:break-all">${esc(tin)}</p>${ve.z ? `<p><a href="https://zalo.me/${esc(ve.z)}">Mở Zalo của khách</a></p>` : ''}<p style="color:#666;font-size:13px">Không muốn mở thì bỏ qua thư này. Link dùng được trên ${MO_MAY} máy, hết hạn sau 7 ngày nếu chưa mở.</p></div>`,
      text: `${ve.n} · ${ve.z || ''} · ${VAI[ve.v] || ''}\nĐã xem: ${da}\n\nTin gửi khách:\n${tin}`,
    });
    if (ok) await ghi(env, k, 1, 1800);
    if (tiep) {                                            // mở ngay, kể cả khi email lỗi
      await ghi(env, 'tiep:' + ve.s, 1, 86400);
      nx.ve = { ...ve, t: 1, x: giay() + TIEP_GIAY }; nx.con = TIEP_GIAY; delete nx.het;
      return json({ ok: true, ...tomTat(nx) }, 200, { 'set-cookie': await veCookie(env, nx.ve) });
    }
    return json({ ok, ma }, ok ? 200 : 502);
  }

  if (viec === 'mo') {
    if (nx.chu) return json({ ok: true, chu: true });
    const t = await doc(env, 'mo', b.v); if (!t || t.e < giay()) return json({ ok: false, error: 'link-het-han' }, 400);
    const k = 'mo:' + t.i, luu = await nho(env, k) || { tu: giay(), may: [] };
    const san = nx.ve && nx.ve.m === t.i;                    // máy này đã mở link trước đó
    const het = san ? nx.ve.x : luu.tu + MO_GIAY;
    if (het <= giay()) return json({ ok: false, error: 'link-da-dung' }, 400);
    if (san) return json({ ok: true, ...tomTat(nx) });
    if (luu.may.length >= MO_MAY) return json({ ok: false, error: 'qua-may' }, 403);
    const cu = nx.ve && nx.ve.p === t.p ? nx.ve : {};
    const ve = { s: maNgau(), p: t.p, n: t.n, z: cu.z || '', v: cu.v || '', k: cu.k || '', c: cu.c || '', x: het, g: ngayVN(), d: [], m: t.i };
    luu.may.push(ve.s); await ghi(env, k, luu, LINK_GIAY);
    return json({ ok: true, con: het - giay() }, 200, { 'set-cookie': await veCookie(env, ve) });
  }

  if (viec === 'chu-gui') {
    if (!await demMang(request, env, 'chu', 3)) return json({ ok: false, error: 'qua-nhieu' }, 429);
    const phieu = await guiMa(env, request);
    return json({ ok: !!phieu, phieu }, phieu ? 200 : 502);
  }

  if (viec === 'chu-ma') {                                 // nhập mã 6 số ngay trên máy đang mở
    const t = await doc(env, 'chu-ma', b.phieu), ma = String(b.ma || '').replace(/\D/g, '');
    if (!t || t.e < giay()) return json({ ok: false, error: 'ma-het-han' }, 400);
    const k = 'thu:' + t.i, n = Number(await nho(env, k)) || 0;
    if (n >= 5 || !await demMang(request, env, 'ma', 10)) return json({ ok: false, error: 'qua-nhieu' }, 429);
    await ghi(env, k, n + 1, 1800);
    if (await bam(env, 'ma|' + t.i + '|' + ma) !== t.h) return json({ ok: false, error: 'ma-sai' }, 400);
    return json({ ok: true }, 200, { 'set-cookie': datCookie('cong_chu', await ky(env, 'chu', { t: giay() }), 400 * 86400) });
  }

  if (viec === 'chu-ip') {                                 // đang ở mạng đã miễn: ghi luôn máy này, đổi mạng vẫn xem được
    if (!ipChu(request, env) && (!nx.chu || nx.mang)) return json({ ok: false });
    return json({ ok: true }, 200, { 'set-cookie': datCookie('cong_chu', await ky(env, 'chu', { t: giay() }), 400 * 86400) });
  }

  if (viec === 'chu') {
    const t = await doc(env, 'chu-link', b.k); if (!t || t.e < giay()) return json({ ok: false, error: 'link-het-han' }, 400);
    return json({ ok: true }, 200, { 'set-cookie': datCookie('cong_chu', await ky(env, 'chu', { t: giay() }), 400 * 86400) });
  }
  return json({ ok: false, error: 'khong-co' }, 404);
}
export const onRequest = () => json({ ok: false, error: 'method' }, 405);
