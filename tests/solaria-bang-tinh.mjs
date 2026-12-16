// Kiểm bảng tính Solaria Rise khớp từng đồng với bản tính mẫu của chủ đầu tư ngày 15/12/2026.
import { createRequire } from 'node:module';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import assert from 'node:assert/strict';
const goc = new URL('../assets/tools/solaria-rise-bang-tinh/', import.meta.url), tmp = path.join(os.tmpdir(), 'solaria-' + process.pid + '.cjs');
fs.copyFileSync(new URL('tinh.js', goc), tmp); const S = createRequire(import.meta.url)(tmp); fs.unlinkSync(tmp);
const D = JSON.parse(fs.readFileSync(new URL('sr.json', goc))), P = D.chinhSach, o = { ky: '2026-12-15', khongBaoLanh: true, club: 0.015 };
const pt = Object.fromEntries(P.pttt.map((p) => [p.id, p])), can = Object.fromEntries(D.canMau.map((c) => [c.ma, c]));
const T = { 'SRB-003.07': { nhanh: 1456500932, chuan: 1557755039, gian: 1747931042, bs01: 1557755039, bs02: 1747931042 }, 'SRB-014.05': { nhanh: 2915105437, chuan: 3117759264, gian: 3501038531, bs01: 3117759264, bs02: 3501038531 } };
const L = {};
for (const ma in T) { const c = can[ma]; assert.ok(Math.abs(S.gia2TuGia1(c.gia1, P) - c.gia2) < 100);
  for (const id in T[ma]) { const p = pt[id], g = S.tinhGia(p.gia === 2 ? c.gia2 : c.gia1, c.loai, p, P, o), l = S.lich(g, p, o.ky);
    assert.equal(g.T, T[ma][id], ma + id); assert.equal(l.tong, g.T); assert.equal(p.dot.reduce((s, d) => s + d.pt, 0), 100); L[ma + id] = l; } }
const so = (k) => L[k].rows.map((r) => r.so);
assert.deepEqual(so('SRB-003.07nhanh'), [71524000, 71524000, 143049000, 1098877932, 71526000]);
assert.deepEqual(so('SRB-003.07chuan'), [76496000, 76496000, 76496000, 45898000, 45898000, 45898000, 45898000, 45898000, 1022276039, 76501000]);
assert.deepEqual(so('SRB-003.07gian').slice(-3), [85835000, 803736042, 85845000]);
assert.deepEqual(so('SRB-014.05bs01'), [153104000, 153104000, 306208000, 361882264, 1990355000, 153106000]);
assert.deepEqual(so('SRB-014.05bs02').slice(-3), [62518531, 2235038000, 171929000]);
// Dòng tiền vay: 20 năm, 7% trong 24 tháng, 12% sau ưu đãi, ngân hàng 11% trong kỳ ưu đãi
for (const [k, tu, v] of [['SRB-003.07bs01', '2027-09', [1070960000, 1311926000, 85676800, 6247267, 15395050, 5280428]], ['SRB-003.07bs02', '2028-09', [1201708000, 1472092300, 96136640, 7009963, 17274553, 5925088]], ['SRB-014.05bs01', '2027-09', [2143461000, 2625739725, 171476880, 12503523, 30812252, 10568454]]]) {
  const r = S.vay(L[k].nh, P, { tuThang: tu, nam: 20, laiSau: 12, laiNH: 11 });
  [r.L, r.tongLai, r.cdt, r.nam[0].bq, r.nam[2].bq, r.nam[19].bq].forEach((x, i) => assert.ok(Math.abs(x - v[i]) <= 1, k + ' ' + i + ' ' + x + ' ' + v[i]));
  assert.equal(r.nam[1].lai, r.nam[0].lai); assert.ok(r.nam[19].duCuoi < 1);
}
console.log('✓ Bảng tính Solaria Rise khớp bản tính mẫu 15/12/2026: 2 căn × 5 phương thức, lịch từng đợt và dòng tiền vay');
