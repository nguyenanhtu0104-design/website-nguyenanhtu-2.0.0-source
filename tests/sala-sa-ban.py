#!/usr/bin/env python3
"""Kiểm thử sa bàn Sarene, Savila (chưa có bảng giá): mọi căn tìm được theo mã, có layout, có trong khối;
   thẻ căn ghi "Liên hệ", không có nhãn trống/đã bán; nút bảng tính mang đúng mã và loại căn; chọn căn rồi chat Zalo.
   Chạy: node scripts/build.mjs && python3 tests/sala-sa-ban.py [thư mục lưu ảnh chụp]"""
import sys, os, json, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist'); ANH = sys.argv[1] if len(sys.argv) > 1 else None
class May(http.server.SimpleHTTPRequestHandler):
    def do_POST(self): self.rfile.read(int(self.headers.get('content-length') or 0)); b = b'{"ok":true,"stored":true,"id":"T"}'; self.send_response(200); self.send_header('content-length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(May, directory=DIST)); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d' % srv.server_address[1]; loi = []
def check(c, m):
    print(('  ✓ ' if c else '  ✗ ') + m)
    if not c: loi.append(m)
DUNG = "(()=>{const b=window.__blanca; Object.assign(b.C,b.T)})()"
with sync_playwright() as p:
    br = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'])
    for da, so, ma, loai, tt in (('sarene', 420, 'A-15-06', '1PN', '67,78'), ('savila', 56, 'B-08-04', 'P1B', '290,02')):
        for nhan, vp, mob in (('may-tinh', {'width': 1366, 'height': 900}, False), ('dien-thoai', {'width': 390, 'height': 844}, True)):
            print(f'\n== {da} · {nhan} ==')
            ctx = br.new_context(viewport=vp, is_mobile=mob, has_touch=mob); ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=BASE)
            ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(BASE) else r.abort()); ctx.route('https://zalo.me/**', lambda r: r.fulfill(status=200, content_type='text/html', body='Zalo'))
            pg = ctx.new_page(); errs = []; hong = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('response', lambda r: hong.append(r.url) if r.status == 404 and '/api/' not in r.url else None)
            pg.goto(f'{BASE}/assets/tools/{da}-sa-ban/index.html'); pg.wait_for_function('window.__blanca && __blanca.CAN && __blanca.CAN() && __blanca.MB()', timeout=60000); pg.wait_for_timeout(1500); pg.evaluate(DUNG); pg.wait_for_timeout(800)
            J = pg.evaluate; chup = lambda t: ANH and pg.screenshot(path=f'{ANH}/{da}-{nhan}-{t}.png')
            chup('1-toan-canh')
            r = J("""(()=>{const b=__blanca,o={n:0,tim:[],lay:[],vt:[],gia:0};for(const k of b.CAN().can){o.n++;const c=b.timCan(k.ma);if(!c){o.tim.push(k.ma);continue}
              const l=b.layoutCua(c);if(!l||!l.dung)o.lay.push(k.ma);if(c.mbIdx<0)o.vt.push(k.ma);if(k.gia||k.tinhTrang)o.gia++}return o})()""")
            check(r['n'] == so and not r['tim'] and not r['vt'], f"{r['n']} căn, mọi mã tìm được và có vị trí trên mặt bằng")
            check(not r['lay'], f"mọi căn có layout đúng loại {r['lay'][:3]}"); check(r['gia'] == 0, 'không căn nào gắn giá hoặc tình trạng')
            J("__blanca.moCan('%s')" % ma); pg.wait_for_timeout(900); J(DUNG); pg.wait_for_timeout(1500); chup('2-the-can')
            t = pg.locator('#theCan').inner_text(); check(ma in t and 'Liên hệ' in t and tt in t, f'{ma}: thẻ căn ghi Liên hệ, thông thủy {tt} m²')
            check(not any(x in t for x in ('Còn trống', 'Đã bán', 'Đã cọc')), 'thẻ căn không gắn tình trạng')
            check(J("(()=>{const i=document.querySelector('#theCan figure.lay img');return i.complete&&i.naturalWidth>0})()"), 'ảnh layout tải được')
            href = J("(document.querySelector('#theCan a[href*=\"sala-bang-tinh\"]')||{}).href||''"); check(f'da={da}' in href and f'can={ma}' in href and f'loai={loai}' in href, 'nút bảng tính mang đúng dự án, mã, loại căn')
            J("document.querySelector('#theCan a[href*=\"sala-bang-tinh\"]').scrollIntoView({block:'center'})"); pg.wait_for_timeout(400); chup('3-nut-bang-tinh')
            check(J("document.querySelector('#pane').scrollWidth<=document.querySelector('#pane').clientWidth+1"), 'thẻ căn không tràn ngang')
            pops = []; ctx.on('page', lambda n: pops.append(n)); J("document.querySelector('#theCan [data-chon]').click()"); pg.wait_for_timeout(400)
            J("document.querySelector('#flow [data-chat]').click()"); pg.wait_for_timeout(1500)
            check(len(pops) == 1 and pops[0].url.startswith('https://zalo.me/') and ma in J('navigator.clipboard.readText()'), 'chọn căn rồi chat: mở Zalo, sao chép đúng mã căn')
            check(not errs, f'không lỗi JS {errs[:2]}'); check(not hong, f'không tệp hỏng {hong[:3]}')
            p2 = ctx.new_page(); p2.goto(href); p2.wait_for_timeout(1200)
            check(p2.evaluate("document.getElementById('ma').value+'|'+document.getElementById('loai').value") == f'{ma}|{loai}', 'bảng tính nhận đúng mã và loại căn')
            ctx.close()
    br.close()
srv.shutdown(); print('\n' + ('TẤT CẢ ĐẠT' if not loi else f'{len(loi)} LỖI: ' + ' | '.join(loi))); sys.exit(1 if loi else 0)
