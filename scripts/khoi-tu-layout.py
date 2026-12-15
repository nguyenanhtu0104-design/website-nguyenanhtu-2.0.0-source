#!/usr/bin/env python3
"""Dựng khối toà nhà từ đường nét layout căn hộ trên mặt bằng tầng (PROJECT_RULES §17.2 bước 15).

Đọc `mat-bang.json` của một sa bàn dự án (ảnh mặt bằng từng nhóm tầng, đường bao từng căn), rồi:
  1. gộp căn hộ + hành lang + lõi thang thành mảng sàn, bỏ khe thông tầng (giếng trời, khe kỹ thuật);
  2. nắn mảng sàn theo chính các đường tường trên bản vẽ, nên cạnh khối thẳng và trùng nét tường;
  3. lược khấc nhỏ hơn --khac mét, gộp các nhóm tầng có đường bao gần như nhau;
  4. ghi `bao[]` vào phân khu: {ten, tu, den, dinh: [[x, y], ...]} theo toạ độ sa bàn. showroom.js dựng thẳng khối từ đó.

Dùng:
  python3 scripts/khoi-tu-layout.py assets/tools/global-city-sa-ban mgv --xem /tmp/mgv.png        (chỉ xem)
  python3 scripts/khoi-tu-layout.py assets/tools/global-city-sa-ban mgv --ghi --den-cuoi 25 --ten "..."
Cần: opencv-python, numpy, pillow.
"""
import argparse, json, math, pathlib, re
import cv2, numpy as np
from PIL import Image


def uv(f, u, v):
    """(u, v) trên ảnh -> toạ độ sa bàn; cùng công thức uvSaBan trong showroom.js."""
    lx, ly = (u - .5) * f['rong'], (.5 - v) * f['cao']; c, s = math.cos(math.radians(f['xoay'])), math.sin(math.radians(f['xoay']))
    return [f['tam'][0] + c * lx - s * ly, f['tam'][1] - (s * lx + c * ly)]


def mang_san(anh, can, khe, m_px):
    """Mảng sàn (0/1): phần có nét vẽ của ảnh cộng đường bao căn, trừ khe thông tầng tô màu `khe` (R, G, B)."""
    a = np.array(anh); m = (a[:, :, 3] > 128).astype(np.uint8)
    for p in can: cv2.fillPoly(m, [np.array(p, np.int32)], 1)
    if khe is not None:
        # xoá nét mảnh (dấu X của khe) rồi so màu nền; chỉ nhận mảng chữ nhật, rồi kéo dài ra mép ngoài qua lan can, dầm mảnh
        nen = cv2.morphologyEx(a[:, :, :3], cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); nen = cv2.medianBlur(nen, 5).astype(int)
        k = ((np.abs(nen - np.array(khe)).max(2) <= 6) & (nen[:, :, 0] - nen[:, :, 2] >= 9) & (a[:, :, 3] > 128)).astype(np.uint8)
        k = cv2.morphologyEx(cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8))
        ngoai = 1 - m; H, W = m.shape; xa = int(2.6 / m_px)
        for x, y, w, h, dt in cv2.connectedComponentsWithStats(k)[2][1:]:
            if dt * m_px ** 2 < 8 or dt < .6 * w * h: continue
            x0, y0, x1, y1 = x - 2, y - 2, x + w + 2, y + h + 2; gx, gy = x + w // 2, y + h // 2
            if w > h:
                if ngoai[gy, max(0, x0 - xa):x0].any() or x0 - xa < 0: x0 = max(0, x0 - xa)
                if ngoai[gy, x1:x1 + xa].any() or x1 + xa > W: x1 += xa
            else:
                if ngoai[max(0, y0 - xa):y0, gx].any() or y0 - xa < 0: y0 = max(0, y0 - xa)
                if ngoai[y1:y1 + xa, gx].any() or y1 + xa > H: y1 += xa
            m[max(0, y0):y1, max(0, x0):x1] = 0
    return m


def duong_tuong(toi, truc, dai, gop):
    """Vị trí các đường tường dài hơn `dai` px theo cột (truc=1) hoặc hàng (truc=0)."""
    ker = np.ones((dai, 1) if truc else (1, dai), np.uint8)
    s = cv2.morphologyEx(toi, cv2.MORPH_OPEN, ker).sum(0 if truc else 1)
    idx = np.where(s >= dai)[0]; ra = []
    for i in idx:
        if ra and i - ra[-1][-1] <= gop: ra[-1].append(i)
        else: ra.append([i])
    return [float(np.average(g, weights=s[g])) for g in ra]


def nan_truc(m, toi, m_px, khac):
    """Nắn mảng sàn thành đa giác vuông góc theo lưới đường tường."""
    H, W = m.shape
    ys, xs = np.where(m); bx, by = [xs.min(), xs.max() + 1], [ys.min(), ys.max() + 1]
    luoi = []
    for truc, b in ((1, bx), (0, by)):
        d = sorted([*duong_tuong(toi, truc, int(2.2 / m_px), 4), *map(float, b)]); g = []
        for v in d:                                  # gộp hai đường sát nhau (hai mặt một bức tường)
            if g and v - g[-1] < .45 / m_px: g[-1] = b[0] if g[-1] == b[0] else v if v == b[1] else (g[-1] + v) / 2
            else: g.append(v)
        luoi.append([int(round(v)) for v in g])
    r = np.zeros_like(m); gx, gy = luoi
    for y0, y1 in zip(gy, gy[1:]):
        for x0, x1 in zip(gx, gx[1:]):
            o = m[y0:y1, x0:x1]
            if o.size and o.mean() > .5: r[y0:y1, x0:x1] = 1
    k = np.ones((int(khac / m_px) | 1,) * 2, np.uint8)
    p = k.shape[0] + 2; r = cv2.copyMakeBorder(r, p, p, p, p, cv2.BORDER_CONSTANT, value=0)
    r = cv2.morphologyEx(cv2.morphologyEx(r, cv2.MORPH_CLOSE, k), cv2.MORPH_OPEN, k)[p:-p, p:-p]
    return r


def da_giac(r, nho):
    """Đa giác ngoài của mảng (đỉnh trên mép điểm ảnh, không lệch nửa điểm)."""
    R = cv2.resize(r, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST); ra = []
    for c in cv2.findContours(R, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) / 4 < nho: continue
        q = cv2.approxPolyDP(c, 1.2, True)[:, 0].astype(float) / 2
        for k in (0, 1):                                        # gióng thẳng các cạnh lệch nhau vài điểm ảnh
            v = sorted(set(q[:, k])); g = [[v[0]]]
            for t in v[1:]: g[-1].append(t) if t - g[-1][0] <= 4 else g.append([t])
            d = {t: round(sum(x) / len(x), 1) for x in g for t in x}; q[:, k] = [d[t] for t in q[:, k]]
        q = [p for i, p in enumerate(q.tolist()) if p != q.tolist()[i - 1]]
        ra.append([p for i, p in enumerate(q) if abs((p[0] - q[i - 1][0]) * (q[(i + 1) % len(q)][1] - p[1]) - (p[1] - q[i - 1][1]) * (q[(i + 1) % len(q)][0] - p[0])) > .01])
    return ra


def o_den(r, can, m_px):
    """Mảng ô đèn từng căn: phần sàn gần căn đó nhất, nhô khỏi mép khối 0,25 m để thấy trên mặt đứng."""
    kc = []
    for p in can:
        z = np.ones(r.shape, np.uint8); cv2.fillPoly(z, [np.array(p, np.int32)], 0); kc.append(cv2.distanceTransform(z, cv2.DIST_L2, 5))
    kc = np.array(kc); gan = kc.argmin(0); ra = []
    for i in range(len(can)):
        o = ((gan == i) & (kc[i] < 2.2 / m_px) & (r > 0)).astype(np.uint8)
        o = cv2.morphologyEx(o, cv2.MORPH_OPEN, np.ones((int(.8 / m_px),) * 2, np.uint8)); p = int(1 + .5 / m_px)
        o = cv2.dilate(cv2.copyMakeBorder(o, p, p, p, p, cv2.BORDER_CONSTANT, value=0), np.ones((2 * max(2, round(.25 / m_px)) + 1,) * 2, np.uint8))
        cs = cv2.findContours(o, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
        ra.append((cv2.approxPolyDP(max(cs, key=cv2.contourArea), 1.5, True)[:, 0] - p).tolist() if cs else None)
    return ra


def iou(a, b): return (a & b).sum() / max(1, (a | b).sum())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('thu_muc'); ap.add_argument('khu')
    ap.add_argument('--tu', type=int, default=1, help='bỏ qua mặt bằng dưới tầng này (khối đế giữ theo hop)')
    ap.add_argument('--den-cuoi', type=int, help='tầng cao nhất của toà khi layout công bố dừng sớm hơn')
    ap.add_argument('--khac', type=float, default=.9, help='lược khấc nhỏ hơn (m)')
    ap.add_argument('--khe', default='', help='màu khe thông tầng R,G,B')
    ap.add_argument('--giong', type=float, default=1.6, help='gộp hai nhóm tầng khi không có chỗ nào khác nhau rộng hơn (m)')
    ap.add_argument('--ten', default='', help='tên khối; {toa} = tên toà, {den} = tầng cao nhất')
    ap.add_argument('--toa', default='', help='tên theo phần đầu mã toà, vd "CT8=Spark (CT8),CT9=Glow (CT9)"')
    ap.add_argument('--xem'); ap.add_argument('--ghi', action='store_true')
    a = ap.parse_args()
    tm = pathlib.Path(a.thu_muc); f = tm / 'mat-bang.json'; J = json.loads(f.read_text('utf8')); M = J[a.khu]
    K = json.loads((tm / 'chan-thap.json').read_text('utf8'))['khoi'].get(a.khu)
    cao = json.loads(re.search(r'window\.SB_DA = (\{.*?\});</script>', (tm / 'index.html').read_text('utf8'), re.S)[1])
    so = lambda t: cao.get('tangCao', {}).get(t) or (int(t) if 'tangCao' in cao and t.isdigit() else cao['tang'].index(t) + 1)   # như tangSo trong showroom.js
    khe = tuple(map(int, a.khe.split(','))) if a.khe else None
    nhom, hinh = [], []; ten_toa = dict(x.split('=') for x in a.toa.split(',') if x)
    for mb in M['mb']:
        tang = sorted(map(so, mb['tang']))
        if tang[0] < a.tu: continue
        khung = mb.get('khung') or K; im = Image.open(tm / mb['anh'].split('?')[0]).convert('RGBA')
        W, H = mb.get('rong') or M['rong'], mb.get('cao') or M['cao']; im = im if im.size == (W, H) else im.resize((W, H))
        m_px = khung['rong'] / W; m = mang_san(im, [c['poly'] for c in mb['can']], khe, m_px)
        g = np.array(im); toi = ((g[:, :, :3].max(2) < 110) & (g[:, :, 3] > 128)).astype(np.uint8)
        n, nhan = cv2.connectedComponents(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))); r = np.zeros_like(m)
        for i in range(1, n):                                   # mỗi toà, cánh rời nắn theo lưới tường riêng
            o = (nhan == i).astype(np.uint8)
            if o.sum() * m_px ** 2 < 60: continue
            vung = cv2.dilate(o, np.ones((9, 9), np.uint8)); r |= nan_truc(o & m, toi & vung, m_px, a.khac)
        dt = r.sum() * m_px ** 2
        for c, d in zip(mb['can'], o_den(r, [c['poly'] for c in mb['can']], m_px)):
            if d and len(d) > 2: c['den'] = d
        print(f"{mb['ten']:34} sàn {m.sum() * m_px ** 2:6.0f} m² → khối {dt:6.0f} m², trùng {iou(m, r):.3f}")
        cu = nhom[-1] if nhom else None
        if cu and cu['khung'] == khung and cu['r'].shape == r.shape:    # chỗ hai bản vẽ lệch nhau vài chục cm lấy theo nhóm dưới, chỉ giữ thay đổi thật
            that = cv2.morphologyEx(cu['r'] ^ r, cv2.MORPH_OPEN, np.ones((int(a.giong / m_px),) * 2, np.uint8))
            that = cv2.dilate(that, np.ones((int(1 / m_px) | 1,) * 2, np.uint8)); r = np.where(that > 0, r, cu['r'])
            kk = np.ones((int(a.khac / m_px) | 1,) * 2, np.uint8); r = cv2.morphologyEx(cv2.morphologyEx(r, cv2.MORPH_CLOSE, kk), cv2.MORPH_OPEN, kk) if that.any() else r
        if cu and cu['khung'] == khung and not cv2.morphologyEx(cu['r'] ^ r, cv2.MORPH_OPEN, np.ones((int(a.giong / m_px),) * 2, np.uint8)).any(): cu['den'] = tang[-1]; cu['ten'] += ' + ' + mb['ten']
        else: nhom.append({'tu': tang[0], 'den': tang[-1], 'r': r, 'khung': khung, 'WH': (W, H), 'm_px': m_px, 'ten': mb['ten'], 'im': im, 'can': mb['can']})
    for x, y in zip(nhom, nhom[1:]): x['den'] = y['tu'] - 1     # tầng không có bản vẽ theo bản vẽ liền dưới
    if a.den_cuoi: nhom[-1]['den'] = a.den_cuoi
    bao = []
    for n in nhom:
        ds = da_giac(n['r'], 60 / n['m_px'] ** 2); W, H = n['WH']
        print(f"  tầng {n['tu']}–{n['den']}: {len(ds)} khối, {[len(d) for d in ds]} đỉnh ({n['ten']})")
        for d in ds:
            trong = {c['toa'] for c in n['can'] if cv2.pointPolygonTest(np.array(d, np.float32), tuple(map(float, np.mean(c['poly'], 0))), False) >= 0}
            toa = ', '.join(sorted({next((t for m, t in ten_toa.items() if x.startswith(m)), x) for x in trong}))
            bao.append({'ten': a.ten.replace('{den}', str(a.den_cuoi or n['den'])).replace('{toa}', toa), 'tu': n['tu'], 'den': n['den'], 'dinh': [[round(v, 2) for v in uv(n['khung'], x / W, y / H)] for x, y in d]})
        v = np.array(Image.alpha_composite(Image.new('RGBA', n['im'].size, 'white'), n['im']).convert('RGB'))[:, :, ::-1].copy()
        for d in ds: cv2.polylines(v, [np.round(np.array(d)).astype(np.int32)], True, (0, 0, 230), 3)
        hinh.append(v)
    if a.xem: cv2.imwrite(a.xem, np.hstack(hinh)) if len({h.shape for h in hinh}) == 1 else [cv2.imwrite(a.xem.replace('.png', f'-{i}.png'), h) for i, h in enumerate(hinh)]
    if a.ghi:
        M['bao'] = bao; M['hop'] = [h for h in M.get('hop', []) if h[5] < a.tu]     # hộp tháp cũ thay bằng khối theo đường bao, khối đế giữ
        f.write_text(json.dumps(J, ensure_ascii=False, separators=(',', ':')), 'utf8'); print('Đã ghi', f, len(bao), 'khối')


if __name__ == '__main__': main()
