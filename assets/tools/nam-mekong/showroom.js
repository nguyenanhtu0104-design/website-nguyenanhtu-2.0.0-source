/* Nam Mekong Grand Plaza · sa bàn 3D + giỏ hàng. Khung sa bàn Blanca City (PROJECT_RULES §17), WebGL2 thuần, không thư viện ngoài. */
(() => {
'use strict';
const $ = (s, r = document) => r.querySelector(s);
// Sa bàn vùng (PROJECT_RULES §19): trang vùng đặt window.SB_VUNG = { ten, phu, bai, neo: [lat, lon], duAn: 'du-an.json' } trước khi nạp file này.
// Không có SB_VUNG là sa bàn Thành phố mới (Nam Mekong, Artisan và các dự án trong nền tảng).
const VUNG = window.SB_VUNG || null;
const sharedRegion = !!VUNG?.shared;
// Sa bàn riêng một dự án theo khung Nam Mekong (PROJECT_RULES §17): trang dự án đặt window.SB_DA trước khi nạp file này,
// dữ liệu cùng cấu trúc Nam Mekong (chan-thap, mat-bang, can-ho, layout, chinh-sach) nằm cạnh trang. Không có SB_DA: giá trị Nam Mekong.
const DA = (!VUNG && window.SB_DA) || null;
const city = !VUNG && !DA && window.natCity;
let cityRenderer;
const PROJECT = DA ? DA.ten : VUNG ? VUNG.ten : 'Nam Mekong Grand Plaza', ZALO = '0978618149', ZALO_TXT = '0978 618 149';
const PLAN_W = 960, PLAN_H = 540, FLOOR_H = 1.45, UNIT = .44;
const TYPES = [
  { k: 'TH', name: 'Casa Townhouse', short: 'Townhouse', floors: 4, size: '7,5 × (17,5 / 18 / 20) m', pages: [12, 13], col: [.9, .52, .22], roof: .5 },
  { k: 'SL', name: 'Casa Villa song lập', short: 'Song lập', floors: 3, size: '10 × (16 – 20) m', pages: [19, 20], col: [.9, .8, .26], roof: 1.7 },
  { k: 'DL', name: 'Casa Villa đơn lập', short: 'Đơn lập', floors: 3, size: '14 × (19 / 20) m', pages: [26, 27], col: [.56, .76, .3], roof: 1.8 },
  { k: 'GV', name: 'Casa Grand Villa', short: 'Grand Villa', floors: 4, size: '16 × 22 m', pages: [29], col: [.22, .7, .72], roof: 1.4 },
];
const ZCOUNT = { g1: 905, g2: 717, artisan: 292 }, TONG_CAN = 1622;
const ZONES = [
  { key: 'all', name: 'Toàn cảnh', sub: 'Nam Mekong Grand Plaza và Artisan Park', col: '#e9c683' },
  { key: 'g1', name: 'Toà G1', sub: '30 tầng · 905 căn hộ', col: '#d39a5b' },
  { key: 'g2', name: 'Toà G2', sub: '30 tầng · 717 căn hộ', col: '#c47f63' },
  { key: 'artisan', name: 'Artisan Park', sub: 'Nhà phố, shophouse · Gamuda Land', col: '#7fb08c', duAn: 'artisan' },
];
// Sa bàn chung Thành phố mới Bình Dương: hai dự án trên cùng một nền ảnh vệ tinh (Tú chốt 21/11/2026).
if (VUNG) { ZONES.splice(1); ZONES[0].name = 'Toàn cảnh'; ZONES[0].sub = VUNG.ten; }
if (DA) { ZONES.splice(1); ZONES[0].sub = DA.ten; for (const k of DA.khu) { ZONES.push({ key: k.key, name: k.ten, sub: k.sub || '', col: k.hex || '#d39a5b' }); ZCOUNT[k.key] = k.so || 0; } }
const DU_AN = {
  nmk: { ten: 'Nam Mekong Grand Plaza', dc: 'Vòng xoay A1 · TP mới Bình Dương', bai: '/cam-nang/nam-mekong-grand-plaza/' },
  artisan: { ten: 'Artisan Park', dc: 'Đường Lê Hoàn · TP mới Bình Dương', bai: '/cam-nang/artisan-park/' },
};
if (DA) Object.assign(DU_AN.nmk, { ten: DA.ten, dc: DA.dc || '', bai: DA.bai || '/tim-nha/' });
const duAnCua = (zone) => (ZONES.find(z => z.key === zone) || {}).duAn || 'nmk';
// Khối tháp dựng từ mặt bằng từng tầng của chủ đầu tư (mat-bang.json), số tầng theo bảng hàng.
// Tú đính chính 19/11/2026: khối ghi E1 trên tổng mặt bằng là Beachtro, khối ghi E2 là Beacon.
// Chiều cao quy đổi: 2 tầng khối đế cao 5 m, các tầng căn hộ cao 3,6 m (trần 3,6 m theo mặt đứng E2).
const CAO_TANG = DA && DA.cao ? DA.cao.tang : 3.6, CAO_DE = DA && DA.cao ? DA.cao.de : 5.0, SO_TANG_DE = DA && DA.cao ? DA.cao.soTangDe : 2;
const caoM = (tang) => SO_TANG_DE * CAO_DE + Math.max(0, tang - SO_TANG_DE) * CAO_TANG;
const donVi = (met) => met / (GEO && GEO.tyLe ? GEO.tyLe.metTrenDonVi : 2.1958);
// Mỗi khối: hình bao khối đế, rồi các toà con mọc lên từ đó.
// Chân tháp Beacon và Beachtro cắt từ đường bao công trình trên tổng mặt bằng
// (chan-thap.json), chia lát dọc nên giữ đúng hình chữ U và nét gấp khúc của
// mặt bằng tầng điển hình (hồ sơ tư vấn 7/8/2026, trang 67 và 99).
// Thứ tự toà con từ trái sang phải trên tổng mặt bằng, khớp mã căn trong layout tầng.
let CHAN = null;
let CAN = null;   // quỹ căn hộ chủ đầu tư chia cho đại lý, nạp từ can-ho.json
let MB = null;
const LO_MA = new Map();   // mã lô -> thông tin lô có mã (sa bàn dự án thấp tầng, DA.loMinhHoa)    // mặt bằng tầng đã số hoá (mat-bang.json, scripts/so-hoa-mat-bang.py)
let CS = null;    // chính sách bán hàng từng phân khu (chinh-sach.json), tính bằng ban-tinh.js
let LAYOUT = null; // layout căn chính thức trong hồ sơ tư vấn (layout.json)
let METRO = null;  // tuyến metro số 1 và các ga (metro.json)
let ART = null;    // Artisan Park: dãy nhà, lô và quỹ đại lý (artisan.json)
const AP_TANG = 3.6, AP_MAI = 1.0;   // quy đổi chiều cao nhà phố, shophouse: 3,6 m mỗi tầng + 1 m tường mái
const AP_MAU = { TH: [.86, .66, .36], SH: [.80, .44, .34] };
const AP_TEN = { TH: 'Nhà phố 3 tầng', SH: 'Shophouse 4 tầng' };
const apCon = (q) => q && (q.tt === 'con' || q.tt === 'ckt');
const KHOI = [
  { zone: 'g1', col: [.83, .62, .38], ten: 'Toà G1' },
  { zone: 'g2', col: [.78, .52, .42], ten: 'Toà G2' },
];
if (DA) KHOI.splice(0, KHOI.length, ...DA.khu.map(k => ({ zone: k.key, col: k.col, ten: k.ten })));
// Dự án có mô hình chi tiết từng nhà (SB_DA.nhaMau, từ 2.193.0): phân khu thấp tầng khai `nha: true` trong khu.
// Chọn lô thì giữ nguyên mô hình, không trải ảnh mặt bằng, không cắt tầng. Phân khu cao tầng vẫn bóc tầng như cũ.
const khuCfg = z => DA && DA.khu.find(k => k.key === z) || null;
const laKhuNha = z => !!(DA && DA.nhaMau && khuCfg(z)?.nha);
const mbNha = () => !!state.mb && laKhuNha(state.mb.khu);
const caoMB = tang => mbNha() ? 0 : caoTang(tang);
const nhanTheKhu = z => ({ ...(DA && DA.nhanThe || {}), ...(khuCfg(z)?.nhanThe || {}) });
const THAP_B = [];
const NHOM = { g1: 1, g2: 2 };   // nhóm cắt tầng (iZ.z); dự án có bóc tầng trên sa bàn vùng thêm 'vtb:<id>' = 4, 5… khi nạp
if (DA) { delete NHOM.g1; delete NHOM.g2; DA.khu.forEach((k, i) => { NHOM[k.key] = DA.catChung ? 10 : 10 + i; }); }   // catChung (từ 2.136.0): các tháp dính nhau, bóc tầng cắt cùng lúc để tháp này không che tháp kia
const MAU_MAI = [.96, .95, .92];
// Ô đèn: mỗi căn còn trống trong quỹ đại lý là một ô sáng trên mặt đứng, đúng tầng và đúng vị trí căn trên mặt bằng.
// Chạm vào ô đèn: bóc tầng đó, mở mặt bằng và thẻ căn (PROJECT_RULES §16.2).
// Nam Mekong chưa có tình trạng căn từ chủ đầu tư nên không thắp; dự án khai SB_DA.oDen thì thắp căn 'trong' theo màu loại căn.
const MAU_LOAI = { STU: [.98, .84, .38], '1BR': [.99, .70, .36], '1BR+': [.99, .62, .34], '2BR': [.55, .86, .62], '2BR+': [.45, .80, .58], '3BR': [.48, .72, .98], '4BR': [.66, .58, .96], PH: [.90, .52, .86], DK: [.95, .55, .45], MU: [.98, .62, .50] };
if (DA && DA.mauLoai) Object.assign(MAU_LOAI, DA.mauLoai);
// Dự án thấp tầng (biệt thự, nhà phố): mỗi lô là một hộp trong mat-bang.json > hop, phần tử thứ 9 là mã căn.
// Căn đang mở bán (còn trống, hoặc có giá khi giỏ hàng chưa ghi tình trạng) tô màu loại căn cả nhà; lô khác để trắng (§16.2).
const MAU_TRANG = [.86, .85, .82];
function chonMaMB() { const m = state.mb, d = m && m.sel >= 0 && mbDung(); return d && d.can[m.sel] ? maDayDu(d.can[m.sel], m.tang) : null; }
function canMoBan(k) { return !!k && (k.tinhTrang === 'trong' || (k.tinhTrang == null && !!k.gia)); }
function oDenCan() {
  const t = []; if (!DA || !DA.oDen || !CAN || !MB) return t;
  for (const k of CAN.can) {
    if (k.tinhTrang !== 'trong') continue;
    const d = mbCua(k.phanKhu, k.tang); if (!d) continue;
    const c = d.can.find(x => x.toa === k.toa && x.so === k.can); if (!c || !c.poly) continue;
    const f = d.khung || khungToa(k.phanKhu); if (!f) continue;
    const us = c.poly.map(q => q[0] / d.rong), vs = c.poly.map(q => q[1] / d.cao);
    const u0 = Math.min(...us), u1 = Math.max(...us), v0 = Math.min(...vs), v1 = Math.max(...vs);
    const [x, y] = uvSaBan(f, (u0 + u1) / 2, (v0 + v1) / 2), ts = tangSo(k.tang), dz = donVi(caoM(ts)) - donVi(caoM(ts - 1));
    const mauDen = { khoi: k.phanKhu, zone: k.phanKhu, col: MAU_LOAI[k.loai] || [.98, .8, .4], can: k.ma, name: `${k.ma} · ${tenLoai(k.loai)} · còn trống` };
    if (c.den) { t.push(khoiBao(c.den.map(q => uvSaBan(f, q[0] / d.rong, q[1] / d.cao)), { ...mauDen, z0: donVi(caoM(ts - 1)) + dz * .18, z: donVi(caoM(ts)) - dz * .12 })); continue; }   // ô đèn theo mép khối thật
    t.push({ x, y, w: (u1 - u0) * f.w + donVi(.8), h: (v1 - v0) * f.h + donVi(.8), rot: f.rot, z0: donVi(caoM(ts - 1)) + dz * .18, z: donVi(caoM(ts)) - dz * .12, ...mauDen });
  }
  return t;
}
// Khung toà: tâm, kích thước, góc xoay (chan-thap.json) — toà đặt theo cạnh lô GCN, kích thước đo trên mặt bằng tầng.
function khungToa(z) {
  const d = CHAN && CHAN.khoi && CHAN.khoi[z]; if (!d) return null;
  return { x: d.tam[0], y: d.tam[1], w: d.rong, h: d.cao, rot: rad(d.xoay) };
}
// điểm (u, v) trên ảnh mặt bằng (0–1, v xuống) -> toạ độ sa bàn (x, y ảnh)
function uvSaBan(k, u, v) {
  const lx = (u - .5) * k.w, ly = (.5 - v) * k.h, c = Math.cos(k.rot), sn = Math.sin(k.rot);
  return [k.x + c * lx - sn * ly, k.y - (sn * lx + c * ly)];
}
// Khối theo đường nét layout căn hộ (từ 2.92.0, PROJECT_RULES §17.2 bước 15): mat-bang.json > bao[] = {ten, tu, den, dinh},
// đường bao sàn của từng nhóm tầng do scripts/khoi-tu-layout.py lấy từ mặt bằng tầng, dựng thẳng lên theo số tầng.
function khoiBao(dinh, o) {
  const xs = dinh.map(p => p[0]), ys = dinh.map(p => p[1]), x = (Math.min(...xs) + Math.max(...xs)) / 2, y = (Math.min(...ys) + Math.max(...ys)) / 2;
  return { ...o, x, y, w: 0, h: 0, rot: o.dinhCao || o.z, bao: dinh.map(([a, b]) => [a - x, y - b]) };   // rot (iZ.w): cao độ đỉnh toà, để sáng tối liền mạch qua các nhóm tầng
}
function dungBao(t, k, bao, top) {
  const dinhCao = donVi(caoM(top));
  for (const b of bao) {
    const z = donVi(caoM(b.den)), o = { khoi: k.zone, zone: k.zone, dinhCao };
    t.push(khoiBao(b.dinh, { ...o, z0: b.tu > 1 ? donVi(caoM(b.tu - 1)) : 0, z, col: k.col, name: b.ten || `${k.ten} · ${top} tầng` }));
    if (b.den >= top) t.push(khoiBao(b.dinh, { ...o, z0: z, z: z + donVi(CAO_TANG * .8), col: MAU_MAI, name: `${k.ten} · mái` }));
  }
}
let distantRoofCount = 0;
function dungThap() {
  // Group the thin caps at the end of the instance buffer. Their lot codes,
  // colours and pick targets remain attached to their original records.
  const t = [], caps = [];
  LO_MA.clear();
  for (const k of KHOI) {
    const f = khungToa(k.zone), mbk = MB && MB[k.zone];
    // hộp khối khai theo tầng: [x, y, rộng, sâu, góc độ, tầng từ, tầng đến] (toạ độ sa bàn); tháp trên khối đế khai tầng từ > 1
    if (mbk && mbk.hop) {
      const top = Math.max(...mbk.hop.map(b => b[6]), ...(mbk.bao || []).map(b => b.den));
      dungBao(t, k, mbk.bao || [], top);
      for (const [x, y, w, h, g, t0, t1, ten, ma, loai, lh, suy] of mbk.hop) {
        const z0 = t0 > 1 ? donVi(caoM(t0 - 1)) : 0, zt = donVi(caoM(t1)), nm = ten || `${k.ten} · ${t1} tầng`;
        if (loai && DA && DA.loMinhHoa) {   // lô minh hoạ theo tổng mặt bằng, chưa có bảng hàng (từ 2.78.0)
          const L = DA.loMinhHoa[loai] || {}, col = L.mau || k.col, name = ma ? `${ma} · ${L.ten || 'Lô thấp tầng'}` : `${k.ten} · ${L.ten || 'Lô thấp tầng'} · minh hoạ`;
          // lô có mã căn (từ 2.86.0): chạm vào là mở thẻ lô, mẫu thiết kế; chưa có bảng hàng
          const loMH = ma ? { ma, dt: ten, loai, lh, suy, khu: k.zone, x, y, w, h } : undefined, lo0 = ma ? undefined : { khu: k.zone, x, y };   // lô không mã: vẫn nhường chỗ cho nhà chi tiết
          if (loMH) {
            if (!LO_MA.has(ma)) LO_MA.set(ma, []);
            LO_MA.get(ma).push(loMH);
          }
          t.push({ x, y, w, h, rot: rad(g), z0, z: zt, khoi: k.zone, zone: k.zone, col, mau: 1, name, loMH, lo0, design: !suy && loai });
          caps.push({ x, y, w: w * .9, h: h * .9, rot: rad(g), z0: zt, z: zt + donVi(1), khoi: k.zone, zone: k.zone, col: col.map(v => v * .8), mau: 1, name, loMH, lo0 });
          continue;
        }
        if (ma) {   // lô thấp tầng: chạm vào là mở thẻ căn
          const c = canQuyMa(ma), mo = canMoBan(c), col = mo ? (MAU_LOAI[c.loai] || k.col) : MAU_TRANG;
          const name = c ? `${ma} · ${tenLoai(c.loai)} · ${mo ? 'đang mở bán' : 'chưa mở bán'}` : nm;
          if (laKhuNha(k.zone)) {   // mô hình chi tiết: khối đơn giản chỉ nhận lượt chạm; căn mở bán có dấu màu dưới chân nhà và trên mái
            const o = { x, y, rot: rad(g), khoi: k.zone, zone: k.zone, col, mau: 1, can: c ? ma : undefined, maLo: ma, lo: 1, name }, H = 4.4 + t1 * 3.35;
            t.push({ ...o, w, h, z0: 0, z: H, mau: mo ? 1 : 0 });
            t.push({ ...o, dau: true, mo, w: w + 1.8, h: h + 1.8, z0: 0, z: .42, col: mo ? col : [.95, .78, .42] });
            t.push({ ...o, dau: true, mo, w: 2.1, h: 2.1, z0: H + 1.6, z: H + 3.7, col: mo ? col : [.95, .78, .42] });
            continue;
          }
          t.push({ x, y, w: w + .06, h: h + .06, rot: rad(g), z0, z: zt, khoi: k.zone, zone: k.zone, col, mau: mo ? 1 : 0, can: c ? ma : undefined, lo: 1, name });
          t.push({ x, y, w: w * .94, h: h * .94, rot: rad(g), z0: zt, z: zt + donVi(CAO_TANG * .35), khoi: k.zone, zone: k.zone, col: mo ? col.map(v => v * .78) : MAU_MAI, mau: mo ? 1 : 0, can: c ? ma : undefined, lo: 1, name });
          continue;
        }
        t.push({ x, y, w: w + .06, h: h + .06, rot: rad(g), z0, z: zt, khoi: k.zone, zone: k.zone, col: k.col, name: nm });
        if (t1 >= top) t.push({ x, y, w, h, rot: rad(g), z0: zt, z: zt + donVi(CAO_TANG * .8), khoi: k.zone, zone: k.zone, col: MAU_MAI, name: `${k.ten} · mái` });
      }
      continue;
    }
    if (!f || !mbk || !mbk.lat) continue;
    for (const [u0, v0, u1, v1, tc] of mbk.lat) {
      const [x, y] = uvSaBan(f, (u0 + u1) / 2, (v0 + v1) / 2), w = (u1 - u0) * f.w + .06, h = (v1 - v0) * f.h, zt = donVi(caoM(tc));
      t.push({ x, y, w, h, rot: f.rot, z0: 0, z: zt, khoi: k.zone, zone: k.zone, col: k.col, name: `${k.ten} · ${tc} tầng` });
      t.push({ x, y, w, h, rot: f.rot, z0: zt, z: zt + donVi(CAO_TANG * .8), khoi: k.zone, zone: k.zone, col: !DA && tc < mbk.tangCuoi ? [.51,.65,.36] : MAU_MAI, mau:!DA && tc < mbk.tangCuoi, name: `${k.ten} · mái` });
    }
  }
  // khối đế tầng 1–2 theo mặt bằng tiện ích, mái là vườn
  const de = CHAN && CHAN.khoiDe;
  if (de) for (const [x, y, w, h, xoay, khu] of de.hop) {
    t.push({ x, y, w: w + .05, h: h + .05, rot: rad(xoay), z0: 0, z: de.cao, khoi: khu, zone: khu, col: [.70, .50, .36], mau: 1, name: 'Khối đế tầng 1–2 · thương mại, tiện ích' });
    t.push({ x, y, w: w + .05, h: h + .05, rot: rad(xoay), z0: de.cao, z: de.cao + .5, khoi: khu, zone: khu, col: [.38, .52, .30], mau: 1, name: 'Vườn mái khối đế' });
  }
  t.push(...oDenCan());
  t.push(...dungMetro());
  t.push(...dungArtisan());
  t.push(...dungCongTrinh());
  t.push(...dungDuAnNen());
  distantRoofCount = caps.length;
  return caps.length ? t.concat(caps) : t;
}
// Các dự án khác trong nền tảng Thành phố mới (du-an-nen.json): khối minh hoạ đặt tại toạ độ Tú gửi, số tầng theo nguồn công bố.
// Chưa có giỏ hàng: chạm vào khối mở thẻ dự án (hồ sơ, hỏi tư vấn, ký gửi). Khối nhẹ để thao tác mượt.
let DAN = null;
const DA_MAU = { 'Becamex Tokyu': [.78, .84, .76], 'CapitaLand Development': [.82, .79, .88] };
function daCao(tang) { return tang * 3.3 + 4; }
function dungDuAnNen() {
  const t = []; if (!DAN) return t;
  for (const d of DAN.duAn) {
    if(city && d.kienTruc){ const m=city.masses(d,geo,khoiBao); if(VTBS[d.id]) for(const x of m) x.khoi='vtb:'+d.id; t.push(...m); continue; }
    if (d.loai === 'chua') continue; // chưa có số tầng công bố: chỉ ghim, không dựng khối
    if (d.toa) {
      // hình khối theo mặt bằng tổng thể của chủ đầu tư: mỗi toà là vài hộp ghép theo đường bao (m, Đông/Bắc so với ll, góc từ hướng Đông)
      for (const o of d.toa) {
        const z = daCao(o.tang), c = o.mau || DA_MAU[d.cdt] || [.8, .8, .8], ten = `${d.ten} · ${o.nhan || 'Tháp ' + o.ten} · ${o.tang} tầng`;
        const v = VTBS[d.id], khoi = sharedRegion && d.detail ? 'region:'+d.id+':'+o.ten : v && (!v.phanKhu || o.phanKhu === v.phanKhu) ? 'vtb:' + d.id : 'da';
        // hộp: [Đông, Bắc, dài, rộng, góc, (z0, z1)] — z0/z1 tuỳ chọn cho khối đế, sàn tiện ích, tháp đặt trên đế
        const zMax = Math.max(...o.hop.map(b => b.length > 6 ? b[6] : z));
        for (const [e, n, w, h, g, z0 = 0, z1 = z] of o.hop) {
          const p = { x: d.tam[0] + e, y: d.tam[1] - n, rot: rad(g), khoi, zone: 'duan', da: d.id, toa: o.ten, name: ten };
          if(sharedRegion && o.outline) {
            const footprint=o.outline.map(([x,y])=>[d.tam[0]+x,d.tam[1]+y]);
            const base=d.cao.de*d.cao.soTangDe;
            const info={...p,mau:1,dinhCao:z1,step:d.cao.tang,base};
            const body=(bottom,top,col,scale=1)=>{
              const points=footprint.map(([x,y])=>[p.x+scale*(x-p.x),p.y+scale*(y-p.y)]);
              t.push(khoiBao(points,{...info,z0:bottom,z:top,col}));
            };
            body(0,1.3,[.62,.64,.56],1.07);
            body(1.3,base,[.62,.60,.51]);
            body(base,z1,c);
            body(z1,z1+1.05,[.78,.76,.67]);
            body(z1+1.05,z1+1.32,[.43,.50,.46],.93);
            continue;
          }
          t.push({ ...p, w, h, z0, z: z1, col: c, mau: 1 });
          if (z1 >= zMax - .01) t.push({ ...p, w: Math.max(.5, w - 1.2), h: Math.max(.5, h - 1.2), z0: z1, z: z1 + 1.2, col: [.93, .93, .9], mau: 1 });
        }
      }
      continue;
    }
    const goc = rad(d.xoay), ux = Math.cos(goc), uy = -Math.sin(goc), vx = -uy, vy = ux, col = DA_MAU[d.cdt] || [.8, .8, .8];
    const them = (du, dv, w, h, z0, z, c, mau = 1) => t.push({ x: d.tam[0] + du * ux + dv * vx, y: d.tam[1] + du * uy + dv * vy, w, h, rot: goc, z0, z, khoi: 'da', zone: 'duan', da: d.id, col: c, mau, name: d.ten });
    if (d.loai === 'thap') {
      const n = d.thap, cao = Math.max(...d.tang), w = d.rong || (cao > 30 ? 38 : cao > 14 ? 46 : 50), h = d.rong ? d.rong * .6 : cao > 30 ? 28 : 20;
      const vt = n === 4 ? [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([a, b]) => [a * (w / 2 + 12), b * (h / 2 + 16)]) : Array.from({ length: n }, (_, i) => [(i - (n - 1) / 2) * (w + 18), 0]);
      const bx = Math.max(...vt.map(v => Math.abs(v[0]))) * 2 + w + 8, by = Math.max(...vt.map(v => Math.abs(v[1]))) * 2 + h + 8;
      them(0, 0, bx, by, 0, 7, col.map(v => v * .86));                               // khối đế
      vt.forEach(([du, dv], i) => { const z = (d.caoMet && d.caoMet[i]) || daCao(d.tang[i] || d.tang[0]); them(du, dv, w, h, 7, z, col); them(du, dv, w - 2, h - 2, z, z + 1.2, [.93, .93, .9]); });
    } else {
      // thấp tầng: dãy nhà minh hoạ trong khu đất (diện tích công bố, không có thì khoảng 2 ha)
      const side = Math.sqrt((d.dienTich || 2) * 1e4), z = d.tang * 3.6 + 1, buoc = 36, nDay = Math.max(2, Math.floor(side / buoc));
      for (let i = 0; i < nDay; i++) { const dv = (i - (nDay - 1) / 2) * buoc; them(0, dv - 8, side * .86, 15, 0, z, col); them(0, dv + 8, side * .86, 15, 0, z, col); }
    }
  }
  return t;
}
const daCua = (id) => DAN && DAN.duAn.find(d => d.id === id);
// Công trình mốc quanh vòng xoay A1 (cong-trinh.json): vị trí theo ảnh vệ tinh, khối theo số tầng công bố.
let CT = null;
function dungCongTrinh() {
  const t = []; if (!CT) return t;
  for (const c of CT.congTrinh) for (const [x, y, w, h, xoay, z0, z, col, mau] of c.khoi)
    t.push({ x, y, w, h, rot: rad(xoay), z0, z, khoi: c.nhom || 'ct', zone: 'congtrinh', ct: c.id, col, mau, name: c.ten + ' · ' + c.phu });
  return t;
}
// Artisan Park: mỗi lô một khối, chia đều dãy nhà theo số lô trên mặt bằng phân lô. Căn còn trong quỹ đại lý tô màu loại căn;
// căn đã bán, đang khoá và lô ngoài quỹ để trống (PROJECT_RULES §16.2).
function dungArtisan() {
  const t = []; if (!ART) return t;
  for (const l of ART.lo) {
    const q = l.q, tang = (q && q.tang) || (l.loai === 'SH' ? 4 : 3), cao = tang * AP_TANG + AP_MAI, con = apCon(q);
    const goc = rad(l.xoay), w = l.rong - .35, h = l.sau;
    const ten = `${l.ma} · ${AP_TEN[l.loai]}` + (q ? (con ? ' · còn trong quỹ' : q.tt === 'daban' ? ' · đã bán' : ' · đang khoá') : '');
    t.push({ x: l.tam[0], y: l.tam[1], w, h, rot: goc, z0: 0, z: cao, khoi: 'artisan', zone: 'artisan', ap: l.ma, con, col: con ? AP_MAU[l.loai] : [.80, .78, .74], mau: con ? 1 : 0, name: ten });
    t.push({ x: l.tam[0], y: l.tam[1], w: w - .4, h: h - .4, rot: goc, z0: cao, z: cao + .35, khoi: 'artisan', zone: 'artisan', ap: l.ma, con, col: con ? AP_MAU[l.loai].map(v => v * .55 + .42) : MAU_MAI, mau: 1, name: ten });
    // dấu màu trên nóc lô còn trong quỹ: giữ lại khi mô hình chi tiết đã tải, không che kiểu mái
    if (con) t.push({ x: l.tam[0], y: l.tam[1], w: 1.5, h: 1.5, rot: goc, z0: cao + 2.4, z: cao + 3.7, khoi: 'artisan', zone: 'artisan', ap: l.ma, con, dau: true, col: AP_MAU[l.loai], mau: 1, name: ten });
  }
  return t;
}
const apLo = (ma) => ART && ART.lo.find(l => l.ma === ma);
const apGiaVAT = (q) => q && q.gia ? q.gia + (q.gia - q.sdd) * .1 : null;   // VAT 10% chỉ trên phần nhà, tiền sử dụng đất không chịu VAT
function apTam() {
  if (!ART) return [133, -50];
  const n = ART.lo.length; return [ART.lo.reduce((s, l) => s + l.tam[0], 0) / n, ART.lo.reduce((s, l) => s + l.tam[1], 0) / n];
}
// Tuyến metro số 1 Bình Dương (metro.json): cầu cạn trên dải phân cách, trụ đỡ, nhà ga trên cao; ga S1 tại tâm vòng xoay A1.
function dungMetro() {
  const t = [], m = METRO; if (!m) return t;
  const cn = m.catNgang, ray = cn.caoRay, dam = [.66, .66, .64], tru = [.6, .6, .58];
  const ganGa = (x, y) => m.ga.some(g => Math.hypot(x - g.tam[0], y - g.tam[1]) < g.dai / 2 + (g.loai === 'trung-tam' ? 10 : 4));
  const P = m.tuyen; let quang = 0;
  for (let i = 1; i < P.length; i++) {
    const [x0, y0] = P[i - 1], [x1, y1] = P[i], dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy);
    const goc = Math.atan2(-dy, dx);   // góc trong hệ thế giới (y lên)
    t.push({ x: (x0 + x1) / 2, y: (y0 + y1) / 2, w: L + .4, h: cn.rongDam, rot: goc, z0: ray - 2, z: ray, khoi: 'metro', zone: 'metro', col: dam, mau: 1, name: 'Tuyến metro số 1 · cầu cạn' });
    for (let s = (cn.khoangTru - quang) % cn.khoangTru; s < L; s += cn.khoangTru) {
      const x = x0 + dx * s / L, y = y0 + dy * s / L;
      if (!ganGa(x, y)) t.push({ x, y, w: 2.4, h: 3.2, rot: goc, z0: 0, z: ray - 2, khoi: 'metro', zone: 'metro', col: tru, mau: 1, name: 'Tuyến metro số 1 · trụ cầu cạn' });
    }
    quang = (quang + L) % cn.khoangTru;
  }
  for (const g of m.ga) {
    const [x, y] = g.tam, goc = rad(g.xoay);
    // S1 có mái tròn độc lập. Phần sân ga nối tiếp cầu cạn nằm trong lõi kính.
    const dai = g.loai==='trung-tam' ? Math.min(g.dai,62) : g.dai;
    t.push({ x, y, w: dai, h: g.rong, rot: goc, z0: 6, z: ray + 4.5, khoi: 'metro', zone: 'metro', col: [.84, .86, .88], mau: 1, name: g.ten + ' · nhà ga trên cao' });
    t.push({ x, y, w: dai + 4, h: g.rong + 2, rot: goc, z0: ray + 4.5, z: ray + 6, khoi: 'metro', zone: 'metro', col: [.55, .60, .66], mau: 1, name: g.ten + ' · mái ga' });
    for (const d of [-1, 1]) t.push({ x: x + d * dai * .3 * Math.cos(goc), y: y - d * dai * .3 * Math.sin(goc), w: 6, h: g.rong - 4, rot: goc, z0: 0, z: 6, khoi: 'metro', zone: 'metro', col: tru, mau: 1, name: g.ten + ' · lối lên xuống' });
    if (g.loai !== 'trung-tam') continue;
    // Ga trung tâm theo phối cảnh (báo cáo tham vấn và phối cảnh chủ đầu tư): lõi kính trên hàng cột, vành lam tím xoắn,
    // mái vườn có giếng trời hình phễu trắng ở giữa, ống kính dẫn khách sang phía dự án.
    const R = 42, cao = 30, chan = 7, ten = g.ten + ' · ga trung tâm';
    const vong = (rm, day, za, zb, col, n, ten2) => { const b2 = 2 * Math.PI / n; for (let k = 0; k < n; k++) { const a = k * b2; t.push({ x: x + rm * Math.cos(a), y: y - rm * Math.sin(a), w: day, h: 2 * rm * Math.sin(b2 / 2) + .5, rot: a, z0: za, z: zb, khoi: 'metro', zone: 'metro', col, mau: 1, name: ten2 || ten }); } };
    for (let k = 0; k < 18; k++) { const a = k / 18 * 2 * Math.PI; t.push({ x: x + (R - 9) * Math.cos(a), y: y - (R - 9) * Math.sin(a), w: 1.8, h: 1.8, rot: a, z0: 0, z: chan, khoi: 'metro', zone: 'metro', col: [.86, .85, .82], mau: 1, name: ten }); }
    vong(R - 7, .8, chan, cao - 1, [.34, .47, .58], 48);                       // lõi kính
    vong(R - 9, 2, chan - .6, chan, [.80, .80, .78], 40);                      // sàn ga
    const NL = 148;
    for (let k = 0; k < NL; k++) {                                             // lam tím xoắn
      const a = k / NL * 2 * Math.PI, m = .5 + .5 * Math.sin(a * 2 + 1);
      t.push({ x: x + R * Math.cos(a), y: y - R * Math.sin(a), fin:true, w: 4.6, h: .28, rot: a + .62, z0: chan - .5, z: cao + 3.4, khoi: 'metro', zone: 'metro', col: [.57 + .15 * m, .37 + .15 * (1 - m), .91 - .09 * m], mau: 1, name: ten });
    }
    vong((R - 2.6 + 15) / 2, R - 2.6 - 15, cao - .6, cao + .4, [.44, .62, .30], 56, g.ten + ' · mái vườn');
    vong(R - 1.8, 1.8, cao - .6, cao + 1.2, [.94, .94, .92], 56);              // mép mái trắng
    [[14.5, 1.6, cao - 1.2, cao + .7], [12.5, 2.2, cao - 2.4, cao - .4], [10.2, 2.4, cao - 3.6, cao - 1.6]].forEach(([r, d, za, zb]) => vong(r, d, za, zb, [.95, .95, .93], 40, g.ten + ' · giếng trời'));
    // ống kính dẫn khách về phía Nam Mekong (phối cảnh chủ đầu tư)
    const huong = Math.atan2(-(270 - y), 480 - x), ux = Math.cos(huong), uy = -Math.sin(huong);
    t.push({ x: x + ux * (R + 30), y: y + uy * (R + 30), w: 64, h: 7, rot: huong, z0: 8, z: 13.5, khoi: 'metro', zone: 'metro', col: [.52, .72, .78], mau: 1, name: g.ten + ' · ống kính dẫn khách (minh hoạ)' });
  }
  // một đoàn tàu vào ga S1 từ phía dự án (minh hoạ)
  const s1 = m.ga.find(g => g.loai === 'trung-tam');
  if (s1) {
    const goc = rad(s1.xoay), ux = Math.cos(goc), uy = -Math.sin(goc), dd = 175;
    const x = s1.tam[0] + ux * dd - uy * 2.4, y = s1.tam[1] + uy * dd + ux * 2.4;
    t.push({ x, y, w: 78, h: 3.1, rot: goc, z0: ray, z: ray + 3.8, khoi: 'metro', zone: 'metro', col: [.93, .94, .96], mau: 1, name: 'Tàu metro (minh hoạ)' });
    t.push({ x, y, w: 78.2, h: 3.2, rot: goc, z0: ray + 1.6, z: ray + 2.2, khoi: 'metro', zone: 'metro', col: [.16, .36, .74], mau: 1, name: 'Tàu metro (minh hoạ)' });
  }
  return t;
}
let TOWERS = [];
// Vị trí thực địa (PROJECT_RULES §17, tầng 4). Tổng mặt bằng là bản vẽ tiếp thị: nén theo chiều dọc và lệch
// từng cụm, nên không dán cả tấm lên bản đồ. Mỗi khối nhà (song lập, đơn lập, Grand Villa, nhà phố, tháp căn hộ)
// tách riêng và có một ghim thật trong georef.json > khoi: vĩ độ, kinh độ tâm khối và hệ số giãn so với bản vẽ.
// Nền "Tổng mặt bằng": khối nằm theo bản vẽ. Nền bản đồ và "Chồng lớp": khối nằm theo ghim.
const VT = { t: 1, dich: 1, co: false };          // 0 = theo bản vẽ, 1 = theo ghim thực địa
function datThucDia() {
  const kh = GEO && GEO.khoi;
  for (const u of U) { u.px = u.x; u.py = u.y; u.rx = u.x; u.ry = u.y; }
  for (const o of TOWERS) { o.px = o.x; o.py = o.y; o.pw = o.w; o.ph = o.h; o.rx = o.x; o.ry = o.y; o.rw = o.w; o.rh = o.h; }
  if (!kh || !geo.ok) return;
  const thuc = d => { const [wx, wy] = geo.world(d.ghim[0], d.ghim[1]); return [wx, PLAN_H - wy]; };
  const ds = (kh.ds || []).filter(d => d.ghim && d.khung).map(d => ({ ...d, R: thuc(d) }));
  let n = 0;
  for (const u of U) {
    const d = ds.find(d => d.loai === TYPES[u.t].k && u.px >= d.khung[0] && u.px <= d.khung[2] && u.py >= d.khung[1] && u.py <= d.khung[3]);
    if (!d) continue;
    const [sx, sy] = d.tyLe || [1, 1];
    u.rx = d.R[0] + (u.px - d.tamBanVe[0]) * sx; u.ry = d.R[1] + (u.py - d.tamBanVe[1]) * sy; u.khoi = d.ma; n++;
  }
  const th = new Map((kh.thap || []).filter(d => d.ghim).map(d => [d.ma, { ...d, R: thuc(d) }]));
  for (const o of TOWERS) {
    const d = th.get(o.khoi); if (!d) continue;
    const [sx, sy] = d.tyLe || [1, 1], [cx, cy] = d.tamBanVe;
    o.rx = d.R[0] + (o.px - cx) * sx; o.ry = d.R[1] + (o.py - cy) * sy; o.rw = o.pw * sx; o.rh = o.ph * sy;
  }
  VT.co = n > 0 || th.size > 0;
}
function datViTri(t) {
  VT.t = t;
  for (const u of U) { u.x = u.px + (u.rx - u.px) * t; u.y = u.py + (u.ry - u.py) * t; }
  for (const o of TOWERS) { o.x = o.px + (o.rx - o.px) * t; o.y = o.py + (o.ry - o.py) * t; o.w = o.pw + (o.rw - o.pw) * t; o.h = o.ph + (o.rh - o.ph) * t; }
  capNhatNhanViTri();
}
const viTriDich = () => (state.base === 'plan' || !VT.co ? 0 : 1);
const STATUS = { available: ['Còn hàng', [.3, .78, .5], 'ok'], reserved: ['Giữ chỗ', [.95, .72, .25], 'warn'], sold: ['Đã bán', [.55, .56, .58], ''] };
const nf = new Intl.NumberFormat('vi-VN');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmtTime = t => new Date(t).toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' });
const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
const rgb = c => '#' + c.map(v => Math.round(v * 255).toString(16).padStart(2, '0')).join('');

/* ---------- dữ liệu ---------- */
const U = [];            // căn Casa Villa mô phỏng
let inv = { updatedAt: null, source: null, units: {} };
const state = { pcMo: 0, loSel: null, zone: 'all', type: -1, sel: -1, hover: -1, tab: 'chon', mode: 'type', cart: [], q: '', sheet: 0, base: 'osm', sunT: null, osm: 'chua', night: false, hideLabels: matchMedia('(pointer:coarse)').matches && innerWidth < 860, blocks: true, cut: 0, market: 'all', rail: null, ranh: true, canToa: '', canTT: '', canLoai: '', canKhu: '', qcan: '',
  canMa: null, apMa: null, apLoai: '', apTT: 'con', pttt: null, bt: { ngayKy: null, tyLeVay: .7, laiSau: 10.5, namVay: 25 }, phieu: null, daChat: null, tvTen: '', tvNhan: '', chiTrong: !!(DA && DA.chiTrongMacDinh) };
let GEO = null, SUN = null;
// Danh sách căn tham vấn: chỉ giữ căn cụ thể (căn hộ theo mã, căn Casa trên sa bàn); bỏ mục "quan tâm phân khu" của bản cũ.
let region;
const CART_KEY = VUNG ? 'nat.region.'+location.pathname.replace(/\/(?:index[.]html)?$/, '')+'.cart.v2' : DA ? DA.ma + '.cart.v1' : 'nmk.cart.v1';
try { state.cart = JSON.parse(localStorage.getItem(CART_KEY) || '[]').filter(x => x && typeof x.k==='string' && (sharedRegion || (x.label && /^(can|u|ap|tm|da):/.test(x.k)))).slice(0, 12); } catch {}
const saveCart = () => { try { localStorage.setItem(CART_KEY, JSON.stringify(state.cart)); } catch {} };

function buildUnits(geo) {
  const perType = [0, 0, 0, 0];
  geo.forEach((r, i) => {
    const t = r.t, vertical = !!r.vertical;
    const fw = (vertical ? r.displayDepth : r.front) * UNIT, fh = (vertical ? r.front : r.displayDepth) * UNIT;
    const bwRaw = vertical ? r.bodyDepth : r.bodyWidth, bhRaw = vertical ? r.bodyWidth : r.bodyDepth;
    perType[t]++;
    U.push({
      id: i, t, x: r.x, y: r.y, vertical, fw, fh,
      bw: bwRaw ? bwRaw * UNIT : fw * .7, bh: bhRaw ? bhRaw * UNIT : fh * .62,
      front: r.front, depth: r.depth ?? r.displayDepth, exact: r.depth != null,
      code: TYPES[t].k + '-' + String(perType[t]).padStart(3, '0'),
    });
  });
  // gom dãy: cùng loại, cùng hướng, cùng hàng, liền kề
  const groups = new Map();
  for (const u of U) {
    const key = u.t + '|' + (u.vertical ? 'v' + Math.round(u.x) : 'h' + Math.round(u.y));
    (groups.get(key) || groups.set(key, []).get(key)).push(u);
  }
  const rows = [];
  for (const g of groups.values()) {
    g.sort((a, b) => u2(a, g[0]) - u2(b, g[0]));
    let cur = [g[0]];
    for (let i = 1; i < g.length; i++) {
      const gap = Math.abs(u2(g[i], g[0]) - u2(g[i - 1], g[0]));
      if (gap > Math.max(g[i].fw, g[i].fh) * 1.1) { rows.push(cur); cur = []; }
      cur.push(g[i]);
    }
    rows.push(cur);
  }
  function u2(u, ref) { return ref.vertical ? u.y : u.x; }
  rows.sort((a, b) => a[0].t - b[0].t || a[0].y - b[0].y || a[0].x - b[0].x);
  const rowNo = [0, 0, 0, 0];
  for (const r of rows) {
    const no = ++rowNo[r[0].t];
    r.forEach((u, i) => { u.row = no; u.n = i + 1; u.rowN = r.length; });
  }
}
const lab = u => TYPES[u.t].name + ' · Dãy ' + u.row + ' · Căn ' + u.n;
const land = u => Math.round(u.front * u.depth);
const unitInv = u => inv.units && inv.units[u.code];
const hasInv = () => inv.units && Object.keys(inv.units).length > 0;

/* ---------- toán ---------- */
const M = {
  persp(f, a, n, fa) { const t = 1 / Math.tan(f / 2), q = 1 / (n - fa); return [t / a, 0, 0, 0, 0, t, 0, 0, 0, 0, (fa + n) * q, -1, 0, 0, 2 * fa * n * q, 0]; },
  look(e, c, up) {
    let z = [e[0] - c[0], e[1] - c[1], e[2] - c[2]]; const zl = Math.hypot(...z); z = z.map(v => v / zl);
    let x = [up[1] * z[2] - up[2] * z[1], up[2] * z[0] - up[0] * z[2], up[0] * z[1] - up[1] * z[0]]; const xl = Math.hypot(...x); x = x.map(v => v / xl);
    const y = [z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0]];
    return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -(x[0] * e[0] + x[1] * e[1] + x[2] * e[2]), -(y[0] * e[0] + y[1] * e[1] + y[2] * e[2]), -(z[0] * e[0] + z[1] * e[1] + z[2] * e[2]), 1];
  },
  mul(a, b) { const o = new Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) o[j * 4 + i] = a[i] * b[j * 4] + a[4 + i] * b[j * 4 + 1] + a[8 + i] * b[j * 4 + 2] + a[12 + i] * b[j * 4 + 3]; return o; },
};

/* ---------- mặt trời (thuật toán NOAA) và phép chiếu địa lý ---------- */
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;
const wrap = (a, b) => ((a % b) + b) % b;
function sunPosition(ms, lat, lon) {
  const t = (ms / 86400000 + 2440587.5 - 2451545) / 36525;
  const L0 = wrap(280.46646 + t * (36000.76983 + t * 0.0003032), 360);
  const Md = 357.52911 + t * (35999.05029 - 0.0001537 * t), M = rad(Md);
  const e = 0.016708634 - t * (0.000042037 + 0.0000001267 * t);
  const C = Math.sin(M) * (1.914602 - t * (0.004817 + 0.000014 * t)) + Math.sin(2 * M) * (0.019993 - 0.000101 * t) + Math.sin(3 * M) * 0.000289;
  const omega = 125.04 - 1934.136 * t;
  const appLong = L0 + C - 0.00569 - 0.00478 * Math.sin(rad(omega));
  const e0 = 23 + (26 + (21.448 - t * (46.815 + t * (0.00059 - t * 0.001813))) / 60) / 60;
  const eps = e0 + 0.00256 * Math.cos(rad(omega));
  const decl = deg(Math.asin(Math.sin(rad(eps)) * Math.sin(rad(appLong))));
  const y = Math.pow(Math.tan(rad(eps / 2)), 2);
  const eqTime = 4 * deg(y * Math.sin(2 * rad(L0)) - 2 * e * Math.sin(M) + 4 * e * y * Math.sin(M) * Math.cos(2 * rad(L0)) - 0.5 * y * y * Math.sin(4 * rad(L0)) - 1.25 * e * e * Math.sin(2 * M));
  const ha = wrap((ms / 60000) % 1440 + eqTime + 4 * lon, 1440) / 4 - 180;
  const latR = rad(lat), dR = rad(decl), haR = rad(ha);
  const cosZ = Math.min(1, Math.max(-1, Math.sin(latR) * Math.sin(dR) + Math.cos(latR) * Math.cos(dR) * Math.cos(haR)));
  const zen = deg(Math.acos(cosZ));
  let az, den = Math.cos(latR) * Math.sin(rad(zen));
  if (Math.abs(den) > 1e-9) {
    const c = Math.min(1, Math.max(-1, (Math.sin(latR) * cosZ - Math.sin(dR)) / den));
    az = ha > 0 ? wrap(deg(Math.acos(c)) + 180, 360) : wrap(540 - deg(Math.acos(c)), 360);
  } else az = ha > 0 ? 180 : 0;
  let el = 90 - zen, ref = 0;
  if (el <= 85) {
    const te = Math.tan(rad(el));
    ref = (el > 5 ? 58.1 / te - 0.07 / Math.pow(te, 3) + 0.000086 / Math.pow(te, 5)
        : el > -0.575 ? 1735 + el * (-518.2 + el * (103.4 + el * (-12.79 + el * 0.711))) : -20.772 / te) / 3600;
  }
  return { az, el: el + ref, decl, eqTime };
}
function sunTimes(ms, lat, lon) {
  const d0 = Math.floor(ms / 86400000) * 86400000;
  const { decl, eqTime } = sunPosition(d0 + 43200000, lat, lon);
  const noon = 720 - 4 * lon - eqTime;
  const latR = rad(lat), dR = rad(decl);
  const cosHA = (Math.cos(rad(90.833)) - Math.sin(latR) * Math.sin(dR)) / (Math.cos(latR) * Math.cos(dR));
  if (cosHA > 1 || cosHA < -1) return { rise: null, noon: d0 + noon * 60000, set: null };
  const h = deg(Math.acos(cosHA)) * 4;
  return { rise: d0 + (noon - h) * 60000, noon: d0 + noon * 60000, set: d0 + (noon + h) * 60000 };
}
// Phép chiếu: hệ tọa độ thế giới của sa bàn (X = plan x, Y = PLAN_H - plan y) <-> WGS84
let mapFrame, batTrach;
const geo = {
  ok: false, mpu: 1.911, north: 44, lat0: 10.3801303, lon0: 107.1345989, wx0: 488, wy0: PLAN_H - 268,
  init(g) {
    try {
      this.mpu = g.tyLe.metTrenDonVi; this.north = g.huong.bacSoVoiTrucDocAnh;
      this.lat0 = g.neo.lat; this.lon0 = g.neo.lon; this.wx0 = g.neo.planX; this.wy0 = PLAN_H - g.neo.planY;
      this.n = [Math.sin(rad(this.north)), Math.cos(rad(this.north))];   // vector Bắc trong hệ thế giới
      this.e = [Math.cos(rad(this.north)), -Math.sin(rad(this.north))];  // vector Đông
      // mét trên một độ, cùng công thức với scripts/khop-sa-ban.py để ảnh nghiệm thu khớp đúng trang
      const f = rad(this.lat0);
      this.mLat = 111132.92 - 559.82 * Math.cos(2 * f) + 1.175 * Math.cos(4 * f);
      this.mLon = 111412.84 * Math.cos(f) - 93.5 * Math.cos(3 * f);
      this.ok = true;
    } catch { this.ok = false; }
    return this.ok;
  },
  dir(bearing) { const b = rad(bearing); return [this.n[0] * Math.cos(b) + this.e[0] * Math.sin(b), this.n[1] * Math.cos(b) + this.e[1] * Math.sin(b)]; },
  latLon(wx, wy) {
    const dx = wx - this.wx0, dy = wy - this.wy0;
    const nm = (dx * this.n[0] + dy * this.n[1]) * this.mpu, em = (dx * this.e[0] + dy * this.e[1]) * this.mpu;
    return [this.lat0 + nm / this.mLat, this.lon0 + em / this.mLon];
  },
  world(lat, lon) {
    const nm = (lat - this.lat0) * this.mLat / this.mpu, em = (lon - this.lon0) * this.mLon / this.mpu;
    return [this.wx0 + this.n[0] * nm + this.e[0] * em, this.wy0 + this.n[1] * nm + this.e[1] * em];
  },
};
function sunNow() {
  const ms = state.sunT ?? Date.now();
  const p = sunPosition(ms, geo.lat0, geo.lon0), t = sunTimes(ms, geo.lat0, geo.lon0);
  return { ms, ...p, ...t, ngay: !!(p.el > -0.833) };
}

/* ---------- camera ---------- */
// Kéo xa nhất khoảng 7,9 km để thấy cả Thành phố mới Bình Dương quanh dự án.
const XA_NHAT = (DA && DA.xaNhat) || VUNG?.xaNhat || 7900;
// Toàn cảnh: khung cả Nam Mekong (vòng xoay A1) và Artisan Park (Lê Hoàn), cách nhau khoảng 470 m.
const HOME = { tx: 318, ty: PLAN_H - 115, tz: 20, dist: 980, yaw: .62, pitch: .8 };
if (!DA && !VUNG) Object.assign(HOME,{tx:461,ty:PLAN_H-365,tz:16,dist:665,pitch:.59});
if (DA && DA.home) Object.assign(HOME, DA.home);
// Góc nhìn tư vấn view: đứng trên dự án nhìn ra biển, ở độ cao camera cho trước (mét so với mặt đất).
// Hướng ra biển: bờ Bãi Sau đoạn này chạy theo phương vị khoảng 60° (đo trên ảnh vệ tinh), nên pháp tuyến
// ra biển là 150°. Quy về toạ độ sa bàn: Bắc nằm ở góc `bac` thuận kim đồng hồ so với trục dọc ảnh,
// nên phương vị β ứng với góc ảnh (bac + β).
const PHUONG_BIEN = DA && DA.phuong != null ? DA.phuong : 25;    // hướng nhìn chính: từ phía vòng xoay A1 nhìn lên hai toà (Bắc – Đông Bắc), mặt toà đón nắng chiều
function gocDoCao(met) {
  const mpu = (GEO && GEO.tyLe && GEO.tyLe.metTrenDonVi) || 2.1536;
  if (sharedRegion) {
    const pitch = met >= 900 ? .62 : .5;
    return {tx:T.tx,ty:T.ty,tz:0,dist:met/mpu/Math.sin(pitch),pitch,yaw:T.yaw};
  }
  const bac = geo.north;
  const a = rad(bac + PHUONG_BIEN);                 // góc so với trục dọc ảnh, thuận kim đồng hồ
  const nhin = [Math.sin(a), Math.cos(a)];          // hướng nhìn trong toạ độ thế giới (y lên)
  const pitch = met >= 900 ? .62 : .5;
  const dist = met / mpu / Math.sin(pitch);
  const [ax, ay] = duAnCua(state.zone) === 'artisan' ? apTam() : [480, 270];
  const tam = [ax + nhin[0] * met * .35, (PLAN_H - ay) + nhin[1] * met * .35];
  return { tx: tam[0], ty: tam[1], tz: 0, dist, pitch, yaw: Math.atan2(-nhin[0], nhin[1]) };
}
function doCaoMet() {
  const mpu = (GEO && GEO.tyLe && GEO.tyLe.metTrenDonVi) || 2.1536;
  return Math.max(0, (C.tz + C.dist * Math.sin(C.pitch)) * mpu);
}
function homeView() { return { ...HOME, yaw:city ? .53 : VUNG?.home ? VUNG.home.yaw : mapFrame?.yawN ?? HOME.yaw, dist: HOME.dist * (innerWidth < 860 ? 1.1 : Math.min(1.3, Math.max(.9, 950 / Math.max(620, canvas.clientWidth)))) }; }
const C = { ...HOME }, T = { ...HOME };
const W = y => PLAN_H - y; // y ảnh → Y thế giới
let gestures;
function fly(o, instant) {
  gestures?.stop();
  if (instant) natMovingUntil = performance.now() + 220;
  Object.assign(T, o);
  // After several turns a preset should take the shorter arc, not unwind all turns.
  if (!instant && Number.isFinite(o.yaw)) {
    const delta = o.yaw-C.yaw;
    T.yaw = C.yaw + Math.atan2(Math.sin(delta),Math.cos(delta));
  }
  T.pitch = Math.max(.07, Math.min(1.54, T.pitch)); T.dist = Math.max(28, Math.min(XA_NHAT, T.dist)); if (T.tz == null) T.tz = 0;
  if (instant || reduce) Object.assign(C, T);
  dirty = true;
}
function zoneView(key, type = -1) {
  if (key === 'casa' || key === 'all') {
    let list = U; if (type >= 0) list = U.filter(u => u.t === type);
    if (key === 'all') return homeView();
    const xs = list.map(u => u.x), ys = list.map(u => u.y);
    const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    const span = Math.max(x1 - x0, (y1 - y0) * 1.8) + 60;
    return { tx: (x0 + x1) / 2, ty: W((y0 + y1) / 2), tz: 6, dist: Math.min(900, span * .95), pitch: .85, yaw: T.yaw };
  }
  if (key === 'artisan') { const [x, y] = apTam(); return { tx: x, ty: W(y), tz: 6, dist: innerWidth < 860 ? 470 : 400, pitch: .62, yaw: city ? .32 : T.yaw }; }
  if (DA && DA.khuView && DA.khuView[key]) return { ...DA.khuView[key], yaw: T.yaw };
  const t = TOWERS.filter(o => o.zone === key);
  if (!t.length) return homeView();
  const x = t.reduce((s, o) => s + o.x, 0) / t.length, y = t.reduce((s, o) => s + o.y, 0) / t.length;
  return { tx: x, ty: W(y), tz: 48, dist: 330, pitch: .6, yaw: city && key==='g1' ? -.86 : city && key==='g2' ? .53 : T.yaw };
}

/* ---------- WebGL ---------- */
const canvas = $('#gl');
// ?chup=1: chế độ chụp ảnh đại diện giỏ hàng từ khối 3D (scripts/chup-anh-sa-ban.py). Ẩn toàn bộ giao diện.
const CHUP = new URLSearchParams(location.search).get('chup') === '1';
if (CHUP) document.documentElement.classList.add('chup');
// Use the high-DPI backing buffer instead of extra MSAA samples on touch screens.
const coarseScreen = matchMedia('(pointer:coarse)').matches;
const gl = canvas.getContext('webgl2', { antialias: CHUP || !coarseScreen || devicePixelRatio < 1.5, alpha: false, stencil: true, preserveDrawingBuffer: CHUP });
let pcTex = null;   // nền tổng mặt bằng dán lên bản đồ (DA.phoiCanh)
let dirty = true, pickDirty = true, nInst = 0, prog, gprog, lprog, ranhVAO = null, ranhN = 0, ranhN2 = 0, RANH = null, boxVAO, roofVAO, gVAO, stat, dyn, planTex, fbo, fboTex, fboDepth, fboW = 0, fboH = 0;
const dynArr = [];
const U_ = {};

let bindFacade, drawPlaza, movingMapSampler;
const clad = !city && !!window.natProject?.hasTexture;
const VS = `#version 300 es
precision highp float; precision highp int;
layout(location=0) in vec3 aPos; layout(location=1) in vec3 aNrm;
layout(location=2) in vec4 iBox; layout(location=3) in vec4 iZ; layout(location=4) in vec4 iCol; layout(location=5) in vec2 iSt;
uniform mat4 uVP; uniform int uPass; uniform vec2 uShadow; uniform float uUnits; uniform float uCut; uniform float uCutNhom; uniform float uAn; uniform int uBao;
out vec2 vFront; out vec2 vStorey; out vec3 vN; out vec3 vCol; out float vH; out float vSt; out float vId; out vec3 vW; out float vMau;
void main(){
  if(iSt.x<-.5 && (iSt.x>-1.5 || uAn>.5 && uPass!=2)){gl_Position=vec4(2.,2.,2.,1.);return;}
  vStorey=iBox.zw;
  vFront=vec2(.5+dot(aPos.xy,vec2(-aNrm.y,aNrm.x)),abs(aNrm.y)*iBox.z+abs(aNrm.x)*iBox.w);
  // Negative width marks custom footprints. Only draw them in the polygon pass.
  if(iBox.z<0. && uBao!=1){gl_Position=vec4(2.,2.,2.,1.);return;}
  vec3 p; vec3 n=aNrm; vH=aPos.z; vMau=iCol.a;
  if(uPass==0){
    float top=iZ.y;
    // mặt cắt: uCutNhom = 0 cắt mọi tháp, > 0 chỉ cắt khối cùng nhóm (iZ.z); khối nằm trọn trên mặt cắt thì ẩn
    if(uCut>0.&&iSt.y>uUnits&&(uCutNhom<.5||abs(iZ.z-uCutNhom)<.5||(uCutNhom>2.5&&iZ.z>.5&&iZ.z<2.5))){ top=min(top,uCut); if(top<=iZ.x+.001){ gl_Position=vec4(2.,2.,2.,1.); return; } }
    if(uBao==1) p=vec3(iBox.xy+aPos.xy, iZ.x+aPos.z*(top-iZ.x)), vH=p.z/max(iZ.w,.001);   // khối theo đường bao: lưới đã đúng kích thước, iZ.w = cao độ đỉnh toà
    else { float cr=cos(iZ.w), sr=sin(iZ.w); vec2 q=aPos.xy*iBox.zw; n.xy=vec2(cr*aNrm.x-sr*aNrm.y, sr*aNrm.x+cr*aNrm.y);
    p=vec3(iBox.xy+vec2(cr*q.x-sr*q.y, sr*q.x+cr*q.y), iZ.x+aPos.z*(top-iZ.x));
    if(iCol.a<0.) {
      // Lam ga S1 loe và vặn theo chu vi mái, cùng hình học cho thao tác chọn.
      vec2 r=vec2(cos(iZ.w-.62),sin(iZ.w-.62));
      vec2 tangent=vec2(-r.y,r.x);
      p.xy+=(aPos.z-1.)*(6.1*r+10.2*tangent) + aPos.z*2.9*r;
      // Mỗi lam mở dần về phía mép mái, để hở lõi kính bên trong.
      p.xy+=aPos.x*(aPos.z*2.-1.)*(1.6*r-2.5*tangent);
    } }
  }
  else if(uPass==1){
    bool ax=iZ.z>.5; vec2 q=ax?vec2(aPos.y,aPos.x):aPos.xy; n.xy=ax?aNrm.yx:aNrm.xy;
    p=vec3(iBox.xy+q*iBox.zw*1.07, iZ.y+aPos.z*iZ.w);
  } else if(uBao==1){ p=vec3(iBox.xy+aPos.xy+uShadow*iZ.y*aPos.z,.1);
  } else { vec2 off=uShadow*iZ.y; float cr=cos(iZ.w), sr=sin(iZ.w); vec2 q=aPos.xy*iBox.zw; q=vec2(cr*q.x-sr*q.y, sr*q.x+cr*q.y); p=vec3(iBox.xy+q+off*step(0.,dot(q,off)),.1); }
  vN=n; vCol=iCol.rgb; vSt=iSt.x; vId=iSt.y; vW=p;
  gl_Position=uVP*vec4(p,1.);
}`;
const FS = `#version 300 es
precision highp float; precision highp int;
in vec2 vFront;
${clad ? `uniform sampler2D uClad; uniform vec2 uPattern[${window.natProject.slots}]; uniform float uCladN;` : ''}
in vec2 vStorey; in vec3 vN; in vec3 vCol; in float vH; in float vSt; in float vId; in vec3 vW; in float vMau;
uniform int uPass; uniform int uPick; uniform vec3 uEye; uniform vec3 uFog; uniform float uUnits;
uniform vec3 uSun; uniform float uNight; uniform vec2 uTang;
out vec4 o;
void main(){
  if(uPick==1){ int id=int(vId+.5); o=vec4(float(id&255)/255.,float((id>>8)&255)/255.,float((id>>16)&255)/255.,1.); return; }
  if(uPass==2){ o=vec4(.025,.022,.018,.22); return; }
  vec3 n=normalize(vN); vec3 L=uSun;
  int s0=int(vSt+.5);
  if(s0>=5){
    // căn còn trống trong quỹ: ô đèn ấm trên mặt đứng tháp, đúng tầng và vị trí căn
    vec3 d=s0==6?vec3(1.,.55,.18):s0==7?vec3(1.,.93,.6):vec3(1.,.76,.28);
    float g=.86+.14*max(dot(n,L),0.)+.25*uNight;
    float fg=smoothstep(2200.,7000.,length(uEye-vW)); o=vec4(mix(d*g,uFog,fg),1.); return;
  }
  vec3 base=uPass==1?vCol*.92:vMau<.99?vCol:mix(vCol,vec3(.93,.90,.84),.76);
  int s=int(vSt+.5);
  if(s==4) base=mix(base,vec3(.5,.52,.5),.74);
  if(s==2) base=mix(base,vec3(.98,.74,.22),.62);
  if(s==1) base=mix(base,vec3(1.,.9,.55),.55);
  if(s==3) base=mix(base,vec3(1.,.97,.85),${sharedRegion?'.12':'.78'});
  float d=max(dot(n,L),0.);
  float hemi=.5+.5*n.z;
  // ban đêm: chỉ còn ánh sáng trời khuếch tán, không có nắng trực tiếp
  vec3 c=base*mix(.40+.36*hemi+.48*d, .20+.16*hemi, uNight);
  c=mix(c, c*vec3(.72,.80,1.05), uNight);
  if(uPass==0){
    c*=.82+.18*vH;
    // Keep the original floor spacing. Fade bands smaller than a few pixels.
    float phase=max(vW.z-uTang.y,0.)/max(.01,uTang.x);
    float px=max(.001,fwidth(phase));
    ${sharedRegion ? `if(n.z<.5 && vW.z>0. && vStorey.x<0.){
      bool traced=vStorey.x<0.;
      float podium=traced?vStorey.y:0.;
      float bay=dot(vW.xy,vec2(-n.y,n.x))*.31;
      float level=traced?(vW.z<podium?vW.z/(podium/3.):(vW.z-podium)/(-vStorey.x)):vW.z/3.3;
      float fy=fract(level),fx=abs(fract(bay)-.5);
      float detail=1.-smoothstep(.35,.92,fwidth(level));
      float frame=smoothstep(.38,.47,fx)*(1.-smoothstep(.22,.65,fwidth(bay)));
      float glass=smoothstep(.09,.18,fy)*(1.-smoothstep(.76,.87,fy))*(1.-frame);
      vec3 view=normalize(uEye-vW);
      float shine=pow(1.-abs(dot(view,n)),2.);
      vec3 stone=(.39+.63*d+.12*vH)*mix(vec3(.94,.92,.83),base,.25);
      vec3 pane=mix(vec3(.09,.18,.23),base,.31)*(.51+.33*d+.40*vH);
      pane*=.88+.14*step(.5,fract(sin(floor(bay)*8.4+floor(level))*93.2));
      pane+=vec3(.12,.19,.23)*shine;
      float lit=step(.79,fract(sin(floor(bay)*11.+floor(level)*17.)*154.36));
      pane=mix(pane,mix(vec3(.09,.15,.20),vec3(1.,.78,.45),lit),uNight*.85);
      stone*=1.-uNight*.56;
      vec3 face=mix(stone,pane,glass);
      c=mix(mix(c,stone,.21),face,detail*.90);
      if(traced && vW.z<podium) c*=.68;
      if(s==3)c=mix(c,vec3(1.,.74,.37),.07);
    }` : ''}
    if(vId>uUnits&&n.z<.5&&vMau>.99){
      float f=fract(phase),w=min(.12,px*.55);
      float band=smoothstep(.30-w,.30+w,f)*(1.-smoothstep(1.-w,1.,f));
      c*=mix(.95,.86+.14*band,1.-smoothstep(.12,.40,px));
      // Soft sky reflection on neutral faces only, leaving stock and picking intact.
      if(s==0){
        vec3 V=normalize(uEye-vW);
        float rim=pow(1.-clamp(abs(dot(n,V)),0.,1.),3.);
        c=mix(c,vec3(.71,.80,.89),(.025+.11*rim)*(1.-uNight));
      }
    }
  }
  ${city ? `
  // A coarse distant facade preserves floor rhythm while geometry is culled.
  if(uPass==0 && vMau>1.18 && n.z<.1 && s!=4){
    float bay=dot(vW.xy,vec2(-n.y,n.x))/3.9;
    float f=vW.z/3.5;
    float blend=1.-smoothstep(.22,.85,max(fwidth(f),fwidth(bay)));
    float panel=smoothstep(.05,.13,fract(f))*(1.-smoothstep(.82,.95,fract(f)))*
      smoothstep(.03,.1,fract(bay))*(1.-smoothstep(.87,.96,fract(bay)));
    c=mix(c,mix(vec3(.66,.66,.60),vec3(.20,.30,.34),panel)*(.76+.22*d),blend*.68);
  }` : ''}
  ${clad ? `
  // Photographic finish only on walls. Leave the roof, cut planes and lot states legible.
  if(uPass==0 && uCladN>0. && vMau>1.5 && n.z<.5 && (s==0||s==3)){
    int id=int(vMau+.5)-2;
    vec2 repeatSize=uPattern[id];
    float podium=vStorey.x<0.?vStorey.y:uTang.y;
    float stepH=vStorey.x<0.?-vStorey.x:uTang.x;
    bool house=repeatSize.x<.01;
    vec2 uv=house ? vec2(vFront.x,vH) :
        vec2(dot(vW.xy,vec2(-n.y,n.x))/repeatSize.x,(vW.z-podium)/(stepH*repeatSize.y));
    vec2 scale=vec2(.94,-.94/uCladN);
    vec2 tc=vec2(.03,(float(id)+.97)/uCladN)+fract(uv)*scale;
    vec3 tex=textureGrad(uClad,tc,dFdx(uv)*scale,dFdy(uv)*scale).rgb;
    float detail=1.-smoothstep(.08,.34,max(fwidth(uv.x),fwidth(uv.y)));
    if(house && vFront.y>min(vStorey.x,vStorey.y)*1.12) detail=0.;
    if(!house && vW.z<podium) detail=0.;
    float edge=pow(1.-clamp(abs(dot(normalize(uEye-vW),n)),0.,1.),3.);
    vec3 wall=tex*(.79+.38*d+.08*vH)+vec3(.05,.09,.12)*edge;
    wall*=mix(vec3(1.),vec3(.26,.32,.45),uNight);
    ${!DA&&!VUNG ? `if(id==0){
      float rib=1.-smoothstep(.025,.051,abs(fract(uv.x*3.)-.5));
      wall=mix(wall,vec3(.86,.63,.38)*(.76+.24*d),.42*rib*(1.-smoothstep(.025,.1,fwidth(uv.x)))*(1.-uNight));
      if(vW.z<podium){wall=mix(vec3(.23,.29,.33),vec3(.74,.55,.35),rib)*(1.-.61*uNight);detail=.86;}
    }` : ''}
    c=mix(c,wall,detail*(s==3 ? .42 : .92));
  }` : ''}
  if(s==1||s==3) c+=vec3(.12,.1,.04);
  float fog=smoothstep(2200.,7000.,length(uEye-vW)); c=mix(c,uFog,fog);
  o=vec4(c,1.);
}`;
const GVS = `#version 300 es
precision highp float; precision highp int;
layout(location=0) in vec2 a;
uniform mat4 uVP; uniform vec2 uOrigin; uniform vec2 uSize; uniform vec2 uPad; uniform float uRot; uniform float uZ;
out vec2 vUV;
void main(){
  vec2 q=a*uPad*uSize*.5;
  float c=cos(uRot), si=sin(uRot);
  vec2 w=uOrigin+vec2(c*q.x-si*q.y, si*q.x+c*q.y);
  vUV=vec2(a.x*uPad.x*.5+.5, .5-a.y*uPad.y*.5);
  gl_Position=uVP*vec4(w,uZ,1.);
}`;
const GFS = `#version 300 es
precision highp float; precision highp int;
in vec2 vUV; uniform sampler2D uTex; uniform vec3 uFog; uniform int uMask; uniform float uDim; uniform float uAlpha; uniform float uNight; uniform float uFeather;
uniform sampler2D uId; uniform sampler2D uSt;
out vec4 o;
void main(){
  vec2 uv=clamp(vUV,0.,1.);
  if(uMask==5){
    // Mặt bằng tầng dán trên mặt cắt: ảnh thật của chủ đầu tư, tô trạng thái từng căn theo bản đồ mã căn.
    vec4 t=texture(uTex,uv); if(t.a<.5) discard;
    vec3 c=t.rgb;
    vec2 edge=max(fwidth(uv)*1.8,1./vec2(textureSize(uId,0)));
    float id=floor(texture(uId,uv).r*255.+.5);
    if(id>.5){
      vec4 s=texelFetch(uSt,ivec2(int(id)-1,0),0);
      // tô nhẹ để vẫn đọc được layout phòng bên trong căn
      if(s.r>.75) c=mix(c,vec3(.2,.78,.42),.28);          // còn trống trong quỹ
      else if(s.r>.25) c=mix(c,vec3(.42,.42,.42),.45);     // đã cọc
      if(s.b>.5) c=mix(c,vec3(1.,.92,.6),.3);              // đang rê chuột
      if(s.g>.5){
        // Viền theo mã căn của mặt bằng. Giữ nét chữ và vách bên trong.
        vec2 dx=vec2(edge.x,0.), dy=vec2(0.,edge.y);
        vec4 nearIds=vec4(textureLod(uId,uv+dx,0.).r,textureLod(uId,uv-dx,0.).r,
                          textureLod(uId,uv+dy,0.).r,textureLod(uId,uv-dy,0.).r);
        bool border=any(greaterThan(abs(nearIds*255.-vec4(id)),vec4(.5)));
        c=border ? vec3(1.,.32,.07) : mix(c,vec3(1.,.33,.12),.57*smoothstep(.05,.55,max(c.r,max(c.g,c.b))));
      }
    }
    o=vec4(mix(c,c*vec3(.55,.62,.86),uNight*.5),1.); return;
  }
  if(uMask==6){
    // Mặt bằng khối đế (tầng 1, 2) dán trên mặt cắt: ảnh đã cắt theo đường bao khối đế, ngoài khối trong suốt.
    vec4 t=texture(uTex,uv); if(t.a<.5) discard;
    o=vec4(mix(t.rgb,t.rgb*vec3(.55,.62,.86),uNight*.5),1.); return;
  }
  if(uMask==7){
    // Nền tổng mặt bằng của chủ đầu tư dán lên bản đồ thật (DA.phoiCanh): ảnh có kênh trong suốt ngoài khu đất.
    vec4 t=texture(uTex,uv); if(t.a<.02) discard;
    vec3 c=t.rgb*.94; c=mix(c,c*vec3(.55,.62,.86),uNight*.6);
    o=vec4(c,uAlpha*t.a); return;
  }
  vec4 ground=texture(uTex,uv);
  ${sharedRegion ? 'if((uMask==2||uMask==4) && ground.a<.5) discard;' : ''}
  vec3 c=ground.rgb;
  if(uMask==2){
    // Tô lại ô bản đồ OpenStreetMap theo tông của thương hiệu:
    // nền nâu ấm, đường kem, cây xanh ô liu, nước xanh lam sẫm.
    float g=dot(c,vec3(.3,.59,.11));
    float sat=max(max(c.r,c.g),c.b)-min(min(c.r,c.g),c.b);
    float nuoc=smoothstep(.05,.18, c.b-c.r);
    float cay=smoothstep(.02,.10, c.g-max(c.r,c.b));
    float duongNho=smoothstep(.950,.995,g);                       // đường nhỏ, màu trắng
    float duongLon=smoothstep(.10,.22,c.r-c.b)*smoothstep(.45,.70,g); // đường lớn, màu ấm
    float khoiNha=(1.-duongNho)*smoothstep(.92,.86,g)*(1.-step(.09,sat));
    vec3 col=vec3(.141,.122,.098);
    col=mix(col,vec3(.208,.184,.149),khoiNha);
    col=mix(col,vec3(.153,.196,.122),cay*.9);
    col=mix(col,vec3(.086,.204,.227),nuoc*.95);
    col=mix(col,vec3(.776,.725,.639),duongNho);
    col=mix(col,vec3(.659,.537,.337),duongLon*.9);
    c=${sharedRegion?'mix(col,ground.rgb,.23)':'col'};
  } else if(uMask==4){
    // Ảnh vệ tinh: giữ nguyên màu thật, chỉ hạ sáng và tăng tương phản nhẹ cho hợp nền tối.
    // Mặt biển: Esri ghép ảnh nhiều ngày nên nước có từng mảng tông khác nhau. Lấy tông vùng rộng
    // qua mipmap mức cao, nhận ra nước, thay tông nền bằng một màu biển chung nhưng giữ chi tiết sóng.
    vec3 lo=textureLod(uTex,uv,5.5).rgb;
    float nuoc=smoothstep(.015,.06,lo.g-lo.r)*smoothstep(.015,.05,lo.b-lo.r)
              *(1.-smoothstep(.30,.42,dot(lo,vec3(.3,.59,.11))));
    ${sharedRegion ? '' : 'c=mix(c,vec3(.075,.215,.205)+(c-lo)*.35,nuoc);'}
    ${sharedRegion ? '' : 'c+=clamp((ground.rgb-texture(uTex,uv,1.7).rgb)*.6,-.14,.14);'}
    c=clamp((c-.5)*1.12+.5,0.,1.)*${sharedRegion?'.96':'.82'};
    c=mix(c,c*vec3(1.02,1.0,.95),.5);
  } else {
    float g=dot(c,vec3(.3,.59,.11)); c=mix(vec3(g),c,.8)*.86;
  }
  if(uMask==1){
    // che hai khối chú thích in sẵn trên ảnh tổng mặt bằng (dải chữ dưới, bảng màu bên phải)
    c=mix(c,uFog,smoothstep(.745,.80,uv.y));
    float bx=max(max(.793-uv.x,uv.x-.963),max(.405-uv.y,uv.y-.655));
    c=mix(c,uFog,1.-smoothstep(0.,.016,bx));
  }
  float dx=max(max(-vUV.x,vUV.x-1.),max(-vUV.y,vUV.y-1.));
  float edge=smoothstep(0.,.055,dx);
  c=mix(c,uFog,max(edge,uDim));
  c=mix(c,c*vec3(.55,.62,.86),uNight*.75);
  // uFeather > 0: mờ dần alpha trong dải sát mép (tính theo phần của cạnh) để khảm gần hoà vào khảm xa
  float trong=min(min(vUV.x,1.-vUV.x),min(vUV.y,1.-vUV.y));
  float a=uFeather>0. ? smoothstep(0.,uFeather,trong) : 1.;
  o=vec4(c,uAlpha*a);
}`;
const LVS = `#version 300 es
precision highp float;
layout(location=0) in vec3 a; uniform mat4 uVP;
void main(){ gl_Position=uVP*vec4(a,1.); }`;
const LFS = `#version 300 es
precision highp float; uniform vec4 uCol; out vec4 o;
void main(){ o=uCol; }`;
function sh(type, src) { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(s)); return s; }
function mk(vs, fs) { const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p)); return p; }

// lưới hộp (z 0..1) và mái (lăng trụ, đỉnh dọc trục x)
function boxMesh() {
  const v = []; const q = (n, pts) => { for (const i of [0, 1, 2, 0, 2, 3]) v.push(...pts[i], ...n); };
  q([0, 0, 1], [[-.5, -.5, 1], [.5, -.5, 1], [.5, .5, 1], [-.5, .5, 1]]);
  q([0, -1, 0], [[-.5, -.5, 0], [.5, -.5, 0], [.5, -.5, 1], [-.5, -.5, 1]]);
  q([0, 1, 0], [[.5, .5, 0], [-.5, .5, 0], [-.5, .5, 1], [.5, .5, 1]]);
  q([1, 0, 0], [[.5, -.5, 0], [.5, .5, 0], [.5, .5, 1], [.5, -.5, 1]]);
  q([-1, 0, 0], [[-.5, .5, 0], [-.5, -.5, 0], [-.5, -.5, 1], [-.5, .5, 1]]);
  return new Float32Array(v);
}
function roofMesh() {
  const v = []; const q = (n, pts) => { for (const i of [0, 1, 2, 0, 2, 3]) v.push(...pts[i], ...n); };
  q([0, -.8, .6], [[-.5, -.5, 0], [.5, -.5, 0], [.5, 0, 1], [-.5, 0, 1]]);
  q([0, .8, .6], [[.5, .5, 0], [-.5, .5, 0], [-.5, 0, 1], [.5, 0, 1]]);
  v.push(.5, -.5, 0, 1, 0, 0, .5, .5, 0, 1, 0, 0, .5, 0, 1, 1, 0, 0);
  v.push(-.5, .5, 0, -1, 0, 0, -.5, -.5, 0, -1, 0, 0, -.5, 0, 1, -1, 0, 0);
  return new Float32Array(v);
}

// Lưới khối theo đường bao: tường từng cạnh và mặt trên cắt tam giác (cắt tai). Mỗi hình một lưới, dùng lại cho mọi tầng cùng hình.
function tamGiac(p) {
  const v = p.map((_, i) => i), ra = [], cheo = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  let dem = 0;
  while (v.length > 3 && dem < 4000) {
    let cat = false;
    for (let i = 0; i < v.length; i++) {
      const ia = v[(i + v.length - 1) % v.length], ib = v[i], ic = v[(i + 1) % v.length], a = p[ia], b = p[ib], c = p[ic], s = cheo(a, b, c); dem++;
      if (s < -1e-9) continue;
      if (s > 1e-9 && v.some(j => j !== ia && j !== ib && j !== ic && cheo(a, b, p[j]) >= 0 && cheo(b, c, p[j]) >= 0 && cheo(c, a, p[j]) >= 0)) continue;
      if (s > 1e-9) ra.push(ia, ib, ic);
      v.splice(i, 1); cat = true; break;
    }
    if (!cat) break;
  }
  if (v.length === 3) ra.push(...v);
  return ra;
}
function baoMesh(p) {
  const dt = p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0); if (dt < 0) p = [...p].reverse();
  const v = [];
  for (const i of tamGiac(p)) v.push(p[i][0], p[i][1], 1, 0, 0, 1);
  p.forEach((a, i) => {
    const b = p[(i + 1) % p.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]); if (l < 1e-6) return;
    const n = [(b[1] - a[1]) / l, (a[0] - b[0]) / l, 0], q = [[...a, 0], [...b, 0], [...b, 1], [...a, 1]];
    for (const j of [0, 1, 2, 0, 2, 3]) v.push(...q[j], ...n);
  });
  return new Float32Array(v);
}
const baoLuoi = new Map(); let baoVe = [];   // baoVe: [VAO, số đỉnh, có đổ bóng] cho từng khối theo đường bao
function dungLuoiBao() {
  for (const b of baoVe) gl.deleteVertexArray(b.vao);
  baoVe = [];
  TOWERS.forEach((t, j) => {
    if (!t.bao) return;
    const khoa = t.bao.map(q => q.map(x => x.toFixed(2))).join(';'); let L = baoLuoi.get(khoa);
    if (!L) { const m = baoMesh(t.bao); L = { b: gl.createBuffer(), n: m.length / 6 }; gl.bindBuffer(gl.ARRAY_BUFFER, L.b); gl.bufferData(gl.ARRAY_BUFFER, m, gl.STATIC_DRAW); baoLuoi.set(khoa, L); }
    const vao = gl.createVertexArray(), i = U.length + j; gl.bindVertexArray(vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, L.b);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 24, 0);
    gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 24, 12);
    gl.bindBuffer(gl.ARRAY_BUFFER, stat);
    [[2, 0], [3, 16], [4, 32]].forEach(([loc, off]) => { gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 4, gl.FLOAT, false, 48, i * 48 + off); gl.vertexAttribDivisor(loc, 1); });
    gl.bindBuffer(gl.ARRAY_BUFFER, dyn);
    gl.enableVertexAttribArray(5); gl.vertexAttribPointer(5, 2, gl.FLOAT, false, 8, i * 8); gl.vertexAttribDivisor(5, 1);
    baoVe.push({ vao, n: L.n, bong: !t.can });
  });
  gl.bindVertexArray(null);
}
function veBao(bong) {
  if (!baoVe.length) return;
  gl.uniform1i(U_.uBao, 1);
  for (const b of baoVe) if (!bong || b.bong) { gl.bindVertexArray(b.vao); gl.drawArraysInstanced(gl.TRIANGLES, 0, b.n, 1); }
  gl.uniform1i(U_.uBao, 0);
}

function initGL(plan) {
  prog = mk(VS, FS); gprog = mk(GVS, GFS);
  movingMapSampler=gl.createSampler();
  gl.samplerParameteri(movingMapSampler,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_NEAREST);
  gl.samplerParameteri(movingMapSampler,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  gl.samplerParameteri(movingMapSampler,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
  gl.samplerParameteri(movingMapSampler,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  if (clad) bindFacade=window.natProject.surfaces(gl,prog,donVi,()=>{dirty=true;});
  for (const k of ['uVP', 'uPass', 'uShadow', 'uPick', 'uEye', 'uFog', 'uUnits', 'uSun', 'uNight', 'uCut', 'uCutNhom', 'uAn', 'uTang', 'uBao']) U_[k] = gl.getUniformLocation(prog, k);
  for (const k of ['uVP', 'uFog', 'uTex', 'uOrigin', 'uSize', 'uPad', 'uRot', 'uMask', 'uDim', 'uAlpha', 'uNight', 'uFeather', 'uZ', 'uId', 'uSt']) U_['g_' + k] = gl.getUniformLocation(gprog, k);
  nInst = U.length + TOWERS.length;
  stat = gl.createBuffer(); dyn = gl.createBuffer();
  const mkVAO = mesh => {
    const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, mesh, gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 24, 0);
    gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 24, 12);
    gl.bindBuffer(gl.ARRAY_BUFFER, stat);
    [[2, 4, 0], [3, 4, 16], [4, 4, 32]].forEach(([loc, n, off]) => { gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, n, gl.FLOAT, false, 48, off); gl.vertexAttribDivisor(loc, 1); });
    gl.bindBuffer(gl.ARRAY_BUFFER, dyn);
    gl.enableVertexAttribArray(5); gl.vertexAttribPointer(5, 2, gl.FLOAT, false, 8, 0); gl.vertexAttribDivisor(5, 1);
    return vao;
  };
  lprog = mk(LVS, LFS); U_.l_uVP = gl.getUniformLocation(lprog, 'uVP'); U_.l_uCol = gl.getUniformLocation(lprog, 'uCol');
  const bm = boxMesh(), rm = roofMesh();
  if(city && CHAN && MB && ART && CT && DAN && METRO) {
    cityRenderer=city.renderer({gl,mk,mesh:bm,W,towers:TOWERS,projects:DAN.duAn,landmarks:CT.congTrinh,
      art:ART,plans:MB,sites:CHAN.khoi,metro:METRO});
  }
  boxVAO = mkVAO(bm); roofVAO = mkVAO(rm); boxVAO.n = bm.length / 6; roofVAO.n = rm.length / 6;
  gVAO = gl.createVertexArray(); gl.bindVertexArray(gVAO);
  const gb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, gb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  planTex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, planTex);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, plan);
  gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  const ext = gl.getExtension('EXT_texture_filter_anisotropic'); if (ext) gl.texParameterf(gl.TEXTURE_2D, ext.TEXTURE_MAX_ANISOTROPY_EXT, 4);
  uploadStatic(); refreshStates(); dungLuoiBao();
}

function colorOf(u) {
  if (state.mode === 'status' && hasInv()) { const i = unitInv(u); return i && STATUS[i.status] ? STATUS[i.status][1] : [.45, .46, .46]; }
  return TYPES[u.t].col;
}
function uploadStatic() {
  if (!gl) return;
  const a = new Float32Array(nInst * 12);
  U.forEach((u, i) => {
    const ty = TYPES[u.t], c = colorOf(u), o = i * 12;
    a.set([u.x, W(u.y), u.bw, u.bh, 0, ty.floors * FLOOR_H, u.bw < u.bh ? 1 : 0, ty.roof, c[0], c[1], c[2], 1], o);
  });
  TOWERS.forEach((t, j) => { const o = (U.length + j) * 12; a.set([t.x, W(t.y), t.step ? -t.step : t.w, t.base || t.h, t.z0 || 0, t.z, NHOM[t.khoi] || 0, t.rot || 0, ...t.col, t.fin ? -1 : city && (t.da || t.ct || (['g1','g2'].includes(t.zone) && t.z-t.z0>11)) && t.z-t.z0>8 ? 1.25 : (clad && window.natProject.material(t)) || (t.mau ? .5 : 1)], o); });
  gl.bindBuffer(gl.ARRAY_BUFFER, stat); gl.bufferData(gl.ARRAY_BUFFER, a, gl.DYNAMIC_DRAW);
  pickDirty = true; dirty = true;
}
function inCart(k) { return state.cart.some(c => c.k === k); }
// Mô hình chi tiết của vùng (shared/mo-hinh.js). Khối đơn giản vẫn giữ để chọn căn, cắt tầng và đổ bóng lên nền.
let moHinh = null, moHinhDang = [], moHinhKhoa = '';
const moHinhThay = (c, t) => c.zone?.includes(t.zone) && !t.can && !t.loMH && !t.dau ||
  c.lo && t.lo && !t.dau && c.zone?.includes(t.zone) ||
  c.keo && DA?.loMinhHoa && t.zone !== 'congtrinh' && t.zone !== 'metro' && xaMai() ||
  c.loMau && (t.loMH || t.lo0) && t.zone === c.loMau && !(t.loMH && t.loMH === state.loSel) && Math.hypot(t.x - c.tam[0], t.y - c.tam[1]) < c.R + 4 && cumLo(t.loMH || t.lo0) === c.id ||
  t.ct && c.ct?.includes(t.ct) || t.da && c.da?.includes(t.da) && (!c.toa || c.toa.includes(t.toa)) ||
  c.ap && t.ap && !(t.dau || t.z0 > 0 && t.ap === state.apMa) ||   // Artisan: giữ dấu màu của lô còn trong quỹ và mái lô đang chọn
  c.ga && t.zone === 'metro' && Math.hypot(t.x - c.tam[0], t.y - c.tam[1]) < c.ga;
// Lô có mã được nhà chi tiết thay khi lại gần: mỗi lô thuộc cụm có tâm gần nhất (SB_MO_HINH.cum có loMau).
const xaMai = () => C.dist > 5200;   // nhìn cả khu: mái nhà đã vẽ sẵn trong ảnh nền, khỏi vẽ hàng nghìn hộp
const cumLo = o => {
  if (o.cum === undefined) { let g = Infinity; for (const c of window.SB_MO_HINH?.cum || []) if (c.loMau === o.khu) { const d = Math.hypot(o.x - c.tamLo[0], o.y - c.tamLo[1]); if (d < g) { g = d; o.cum = c.id; } } o.cum ??= ''; }
  return o.cum;
};
function capNhatMoHinh() {
  if (!window.SB_MO_HINH || !window.natMoHinh) return;
  moHinh ||= window.natMoHinh.tao({ gl, W, mk, cum: window.SB_MO_HINH.cum, duong: window.SB_MO_HINH.duong, rev: window.SB_MO_HINH.rev, invalidate: () => { dirty = true; } }) || { hien: () => [], xong: () => false, draw() {} };
  const cho = state.blocks && (city || DA && DA.nhaMau || !state.mb && (!vtBat() || VTB.lo)) && !state.de && !state.cut && !region?.plane && state.base !== 'plan' && state.mode !== 'status' && natQuality !== 'low' && !navigator.connection?.saveData;
  const ds = moHinh.hien(C, cho), khoa = ds.map(c => c.id).join() + (ds.some(c => c.keo) && xaMai() ? '+xa' : '');
  if (khoa !== moHinhKhoa) { moHinhKhoa = khoa; moHinhDang = ds.slice(); refreshStates(); }
}
function refreshStates() {
  if (!gl || !dyn) return;
  const a = new Float32Array(nInst * 2);
  const zoneOf = i => i < U.length ? 'casa' : TOWERS[i - U.length].zone;
  for (let i = 0; i < nInst; i++) {
    let s = 0; const z = zoneOf(i);
    // Giữ ghim để tra cứu. Không dựng khối lân cận che ảnh vệ tinh khi đang xem dự án.
    const item=i>=U.length ? TOWERS[i-U.length] : null;
    if (!city && !CHUP && item && ((z==='congtrinh' && item.ct!==state.ctSel && !(DA?.nhaMau && moHinhDang.some(c => c.ct?.includes(item.ct)))) ||
        (z==='duan' && !state.tatCa && item.da!==state.daSel && !VUNG) ||
        (z==='duan' && state.daSel && item.da!==state.daSel && !item.step && !(VUNG && window.SB_MO_HINH?.cum.some(c => moHinhThay(c, item)))))) {
      a[i*2]=-1; a[i*2+1]=i+1; continue;
    }
    if (item && moHinhDang.some(c => moHinhThay(c, item))) { a[i*2]=-2; a[i*2+1]=i+1; continue; }
    const out = state.zone !== 'all' && z !== state.zone && z !== 'metro' && z !== 'congtrinh' && z !== 'duan' || (z === 'casa' && state.type >= 0 && U[i].t !== state.type);
    let lech = false;
    if (state.market !== 'all' && i < U.length && hasInv()) {
      const it = unitInv(U[i]);
      const sc = it && it.status !== 'sold';
      lech = state.market === 'primary' ? !sc : !(it && it.status === 'sold');
    }
    if (out || lech) s = 4;
    const lm = i >= U.length && TOWERS[i - U.length].loMH;
    if (lm) {
      const hv = state.hover >= U.length && TOWERS[state.hover - U.length];
      s = out ? 4 : state.loSel === lm ? 3 : (hv && hv.loMH === lm) ? 1 : 0;
      a[i * 2] = s; a[i * 2 + 1] = i + 1; continue;
    }
    const lo = i >= U.length && TOWERS[i - U.length].lo;   // lô thấp tầng: tô theo trạng thái như khối, không phải ô đèn
    if (lo) {
      const tw = TOWERS[i - U.length], ma = tw.can || tw.maLo, hv = state.hover >= U.length && TOWERS[state.hover - U.length];
      s = out ? 4 : (ma && (state.canMa === ma || chonMaMB() === ma)) ? 3 : (hv && hv.lo && (hv.can || hv.maLo) && (hv.can || hv.maLo) === ma) ? 1 : ma && inCart('can:' + ma) ? 2 : 0;
      if (tw.dau && (out || !tw.mo && !s)) { a[i * 2] = -1; a[i * 2 + 1] = i + 1; continue; }
      a[i * 2] = s; a[i * 2 + 1] = i + 1; continue;
    }
    const den = i >= U.length && TOWERS[i - U.length].can;
    if (den) { s = out ? 4 : inCart('can:' + den) ? 6 : i === state.hover ? 7 : 5; a[i * 2] = s; a[i * 2 + 1] = i + 1; continue; }
    const apk = i >= U.length && (TOWERS[i - U.length].ap || TOWERS[i - U.length].da);
    const pre = i >= U.length && TOWERS[i - U.length].da ? 'da:' : 'ap:', chonK = pre === 'da:' ? state.daSel : state.apMa;
    if (i < U.length ? inCart('u:' + i) : apk ? inCart(pre + apk) : inCart('z:' + z)) s = 2;
    const hv = state.hover >= U.length && TOWERS[state.hover - U.length];
    if (i === state.hover || (apk && hv && (hv.ap || hv.da) === apk)) s = 1;
    if (i === state.sel || (apk && apk === chonK)) s = 3;
    a[i * 2] = s; a[i * 2 + 1] = i + 1;
  }
  gl.bindBuffer(gl.ARRAY_BUFFER, dyn); gl.bufferData(gl.ARRAY_BUFFER, a, gl.DYNAMIC_DRAW);
  dirty = true;
}

// Cap the colour, depth and picking buffers together. Recover full detail when motion ends.
let natMovingUntil=0;
let natQuality='auto',natBusy=false,natSlow=0,natLastDraw=0;
let natDragging=false;
function resize() {
  const normal=sharedRegion?2:coarseScreen?1.5:2;
  const cap=CHUP?2:natQuality==='low' ? .8:natQuality==='high'?(sharedRegion?2.5:2):natBusy ? (coarseScreen ? .66 : .72) : natDragging ? (coarseScreen ? .92 : 1):normal;
  const budget=CHUP?16000000:natQuality==='low'?1300000:natQuality==='high'?8000000:coarseScreen?2400000:5000000;
  const dpr=Math.min(devicePixelRatio||1,cap,Math.sqrt(budget/Math.max(1,canvas.clientWidth*canvas.clientHeight))), w = Math.max(1, Math.round(canvas.clientWidth * dpr)), h = Math.max(1, Math.round(canvas.clientHeight * dpr));
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; dirty = pickDirty = true; }
}
function viewProj() {
  const cp = Math.cos(C.pitch), e = [C.tx + C.dist * Math.sin(C.yaw) * cp, C.ty - C.dist * Math.cos(C.yaw) * cp, C.tz + C.dist * Math.sin(C.pitch)];
  const near = Math.max(2, C.dist * .04);
  return { vp: M.mul(M.persp(.66, canvas.width / canvas.height, near, 60000), M.look(e, [C.tx, C.ty, C.tz], [0, 0, 1])), eye: e };
}
let lastVP = null;
const FOG = [.086, .106, .094];
let veTroi = null;
function drawScene(pick) {
  if (!pick) capNhatMoHinh();
  if (window.SB_MO_HINH) { // Sương xa sáng màu trời khi nhìn ngang, giữ tối khi nhìn toàn vùng từ trên cao để khối không ngả xanh.
    const k = (1 - nightLevel()) * Math.min(1, Math.max(0, (.95 - C.pitch) / .15, (3000 - C.dist) / 800)); [.086 + .60 * k, .106 + .65 * k, .114 + .69 * k].forEach((v, i) => { FOG[i] = v; }); }
  const { vp, eye } = viewProj(); lastVP = vp;
  gl.viewport(0, 0, canvas.width, canvas.height);
  gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL);
  if (pick) { gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.disable(gl.BLEND); }
  else {
    gl.clearColor(...FOG, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    if (window.SB_MO_HINH && window.natMoHinh && state.base !== 'plan' && C.pitch < .9) {
      const sn = previewLight() ? {az:142,el:48} : SUN || { az: 135, el: 50 }, hz = geo.dir(sn.az), e = rad(sn.el);
      veTroi ||= window.natMoHinh.troi(gl, mk);
      veTroi(window.natMoHinh.nghich(vp), FOG, nightLevel(), [hz[0]*Math.cos(e), hz[1]*Math.cos(e), Math.sin(e)]);
    }
    const fastMap=natDragging && !sharedRegion && natQuality!=='high';
    if(fastMap)gl.bindSampler(0,movingMapSampler);
    drawGround(vp);
    if(fastMap)gl.bindSampler(0,null);
  }
  gl.useProgram(prog);
  bindFacade?.(!pick && !natDragging && !natBusy && natQuality!=='low' && state.blocks && state.mode!=='status' &&
    !state.mb && !state.de && !region?.plane && !vtBat(),
    natQuality!=='low' && (window.natProject.slots<=10 || C.dist<1250));
  gl.uniformMatrix4fv(U_.uVP, false, vp); gl.uniform3fv(U_.uEye, eye); gl.uniform3fv(U_.uFog, FOG);
  gl.uniform1f(U_.uUnits, U.length + .5); gl.uniform1f(U_.uCut, catHienTai()); gl.uniform1f(U_.uCutNhom, region?.plane ? region.plane.group : vtBat() ? NHOM['vtb:' + VTB.da] : state.mb ? NHOM[state.mb.khu] : state.de ? 3 : 0);
  gl.uniform2f(U_.uTang, donVi(CAO_TANG), donVi(SO_TANG_DE * CAO_DE)); gl.uniform1i(U_.uPick, pick ? 1 : 0); gl.uniform1f(U_.uAn, pick ? 0 : 1);
  const sun = previewLight() ? {az:142,el:48} : SUN || { az: 135, el: 50 };
  const hz = geo.dir(sun.az), el = Math.max(sun.el, 4), tan = Math.tan(rad(el));
  const len = Math.min(2.6, 1 / tan);
  gl.uniform3f(U_.uSun, hz[0] * Math.cos(rad(el)), hz[1] * Math.cos(rad(el)), Math.sin(rad(el)));
  gl.uniform1f(U_.uNight, nightLevel());
  gl.uniform2f(U_.uShadow, -hz[0] * len, -hz[1] * len);
  // Preserve shadows for the sun tool. Restore the full render after release.
  if (!pick && nightLevel()<.99 && (!natDragging || state.tab==='env' || state.rail==='env')) {
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false);
    if (state.blocks) {
      gl.uniform1i(U_.uPass, 2);
      // bóng của khối theo đường bao gồm nhiều mảnh chồng nhau: stencil giữ mỗi điểm chỉ tối một lần
      const st = baoVe.length > 0; if (st) { gl.clear(gl.STENCIL_BUFFER_BIT); gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.EQUAL, 0, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.INCR); }
      gl.bindVertexArray(boxVAO); gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, nInst); veBao(true);
      if (st) gl.disable(gl.STENCIL_TEST);
    }
    gl.depthMask(true); gl.disable(gl.BLEND);
  }
  if (state.blocks || pick) {
    // Only the axis-aligned box mesh has a consistent outward winding.
    if (natDragging && !pick) gl.enable(gl.CULL_FACE);
    // Skip subpixel 1 m caps only in a moving overview. Keep full picking,
    // sun studies, high quality, close-ups and the settled frame.
    const distant = distantRoofCount && natDragging && !pick && C.dist > 3500 &&
      state.tab !== 'env' && state.rail !== 'env';
    const visible = distant ? nInst - distantRoofCount : nInst;
    gl.uniform1i(U_.uPass, 0); gl.bindVertexArray(boxVAO); gl.drawArraysInstanced(gl.TRIANGLES, 0, boxVAO.n, visible);
    if (natDragging && !pick) gl.disable(gl.CULL_FACE);
    veBao(false);
    gl.uniform1i(U_.uPass, 1); gl.bindVertexArray(roofVAO); gl.drawArraysInstanced(gl.TRIANGLES, 0, roofVAO.n, U.length);
  }
  if (moHinhDang.length && !pick) { moHinh.catTang?.(catMoHinh()); moHinh.draw(vp, eye, [hz[0]*Math.cos(rad(el)),hz[1]*Math.cos(rad(el)),Math.sin(rad(el))], nightLevel(), C, natBusy || natDragging, 1 - (state.pcMo || 0)); }
  if (cityRenderer && !pick && !natBusy && !(coarseScreen && natDragging) && state.blocks && !state.mb && !state.de && !state.cut &&
      state.base!=='plan' && state.mode!=='status') {
    cityRenderer.draw(vp,eye,[hz[0]*Math.cos(rad(el)),hz[1]*Math.cos(rad(el)),Math.sin(rad(el))],nightLevel(),C,
      ['g1','g2'].includes(state.zone)?state.zone:null,natDragging||natBusy,natQuality==='low',id=>vtBat() && id===VTB.da || moHinhDang.some(c=>c.boQua?.includes(id)));
  }
  if (!pick && window.natPlaza && !moHinh?.xong('a1') && !DA && !VUNG && METRO && !state.mb && !state.de &&
      state.blocks && !state.cut && !natBusy && natQuality!=='low' && C.dist<1500 && state.base!=='plan' &&
      Math.hypot(C.tx-461,C.ty-W(365)) < C.dist+250) {
    drawPlaza ||= window.natPlaza(gl,mk,METRO,W);
    drawPlaza?.(vp,nightLevel());
  }
  if (!pick) { veMatBang(vp); veDe(vp); veTangVung(vp); if (state.blocks) region?.draw(vp); drawRanh(vp); }
}
function previewLight() {
  return !CHUP && !state.night && state.sunT==null && (SUN?.el??45)<2 && state.tab!=='env' && state.rail!=='env';
}
function nightLevel() { if (state.night) return 1; if (previewLight()) return 0; const e = (SUN || { el: 45 }).el; return e > 2 ? 0 : e < -6 ? 1 : (2 - e) / 8; }
// Local diagram stays usable when external map tiles are unavailable.
const regionSpan = 4096;
let drawRegionMap=null;
function regionDiagram() {
  const c=document.createElement('canvas');
  c.width=c.height=gl?Math.min(2048,gl.getParameter(gl.MAX_TEXTURE_SIZE)):1536;
  if (window.drawThuThiemPlan) window.drawThuThiemPlan(c,geo,regionSpan);
  else {
    const g=c.getContext('2d');
    g.fillStyle='#324b48';g.fillRect(0,0,c.width,c.height);
  }
  return c;
}
// Mỗi ô một texture, tránh ghép lại toàn bộ nền khi đổi góc.
function regionLayer(image){
  // Một số nguồn trả ô 512 px. Giới hạn bộ nhớ cho các ô bổ sung trên điện thoại.
  if(image.naturalWidth>256 && !image.src.endsWith('vung-rong.webp')){
    const cv=document.createElement('canvas');cv.width=cv.height=256;
    cv.getContext('2d').drawImage(image,0,0,256,256);image=cv;
  }
  if(!gl)return {image};
  const tex=gl.createTexture();
  gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex);
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,image);
  gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
  for(const axis of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,axis,gl.CLAMP_TO_EDGE);
  const ext=gl.getExtension('EXT_texture_filter_anisotropic');
  if(ext)gl.texParameterf(gl.TEXTURE_2D,ext.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,gl.getParameter(ext.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
  return {tex};
}
function prepareRegion(){
  const invalidate=()=>{dirty=true;if(drawRegionMap)drawRegionMap();};
  if(window.createRegionTiles)osm.tiles=window.createRegionTiles({
    geo,osm,invalidate,enabled:()=>state.base==='osm'&&state.osm==='xong'&&!document.hidden,
    fetchImage:tile=>tai1Tile(urlTile(tile.z,tile.x,tile.y)),upload:regionLayer,
    release:tile=>{if(gl)gl.deleteTexture(tile.tex);}
  });
  // Sơ đồ nền rộng từ 9 ô SDĐ đô thị 12/3261–3263/1923–1925 (QĐ 7308).
  tai1Tile('vung-rong.webp').then(image=>{
    if(!image)return;
    const [l,t]=geo.world(latOf(1923,4096),lonOf(3261,4096));
    const [r,b]=geo.world(latOf(1926,4096),lonOf(3264,4096));
    osm.outer={cx:(l+r)/2,cy:(t+b)/2,w:r-l,h:t-b,...regionLayer(image)};
    invalidate();
  });
  const focus=(DAN?.duAn||[]).filter(d=>d.featured);
  if(focus.length && window.drawThuThiemPlan){
    const avg=i=>focus.reduce((sum,d)=>sum+d.tam[i],0)/focus.length;
    const cx=avg(0),cy=W(avg(1)),span=1024;
    const detail=document.createElement('canvas');
    detail.width=detail.height=gl?Math.min(2048,gl.getParameter(gl.MAX_TEXTURE_SIZE)):1536;
    window.drawThuThiemPlan(detail,geo,span,{wx0:cx,wy0:cy});
    osm.local={cx,cy,w:span,h:span,...regionLayer(detail)};
  }
  document.addEventListener('visibilitychange',()=>{
    if(document.hidden)osm.tiles?.pause();
    else osm.tiles?.reconnect();
  });
}
function drawRegionLayer(t,mask,edge=0){
  if(!t?.tex)return;
  gl.bindTexture(gl.TEXTURE_2D,t.tex);
  gl.uniform2f(U_.g_uOrigin,t.cx,t.cy);gl.uniform2f(U_.g_uSize,t.w,t.h);
  gl.uniform1i(U_.g_uMask,mask);
  gl.uniform1f(U_.g_uFeather,edge);
  gl.drawArrays(gl.TRIANGLES,0,6);
}
function drawRegionGround(vp,online){
  gl.uniform2f(U_.g_uPad,1,1);gl.uniform1f(U_.g_uRot,0);
  gl.uniform1f(U_.g_uDim,0);gl.uniform1f(U_.g_uAlpha,1);
  gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
  drawRegionLayer(osm.outer,3,.06);
  drawRegionLayer({tex:planTex,cx:geo.wx0,cy:geo.wy0,w:regionSpan,h:regionSpan},3,.09);
  drawRegionLayer(osm.local,3,.06);
  if(online){
    const mask=NEN.kieu==='ve-tinh'?4:2;
    const low=natQuality==='low'||navigator.connection?.saveData;
    if(region?.plane)osm.tiles?.pause();
    if(osm.tiles && !region?.plane){
      const key=[...vp,canvas.width,canvas.height,natQuality].join('/');
      osm.tiles.update({key,width:canvas.width,height:canvas.height,
        limit:low?12:natQuality==='high'?52:coarseScreen?32:42,maxZoom:low?17:19,
        project:(x,y)=>[vp[0]*x+vp[4]*y+vp[12],vp[1]*x+vp[5]*y+vp[13],vp[3]*x+vp[7]*y+vp[15]]});
    }
    const tiles=(osm.tiles?.list()||[]).filter(t=>{
      // Thải nhanh các ô nằm ngoài khung nhìn, giữ trong bộ nhớ cho lần kéo về.
      for(const i of [0,1]){
        for(const sign of [-1,1]){
          const a=vp[3]+sign*vp[i],b=vp[7]+sign*vp[4+i];
          if(a*t.cx+b*t.cy+vp[15]+sign*vp[12+i]+(Math.abs(a)*t.w+Math.abs(b)*t.h)/2<0)return false;
        }
      }
      return true;
    });
    for(const t of tiles)if(t.z<osm.zoom)drawRegionLayer(t,mask);
    drawRegionLayer(osm,mask,.007);
    for(const t of tiles)if(t.z>=osm.zoom)drawRegionLayer(t,mask);
  }
  gl.uniform1f(U_.g_uFeather,0);gl.disable(gl.BLEND);
}

function drawGround(vp) {
  const night = nightLevel();
  const osmOn = osm.tex && (state.base === 'osm' || state.base === 'blend');
  gl.useProgram(gprog); gl.uniformMatrix4fv(U_.g_uVP, false, vp); gl.uniform3fv(U_.g_uFog, FOG);
  gl.uniform1i(U_.g_uTex, 0); gl.uniform1f(U_.g_uNight, night); gl.uniform1f(U_.g_uFeather, 0); gl.uniform1f(U_.g_uZ, 0);
  gl.activeTexture(gl.TEXTURE0); gl.bindVertexArray(gVAO); gl.depthMask(false);
  if(sharedRegion){drawRegionGround(vp,osmOn);gl.depthMask(true);return;}
  // lớp 1: ảnh tổng mặt bằng (ở chế độ "bản đồ thật" chỉ còn là nền mờ bao quanh)
  gl.bindTexture(gl.TEXTURE_2D, planTex);
  gl.uniform2f(U_.g_uOrigin, PLAN_W / 2, PLAN_H / 2); gl.uniform2f(U_.g_uSize, PLAN_W, PLAN_H);
  gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, 0);
  gl.uniform1i(U_.g_uMask, 3); gl.uniform1f(U_.g_uDim, state.base === 'osm' ? (osm.tex ? 1 : .4) : 0); gl.uniform1f(U_.g_uAlpha, 1);
  gl.drawArrays(gl.TRIANGLES, 0, 6);
  // lớp 2: khảm xa, rộng gấp bốn khu đất, cho thấy biển và phố xung quanh
  if (osmOn && osmXa.tex) {
    gl.bindTexture(gl.TEXTURE_2D, osmXa.tex);
    gl.uniform2f(U_.g_uOrigin, osmXa.cx, osmXa.cy); gl.uniform2f(U_.g_uSize, osmXa.w, osmXa.h);
    gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, -rad(geo.north));
    gl.uniform1i(U_.g_uMask, NEN.kieu === 've-tinh' ? 4 : 2); gl.uniform1f(U_.g_uDim, 0); gl.uniform1f(U_.g_uAlpha, 1);
    gl.drawArrays(gl.TRIANGLES, 0, 6);
  }
  for (const v of osmOn ? [osmGiua, osmGan] : []) {
    if (!v.tex) continue;
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    gl.bindTexture(gl.TEXTURE_2D, v.tex);
    gl.uniform2f(U_.g_uOrigin, v.cx, v.cy); gl.uniform2f(U_.g_uSize, v.w, v.h);
    gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, -rad(geo.north)); gl.uniform1f(U_.g_uFeather, osmXa.tex || v === osmGan ? .06 : 0);
    gl.uniform1i(U_.g_uMask, NEN.kieu === 've-tinh' ? 4 : 2); gl.uniform1f(U_.g_uDim, 0); gl.uniform1f(U_.g_uAlpha, 1);
    gl.drawArrays(gl.TRIANGLES, 0, 6);
    gl.uniform1f(U_.g_uFeather, 0); gl.disable(gl.BLEND);
  }
  // lớp 3: khảm gần, đúng khu đất, phân giải cao
  if (osmOn) for (const near of [osm,osmDetail]) {
    if (!near.tex || (near === osmDetail && (natDragging || natBusy || natQuality==='low'))) continue;
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    gl.bindTexture(gl.TEXTURE_2D, near.tex);
    gl.uniform2f(U_.g_uOrigin, near.cx, near.cy); gl.uniform2f(U_.g_uSize, near.w, near.h);
    gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, -rad(geo.north));
    gl.uniform1f(U_.g_uFeather, near === osmDetail ? .14 : osmGan.tex || osmGiua.tex || osmXa.tex ? .07 : 0);
    gl.uniform1i(U_.g_uMask, NEN.kieu === 've-tinh' ? 4 : 2); gl.uniform1f(U_.g_uDim, 0); gl.uniform1f(U_.g_uAlpha, state.base === 'blend' ? .55 : 1);
    gl.drawArrays(gl.TRIANGLES, 0, 6);
    gl.uniform1f(U_.g_uFeather, 0); gl.disable(gl.BLEND);
  }
  // lớp 4: nền tổng mặt bằng của chủ đầu tư, độ đậm theo thanh kéo
  if (pcTex && state.pcMo > 0.01) {
    const P = DA.phoiCanh;
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    gl.bindTexture(gl.TEXTURE_2D, pcTex);
    gl.uniform2f(U_.g_uOrigin, P.tam[0], P.tam[1]); gl.uniform2f(U_.g_uSize, P.rong, P.cao);
    gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, 0); gl.uniform1f(U_.g_uFeather, 0);
    gl.uniform1i(U_.g_uMask, 7); gl.uniform1f(U_.g_uDim, 0); gl.uniform1f(U_.g_uAlpha, state.pcMo);
    gl.drawArrays(gl.TRIANGLES, 0, 6);
    gl.disable(gl.BLEND);
  }
  gl.depthMask(true);
}
let loadingPlan = false;
function napPhoiCanh() {
  if (!DA || !DA.phoiCanh || !gl || !state.pcMo || pcTex || loadingPlan) return;
  loadingPlan = true;
  const im = new Image(); im.decoding = 'async';
  im.onload = () => {
    pcTex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, pcTex);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
    dirty = true;
  };
  im.onerror=()=>{loadingPlan=false;};
  im.src = DA.phoiCanh.anh;
}
function thanhPhoiCanh() {
  if (!DA || !DA.phoiCanh) return;
  const ranh = $('#bRanh'); if (!ranh || $('#pcMo')) return;
  const d = document.createElement('div'); d.className = 'bb pcmo'; d.title = DA.phoiCanh.ghi || '';
  d.innerHTML = `<label for="pcMo" class="mute"><span class="dai">${esc(DA.phoiCanh.ten || 'Nền tổng mặt bằng')}</span><span class="ngan">Nền</span></label><input id="pcMo" type="range" min="0" max="100" step="5" value="${Math.round(state.pcMo * 100)}" aria-label="Độ đậm nền tổng mặt bằng">`;
  ranh.parentNode.insertBefore(d, ranh);
  d.querySelector('input').addEventListener('input', e => { state.pcMo = +e.target.value / 100; napPhoiCanh(); dirty = true; });
}
function ensureFbo() {
  if (fbo && fboW === canvas.width && fboH === canvas.height) return;
  fboW = canvas.width; fboH = canvas.height;
  if (!fbo) { fbo = gl.createFramebuffer(); fboTex = gl.createTexture(); fboDepth = gl.createRenderbuffer(); }
  gl.bindTexture(gl.TEXTURE_2D, fboTex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, fboW, fboH, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  gl.bindRenderbuffer(gl.RENDERBUFFER, fboDepth); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT16, fboW, fboH);
  gl.bindFramebuffer(gl.FRAMEBUFFER, fbo);
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, fboTex, 0);
  gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, fboDepth);
  gl.bindFramebuffer(gl.FRAMEBUFFER, null);
}
const px = new Uint8Array(4);
function pickAt(cx, cy, banKinh = 0) {
  if (!gl || !dyn) return -1;
  ensureFbo();
  gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); drawScene(true);
  const r = canvas.getBoundingClientRect(), x = Math.floor((cx - r.left) * canvas.width / r.width), y = Math.floor(canvas.height - (cy - r.top) * canvas.height / r.height - 1);
  // Chạm bằng ngón tay: dò một ô vuông quanh điểm chạm (theo điểm ảnh CSS) và lấy khối gần tâm nhất,
  // để lô nhỏ vẫn chọn được khi nhìn từ xa mà không phải chạm trúng từng điểm ảnh.
  const rk = Math.round(banKinh * canvas.width / r.width);
  const x0 = Math.max(0, Math.min(canvas.width - 1, x - rk)), y0 = Math.max(0, Math.min(canvas.height - 1, y - rk));
  const w = Math.min(canvas.width - x0, 2 * rk + 1), h = Math.min(canvas.height - y0, 2 * rk + 1);
  const buf = w * h > 1 ? new Uint8Array(w * h * 4) : px;
  gl.readPixels(x0, y0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, buf);
  gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  let best = -1, bd = Infinity;
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const o = (j * w + i) * 4, id = buf[o] | buf[o + 1] << 8 | buf[o + 2] << 16; if (!(id > 0 && id <= nInst)) continue;
    const d = (x0 + i - x) ** 2 + (y0 + j - y) ** 2; if (d < bd) { bd = d; best = id - 1; }
  }
  return best;
}

/* ---------- ranh khu đất thật ---------- */
function buildRanh() {
  if (!RANH || !geo.ok || !gl || !lprog) return;
  const v = [];
  for (const [la, lo] of RANH.diem) { const [x, y] = geo.world(la, lo); v.push(x, y, 1.2); }
  ranhN = RANH.diem.length; ranhN2 = 0;
  if (ART && ART.ranh) { for (const [la, lo] of ART.ranh) { const [x, y] = geo.world(la, lo); v.push(x, y, 1.2); } ranhN2 = ART.ranh.length; }
  ranhVAO = gl.createVertexArray(); gl.bindVertexArray(ranhVAO);
  const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
  gl.bindVertexArray(null); dirty = true;
}
function drawRanh(vp) {
  if (!ranhVAO || !state.ranh || moHinhDang.some(c => c.zone)) return;
  gl.useProgram(lprog); gl.uniformMatrix4fv(U_.l_uVP, false, vp);
  gl.uniform4f(U_.l_uCol, .93, .78, .36, .95);
  gl.bindVertexArray(ranhVAO); gl.disable(gl.DEPTH_TEST);
  gl.drawArrays(gl.LINE_LOOP, 0, ranhN);
  if (ranhN2) { gl.uniform4f(U_.l_uCol, .55, .82, .62, .9); gl.drawArrays(gl.LINE_LOOP, ranhN, ranhN2); }
  gl.enable(gl.DEPTH_TEST);
}

/* ---------- ảnh nền bản đồ thật ---------- */
// Ô ảnh đi qua /api/nen để khoá của nhà cung cấp không lộ ra trình duyệt.
// Mở trang bằng file:// thì không có API, tự quay về OpenStreetMap trực tiếp.
const NEN = { kieu: 'duong-pho', ghiNhan: '© những người đóng góp OpenStreetMap', qua: 'api' };
async function hoiNen() {
  try {
    const signal=sharedRegion && typeof AbortSignal!=='undefined' && AbortSignal.timeout ? AbortSignal.timeout(6000) : undefined;
    const r = await fetch('/api/nen-ban-do', { cache: 'no-cache', signal });
    if (!r.ok) throw 0;
    const d = await r.json();
    if (d && d.ghiNhan) { NEN.kieu = d.kieu || NEN.kieu; NEN.ghiNhan = d.ghiNhan; }
    // Chưa cấu hình nhà cung cấp riêng thì lấy thẳng OpenStreetMap, khỏi gọi vòng qua API.
    if (sharedRegion) {
      if (!d?.ghiNhan) throw Error('Thiếu nguồn nền');
      NEN.qua='api';
    } else if (!d || !d.rieng) NEN.qua = 'osm';
    // Dự án chọn ảnh Google (DA.nen.google) và máy chủ đã có khoá Map Tiles API: dùng Google, còn lại dùng Wayback
    if (d && d.google && DA && DA.nen && DA.nen.google) NEN.g = true;
  } catch (e) { if(sharedRegion) throw e; NEN.qua = 'osm'; }
  if (NEN.g) { NEN.qua = 'api'; NEN.kieu = 've-tinh'; NEN.ghiNhan = 'Hình ảnh vệ tinh © Google'; NEN.zMax = DA.nen.zMaxGoogle || 19; return; }
  // Dự án chọn một bản chụp Esri Wayback ít mây (DA.nen.wayback): ảnh công khai, không cần khoá.
  // DA.nen.zMax cũng dùng cho dự án không chọn bản chụp: nơi Esri chưa có ảnh z19 thì dừng ở z18.
  if (DA && DA.nen && DA.nen.zMax) NEN.zMax = DA.nen.zMax;
  if (WB) { NEN.kieu = 've-tinh'; NEN.ghiNhan = DA.nen.ghiNhan || 'Esri World Imagery Wayback'; NEN.zMax = DA.nen.zMax || 18; }
}
const WB = DA && DA.nen && /^\d+$/.test(String(DA.nen.wayback || '')) ? String(DA.nen.wayback) : '';
const urlTile = (z, x, y) => NEN.g ? `/api/nen/${z}/${x}/${y}?g=1` : WB
  ? (NEN.qua === 'api' ? `/api/nen/${z}/${x}/${y}?wb=${WB}`
    : `https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/${WB}/${z}/${y}/${x}`)
  : NEN.qua === 'api'
  ? `/api/nen/${z}/${x}/${y}`
  : `https://tile.openstreetmap.org/${z}/${x}/${y}.png`;
const osm = { tex: null, cx: 0, cy: 0, w: 0, h: 0, zoom: 0, soTile: 0 };
const osmDetail = { tex: null };
const focusMap = !CHUP && !sharedRegion && window.natProject?.focus({
  gl, camera:C, geo, base:osm, detail:osmDetail, state, quality:()=>natQuality, load:ghepKham, invalidate:()=>{dirty=true;}
});
const osmXa = { tex: null, cx: 0, cy: 0, w: 0, h: 0, zoom: 0, soTile: 0 };
const osmGan = { tex: null, cx: 0, cy: 0, w: 0, h: 0, zoom: 0, soTile: 0 };   // vành sát dự án (từ 2.149.0): đường, kênh, nhà quanh khu đất nhìn rõ ở góc toàn cảnh
const osmGiua = { tex: null, cx: 0, cy: 0, w: 0, h: 0, zoom: 0, soTile: 0 };   // vành giữa: phố, biển quanh dự án
const tileX = (lon, n) => (lon + 180) / 360 * n;
const tileY = (lat, n) => { const r = rad(lat); return (1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * n; };
const lonOf = (x, n) => x / n * 360 - 180;
const latOf = (y, n) => deg(Math.atan(Math.sinh(Math.PI * (1 - 2 * y / n))));
function tai1Tile(url) {
  return new Promise(res => {
    const im = new Image(); im.crossOrigin = 'anonymous';
    const timeout=sharedRegion ? setTimeout(()=>{ im.removeAttribute('src'); res(null); },9000) : 0;
    im.onload = () => { clearTimeout(timeout);res(im); };
    im.onerror = () => { clearTimeout(timeout);res(null); };
    im.src = url;
  });
}
// Ghép một khảm ảnh nền. "ra" là hệ số nới rộng quanh tâm mặt bằng:
// 1 là vừa khít khu đất, lớn hơn thì thấy thêm biển, núi và phố xung quanh.
let KHO_TEX = 4096;
function oGiongNhau(c, nx, ny) {
  try {
    const o = [[0, 0], [nx >> 1, ny >> 1], [nx - 1, ny - 1], [nx - 1, 0]].map(([a, b]) => c.getImageData(a * 256, b * 256 + 100, 256, 40).data);
    let giong = 0;
    for (let i = 0; i < o.length; i++) for (let j = i + 1; j < o.length; j++) if (o[i].every((v, k) => v === o[j][k])) giong++;
    return giong > 0;
  } catch (e) { return false; }
}
async function ghepKham(dich, ra, toiDa, zCao, zThap, choPhepLui, theoRanh) {
  if (gl) KHO_TEX = Math.min(8192, gl.getParameter(gl.MAX_TEXTURE_SIZE) || 4096);
  // theoRanh: lấy khung theo ranh dự án (KML) thay vì cả tấm ảnh tổng mặt bằng — ảnh nét chỉ cần ở chỗ có căn.
  // sa bàn vùng: lớp gần phủ các dự án có khối (cách tâm vùng vài km), không chỉ quanh tâm vùng
  const vungDinh = theoRanh && VUNG && DAN ? DAN.duAn.filter(d => d.loai !== 'chua' && d.ll).flatMap(d => [-1, 1].flatMap(a => [-1, 1].map(b => [d.ll[0] + a * .0025, d.ll[1] + b * .0025]))) : null;
  // DA.nen.khung: khung ảnh nền nét [[lat, lon], ...] cho dự án nhiều phân khu chưa có ranh (không vẽ đường ranh)
  const dinh = Array.isArray(theoRanh) ? theoRanh : vungDinh && vungDinh.length ? vungDinh : theoRanh && (RANH ? [...(RANH.dinh || RANH.diem || RANH.toaDo), ...(ART && ART.ranh ? ART.ranh : [])] : DA && DA.nen && DA.nen.khung);
  const goc = dinh && dinh.length > 2 ? dinh.map(p => [p[0], p[1]])
    : [[0, 0], [PLAN_W, 0], [PLAN_W, PLAN_H], [0, PLAN_H]].map(([px, py]) => geo.latLon(px, PLAN_H - py));
  const la = goc.map(g => g[0]), lo = goc.map(g => g[1]);
  const cLat = (Math.min(...la) + Math.max(...la)) / 2, cLon = (Math.min(...lo) + Math.max(...lo)) / 2;
  const nLat = (Math.max(...la) - Math.min(...la)) / 2 * ra, nLon = (Math.max(...lo) - Math.min(...lo)) / 2 * ra;
  const lats = [cLat - nLat, cLat + nLat], lons = [cLon - nLon, cLon + nLon];
  if (NEN.zMax) { zCao = Math.min(zCao, NEN.zMax); zThap = Math.min(zThap, zCao); }
  let z = zCao, tx0, tx1, ty0, ty1, n;
  for (; z >= zThap; z--) {
    n = Math.pow(2, z);
    tx0 = Math.floor(tileX(Math.min(...lons), n)); tx1 = Math.floor(tileX(Math.max(...lons), n));
    ty0 = Math.floor(tileY(Math.max(...lats), n)); ty1 = Math.floor(tileY(Math.min(...lats), n));
    // không vượt khổ texture tối đa của máy (ảnh quá khổ thì máy yếu hiện đen)
    if ((tx1 - tx0 + 1) * (ty1 - ty0 + 1) <= toiDa && Math.max(tx1 - tx0 + 1, ty1 - ty0 + 1) * 256 <= KHO_TEX) break;
  }
  if (z < zThap) throw Error('vung qua rong cho muc zoom nay');
  const cv = document.createElement('canvas');
  cv.width = (tx1 - tx0 + 1) * 256; cv.height = (ty1 - ty0 + 1) * 256;
  const cx2 = cv.getContext('2d');
  const keo = () => {
    const js = [];
    for (let ty = ty0; ty <= ty1; ty++) for (let tx = tx0; tx <= tx1; tx++)
      js.push(tai1Tile(urlTile(z, tx, ty)).then(im => { if (im) cx2.drawImage(im, (tx - tx0) * 256, (ty - ty0) * 256); return !!im; }));
    return Promise.all(js);
  };
  let duoc = (await keo()).filter(Boolean).length;
  if (!sharedRegion && !duoc && choPhepLui && NEN.qua === 'api') {
    // Nhà cung cấp riêng hỏng: quay về OpenStreetMap và sửa lại dòng ghi nguồn cho đúng.
    NEN.qua = 'osm'; if (NEN.g) { NEN.g = false; NEN.ghiNhan = (DA.nen && DA.nen.ghiNhan) || 'Esri World Imagery Wayback'; NEN.zMax = (DA.nen && DA.nen.zMax) || 18; } if (!WB) { NEN.kieu = 'duong-pho'; NEN.ghiNhan = '© những người đóng góp OpenStreetMap'; }
    duoc = (await keo()).filter(Boolean).length;
  }
  if (!duoc) throw Error('khong tai duoc tile');
  // Mức quá sâu: Esri trả ô xám "Map data not yet available", mọi ô giống hệt nhau. Gặp thế thì lùi một mức.
  if (z >= 19 && !sharedRegion && z > zThap && oGiongNhau(cx2, tx1 - tx0 + 1, ty1 - ty0 + 1)) { NEN.zMax = z - 1; return ghepKham(dich, ra, toiDa, z - 1, zThap, choPhepLui, theoRanh); }
  const lonW = lonOf(tx0, n), lonE = lonOf(tx1 + 1, n), latN = latOf(ty0, n), latS = latOf(ty1 + 1, n);
  const [wx, wy] = geo.world((latN + latS) / 2, (lonW + lonE) / 2);
  dich.cx = wx; dich.cy = wy;
  dich.w = (lonE - lonW) * geo.mLon / geo.mpu;
  dich.h = (latN - latS) * geo.mLat / geo.mpu;
  dich.zoom = z; dich.soTile = duoc; dich.partial=duoc<(tx1-tx0+1)*(ty1-ty0+1);
  if (!gl && sharedRegion) { dich.image=cv; return; }
  if (!dich.tex) dich.tex = gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D, dich.tex);
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, cv);
  gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  const anis = gl.getExtension('EXT_texture_filter_anisotropic');
  if (anis) gl.texParameterf(gl.TEXTURE_2D, anis.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(16, gl.getParameter(anis.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
}
// Đổi nền không được tạo lại biểu mẫu, đặt lại cuộn hoặc làm mất lựa chọn căn.
function updateMapUI(){
  if(!sharedRegion) return render();
  renderChrome();
}
function updateRegionButton(chip){
  const pending=state.osm==='dang', retry=state.osm==='loi', map=state.base==='osm' && state.osm==='xong';
  chip.disabled=pending;
  chip.textContent=pending?'Đang tải…':retry?'Tải lại':map?'Sơ đồ':'Bản đồ';
  chip.setAttribute('aria-label',pending?'Đang tải bản đồ':retry?'Tải lại bản đồ':map?'Xem sơ đồ minh họa':'Xem bản đồ');
}
if(sharedRegion) window.addEventListener('online',()=>{
  osm.tiles?.reconnect();
  if((gl || drawRegionMap) && state.osm==='loi'){state.base='osm';loadOsm();}
});
async function loadOsm() {
  if (state.osm === 'dang' || state.osm === 'xong') return;
  if (!geo.ok) { if(sharedRegion)state.base='plan'; state.osm = 'loi'; updateMapUI(); return; }
  state.osm = 'dang'; updateMapUI();
  try {
    if (sharedRegion) await hoiNen();
    // Lớp gần: trong ranh dự án, nạp z17 trước cho nhanh.
    await ghepKham(osm, 1.15, sharedRegion ? 24 : CHUP ? (DA && DA.nenToiDa || 48) : Math.min(48, DA?.nenToiDa || 48), 17, 13, true, true);
    state.osm = 'xong'; dirty = true; updateMapUI();
    if (sharedRegion) {
      if(CHUP) requestAnimationFrame(()=>requestAnimationFrame(()=>{window.__sanSangChup=true;}));
      return;
    }
    // Lớp xa: rộng gấp bốn, để thấy biển, Bãi Sau và phố xung quanh. Hỏng cũng không sao.
    // Hai vành ngoài: vành giữa rộng gấp 4,5 khu đất ở z15, vành xa rộng khoảng 28 km ở z13. Hỏng cũng không sao.
    try { await ghepKham(osmGiua, 9, CHUP ? 48 : 36, 16, 12, false); dirty = true; } catch (e) { /* bỏ qua */ }
    try { await ghepKham(osmXa, 40, CHUP ? 42 : 28, 14, 10, false); dirty = true; } catch (e) { /* bỏ qua */ }
    // Chế độ chụp cần toàn bộ khu đất ở độ nét cao. Khi tương tác chỉ ghép vùng camera.
    if (CHUP) {
      const tam = { tex: null };
      // Máy tính bàn: nâng số ô để vào được z19 (0,3 m mỗi điểm ảnh). Điện thoại và máy ít bộ nhớ giữ mức cũ.
      const manh = !coarseScreen && KHO_TEX >= 8192 && (navigator.deviceMemory || 8) >= 4;
      const choGan = VUNG ? null : ghepKham(osmGan, 4.5, manh ? 200 : 56, 17, 15, false).then(() => { dirty = true; }, () => {});
      const oNet = Math.max(DA && DA.nen && DA.nen.oCao || 196, manh ? 360 : 0);
      try { await (VUNG ? ghepKham(tam, 1.15, 256, 18, 17, false, true) : ghepKham(tam, 1.6, oNet, 19, 18, false, true));
        if (tam.soTile) { if (osm.tex) gl.deleteTexture(osm.tex); Object.assign(osm, tam); dirty = true; updateMapUI(); } }
      catch (e) { if (tam.tex) gl.deleteTexture(tam.tex); }
      await choGan;
    }
    if (CHUP) {
      state.hideLabels = true;
      if (new URLSearchParams(location.search).get('duan') === 'artisan') {
        // Artisan Park ở tiền cảnh, nhìn về phía Đông Nam thấy hai toà Nam Mekong và ga S1 phía sau
        const [ax, ay] = apTam(), vx = 480 - ax, vy = -(270 - ay), L = Math.hypot(vx, vy), nx = vx / L, ny = vy / L;
        fly({ tx: ax + nx * 120, ty: W(ay) + ny * 120, tz: 0, dist: 640, pitch: .5, yaw: Math.atan2(-nx, ny) }, true);
      } else fly(gocDoCao(+(new URLSearchParams(location.search).get('docao') || 1000)), true);
      dirty = true; requestAnimationFrame(() => requestAnimationFrame(() => { window.__sanSangChup = true; }));
    }
  } catch (e) {
    console.warn('Không tải được ô bản đồ:', e.message || e);
    state.osm = 'loi'; if (state.base !== 'plan') state.base = 'plan'; dirty=true;
  }
  updateMapUI();
}


/* ---------- mặt bằng tầng trên mặt cắt (PROJECT_RULES §16.3) ---------- */
// Tầng của Nam Mekong theo bảng hàng: 1, 2, 3, 3A, 5 … 30 (không có tầng 4). Chỉ số trong mảng + 1 = tầng vật lý.
const TANG_BEACON = DA && DA.tang ? DA.tang : ['1', '2', '3', '3A', ...Array.from({ length: 26 }, (_, i) => String(i + 5))];
const tangNhan = (t) => String(t).replace(/^0+(?=\d)/, '');
const tangSo = (t) => DA && DA.tangCao && DA.tangCao[tangNhan(t)] != null ? DA.tangCao[tangNhan(t)] : DA && DA.tangCao && /^\d+$/.test(tangNhan(t)) ? +tangNhan(t) : TANG_BEACON.indexOf(tangNhan(t)) + 1;   // tangCao (từ 2.82.0, The Global City): nhãn tầng -> số tầng thật (3A = 4, 6A = 7, 12A = 13…)
const tangMa = (t) => tangNhan(t);
const LOAI_TEN = { 'STU': 'Studio', '1BR': '1PN', '1BR+': '1PN+', '2BR': '2PN', '2BR+': '2PN+', '3BR': '3PN', 'PH': 'Penthouse', '?': 'Căn hộ' };
Object.assign(LOAI_TEN, { TH: 'Nhà phố 3 tầng', SH: 'Shophouse 4 tầng' });   // lô Artisan Park dùng chung thẻ phiếu
if (DA && DA.loaiTen) Object.assign(LOAI_TEN, DA.loaiTen);
const tenLoai = (l) => LOAI_TEN[l] || l;
// Mặt bằng của một tầng: mỗi toà có nhiều bản vẽ (tầng điển hình chẵn, lẻ, tầng giật cấp); cùng khung ảnh nên dùng chung phép đặt.
const MBC = {};
function mbCua(khu, tang) {
  const M = MB && MB[khu]; if (!M) return null;
  const p = M.mb.find(x => x.tang.includes(tangNhan(tang))); if (!p) return null;
  const key = khu + '|' + p.ten;
  // mỗi bản vẽ có thể có khung riêng (p.khung: tâm, rộng, sâu theo sa bàn, góc độ) khi các nhóm tầng khác khổ ảnh
  const kh = p.khung ? { x: p.khung.tam[0], y: p.khung.tam[1], w: p.khung.rong, h: p.khung.cao, rot: rad(p.khung.xoay) } : null;
  return MBC[key] || (MBC[key] = { anh: p.anh, can: p.can, rong: p.rong || M.rong, cao: p.cao || M.cao, ten: p.ten, tangDung: M.tangDung, tenTang: p.ten, khung: kh });
}
const mbDung = () => state.mb ? mbCua(state.mb.khu, state.mb.tang) : null;
const maDayDu = (c, tang) => DA && DA.maMau ? (DA.maMauToa && DA.maMauToa[c.toa] || DA.maMau).replace('{toa}', c.toa).replace('{tang2}', tangNhan(tang).padStart(2, '0')).replace('{tang3}', tangNhan(tang).padStart(3, '0')).replace('{tangT}', +tangNhan(tang) === 1 ? '0' : String(+tangNhan(tang) - 1).padStart(2, '0')).replace('{tangP}', tangNhan(tang).replace(/^(\d)(?!\d)/, '0$1')).replace('{tang}', tangNhan(tang)).replace('{so}', c.so) : `${c.toa}.${tangNhan(tang)}.${c.so}`;
const mbLoNha = (ma, khu) => { const d = mbCua(khu, '1'); return d ? d.can.findIndex(c => maDayDu(c, '1') === ma) : -1; };
const mbCoTang = (c) => !!mbCua(c.phanKhu, c.tang);
const TEN_KHU = DA ? Object.fromEntries(DA.khu.map(k => [k.key, k.ten])) : { g1: 'Toà G1', g2: 'Toà G2' };
const KHU_DAU = DA ? DA.khu[0].key : 'g1';
const khuMB = () => (state.mb && state.mb.khu) || KHU_DAU;
const mbTex = { anh: null, id: null, st: null, khu: null };
function tangMacDinh(z) { return DA ? khuCfg(z || state.zone)?.tangMacDinh || DA.tangMacDinh : '12'; }
// locTang: hai tháp đánh số tầng khác nhau (12, 13, 14 và 12A, 12B, 12C) thì chỉ hiện tầng có thật của tháp đang mở
const tangCuaKhu = () => DA && DA.locTang && MB && state.mb && MB[state.mb.khu] ? new Set(MB[state.mb.khu].tangDung) : null;
function dsTang() { const co = tangCuaKhu(); if (co) return TANG_BEACON.filter(t => co.has(t)); return DA ? TANG_BEACON.slice(DA.dsTang[0], DA.dsTang[1]) : TANG_BEACON.slice(2, 30); }
function hopDeBeacon() { const d = mbDung(); return (d && d.khung) || khungToa(khuMB()); }
function caoTang(tang) { return donVi(caoM(tangSo(tang))); }
// Mặt cắt trên mô hình chi tiết: ẩn phần cao hơn tầng đang xem, chỉ trong khung mặt bằng của toà đó.
function catMoHinh() {
  if (!city && !(vtBat() && VTB.lo) && !(DA && DA.nhaMau)) return null;
  if (mbNha()) return null;
  if (vtBat()) { if (vtNha()) return null; const b = vtKhung(vtNhom()); return { da: VTB.da, x: b.x, y: b.y, rot: b.rot, w: b.w + 5, h: b.h + 5, z: vtCao(state.vt.tang) + .04 }; }
  if (state.mb) { const b = hopDeBeacon(); return b && { zone: state.mb.khu, x: b.x, y: W(b.y), rot: b.rot, w: b.w + 5, h: b.h + 5, z: caoTang(state.mb.tang) + .04 }; }
  return null;
}
function catHienTai() { return region?.plane ? region.plane.z + .02 : vtBat() && !vtNha() ? vtCao(state.vt.tang) + .02 : state.mb && !mbNha() ? caoTang(state.mb.tang) + .02 : state.de ? DE[state.de].cao + .02 : (state.cut || -1); }
// Mặt bằng khối đế tầng 1 (thương mại dịch vụ) và tầng 2 (văn phòng, sinh hoạt cộng đồng, nhà trẻ) của chủ đầu tư,
// khớp vào đường bao khối đế (chan-thap.json > khoiDe) bằng phép đồng dạng, khung ảnh theo toạ độ sa bàn (m).
const DE = DA ? {} : {
  '1': { anh: 'mb/shophouse-tang-1-3d.webp?v=2.141.0', cao: 5, ten: 'Tầng 1', mo: '29 căn thương mại dịch vụ (TMDV 01–29), sảnh căn hộ và sảnh văn phòng hai toà' },
  '2': { anh: 'mb/de-tang-2.webp?v=2.54.0', cao: 10, ten: 'Tầng 2', mo: '16 văn phòng (VP 01–16), hai khu sinh hoạt cộng đồng và nhà trẻ' },
};
const DE_KHUNG = [392, 196, 582, 342];
const deTex = {};
function napDe(t) {
  if (deTex[t] || !gl) return;
  deTex[t] = { tex: null };
  const im = new Image();
  im.onload = () => {
    const x = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, x); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    deTex[t].tex = x; dirty = true;
  };
  im.src = DE[t].anh;
}
function veDe(vp) {
  const d = state.de && deTex[state.de]; if (!d || !d.tex || !state.blocks) return;
  const [x0, y0, x1, y1] = DE_KHUNG;
  gl.useProgram(gprog); gl.uniformMatrix4fv(U_.g_uVP, false, vp);
  gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, d.tex); gl.uniform1i(U_.g_uTex, 0);
  gl.uniform2f(U_.g_uOrigin, (x0 + x1) / 2, W((y0 + y1) / 2)); gl.uniform2f(U_.g_uSize, x1 - x0, y1 - y0); gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, 0);
  gl.uniform1i(U_.g_uMask, 6); gl.uniform1f(U_.g_uNight, nightLevel()); gl.uniform1f(U_.g_uZ, DE[state.de].cao + .1);
  gl.bindVertexArray(gVAO); gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND);
  gl.drawArrays(gl.TRIANGLES, 0, 6); gl.uniform1f(U_.g_uZ, 0);
}
function moTangDe(t) {
  if (!DE[t]) return;
  const moi = !state.de;
  state.mb = null; state.daSel = null; state.tatCa = false; state.de = t; state.canMa = null; state.apMa = null; state.sel = -1; state.zone = 'all'; state.tab = 'can'; state.keepScroll = false; state.ctSel = null;
  napDe(t);
  if (moi) fly({ tx: 487, ty: W(269), tz: DE[t].cao, dist: innerWidth < 860 ? 270 : 215, pitch: 1.18, yaw: T.yaw }); else fly({ ...T, tz: DE[t].cao });
  syncHash(); refreshStates(); render();
}
function dongTangDe() { state.de = null; fly({ ...T, tz: 0 }); dirty = true; syncHash(); render(); }
// Bản vẽ đầy đủ dùng chung với bảng tính. Khung số hoá theo chiều rộng 2000.
// Chỉ bỏ lề tờ bản vẽ, không dùng đường bao căn hộ để cắt sảnh và lõi thang.
const banVeNMK = {
  "mb/g1-3.webp": "i3.webp",
  "mb/g1-3a.webp": "i3a.webp",
  "mb/g1-5.webp": "i5.webp",
  "mb/g1-6-22.webp": "ic.webp",
  "mb/g1-7-23.webp": "il.webp",
  "mb/g1-21.webp": "i21.webp",
  "mb/g1-24.webp": "i24.webp",
  "mb/g1-25.webp": "i25.webp",
  "mb/g1-26.webp": "i26.webp",
  "mb/g1-27.webp": "i27.webp",
  "mb/g1-28.webp": "i28.webp",
  "mb/g1-29.webp": "i29.webp",
  "mb/g1-30.webp": "i30.webp",
  "mb/g2-3-3a.webp": "ig2-3.webp",
  "mb/g2-5-23.webp": "ig2-l.webp",
  "mb/g2-6-22.webp": "ig2-c.webp",
  "mb/g2-21.webp": "ig2-21.webp",
  "mb/g2-24.webp": "ig2-24.webp",
  "mb/g2-25.webp": "ig2-25.webp",
  "mb/g2-26.webp": "ig2-26.webp",
  "mb/g2-27.webp": "ig2-27.webp",
  "mb/g2-28.webp": "ig2-28.webp",
  "mb/g2-29.webp": "ig2-29.webp",
  "mb/g2-30.webp": "ig2-30.webp"
};
// Đường bao sàn trong khung bản vẽ quy về 400 × 400. Giữ sảnh, thang,
// hành lang và ban công. Không dùng màu trắng để suy ra độ trong suốt.
function catSanNMK(ctx, d, w, h) {
  const key = d.anh.slice(3,-5), n = parseInt(key.slice(3),10);
  let path;
  if (key.startsWith('g1-')) {
    const left = 'L121 341 H128 V400 H58 V394 H5';
    const regular = 'M5 34 L16 20 H373 L392 39 V213 L362 237 H341 V228 H314 V249 H270 V186 H278 V141 H273 V136 H120 V141 H121';
    if(n===3 || n===5){
      const side = n===5 ? 'M20 44 L30 32 H376 L396 49 V218 L373 239 H347 V228 H334 V246 H284 V139 H188 V132 H135 V139 H135' :
       'M12 39 L29 20 H376 L397 43 V219 L370 241 H344 V231 H336 V246 H284 V139 H188 V132 H135 V139 H135';
      path=side+' V342 H142 V400 H72 V393 H23 V381 H12 V81 H20 V80 H12 Z';
    } else if(n===21) path='M5 32 L17 20 H382 L396 36 V213 L368 237 H341 V225 H333 V243 H280 V140 H275 V130 H120 V140 H121 V346 H134 V384 H128 V400 H59 V395 H5 Z';
    else if(n<24) path=regular+left+' Z';
    else if(n<=26) {
      const tip={24:'V214 L361 237 H338 V205 H329 V248 H270 V185 H277',25:'V186 H366 V229 H273 V185 H279',26:'V197 H329 V212 H277'}[n];
      path='M5 34 L16 20 H373 L392 39 '+tip+' V141 H272 V135 H120 V141 H121'+left+' Z';
    } else if(n===30) path='M19 14 L29 3 H319 V55 H221 V117 H140 V122 H140 V342 H152 V383 H145 V400 H72 V394 H19 Z';
    else {
      const roof={27:'H374 L391 38 V72 H341 V127 H310 V106 H295 V122 H274 V130',28:'H364 V72 H322 V103 H284 V107 H274 V130',29:'H344 V98 H287 V106 H253 V122 H240 V130'}[n];
      path='M5 34 L16 20 '+roof+' H120 V141 H121'+left+' Z';
    }
  } else {
    const right=' V381 H332 V392 H258 V371 H250 V320 H260 V155';
    const core=' H255 V148 H139 V155 H132';
    if(n===3) path='M3 19 L16 4 H380 L397 20 V351 H382 V381 H328 V392 H251 V371 H244 V320 H256 V153 H248 V147 H135 V154 H129 V213 H119 V219 H135 V301 H89 V293 H71 V283 H16 L3 271 Z';
    else if(n===21) path='M5 18 L17 3 H380 L389 18 V381 H331 V393 H253 V372 H247 V320 H260 V156 H255 V149 H139 V155 H132 V215 H120 V220 H132 V296 H74 V286 H16 L5 274 Z';
    else if(n<=26) {
      const tip=n<24?' V215 H121 V221 H141 V303 H91 V296 H74 V286 H17 L5 274':
        {24:' V221 H140 V303 H76 V245 H62 V284 H17 L5 274',25:' V221 H140 V278 H39 V221 H5',26:' V238 H73 V224 H5'}[n];
      path='M5 18 L17 3 H377 L389 18'+right+core+tip+' Z';
    } else {
      const start={27:'M5 73 V20 L18 8 H120 V14',28:'M52 78 V14',29:'M85 78 V14',30:'M132 78 V14'}[n];
      const end={27:' H255 V151 H139 V157 H131 V120 H79 V87 H5',28:' H255 V151 H139 V157 H127 V108 H73 V87 H52',29:' H255 V151 H179 V158 H166 V108 H85',30:' H255 V151 H221 V159 H221 V87 H132'}[n];
      path=start+' H377 L389 27'+right+end+' Z';
    }
  }
  const outline=new Path2D(path);
  ctx.scale(w/400,h/400);
  ctx.clip(outline);
  ctx.setTransform(1,0,0,1,0,0);
}

function veBanGocNMK(x, im, khung, w, h) {
  const [left, top, right, bottom] = khung, r = im.naturalWidth / 2000;
  x.drawImage(im, left*r, top*r, (right-left)*r, (bottom-top)*r, 0, 0, w, h);
}
function napAnhMB(d) {
  if (mbTex.khu === d.anh || !gl) return;
  mbTex.khu = d.anh;
  const goc = !DA && !VUNG && banVeNMK[d.anh], khung = goc && MB[state.mb.khu].khung;
  const im = new Image();
  im.onload = () => {
    if (mbTex.khu !== d.anh) return;
    mbTex.khungGoc = khung;
    const tex = (src, nearest) => {
      const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src);
      if (nearest) { gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST); }
      else { gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); }
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      return t;
    };
    mbTex.img = im; mbTex.anh = gl.createTexture(); veNhanMB();
    // bản đồ mã căn: mỗi căn tô một màu đỏ = thứ tự căn + 1; bỏ điểm viền mờ để không lẫn sang căn bên cạnh
    const cv = document.createElement('canvas'); cv.width = d.rong; cv.height = d.cao;
    const cx = cv.getContext('2d');
    d.can.forEach((c, i) => { cx.fillStyle = `rgb(${i + 1},0,0)`; cx.beginPath(); c.poly.forEach(([x, y], j) => j ? cx.lineTo(x, y) : cx.moveTo(x, y)); cx.closePath(); cx.fill(); });
    const px2 = cx.getImageData(0, 0, d.rong, d.cao);
    for (let i = 0; i < px2.data.length; i += 4) if (px2.data[i + 3] < 200) { px2.data[i] = 0; px2.data[i + 3] = 0; }
    mbTex.id = tex(px2, true);
    mbTex.st = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, mbTex.st); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 64, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(256));
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
    capNhatTrangThaiMB(); dirty = true;
  };
  im.onerror = () => { if (mbTex.khu === d.anh) mbTex.khu = null; };
  im.src = goc ? '../nam-mekong-bang-tinh/' + goc : d.anh;
}
// Ảnh dán lên mặt cắt: mặt bằng thật của chủ đầu tư + viền và mã từng căn theo tầng đang xem.
// Cắt theo hình học từng dự án. Màu trắng còn có thể là sảnh hoặc thang.
function catNenSan(x, d, k, ma) {
  const file = d.anh.split('?')[0];
  if (ma === 'metropole-thu-thiem' && file === 'mb/o-2.webp') {
    // The Opera: sân hở ở tầng 2. Tầng 1 giữ nguyên sân cảnh quan và đường vào.
    const p = new Path2D();
    p.rect(0,0,480,400);
    p.addPath(new Path2D('M232 400 L220 298 L173 304 L176 271 L187 270 L187 236 L157 158 L157 150 L165 143 L199 132 L246 121 L258 120 L278 127 L329 129 L339 135 L339 153 L322 222 L329 255 L337 256 L345 288 L295 288 L295 400 Z'));
    x.scale(x.canvas.width/480,x.canvas.height/400);
    x.clip(p,'evenodd'); x.setTransform(1,0,0,1,0,0);
  }
  // Chỉ phủ các nhóm lô có ranh đã kiểm tra, không áp dụng cho tầng căn hộ.
  const sheets = {
    'gladia-by-the-waters': ['gc','gd','ps'],
    'elyse-island': ['b','c'],
    'eco-retreat': ['nt','nd','nv','bp','bq'],
    'la-home': ['dl','th','tm']
  };
  if (sheets[ma]?.some(code => file === 'mb/'+code+'.webp') && d.can.length) {
    // Chỉ phủ các lô đã số hóa, để lộ đường và cảnh quan của sa bàn.
    const lots = new Path2D();
    for (const {poly} of d.can) {
      const area=poly.reduce((a,[u,v],i)=>{const [r,s]=poly[(i+1)%poly.length];return a+u*s-r*v;},0);
      const ring=area<0 ? poly.slice().reverse() : poly;
      ring.forEach(([u,v],i)=>i ? lots.lineTo(u*k,v*k) : lots.moveTo(u*k,v*k));
      lots.closePath();
    }
    x.clip(lots);
  }
}
function veNhanMB() {
  const d = mbDung(); if (!d || !mbTex.img || !mbTex.anh) return;
  const k = 2, cv = document.createElement('canvas'); cv.width = d.rong * k; cv.height = d.cao * k;
  const x = cv.getContext('2d');  
  if (mbTex.khungGoc) catSanNMK(x, d, cv.width, cv.height);
  if (mbTex.khungGoc) veBanGocNMK(x, mbTex.img, mbTex.khungGoc, cv.width, cv.height);
  else {
    catNenSan(x,d,k,DA?.ma);
    x.drawImage(mbTex.img, 0, 0, cv.width, cv.height);
  }
  // Nhãn và nét tô không được tạo thêm nền ngoài biên sàn.
  x.globalCompositeOperation = 'source-atop';
  x.lineJoin = 'round';
  for (const c of d.can) {
    x.beginPath(); c.poly.forEach(([px, py], j) => j ? x.lineTo(px * k, py * k) : x.moveTo(px * k, py * k)); x.closePath();
    x.strokeStyle = 'rgba(30,30,30,.75)'; x.lineWidth = 2.2; x.stroke();
    const xs = c.poly.map(p => p[0]), ys = c.poly.map(p => p[1]);
    const cx = (Math.min(...xs) + Math.max(...xs)) / 2 * k, cy = (Math.min(...ys) + Math.max(...ys)) / 2 * k, rw = (Math.max(...xs) - Math.min(...xs)) * k;
    const ma = maDayDu(c, state.mb.tang);
    let fs = 22; x.font = `700 ${fs}px system-ui, sans-serif`;
    while (fs > 11 && x.measureText(ma).width > rw * .92) { fs -= 1; x.font = `700 ${fs}px system-ui, sans-serif`; }
    x.textAlign = 'center'; x.textBaseline = 'middle';
    const w = x.measureText(ma).width + 10;
    x.fillStyle = 'rgba(255,255,255,.88)'; x.fillRect(cx - w / 2, cy - fs * .7, w, fs * 1.4);
    x.fillStyle = '#1d1a14'; x.fillText(ma, cx, cy + 1);
  }
  gl.bindTexture(gl.TEXTURE_2D, mbTex.anh);
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);       // hàng trên ảnh = phía Bắc, khớp mbHit
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, cv);
  gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  const ext = gl.getExtension('EXT_texture_filter_anisotropic'); if (ext) gl.texParameterf(gl.TEXTURE_2D, ext.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  dirty = true;
}
function canQuy(ma) { return CAN && CAN.can.find(x => x.ma === ma); }
function capNhatTrangThaiMB() {
  const d = mbDung(); if (!d || !mbTex.st) { dirty = true; return; }
  const a = new Uint8Array(256);
  d.can.forEach((c, i) => {
    const q = canQuy(maDayDu(c, state.mb.tang));
    a[i * 4] = q && q.tinhTrang === 'trong' ? 255 : q && q.tinhTrang === 'coc' ? 128 : 0;
    a[i * 4 + 1] = state.mb.sel === i ? 255 : 0;
    a[i * 4 + 2] = state.mb.hover === i ? 255 : 0;
    a[i * 4 + 3] = 255;
  });
  gl.bindTexture(gl.TEXTURE_2D, mbTex.st); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, 64, 1, gl.RGBA, gl.UNSIGNED_BYTE, a);
  dirty = true;
}
function veMatBang(vp) {
  const d = mbDung(), b = hopDeBeacon();
  if (!d || !b || !mbTex.anh || !state.blocks || mbNha()) return;
  gl.useProgram(gprog); gl.uniformMatrix4fv(U_.g_uVP, false, vp);
  gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, mbTex.anh);
  gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, mbTex.id);
  gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, mbTex.st);
  gl.uniform1i(U_.g_uTex, 0); gl.uniform1i(U_.g_uId, 1); gl.uniform1i(U_.g_uSt, 2);
  gl.uniform2f(U_.g_uOrigin, b.x, W(b.y)); gl.uniform2f(U_.g_uSize, b.w, b.h); gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, b.rot);
  gl.uniform1i(U_.g_uMask, 5); gl.uniform1f(U_.g_uNight, nightLevel()); gl.uniform1f(U_.g_uZ, caoTang(state.mb.tang) + .08);
  gl.bindVertexArray(gVAO); gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND);
  gl.drawArrays(gl.TRIANGLES, 0, 6);
  gl.uniform1f(U_.g_uZ, 0); gl.activeTexture(gl.TEXTURE0);
}
function trongDaGiac(x, y, poly) {
  let o = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i], [xj, yj] = poly[j];
    if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) o = !o;
  }
  return o;
}
function mbHit(cx, cy) {
  const d = mbDung(), b = hopDeBeacon(); if (!d || !b) return -1;
  const g = tiaMatDat(cx, cy, caoMB(state.mb.tang) + .08); if (!g) return -1;
  const dx = g[0] - b.x, dy = g[1] - W(b.y), c = Math.cos(b.rot), sn = Math.sin(b.rot);
  const lx = c * dx + sn * dy, ly = -sn * dx + c * dy, u = lx / b.w + .5, v = .5 - ly / b.h;
  if (u < 0 || u > 1 || v < 0 || v > 1) return -1;
  return d.can.findIndex(c => trongDaGiac(u * d.rong, v * d.cao, c.poly));
}
function moMatBang(tang, maMB, khu) {
  khu = khu || (state.mb && state.mb.khu) || (MB && MB[state.zone] ? state.zone : 'g1');
  if (!MB || !MB[khu]) return;
  tang = tangNhan(tang);
  const moi = !state.mb || state.mb.khu !== khu;
  if(city){state.cluster=null;state.ctSel=null;}
  state.mb = { khu, tang, sel: -1, hover: -1 };
  state.de = null; state.daSel = null; state.tatCa = false; state.zone = khu; state.sel = -1; state.tab = 'can'; state.consignMa = null; state.canMa = null; state.apMa = null;
  const d = mbDung();
  if (d) { if (mbTex.khu !== d.anh) { mbTex.anh = mbTex.img = null; } napAnhMB(d); veNhanMB(); if (maMB) { state.mb.sel = d.can.findIndex(c => c.toa + c.so === maMB); if (state.mb.sel >= 0) state.cuon = 'theCan'; } }
  const b = hopDeBeacon(), h = caoMB(tang);
  if (b && maMB && state.mb.sel >= 0) bayToiCan();
  else if (b && moi) fly({ tx: b.x, ty: W(b.y) - 8, tz: h, dist: mbNha() ? Math.max(b.w, b.h) * (innerWidth < 860 ? 2 : 1.4) : innerWidth < 860 ? 150 : 118, pitch: mbNha() ? .95 : 1.12, yaw: T.yaw });
  else if (b) fly({ ...T, tz: h });
  refreshStates(); capNhatTrangThaiMB(); render();
}
// Tâm một căn trên mặt bằng đang mở → toạ độ sa bàn (x, y ảnh) để bay tới và cắm ghim
function tamCanMB(i) {
  const d = mbDung(), b = hopDeBeacon(); if (!d || !b || !d.can[i]) return null;
  const xs = d.can[i].poly.map(q => q[0]), ys = d.can[i].poly.map(q => q[1]);
  return uvSaBan(b, (Math.min(...xs) + Math.max(...xs)) / 2 / d.rong, (Math.min(...ys) + Math.max(...ys)) / 2 / d.cao);
}
// Bay tới đúng căn đang chọn (tra mã, rổ giá, ô đèn): căn nằm giữa khung nhìn, không chỉ tới tâm toà
function bayToiCan() {
  if (!state.mb || state.mb.sel < 0) return;
  const t = tamCanMB(state.mb.sel); if (!t) return;
  fly({ tx: t[0], ty: W(t[1]), tz: mbNha() ? 4 : caoTang(state.mb.tang), dist: innerWidth < 860 ? 105 : 92, pitch: mbNha() ? .62 : 1.05, yaw: T.yaw });
}
function dongMatBang() { state.mb = null; state.consignMa = null; $('#tip').hidden = true; const b = hopDeBeacon(); fly({ ...T, tz: 0 }); dirty = true; render(); }
function buocTang(d) {
  if (!state.mb) return;
  if (tangCuaKhu()) { const ds = dsTang(), t = ds[ds.indexOf(state.mb.tang) + d]; if (t) moMatBang(t); return; }
  const i = TANG_BEACON.indexOf(state.mb.tang), j = DA ? Math.max(DA.dsTang[0], Math.min(DA.dsTang[1] - 1, i + d)) : Math.max(2, Math.min(dsTang().length + 1, i + d));
  if (j !== i) moMatBang(TANG_BEACON[j]);
}
function chonCanMB(k, touch = false) {
  if (!state.mb) return;
  state.mb.sel = k; state.tab = 'can'; state.keepScroll = false; state.cuon = k >= 0 ? 'theCan' : null; capNhatTrangThaiMB(); if (mbNha()) refreshStates(); render(); syncHash();
  if (touch) {
    const point = tamCanMB(k);
    if (point) fly({tx:point[0], ty:W(point[1]), tz:caoMB(state.mb.tang)+.08,
      dist:Math.min(C.dist, 80), pitch:Math.max(C.pitch,.65)});
    return;
  }
  if (innerWidth < 860) { const p = $('#panel'); if (p) p.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
}
function veThanhMB() {
  let el = $('#mbBar');
  const vt = vtBat() && !(VTB.moSan && vtNha());   // chọn lô mở sẵn: không cần thanh trạng thái
  if (!state.mb && !state.de && !vt) { if (el) el.hidden = true; return; }
  if (!el) { el = document.createElement('div'); el.id = 'mbBar'; el.className = 'mbbar'; $('#stage').append(el); }
  el.hidden = false;
  if (vt) {   // bóc tầng dự án trong vùng: cùng thanh với Nam Mekong
    el.innerHTML = `<span class="dot"></span><span><span class="pre">${esc(VTB.d.ten)} · </span><b>${VTB.lo ? 'Chọn lô' : 'Tầng ' + esc(vtTenTang(state.vt.tang))}</b></span>
    ${VTB.lo ? '' : '<button type="button" data-vtbuoc="-1" aria-label="Xuống một tầng">−</button><button type="button" data-vtbuoc="1" aria-label="Lên một tầng">+</button>'}
    <button type="button" class="dong" data-vtdong="1">Hiện đủ ✕</button>`;
    return;
  }
  if (state.de) {
    el.innerHTML = `<span class="dot"></span><span><span class="pre">Khối đế · </span><b>${DE[state.de].ten}</b></span>
    <button type="button" data-detang="1" aria-label="Tầng 1">−</button><button type="button" data-detang="2" aria-label="Tầng 2">+</button>
    <button type="button" class="dong" data-dedong="1">Hiện đủ ✕</button>`;
    return;
  }
  if (mbNha()) { el.innerHTML = `<span class="dot"></span><span><b>${esc(TEN_KHU[state.mb.khu])}</b></span>
    <button type="button" class="dong" data-mbdong="1">Đóng ✕</button>`; return; }
  el.innerHTML = `<span class="dot"></span><span><span class="pre">${TEN_KHU[state.mb.khu]} · </span><b>Tầng ${esc(state.mb.tang)}</b></span>
    <button type="button" data-mbbuoc="-1" aria-label="Xuống một tầng">−</button><button type="button" data-mbbuoc="1" aria-label="Lên một tầng">+</button>
    <button type="button" class="dong" data-mbdong="1">Hiện đủ ✕</button>`;
}
/* ---------- rổ hàng sống (Google Sheets giỏ hàng chung qua /api/ro-hang) ----------
   Dự án khai SB_DA.roHang: mở trang và bấm "Cập nhật" thì đọc lại tình trạng, giá từng căn; đọc không được thì giữ rổ lưu sẵn. */
let RO = null;
function apRoHang(d) {
  if (!CAN) return;
  if (!CAN.goc) CAN.goc = Object.fromEntries(CAN.can.map(c => [c.ma, [c.tinhTrang, c.gia]]));
  const vk = (chinhSach(CAN.can[0] && CAN.can[0].phanKhu) || { vatKpbt: 1.12 }).vatKpbt;
  for (const c of CAN.can) {
    const r = d.can[c.ma];
    if (r) { c.tinhTrang = r.tt === 'trong' ? 'trong' : r.tt === 'lock' ? 'coc' : 'daban'; if (r.gia) c.gia = Math.round(r.gia * vk); }
    else { c.tinhTrang = null; c.gia = null; }   // không còn trong giỏ hàng chung
  }
}
async function napRoHang(moi) {
  if (!DA || !DA.roHang || !CAN) return false;
  RO = { ...(RO || {}), dang: true }; if (moi) render();
  try {
    const ac = new AbortController(), hen = setTimeout(() => ac.abort(), moi ? 15000 : 6000);
    const d = await fetch(DA.roHang + (moi ? '&moi=1' : ''), { cache: 'no-store', signal: ac.signal }).then(r => r.json()); clearTimeout(hen);
    if (!d.ok) throw Error(d.loi || 'không đọc được');
    apRoHang(d); RO = { luc: d.luc, tieuDe: d.tieuDe, dem: d.dem, ok: true };
    return true;
  } catch (e) { RO = { ...(RO || {}), dang: false, loi: true }; return false; }
  finally { if (RO) RO.dang = false; }
}
// Dựng lại ô đèn sau khi rổ đổi
function dungLaiKhoi() {
  TOWERS = dungThap(); if (gl) { nInst = U.length + TOWERS.length; datThucDia(); datViTri(VT.t); uploadStatic(); refreshStates(); dungLuoiBao(); }
  buildLabels(); if (state.mb) capNhatTrangThaiMB(); render();
}
function roHangHtml() {
  if (!DA || !DA.roHang) return '';
  const tg = RO && RO.luc ? new Date(RO.luc).toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh', hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit' }) : null;
  const txt = RO && RO.dang ? 'Đang đọc giỏ hàng chung…' : RO && RO.ok ? `Giỏ hàng chung · cập nhật ${tg} · còn ${RO.dem.trong} căn` : `Rổ hàng ngày ${CAN && CAN.capNhat ? ngayVN(CAN.capNhat) : '—'}${RO && RO.loi ? ' (chưa đọc được giỏ hàng mới)' : ''}`;
  return `<div class="rohang"><span class="small">${esc(txt)}</span><button type="button" class="btn" data-rohang="1"${RO && RO.dang ? ' disabled' : ''}>↻ Cập nhật</button></div>`;
}
/* ---------- thẻ căn: layout chính thức, giá cuối theo phương thức thanh toán, phiếu tính giá, cân đối tài chính ---------- */
// Chính sách bán hàng (chinh-sach.json) và bộ tính (ban-tinh.js) dùng chung cho mọi phân khu có quỹ căn.
// Layout căn lấy từ trang layout chính thức trong hồ sơ tư vấn (layout.json), không cắt từ mặt bằng tầng.
const BT = window.BanTinh;
const ngayVN = (s) => s ? s.slice(8, 10) + '/' + s.slice(5, 7) + '/' + s.slice(0, 4) : '—';
const thangVN = (s) => s ? s.slice(5, 7) + '/' + s.slice(0, 4) : '—';
const trieu = (n) => (n / 1e6).toLocaleString('vi-VN', { maximumFractionDigits: 1 }) + ' triệu';
const ptVN = (x, d = 1) => (x * 100).toLocaleString('vi-VN', { maximumFractionDigits: d }) + '%';
const m2 = (x) => x == null ? '—' : String(x).replace('.', ',') + ' m²';
const ty = (n) => n ? (n / 1e9).toFixed(2).replace('.', ',') : '—';
const TEN_KHU_DU = { ...TEN_KHU };
const chinhSach = (khu) => (CS && CS.khu && CS.khu[khu]) || null;
function canQuyMa(ma) { return CAN && CAN.can.find(x => x.ma === ma); }
function canTuQuy(k) {
  const mb = laKhuNha(k.phanKhu) ? mbViTri(k.phanKhu, k.toa, k.can, k.tang) : -1;
  return { ma: k.ma, mau: mb >= 0 ? mbCua(k.phanKhu, k.tang).can[mb].mau : undefined, khu: k.phanKhu, cs: k.khuCs || k.phanKhu, toa: k.toa, tang: tangNhan(k.tang), so: k.can, loai: k.loai, thongThuy: k.thongThuy, timTuong: k.timTuong, k, ptDuoc: k.pt, khongVat: k.khongVat, mbIdx: mbViTri(k.phanKhu, k.toa, k.can, k.tang) };
}
function mbViTri(khu, toa, so, tang) { const d = mbCua(khu, tang); return d ? d.can.findIndex(c => c.toa === toa && c.so === so) : -1; }
function canTuMB(khu, i, tang) {
  const c = mbCua(khu, tang).can[i], ma = maDayDu(c, tang), k = canQuyMa(ma);
  return { ma, khu, toa: c.toa, tang: tangNhan(tang), so: c.so, loai: k ? k.loai : c.loai, thongThuy: k ? k.thongThuy : null, timTuong: k ? k.timTuong : null, k, mau: c.mau, ptDuoc: k && k.pt, khongVat: k ? k.khongVat : undefined, mbIdx: i };
}
// Tìm căn theo mã: trước tiên trong quỹ đại lý, sau đó trên mặt bằng đã số hoá (mã = toà + tầng + số căn).
// Mã căn Nam Mekong: G1.12.CH05 (toà · tầng · căn). Nhận cả cách gõ G1-12-CH05, g1 12 5, G112CH05.
function timCan(ma) {
  if (DA) {
    // mã theo bảng hàng dự án; nhận cách gõ không dấu chấm, gạch, khoảng trắng
    const g = (x) => String(x || '').toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/(^|[A-Z])0+(?=\d)/g, '$1');
    const q = g(ma); if (!q || !CAN) return null;
    const k = CAN.can.find(c => g(c.ma) === q); if (k) return canTuQuy(k);
    if (DA.nhaMau && MB) for (const x of DA.khu) if (x.nha) { const d = mbCua(x.key, '1'), i = d ? d.can.findIndex(c => g(maDayDu(c, '1')) === q) : -1; if (i >= 0) return canTuMB(x.key, i, '1'); }   // lô ngoài giỏ hàng vẫn chọn để hỏi được
    return null;
  }
  const m = String(ma || '').trim().toUpperCase().replace(/\s+/g, ' ').match(/^(G[12])[\s.\-]*(\d{1,2}A?)[\s.\-]*(?:CH)?[\s.\-]*(\d{1,2})$/);
  if (!m) return null;
  const k = canQuyMa(`${m[1]}.${tangNhan(m[2])}.CH${m[3].padStart(2, '0')}`);
  return k ? canTuQuy(k) : null;
}
// Layout: đúng trục in trên bản vẽ thì dùng layout chính thức của trục đó; không thì layout cùng loại có diện tích gần nhất.
function layoutCua(o) {
  const ds = LAYOUT && LAYOUT.khu && LAYOUT.khu[o.khu]; if (!ds) return null;
  const mau = o.k && o.k.mau && ds.find(l => l.mau && l.mau.includes(o.k.mau));   // dự án ghi mẫu căn theo từng căn
  if (mau) return { l: mau, dung: true };
  const dung = ds.find(l => l.truc && l.truc.includes(o.toa + '-' + o.so));
  if (dung) return { l: dung, dung: true };
  if (laKhuNha(o.khu)) { const m = o.mau && ds.find(l => l.mau && l.mau.includes(o.mau)); return m ? { l: m, dung: true } : null; }   // lô ngoài giỏ: đúng mẫu nhà trên mặt bằng, không mượn mẫu khác
  if (o.k && o.k.khongMau) return null;   // căn chưa có bản vẽ riêng: không mượn hình căn khác (từ 2.156.0)
  const nl = BT.nhomLoai(o.loai), cung = ds.filter(l => BT.nhomLoai(l.loai) === nl);
  if (!cung.length) return null;
  const f = o.timTuong && cung.every(l => l.timTuong) ? 'timTuong' : 'thongThuy';
  return { l: cung.slice().sort((a, b) => Math.abs(a[f] - (o[f] || 0)) - Math.abs(b[f] - (o[f] || 0)))[0], dung: false };
}
function soDoViTri(o) {
  const d = mbCua(o.khu, o.tang), idx = o.mbIdx; if (!d || idx < 0) return '';
  const fs = Math.round(d.rong / 24);
  return `<svg class="keyplan" viewBox="0 0 ${d.rong} ${d.cao}" role="img" aria-label="Vị trí căn trên mặt bằng tầng ${esc(o.tang)}">
    ${d.can.map((c, i) => `<polygon points="${c.poly.map(p => p[0] + ',' + p[1]).join(' ')}"${i === idx ? ' class="on"' : ''}/>`).join('')}
    <text x="${fs}" y="${fs * 1.4}" font-size="${fs}">${esc(o.toa)}${laKhuNha(o.khu) ? '' : ' · T' + esc(o.tang)}</text></svg>`;
}
const btOpt = () => ({ ngayKy: state.bt.ngayKy || BT.homNay(), tyLeVay: state.bt.tyLeVay, laiSau: state.bt.laiSau, namVay: state.bt.namVay });
function phieuCan(o, p, opt = btOpt()) {
  const pol = chinhSach(o.cs || o.khu); if (!pol || !o.k || !o.k.gia || !p) return null;
  return BT.phieu(o.k.gia, o.loai, pol, p, { ...opt, khongVat: o.khongVat, dienTich: o.thongThuy });
}
// Giá cuối mọi phương thức còn hiệu lực của một căn (dùng ở thẻ căn, rổ giá, phiếu tham vấn)
function giaCuoi(o, opt = btOpt()) {
  const pol = chinhSach(o.cs || o.khu); if (!pol || !o.k || !o.k.gia) return [];
  const op = { ...opt, khongVat: o.khongVat, dienTich: o.thongThuy };   // nhà phố: tiền sử dụng đất không chịu VAT
  return BT.ptttHieuLuc(pol, opt.ngayKy).filter(p => !o.ptDuoc || o.ptDuoc.includes(p.id)).map(p => ({ p, ph: BT.phieu(o.k.gia, o.loai, pol, p, op) }));
}
function goiBanTinh(o, ph) {
  const v = ph.canDoi.vay; if (!v) return '';
  const pol = chinhSach(o.cs || o.khu);
  const p = { v: 1, src: { project: PROJECT + ' · ' + (TEN_KHU_DU[o.khu] || o.khu), unit: o.ma, method: 'Vay hỗ trợ lãi suất · ' + pol.ma },
    f: { limit: v.L, start: v.ngayGiaiNgan, months: Math.round(v.namVay * 12), method: 'emi', promo: 7, promoMonths: 12, floating: v.laiNam, grace: v.htlsThang, basis: 'monthly', due: 'anniv', repay: 'recast', rateMode: 'period', price: ph.gia.T, htls: v.htlsThang, htlsPct: 100 },
    tranches: [{ date: v.ngayGiaiNgan, amount: v.L }] };
  return '/ban-tinh-tai-chinh/#nhan=' + btoa(unescape(encodeURIComponent(JSON.stringify(p)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
function ttBadge(o) {
  const t = o.k && o.k.tinhTrang;
  return t === 'trong' ? `<span class="tt trong">${DA && DA.nhanThe && DA.nhanThe.trong ? esc(DA.nhanThe.trong) : 'Còn trống'}</span>` : t === 'coc' ? `<span class="tt coc">${DA && DA.roHang ? 'Đang lock' : 'Đã cọc'}</span>` : t === 'daban' ? '<span class="tt ban">Đã bán</span>' : '';
}
function canCard(o) {
  const lay = layoutCua(o), pol = chinhSach(o.cs || o.khu), chon = inCart('can:' + o.ma);
  const NT = nhanTheKhu(o.khu);   // nhãn thẻ căn của dự án thấp tầng; phân khu có thể khai riêng
  let h = `<div class="card cancard" id="theCan"><p class="mute small">${esc(TEN_KHU_DU[o.khu] || o.khu)} · ${NT.vitri ? esc(NT.vitri.replace('{so}', o.so)) : `tầng ${esc(o.tang)} · căn ${esc(o.so)}`}</p>
    <h3>${esc(o.ma)} · ${esc(tenLoai(o.loai))}</h3>${ttBadge(o) ? `<p>${ttBadge(o)}</p>` : ''}`;
  if (lay) {
    const l = lay.l;
    h += `<figure class="lay"><img src="${esc(l.anh)}" width="${l.w}" height="${l.h}" alt="Layout căn ${esc(l.ten)}, bản vẽ chủ đầu tư" data-zoom="${esc(l.anh)}" loading="lazy">
      ${o.mbIdx >= 0 ? `<div class="vitri"><b>${NT.vitriTren || 'Vị trí trên tầng'}</b>${soDoViTri(o)}<button type="button" class="lk" data-xem3d="1">Xem căn trên sa bàn 3D ↑</button></div>` : ''}
      <figcaption><b>Layout căn ${esc(l.ten)}</b> <span class="mute">· chạm để phóng to</span></figcaption></figure>`;
  }
  h += `<table class="kv"><tbody>
      ${o.mau && laKhuNha(o.khu) ? `<tr><td>Mẫu nhà</td><td class="r">${esc(o.mau)}</td></tr>` : ''}${laKhuNha(o.khu) && !o.thongThuy ? '' : `
      <tr><td>${NT.dt1 || 'Thông thủy'}</td><td class="r">${m2(o.thongThuy)}</td></tr>
      <tr><td>${NT.dt2 || 'Tim tường'}</td><td class="r">${m2(o.timTuong)}</td></tr>`}
      ${o.k && o.k.huong ? `<tr><td>Hướng</td><td class="r">${esc(o.k.huong)}</td></tr>` : ''}
      <tr><td>${NT.gia || 'Giá từ (gồm VAT, KPBT)'}</td><td class="r"><b>${o.k && o.k.gia ? soVN(o.k.gia) : NT.chuaGia || 'Liên hệ'}</b></td></tr>
    </tbody></table>${o.k && o.k.gia ? '' : roCua(o).map(r => `<p class="note small">Rổ ngày ${ngayVN(CAN.roNgay)} có <b>${esc(r.ma)}</b> cùng vị trí này (${esc(r.tangTxt)}): <b>${tien(r.giaVat)}</b> gồm VAT. <a href="${esc(CAN.roBanTinh)}?can=${encodeURIComponent(r.ma)}" target="_top">Tính phương thức thanh toán →</a></p>`).join('')}`;
  h += ptttHtml(o, pol);
  h += `<div class="row"><button class="btn ${chon ? '' : 'primary'}" data-chon="${esc(o.ma)}">${chon ? '✓ Đã chọn để tham vấn · bỏ chọn' : 'Chọn căn này để tham vấn'}</button></div>
    <p class="mute small">Chủ căn này muốn bán hoặc cho thuê? <button class="lk" data-mbky="${esc(o.ma)}">Ký gửi căn</button></p></div>`;
  return h;
}
// Chỉ mô phỏng trong phiếu của căn đang xem, không sửa rổ hàng.
let maXuan2027 = null;
// Dự án không có chính sách bán hàng (chinh-sach.json > khu trống): không nhắc giá theo phương thức.
const coCS = () => !CS || !!Object.keys(CS.khu || {}).length;
function ptttHtml(o, pol) {
  if (!o.k || !o.k.gia) return `<h4 class="pt-h">Giá cuối theo phương thức thanh toán</h4><div class="note small">Căn ${esc(o.ma)} ${nhanTheKhu(o.khu).chuaMo ? esc(nhanTheKhu(o.khu).chuaMo) : 'chưa có trong bảng giá theo trục'}. Chọn căn để tham vấn, tư vấn sẽ báo giá và gửi bản tính đúng căn này.</div>${khuCfg(o.khu)?.banTinh ? `<p><a class="btn block" href="${esc(khuCfg(o.khu).banTinh)}?can=${encodeURIComponent(o.ma)}" target="_top">Mở bản tính ${esc(o.ma)} →</a></p>` : ''}${DA && DA.tinhTay ? `<p><a class="btn block" href="${esc(DA.tinhTay)}&can=${encodeURIComponent(o.ma)}${o.k && DA.tinhLoai && DA.tinhLoai[o.k.mau] ? '&loai=' + DA.tinhLoai[o.k.mau] : ''}" target="_top">Nhập giá, tính lịch thanh toán căn ${esc(o.ma)} →</a></p>` : ''}`;   // tinhTay (từ 2.94.0): dự án chưa có giá, mở bảng tính nhập giá tay
  if (!pol) return DA && DA.banTinh && coCS() === false ? `<p><a class="btn block" href="${esc(DA.banTinh)}?can=${encodeURIComponent(o.ma)}" target="_top">Ước tính vốn và khoản vay căn ${esc(o.ma)} →</a></p>` : '';
  const opt = btOpt(), ds = giaCuoi(o, opt);
  const extra = pol.xuan2027, active = extra && maXuan2027 === o.ma;
  if (active) for (const row of ds) {
    row.p = { ...row.p, ck: [...(row.p.ck || []), extra] };
    row.ph = phieuCan(o, row.p, opt);
  }
  const vay = ds.find(x => x.p.id === 'vay');
  let h = `<h4 class="pt-h">Giá cuối theo phương thức thanh toán</h4><p class="mute small">Chạm một phương thức để mở phiếu tính giá và cân đối tài chính.</p>
  ${extra ? `<label class="check"><input type="checkbox" data-bt="xuan2027" value="${esc(o.ma)}" ${active?'checked':''}><span>Ưu đãi Xuân 2027 · thêm ${ptVN(extra.tyLe,0)}</span></label>
  <p class="mute small">Mô phỏng trên giá còn lại sau các ưu đãi khác, chỉ cho phiếu này. Rổ hàng giữ giá gốc theo phương thức. Cần xác nhận điều kiện áp dụng.</p>` : ''}<div class="pttts">`;
  for (const { p, ph } of ds) {
    const mo = state.pttt === p.id, cd = ph.canDoi, g = ph.gia;
    let y = '';
    if (p.tom) y = p.tom;
    else if (p.id === 'vay' && cd.vay) y = `Vốn tự có ${tien(cd.tuCo)} · ngân hàng ${tien(cd.vay.L)} · chủ đầu tư hỗ trợ lãi đến ${thangVN(cd.vay.htlsDen)}, sau đó khoảng ${trieu(cd.vay.traThang)}/tháng`;
    else if (p.id === 'khong-vay') y = `12 tháng đầu đóng ${tien(cd.trong12Thang)} · giãn đến khi bàn giao, nhận sổ`;
    else y = `Chiết khấu ${ptVN(g.tongCk / g.P0)} · đóng đủ ${ptVN(p.mucSom, 0)} trong 30 ngày từ ký HĐMB`;
    const ss = p.id === 'khong-vay' && vay && vay.ph.gia.T > g.T ? `<span class="tk">Rẻ hơn vay ${tien(vay.ph.gia.T - g.T)}</span>` : '';
    h += `<button type="button" class="pt" data-pttt="${esc(p.id)}" aria-expanded="${mo}"><span class="pt-t"><b>${esc(p.ten)}</b><span>${esc(p.phu || '')}</span></span><span class="pt-g"><b>${tien(g.T)}</b>${ss}</span><span class="pt-y">${y}</span></button>`;
    if (mo) h += phieuHtml(o, pol, p, ph);
  }
  h += `</div><p class="mute small">${esc(pol.ghiGia || 'Giá từ theo đơn giá thấp nhất của trục căn; tư vấn xác nhận giá đúng căn.')}</p>`;
  return h;
}
function phieuHtml(o, pol, p, ph) {
  const g = ph.gia, td = ph.tienDo, cd = ph.canDoi, opt = btOpt();
  // Bảng 3 cột cho vừa khung hẹp: thời điểm áp dụng và mức chiết khấu ghi dòng nhỏ dưới nội dung.
  const dong = (stt, ten, phu, c, cls = '') => `<tr${cls ? ` class="${cls}"` : ''}><td class="c">${stt}</td><td>${ten}${phu ? `<small>${phu}</small>` : ''}</td><td class="r">${c}</td></tr>`;
  let ck = '';
  g.ck.forEach(c => { ck += dong('', esc(c.ten), `áp dụng tại ${esc(c.luc)} · ${c.tyLe == null ? 'số tiền cố định' : 'mức ' + ptVN(c.tyLe)}`, '−' + soVN(c.so), 'ck'); });
  if (!g.ck.length && !g.TT) ck = dong('', 'Chiết khấu', 'phương thức này không có chiết khấu', '0', 'ck');
  const nnRow = td.rows.find(r => r.moc === 'nhanNha');
  const thieu = nnRow ? Math.max(0, Math.round(.7 * (g.P + g.V) - nnRow.luyKe)) : 0;
  const ten = pol.tieuDe || `${PROJECT.toUpperCase()} · ${(TEN_KHU_DU[o.khu] || o.khu).toUpperCase()}`;
  // nhãn dòng theo loại sản phẩm (chinh-sach.json > nhan); mặc định theo căn hộ
  const N = { toa: 'Toà', tang: 'Tầng', can: 'Căn', loai: 'Loại hình căn hộ', dt: 'Diện tích thông thủy', ny: 'Tổng giá bán (đã gồm VAT &amp; KPBT) trước chiết khấu', nyPhu: 'giá từ của trục căn', p0: 'Tổng giá bán (chưa gồm VAT &amp; KPBT) trước chiết khấu', p0Phu: (DA && DA.dtGia ? DA.dtGia : 'diện tích thông thủy') + ' × đơn giá', p: 'Tổng giá bán (chưa gồm VAT &amp; KPBT) sau chiết khấu', vatPhu: '10% giá sau chiết khấu', ma: 'Mã căn hộ', tPhu: 'giá sau chiết khấu, đã gồm VAT &amp; KPBT', ...(pol.nhan || {}) };
  let h = `<div class="phieu" id="phieu">
    <div class="ph-dau"><b>${esc(ten)}</b><span>PHIẾU TÍNH GIÁ (tạm tính)</span><em>${esc(pol.ma)} · ${esc(p.ten)}${p.phu ? ' · ' + esc(p.phu) : ''}</em></div>
    <h5>THÔNG TIN GIÁ &amp; CHÍNH SÁCH</h5>
    <table class="ph-t"><colgroup><col class="stt"><col><col class="so"></colgroup><thead><tr><th class="c">STT</th><th>Nội dung</th><th class="r">Giá trị (đ)</th></tr></thead><tbody>
      ${dong(1, N.toa, '', esc(o.toa))}${N.tang ? dong(2, N.tang, '', esc(o.tang)) : ''}${dong(N.tang ? 3 : 2, N.can, '', esc(o.so))}${dong(N.tang ? 4 : 3, N.ma, '', '<b>' + esc(o.ma) + '</b>')}
      ${dong(N.tang ? 5 : 4, N.loai, '', esc(tenLoai(o.loai)))}${dong(N.tang ? 6 : 5, N.dt, '', m2(o.thongThuy))}
      ${pol.vatKpbt === 1 ? '' : dong(7, N.ny, N.nyPhu, soVN(g.niemYet))}
      ${dong(N.tang ? (pol.vatKpbt === 1 ? 7 : 8) : 6, N.p0, p.heSoGia || p.giaGoi ? esc(p.heSoTen || 'giá riêng của phương thức') : N.p0Phu, soVN(g.P0))}
      ${ck}
      ${dong(N.tang ? 9 : 7, N.p, '', soVN(g.P), 'b')}
      ${pol.vat === 0 ? '' : dong('', 'Thuế VAT (tạm tính)', N.vatPhu, soVN(g.V))}${pol.kpbt || pol.kpbtCo || pol.kpbtM2 ? dong('', 'Kinh phí bảo trì' + (pol.kpbtCo ? '' : ' (tạm tính)'), N.kpbtPhu || (pol.kpbtM2 ? soVN(pol.kpbtM2) + ' đ/m² thông thủy' : '2% giá sau chiết khấu'), soVN(g.K)) : ''}
      ${g.TT ? dong('', esc(p.ckThanhToanTen || 'Chiết khấu trừ vào tiền thanh toán'), 'mức ' + ptVN(p.ckThanhToan) + ' trên giá chưa VAT, giá hợp đồng không đổi', '−' + soVN(g.TT), 'ck') : ''}
      ${dong(N.tang ? 10 : 8, 'Tổng giá trị khách hàng phải thanh toán', N.tPhu, soVN(g.T), 'tong')}
    </tbody></table>
    <h5>TIẾN ĐỘ THANH TOÁN</h5>
    <div class="ph-in">
      <label>Ngày ký TTĐC<input type="date" data-bt="ngayKy" value="${esc(opt.ngayKy)}" min="2026-01-01" max="2030-12-31"></label>
      ${p.tienDo === 'vay' ? `<label>Tỷ lệ vay<select data-bt="tyLeVay">${[.5, .4, .3].map(v => `<option value="${v}"${Math.abs(v - (opt.tyLeVay ?? .5)) < 1e-6 ? ' selected' : ''}>${v * 100}% giá trị gồm VAT</option>`).join('')}</select></label>` : ''}
    </div>
    <p class="ph-moc">Ký HĐMB dự kiến <b>${ngayVN(td.hdmb)}</b> · bàn giao dự kiến <b>${thangVN(td.banGiao || pol.banGiao)}</b></p>
    <table class="ph-t td"><colgroup><col class="stt"><col><col class="pt"><col class="so"></colgroup><thead><tr><th class="c">STT</th><th>Tiến độ thanh toán · ngày</th><th class="c">%</th><th class="r">Số tiền (đ)</th></tr></thead><tbody>
      ${td.rows.map(r => r.moc
        ? `<tr class="moc"><td class="c">◆</td><td>${esc(r.ten)}<span class="ng">${ngayVN(r.ngay)}</span><small>${esc(r.ghi || '')}${r.moc === 'nhanNha' ? ` · đến mốc này đã đóng ${ptVN(Math.min(1, r.luyKePt), 0)}` : ''}</small></td><td></td><td></td></tr>`
        : `<tr${r.nguon === 'nh' ? ' class="nh"' : r.kyQuy ? ' class="kq"' : ''}><td class="c">${r.lan ?? ''}</td><td>${esc(r.ten)}<span class="ng">${r.ngayTxt ? esc(r.ngayTxt) : ngayVN(r.ngay)}</span>${r.ghi || r.phan ? `<small>${esc([r.phan, r.ghi].filter(Boolean).join(' · '))}</small>` : ''}</td><td class="c">${r.pt != null ? ptVN(r.pt, 1) : ''}</td><td class="r">${soVN(r.so)}</td></tr>`).join('')}
      <tr class="tong"><td></td><td>TỔNG GIÁ TRỊ THANH TOÁN</td><td></td><td class="r">${soVN(td.tong)}</td></tr>
    </tbody></table>
    ${thieu > 0 && p.tienDo !== 'vay' ? `<p class="ph-luu">Ký ngày ${ngayVN(opt.ngayKy)} thì đến ${ngayVN(td.nhanNha)} mới đóng ${ptVN(nnRow.luyKePt, 0)}. Muốn nhận nhà đúng mốc, đóng trước thêm khoảng <b>${soVN(Math.ceil(thieu / 1e6) * 1e6)}</b>; khoản đóng trước hạn được chủ đầu tư trả lãi 8%/năm.</p>` : ''}
    <h5>CÂN ĐỐI TÀI CHÍNH</h5>
    <table class="ph-t kv2"><tbody>
      <tr><td>Vốn tự có cần chuẩn bị</td><td class="r"><b>${soVN(cd.tuCo)}</b></td></tr>
      ${cd.vay ? `<tr><td>Ngân hàng cho vay (giải ngân ${cd.vay.soLan > 1 ? 'từ ' : ''}${ngayVN(cd.vay.ngayGiaiNgan)})</td><td class="r">${soVN(cd.vay.L)}</td></tr>` : ''}
      <tr><td>Phải đóng trong 12 tháng đầu</td><td class="r">${soVN(cd.trong12Thang)}</td></tr>
      <tr><td>Đóng đến khi bàn giao (${thangVN(td.nhanNha)})</td><td class="r">${soVN(cd.tuCoNhanNha)}</td></tr>
    </tbody></table>`;
  if (cd.vay) {
    const v = cd.vay;
    h += `<div class="ph-in">
      <label>Lãi suất sau hỗ trợ (%/năm)<input type="number" data-bt="laiSau" value="${v.laiNam}" min="0" max="25" step="0.1" inputmode="decimal"></label>
      <label>Thời hạn vay<select data-bt="namVay">${[10, 15, 20, 25, 30, 35].map(n => `<option value="${n}"${n === v.namVay ? ' selected' : ''}>${n} năm</option>`).join('')}</select></label></div>
    <ul class="ph-vay">
      ${v.htlsThang > 0 ? `<li><b>${v.htlsThang} tháng đầu</b> (đến ${thangVN(v.htlsDen)}): chủ đầu tư hỗ trợ lãi, khách trả <b>0 đ/tháng</b>. Ân hạn nợ gốc và phí trả trước hạn theo quy định của ngân hàng.</li>` : ''}
      ${v.soLan > 1 ? `<li>Ngân hàng giải ngân <b>${v.soLan} lần</b> theo tiến độ, từ ${thangVN(v.ngayGiaiNgan)} đến ${thangVN(v.ngayCuoi)}; ${v.htlsThang > 0 ? (v.laiTruoc > 0 ? `lãi khách trả trước kỳ trả góp khoảng <b>${soVN(v.laiTruoc)}</b>.` : 'phần giải ngân trong thời gian hỗ trợ chưa phải trả lãi.') : `trong thời gian này khách trả lãi trên phần đã giải ngân, tổng khoảng <b>${soVN(v.laiTruoc)}</b>. Phương thức này không có hỗ trợ lãi suất.`}</li>` : ''}
      <li><b>Từ ${thangVN(v.traTu)}</b>: trả đều khoảng <b>${soVN(v.traThang)}/tháng</b> trong ${v.soKy} tháng (lãi giả định ${String(v.laiNam).replace('.', ',')}%/năm, vay ${v.namVay} năm tính từ lần giải ngân).</li>
      <li>Thu nhập nên từ khoảng <b>${trieu(v.thuNhapGoiY)}/tháng</b> để khoản trả không vượt một nửa thu nhập.</li>
      <li>Tổng lãi nếu trả đủ kỳ: ${soVN(v.tongLai)}. Tổng chi phí sở hữu (giá cuối + lãi): <b>${soVN(g.T + v.tongLai)}</b>.</li></ul>`;
  }
  const nam = cd.theoNam, cat = cd.vay ? nam.findIndex(y => y.nam > +cd.vay.traTu.slice(0, 4)) : -1;
  const hien = cat > 0 ? nam.slice(0, cat + 1) : nam;
  h += `<p class="ph-cap">Dòng tiền theo năm (tỷ đồng)</p><table class="ph-t nam"><thead><tr><th>Năm</th><th class="r">Đóng CĐT</th>${cd.vay ? '<th class="r">NH giải ngân</th><th class="r">Trả NH</th>' : ''}<th class="r">Khách chi</th></tr></thead><tbody>
      ${hien.map(y => `<tr><td>${y.nam}</td><td class="r">${ty(y.kh)}</td>${cd.vay ? `<td class="r">${y.nh ? ty(y.nh) : '—'}</td><td class="r">${y.tra ? ty(y.tra) : '—'}</td>` : ''}<td class="r"><b>${ty(y.chi)}</b></td></tr>`).join('')}
      ${cat > 0 && cat < nam.length - 1 ? `<tr><td colspan="${cd.vay ? 5 : 3}" class="mute">Các năm sau: trả ngân hàng khoảng ${tien(cd.vay.traThang * 12)}/năm đến ${thangVN(cd.vay.ketThuc)}.</td></tr>` : ''}
    </tbody></table>
    <p class="ph-ghi">Theo ${esc(pol.ma)}; cách tính theo bảng tính dự án. ${esc(pol.ghiGia || 'Giá từ theo đơn giá thấp nhất của trục căn.')} Chủ đầu tư có thể đổi chính sách; số chính xác theo phiếu tính giá chính thức khi ký. Lãi suất sau hỗ trợ là giả định. Bản minh hoạ dòng tiền, không phải báo giá.</p>
    <div class="row noprint"><button class="btn" data-inphieu="1">In hoặc lưu PDF</button>${pol.banTinh === false ? '' : `<a class="btn" href="${pol.banTinh ? pol.banTinh + '?can=' + encodeURIComponent(o.ma) + '&pt=' + encodeURIComponent(p.btPt ?? p.id) : DA ? DA.banTinh + '?can=' + encodeURIComponent(o.ma) + '&pt=' + encodeURIComponent(p.id) : `/assets/tools/nam-mekong-bang-tinh/?can=${encodeURIComponent(o.ma)}&dg=${Math.round(g.niemYet / pol.vatKpbt / o.thongThuy)}&pt=${encodeURIComponent(p.id)}`}" target="_top">Bảng tính dự án →</a>`}${cd.vay ? `<a class="btn" href="${goiBanTinh(o, ph)}" target="_top">Bản tính tài chính đầy đủ →</a>` : ''}</div>
  </div>`;
  return h;
}
function mbHtml() {
  const m = state.mb, d = mbDung(), ten = TEN_KHU[m.khu];
  const chon = `<label class="small">Tầng <select id="mbTangSel">${dsTang().map(t => `<option value="${t}"${t === m.tang ? ' selected' : ''}>Tầng ${t}</option>`).join('')}</select></label>`;
  let h = DA && DA.thapTang && (!DA.nhaMau || mbNha()) ? `<p><button class="chip" data-mbdong="1">← Hiện đủ khối</button></p><h2>${ten}</h2><p class="mute small">Mặt bằng lô theo tổng mặt bằng của chủ đầu tư.${CAN && CAN.can.some(c => c.tinhTrang === 'trong') ? ' Căn tô màu là căn đang mở bán.' : ''}</p>`
    : `<p><button class="chip" data-mbdong="1">← Hiện đủ khối</button></p><h2>${ten} · Tầng ${esc(m.tang)}</h2>${chon}`;
  if (!d) return h + `<div class="note">Tầng ${esc(m.tang)} là tầng tiện ích, không có căn hộ.</div>`;
  if (m.sel >= 0 && d.can[m.sel]) h += canCard(canTuMB(m.khu, m.sel, m.tang));
  else h += `<div class="note">Chạm vào một căn trên mặt bằng để xem layout và giá${coCS() ? ' theo từng phương thức thanh toán' : ''}.</div>`;
  const coTT = CAN && CAN.can.some(c => c.tinhTrang === 'trong' && (!DA?.nhaMau || c.phanKhu === m.khu));
  const ds = CAN ? CAN.can.filter(x => x.phanKhu === m.khu && tangNhan(x.tang) === m.tang && (!state.chiTrong || DA?.nhaMau && !coTT || x.tinhTrang === 'trong')) : [];
  h += `<h3>${nhanTheKhu(m.khu).dsCan ? esc(DA.nhaMau && laKhuNha(m.khu) && !coTT ? 'Lô có giá tham khảo' : nhanTheKhu(m.khu).dsCan) : 'Căn hộ tầng ' + esc(m.tang)}</h3>${coTT ? `<p><button type="button" class="chip" data-chitrong="1" aria-pressed="${!!state.chiTrong}">✓ ${DA && DA.nhanThe && DA.nhanThe.chiTrong ? esc(DA.nhanThe.chiTrong) : 'Chỉ căn còn trống'}</button></p>` : ''}<div class="mbds">${ds.length ? '' : '<p class="mute small">Tầng này không còn căn trống.</p>'}${ds.map(x => { const i = d.can.findIndex(c => c.toa === x.toa && c.so === x.can);
    return `<button class="chip" ${i >= 0 ? `data-mbcan="${i}"` : `data-canmo="${esc(x.ma)}"`} aria-pressed="${i >= 0 && m.sel === i}">${DA ? esc(x.ma) : esc(x.can)} · ${esc(tenLoai(x.loai))} · ${x.gia ? tien(x.gia) : 'liên hệ'}</button>`; }).join('')}</div>`;
  return h;
}

/* ---------- la bàn và kim chỉ hướng trên sa bàn ---------- */
function gocManHinh(dx, dy, rect) {           // hướng thế giới -> góc trên màn hình (độ, 0 = lên, thuận kim đồng hồ)
  if (!lastVP) return 0;
  // Chiếu vectơ hướng tại tâm màn hình (w = 0), bỏ tịnh tiến của camera.
  // Quy về pixel, kể cả khi camera đang ngắm một tầng cao hơn mặt đất.
  const m = lastVP;
  const x = (m[0] * dx + m[4] * dy) * rect.width;
  const y = (m[1] * dx + m[5] * dy) * rect.height;
  return deg(Math.atan2(x, y));
}
function veLaBan() {
  const el = $('#compass'); if (!el || !mapFrame) return;
  const rect = canvas.getBoundingClientRect();
  const gN = gocManHinh(...mapFrame.north, rect);
  $('#cRose', el).style.transform = `rotate(${gN}deg)`;
  const s = SUN, kimNang = $('#cSun', el);
  if (s && s.el > -0.833) { kimNang.style.display = ''; kimNang.style.transform = `rotate(${gocManHinh(...geo.dir(s.az), rect)}deg)`; }
  else kimNang.style.display = 'none';
}

/* ---------- nhãn nổi trên khối ---------- */
// Nhãn phân khu: Casa Villa neo ở (470, 200) trên bản vẽ rồi dời theo độ dời trung bình của các căn;
// nhãn tháp đặt ở trọng tâm các khối tháp cùng phân khu, nên luôn đi theo khối khi đổi nền.
const NHAN_GOC = DA ? Object.fromEntries(DA.khu.filter(k => k.nhan).map(k => [k.key, k.nhan.slice(0, 2)])) : { g1: [453, 260], g2: [514, 285], artisan: [133, -50] };
function capNhatNhanViTri() {
  const box = $('#labels'); if (!box) return;
  let dx = 0, dy = 0; for (const u of U) { dx += u.x - u.px; dy += u.y - u.py; }
  const n = U.length || 1;
  for (const b of box.children) {
    const key = b.dataset.zone; if (!key || !NHAN_GOC[key]) continue;
    let [x, y] = NHAN_GOC[key];
    if (key === 'casa') { x += dx / n; y += dy / n; }
    else if (key === 'artisan') [x, y] = apTam();
    else { const t = TOWERS.filter(o => o.zone === key); if (t.length) { x = t.reduce((s, o) => s + o.x, 0) / t.length; y = t.reduce((s, o) => s + o.y, 0) / t.length; } }
    const z = b.dataset.p ? b.dataset.p.split(',')[2] : 14;
    b.dataset.p = [x, W(y), z].join(',');
  }
}
function buildLabels() {
  const box = $('#labels'); box.innerHTML = '<span class="lbl pin" id="pin" hidden></span>';
  const defs = VUNG ? [] : DA ? DA.khu.filter(k => k.nhan).map(k => [k.key, k.ten, ...k.nhan]) : [['g1', 'Toà G1', 453, 260, 122], ['g2', 'Toà G2', 514, 285, 122]];
  if (ART) { const [ax, ay] = apTam(); defs.push(['artisan', 'Artisan Park', ax, ay, 34]); }
  const nhanCT = () => { if (CT) CT.congTrinh.forEach(c => defs.push(['ct:' + c.id, c.nhan || c.ten, c.tam[0], c.tam[1], c.cao + 6])); };
  if (!sharedRegion && !VUNG?.gonNhan) nhanCT();
  if (DAN) DAN.duAn.forEach(d => defs.push(['da:' + d.id, d.nhan || d.ten.replace(/^Sycamore · |^Midori Park |^The Metropole · /, ''), d.tam[0], d.tam[1], (d.loai === 'thap' ? daCao(Math.max(...d.tang)) : 14) + 6]));
  if (sharedRegion || VUNG?.gonNhan) nhanCT();   // nhãn dự án giữ chỗ trước, công trình công cộng lấp chỗ trống
  if(city && METRO?.vongXoay)defs.unshift(['ga:Ga S1','Ga S1 · Vòng xoay WTC',...METRO.vongXoay.tam,41]);
  if(city)for(const [id,[name,x,y]] of Object.entries(areas))defs.unshift(['cum:'+id,name,x,y,80]);
  const lead = $('#leaders'); if (lead) lead.innerHTML = '';
  if (METRO) METRO.ga.filter(g=>!city||g.loai!=='trung-tam').forEach(g => defs.push(['ga:' + g.ten, g.ten + (g.loai === 'trung-tam' ? ' · Metro số 1' : ''), g.tam[0], g.tam[1], g.loai === 'trung-tam' ? 40 : 26]));
  defs.forEach(([key, text, x, y, z]) => {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'lbl' + (/^(ga|ct|da|cum):/.test(key) ? ' ga' : ''); b.dataset.zone = key; b.dataset.p = [x, W(y), z].join(',');
    b.innerHTML = `<span>${esc(text)}</span><span class="pr"></span>`;
    b.onclick = () => key.startsWith('cum:') ? cityArea(key.slice(4)) : key.startsWith('ga:') ? moMetro(key.slice(3)) : key.startsWith('ct:') ? moCongTrinh(key.slice(3)) : key.startsWith('da:') ? moDuAn(key.slice(3)) : selectZone(key); box.append(b);
    if (lead) { const l = document.createElementNS('http://www.w3.org/2000/svg', 'line'); l.dataset.zone = key; lead.append(l); }
  });
  capNhatGiaNhan(); if (U.length && U[0].px != null) capNhatNhanViTri();
}
function giaPhanKhu(key) {
  if (key === 'artisan') { const g = ART ? ART.lo.filter(l => apCon(l.q)).map(l => apGiaVAT(l.q)) : []; return g.length ? 'từ ' + (Math.min(...g) / 1e9).toLocaleString('vi-VN', { maximumFractionDigits: 2 }) + ' tỷ' : null; }
  const g = CAN ? CAN.can.filter(c => c.phanKhu === key && c.gia).map(c => c.gia) : [];
  return g.length ? 'từ ' + (Math.min(...g) / 1e9).toLocaleString('vi-VN', { maximumFractionDigits: 2 }) + ' tỷ' : null;
}
function capNhatGiaNhan() {
  for (const b of $('#labels').children) {
    if (b.id === 'pin') continue;
    const pr = $('.pr', b); if (!pr) continue;
    const g = giaPhanKhu(b.dataset.zone);
    pr.textContent = g || '';
    pr.className = 'pr' + (g ? '' : ' none');
  }
}
function placeLabels() {
  const gon = sharedRegion || !!VUNG?.gonNhan, used = gon || city ? [] : null;   // gonNhan: vùng có nhiều công trình, nhãn không chồng nhau
  if (!lastVP) return;
  const w = canvas.clientWidth, h = canvas.clientHeight, m = lastVP;
  const proj = (x, y, z) => { const cw = m[3] * x + m[7] * y + m[11] * z + m[15]; return cw <= 0 ? null : [((m[0] * x + m[4] * y + m[8] * z + m[12]) / cw * .5 + .5) * w, (1 - ((m[1] * x + m[5] * y + m[9] * z + m[13]) / cw * .5 + .5)) * h]; };
  const pin = $('#pin');
  const tc = state.mb && state.mb.sel >= 0 ? tamCanMB(state.mb.sel) : null;
  if (tc) {
    // căn đang chọn trên mặt bằng: ghim mã căn luôn hiện (kể cả khi ẩn thông số) để khách thấy căn nằm đâu
    const p = proj(tc[0], W(tc[1]), mbNha() ? 15 : caoTang(state.mb.tang) + donVi(4));
    pin.hidden = !p;
    if (p) { pin.textContent = maDayDu(mbDung().can[state.mb.sel], state.mb.tang); pin.style.left = p[0] + 'px'; pin.style.top = p[1] + 'px'; }
  } else if (state.sel >= 0 && !state.hideLabels) {
    const u = U[state.sel], p = proj(u.x, W(u.y), TYPES[u.t].floors * FLOOR_H + TYPES[u.t].roof + 4);
    pin.hidden = !p;
    if (p) { pin.textContent = u.code; pin.style.left = p[0] + 'px'; pin.style.top = p[1] + 'px'; }
  } else pin.hidden = true;
  const lead = $('#leaders');
  for (const b of $('#labels').children) {
    if (b.id === 'pin') continue;
    const key = b.dataset.zone, [x, y, z] = b.dataset.p.split(',').map(Number);
    const p = proj(x, y, z);
    // nhìn xa trên 4–5 km thì nhãn phân khu chồng lên nhau: ẩn đi, chỉ còn ranh dự án
    const ga = /^(ga|ct|da|cum):/.test(key); let show = !region?.plane && !!p && p[0]>-100 && p[0]<w+100 && p[1]>-20 && p[1]<h+60 && !state.hideLabels && !state.de && (ga ? C.dist < (VUNG ? 16000 : 6000) && !state.mb && (key === 'ga:Ga S1' || key.startsWith('ct:') || key.startsWith('da:') || C.dist > 700) && !(key.startsWith('da:') && C.dist > 2500 && (daCua(key.slice(3)) || {}).nhanXa === false) : C.dist < (city ? 6000 : key === 'artisan' ? 3000 : 2200) && (state.zone === 'all' || state.zone === key || (key === 'artisan') !== (duAnCua(state.zone) === 'artisan')));
    if(city && p && !state.hideLabels && !state.de && !state.mb && C.dist>2150){
      show=key.startsWith('cum:') || ['ct:wtc','ct:hanh-chinh','artisan','g1','ga:Ga S1'].includes(key);
    }else if(city && key.startsWith('cum:'))show=false;
    if(city && state.ctSel && key==='ct:'+state.ctSel && p && !state.hideLabels) show=true;
    let lx=p?.[0], ly=(p?.[1]||0)-26;
    if(show && city && C.dist>2150 && key.startsWith('cum:')){
      // SORA and Sycamore sit side by side. Separate the buttons, not the map pins.
      const side=key==='cum:sora'?1:key==='cum:sycamore'?-1:0;
      lx=Math.max(67,Math.min(w-67,lx+side*(w<500?47:52)));
      ly=Math.max(132,Math.min(h-62,ly));
    }
    if (show && (city || gon && /^(da|ct):/.test(key))) {
      const half=Math.min(125,14+b.textContent.length*3.6);
      const x=lx,y=ly;
      show=x>half && x<w-half && y>104 && y<h-50 &&
        !used.some(q=>Math.abs(y-q.y)<36 && Math.abs(x-q.x)<half+q.half);
      if(show)used.push({x,y,half});
    }
    if(b.hidden===show)b.hidden=!show;
    b.style.opacity = show ? 1 : 0; b.style.pointerEvents = show ? 'auto' : 'none';
    b.setAttribute('aria-pressed', String(state.zone === key));
    const l = lead && $(`line[data-zone="${key}"]`, lead);
    if (show) { b.style.left = lx + 'px'; b.style.top = ly + 'px'; }
    if (l) {
      const g = p ? proj(x, y, 0) : null;
      if (show && g) { l.setAttribute('x1', lx); l.setAttribute('y1', ly + 2); l.setAttribute('x2', g[0]); l.setAttribute('y2', g[1]); l.style.display = ''; }
      else l.style.display = 'none';
    }
  }
}

/* ---------- độ cao camera ---------- */
let doCaoCu = -1;
function hienDoCao() {
  const el = document.getElementById('doCao'); if (!el) return;
  const m = doCaoMet(), r = m >= 1000 ? Math.round(m / 50) * 50 : Math.round(m / 10) * 10;
  if (r === doCaoCu) return; doCaoCu = r;
  el.textContent = r >= 1000 ? (r / 1000).toFixed(r % 1000 ? 2 : 0).replace('.', ',') + ' km' : r + ' m';
}

/* ---------- vòng lặp ---------- */
let last = 0, hoverReq = null;
function frame(t) {
  requestAnimationFrame(frame);
  if (document.hidden || gl.isContextLost()) { last=0;natLastDraw=0;return; }
  const dt = Math.min(.05, (t - last) / 1000 || .016); last = t;
  const k = 1 - Math.exp(-dt * (coarseScreen ? 10 : 7));
  let moving = false;
  const dich = viTriDich();
  if (VT.dich !== dich) { VT.dich = dich; VT.tu = VT.t; VT.batDau = t; }
  if (VT.t !== dich) {
    const k2 = reduce ? 1 : Math.min(1, (t - VT.batDau) / 700), e = k2 * k2 * (3 - 2 * k2);
    datViTri(k2 >= 1 ? dich : VT.tu + (dich - VT.tu) * e); uploadStatic(); moving = true;
  }
  for (const key of ['tx', 'ty', 'tz', 'dist', 'yaw', 'pitch']) {
    const d = T[key] - C[key];
    if (Math.abs(d) > (key === 'dist' ? C.dist * 5e-4 : 5e-4)) { C[key] += d * k; moving = true; } else C[key] = T[key];
  }
  if (hoverReq) { const r = hoverReq; hoverReq = null; doHover(r.x, r.y); }
  const now=performance.now();
  gestures.step(now);
  if (gestures.rotating) natMovingUntil = now + 130;
  const dragging = !CHUP && natQuality!=='high' && (gestures.rotating || moving || now<natMovingUntil);
  if (dragging!==natDragging) {
    natDragging=dragging;
    canvas.parentElement.classList.toggle('nat-moving',dragging);
    dirty=true;
  }
  const interacting=moving||natDragging||now<natMovingUntil;
  if (natQuality==='auto'&&!CHUP&&interacting&&natLastDraw&&t-natLastDraw<500) {
    const interval=t-natLastDraw;
    natSlow=interval>34?Math.min(6,natSlow+1):Math.max(0,natSlow-1);
    if(natSlow>=4&&!natBusy){natBusy=true;dirty=true}
  }
  if(!interacting){natSlow=0;natLastDraw=0;if(natBusy){natBusy=false;dirty=true}}
  if (focusMap && (moving || dirty)) focusMap(interacting);
  if (moving || dirty) { natLastDraw=interacting?t:0;resize(); gl.bindFramebuffer(gl.FRAMEBUFFER, null); drawScene(false); placeLabels(); veLaBan(); batTrach?.update(); hienDoCao(); dirty = false; }
}
function showTipChu(t, x, y) { const tip = $('#tip'), r = $('#stage').getBoundingClientRect(); if (!matchMedia('(hover:none)').matches) { tip.hidden = false; tip.textContent = t; tip.style.left = (x - r.left) + 'px'; tip.style.top = (y - r.top) + 'px'; } canvas.classList.add('hit'); }
function doHover(x, y) {
  if (vtBat()) {
    const m = vtHit(x, y), ma = m && m.ma;
    if (ma !== state.vt.hover) { state.vt.hover = ma; dirty = true; }
    if (m && m.khac != null) { showTipChu(VTB.loaiKhac[vtNhom().khac[m.khac][0]][0], x, y); return; }
    if (ma) {
      const tip = $('#tip'), r = $('#stage').getBoundingClientRect(), c = vtCan(ma);
      if (!matchMedia('(hover:none)').matches && c) { tip.hidden = false; tip.textContent = vtHien(ma) + ' · ' + c.loai; tip.style.left = (x - r.left) + 'px'; tip.style.top = (y - r.top) + 'px'; }
      canvas.classList.add('hit'); return;
    }
  }
  if (state.mb && mbDung() && !mbNha()) {
    const k = mbHit(x, y);
    if (k !== state.mb.hover) { state.mb.hover = k; capNhatTrangThaiMB(); }
    if (k >= 0) {
      const c = mbDung().can[k], tip = $('#tip'), r = $('#stage').getBoundingClientRect();
      if (!matchMedia('(hover:none)').matches) { tip.hidden = false; tip.textContent = maDayDu(c, state.mb.tang) + ' · ' + tenLoai(c.loai); tip.style.left = (x - r.left) + 'px'; tip.style.top = (y - r.top) + 'px'; }
      canvas.classList.add('hit'); return;
    }
  }
  const id = pickAt(x, y);
  if (id !== state.hover) { state.hover = id; refreshStates(); showTip(id, x, y); canvas.classList.toggle('hit', id >= 0); } else if (id >= 0) showTip(id, x, y);
}
function nameOf(i) {
  if (i < U.length) return lab(U[i]);
  const t = TOWERS[i - U.length], z = ZONES.find((o) => o.key === t.zone);
  return (z ? z.name + ' · ' : '') + t.name;
}
function showTip(id, x, y) {
  const tip = $('#tip');
  if (id < 0 || matchMedia('(hover:none)').matches) { tip.hidden = true; return; }
  const r = $('#stage').getBoundingClientRect(); tip.hidden = false; tip.textContent = nameOf(id); tip.style.left = (x - r.left) + 'px'; tip.style.top = (y - r.top) + 'px';
}

/* ---------- thao tác chuột / cảm ứng ---------- */
// Điều khiển kiểu Google Maps:
//   chuột: kéo trái = trượt bản đồ (điểm dưới con trỏ bám theo tay); kéo phải, kéo giữa hoặc Ctrl/Shift + kéo = xoay và nghiêng;
//          lăn chuột = thu phóng về phía con trỏ; nhấp đúp vào nền = phóng to tại chỗ.
// Cảm ứng dùng chung nat-touch.js. Một ngón xoay, hai ngón kéo và thu phóng.
const GIOI_HAN = { x0: -2600, x1: 3600, y0: -2600, y1: 3200 };
// Giới hạn kéo mặc định là khung Blanca; sa bàn khác (nhất là dự án lớn như Green Paradise) mở rộng theo
// khối, ranh, nền tổng mặt bằng thật của chính nó, để kéo tới phân khu xa không bị khựng hay giật ngược (2.86.1).
function capNhatGioiHan() {
  const xs = [], ys = [];
  for (const t of TOWERS) { xs.push(t.x); ys.push(W(t.y)); }
  if (RANH && geo.ok) for (const [la, lo] of (RANH.diem || [])) { const [x, y] = geo.world(la, lo); xs.push(x); ys.push(y); }
  if (DA && DA.phoiCanh) { const P = DA.phoiCanh; xs.push(P.tam[0] - P.rong / 2, P.tam[0] + P.rong / 2); ys.push(P.tam[1] - P.cao / 2, P.tam[1] + P.cao / 2); }
  if (!xs.length) return;
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const m = Math.max(1500, .25 * Math.max(x1 - x0, y1 - y0));
  GIOI_HAN.x0 = Math.min(GIOI_HAN.x0, x0 - m); GIOI_HAN.x1 = Math.max(GIOI_HAN.x1, x1 + m);
  GIOI_HAN.y0 = Math.min(GIOI_HAN.y0, y0 - m); GIOI_HAN.y1 = Math.max(GIOI_HAN.y1, y1 + m);
}
function tiaMatDat(cx, cy, h = 0) {
  // Tia từ camera hiện tại qua điểm màn hình (cx, cy) cắt mặt đất z = 0. Trả về null nếu tia hướng lên trời.
  const r = canvas.getBoundingClientRect(), nx = ((cx - r.left) / r.width) * 2 - 1, ny = 1 - ((cy - r.top) / r.height) * 2;
  const cp = Math.cos(C.pitch), e = [C.tx + C.dist * Math.sin(C.yaw) * cp, C.ty - C.dist * Math.cos(C.yaw) * cp, C.tz + C.dist * Math.sin(C.pitch)];
  let f = [C.tx - e[0], C.ty - e[1], C.tz - e[2]]; const fl = Math.hypot(...f); f = f.map(v => v / fl);
  let rr = [f[1], -f[0], 0]; const rl = Math.hypot(...rr) || 1; rr = rr.map(v => v / rl);
  const u = [rr[1] * f[2] - rr[2] * f[1], rr[2] * f[0] - rr[0] * f[2], rr[0] * f[1] - rr[1] * f[0]];
  const th = Math.tan(.33), a = r.width / r.height;
  const d = [0, 1, 2].map(i => f[i] + nx * th * a * rr[i] + ny * th * u[i]);
  if (d[2] > -1e-4 || e[2] <= h) return null;
  const t = (h - e[2]) / d[2];
  if (t > XA_NHAT * 6) return null;
  return [e[0] + d[0] * t, e[1] + d[1] * t];
}
function datTam(tx, ty) {
  T.tx = C.tx = Math.max(GIOI_HAN.x0, Math.min(GIOI_HAN.x1, tx)); T.ty = C.ty = Math.max(GIOI_HAN.y0, Math.min(GIOI_HAN.y1, ty));
}
function keoTheoDiem(g0, cx, cy) {   // dời tâm sao cho điểm mặt đất g0 nằm dưới (cx, cy)
  const g = tiaMatDat(cx, cy); if (!g0 || !g) return;
  datTam(C.tx + g0[0] - g[0], C.ty + g0[1] - g[1]);
}
function phongTai(cx, cy, he) {      // thu phóng giữ nguyên điểm dưới con trỏ
  const g0 = tiaMatDat(cx, cy);
  T.dist = C.dist = Math.max(28, Math.min(XA_NHAT, C.dist * he));
  if (g0) keoTheoDiem(g0, cx, cy);
  dirty = true;
}
function pan(dx, dy) {
  const s = C.dist * .0011, c = Math.cos(C.yaw), sn = Math.sin(C.yaw);
  datTam(C.tx - (dx * c + dy * sn * 1.2) * s, C.ty + (dx * sn - dy * c * 1.2) * s);
}
gestures = window.natTouch({
  canvas, labels: $('#labels'), C, T, maxDist: XA_NHAT, reduce,
  project: tiaMatDat, center: datTam, pan, pick: clickAt,
  hover: point => { hoverReq=point; if (!point) $('#tip').hidden=true; },
  redraw: () => { dirty=true; }
});
if(gl&&window.natCamera&&!CHUP)window.natCamera({
  canvas,C,fly,homeView,frame:()=>mapFrame,region:!!VUNG,
  stop:()=>{gestures.cancel();Object.assign(T,C)},
  onQuality:value=>{natQuality=value;natBusy=false;natSlow=0;dirty=pickDirty=true}
});
canvas.addEventListener('webglcontextlost',()=>{
  gestures.cancel();
  const box=$('#nogl');box.hidden=false;
  const btn=document.createElement('button');btn.className='tb';btn.type='button';btn.textContent='Tải lại sa bàn';
  btn.onclick=()=>location.reload();box.append(btn);
});
canvas.addEventListener('pointerleave', () => { if (state.hover >= 0 && !gestures.active) { state.hover = -1; refreshStates(); $('#tip').hidden = true; } });
canvas.addEventListener('contextmenu', e => e.preventDefault());
canvas.addEventListener('wheel', e => {
  gestures.stop();
  e.preventDefault();
  const dy = e.deltaMode === 1 ? e.deltaY * 33 : e.deltaY;
  phongTai(e.clientX, e.clientY, Math.exp(Math.max(-300, Math.min(300, dy)) * .0016));
}, { passive: false });
let lastTap = 0;
function clickAt(x, y, touch) {
  if (state.blocks && region?.hit(x,y)) return;
  const now = performance.now(), dbl = now - lastTap < 350; lastTap = now;
  if (state.mb && mbDung() && !mbNha()) { const k = mbHit(x, y); if (k >= 0) { chonCanMB(k, touch); return; } }
  if (vtBat()) { const m = vtHit(x, y); if (m && m.ma) { chonCanVung(m.ma, touch); return; } if (m && m.khac != null) { chonKhacVung(m.khac); return; } if (m) return; }
  const id = pickAt(x, y, touch ? 12 : 0);
  if (id < 0) { if (dbl) phongTai(x, y, .5); else if (state.loSel) { state.loSel = null; refreshStates(); loNho(); state.keepScroll = true; render(); } return; }
  if (vtBat() && TOWERS[id - U.length]?.da === VTB.da) return;   // chạm vào thân toà đang bóc tầng: giữ nguyên mặt bằng
  if (id < U.length) { selectUnit(id, { fly: true }); if (dbl) fly({ ...T, dist: 55, pitch: 1.05 }); }
  else if (vtMoThang(TOWERS[id - U.length].da, x, y, touch)) return;
  else if (TOWERS[id - U.length].da) moDuAn(TOWERS[id - U.length].da, TOWERS[id - U.length].toa);
  else if (TOWERS[id - U.length].ct) moCongTrinh(TOWERS[id - U.length].ct);
  else if (TOWERS[id - U.length].ap) moArtisan(TOWERS[id - U.length].ap, { fly: dbl });
  else if (TOWERS[id - U.length].loMH) moLoMH(TOWERS[id - U.length].loMH.ma, { lot:TOWERS[id - U.length].loMH, fly:dbl });
  else if (TOWERS[id - U.length].maLo) {   // nhà có mô hình chi tiết: mở thẻ lô, kể cả lô ngoài giỏ hàng
    const t = TOWERS[id - U.length], k = mbLoNha(t.maLo, t.zone);
    if (k < 0) selectZone(t.zone); else if (state.mb && state.mb.khu === t.zone) chonCanMB(k, touch); else { const c = mbCua(t.zone, '1').can[k]; moMatBang('1', c.toa + c.so, t.zone); }
    refreshStates();
  }
  else if (TOWERS[id - U.length].can) {
    const c = CAN.can.find(x => x.ma === TOWERS[id - U.length].can); if (c) moMatBang(tangNhan(c.tang), c.toa + c.can, c.phanKhu);
  } else {
    const z = TOWERS[id - U.length].zone;
    if (z === 'metro') { moMetro(); return; }
    // chạm lần hai vào Beacon: bóc tầng, mở mặt bằng để chọn căn
    if (MB && MB[z] && state.zone === z && !state.mb) moMatBang(tangMacDinh(z), null, z);
    else if (!state.mb || z !== state.mb.khu) selectZone(z);
  }
}
canvas.addEventListener('keydown', e => {
  gestures.stop();
  const k = e.key;
  const buoc = 60;
  if (k.startsWith('Arrow') && !e.shiftKey) { pan(k === 'ArrowLeft' ? buoc : k === 'ArrowRight' ? -buoc : 0, k === 'ArrowUp' ? buoc : k === 'ArrowDown' ? -buoc : 0); e.preventDefault(); dirty = true; return; }
  if (k === 'ArrowLeft') T.yaw -= .12; else if (k === 'ArrowRight') T.yaw += .12; else if (k === 'ArrowUp') T.pitch = Math.min(1.54, T.pitch + .08); else if (k === 'ArrowDown') T.pitch = Math.max(.07, T.pitch - .08);
  else if (k === '+' || k === '=') T.dist = Math.max(28, T.dist * .85); else if (k === '-') T.dist = Math.min(XA_NHAT, T.dist / .85); else if (k === 'Escape') { selectUnit(-1); return; } else return;
  e.preventDefault(); dirty = true;
});

/* ---------- chọn / lọc ---------- */
function tatCaView() {
  if (VUNG?.home && !sharedRegion) return homeView();
  if (sharedRegion && DAN) {
    const xs=DAN.duAn.map(d=>d.tam[0]), ys=DAN.duAn.map(d=>d.tam[1]);
    const spanX=Math.max(...xs)-Math.min(...xs), spanY=Math.max(...ys)-Math.min(...ys);
    const aspect=canvas.clientWidth/Math.max(1,canvas.clientHeight);
    return {tx:(Math.max(...xs)+Math.min(...xs))/2,ty:W((Math.max(...ys)+Math.min(...ys))/2),
      tz:35,yaw:mapFrame.yawN,pitch:1.16,dist:Math.min(XA_NHAT,Math.max((spanX+340)/aspect,spanY+450)*1.98)};
  }
  const P = [...(VUNG ? [] : [[480, 270], apTam()]), ...(DAN ? DAN.duAn.map(d => d.tam) : [])];
  if(city && P.length) {
    return {tx:-301,ty:W(730),tz:20,dist:Math.min(7600,Math.max(5940,3100/Math.max(.42,canvas.clientWidth/canvas.clientHeight))),pitch:1.18,yaw:0};
  }
  if (!P.length) return homeView();
  const xs = P.map(p => p[0]), ys = P.map(p => p[1]);
  const span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  return { tx: (Math.min(...xs) + Math.max(...xs)) / 2, ty: W((Math.min(...ys) + Math.max(...ys)) / 2), tz: 0, dist: Math.min(XA_NHAT, span * (innerWidth < 860 ? 1.5 : 1.15) + 300), pitch: .95, yaw: T.yaw };
}
function selectZone(key, o = {}) {
  region?.clear();
  const tatCa = key === 'tatca'; if (tatCa) key = 'all';
  state.tatCa = tatCa; state.daSel = null; state.ctSel=null; state.cluster=null;
  if(city){state.cut=0;state.keepScroll=false;cityLabels(tatCa);}
  if (!ZONES.some(z => z.key === key)) key = 'all';
  if (state.mb && key !== state.mb.khu) { state.mb = null; state.consignMa = null; }
  state.de = null; state.zone = key; state.type = o.type ?? -1; state.sel = -1; state.canMa = null; state.apMa = null; state.sheet = state.sheet || 0;
  if (!(key === 'casa')) state.q = '';
  fly(tatCa ? tatCaView() : zoneView(key, state.type));
  state.tab = 'chon';
  syncHash(); refreshStates(); render();
}
function selectType(t) { state.type = t; fly(zoneView('casa', t)); refreshStates(); render(); }
function selectUnit(i, o = {}) {
  if (i < 0) { state.sel = -1; refreshStates(); if (state.tab === 'can') render(); return; }
  const u = U[i]; state.mb = null; state.consignMa = null; state.canMa = null; state.zone = 'casa'; state.sel = i; state.tab = 'can';
  if (o.fly !== false) fly({ tx: u.x, ty: W(u.y), tz: 7, dist: 118, pitch: .88, yaw: T.yaw });
  syncHash(); refreshStates(); render();
}
// Mở thẻ căn theo mã: căn trên tầng đã số hoá thì bóc đúng tầng đó, căn khác mở thẻ ở tab Căn.
function moCan(ma, o = {}) {
  const c = timCan(ma); if (!c) return false;
  if(city){state.cluster=null;state.ctSel=null;}
  if (o.pttt !== undefined) state.pttt = o.pttt;
  if (MB && MB[c.khu] && MB[c.khu].tangDung.includes(c.tang) && c.mbIdx >= 0) { moMatBang(c.tang, c.toa + c.so, c.khu); syncHash(); }
  else {
    if (state.mb) { state.mb = null; dirty = true; }
    state.de = null; state.daSel = null; state.tatCa = false; state.sel = -1; state.canMa = c.ma; state.apMa = null; state.zone = c.khu; state.tab = 'can'; state.keepScroll = false; state.cuon = 'theCan';
    if (o.fly !== false) fly(zoneView(c.khu));
    refreshStates(); render(); syncHash();
  }
  if (innerWidth < 860) { const p = $('#panel'); if (p) p.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
  return true;
}
function canDangXem() {
  if (state.mb && state.mb.sel >= 0 && mbDung()) return canTuMB(state.mb.khu, state.mb.sel, state.mb.tang);
  if (state.canMa) return timCan(state.canMa);
  return null;
}
function syncHash() {
  if (state.phieu) return;
  const c = canDangXem();
  try { history.replaceState(null, '', (city || VUNG) && state.tab==='metro' && state.ctSel ? '#ct='+state.ctSel :
    city && state.cluster && state.tatCa ? '#cum='+state.cluster : c ? '#can=' + c.ma : vtBat() && state.vt.sel ? '#vt=' + state.vt.sel : state.apMa ? '#ap=' + state.apMa : state.daSel ? '#da=' + state.daSel + (region?.suffix() || '') : state.tatCa ? '#tatca' : state.de ? '#de=' + state.de : state.sel >= 0 ? '#unit=' + U[state.sel].code : '#' + state.zone); } catch {}
}
function openHash() {
  const h = location.hash.slice(1);
  if (h.startsWith('phieu=')) { if(region) {region.clear();state.daSel=null;fly(homeView());refreshStates();} moPhieu(h.slice(6)); return; }
  if (region && h.startsWith('da=')) {
    const q=new URLSearchParams(h);
    if(!moDuAn(q.get('da'),q.get('toa'),q.get('can'),q.get('tang'))) selectZone('tatca');
    return;
  }
  if (region && h.startsWith('vt=')) { const f = vtTim(decodeURIComponent(h.slice(3))); if (f) { vtDung(f.v.da); moTangVung(f.m.tang, f.m.ma); return; } }
  if (region && !['tatca','all'].includes(h) && (h || state.daSel)) { selectZone('tatca'); return; }
  if (h.startsWith('can=')) { if (moCan(decodeURIComponent(h.slice(4)))) return; }
  if (h==='solaria' && DA?.nhaMau) { selectZone('srb'); fly({ ...(DA.gocSolaria || T) }); return; }
  if (DA?.nhaMau && h.startsWith('ct=') && CT?.congTrinh.some(c => c.id === h.slice(3))) { moCongTrinh(h.slice(3)); return; }
  if (h==='aqua' && window.natProject?.key==='waterpoint') {
    const lots=TOWERS.filter(t=>t.zone==='aqua1'||t.zone==='aqua2');
    if(lots.length){
      const xs=lots.map(t=>t.x), ys=lots.map(t=>t.y);
      const span=Math.max(Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys));
      fly({tx:(Math.max(...xs)+Math.min(...xs))/2, ty:W((Math.max(...ys)+Math.min(...ys))/2),
        tz:8, pitch:.88, dist:(span+70)*(coarseScreen?2.2:1.65)});
      return;
    }
  }
  if((city || VUNG) && h.startsWith('ct=') && CT?.congTrinh.some(c=>c.id===h.slice(3))){moCongTrinh(h.slice(3));return}
  if(city && h==='ct=a1'){moMetro();return}
  if(city && h==='da=sora-1-2'){cityArea('sora');return}
  if(city && h.startsWith('cum=') && Object.hasOwn(areas,h.slice(4))){cityArea(h.slice(4));return}
  if (!h && VUNG?.moDau) { moDuAn(VUNG.moDau); return; }
  if (h === 'tatca') { selectZone('tatca'); return; }
  if (h.startsWith('vt=')) { const ma = decodeURIComponent(h.slice(3)); for (const v of Object.values(VTBS)) { const m = vtTach(ma, v); if (m) { vtDung(v.da); moTangVung(m.tang, m.ma); return; } } }
  if (h.startsWith('da=')) { if (moDuAn(h.slice(3))) return; }
  if (VUNG && h && daCua(h)) { moDuAn(h); return; }   // link cũ dạng #the-alto
  if (h.startsWith('de=') && DE[h.slice(3)]) { moTangDe(h.slice(3)); return; }
  if (h.startsWith('ap=')) { if (moArtisan(decodeURIComponent(h.slice(3)))) return; }
  if (h.startsWith('unit=')) { const i = U.findIndex(u => u.code === h.slice(5)); if (i >= 0) { selectUnit(i); return; } }
  if (ZONES.some(z => z.key === h)) selectZone(h);
}

/* ---------- danh sách căn tham vấn ---------- */
const TOI_DA_THAM_VAN = 12;
function toggleCart(k, label, sub, them = {}) {
  const i = state.cart.findIndex(c => c.k === k);
  if (i >= 0) state.cart.splice(i, 1);
  else {
    if (state.cart.length >= TOI_DA_THAM_VAN) { thongBao(`Tối đa ${TOI_DA_THAM_VAN} căn mỗi lần tham vấn. Bỏ bớt căn trong tab Tham vấn.`); return; }
    state.cart.push({ k, label, sub, ...them });
  }
  if (sharedRegion) state.daChat=null;
  saveCart(); refreshStates(); render();
  const n = $('#tabs .n'); if (n) { n.classList.add('pop'); setTimeout(() => n.classList.remove('pop'), 250); }
}
function chonCanThamVan(ma) {
  const c = timCan(ma); if (!c) return;
  const k = 'can:' + c.ma;
  const sub = [tenLoai(c.loai), m2(c.thongThuy), c.k && c.k.gia ? tien(c.k.gia) : 'chưa có giá'].join(' · ');
  toggleCart(k, c.ma, sub, { ma: c.ma, khu: c.khu, pttt: state.pttt || null });
  if (inCart(k)) thongBao(`Đã chọn ${c.ma}. Bấm "Chat Zalo với tư vấn" ở cuối khung khi sẵn sàng.`);
}
let hetThongBao = 0;
function thongBao(t) {
  const el = $('#flowMsg'); if (!el) return;
  el.textContent = t; el.hidden = false; clearTimeout(hetThongBao);
  hetThongBao = setTimeout(() => { el.hidden = true; }, 4200);
}

function baseSeg() {
  const nhan = { chua: 'Bản đồ thật', dang: 'Đang tải…', xong: 'Bản đồ thật', loi: 'Bản đồ lỗi' }[state.osm];
  const tat = state.osm === 'dang' || state.osm === 'loi';
  return `<span class="seg" role="group" aria-label="Nền sa bàn"><button type="button" data-base="plan" aria-pressed="${state.base === 'plan'}">Tổng mặt bằng</button><button type="button" data-base="osm" aria-pressed="${state.base === 'osm'}" ${tat ? 'disabled' : ''}>${nhan}</button><button type="button" data-base="blend" aria-pressed="${state.base === 'blend'}" ${tat ? 'disabled' : ''}>Chồng lớp</button></span>`;
}
const HUONG16 = ['Bắc', 'Bắc đông bắc', 'Đông bắc', 'Đông đông bắc', 'Đông', 'Đông đông nam', 'Đông nam', 'Nam đông nam', 'Nam', 'Nam tây nam', 'Tây nam', 'Tây tây nam', 'Tây', 'Tây tây bắc', 'Tây bắc', 'Bắc tây bắc'];
const tenHuong = d => HUONG16[Math.round(wrap(d, 360) / 22.5) % 16];
const gioPhut = ms => ms == null ? '—' : new Date(ms).toLocaleTimeString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh', hour: '2-digit', minute: '2-digit' });
function envHtml() {
  const s = SUN || sunNow();
  const dangXem = state.sunT == null;
  const ngay = new Date(s.ms).toLocaleDateString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh', day: '2-digit', month: '2-digit', year: 'numeric' });
  return `<h2>Nắng tại dự án</h2>
  <h3>Mặt trời ngày ${ngay}</h3>
  <dl class="dial"><dt>Lúc</dt><dd>${gioPhut(s.ms)}${dangXem ? ' (bây giờ)' : ''}</dd><dt>Hướng</dt><dd>${s.el > -0.833 ? esc(tenHuong(s.az)) : 'dưới chân trời'}</dd><dt>Mọc · đứng bóng · lặn</dt><dd>${gioPhut(s.rise)} · ${gioPhut(s.noon)} · ${gioPhut(s.set)}</dd></dl>
  ${dangXem ? '<p class="small mute">Kéo thanh giờ ở đáy sa bàn để xem nắng và bóng đổ vào giờ khác trong ngày.</p>' : '<p class="small"><button class="btn" data-sun="now">↺ Về giờ thực</button></p>'}
  <h3>Nền</h3>
  <p>${baseSeg()}</p>
  <h3>Màu khối</h3>
  <p>${legendHtml()}</p>`;
}

/* ---------- panel ---------- */
const tabsDef = sharedRegion ? [['chon','Các dự án'], ['thamvan','Tham vấn']] : [['chon', 'Chọn căn'], ['can', 'Căn'], ['thamvan', 'Tham vấn']];
function renderTabs() {
  const photos=$('#natPhotos');if(city && photos)photos.hidden=!!state.ctSel || !!state.tatCa || (state.daSel && !window.natAppearance?.['nam-mekong']?.groups?.[state.daSel]);
  const ds = state.tab === 'env' ? [...tabsDef, ['env', 'Nắng']] : state.tab === 'metro' ? [...tabsDef, ['metro', city && state.ctSel ? 'Mốc' : sharedRegion ? 'Công trình' : VUNG || DA ? 'Quanh dự án' : 'Metro']] : (state.tab === 'duan' || (region && state.daSel)) ? [...tabsDef, ['duan', sharedRegion?'Chi tiết':'Dự án']] : tabsDef;
  $('#tabs').innerHTML = ds.map(([k, n]) => `<button class="tab" role="tab" id="tab-${k}" data-tab="${k}" aria-selected="${state.tab === k}">${n}${k === 'thamvan' && state.cart.length ? `<span class="n">${state.cart.length}</span>` : ''}</button>`).join('');
}
function chipsHtml() {
  if (sharedRegion && DAN) {
    const chip=(id,name,on)=>`<button class="chip" type="button" ${id?'data-da="'+esc(id)+'"':'data-zone="tatca"'} aria-pressed="${on}">${esc(name)}</button>`;
    return chip('', 'Toàn vùng', !state.daSel && state.tatCa) +
      DAN.duAn.filter(d=>d.featured).map(d=>chip(d.id,d.ten,state.daSel===d.id)).join('') +
      `<button class="chip" type="button" data-regional-base>Bản đồ</button>`;
  }
  if(city && (state.tatCa||state.daSel||state.ctSel||state.tab==='metro')){
    return `<button class="chip" data-zone="tatca" aria-pressed="${!!state.tatCa&&!state.cluster}">Toàn vùng</button>
      <button class="chip" data-zone="all">Nam Mekong</button><button class="chip" data-ga="Ga S1">Vòng xoay WTC</button>
      ${Object.entries(areas).map(([id,a])=>`<button class="chip" data-cum="${id}" aria-pressed="${id===state.cluster||a[4].includes(state.daSel)}">${a[0]}</button>`).join('')}
      <button class="chip" data-zone="artisan">Artisan Park</button>`;
  }
  const tc = DAN && !VUNG ? `<button class="chip" type="button" data-zone="tatca" aria-pressed="${!!state.tatCa}"><i class="dot" style="background:#9fc4a8"></i>Bản đồ vùng<span class="n">${DAN.duAn.length + 2}</span></button>` : '';
  return tc + ZONES.map(z => {
    const n = z.key === 'all' ? null : ZCOUNT[z.key];
    return `<button class="chip" type="button" data-zone="${z.key}" aria-pressed="${state.zone === z.key && !state.tatCa && !(VUNG?.nut || []).some(n => n.ct === state.ctSel)}"><i class="dot" style="background:${z.col}"></i>${esc(z.name)}${n ? `<span class="n">${nf.format(n)}</span>` : z.key === 'all' ? '' : '<span class="n">—</span>'}</button>`;
  }).join('') + (VUNG?.nut || []).map(n => `<button class="chip" type="button" data-ct="${esc(n.ct)}" aria-pressed="${state.ctSel === n.ct}"><i class="dot" style="background:#8fc1dd"></i>${esc(n.ten)}</button>`).join('');
}
const FLOORS = [['Mái', 0], ...(DA ? DA.floors : [30, 25, 20, 15, 10, 5]).map(t => ['T' + t, donVi(caoM(tangSo(String(t))))])];
function renderChrome() {
  const on = (id, v) => { const el = $(id); if (el) el.setAttribute('aria-pressed', String(!!v)); };
  const seg = $('#marketSeg');
  if (seg) seg.innerHTML = [['all', 'Tất cả'], ['primary', 'Sơ cấp'], ['secondary', 'Thứ cấp']]
    .map(([k, t]) => `<button type="button" data-market="${k}" aria-pressed="${state.market === k}" ${k !== 'all' && !hasInv() ? 'disabled title="Chưa có bảng hàng chính thức"' : ''}>${t}</button>`).join('');
  on('#bNight', state.night); on('#bLabels', state.hideLabels); on('#bRanh', state.ranh);
  const br = $('#bRanh'); if (br) { br.disabled = !RANH; br.title = RANH ? `Ranh ${RANH.ten} · ${RANH.dienTichHa} ha · ${RANH.nguon}` : 'Chưa có ranh'; }
  const bn = $('#baseName'); if (bn) bn.textContent = { osm: 'Bản đồ', plan: 'Mặt bằng', blend: 'Chồng lớp' }[state.base];
  const bb = $('#bBase'); if (bb) { bb.disabled = state.osm === 'dang'; bb.title = state.osm === 'loi' ? 'Chưa tải được ô bản đồ' : 'Đổi nền: bản đồ thật · tổng mặt bằng · chồng lớp'; }
  if (sharedRegion && bb) {
    bb.hidden=true;
    const chip=$('[data-regional-base]');
    if(chip) updateRegionButton(chip);
  }
  const rc = $('#railCart'); if (rc) { rc.textContent = ''; rc.className = ''; }
  for (const b of document.querySelectorAll('.rb')) b.setAttribute('aria-pressed', String(b.dataset.rail === 'blocks' ? !state.blocks : state.rail === b.dataset.rail));
  const fr = $('#floorRail');
  if (fr) {
    const vt = vtBat() && !VTB.lo, hien = !vtNha() && !(vtBat() && VTB.lo) && (state.rail === 'floors' || !!state.mb && !mbNha() || !!state.de || vt);
    fr.hidden = !hien;
    const deNut = () => ['2', '1'].map(t => `<button class="fb" data-detang="${t}" aria-pressed="${state.de === t}">T${t}</button>`).join('');
    if (vt) {
      const gio = {}; if (VTB.gioHang) for (const ma in VTB.gioHang) { const m = vtTach(ma); if (m) gio[m.tang] = (gio[m.tang] || 0) + 1; }
      fr.innerHTML = '<b>TẦNG</b><button class="fb" data-vtdong="1" title="Hiện đủ khối">Mái</button>' + VTB.dsTang.slice().reverse().map(t => `<button class="fb" data-vttang="${t}" aria-pressed="${state.vt.tang === t}">T${esc(VTB.tenTang && VTB.tenTang[t] && VTB.tenTang[t].length < 4 ? VTB.tenTang[t] : t)}${gio[t] ? `<i class="ntr" title="${gio[t]} căn đang mở bán">${gio[t]}</i>` : ''}</button>`).join('');
      const on = fr.querySelector('[aria-pressed=true]'); if (on) on.scrollIntoView({ block: 'nearest' });
    } else if (state.de) fr.innerHTML = '<b>TẦNG</b><button class="fb" data-dedong="1" title="Hiện đủ khối">Mái</button><button class="fb" data-mbtang="3" data-mbkhu="g1">T3</button>' + deNut();
    else if (state.mb && !mbNha()) {
      const ds = dsTang().slice().reverse(), dung = new Set((mbDung() || { tangDung: [] }).tangDung);
      const trong = {}; if (CAN) for (const c of CAN.can) if (c.tinhTrang === 'trong' && c.phanKhu === state.mb.khu) trong[tangNhan(c.tang)] = (trong[tangNhan(c.tang)] || 0) + 1;
      fr.innerHTML = '<b>TẦNG</b><button class="fb" data-mbdong="1" title="Hiện đủ khối">Mái</button>' + ds.map(t => `<button class="fb${dung.has(t) && (!state.chiTrong || trong[t] || DA?.nhaMau && !Object.keys(trong).length) ? '' : ' xam'}" data-mbtang="${t}" aria-pressed="${state.mb.tang === t}">${/^\d/.test(t) ? 'T' + t : t}${trong[t] ? `<i class="ntr" title="${trong[t]} căn còn trống">${trong[t]}</i>` : ''}</button>`).join('') + (DA ? '' : deNut());
      const on = fr.querySelector('[aria-pressed=true]'); if (on) on.scrollIntoView({ block: 'nearest' });
    } else if (hien) fr.innerHTML = '<b>CAO ĐỘ</b>' + FLOORS.map(([t, z]) => `<button class="fb" data-cut="${z}" aria-pressed="${state.cut === z}">${t}</button>`).join('');
    veThanhMB();
  }
  const rm = $('[data-rail=metro]'); if (rm) rm.hidden = !METRO;
  if (VUNG) for (const q of ['[data-rail=cart]', '[data-rail=floors]', '#bRanh']) { const el = $(q); if (el) el.hidden = true; }
  const da = VUNG ? { ten: VUNG.ten, dc: VUNG.phu || '', bai: VUNG.bai || '/tim-nha/' } : state.zone === 'all' && ART ? { ten: 'Thành phố mới Bình Dương', dc: 'Nam Mekong Grand Plaza · Artisan Park', bai: '/cam-nang/thanh-pho-moi-binh-duong/' } : DU_AN[duAnCua(state.zone)], tb = $('.topbar .title');
  if(city && state.zone==='all' && ART){
    const ct=CT?.congTrinh.find(c=>c.id===state.ctSel);
    const label=ct?.ten || daCua(state.daSel)?.ten || areas[state.cluster]?.[0] || (state.tatCa?'16 dự án và phân khu':state.tab==='metro'?'Vòng xoay WTC · Phương án tham vấn':'Nam Mekong Grand Plaza · Artisan Park');
    da.dc=label;
    if(tb && tb.querySelector('span')?.textContent!==label)tb.dataset.da='';
  }
  if (tb && tb.dataset.da !== da.ten) { tb.dataset.da = da.ten; tb.innerHTML = `<b>${esc(da.ten)}</b><span>${esc(da.dc)}</span>`; const bk = $('.topbar .back'); if (bk) { bk.href = da.bai; bk.setAttribute('aria-label', 'Về hồ sơ ' + da.ten); } }
  const cap = $('#caption');
  if (cap) cap.textContent = state.base !== 'plan' && state.osm === 'xong' ? 'Ảnh nền: ' + NEN.ghiNhan : '';
  if(sharedRegion && cap) {
    if(state.osm==='dang') cap.textContent='Sơ đồ minh họa · Đang tải bản đồ';
    else if(state.osm==='loi') cap.textContent='Sơ đồ minh họa · Chưa tải được bản đồ';
    else if(state.base==='plan') cap.textContent='Sơ đồ minh họa · Vị trí ước tính';
    else if(osm.partial) cap.textContent=NEN.ghiNhan+' · Vùng thiếu ảnh dùng sơ đồ';
    else cap.textContent=NEN.ghiNhan;
  }
  if(drawRegionMap){drawRegionMap();if(cap)cap.textContent='2D · '+cap.textContent;}
  capNhatDongHo();
}
function capNhatDongHo() {
  const c = $('#clock'), r = $('#sunh');
  const s = SUN || sunNow();
  if (c) {
    c.textContent = previewLight() ? 'Ban ngày' : gioPhut(s.ms);
    c.title = previewLight() ? 'Ánh sáng tham quan. Mở Nắng để xem theo thời gian thực.' : 'Giờ Việt Nam';
  }
  if (r && document.activeElement !== r) {
    const d = new Date(s.ms).toLocaleString('en-US', { timeZone: 'Asia/Ho_Chi_Minh', hour: '2-digit', minute: '2-digit', hour12: false });
    const [hh, mm] = d.split(':').map(Number);
    r.value = Math.round((hh * 60 + mm) / 10);
  }
}
function legendHtml() {
  return KHOI.map(k => `<span><i style="background:${rgb(k.col)}"></i>${k.ten}</span>`).join('');
}
function render() {
  dirty = true;  // chuyển giữa ánh sáng tham quan và công cụ nắng
  batTrach?.refresh();
  renderTabs(); $('#zoneChips').innerHTML = chipsHtml(); renderChrome();
  const pane = $('#pane'); pane.setAttribute('aria-labelledby', 'tab-' + state.tab);
  const scroll = pane.scrollTop;
  pane.innerHTML = ({ chon: chonHtml, can: canHtml, env: envHtml, thamvan: thamVanHtml, metro: metroHtml, duan: duAnHtml })[state.tab]();
  pane.scrollTop = state.keepScroll ? scroll : 0; state.keepScroll = false; formOpened = performance.now();
  // Trên điện thoại khung dưới thấp: chọn căn xong thì cuộn thẳng tới thẻ căn.
  if (state.cuon) { const el = $('#' + state.cuon); if (el && innerWidth < 860) pane.scrollTop = el.getBoundingClientRect().top - pane.getBoundingClientRect().top + pane.scrollTop - 8; state.cuon = null; }
  const unit = mbDung()?.can[state.mb.sel];
  if (vtBat() && state.vt.sel) window.natUnitBadge(vtHien(state.vt.sel), $('#theVT'), reduce);
  else window.natUnitBadge(unit && maDayDu(unit,state.mb.tang), $('#theCan'), reduce);
  renderFlow();
}

/* Thanh luồng ở đáy khung: số căn đã chọn và nút chat Zalo. Chưa chọn căn thì chưa chat được. */
function renderFlow() {
  const el = $('#flow'); if (!el) return;
  const n = state.cart.length;
  const viewing = !n && !sharedRegion && canDangXem();
  const item = sharedRegion ? (n ? 'mục' : 'dự án') : 'căn';
  el.innerHTML = `<div class="flow-in"><span class="flow-n"><span>${n ? `<b>${n}</b> ${item} đã chọn` : viewing ? 'Đang xem '+esc(viewing.ma) : 'Chưa chọn '+item}</span><small>${n ? (state.tab === 'thamvan' ? 'Bấm chat để gửi bản tóm tắt cho tư vấn' : '<button class="lk" data-tab="thamvan">Xem danh sách</button>') : sharedRegion?'Chạm khối nhà để xem dự án':viewing?'Chưa thêm vào tham vấn':'Chọn căn trên sa bàn hoặc rổ giá'}</small></span>
    <button type="button" class="btn primary zalo" data-chat="1" aria-disabled="${!n}">Chat Zalo với tư vấn</button></div><p id="flowMsg" class="flow-msg" role="status" hidden></p>`;
}

function timNhanh() {
  return `<form class="timcan" data-timcan="1" role="search"><label class="sr" for="maTim">Nhập mã căn</label><input id="maTim" name="ma" placeholder="Mã căn, ví dụ ${esc(DA ? DA.viDu : 'G1.12.CH05')}" autocomplete="off" inputmode="latin" maxlength="14"><button class="btn" type="submit">Mở căn</button></form>`;
}
function chonHtml() {
  if(sharedRegion && !DAN) return '<h2>Thủ Thiêm</h2><p>Chưa tải được danh mục vùng. Vui lòng tải lại trang.</p>';
  if (sharedRegion) return `<h2>Thủ Thiêm và Old Money</h2><p class="small mute">Chạm tên dự án hoặc công trình để đổi góc nhìn. Vị trí và khối nhà chỉ mang tính minh họa.</p>${dsDuAnHtml()}${CT ? '<h3>Cầu, công viên, công trình công cộng</h3>' + ctDsHtml() : ''}`;
  if (VUNG) return `<h2>${esc(VUNG.ten)}</h2><p class="mute small">Chạm vào khối hoặc tên dự án để mở hồ sơ, giỏ hàng.</p>${dsDuAnHtml()}`;
  if(city && state.tatCa)return cityDirectory();
  if (state.tatCa) return `<h2>Thành phố mới Bình Dương</h2><p class="mute small">Chạm vào khối hoặc tên dự án để mở hồ sơ, giỏ hàng.</p>${dsDuAnHtml()}`;
  if (KHOI.some(k => k.zone === state.zone)) return toaHtml(state.zone);
  if (state.zone === 'artisan') return apDsHtml();
  if (DA && DA.loaiNha) return `<h2>Khám phá khu đô thị</h2><p class="mute small">Chạm từng khu để xem loại nhà. ${esc((DA.nhanThe && DA.nhanThe.roGia) || '')}</p>
  <div class="zones">${ZONES.filter(z => z.key !== 'all').map(z => `<button class="zone" type="button" data-zone="${z.key}" aria-pressed="${state.zone === z.key}"><span class="dot" style="background:${z.col}"></span><b>${esc(z.name)}</b><span>${esc(z.sub)}</span></button>`).join('')}</div>`;
  return `<h2>Chọn căn</h2><ol class="buoc"><li><b>Xem</b> căn trên sa bàn, mặt bằng tầng hoặc rổ giá</li><li><b>Chọn</b> căn, xem layout và ${coCS() ? 'giá cuối theo phương thức thanh toán' : 'giá'}</li><li><b>Chat Zalo</b> với tư vấn, gửi kèm bản tóm tắt</li></ol>
  ${timNhanh()}
  <div class="zones">${ZONES.filter(z => z.key !== 'all').map(z => `<button class="zone" type="button" data-zone="${z.key}" aria-pressed="${state.zone === z.key}"><span class="dot" style="background:${z.col}"></span><b>${esc(z.name)}</b><span>${esc(z.sub)}${giaPhanKhu(z.key) ? ' · ' + giaPhanKhu(z.key) : ''}</span></button>`).join('')}</div>
  ${DA ? '' : tienIchHtml()}
  ${DA ? (DA.vung ? `<p><a class="btn block" href="${esc(DA.vung.href)}" target="_top">Quanh dự án · sa bàn ${esc(DA.vung.ten)} →</a></p>` : '') : '<p><button class="btn block" data-ga="Ga S1">Metro số 1 · ga S1 cạnh dự án →</button></p>'}
  ${canHoHtml(null)}`;
}
const PHOI_CANH = [['phoi-canh/ga-s1-toan-canh.webp', 'Ga trung tâm và hai toà nhìn từ quảng trường vòng xoay A1'], ['phoi-canh/hai-toa-va-ga.webp', 'Hai toà G1, G2 cạnh ga trung tâm'], ['phoi-canh/view-tu-can-ho.webp', 'Tầm nhìn từ căn hộ về ga và Trung tâm hành chính']];
function moMetro(ten = 'Ga S1') {
  const g = METRO && METRO.ga.find(x => x.ten === ten); if (!g) return;
  if (state.mb) { state.mb = null; dirty = true; }
  state.tab = 'metro'; state.zone = 'all'; state.keepScroll = false; state.ctSel = null; state.de = null; state.daSel = null; state.tatCa = false;
  if(city){cityLabels(false);state.apMa=null;state.canMa=null;state.cluster=null;state.cut=0;state.sel=-1;
    history.replaceState(null,'',g.loai==='trung-tam'?'#ct=a1':'#all')}
  fly({ tx: g.tam[0], ty: W(g.tam[1]), tz: 14, dist: g.loai === 'trung-tam' ? (city ? 613 : 430) : 300, pitch: city ? .54 : .6, yaw: city && g.loai==='trung-tam' ? 1.42 : T.yaw });
  refreshStates(); render();
}
// Phối cảnh khu vực vòng xoay A1 (tham quan 360° của chủ đầu tư Nam Mekong), Tú gửi 21/11/2026.
const PHOI_CANH_A1 = [['phoi-canh/a1-ga-va-hai-toa.webp', 'Ga trung tâm S1, quảng trường vòng xoay A1 và hai toà'], ['phoi-canh/a1-toan-canh.webp', 'Quảng trường vòng xoay A1 nhìn từ trên cao'],
  ['phoi-canh/a1-quang-truong-ga.webp', 'Quảng trường ga S1 và tuyến metro số 1'], ['phoi-canh/a1-ga-mai-vuon.webp', 'Ga S1: mái vườn, giếng trời và ống kính dẫn khách'],
  ['phoi-canh/a1-ga-truc-hanh-chinh.webp', 'Ga S1 nhìn dọc trục Hùng Vương về Trung tâm Hành chính tập trung'], ['phoi-canh/a1-metro-hung-vuong.webp', 'Tuyến metro số 1 và hai toà Nam Mekong']];
function moCongTrinh(id) {
  const c = CT && CT.congTrinh.find(x => x.id === id); if (!c) return;
  if (state.mb) { state.mb = null; dirty = true; }
  state.de = null; state.daSel = null; state.tatCa = false; state.tab = 'metro'; state.zone = 'all'; state.ctSel = id; state.keepScroll = false;
  if (sharedRegion) { region?.clear(); state.daToa = null; state.vt = null; }
  if (VUNG || DA) { const [xa, nghieng, yaw] = c.goc || [Math.max(520, c.cao * 9), .8, T.yaw]; fly({ tx: c.tam[0], ty: W(c.tam[1]), tz: c.cao * .4, dist: sharedRegion && innerWidth < 860 ? xa * 1.35 : xa, pitch: nghieng, yaw }); syncHash(); refreshStates(); render(); return; }
  if(city && c.goc){
    state.apMa=null;state.canMa=null;state.sel=-1;state.cut=0;state.cluster=null;
    cityView(c,c.cao);syncHash();refreshStates();render();return;
  }
  // nhìn từ phía ga S1 (vòng xoay A1) về công trình
  const s1 = METRO && METRO.ga.find(g => g.loai === 'trung-tam'), nx = c.tam[0] - (s1 ? s1.tam[0] : 480), ny = -(c.tam[1] - (s1 ? s1.tam[1] : 270)), L = Math.hypot(nx, ny) || 1;
  fly({ tx: c.tam[0], ty: W(c.tam[1]), tz: c.cao * .4, dist: Math.max(420, c.cao * 4.2), pitch: .32, yaw: sharedRegion ? T.yaw : Math.atan2(-nx / L, ny / L) });
  refreshStates(); render();
  if (innerWidth < 860) { const p = $('#panel'); if (p) p.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
}
/* ---------- Lô có mã căn trên sa bàn thấp tầng (DA.loMinhHoa, từ 2.86.0) ---------- */
const TEN_LH = { LK: 'Liền kề', SL: 'Biệt thự song lập', DL: 'Biệt thự đơn lập' };
function loaiHinhLo(o) {
  if (o.lh && TEN_LH[o.lh]) return TEN_LH[o.lh];
  const ngan = Math.min(o.w, o.h);
  return ngan <= 6.5 ? 'Liền kề' : (Math.abs(o.dt) >= 380 || ngan > 12) ? 'Đơn lập' : 'Song lập';
}
// diện tích âm = chưa đọc được số ghi trên thửa, lấy diện tích đo trên bản vẽ (ước)
const dtLo = o => o.dt > 0 ? `${nf.format(o.dt)} m²` : `≈ ${nf.format(Math.abs(o.dt))} m²`;
function moLoMH(ma, op = {}) {
  const k = String(ma || '').toUpperCase().replace(/\s+/g, '');
  const matches = LO_MA.get(k);
  if (!matches) return false;
  // A code can occur in more than one subdivision. Never jump to a
  // different lot when tapping its roof or searching within its zone.
  const o = op.lot || (matches.length === 1 ? matches[0] : matches.find(lot => lot.khu === state.zone));
  if (!o) {
    const names = matches.map(lot => ZONES.find(z => z.key === lot.khu)?.name || lot.khu);
    thongBao('Mã ' + k + ' có ở nhiều phân khu. Chọn ' + names.join(' hoặc ') + ' rồi tìm lại.');
    return true;
  }
  if (state.mb) { state.mb = null; dirty = true; }
  state.loSel = o; state.zone = o.khu; state.tab = 'chon'; state.tatCa = false; state.ctSel = null; state.keepScroll = false; state.cuon = 'loThe';
  fly({ tx: o.x, ty: W(o.y), tz: 4, dist: op.fly ? 120 : Math.min(T.dist, 450), pitch: Math.min(T.pitch, .95), yaw: T.yaw });
  refreshStates(); render(); loNho();
  return true;
}
// Điện thoại: chạm lô thì giữ nguyên bản đồ trên màn hình, hiện thẻ nhỏ nổi trên sa bàn;
// bấm "Xem mẫu" mới cuộn xuống thẻ đầy đủ. Không kéo trang đi mất mỗi lần chạm (2.86.1).
function loNho() {
  let el = $('#loNho');
  if (!el) { el = document.createElement('div'); el.id = 'loNho'; el.className = 'lonho'; el.hidden = true; $('#stage').appendChild(el); }
  const o = state.loSel;
  if (!o || innerWidth >= 860) { el.hidden = true; return; }
  const L = (DA.loMinhHoa || {})[o.loai] || {}, mau = `rgb(${(L.mau || [.8, .8, .8]).map(v => Math.round(v * 255)).join(',')})`;
  el.innerHTML = `<i style="background:${mau}"></i><span><b>${esc(o.ma)}</b><small>${esc(L.ten || '')} · ${dtLo(o)}</small></span><button type="button" class="btn primary" data-xemlo="1">Xem mẫu</button><button type="button" class="x" data-donglo="1" aria-label="Đóng">×</button>`;
  el.hidden = false;
}
function loTomTat(o) {
  const L = DA.loMinhHoa[o.loai] || {};
  return `${DA.ten} · ${ZONES.find(z => z.key === o.khu)?.name || ''}\nLô ${o.ma} · ${loaiHinhLo(o)}${o.lh ? '' : ' (ước)'} · đất ${dtLo(o)}\n${L.ten || ''}\nNhờ tư vấn giá, chính sách và tình trạng lô này.`;
}
function loTheHtml(z) {
  const o = state.loSel; if (!o || o.khu !== z) return '';
  const L = DA.loMinhHoa[o.loai] || {}, mau = `rgb(${(L.mau || [.8, .8, .8]).map(v => Math.round(v * 255)).join(',')})`;
  const lay = (L.layout || []).map(x => `<figure style="margin:8px 0"><img src="${esc(x.anh)}" alt="Mặt bằng mẫu ${esc(x.ma)}" loading="lazy" data-zoom="${esc(x.anh)}" style="width:100%;border-radius:8px"><figcaption class="mute small">${esc(x.ten)} · ${esc(x.ma)}</figcaption></figure>`).join('');
  return `<div class="card" id="loThe" style="border-left:4px solid ${mau}">
    <h3 style="margin:0 0 4px">Lô ${esc(o.ma)}</h3>${o.suy ? '<p class="mute small" style="margin:0 0 6px">Mã suy theo thứ tự dãy (chữ trên bản vẽ bị che), cần đối chiếu bảng hàng.</p>' : ''}
    <table class="kv"><tbody>
      <tr><td>Phân khu</td><td class="r">${esc(ZONES.find(x => x.key === z)?.name || '')}</td></tr>
      <tr><td>Mẫu thiết kế</td><td class="r"><span class="dot" style="background:${mau};display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px"></span>${esc(L.ten || 'Chưa công bố')}</td></tr>
      <tr><td>Diện tích đất</td><td class="r">${dtLo(o)}${o.dt > 0 ? '' : ' <span class="mute small">(đo trên bản vẽ)</span>'}</td></tr>
      <tr><td>Loại hình</td><td class="r">${loaiHinhLo(o)}${o.lh ? '' : ' <span class="mute small">(ước theo kích thước lô)</span>'}</td></tr>
    </tbody></table>
    ${(L.anhs || (L.anh ? [L.anh] : [])).length ? `<figure style="margin:10px 0 0">${(L.anhs || [L.anh]).map((a, i) => `<img src="${esc(a)}" alt="Phối cảnh ${esc(L.ten)}${i ? ' ' + (i + 1) : ''}" loading="lazy" data-zoom="${esc(a)}" style="${i ? 'width:calc(50% - 3px);margin:6px 6px 0 0' : 'width:100%'};border-radius:8px;cursor:zoom-in">`).join('')}<figcaption class="mute small">Phối cảnh mẫu ${esc(L.ten)} · photobook chủ đầu tư, chạm để phóng to</figcaption></figure>` : ''}
    ${lay ? `<details class="small"><summary><b>Mặt bằng mẫu cùng phong cách</b></summary>${lay}</details>` : ''}
    <p class="mute small">${esc((DA.loThe && DA.loThe.nguon) || '')} Chưa có bảng hàng: giá và tình trạng lô hỏi trực tiếp tư vấn.</p>
    <p><button class="btn primary block" type="button" data-hoilo="${esc(o.ma)}">Hỏi lô này qua Zalo</button></p>
  </div>`;
}
// Sa bàn dựng theo dãy nhà khi chưa có mã lô (DA.loaiNha, từ 2.131.0): mỗi loại nhà một thẻ, không nêu số lượng.
function loaiNhaHtml(z) {
  const ds = DA.loaiNha && DA.loaiNha[z]; if (!ds) return '';
  return `<h3>Loại nhà trong khu</h3><p class="mute small">Dãy nhà dựng minh hoạ theo phối cảnh. Chưa có mã lô, giá và bảng hàng.</p>` + ds.map(o => {
    const L = DA.loMinhHoa[o.k] || {}, mau = `rgb(${(L.mau || [.8, .8, .8]).map(v => Math.round(v * 255)).join(',')})`;
    return `<div class="card" style="border-left:4px solid ${mau}"><b>${esc(L.ten || '')}</b><p class="small" style="margin:4px 0 0">${esc(o.mo || '')}</p>${o.anh ? `<img src="${esc(o.anh)}" alt="${esc(L.ten || '')}" loading="lazy" data-zoom="${esc(o.anh)}" style="width:100%;border-radius:8px;margin-top:8px;cursor:zoom-in">` : ''}${o.trang ? `<p style="margin:8px 0 0"><a class="btn block" href="${esc(o.trang)}" target="_top">Xem thiết kế →</a></p>` : ''}</div>`;
  }).join('');
}
function loChuGiaiHtml(z) {
  const dem = {};
  for (const t of TOWERS) if (t.loMH && t.loMH.khu === z && t.z0 === 0) dem[t.loMH.loai] = (dem[t.loMH.loai] || 0) + 1;
  const ds = Object.entries(dem).sort((a, b) => b[1] - a[1]); if (!ds.length) return '';
  return `<h3>Mẫu thiết kế · ${nf.format(ds.reduce((s, x) => s + x[1], 0))} lô có mã</h3><p class="mute small">Chạm một lô trên sa bàn hoặc nhập mã lô để xem mẫu căn.</p>${timNhanh()}
  <div class="small">${ds.map(([k, n]) => { const L = DA.loMinhHoa[k] || {}; return `<div style="display:flex;align-items:center;gap:8px;padding:3px 0"><span style="width:12px;height:12px;border-radius:3px;flex:none;background:rgb(${(L.mau || [.8, .8, .8]).map(v => Math.round(v * 255)).join(',')})"></span><span style="flex:1">${esc(L.ten || k)}</span><span class="mute">${nf.format(n)}</span></div>`; }).join('')}</div>`;
}
function hoiLoZalo(ma) {
  const o = state.loSel; if (!o || o.ma !== ma) return;
  const txt = loTomTat(o); const daChep = saoChep(txt);
  const w = window.open('https://zalo.me/' + ZALO, '_blank'); if (w) try { w.opener = null; } catch {}
  thongBao(daChep ? 'Đã chép thông tin lô ' + ma + '. Dán vào Zalo để gửi tư vấn.' : 'Mở Zalo ' + ZALO_TXT + ' và gửi mã lô ' + ma + ' cho tư vấn.');
  try { fetch('/api/tim-nha', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ kind: 'thamvan', project: DA.ten, zone: o.khu, maPhieu: 'LO-' + ma, units: [txt.replace(/\n/g, ' · ')], name: '', note: '', link: location.href, website: '', t: Math.round(performance.now()), page: location.pathname }), keepalive: true }).catch(() => {}); } catch {}
}
function phoiCanhHtml(ds, nguon) {
  return ds.map(([a, t]) => `<figure style="margin:0 0 10px"><img src="${a}" alt="${esc(t)}" loading="lazy" data-zoom="${a}" style="width:100%;border-radius:8px"><figcaption class="mute small">${esc(t)} · ${nguon}</figcaption></figure>`).join('');
}
function ctDsHtml() {
  // Đang xem một cụm ở xa (sân bay) thì đưa các công trình cùng cụm lên đầu.
  const k = CT.congTrinh.find(c => c.id === state.ctSel)?.cum;
  const ds = [...CT.congTrinh].sort((a, b) => (b.cum === k) - (a.cum === k));
  return `<div class="zones">${ds.map(c => `<button class="zone" type="button" data-ct="${esc(c.id)}" aria-pressed="${state.ctSel === c.id}"><span class="dot" style="background:#9fb3c4"></span><b>${esc(c.ten)}</b><span>${esc(c.phu)}</span></button>`).join('')}</div>`;
}
function ctAnhHtml(c) {
  const lk = c.lienKet ? `<p><a class="btn block" href="${esc(c.lienKet[0])}" target="_top">${esc(c.lienKet[1])} →</a></p>` : '';
  if (!c.anh || !c.anh.length) return lk;
  const g = c.anh.map(([a, t], i) => `<figure style="margin:0 0 10px"><img src="${esc(a)}" alt="${esc(t)}" loading="lazy" data-zoom="${esc(a)}" style="width:100%;border-radius:8px;cursor:zoom-in"><figcaption class="mute small">${esc(t)}${i === 0 && c.nguonAnh ? ' · ' + esc(c.nguonAnh) : ''} · chạm để phóng to</figcaption></figure>`).join('');
  return `${lk}<h3>Phối cảnh</h3>${g}`;
}
function metroHtml() {
  if (VUNG || DA) {
    const c = state.ctSel && CT && CT.congTrinh.find(x => x.id === state.ctSel);
    const ds = CT ? ctDsHtml() : '';
    const vt = Object.values(VTBS).map(v => `<p><button class="btn block" data-da="${esc(v.da)}">Về ${esc(v.d.ten)} →</button></p>`).join('');
    if (c) return `<p><button class="chip" data-zone="${DA ? 'all' : 'tatca'}">${DA ? '← ' + esc(DA.ten) : '← Tất cả dự án'}</button></p><h2>${esc(c.ten)}</h2><p class="mute small">${esc(c.phu)}</p><p>${esc(c.moTa)}</p>${sharedRegion ? '<p class="mute small">Mô hình minh họa, vị trí đo trên ảnh vệ tinh. Phần chưa xây có thể khác khi hoàn thành.</p>' : ''}${ctAnhHtml(c)}${sharedRegion ? '' : vt}<h3>${sharedRegion ? 'Cầu, công viên, công trình công cộng' : 'Quanh dự án'}</h3>${ds}`;
    return `<h2>Quanh dự án</h2>${ds}${vt}`;
  }
  const ct = state.ctSel && CT && CT.congTrinh.find(x => x.id === state.ctSel);
  if(city && ct) return `<p><button class="chip" data-zone="tatca">← Bản đồ vùng</button></p>
    <h2>${esc(ct.ten)}</h2><p class="small mute">${esc(ct.phu)}</p><p>${esc(ct.moTa)}</p>
    <p class="small mute">Tâm trên bản đồ có thể lệch 10–20 m. Kích thước và mặt đứng ước theo ảnh.</p>
    <p><a class="chip" target="_blank" rel="noopener noreferrer" href="https://www.google.com/maps/search/?api=1&amp;query=${ct.ll.join(',')}">Xem vị trí trên Google Maps ↗</a></p>
    ${ctAnhHtml(ct)}<p>${ct.nguon.map((url,i)=>`<a class="chip" target="_blank" rel="noopener noreferrer" href="${esc(url)}">Nguồn ${i+1}</a>`).join(' ')}</p>
    ${cityLandmarks()}${cityLandmarks(true)}`;
  const dsCT = city ? cityLandmarks() : CT ? `<h3>Công trình quanh vòng xoay A1</h3><div class="zones">${CT.congTrinh.map(c => `<button class="zone" type="button" data-ct="${esc(c.id)}" aria-pressed="${state.ctSel === c.id}"><span class="dot" style="background:#9fb3c4"></span><b>${esc(c.ten)}</b><span>${esc(c.phu)}</span></button>`).join('')}</div>` : '';
  if (ct) return `<p><button class="chip" data-ga="Ga S1">← Khu vực vòng xoay A1</button></p><h2>${esc(ct.ten)}</h2><p class="mute small">${esc(ct.phu)}</p><p>${esc(ct.moTa)}</p>
    <p class="mute small">Vị trí theo ảnh vệ tinh, khối 3D giản lược theo số tầng công bố.</p>${dsCT}
    <h3>Phối cảnh khu vực</h3>${phoiCanhHtml(PHOI_CANH_A1, 'phối cảnh chủ đầu tư')}`;
  return metroHtmlGoc() + dsCT + `<h3>Phối cảnh khu vực vòng xoay A1</h3>${phoiCanhHtml(PHOI_CANH_A1, 'phối cảnh chủ đầu tư')}`;
}
function metroHtmlGoc() {
  const s1 = METRO && METRO.ga.find(g => g.loai === 'trung-tam');
  const cach = s1 ? Math.round(Math.hypot(s1.tam[0] - 480, s1.tam[1] - 270) / 10) * 10 : null;
  return `<h2>Metro số 1 Bình Dương</h2>
  <p class="mute small">Phương án đang tham vấn cộng đồng (8/2026).</p>
  <div class="zones">${(METRO ? METRO.ga : []).map(g => `<button class="zone" type="button" data-ga="${esc(g.ten)}"><span class="dot" style="background:${g.loai === 'trung-tam' ? '#7a4fd1' : '#9aa3ad'}"></span><b>${esc(g.ten)}</b><span>${g.loai === 'trung-tam' ? 'Ga trung tâm · vòng xoay A1' : g.km > 0 ? 'cách ga S1 1,46 km' : 'đường Hùng Vương · cách ga S1 1,38 km'}</span></button>`).join('')}</div>
  <table class="kv"><tbody>
    <tr><td>Ga S1</td><td class="r">tâm vòng xoay A1, Km0+000</td></tr>
    ${cach ? `<tr><td>Từ tâm lô dự án tới tâm ga</td><td class="r">khoảng ${cach} m</td></tr>` : ''}
    <tr><td>Nhà ga S1</td><td class="r">trên cao, 3 tầng, 4 đường ray</td></tr>
    <tr><td>Diện tích khu ga S1</td><td class="r">khoảng 0,98 ha</td></tr>
    <tr><td>Toàn tuyến S1 – S17</td><td class="r">30,66 km · 19 ga trên cao</td></tr>
    <tr><td>Kết nối</td><td class="r">TP.HCM, Đồng Nai, sân bay Long Thành</td></tr>
  </tbody></table>
  <h3>Phối cảnh</h3>
  <div>${PHOI_CANH.map(([a, t]) => `<figure style="margin:0 0 10px"><img src="${a}" alt="${esc(t)}" loading="lazy" data-zoom="${a}" style="width:100%;border-radius:8px"><figcaption class="mute small">${esc(t)} · phối cảnh chủ đầu tư</figcaption></figure>`).join('')}
  <figure style="margin:0 0 10px"><img src="phoi-canh/ga-s1-bao-cao.webp" alt="Phối cảnh ga S1 trong báo cáo tham vấn" loading="lazy" data-zoom="phoi-canh/ga-s1-bao-cao.webp" style="width:100%;border-radius:8px"><figcaption class="mute small">Phối cảnh ga S1 · báo cáo tham vấn Tuyến 1</figcaption></figure></div>
  <p class="mute small">Nguồn: báo cáo tham vấn cộng đồng Tuyến 1 Bình Dương tại phường Bình Dương, 27/08/2026. Khối ga và đoàn tàu trên sa bàn là minh hoạ theo phương án tham vấn.</p>
  <p><button class="btn block" data-tab="chon">← Chọn căn</button></p>`;
}
function tienIchHtml() {
  return `<div class="row"><button class="btn" data-detang="1">Mặt bằng tầng 1 · thương mại</button><button class="btn" data-detang="2">Tầng 2 · văn phòng</button></div>
  <details class="small"><summary><b>Tiện ích khối đế tầng 1–2</b></summary><div>
    ${[['phoi-canh/tien-ich-tang-1.webp', 'Tầng 1'], ['phoi-canh/tien-ich-tang-2.webp', 'Tầng 2'], ['phoi-canh/tien-ich-tong-the.webp', 'Tổng thể tiện ích']].map(([a, t]) => `<figure style="margin:8px 0"><img src="${a}" alt="Mặt bằng tiện ích ${t}" loading="lazy" data-zoom="${a}" style="width:100%;border-radius:8px"><figcaption class="mute small">${t}</figcaption></figure>`).join('')}</div></details>`;
}
function toaHtml(z) {
  const o = ZONES.find(x => x.key === z);
  return `<p><button class="chip" data-zone="all">← Toàn dự án</button></p><h2>${esc(o.name)}</h2><p class="mute small">${esc(o.sub)}</p>
  ${MB && MB[z] && !MB[z].mb.length && !(DA && DA.loMinhHoa) ? `<div class="note small">${esc(o.sub)}. Chưa có mặt bằng tầng và bảng hàng.</div>` : ''}<div class="card mbmo"${MB && MB[z] && !MB[z].mb.length ? ' hidden' : ''}><b>Bóc tầng, chọn căn trên mặt bằng</b><span class="mute small">Mặt bằng từng tầng dán lên khối 3D. Chạm vào căn để xem layout và giá.</span><button class="btn primary" data-mbtang="${tangMacDinh()}" data-mbkhu="${z}">Mở tầng ${tangMacDinh()}</button></div>
  ${DA ? '' : '<div class="row"><button class="btn" data-detang="1">Khối đế tầng 1 · thương mại</button><button class="btn" data-detang="2">Tầng 2 · văn phòng</button></div>'}
  ${DA && DA.loMinhHoa ? loTheHtml(z) + loChuGiaiHtml(z) + loaiNhaHtml(z) : ''}
  ${canHoHtml(z)}
  <p><a class="btn block" href="${esc(DU_AN.nmk.bai)}" target="_top">Hồ sơ dự án →</a></p>`;
}
/* ---------- Artisan Park: chọn căn trên sa bàn chung Thành phố mới ---------- */
// Chính sách theo bảng tính Artisan Park: chiết khấu theo phương thức (PT02 2%, PT03 5%), VAT 10% chỉ trên phần nhà.
const AP_PT = [['PT01', 'Cam kết cho thuê 4%/năm × 4 năm', 0], ['PT02', 'Thanh toán chuẩn', .02], ['PT03', 'Thanh toán nhanh', .05], ['PT04', 'Linh hoạt 36 tháng', 0], ['PT05', 'Nhàn rỗi 60 tháng', 0]];
const AP_BUCKET = { GRR: [0], CN: [1, 2, 3], '60': [4], ALL: [0, 1, 2, 3, 4] };
function apPTDuoc(q) {
  const a = (AP_BUCKET[q.pt] || AP_BUCKET.ALL).slice();
  if (q.tt === 'con' && !a.includes(4)) a.push(4);   // căn trống được thêm PT05
  if (!a.includes(3)) a.push(3);                     // PT04 mở cho mọi căn
  return a.sort((x, y) => x - y);
}
// Lô Artisan dưới dạng căn cho bộ tính: giá trước VAT là giá niêm yết, tiền sử dụng đất không chịu VAT, phương thức theo quỹ
function apO(l) {
  const q = l.q;
  return { ma: l.ma, khu: 'artisan', toa: l.lo.toUpperCase(), tang: String(q.tang), so: String(l.so), loai: l.loai, thongThuy: q.san, k: { gia: q.gia }, khongVat: q.sdd, ptDuoc: apPTDuoc(q).map(i => 'pt0' + (i + 1)) };
}
function apGiaPT(q, i) { const pre = q.gia * (1 - AP_PT[i][2]); return pre + Math.max(0, pre - q.sdd) * .1; }
const apTT = (q) => !q ? ['Ngoài quỹ đại lý', ''] : q.tt === 'con' ? ['Còn hàng', 'trong'] : q.tt === 'ckt' ? ['Còn · cam kết thuê', 'trong'] : q.tt === 'lock' ? ['Đang khoá', 'coc'] : ['Đã bán', 'coc'];
const apBT = (ma, pt) => `/assets/tools/artisan-park-bang-tinh/?can=${encodeURIComponent(ma)}${pt != null ? '&pt=' + pt : ''}`;
function moArtisan(ma, o = {}) {
  const l = apLo(String(ma || '').toUpperCase().trim()); if (!l) return false;
  if (state.mb) { state.mb = null; dirty = true; }
  if(city){state.cluster=null;state.ctSel=null;}
  state.de = null; state.daSel = null; state.tatCa = false; state.sel = -1; state.canMa = null; state.apMa = l.ma; state.zone = 'artisan'; state.tab = 'can'; state.keepScroll = false; state.cuon = 'theCan';
  if (o.fly !== false) fly({ tx: l.tam[0], ty: W(l.tam[1]), tz: 6, dist: innerWidth < 860 ? 190 : 165, pitch: .86, yaw: T.yaw });
  refreshStates(); render(); syncHash();
  if (innerWidth < 860 && o.cuon !== false) { const p = $('#panel'); if (p) p.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
  return true;
}
function apChon(ma) {
  const l = apLo(ma); if (!l) return;
  const q = l.q, k = 'ap:' + l.ma, g = apGiaVAT(q);
  const sub = [AP_TEN[l.loai], q && q.dat ? m2(q.dat) + ' đất' : '', g ? 'giá niêm yết ' + tien(g) : 'chưa có giá, nhờ tư vấn kiểm tra'].filter(Boolean).join(' · ');
  toggleCart(k, 'Artisan Park · ' + l.ma, sub, { ma: l.ma, duAn: 'artisan' });
  if (inCart(k)) thongBao(`Đã chọn ${l.ma}. Bấm "Chat Zalo với tư vấn" ở cuối khung khi sẵn sàng.`);
}
function apCardHtml(l) {
  const q = l.q, [ttTen, ttCls] = apTT(q), chon = inCart('ap:' + l.ma), d = (ART.day || []).find(x => x.ten === l.lo);
  let h = `<div class="card cancard" id="theCan"><p class="mute small">Artisan Park · dãy ${esc(l.lo.toUpperCase())}${d ? ` (lô ${d.tu}–${d.den})` : ''} · lô số ${l.so}</p>
    <h3>${esc(l.ma)} · ${esc(AP_TEN[l.loai])}</h3><p>${ttCls ? `<span class="tt ${ttCls}">${esc(ttTen)}</span>` : `<span class="mute small">${esc(ttTen)}</span>`}${q && q.maMB ? ` <span class="mute small">· ký hiệu trên mặt bằng ${esc(q.maMB)}</span>` : ''}</p>`;
  if (!q) {
    h += `<div class="note small">Lô này không nằm trong quỹ đại lý đang mở. Chọn để tham vấn nếu anh/chị muốn tìm căn thứ cấp hoặc căn tương tự.</div>`;
  } else {
    const g = apGiaVAT(q);
    h += `<table class="kv"><tbody>
      <tr><td>Loại căn</td><td class="r">${esc(q.loaiCan || l.loai)} · ${q.tang} tầng</td></tr>
      ${q.dat ? `<tr><td>Diện tích đất</td><td class="r">${m2(q.dat)}</td></tr>` : ''}
      ${q.san ? `<tr><td>Diện tích sàn</td><td class="r">${m2(q.san)}</td></tr>` : ''}
      <tr><td>Giá bán trước VAT</td><td class="r">${soVN(q.gia)}</td></tr>
      <tr><td>Trong đó tiền sử dụng đất (không chịu VAT)</td><td class="r">${soVN(q.sdd)}</td></tr>
      <tr><td>Giá niêm yết gồm VAT</td><td class="r"><b>${soVN(Math.round(g))}</b></td></tr>
    </tbody></table>`;
    if (apCon(q)) {
      // giá cuối từng phương thức, phiếu tính giá và cân đối tài chính ngay trong thẻ (khung Nam Mekong, PROJECT_RULES §16.4)
      const pol = chinhSach('artisan');
      if (pol) h += ptttHtml(apO(l), pol).replace('Giá từ theo đơn giá thấp nhất của trục căn; tư vấn xác nhận giá đúng căn.', 'Giá gồm VAT, chỉ trừ chiết khấu của phương thức. Ưu đãi cộng thêm (booking, gói nội thất, nhóm khách, ký HĐMB, mua sỉ) áp trong bản tính.');
      h += `<p><a class="btn block" href="${apBT(l.ma)}" target="_blank" rel="noopener">Mở bản tính đầy đủ: ưu đãi cộng thêm, tiến độ, vay ↗</a></p>`;
    } else h += `<div class="note small">Căn này ${q.tt === 'daban' ? 'đã bán' : 'đang khoá'} trong quỹ đại lý. Chọn để tham vấn nếu muốn hỏi căn tương tự hoặc căn thứ cấp.</div>`;
  }
  h += `<div class="row"><button class="btn ${chon ? '' : 'primary'}" data-apchon="${esc(l.ma)}">${chon ? '✓ Đã chọn để tham vấn · bỏ chọn' : 'Chọn căn này để tham vấn'}</button></div>
    <p class="mute small">Chủ căn này muốn bán hoặc cho thuê? <button class="lk" data-mbky="Artisan Park ${esc(l.ma)}">Ký gửi căn</button></p></div>
    <p><a class="btn block" href="${DU_AN.artisan.bai}" target="_top">Hồ sơ dự án Artisan Park →</a></p>`;
  return h;
}
function apDsHtml() {
  if (!ART) return '<h2>Artisan Park</h2><p class="mute">Đang tải dữ liệu…</p>';
  const quy = ART.lo.filter(l => l.q), con = quy.filter(l => apCon(l.q));
  const loc = quy.filter(l => (!state.apLoai || l.loai === state.apLoai) && (state.apTT !== 'con' || apCon(l.q)))
    .sort((a, b) => (apCon(b.q) - apCon(a.q)) || a.q.gia - b.q.gia);
  const gMin = con.length ? Math.min(...con.map(l => apGiaVAT(l.q))) : null;
  return `<p><button class="chip" data-zone="all">← Toàn cảnh Thành phố mới</button></p><h2>Artisan Park</h2>
  <p class="mute small">Gamuda Land · đường Lê Hoàn · 349 căn nhà phố 3 tầng và shophouse 4 tầng · cụm K5 đang xây, các cụm khác đã bàn giao. Trên sa bàn: ${nf.format(ART.lo.length)} lô theo mặt bằng phân lô; căn còn trong quỹ đại lý có dấu màu trên nóc; cụm K5 (57 căn) dựng hình theo mặt bằng, chưa chọn được.</p>
  <div class="zones"><div class="zone"><span class="dot" style="background:${rgb(AP_MAU.TH)}"></span><b>Nhà phố 3 tầng</b><span>${con.filter(l => l.loai === 'TH').length} căn còn trong quỹ</span></div><div class="zone"><span class="dot" style="background:${rgb(AP_MAU.SH)}"></span><b>Shophouse 4 tầng</b><span>${con.filter(l => l.loai === 'SH').length} căn còn trong quỹ</span></div></div>
  <form class="timcan" data-aptim="1" role="search"><label class="sr" for="apTim">Nhập mã căn Artisan</label><input id="apTim" name="ma" placeholder="Mã căn, ví dụ G9C1.215" autocomplete="off" maxlength="12"><button class="btn" type="submit">Mở căn</button></form>
  <h3 id="roGia">Rổ giá Artisan Park</h3>
  <p class="mute small">Quỹ đại lý ${quy.length} căn, còn ${con.length}${gMin ? ` · giá niêm yết từ ${tien(gMin)}` : ''} (gồm VAT, bảng giá 17/11/2026). Chạm một căn để xem giá cuối theo phương thức thanh toán.</p>
  <div class="canloc">
    <label class="small">Loại căn<select data-aploc="apLoai"><option value="">Tất cả</option><option value="TH"${state.apLoai === 'TH' ? ' selected' : ''}>Nhà phố 3 tầng</option><option value="SH"${state.apLoai === 'SH' ? ' selected' : ''}>Shophouse 4 tầng</option></select></label>
    <label class="small">Tình trạng<select data-aploc="apTT"><option value="con"${state.apTT === 'con' ? ' selected' : ''}>Còn hàng</option><option value=""${state.apTT !== 'con' ? ' selected' : ''}>Cả quỹ</option></select></label>
  </div>
  ${loc.length ? `<table class="rogia"><thead><tr><th>Căn</th><th class="r">Giá niêm yết</th><th></th></tr></thead><tbody>
  ${loc.map(l => { const [tt] = apTT(l.q); return `<tr data-apmo="${esc(l.ma)}" tabindex="0"><td><b>${esc(l.ma)}</b><span class="mute small">${esc(AP_TEN[l.loai])}${l.q.dat ? ' · ' + m2(l.q.dat) + ' đất' : ''}${apCon(l.q) ? '' : ' · ' + tt}</span></td>
    <td class="r">${apCon(l.q) ? `<b>${tien(apGiaVAT(l.q))}</b>` : '<span class="mute">—</span>'}</td><td class="r">${inCart('ap:' + l.ma) ? '<span class="da" title="Đã chọn để tham vấn">✓</span>' : '<span class="mo">›</span>'}</td></tr>`; }).join('')}
  </tbody></table>` : '<div class="note">Không có căn nào khớp bộ lọc.</div>'}
  <p><a class="btn block" href="${DU_AN.artisan.bai}" target="_top">Hồ sơ dự án Artisan Park →</a></p>`;
}
function shopHtml() {
  const S = window.NMK_SH; if (!S) return '';
  const g = (c, v) => (c.m2 * v / 1e9).toFixed(2).replace('.', ',');
  return `<h3>Giá shophouse, chưa VAT</h3><p class="mute small">Giá min ${S.giaMin / 1e6}, giá max ${S.giaMax / 1e6} triệu/m². Dấu ≈ là diện tích tạm đo. Bấm một căn để mở bản tính.</p>
  <table style="width:100%;border-collapse:collapse;font-size:13px">${S.can.map(c => { const n = String(c.so).padStart(2, '0'); return `<tr style="border-top:1px solid rgba(128,128,128,.3)"><td style="padding:9px 4px"><a href="../nam-mekong-bang-tinh/?can=${c.toa}.1.TMDV${n}" target="_top" style="color:inherit"><b>TMDV ${n}</b></a> · ${c.toa}</td><td style="padding:9px 4px;text-align:right">${c.tam ? '≈' : ''}${String(c.m2).replace('.', ',')} m²</td><td style="padding:9px 4px;text-align:right;white-space:nowrap">${g(c, S.giaMin)} – ${g(c, S.giaMax)} tỷ</td></tr>`; }).join('')}</table>`;
}
function deHtml() {
  const t = state.de, d = DE[t], k = 'tm:tang-' + t;
  return `<p><button class="chip" data-dedong="1">← Hiện đủ khối</button></p><h2>Khối đế · ${d.ten}</h2>
  <p>${esc(d.mo)}.</p>
  <div class="row"><button class="btn${t === '1' ? ' primary' : ''}" data-detang="1">Tầng 1 · thương mại</button><button class="btn${t === '2' ? ' primary' : ''}" data-detang="2">Tầng 2 · văn phòng</button></div>
  <p class="mute small">Mặt bằng của chủ đầu tư dán trên mặt cắt khối đế, diện tích ghi trên từng căn là diện tích thông thuỷ (DTTT). Bấm đúp để phóng to, kéo để xem các mặt.</p>
  <div class="row"><button class="btn ${inCart(k) ? '' : 'primary'}" data-tmchon="${t}">${inCart(k) ? '✓ Đã chọn để tham vấn · bỏ chọn' : 'Hỏi giá thuê, mua mặt bằng ' + (t === '1' ? 'thương mại' : 'văn phòng')}</button></div>
  ${t === '1' ? shopHtml() : ''}
  <p><button class="btn block" data-mbtang="3" data-mbkhu="g1">Lên tầng 3 · căn hộ toà G1</button></p>`;
}
// Shared city camera. The outside links never enter the bounds of the New City overview.
const areas={
  midori:['Midori Park',-441,-577,995,['the-ten','the-nest','the-glory','haruka']],
  sora:['SORA gardens',-495,2010,963,['sora-1','sora-2','sora-3']],
  sycamore:['Sycamore',-835,1961,1480,['the-orchard','orchard-hill','orchard-heights','orchard-grand','orchard-mansion','orchard-collection']],
  harmonie:['The Harmonie',-3320,2969,520,['the-harmonie']]
};
// Show the overview links on small screens without overriding a manual choice.
function cityLabels(overview){
  if(!state.manualLabels && coarseScreen && innerWidth<860)state.hideLabels=!overview;
}
function cityView(d,height) {
  cityLabels(false);
  const [distance,pitch,yaw]=d.goc,aspect=canvas.clientWidth/Math.max(1,canvas.clientHeight);
  fly({tx:d.tam[0],ty:W(d.tam[1]),tz:height*.43,dist:distance*Math.max(1,.88/Math.max(.5,aspect)),yaw,pitch});
}
function cityArea(key){
  cityLabels(true);
  const [,x,y,dist]=areas[key];
  Object.assign(state,{cluster:key,ctSel:null,daSel:null,apMa:null,canMa:null,tatCa:true,
    zone:'all',mb:null,de:null,tab:'chon',cut:0,sel:-1,keepScroll:false});
  fly({tx:x,ty:W(y),tz:25,dist:dist*Math.max(1,.91*canvas.clientHeight/canvas.clientWidth),pitch:.98,yaw:0});
  syncHash();refreshStates();render();
}
function cityLandmarks(outside=false){
  const list=(CT?.congTrinh||[]).filter(c=>!!c.ngoaiVung===outside);
  return `<h3>${outside?'Ngoài Thành phố mới':'Công trình mốc'}</h3><div class="zones">
    ${outside?'':'<button type="button" class="zone" data-ga="Ga S1"><span class="dot" style="background:#9871ce"></span><b>Vòng xoay WTC · A1</b><span>Ga S1 · phương án tham vấn</span></button>'}
    ${list.map(c=>`<button class="zone" type="button" data-ct="${c.id}" aria-pressed="${state.ctSel===c.id}"><span class="dot" style="background:#99bbba"></span><b>${esc(c.ten)}</b><span>${esc(c.phu)}</span></button>`).join('')}</div>`;
}
function cityDirectory(){
  const key=state.cluster, area=areas[key];
  return `<h2>${area?area[0]:'Thành phố mới Bình Dương'}</h2>
    ${area?'<p><button class="chip" data-zone="tatca">← Bản đồ vùng</button></p>':''}
    <p class="mute small">Chọn công trình để xem gần. Mặt đứng và cảnh quan được mô phỏng theo tư liệu từng dự án.</p>
    ${area?'':cityLandmarks()}
    ${key==='sora'?'<p><button class="chip" data-ct="aeon-sora">AEON · SORA gardens SC</button></p>':''}
    <h3>Dự án và phân khu</h3>${dsDuAnHtml()}
    ${area?'':cityLandmarks(true)+'<p class="mute small">Habitat Grand đang chờ xác nhận vị trí và hồ sơ thiết kế.</p>'}`;
}
if(city)document.addEventListener('click',e=>{
  const key=e.target.closest('[data-cum]')?.dataset.cum;
  if(key && Object.hasOwn(areas,key))cityArea(key);
});
function moDuAn(id, toa, code, floor) {
  const d = daCua(id); if (!d) return false;
  region?.clear();
  state.daToa = toa || null; state.vt = null;
  if (state.mb) { state.mb = null; dirty = true; }
  state.de = null; state.apMa = null; state.canMa = null; state.sel = -1; state.ctSel = null; state.zone = 'all'; state.daSel = id; state.tab = 'duan'; state.keepScroll = false; vtSan(id);
  const cao = d.loai === 'thap' ? daCao(Math.max(...d.tang)) : 12;
  if(city && d.goc){state.cluster=null;state.tatCa=false;state.cut=0;cityView(d,cao)}
  else if (VUNG && d.goc) { state.tatCa = false; fly({ tx: d.tam[0], ty: W(d.tam[1]), tz: 0, dist: d.goc[0] * Math.max(1, 1.15 / Math.max(.45, canvas.clientWidth / Math.max(1, canvas.clientHeight))), pitch: d.goc[1], yaw: d.goc[2] }); }
  else fly({ tx: d.tam[0], ty: W(d.tam[1]), tz: cao * .3, dist: d.detail ? Math.max(265,340/Math.max(.45,canvas.clientWidth/canvas.clientHeight)) : Math.max(300, cao * 4 + 160), pitch: d.detail ? .47 : .62, yaw: T.yaw });
  syncHash(); refreshStates(); render();
  if (d.detail && (toa || code)) region?.load(d,toa,code,floor);
  if (!city && !sharedRegion && innerWidth < 860) { const p = $('#panel'); if (p) p.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
  return true;
}
function dsDuAnHtml() {
  if (sharedRegion && DAN) {
    const rows = flag=>DAN.duAn.filter(d=>!!d.featured===flag).map(d=>`<button class="zone" type="button" data-da="${esc(d.id)}" aria-pressed="${state.daSel===d.id}"><span class="dot" style="background:${rgb(d.toa?.[0]?.mau || [.65,.71,.72])}"></span><b>${esc(d.ten)}</b><span>${d.saBan?'Xem tháp và mặt bằng':esc(d.cdt||'Vị trí tham khảo')}</span></button>`).join('');
    return `<div class="zones">${rows(true)}</div><details><summary>Dự án và phân khu lân cận</summary><div class="zones">${rows(false)}</div></details>`;
  }
  if (DA) return `<div class="zones">${ZONES.filter(z => z.key !== 'all').map(z => `<button class="zone" type="button" data-zone="${z.key}"><span class="dot" style="background:${z.col}"></span><b>${esc(z.name)}</b><span>${esc(z.sub)}</span></button>`).join('')}</div>`;
  if (VUNG) return `<div class="zones">${(DAN ? DAN.duAn : []).map(d => `<button class="zone" type="button" data-da="${esc(d.id)}" aria-pressed="${state.daSel === d.id}"><span class="dot" style="background:${rgb(d.mau || DA_MAU[d.cdt] || [.8, .8, .8])}"></span><b>${esc(d.ten)}</b><span>${esc([d.cdt, d.tt].filter(Boolean).join(' · '))}</span></button>`).join('')}</div>`;
  const area=city && areas[state.cluster];
  if(area)return `<div class="zones">${DAN.duAn.filter(d=>area[4].includes(d.id)).map(d=>`<button type="button" class="zone" data-da="${d.id}"><span class="dot" style="background:#adc7bc"></span><b>${esc(d.ten)}</b><span>${esc(d.cdt)}</span></button>`).join('')}</div>`;
  return `<div class="zones"><button class="zone" type="button" data-zone="g1"><span class="dot" style="background:#d39a5b"></span><b>Nam Mekong Grand Plaza</b><span>Có giỏ hàng · chọn căn, giá, bản tính</span></button>
    <button class="zone" type="button" data-zone="artisan"><span class="dot" style="background:#7fb08c"></span><b>Artisan Park</b><span>Có giỏ hàng · chọn căn, giá, bản tính</span></button>
    ${(DAN ? DAN.duAn : []).map(d => `<button class="zone" type="button" data-da="${esc(d.id)}" aria-pressed="${state.daSel === d.id}"><span class="dot" style="background:${rgb(DA_MAU[d.cdt] || [.8, .8, .8])}"></span><b>${esc(d.ten)}</b><span>${esc(d.cdt)} · ${esc(d.tt)}</span></button>`).join('')}</div>`;
}
// Phân khu và toà của dự án vùng (du-an.json > phanKhu, toa); toà vừa chạm trên sa bàn được đánh dấu.
function daPhanKhuHtml(d) {
  if (!d.phanKhu) return '';
  return d.phanKhu.map(pk => {
    const ds = (d.toa || []).filter(o => o.phanKhu === pk.id);
    return `<div class="card"><b>${esc(pk.ten)}</b>${pk.mo ? `<p class="mute small">${esc(pk.mo)}</p>` : ''}${ds.length ? `<p class="small">${ds.map(o => `<span class="chip"${state.daToa === o.ten ? ' aria-pressed="true"' : ''}>${esc(o.nhan || 'Tháp ' + o.ten)}${o.mo ? ' · ' + esc(o.mo) : ''}</span>`).join(' ')}</p>` : ''}</div>`;
  }).join('');
}
/* ---------- bóc tầng dự án trên sa bàn vùng ----------
   Mỗi dự án khai canBoc trong du-an.json → <vùng>/<dự án>-can.json (scripts tạo từ bản tính dự án): nhóm tầng, ảnh mặt bằng
   thật, khung đặt ảnh (mét Đông/Bắc so với ll dự án, góc từ hướng Đông), đường bao trên ảnh (vien), vị trí từng căn.
   Căn dạng mảng [mẫu, sàn, sử dụng, x%, y%, (duplex…)] (Norton Park, giá theo khung) hoặc đối tượng {m, t, s, d, x, y, pes}
   (giá theo giỏ hàng gioHang). maMau: mẫu mã căn của bản tính, vd "{toa}.{tang}.{so}" hoặc "{toa}.{tang2}.{so}". */
const VTBS = {};
let VTB = null;
const vtTex = { tex: null, key: null, anh: {} };
const vtBat = () => !!(VTB && state.vt && state.daSel === VTB.da);
const vtNha = () => !!(VTB && VTB.lo && state.vt && state.vt.nha);   // khu thấp tầng: chọn lô ngay trên nhà 3D, không cắt mô hình
// Mục tham vấn ở sa bàn vùng (dự án, căn): dựng lại từ dữ liệu, bỏ mã không có thật. Mã căn bóc tầng có dạng vt:<mã>.
const vungXem = (c) => c.k.startsWith('vt:') ? `<button class="chip" data-vtxem="${esc(c.k.slice(3))}">Xem căn</button>` : region.reopen(c) || '';
const vtTim = (ma) => { for (const v of Object.values(VTBS)) { const m = vtTach(ma, v); if (m) return { v, m }; } return null; };
function mucVung(k) {
  if (typeof k !== 'string' || !k.startsWith('vt:')) return region.entry(k);
  const f = vtTim(k.slice(3)); if (!f) return null;
  const c = vtNhomV(f.v, f.m.tang).can[f.m.toa][f.m.so], dt = c.s || c.d;
  return { k: 'vt:' + f.m.ma, label: `${f.v.d.ten} · ${f.m.ma}`, sub: `${f.v.loai?.[c.t] || c.t}${dt ? ` · ${dt.toLocaleString('vi-VN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })} m²` : ''}` };
}
// Dự án khai moSan: mở dự án là chạm được từng nhà ngay, không qua nút "Xem mã lô".
function vtSan(id) { const v = VTBS[id]; if (!v?.moSan) return false; VTB = v; state.vt = { tang: v.dsTang[0], sel: null, hover: null, khac: null, nha: true }; return true; }
function vtMoThang(id, x, y, touch) {
  if (state.daSel === id || !VTBS[id]?.moSan || C.dist > 700) return false;
  const cu = [VTB, state.vt, state.daSel]; vtSan(id); state.daSel = id; const m = vtHit(x, y);
  if (!m || !m.ma && m.khac == null) { [VTB, state.vt, state.daSel] = cu; return false; }
  state.de = null; state.apMa = null; state.canMa = null; state.sel = -1; state.ctSel = null; state.tatCa = false; state.zone = 'all';
  if (m.ma) chonCanVung(m.ma, touch); else chonKhacVung(m.khac); refreshStates(); return true;
}
function chonKhacVung(i) { state.vt.khac = i; state.vt.sel = null; state.tab = 'duan'; state.keepScroll = false; state.cuon = 'theVT'; dirty = true; syncHash(); render(); }
function vtDung(id) { const v = VTBS[id]; if (v) VTB = v; return v || null; }
function vtCao(t) { return VTB?.cao?.[t] ?? (t <= 1 ? 0 : daCao(t - 1)); }   // mặt sàn tầng t (m)
const vtTenTang = (t) => VTB && VTB.tenTang && VTB.tenTang[t] ? `${t} (${VTB.tenTang[t]})` : String(t);
function vtChuanBi(v) {
  const d = v.d, ds = [];
  for (const o of d.toa || []) if (!v.phanKhu || o.phanKhu === v.phanKhu) for (const [e, n] of o.hop) ds.push([d.tam[0] + e, W(d.tam[1] - n)]);
  v.tam = ds.length ? [ds.reduce((a, p) => a + p[0], 0) / ds.length, ds.reduce((a, p) => a + p[1], 0) / ds.length] : [d.tam[0], W(d.tam[1])];
  v.dsTang = [...new Set(v.nhom.flatMap(g => g.tang))].sort((a, b) => a - b);
  v.maMau = v.maMau || '{toa}.{tang}.{so}';
  v.tra = new Map(); for (const g of v.nhom) for (const t of g.tang) for (const toa in g.can) for (const so in g.can[toa]) v.tra.set(vtMa(toa, t, so, v).toUpperCase(), { toa, tang: t, so });
}
const vtXY = (r) => Array.isArray(r) ? [r[3], r[4]] : [r.x, r.y];
const vtSoSort = (a, b) => a.localeCompare(b, 'en', { numeric: true });
const vtHien = (ma) => String(ma).split(':').pop();   // bỏ tiền tố dự án khi hiển thị
function vtMa(t, tang, so, v = VTB) { tang = v.nhanTang?.[t]?.[tang] ?? tang; return v.maMau.replace('{toa}', t).replace('{tang2}', String(tang).padStart(2, '0')).replace('{tang}', tang).replace('{so}', so); }
function vtNhomV(v, t) { return v && t ? v.nhom.find(g => g.tang.includes(+t)) : null; }
function vtNhom(t) { return vtNhomV(VTB, t || (state.vt && state.vt.tang)); }
function vtTach(ma, v = VTB) {
  if (!v) return null;
  const co = v.tra?.get(String(ma).toUpperCase()); if (co) return { ...co, ma: vtMa(co.toa, co.tang, co.so, v) };
  const p = String(ma).toUpperCase().split('.'); if (p.length !== 3) return null;
  const toa = p[0], tang = parseInt(p[1], 10), g = vtNhomV(v, tang); if (!g || !g.can[toa]) return null;
  const so = Object.keys(g.can[toa]).find(k => k.toUpperCase() === p[2] || (/^\d+$/.test(p[2]) && /^\d+$/.test(k) && +k === +p[2]));
  return so == null ? null : { toa, tang, so, ma: vtMa(toa, tang, so, v) };
}
// --- riêng dạng Norton Park: mẫu căn và khung giá thị trường của bản tính
const vtMauKey = (c) => String(c).toUpperCase().replace(/ /g, '.').replace(/(\.PES)\.?\d$/, '$1');
function vtLoai(code) {
  const s = String(code).toUpperCase(), k = s.split('.')[0];
  const b = k === 'ST1' ? 'Studio' : k[0] === 'A' ? '1PN+' : k === 'B2' ? '2PN+' : k[0] === 'B' ? '2PN' : k[0] === 'C' ? '3PN' : k[0] === 'D' ? 'Duplex' : 'Căn hộ';
  return b + (/PES/.test(s) ? ' sân vườn' : '');
}
function vtNhomGia(code) {
  const s = String(code).toUpperCase(); if (/PES|^SH/.test(s)) return null;
  const k = s.split('.')[0];
  return k === 'ST1' ? 'st' : k === 'D2' ? 'dx' : k[0] === 'A' ? 'pn1' : k[0] === 'B' ? 'pn2' : k[0] === 'C' ? 'pn3' : null;
}
// Khoảng giá: đơn giá = giá ÷ diện tích cùng đầu khoảng, nhân diện tích căn.
function vtGia(toa, code, dt) {
  const cat = vtNhomGia(code), row = cat && VTB.gia && VTB.gia[toa] && VTB.gia[toa][cat]; if (!row) return null;
  return [0, 1].map(i => row.p[i] * 1e9 / row.dt[i] * dt);
}
function vtCan(ma) {
  const m = vtTach(ma); if (!m) return null;
  const r = vtNhom(m.tang).can[m.toa][m.so];
  if (Array.isArray(r)) {
    const dup = r.length > 5, mau = (VTB.mau || {})[vtMauKey(r[0])] || {};
    const san = dup ? +(r[1] + r[5]).toFixed(2) : r[1], sd = dup ? +(r[2] + r[6]).toFixed(2) : r[2];
    return { ...m, mauMa: r[0], loai: vtLoai(r[0]), san, sd, dup: dup ? [r[1], r[5]] : null, mau, gia: vtGia(m.toa, r[0], san) };
  }
  const gh = VTB.gioHang && VTB.gioHang[m.ma], t = gh ? gh.t : r.t;
  return { ...m, mauMa: r.m, loai: (VTB.loai && VTB.loai[t]) || t, san: gh ? gh.s : r.s, sd: gh ? gh.d : r.d, pes: r.pes || null, ghi: r.ghi, dt: r.dt, dat: r.dat, dh: r.dh, xd: r.xd, mau: (VTB.mau || {})[r.m] || {}, gio: gh || null, gia: null };
}
const vtTy = (v) => (v / 1e9).toLocaleString('vi-VN', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
const vtTy2 = (v) => (v / 1e9).toLocaleString('vi-VN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
function vtAnh(g) {
  const key = g.anh; let a = vtTex.anh[key]; if (a) return a.ok ? a.im : null;
  a = vtTex.anh[key] = { ok: false, im: new Image() };
  a.im.onload = () => { a.ok = true; vtTex.key = null; dirty = true; }; a.im.src = g.anh; return null;
}
// Ảnh dán lên mặt cắt: mặt bằng thật cắt theo đường bao, mã căn; căn đang mở bán (giỏ hàng), căn đang chọn, căn chọn tham vấn.
function vtDungTex(g) {
  const st = state.vt, key = [VTB.da, g.id, st.tang, st.sel, st.hover, st.khac, !!st.nha, state.cart.map(c => c.k).join()].join('|');
  if (vtTex.key === key && vtTex.tex) return true;
  if (VTB.lo) return vtDungLo(g, key);
  const im = vtAnh(g); if (!im) return false;
  const k = Math.min(1.5, Math.min(4096, gl.getParameter(gl.MAX_TEXTURE_SIZE)) / Math.max(g.rong, g.cao)), cw = Math.round(g.rong * k), ch = Math.round(g.cao * k);
  const cv = document.createElement('canvas'); cv.width = cw; cv.height = ch; const x = cv.getContext('2d');
  x.drawImage(im, 0, 0, cw, ch);
  const mk = document.createElement('canvas'); mk.width = cw; mk.height = ch; const m = mk.getContext('2d');
  m.fillStyle = m.strokeStyle = '#000'; m.lineWidth = 2 * k; m.lineJoin = 'round';
  for (const p of Object.values(g.vien)) { m.beginPath(); p.forEach(([a, b], i) => i ? m.lineTo(a * k, b * k) : m.moveTo(a * k, b * k)); m.closePath(); m.fill(); m.stroke(); }
  if (g.lo) { m.globalCompositeOperation = 'destination-out'; for (const p of g.lo) { m.beginPath(); p.forEach(([a, b], i) => i ? m.lineTo(a * k, b * k) : m.moveTo(a * k, b * k)); m.closePath(); m.fill(); } }
  x.globalCompositeOperation = 'destination-in'; x.drawImage(mk, 0, 0); x.globalCompositeOperation = 'source-atop';
  x.textAlign = 'center'; x.textBaseline = 'middle';
  for (const t in g.can) for (const n in g.can[t]) {
    const [xp, yp] = vtXY(g.can[t][n]), ma = vtMa(t, st.tang, n), px = xp / 100 * cw, py = yp / 100 * ch;
    const chon = st.sel === ma, rua = st.hover === ma, tv = inCart('vt:' + ma), ban = !!(VTB.gioHang && VTB.gioHang[ma]), P = g.can[t][n].p;
    if (P) {   // tô và viền đúng hình căn
      const ppm = g.rong / g.khung[2] * k; x.lineJoin = 'round'; x.beginPath(); P.forEach(([a, b], i) => i ? x.lineTo(a * k, b * k) : x.moveTo(a * k, b * k)); x.closePath();
      if (VTB.toMau) { x.fillStyle = `rgba(${vtMauLoai(g.can[t][n])},.36)`; x.fill(); }
      if (chon || rua || tv || ban) { x.fillStyle = chon ? 'rgba(255,128,46,.5)' : tv ? 'rgba(60,190,110,.42)' : rua ? 'rgba(255,214,92,.45)' : 'rgba(31,143,90,.22)'; x.fill(); }
      x.strokeStyle = chon ? '#ff6a13' : tv ? '#1f8f5a' : rua ? '#e0a400' : 'rgba(70,58,40,.55)'; x.lineWidth = (chon ? .34 : tv || rua ? .26 : .12) * ppm; x.stroke();
    } else if (chon || rua || tv) { x.beginPath(); x.arc(px, py, 34 * k, 0, 7); x.fillStyle = chon ? 'rgba(255,128,46,.45)' : tv ? 'rgba(60,190,110,.38)' : 'rgba(255,230,150,.4)'; x.fill(); }
    const fs = 15 * k; x.font = `700 ${fs}px system-ui, sans-serif`;
    const nhan = VTB.cao ? (VTB.toa.length > 1 ? t + '.' : '') + n : ma, w = x.measureText(nhan).width + 8 * k;
    x.fillStyle = chon ? '#ff8a3d' : ban ? '#1f8f5a' : 'rgba(255,255,255,.9)'; x.fillRect(px - w / 2, py - fs * .72, w, fs * 1.44);
    x.fillStyle = chon || ban ? '#fff' : '#1d1a14'; x.fillText(nhan, px, py + 1);
  }
  if (!vtTex.tex) vtTex.tex = gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D, vtTex.tex); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, cv); gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  const ext = gl.getExtension('EXT_texture_filter_anisotropic'); if (ext) gl.texParameterf(gl.TEXTURE_2D, ext.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  vtTex.key = key; return true;
}
// Khu thấp tầng (VTB.lo): ranh từng lô và mã lô. Xem nhà 3D: lớp dưới tô lô trên mặt đất, lớp trên là mã lô nổi trên mái. Xem sơ đồ: dán bản vẽ phân lô.
function vtTai(key, cv) {
  if (!vtTex[key]) vtTex[key] = gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D, vtTex[key]); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, cv); gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  const ext = gl.getExtension('EXT_texture_filter_anisotropic'); if (ext) gl.texParameterf(gl.TEXTURE_2D, ext.TEXTURE_MAX_ANISOTROPY_EXT, 8);
}
function vtDungLo(g, key) {
  const st = state.vt, nha = !!st.nha, im = nha ? null : vtAnh(g); if (!nha && !im) return false;
  const k = Math.min(1.5, Math.min(innerWidth < 860 ? 2560 : 4096, gl.getParameter(gl.MAX_TEXTURE_SIZE)) / Math.max(g.rong, g.cao)), cw = Math.round(g.rong * k), ch = Math.round(g.cao * k);
  const tam = () => { const c = document.createElement('canvas'); c.width = cw; c.height = ch; return c; }, c1 = tam(), x = c1.getContext('2d'), c2 = nha ? tam() : c1, y = nha ? c2.getContext('2d') : x;
  if (im) { const V = Object.values(g.vien)[0]; x.save(); x.beginPath(); V.forEach(([a, b], i) => i ? x.lineTo(a * k, b * k) : x.moveTo(a * k, b * k)); x.closePath(); x.clip(); x.drawImage(im, 0, 0, cw, ch); x.restore(); }
  const ppm = g.rong / g.khung[2] * k, fs = VTB.coChu * ppm; y.font = `700 ${fs}px system-ui, sans-serif`; y.textAlign = 'center'; y.textBaseline = 'middle'; x.lineJoin = 'round';
  for (const t in g.can) for (const n in g.can[t]) {
    const r = g.can[t][n], ma = vtMa(t, st.tang, n), chon = st.sel === ma, rua = st.hover === ma, tv = inCart('vt:' + ma);
    x.beginPath(); r.p.forEach(([a, b], i) => i ? x.lineTo(a * k, b * k) : x.moveTo(a * k, b * k)); x.closePath();
    if (chon || rua || tv) { x.fillStyle = chon ? (nha ? '#ff8a3d' : 'rgba(255,128,46,.5)') : tv ? (nha ? '#3cbe6e' : 'rgba(60,190,110,.42)') : (nha ? '#ffe696' : 'rgba(255,230,150,.5)'); x.fill(); }
    if (nha || chon) { x.strokeStyle = chon ? '#ff6a13' : 'rgba(255,255,255,.95)'; x.lineWidth = (chon ? .5 : .22) * ppm; x.stroke(); }
    const px = r.x / 100 * cw, py = r.y / 100 * ch, nhan = `${t}-${n}`, w = y.measureText(nhan).width + fs * .5;
    y.fillStyle = chon ? '#ff8a3d' : tv ? '#1f8f5a' : '#fffdf6'; y.fillRect(px - w / 2, py - fs * .66, w, fs * 1.32); y.fillStyle = chon || tv ? '#fff' : '#1d1a14'; y.fillText(nhan, px, py + 1);
  }
  if (st.khac != null && g.khac) { x.beginPath(); vtKhacP(g.khac[st.khac]).forEach(([a, b], i) => i ? x.lineTo(a * k, b * k) : x.moveTo(a * k, b * k)); x.closePath(); x.fillStyle = '#ff8a3d'; x.strokeStyle = '#ff6a13'; x.lineWidth = .5 * ppm; x.fill(); x.stroke(); }
  vtTai('tex', c1); if (nha) vtTai('ten', c2); vtTex.key = key; return true;
}
function vtKhung(g) { const d = VTB.d, [e, n, w, h, r] = g.khung; return { x: d.tam[0] + e, y: W(d.tam[1] - n), w, h, rot: r }; }
function veTangVung(vp) {
  if (!vtBat() || !state.blocks) return;
  if (VTB.moSan && vtNha() && !state.vt.sel && state.vt.khac == null && C.dist > VTB.tamNhan) return;   // ở xa chữ quá nhỏ, chỉ hiện khi lại gần
  const g = vtNhom(); if (!g || !vtDungTex(g)) return;
  drawFloorTexture(vp,vtKhung(g),vtTex.tex,vtCao(state.vt.tang)+(VTB.lo?.12:0));
  if (vtNha()) drawFloorTexture(vp,vtKhung(g),vtTex.ten,VTB.mai);
}
function drawFloorTexture(vp,b,texture,z) {
  gl.useProgram(gprog); gl.uniformMatrix4fv(U_.g_uVP, false, vp);
  gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, texture); gl.uniform1i(U_.g_uTex, 0);
  gl.uniform2f(U_.g_uOrigin, b.x, b.y); gl.uniform2f(U_.g_uSize, b.w, b.h); gl.uniform2f(U_.g_uPad, 1, 1); gl.uniform1f(U_.g_uRot, b.rot);
  gl.uniform1i(U_.g_uMask, 6); gl.uniform1f(U_.g_uNight, nightLevel()); gl.uniform1f(U_.g_uZ, z + .08);
  gl.bindVertexArray(gVAO); gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND);
  gl.drawArrays(gl.TRIANGLES, 0, 6); gl.uniform1f(U_.g_uZ, 0);
}
// Điểm chạm trên mặt cắt → căn gần nhất trong đường bao. Trả về { ma } khi trúng căn, {} khi trong toà, null khi ngoài.
function vtLoTai(g, cx, cy, z) {
  const p = tiaMatDat(cx, cy, z); if (!p) return null;
  const b = vtKhung(g), dx = p[0] - b.x, dy = p[1] - b.y, c = Math.cos(b.rot), s = Math.sin(b.rot), px = ((c * dx + s * dy) / b.w + .5) * g.rong, py = (.5 - (-s * dx + c * dy) / b.h) * g.cao;
  for (const t in g.can) for (const n in g.can[t]) { const r = g.can[t][n]; if (Math.hypot(r.x / 100 * g.rong - px, r.y / 100 * g.cao - py) < 260 && trongDaGiac(px, py, r.p)) return vtMa(t, state.vt.tang, n); }
  return null;
}
function vtKhacTai(g, cx, cy, z) {   // nhà chưa có mã lô: [loại, x1, y1, … x4, y4] trên ảnh phân lô
  if (!g.khac) return -1; const p = tiaMatDat(cx, cy, z); if (!p) return -1;
  const b = vtKhung(g), dx = p[0] - b.x, dy = p[1] - b.y, c = Math.cos(b.rot), s = Math.sin(b.rot), px = ((c * dx + s * dy) / b.w + .5) * g.rong, py = (.5 - (-s * dx + c * dy) / b.h) * g.cao;
  return g.khac.findIndex(k => Math.hypot(k[1] - px, k[2] - py) < 160 && trongDaGiac(px, py, vtKhacP(k)));
}
const vtKhacP = k => [[k[1], k[2]], [k[3], k[4]], [k[5], k[6]], [k[7], k[8]]];
function vtHit(cx, cy) {
  const g = vtNhom(); if (!g) return null;
  const lo = VTB.lo;   // nhà 3D: thử mặt mái trước, rồi giữa nhà, rồi mặt đất
  if (lo && vtNha()) { for (const z of [VTB.mai * .62, .2]) { const m = vtLoTai(g, cx, cy, z); if (m) return { ma: m }; const i = vtKhacTai(g, cx, cy, z); if (i >= 0) return { khac: i }; } return null; }
  if (lo) { const m = vtLoTai(g, cx, cy, .2); if (m) return { ma: m }; }
  const p = tiaMatDat(cx, cy, vtCao(state.vt.tang) + .08); if (!p) return null;
  const b = vtKhung(g), dx = p[0] - b.x, dy = p[1] - b.y, c = Math.cos(b.rot), s = Math.sin(b.rot);
  const lx = c * dx + s * dy, ly = -s * dx + c * dy, px = (lx / b.w + .5) * g.rong, py = (.5 - ly / b.h) * g.cao;
  if (!Object.values(g.vien).some(v => trongDaGiac(px, py, v))) return null;
  if (lo) return {};
  for (const t in g.can) for (const n in g.can[t]) { const P = g.can[t][n].p; if (P && trongDaGiac(px, py, P)) return { ma: vtMa(t, state.vt.tang, n) }; }
  let ma = null, bd = VTB.cao ? 160 : 70;
  for (const t in g.can) for (const n in g.can[t]) { if (g.can[t][n].p) continue; const [xp, yp] = vtXY(g.can[t][n]), d = Math.hypot(xp / 100 * g.rong - px, yp / 100 * g.cao - py); if (d < bd) { bd = d; ma = vtMa(t, state.vt.tang, n); } }
  return { ma };
}
function moTangVung(tang, sel) {
  if (!VTB) return;
  const ds = VTB.dsTang; tang = Math.round(+tang) || ds[0];
  if (!ds.includes(tang)) tang = ds.reduce((a, b) => Math.abs(b - tang) < Math.abs(a - tang) ? b : a, ds[0]);
  const moi = !vtBat(), nha = VTB.lo ? (moi ? true : !!state.vt.nha) : undefined;
  if (state.mb) state.mb = null;
  state.de = null; state.apMa = null; state.canMa = null; state.sel = -1; state.ctSel = null; state.tatCa = false; state.zone = 'all';
  state.daSel = VTB.da; state.tab = 'duan';
  const m = sel && vtTach(sel);
  state.vt = { tang, sel: m ? m.ma : null, hover: null, nha };
  state.keepScroll = !moi && !sel; if (state.vt.sel) state.cuon = 'theVT';
  const h = vtCao(tang);
  const k0 = VTB.cao && vtKhung(vtNhom(tang));
  if (VTB.lo && m) bayToiLo(m);
  else if (moi && VTB.lo) fly({ tx: k0.x, ty: k0.y, tz: 0, dist: Math.max(k0.w, k0.h) * (innerWidth < 860 ? 1.5 : 1.05), pitch: .95, yaw: T.yaw });
  else if (moi && k0) fly({ tx: k0.x, ty: k0.y, tz: h, dist: Math.max(110, Math.max(k0.w, k0.h) * (innerWidth < 860 ? 1.9 : 1.4)), pitch: 1.05, yaw: T.yaw });
  else if (moi) fly({ tx: VTB.tam[0], ty: VTB.tam[1], tz: h, dist: innerWidth < 860 ? 240 : 195, pitch: 1.12, yaw: T.yaw }); else fly({ ...T, tz: h });
  syncHash(); refreshStates(); render();
}
function bayToiLo(m) {   // bay tới lô, nhìn vào nhà
  const g = vtNhom(m.tang), b = vtKhung(g), r = g.can[m.toa][m.so], x = b.w * (r.x / 100 - .5), y = b.h * (.5 - r.y / 100), c = Math.cos(b.rot), s = Math.sin(b.rot);
  const tx = b.x + c * x - s * y, ty = b.y + s * x + c * y, cp = Math.cos(.78) * 95, z = 4 + 95 * Math.sin(.78);
  const vuong = (yaw) => { for (const d of DAN.duAn) for (const [kx, ky, kw, kh, ka, , kz] of d.kienTruc || []) { if (kz < 20) continue;   // máy quay hoặc đường nhìn chạm toà cao bên cạnh thì đổi hướng
    for (const f of [1, .8, .6, .4]) { if (kz < 4 + (z - 4) * f - 3) continue; const dx = tx + Math.sin(yaw) * cp * f - kx, dy = -(ty - Math.cos(yaw) * cp * f - W(ky)), g = ka * Math.PI / 180, u = Math.cos(g) * dx - Math.sin(g) * dy, v = Math.sin(g) * dx + Math.cos(g) * dy; if (Math.abs(u) < kw / 2 + 5 && Math.abs(v) < kh / 2 + 5) return true; } } return false; };
  let yaw = T.yaw; for (let i = 0; i < 12; i++) { const y0 = T.yaw + (i % 2 ? 1 : -1) * Math.ceil(i / 2) * Math.PI / 6; if (!vuong(y0)) { yaw = y0; break; } }
  fly({ tx, ty, tz: 4, dist: 95, pitch: .78, yaw });
}
function doiNhaLo(nha) { state.vt.nha = nha; vtTex.key = null; state.keepScroll = true; dirty = true; refreshStates(); render(); }
function buocTangVung(d) { const ds = VTB.dsTang, i = ds.indexOf(state.vt.tang) + d; if (i >= 0 && i < ds.length) moTangVung(ds[i], null); }
function dongTangVung() { if (VTB?.moSan && vtSan(VTB.da)) { vtTex.key = null; dirty = true; syncHash(); refreshStates(); render(); return; } state.vt = null; fly({ ...T, tz: 0 }); dirty = true; syncHash(); render(); }
function vtBayToi(m) {   // đưa máy quay về đúng căn trên mặt cắt (ngược với vtHit)
  if (VTB.lo) return bayToiLo(m);
  const g = vtNhom(m.tang), b = vtKhung(g), [u, v] = vtXY(g.can[m.toa][m.so]), x = b.w * (u / 100 - .5), y = b.h * (.5 - v / 100), c = Math.cos(b.rot), sn = Math.sin(b.rot);
  fly({ tx: b.x + c * x - sn * y, ty: b.y + sn * x + c * y, tz: vtCao(m.tang) + .08, dist: Math.min(C.dist, 80), pitch: Math.max(C.pitch, .65) });
}
function chonCanVung(ma, touch = false) {
  const m = vtTach(ma); if (!m) return;
  if (!vtBat() || state.vt.tang !== m.tang) { moTangVung(m.tang, m.ma); return; }
  state.vt.sel = m.ma; state.vt.khac = null; state.tab = 'duan'; state.keepScroll = false; state.cuon = 'theVT';
  syncHash(); render(); dirty = true;
  if (VTB.lo) { if (C.dist > 170) bayToiLo(m); if (!touch && innerWidth < 860) { const p = $('#panel'); if (p) p.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); } return; }
  if (touch) { vtBayToi(m); return; }
  if (innerWidth < 860) { const p = $('#panel'); if (p) p.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
}
const vtTenToa = (t) => { const n = VTB.tenToa?.[t]; return n ? (/^(Tháp|Block|Orchard|Aura|Bliss)/.test(n) ? n : `Tháp ${n}`) : `${VTB.cao ? 'Khối' : 'Tháp'} ${t}`; };
// Vị trí căn trên tầng: vẽ từ ranh căn (p), chỉ lấy phần quanh toà của căn.
function vtViTri(o) {
  const g = vtNhom(o.tang), r = g && g.can[o.toa] && g.can[o.toa][o.so]; if (!r || !r.p) return '';
  const nh = VTB.lo ? Object.keys(g.can).filter(t => { const a = Object.values(g.can[t])[0]; return a && Math.hypot(a.x - r.x, a.y - r.y) < 26; }) : [o.toa]; if (!nh.includes(o.toa)) nh.push(o.toa);
  let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const t of nh) for (const n in g.can[t]) for (const [x, y] of g.can[t][n].p) { a = Math.min(a, x); b = Math.min(b, y); c = Math.max(c, x); d = Math.max(d, y); }
  const e = (c - a) * .015 + 4, w = c - a + 2 * e, h = d - b + 2 * e;
  const ve = nh.flatMap(t => Object.entries(g.can[t]).map(([n, q]) => `<polygon points="${q.p.map(p => p.join(',')).join(' ')}" vector-effect="non-scaling-stroke" style="stroke-width:1"${t === o.toa && n === o.so ? ' class="on"' : ''}/>`));
  return `<svg class="keyplan" viewBox="${a - e} ${b - e} ${w} ${h}" role="img" aria-label="Vị trí căn ${esc(vtHien(o.ma))}">${ve.join('')}</svg>`;
}
function vtLayHtml(o) {
  const mau = o.mau, vt = vtViTri(o), vtr = vt ? `<div class="vitri"><b>${VTB.lo ? 'Vị trí trong khu' : 'Vị trí trên tầng'}</b>${vt}<button type="button" class="lk" data-vtxem="1">Xem căn trên sa bàn 3D ↑</button></div>` : '';
  if (!mau.anh && !vtr) return '';
  return `<figure class="lay">${mau.anh ? `<img src="${esc(mau.anh)}" alt="Layout mẫu ${esc(o.mauMa)}, bản vẽ chủ đầu tư" loading="lazy" data-zoom="${esc(mau.anh)}">` : ''}${vtr}
    <figcaption>${mau.anh ? `<b>Layout mẫu ${esc(mau.tuongDuong || o.mauMa)}</b> <span class="mute">${mau.tuongDuong ? '· mẫu tương đương ' : ''}${mau.dx ? '· căn thật đối xứng với bản vẽ ' : ''}· chạm để phóng to</span>` : VTB.thieuLay ? `<span class="mute">${esc(VTB.thieuLay)}</span>` : ''}</figcaption></figure>`;
}
// Màu nền nhạt theo loại căn cho mặt bằng gốc chỉ có nét (toMau trong tệp tầng).
const vtMauLoai = (r) => { const t = String(r.t || ''); return /^(DUP|DL|PH|4)|duplex|penthouse/i.test(t + ' ' + r.m) || /DUP|^PH/.test(r.m) ? '214,170,98' : /^3/.test(t) ? '226,140,104' : /^2/.test(t) ? '128,176,150' : /^1/.test(t) ? '132,166,206' : '190,170,205'; };
const vtTimHtml = () => { const nh = VTB.nhom.filter(x => Object.keys(x.can).length), g = nh[Math.floor(nh.length / 2)], t = VTB.toa.find(a => g.can[a]) || Object.keys(g.can)[0], ma = vtHien(vtMa(t, g.tang[0], Object.keys(g.can[t]).sort(vtSoSort)[0]));
  return `<form class="timcan" data-vttim="1" role="search"><label class="sr" for="vtTim">Nhập mã căn</label><input id="vtTim" name="ma" placeholder="Mã ${VTB.lo ? 'lô' : 'căn'}, ví dụ ${esc(ma)}" autocomplete="off" maxlength="16"><button class="btn" type="submit">Mở ${VTB.lo ? 'lô' : 'căn'}</button></form>`; };
// Tìm mã căn trong dự án đang mở: bỏ qua dấu, khoảng trắng và số 0 đứng đầu.
function vtTimMa(q) {
  const ch = s => vtHien(String(s)).toUpperCase().normalize('NFD').replace(/[^A-Z0-9]+/g, ' ').trim().replace(/(^|[^0-9])0+(?=\d)/g, '$1').replace(/ /g, ''), a = ch(q); if (!a) return null;
  for (const [ma, m] of VTB.tra) if (ch(ma) === a) return vtMa(m.toa, m.tang, m.so);
  const m = vtTach(q); return m ? m.ma : null;
}
function vtCardHtml(o) {
  const nf2 = (v) => v.toLocaleString('vi-VN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const k = 'vt:' + o.ma, mau = o.mau, gh = o.gio;
  const giaTxt = gh ? `${vtTy2(gh.p)} tỷ (niêm yết)` : o.gia ? `${vtTy(o.gia[0])}${o.gia[1] !== o.gia[0] ? `–${vtTy(o.gia[1])}` : ''} tỷ` : '';
  const sub = `${o.loai}${o.san || o.sd || o.dt ? ` · ${nf2(o.san || o.sd || o.dt)} m²` : o.dat ? ` · đất ${nf2(o.dat)} m²` : ''}${giaTxt ? ' · ' + giaTxt : ''}`;
  const giaRows = gh ? `
    <tr><td>Giá niêm yết (chưa VAT, KPBT)</td><td class="r"><b>${vtTy2(gh.p)} tỷ</b></td></tr>
    <tr><td>Đơn giá</td><td class="r">${(gh.dg / 1e6).toLocaleString('vi-VN', { maximumFractionDigits: 1 })} tr/m²</td></tr>
    <tr><td>Tổng gồm VAT và KPBT</td><td class="r">${vtTy2(gh.tong)} tỷ</td></tr>`
    : `<tr><td>Giá tham khảo</td><td class="r"><b>${o.gia ? `${vtTy(o.gia[0])}${o.gia[1] !== o.gia[0] ? ` – ${vtTy(o.gia[1])}` : ''} tỷ` : VTB.moCan ? 'xem trong giỏ hàng dự án' : 'tư vấn báo giá'}</b></td></tr>`;
  return `<div class="card" id="theVT"><h3 style="margin-top:0">Căn ${esc(vtHien(o.ma))}</h3>
  <p class="mute small">${VTB.lo ? `Lô ${esc(o.toa)}` : `${esc(vtTenToa(o.toa))} · tầng ${esc(vtTenTang(o.tang))}`} · mẫu ${esc(o.mauMa)}</p>
  ${gh ? `<p class="small"><span class="chip" aria-pressed="true">Đang mở bán · rổ hàng ${esc(VTB.gioNgay)}</span></p>` : ''}
  ${vtLayHtml(o)}
  <table class="kv"><tbody>
    <tr><td>Loại căn</td><td class="r">${esc(mau.ten || o.loai)}</td></tr>
    ${mau.phong ? `<tr><td>Phòng</td><td class="r">${esc(mau.phong)}</td></tr>` : ''}
    ${o.dat ? `<tr><td>Diện tích đất${o.dh ? ' (điển hình của mẫu)' : ''}</td><td class="r">${nf2(o.dat)} m²</td></tr>` : ''}
    ${o.xd ? `<tr><td>Tổng diện tích sàn xây dựng</td><td class="r">${nf2(o.xd)} m²</td></tr>` : ''}
    ${o.dt ? `<tr><td>Diện tích theo sơ đồ mẫu căn</td><td class="r">${nf2(o.dt)} m²</td></tr>` : ''}
    ${o.san ? `<tr><td>${esc(VTB.nhanDT ? VTB.nhanDT[0] : 'Diện tích tim tường')}</td><td class="r">${nf2(o.san)} m²</td></tr>` : ''}
    ${o.sd ? `<tr><td>${esc(VTB.nhanDT ? VTB.nhanDT[1] : 'Diện tích thông thuỷ')}</td><td class="r">${nf2(o.sd)} m²</td></tr>` : ''}
    ${o.ghi ? `<tr><td>Ghi chú</td><td class="r">${esc(o.ghi)}</td></tr>` : ''}
    ${o.dup ? `<tr><td>Duplex</td><td class="r">tầng dưới ${nf2(o.dup[0])} m² · tầng trên ${nf2(o.dup[1])} m²</td></tr>` : ''}
    ${mau.vuon || o.pes ? `<tr><td>Sân vườn</td><td class="r">${nf2(mau.vuon || o.pes)} m²</td></tr>` : ''}
    ${gh && gh.huong ? `<tr><td>Hướng</td><td class="r">${esc(gh.huong)}</td></tr>` : ''}
    ${gh && gh.view ? `<tr><td>View</td><td class="r">${esc(gh.view)}</td></tr>` : mau.canh ? `<tr><td>Cảnh quan</td><td class="r">${esc(mau.canh)}</td></tr>` : ''}
    ${giaRows}
  </tbody></table>
  ${gh || o.gia ? `<p class="mute small">${esc(VTB.giaGhi)}</p>` : ''}
  ${VTB.moCan ? `<p><a class="btn primary block" href="${esc(VTB.moCan.replace('{ma}', encodeURIComponent(vtHien(o.ma))))}" target="_top">Giá, layout và bản tính căn ${esc(vtHien(o.ma))} →</a></p>` : ''}
  ${VTB.banTinh ? `<p><a class="btn primary block" href="${esc(VTB.banTinh)}?can=${encodeURIComponent(o.ma)}" target="_top">Bản tính căn ${esc(o.ma)} theo phương thức thanh toán →</a></p>` : ''}
  <div class="row"><button class="btn ${inCart(k) ? '' : 'primary'}" data-vtchon="${esc(o.ma)}" data-vtsub="${esc(sub)}">${inCart(k) ? '✓ Đã chọn để tham vấn · bỏ chọn' : 'Chọn căn này để tham vấn'}</button></div></div>`;
}
function vtKhacHtml(g) {
  const q = state.vt.khac != null && g.khac?.[state.vt.khac]; if (!q) return '';
  const [ten, mo] = VTB.loaiKhac[q[0]], mau = VTB.mau?.[q[0]];
  return `<div class="card" id="theVT"><h3 style="margin-top:0">${esc(ten)}</h3><p class="small">${esc(mo)}</p>${mau?.anh ? `<figure class="lay"><img src="${esc(mau.anh)}" alt="Mặt bằng mẫu ${esc(ten)}, bản vẽ chủ đầu tư" loading="lazy" data-zoom="${esc(mau.anh)}"><figcaption><span class="mute">Chạm để phóng to</span></figcaption></figure>` : ''}</div>`;
}
function vtLoHtml() {
  const g = VTB.nhom[0];
  if (!vtBat()) return `<div class="card"><b>Chọn từng lô trên sa bàn</b><p class="mute small">${nf.format(VTB.tongCan)} lô theo sơ đồ phân lô của chủ đầu tư. ${esc(VTB.nguon)}</p>${vtTimHtml()}<p><button class="btn primary block" data-vttang="1">Xem mã lô và chọn lô</button></p></div>`;
  const nha = !!state.vt.nha, o = state.vt.sel && vtCan(state.vt.sel);
  const ds = VTB.toa.filter(t => g.can[t]).map(t => { const so = Object.keys(g.can[t]).sort(vtSoSort); return `<details class="small"${o && o.toa === t ? ' open' : ''}><summary><b>${esc(t)}</b> · ${so.length} lô · ${esc(VTB.loai[g.can[t][so[0]].t])}</summary><p>${so.map(n => { const ma = vtMa(t, 1, n); return `<button class="chip" data-vtcan="${esc(ma)}" aria-pressed="${state.vt.sel === ma}">${esc(n)}${inCart('vt:' + ma) ? ' ✓' : ''}</button>`; }).join(' ')}</p></details>`; }).join('');
  return `${vtKhacHtml(g)}<div class="card"><b>Chọn lô</b>
    <p class="small"><button class="chip" data-vtnha="1" aria-pressed="${nha}">Nhà 3D</button> <button class="chip" data-vtnha="0" aria-pressed="${!nha}">Sơ đồ phân lô</button> ${VTB.moSan ? '' : '<button class="lk" data-vtdong="1">Thoát chọn lô</button>'}</p>
    ${o ? '' : '<p class="mute small">Chạm vào nhà trên sa bàn để mở mặt bằng, hoặc chọn mã lô bên dưới.</p>'}${vtTimHtml()}${o ? '' : ds}</div>${o ? vtCardHtml(o) + `<div class="card"><b>Lô khác trong dự án</b>${ds}</div>` : ''}`;
}
function vtHtml() {
  if (VTB.lo) return vtLoHtml();
  const tangs = VTB.dsTang, nGio = VTB.gioHang ? Object.keys(VTB.gioHang).length : 0;
  const tenDs = VTB.toa.map(t => VTB.tenToa && VTB.tenToa[t] ? VTB.tenToa[t] : t).join(', ');
  if (!vtBat()) return `<div class="card"><b>Bóc tầng · chọn căn ${esc(tenDs)}</b>
    <p class="mute small">${VTB.tongCan ? nf.format(VTB.tongCan) + ' căn' : 'Từng căn'} theo mặt bằng tầng của chủ đầu tư${nGio ? `; ${nGio} căn đang mở bán (rổ hàng ${esc(VTB.gioNgay)}) tô xanh trên mặt bằng` : ''}. Chọn tầng để xem mặt bằng và mã căn ngay trên sa bàn.</p>${VTB.cao && VTB.nguon ? `<p class="mute small">${esc(VTB.nguon)}</p>` : ''}
    ${vtTimHtml()}<p class="small">${tangs.map(t => `<button class="chip" data-vttang="${t}">${esc(vtTenTang(t))}</button>`).join(' ')}</p></div>`;
  const t = state.vt.tang, g = vtNhom(), o = state.vt.sel && vtCan(state.vt.sel), i = tangs.indexOf(t);
  const ds = VTB.toa.map(tw => g.can[tw] ? `<p class="small"><b>${esc(VTB.tenToa && VTB.tenToa[tw] ? VTB.tenToa[tw] : tw)}</b> ${Object.keys(g.can[tw]).sort(vtSoSort).map(n => { const ma = vtMa(tw, t, n); return `<button class="chip" data-vtcan="${esc(ma)}" aria-pressed="${state.vt.sel === ma}">${esc(n)}${VTB.gioHang && VTB.gioHang[ma] ? ' ●' : ''}${inCart('vt:' + ma) ? ' ✓' : ''}</button>`; }).join(' ')}</p>` : '').join('');
  return `<div class="card"><b>Tầng ${esc(vtTenTang(t))}</b> <span class="mute small">· mặt bằng ${esc(g.ten.toLowerCase())}</span>
    <p class="small"><button class="chip" data-vtbuoc="-1" ${i <= 0 ? 'disabled' : ''} aria-label="Tầng dưới">▼</button> <select id="vtTangSel" aria-label="Chọn tầng" style="width:auto;display:inline-block">${tangs.map(x => `<option value="${x}"${x === t ? ' selected' : ''}>Tầng ${esc(vtTenTang(x))}</option>`).join('')}</select> <button class="chip" data-vtbuoc="1" ${i >= tangs.length - 1 ? 'disabled' : ''} aria-label="Tầng trên">▲</button>
    <button class="lk" data-vtdong="1">Thoát bóc tầng</button></p>
    ${o ? '' : `<p class="mute small">Chạm vào căn trên mặt bằng hoặc chọn số căn bên dưới${nGio ? ' (● đang mở bán)' : ''}.</p>`}${vtTimHtml()}${o ? '' : ds}</div>${o ? vtCardHtml(o) + `<div class="card"><b>Căn khác cùng tầng</b>${ds}</div>` : ''}`;
}
document.addEventListener('click', e => { const x = e.target.closest('[data-vtxem]'), f = x && vtTim(x.dataset.vtxem); if (f) { state.phieu = null; vtDung(f.v.da); moTangVung(f.m.tang, f.m.ma); } });
document.addEventListener('click', e => {
  const b = e.target.closest('[data-vttang],[data-vtcan],[data-vtchon],[data-vtdong],[data-vtbuoc],[data-vtnha],[data-vtxem]'); if (!b || !VTB) return;
  if (b.dataset.vtxem) { if (vtBat() && state.vt.sel) vtBayToi(vtTach(state.vt.sel)); $('#stage').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); return; }
  if (b.dataset.vtnha) { if (vtBat()) doiNhaLo(b.dataset.vtnha === '1'); return; }
  if (b.dataset.vttang) moTangVung(b.dataset.vttang);
  else if (b.dataset.vtcan) chonCanVung(b.dataset.vtcan);
  else if (b.dataset.vtbuoc) { if (vtBat()) buocTangVung(+b.dataset.vtbuoc); }
  else if (b.dataset.vtdong) dongTangVung();
  else { state.keepScroll = true; toggleCart('vt:' + b.dataset.vtchon, `${VTB.d.ten} · ${vtHien(b.dataset.vtchon)}`, b.dataset.vtsub); vtTex.key = null; }
});
document.addEventListener('submit', e => {
  const f = e.target.closest('form[data-vttim]'); if (!f || !VTB) return; e.preventDefault();
  const ip = f.querySelector('input'), ma = vtTimMa(ip.value);
  if (ma) chonCanVung(ma); else { ip.setCustomValidity('Không có mã này trong dự án. Anh/chị kiểm tra lại mã.'); ip.reportValidity(); ip.addEventListener('input', () => ip.setCustomValidity(''), { once: true }); }
});
document.addEventListener('change', e => { if (e.target.id === 'vtTangSel') moTangVung(e.target.value); });
function duAnHtml() {
  const d = daCua(state.daSel); if (!d) return `<h2>Dự án</h2>${dsDuAnHtml()}`;
  if(region && d.detail) return region.html(d);
  const k = 'da:' + d.id;
  return `<p><button class="chip" data-zone="tatca">← Tất cả dự án</button></p><h2>${esc(d.ten)}</h2>
  <p class="mute small">${esc([d.cdt, d.tt].filter(Boolean).join(' · '))}</p>${d.quyMo ? `<p>${esc(d.quyMo)}.</p>` : ''}
  ${daPhanKhuHtml(d)}${vtDung(d.id) ? vtHtml() : ''}${VUNG && CT ? `<h3>Quanh dự án</h3>${ctDsHtml()}` : ''}
  ${d.saBan ? `<p><a class="btn primary block" href="${esc(d.saBan)}" target="_top">${sharedRegion?"Xem tầng và căn":"Mở sa bàn và giỏ hàng"} ${esc(d.ten)} →</a></p>` : `<div class="note small">Dự án chưa có giỏ hàng trên sa bàn. Anh/chị chọn để tư vấn gửi giỏ hàng, bảng giá và chính sách đang áp dụng.</div>`}
  ${(d.lienKet || []).map(l => `<p><a class="btn block" href="${esc(l.href)}" target="_top">${esc(l.ten)} →</a></p>`).join('')}
  <div class="row"><button class="btn ${inCart(k) ? '' : 'primary'}" data-dachon="${esc(d.id)}">${inCart(k) ? '✓ Đã chọn để tham vấn · bỏ chọn' : 'Hỏi giỏ hàng dự án này'}</button></div>
  ${!sharedRegion || d.profile ? `<p><a class="btn block" href="/cam-nang/${esc(d.bai)}/" target="_top">Hồ sơ dự án →</a></p>` : ''}
  <p class="mute small">Chủ nhà muốn bán hoặc cho thuê căn tại đây? <button class="lk" data-mbky="${esc(d.ten)}">Ký gửi căn</button></p>
  <p class="mute small">${d.ghiKhoi ? esc(d.ghiKhoi) : `Khối 3D minh hoạ vị trí${d.uocLuong ? '' : ' và số tầng công bố'}, chưa theo mặt bằng dự án.${d.uocLuong ? ' ' + esc(d.uocLuong) : ''}`}</p>
  <h3>Các dự án khác trong ${esc(VUNG ? VUNG.ten : 'Thành phố mới')}</h3>${dsDuAnHtml()}`;
}
function canHtml() {
  if (state.de) return deHtml();
  if (state.mb) return mbHtml();
  if (state.apMa && apLo(state.apMa)) return `<p><button class="chip" data-zone="artisan">← Artisan Park</button></p>` + apCardHtml(apLo(state.apMa));
  if (state.canMa) { const c = timCan(state.canMa); if (c) return `<p><button class="chip" data-tab="chon">← Rổ giá</button></p>` + canCard(c); }
  return `<h2>Căn</h2><p class="mute">Chưa chọn căn. Chạm vào khối toà để bóc tầng, chạm căn trên mặt bằng, chọn trong rổ giá hoặc nhập mã căn.</p>${timNhanh()}
  <div class="row"><button class="btn primary" data-tab="chon">Mở rổ giá</button>${(DA ? DA.khu.filter(k => MB && MB[k.key] && MB[k.key].mb.length).map(k => [k.key, k.ten]) : [['g1', 'G1'], ['g2', 'G2']]).map(([k, t]) => `<button class="btn" data-mbtang="${tangMacDinh(k)}" data-mbkhu="${k}">${laKhuNha(k) ? 'Chọn lô' : 'Bóc tầng'} ${esc(t)}</button>`).join('')}</div>`;
}

/* ---------- rổ giá: quỹ căn hộ chia cho đại lý ---------- */
const tien = (n) => n == null ? '—' : (n / 1e9).toFixed(2).replace('.', ',') + ' tỷ';
const canPK = (pk) => (CAN && CAN.can ? CAN.can.filter(c => !pk || c.phanKhu === pk) : []);
function canLoc(ds) {
  const exact = !DA && !VUNG && /^G[12][. -]/i.test(state.qcan.trim()) ? timCan(state.qcan)?.ma : null;
  const q = (exact || state.qcan).trim().toUpperCase().replace(/[\s.\-]/g, '');
  return ds.filter(c =>
    (!state.canToa || c.toa === state.canToa) &&
    (!state.canTang || tangNhan(c.tang) === state.canTang) &&
    (!state.canLoai || c.loai === state.canLoai) &&
    (!state.chiTrong || c.tinhTrang === 'trong') &&
    (!q || c.ma.toUpperCase().replace(/[\s.\-]/g, '').includes(q)));
}
const SO_DONG = 60;
// Rổ không ghi rõ tầng (can-ho.json: ro, roNgay, roBanTinh): liệt kê đúng mã và giá trong rổ, không gán vào một tầng cụ thể.
const roCua = (o) => (CAN && CAN.ro || []).filter(r => r.toa === o.toa && r.so === o.so && r.tang.includes(tangNhan(o.tang)));
function roCheHtml() {
  if (!CAN || !CAN.ro) return '';
  return `<table class="rogia"><thead><tr><th>Rổ ngày ${ngayVN(CAN.roNgay)} · ${CAN.ro.length} căn</th><th class="r">Gồm VAT</th><th></th></tr></thead><tbody>${CAN.ro.map(r => `<tr><td><b>${esc(r.ma)}</b><span class="mute small">${esc(tenLoai(r.loai))} · ${m2(r.thongThuy)} · ${esc(r.tangTxt)}</span></td><td class="r">${tien(r.giaVat)}</td><td class="r"><a href="${esc(CAN.roBanTinh)}?can=${encodeURIComponent(r.ma)}" target="_top" aria-label="Bản tính ${esc(r.ma)}">›</a></td></tr>`).join('')}</tbody></table><p class="mute small">Giá đã gồm VAT, chưa gồm phí bảo trì 2%, chưa trừ chiết khấu. X là chữ số tầng rổ hàng chưa ghi; hỏi tư vấn để biết tầng và tình trạng căn.</p><h3>Tất cả căn</h3>`;
}
function canHoHtml(pk) {
  const ds = canPK(pk);
  if (!CAN || !ds.length) return '';
  const loc = canLoc(ds).sort((a, b) => (a.gia ? 0 : 1) - (b.gia ? 0 : 1) || (a.gia || 0) - (b.gia || 0) || tangSo(a.tang) - tangSo(b.tang));
  const hien = loc.slice(0, SO_DONG), uniq = (f) => [...new Set(ds.map(f))];
  const sel = (khoa, gt, nhan, ten = v => v) => `<label class="small">${nhan}
    <select data-canloc="${khoa}"><option value="">Tất cả</option>${gt.map(v => `<option value="${esc(v)}"${state[khoa] === v ? ' selected' : ''}>${esc(ten(v))}</option>`).join('')}</select></label>`;
  const opt = btOpt();
  return `<h3 id="roGia">Rổ giá${pk ? ' ' + esc(TEN_KHU_DU[pk]) : ''}</h3>
  <p class="mute small">${DA && DA.nhanThe && DA.nhanThe.roGia ? esc(DA.nhanThe.roGia) : 'Giá từ đã gồm VAT và kinh phí bảo trì.'} ${coCS() ? 'Chạm một căn để xem layout, giá cuối theo từng phương thức và phiếu tính giá.' : 'Chạm một căn để xem layout, vị trí và diện tích.'}</p>
  ${roHangHtml()}
  ${roCheHtml()}
  ${CAN.can.some(c => c.tinhTrang === 'trong') ? `<p><button type="button" class="chip" data-chitrong="1" aria-pressed="${!!state.chiTrong}">✓ ${DA && DA.nhanThe && DA.nhanThe.chiTrong ? esc(DA.nhanThe.chiTrong) : 'Chỉ căn còn trống'} · ${nf.format(ds.filter(c => c.tinhTrang === 'trong').length)}</button></p>` : ''}
  <div class="canloc">
    <label class="small">Mã căn <input id="qcan" type="search" inputmode="latin" placeholder="ví dụ ${esc(DA ? DA.viDu : 'G1.12.CH05')}" value="${esc(state.qcan)}"></label>
    ${pk ? '' : sel('canToa', uniq(c => c.toa).sort(), DA && DA.nhanThe && DA.nhanThe.toa || 'Toà')}
    ${DA && DA.thapTang && !(DA.nhaMau && pk && !laKhuNha(pk)) ? '' : sel('canTang', uniq(c => tangNhan(c.tang)).sort((a, b) => tangSo(a) - tangSo(b)), 'Tầng')}
    ${sel('canLoai', Object.keys(LOAI_TEN).filter(l => ds.some(c => c.loai === l)), 'Loại căn', tenLoai)}
  </div>
  ${loc.length ? `<table class="rogia"><thead><tr><th>Căn</th><th class="r">Giá từ</th>${DA ? '' : '<th class="r">TT sớm 95%</th>'}<th></th></tr></thead><tbody>
  ${hien.map(c => { const k = 'can:' + c.ma, o = canTuQuy(c), som = c.gia && !DA ? giaCuoi(o, opt).find(x => x.p.id === 'tts95') : null;
    return `<tr data-canmo="${esc(c.ma)}" tabindex="0"><td><b>${esc(c.ma)}</b><span class="mute small">${esc(tenLoai(c.loai))} · ${m2(c.thongThuy)}</span></td>
    <td class="r">${c.gia ? tien(c.gia) : 'Liên hệ'}${c.tinhTrang === 'trong' && DA ? `<span class="tt trong">${DA.nhanThe && DA.nhanThe.trongNgan ? esc(DA.nhanThe.trongNgan) : 'trống'}</span>` : ''}</td>${DA ? '' : `<td class="r"><b>${som ? tien(som.ph.gia.T) : '—'}</b></td>`}
    <td class="r">${inCart(k) ? '<span class="da" title="Đã chọn để tham vấn">✓</span>' : '<span class="mo">›</span>'}</td></tr>`; }).join('')}
  </tbody></table>${loc.length > hien.length ? `<p class="mute small">Hiện ${hien.length}/${nf.format(loc.length)} căn, xếp theo giá. Lọc theo toà, tầng hoặc loại để thu hẹp.</p>` : ''}` : '<div class="note">Không có căn nào khớp bộ lọc.</div>'}`;
}

/* ---------- tham vấn: danh sách căn đã chọn, chat Zalo kèm bản tóm tắt, phiếu cho tư vấn ---------- */
const NGUOI_TU_VAN = `<div class="card contact"><div class="avatar">AT</div><div><b>Nguyễn Anh Tú</b><br><span class="mute small">Project Director · ERA Vietnam · tư vấn ${esc(PROJECT)}</span></div></div>`;
// Tên dự án cho bản tóm tắt tham vấn: theo các căn đã chọn (sa bàn chung có cả Nam Mekong và Artisan Park).
function tenDuAnCart() {
  const ds = [...new Set(state.cart.map(c => c.k.startsWith('unit:') ? daCua(c.k.split(':')[1]).ten : c.k.startsWith('ap:') ? 'Artisan Park' : c.k.startsWith('da:') ? c.label : PROJECT))];
  if (!ds.length) return VUNG ? VUNG.ten : DU_AN[duAnCua(state.zone)].ten;
  return ds.length === 1 ? ds[0] : ds.slice(0, -1).join(', ') + ' và ' + ds[ds.length - 1];
}
function canCuaMuc(c) { return c.k.startsWith('can:') ? timCan(c.ma || c.k.slice(4)) : null; }
function ptttCuaMuc(c, o) {
  const pol = o && chinhSach(o.cs || o.khu); if (!pol || !o.k || !o.k.gia) return null;
  const ds = BT.ptttHieuLuc(pol, btOpt().ngayKy);
  return ds.find(p => p.id === c.pttt) || ds[0] || null;
}
// Một dòng tóm tắt cho mỗi căn: dùng chung cho tin nhắn Zalo, thư báo tư vấn và phiếu.
function dongTomTat(c, opt = btOpt()) {
  const o = canCuaMuc(c);
  if (!o && /^(ap|da|vt|unit):/.test(c.k)) return `${c.label}${c.sub ? ' · ' + c.sub : ''}`;
  if (!o) return `${c.label}${c.sub ? ' · ' + c.sub : ''} · chưa có giá, nhờ tư vấn báo giá`;
  const dau = `${o.ma} · ${tenLoai(o.loai)} · ${m2(o.thongThuy)}`;
  const p = ptttCuaMuc(c, o);
  if (!p) return `${dau} · chưa có giá, nhờ tư vấn báo giá`;
  const ph = phieuCan(o, p, opt), cd = ph.canDoi;
  let s = `${dau} · giá từ ${tien(o.k.gia)}\n   Phương thức: ${p.ten} · giá cuối ${tien(ph.gia.T)}`;
  if (cd.vay) s += ` · vốn tự có ${tien(cd.tuCo)} · vay ${tien(cd.vay.L)}${cd.vay.htlsThang > 0 ? ` · 0 đ/tháng đến ${thangVN(cd.vay.htlsDen)}, sau đó` : ' · trả'} khoảng ${trieu(cd.vay.traThang)}/tháng`;
  else s += ` · 12 tháng đầu đóng ${tien(cd.trong12Thang)}`;
  return s;
}
const b64url = (s) => btoa(unescape(encodeURIComponent(s))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const tuB64url = (s) => decodeURIComponent(escape(atob(s.replace(/-/g, '+').replace(/_/g, '/'))));
function linkPhieu(ma) {
  const o = btOpt();
  // Gọn để liên kết ngắn: căn hộ chỉ cần mã, phương thức và giá lúc chọn (phần còn lại tính lại khi mở); căn Casa giữ nhãn.
  const p = { v: 1, id: ma, luc: new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 16), ky: o.ngayKy, bt: { tyLeVay: o.tyLeVay, laiSau: o.laiSau, namVay: o.namVay },
    ds: state.cart.map(c => { if (region) return {k:c.k}; const x = canCuaMuc(c); return c.k.startsWith('can:') ? { k: c.k, pttt: c.pttt || '', gia: x && x.k ? x.k.gia : 0 } : { k: c.k, label: c.label, sub: c.sub || '' }; }) };
  return location.origin + location.pathname + '#phieu=' + b64url(JSON.stringify(p));
}
function tomTatTxt(ma, link) {
  const dong = state.cart.map((c, i) => `${i + 1}. ${dongTomTat(c)}`);
  return [`Chào anh Tú, em cần tư vấn ${tenDuAnCart()} (mã phiếu ${ma}):`, ...dong,
    state.tvTen.trim() ? 'Tên: ' + state.tvTen.trim() : '', state.tvNhan.trim() ? 'Lời nhắn: ' + state.tvNhan.trim() : '',
    sharedRegion ? `Phiếu yêu cầu: ${link}` : `Ngày ký giả định ${ngayVN(btOpt().ngayKy)}. Bản tính chi tiết: ${link}`].filter(Boolean).join('\n');
}
function saoChep(txt) {
  let ok = false;
  try {
    const ta = document.createElement('textarea'); ta.value = txt; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;left:-9999px;top:0;opacity:0';
    document.body.append(ta); ta.select(); ta.setSelectionRange(0, txt.length); ok = document.execCommand('copy'); ta.remove();
  } catch {}
  if (!ok && navigator.clipboard) navigator.clipboard.writeText(txt).then(() => {}, () => {});
  return ok;
}
// Bấm chat: mở Zalo của tư vấn ngay trong cú chạm (không bị chặn cửa sổ), sao chép bản tóm tắt để khách dán vào khung chat,
// đồng thời gửi bản tóm tắt về hộp thư và Google Sheet của tư vấn qua /api/tim-nha (kind thamvan).
function chatZalo() {
  if (!state.cart.length) { thongBao(sharedRegion?'Chọn dự án hoặc căn cần kiểm tra trước khi chat.':'Chưa chọn căn. Mở một căn trên sa bàn hoặc rổ giá, bấm "Chọn căn này để tham vấn", rồi chat.'); return; }
  const ma = 'TV' + Date.now().toString(36).toUpperCase().slice(-6), link = linkPhieu(ma), txt = tomTatTxt(ma, link);
  const daChep = saoChep(txt);
  const w = window.open('https://zalo.me/' + ZALO, '_blank'); if (w) try { w.opener = null; } catch {}
  state.daChat = { ma, txt, link, daChep, luu: null };
  const body = { kind: 'thamvan', project: tenDuAnCart(), zone: '', maPhieu: ma, units: state.cart.map(c => dongTomTat(c).replace(/\n\s*/g, ' · ')),
    name: state.tvTen.trim(), note: state.tvNhan.trim(), link, website: '', t: Math.round(performance.now()), page: location.pathname };
  try {
    fetch('/api/tim-nha', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body), keepalive: true })
      .then(r => r.json()).then(j => { if (state.daChat && state.daChat.ma === ma) { state.daChat.luu = !!(j && j.stored); if (state.tab === 'thamvan') { state.keepScroll = true; render(); } } })
      .catch(() => { if (state.daChat && state.daChat.ma === ma) { state.daChat.luu = false; if (state.tab === 'thamvan') { state.keepScroll = true; render(); } } });
  } catch {}
  state.tab = 'thamvan'; state.keepScroll = false; render();
}
function daChatHtml() {
  const d = state.daChat; if (!d) return '';
  return `<div class="done chat" role="status"><b>Đã mở Zalo của tư vấn</b>
    <p>${d.daChep ? 'Bản tóm tắt <b>đã được sao chép</b>.' : 'Sao chép bản tóm tắt bên dưới.'} Trong khung chat Zalo với Nguyễn Anh Tú, chạm giữ ô nhập tin, chọn <b>Dán</b> rồi gửi. Mã phiếu <b>${esc(d.ma)}</b>.</p>
    <textarea readonly class="tomtat" aria-label="Bản tóm tắt gửi tư vấn">${esc(d.txt)}</textarea>
    <div class="row"><button class="btn" data-chepl="1">Sao chép lại</button><a class="btn primary" href="https://zalo.me/${ZALO}" target="_blank" rel="noopener">Mở lại Zalo</a></div>
    <p class="mute small">${d.luu === true ? 'Tư vấn cũng đã nhận bản tóm tắt này qua hệ thống.' : d.luu === false ? 'Hệ thống chưa chuyển được bản tóm tắt cho tư vấn; anh/chị gửi qua Zalo giúp em.' : 'Đang chuyển bản tóm tắt cho tư vấn…'}</p></div>`;
}
function thamVanHtml() {
  let h = `<h2>Tham vấn</h2>`;
  if (state.phieu) h += phieuVaoHtml();
  h += daChatHtml();
  if (!state.cart.length) {
    if (sharedRegion) return h + `<p>Chọn dự án hoặc căn cần kiểm tra, rồi mở Zalo để gửi yêu cầu.</p>${dsDuAnHtml()}`;
    h += `<p class="mute">Chưa có căn nào được chọn. Chọn căn trước rồi mới chat với tư vấn, để tư vấn trả lời đúng căn, đúng phương thức anh/chị quan tâm.</p>
    <ol class="buoc"><li>Chạm căn trên sa bàn, mặt bằng tầng hoặc một dòng trong <button class="lk" data-tab="chon">rổ giá</button></li><li>Xem layout chính thức, giá cuối theo phương thức thanh toán, mở phiếu tính giá</li><li>Bấm <b>Chọn căn này để tham vấn</b></li><li>Bấm <b>Chat Zalo với tư vấn</b>: trang mở Zalo và sao chép sẵn bản tóm tắt</li></ol>`;
  } else {
    const opt = btOpt();
    h += `<p class="mute small">${state.cart.length} ${sharedRegion?'mục đã chọn. Kiểm tra danh sách rồi bấm chat.':'căn đã chọn. Đổi phương thức thanh toán của từng căn nếu cần, rồi bấm chat.'}</p><div class="tvds">`;
    h += state.cart.map(c => {
      const o = canCuaMuc(c), pol = o && chinhSach(o.cs || o.khu), coGia = o && o.k && o.k.gia && pol;
      const p = coGia ? ptttCuaMuc(c, o) : null, ph = p ? phieuCan(o, p, opt) : null;
      return `<div class="tv"><div class="tv-d"><b>${esc(c.label)}</b><span class="mute small">${esc(c.sub || '')}</span></div>
        ${coGia ? `<label class="small">Phương thức<select data-tvpttt="${esc(c.k)}">${BT.ptttHieuLuc(pol, opt.ngayKy).map(x => `<option value="${esc(x.id)}"${p && p.id === x.id ? ' selected' : ''}>${esc(x.ten)} · ${tien(phieuCan(o, x, opt).gia.T)}</option>`).join('')}</select></label>
        <p class="tv-g">Giá cuối <b>${tien(ph.gia.T)}</b>${ph.canDoi.vay ? ` · vốn tự có ${tien(ph.canDoi.tuCo)}` : ''}</p>` : sharedRegion ? '' : '<p class="mute small">Chưa có giá: tư vấn sẽ báo giá và gửi phiếu tính giá.</p>'}
        <div class="tv-n">${region ? vungXem(c) : ''}${o ? `<button class="chip" data-tvxem="${esc(c.k)}">Xem căn${p ? ' và bản tính' : ''}</button>` : c.k.startsWith('u:') ? `<button class="chip" data-unit="${c.k.slice(2)}">Xem căn</button>` : c.k.startsWith('ap:') ? `<button class="chip" data-apmo="${esc(c.k.slice(3))}">Xem căn và giá</button>` : ''}<button class="x" data-cart="${esc(c.k)}" aria-label="Bỏ ${esc(c.label)}">×</button></div></div>`;
    }).join('') + '</div>';
    h += `<label>Tên anh/chị (không bắt buộc)<input id="tvTen" maxlength="60" autocomplete="name" value="${esc(state.tvTen)}"></label>
      <label>Lời nhắn (không bắt buộc)<textarea id="tvNhan" maxlength="300" placeholder="Ví dụ: muốn xem nhà mẫu cuối tuần, cần căn view vòng xoay…">${esc(state.tvNhan)}</textarea></label>
      <p class="mute small">Bấm <b>Chat Zalo với tư vấn</b> ở cuối khung: trang mở Zalo của tư vấn và sao chép sẵn bản tóm tắt các căn, phương thức và giá cuối anh/chị đã chọn. Tư vấn cũng nhận bản tóm tắt này để chuẩn bị trước. Không gửi số điện thoại hay giấy tờ nào.</p>
      <details><summary>Xem nội dung sẽ gửi</summary><pre class="tomtat">${esc(tomTatTxt('(tạo khi bấm chat)', '(liên kết tạo khi bấm chat)'))}</pre></details>
      <details><summary>Không dùng Zalo? Để lại số, tư vấn gọi lại</summary>${formHtml('callback')}</details>`;
  }
  const u = state.consignMa ? { code: state.consignMa } : null;
  h += NGUOI_TU_VAN + `<details id="consignBox"${state.openConsign ? ' open' : ''}><summary>Chủ nhà ký gửi căn (bán hoặc cho thuê)</summary>${consignHtml(u)}</details>`;
  return h;
}
// Phiếu khách gửi qua Zalo (#phieu=…): tư vấn mở link, thấy đúng căn, phương thức và bản tính khách đã xem.
function moPhieu(ma) {
  try { const p = JSON.parse(tuB64url(ma)); if (!p || !Array.isArray(p.ds)) throw 0;
    if(region) {
      if(!p.ds.length || p.ds.length>TOI_DA_THAM_VAN || typeof p.luc!=='string') throw 0;
      p.ds=p.ds.map(c=>mucVung(c.k));
      if(p.ds.some(c=>!c)) throw 0;
    } else if(p.ds.some(c=>typeof c?.k!=='string'||c.k.startsWith('unit:'))) throw 0;
    state.phieu = p; }
  catch { state.phieu = { loi: true }; }
  state.tab = 'thamvan'; render();
}
function phieuVaoHtml() {
  const p = state.phieu;
  if (p.loi) return `<div class="note">Liên kết phiếu tham vấn không đọc được. <button class="lk" data-dongphieu="1">Đóng</button></div>`;
  if(region) return `<div class="card"><h3>Phiếu ${esc(p.id)}</h3><ol>${p.ds.map(c=>`<li>${esc(dongTomTat(c))} ${vungXem(c)}</li>`).join('')}</ol><button class="chip" data-dongphieu="1">Đóng phiếu</button></div>`;
  const opt = { ngayKy: p.ky || BT.homNay(), tyLeVay: p.bt && p.bt.tyLeVay, laiSau: p.bt && p.bt.laiSau, namVay: p.bt && p.bt.namVay };
  return `<div class="card phieuvao"><p class="mute small">Phiếu tham vấn khách gửi qua Zalo</p><h3>${esc(p.id || '')}</h3>
    <p class="mute small">Khách chọn lúc ${esc((p.luc || '').slice(11, 16))} ngày ${ngayVN((p.luc || '').slice(0, 10))} (giờ Việt Nam), ngày ký giả định ${ngayVN(opt.ngayKy)}.</p>
    <ol class="pv">${p.ds.map(c => {
      c = { ...c, ma: c.ma || (c.k.startsWith('can:') ? c.k.slice(4) : ''), label: c.label || c.k.slice(4) };
      const o = c.k.startsWith('can:') ? timCan(c.ma) : null;
      const txt = dongTomTat(c, opt).split('\n').map(esc).join('<br>');
      const doi = o && o.k && c.gia && o.k.gia !== c.gia ? `<br><span class="warn">Giá từ đã đổi: lúc khách chọn ${tien(c.gia)}, nay ${tien(o.k.gia)}.</span>` : o && !o.k && c.gia ? '<br><span class="warn">Căn không còn trong bảng giá hiện tại.</span>' : '';
      return `<li>${txt}${doi}${o ? `<br><button class="chip" data-pvmo="${esc(o.ma)}" data-pvpt="${esc(c.pttt || '')}">Mở bản tính căn này</button>` : ''}</li>`;
    }).join('')}</ol>
    <p class="mute small">Giá cuối tính lại theo bảng giá và chính sách hiện hành, cùng tham số vay khách đã chọn.</p>
    <button class="chip" data-dongphieu="1">Đóng phiếu</button></div>`;
}

/* ---------- phiếu ký gửi thứ cấp (PROJECT_RULES §16.5–16.7) ---------- */
const VAT_KPBT = 1.12;          // VAT 10% + kinh phí bảo trì 2%, chỉ dùng khi chủ nhà không điền giá gốc
const docSo = (v) => { const n = Number(String(v || '').replace(/[^\d]/g, '')); return Number.isFinite(n) && n > 0 ? n : 0; };
const soVN = (n) => n ? n.toLocaleString('vi-VN') + ' đ' : '—';
const MUC_HH = [3, 2, 1];
function mauChup(ten, moTa, svg) {
  return `<details class="mauchup"><summary>${esc(ten)}</summary><div class="mauchup-in">${svg}<p class="mute small">${esc(moTa)}</p></div></details>`;
}
const khungTrang = (hl) => `<svg viewBox="0 0 96 124" width="96" height="124" aria-hidden="true">
  <rect x="3" y="3" width="90" height="118" rx="4" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".55"/>
  ${[...Array(9)].map((_, i) => `<rect x="12" y="${20 + i * 11}" width="${i % 3 === 2 ? 48 : 72}" height="4" rx="2" fill="currentColor" opacity=".22"/>`).join('')}
  <rect x="${hl[0]}" y="${hl[1]}" width="${hl[2]}" height="${hl[3]}" rx="3" fill="none" stroke="#e3b366" stroke-width="2.5"/>
</svg>`;
const khungThe = `<svg viewBox="0 0 124 84" width="124" height="84" aria-hidden="true">
  <rect x="3" y="3" width="118" height="78" rx="7" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".55"/>
  <rect x="12" y="20" width="30" height="38" rx="3" fill="currentColor" opacity=".18"/>
  ${[...Array(4)].map((_, i) => `<rect x="50" y="${22 + i * 10}" width="${i === 0 ? 58 : 46}" height="4" rx="2" fill="currentColor" opacity=".22"/>`).join('')}
  <rect x="7" y="7" width="110" height="70" rx="5" fill="none" stroke="#e3b366" stroke-width="2.5"/>
</svg>`;
function consignHtml(u) {
  const consent = `<label class="check"><input type="checkbox" name="consent" required> <span>Tôi xác nhận là chủ sở hữu hoặc được chủ sở hữu uỷ quyền ký gửi căn này, và đồng ý để Nguyễn Anh Tú lưu, dùng thông tin để môi giới. Xem <a href="/chinh-sach-bao-mat/" target="_top">chính sách bảo mật</a>.</span></label>`;
  return `<form data-kind="consign" novalidate>
  <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
  <h4>Người ký gửi</h4>
  <label>Họ tên<input name="name" required minlength="2" maxlength="80" autocomplete="name"></label>
  <label>Số điện thoại / Zalo<input name="phone" required inputmode="tel" pattern="[0-9+ .\-]{9,16}" autocomplete="tel" placeholder="09xx xxx xxx"></label>
  <label>Email<input name="email" type="email" required maxlength="120" autocomplete="email" placeholder="ten@email.com"></label>

  <h4>Thông tin căn</h4>
  <label>Nhu cầu<select name="purpose"><option>Bán</option><option>Cho thuê</option></select></label>
  <label>Mã căn<input name="unit" required maxlength="80" value="${u ? esc(u.code) : ''}" placeholder="Ví dụ ${esc(DA ? DA.viDu : 'G1.12.CH05')}"></label>
  <label>Giá mua trên hợp đồng, đã gồm VAT và kinh phí bảo trì<input name="giaMuaHD" inputmode="numeric" required maxlength="20" placeholder="5500000000"></label>
  <label>Giá bán mong muốn<input name="giaBan" inputmode="numeric" required maxlength="20" placeholder="5900000000"></label>
  <p class="tinh">Giá chênh: <b id="hhChenh">—</b> <span class="mute small">(giá bán trừ giá mua trên hợp đồng, hệ thống tự tính)</span></p>
  <label class="check"><input type="checkbox" name="thuongLuong"> <span>Giá còn thương lượng</span></label>
  <label class="check"><input type="checkbox" name="giaNet"> <span>Giá net (chủ nhà nhận đủ, phí và thuế bên mua chịu)</span></label>
  <label>Giá mua chưa gồm VAT và kinh phí bảo trì <span class="mute small">(không bắt buộc — dùng để tính hoa hồng)</span><input name="giaMuaGoc" inputmode="numeric" maxlength="20" placeholder="Để trống thì hệ thống tạm tính"></label>

  <h4>Hoa hồng môi giới</h4>
  <p class="mute small">Tính trên giá bán cuối cùng = giá mua <b>chưa gồm</b> VAT và kinh phí bảo trì, cộng giá chênh. Chọn một mức:</p>
  <table class="hhtbl"><thead><tr><th>Mức</th><th class="r">Giao dịch trong 30 ngày</th><th class="r">Giao dịch sau 30 ngày</th></tr></thead><tbody>
  ${MUC_HH.map(p => `<tr><th>${p}%</th>
    <td class="r"><label class="hho"><input type="radio" name="hhMuc" value="trong30-${p}"> <span data-hh="trong30-${p}">—</span></label></td>
    <td class="r"><label class="hho"><input type="radio" name="hhMuc" value="sau30-${p}"> <span data-hh="sau30-${p}">—</span></label></td></tr>`).join('')}
  </tbody></table>
  <p class="mute small" id="hhGoc">Chưa đủ số để tính.</p>

  <h4>Tài liệu xác minh căn <span class="mute small">(được công khai thông tin)</span></h4>
  ${mauChup('Ảnh trang có tiêu đề hợp đồng', 'Chụp rõ phần tiêu đề và số hợp đồng ở đầu trang. Không cần che gì.', khungTrang([10, 10, 76, 16]))}
  ${mauChup('Ảnh bảng tính căn trong hợp đồng', 'Chụp trọn bảng diện tích, đơn giá và tổng giá. Giữ bảng nằm ngang, đủ bốn góc.', khungTrang([10, 52, 76, 34]))}
  <label>Ngày ký hợp đồng<input name="ngayHD" type="date" max="2099-12-31"></label>
  <h4>Tài liệu xác minh chính chủ <span class="mute small">(bảo mật, không công khai)</span></h4>
  ${mauChup('Ảnh CCCD hoặc VNeID', 'Chụp mặt có ảnh và số định danh, đủ bốn góc thẻ, không loá. Chỉ dùng để đối chiếu chính chủ.', khungThe)}
  ${mauChup('Ảnh phần thông tin cá nhân trên hợp đồng', 'Chụp đúng khối thông tin bên mua trên hợp đồng.', khungTrang([10, 28, 76, 24]))}
  <h4>Hình ảnh thực tế căn <span class="mute small">(nếu có)</span></h4>
  <p class="mute small">Chỉ nhận ảnh chụp thực tế. <b>Không nhận ảnh phối cảnh</b> của chủ đầu tư.</p>
  <div class="note small">Gửi phiếu xong anh/chị sẽ nhận một <b>mã phiếu</b>. Gửi các ảnh trên qua Zalo ${ZALO_TXT} kèm mã phiếu đó. Trang chưa nhận tải ảnh trực tiếp để tránh giữ giấy tờ tuỳ thân trên máy chủ khi chưa có chỗ lưu riêng.</div>
  <label>Ghi chú thêm<textarea name="note" maxlength="400" placeholder="Hướng, tầng, nội thất, thời điểm bàn giao…"></textarea></label>
  ${consent}
  <button class="btn primary block" type="submit">Gửi phiếu ký gửi</button><div class="status" role="status" aria-live="polite"></div></form>`;
}
function capNhatHoaHong(form) {
  if (!form) return;
  const g = n => docSo(form.elements[n] && form.elements[n].value);
  const hd = g('giaMuaHD'), ban = g('giaBan'), goc0 = g('giaMuaGoc');
  const chenh = hd && ban ? ban - hd : 0;
  const el = $('#hhChenh', form); if (el) el.textContent = chenh ? soVN(chenh) : '—';
  const goc = goc0 || (hd ? Math.round(hd / VAT_KPBT) : 0);
  const nen = goc ? goc + chenh : 0;
  const ghi = $('#hhGoc', form);
  if (ghi) ghi.textContent = nen
    ? `Giá bán cuối dùng để tính hoa hồng: ${soVN(nen)}${goc0 ? '' : ' — giá gốc là tạm tính bằng giá hợp đồng chia 1,12 vì chưa điền'}.`
    : 'Chưa đủ số để tính.';
  for (const sp of form.querySelectorAll('[data-hh]')) {
    const p = Number(sp.dataset.hh.split('-')[1]);
    sp.textContent = nen ? soVN(Math.round(nen * p / 100)) : '—';
  }
}
let formOpened = performance.now();
function formHtml(kind, u) {
  const consent = `<label class="check"><input type="checkbox" name="consent" required> <span>Tôi đồng ý để Nguyễn Anh Tú lưu và dùng thông tin này để liên hệ tư vấn. Xem <a href="/chinh-sach-bao-mat/" target="_top">chính sách bảo mật</a>.</span></label>`;
  const base = `<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><label>Họ tên<input name="name" required minlength="2" maxlength="80" autocomplete="name"></label><label>Số điện thoại / Zalo<input name="phone" required inputmode="tel" pattern="[0-9+ .\\-]{9,16}" autocomplete="tel" placeholder="09xx xxx xxx"></label>`;
  const send = t => `<button class="btn primary block" type="submit">${t}</button><div class="status" role="status" aria-live="polite"></div>`;
  if (kind === 'callback') return `<form data-kind="callback" novalidate>${base}<label>Thời điểm tiện gọi<select name="when"><option>Sớm nhất có thể</option><option>Buổi sáng</option><option>Buổi chiều</option><option>Buổi tối</option></select></label><label>Mục đích<select name="intent"><option>Mua để ở</option><option>Đầu tư / cho thuê</option><option>Đang so sánh</option></select></label>${consent}${send('Đặt lịch gọi lại · ' + state.cart.length + ' căn')}</form>`;
  return `<form data-kind="consign" novalidate>${base}<label>Nhu cầu<select name="purpose"><option>Bán</option><option>Cho thuê</option></select></label><label>Mã căn hoặc vị trí<input name="unit" required maxlength="160" value="${u ? esc(PROJECT + ' · ' + lab(u) + ' (' + u.code + ')') : ''}" placeholder="Phân khu, mã căn, dãy…"></label><label>Giá mong muốn<input name="price" maxlength="100" placeholder="Hoặc để trống để trao đổi"></label>${consent}${send('Gửi phiếu ký gửi')}</form>`;
}
async function submitForm(form) {
  const kind = form.dataset.kind, f = new FormData(form), status = $('.status', form), btn = $('button[type=submit]', form);
  const get = n => String(f.get(n) || '').trim();
  const phone = get('phone').replace(/[^\d+]/g, '');
  status.className = 'status';
  if (get('name').length < 2) { status.textContent = 'Vui lòng nhập họ tên.'; status.classList.add('err'); form.name.focus(); return; }
  if (!/^(\+84|84|0)\d{8,9}$/.test(phone)) { status.textContent = 'Số điện thoại chưa đúng. Ví dụ: 0978 618 149.'; status.classList.add('err'); form.phone.focus(); return; }
  if (!f.get('consent')) { status.textContent = 'Cần tick đồng ý để chúng tôi liên hệ.'; status.classList.add('err'); return; }
  if (kind === 'consign') {
    const sai = (msg, tr) => { status.textContent = msg; status.classList.add('err'); if (tr) tr.focus(); };
    if (!get('unit')) { sai('Vui lòng ghi mã căn.', form.unit); return; }
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(get('email'))) { sai('Email chưa đúng.', form.email); return; }
    if (!docSo(get('giaMuaHD'))) { sai('Vui lòng ghi giá mua trên hợp đồng.', form.giaMuaHD); return; }
    if (!docSo(get('giaBan'))) { sai('Vui lòng ghi giá bán mong muốn.', form.giaBan); return; }
    if (docSo(get('giaBan')) < docSo(get('giaMuaHD'))) { sai('Giá bán đang thấp hơn giá mua. Kiểm tra lại giúp em.', form.giaBan); return; }
  }
  const body = {
    kind, project: kind === 'consign' ? (VUNG ? (daCua(state.daSel) || VUNG).ten : DU_AN[duAnCua(state.zone)].ten) : tenDuAnCart(), zone: ZONES.find(z => z.key === state.zone)?.name || '', name: get('name'), phone, consent: true,
    units: kind === 'callback' ? state.cart.map(c => dongTomTat(c).replace(/\n\s*/g, ' · ')) : [],
    intent: get('intent'), budget: get('budget'), note: kind === 'callback' ? state.tvNhan.trim() : get('note'), when: get('when'), purpose: get('purpose'), unit: get('unit'), price: get('price'),
    website: get('website'), t: Math.round(performance.now() - formOpened), page: location.pathname + location.hash,
  };
  if (kind === 'consign') {
    const hd = docSo(get('giaMuaHD')), ban = docSo(get('giaBan')), goc0 = docSo(get('giaMuaGoc'));
    const goc = goc0 || Math.round(hd / VAT_KPBT), chenh = ban - hd, nen = goc + chenh;
    const muc = get('hhMuc'), p = muc ? Number(muc.split('-')[1]) : 0;
    Object.assign(body, {
      email: get('email'), giaMuaHD: hd, giaBan: ban, giaChenh: chenh,
      giaMuaGoc: goc, giaGocTamTinh: !goc0, giaBanCuoi: nen,
      thuongLuong: !!f.get('thuongLuong'), giaNet: !!f.get('giaNet'),
      ngayHD: get('ngayHD'), hoaHongMuc: muc, hoaHongPhanTram: p,
      hoaHongDuTinh: p ? Math.round(nen * p / 100) : 0,
    });
  }
  btn.disabled = true; const old = btn.textContent; btn.textContent = 'Đang gửi…'; status.textContent = '';
  try {
    const r = await fetch('/api/tim-nha', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || !j.ok || !j.stored) throw Error(j.error || r.status);
    form.outerHTML = `<div class="done" role="status"><b>Đã nhận phiếu ${esc(j.id)}</b><p>${kind === 'consign' ? 'Phiếu ký gửi' : kind === 'callback' ? 'Lịch gọi lại' : 'Yêu cầu của anh/chị'} đã được lưu. Tư vấn viên sẽ liên hệ qua số ${esc(phone)} sớm nhất. Cần gấp, nhắn Zalo ${ZALO_TXT}.</p>${kind === 'consign' ? `${j.auto && j.auto.camOn ? `<p>Thư xác nhận đã gửi tới <b>${esc(body.email)}</b>. Sau ${15} ngày em sẽ hỏi lại anh/chị tình trạng căn qua email.</p>` : ''}<p><b>Còn một bước:</b> gửi các ảnh hợp đồng và giấy tờ chính chủ qua Zalo ${ZALO_TXT}, nhắn kèm mã phiếu <b>${esc(j.id)}</b>. Chưa có ảnh thì chưa đăng căn lên giỏ hàng được.</p><a class="btn block" href="https://zalo.me/${ZALO}" target="_blank" rel="noopener">Mở Zalo gửi ảnh kèm mã ${esc(j.id)}</a>` : ''}</div>`;
    if (kind === 'callback') renderFlow();
  } catch (err) {
    btn.disabled = false; btn.textContent = old;
    const msg = ['Yêu cầu', 'Dự án: ' + body.project, body.units.length ? 'Căn: ' + body.units.join('; ') : '', kind === 'consign' ? 'Ký gửi: ' + body.unit + ' · ' + body.purpose + (body.price ? ' · giá ' + body.price : '') : '', 'Tên: ' + body.name, 'SĐT: ' + phone, body.note ? 'Ghi chú: ' + body.note : ''].filter(Boolean).join('\n');
    status.className = 'status err';
    status.innerHTML = 'Chưa gửi được, <b>phiếu CHƯA được lưu</b>. Bấm nút dưới để sao chép nội dung rồi gửi qua Zalo.';
    const z = document.createElement('a'); z.className = 'btn block'; z.textContent = 'Sao chép nội dung và mở Zalo';
    z.href = 'https://zalo.me/' + ZALO; z.target = '_blank'; z.rel = 'noopener';
    z.onclick = () => { try { navigator.clipboard.writeText(msg); } catch {} };
    status.after(z);
  }
}

/* ---------- sự kiện giao diện ---------- */
document.addEventListener('change', e => {
  const k = e.target.dataset && e.target.dataset.canloc;
  if (!k) return;
  state[k] = e.target.value; state.keepScroll = true; render();
});
document.addEventListener('click', e => {
  const hl = e.target.closest('[data-hoilo]'); if (hl) { hoiLoZalo(hl.dataset.hoilo); return; }
  if (e.target.closest('[data-xemlo]')) { const t = $('#loThe'); if (t) t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); return; }
  if (e.target.closest('[data-donglo]')) { state.loSel = null; refreshStates(); loNho(); state.keepScroll = true; render(); return; }
  const el = e.target.closest('[data-tab],[data-zone],[data-go],[data-type],[data-unit],[data-cart],[data-mode],[data-zoom],[data-base],[data-sun]'); if (!el) return;
  const d = el.dataset;
  if (d.tab) { state.tab = d.tab; render(); }
  else if (d.go) { state.tab = d.go; render(); }
  else if (d.zone) { if (!d.zone.includes(':')) selectZone(d.zone); }   // nhãn ga, công trình (ga:…, ct:…) tự xử lý trong onclick
  else if (d.type !== undefined) selectType(+d.type);
  else if (d.unit !== undefined) { const i = +d.unit; if (i < 0) { selectUnit(-1); state.tab = 'chon'; fly(zoneView('casa', state.type)); render(); } else selectUnit(i); }
  else if (d.cart) { state.keepScroll = true; const c = state.cart.find(x => x.k === d.cart); toggleCart(d.cart, d.label || (c || {}).label, d.sub || (c || {}).sub); }
  else if (d.mode) { if (d.mode === 'status' && !hasInv()) return; state.mode = d.mode; uploadStatic(); render(); }
  else if (d.zoom) { $('#lbImg').src = d.zoom; $('#lightbox').hidden = false; $('#lbClose').focus(); }
  else if (d.base) { state.base = d.base; state.keepScroll = true; if (d.base !== 'plan' && state.osm === 'chua') loadOsm(); dirty = true; render(); }
  else if (d.sun === 'now') { state.sunT = null; capNhatNang(); state.keepScroll = true; render(); }
});
document.addEventListener('input', e => {
  if (e.target.id === 'sunh') {
    const d = new Date(); const g = new Date(d.toLocaleString('en-US', { timeZone: 'Asia/Ho_Chi_Minh' }));
    const nua = Date.now() - (g.getHours() * 3600 + g.getMinutes() * 60 + g.getSeconds()) * 1000;
    state.sunT = nua + Number(e.target.value) * 600000;
    capNhatNang(); const b = $('.sunbar b'); if (b) b.textContent = gioPhut(state.sunT);
    const c = $('#clock'); if (c) c.textContent = gioPhut(state.sunT);
    return;
  }
  const fc = e.target.closest && e.target.closest('form[data-kind=consign]');
  if (fc) { capNhatHoaHong(fc); return; }
  if (e.target.id === 'tvTen') { state.tvTen = e.target.value; return; }
  if (e.target.id === 'tvNhan') { state.tvNhan = e.target.value; return; }
  if (e.target.id === 'qcan') { state.qcan = e.target.value; const pos = e.target.selectionStart; state.keepScroll = true; render(); const q = $('#qcan'); if (q) { q.focus(); q.setSelectionRange(pos, pos); } return; }
  if (e.target.id === 'q') { state.q = e.target.value; const pos = e.target.selectionStart; state.keepScroll = true; render(); const q = $('#q'); q.focus(); q.setSelectionRange(pos, pos); } });
document.addEventListener('change', e => {
  if (e.target.id === 'sunh') { state.keepScroll = true; render(); return; }
  if (e.target.id === 'sheet') { state.sheet = +e.target.value; state.keepScroll = true; render(); return; }
  const bt = e.target.dataset && e.target.dataset.bt;
  if (bt) {
    const v = e.target.value;
    if (bt === 'xuan2027') maXuan2027 = e.target.checked ? v : null;
    else if (bt === 'ngayKy') state.bt.ngayKy = /^\d{4}-\d{2}-\d{2}$/.test(v) ? v : null;
    else if (bt === 'tyLeVay') state.bt.tyLeVay = Math.max(0, Math.min(.7, +v || 0));
    else if (bt === 'laiSau') state.bt.laiSau = Math.max(0, Math.min(25, +String(v).replace(',', '.') || 0));
    else if (bt === 'namVay') state.bt.namVay = +v || 25;
    state.keepScroll = true; render(); return;
  }
  const tv = e.target.dataset && e.target.dataset.tvpttt;
  if (tv) { const c = state.cart.find(x => x.k === tv); if (c) { c.pttt = e.target.value; saveCart(); state.keepScroll = true; render(); } }
});
document.addEventListener('submit', e => {
  const ta = e.target.closest('form[data-aptim]');
  if (ta) { e.preventDefault(); const v = ta.elements.ma.value.toUpperCase().replace(/\s+/g, ''); if (!moArtisan(v)) { const s = ta.querySelector('input'); s.setCustomValidity('Không tìm thấy mã căn này'); s.reportValidity(); setTimeout(() => s.setCustomValidity(''), 2500); } return; }
  const t = e.target.closest('form[data-timcan]');
  if (t) { e.preventDefault(); const v = t.elements.ma.value; if (!moLoMH(v) && !moCan(v) && !moArtisan(v.toUpperCase().replace(/\s+/g, ''))) { const s = t.querySelector('input'); s.setCustomValidity('Không tìm thấy mã căn này'); s.reportValidity(); setTimeout(() => s.setCustomValidity(''), 2500); } return; }
  const f = e.target.closest('form[data-kind]'); if (f) { e.preventDefault(); submitForm(f); }
});
document.addEventListener('toggle', e => { if (e.target.id === 'consignBox') state.openConsign = e.target.open; }, true);
$('#lbClose').onclick = () => { $('#lightbox').hidden = true; };
$('#lightbox').onclick = e => { if (e.target.id === 'lightbox') $('#lightbox').hidden = true; };
addEventListener('keydown', e => { if (e.key === 'Escape') $('#lightbox').hidden = true; });
$('#bIn').onclick = () => { T.dist = Math.max(28, T.dist * .72); dirty = true; };
$('#bOut').onclick = () => { T.dist = Math.min(XA_NHAT, T.dist / .72); dirty = true; };
$('#bNorth').onclick = () => {
  if (!mapFrame) return;
  if (region?.plane) region.refit(mapFrame.yawN);
  else fly({yaw:mapFrame.yawN});
};
for (const b of document.querySelectorAll('[data-docao]')) b.onclick = () => { selectUnit(-1); fly(gocDoCao(+b.dataset.docao)); };
$('#bHome').onclick = () => { selectUnit(-1); selectZone('all'); fly(homeView()); };
// Điện thoại: nút "Thêm" gom các công cụ ít dùng (Nắng, Khối 3D, giờ nắng, độ cao, thu phóng…) để sa bàn rộng hơn
(() => {
  const bh = $('#bHome'); if (!bh || $('#bThem')) return;
  const b = document.createElement('button'); b.className = 'bb them'; b.id = 'bThem'; b.type = 'button'; b.setAttribute('aria-expanded', 'false');
  b.innerHTML = '⋯ <span>Thêm</span>'; bh.after(b);
  b.onclick = () => { const app = $('#app'), mo = !app.classList.contains('them-mo'); app.classList.toggle('them-mo', mo); b.setAttribute('aria-expanded', String(mo)); b.querySelector('span').textContent = mo ? 'Thu gọn' : 'Thêm'; };
})();
$('#bRanh').onclick = () => { state.ranh = !state.ranh; dirty = true; render(); };
$('#bNight').onclick = () => { state.night = !state.night; dirty = true; render(); };
$('#bLabels').onclick = () => { state.manualLabels=true; state.hideLabels = !state.hideLabels; dirty = true; render(); };
if (sharedRegion) $('#zoneChips').addEventListener('click',e=>{
  if(e.target.closest('[data-regional-base]')) $('#bBase').click();
});
$('#bBase').onclick = () => {
  if (sharedRegion) {
    if (state.osm==='dang') return;
    state.base=state.base==='osm'?'plan':'osm';
    if(state.base==='plan')osm.tiles?.pause();
    if(state.base==='osm'&&state.osm!=='xong') loadOsm();
    dirty=true;updateMapUI();return;
  }
  const thu = ['osm', 'plan', 'blend'];
  state.base = thu[(thu.indexOf(state.base) + 1) % 3];
  if (state.base !== 'plan' && state.osm === 'chua') loadOsm();
  dirty = true; render();
};
document.addEventListener('click', e => {
  const r = e.target.closest('.rb'); if (!r) return;
  const k = r.dataset.rail;
  if (k === 'blocks') { state.blocks = !state.blocks; dirty = true; render(); return; }
  state.rail = state.rail === k ? null : k;
  if (state.rail === 'cart') { state.tab = 'chon'; if (state.zone !== 'all' && !canPK(state.zone).length) selectZone('all'); }
  else if (state.rail === 'env') state.tab = 'env';
  else if (state.rail === 'metro') { state.rail = null; moMetro(); return; }
  else if (!state.rail && (state.tab === 'env' || state.tab === 'metro')) state.tab = 'chon';
  if (state.rail !== 'floors') { state.cut = 0; dirty = true; }
  render();
  if (state.rail === 'cart') { const g = $('#roGia'); if (g) g.scrollIntoView({ block: 'start' }); }
});
document.addEventListener('click', e => {
  const f = e.target.closest('[data-cut]'); if (!f) return;
  state.cut = Number(f.dataset.cut); dirty = true; render();
});
document.addEventListener('click', e => {
  const b = e.target.closest('[data-mbtang],[data-mbdong],[data-mbbuoc],[data-mbcan],[data-pttt],[data-xem3d],[data-rohang],[data-chitrong],[data-mbky],[data-chon],[data-canmo],[data-chat],[data-chepl],[data-tvxem],[data-pvmo],[data-dongphieu],[data-inphieu]'); if (!b) return;
  const d = b.dataset; state.keepScroll = true;
  if (d.mbdong) dongMatBang();
  else if (d.mbtang) moMatBang(d.mbtang, null, d.mbkhu);
  else if (d.mbbuoc) buocTang(+d.mbbuoc);
  else if (d.mbcan !== undefined) chonCanMB(+d.mbcan);
  else if (d.pttt) { state.pttt = state.pttt === d.pttt ? null : d.pttt; const c = canDangXem(); if (c && inCart('can:' + c.ma) && state.pttt) { const it = state.cart.find(x => x.k === 'can:' + c.ma); it.pttt = state.pttt; saveCart(); } render(); if (state.pttt) { const p = $('#phieu'); if (p) p.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' }); } }
  else if (d.mbky) { state.consignMa = d.mbky; state.openConsign = true; state.tab = 'thamvan'; state.keepScroll = false; render(); const c = $('#consignBox'); if (c) c.scrollIntoView({ block: 'start' }); }
  else if (d.chitrong) { state.chiTrong = !state.chiTrong; state.keepScroll = true; render(); }
  else if (d.rohang) { napRoHang(true).then(() => dungLaiKhoi()); }
  else if (d.xem3d) { bayToiCan(); $('#stage').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
  else if (d.chon) chonCanThamVan(d.chon);
  else if (d.canmo) moCan(d.canmo);
  else if (d.chat) chatZalo();
  else if (d.chepl) { const ok = saoChep(state.daChat ? state.daChat.txt : ''); thongBao(ok ? 'Đã sao chép bản tóm tắt.' : 'Chạm giữ vào khung chữ để sao chép.'); }
  else if (d.tvxem) { const c = state.cart.find(x => x.k === d.tvxem); if (c) moCan(c.ma || c.k.slice(4), { pttt: c.pttt || null }); }
  else if (d.pvmo) { const p = state.phieu; if (p && p.bt) Object.assign(state.bt, { ngayKy: p.ky || null, tyLeVay: p.bt.tyLeVay ?? .7, laiSau: p.bt.laiSau ?? 10.5, namVay: p.bt.namVay ?? 25 }); moCan(d.pvmo, { pttt: d.pvpt || null }); }
  else if (d.dongphieu) { state.phieu = null; try { history.replaceState(null, '', '#' + state.zone); } catch {} render(); }
  else if (d.inphieu) { document.documentElement.classList.add('in-phieu'); setTimeout(() => print(), 30); }
});
document.addEventListener('click', e => { const g = e.target.closest('[data-ga]'); if (g) moMetro(g.dataset.ga); });
document.addEventListener('click', e => { const g = e.target.closest('[data-ct]'); if (g) moCongTrinh(g.dataset.ct); });
document.addEventListener('click', e => {
  const g = e.target.closest('[data-da],[data-dachon]'); if (!g) return;
  if (g.dataset.da) moDuAn(g.dataset.da);
  else { const d = daCua(g.dataset.dachon); if (!d) return; state.keepScroll = true; toggleCart('da:' + d.id, d.ten, 'nhờ tư vấn gửi giỏ hàng, bảng giá'); }
});
document.addEventListener('click', e => {
  const b = e.target.closest('[data-detang],[data-dedong],[data-tmchon]'); if (!b) return;
  if (b.dataset.detang) moTangDe(b.dataset.detang);
  else if (b.dataset.dedong) dongTangDe();
  else { const t = b.dataset.tmchon; state.keepScroll = true; toggleCart('tm:tang-' + t, 'Nam Mekong · khối đế ' + DE[t].ten, t === '1' ? 'mặt bằng thương mại dịch vụ, nhờ tư vấn gửi bảng giá' : 'văn phòng, nhờ tư vấn gửi bảng giá'); }
});
document.addEventListener('click', e => {
  const b = e.target.closest('[data-apmo],[data-apchon]'); if (!b) return;
  if (b.dataset.apmo) moArtisan(b.dataset.apmo);
  else { state.keepScroll = true; apChon(b.dataset.apchon); }
});
document.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.aploc; if (k) { state[k] = e.target.value; state.keepScroll = true; render(); } });
document.addEventListener('keydown', e => {
  if ((e.key === 'Enter' || e.key === ' ') && e.target.dataset && e.target.dataset.canmo) { e.preventDefault(); moCan(e.target.dataset.canmo); }
  if ((e.key === 'Enter' || e.key === ' ') && e.target.dataset && e.target.dataset.apmo) { e.preventDefault(); moArtisan(e.target.dataset.apmo); }
});
document.addEventListener('change', e => { if (e.target.id === 'mbTangSel') moMatBang(e.target.value); });
document.addEventListener('click', e => {
  const m = e.target.closest('[data-market]'); if (!m || m.disabled) return;
  state.market = m.dataset.market; uploadStatic(); render();
});
addEventListener('afterprint', () => document.documentElement.classList.remove('in-phieu'));
addEventListener('hashchange', openHash);
new ResizeObserver(() => { dirty = pickDirty = true; region?.refit(); }).observe(canvas);

function capNhatNang() { SUN = sunNow(); dirty = true; }

/* ---------- khởi động ---------- */
(async () => {
  render(); buildLabels();
  const lay = (u, o) => VUNG ? Promise.resolve(null) : fetch(u, o).then(r => r.ok ? r.json() : null).catch(() => null);
  const layChiTiet = DA?.minhHoaToanKhu ? ()=>Promise.resolve(null) : lay;
  const layNM = (u, o) => DA ? Promise.resolve(null) : lay(u, o);   // tệp riêng của sa bàn Thành phố mới
  const anhNen = () => new Promise(res => { const im = new Image(); im.onload = () => res(im); im.onerror = () => { const c = document.createElement('canvas'); c.width = c.height = 2; res(c); }; im.src = VUNG || DA ? '' : 'plan.webp'; });
  const [geoRaw, invData, plan, gref, chan, canHo, ranh, matBang, chinhSachDL, layoutDL, metroDL, artDL, ctDL, danDL] = await Promise.all([
    layNM('geometry.json').then(x => x || []),
    layNM('inventory.json', { cache: 'no-cache' }),
    anhNen(),
    VUNG || DA ? Promise.resolve({ duAn: (VUNG || DA).ten, neo: { planX: 480, planY: 270, lat: (VUNG || DA).neo[0], lon: (VUNG || DA).neo[1] }, tyLe: { metTrenDonVi: 1 }, huong: { bacSoVoiTrucDocAnh: 0 } }) : lay('georef.json'),
    layChiTiet('chan-thap.json'),
    layChiTiet('can-ho.json', { cache: 'no-cache' }),
    layNM('ranh-du-an.json'),
    lay(DA && DA.matBang || 'mat-bang.json'),
    layChiTiet('chinh-sach.json', { cache: 'no-cache' }),
    layChiTiet('layout.json'),
    layNM('metro.json'),
    layNM('artisan.json?v=2.175.0'),
    VUNG || DA ? ((VUNG || DA).congTrinh ? fetch((VUNG || DA).congTrinh).then(r => r.ok ? r.json() : null).catch(() => null) : Promise.resolve(null)) : lay('cong-trinh.json?v=2.161.0'),
    DA ? Promise.resolve(null) : fetch(VUNG ? VUNG.duAn : 'du-an-nen.json?v=2.183.0').then(r => r.ok ? r.json() : null).catch(() => null),
  ]);
  if (invData && invData.units) inv = invData;
  if (gref) { GEO = gref; geo.init(gref); }
  else geo.init({ tyLe: { metTrenDonVi: geo.mpu }, huong: { bacSoVoiTrucDocAnh: geo.north }, neo: { lat: geo.lat0, lon: geo.lon0, planX: 488, planY: 268 } });
  mapFrame = geo.ok && window.natMapFrame(geo);
  RANH = ranh || (DA && DA.ranh ? { ten: DA.ten, diem: DA.ranh.diem, dienTichHa: DA.ranh.dienTichHa, nguon: DA.ranh.nguon } : null); CHAN = chan; CAN = canHo; MB = matBang; CS = chinhSachDL; LAYOUT = layoutDL; METRO = metroDL; ART = artDL; CT = ctDL; DAN = danDL;
  if (DAN) for (const d of DAN.duAn) { if (!d.tam && d.ll && geo.ok) { const [wx, wy] = geo.world(d.ll[0], d.ll[1]); d.tam = [wx, PLAN_H - wy]; } d.xoay = d.xoay || 0; }
  // công trình mốc khai theo toạ độ (sa bàn vùng): khối tính bằng mét Đông/Bắc so với ll
  if (CT) for (const c of CT.congTrinh) if (c.ll && c.khoiM && geo.ok) {
    const [wx, wy] = geo.world(c.ll[0], c.ll[1]); c.tam = [wx, PLAN_H - wy];
    c.khoi = c.khoiM.map(([e, n, w, h, g, z0, z, col, mau]) => [c.tam[0] + e, c.tam[1] - n, w, h, g, z0, z, col, mau]);
  }
  // bóc tầng dự án vùng: mặt bằng tầng và mã căn theo bản tính (du-an.json > canBoc)
  if ((VUNG || city) && DAN) {
    const ds = DAN.duAn.filter(d => d.canBoc && d.tam);
    const kq = await Promise.all(ds.map(d => fetch(d.canBoc).then(r => r.ok ? r.json() : null).catch(() => null)));
    ds.forEach((d, i) => { const v = kq[i]; if (!v) return; v.d = d; VTBS[d.id] = v; NHOM['vtb:' + d.id] = 4 + i; vtChuanBi(v); });
  }
  if (VUNG) { Object.assign(HOME, tatCaView()); if (VUNG.home && !sharedRegion) Object.assign(HOME, { tx: VUNG.home.tam[0], ty: W(VUNG.home.tam[1]), tz: VUNG.home.tz || 0, yaw: VUNG.home.yaw, pitch: VUNG.home.pitch, dist: VUNG.home.dist }); state.tatCa = true; }
  if (sharedRegion) {
    prepareRegion();
    if (DAN && window.createRegionUnits) {
      let group=50;
      for(const d of DAN.duAn) if(d.detail) for(const t of d.toa) NHOM['region:'+d.id+':'+t.ten]=group++;
      region=window.createRegionUnits({getYaw:()=>T.yaw,state,gl,canvas,esc,daCua,moDuAn,render,syncHash,fly,toggleCart,
        W,rad,NHOM,drawFloorTexture,tiaMatDat,trongDaGiac,invalidate:()=>{dirty=true;}});
      state.cart=state.cart.map(c=>mucVung(c.k)).filter(Boolean);
    } else state.cart=[];
    state.hideLabels=false;
    state.base='osm';
    const focus=(DAN?.duAn || []).filter(d=>d.featured);
    if(focus.length){
      const avg=i=>focus.reduce((sum,d)=>sum+d.tam[i],0)/focus.length;
      const radius=Math.max(...focus.map(d=>Math.hypot(d.tam[0]-avg(0),d.tam[1]-avg(1))));
      Object.assign(HOME,{tx:avg(0),ty:W(avg(1)),tz:41,yaw:mapFrame.yawN,pitch:.49,dist:Math.max(710,radius*4.7)});
      state.tatCa=false;
    }
    if(VUNG.home){const h=VUNG.home;Object.assign(HOME,{tx:h.tam[0],ty:W(h.tam[1]),tz:h.tz,yaw:h.yaw,pitch:h.pitch,dist:h.dist});}
  }
  if (MB) for (const k of Object.keys(MB)) { MB[k].tangDung = MB[k].mb.flatMap(p => p.tang); MB[k].toa = [{ ten: k.toUpperCase(), tangCuoi: DA ? TANG_BEACON.length : 30 }]; }
  if (!sharedRegion) await hoiNen();
  if (DA && DA.roHang) await napRoHang(false);
  TOWERS = dungThap(); buildLabels();
  if (CHUP) {
    // Ảnh đại diện luôn chụp lúc trời sáng, không phụ thuộc giờ chạy script: ?gio=14 (giờ Việt Nam, mặc định 14:00)
    const gio = +(new URLSearchParams(location.search).get('gio') || 14), vn = new Date(Date.now() + 7 * 3600e3);
    state.sunT = Date.UTC(vn.getUTCFullYear(), vn.getUTCMonth(), vn.getUTCDate()) - 7 * 3600e3 + gio * 3600e3;
  }
  capNhatNang();
  setInterval(() => { if (state.sunT == null) { capNhatNang(); if (state.tab === 'env') render(); } }, 60000);
  buildUnits(geoRaw);
  datThucDia(); VT.dich = viTriDich(); datViTri(VT.dich);
  if (gl) {
    try { initGL(sharedRegion ? regionDiagram() : plan); if (CHUP && DA?.phoiCanh) state.pcMo=DA.phoiCanh.mo ?? .7; napPhoiCanh(); thanhPhoiCanh(); capNhatGioiHan(); resize(); buildRanh(); const h = homeView(); Object.assign(C, { ...h, dist: Math.min(XA_NHAT, h.dist * 1.6), pitch: 1.3 }); fly(h, coarseScreen); requestAnimationFrame(frame); if (state.base !== 'plan') loadOsm(); }
    catch (err) { console.error(err); $('#nogl').hidden = false; }
  } else if(sharedRegion && DAN && window.mountRegionMap){
    drawRegionMap=window.mountRegionMap({stage:canvas.parentElement,plan:regionDiagram(),span:regionSpan,
      state,projects:DAN.duAn,geo,osm});
    loadOsm();
  } else $('#nogl').hidden = false;
  if (!CHUP && mapFrame && window.natBatTrach && (gl || drawRegionMap)) {
    batTrach=window.natBatTrach.mount({
      stage:canvas.parentElement,flat:!gl,frame:mapFrame,heading:()=>C.yaw,
      freeze:()=>{ if(gl)fly({...C},true); },
      ground:(x,y)=>gl ? tiaMatDat(x,y,Math.max(0,catHienTai())) : [x,-y],
      context:()=>{
        const slug=state.daSel || '', part=region?.suffix() || '';
        const code=new URLSearchParams(part).get('can') || state.vt?.sel || state.apMa;
        const project=slug && daCua(slug)?.ten;
        const unit=code || canDangXem()?.ma || U[state.sel]?.code || '';
        const key=[slug,part,state.zone,state.mb?.tang,state.mb?.sel,state.sel,unit,catHienTai()].join('|');
        return {key,label:[project,unit].filter(Boolean).join(' · ')};
      }
    });
  }
  render(); openHash();
  window.__blanca = { region, VT, cityStats:()=>cityRenderer?.stats, moCongTrinh, moDuAn, moMetro, METRO: () => METRO, fly, CAN: () => CAN, MB: () => MB, CS: () => CS, LAYOUT: () => LAYOUT, moMatBang, dongMatBang, mbHit, moCan, timCan, layoutCua, chatZalo, linkPhieu, tomTatTxt, dongTomTat, gocDoCao, doCaoMet, state, U, C, T, osmDetail, osmXa, osmGiua, osmGan, osm, tiaMatDat, phongTai, selectUnit, selectZone, geo, osm, sunNow, SUN: () => SUN, capNhatNang, RANH: () => RANH, NEN, TOWERS: () => TOWERS, VT };
})().catch(err => { console.error(err); $('#pane').innerHTML = '<h2>Chưa tải được dữ liệu sa bàn</h2><p class="mute">Vui lòng tải lại trang hoặc nhắn Zalo ' + ZALO_TXT + '.</p>'; });
})();

// Gợi ý thao tác cho màn hình cảm ứng: hiện một lần, chạm bất kỳ đâu hoặc sau 4 giây thì ẩn.
(() => {
  const h = document.getElementById('touchHint'); if (!h || !matchMedia('(pointer:coarse)').matches) return;
  let seen = false; try { seen = localStorage.getItem('sb.hint.orbit1') === '1'; } catch {}
  if (seen) return;
  h.hidden = false;
  const off = () => { h.hidden = true; try { localStorage.setItem('sb.hint.orbit1', '1'); } catch {} };
  document.getElementById('gl').addEventListener('pointerdown', off, { once: true });
  setTimeout(off, 4000);
})();
