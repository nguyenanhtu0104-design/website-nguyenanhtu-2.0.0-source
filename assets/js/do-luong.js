/*! Đo lường truy cập – nguyenanhtu.vn (PostHog)
 * Ghi: lượt xem trang, nguồn khách (Google, Facebook, YouTube, Zalo...), lượt bấm Gọi, bấm Zalo, gửi form Nhận tài liệu.
 * Chưa đồng ý cookie: chạy chế độ không lưu gì trên máy khách (persistence "memory"), không ghi lại màn hình,
 * không tự bắt mọi cú bấm, không gửi tên, số điện thoại hay email.
 * Khách bấm đồng ý cookie phân tích (lead.js, khóa lead_consent_v1): chuyển sang lưu ẩn danh để nối các lượt xem trong một phiên.
 * Cấu hình: site.config.json > doLuong (build chèn <meta name="do-luong">). Không có khóa thì không nạp gì.
 */
(function () {
  'use strict';
  var meta = document.querySelector('meta[name="do-luong"]');
  if (!meta) return;
  var key = meta.getAttribute('data-key') || '';
  var host = meta.getAttribute('data-host') || 'https://us.i.posthog.com';
  if (!/^phc_[A-Za-z0-9]+$/.test(key) || !/^https:\/\/[a-z0-9.-]+\.posthog\.com$/.test(host)) return;

  function consented() {
    try { var c = JSON.parse(localStorage.getItem('lead_consent_v1')); return !!(c && c.analytics); } catch (e) { return false; }
  }
  function qs(name) {
    try { return new URLSearchParams(location.search).get(name) || ''; } catch (e) { return ''; }
  }
  // Nguồn khách: ưu tiên utm_source, sau đó tên miền trang giới thiệu
  function nguon() {
    var s = (qs('utm_source') || '').toLowerCase(), h = '';
    if (!s && document.referrer) { try { h = new URL(document.referrer).hostname.toLowerCase(); } catch (e) { h = ''; } }
    var v = s || h;
    if (!v) return 'truc-tiep';
    if (h && h === location.hostname) return 'noi-bo';
    if (/google\./.test(v) || v === 'google') return 'google';
    if (/facebook|fb\.com$|fb\.me$|^fb$/.test(v)) return 'facebook';
    if (/youtube\.com$|youtu\.be$|^youtube$/.test(v)) return 'youtube';
    if (/zalo/.test(v)) return 'zalo';
    if (/bing\.|coccoc\.|yahoo\.|duckduckgo\./.test(v)) return 'tim-kiem-khac';
    return 'khac';
  }

  // Trình nạp PostHog chính thức (rút gọn): tạo hàng đợi, nạp array.js từ máy chủ tài nguyên của PostHog
  !function (t, e) { var o, n, p, r; e.__SV || (window.posthog = e, e._i = [], e.init = function (i, s, a) { function g(t, e) { var o = e.split('.'); 2 == o.length && (t = t[o[0]], e = o[1]), t[e] = function () { t.push([e].concat(Array.prototype.slice.call(arguments, 0))); }; } (p = t.createElement('script')).type = 'text/javascript', p.crossOrigin = 'anonymous', p.async = !0, p.src = s.api_host.replace('.i.posthog.com', '-assets.i.posthog.com') + '/static/array.js', (r = t.getElementsByTagName('script')[0]).parentNode.insertBefore(p, r); var u = e; for (void 0 !== a ? u = e[a] = [] : a = 'posthog', u.people = u.people || [], u.toString = function (t) { var e = 'posthog'; return 'posthog' !== a && (e += '.' + a), t || (e += ' (stub)'), e; }, u.people.toString = function () { return u.toString(1) + '.people (stub)'; }, o = 'capture register register_once unregister set_config opt_out_capturing opt_in_capturing reset'.split(' '), n = 0; n < o.length; n++) g(u, o[n]); e._i.push([i, s, a]); }, e.__SV = 1); }(document, window.posthog || []);

  var src = nguon();
  window.posthog.init(key, {
    api_host: host,
    persistence: consented() ? 'localStorage+cookie' : 'memory',
    autocapture: false,
    capture_pageview: true,
    capture_pageleave: true,
    disable_session_recording: true,
    disable_surveys: true,
    person_profiles: 'identified_only'
  });
  window.posthog.register({ nguon: src, loai_trang: (document.querySelector('meta[name="lead-project"]') ? 'du-an' : 'khac') });

  // Khách đổi lựa chọn cookie (lead.js phát sự kiện này)
  document.addEventListener('lead:consent', function (ev) {
    var on = !!(ev.detail && ev.detail.analytics);
    window.posthog.set_config({ persistence: on ? 'localStorage+cookie' : 'memory' });
  });

  function viTri(el) {
    var z = el.closest('nav, header, footer, aside, .cta-bar, .aside-cta, .author-box, .pf-btn, [class*="author"]');
    if (!z) return 'than-bai';
    return (z.className && String(z.className).split(' ')[0]) || z.tagName.toLowerCase();
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var props = { trang: location.pathname, vi_tri: viTri(a), du_an: (document.querySelector('meta[name="lead-project"]') || {}).content || '' };
    if (/^tel:/i.test(href)) window.posthog.capture('bam_goi', props);
    else if (/zalo\.me/i.test(href)) window.posthog.capture('bam_zalo', props);
  }, true);

  // Form Nhận tài liệu gửi thành công (lead.js phát sự kiện này, chỉ kèm mã dự án và kênh nhận)
  document.addEventListener('lead:submitted', function (ev) {
    var d = ev.detail || {};
    window.posthog.capture('gui_form_nhan_tai_lieu', { trang: location.pathname, du_an: d.project || '', kenh: d.channel || '' });
  });
})();
