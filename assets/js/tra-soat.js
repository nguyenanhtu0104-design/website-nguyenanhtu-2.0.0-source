/* Tra soát nhà đất — khung RELI tinh gọn (PROJECT_RULES §20).
   Đầu vào: chỉ số sổ + 1 nhu cầu. Đầu ra: 8 trang cố định, mỗi dòng một nhãn (xm/tt/cd/mt).
   Web tự tính phần quy định chung (pháp lý cho nhu cầu, hệ số, trình tự, chi phí);
   lịch sử, tình trạng, quy hoạch cần tra thực tế → khách gửi hồ sơ cho Tú.
   Không thư viện ngoài, không theo dõi. Không nhận tên chủ sổ, CCCD hay ảnh sổ trên web. */
(function () {
  'use strict';
  var D = JSON.parse(document.getElementById('tsData').textContent);
  var K = D.khung, CONGBO = !!D.congBo;
  var app = document.getElementById('tsApp');
  var LS = 'ts-tra-soat-v1';
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var num = function (v) { if (v == null || v === '') return null; var x = parseFloat(String(v).replace(/\s/g, '').replace(/\.(?=\d{3}(\D|$))/g, '').replace(',', '.')); return isNaN(x) ? null : x; };
  var vn = function (x, d) { return x == null || isNaN(x) ? '–' : (Math.round(x * Math.pow(10, d || 0)) / Math.pow(10, d || 0)).toLocaleString('vi-VN'); };
  var tien = function (x) {
    if (x == null || isNaN(x)) return '–';
    var a = Math.abs(x);
    if (a >= 1e9) return vn(x / 1e9, 2) + ' tỷ';
    if (a >= 1e6) return vn(x / 1e6, a >= 1e8 ? 0 : 1) + ' triệu';
    return vn(x, 0) + ' đ';
  };
  var khoang = function (lo, hi) { return lo == null ? '–' : (hi == null || Math.abs(hi - lo) < 1 ? tien(lo) : tien(lo) + ' – ' + tien(hi)); };
  var KHOI = {}; K.khoi.forEach(function (k) { KHOI[k.id] = k; });
  var NC = {}; K.nhuCau.forEach(function (n) { NC[n.id] = n; });
  var MD = {}; K.mucDich.forEach(function (m) { MD[m.id] = m; });
  var PHUONG = {}; Object.keys(K.khuVuc).forEach(function (kv) { K.khuVuc[kv].ds.forEach(function (p) { PHUONG[p] = +kv; }); });
  var vungCu = function (p) { return K.vungCu['binh-duong'].indexOf(p) !== -1 ? 'Bình Dương cũ' : K.vungCu['ba-ria-vung-tau'].indexOf(p) !== -1 ? 'Bà Rịa – Vũng Tàu cũ' : 'TP.HCM cũ'; };

  // ---------- trạng thái ----------
  function blank() {
    return { v: K.phienBan, buoc: 'so', tab: 'tong',
      so: { phuong: '', to: '', thua: '', thuaCu: '', dt: '', md: '', dtO: '', thoiHan: 'lau-dai', namCap: '', nguon: '', soNha: 'khong', nhaTT: 'khong', san: '', tang: '', mt: '', sau: '', duong: '', loGioi: '', theChap: 'chua-ro' },
      nc: '', ct: {}, ma: '' };
  }
  var st = blank();
  function save() { try { localStorage.setItem(LS, JSON.stringify(st)); } catch (e) {} }
  function encode() { var o = { v: st.v, so: st.so, nc: st.nc, ct: st.ct, ma: st.ma }; return btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function decode(t) { var o = JSON.parse(decodeURIComponent(escape(atob(t.replace(/-/g, '+').replace(/_/g, '/'))))); return o && o.v === K.phienBan ? o : null; }
  function load() {
    try { var o = JSON.parse(localStorage.getItem(LS) || 'null'); if (o && o.v === K.phienBan) st = Object.assign(blank(), o, { so: Object.assign(blank().so, o.so || {}) }); } catch (e) {}
    var h = location.hash.match(/[#&]s=([A-Za-z0-9_-]+)/);
    if (h) { try { var o2 = decode(h[1]); if (o2) { st = Object.assign(blank(), o2, { so: Object.assign(blank().so, o2.so || {}) }); st.buoc = 'kq'; st.tab = 'tong'; } } catch (e) {} }
    var n = new URLSearchParams(location.search).get('nhu-cau'); if (n && NC[n] && !st.nc) st.nc = n;
    if (st.buoc === 'kq' && !du().ok) st.buoc = 'so';
  }
  function maHoSo() { if (!st.ma) { var d = new Date(); st.ma = 'TS-' + d.getFullYear() + String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0') + '-' + Math.random().toString(36).slice(2, 6).toUpperCase(); } return st.ma; }

  // ---------- kiểm tra đầu vào ----------
  var BAT_BUOC = [['phuong', 'Phường/xã'], ['to', 'Số tờ'], ['thua', 'Số thửa'], ['dt', 'Diện tích'], ['md', 'Mục đích sử dụng']];
  function du() {
    var thieu = BAT_BUOC.filter(function (f) { return !String(st.so[f[0]] || '').trim(); }).map(function (f) { return f[1]; });
    if (st.so.dt && !(num(st.so.dt) > 0)) thieu.push('Diện tích hợp lệ');
    if (!st.nc) thieu.push('Nhu cầu');
    return { ok: !thieu.length, thieu: thieu };
  }

  // ---------- công thức ----------
  function matDoMax(a) {
    var T = K.matDo; if (a <= T[0][0]) return T[0][1]; if (a >= T[T.length - 1][0]) return T[T.length - 1][1];
    for (var i = 1; i < T.length; i++) if (a <= T[i][0]) { var p = T[i - 1], q = T[i]; return p[1] + (q[1] - p[1]) * (a - p[0]) / (q[0] - p[0]); }
    return null;
  }
  // Thông tư 257/2016/TT-BTC: phí công chứng hợp đồng chuyển nhượng theo giá trị
  function phiCongChung(v) {
    if (!(v > 0)) return null;
    var t = v <= 5e7 ? 5e4 : v <= 1e8 ? 1e5 : v <= 1e9 ? v * 0.001 : v <= 3e9 ? 1e6 + (v - 1e9) * 0.0006 : v <= 5e9 ? 2.2e6 + (v - 3e9) * 0.0005 : v <= 1e10 ? 3.2e6 + (v - 5e9) * 0.0004 : v <= 1e11 ? 5.2e6 + (v - 1e10) * 0.0003 : 3.22e7 + (v - 1e11) * 0.0002;
    return Math.min(t, 7e7);
  }
  var R = function (nd, kq, n, cc, chan) { return { nd: nd, kq: kq, n: n, cc: cc || [], chan: !!chan }; };
  var DG = K.donGia, DGN = 'tt';
  var dgNote = DG.duyet ? '' : CONGBO ? ' (đơn giá tham khảo)' : ' (đơn giá tham khảo, chờ Tú duyệt)';

  function tinh() {
    var s = st.so, c = st.ct, nc = st.nc, md = MD[s.md] || {}, dt = num(s.dt), dtO = num(s.dtO);
    var kv = PHUONG[s.phuong], kvi = kv ? K.khuVuc[kv] : null, laO = !!md.o;
    var B = {}; K.khoi.forEach(function (k) { B[k.id] = { rows: [], note: '' }; });
    var add = function (id, r) { B[id].rows.push(r); };

    // ① Lịch sử
    add('lich-su', R('Giấy chứng nhận', 'Tờ ' + esc(s.to) + ', thửa ' + esc(s.thua) + (s.namCap ? ', cấp năm ' + esc(s.namCap) : '') + ' — theo thông tin bạn nhập', 'tt'));
    add('lich-su', R('Nguồn gốc sử dụng', s.nguon ? esc(s.nguon) + ' (ghi trên sổ, theo bạn nhập)' : 'Chưa nhập. Xem mục "Nguồn gốc sử dụng" trên sổ.', s.nguon ? 'tt' : 'cd'));
    if (s.thuaCu) add('lich-su', R('Đổi số thửa', 'Thửa cũ ' + esc(s.thuaCu) + ' → thửa ' + esc(s.thua) + '. Cần đối chiếu bản đồ địa chính cũ và mới để chắc chắn ranh, diện tích không đổi.', 'cd'));
    add('lich-su', R('Các lần biến động', 'Đọc trang bổ sung của sổ và hồ sơ địa chính: chuyển nhượng, thế chấp đã xóa, tách hợp thửa trước đây.', 'cd', ['LDD']));
    add('lich-su', R('Quy hoạch qua các thời kỳ', 'Đối chiếu quy hoạch cũ (1/2000, 1/500 nếu có) với quy hoạch hiện hành để biết thửa từng bị khoanh vào dự án, lộ giới hay khu chức năng khác.', 'cd'));

    // ② Tình trạng
    var tc = { khong: R('Thế chấp', 'Bạn khai: không thế chấp. Cần tra cứu tại Văn phòng đăng ký đất đai để xác nhận.', 'tt'),
      co: R('Thế chấp', 'Đang thế chấp: muốn chuyển nhượng phải có văn bản đồng ý của bên nhận thế chấp, hoặc tất toán và xóa thế chấp trước.', 'mt', ['QD44']),
      'chua-ro': R('Thế chấp', 'Chưa rõ. Xem trang bổ sung của sổ và tra cứu tại Văn phòng đăng ký đất đai.', 'cd') };
    add('tinh-trang', tc[s.theChap] || tc['chua-ro']);
    add('tinh-trang', R('Tranh chấp, kê biên, ngăn chặn', 'Chỉ xác nhận được bằng thông tin của Văn phòng đăng ký đất đai, cơ quan thi hành án và UBND phường/xã.', 'cd', ['LDD']));
    add('tinh-trang', R('Thời hạn sử dụng', s.thoiHan === 'lau-dai' ? 'Lâu dài (theo bạn nhập).' : 'Có thời hạn: kiểm tra ngày hết hạn và điều kiện gia hạn trước khi giao dịch.', s.thoiHan === 'lau-dai' ? 'tt' : 'cd', ['LDD']));
    add('tinh-trang', R('Quyết định thu hồi, dự án', 'Tra cứu tại UBND phường/xã và cổng thông tin quy hoạch. Thửa có quyết định thu hồi thì không tách, hợp thửa được.', 'cd', ['QD67']));
    add('tinh-trang', R('Điều kiện chuyển nhượng (Điều 45 Luật Đất đai)', 'Có Giấy chứng nhận; không tranh chấp hoặc tranh chấp đã giải quyết; không bị kê biên; còn thời hạn sử dụng; không bị áp dụng biện pháp khẩn cấp tạm thời. Đủ cả năm điều kiện mới chuyển nhượng được.', 'cd', ['LDD']));

    // ③ Hiện trạng
    if (dt) add('hien-trang', R('Diện tích trên sổ', vn(dt, 1) + ' m²' + (dtO && dtO < dt ? ', trong đó đất ở ' + vn(dtO, 1) + ' m²' : ''), 'tt'));
    var mt = num(s.mt), sau = num(s.sau);
    if (mt && sau && dt) {
      var lech = Math.abs(mt * sau - dt) / dt;
      add('hien-trang', R('Kích thước', vn(mt, 2) + ' m × ' + vn(sau, 2) + ' m ≈ ' + vn(mt * sau, 1) + ' m²' + (lech > 0.1 ? ' — lệch ' + vn(lech * 100, 0) + '% so với diện tích sổ (thửa không vuông hoặc số đo chưa đúng). Nên đo kiểm.' : ', khớp diện tích sổ ở mức tham khảo.'), lech > 0.1 ? 'mt' : 'tt'));
    } else add('hien-trang', R('Kích thước', 'Chưa nhập mặt tiền, chiều sâu. Xem sơ đồ thửa trên sổ.', 'cd'));
    var dv = { duong: 'Mặt tiền đường', hem: 'Hẻm', 'loi-di-chung': 'Lối đi chung', khong: 'Không có đường vào' };
    add('hien-trang', R('Đường vào', s.duong ? dv[s.duong] + (s.duong === 'khong' ? ': thửa không có lối ra đường công cộng, giao dịch và xin phép xây dựng đều vướng.' : ' (theo bạn nhập).') : 'Chưa nhập.', s.duong === 'khong' ? 'mt' : s.duong ? 'tt' : 'cd', [], s.duong === 'khong' && nc !== 'tra-soat'));
    if (s.soNha === 'khong' && s.nhaTT === 'co') add('hien-trang', R('Nhà trên đất', 'Thực tế có nhà nhưng sổ chưa ghi nhận nhà: cần hoàn công (đăng ký bổ sung nhà vào sổ). Khi mua, giá trị pháp lý của phần nhà chưa được bảo đảm.', 'mt', ['ND101']));
    else if (s.soNha === 'co' && s.nhaTT === 'khong') add('hien-trang', R('Nhà trên đất', 'Sổ ghi có nhà nhưng thực tế không còn: cần đăng ký biến động (xóa tài sản trên sổ).', 'mt', ['ND101']));
    else add('hien-trang', R('Nhà trên đất', s.nhaTT === 'co' ? 'Sổ và thực tế đều có nhà' + (num(s.san) ? ', tổng sàn ' + vn(num(s.san), 1) + ' m²' : '') + (num(s.tang) ? ', ' + vn(num(s.tang)) + ' tầng' : '') + '. Đối chiếu số tầng, diện tích thực tế với sổ.' : 'Đất trống (sổ và thực tế khớp).', 'tt'));
    add('hien-trang', R('Mốc ranh, phần lấn chiếm', 'Chỉ xác định được khi đo đạc thực địa và đối chiếu bản đồ địa chính.', 'cd'));

    // ④ Quy hoạch
    add('quy-hoach', R('Chức năng ô phố theo quy hoạch 1/2000', 'Tra theo số tờ, số thửa trên cổng thông tin quy hoạch TP.HCM hoặc đề nghị UBND phường/xã cung cấp thông tin quy hoạch.', 'cd'));
    add('quy-hoach', R('Quy hoạch chi tiết 1/500', 'Nếu khu đất đã có 1/500 được duyệt thì tách thửa và xây dựng làm theo đồ án đó, không theo quy định chung.', 'cd', ['QD67']));
    add('quy-hoach', R('Lộ giới, hành lang bảo vệ', num(s.loGioi) ? 'Lộ giới bạn nhập: ' + vn(num(s.loGioi), 1) + ' m. Cần đối chiếu bản đồ để biết phần diện tích nằm trong lộ giới.' : 'Chưa có. Phần đất trong lộ giới, hành lang không được tính khi tách thửa.', num(s.loGioi) ? 'tt' : 'cd', ['QD67']));
    add('quy-hoach', R('Quy hoạch tổng thể TP.HCM mới', 'Đối chiếu định hướng mới (chức năng, hạ tầng, khu vực TOD quanh ga metro). Không suy ra hệ số xây dựng của thửa từ quy hoạch tổng thể.', 'cd'));

    // ⑤ Pháp lý cho nhu cầu · ⑥ Hệ số · ⑧ Chi phí
    var CP = [];
    var cp = function (ten, lo, hi, n, cc, ai) { CP.push({ ten: ten, lo: lo, hi: hi == null ? lo : hi, n: n, cc: cc || [], ai: ai || '' }); };
    var duPhong = true;

    if (nc === 'tra-soat') {
      add('phap-ly', R('Loại đất', md.ten ? esc(md.ten) + (laO ? ': đất ở, xây nhà được nếu phù hợp quy hoạch.' : ': không phải đất ở — muốn xây nhà phải chuyển mục đích.') : 'Chưa chọn.', laO ? 'tt' : md.ten ? 'mt' : 'cd', ['LDD']));
      add('phap-ly', R('Hợp đồng và công chứng', 'Hợp đồng chuyển nhượng phải công chứng hoặc chứng thực. Ghi đúng giá giao dịch: kê khai thấp hơn thực tế là rủi ro thuế và rủi ro tranh chấp.', 'tt', ['LDD', 'TT257']));
      add('phap-ly', R('Đặt cọc', 'Nên ghi điều kiện hoàn cọc nếu kết quả tra cứu thế chấp, quy hoạch, diện tích không khớp.', 'tt'));
      var gia = num(c.gia) ? num(c.gia) * 1e9 : null;
      if (gia) {
        cp('Thuế thu nhập cá nhân 2% giá chuyển nhượng', gia * 0.02, null, 'tt', ['TNCN'], 'Bên bán (thường)');
        cp('Lệ phí trước bạ 0,5%', gia * 0.005, null, 'tt', ['LPTB'], 'Bên mua (thường)');
        cp('Phí công chứng hợp đồng', phiCongChung(gia), null, 'tt', ['TT257'], 'Theo thỏa thuận');
      } else {
        cp('Thuế thu nhập cá nhân: 2% giá chuyển nhượng', null, null, 'cd', ['TNCN'], 'Bên bán (thường)');
        cp('Lệ phí trước bạ: 0,5% giá tính lệ phí', null, null, 'cd', ['LPTB'], 'Bên mua (thường)');
        cp('Phí công chứng theo giá trị hợp đồng', null, null, 'cd', ['TT257']);
      }
      cp('Phí thẩm định hồ sơ, lệ phí cấp Giấy chứng nhận', null, null, 'cd', [], 'Theo nghị quyết HĐND khu vực ' + vungCu(s.phuong));
      cp('Tra cứu thông tin, đo kiểm' + dgNote, DG.traCuu[0], DG.traCuu[1] + DG.doDacThua[1], DGN, [], 'Bên mua');
      B['chi-phi'].note = gia ? 'Tính trên giá giao dịch ' + tien(gia) + ' bạn nhập. Giá tính lệ phí trước bạ không thấp hơn giá theo bảng giá đất.' : 'Nhập giá giao dịch dự kiến ở Bước 2 để có số tiền cụ thể.';
    }

    if (nc === 'tach-thua') {
      var dtTru = num(c.dtLoGioi) || 0, dtTinh = dt ? dt - dtTru : null, n = Math.max(2, Math.min(20, Math.round(num(c.soThua) || 2)));
      var dts = String(c.dts || '').split(/[;,\s]+/).map(num).filter(function (x) { return x > 0; });
      if (dts.length < 2) dts = dtTinh ? Array.apply(null, Array(n)).map(function () { return dtTinh / n; }) : [];
      var minA, minW, loai;
      if (laO) { minA = kvi ? kvi.dt : null; minW = kvi ? kvi.canh : null; loai = kv ? 'Đất ở, khu vực ' + kv + ' (' + esc(s.phuong) + ')' : 'Đất ở — chưa xác định khu vực'; }
      else if (md.nn) { minA = md.nn; minW = null; loai = esc(md.ten); }
      else loai = esc(md.ten || 'Chưa chọn loại đất');
      add('phap-ly', R('Mức tối thiểu áp dụng', minA ? loai + ': mỗi thửa (kể cả thửa còn lại) từ ' + minA + ' m²' + (minW ? ', chiều rộng và chiều sâu không nhỏ hơn ' + minW + ' m' : '') + '.' : loai + ': Quyết định 67/2026 không nêu mức cho loại đất này — Tú kiểm tra.', minA ? 'xm' : 'cd', ['QD67']));
      if (dtO && dt && dtO < dt && laO) add('phap-ly', R('Thửa có nhiều loại đất', 'Thửa có cả đất ở và đất khác: điều kiện tách theo khoản 3 Điều 11 Nghị quyết 254 và Quyết định 67/2026 — cần Tú đối chiếu phần đất ở của từng thửa mới.', 'cd', ['NQ254', 'QD67']));
      if (dtTru) add('phap-ly', R('Trừ phần lộ giới, hành lang', vn(dtTru, 1) + ' m² không được tính. Diện tích dùng để tách: ' + vn(dtTinh, 1) + ' m².', 'tt', ['QD67']));
      if (minA && dts.length) {
        var tong = dts.reduce(function (a, b) { return a + b; }, 0), nho = Math.min.apply(null, dts);
        var dat = nho >= minA - 1e-9;
        add('phap-ly', R('Diện tích các thửa sau tách', dts.map(function (x) { return vn(x, 1); }).join(' + ') + ' m²' + (dtTinh && Math.abs(tong - dtTinh) > 0.5 ? ' (tổng ' + vn(tong, 1) + ' m², khác diện tích tính tách ' + vn(dtTinh, 1) + ' m² — kiểm lại)' : '') + (dat ? ' — đạt mức tối thiểu.' : ' — thửa nhỏ nhất ' + vn(nho, 1) + ' m² < ' + minA + ' m²: không đạt.'), dat ? 'tt' : 'mt', ['QD67'], !dat));
        if (dtTinh && dtTinh < minA * 2) add('phap-ly', R('Số thửa tối đa', 'Với ' + vn(dtTinh, 1) + ' m², không tách được thành 2 thửa cùng đạt ' + minA + ' m².', 'mt', ['QD67'], true));
        else if (dtTinh) add('phap-ly', R('Số thửa tối đa theo diện tích', 'Tối đa ' + Math.floor(dtTinh / minA) + ' thửa nếu chia đều (chưa xét lối đi, hình dạng thửa).', 'tt', ['QD67']));
      }
      var rong = num(c.rong);
      if (minW) add('phap-ly', R('Chiều rộng, chiều sâu mỗi thửa', rong ? 'Thửa hẹp nhất rộng ' + vn(rong, 2) + ' m' + (rong >= minW ? ' — đạt.' : ' < ' + minW + ' m: không đạt.') : 'Chưa nhập. Mỗi thửa cần rộng và sâu từ ' + minW + ' m.', rong ? (rong >= minW ? 'tt' : 'mt') : 'cd', ['QD67'], rong && rong < minW));
      add('phap-ly', R('Lối đi', c.loiDi === 'co' ? 'Có hình thành lối đi chung: UBND phường/xã xác nhận theo thực tế; lối đi phải nối hạ tầng, đáp ứng thoát nạn, phòng cháy; phần lối đi ghi là đất sử dụng chung trên sổ.' : 'Các thửa mới đều tiếp giáp đường (theo bạn chọn).', c.loiDi === 'co' ? 'cd' : 'tt', ['QD67']));
      add('phap-ly', R('Trường hợp không áp dụng mức chung', 'Khu vực đã có quy hoạch 1/500 được duyệt (làm theo quy hoạch); thửa có quyết định thu hồi (không tách được).', 'cd', ['QD67']));
      cp('Đo đạc, lập bản vẽ tách thửa (' + Math.max(dts.length, n) + ' thửa)' + dgNote, DG.doDacThua[0], DG.doDacThua[1] * Math.max(1, Math.ceil(Math.max(dts.length, n) / 2)), DGN, ['QD44']);
      cp('Phí thẩm định hồ sơ, lệ phí cấp Giấy chứng nhận cho từng thửa', null, null, 'cd', [], 'Theo nghị quyết HĐND khu vực ' + vungCu(s.phuong));
      B['chi-phi'].note = 'Nếu tách để bán hoặc tặng cho, mỗi thửa phát sinh thêm thuế thu nhập cá nhân, lệ phí trước bạ và công chứng như thủ tục chuyển nhượng.';
    }

    if (nc === 'hop-thua') {
      var dt2 = num(c.dt2), md2 = MD[c.md2] || null;
      add('phap-ly', R('Thửa ghép', dt2 ? 'Thửa còn lại ' + vn(dt2, 1) + ' m²' + (md2 ? ', ' + esc(md2.ten) : '') + '. Sau hợp ≈ ' + vn((dt || 0) + dt2, 1) + ' m².' : 'Chưa nhập diện tích thửa còn lại.', dt2 ? 'tt' : 'cd'));
      if (md2 && s.md && md2.id !== s.md) add('phap-ly', R('Khác loại đất', 'Hai thửa khác mục đích sử dụng: điều kiện hợp thửa theo Điều 220 Luật Đất đai và Quyết định 67/2026 — Tú đối chiếu, có thể phải chuyển mục đích trước.', 'cd', ['LDD', 'QD67']));
      add('phap-ly', R('Điều kiện hợp thửa', 'Theo Điều 220 Luật Đất đai, khoản 3 Điều 11 Nghị quyết 254 và Quyết định 67/2026: thửa liền kề, cùng thời hạn và hình thức sử dụng; thửa đang thế chấp phải có ý kiến bên nhận thế chấp.', 'cd', ['LDD', 'NQ254', 'QD67']));
      cp('Đo đạc, lập bản vẽ hợp thửa' + dgNote, DG.doDacThua[0], DG.doDacThua[1], DGN, ['QD44']);
      cp('Phí thẩm định hồ sơ, lệ phí cấp Giấy chứng nhận', null, null, 'cd', [], 'Theo nghị quyết HĐND khu vực ' + vungCu(s.phuong));
    }

    if (nc === 'chuyen-muc-dich') {
      var dtc = num(c.dtChuyen), gO = num(c.giaO), gN = num(c.giaNN), hm = num(c.hanMuc);
      if (laO && !(dtO && dt && dtO < dt)) add('phap-ly', R('Loại đất hiện tại', 'Thửa đã là đất ở. Không cần chuyển mục đích, trừ khi chuyển sang loại khác.', 'mt', [], true));
      else add('phap-ly', R('Loại đất hiện tại', md.ten ? esc(md.ten) + (dtO ? '; đã có ' + vn(dtO, 1) + ' m² đất ở trong thửa' : '') : 'Chưa chọn.', md.ten ? 'tt' : 'cd'));
      add('phap-ly', R('Phù hợp quy hoạch', 'Phần xin chuyển phải phù hợp quy hoạch sử dụng đất, quy hoạch đô thị đã duyệt. Đây là điều kiện quyết định.', 'cd', ['LDD']));
      add('phap-ly', R('Thẩm quyền', 'Hộ gia đình, cá nhân: Chủ tịch UBND phường/xã quyết định cho phép.', 'tt', ['QD44']));
      var dien = { co: 'Đất vườn, ao, nông nghiệp trong cùng thửa có đất ở và chưa hưởng giảm lần nào', khong: 'Không thuộc nhóm được giảm', 'chua-ro': 'Chưa rõ có thuộc nhóm được giảm không' }[c.giam || 'chua-ro'];
      add('phap-ly', R('Mức nộp tiền sử dụng đất (Nghị quyết 254)', dien + '. Nhóm được giảm nộp 30% chênh lệch với diện tích trong hạn mức giao đất ở, 50% phần vượt không quá 1 lần hạn mức, 100% phần vượt quá 1 lần hạn mức. Chỉ áp dụng một lần, cho một thửa.', c.giam === 'co' ? 'tt' : 'cd', ['NQ254', 'ND50']));
      if (dtc && gO && gN && gO > gN) {
        var cl = (gO - gN) * dtc, lo, hi;
        if (c.giam === 'co' && hm) { var a1 = Math.min(dtc, hm), a2 = Math.min(Math.max(dtc - hm, 0), hm), a3 = Math.max(dtc - 2 * hm, 0); lo = hi = (gO - gN) * (a1 * 0.3 + a2 * 0.5 + a3); }
        else if (c.giam === 'khong') { lo = hi = cl; }
        else { lo = cl * 0.3; hi = cl; }
        cp('Tiền sử dụng đất: (' + vn(gO) + ' − ' + vn(gN) + ') đ/m² × ' + vn(dtc, 1) + ' m²' + (c.giam === 'co' && hm ? ', hạn mức ' + vn(hm) + ' m²' : ''), lo, hi, 'tt', ['NQ254', 'ND50', 'BGD'], 'Người sử dụng đất');
        B['chi-phi'].note = 'Giá đất theo bảng giá đất TP.HCM tại vị trí thửa, do bạn nhập. Cơ quan thuế xác định số chính thức' + (c.giam === 'co' && hm ? '.' : '; khoảng thấp – cao là 30% – 100% chênh lệch khi chưa rõ diện được giảm hoặc hạn mức.');
      } else {
        cp('Tiền sử dụng đất = chênh lệch giá đất ở và giá đất hiện tại theo bảng giá × diện tích × tỷ lệ 30/50/100%', null, null, 'cd', ['NQ254', 'BGD'], 'Người sử dụng đất');
        B['chi-phi'].note = 'Nhập diện tích chuyển và giá đất theo bảng giá (đất ở, đất hiện tại) ở Bước 2 để có số tiền.';
      }
      cp('Trích lục / đo đạc chỉnh lý thửa đất' + dgNote, DG.doDacThua[0], DG.doDacThua[1], DGN, ['QD44']);
      cp('Phí thẩm định, lệ phí chỉnh lý Giấy chứng nhận', null, null, 'cd', [], 'Theo nghị quyết HĐND khu vực ' + vungCu(s.phuong));
    }

    var heSo = function (chiem, san, tang) {
      if (!dt) { add('he-so', R('Mật độ xây dựng tối đa', 'Cần diện tích thửa.', 'cd', ['QCVN01'])); return; }
      var dtXd = dtO && dtO < dt ? dtO : dt;
      var m = matDoMax(dtXd), maxChiem = dtXd * m / 100;
      add('he-so', R('Mật độ xây dựng tối đa', vn(m, 1) + '% trên lô ' + vn(dtXd, 1) + ' m² (nội suy bảng mật độ nhà ở riêng lẻ) → diện tích chiếm đất tối đa ≈ ' + vn(maxChiem, 1) + ' m².' + (dtO && dtO < dt ? ' Tính trên phần đất ở.' : ''), 'tt', ['QCVN01']));
      if (chiem) add('he-so', R('Diện tích chiếm đất dự kiến', vn(chiem, 1) + ' m²' + (chiem > maxChiem + 0.5 ? ' — vượt mức tối đa ' + vn(maxChiem, 1) + ' m².' : ' — trong mức tối đa.'), chiem > maxChiem + 0.5 ? 'mt' : 'tt', ['QCVN01'], chiem > maxChiem + 0.5));
      add('he-so', R('Hệ số sử dụng đất tối đa', 'Không quá ' + K.farToiDa + ' lần → tổng sàn tối đa ' + vn(dtXd * K.farToiDa, 0) + ' m²' + (san ? '; dự kiến ' + vn(san, 1) + ' m² = ' + vn(san / dtXd, 2) + ' lần' + (san / dtXd > K.farToiDa ? ' — vượt.' : '.') : '.'), san && san / dtXd > K.farToiDa ? 'mt' : 'tt', ['QCVN01'], san && san / dtXd > K.farToiDa));
      add('he-so', R('Tầng cao, chiều cao, khoảng lùi', 'Theo lộ giới đường trước nhà và chiều sâu lô, tại Quy chế quản lý kiến trúc TP.HCM (đang điều chỉnh) hoặc đồ án 1/500 nếu có' + (num(s.loGioi) ? ' (lộ giới bạn nhập ' + vn(num(s.loGioi), 1) + ' m)' : '') + '. Tú tra theo địa chỉ cụ thể.', 'cd', ['QD56']));
      if (tang || san) {
        var trong = (tang ? tang < K.mienPhep.tang : true) && (san ? san < K.mienPhep.san : true);
        add('he-so', R('Ngưỡng miễn giấy phép xây dựng', trong ? 'Quy mô ' + (tang ? vn(tang) + ' tầng' : '') + (tang && san ? ', ' : '') + (san ? vn(san, 1) + ' m² sàn' : '') + ' nằm trong ngưỡng miễn phép (dưới 7 tầng, dưới 500 m² sàn). Chỉ được miễn khi khu đất không thuộc khu vực có quy chế quản lý kiến trúc, khu chức năng, khu vực phát triển đô thị theo quy hoạch chung — cần xác định khu vực. TP.HCM đang dự thảo mở rộng diện miễn.' : 'Vượt ngưỡng miễn phép: phải xin giấy phép xây dựng.', trong ? 'cd' : 'tt', ['LXD']));
      }
      add('he-so', R('Quy chuẩn sắp thay đổi', 'Từ 01/01/2027, QCVN 01:2026/BXD thay QCVN 01:2021/BXD; các chỉ tiêu trên cần đối chiếu lại khi nộp hồ sơ sau mốc này.', 'tt', ['QCVN01']));
    };

    if (nc === 'xay-dung') {
      var sanX = num(c.san), tangX = num(c.tang), chiemX = num(c.chiem);
      add('phap-ly', R('Loại đất', laO ? esc(md.ten) + ': xây nhà ở được nếu phù hợp quy hoạch.' : (md.ten ? esc(md.ten) : 'Chưa chọn loại đất') + ': không phải đất ở — phải chuyển mục đích trước khi xin phép xây nhà ở.', laO ? 'tt' : 'mt', ['LXD'], !laO && !!md.ten));
      add('phap-ly', R('Điều kiện cấp phép', 'Phù hợp mục đích sử dụng đất; phù hợp quy hoạch đô thị và nông thôn hoặc quy chế quản lý kiến trúc; bản vẽ thể hiện đúng chỉ tiêu.', 'tt', ['LXD']));
      add('phap-ly', R('Thẩm quyền, thời hạn', 'UBND phường/xã cấp giấy phép nhà ở riêng lẻ; tối đa 7 ngày làm việc từ khi nhận đủ hồ sơ hợp lệ.', 'xm', ['GPXD7']));
      heSo(chiemX, sanX, tangX);
      cp('Lệ phí cấp giấy phép xây dựng', vungCu(s.phuong) === 'TP.HCM cũ' ? K.phiNhaNuoc.lePhiGpxdHcmCu : null, null, vungCu(s.phuong) === 'TP.HCM cũ' ? 'xm' : 'cd', ['NQ18'], vungCu(s.phuong) === 'TP.HCM cũ' ? '' : 'Mức của khu vực ' + vungCu(s.phuong) + ' — Tú tra');
      if (sanX) {
        cp('Thiết kế' + dgNote, sanX * DG.thietKeM2[0], sanX * DG.thietKeM2[1], DGN, [], vn(sanX, 1) + ' m² sàn');
        cp('Xây dựng phần thô và hoàn thiện' + dgNote, sanX * DG.xayDungM2[0], sanX * DG.xayDungM2[1], DGN, [], vn(sanX, 1) + ' m² sàn');
      } else cp('Thiết kế và xây dựng', null, null, 'cd', [], 'Nhập tổng diện tích sàn dự kiến');
    }

    if (nc === 'hoan-cong') {
      var sanH = num(c.san) || num(s.san), tangH = num(c.tang) || num(s.tang), chiemH = num(c.chiem);
      var gp = { co: 'Có giấy phép xây dựng', mien: 'Thuộc diện miễn giấy phép', khong: 'Không có giấy phép' }[c.gp || ''] || 'Chưa nhập';
      add('phap-ly', R('Giấy phép xây dựng', gp + (c.gp === 'khong' ? ': phải xử lý theo quy định về trật tự xây dựng trước; phần xây sai có thể phải tháo dỡ, kết quả xử lý quyết định nhà có được ghi vào sổ không.' : '.'), c.gp === 'khong' ? 'mt' : c.gp ? 'tt' : 'cd', ['LXD'], c.gp === 'khong'));
      if (c.gp === 'co') add('phap-ly', R('Xây đúng phép', c.dung === 'dung' ? 'Xây đúng giấy phép (theo bạn nhập). Bản vẽ hoàn công phải khớp.' : c.dung === 'sai' ? 'Xây sai giấy phép: phải xử lý phần sai trước khi đăng ký.' : 'Chưa rõ. Đối chiếu bản vẽ cấp phép với hiện trạng.', c.dung === 'sai' ? 'mt' : c.dung === 'dung' ? 'tt' : 'cd', ['LXD'], c.dung === 'sai'));
      add('phap-ly', R('Đăng ký nhà vào sổ', 'Đăng ký bổ sung nhà ở vào Giấy chứng nhận đã cấp; Văn phòng đăng ký đất đai kiểm tra giấy tờ về nhà.', 'tt', ['ND101', 'QD44']));
      if (!laO && md.ten) add('phap-ly', R('Loại đất', esc(md.ten) + ': nhà ở xây trên đất không phải đất ở khó được ghi nhận — cần Tú kiểm tra.', 'mt', ['ND101'], true));
      heSo(chiemH || (sanH && tangH ? sanH / tangH : null), sanH, tangH);
      cp('Đo vẽ hiện trạng nhà' + dgNote, DG.doVeNha[0], DG.doVeNha[1], DGN, ['ND101']);
      if (sanH) cp('Lệ phí trước bạ phần nhà 0,5% (ước theo đơn giá xây mới)' + dgNote, sanH * DG.xayDungM2[0] * 0.005, sanH * DG.xayDungM2[1] * 0.005, 'tt', ['LPTB'], 'Giá tính theo bảng giá nhà của UBND TP');
      else cp('Lệ phí trước bạ phần nhà 0,5%', null, null, 'cd', ['LPTB'], 'Nhập tổng sàn');
      cp('Phí thẩm định, lệ phí cấp Giấy chứng nhận', null, null, 'cd', [], 'Theo nghị quyết HĐND khu vực ' + vungCu(s.phuong));
    }
    if (nc !== 'xay-dung' && nc !== 'hoan-cong' && dt && laO) heSo(null, null, null);

    // ⑦ Trình tự
    var TT = (K.thuTuc[nc] || []);
    // ⑧ Chi phí — cộng
    var lo = 0, hi = 0, coSo = false;
    CP.forEach(function (x) { if (x.lo != null) { lo += x.lo; hi += x.hi; coSo = true; } });
    if (coSo && duPhong) { CP.push({ ten: 'Dự phòng ' + vn(DG.duPhong[0] * 100) + '–' + vn(DG.duPhong[1] * 100) + '%', lo: lo * DG.duPhong[0], hi: hi * DG.duPhong[1], n: 'tt', cc: [], ai: '' }); lo += lo * DG.duPhong[0]; hi += hi * DG.duPhong[1]; }
    var chuaTinh = CP.filter(function (x) { return x.lo == null; }).length;

    // Kết luận
    var all = []; K.khoi.forEach(function (k) { all = all.concat(B[k.id].rows); });
    var dem = { xm: 0, tt: 0, cd: 0, mt: 0 }; all.forEach(function (r) { dem[r.n]++; });
    var chan = all.filter(function (r) { return r.chan; });
    var focus = NC[nc] ? NC[nc].moRong : [];
    var kl = !du().ok ? 'thieu' : chan.length ? 'kho' : dem.cd ? 'co-dieu-kien' : 'lam-duoc';
    return { B: B, TT: TT, CP: CP, tong: coSo ? [lo, hi] : null, chuaTinh: chuaTinh, dem: dem, chan: chan, kl: kl, kv: kv, focus: focus };
  }

  // ---------- giao diện nhập ----------
  function field(id, label, html, hint, req) { return '<div class="ts-f"><label for="' + id + '">' + esc(label) + (req ? ' <i>*</i>' : '') + '</label>' + html + (hint ? '<small>' + hint + '</small>' : '') + '</div>'; }
  function inp(grp, k, ph, type) { var v = grp === 'so' ? st.so[k] : st.ct[k]; return '<input id="f-' + grp + '-' + k + '" data-g="' + grp + '" data-k="' + k + '" type="' + (type === 'num' ? 'text' : type || 'text') + '" inputmode="' + (type === 'num' ? 'decimal' : 'text') + '" value="' + esc(v || '') + '" placeholder="' + esc(ph || '') + '">'; }
  function sel(grp, k, opts) { var v = grp === 'so' ? st.so[k] : st.ct[k]; return '<select id="f-' + grp + '-' + k + '" data-g="' + grp + '" data-k="' + k + '">' + opts.map(function (o) { return '<option value="' + esc(o[0]) + '"' + (String(v || '') === String(o[0]) ? ' selected' : '') + '>' + esc(o[1]) + '</option>'; }).join('') + '</select>'; }
  function seg(grp, k, opts) { var v = grp === 'so' ? st.so[k] : st.ct[k]; return '<div class="ts-seg" role="group">' + opts.map(function (o) { return '<button type="button" data-g="' + grp + '" data-k="' + k + '" data-v="' + esc(o[0]) + '" aria-pressed="' + (String(v) === String(o[0])) + '">' + esc(o[1]) + '</button>'; }).join('') + '</div>'; }

  function viewNhap() {
    var ds = []; Object.keys(K.khuVuc).forEach(function (kv) { K.khuVuc[kv].ds.forEach(function (p) { ds.push(p); }); });
    ds.sort(function (a, b) { return a.localeCompare(b, 'vi'); });
    var mdOpts = [['', '— Chọn —']].concat(K.mucDich.map(function (m) { return [m.id, m.ten]; }));
    var kq = du();
    var h = '<form class="ts-form" onsubmit="return false">';
    h += '<div class="ts-cach"><div><b>Cách 1 · Tự nhập thông số</b><p>Nhập các chỉ số in trên sổ ở bên dưới, xem kết quả ngay. Thông tin chỉ nằm trên máy bạn; Tú chỉ nhận khi bạn tích đồng ý và bấm gửi.</p><a class="ts-btn ghost" href="#tsB1">Nhập bên dưới ↓</a></div>' +
      '<div><b>Cách 2 · Gửi hồ sơ qua Zalo</b><p>Gửi ảnh hoặc PDF sổ (cả trang những thay đổi) kèm nhu cầu. Tú tra soát và gửi lại báo cáo đủ 8 mục. Hồ sơ gửi qua Zalo được Tú lưu lại để thực hiện dịch vụ.</p><a class="ts-btn" href="https://zalo.me/0978618149" target="_blank" rel="noopener">Gửi hồ sơ qua Zalo</a></div></div>';
    h += '<section class="ts-box" id="tsB1"><h2><span>1</span>Thông tin trên sổ</h2><p class="ts-hint">Chỉ cần các chỉ số in trên sổ. Không nhập tên chủ sổ, số CCCD.</p><div class="ts-grid">';
    h += field('f-so-phuong', 'Phường/xã (theo địa giới mới)', '<input id="f-so-phuong" data-g="so" data-k="phuong" list="tsPhuong" value="' + esc(st.so.phuong) + '" placeholder="Gõ để chọn, ví dụ: Thủ Đức" autocomplete="off"><datalist id="tsPhuong">' + ds.map(function (p) { return '<option value="' + esc(p) + '">'; }).join('') + '</datalist><small id="tsKv"></small>', '', true);
    h += field('f-so-to', 'Số tờ bản đồ', inp('so', 'to', 'VD: 50'), '', true);
    h += field('f-so-thua', 'Số thửa', inp('so', 'thua', 'VD: 579'), '', true);
    h += field('f-so-dt', 'Diện tích (m²)', inp('so', 'dt', 'VD: 120,5', 'num'), '', true);
    h += field('f-so-md', 'Mục đích sử dụng', sel('so', 'md', mdOpts), '', true);
    h += field('f-so-dtO', 'Trong đó đất ở (m²)', inp('so', 'dtO', 'Nếu thửa có nhiều loại đất', 'num'));
    h += field('f-so-thoiHan', 'Thời hạn sử dụng', seg('so', 'thoiHan', [['lau-dai', 'Lâu dài'], ['co-han', 'Có thời hạn']]));
    h += field('f-so-theChap', 'Đang thế chấp?', seg('so', 'theChap', [['khong', 'Không'], ['co', 'Có'], ['chua-ro', 'Chưa rõ']]));
    h += '</div><details class="ts-more"' + (st.so.namCap || st.so.mt || st.so.soNha === 'co' || st.so.nhaTT === 'co' ? ' open' : '') + '><summary>Thêm chi tiết (giúp kết quả chính xác hơn)</summary><div class="ts-grid">';
    h += field('f-so-namCap', 'Năm cấp sổ', inp('so', 'namCap', 'VD: 2019', 'num'));
    h += field('f-so-thuaCu', 'Số thửa cũ (nếu đổi)', inp('so', 'thuaCu', 'VD: 1155'));
    h += field('f-so-nguon', 'Nguồn gốc sử dụng', sel('so', 'nguon', [['', '— Chọn —'], ['Nhận chuyển nhượng', 'Nhận chuyển nhượng'], ['Nhận thừa kế, tặng cho', 'Nhận thừa kế, tặng cho'], ['Công nhận quyền sử dụng đất', 'Công nhận quyền sử dụng đất'], ['Nhà nước giao đất có thu tiền', 'Nhà nước giao đất có thu tiền'], ['Khác / không rõ', 'Khác / không rõ']]));
    h += field('f-so-mt', 'Mặt tiền (m)', inp('so', 'mt', 'VD: 5', 'num'));
    h += field('f-so-sau', 'Chiều sâu (m)', inp('so', 'sau', 'VD: 20', 'num'));
    h += field('f-so-duong', 'Đường vào', sel('so', 'duong', [['', '— Chọn —'], ['duong', 'Mặt tiền đường'], ['hem', 'Hẻm'], ['loi-di-chung', 'Lối đi chung'], ['khong', 'Không có đường vào']]));
    h += field('f-so-loGioi', 'Lộ giới (m), nếu biết', inp('so', 'loGioi', 'VD: 12', 'num'));
    h += field('f-so-soNha', 'Sổ đã ghi nhà?', seg('so', 'soNha', [['khong', 'Chưa'], ['co', 'Đã ghi']]));
    h += field('f-so-nhaTT', 'Thực tế có nhà?', seg('so', 'nhaTT', [['khong', 'Đất trống'], ['co', 'Có nhà']]));
    if (st.so.nhaTT === 'co') { h += field('f-so-san', 'Tổng sàn nhà hiện có (m²)', inp('so', 'san', '', 'num')); h += field('f-so-tang', 'Số tầng', inp('so', 'tang', '', 'num')); }
    h += '</div></details></section>';

    h += '<section class="ts-box"><h2><span>2</span>Bạn cần làm gì?</h2><div class="ts-nc">' + K.nhuCau.map(function (n) { return '<button type="button" data-nc="' + n.id + '" aria-pressed="' + (st.nc === n.id) + '"><b>' + esc(n.ten) + '</b><small>' + esc(n.moTa) + '</small></button>'; }).join('') + '</div>';
    h += ctFields();
    h += '</section>';
    h += '<div class="ts-act"><button type="button" class="ts-btn" id="tsXem"' + (kq.ok ? '' : ' aria-disabled="true"') + '>Xem kết quả ›</button>' + (kq.ok ? '' : '<p class="ts-hint">Còn thiếu: ' + esc(kq.thieu.join(', ')) + '</p>') + '</div></form>';
    app.innerHTML = h;
    goiYPhuong();
  }
  function ctFields() {
    var nc = st.nc; if (!nc) return '';
    var mdOpts = [['', '— Chọn —']].concat(K.mucDich.map(function (m) { return [m.id, m.ten]; }));
    var g = '<div class="ts-grid ts-ct">';
    if (nc === 'tra-soat') g += field('f-ct-gia', 'Giá giao dịch dự kiến (tỷ đồng)', inp('ct', 'gia', 'VD: 6,5', 'num'), 'Để tính thuế, lệ phí, công chứng.');
    if (nc === 'tach-thua') {
      g += field('f-ct-soThua', 'Tách thành mấy thửa', inp('ct', 'soThua', '2', 'num'));
      g += field('f-ct-dts', 'Diện tích từng thửa (m²)', inp('ct', 'dts', 'VD: 60, 62,5'), 'Bỏ trống nếu chia đều.');
      g += field('f-ct-rong', 'Chiều rộng thửa hẹp nhất (m)', inp('ct', 'rong', 'VD: 4', 'num'));
      g += field('f-ct-dtLoGioi', 'Phần trong lộ giới, hành lang (m²)', inp('ct', 'dtLoGioi', 'Nếu biết', 'num'));
      g += field('f-ct-loiDi', 'Có mở lối đi chung?', seg('ct', 'loiDi', [['khong', 'Không, thửa nào cũng giáp đường'], ['co', 'Có lối đi chung']]));
    }
    if (nc === 'hop-thua') { g += field('f-ct-dt2', 'Diện tích thửa ghép (m²)', inp('ct', 'dt2', '', 'num')); g += field('f-ct-md2', 'Loại đất thửa ghép', sel('ct', 'md2', mdOpts)); }
    if (nc === 'chuyen-muc-dich') {
      g += field('f-ct-dtChuyen', 'Diện tích xin chuyển (m²)', inp('ct', 'dtChuyen', '', 'num'));
      g += field('f-ct-giam', 'Đất vườn, ao trong cùng thửa có đất ở?', seg('ct', 'giam', [['co', 'Đúng, chưa hưởng giảm lần nào'], ['khong', 'Không'], ['chua-ro', 'Chưa rõ']]));
      g += field('f-ct-giaO', 'Giá đất ở theo bảng giá (đ/m²)', inp('ct', 'giaO', 'VD: 12.000.000', 'num'), 'Bảng giá đất TP.HCM từ 01/01/2026, đúng vị trí thửa.');
      g += field('f-ct-giaNN', 'Giá loại đất hiện tại (đ/m²)', inp('ct', 'giaNN', 'VD: 800.000', 'num'));
      g += field('f-ct-hanMuc', 'Hạn mức giao đất ở (m²), nếu biết', inp('ct', 'hanMuc', '', 'num'));
    }
    if (nc === 'xay-dung' || nc === 'hoan-cong') {
      g += field('f-ct-tang', 'Số tầng' + (nc === 'xay-dung' ? ' dự kiến' : ''), inp('ct', 'tang', '', 'num'));
      g += field('f-ct-san', 'Tổng diện tích sàn (m²)', inp('ct', 'san', '', 'num'));
      g += field('f-ct-chiem', 'Diện tích chiếm đất (m²)', inp('ct', 'chiem', 'Diện tích tầng trệt', 'num'));
    }
    if (nc === 'hoan-cong') {
      g += field('f-ct-gp', 'Giấy phép xây dựng', seg('ct', 'gp', [['co', 'Có'], ['mien', 'Được miễn'], ['khong', 'Không có']]));
      if (st.ct.gp === 'co') g += field('f-ct-dung', 'Xây đúng phép?', seg('ct', 'dung', [['dung', 'Đúng'], ['sai', 'Có sai khác'], ['chua-ro', 'Chưa rõ']]));
    }
    return g + '</div>';
  }

  // ---------- giao diện kết quả ----------
  function nhan(n) { var x = K.nhan[n]; return '<span class="ts-tag" style="--m:' + x.mau + '" title="' + esc(x.y) + '">' + esc(x.ten) + '</span>'; }
  function ccLinks(cc) { return cc && cc.length ? '<small class="ts-cc">' + cc.map(function (id) { return '<a href="#cc-' + id + '" data-tab="can-cu">' + esc(id) + '</a>'; }).join(' · ') + '</small>' : ''; }
  function sheetHead(tieuDe, so) {
    return '<header class="ts-sh"><p class="ts-kick">Tra soát nhà đất · ' + esc(maHoSo()) + ' · ' + new Date().toLocaleDateString('vi-VN') + ' · khung ' + esc(K.phienBan) + '</p><h2>' + (so ? '<span>' + so + '</span>' : '') + esc(tieuDe) + '</h2><p class="ts-meta">Tờ ' + esc(st.so.to) + ', thửa ' + esc(st.so.thua) + ', ' + esc(st.so.phuong) + ' · ' + vn(num(st.so.dt), 1) + ' m² · Nhu cầu: ' + esc(NC[st.nc].ten) + '</p></header>';
  }
  function bangRows(rows) {
    return '<table class="ts-t"><thead><tr><th>Nội dung</th><th>Kết quả</th><th>Nhãn</th></tr></thead><tbody>' + rows.map(function (r) { return '<tr class="n-' + r.n + '"><td>' + esc(r.nd) + '</td><td>' + r.kq + ccLinks(r.cc) + '</td><td>' + nhan(r.n) + '</td></tr>'; }).join('') + '</tbody></table>';
  }
  function sheetKhoi(k, T) {
    var b = T.B[k.id], tam = T.focus.indexOf(k.id) !== -1;
    var h = '<section class="ts-sheet" id="sh-' + k.id + '" data-id="' + k.id + '">' + sheetHead(k.ten, k.so) + '<p class="ts-mo">' + esc(k.moTa) + (tam ? ' <b class="ts-focus">Trọng tâm cho nhu cầu này</b>' : '') + '</p>';
    if (k.id === 'trinh-tu') {
      h += T.TT.length ? '<ol class="ts-steps">' + T.TT.map(function (x) { return '<li><b>' + esc(x.ten) + '</b><p>' + esc(x.viec) + '</p><p class="ts-sub">Cơ quan: ' + esc(x.coQuan) + ' · Thời hạn: ' + esc(x.thoiHan) + '</p>' + ccLinks(x.cc) + '</li>'; }).join('') + '</ol>' : '<p>Chưa có.</p>';
      h += '<p class="ts-note">Thời hạn luật định tính từ khi nhận đủ hồ sơ hợp lệ, chưa gồm thời gian đo đạc, bổ sung hồ sơ và thực hiện nghĩa vụ tài chính. Thời gian thực tế Tú báo khi nhận hồ sơ.</p>';
    } else if (k.id === 'chi-phi') {
      h += '<table class="ts-t ts-cp"><thead><tr><th>Khoản</th><th>Ước tính</th><th>Nhãn</th></tr></thead><tbody>' + T.CP.map(function (x) { return '<tr class="n-' + x.n + '"><td>' + esc(x.ten) + (x.ai ? '<small class="ts-sub">' + esc(x.ai) + '</small>' : '') + ccLinks(x.cc) + '</td><td class="ts-num">' + (x.lo == null ? 'Chưa xác định' : khoang(x.lo, x.hi)) + '</td><td>' + nhan(x.n) + '</td></tr>'; }).join('') + '</tbody>' + (T.tong ? '<tfoot><tr><td>Tổng đã ước tính' + (T.chuaTinh ? ' (chưa gồm ' + T.chuaTinh + ' khoản chưa xác định)' : '') + '</td><td class="ts-num">' + khoang(T.tong[0], T.tong[1]) + '</td><td></td></tr></tfoot>' : '') + '</table>';
      if (b.note) h += '<p class="ts-note">' + esc(b.note) + '</p>';
      h += '<p class="ts-note">Chi phí nhà nước tách khỏi chi phí dịch vụ. Không cam kết kết quả thủ tục; số chính thức theo thông báo của cơ quan thuế và cơ quan đăng ký.</p>';
    } else {
      h += b.rows.length ? bangRows(b.rows) : '<p class="ts-note">Không áp dụng cho nhu cầu này.</p>';
      if (k.id === 'quy-hoach' || k.id === 'lich-su' || k.id === 'tinh-trang') h += '<p class="ts-note">Nguồn tra cứu: ' + K.nguon.map(function (n) { return '<a href="' + esc(n.url) + '" target="_blank" rel="noopener">' + esc(n.ten) + '</a>'; }).join(' · ') + '. Kết quả tra cứu trực tuyến chưa phải văn bản xác nhận.</p>';
      if (b.note) h += '<p class="ts-note">' + esc(b.note) + '</p>';
    }
    return h + '</section>';
  }
  function sheetTong(T) {
    var kl = K.ketLuan[T.kl];
    var h = '<section class="ts-sheet" id="sh-tong" data-id="tong">' + sheetHead('Tổng hợp', '') + '<div class="ts-kl k-' + T.kl + '"><small>Kết luận sơ bộ</small><b>' + esc(kl) + '</b>';
    if (T.chan.length) h += '<ul>' + T.chan.map(function (r) { return '<li>' + esc(r.nd) + ': ' + r.kq + '</li>'; }).join('') + '</ul>';
    else if (T.kl === 'co-dieu-kien') h += '<p>Phần tự tính không thấy điểm vướng. Còn ' + T.dem.cd + ' mục cần tra cứu thực tế trước khi kết luận chắc chắn.</p>';
    h += '</div><div class="ts-dem">' + ['xm', 'tt', 'cd', 'mt'].map(function (n) { return '<div style="--m:' + K.nhan[n].mau + '"><b>' + T.dem[n] + '</b>' + esc(K.nhan[n].ten) + '</div>'; }).join('') + '</div>';
    h += '<table class="ts-t ts-muc"><thead><tr><th>Trang</th><th>Tóm tắt</th></tr></thead><tbody>' + K.khoi.map(function (k) {
      var rows = T.B[k.id].rows, tt;
      if (k.id === 'trinh-tu') tt = T.TT.length + ' bước' + (st.nc === 'tach-thua' ? ' · ' + K.thoiHan['tach-thua'] : st.nc === 'xay-dung' ? ' · giấy phép ' + K.thoiHan.gpxd.toLowerCase() : '');
      else if (k.id === 'chi-phi') tt = T.tong ? 'Đã ước tính ' + khoang(T.tong[0], T.tong[1]) + (T.chuaTinh ? ' · ' + T.chuaTinh + ' khoản chưa xác định' : '') : 'Cần thêm số liệu';
      else { var d = { xm: 0, tt: 0, cd: 0, mt: 0 }; rows.forEach(function (r) { d[r.n]++; }); tt = rows.length ? ['mt', 'cd', 'tt', 'xm'].filter(function (n) { return d[n]; }).map(function (n) { return d[n] + ' ' + K.nhan[n].ten.toLowerCase(); }).join(' · ') : 'Không áp dụng'; }
      return '<tr><td><a href="#sh-' + k.id + '" data-tab="' + k.id + '">' + k.so + '. ' + esc(k.ten) + '</a>' + (T.focus.indexOf(k.id) !== -1 ? ' <b class="ts-focus">trọng tâm</b>' : '') + '</td><td>' + esc(tt) + '</td></tr>';
    }).join('') + '</tbody></table>';
    h += '<p class="ts-note">' + esc(K.gioiHan) + '</p>';
    return h + '</section>';
  }
  function sheetCanCu(T) {
    var used = {}; K.khoi.forEach(function (k) { T.B[k.id].rows.forEach(function (r) { r.cc.forEach(function (c) { used[c] = 1; }); }); }); T.TT.forEach(function (x) { x.cc.forEach(function (c) { used[c] = 1; }); }); T.CP.forEach(function (x) { x.cc.forEach(function (c) { used[c] = 1; }); });
    var h = '<section class="ts-sheet" id="sh-can-cu" data-id="can-cu">' + sheetHead('Phụ lục: căn cứ và nhãn', '') + '<table class="ts-t"><thead><tr><th>Mã</th><th>Văn bản</th><th>Hiệu lực · ghi chú</th></tr></thead><tbody>' + Object.keys(K.canCu).filter(function (id) { return used[id]; }).map(function (id) { var c = K.canCu[id]; return '<tr id="cc-' + id + '"><td>' + esc(id) + '</td><td>' + (c.url ? '<a href="' + esc(c.url) + '" target="_blank" rel="noopener">' + esc(c.ten) + '</a>' : esc(c.ten)) + (c.ngay ? '<small class="ts-sub">Ban hành ' + esc(c.ngay) + '</small>' : '') + '</td><td>' + (c.hieuLuc ? 'Hiệu lực ' + esc(c.hieuLuc) + '. ' : '') + esc(c.ghi || '') + '</td></tr>'; }).join('') + '</tbody></table>';
    h += '<h3>Ý nghĩa nhãn</h3><ul class="ts-legend">' + ['xm', 'tt', 'cd', 'mt'].map(function (n) { return '<li>' + nhan(n) + ' ' + esc(K.nhan[n].y) + '</li>'; }).join('') + '</ul><p class="ts-note">Căn cứ cập nhật đến ' + new Date(K.ngay).toLocaleDateString('vi-VN') + '. Quy định có thể thay đổi sau ngày này.</p>';
    return h + '</section>';
  }
  function viewKQ() {
    var T = tinh(); maHoSo(); save();
    var tabs = [['tong', 'Tổng hợp']].concat(K.khoi.map(function (k) { return [k.id, k.so + '. ' + k.ten]; })).concat([['can-cu', 'Căn cứ']]);
    if (!tabs.some(function (t) { return t[0] === st.tab; })) st.tab = 'tong';
    var h = '<div class="ts-bar no-print"><button type="button" class="ts-btn ghost" id="tsSua">‹ Sửa thông tin</button><div class="ts-bar-r"><button type="button" class="ts-btn ghost" id="tsIn1">Xuất trang này (PDF)</button><button type="button" class="ts-btn ghost" id="tsInAll">Xuất cả bộ (PDF)</button></div></div>';
    h += '<nav class="ts-tabs no-print" role="tablist">' + tabs.map(function (t) { return '<button type="button" role="tab" data-tab="' + t[0] + '" aria-selected="' + (st.tab === t[0]) + '"' + (T.focus.indexOf(t[0]) !== -1 ? ' class="f"' : '') + '>' + esc(t[1]) + '</button>'; }).join('') + '</nav>';
    h += '<div class="ts-cover print-only"><p class="ts-kick">Nguyễn Anh Tú · Tra soát nhà đất</p><h1>Hồ sơ tra soát ' + esc(st.so.phuong) + '</h1><p>Mã hồ sơ ' + esc(maHoSo()) + ' · ngày ' + new Date().toLocaleDateString('vi-VN') + ' · khung ' + esc(K.phienBan) + '</p><p>Tờ ' + esc(st.so.to) + ', thửa ' + esc(st.so.thua) + ' · ' + vn(num(st.so.dt), 1) + ' m² · ' + esc((MD[st.so.md] || {}).ten || '') + '</p><p>Nhu cầu: ' + esc(NC[st.nc].ten) + '</p><p><b>Bản tự động, chưa xác minh.</b> ' + esc(K.gioiHan) + '</p><ol>' + tabs.slice(1).map(function (t) { return '<li>' + esc(t[1].replace(/^\d+\.\s*/, '')) + '</li>'; }).join('') + '</ol></div>';
    h += '<div class="ts-sheets">' + sheetTong(T) + K.khoi.map(function (k) { return sheetKhoi(k, T); }).join('') + sheetCanCu(T) + '</div>';
    h += guiTu(T);
    app.innerHTML = h;
    showTab(st.tab);
  }
  function showTab(id) {
    st.tab = id; save();
    Array.prototype.forEach.call(app.querySelectorAll('.ts-sheet'), function (s) { s.classList.toggle('on', s.getAttribute('data-id') === id); });
    Array.prototype.forEach.call(app.querySelectorAll('.ts-tabs [role=tab]'), function (b) { b.setAttribute('aria-selected', String(b.getAttribute('data-tab') === id)); });
  }

  // ---------- gửi Tú ----------
  var sent = null;
  function guiTu(T) {
    if (sent) return '<section class="ts-box ts-gui no-print"><h2>Đã gửi cho Tú</h2><p>Mã hồ sơ <b>' + esc(st.ma) + '</b>. Tú sẽ liên hệ qua Zalo ' + esc(sent.phone) + '.</p><p>Gửi ảnh sổ (cả trang bổ sung) để Tú tra cứu lịch sử, tình trạng và quy hoạch:</p><p><a class="ts-btn" href="https://zalo.me/0978618149" target="_blank" rel="noopener">Mở Zalo gửi ảnh sổ</a> <button type="button" class="ts-btn ghost" id="tsCopy">Chép mã hồ sơ</button></p><p class="ts-hint">Khi gửi ảnh, có thể che số CCCD và mã QR; Tú chỉ cần các trang có thông tin thửa đất và biến động.</p></section>';
    return '<section class="ts-box ts-gui no-print"><h2>Nhận bản đầy đủ từ Tú</h2><p>Phần tự tính ở trên dựa trên quy định chung. Các mục <b>' + T.dem.cd + ' chưa có dữ liệu</b> (lịch sử, tình trạng, quy hoạch) cần tra cứu tại cơ quan có thẩm quyền. Gửi hồ sơ để Tú kiểm tra và trả bản đầy đủ.</p>' +
      '<form id="tsForm" class="ts-grid" novalidate><input type="text" name="website" tabindex="-1" autocomplete="off" class="ts-hp" aria-hidden="true">' +
      field('g-name', 'Tên gọi', '<input id="g-name" name="name" autocomplete="name" required>', '', true) +
      field('g-phone', 'Số Zalo', '<input id="g-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="09…">', '', true) +
      field('g-email', 'Email (nếu muốn nhận bản sao)', '<input id="g-email" name="email" type="email" autocomplete="email">') +
      '<p class="ts-hint">Kết quả trên chỉ nằm trên máy bạn và không được lưu ở đâu. Chỉ khi bạn tích đồng ý và bấm gửi, thông số thửa đất cùng tên và số Zalo mới được chuyển cho Tú và lưu vào hồ sơ khách hàng.</p><label class="ts-consent"><input type="checkbox" name="consent" required> Tôi đồng ý gửi và cho Tú lưu thông tin trên để liên hệ tư vấn. <a href="/chinh-sach-bao-mat/" target="_blank" rel="noopener">Chính sách bảo mật</a></label>' +
      '<div class="ts-act"><button type="submit" class="ts-btn">Gửi hồ sơ cho Tú</button><p class="ts-hint" id="tsMsg" role="status"></p></div></form></section>';
  }
  var t0 = Date.now();
  function tomTat(T) {
    var s = st.so;
    return [NC[st.nc].ten, 'Tờ ' + s.to + ' thửa ' + s.thua + ', ' + s.phuong + ', ' + s.dt + ' m², ' + ((MD[s.md] || {}).ten || ''), 'Kết luận: ' + K.ketLuan[T.kl], T.chan.length ? 'Vướng: ' + T.chan.map(function (r) { return r.nd; }).join('; ') : '', 'Nhãn: ' + ['xm', 'tt', 'cd', 'mt'].map(function (n) { return K.nhan[n].ten + ' ' + T.dem[n]; }).join(', '), T.tong ? 'Chi phí đã ước tính: ' + khoang(T.tong[0], T.tong[1]) : ''].filter(Boolean).join('\n');
  }
  function gui(form) {
    var fd = new FormData(form), msg = document.getElementById('tsMsg'), T = tinh();
    var body = { name: fd.get('name'), phone: fd.get('phone'), email: fd.get('email'), consent: !!fd.get('consent'), website: fd.get('website'), t: Date.now() - t0,
      phienBan: K.phienBan, ma: maHoSo(), so: st.so, nc: st.nc, ct: st.ct, ketLuan: T.kl, tomTat: tomTat(T), dem: T.dem, chiPhi: T.tong, link: encode(), page: location.pathname };
    if (!body.consent) { msg.textContent = 'Cần đánh dấu đồng ý để gửi.'; return; }
    msg.textContent = 'Đang gửi…';
    fetch('/api/tra-soat', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (j) {
        if (j.ok) { sent = { phone: body.phone }; render(); var g = app.querySelector('.ts-gui'); if (g) g.scrollIntoView({ behavior: 'smooth' }); }
        else msg.textContent = j.error === 'phone' ? 'Số Zalo chưa đúng (10 số, bắt đầu bằng 0).' : j.error === 'name' ? 'Cho Tú xin tên gọi.' : j.error === 'email' ? 'Email chưa đúng.' : 'Chưa gửi được. Bạn nhắn Zalo 0978 618 149 kèm mã ' + st.ma + '.';
      })
      .catch(function () { msg.textContent = 'Mất kết nối. Bạn nhắn Zalo 0978 618 149 kèm mã ' + st.ma + '.'; });
  }

  // ---------- in ----------
  function inPdf(all) {
    document.body.setAttribute('data-in', all ? 'ca-bo' : 'mot');
    var tt = document.title; document.title = 'Tra soat ' + (st.ma || '') + (all ? '' : ' - ' + st.tab);
    var done = function () { document.body.removeAttribute('data-in'); document.title = tt; window.removeEventListener('afterprint', done); };
    window.addEventListener('afterprint', done);
    setTimeout(function () { window.print(); setTimeout(done, 1500); }, 50);
  }

  // ---------- sự kiện ----------
  function render() { if (st.buoc === 'kq' && du().ok) viewKQ(); else { st.buoc = 'so'; viewNhap(); } }
  app.addEventListener('input', function (e) {
    var t = e.target, g = t.getAttribute('data-g'), k = t.getAttribute('data-k'); if (!g) return;
    (g === 'so' ? st.so : st.ct)[k] = t.value; save();
    if (k === 'phuong') goiYPhuong();
    var x = document.getElementById('tsXem'), kq = du();
    if (x) { x.setAttribute('aria-disabled', String(!kq.ok)); var p = x.nextElementSibling; if (kq.ok && p) p.remove(); else if (!kq.ok) { if (!p) { p = document.createElement('p'); p.className = 'ts-hint'; x.parentNode.appendChild(p); } p.textContent = 'Còn thiếu: ' + kq.thieu.join(', '); } }
  });
  // Gợi ý khu vực dưới ô phường/xã: cập nhật tại chỗ, không vẽ lại form (tránh mất focus khi đang gõ)
  function goiYPhuong() {
    var el = document.getElementById('tsKv'); if (!el) return;
    var p = st.so.phuong;
    el.innerHTML = p && !PHUONG[p] ? '<b class="ts-warn">Không có trong danh sách 168 phường/xã TP.HCM.</b>' : PHUONG[p] ? 'Khu vực tách thửa ' + PHUONG[p] + ' · ' + esc(vungCu(p)) : '';
  }
  app.addEventListener('change', function (e) { if (e.target.getAttribute('data-k') === 'phuong') goiYPhuong(); });
  app.addEventListener('click', function (e) {
    var b = e.target.closest('button, a[data-tab]'); if (!b) return;
    var y = window.scrollY;
    if (b.hasAttribute('data-nc')) { st.nc = b.getAttribute('data-nc'); st.ct = st.ct.dtLoGioi ? { dtLoGioi: st.ct.dtLoGioi } : {}; save(); viewNhap(); window.scrollTo(0, y); return; }
    if (b.hasAttribute('data-v')) { var g = b.getAttribute('data-g'); (g === 'so' ? st.so : st.ct)[b.getAttribute('data-k')] = b.getAttribute('data-v'); save(); viewNhap(); window.scrollTo(0, y); return; }
    if (b.hasAttribute('data-tab')) { e.preventDefault(); showTab(b.getAttribute('data-tab')); var h = b.getAttribute('href'); if (h && h.indexOf('#cc-') === 0) { var el = document.getElementById(h.slice(1)); if (el) el.scrollIntoView({ block: 'center' }); } else app.querySelector('.ts-tabs').scrollIntoView({ block: 'start' }); return; }
    if (b.id === 'tsXem') { if (!du().ok) return; st.buoc = 'kq'; st.tab = 'tong'; save(); render(); app.scrollIntoView({ block: 'start' }); return; }
    if (b.id === 'tsSua') { st.buoc = 'so'; save(); render(); app.scrollIntoView({ block: 'start' }); return; }
    if (b.id === 'tsIn1') return inPdf(false);
    if (b.id === 'tsInAll') return inPdf(true);
    if (b.id === 'tsCopy') { try { navigator.clipboard.writeText('Mã hồ sơ tra soát: ' + st.ma); b.textContent = 'Đã chép'; } catch (er) {} }
  });
  app.addEventListener('submit', function (e) { if (e.target.id === 'tsForm') { e.preventDefault(); gui(e.target); } });

  load(); render();
  window.__tsTinh = function (o) { st = Object.assign(blank(), o, { so: Object.assign(blank().so, o.so || {}) }); return tinh(); }; // kiểm thử
})();
