// Khoá Maps và sa bàn 3D sau build (PROJECT_RULES §21).
// Trang thật và mọi file .json của công cụ chuyển sang dist/kho/ (functions/kho kiểm lượt rồi mới trả);
// ở địa chỉ cũ chỉ còn cửa vào có form. Thêm sa bàn mới tên "<du-an>-sa-ban" là tự được khoá.
import fs from 'node:fs';
import path from 'node:path';

const LA_KHOA = /^(.+-sa-ban|vung-.+|nam-mekong|casa-blanca|norton-park-3d|ban-do-du-an-hcm|ban-do-quy-hoach)$/;
export function khoaCongCu({ dist, version, esc }) {
  const goc = path.join(dist, 'assets/tools'), kho = path.join(dist, 'kho/assets/tools');
  const ghi = (f, s) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, s); };
  const js = `<script src="/assets/js/cong.js?v=${version}"></script>`;
  const chen = (h, f) => { const r = /<head[\s>]/i.test(h) ? h.replace(/<head(\s[^>]*)?>/i, `$&${js}`) : h.replace(/<meta charset[^>]*>/i, `$&${js}`); if (r === h) throw Error('Thiếu thẻ head: ' + f); return r; };
  const cua = (kieu, ten, dau) => `<!DOCTYPE html>\n<html lang="vi" data-cong="${kieu}" data-ten="${esc(ten)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">${dau}<meta name="theme-color" content="#12100d"><style>html,body{margin:0;background:#12100d;color:#f1ece0}</style>${js}</head><body><div id="cong" class="cg"></div><noscript><p style="padding:20px">Trang này cần JavaScript. Liên hệ Zalo 0978 618 149.</p></noscript></body></html>\n`;
  let trang = 0, tep = 0;
  const di = (dir) => {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const f = path.join(dir, e.name); if (e.isDirectory()) { di(f); continue; }
      const rel = path.relative(goc, f), muc = rel.split(path.sep)[0];
      if (e.name.endsWith('.json')) { const d = path.join(kho, rel); fs.mkdirSync(path.dirname(d), { recursive: true }); fs.renameSync(f, d); tep++; continue; }
      if (!e.name.endsWith('.html')) continue;
      const h = fs.readFileSync(f, 'utf8');
      if (h.length < 2500 && /location\.replace\(/.test(h)) continue;          // trang chuyển hướng
      const that = chen(h, rel);
      if (!LA_KHOA.test(muc)) { fs.writeFileSync(f, that); continue; }
      ghi(path.join(kho, rel + '.txt'), that);
      const tieuDe = (h.match(/<title>([^<]*)<\/title>/i) || [, 'Maps và 3D'])[1];
      const dau = (h.match(/<title>[^<]*<\/title>|<meta (?:name="(?:description|robots|twitter:[^"]+)"|property="og:[^"]+")[^>]*>|<link rel="canonical"[^>]*>/gi) || []).join('');
      const ten = muc === 'ban-do-du-an-hcm' ? 'Maps' : muc === 'ban-do-quy-hoach' ? 'bản đồ quy hoạch' : 'sa bàn 3D ' + tieuDe.split(/ [·|–] /)[0].replace(/&amp;/g, '&');
      ghi(f, cua('trang', ten, dau)); trang++;
    }
  };
  di(goc);
  const khongTim = '<meta name="robots" content="noindex, nofollow">';
  ghi(path.join(dist, 'xem-them/index.html'), cua('xem-them', '', '<title>Xem thêm Maps và 3D | Nguyễn Anh Tú</title>' + khongTim));
  ghi(path.join(dist, 'may-cua-toi/index.html'), cua('may-cua-toi', '', '<title>Miễn giới hạn | Nguyễn Anh Tú</title>' + khongTim));
  // Bộ chọn căn trong bài dự án đọc thẳng /kho/
  const pr = path.join(dist, 'assets/js/project-route.js'), a = fs.readFileSync(pr, 'utf8'), b = a.replace("fetch('/assets/tools/'+picker.dataset.stock", "fetch('/kho/assets/tools/'+picker.dataset.stock");
  if (a === b) throw Error('project-route.js đổi cách đọc danh sách căn, cần sửa scripts/khoa.mjs');
  fs.writeFileSync(pr, b);
  const sot = []; const tim = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const f = path.join(d, e.name); e.isDirectory() ? tim(f) : e.name.endsWith('.json') && sot.push(f); } }; tim(goc);
  if (sot.length || trang < 40) throw Error(`Khoá chưa đủ: sót ${sot.length} file dữ liệu, ${trang} trang`);
  console.log(`✓ Đã khoá ${trang} trang Maps/3D và ${tep} file dữ liệu`);
}
