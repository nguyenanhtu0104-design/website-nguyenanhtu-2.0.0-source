/* Giao diện bảng tính Sarene · Savila. Dữ liệu dự án ở DA; công thức ở tinh.js. Khi có bảng hàng: thêm danh sách căn vào DA.<id>.can. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); }, S = window.SalaTinh, MB = '/assets/tools/sala-bang-tinh/mb/', BAN = '?v=2.96.0';
  var DA = {
    sarene: { ten: 'Sarene', bai: 'sarene-sala', phu: 'Sarene · lô 6.8, Bắc Sala · bàn giao dự kiến quý IV/2027', bg: 'Quý IV/2027', bgDen: '2027-12-31', loai: [
      { id: '1PN', ten: '1 phòng ngủ+ · Residence', dt: '67,7 m² thông thủy, 74,5 – 75,5 m² tim tường', tt: 67.7, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-1br.webp' },
      { id: '2A', ten: '2 phòng ngủ loại A · Residence', dt: '101,1 m² thông thủy, 111,4 m² tim tường', tt: 101.1, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-2bra.webp' },
      { id: '2B', ten: '2 phòng ngủ loại B · Residence', dt: '100,9 m² thông thủy, 110,3 m² tim tường', tt: 100.9, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-2brb.webp' },
      { id: '2C', ten: '2 phòng ngủ loại C · Residence', dt: '79 m² thông thủy, 86,7 – 87,7 m² tim tường', tt: 79, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-2brc.webp' },
      { id: '2D', ten: '2 phòng ngủ loại D · Residence', dt: '81 m² thông thủy, 90,1 m² tim tường', tt: 81, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-2brd.webp' },
      { id: '3A', ten: '3 phòng ngủ loại A · Residence', dt: '144,1 m² thông thủy, 155,6 m² tim tường', tt: 144.1, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-3bra.webp' },
      { id: '3B', ten: '3 phòng ngủ loại B · Residence', dt: '150,3 m² thông thủy, 162,2 m² tim tường', tt: 150.3, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-3brb.webp' },
      { id: '3C', ten: '3 phòng ngủ loại C · Residence', dt: '150,3 m² thông thủy, 162,7 m² tim tường', tt: 150.3, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-3brc.webp' },
      { id: '3D', ten: '3 phòng ngủ loại D · Residence', dt: '150,9 m² thông thủy, 162,7 m² tim tường', tt: 150.9, phi: 35000, bgiao: 'hoàn thiện cơ bản', anh: 'sarene-3bra.webp' },
      { id: 'E2', ten: '2 phòng ngủ · Edition', dt: '88,9 m² thông thủy, 98,7 m² tim tường', tt: 88.9, phi: 47000, bgiao: 'thô', anh: 'sarene-2bred.webp' },
      { id: 'E3', ten: '3 phòng ngủ · Edition', dt: '106,9 m² thông thủy, 117,6 m² tim tường', tt: 106.9, phi: 47000, bgiao: 'thô', anh: 'sarene-3bred.webp' },
      { id: 'E4', ten: '4 phòng ngủ · Edition', dt: '180,2 m² thông thủy, 197,4 m² tim tường', tt: 180.2, phi: 47000, bgiao: 'thô', anh: 'sarene-4bred.webp' },
      { id: 'SA', ten: 'Căn hộ khối đế (Shop Apartment)', dt: 'khoảng 259 – 512 m²', phi: 38500, bgiao: '' }] },
    savila: { ten: 'Savila', bai: 'savila-sala', phu: 'Savila · lô C2, Nam Sala · bàn giao dự kiến quý III/2027', bg: 'Quý III/2027', bgDen: '2027-09-30', loai: [
      { id: 'P1A', ten: 'Panorama Villa 1A', dt: '290,13 m² thông thủy, 311,74 m² tim tường', tt: 290.13, phi: 90000, bgiao: 'thô', anh: 'savila-1a.webp' },
      { id: 'P1B', ten: 'Panorama Villa 1B', dt: '290,02 m² thông thủy, 311,62 m² tim tường', tt: 290.02, phi: 90000, bgiao: 'thô', anh: 'savila-1b.webp' },
      { id: 'P2', ten: 'Panorama Villa 2', dt: '289,61 m² thông thủy, 311,14 m² tim tường', tt: 289.61, phi: 90000, bgiao: 'thô', anh: 'savila-2.webp' },
      { id: 'GV', ten: 'Garden Villa', dt: '274,28 m² thông thủy, 292,53 m² tim tường', tt: 274.28, phi: 90000, bgiao: 'thô', anh: 'savila-garden.webp' },
      { id: 'SA', ten: 'Căn hộ khối đế (Shop Apartment)', dt: 'khoảng 231 – 330 m²', phi: 90000, bgiao: '' }] }
  };
  // vị trí 8 căn trên ảnh mặt bằng tầng (% theo khung ảnh)
  var VT = [['A-01', 'P1A', 1.2, 8.5], ['A-02', 'GV', 15, 8], ['A-03', 'GV', 23.1, 8.3], ['A-04', 'P2', 37.2, 8], ['B-01', 'P2', 55.1, 8], ['B-02', 'GV', 68.9, 8], ['B-03', 'GV', 77.4, 8.3], ['B-04', 'P1B', 91.2, 8.2]];
  var q = new URLSearchParams(location.search), st = { da: q.get('da') === 'savila' ? 'savila' : 'sarene', pt: 0, vt: '' };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function vnd(n) { return Math.round(n).toLocaleString('vi-VN') + ' đ'; }
  function ty(n) { return (n / 1e9).toFixed(2).replace('.', ',') + ' tỷ'; }
  function pc(x) { return String(+(x * 100).toFixed(2)).replace('.', ',') + '%'; }
  function dmy(s) { return s ? s.slice(8) + '/' + s.slice(5, 7) + '/' + s.slice(0, 4) : ''; }
  function so(id) { var v = parseFloat(String($(id).value).replace(/\s/g, '').replace(',', '.')); return isNaN(v) ? 0 : v; }
  function homNay() { return new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10); }
  function loai() { var d = DA[st.da]; return d.loai.filter(function (x) { return x.id === $('loai').value; })[0] || d.loai[0]; }

  function datDuAn(da) {
    st.da = da; st.vt = ''; var d = DA[da];
    $('da').innerHTML = Object.keys(DA).map(function (k) { return '<button type="button" class="opt' + (k === da ? ' on' : '') + '" data-da="' + k + '" aria-pressed="' + (k === da) + '">' + DA[k].ten + '</button>'; }).join('');
    $('loai').innerHTML = d.loai.map(function (x) { return '<option value="' + x.id + '">' + esc(x.ten) + '</option>'; }).join('');
    $('sub').textContent = d.phu; $('back').href = '/cam-nang/' + d.bai + '/'; $('back').textContent = '← Hồ sơ ' + d.ten;
    $('svW').hidden = da !== 'savila'; $('leadDa').value = da; $('leadProject').content = d.bai; $('ma').value = '';
    $('dt').value = '';
    doiLoai();
  }
  function doiLoai() { var l = loai(); if (l.tt) $('dt').value = String(l.tt).replace('.', ','); else if (st.da === 'savila') $('dt').value = ''; }
  function chonVT(m) {
    st.vt = m; var v = VT.filter(function (x) { return x[0] === m; })[0];
    $('loai').value = v[1]; doiLoai(); $('ma').value = '';
  }
  function veVT() {
    if (st.da !== 'savila') return;
    var pl = $('pl'); Array.prototype.forEach.call(pl.querySelectorAll('button'), function (b) { b.remove(); });
    VT.forEach(function (v) {
      var b = document.createElement('button'); b.type = 'button'; b.setAttribute('data-vt', v[0]); b.setAttribute('aria-label', 'Căn ' + v[0]);
      b.style.cssText = 'left:' + v[2] + '%;width:' + v[3] + '%;top:21%;height:59%'; if (v[0] === st.vt) b.className = 'on'; pl.appendChild(b);
    });
    $('vt').innerHTML = VT.map(function (v) { return '<button type="button" class="opt' + (v[0] === st.vt ? ' on' : '') + '" data-vt="' + v[0] + '">' + v[0] + '</button>'; }).join('');
  }
  function tinh() {
    var gia = parseInt($('gia').value.replace(/\D/g, ''), 10) || 0; if (gia < 1e9) return null;
    var ky = /^\d{4}-\d\d-\d\d$/.test($('ky').value) ? $('ky').value : homNay(), d = DA[st.da];
    return S.PT.map(function (p, i) { var ck = Math.min(30, Math.max(0, so('ck' + i))) / 100, g = S.tinhGia(gia, $('kieu').value, ck); return { p: p, g: g, l: S.lich(g, p, ky, d.bgDen), ky: ky }; });
  }
  function ve() {
    veVT(); var d = DA[st.da], l = loai(), dt = so('dt'), K = tinh();
    $('loaiTxt').innerHTML = '<b>' + (st.vt ? 'Vị trí ' + st.vt + ' · ' : '') + esc(l.ten) + '</b>: ' + esc(l.dt) + (l.bgiao ? ', bàn giao ' + l.bgiao : '') + '. Phí quản lý ' + (l.phi * 1.1).toLocaleString('vi-VN') + ' đ/m²/tháng đã gồm VAT' + (dt ? ', tương đương ' + vnd(dt * l.phi * 1.1) + '/tháng' : '') + '.';
    $('ly').hidden = !l.anh; if (l.anh) { if ($('lyImg').src.indexOf(l.anh) < 0) $('lyImg').src = MB + l.anh + BAN; $('lyImg').alt = 'Mặt bằng căn ' + l.ten + ' ' + d.ten; }
    $('kq').hidden = !K; $('cho').hidden = !!K; $('leadPt').value = st.pt + 1;
    if (window.NATLoan) window.NATLoan.refresh(); if (!K) return;
    var caoNhat = Math.max.apply(null, K.map(function (k) { return k.g.T; }));
    $('pts').innerHTML = K.map(function (k, i) { return '<button type="button" class="pt' + (i === st.pt ? ' on' : '') + '" data-pt="' + i + '" aria-pressed="' + (i === st.pt) + '"><b>' + esc(k.p.ten) + '</b><em>' + ty(k.g.T) + '</em><small>' + esc(k.p.tom) + (k.g.ck ? ' · chiết khấu ' + pc(k.g.ck) : '') + (caoNhat - k.g.T >= 1e6 ? ' · thấp hơn ' + ty(caoNhat - k.g.T) : '') + '</small></button>'; }).join('');
    var k = K[st.pt], g = k.g;
    $('gt').innerHTML = '<tr><td>Giá chưa VAT, chưa kinh phí bảo trì</td><td class="n">' + vnd(g.P0) + '</td></tr>' + (g.C ? '<tr><td>− Chiết khấu dự kiến ' + pc(g.ck) + '</td><td class="n">−' + vnd(g.C) + '</td></tr><tr><td>Giá sau chiết khấu</td><td class="n">' + vnd(g.P) + '</td></tr>' : '') +
      (dt ? '<tr><td>Đơn giá chưa VAT trên m² thông thủy</td><td class="n">' + vnd(g.P / dt) + '</td></tr>' : '') +
      '<tr><td>VAT tạm tính 10%</td><td class="n">' + vnd(g.V) + '</td></tr><tr><td>Kinh phí bảo trì 2%</td><td class="n">' + vnd(g.K) + '</td></tr><tr class="tot"><td>Tổng phải trả</td><td class="n" data-lead-result data-lead-label="Tổng phải trả">' + vnd(g.T) + '</td></tr>';
    var moc = function (r) { return r.ngay ? dmy(r.ngay) : r.txt ? r.txt : r.gcn ? 'sau bàn giao' : d.bg; };
    $('td').innerHTML = '<tr><th>Đợt</th><th>Hạn</th><th style="text-align:right">Số tiền</th><th class="hs" style="text-align:right">Lũy kế</th></tr>' + k.l.rows.map(function (r) {
      return '<tr><td><b>' + r.ten + (r.pt ? ' · ' + pc(r.pt) : '') + '</b><br><small>' + esc(r.nd) + '</small></td><td>' + moc(r) + '</td><td class="n">' + vnd(r.so) + '</td><td class="n hs">' + ty(r.luyKe) + '</td></tr>'; }).join('') + '<tr class="tot"><td colspan="2">Tổng</td><td class="n">' + vnd(k.l.tong) + '</td><td class="hs"></td></tr>';
    $('muon').innerHTML = k.l.rows.some(function (r) { return r.muon; }) ? '<div class="warn">Có đợt rơi sau mốc bàn giao dự kiến (' + d.bg + '). Lịch thực tế cần chủ đầu tư xác nhận lại khi ký.</div>' : '';
    var t = tach(k.l.rows), cuoi = k.l.rows.filter(function (r) { return r.ngay; }).pop();
    $('cd').innerHTML = [[ty(t.truoc), 'cần trước bàn giao (70%)'], [dmy(cuoi.ngay), 'hạn đủ 70%'], [ty(t.bg), 'khi bàn giao, gồm KPBT'], [ty(t.gcn), 'khi nhận thông báo cấp sổ']].map(function (x) { return '<div><b>' + x[0] + '</b><span>' + x[1] + '</span></div>'; }).join('');
  }
  function tach(rows) { var o = { truoc: 0, bg: 0, gcn: 0 }; rows.forEach(function (r) { o[r.gcn ? 'gcn' : r.banGiao ? 'bg' : 'truoc'] += r.so; }); return o; }
  function thangBG(ky) { var b = DA[st.da].bgDen; return Math.max(1, (+b.slice(0, 4) - +ky.slice(0, 4)) * 12 + (+b.slice(5, 7) - +ky.slice(5, 7))); }
  function ctx() {
    var K = tinh(); if (!K) return null; var d = DA[st.da], m = thangBG(K[0].ky);
    return { sel: K[st.pt].p.id, brand: { project: d.ten.toUpperCase() + ' · KHU ĐÔ THỊ SALA', unit: ($('ma').value.trim().toUpperCase() || st.vt || loai().ten), footer: 'Bảng tính tham khảo · nguyenanhtu.vn' },
      methods: K.map(function (k) { return { id: k.p.id, name: k.p.ten, f: k.g.T, h: k.g.PV, tr: [], ho: { m: m, amt: tach(k.l.rows).bg }, hand: m, htls: null, maxPct: null, note: 'Vay tại đợt bàn giao. Hạn mức, lãi suất theo ngân hàng thẩm định' }; }) };
  }
  function pdf() {
    var K = tinh(), c = ctx(); if (!K) return; var d = DA[st.da], l = loai(), k = K[st.pt], dt = so('dt'), cl = $('xCl').value.trim();
    var kv = [['Dự án', d.ten + ' · Khu đô thị Sala'], ['Căn', [$('ma').value.trim().toUpperCase() || st.vt, l.ten].filter(Boolean).join(' · ')], ['Diện tích thông thủy', dt ? String(dt).replace('.', ',') + ' m²' : 'theo bảng hàng'], ['Giá chưa VAT, chưa KPBT', vnd(k.g.P0)], ['Chiết khấu', k.g.C ? pc(k.g.ck) + ' · −' + vnd(k.g.C) : '0'], ['VAT tạm tính 10%', vnd(k.g.V)], ['Kinh phí bảo trì 2%', vnd(k.g.K)], ['Tổng phải trả', vnd(k.g.T)], ['Bàn giao dự kiến', d.bg]];
    var ms = K.map(function (x, i) {
      var t = tach(x.l.rows);
      return { no: i + 1, name: x.p.ten, full: x.p.ten, ck: pc(x.g.ck), D: x.g.T, S: { total: x.g.T, ownTotal: x.g.T, bankTotal: 0, ownPre: t.truoc, ownHand: t.bg, ownPink: t.gcn,
        rows: x.l.rows.map(function (r, n) { var vat = r.kpbt || !r.pt ? 0 : x.g.V * r.pt; return { n: r.pt ? n - (r.gcn ? 1 : 0) : r.kpbt ? '+' : 'Cọc', w: r.ngay ? dmy(r.ngay) : r.gcn ? 'Cấp sổ' : r.banGiao ? d.bg : 'Trước ký', g: '', d: r.nd, pct: r.pt, pre: r.pt ? r.so - vat : null, vat: vat, tot: r.so, own: r.so, bank: 0 }; }) } };
    });
    var img = l.anh ? '<img src="' + MB + l.anh + BAN + '" alt="" style="max-height:95mm;max-width:100%;display:block;margin:auto">' : '';
    window.NATLoan.printPdf(c, { pages: window.NATLoan.deckPages({ heading: c.brand.project + ' · ' + c.brand.unit, client: cl, kv: kv, extra: img, sel: st.pt, methods: ms }), contact: window.NATQR ? window.NATQR.contact({ client: cl, agent: $('xCo').value.trim(), phone: '0978618149' }) : '' });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-da],[data-vt],[data-pt]'); if (!b) return;
    if (b.dataset.da) { if (b.dataset.da !== st.da) datDuAn(b.dataset.da); } else if (b.dataset.vt) chonVT(b.dataset.vt); else st.pt = +b.dataset.pt;
    ve();
  });
  $('loai').addEventListener('change', function () { var v = VT.filter(function (x) { return x[0] === st.vt; })[0]; if (v && v[1] !== this.value) st.vt = ''; doiLoai(); ve(); });
  $('gia').addEventListener('input', function () { var n = this.value.replace(/\D/g, ''); this.value = n ? Number(n).toLocaleString('vi-VN') : ''; ve(); });
  ['dt', 'ma', 'ck0', 'ck1', 'ky', 'kieu'].forEach(function (i) { $(i).addEventListener('input', ve); });
  $('leadDa').addEventListener('change', function () { if (DA[this.value] && this.value !== st.da) { datDuAn(this.value); ve(); } });
  $('leadPt').addEventListener('change', function () { var n = parseInt(this.value, 10) - 1; if (S.PT[n]) { st.pt = n; ve(); } });
  $('pdf').addEventListener('click', pdf);
  $('ky').value = homNay(); S.PT.forEach(function (p, i) { if ($('ck' + i).value === '') $('ck' + i).value = String(p.ck || 0); }); datDuAn(st.da);
  // mở từ sa bàn 3D: ?can=A-15-06&loai=1PN
  (function () {
    var c = String(q.get('can') || '').toUpperCase(), l = q.get('loai'), m = c.match(/^([A-E]\d?)-(\d{1,2})-(\d{2})$/);
    if (m && st.da === 'savila' && VT.some(function (v) { return v[0] === m[1] + '-' + m[3]; })) chonVT(m[1] + '-' + m[3]);
    else if (DA[st.da].loai.some(function (x) { return x.id === l; })) { $('loai').value = l; doiLoai(); }
    if (m) $('ma').value = c;
  })();
  if (window.NATLoan) window.NATLoan.mount('dL', { getCtx: ctx, theme: { bg: 'rgba(255,255,255,.035)', fg: '#fff', mu: '#8A9BB5', line: 'rgba(255,255,255,.14)', ac: '#E8C96A', ac2: '#C9A84C', thbg: 'rgba(255,255,255,.06)', thfg: '#C9A84C', inbg: 'rgba(255,255,255,.06)' } });
  ve();
})();
