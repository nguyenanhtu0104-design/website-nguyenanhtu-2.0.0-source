/*! Cổng vào Maps và sa bàn 3D · nguyenanhtu.vn (PROJECT_RULES §21)
 * Nạp đầu tiên trong <head>. Việc: chuyển mọi lượt đọc dữ liệu sang /kho/ (máy chủ kiểm lượt),
 * hiện form ở cửa vào, báo thời gian còn lại, che trang khi hết lượt.
 * Giới hạn thật nằm ở functions/kho và functions/api/cong; phần này chỉ là giao diện. */
(function () {
  'use strict';
  var goc = window.fetch.bind(window), D = document, ZALO = '0978618149';
  var trong = window.__cong;                       // có khi trang thật vừa được mở từ cửa vào
  var muc = (location.pathname.match(/^\/assets\/tools\/([a-z0-9-]+)\//) || [])[1] || '';
  var khung = false; try { khung = window.top !== window; } catch (e) { khung = true; }

  /* ---------- dữ liệu đi qua /kho/ ---------- */
  if (!window.__khoFetch) {
    window.__khoFetch = true;
    window.fetch = function (vao, o) {
      var u; try { u = new URL(typeof vao === 'string' || vao instanceof URL ? vao : vao.url, D.baseURI); } catch (e) { return goc(vao, o); }
      if (u.origin !== location.origin || !/^\/assets\/tools\/.+\.json$/.test(u.pathname)) return goc(vao, o);
      u.pathname = '/kho' + u.pathname;
      return goc(u.href, Object.assign({ credentials: 'same-origin' }, o || {})).then(function (r) {
        if (r.status === 429) baoMang();
        else if ((r.status === 401 || r.status === 403) && window.__cong) r.clone().json().then(function (d) { hetLuot(d.het || 'gio', true); }).catch(function () {});
        return r;
      });
    };
  }
  function goi(viec, d) {
    return goc('/api/cong/' + viec, { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json' }, body: JSON.stringify(d || {}) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { j.status = r.status; return j; }); });
  }
  function E(t, c, x) { var n = D.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  var CSS = '.cg{position:fixed;inset:0;z-index:2147483000;overflow:auto;background:#12100d;color:#f1ece0;font:15px/1.6 "Segoe UI",system-ui,-apple-system,sans-serif;-webkit-text-size-adjust:100%}' +
    '.cg *{box-sizing:border-box}.cg [hidden]{display:none!important}.cg-w{max-width:460px;margin:0 auto;padding:24px 20px 40px}.cg-back{color:#a89f8a;text-decoration:none;font-size:14px;display:inline-block;padding:6px 0}' +
    '.cg h1{font-size:23px;line-height:1.3;margin:14px 0 6px;color:#f1ece0;font-weight:700}.cg p{margin:0 0 14px;color:#cfc7b4}.cg .cg-n{font-size:13px;color:#a89f8a}' +
    '.cg-f{margin:0 0 14px;border:0;padding:0;min-width:0}.cg-f>label,.cg-f>legend{display:block;font-size:14px;color:#e6dfcf;margin:0 0 6px;padding:0}' +
    '.cg input[type=text],.cg input[type=tel],.cg select{width:100%;height:46px;font:inherit;font-size:16px;color:#f1ece0;background:#1b1812;border:1px solid #51482f;border-radius:8px;padding:0 12px;margin:0}' +
    '.cg input:focus-visible,.cg select:focus-visible,.cg button:focus-visible,.cg a:focus-visible{outline:2px solid #e9c683;outline-offset:2px}' +
    '.cg-r{display:grid;grid-template-columns:1fr 1fr;gap:8px}.cg-r label{display:flex;align-items:center;gap:8px;min-height:44px;padding:0 12px;border:1px solid #51482f;border-radius:8px;background:#1b1812;cursor:pointer}' +
    '.cg-c{display:flex;gap:10px;align-items:flex-start;margin:0 0 10px;font-size:14px;color:#cfc7b4;cursor:pointer}.cg-c input{flex:none;width:20px;height:20px;margin:1px 0 0}.cg input[type=radio],.cg input[type=checkbox]{accent-color:#c8993a}' +
    '.cg-b{display:block;width:100%;min-height:48px;padding:11px 16px;font:inherit;font-size:16px;font-weight:700;text-align:center;text-decoration:none;color:#1a140a;background:#d3a549;border:0;border-radius:8px;cursor:pointer;margin:6px 0 10px}' +
    '.cg-b[disabled]{opacity:.6;cursor:default}.cg-b.phu{background:none;color:#e9c683;border:1px solid #6b5a30}.cg-e{color:#ffb4a6;font-size:14px;margin:0 0 10px;min-height:0}.cg-e:empty{display:none}.cg a.cg-l{color:#e9c683}' +
    '.cg-h{position:absolute;left:-9999px}.cg-p{position:fixed;left:50%;top:max(62px,calc(env(safe-area-inset-top) + 62px));transform:translateX(-50%);z-index:2147482000;pointer-events:none;white-space:nowrap;background:#12100de6;color:#f1ece0;border:1px solid #6b5a30;border-radius:999px;padding:5px 14px;font:600 13px/1.5 "Segoe UI",system-ui,sans-serif;transition:opacity .3s}.cg-p.an{opacity:0}.cg-p.gap{border-color:#d3a549;color:#ffd98a}' +
    '@media (prefers-reduced-motion:reduce){.cg-p{transition:none}}';
  function css() { if (!D.getElementById('cg-css')) { var s = E('style'); s.id = 'cg-css'; s.textContent = CSS; (D.head || D.documentElement).appendChild(s); } }
  function san(f) { if (D.body) f(); else D.addEventListener('DOMContentLoaded', f); }
  function nen(noi) {
    css(); var c = noi || E('div', 'cg'); c.replaceChildren(); var w = E('div', 'cg-w'); c.appendChild(w);
    if (!noi) { c.setAttribute('role', 'dialog'); c.setAttribute('aria-modal', 'true'); c.setAttribute('aria-label', 'Hết lượt xem'); D.body.appendChild(c); }
    var a = E('a', 'cg-back', '← Về nguyenanhtu.vn'); a.href = '/'; a.target = '_top'; w.appendChild(a); return w;
  }

  /* ---------- hết lượt ---------- */
  var daHet = false, moTiep = null;               // moTiep: chạy khi máy chủ cho xem tiếp
  function tin(ma) { return 'Chào anh Tú, tôi đang xem Maps/3D trên nguyenanhtu.vn, nhờ anh tư vấn thêm.' + (ma ? ' Mã ' + ma + '.' : ''); }
  function chepTin(ma) { try { navigator.clipboard.writeText(tin(ma)).catch(function () {}); } catch (e) {} }
  function nutLink(t, h, f) { var a = E('a', 'cg-b', t); a.href = h; a.target = '_blank'; a.rel = 'noopener'; a.onclick = function () { setTimeout(f, 300); }; return a; }
  function thongBao(t) { san(function () { css(); var p = E('div', 'cg-p', t); p.setAttribute('role', 'status'); p.style.cssText = 'top:auto;bottom:88px;white-space:normal;width:max-content;max-width:88vw;border-radius:14px;text-align:center'; D.body.appendChild(p); setTimeout(function () { p.remove(); }, 7000); }); }
  function manHet(w, het, chinhSua) {
    var tt = chinhSua ? {} : window.__cong || window.__congHet || {}, conTiep = !tt.mo && !tt.tiep && !chinhSua;
    w.appendChild(E('h1', '', chinhSua || (het === 'da' ? 'Anh/chị đã xem đủ số dự án của lượt này' : 'Lượt xem hôm nay đã hết')));
    w.appendChild(E('p', '', conTiep ? 'Anh/chị nhắn Tú một tin Zalo, trang mở tiếp 60 phút ngay, không phải chờ.' : 'Anh/chị nhắn Zalo, Tú gửi link xem thêm 24 giờ.'));
    var b = E('button', 'cg-b', conTiep ? 'Nhắn Zalo và xem tiếp' : 'Nhắn Zalo cho Tú'), n = E('p', 'cg-n'); b.type = 'button'; n.setAttribute('role', 'status');
    b.onclick = function () {
      var cua = window.open('https://zalo.me/' + ZALO, '_blank'); if (cua) try { cua.opener = null; } catch (e) {}
      b.disabled = true;
      goi('xin').then(function (d) {
        if (d.con) { chepTin(d.ma); if (cua || !moTiep) { if (moTiep) moTiep(d); } else { n.textContent = 'Đã mở tiếp.'; b.replaceWith(nutLink('Mở Zalo rồi quay lại xem tiếp', 'https://zalo.me/' + ZALO, function () { moTiep(d); })); } return; }
        var t = tin(d.ma);
        var xong = function () { n.textContent = 'Đã sao chép tin nhắn: “' + t + '”. Anh/chị dán vào Zalo ' + ZALO.replace(/(\d{4})(\d{3})(\d{3})/, '$1 $2 $3') + '.'; };
        var ch = function () { n.textContent = 'Anh/chị nhắn Zalo ' + ZALO.replace(/(\d{4})(\d{3})(\d{3})/, '$1 $2 $3') + ' nội dung: “' + t + '”'; };
        try { navigator.clipboard.writeText(t).then(xong, ch); } catch (e) { ch(); }
      }).catch(function () { n.textContent = 'Mạng đang lỗi. Anh/chị nhắn trực tiếp Zalo ' + ZALO + '.'; }).then(function () { b.disabled = false; if (!cua) { var z = E('a', 'cg-l', 'Mở Zalo'); z.href = 'https://zalo.me/' + ZALO; n.appendChild(D.createTextNode(' ')); n.appendChild(z); } });
    };
    w.appendChild(b); w.appendChild(n);
    var a = E('a', 'cg-b phu', 'Đọc hồ sơ và bản tính dự án'); a.href = '/tim-nha/'; a.target = '_top'; w.appendChild(a);
  }
  function hetLuot(het, taiLai) {
    if (daHet || (window.__cong && window.__cong.chu)) return; daHet = true;
    goi('ket').catch(function () {});
    san(function () {
      var p = D.querySelector('.cg-p'), tat = []; if (p) p.classList.add('an');
      Array.prototype.forEach.call(D.querySelectorAll('dialog[open]'), function (d) { try { d.close(); } catch (e) {} });
      Array.prototype.forEach.call(D.body.children, function (x) { if ('inert' in x && !x.inert) { x.inert = true; tat.push(x); } });
      moTiep = function (d) {
        if (taiLai) { location.reload(); return; }
        var o = D.querySelector('.cg'); if (o) o.remove(); tat.forEach(function (x) { x.inert = false; });
        daHet = false; if (window.__congTiep) window.__congTiep(d); thongBao('Đã mở tiếp 60 phút. Tin nhắn đã sao chép, dán vào Zalo cho Tú.');
      };
      var w = nen(); manHet(w, het); var b = w.querySelector('button'); if (b) b.focus();
    });
  }
  var daBaoMang = false;
  function baoMang() {
    if (daBaoMang) return; daBaoMang = true;
    san(function () { css(); var p = E('div', 'cg-p gap', 'Mạng này đã mở nhiều dự án. Thử lại sau 1 giờ.'); p.setAttribute('role', 'alert'); D.body.appendChild(p); });
  }

  /* ---------- trong trang thật: đồng hồ và đếm dự án ---------- */
  if (trong) {
    if (trong.chu) return;
    var het = Date.now() + trong.con * 1000, v, gan = '', nhieu = /^(vung-.+|nam-mekong|ban-do-du-an-hcm)$/.test(muc);
    var hien = function (lau) { if (!v) return; v.classList.remove('an'); clearTimeout(v.t); if (lau) v.t = setTimeout(function () { v.classList.add('an'); }, lau); };
    var ve = function () {
      var c = Math.round((het - Date.now()) / 1000);
      if (c <= 0) { hetLuot('gio'); return; }
      if (!v) return;
      var gio = c >= 3600 ? Math.floor(c / 3600) + ' giờ' : Math.floor(c / 60) + ':' + ('0' + c % 60).slice(-2);
      v.textContent = 'Còn ' + gio + (c <= 120 ? '' : ' · đã xem ' + trong.n + '/' + trong.toiDa + ' dự án');
      if (c <= 120) { v.classList.add('gap'); hien(0); }
    };
    if (!khung) san(function () { css(); v = E('div', 'cg-p'); D.body.appendChild(v); ve(); hien(6000); });
    var nhip = setInterval(function () { if (!daHet) ve(); }, 1000), xet = null;
    window.__congTiep = function (d) { trong.con = d.con; trong.n = d.n; trong.toiDa = d.toiDa; trong.tiep = true; het = Date.now() + d.con * 1000; gan = ''; if (v) v.classList.remove('gap'); ve(); if (xet) xet(); };
    D.addEventListener('visibilitychange', function () { if (!D.hidden && !daHet) ve(); });
    if (nhieu) {
      xet = function () {
        var h = location.hash.slice(1), m = h.match(muc === 'ban-do-du-an-hcm' ? /^[pcqgd]=([^&]+)/ : /^da=([^&]+)/), id = m && m[1];
        if (!id && muc === 'nam-mekong') id = /^ap=/.test(h) ? 'artisan' : /^can=/.test(h) ? 'nam-mekong' : /^vt=[EW]\d/.test(h) ? 'the-nest' : (h.match(/^vt=([a-z0-9-]+)(?::|%3A)/) || [])[1] || '';
        if (!id || id === gan || daHet) return; gan = id;
        try { id = decodeURIComponent(id); } catch (e) {}
        goi('da', { da: id }).then(function (d) {
          if (d.ok) { if (!d.chu && d.n !== trong.n) { trong.n = d.n; ve(); hien(4000); } }
          else if (d.het) hetLuot(d.het);
        }).catch(function () {});
      };
      var cu = history.replaceState; history.replaceState = function () { var r = cu.apply(history, arguments); xet(); return r; };
      window.addEventListener('hashchange', xet); san(xet);
    }
    return;
  }

  /* ---------- cửa vào ---------- */
  var cua = D.documentElement.getAttribute('data-cong'); if (!cua) return;
  var ten = D.documentElement.getAttribute('data-ten') || 'trang này';
  function mo() {
    var tep = location.pathname.replace(/\/$/, '/index.html'); if (!/\.html$/.test(tep)) tep += '.html';
    return goc('/kho' + tep + '.txt', { credentials: 'same-origin', cache: 'no-store' }).then(function (r) {
      if (r.ok) return r.text().then(function (h) {
        window.__cong = JSON.parse(decodeURIComponent(r.headers.get('x-cong') || '%7B%7D'));
        D.open(); D.write(h); D.close(); return { ok: true };
      });
      return r.json().catch(function () { return {}; }).then(function (d) { d.status = r.status; return d; });
    });
  }
  function loiTai() { var w = nen(D.getElementById('cong')); w.appendChild(E('h1', '', 'Chưa mở được trang')); w.appendChild(E('p', '', 'Kết nối đang lỗi. Anh/chị thử lại hoặc nhắn Zalo ' + ZALO + '.')); var b = E('button', 'cg-b', 'Thử lại'); b.onclick = function () { location.reload(); }; w.appendChild(b); }
  function batDau(sauForm) {
    mo().then(function (d) {
      if (d.ok) return;
      if (d.status === 401 && d.het === 'chua') {
        if (sauForm) { form(); D.querySelector('.cg-e').textContent = 'Trình duyệt đang chặn cookie cần thiết. Anh/chị cho phép cookie hoặc mở bằng Chrome, Safari.'; } else form();
      } else if (d.het) { window.__congHet = d; moTiep = function () { batDau(false); }; var w = nen(D.getElementById('cong')); manHet(w, d.het); } else loiTai();
    }).catch(loiTai);
  }
  function form() {
    var w = nen(D.getElementById('cong')), luc = Date.now(), L = {}; try { L = JSON.parse(localStorage.getItem('cong_ho_so')) || {}; } catch (e) {}
    w.insertAdjacentHTML('beforeend', '<h1></h1><p>Điền một lần, những lần sau vào thẳng. Mỗi ngày xem 10 phút hoặc 5 dự án, cần thêm thì nhắn Zalo cho Tú.</p><form novalidate>' +
      '<div class="cg-f"><label for="cg-ten">Họ tên</label><input id="cg-ten" name="ten" type="text" autocomplete="name" maxlength="60" required></div>' +
      '<div class="cg-f"><label for="cg-zalo">Số Zalo</label><input id="cg-zalo" name="zalo" type="tel" inputmode="tel" autocomplete="tel" maxlength="16" required></div>' +
      '<fieldset class="cg-f"><legend>Anh/chị là</legend><div class="cg-r"><label><input type="radio" name="vai" value="o"> Mua ở</label><label><input type="radio" name="vai" value="dautu"> Đầu tư</label><label><input type="radio" name="vai" value="moigioi"> Môi giới</label><label><input type="radio" name="vai" value="khac"> Khác</label></div></fieldset>' +
      '<div class="cg-f"><label for="cg-kv">Khu vực quan tâm</label><select id="cg-kv" name="kv"><option value="Nhiều khu vực">Nhiều khu vực</option><option>TP.HCM</option><option>Bình Dương</option><option>Đồng Nai</option><option>Long An, Tây Ninh</option><option>Bà Rịa, Vũng Tàu</option></select></div>' +
      '<div class="cg-h" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>' +
      '<label class="cg-c"><input type="checkbox" name="dongY"><span>Tôi đồng ý cho Nguyễn Anh Tú xử lý thông tin trên và dùng cookie cần thiết để cấp, kiểm soát lượt xem. <a class="cg-l" href="/chinh-sach-bao-mat/" target="_blank" rel="noopener">Chính sách bảo mật</a></span></label>' +
      '<label class="cg-c"><input type="checkbox" name="lienHe"><span>Tú có thể liên hệ tư vấn qua Zalo hoặc điện thoại (không bắt buộc).</span></label>' +
      '<label class="cg-c"><input type="checkbox" name="do"><span>Cho phép cookie đo lường truy cập (không bắt buộc).</span></label>' +
      '<p class="cg-e" role="alert"></p><button class="cg-b" type="submit">Mở lượt xem</button></form>');
    w.querySelector('h1').textContent = 'Mở ' + ten;
    var f = w.querySelector('form'), er = w.querySelector('.cg-e'), nut = w.querySelector('button[type=submit]');
    if (L.ten) f.ten.value = L.ten; if (L.zalo) f.zalo.value = L.zalo; if (L.vai) f.vai.value = L.vai; if (L.kv) f.kv.value = L.kv;
    var LOI = { ten: ['Anh/chị nhập họ tên.', 'ten'], zalo: ['Số Zalo chưa đúng, cần 10 số di động Việt Nam.', 'zalo'], vai: ['Anh/chị chọn vai trò của mình.'], 'dong-y': ['Anh/chị cần đồng ý mục đầu tiên để mở lượt xem.', 'dongY'], 'thu-lai': ['Anh/chị bấm lại lần nữa.'], email: ['Chưa gửi được email mã. Thử lại sau ít phút.'], 'qua-nhieu': ['Mạng này đã mở nhiều lượt. Anh/chị thử lại sau 1 giờ hoặc nhắn Zalo ' + ZALO + '.'] };
    var loi = function (k) { var l = LOI[k] || ['Chưa mở được lượt xem. Anh/chị thử lại hoặc nhắn Zalo ' + ZALO + '.']; er.textContent = l[0]; if (l[1]) f[l[1]].focus(); };
    f.onsubmit = function (e) {
      e.preventDefault(); er.textContent = '';
      var d = { ten: f.ten.value.trim(), zalo: f.zalo.value.trim(), vai: f.vai.value, khuVuc: f.kv.value, dongY: f.dongY.checked, lienHe: f.lienHe.checked, website: f.website.value, t: Date.now() - luc, trang: ten, duong: location.pathname };
      if (d.ten.length < 2) return loi('ten');
      if (d.zalo.replace(/\D/g, '').length < 9) return loi('zalo');
      if (!d.vai && d.zalo.replace(/\D/g, '').slice(-9) !== '978618149') return loi('vai');
      if (!d.dongY) return loi('dong-y');
      nut.disabled = true; nut.textContent = 'Đang mở…';
      goi('vao', d).then(function (r) {
        if (r.ok) {
          try {
            localStorage.setItem('cong_ho_so', JSON.stringify({ ten: d.ten, zalo: d.zalo, vai: d.vai, kv: d.khuVuc }));
            var c = JSON.parse(localStorage.getItem('lead_consent_v1') || 'null');
            if (!c || f['do'].checked) localStorage.setItem('lead_consent_v1', JSON.stringify({ analytics: f['do'].checked, marketing: !!(c && c.marketing), ts: Date.now() }));
          } catch (e2) {}
          batDau(true); return;
        }
        if (r.error === 'chu') { nhapMa(nen(D.getElementById('cong')), r.phieu, function () { location.reload(); }); return; }
        if (r.error === 'da-dung') { var w2 = nen(D.getElementById('cong')); manHet(w2, 'gio', 'Số Zalo này đã mở đủ lượt hôm nay'); return; }
        nut.disabled = false; nut.textContent = 'Mở lượt xem'; loi(r.error);
      }).catch(function () { nut.disabled = false; nut.textContent = 'Mở lượt xem'; loi(''); });
    };
  }

  /* ---------- mã miễn giới hạn cho máy của Tú ---------- */
  function nhapMa(w, phieu, xong) {
    w.appendChild(E('h1', '', 'Nhập mã vừa gửi vào email của Tú'));
    var f = E('form'), i = E('input'), n = E('p', 'cg-e'), b = E('button', 'cg-b', 'Miễn giới hạn máy này'); f.noValidate = true;
    i.type = 'text'; i.inputMode = 'numeric'; i.autocomplete = 'one-time-code'; i.maxLength = 6; i.setAttribute('aria-label', 'Mã 6 số'); n.setAttribute('role', 'alert');
    var gui = function () {
      b.disabled = true; goi('chu-ma', { phieu: phieu, ma: i.value }).then(function (d) {
        if (d.ok) return xong(); b.disabled = false; i.value = ''; i.focus();
        n.textContent = d.error === 'ma-sai' ? 'Mã chưa đúng.' : 'Mã đã hết hạn hoặc nhập sai nhiều lần. Tải lại trang để lấy mã mới.';
      }).catch(function () { b.disabled = false; n.textContent = 'Mạng đang lỗi, thử lại.'; });
    };
    i.oninput = function () { if (/^\d{6}$/.test(i.value) && !b.disabled) gui(); }; f.onsubmit = function (e) { e.preventDefault(); if (!b.disabled) gui(); };
    var o = E('div', 'cg-f'); o.appendChild(i); f.appendChild(o); f.appendChild(n); f.appendChild(b); w.appendChild(f); i.focus();
  }

  /* ---------- hai trang phụ: /xem-them/ và /may-cua-toi/ ---------- */
  function trangPhu() {
    var w = nen(D.getElementById('cong')), p = new URLSearchParams(location.hash.slice(1)), n = E('p', 'cg-n'); n.setAttribute('role', 'status');
    var nut = function (t, f) { var b = E('button', 'cg-b', t); b.type = 'button'; b.onclick = function () { b.disabled = true; n.textContent = ''; f(b).catch(function () { n.textContent = 'Mạng đang lỗi, thử lại.'; }).then(function () { b.disabled = false; }); }; w.appendChild(b); return b; };
    var link = function (t, h) { var a = E('a', 'cg-b phu', t); a.href = h; w.appendChild(a); };
    if (cua === 'xem-them') {
      w.appendChild(E('h1', '', 'Xem thêm Maps và 3D trong 24 giờ')); w.appendChild(E('p', '', 'Link này dùng cho máy đang mở. Trang dùng cookie cần thiết để giữ lượt xem của anh/chị.'));
      if (p.get('v')) setTimeout(function () { b.click(); }, 0);
      if (!p.get('v')) { n.textContent = 'Link chưa đủ. Anh/chị mở lại đúng link Tú gửi.'; w.appendChild(n); return; }
      var b = nut('Bắt đầu xem', function () { return goi('mo', { v: p.get('v') }).then(function (d) {
        if (d.ok) { b.remove(); history.replaceState(null, '', location.pathname); n.textContent = 'Đã mở. Anh/chị xem trong 24 giờ, tối đa 20 dự án.'; link('Tìm nhà và sa bàn 3D', '/tim-nha/'); link('Maps quy hoạch, metro', '/assets/tools/ban-do-du-an-hcm/'); }
        else n.textContent = d.error === 'qua-may' ? 'Link đã dùng trên đủ 3 máy. Anh/chị nhắn Tú để lấy link mới.' : 'Link đã hết hạn. Anh/chị nhắn Zalo ' + ZALO + ' để lấy link mới.';
      }); });
    } else {
      w.appendChild(E('h1', '', 'Miễn giới hạn cho máy của Tú'));
      if (p.get('k')) {
        w.appendChild(E('p', '', 'Bấm nút dưới đây trên máy và trình duyệt anh muốn miễn giới hạn.'));
        var c = nut('Miễn giới hạn máy này', function () { return goi('chu', { k: p.get('k') }).then(function (d) { if (d.ok) { c.remove(); history.replaceState(null, '', location.pathname); n.textContent = 'Xong. Máy này xem Maps và 3D không giới hạn.'; link('Mở Maps', '/assets/tools/ban-do-du-an-hcm/'); } else n.textContent = 'Link đã hết hạn. Anh mở lại trang này và lấy mã mới.'; }); }); c.click();
      } else {
        w.appendChild(E('p', '', 'Bấm nút, lấy mã 6 số trong email rồi nhập vào đây. Mỗi máy làm một lần.'));
        goi('chu-ip').then(function (d) { if (d.ok) { w.querySelectorAll('button,p').forEach(function (x) { if (x !== n) x.remove(); }); n.textContent = 'Xong. Máy này xem Maps và 3D không giới hạn, kể cả khi đổi mạng.'; link('Mở Maps', '/assets/tools/ban-do-du-an-hcm/'); } }).catch(function () {});
        nut('Gửi mã vào email của tôi', function () { return goi('chu-gui').then(function (d) { if (d.ok) { var w3 = nen(D.getElementById('cong')); nhapMa(w3, d.phieu, function () { var w4 = nen(D.getElementById('cong')); w4.appendChild(E('h1', '', 'Xong. Máy này xem không giới hạn')); w = w4; link('Mở Maps', '/assets/tools/ban-do-du-an-hcm/'); link('Mở Tìm nhà', '/tim-nha/'); }); return; } n.textContent = d.error === 'qua-nhieu' ? 'Đã gửi nhiều lần. Thử lại sau 1 giờ.' : 'Chưa gửi được email.'; }); });
      }
    }
    w.appendChild(n);
  }
  san(function () { if (cua === 'trang') batDau(false); else trangPhu(); });
})();
