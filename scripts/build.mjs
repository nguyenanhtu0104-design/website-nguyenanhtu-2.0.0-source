#!/usr/bin/env node
/* Cẩm Nang BĐS 2.0 — build tĩnh, không cần thư viện ngoài (Node >= 18).
   node scripts/build.mjs            → kiểm tra + build ra dist/
   node scripts/build.mjs --check    → chỉ kiểm tra dữ liệu, không ghi file */
import fs from 'node:fs';
import {plates} from './project-plates.mjs';
import {buildTools} from './project-tools.mjs';
import {khoaCongCu} from './khoa.mjs';
import { projectSummary, profileCalculator } from './project-profiles.mjs';
import { buildThuThiem } from './build-thu-thiem.mjs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import crypto from 'node:crypto';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DIST = path.join(ROOT, 'dist');
const CHECK_ONLY = process.argv.includes('--check');
const rd = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');
const json = (p) => JSON.parse(rd(p));

const cfg = json('site.config.json');
const articles = json('data/articles.json');
const categories = json('data/categories.json');
const images = json('data/images.json');
const redirects = fs.existsSync(path.join(ROOT, 'data/redirects.json')) ? json('data/redirects.json') : [];
const sitePages = fs.existsSync(path.join(ROOT, 'data/pages.json')) ? json('data/pages.json') : [];
const BASE = cfg.basePath.endsWith('/') ? cfg.basePath : cfg.basePath + '/';
const SITE = cfg.siteUrl.replace(/\/$/, '');
const abs = (p) => SITE + BASE + p.replace(/^\//, '');
const SECTION = 'cam-nang';   // URL bài: /cam-nang/<slug>/ (giữ nguyên địa chỉ đã công khai)
const artUrl = (slug) => `${BASE}${SECTION}/${slug}/`;
const esc = (s = '') => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
/* <title>: thêm hậu tố thương hiệu chỉ khi tổng không vượt ~60 ký tự (Google cắt tiêu đề dài hơn). Từ 2.12.0. */
const TITLE_MAX = 60;
const withSuffix = (t) => { const full = `${t} | ${cfg.titleSuffix}`; return full.length <= TITLE_MAX ? full : t; };
const fill = (tpl, v) => tpl.replace(/\{\{(\w+)\}\}/g, (m, k) => (k in v ? v[k] : m));

/* ───────────────────────── KIỂM TRA ───────────────────────── */
const errors = [], warns = [];
const bySlug = new Map(), byId = new Map();
const SLUG_RE = /^[a-z0-9]+(?:[-_][a-z0-9]+)*$/;
const STATUSES = ['published', 'stub', 'archived'];
const catIds = new Set(categories.map((c) => c.id));
const REQUIRED = ['id', 'slug', 'status', 'title', 'category', 'description', 'content', 'section', 'accent', 'publishedDate', 'updatedDate', 'author'];
for (const a of articles) {
  for (const f of REQUIRED) if (a[f] === undefined || a[f] === '') errors.push(`[${a.slug || a.id}] thiếu trường "${f}"`);
  if (!SLUG_RE.test(a.slug || '')) errors.push(`[${a.slug}] slug không hợp lệ (chỉ a-z, 0-9, dấu -)`);
  if (bySlug.has(a.slug)) errors.push(`slug trùng: ${a.slug}`);
  if (byId.has(a.id)) errors.push(`id trùng: ${a.id}`);
  bySlug.set(a.slug, a); byId.set(a.id, a);
  if (!STATUSES.includes(a.status)) errors.push(`[${a.slug}] status phải là ${STATUSES.join('/')}`);
  if (!catIds.has(a.category)) errors.push(`[${a.slug}] category không tồn tại: ${a.category}`);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(a.publishedDate || '') || !/^\d{4}-\d{2}-\d{2}$/.test(a.updatedDate || '')) errors.push(`[${a.slug}] ngày phải dạng YYYY-MM-DD`);
  if (!fs.existsSync(path.join(ROOT, a.content || '_'))) errors.push(`[${a.slug}] không có file nội dung ${a.content}`);
  for (const k of ['thumbnail', 'heroImage']) if (a[k] && !images[a[k]]) errors.push(`[${a.slug}] ${k} "${a[k]}" không có trong data/images.json`);
  if (a.facts !== undefined) {
    if (!Array.isArray(a.facts) || a.facts.length < 2 || a.facts.length > 4) errors.push(`[${a.slug}] "facts" phải là mảng 2–4 phần tử {n, l}`);
    else for (const f of a.facts) if (!f || !String(f.n || '').trim() || !String(f.l || '').trim()) errors.push(`[${a.slug}] mỗi phần tử "facts" cần "n" (số) và "l" (nhãn)`);
  }
}
for (const a of articles) {
  if (a.parent && !bySlug.has(a.parent)) errors.push(`[${a.slug}] parent không tồn tại: ${a.parent}`);
  for (const r of a.relatedArticles || []) if (!bySlug.has(r)) errors.push(`[${a.slug}] relatedArticles không tồn tại: ${r}`);
}
// Metadata: description không bị cắt, ≤ 160 ký tự; <title> không trùng giữa các trang
for (const a of articles) if (a.status === 'published') for (const f of ['description', 'seoDescription']) {
  const v = a[f]; if (!v) continue;
  if (/…$|\.\.\.$/.test(v)) warns.push(`[${a.slug}] ${f} bị cắt bằng "…" — viết câu hoàn chỉnh ≤ 160 ký tự`);
  if (v.length > 160) warns.push(`[${a.slug}] ${f} dài ${v.length} ký tự (> 160)`);
}
{
  const byTitle = new Map();
  for (const a of articles) { const t = `${a.seoTitle || a.title} | ${cfg.titleSuffix}`; byTitle.set(t, [...(byTitle.get(t) || []), a]); }
  for (const [t, list] of byTitle) if (list.length > 1) {
    const msg = `<title> trùng "${t}": ${list.map((x) => `${x.slug} [${x.status}]`).join(', ')}`;
    if (list.filter((x) => x.status === 'published').length > 1) errors.push(msg); else warns.push(msg);
  }
}
const navSlugs = new Set();
for (const c of categories) for (const it of c.items) {
  for (const s of [it.article, ...(it.projects || []).map((p) => p.article)]) {
    if (!bySlug.has(s)) errors.push(`categories.json [${c.id}] trỏ tới bài không tồn tại: ${s}`);
    else if (bySlug.get(s).status === 'archived') errors.push(`categories.json [${c.id}] không được hiển thị bài archived: ${s}`);
    navSlugs.add(s);
  }
}
for (const [k, v] of Object.entries(images)) for (const w of v.v) {
  const [slug, n] = k.split('/');
  if (!fs.existsSync(path.join(ROOT, 'assets/images/articles', slug, `${n}-${w}.webp`))) errors.push(`ảnh thiếu file: ${slug}/${n}-${w}.webp`);
}
// nội dung
// Vạch chia mục 01–04 của bài dự án (xem docs/CONTENT_GUIDE.md): <div style="…margin:NNpx 0 6px"><span …>0N</span><span …>Nhãn</span></div>
const SEC_RE = /<div style="(display:flex;align-items:center;gap:10px;margin:\d+px 0 6px)"><span style="[^"]*">(0\d)<\/span><span style="[^"]*">([^<]*)<\/span><\/div>/g;
const SEC_SHORT = { '01': 'Tổng quan', '02': 'Chi tiết', '03': 'Góc nhìn', '04': 'SWOT' };
const profiles = json('data/project-profiles.json');
// Bài có công cụ nhưng chưa có hồ sơ project-profiles. Trạng thái công bố lấy theo articles.json.
const partialTools=json('data/project-tools-extra.json');
const toolProfiles={...profiles,...partialTools};
const marker = '<!-- project-summary -->';
for(const [slug,p] of Object.entries(profiles)){
  const a=bySlug.get(slug);
  if(a?.status!=='published'||a.category!=='du-an-chon-loc'||!a.parent) throw Error('Sai hồ sơ '+slug);
  if(p.stock){
    if(!/^[a-z0-9-]+$/.test(p.stock)||p.scene!==p.stock+'/index.html' && !p.scene?.startsWith(p.stock+'/'))
      throw Error('Sai liên kết sa bàn '+slug);
    const stock=json('assets/tools/'+p.stock+'/can-ho.json');
    if(p.stockDate!==stock.capNhat) throw Error('Cần đối chiếu lại phạm vi và giá của '+slug+' khi đổi kỳ dữ liệu.');
    const subset=stock.can.filter(c=>!p.group||p.group.split(',').includes(c.phanKhu));
    if(!subset.length||new Set(subset.map(c=>c.ma)).size!==subset.length) throw Error('Sai mã căn '+slug);
    if(p.priceGroups){
      p.prices=Object.entries(p.priceGroups).map(([code,label])=>{
        const values=subset.filter(c=>c[p.groupBy]===code && c.gia>0).map(c=>c.gia/1e9);
        if(!values.length)throw Error('Thiếu giá '+slug+' '+code);
        const low=Math.min(...values),high=Math.max(...values);
        return low===high?[label,low]:[label,low,high];
      });
    }
  }
  projectSummary(slug,p,esc,true,false);
}
const contents = new Map();
for (const a of articles) {
  if (!a.content || !fs.existsSync(path.join(ROOT, a.content))) continue;
  const h = rd(a.content); contents.set(a.slug, h);
  if(profiles[a.slug] || h.includes(marker)){
    if(!profiles[a.slug]||h.split(marker).length!==2||Array.from(h.matchAll(SEC_RE),m=>m[2]).join()!=='01,02,03,04')
      errors.push('Kiểm tra dữ liệu và 4 mục của '+a.slug);
  }
  if (/data:image\//.test(h)) errors.push(`[${a.slug}] nội dung chứa ảnh Base64 — bị cấm, dùng scripts/images.py add`);
  if (/openPanel\(/.test(h)) errors.push(`[${a.slug}] còn openPanel() — dùng <a href="/cam-nang/slug/">`);
  if (/<script\b/i.test(h)) errors.push(`[${a.slug}] nội dung không được chứa <script>`);
  { const n = (h.match(/<h1\b/gi) || []).length; if (n !== 1) errors.push(`[${a.slug}] mỗi bài phải có đúng 1 <h1> (hiện có ${n})`); }
  for (const m of h.matchAll(/<img\b[^>]*>/gi)) if (!/\salt=/i.test(m[0])) warns.push(`[${a.slug}] <img> thiếu thuộc tính alt — mô tả ảnh, hoặc ghi alt="" nếu ảnh thuần trang trí (docs/CONTENT_GUIDE.md)`);
  if (/<iframe\b/i.test(h)) errors.push(`[${a.slug}] không viết <iframe> trong nội dung — dùng khối .p-360 (docs/CONTENT_GUIDE.md §3B)`);
  for (const m of h.matchAll(/<a class="p-360-(?:tab|play)[^"]*" href="([^"]*)"/g)) {
    let u = null; try { u = new URL(m[1]); } catch { /* lỗi bên dưới */ }
    if (!u || u.protocol !== 'https:' || !(cfg.embedHosts || []).includes(u.hostname)) errors.push(`[${a.slug}] khối 360: "${m[1]}" không phải https hoặc host chưa có trong embedHosts (site.config.json) — thêm host mới cần Tú duyệt`);
  }
  for (const m of h.matchAll(/data-img="([^"]+)"/g)) if (!images[m[1]]) errors.push(`[${a.slug}] ảnh "${m[1]}" không có trong data/images.json`);
  for (const m of h.matchAll(/<img\b(?![^>]*data-img=)[^>]*src="([^"]+)"/g)) if (!/^https?:/.test(m[1])) warns.push(`[${a.slug}] <img src="${m[1]}"> nên dùng data-img`);
  for (const m of h.matchAll(/(?:href|data-href)="\/cam-nang\/([^"/#]+)\/?(#[^"]*)?"/g)) if (!bySlug.has(m[1])) errors.push(`[${a.slug}] link hỏng tới /cam-nang/${m[1]}/`);
  if (/(?:href|data-href)="\/bai\//.test(h)) errors.push(`[${a.slug}] link kiểu cũ /bai/ — dùng /cam-nang/<slug>/`);
  if (a.status === 'published' && /class="swot-cell swot-w"[^>]*>(?:(?!<\/ul>)[\s\S])*?Chưa ghi nhận/.test(h)) warns.push(`[${a.slug}] SWOT: ô "Điểm yếu" còn ghi "Chưa ghi nhận" — cần nêu điểm yếu thật (PROJECT_RULES §8.2)`);
  if (a.status === 'published' && SEC_RE.test(h) && !a.facts) warns.push(`[${a.slug}] bài dự án có mục 01–04 nhưng chưa có "facts" (số liệu lớn đầu trang)`);
  SEC_RE.lastIndex = 0;
  if (!fs.existsSync(path.join(ROOT, a.ogImage || '_'))) warns.push(`[${a.slug}] thiếu ảnh OG ${a.ogImage} — dùng ảnh mặc định. Chạy: python3 scripts/images.py og ${a.slug}`);
}
for (const a of articles) if (a.status !== 'archived' && !navSlugs.has(a.slug) && !articles.some((b) => (b.relatedArticles || []).includes(a.slug)))
  warns.push(`[${a.slug}] không có đường vào (không nằm trong menu, không bài nào liên kết tới)`);

// Danh mục Tìm nhà: các dự án trong CH04 cộng dự án khai báo nenTang trong project-inventory.json (kể cả ngoài CH04).
const handbookArticles = new Map(articles.map(a => [a.slug, a]));
const inventory = json('data/project-inventory.json');
const nenTang = json('data/nen-tang.json');
const entries = [];
for (const zone of categories.find(c => c.id === 'du-an-chon-loc').items) {
  for (const {article: slug, star} of zone.projects || []) {
    const found = entries.find(e => e.slug === slug);
    if (found) { if (star) found.star = true; continue; }
    entries.push({ slug, star: !!star, regionSlug: zone.article });
  }
}
for (const [slug, inv] of Object.entries(inventory)) {
  // Explicit project-specific entries can be added to Tìm nhà without adding
  // the subproject to the homepage's CH04 project row.
  if (inv.timNha === true && !entries.some(e => e.slug === slug)) {
    const regionSlug = inv.timNhaRegion;
    if (!handbookArticles.has(slug) || !regionSlug || !handbookArticles.has(regionSlug))
      throw Error('Tìm nhà: cần bài dự án và timNhaRegion hợp lệ cho ' + slug);
    entries.push({slug, star: !!inv.timNhaStar, regionSlug});
  }
  if (inv.nenTang && !entries.some(e => e.slug === slug)) {
    if (!nenTang[inv.nenTang]) throw new Error('data/project-inventory: nenTang lạ ' + inv.nenTang + ' ở ' + slug);
    entries.push({ slug, star: false, regionSlug: nenTang[inv.nenTang].bai });
  }
}

// Một nguồn cho bộ lọc Tìm nhà, bài đã công bố và liên kết ngược từ hồ sơ.
for (const pg of sitePages.filter(p => p.source === 'project-directory')) {
  const groups = new Map();
  for (const {slug, regionSlug} of entries) {
    if (bySlug.get(slug)?.status !== 'published') continue;
    const region = bySlug.get(regionSlug);
    if (!region) throw Error('Thiếu vùng của dự án ' + slug);
    if (!groups.has(regionSlug)) groups.set(regionSlug, {title: region.title, items: []});
    groups.get(regionSlug).items.push(slug);
  }
  pg.groups = [...groups.values()];
  if (!pg.groups.length) errors.push('Trang theo vùng chưa có hồ sơ đã công bố');
}

/* Trang riêng (data/pages.json): hồ sơ tác giả (profile) và trang chủ đề/pillar (hub). Địa chỉ cố định, không trùng /cam-nang/, /atlas/, /nhat-san/. */
const hubOf = new Map();   // slug bài → hub chứa nó (để bài trỏ ngược về pillar)
{
  const seenPath = new Set(), reserved = ['cam-nang', 'atlas', 'nhat-san', 'assets', 'data'];
  for (const pg of sitePages) {
    const w = `data/pages.json [${pg.path}]`;
    if (!/^[a-z0-9]+(?:-[a-z0-9]+)*(?:\/[a-z0-9]+(?:-[a-z0-9]+)*)*$/.test(pg.path || '')) { errors.push(`${w}: path không hợp lệ`); continue; }
    if (seenPath.has(pg.path) || reserved.includes(pg.path.split('/')[0])) errors.push(`${w}: path trùng hoặc thuộc khu vực dành riêng`);
    seenPath.add(pg.path);
    if (!['profile', 'hub'].includes(pg.type)) errors.push(`${w}: type chỉ nhận profile/hub`);
    for (const f of ['h1', 'seoTitle', 'description', 'updatedDate']) if (!pg[f]) errors.push(`${w}: thiếu "${f}"`);
    if (pg.description && (/…$|\.\.\.$/.test(pg.description) || pg.description.length > 160)) warns.push(`${w}: description phải là câu hoàn chỉnh ≤ 160 ký tự (hiện ${pg.description.length})`);
    for (const g of pg.groups || []) for (const sl of g.items) {
      const a = bySlug.get(sl);
      if (!a) errors.push(`${w}: bài không tồn tại: ${sl}`);
      else if (a.status !== 'published') errors.push(`${w}: bài chưa published không được đưa vào trang chủ đề: ${sl}`);
      else if (pg.type === 'hub' && !hubOf.has(sl)) hubOf.set(sl, pg);
    }
  }
}

/* Redirect registry (data/redirects.json): [{"from":"slug-cu","to":"slug-moi"}] cho bài Cẩm nang, hoặc đường dẫn đầy đủ
   {"from":"/cam-nang/slug-cu/","to":"/bat-dong-san/trang-moi/"}. Sinh _redirects (301) + trang chuyển hướng dự phòng. */
const asPath = (v) => (String(v).startsWith('/') ? String(v).replace(/([^/])$/, '$1/') : `${BASE}cam-nang/${v}/`);
const redirectList = [];
for (const r of redirects) {
  if (!r.from || !r.to) { errors.push(`redirects.json: mỗi mục cần from + to`); continue; }
  const slugTo = !String(r.to).startsWith('/'), slugFrom = !String(r.from).startsWith('/');
  if (slugTo && !bySlug.has(r.to)) errors.push(`redirects.json: đích không tồn tại: ${r.to}`);
  if (slugFrom && bySlug.has(r.from)) errors.push(`redirects.json: slug cũ \"${r.from}\" vẫn đang được dùng`);
  redirectList.push({ from: asPath(r.from), to: asPath(r.to), slugTo });
}
for (const r of redirectList) {
  if (r.from === r.to) errors.push(`redirects.json: from trùng to (${r.from})`);
  if (redirectList.filter((x) => x.from === r.from).length > 1) errors.push(`redirects.json: trùng nguồn ${r.from}`);
  if (redirectList.some((x) => x.from === r.to)) errors.push(`redirects.json: chuỗi/vòng chuyển hướng ${r.from} → ${r.to} (chỉ trỏ thẳng tới đích cuối)`);
}

/* ───────── ẤN PHẨM THEO KỲ (World Atlas, Nhật san…) — publications/<mục>/<kỳ>/ ─────────
   Mỗi kỳ là 1 thư mục: info.txt (bắt buộc) + bia.jpg|png|webp + *.pdf + trang-*.jpg|png|webp + *.html */
const PUB_ROOT = path.join(ROOT, 'publications');
const pubSections = (cfg.publications || []).map((sec) => ({ ...sec, issues: [] }));
const IMG_EXT = /\.(jpe?g|png|webp)$/i;
for (const sec of pubSections) {
  const srcName = sec.src || sec.path; // 2.17.0: thư mục nguồn có thể khác địa chỉ web (vd nguồn atlas-banking → web /ban-tinh-tai-chinh/)
  const dir = path.join(PUB_ROOT, srcName);
  if (!fs.existsSync(dir)) continue;
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!e.isDirectory()) continue;
    const slug = e.name, where = `publications/${srcName}/${slug}`, d = path.join(dir, slug);
    if (!SLUG_RE.test(slug)) { errors.push(`${where}: tên thư mục chỉ gồm a-z, 0-9, dấu - (vd 2026-10-ky-01)`); continue; }
    const infoPath = path.join(d, 'info.txt');
    if (!fs.existsSync(infoPath)) { errors.push(`${where}: thiếu info.txt`); continue; }
    const info = {};
    for (const line of fs.readFileSync(infoPath, 'utf8').split(/\r?\n/)) {
      const m = line.match(/^\s*([a-zA-Z-]+)\s*:\s*(.*)$/); if (m) info[m[1].toLowerCase()] = m[2].trim();
    }
    const files = fs.readdirSync(d).filter((f) => !f.startsWith('.'));
    const cover = files.find((f) => /^bia\.(jpe?g|png|webp)$/i.test(f));
    const pdfs = files.filter((f) => /\.pdf$/i.test(f)).sort();
    const pages = files.filter((f) => IMG_EXT.test(f) && f !== cover).sort((a, b) => a.localeCompare(b, 'vi', { numeric: true }));
    const htmls = files.filter((f) => /\.html?$/i.test(f)).sort();
    const status = (info['trang-thai'] || 'nhap').toLowerCase();
    if (!info['tieu-de']) errors.push(`${where}/info.txt: thiếu dòng "tieu-de:"`);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(info['ngay'] || '')) errors.push(`${where}/info.txt: dòng "ngay:" phải dạng YYYY-MM-DD`);
    if (!['cong-bo', 'nhap'].includes(status)) errors.push(`${where}/info.txt: "trang-thai:" chỉ nhận cong-bo hoặc nhap`);
    if (!pdfs.length && !pages.length && !htmls.length) errors.push(`${where}: chưa có nội dung (PDF, ảnh trang-*.jpg hoặc file .html)`);
    if (htmls.length > 1) errors.push(`${where}: chỉ đặt 1 file .html cho mỗi kỳ`);
    for (const f of files) { const sz = fs.statSync(path.join(d, f)).size; if (sz > 24 * 1024 * 1024) errors.push(`${where}/${f}: ${(sz / 1048576).toFixed(1)} MB — vượt giới hạn 25 MB/file của hosting`); }
    if (status === 'cong-bo' && !cover) warns.push(`${where}: nên có ảnh bìa bia.jpg (dùng cho thư viện và khi chia sẻ Facebook/Zalo)`);
    sec.issues.push({ slug, dir: d, title: info['tieu-de'] || slug, date: info['ngay'] || '', desc: info['mo-ta'] || '', teaser: info['trich-doan'] || '', number: info['so'] || '',
      published: status === 'cong-bo', cover, pdfs, pages, html: htmls[0], files });
  }
  sec.issues.sort((a, b) => b.date.localeCompare(a.date));
}

if (warns.length) console.warn(`⚠️  ${warns.length} cảnh báo:\n  ` + warns.join('\n  '));
if (errors.length) { console.error(`❌ ${errors.length} lỗi:\n  ` + errors.join('\n  ')); process.exit(1); }
console.log(`✓ Kiểm tra OK — ${articles.length} bài, ${Object.keys(images).length} ảnh, ${categories.length} chương, ${pubSections.map((p) => `${p.title}: ${p.issues.filter((i) => i.published).length} kỳ công bố/${p.issues.length}`).join(', ')}`);
if (CHECK_ONLY) process.exit(0);

/* ───────────────────────── RENDER ───────────────────────── */
// Giao diện riêng của từng bài (trường `theme` trong articles.json) → class theme-<tên> ở <html> và <body>
const themeCls = a => (a.theme && /^[a-z0-9-]+$/.test(a.theme)) ? ` theme-${a.theme}` : '';
const common = { themeHead: rd('templates/partials/theme-head.html'), embedHosts: esc((cfg.embedHosts || []).join(',')), authorRole: esc(cfg.author.role), base: BASE, version: cfg.version, themeColor: cfg.themeColor, siteName: esc(cfg.siteName), locale: cfg.locale, fonts: esc(cfg.fonts),
  /* Google Fonts không chặn hiển thị: tải CSS font ở mức ưu tiên cao nhưng áp dụng sau (display=swap trong URL); noscript giữ nguyên bản cũ */
  fontsLink: `<link rel="preload" as="style" href="${esc(cfg.fonts)}" onload="this.onload=null;this.rel='stylesheet'">\n<noscript><link rel="stylesheet" href="${esc(cfg.fonts)}"></noscript>` };
const au = cfg.author;
const fanHome = au.fanpage ? `\n        <a class="author-cr" href="${esc(au.fanpage)}" target="_blank" rel="noopener">
          <div class="author-cr-icon"><svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.69.23 2.69.23v2.97h-1.51c-1.49 0-1.96.93-1.96 1.89v2.27h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg></div>
          <span class="author-cr-val">Fanpage</span><span class="author-cr-label">Facebook Fanpage</span>
        </a>` : '';
const fanFoot = au.fanpage ? `\n      <a class="pf-btn pf-btn-fb" href="${esc(au.fanpage)}" target="_blank" rel="noopener">Fanpage</a>` : '';
const navTpl = rd('templates/partials/global-nav.html');
const NAV_KEYS = ['nav_camnang', 'nav_timnha', 'nav_danhgia', 'nav_trasoat', 'nav_youtube', ...(cfg.publications || []).map((p) => p.navKey)];
// 2.21.1: menu mục ấn phẩm mở thẳng kỳ mới nhất đã công bố (bản đọc nếu chỉ có HTML); chưa có kỳ nào thì về thư viện
const pubOpenHref = (navKey) => {
  const sec = pubSections.find((s) => s.navKey === navKey);
  if (!sec) return BASE;
  const is = sec.issues.find((i) => i.published);
  if (!is) return `${BASE}${sec.path}/`;
  return `${BASE}${sec.path}/${is.slug}/${is.html && !is.pdfs.length && !is.pages.length ? 'doc/' : ''}`;
};
// 2.73.0: menu gom nhóm — "Công cụ chọn BĐS" (Tìm nhà, Đánh giá, Bản tính) và "Nghiên cứu" (Atlas, Chỉ số đô thị).
// Tìm nhà: cfg.timNha.congBo === false thì gỡ khỏi menu, gỡ liên kết từ bài và gắn noindex.
// Trang vẫn được tạo để xem thử qua link trực tiếp (cùng cách làm với kỳ ấn phẩm `nhap`, §6C).
const TIMNHA_CONGBO = cfg.timNha ? cfg.timNha.congBo !== false : true;
const goTimNhaKhoiNav = (html) => TIMNHA_CONGBO ? html : html.replace(/\s*<a class="\{\{nav_timnha\}\}"[^>]*>.*?<\/a>/s, '');
// Đánh giá dự án (§18): cfg.danhGia.congBo === false → không có trong menu, không có nút ở bài dự án, trang gắn noindex.
const DANHGIA_CONGBO = cfg.danhGia ? cfg.danhGia.congBo === true : false;
const goDanhGiaKhoiNav = (html) => DANHGIA_CONGBO ? html : html.replace(/\s*<a class="\{\{nav_danhgia\}\}"[^>]*>.*?<\/a>/s, '');
// Tra soát nhà đất (§20): cfg.traSoat.congBo !== true → không có trong menu, trang gắn noindex, không vào sitemap.
const TRASOAT_CONGBO = cfg.traSoat ? cfg.traSoat.congBo === true : false;
const goTraSoatKhoiNav = (html) => TRASOAT_CONGBO ? html : html.replace(/\s*<a class="\{\{nav_trasoat\}\}"[^>]*>.*?<\/a>/s, '');
const navTplDung = goTraSoatKhoiNav(goDanhGiaKhoiNav(goTimNhaKhoiNav(navTpl)));
// Khi chưa công bố, gỡ mọi liên kết tới sa bàn nằm trong nội dung bài.
// 1) đoạn <p> chỉ chứa đúng một nút p-cta → bỏ cả đoạn
// 2) thẻ <a> đứng riêng một mình → bỏ cả thẻ
// 3) liên kết nằm giữa câu → chỉ bỏ thẻ <a>, giữ nguyên chữ để câu không gãy
const RE_TOOL = '[^"]*\\/assets\\/tools\\/(?:casa-blanca|nam-mekong)\\/[^"]*';
const goLinkSaBan = (html) => TIMNHA_CONGBO ? html
  : html
      .replace(new RegExp(`<p>\\s*<a [^>]*href="${RE_TOOL}"[^>]*>[\\s\\S]*?<\\/a>\\s*<\\/p>\\s*`, 'g'), '')
      .replace(new RegExp(`(^|<\\/p>|<\\/div>|<\\/ul>)\\s*<a [^>]*href="${RE_TOOL}"[^>]*>[\\s\\S]*?<\\/a>\\s*`, 'g'), '$1\n  ')
      .replace(new RegExp(`<a [^>]*href="${RE_TOOL}"[^>]*>([\\s\\S]*?)<\\/a>`, 'g'), '$1');

const navHtml = (active) => fill(navTplDung, { base: BASE, youtube: esc(au.youtube), phone: au.phone.replace('+84', '0'), phoneDisplay: esc(au.phoneDisplay), zalo: esc(au.zalo),
  href_atlas: pubOpenHref('nav_atlas'), href_atlasvn: pubOpenHref('nav_atlasvn'),
  ...Object.fromEntries(NAV_KEYS.map((k) => [k, k === active ? ' is-active' : ''])), nav_researchgroup: ['nav_atlas', 'nav_atlasvn', 'nav_chisodothi'].includes(active) ? ' is-active' : '',
  nav_toolgroup: ['nav_timnha', 'nav_danhgia', 'nav_trasoat', 'nav_bantinh'].includes(active) ? ' is-active' : '' });
const header = fill(rd('templates/partials/home-header.html'), { ...common, search: rd('templates/partials/search.html') });
const authorPanel = fill(rd('templates/partials/author.html'), { ...common, fanpage_home: fanHome });
const footer = fill(rd('templates/partials/article-footer.html'), { ...common, fanpage_footer: fanFoot });

function imgTag(attrs, key, eager) {
  const m = images[key]; const [slug, n] = key.split('/');
  const src = (w) => `${BASE}assets/images/articles/${slug}/${n}-${w}.webp`;
  const def = m.v.filter((w) => w <= 1280).pop() || m.v[0];
  const srcset = m.v.map((w) => `${src(w)} ${w}w`).join(', ');
  let a = attrs.replace(/\sdata-img="[^"]*"/, '');
  if (!/\salt=/.test(a)) a += ' alt=""';
  const load = eager ? ' fetchpriority="high" decoding="async"' : ' loading="lazy" decoding="async"';
  return `<img src="${src(def)}" srcset="${srcset}" sizes="(max-width: 640px) 100vw, 600px" width="${m.w}" height="${m.h}"${a}${load}>`;
}
function renderContent(h) {
  let i = 0;
  h = h.replace(/<img\b([^>]*\sdata-img="([^"]+)"[^>]*?)\s*\/?>/g, (m, attrs, key) => imgTag(attrs, key, i++ === 0));
  if (BASE !== '/') h = h.replace(/(href|data-href)="\/cam-nang\//g, `$1="${BASE}cam-nang/`);
  return h;
}
/* Menu phân khu (Tú chốt 16/12/2026): trang dự án có phân khu và các trang phân khu cùng dùng một danh sách.
   Nhóm lấy từ "nhom" (nếu có), không thì từ "stage" trong articles.json: da | dang | sap (trống = chưa rõ). */
const PK_STAGES = [['dang', 'Đang triển khai'], ['sap', 'Sắp triển khai'], ['da', 'Đã bàn giao'], ['', 'Chưa rõ giai đoạn']];
const isHubProject = (p) => p && p.category === 'du-an-chon-loc' && p.parent;
const kidsOf = (slug) => articles.filter((x) => x.parent === slug && x.status !== 'archived');
function phanKhu(a) {
  let hub = isHubProject(a) && kidsOf(a.slug).length ? a : null;
  if (!hub && isHubProject(bySlug.get(a.parent))) hub = bySlug.get(a.parent);
  if (!hub) return '';
  const kids = kidsOf(hub.slug);
  const link = (x, cls, text) => `<a class="${cls}${x.slug === a.slug ? ' on' : ''}${x.status === 'stub' ? ' is-stub' : ''}" href="${artUrl(x.slug)}"${x.slug === a.slug ? ' aria-current="page"' : ''}><b>${esc(text)}</b>${x.status === 'stub' ? '<small>đang cập nhật</small>' : ''}</a>`;
  /* Dự án có trường "nhom" (vd Blanca City chia theo loại sản phẩm) thì nhóm theo đó, giữ thứ tự xuất hiện. */
  const byType = kids.some((x) => x.nhom);
  const heads = byType ? [...new Set(kids.map((x) => x.nhom || 'Chưa phân loại'))].map((n) => [n, n]) : PK_STAGES;
  const groups = heads.map(([key, label]) => {
    const list = kids.filter((x) => (byType ? x.nhom || 'Chưa phân loại' : x.stage || '') === key);
    return list.length ? `<div class="pk-group"><div class="pk-stage">${esc(label)}</div>${list.map((x) => link(x, 'pk-item', x.title)).join('')}</div>` : '';
  }).join('');
  const search = kids.length >= 5 ? '<input type="search" class="pk-search" placeholder="Tìm phân khu…" aria-label="Tìm phân khu">' : '';
  return `\n    <nav id="pkNav" class="aside-card" aria-label="Phân khu ${esc(hub.title)}"><div class="aside-ttl">Phân khu · ${kids.length}</div>${link({ ...hub, status: 'published' }, 'pk-item pk-hub', `Tổng thể ${hub.title}`)}${search}<div class="pk-list">${groups}<p class="pk-none" hidden>Không tìm thấy phân khu.</p></div></nav>`;
}
/* Trang dự án: gắn id cho vạch chia mục, dựng thanh điều hướng nổi, chèn dải số liệu (facts) dưới tiêu đề. */
function decorate(a, h, withCta) {
  const secs = [];
  h = h.replace(SEC_RE, (m, style, num, label) => {
    secs.push({ id: `sec-${num}`, label: SEC_SHORT[num] || label.replace(/&amp;/g, '&').trim() });
    return `<h2 class="p-sec" id="sec-${num}" style="${style}">${m.slice(m.indexOf('><span') + 1, -6)}</h2>`;
  });
  SEC_RE.lastIndex = 0;
  let secNav = '';
  if (secs.length >= 3) secNav = `  <nav id="secNav" aria-label="Các phần của bài">${secs.map((x) => `<a href="#${x.id}">${esc(x.label)}</a>`).join('')}</nav>\n`;
  /* Mục lục cột phải (máy tính): ưu tiên vạch 01–04; bài khác tự lấy từ các tiêu đề .p-h2 (cần ≥ 3). */
  let toc = null, tocCls = '';
  if (secs.length >= 3) toc = secs.map((x) => `<a href="#${x.id}"><span>${x.id.slice(4)}</span>${esc(x.label)}</a>`).join('');
  else {
    const H2_RE = /<p class="p-h2"([^>]*)>([\s\S]*?)<\/p>/g;
    if ([...h.matchAll(H2_RE)].length >= 3) {
      let n = 0; const items = [];
      h = h.replace(H2_RE, (m, attrs, inner) => {
        const id = `h-${++n}`; items.push(`<a href="#${id}">${esc(inner.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim())}</a>`);
        return `<p class="p-h2" id="${id}"${attrs}>${inner}</p>`;
      });
      toc = items.join(''); tocCls = ' is-heads';
    }
  }
  /* Tiêu đề ngữ nghĩa: <p class="p-h2"> → <h2>. Bài dự án có vạch 01–04 (đã là <h2 class="p-sec">) thì p-h2 là <h3>;
     p-h2 cỡ 13px (tiểu mục) là <h3> khi đã có <h2> phía trước. Giữ nguyên class/style nên hiển thị không đổi. */
  {
    const bars = secs.length >= 3; let seenH2 = bars;
    h = h.replace(/<h2\b[^>]*>|<p class="p-h2"([^>]*)>([\s\S]*?)<\/p>|<div class="p-h2"([^>]*)>([^<]*)<\/div>/g, (m, a1, in1, a2, in2) => {
      if (m.startsWith('<h2')) { seenH2 = true; return m; }
      const attrs = a1 ?? a2, inner = in1 ?? in2;
      const tag = bars || (/font-size:13px/.test(attrs) && seenH2) ? 'h3' : 'h2';
      if (tag === 'h2') seenH2 = true;
      return `<${tag} class="p-h2"${attrs}>${inner}</${tag}>`;
    });
  }
  let aside = '';
  const pk = phanKhu(a);
  if (toc || withCta || pk) {
    const tocCard = toc ? `\n    <nav id="asideNav" class="aside-card${tocCls}" aria-label="Mục lục"><div class="aside-ttl">Nội dung bài</div>${toc}</nav>` : '';
    const ctaCard = withCta ? `\n    <div class="aside-card aside-cta"><div class="aside-ttl">Tư vấn dự án</div><p>${esc(au.name)} · ERA Vietnam<br>Tư vấn trực tiếp, không áp lực.</p><a class="cta-call" href="tel:${au.phone.replace('+84', '0')}">Gọi ${esc(au.phoneDisplay)}</a><a class="cta-zalo" href="${esc(au.zalo)}" target="_blank" rel="noopener">Nhắn Zalo</a></div>` : '';
    aside = `  <aside id="pAside" aria-label="Mục lục và liên hệ">${pk}${tocCard}${ctaCard}\n  </aside>\n`;
  }
  if (a.facts && a.facts.length) {
    const strip = `\n<div class="knums p-facts" role="list" aria-label="Số liệu chính">${a.facts.map((f) => `<div class="knum" role="listitem"><div class="knum-n">${esc(f.n)}</div><div class="knum-l">${esc(f.l)}</div></div>`).join('')}</div>\n`;
    h = /<\/h1>/.test(h) ? h.replace(/<\/h1>/, `</h1>${strip}`) : strip + h;
  }
  return { html: h, secNav, aside };
}
const ctaTpl = rd('templates/partials/cta-bar.html');
const ctaCats = new Set(cfg.ctaCategories || []);
const ctaHtml = fill(ctaTpl, { phone: au.phone.replace('+84', '0'), phoneDisplay: esc(au.phoneDisplay), zalo: esc(au.zalo) });
const ogUrl = (a) => abs(fs.existsSync(path.join(ROOT, a.ogImage || '_')) ? a.ogImage : 'assets/images/og/trang-chu.jpg');
const catById = Object.fromEntries(categories.map((c) => [c.id, c]));

/* ── Schema nền (JSON-LD): thực thể dùng chung, tham chiếu bằng @id. Chỉ khai báo thực thể có thật:
   WebSite + Person (Nguyễn Anh Tú). KHÔNG tạo Organization khi chưa có tổ chức xuất bản nào được Tú xác nhận. ── */
const ENT = { website: abs('') + '#website', person: abs('') + '#person' };
const SAME_AS = [...new Set([au.facebook, au.youtube, au.fanpage, ...(au.sameAs || [])].filter((u) => /^https:\/\//.test(u || '')))];
const websiteNode = () => ({ '@type': 'WebSite', '@id': ENT.website, name: cfg.siteName, alternateName: SITE.replace(/^https?:\/\//, ''), url: abs(''), inLanguage: 'vi', publisher: { '@id': ENT.person } });
const personNode = () => ({ '@type': 'Person', '@id': ENT.person, name: au.name, jobTitle: 'Tư vấn bất động sản', telephone: au.phone, url: sitePages.some((x) => x.type === 'profile') ? abs(sitePages.find((x) => x.type === 'profile').path + '/') : abs(''),
  image: abs('assets/images/site/tac-gia-nguyen-anh-tu.webp'), ...(SAME_AS.length ? { sameAs: SAME_AS } : {}) });

/* ── Breadcrumb: Trang chủ › (chương) › các bài cha đã published › bài hiện tại.
   JSON-LD chỉ gồm mục có URL canonical thật (chương trên trang chủ chưa có URL riêng → chỉ hiện chữ, không đưa vào schema). ── */
function crumbs(a) {
  const anc = []; let p = a.parent, guard = 0;
  while (p && guard++ < 8) { const pa = bySlug.get(p); if (!pa) break; if (pa.status === 'published') anc.unshift(pa); p = pa.parent; }
  return { anc, cat: catById[a.category] };
}
function crumbHtml(a) {
  const { anc, cat } = crumbs(a);
  const li = (x) => `<li>${x}</li>`;
  return `<nav class="p-crumb" aria-label="Breadcrumb"><ol>${[
    li(`<a href="${BASE}">Trang chủ</a>`), li(`<span>${esc(cat.title)}</span>`),
    ...anc.map((x) => li(`<a href="${artUrl(x.slug)}">${esc(x.title)}</a>`)),
    li(`<span aria-current="page">${esc(a.title)}</span>`),
  ].join('')}</ol></nav>\n`;
}
function crumbLd(a, canonical) {
  const { anc } = crumbs(a);
  const list = [{ name: 'Trang chủ', url: abs('') }, ...anc.map((x) => ({ name: x.title, url: abs(`${SECTION}/${x.slug}/`) })), { name: a.title, url: canonical }];
  return { '@type': 'BreadcrumbList', '@id': canonical + '#breadcrumb', itemListElement: list.map((x, i) => ({ '@type': 'ListItem', position: i + 1, name: x.name, item: x.url })) };
}

function rmrf(p) { fs.rmSync(p, { recursive: true, force: true }); }
/* ── SEO cho ấn phẩm — chỉ thêm thẻ trong <head> (JSON-LD, meta description còn thiếu), không đụng nội dung trang ── */
// Mô tả ≤160 ký tự, chỉ lấy trọn câu (PROJECT_RULES: không cắt giữa câu, không "…"); không vừa → null
function fitDesc(s) {
  const t = String(s || '').replace(/\s+/g, ' ').trim(); if (!t) return null; if (t.length <= 160) return t;
  let out = ''; for (const c of t.split(/(?<=[.!?])\s+/)) { const n = out ? out + ' ' + c : c; if (n.length > 160) break; out = n; }
  return out || null;
}
// JSON-LD ấn phẩm: WebSite + Person + WebPage (+ Article cho từng kỳ) + BreadcrumbList; chỉ trỏ tới URL canonical có thật
function pubLd({ canonical, name, description, image, date, crumbs, article, pageType }) {
  const g = [websiteNode(), personNode(),
    { '@type': pageType || 'WebPage', '@id': canonical, url: canonical, name, ...(description ? { description } : {}), inLanguage: 'vi', isPartOf: { '@id': ENT.website }, breadcrumb: { '@id': canonical + '#breadcrumb' } }];
  if (article) g.push({ '@type': 'Article', '@id': canonical + '#article', headline: name.slice(0, 110), ...(description ? { description } : {}), ...(image ? { image: [image] } : {}),
    ...(date ? { datePublished: date } : {}), inLanguage: 'vi', author: { '@id': ENT.person }, publisher: { '@id': ENT.person }, isPartOf: { '@id': ENT.website }, mainEntityOfPage: { '@id': canonical } });
  g.push({ '@type': 'BreadcrumbList', '@id': canonical + '#breadcrumb', itemListElement: crumbs.map((x, i) => ({ '@type': 'ListItem', position: i + 1, name: x.name, item: x.url })) });
  return JSON.stringify({ '@context': 'https://schema.org', '@graph': g }).replace(/</g, '\\u003c');
}
// Trang HTML tự soạn (bản đọc /doc/, mục direct): thiếu thì thêm meta description và JSON-LD ngay trước </head>; có sẵn thì giữ nguyên
function headSeo(html, { description, ld }) {
  if (/http-equiv=["']refresh/i.test(html)) return html; // trang chuyển hướng: không thêm gì
  let add = '';
  if (description && !/<meta\s+name=["']description["']/i.test(html)) add += `<meta name="description" content="${esc(description)}">\n`;
  if (ld && !/application\/ld\+json/i.test(html)) add += `<script type="application/ld+json">${ld}</script>\n`;
  return add ? html.replace(/<\/head>/i, add + '</head>') : html;
}
function write(rel, data) { const p = path.join(DIST, rel); fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, data); }
const versionScene=html=>html.replace(/<script defer src="(?:[.\w-]+\/)*showroom\.js\?v=/,
  `<script defer src="../shared/nat-project.js?v=${cfg.version}"></script>\n$&`).replace(/((?:src|href)="(?:[.\w-]+\/)*(?:nat-(?:touch|camera|bat-trach)|showroom)\.(?:js|css)\?v=)[\d.]+"/g,(_,prefix)=>prefix+cfg.version+'"');
const moHinhVung=json('data/mo-hinh-vung.json');
function copyDir(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), d = path.join(dst, e.name);
    if (e.isDirectory()) copyDir(s,d);
    else if (s.endsWith('.html') && s.startsWith(path.join(ROOT,'assets/tools')+path.sep)) {
      // Gắn đúng phiên bản tài nguyên sa bàn, giữ nguyên thứ tự nạp trước showroom.
      let html=versionScene(fs.readFileSync(s,'utf8'));
      if (s===path.join(ROOT,'assets/tools/nam-mekong/nam-mekong.html')) {
        html=html.replace('<script defer src="showroom.js', `<script defer src="quang-truong.js?v=${cfg.version}"></script>\n<script defer src="thanh-pho.js?v=${cfg.version}"></script>\n$&`);
      }
      // Vùng có mô hình chi tiết: nạp lớp dựng hình và danh mục cụm công trình trước showroom.
      const moHinh=moHinhVung[path.basename(path.dirname(s))];
      if (moHinh) {
        for (const c of moHinh.cum) if (!fs.existsSync(path.join(ROOT,'assets/tools/shared/mo-hinh',c.tep))) throw Error('Thiếu mô hình '+c.tep);
        html=html.replace(/<script defer src="(?:[.\w-]+\/)*showroom\.js\?v=/, `<script>window.SB_MO_HINH=${JSON.stringify({cum:moHinh.cum,duong:'../shared/mo-hinh/',rev:'?v='+cfg.version})}</script>\n<script defer src="../shared/mo-hinh.js?v=${cfg.version}"></script>\n$&`);
      }
      fs.writeFileSync(d,html);
    } else fs.copyFileSync(s,d);
  }
}
rmrf(DIST); fs.mkdirSync(DIST, { recursive: true });
copyDir(path.join(ROOT, 'assets'), path.join(DIST, 'assets'));
copyDir(path.join(ROOT, 'chinh-sach-bao-mat'), path.join(DIST, 'chinh-sach-bao-mat'));
// City overview reuses only the level outlines, never the unit records or their prices.
const cityRoot='assets/tools/nam-mekong/';
const nestRoot='assets/tools/midori-the-nest-sa-ban/';
const nestInfo=JSON.parse(rd(nestRoot+'index.html').match(/window\.SB_DA\s*=\s*([^\n]*?);\s*<\/script>/)[1]);
const nestFloors=json(nestRoot+'mat-bang.json');
const nest={neo:nestInfo.neo,cao:nestInfo.cao,floors:nestInfo.khu.flatMap(k=>nestFloors[k.key].bao.map(({tu,den,ten,dinh})=>({tu,den,ten,dinh})))};
if(!nest.floors.length||nest.floors.some(b=>b.dinh.length<3||b.tu>b.den))throw Error('Đường bao The Nest không hợp lệ');
write(cityRoot+'thanh-pho.js','window.natNest='+JSON.stringify(nest)+';\n'+rd(cityRoot+'thanh-pho.js'));
// One cached script for the viewers. Photos and texture atlases stay separate.
const scenes = json('data/scene-appearance.json');
const titles = new Map(json('data/articles.json').map(a=>[a.slug,a.title]));
const sceneTitles = {};
for (const [key,scene] of Object.entries(scenes)) {
  const materials = scene.materials || [];
  if (materials.length > 32 || materials.length*(scene.size||192)>4096 || (materials.length>0) !== !!scene.texture) throw Error('Vật liệu không hợp lệ '+key);
  for (const src of [...materials.map(m=>m.source), ...scene.gallery||[], ...Object.values(scene.groups||{}).flatMap(g=>g.images), scene.texture].filter(Boolean)) {
    if (!src.startsWith('/assets/') || src.includes('..') || !fs.existsSync(path.join(ROOT,src))) throw Error('Thiếu ảnh '+src);
    const slug=src.match(/^\/assets\/images\/articles\/([^/]+)/)?.[1];
    if (slug) sceneTitles[slug]=titles.get(slug);
  }
}
const credits=json('data/scene-credits.json');
for(const [src,entry] of Object.entries(credits)){
  if(!src.startsWith('/assets/') || !fs.existsSync(path.join(ROOT,src)) || !entry.title || !entry.url.startsWith('https://'))
    throw Error('Tư liệu thiếu nguồn '+src);
}
const appearanceScript='assets/tools/shared/nat-project.js';
write(appearanceScript, 'window.natAppearance='+JSON.stringify(scenes)+';\nwindow.natPhotoTitles='+JSON.stringify(sceneTitles)+';\nwindow.natCredits='+JSON.stringify(credits)+';\n'+rd(appearanceScript));

const mapData = JSON.parse(rd('assets/tools/ban-do-du-an-hcm/index.html').match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
// Reference distance only. Do not infer travel time or measure from estimated project positions.
const metro1=mapData.lines.find(l=>l.id==='m1'&&l.status==='van-hanh');
function closestMetro1(pt) {
  if(!metro1||!pt.verified||pt.posApprox||pt.approx)return;
  const rad=Math.PI/180;
  let nearest;
  for(const [name,lat,lng] of metro1.stations||[]){
    if(!Number.isFinite(lat)||!Number.isFinite(lng))continue;
    const h=Math.sin((lat-pt.lat)*rad/2)**2+Math.cos(lat*rad)*Math.cos(pt.lat*rad)*Math.sin((lng-pt.lng)*rad/2)**2;
    const km=12742*Math.asin(Math.sqrt(Math.min(1,h)));
    if(!nearest||km<nearest.km)nearest={name,km};
  }
  if(nearest)return {name:nearest.name,km:Math.round(nearest.km*10)/10,asOf:mapData.updated};
}
const geo = new Map();
for (const [group,list] of [['p',mapData.projects],['c',json('assets/tools/ban-do-du-an-hcm/du-an-cam-nang.json').projects]]) {
  for (const pt of list) {
    if (geo.has(pt.id)) throw Error('Trùng mã bản đồ: '+pt.id);
    if(!Number.isFinite(pt.lat)||!Number.isFinite(pt.lng)) throw Error('Thiếu tọa độ: '+pt.id);
    geo.set(pt.id,{href:BASE+'assets/tools/ban-do-du-an-hcm/#'+group+'='+pt.id,approx:!!(pt.approx||pt.posApprox),metro1:closestMetro1(pt)});
  }
}
const directory = {};
for (const { slug, star, regionSlug } of entries) {
  {
    const region = handbookArticles.get(regionSlug);
    const project = handbookArticles.get(slug);
    if (!project || !region) throw new Error('Tìm nhà: thiếu bài cho ' + slug + ' hoặc ' + regionSlug);
    const photo = project.thumbnail || region.thumbnail;
    // Dự án có sa bàn 3D: ảnh đại diện chụp từ chính khối 3D (scripts/chup-anh-sa-ban.py), PROJECT_RULES §17.
    // anhSaBan: thư mục ảnh riêng khi nhiều dự án dùng chung một sa bàn (vd Artisan Park trong sa bàn Thành phố mới).
    // Dự án mở sa bàn chung bằng #… mà không có anhSaBan thì giữ ảnh hồ sơ, không lấy ảnh của dự án chủ sa bàn.
    const inv0 = inventory[slug] || {};
    const saBan = inv0.anhSaBan || (inv0.saBan && !String(inv0.saBanTrang || '').includes('#') ? inv0.saBan : null);
    const anh3d = saBan && fs.existsSync(path.join(ROOT, 'assets/tools', saBan, 'anh-dai-dien.webp'));
    directory[slug] = {
      name: project.title, region: region.title,
      regionSlug, profileStatus: project.status, regionStatus: region.status,
      published: project.status==='published', map: geo.get(slug),
      facts: project.status==='published'?project.facts:undefined,
      developers: (project.relatedArticles||[]).map(id=>bySlug.get(id)).filter(x=>x?.category==='nha-phat-trien'&&x.status==='published').map(x=>({slug:x.slug,name:x.title})),
      thumbnail: anh3d ? BASE+'assets/tools/'+saBan+'/anh-dai-dien.webp'
        : photo ? BASE+'assets/images/articles/'+photo+'-'+images[photo].v[0]+'.webp' : BASE+project.ogImage,
      thumbnailNho: anh3d ? BASE+'assets/tools/'+saBan+'/anh-dai-dien-640.webp' : undefined,
      imageCaption: anh3d ? 'Sa bàn 3D' : project.thumbnail ? 'Ảnh trong hồ sơ dự án' : photo ? 'Hình khu vực' : 'Bìa hồ sơ',
      ...inventory[slug],
      profileCalculator: profiles[slug]?.calculator ? profileCalculator(profiles[slug]) : undefined,
      nenTangTen: inventory[slug] && inventory[slug].nenTang ? nenTang[inventory[slug].nenTang].ten : undefined,
      star // dự án có dấu sao trong CH04 được đẩy lên trước ở Tìm nhà (tim-nha.js)
    };
  }
}
// Public project metadata. Refuse duplicate, incomplete or non-local showroom references.
for (const [id, p] of Object.entries(directory)) {
  if (p.saBan || p.saBanTrang) {
    const entry = p.saBanTrang?.split(/[?#]/)[0];
    if (!/^[a-z0-9-]+$/.test(p.saBan || '') || !/^[a-z0-9-]+[.]html$/.test(entry || '') ||
        !fs.existsSync(path.join(ROOT,'assets/tools',p.saBan,entry))) throw Error('Sa bàn không hợp lệ: '+id);
  }
  for (const field of ['quyDaiLy','primaryCount','secondaryCount','meanAskingVnd']) {
    const value=p[field];
    if(value!=null && (!Number.isSafeInteger(value)||value<0)) throw Error('Kiểm tra '+field+' của '+id);
  }
}
const publicProfiles=Object.keys(directory).filter(s=>directory[s].published);
const directoryLd={'@context':'https://schema.org','@type':'CollectionPage',name:'Tìm nhà và sa bàn 3D',url:abs('tim-nha/'),inLanguage:'vi',mainEntity:{'@type':'ItemList',itemListElement:publicProfiles.map((s,i)=>({'@type':'ListItem',position:i+1,url:abs(SECTION+'/'+s+'/'),name:directory[s].name}))}};

write('tim-nha/index.html', fill(rd('templates/tim-nha.html'), { ...common, directorySeo: TIMNHA_CONGBO?'<script type="application/ld+json">'+JSON.stringify(directoryLd).replaceAll('<','\\u003c')+'</script>':'', nav: navHtml('nav_timnha'), canonical: abs('tim-nha/'), ogImage: abs('assets/images/og/trang-chu.jpg'),
  directoryLinks: TIMNHA_CONGBO ? '<details><summary>Hồ sơ dự án có thể đọc không cần sa bàn</summary><ul>' + Object.keys(directory).filter(s => bySlug.get(s)?.status === 'published').map(s => `<li><a href="${artUrl(s)}">${esc(bySlug.get(s).title)}</a></li>`).join('') + '</ul></details>' : '',
  robots: TIMNHA_CONGBO ? '' : '<meta name="robots" content="noindex, nofollow">',
  banner: TIMNHA_CONGBO ? '' : '<p class="tn-nhap" role="status"><b>Trang đang hoàn thiện, chưa công bố.</b> Mục Tìm nhà không có trong menu và không được lập chỉ mục. Nội dung, số liệu và giỏ hàng còn đang dựng.</p>' }));

// ── Tự đánh giá dự án (PROJECT_RULES §18): khung tiêu chí + dữ kiện từng dự án nằm trong data/danh-gia/
const dgKhung = JSON.parse(rd('data/danh-gia/khung.json'));
const dgDuAnRaw = JSON.parse(rd('data/danh-gia/du-an.json'));
const dgDuAn = Object.fromEntries(Object.entries(dgDuAnRaw).filter(([k]) => k !== 'ghiChu'));
{
  const TG = Object.keys(dgKhung.tang), CDS = dgKhung.chuDe.map((c) => c.id), GS = dgKhung.mucTieu.map((g) => g.id);
  const bad = (m) => { throw new Error('data/danh-gia: ' + m); };
  const ids = new Set();
  dgKhung.the.forEach((c) => {
    if (!c.id || ids.has(c.id)) bad(`thẻ "${c.id}" thiếu mã hoặc trùng mã`); ids.add(c.id);
    if (!TG.includes(c.tang)) bad(`thẻ ${c.id}: tầng "${c.tang}" không có`);
    if (!CDS.includes(c.chuDe)) bad(`thẻ ${c.id}: chủ đề "${c.chuDe}" không có`);
    if (!['live', 'invest', 'both'].includes(c.role)) bad(`thẻ ${c.id}: role sai`);
    if (!c.vanDe || !c.ten || !(c.duKien || []).length) bad(`thẻ ${c.id}: thiếu vanDe/ten/duKien`);
    if (!c.thienKien || !['mot', 'nhieu', 'viet'].includes(c.thienKien.kieu)) bad(`thẻ ${c.id}: thienKien.kieu phải là mot/nhieu/viet`);
    for (const g of GS) { if (![1, 2, 3].includes((c.w || {})[g])) bad(`thẻ ${c.id}: trọng số "${g}" phải là 1–3`); if (!(c.lyDo || {})[g]) bad(`thẻ ${c.id}: thiếu lyDo cho nhu cầu ${g}`); }
  });
  const NH = (dgKhung.nhomHoSo || []).map((n) => n.id);
  dgKhung.hoSo.forEach((q) => { if (!q.id || !q.hoi || !(q.luaChon || []).length) bad(`hồ sơ "${q.id}" thiếu id/hoi/luaChon`); if (!['mot', 'nhieu'].includes(q.kieu)) bad(`hồ sơ ${q.id}: kieu phải là mot/nhieu`); if (!q.dau && !NH.includes(q.nhom)) bad(`hồ sơ ${q.id}: nhóm "${q.nhom}" không có`); if (!q.dau && !(q.apDung || []).every((g) => GS.includes(g))) bad(`hồ sơ ${q.id}: apDung sai`); });
  const h1 = dgKhung.hoSo[0]; if (!h1 || !h1.dau || !h1.nhuCau || h1.nhuCau.some((g) => !GS.includes(g))) bad('hoSo[0].nhuCau phải trỏ tới mucTieu');
  if (!(dgKhung.nguong.moTu >= 1 && dgKhung.nguong.moTu <= dgKhung.the.length)) bad('nguong.moTu sai');
  for (const [slug, p] of Object.entries(dgDuAn)) {
    if (!handbookArticles.has(slug)) bad(`dự án "${slug}" không có bài trong Cẩm nang`);
    for (const [k, v] of Object.entries(p.the || {})) { if (!ids.has(k)) bad(`${slug}: thẻ "${k}" không tồn tại`); if (v.luaChon && !dgKhung.the.find((c) => c.id === k).thienKien.theoDuAn) bad(`${slug}: thẻ ${k} không lấy lựa chọn theo dự án`); }
    for (const l of Object.values(p.the || {}).flatMap((t) => t.lienKet || [])) if (!/^\/(cam-nang|assets\/tools|ban-tinh-tai-chinh|tim-nha)\b/.test(l.url)) bad(`${slug}: liên kết ngoài site "${l.url}"`);
    // Dữ kiện chỉ là thông tin: chặn lời khuyên, đánh giá, ngôn ngữ điều hướng (Tú yêu cầu 20/11/2026)
    const DIEU_HUONG = ['nên ', 'tốt', 'uy tín', 'hấp dẫn', 'tiềm năng', 'đáng ', 'lợi thế', 'nổi bật', 'tuyệt', 'hiếm', 'độc bản', 'đẳng cấp', 'đắc địa', 'vượt trội', 'chỉ có', 'cơ hội', 'sinh lời', 'lõi '];
    for (const [k, v] of Object.entries(p.the || {})) for (const f of v.duKien || []) { const lo = f.toLowerCase(); const w = DIEU_HUONG.find((x) => lo.includes(x)); if (w) bad(`${slug} thẻ ${k}: dữ kiện có từ mang tính điều hướng "${w.trim()}" — chỉ ghi thông tin, số liệu: ${f}`); }
    const cg = p.chuyenGia; if (cg) for (const [k, e] of Object.entries(cg.the || {})) { if (!ids.has(k)) bad(`${slug}: chuyên gia chấm thẻ "${k}" không tồn tại`); if (!(e.s >= 1 && e.s <= 5)) bad(`${slug}: điểm chuyên gia thẻ ${k} phải từ 1 đến 5`); }
  }
}
// Dự án đang bán (assets/lead/lead-data.json, ready:true) cũng chọn được để đánh giá, kể cả khi chưa có dữ kiện riêng
const dgLead = JSON.parse(rd('assets/lead/lead-data.json'));
const dgDuAnBan = Object.fromEntries(Object.entries(dgLead.projects || {}).filter(([k, p]) => p.ready && handbookArticles.has(k)).map(([k, p]) => [k, { ten: p.name, khuVuc: (p.areaArticle && p.areaArticle.title) || '', url: p.url }]));
// Mọi bài dự án có "Thang Điểm Đánh Giá 1–5" (nhận định tổng quan của Tú) đều chọn được để đánh giá chi tiết
for (const art of articles) {
  if (dgDuAnBan[art.slug] || art.status !== 'published' || !/Thang Điểm Đánh Giá 1–5/.test(contents.get(art.slug) || '')) continue;
  dgDuAnBan[art.slug] = { ten: art.title.replace(/\s*[—–:|].*$/, ''), khuVuc: '', url: `/cam-nang/${art.slug}/` };
}
for(const [slug,project] of Object.entries(directory)) project.assess=!!(DANHGIA_CONGBO&&(dgDuAn[slug]||dgDuAnBan[slug]));
buildThuThiem({read:file=>versionScene(rd(file)),json,write,inventory,leads:dgLead.projects,directory,articles:handbookArticles,version:cfg.version,moHinh:moHinhVung['vung-thu-thiem']});
// Generate only public map fields. Keep unlocated catalogue entries searchable.
const mapCards = {};
for (const [slug,entry] of Object.entries(directory)) {
  const a = bySlug.get(slug);
  if (!a || a.status==='archived') continue;
  const key = a.heroImage || a.thumbnail || rd(a.content).match(/data-img="([^"]+)"/)?.[1];
  const photo = images[key] ? BASE+'assets/images/articles/'+key+'-'+images[key].v[0]+'.webp' : null;
  mapCards[slug] = {name:a.title, sub:a.subtitle, region:entry.region, published:entry.published,
    image:photo || entry.thumbnailNho || entry.thumbnail, caption:photo?'Ảnh hồ sơ':entry.imageCaption,
    facts:(a.facts||[]).slice(0,2).map(x=>x.n+' '+x.l).join(' · ')};
  if(entry.published && !geo.has(slug)) console.warn('Maps: chưa định vị '+slug);
}
write('assets/tools/ban-do-du-an-hcm/ho-so.json',JSON.stringify(mapCards));
write('tim-nha/projects.json', JSON.stringify(directory));
function projectNav(slug) {
  const p=directory[slug];
  if(!p) return '';
  const list=[];
  if(TIMNHA_CONGBO) list.push([BASE+'tim-nha/#'+slug,'Giỏ hàng và ký gửi']);
  if(p.map) list.push([p.map.href,p.map.approx?'Vị trí ước lượng':'Vị trí và metro']);
  if(p.regionStatus==="published") list.push([artUrl(p.regionSlug),p.region]);
  for(const d of p.developers) list.push([artUrl(d.slug),d.name]);
  return list.length?'<nav class="nat-related" aria-label="Tra cứu dự án">'+list.map(([url,title])=>'<a href="'+esc(url)+'">'+esc(title)+'</a>').join('')+'</nav>':'';
}
const dgData = { congBo: DANHGIA_CONGBO, khung: dgKhung, duAn: dgDuAn, duAnBan: dgDuAnBan };
write('danh-gia-du-an/khung.json', JSON.stringify(dgData));
write('danh-gia-du-an/index.html', fill(rd('templates/danh-gia.html'), { ...common, nav: navHtml('nav_danhgia'), canonical: abs('danh-gia-du-an/'), ogImage: abs('assets/images/og/trang-chu.jpg'),
  phienBan: esc(dgKhung.phienBan), congBo: DANHGIA_CONGBO ? '1' : '0',
  data: JSON.stringify(dgData).replace(/</g, '\\u003c'),
  robots: DANHGIA_CONGBO ? '' : '<meta name="robots" content="noindex, nofollow">\n',
  banner: DANHGIA_CONGBO ? '' : '<p class="dg-nhap" role="status"><b>Bản xem thử, chưa công bố.</b> Trang không có trong menu và không được lập chỉ mục. Điểm chuyên gia đang là bản nháp chờ duyệt.</p>' }));
// ── Tra soát nhà đất (PROJECT_RULES §20): khung RELI tinh gọn, dữ liệu ở data/tra-soat/khung.json
const tsKhung = JSON.parse(rd('data/tra-soat/khung.json'));
{
  const bad = (m) => { throw new Error('data/tra-soat: ' + m); };
  const pw = Object.values(tsKhung.khuVuc).flatMap((k) => k.ds);
  if (new Set(pw).size !== pw.length) bad('phường/xã bị trùng giữa các khu vực');
  if (tsKhung.khoi.length !== 8) bad('phải đúng 8 khối kết quả');
  for (const n of tsKhung.nhuCau) {
    if (!tsKhung.thuTuc[n.id] || !tsKhung.thuTuc[n.id].length) bad(`thiếu trình tự cho nhu cầu ${n.id}`);
    for (const b of tsKhung.thuTuc[n.id]) for (const c of b.cc || []) if (!tsKhung.canCu[c]) bad(`${n.id}: căn cứ "${c}" chưa khai báo`);
    for (const k of n.moRong) if (!tsKhung.khoi.some((x) => x.id === k)) bad(`${n.id}: khối "${k}" không tồn tại`);
  }
  // Mọi mảng căn cứ trong mã (dạng ['QD67', 'LDD']) phải có trong canCu
  const jsCc = [...rd('assets/js/tra-soat.js').matchAll(/\[((?:'[A-Z][A-Z0-9]+'(?:,\s*)?)+)\]/g)].flatMap((m) => m[1].match(/[A-Z][A-Z0-9]+/g));
  for (const c of new Set(jsCc)) if (!tsKhung.canCu[c]) bad(`assets/js/tra-soat.js dùng căn cứ "${c}" chưa khai báo`);
}
const tsData = { congBo: TRASOAT_CONGBO, khung: tsKhung };
write('tra-soat-nha-dat/index.html', fill(rd('templates/tra-soat.html'), { ...common, nav: navHtml('nav_trasoat'), canonical: abs('tra-soat-nha-dat/'), ogImage: abs('assets/images/og/trang-chu.jpg'),
  phienBan: esc(tsKhung.phienBan), congBo: TRASOAT_CONGBO ? '1' : '0',
  data: JSON.stringify(tsData).replace(/</g, '\\u003c'),
  robots: TRASOAT_CONGBO ? '' : '<meta name="robots" content="noindex, nofollow">\n',
  banner: TRASOAT_CONGBO ? '' : '<p class="ts-nhap no-print" role="status"><b>Bản xem thử, chưa công bố.</b> Trang không có trong menu và không được lập chỉ mục. Đơn giá dịch vụ đang là số tham khảo chờ Tú duyệt.</p>' }));

// Nút sang bộ tiêu chí chi tiết, đặt ngay sau "Thang Điểm Đánh Giá 1–5" (thang điểm tổng quan của Tú giữ nguyên, không liên quan đến bộ chi tiết)
const chenNutDanhGia = (slug, html) => {
  if (!DANHGIA_CONGBO || !(dgDuAn[slug] || dgDuAnBan[slug])) return html;
  const m = /Thang Điểm Đánh Giá 1–5<\/(p|h[23])>/.exec(html); if (!m) return html; const i = m.index;
  const nut = `<div class="p-cta-box"><p class="p-cta-t">Thang điểm trên là nhận định tổng quan của Tú</p><p class="p-cta-d">Muốn tự chấm dự án theo đúng hoàn cảnh của bạn — 6 chủ đề, từng câu hỏi kèm dữ kiện — rồi so với bản đánh giá chi tiết của Tú?</p><p><a class="p-cta" href="${BASE}danh-gia-du-an/?du-an=${slug}">Tự đánh giá chi tiết dự án này ›</a></p></div>\n`;
  const n = /<(h2|h3)\b|<p class="p-h2">/.exec(html.slice(i + m[0].length)); const j = n ? i + m[0].length + n.index : -1;
  return j < 0 ? html + nut : html.slice(0, j) + nut + html.slice(j);
};

// ── Trang bài
const profileScript = `<script defer src="${BASE}assets/js/project-route.js?v=${cfg.version}"></script>`;
const tplArticle = rd('templates/article.html');
for (const a of articles) {
  const canonical = abs(`${SECTION}/${a.slug}/`);
  const title = a.seoTitle || a.title;
  const desc = a.seoDescription || a.description;
  const ld = { '@context': 'https://schema.org', '@graph': [
    websiteNode(), personNode(),
    { '@type': 'WebPage', '@id': canonical, url: canonical, name: title, inLanguage: 'vi', isPartOf: { '@id': ENT.website }, breadcrumb: { '@id': canonical + '#breadcrumb' } },
    { '@type': 'Article', '@id': canonical + '#article', headline: title.slice(0, 110), description: desc, image: [ogUrl(a)], datePublished: a.publishedDate, dateModified: a.updatedDate, inLanguage: 'vi',
      author: { '@id': ENT.person }, publisher: { '@id': ENT.person }, isPartOf: { '@id': ENT.website }, mainEntityOfPage: { '@id': canonical }, articleSection: catById[a.category].title },
    crumbLd(a, canonical),
  ] };
  // Dữ liệu hỏi đáp (FAQPage) cho bài bật cờ `faqLd`: lấy đúng các câu hỏi đáp đang hiển thị trong thân bài (.faq-item)
  if (a.faqLd) {
    const plain = (s) => s.replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/\s+/g, ' ').trim();
    const qa = [...contents.get(a.slug).matchAll(/<div class="faq-q">([\s\S]*?)<\/div>\s*<div class="faq-a">([\s\S]*?)<\/div>\s*<\/div>/g)]
      .map((m) => ({ q: plain(m[1].replace(/<span class="faq-(num|arr)">[\s\S]*?<\/span>/g, '')), a: plain(m[2]) })).filter((x) => x.q && x.a);
    if (!qa.length) throw Error(`${a.slug}: bật faqLd nhưng không tìm thấy .faq-item`);
    ld['@graph'].push({ '@type': 'FAQPage', '@id': canonical + '#faq', isPartOf: { '@id': canonical }, inLanguage: 'vi',
      mainEntity: qa.map((x) => ({ '@type': 'Question', name: x.q, acceptedAnswer: { '@type': 'Answer', text: x.a } })) });
  }
  const withCta = ctaCats.has(a.category);
  // Màn mở đầu bằng clip (trường `introClip` = {src, poster}); chỉ bài có trường này mới nạp intro.css/intro.js
  const ic = a.introClip && /^assets\/clips\/[\w\/.-]+\.mp4$/.test(a.introClip.src || '') ? a.introClip : null;
  const introHead = ic ? `\n<link rel="stylesheet" href="${BASE}assets/css/intro.css?v=${cfg.version}"><script>document.documentElement.classList.add('intro-on')</script><noscript><style>#introClip{display:none!important}html.intro-on,html.intro-on body{overflow:auto!important}</style></noscript>` : '';
  const introBody = ic ? `<div id="introClip" role="dialog" aria-label="Clip giới thiệu dự án"><video playsinline preload="auto" poster="${BASE}${esc(ic.poster || '')}" src="${BASE}${esc(ic.src)}"></video><button type="button" class="intro-snd" aria-label="Bật/tắt tiếng">🔊</button><button type="button" class="intro-skip">Bỏ qua ›</button><div class="intro-bar"></div></div>\n<script src="${BASE}assets/js/intro.js?v=${cfg.version}" defer></script>\n` : '';
  const leadSnippet = (s) => `<meta name="lead-project" content="${s}"><link rel="stylesheet" href="${BASE}assets/lead/lead.css?v=${cfg.version}"><script src="${BASE}assets/lead/lead.js?v=${cfg.version}" defer></script><button type="button" data-lead-open style="position:fixed;right:14px;bottom:84px;z-index:9000;padding:11px 16px;border:0;border-radius:24px;background:#b8894a;color:#fff;font-weight:600;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.3)">Nhận tài liệu</button><a href="#" data-cookie-settings style="position:fixed;left:14px;bottom:84px;z-index:9000;font-size:11px;color:#9a9a9a">Cài đặt cookie</a>\n`;
  const profile = profiles[a.slug];
  let body = contents.get(a.slug);
  if(profile) body=body.replace(marker,()=>projectSummary(a.slug,profile,esc,TIMNHA_CONGBO,
    DANHGIA_CONGBO && (dgDuAn[a.slug] || dgDuAnBan[a.slug]) && !body.includes('Thang Điểm Đánh Giá 1–5')));
  const partial=partialTools[a.slug];
  if(partial){
    const block='<div class="np-detail hs-tools" data-hs="'+a.slug+'"><nav class="np-links" aria-label="Công cụ dự án">'+
      '<a data-hs-calc href="'+profileCalculator(partial)+'">Bản tính mẫu →</a>'+
      '<a data-hs-plan href="/assets/tools/'+a.slug+'-mat-bang/">Xem mặt bằng &amp; layout →</a></nav></div>';
    body=body.replace('<!-- project-links -->',()=>block);
    if(!body.includes('data-hs-plan'))throw Error('Thiếu liên kết '+a.slug);
  }
  if(profile||partial){
    const pictures=plates(a.slug,profile||partial,json,rd,esc);
    if(pictures){
      const anchor=body.includes('<!-- project-plates -->')?'<!-- project-plates -->':partial?'</nav></div>':'</nav>\n</div>';
      const pos=body.indexOf(anchor,body.indexOf('data-hs="'+a.slug+'"'));
      if(pos<0)throw Error('Thiếu vị trí bản vẽ '+a.slug);
      body=body.slice(0,pos)+(anchor.startsWith('<!--')?'':anchor)+pictures+body.slice(pos+anchor.length);
    }
  }
  const dec = decorate(a, body, withCta);
  write(`${SECTION}/${a.slug}/index.html`, fill(tplArticle, {
    ...common, introHead, introBody: introBody + (profile || partial ? profileScript : '') + (a.slug === 'norton-park' ? `<script defer src="${BASE}assets/js/norton-park.js?v=${cfg.version}"></script>` : ''), slug: a.slug, secNav: dec.secNav, aside: dec.aside, htmlClass: (dec.aside ? ' has-aside' : '') + themeCls(a), ctaBar: withCta ? ctaHtml : '', leadBlock: a.lead ? leadSnippet(a.slug) : '', bodyClass: (withCta ? ' has-cta' : '') + themeCls(a), pageTitle: esc(withSuffix(title)), nav: navHtml('nav_camnang'), ogTitle: esc(title), titleAttr: esc(a.title),
    description: esc(desc), canonical, ogImage: ogUrl(a), publishedDate: a.publishedDate, updatedDate: a.updatedDate,
    robots: a.status === 'published' ? '' : '<meta name="robots" content="noindex, follow">\n',
    accent: esc(a.accent), section: esc(a.section), breadcrumb: crumbHtml(a), content: chenNutDanhGia(a.slug, goLinkSaBan(renderContent(dec.html))), directoryLink: projectNav(a.slug), hubline: hubOf.has(a.slug) ? `\n<p class="p-hubline">Thuộc chủ đề: <a href="${BASE}${hubOf.get(a.slug).path}/">${esc(hubOf.get(a.slug).h1)}</a> — xem tất cả phân tích liên quan.</p>\n` : '', footer,
    jsonld: JSON.stringify(ld).replace(/</g, '\\u003c'),
  }));
}

// ── Trang riêng: hồ sơ tác giả + trang chủ đề (pillar)
const tplPage = rd('templates/page.html');
const pageUrls = [];
for (const pg of sitePages) {
  const url = `${BASE}${pg.path}/`, canonical = abs(`${pg.path}/`), title = pg.seoTitle;
  let body = '', typeLd, extra = {};
  if (pg.type === 'profile') {
    const links = [[au.youtube, 'Kênh YouTube @nguyenanhtu.kienphat'], [au.facebook, 'Trang Facebook cá nhân'], [au.fanpage, 'Facebook Fanpage'], ...(au.sameAs || []).map((u) => [u, u])].filter((x) => /^https:\/\//.test(x[0] || ''));
    body = `<h1 class="p-h1">${esc(pg.h1)}</h1>
<div class="p-who"><img src="${BASE}assets/images/site/avatar-96.webp" width="96" height="96" alt="Nguyễn Anh Tú" decoding="async"><p class="p-lead" style="margin:0">Tư vấn bất động sản · ${esc(au.role)}</p></div>
<p class="p-p">Tôi làm trong lĩnh vực bất động sản hơn 10 năm, tập trung vào thị trường Đông Nam Bộ: Bình Dương, Đồng Nai, Long An và Bà Rịa – Vũng Tàu. Tôi phân tích quy hoạch và phát triển đô thị để người đọc hiểu đúng thị trường và nhìn rõ giá trị thật của từng khu vực, từng dự án.</p>
<h2 class="p-h2">Đọc gì ở đây</h2>
<ul class="p-linklist">
${(sitePages.filter((x) => x.type === 'hub').map((h) => `<li><a href="${BASE}${h.path}/">${esc(h.h1)}</a> — ${esc(h.description)}</li>`)).join('\n')}
<li><a href="${BASE}">Cẩm Nang Bất Động Sản Đông Nam Bộ</a> — toàn bộ chương và dự án chọn lọc.</li>
</ul>
<h2 class="p-h2">Kênh chính thức</h2>
<ul class="p-linklist">
${links.map((x) => `<li><a href="${esc(x[0])}" target="_blank" rel="me noopener">${esc(x[1])}</a></li>`).join('\n')}
</ul>
<h2 class="p-h2">Liên hệ</h2>
<p class="p-p">Hotline và Zalo: <a href="tel:${au.phone.replace('+84', '0')}" style="color:var(--pc)">${esc(au.phoneDisplay)}</a> · <a href="${esc(au.zalo)}" target="_blank" rel="noopener" style="color:var(--pc)">Nhắn Zalo</a></p>`;
    typeLd = { '@type': ['WebPage', 'ProfilePage'], mainEntity: { '@id': ENT.person } };
  } else {
    const flat = [];
    const regional = pg.source === 'project-directory';
    const resources=regional?[
      ['assets/tools/ban-do-du-an-hcm/','Dự án và metro'],['assets/tools/ban-do-quy-hoach/','Tờ quy hoạch'],
      ['atlas-viet-nam/','Atlas Việt Nam'],['atlas/','World Atlas'],['chi-so-do-thi/','Chỉ số đô thị'],
      ...(TIMNHA_CONGBO?[['tim-nha/','So sánh dự án']]:[]),
      ...(DANHGIA_CONGBO?[['danh-gia-du-an/','Đánh giá']]:[]),
      ...(TRASOAT_CONGBO?[['tra-soat-nha-dat/','Tra soát']]:[]),['ban-tinh-tai-chinh/','Bản tính tài chính']
    ]:[];
    const topics=regional?'<nav class="nat-related" aria-label="Chọn vùng">'+pg.groups.map((g,i)=>`<a href="#vung-${i+1}">${esc(g.title)} (${g.items.length})</a>`).join('')+'</nav>':'';
    const groupsHtml = pg.groups.map((g,i) => `<h2 class="p-h2"${regional?` id="vung-${i+1}" style="scroll-margin-top:90px"`:''}>${esc(g.title)}</h2>\n${g.items.map((sl) => { const a = bySlug.get(sl); flat.push(a); return `<div class="p-card"><p><a href="${artUrl(sl)}">${esc(a.title)}</a><br>${esc(a.description)}</p></div>`; }).join('\n')}`).join('\n');
    body = `<h1 class="p-h1">${esc(pg.h1)}</h1>
<p class="p-lead">${esc(pg.lead)}</p>
${pg.context ? `<p class="p-p">${esc(pg.context)}</p>` : ''}
${resources.length?'<nav class="nat-related" aria-label="Công cụ tra cứu">'+resources.map(([url,label])=>`<a href="${BASE}${url}">${label}</a>`).join('')+'</nav>':''}
${topics}
${groupsHtml}`;
    typeLd = { '@type': ['WebPage', 'CollectionPage'] };
    extra = { mainEntity: { '@type': 'ItemList', itemListElement: flat.map((a, i) => ({ '@type': 'ListItem', position: i + 1, url: abs(`${SECTION}/${a.slug}/`), name: a.title })) } };
  }
  const ld = { '@context': 'https://schema.org', '@graph': [websiteNode(), personNode(),
    { ...typeLd, '@id': canonical, url: canonical, name: title, description: pg.description, inLanguage: 'vi', isPartOf: { '@id': ENT.website }, breadcrumb: { '@id': canonical + '#breadcrumb' }, dateModified: pg.updatedDate, ...extra },
    { '@type': 'BreadcrumbList', '@id': canonical + '#breadcrumb', itemListElement: [{ '@type': 'ListItem', position: 1, name: 'Trang chủ', item: abs('') }, { '@type': 'ListItem', position: 2, name: pg.h1, item: canonical }] }] };
  const crumb = `<nav class="p-crumb" aria-label="Breadcrumb"><ol><li><a href="${BASE}">Trang chủ</a></li><li><span aria-current="page">${esc(pg.h1)}</span></li></ol></nav>\n`;
  write(`${pg.path}/index.html`, fill(tplPage, { ...common, slug: pg.path, secNav: '', aside: '', htmlClass: '', ctaBar: '', bodyClass: '', pageTitle: esc(withSuffix(title)), nav: navHtml('nav_camnang'), ogTitle: esc(title), titleAttr: esc(pg.h1),
    description: esc(pg.description), canonical, ogImage: abs('assets/images/og/trang-chu.jpg'), ogType: pg.type === 'profile' ? 'profile' : 'website', robots: '', accent: '#c8993a', section: esc(pg.type === 'profile' ? 'Tác giả' : 'Chủ đề'),
    breadcrumb: crumb, content: body, footer, jsonld: JSON.stringify(ld).replace(/</g, '\\u003c') }));
  pageUrls.push({ loc: canonical, lastmod: pg.updatedDate });
}

// ── Trang chủ: menu render sẵn (HTML tĩnh, không cần JS để hiển thị)
const S = { star: 'border:1px solid rgba(200,153,58,.55);color:var(--nat-project-star,#e6c47a);background:rgba(200,153,58,.08)', norm: 'border:1px solid var(--border-2);color:var(--text-2);background:rgba(255,255,255,.02)' };
function chapterHtml(c) {
  const nZones = c.layout === 'zones' ? c.items.length : 0;
  const nProjects = nZones ? new Set(c.items.flatMap(it => (it.projects || []).map(p => p.article))).size : 0;
  const tagline = nZones ? `${nZones} vùng chức năng · ${nProjects} dự án · ⭐ vùng & dự án tác giả đề xuất` : c.tagline;
  const badge = nZones ? `${nZones} vùng · ${nProjects} dự án` : c.badge;
  const rows = c.items.map((it) => {
    const a = bySlug.get(it.article); const t = `${a.logo ? `<img class="dev-logo" src="${BASE}${a.logo}" alt="" loading="lazy" decoding="async"> ` : a.icon ? a.icon + ' ' : ''}${esc(a.title)}`;
    if (c.layout !== 'zones') return `<a class="art-row xl-b" href="${artUrl(a.slug)}"><div class="art-title${a.logo ? ' has-logo' : ''}">${t}</div><div class="art-sub">${esc(a.subtitle)}</div><div class="art-arrow">›</div></a>`;
    const hl = it.highlight ? ' style="border-color:rgba(200,153,58,.25);background:rgba(200,153,58,.04)"' : '';
    const star = it.star ? ' <span style="color:#c8993a;font-size:13px">⭐</span>' : '';
    let row = `<a class="art-row xl-b" href="${artUrl(a.slug)}"${hl}><div style="font-family:'Cormorant Garamond',serif;font-size:13px;color:var(--muted);width:22px;flex-shrink:0">${esc(it.num || '')}</div><div style="flex:1;min-width:0"><div class="art-title">${t}${star}</div><div class="art-sub">${esc(a.subtitle)}</div></div><div class="art-arrow">›</div></a>`;
    if (it.projects && it.projects.length) {
      row += '\n<div style="padding:0 16px 10px 54px;margin-top:-2px">' + it.projects.map((p) => {
        const pa = bySlug.get(p.article);
        return `<a class="xl-i" href="${artUrl(pa.slug)}" style="cursor:pointer;display:inline-block;font-size:11px;padding:3px 9px;border-radius:12px;margin:0 5px 6px 0;${p.star ? S.star : S.norm}">${p.star ? '⭐ ' : ''}${esc(p.label || pa.title)}</a>`;
      }).join('') + '</div>';
    }
    return row;
  }).join('\n');
  return `  <!-- CH ${String(c.ch).padStart(2, '0')} — ${esc(c.title)} -->
  <div class="chapter" data-ch="${c.ch}" id="${c.id}">
    <div class="ch-header" role="button" tabindex="0" aria-expanded="false" aria-controls="ch-body-${c.ch}" onclick="toggleCh(${c.ch})" ontouchstart="">
      <div class="ch-num">${esc(c.num)}</div><div class="ch-icon">${c.icon}</div>
      <div class="ch-info">
        <div class="ch-title">${esc(c.title)}</div>
        <div class="ch-tagline">${esc(tagline)}</div>
      </div>
      <div class="ch-meta">
        <div class="ch-badge">${esc(badge)}</div>
        <div class="ch-btn">+</div>
      </div>
    </div>
    <div class="ch-body" id="ch-body-${c.ch}">
${rows}
    </div>
  </div>
`;
}
const homeLd = { '@context': 'https://schema.org', '@graph': [websiteNode(), personNode()] };
write('index.html', fill(rd('templates/home.html'), {
  ...common, nav: navHtml('nav_camnang'), title: esc(cfg.siteTitle), description: esc(cfg.siteDescription), canonical: abs(''),
  ogImage: abs('assets/images/og/trang-chu.jpg'), header, authorPanel, quickTimNha: TIMNHA_CONGBO ? `<a href="${BASE}tim-nha/"><strong>Tìm nhà &amp; sa bàn 3D</strong><small>Chọn dự án, xem giỏ hàng, ký gửi</small></a>` : '', chapters: categories.map(chapterHtml).join('\n'),
  jsonld: JSON.stringify(homeLd).replace(/</g, '\\u003c'),
}));
write('404.html', fill(rd('templates/404.html'), { ...common, nav: navHtml('') }));

// ── Search index nhẹ (chỉ metadata) + bảng chuyển ID v57 → slug
const idx = { v: cfg.version, items: [], legacy: {} };
for (const a of articles) {
  if (a.legacy && a.legacy.panelId) idx.legacy[a.legacy.panelId] = a.slug;
  if (a.status === 'archived') continue;
  const c = catById[a.category];
  idx.items.push({ s: a.slug, t: a.title, i: a.icon || '', u: a.subtitle || '', k: (a.searchKeywords || '').slice(0, 700), c: c.title, n: c.ch, x: a.accent });
}
write('data/search-index.json', JSON.stringify(idx));


// ── Ấn phẩm theo kỳ
const pubUrls = [];
const tplPubIndex = rd('templates/publication-index.html'), tplPubIssue = rd('templates/publication-issue.html');
const fmtDate = (d) => d ? d.split('-').reverse().join('/') : '';
const pubFooter = `<footer class="publication-footer">${esc(au.role)} &nbsp; / &nbsp; <a href="tel:${au.phone.replace('+84', '0')}">${esc(au.phoneDisplay)}</a> &nbsp; / &nbsp; <a href="${esc(au.zalo)}">Liên hệ Zalo</a></footer>`;
function externalizeBase64(html, outDir, urlBase) {
  let n = 0;
  return html.replace(/data:image\/(png|jpe?g|webp|gif|svg\+xml);base64,([A-Za-z0-9+/=\s]+)/g, (m, type, b64) => {
    const ext = type.startsWith('svg') ? 'svg' : type.replace('jpeg', 'jpg');
    const buf = Buffer.from(b64.replace(/\s/g, ''), 'base64');
    const hash = crypto.createHash('md5').update(buf).digest('hex').slice(0, 8); // tên theo nội dung → đổi ảnh/thứ tự không bị cache cũ
    const name = `hinh-${String(++n).padStart(2, '0')}-${hash}.${ext}`;
    fs.writeFileSync(path.join(outDir, name), buf);
    return urlBase + name;
  });
}
for (const sec of pubSections) {
  const secUrl = `${BASE}${sec.path}/`;
  const journal = sec.path === 'nhat-san';
  const showCover = journal || sec.cover !== false;
  function journalCover(issue) {
    const custom = 'assets/images/nhat-san/' + issue.date + '.jpg';
    if (fs.existsSync(path.join(ROOT, custom))) return BASE + custom;
    const image = issue.cover || issue.pages[0];
    return BASE + (image ? sec.path + '/' + issue.slug + '/' + encodeURI(image) : 'assets/images/og/trang-chu.jpg');
  }
  function journalMeta(html, issue, canonical) {
    const img = SITE + journalCover(issue);
    const title = esc(issue.title), desc = esc(issue.desc || sec.description);
    const meta = [
      ['og:image',img], ['og:image:alt',title], ['og:title',title], ['og:description',desc], ['og:url',canonical],
      ['twitter:card','summary_large_image'], ['twitter:image',img], ['twitter:image:alt',title]
    ];
    if (img.includes('/assets/images/nhat-san/')) meta.push(['og:image:width','1200'],['og:image:height','675'],['og:image:type','image/jpeg']);
    return html.replace(/<head\b[^>]*>[\s\S]*?<\/head>/i, head => head
      .replace(/<meta\b[^>]*\b(?:name|property)\s*=\s*["'](?:og:(?:image(?::[^"']+)?|url|title|description)|twitter:(?:image(?::[^"']+)?|card))["'][^>]*>/gi,'')
      .replace(/<\/head>/i, () => meta.map(([k,v]) => `<meta ${k.startsWith('og:')?'property':'name'}="${k}" content="${v}">`).join('\n')+'\n</head>'));
  }
  const listed = sec.issues.filter((i) => i.published);
  // 2.17.0: mục "trang đơn" (direct:true) — không chia kỳ, không thư viện: địa chỉ mục /<path>/ chính là trang nội dung (file .html duy nhất trong kỳ đầu tiên)
  if (sec.direct) {
    const is = sec.issues.find((i) => i.html);
    if (!is) throw new Error(`publications/${srcName}: mục direct cần 1 kỳ có file .html`);
    const out = path.join(DIST, sec.path); fs.mkdirSync(out, { recursive: true });
    if (is.cover) fs.copyFileSync(path.join(is.dir, is.cover), path.join(out, is.cover));
    let docHtml = externalizeBase64(fs.readFileSync(path.join(is.dir, is.html), 'utf8'), out, secUrl);
    const ogImg = is.cover ? SITE + secUrl + encodeURI(is.cover) : abs('assets/images/og/trang-chu.jpg');
    const tags = `<meta property="og:type" content="website">\n<meta property="og:site_name" content="${esc(cfg.siteName)}">\n<meta property="og:title" content="${esc(sec.pageTitle)}">\n<meta property="og:description" content="${esc(sec.description)}">\n<meta property="og:url" content="${SITE + secUrl}">\n<meta property="og:image" content="${ogImg}">\n<meta name="twitter:card" content="summary_large_image">\n<link rel="canonical" href="${SITE + secUrl}">\n` + (is.published ? '' : '<meta name="robots" content="noindex, nofollow">\n');
    docHtml = docHtml.replace(/<\/head>/i, tags + '</head>');
    // 2.19.0: __BUILD_DATE__ → ngày dựng bản (giờ Việt Nam, YYYY-MM-DD); trang dùng để hiện "Trang được cập nhật lần cuối"
    docHtml = docHtml.replace(/__BUILD_DATE__/g, new Date().toLocaleDateString('sv-SE', { timeZone: 'Asia/Ho_Chi_Minh' }));
    { const d = fitDesc(is.desc) || fitDesc(sec.description), canon = (docHtml.match(/<link\s+rel=["']canonical["']\s+href=["']([^"']+)/i) || [])[1] || SITE + secUrl;
      docHtml = headSeo(docHtml, { description: d, ld: pubLd({ canonical: canon, name: is.title || sec.title, description: d, image: ogImg, date: is.date, article: true,
        crumbs: [{ name: 'Trang chủ', url: abs('') }, { name: is.title || sec.title, url: canon }] }) }); }
    write(`${sec.path}/index.html`, docHtml);
    if (is.published) pubUrls.push({ loc: SITE + secUrl, lastmod: is.date });
    continue;
  }
  for (const is of sec.issues) {
    const rel = `${sec.path}/${is.slug}/`, url = BASE + rel, out = path.join(DIST, rel);
    fs.mkdirSync(out, { recursive: true });
    for (const f of [is.cover, ...is.pdfs, ...is.pages].filter(Boolean)) fs.copyFileSync(path.join(is.dir, f), path.join(out, f));
    let actions = '';
    if (is.html) {
      fs.mkdirSync(path.join(out, 'doc'), { recursive: true });
      const raw = fs.readFileSync(path.join(is.dir, is.html), 'utf8');
      let docHtml = externalizeBase64(raw, path.join(out, 'doc'), `${url}doc/`);
      // 2.10.1: bản đọc thiếu thẻ chia sẻ thì thêm og:image (bia.jpg của kỳ, không có thì ảnh trang chủ) + og:title/description/url + canonical, để link /doc/ dán lên Facebook/Zalo có ảnh
      if (!/property=["']og:image["']/i.test(docHtml)) {
        const ogImg = is.cover ? SITE + url + encodeURI(is.cover) : abs('assets/images/og/trang-chu.jpg');
        const tags = `<meta property="og:type" content="website">\n<meta property="og:site_name" content="${esc(cfg.siteName)}">\n${/property=["']og:title["']/i.test(docHtml) ? '' : `<meta property="og:title" content="${esc(is.title)}">\n`}<meta property="og:description" content="${esc(is.desc || sec.description)}">\n<meta property="og:url" content="${SITE + url}doc/">\n<meta property="og:image" content="${ogImg}">\n<meta name="twitter:card" content="summary_large_image">\n` + (/rel=["']canonical["']/i.test(docHtml) ? '' : `<link rel="canonical" href="${SITE + url}doc/">\n`);
        docHtml = docHtml.replace(/<\/head>/i, tags + '</head>');
      }
      { const d = fitDesc(is.desc) || fitDesc(sec.description), canon = (docHtml.match(/<link\s+rel=["']canonical["']\s+href=["']([^"']+)/i) || [])[1] || SITE + url + 'doc/';
        const img = journal ? SITE + journalCover(is) : is.cover ? SITE + url + encodeURI(is.cover) : abs('assets/images/og/trang-chu.jpg');
        docHtml = headSeo(docHtml, { description: d, ld: pubLd({ canonical: canon, name: is.title, description: d, image: img, date: is.date, article: true,
          crumbs: [{ name: 'Trang chủ', url: abs('') }, { name: sec.title, url: SITE + secUrl }, { name: is.title, url: canon }] }) }); }
      if (journal) {
        docHtml = journalMeta(docHtml, is, SITE + url + 'doc/');
        docHtml = docHtml.replace(/<body\b[^>]*>/i, tag => tag + `<a href="${secUrl}" aria-label="Thư viện Nhật san" style="display:block;width:min(90%,420px);margin:22px auto"><img src="${journalCover(is)}" alt="Bìa ${esc(is.title)}" style="display:block;width:100%;height:auto;border-radius:8px"></a>`);
      }
      fs.writeFileSync(path.join(out, 'doc', 'index.html'), docHtml);
      actions += `<a class="pub-btn" href="${url}doc/">Đọc trực tuyến →</a>`;
    }
    for (const f of is.pdfs) actions += `<a class="pub-btn pub-btn-ghost" href="${url}${encodeURI(f)}" target="_blank" rel="noopener">Tải PDF${is.pdfs.length > 1 ? ' · ' + esc(f) : ''} ↓</a>`;
    const pagesHtml = is.pages.map((f, i) => `<img class="pub-page" src="${url}${encodeURI(f)}" alt="${esc(is.title)} — trang ${i + 1}" loading="${i ? 'lazy' : 'eager'}" decoding="async">`).join('\n');
    const og = journal ? SITE + journalCover(is) : is.cover ? SITE + url + encodeURI(is.cover) : abs('assets/images/og/trang-chu.jpg');
    const desc = is.desc || sec.description;
    write(`${rel}index.html`, fill(tplPubIssue, { ...common, nav: navHtml(sec.navKey), pageTitle: esc(`${is.title} — ${sec.title} | ${cfg.titleSuffix}`),
      description: esc(desc), canonical: SITE + url, ogImage: og, robots: is.published ? '' : '<meta name="robots" content="noindex, nofollow">\n',
      label: esc(sec.label), secTitle: esc(sec.title), secUrl, title: esc(is.title), meta: esc([is.number ? 'Số ' + is.number : '', fmtDate(is.date)].filter(Boolean).join(' · ')),
      desc: esc(is.teaser || is.desc), cover: journal ? `<img class="pub-cover" style="width:100%;object-fit:contain" src="${journalCover(is)}" alt="Bìa ${esc(is.title)}">` : is.cover && showCover ? `<img class="pub-cover" src="${url}${encodeURI(is.cover)}" alt="Bìa ${esc(is.title)}" decoding="async">` : '',
      draft: is.published ? '' : '<div class="pub-draft">BẢN NHÁP — chỉ bạn có đường dẫn này mới xem được. Đổi <b>trang-thai: cong-bo</b> trong info.txt để công bố.</div>',
      actions, pages: pagesHtml, footer: pubFooter, jsonld: pubLd({ canonical: SITE + url, name: is.title, description: desc, image: og, date: is.date, article: true,
        crumbs: [{ name: 'Trang chủ', url: abs('') }, { name: sec.title, url: SITE + secUrl }, { name: is.title, url: SITE + url }] }) }));
    if (journal) {
      const file = path.join(out, 'index.html');
      write(rel + 'index.html', journalMeta(fs.readFileSync(file, 'utf8'), is, SITE + url));
    }
    if (is.published) { pubUrls.push({ loc: SITE + url, lastmod: is.date }); if (is.html) pubUrls.push({ loc: SITE + url + 'doc/', lastmod: is.date }); }
  }
  const metaOf = (is) => esc([is.number ? 'Số ' + is.number : '', fmtDate(is.date)].filter(Boolean).join(' · '));
  // 2.10.0: kỳ chỉ có bản đọc HTML (không PDF, không ảnh trang) → thẻ thư viện mở thẳng bản đọc: menu → thẻ = 2 lần nhấp (trước đây 3). Trang giới thiệu kỳ vẫn giữ nguyên URL để chia sẻ.
  const cardHref = (is) => `${BASE}${sec.path}/${is.slug}/${is.html && !is.pdfs.length && !is.pages.length ? 'doc/' : ''}`;
  const cards = listed.map((is, i) => journal
    ? `<a class="pub-card pub-card-text" style="display:flex;align-items:center;flex-wrap:wrap" href="${cardHref(is)}"><img style="flex:1 1 290px;min-width:0;aspect-ratio:16/9;object-fit:contain" src="${journalCover(is)}" alt="Bìa ${esc(is.title)}" loading="${i?'lazy':'eager'}" decoding="async"><div class="pub-card-body" style="flex:1.5 1 355px;min-width:0;font-family:system-ui,sans-serif"><div class="pub-card-meta">${metaOf(is)}</div><h2 class="pub-card-title" style="font:650 22px/1.4 system-ui,sans-serif">${esc(is.title)}</h2><p class="pub-card-excerpt">${esc(is.teaser || is.desc)}</p><span class="pub-card-more">Đọc Nhật san →</span></div></a>`
    : showCover
    ? `<a class="pub-card" href="${cardHref(is)}">${is.cover ? `<img src="${BASE}${sec.path}/${is.slug}/${encodeURI(is.cover)}" alt="" loading="lazy" decoding="async">` : '<div class="pub-card-nocover">' + esc(sec.title) + '</div>'}<div class="pub-card-body"><div class="pub-card-meta">${metaOf(is)}</div><div class="pub-card-title">${esc(is.title)}</div></div></a>`
    : `<a class="pub-card pub-card-text" href="${cardHref(is)}"><div class="pub-card-body"><div class="pub-card-meta">${metaOf(is)}</div><h2 class="pub-card-title">${esc(is.title)}</h2>${(is.teaser || is.desc) ? `<p class="pub-card-excerpt">${esc(is.teaser || is.desc)}</p>` : ''}<span class="pub-card-more">Đọc ${esc(sec.title.toLowerCase())} →</span></div></a>`).join('\n');
  const library = listed.length
    ? `<section class="edition-list"><div class="pub-label">THƯ VIỆN ẤN PHẨM</div><div class="pub-grid${showCover && !journal ? '' : ' pub-list'}">${cards}</div></section>`
    : `<section class="edition-empty"><div class="pub-label">THƯ VIỆN ẤN PHẨM</div><h2>Chưa có ấn phẩm được công bố</h2><p>Các kỳ phát hành sẽ xuất hiện tại đây cùng ảnh bìa, ngày phát hành và đường dẫn đọc hoặc tải về.</p></section>`;
  write(`${sec.path}/index.html`, fill(tplPubIndex, { ...common, nav: navHtml(sec.navKey), pageTitle: esc(sec.pageTitle), description: esc(sec.description),
    canonical: SITE + secUrl, ogImage: abs('assets/images/og/trang-chu.jpg'), label: esc(sec.label), title: esc(sec.title), intro: esc(sec.description), library, footer: pubFooter,
    jsonld: pubLd({ canonical: SITE + secUrl, name: sec.pageTitle, description: sec.description, pageType: 'CollectionPage', crumbs: [{ name: 'Trang chủ', url: abs('') }, { name: sec.title, url: SITE + secUrl }] }) }));
  if (journal && listed.length) {
    const file = sec.path + '/index.html';
    write(file, journalMeta(fs.readFileSync(path.join(DIST, file),'utf8'), { ...listed[0], title: sec.pageTitle, desc: sec.description }, SITE + secUrl));
  }
  pubUrls.push({ loc: SITE + secUrl });
}

// ── YouTube (2.85.0): trang /youtube/ liệt kê video trên kênh; dữ liệu data/youtube.json; khung dùng lại thư viện ấn phẩm (pub-grid/pub-card)
const ytData = json('data/youtube.json');
const ytCards = ytData.videos.map((v, i) => {
  const id = (String(v.url || '').match(/(?:v=|youtu\.be\/)([\w-]{11})/) || [])[1];
  if (!id) { errors.push(`youtube.json: link không có mã video (mục ${i + 1}): ${v.url}`); return ''; }
  const title = v.title || `Video ${i + 1}`;
  return `<a class="pub-card" href="${esc(v.url)}" target="_blank" rel="noopener"><img src="https://i.ytimg.com/vi/${id}/hqdefault.jpg" alt="${esc(title)}" width="480" height="360" loading="lazy" decoding="async" style="aspect-ratio:16/9"><div class="pub-card-body"><div class="pub-card-meta">VIDEO ${String(i + 1).padStart(2, '0')}</div><div class="pub-card-title">${esc(title)}</div>${v.desc ? `<p class="pub-card-excerpt">${esc(v.desc)}</p>` : ''}<span class="pub-card-more">Xem trên YouTube ↗</span></div></a>`;
}).filter(Boolean).join('\n');
write('youtube/index.html', fill(tplPubIndex, { ...common, nav: navHtml('nav_youtube'), pageTitle: esc(`YouTube | ${au.name}`), description: esc(`Video phân tích bất động sản trên kênh YouTube @nguyenanhtu.kienphat, mỗi video có link xem trực tiếp.`),
  canonical: abs('youtube/'), ogImage: abs('assets/images/og/trang-chu.jpg'), label: esc('VIDEO · KÊNH @NGUYENANHTU.KIENPHAT'), title: esc('YouTube'),
  intro: esc(`Các video trên kênh YouTube của ${au.name}. Bấm vào từng video để xem trực tiếp trên YouTube.`),
  library: `<section class="edition-list"><div class="pub-label">DANH SÁCH VIDEO</div><div class="pub-grid">${ytCards}</div></section>`, footer: pubFooter,
  jsonld: pubLd({ canonical: abs('youtube/'), name: `YouTube | ${au.name}`, description: `Video phân tích bất động sản trên kênh YouTube @nguyenanhtu.kienphat, mỗi video có link xem trực tiếp.`, pageType: 'CollectionPage', crumbs: [{ name: 'Trang chủ', url: abs('') }, { name: 'YouTube', url: abs('youtube/') }] }) }));
pubUrls.push({ loc: abs('youtube/') });

// ── SEO: sitemap, robots; hosting: _headers (Cloudflare Pages / Netlify)
const pub = articles.filter((a) => a.status === 'published');
write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n` +
  [`  <url><loc>${abs('')}</loc></url>`, ...pageUrls.map((u) => `  <url><loc>${u.loc}</loc><lastmod>${u.lastmod}</lastmod></url>`), ...pubUrls.map((u) => `  <url><loc>${u.loc}</loc>${u.lastmod ? `<lastmod>${u.lastmod}</lastmod>` : ''}</url>`), ...(TIMNHA_CONGBO ? [`  <url><loc>${abs('tim-nha/')}</loc></url>`] : []), ...(DANHGIA_CONGBO ? [`  <url><loc>${abs('danh-gia-du-an/')}</loc><lastmod>${dgKhung.ngay}</lastmod></url>`] : []), ...(TRASOAT_CONGBO ? [`  <url><loc>${abs('tra-soat-nha-dat/')}</loc><lastmod>${tsKhung.ngay}</lastmod></url>`] : []), ...pub.map((a) => `  <url><loc>${abs(`${SECTION}/${a.slug}/`)}</loc><lastmod>${a.updatedDate}</lastmod></url>`)].join('\n') + '\n</urlset>\n');
write('robots.txt', `User-agent: *\nAllow: /\nDisallow: /kho/\nDisallow: /api/\n\nSitemap: ${abs('sitemap.xml')}\n`);
write('_headers', `/assets/css/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/js/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/images/*\n  Cache-Control: public, max-age=2592000\n/data/*\n  Cache-Control: public, max-age=300\n/assets/lead/*\n  Cache-Control: public, max-age=0, must-revalidate\n/assets/vendor/*\n  Cache-Control: public, max-age=2592000\n/*.html\n  Cache-Control: public, max-age=0, must-revalidate\n/cam-nang/*\n  Cache-Control: public, max-age=0, must-revalidate\n`);

// Chuyển hướng: _redirects (301, Cloudflare Pages/Netlify) + trang chuyển hướng tĩnh dự phòng cho host không đọc _redirects.
// Không có mục nào trong data/redirects.json thì KHÔNG sinh _redirects (không tạo redirect giả).
for (const r of redirectList) {
  if (!r.slugTo && !fs.existsSync(path.join(DIST, r.to.replace(/\/$/, ''), 'index.html')) && !fs.existsSync(path.join(DIST, r.to))) throw new Error(`redirects.json: đích ${r.to} không tồn tại trong bản build`);
  if (fs.existsSync(path.join(DIST, r.from, 'index.html'))) throw new Error(`redirects.json: nguồn ${r.from} đang là trang thật — không thể chuyển hướng`);
  const to = SITE + r.to;
  write(`${r.from.replace(/^\//, '')}index.html`, `<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Đang chuyển…</title><link rel="canonical" href="${to}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=${to}"></head><body><a href="${to}">${to}</a></body></html>`);
}
if (redirectList.length) write('_redirects', redirectList.flatMap((r) => [`${r.from.replace(/\/$/, '')} ${r.to} 301`, `${r.from} ${r.to} 301`]).join('\n') + '\n');
// Gắn nút quay về cho các công cụ được hồ sơ sử dụng.
buildTools({profiles:toolProfiles,bySlug,rd,json,write,esc,version:cfg.version,dist:DIST});
const calcTools=new Map(Object.entries(toolProfiles).filter(([,p])=>p.plan&&!p.mode).map(([k,p])=>[profileCalculator(p).split('?')[0].slice(1)+'index.html',k]));
const linkedTools=new Set(['assets/tools/habitat-sa-ban/index.html','assets/tools/vung-thu-thiem/index.html','assets/tools/vung-trung-tam/index.html','tim-nha/index.html','ban-tinh-tai-chinh/index.html','danh-gia-du-an/index.html']);
for(const slug of Object.keys(toolProfiles)){
  const html=fs.readFileSync(path.join(DIST,SECTION,slug,'index.html'),'utf8');
  for(const [,url] of html.matchAll(/href="(\/assets\/tools\/[^"?#]+)/g)){
    const dest=url.slice(1)+(url.endsWith('/')?'index.html':'');
    if(dest.endsWith('.html')) linkedTools.add(dest);
  }
}
for(const file of linkedTools){
  const output=path.join(DIST,file);
  const page=fs.readFileSync(output,'utf8');
  const pos=page.toLowerCase().lastIndexOf('</body>');
  if(pos<0)throw Error('Thiếu thẻ body ở '+file);
  const bridge=calcTools.has(file)?'<script defer data-slug="'+calcTools.get(file)+'" src="/assets/js/project-calculator.js?v='+cfg.version+'"></script>':'';
  write(file,page.slice(0,pos)+bridge+profileScript+page.slice(pos));
}
// ── Đo lường (PostHog, Tú duyệt 27/12/2026): chèn thẻ cấu hình + assets/js/do-luong.js vào mọi trang HTML khi đã có khóa.
// Bỏ qua trang chuyển hướng (meta refresh). Không có khóa thì không chèn gì.
{
  const dl = cfg.doLuong || {};
  const key = String(dl.posthogKey || '').trim(), host = String(dl.posthogHost || 'https://us.i.posthog.com').trim();
  if (key) {
    if (!/^phc_[A-Za-z0-9]+$/.test(key)) throw Error('site.config.json > doLuong.posthogKey phải có dạng phc_…');
    if (!/^https:\/\/[a-z0-9.-]+\.posthog\.com$/.test(host)) throw Error('site.config.json > doLuong.posthogHost phải là https://us.i.posthog.com hoặc https://eu.i.posthog.com');
    const tag = `<meta name="do-luong" data-key="${key}" data-host="${host}"><script defer src="${BASE}assets/js/do-luong.js?v=${cfg.version}"></script>\n`;
    let n = 0;
    const walk = (dir) => { for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, e.name);
      if (e.isDirectory()) { walk(p); continue; }
      if (!e.name.endsWith('.html')) continue;
      const html = fs.readFileSync(p, 'utf8');
      if (/http-equiv="refresh"/i.test(html) || html.includes('name="do-luong"')) continue;
      const i = html.toLowerCase().indexOf('</head>');
      if (i < 0) continue;
      fs.writeFileSync(p, html.slice(0, i) + tag + html.slice(i)); n++;
    } };
    walk(DIST);
    console.log(`✓ Đo lường PostHog: chèn vào ${n} trang`);
  }
}
// ── Khoá Maps và sa bàn 3D (PROJECT_RULES §21). --khong-khoa chỉ dùng khi chạy kiểm thử sa bàn trên máy.
if (process.argv.includes('--khong-khoa')) console.log('! Bản kiểm thử, KHÔNG khoá Maps và 3D');
else khoaCongCu({ dist: DIST, version: cfg.version, esc });
const sizeOf = (p) => (fs.statSync(path.join(DIST, p)).size / 1024).toFixed(1) + ' KB';
console.log(`✓ Build xong → dist/  (trang chủ ${sizeOf('index.html')}, search index ${sizeOf('data/search-index.json')}, ${articles.length} trang bài)`);
