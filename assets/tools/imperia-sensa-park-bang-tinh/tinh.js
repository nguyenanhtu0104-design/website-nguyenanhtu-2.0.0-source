/* Imperia Sensa Park — công thức theo phiếu tính giá ISP_261125_V01 (CSBH hiệu lực từ 25/11/2026).
   Dùng chung cho bảng tính và kiểm thử (tests/sensa-bang-tinh.mjs). */
(function (g) {
  'use strict';
  var CS = {
    vat: 0.10, kpbt: 0.02, qsdd: 7716421,      // tiền sử dụng đất không chịu VAT, đ/m² thông thủy
    tienPhongMax: 0.035, baoLanh: 0.007, earlyBird: 0.01, dongHanh: 0.015,
    booking: 100000000, kyQuy: 0.10, stk: 0.10
  };
  var r = Math.round;

  /* Giỏ hàng đang mở bán 16/12/2026: [mã căn, số PN, tim tường, thông thủy, giá niêm yết chưa VAT & KPBT] */
  var RO_NGAY = '16/12/2026';
  var RO = [
    ['A-03-05',2,70.4,63.8,6898592551],['A-06-10',2,80.7,74.3,7748310585],['A-06-12A',3,104.4,95.8,9728904974],
    ['A-07-01',2,70.4,63.8,6921758999],['A-10-08',3,92,83.8,9712350963],['A-10-12B',2,85.7,77.8,7849367363],
    ['A-10-16',2,82,75.1,7391562170],['A-11-06',2,70.4,63.8,6896607186],['A-11-18',2,94.9,86.4,8590362712],
    ['A-16-07',2,94.9,86.4,9122656145],['A-16-20',2,70.4,63.8,6901284049],['A-19-03A',2,70.7,63.8,6745850729],
    ['A-19-11',2,70,63.7,7700958754],['A-19-12',2,70,63.7,7670216404],
    ['B-03-07',2,70.1,63.8,6323521626],['B-03-18',2,70.4,63.8,6297548073],['B-05-11',2,70.1,63.8,6481035520],
    ['B-05-20',2,70.4,63.8,6364384534],['B-09-06',2,70.1,63.8,6656757991],['B-09-09',2,70.2,63.8,6651114079],
    ['B-11-15',2,70.4,63.8,6462999748],['B-12-03A',2,70.1,63.8,6613870355],['B-16-05',2,70.1,63.8,6759446565],
    ['B-18-16',2,70.4,63.8,6414250755],['B-20-10',2,70.1,63.8,6942835477],['B-22-12',2,82.4,75.5,7531075454],
    ['B-23-02',3,120.3,109.6,9817972122]
  ].map(function (x) {
    var p = x[0].split('-');
    /* Tầng 11, 12A, 15, 17, 19, 21, 23 là tầng trên của duplex nên số căn dồn lại: quy về ô căn trên mặt bằng tầng điển hình */
    var LE = { A: { '18': '19', '19': '20' }, B: { '03': '03A', '03A': '05', '05': '06', '06': '07', '07': '08', '08': '09', '09': '10', '10': '11', '11': '12', '12': '12A', '12A': '15', '12B': '16', '15': '17', '16': '18', '17': '19', '18': '20' } };
    var o = /^(11|12A|15|17|19|21|23)$/.test(p[1]) && LE[p[0]][p[2]] || p[2];
    return { ma: x[0], pn: x[1], g: x[2], n: x[3], gia: x[4], thap: p[0], tang: p[1], mau: p[0] + '.' + o };
  });

  /* Lịch hợp đồng mua bán. kh = % giá bán + VAT; nh = % ngân hàng; dc = % giá chưa VAT nộp TTĐC;
     vr = % tiền VAT; bt = % phí bảo trì; th = số tháng tính từ ký quỹ (cho phần vay). */
  function dot(n, w, d, o) { var x = { n: n, w: w, d: d, kh: 0, nh: 0, dc: 0, vr: 0, bt: 0, k: 'k2', th: 0 }; for (var i in o) x[i] = o[i]; return x; }
  /* Phương thức thanh toán sớm: tỷ lệ tính trên giá trước chiết khấu, trừ cả khoản chiết khấu vào đợt đánh dấu truCK. */
  var HDMB = function (p) { return dot(1, '31/03/2027', 'Ký HĐMB (đã trừ tiền ký quỹ)', { kh: p, k: 'k1', th: 3, tag: '📝 Ký HĐMB' }); };
  var BG = '31/10/2028';
  function banGiao(n, kh, nh) {
    var a = [];
    if (kh || nh) a.push(dot(n, BG, (nh ? 'Bàn giao: 30% giá bán, khách 15% và ngân hàng 15%' : 'Bàn giao: ' + r(kh * 100) + '% giá bán và VAT'), { kh: kh, nh: nh || 0, k: 'k3', th: 22, hand: true, tag: '🏠 Nhận nhà' }));
    a.push(dot(n, BG, '100% phí bảo trì', { bt: 1, k: 'k3', th: 22 }));
    a.push(dot(n, BG, 'VAT của 5% giá bán', { vr: 0.05, k: 'k3', th: 22 }));
    a.push(dot(n, BG, '5% giá bán nộp theo thỏa thuận đặt cọc (chủ đầu tư trả lãi 7,5%/năm)', { dc: 0.05, k: 'k3', th: 22, hand: !(kh || nh) }));
    return a;
  }
  var GCN = function (n) { return dot(n, 'Khi nhận GCN', 'Nhận Giấy chứng nhận — khấu trừ 5% đã nộp theo thỏa thuận đặt cọc', { k: 'k4', th: null, gcn: true }); };
  var PT = [
    { id: 'PA1', no: '01', short: 'Chuẩn', name: 'Tiến độ chuẩn', ck: 0.05, kieu: 'giam',
      lich: [HDMB(0.20), dot(2, '30/06/2027', 'Theo tiến độ', { kh: 0.05, th: 6 }), dot(3, '30/09/2027', 'Theo tiến độ', { kh: 0.05, th: 9 }),
        dot(4, '31/12/2027', 'Theo tiến độ', { kh: 0.05, th: 12 }), dot(5, '31/03/2028', 'Theo tiến độ', { kh: 0.05, th: 15 }),
        dot(6, '30/06/2028', 'Theo tiến độ', { kh: 0.05, th: 18 })].concat(banGiao(7, 0.50), GCN(8)) },
    { id: 'PA2', no: '02', short: 'Sớm 95%', name: 'Thanh toán sớm 95%', ck: 0.14, kieu: 'tru',
      lich: [HDMB(0.20), dot(2, '30/04/2027', 'Thanh toán sớm (30 ngày sau HĐMB), đã trừ chiết khấu', { truCK: true, kh: 0.75, th: 4 })].concat(banGiao(3, 0), GCN(4)) },
    { id: 'PA3', no: '03', short: 'Sớm 70%', name: 'Thanh toán sớm 70%', ck: 0.11, kieu: 'tru',
      lich: [HDMB(0.20), dot(2, '30/04/2027', 'Thanh toán sớm (30 ngày sau HĐMB), đã trừ chiết khấu', { truCK: true, kh: 0.50, th: 4 })].concat(banGiao(3, 0.25), GCN(4)) },
    { id: 'PA4', no: '04', short: 'Vay', name: 'Vay ngân hàng, hỗ trợ lãi suất', ck: 0.015, kieu: 'giam', vay: 0.70, tu2pn: false,
      lich: [HDMB(0.20), dot(2, '30/04/2027', 'VPBank giải ngân — hỗ trợ lãi suất 0% tối đa 24 tháng', { nh: 0.70, th: 4 })].concat(banGiao(3, 0.05), GCN(4)) },
    { id: 'PA5', no: '05', short: 'Vay đặc biệt', name: 'Vay đặc biệt, kèm “An cư – Sinh lời”', ck: 0, kieu: 'giam', vay: 0.70, tu2pn: true,
      lich: [HDMB(0.10), dot(2, '30/04/2027', 'VPBank giải ngân — hỗ trợ lãi suất 0% tối đa 24 tháng', { nh: 0.55, th: 4 })].concat(banGiao(3, 0.15, 0.15), GCN(4)) }
  ];

  /* o: { gia, n (thông thủy), tu2pn, tienPhong (tỷ lệ), baoLanh, earlyBird, dongHanh (true/false) } */
  function gia(i, o) {
    var pt = PT[i], L = r(o.gia), buoc = [], con = L;
    function tru(ten, tl) { var a = r(con * tl); if (a) { buoc.push({ ten: ten, tl: tl, tien: a, nen: con }); con -= a; } }
    var tp = Math.min(Math.max(o.tienPhong || 0, 0), CS.tienPhongMax);
    if (tp) tru('Ưu đãi khách hàng Tiên phong', tp);
    if (o.baoLanh) tru('Chiết khấu từ chối bảo lãnh ngân hàng', CS.baoLanh);
    if (o.earlyBird) tru('Chiết khấu thanh toán sớm trong 48 giờ', CS.earlyBird);
    if (o.dongHanh) tru('Chiết khấu tri ân khách hàng đồng hành cùng MIK', CS.dongHanh);
    var duocCk = pt.id !== 'PA4' || o.tu2pn;
    var ck = duocCk ? pt.ck : 0;
    var coSo = con;
    if (pt.kieu === 'giam') tru('Chiết khấu phương thức ' + pt.no, ck);
    var A = con, q = o.n > 0 ? r(CS.qsdd * o.n) : 0;
    var V = r(Math.max(A - q, 0) * CS.vat), D = A + V, B = r(A * CS.kpbt);
    var off = pt.kieu === 'tru' ? r(A * ck) : 0;
    /* Ký quỹ (mục D102): 10% của giá cơ sở (sau mọi ưu đãi, trước chiết khấu phương thức) + VAT tạm tính */
    var duKien = coSo + r(Math.max(coSo - q, 0) * CS.vat);
    return { L: L, buoc: buoc, A: A, q: q, V: V, D: D, B: B, off: off, ck: ck, tong: D + B - off, duKien: duKien };
  }

  function lich(i, o) {
    var pt = PT[i], R = gia(i, o);
    var rows = pt.lich.map(function (x) {
      return { x: x, s: r(x.kh * R.D + x.dc * R.A + x.vr * R.V + x.bt * R.B) - (x.truCK ? R.off : 0), bank: r(x.nh * R.D) };
    });
    /* dồn chênh lệch làm tròn vào dòng cuối có số tiền */
    var du = R.tong - rows.reduce(function (a, y) { return a + y.s + y.bank; }, 0);
    for (var k = rows.length - 1; k >= 0; k--) if (rows[k].s) { if (Math.abs(du) < 10) rows[k].s += du; break; }
    var booking = Math.min(o.booking == null ? CS.booking : o.booking, R.duKien);
    var kyQuy = Math.max(r(R.duKien * CS.kyQuy), booking);
    var cum = 0;
    rows.forEach(function (y) { var truoc = cum; cum += y.s; y.own = Math.max(0, cum - kyQuy) - Math.max(0, truoc - kyQuy); });
    var out = [
      { n: 1, w: 'Khi đặt chỗ', d: 'Đặt chỗ / ký thỏa thuận ký quỹ', pct: null, own: booking, bank: 0, k: 'k1', th: 0, tag: '💳 Booking' },
      { n: 2, w: 'Trong 10 ngày', d: 'Bổ sung cho đủ 10% ký quỹ', pct: CS.kyQuy, own: kyQuy - booking, bank: 0, k: 'k1', th: 0, tag: '📝 Ký quỹ' }
    ];
    rows.forEach(function (y) {
      var x = y.x, pct = x.kh + x.nh + x.dc || null;
      out.push({ n: x.n + 2, w: x.w, d: x.d, pct: x.bt || x.vr ? null : pct, own: y.own, bank: y.bank, k: x.k, th: x.th, tag: x.tag || '', hand: !!x.hand, gcn: !!x.gcn });
    });
    out.forEach(function (x) { x.tot = x.own + x.bank; });
    function sm(f, fl) { return out.filter(fl || function () { return true; }).reduce(function (a, x) { return a + x[f]; }, 0); }
    return { R: R, rows: out, raw: rows, kyQuy: kyQuy,
      total: sm('tot'), ownTotal: sm('own'), bankTotal: sm('bank'),
      ownPre: sm('own', function (x) { return x.k === 'k1' || x.k === 'k2'; }),
      ownHand: sm('own', function (x) { return x.k === 'k3'; }),
      ownGcn: sm('own', function (x) { return x.k === 'k4'; }) };
  }

  g.SENSA = { CS: CS, RO: RO, RO_NGAY: RO_NGAY, PT: PT, gia: gia, lich: lich };
})(typeof window !== 'undefined' ? window : globalThis);
