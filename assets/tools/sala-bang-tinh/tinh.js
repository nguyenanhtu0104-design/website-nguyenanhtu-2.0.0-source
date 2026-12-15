/* Lõi tính phiếu thanh toán Sarene · Savila (Khu đô thị Sala). Chạy được cả trên trình duyệt (window.SalaTinh) lẫn Node (tests/sala-bang-tinh.mjs).
   Theo phiếu tính giá tạm tính của đại lý (10/12/2026):
   - giá niêm yết đã gồm VAT và KPBT: giá chưa VAT = niêm yết / (1 + VAT + KPBT);
   - chiết khấu trừ trên giá chưa VAT; VAT và KPBT tính lại trên giá sau chiết khấu;
   - mỗi đợt = % × (giá sau chiết khấu + VAT), làm tròn nghìn đồng; đợt 1 đã gồm tiền cọc; đợt cấp sổ nhận phần lẻ; KPBT đóng cùng đợt bàn giao. */
(function (root) {
  'use strict';
  var R = Math.round, VAT = 0.1, KPBT = 0.02, COC = 5e8;
  function nghin(x) { return R(x / 1000) * 1000; }
  function congThang(s, k) {
    var p = s.split('-').map(Number), cuoi = new Date(Date.UTC(p[0], p[1] - 1 + k + 1, 0)).getUTCDate();
    return new Date(Date.UTC(p[0], p[1] - 1 + k, Math.min(p[2], cuoi))).toISOString().slice(0, 10);
  }
  function congNgay(s, n) { return new Date(Date.parse(s + 'T00:00:00Z') + n * 864e5).toISOString().slice(0, 10); }
  /* kieu: 'gom' = giá nhập đã gồm VAT và KPBT; 'chua' = giá nhập chưa VAT, chưa KPBT */
  function tinhGia(gia, kieu, ck) {
    var P0 = kieu === 'chua' ? R(gia) : R(gia / (1 + VAT + KPBT)), V0 = R(P0 * VAT);
    var K0 = kieu === 'chua' ? R(P0 * KPBT) : R(gia) - P0 - V0, C = R(P0 * (ck || 0)), P = P0 - C;
    var V = C ? R(P * VAT) : V0, K = C ? R(P * KPBT) : K0;
    return { P0: P0, niemYet: P0 + V0 + K0, ck: ck || 0, C: C, P: P, V: V, K: K, PV: P + V, T: P + V + K };
  }
  /* dot: { ten, pt, thang | ngay | banGiao | so } */
  var PT = [
    { id: 'chuan', ck: 0, ten: 'Lịch thanh toán chuẩn', tom: '30% khi ký HĐMB, 4 đợt 10% trong 7 tháng, 25% khi bàn giao, 5% khi cấp sổ', dot: [
      { pt: 0.3, ngay: 0, nd: 'Ký hợp đồng mua bán, trong 7 ngày làm việc từ ngày đặt cọc' },
      { pt: 0.1, thang: 2, nd: 'Trong 2 tháng từ ngày ký HĐMB' }, { pt: 0.1, thang: 3, nd: 'Trong 3 tháng từ ngày ký HĐMB' },
      { pt: 0.1, thang: 5, nd: 'Trong 5 tháng từ ngày ký HĐMB' }, { pt: 0.1, thang: 7, nd: 'Trong 7 tháng từ ngày ký HĐMB' },
      { pt: 0.25, banGiao: 1, nd: 'Theo thông báo bàn giao nhà' }, { pt: 0.05, so: 1, nd: 'Trong 15 ngày làm việc từ thông báo bàn giao giấy chứng nhận' }] },
    { id: 'nhanh', ck: 4, ten: 'Thanh toán nhanh 70%', tom: '30% khi ký HĐMB, 40% trong 2 ngày, 25% khi bàn giao, 5% khi cấp sổ', dot: [
      { pt: 0.3, ngay: 0, nd: 'Ký hợp đồng mua bán' }, { pt: 0.4, ngay: 2, nd: 'Trong 2 ngày từ ngày ký HĐMB' },
      { pt: 0.25, banGiao: 1, nd: 'Theo thông báo bàn giao nhà' }, { pt: 0.05, so: 1, nd: 'Trong 15 ngày làm việc từ thông báo bàn giao giấy chứng nhận' }] }
  ];
  function lich(g, pt, ky, bgDen) {
    var rows = [{ ten: 'Đặt cọc', pt: null, nd: 'Đặt cọc giữ căn, trừ vào đợt 1', so: COC, ngay: '', txt: 'trước ngày ký' }], da = COC;
    pt.dot.forEach(function (d, i) {
      var so = d.so ? g.PV - da : nghin(g.PV * d.pt) - (i ? 0 : COC), ngay = d.banGiao || d.so ? '' : d.thang ? congThang(ky, d.thang) : congNgay(ky, d.ngay);
      da += so;
      rows.push({ ten: 'Đợt ' + (i + 1), pt: d.pt, nd: d.nd, so: so, ngay: ngay, thang: d.thang || 0, banGiao: !!d.banGiao, gcn: !!d.so, muon: !!(ngay && bgDen && ngay > bgDen) });
      if (d.banGiao) rows.push({ ten: 'KPBT', pt: null, nd: 'Kinh phí bảo trì 2%, đóng cùng đợt bàn giao', so: g.K, ngay: '', banGiao: true, kpbt: true });
    });
    var luy = 0; rows.forEach(function (r) { luy += r.so; r.luyKe = luy; });
    return { rows: rows, tong: luy };
  }
  var api = { tinhGia: tinhGia, lich: lich, PT: PT, COC: COC, congThang: congThang };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.SalaTinh = api;
})(typeof window !== 'undefined' ? window : this);
