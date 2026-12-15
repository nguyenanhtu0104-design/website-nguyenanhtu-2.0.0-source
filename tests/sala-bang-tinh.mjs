// Kiểm lõi tính Sarene · Savila: giá tròn tính tay được và mọi lịch thanh toán cộng đủ tổng phải trả.
import { createRequire } from 'node:module';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import assert from 'node:assert/strict';
const tmp = path.join(os.tmpdir(), 'sala-tinh-' + process.pid + '.cjs');
fs.copyFileSync(new URL('../assets/tools/sala-bang-tinh/tinh.js', import.meta.url), tmp);
const S = createRequire(import.meta.url)(tmp); fs.unlinkSync(tmp);
// Giá niêm yết 11,2 tỷ (gồm VAT, KPBT) → chưa VAT 10 tỷ; chiết khấu 4% → 9,6 tỷ + VAT 960 triệu + KPBT 192 triệu
const g = S.tinhGia(11.2e9, 'gom', 0.04);
assert.deepEqual([g.P0, g.C, g.P, g.V, g.K, g.T], [1e10, 4e8, 9.6e9, 9.6e8, 1.92e8, 10.752e9]);
const l = S.lich(g, S.PT[1], '2026-12-15');
assert.deepEqual(l.rows.map((r) => r.so), [5e8, 2.668e9, 4.224e9, 2.64e9, 1.92e8, 5.28e8]);
assert.equal(l.tong, g.T);
for (const pt of S.PT) {
  assert.ok(Math.abs(pt.dot.reduce((s, d) => s + d.pt, 0) - 1) < 1e-9);
  for (const gia of [9e9, 12345678901, 33333333333, 58.7e9]) for (const k of ['gom', 'chua']) for (const ck of [0, 0.005, 0.04]) {
    const x = S.tinhGia(gia, k, ck); assert.equal(S.lich(x, pt, '2026-12-31').tong, x.T); if (k === 'gom' && !ck) assert.equal(x.T, gia);
  }
}
assert.equal(S.congThang('2026-12-31', 2), '2027-02-28');
console.log('✓ Bảng tính Sarene · Savila đúng giá kiểm tay, mọi lịch cộng đủ 100%');
