/* Đối chiếu công thức Imperia Sensa Park với phiếu tính giá của đại lý, căn A-16-07 (16/12/2026).
   Chạy: node tests/sensa-bang-tinh.mjs */
await import('../assets/tools/imperia-sensa-park-bang-tinh/tinh.js');
const S = globalThis.SENSA, u = S.RO.find(x => x.ma === 'A-16-07');
let loi = 0;
const bang = (ten, a, b) => { if (a !== b) { loi++; console.log('SAI', ten, a, '≠', b); } };
const o = tp => ({ gia: u.gia, n: u.n, tu2pn: true, tienPhong: tp, baoLanh: true, earlyBird: true, dongHanh: true });
const tien = i => S.lich(i, o(0)).rows.filter(x => x.tot).map(x => x.tot);
/* [tổng, các đợt có tiền] */
const mau = [
  [9332372486, [100000000, 865038520, 867867969, 458226622, 458226622, 458226622, 458226622, 458226622, 4582266222, 167840042, 38626517, 419600106]],
  [8590342827, [100000000, 865038520, 965038520, 6001072799, 176673729, 40834938, 441684322]],
  [8855353419, [100000000, 865038520, 965038520, 3853487091, 2412596300, 176673729, 40834938, 441684322]],
  [9678652995, [100000000, 865038520, 935887354, 6653240560, 475231469, 174023623, 40172412, 435059057]]
];
mau.forEach(([tong, dot], i) => {
  const L = S.lich(i, o(0));
  bang('PA' + (i + 1) + ' tổng', L.R.tong, tong);
  bang('PA' + (i + 1) + ' số đợt', tien(i).length, dot.length);
  tien(i).forEach((v, k) => { if (Math.abs(v - dot[k]) > 2) bang('PA' + (i + 1) + ' đợt ' + (k + 1), v, dot[k]); });
});
const v = S.lich(4, o(0.035));
bang('PA5 giá hợp đồng', v.R.A, 8524507408);
bang('PA5 VAT', v.R.V, 785780863);
bang('PA5 tổng', v.R.tong, 9480778419);
bang('PA5 ngân hàng HĐMB', v.raw[1].bank, 5120658549);
for (const x of S.RO) for (let i = 0; i < 5; i++) {
  const L = S.lich(i, { gia: x.gia, n: x.n, tu2pn: true, tienPhong: 0, baoLanh: true, earlyBird: true, dongHanh: true });
  bang(x.ma + ' PA' + (i + 1) + ' cộng đợt', L.total, L.R.tong);
  if (L.rows.some(y => y.own < 0 || y.bank < 0)) bang(x.ma + ' đợt âm', 1, 0);
}
console.log(loi ? loi + ' lỗi' : 'Sensa: khớp');
process.exit(loi ? 1 : 0);
