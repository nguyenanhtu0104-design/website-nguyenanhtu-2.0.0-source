/* Lõi tính Solaria Rise theo bản tính mẫu của chủ đầu tư ngày 15/12/2026 (SRB-003.07, SRB-014.05).
   - Hai bảng giá: Giá 1 (Nhanh, Chuẩn, BS01), Giá 2 (Giãn, BS02), đều chưa VAT, chưa phí bảo trì.
   - Chiết khấu trừ lần lượt: quà theo loại căn → 0,4% không phát hành bảo lãnh → Nam Long Club → 6,5% thanh toán nhanh.
   - VAT 10%, giá gồm VAT làm tròn LÊN hàng nghìn; phí bảo trì 2% giá chưa VAT, thu khi bàn giao.
   - Mỗi đợt = % × giá gồm VAT, làm tròn XUỐNG hàng nghìn; đợt cấp sổ = phần còn lại.
   - Vay: 24 tháng đầu trả lãi cố định 7%/năm, ân hạn gốc; sau đó gốc chia đều, lãi theo dư nợ giảm dần.
   Chạy trên trình duyệt (window.SolariaTinh) và Node (tests/solaria-bang-tinh.mjs). */
(function (root) {
  'use strict';
  var R = Math.round;
  function hai(n) { return (n < 10 ? '0' : '') + n; }
  function congThang(s, k) {
    var p = s.split('-').map(Number), m = p[0] * 12 + p[1] - 1 + k, y = Math.floor(m / 12); m = m % 12;
    return y + '-' + hai(m + 1) + '-' + hai(Math.min(p[2], new Date(Date.UTC(y, m + 1, 0)).getUTCDate()));
  }
  function gia2TuGia1(g1, cs) { return R(g1 * cs.heSoGia2); }
  function tinhGia(gia, loai, pt, cs, o) {
    var con = gia, ck = [];
    function tru(ten, tyLe, so) { if (!so) return; ck.push({ ten: ten, tyLe: tyLe, so: so }); con -= so; }
    if (o.ky <= cs.quaDen) tru('Quà tặng theo loại căn', null, Math.min(con, cs.qua[loai] || 0));
    if (o.khongBaoLanh) tru('Không phát hành bảo lãnh ngân hàng', cs.khongBaoLanh, con * cs.khongBaoLanh);
    if (o.club) tru('Nam Long Club', o.club, con * o.club);
    if (pt.ck) tru('Thanh toán nhanh', pt.ck, con * pt.ck);
    var P = R(con), PV = Math.ceil(P * (100 + cs.vat) / 100 / 1000 - 1e-9) * 1000, K = R(P * cs.kpbt / 100);
    ck.forEach(function (c) { c.so = R(c.so); });
    return { P0: gia, ck: ck, tongCk: gia - P, P: P, V: PV - P, PV: PV, K: K, T: PV + K };
  }
  function lich(g, pt, ky) {
    var rows = [], da = 0;
    pt.dot.forEach(function (d) {
      var ngay = d.moc === 'ky' ? ky : d.moc === 'ky+1' ? congThang(ky, 1) : d.moc === 'so' ? '' : (d.moc + '-01' < ky ? ky : d.moc + '-01');
      var so = d.moc === 'so' ? g.PV - da : Math.floor(g.PV * d.pt / 100 / 1000 + 1e-9) * 1000; da += so;
      rows.push({ ten: d.ten, pt: d.pt, ngay: ngay, so: so, nh: !!d.nh, banGiao: !!d.banGiao });
    });
    // phí bảo trì do khách trả cùng đợt bàn giao
    var i = -1; rows.forEach(function (r, k) { if (r.banGiao && !r.nh) i = k; });
    if (i >= 0) { rows[i].so += g.K; rows[i].kpbt = true; }
    else { rows.forEach(function (r, k) { if (r.banGiao && i < 0) i = k; }); rows.splice(i, 0, { ten: 'Bàn giao nhà · phí bảo trì', pt: null, ngay: rows[i].ngay, so: g.K, nh: false, banGiao: true, kpbt: true }); }
    var luy = 0; rows.forEach(function (r) { luy += r.so; r.luyKe = luy; });
    var kh = rows.filter(function (r) { return !r.nh; }).reduce(function (s, r) { return s + r.so; }, 0);
    return { rows: rows, tong: luy, kh: kh, nh: luy - kh };
  }
  /* o: { tuThang 'YYYY-MM', nam, laiSau, laiNH } — lãi %/năm */
  function vay(L, cs, o) {
    var h = cs.htls, N = R(o.nam * 12), n = Math.min(h.thang, N - 1), goc = L / (N - n), du = L, nam = [], lai = 0, cdt = 0;
    for (var k = 0; k < N; k++) {
      var y = Math.floor(k / 12), uu = k < n, l = du * (uu ? h.lai : o.laiSau) / 1200, g = uu ? 0 : goc, c = uu ? du * Math.max(0, o.laiNH - h.lai) / 1200 : 0;
      if (!nam[y]) nam[y] = { nam: y + 1, tu: congThang(o.tuThang + '-01', y * 12).slice(0, 7), den: congThang(o.tuThang + '-01', Math.min(N, y * 12 + 12) - 1).slice(0, 7), duDau: du, goc: 0, lai: 0, cdt: 0, thang: 0, uuDai: uu };
      var r = nam[y]; r.goc += g; r.lai += l; r.cdt += c; r.thang++; lai += l; cdt += c; du -= g; r.duCuoi = Math.max(0, du);
    }
    nam.forEach(function (r) { r.tong = r.goc + r.lai; r.bq = r.tong / r.thang; });
    return { L: L, gocThang: goc, nam: nam, tongLai: lai, cdt: cdt, tong: L + lai, hetUuDai: congThang(o.tuThang + '-01', n - 1).slice(0, 7) };
  }
  var api = { congThang: congThang, gia2TuGia1: gia2TuGia1, tinhGia: tinhGia, lich: lich, vay: vay };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.SolariaTinh = api;
})(typeof window !== 'undefined' ? window : this);
