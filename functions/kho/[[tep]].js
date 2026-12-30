// GET /kho/... : trang sa bàn, Maps và file dữ liệu. Chỉ trả khi người xem còn lượt (PROJECT_RULES §21).
import { coKhoa, nguoiXem, luotMoi, themDuAn, tomTat, veCookie, maDuAn, TRANG_NHIEU, MO_CHUNG, MO_CHUNG_MOI_GIO, mang, nho, ghi, giay, json } from '../_cong.js';

export async function onRequestGet({ request, env }) {
  const u = new URL(request.url), m = u.pathname.match(/^\/kho\/assets\/tools\/([a-z0-9-]+)\/([A-Za-z0-9._\/-]+)$/);
  if (!m || u.pathname.includes('..')) return json({ error: 'khong-co' }, 404);
  const tuDau = request.headers.get('sec-fetch-site');
  if (tuDau && tuDau !== 'same-origin') return json({ error: 'nguon' }, 403);
  const [, muc, tep] = m, trang = tep.endsWith('.html.txt'), nhieu = TRANG_NHIEU.test(muc), da = maDuAn(muc);
  let nx = await nguoiXem(request, env);
  if (trang && nx.cu) nx = await luotMoi(env, nx.cu) || {};
  const conLuot = nx.chu || (nx.ve && !nx.het);
  if (!nx.chu && !coKhoa(env)) return json({ error: 'chua-cau-hinh' }, 503);

  if (trang) {
    if (!conLuot) return json(tomTat(nx), 401);
    if (!nhieu && !await themDuAn(env, nx, da)) return json({ ...tomTat(nx), het: 'da' }, 403);
  } else if (tep.endsWith('.json')) {
    const trongLuot = conLuot && (nx.chu || nhieu || nx.ve.d.includes(da));
    if (!trongLuot) {
      if (!MO_CHUNG.test(tep)) return json(tomTat(nx), conLuot ? 403 : 401);
      const k = 'mang:' + await mang(request, env) + ':' + Math.floor(giay() / 3600), ds = await nho(env, k) || [];
      if (!ds.includes(da)) {
        if (ds.length >= MO_CHUNG_MOI_GIO) return json({ het: 'mang' }, 429);
        ds.push(da); await ghi(env, k, ds, 3600);
      }
    }
  } else return json({ error: 'khong-co' }, 404);

  const r = await env.ASSETS.fetch(new Request(new URL(u.pathname, u.origin)));
  if (!r.ok) return json({ error: 'khong-co' }, 404);
  const h = { 'content-type': trang ? 'text/plain; charset=utf-8' : 'application/json; charset=utf-8', 'cache-control': 'private, no-store', 'x-robots-tag': 'noindex, nofollow' };
  if (trang) h['x-cong'] = encodeURIComponent(JSON.stringify(tomTat(nx)));
  if (nx.doi) h['set-cookie'] = await veCookie(env, nx.ve);
  return new Response(r.body, { headers: h });
}
export const onRequest = () => json({ error: 'method' }, 405);
