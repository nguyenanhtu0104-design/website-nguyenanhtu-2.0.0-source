# PROJECT_RULES.md — Hiến pháp dự án Cẩm Nang BĐS 2.0

> **Mọi AI (Claude, ChatGPT, hay bất kỳ ai) PHẢI đọc hết file này trước khi sửa bất cứ thứ gì.**
> File này thay thế toàn bộ lịch sử chat. Nếu lịch sử chat mâu thuẫn với file này, file này thắng.
> Chỉ Nguyễn Anh Tú (chủ dự án) được quyết định thay đổi các nguyên tắc ở đây. Khi Tú duyệt thay đổi, ghi lại vào mục 14.

- Website: **https://nguyenanhtu.vn**
- Nguồn chân lý duy nhất: **repo GitHub, nhánh `main`**. Không làm việc trên bản sao cũ, file HTML cũ hay file zip cũ.
- Phiên bản hiện tại: xem `site.config.json` → `version` và `CHANGELOG.md`.

---

## 1. Kiến trúc — nguyên tắc cốt lõi

**CODE ≠ DATA ≠ CONTENT ≠ MEDIA.** Bốn lớp nằm ở bốn nơi riêng, không bao giờ trộn lẫn.

| Lớp | Vị trí | Ghi chú |
|---|---|---|
| Giao diện (UI) | `templates/`, `assets/css/`, `assets/js/` | Giao diện đã được Tú duyệt, chỉ sửa khi được yêu cầu |
| Dữ liệu (Data) | `data/*.json`, `site.config.json` | Metadata, menu, ảnh, chuyển hướng |
| Nội dung (Content) | `content/articles/<slug>.html` | Mỗi bài một file, chỉ chứa HTML thân bài |
| Ảnh (Media) | `assets/images/` | WebP, tách file, không Base64 |
| Ấn phẩm theo kỳ | `publications/<mục>/<kỳ>/` | World Atlas, Atlas VietNam, Atlas Banking, Nhật san, Chỉ số đô thị — mỗi kỳ một thư mục, Tú tự đăng (§6A) |

**Mô hình hoạt động:** đây là website tĩnh sinh sẵn (static site generator), chạy bằng Node ≥ 18 và **không dùng thư viện ngoài nào**. Lệnh `node scripts/build.mjs` đọc dữ liệu, nội dung và template rồi sinh ra thư mục `dist/`. Hosting (Cloudflare Pages) tự chạy lệnh build mỗi khi có commit mới lên `main`.

- **Trang chủ** gồm menu 5 chương render sẵn thành HTML tĩnh. Trang chủ không tải nội dung bài, không tải ảnh bài, không tải search index.
- **Thanh menu NAT** (`templates/partials/global-nav.html`) nằm trên mọi trang: Cẩm nang · World Atlas · Atlas VietNam · Atlas Banking · Nhật san · Chỉ số đô thị · YouTube · Liên hệ ▾. Giữ đúng bản đang chạy trước 2.0.
- **Trang bài** là một trang thật tại `/cam-nang/<slug>/` (giữ nguyên địa chỉ bản trước đã công khai), có sẵn toàn bộ nội dung và thẻ SEO/OG. Trang dùng lại khung "panel" của v57 (dải màu, thanh tiêu đề, nút PDF, footer tác giả) nhưng ở dạng trang, không phải modal.
- **World Atlas** `/atlas/` và **Nhật san** `/nhat-san/`: trang thư viện và trang từng kỳ, sinh tự động từ `publications/`.
- **Search** dùng `dist/data/search-index.json` (chỉ chứa metadata). File này chỉ được tải khi người dùng bấm vào ô tìm kiếm.

## 2. Cấu trúc thư mục

```
PROJECT_RULES.md          ← file này
README.md  CHANGELOG.md  package.json  site.config.json  .nvmrc  .gitignore
data/
  articles.json           ← metadata mọi bài (nguồn duy nhất)
  categories.json         ← 5 chương + cấu trúc menu trang chủ
  images.json             ← manifest ảnh (kích thước, các biến thể) — do scripts/images.py quản lý
  redirects.json          ← chuyển hướng slug cũ → slug mới
content/articles/<slug>.html   ← thân bài (HTML fragment)
publications/atlas/<kỳ>/  publications/nhat-san/<kỳ>/   ← ấn phẩm theo kỳ (xem publications/README.md)
templates/
  home.html  article.html  404.html  publication-index.html  publication-issue.html
  partials/global-nav.html  partials/home-header.html  partials/search.html  partials/article-footer.html
assets/
  css/main.css            ← CSS duy nhất (v57 giữ nguyên + mục "2.0" ở cuối)
  js/home.js  js/article.js
  images/site/            ← chân dung, avatar
  images/articles/<slug>/NN-<rộng>.webp
  images/og/<slug>.jpg    ← ảnh chia sẻ 1200×630 (trang-chu.jpg cho trang chủ)
scripts/
  build.mjs               ← kiểm tra + build (bắt buộc chạy trước khi giao)
  new-article.mjs         ← tạo bài mới
  images.py               ← xử lý ảnh, tạo ảnh OG (Python + Pillow)
  make-update.sh          ← đóng gói các file đã đổi thành update-*.zip
  check-dist.mjs          ← kiểm thử hồi quy SEO sau build (khóa URL, canonical, noindex, JSON-LD, link hỏng)
  audit-links.mjs         ← kiểm kê liên kết nội bộ (inbound/outbound, trang mồ côi), xuất CSV
  migration/              ← lưu trữ script chuyển đổi v57 → 2.0 (không dùng nữa)
tests/smoke.py            ← kiểm thử trình duyệt (Playwright)
tests/published-urls.json ← KHÓA URL đã xuất bản (chỉ cập nhật khi Tú duyệt đổi URL, kèm redirect)
docs/                     ← DEPLOY.md, CONTENT_GUIDE.md, MIGRATION_REPORT.md
dist/                     ← SINH TỰ ĐỘNG, không commit, không sửa tay
```

## 3. Data schema

### 3.1 `data/articles.json` — mảng, mỗi phần tử là một bài

| Trường | Bắt buộc | Mô tả |
|---|---|---|
| `id` | ✔ | ID ổn định, không đổi. Bài từ v57 giữ ID panel cũ (vd `marq`). Bài mới dùng slug đổi `-` thành `_`. |
| `slug` | ✔ | URL `/cam-nang/<slug>/`. Chỉ gồm `a-z0-9-`, không dấu. **Đã xuất bản thì không đổi** (xem §6). |
| `status` | ✔ | `published`: hiển thị, được index. `stub`: "đang cập nhật", hiển thị nhưng gắn `noindex`. `archived`: bản cũ lưu trữ, không có trong menu và search, gắn `noindex`, vẫn có URL để không mất dữ liệu. |
| `title` | ✔ | Tiêu đề dùng trong menu và search (không kèm emoji). |
| `subtitle` | | Dòng phụ trong menu và search. |
| `icon` | | Emoji đứng trước tiêu đề trong menu. |
| `category` | ✔ | Một trong: `phap-luat`, `chien-luoc-quy-hoach`, `tu-duy-dau-tu`, `du-an-chon-loc`, `nha-phat-trien`. |
| `parent` | | Slug bài cha (vd dự án thuộc vùng, bài con thuộc hub). |
| `tags` | | Mảng chuỗi không dấu. |
| `description` | ✔ | 1–2 câu **hoàn chỉnh**, ≤ 160 ký tự, không cắt giữa câu, không kết thúc bằng "…" (build cảnh báo). |
| `seoTitle` / `seoDescription` | | Dùng cho `<title>`, `og:title`, `og:description`. Nếu trống thì lấy `title` / `description`. |
| `thumbnail` / `heroImage` | | Khóa ảnh trong `images.json`, vd `the-marq/01`. |
| `ogImage` | ✔ | `assets/images/og/<slug>.jpg`. Nếu thiếu file, build cảnh báo và dùng ảnh trang chủ. |
| `publishedDate` / `updatedDate` | ✔ | `YYYY-MM-DD`. Bài chuyển từ v57 mang ngày migration 2026-09-28 (ngày gốc không được lưu trong v57). |
| `author` | ✔ | `nguyen-anh-tu`. |
| `content` | ✔ | `content/articles/<slug>.html`. |
| `relatedArticles` | | Mảng slug các bài được liên kết tới. |
| `section` | ✔ | Nhãn ở đầu trang bài (vd `🏛️ Dự Án Chọn Lọc`). |
| `accent` | ✔ | Màu nhấn hex của bài (xem §8.3). |
| `theme` | | Tùy chọn (từ 2.11.0). Tên giao diện riêng của bài, chỉ gồm `a-z0-9-`; build thêm class `theme-<tên>` vào `<html>` và `<body>`. CSS của giao diện nằm ở cuối `assets/css/main.css`. Hiện có: `norton-park`. |
| `searchKeywords` | | Từ khóa tìm kiếm, tối đa khoảng 700 ký tự, chỉ văn bản thuần. |
| `facts` | | Chỉ cho bài dự án: mảng **2–4** phần tử `{"n":"1.622","l":"căn hộ · 2 block"}` (`n` = số lớn, ngắn, ≤ 8 ký tự; `l` = nhãn). Hiện thành dải số liệu ngay dưới tiêu đề. **Chỉ lấy số đã có trong bài**, không thêm số mới (§8.1). Bài có đủ mục 01–04 mà thiếu `facts` thì build cảnh báo. |
| `legacy` | | `{source:"v57", panelId}` cho bài cũ; link `/#panelId` tự chuyển về URL mới. Bài mới để `null`. |

### 3.2 `data/categories.json`
Mảng 5 chương theo thứ tự hiển thị. Mỗi chương gồm `id, ch, num, icon, title, tagline, badge, layout, items`. Hai kiểu `layout`:
- `list` (chương 1, 2, 3, 5): `items: [{article}]`
- `zones` (chương 4): `items: [{article, num, star?, highlight?, projects:[{article, star?, label?}]}]`

Tiêu đề và dòng phụ trong menu lấy từ `articles.json`, không nhập trùng ở đây. `badge` là văn bản tự do và phải cập nhật tay khi số bài thay đổi; riêng chương 4 (`layout: zones`) build tự sinh badge và tagline từ số vùng và slug dự án chính duy nhất (2.102.0).

### 3.3 `data/images.json`
`{"<slug>/NN": {"w": rộng, "h": cao, "v": [640, 1280, ...]}}`. **Chỉ `scripts/images.py` được sửa file này.**

### 3.4 `site.config.json`
Gồm version, tên miền (`siteUrl`), `basePath`, thông tin tác giả (điện thoại, Zalo, Facebook, **fanpage**, YouTube) và link font. Điền `author.fanpage` thì nút Fanpage tự hiện ở trang chủ và footer bài.

### 3.5 Hồ sơ dự án theo mẫu Norton Park

Dữ liệu trong `data/project-profiles.json` theo slug bài đã công bố. Vị trí `<!-- project-summary -->` nằm ngay sau vạch 02. Trường `rows` dùng một đơn vị chung cho mỗi biểu đồ, mỗi dòng gồm nhãn và một số hoặc hai đầu khoảng. Trường `prices` tính bằng tỷ đồng. Nếu dùng `priceGroups`, mức thấp nhất và cao nhất được dựng từ các mã có giá trong `can-ho.json` theo `groupBy`. Khi đổi kỳ cần kiểm tra phạm vi, thuế, phí và cập nhật `stockDate`. Lịch `payments` cộng đủ 100% theo từng phương thức. Để trống phần còn thiếu. Không sao chép dữ liệu sang dự án khác. Thử `node tests/project-profiles.mjs` sau build.

## 4. Quy tắc nội dung bài (`content/articles/*.html`)

1. Chỉ chứa **thân bài**: không có `<html>`, `<head>`, `<body>`, `<script>`, `<style>`.
2. Bắt đầu bằng đúng **một** `<h1 class="p-h1">Tiêu đề<br><em ...>— phụ đề</em></h1>`. Bài vùng/dự án có thể đặt ảnh hoặc badge phía trước h1.
3. **Ảnh:** `<img data-img="<slug>/NN" alt="mô tả" style="width:100%;display:block;border-radius:6px">`. Build tự sinh `src/srcset/sizes/width/height/lazy`. Ảnh đầu tiên được tải ưu tiên. Chú thích ảnh viết bằng thẻ in nghiêng tiếng Việt ngay bên dưới. **Mọi `<img>` phải có thuộc tính `alt`**: ảnh mang thông tin (bản đồ, sơ đồ, phối cảnh, biểu đồ) → alt mô tả ngắn nội dung ảnh, không nhồi từ khóa; ảnh thuần trang trí → `alt=""` ghi tường minh (build cảnh báo khi thiếu hẳn thuộc tính). Alt mô tả **đúng điều ảnh đang hiển thị**.
4. **Liên kết tới bài khác:** `<a href="/cam-nang/<slug>/" class="xl-b proj-row">…</a>` cho khối, `<a href="/cam-nang/<slug>/" class="xl-i">…</a>` cho chữ. Không dùng `onclick="openPanel()"` (đã bỏ từ 2.0). Build báo lỗi nếu link trỏ tới slug không tồn tại.
5. Tương tác được phép gọi trực tiếp trong nội dung (định nghĩa trong `article.js`): `toggleFaq(this)`, `showCluster('id', this)`, `filterPrinciple('tag', this)`. Muốn thêm tương tác mới thì đó là việc kỹ thuật, xem §11.
6. Chỉ dùng các class CSS đã có: `p-h1 p-lead p-h2 p-p p-card p-grid p-call p-call-lbl knums knum knum-n knum-l p-tl proj-row project-hub zone-badge p-warn p-travel p-360 p-360-tabs p-360-tab p-360-stage p-360-play p-360-bar p-360-full`… (`p-facts`, `p-sec`, `mix-row`, `mix-bar` do build/JS tự sinh, không viết tay). Không tạo CSS mới trong nội dung. Inline style chỉ dùng cho màu hoặc khoảng cách nhỏ, giống cách v57 đang làm.
7. Tuyệt đối không Base64, không nhúng file, không iframe khi Tú chưa duyệt. **Ngoại lệ đã duyệt (2026-10-01):** khối `.p-360` (iframe do JS tạo khi người đọc bấm) và chỉ với host trong `embedHosts` của `site.config.json`. Không viết `<iframe>` trong nội dung; thêm host mới phải được Tú duyệt (build báo lỗi nếu sai).
8. **Trang dự án (cấu trúc 01–04):** bài dự án chuẩn có 4 vạch chia mục đúng mẫu `<div style="display:flex;align-items:center;gap:10px;margin:NNpx 0 6px"><span …>0N</span><span …>Nhãn</span></div>` với N = 01 Tổng quan dự án · 02 Chi tiết dự án · 03 Góc nhìn nhà tư vấn · 04 Phân tích & đánh giá. Build nhận diện đúng mẫu này để dựng thanh điều hướng nổi (Tổng quan · Chi tiết · Góc nhìn · SWOT; hiện khi có ≥ 3 vạch). **Sao chép nguyên vạch từ bài mẫu `nam-mekong-grand-plaza`, không tự chế lại.** Chi tiết và mẫu HTML: `docs/CONTENT_GUIDE.md` §3A.

## 5. Quy tắc ảnh

- Đầu vào JPG/PNG. Luôn xử lý qua `python3 scripts/images.py add <slug> file…`, công cụ sẽ sinh WebP 640/1280/2048 (không phóng to ảnh nhỏ).
- Tên file do công cụ đặt (`NN-<rộng>.webp`). **Không ghi đè file ảnh đã xuất bản.** Muốn thay ảnh thì thêm ảnh mới (số NN mới) rồi đổi `data-img`, vì ảnh được cache 30 ngày.
- Ảnh OG: `python3 scripts/images.py og <slug>`. Nếu bài có `heroImage`, ảnh OG được cắt từ ảnh đó; nếu không, công cụ tạo thẻ thương hiệu tối màu có tiêu đề.
- Xử lý màu ấm và xóa logo (xem §8.4) làm **trước** khi `add`.
- Trang chủ không bao giờ được tải ảnh bài.

## 6. Routing & URL

- Bài: `/cam-nang/<slug>/` (có dấu `/` cuối). Mở trực tiếp, refresh, Back/Forward và chia sẻ đều hoạt động vì mỗi bài là một file thật.
- **Slug đã xuất bản là vĩnh viễn.** Nếu bắt buộc phải đổi: đổi slug trong `articles.json`, đổi tên file nội dung, đổi thư mục ảnh, cập nhật mọi link, **thêm** `{"from":"slug-cu","to":"slug-moi"}` vào `data/redirects.json` (build sinh `_redirects` 301 + trang chuyển hướng dự phòng).
### 6B. Redirect registry (`data/redirects.json`)
- **Mọi thay đổi URL phải được ghi vào đây**; build sinh `_redirects` (301). Danh sách rỗng `[]` là bình thường — khi chưa có URL nào đổi thì **không sinh redirect** (không tạo redirect giả).
- Hai dạng mục: bài Cẩm nang theo slug `{"from":"slug-cu","to":"slug-moi"}`; hoặc đường dẫn đầy đủ `{"from":"/cam-nang/slug-cu/","to":"/bat-dong-san/trang-moi/"}` (dùng khi chuyển bài sang kiến trúc URL mới, Phase 2+).
- Build báo lỗi nếu: đích không tồn tại, nguồn vẫn là trang thật, trùng nguồn, chuỗi/vòng chuyển hướng (luôn trỏ thẳng tới đích cuối).
- Trước khi giao: `node scripts/check-dist.mjs` — URL trong `tests/published-urls.json` không được biến mất hay đổi canonical, trừ khi đã có redirect.

- Link cũ (`/#marq`, `/?p=marq` từ v57, `/?bai=marq` từ bản trước) tự chuyển sang URL mới qua bảng `legacy` trong search index.
- Ấn phẩm: `/atlas/`, `/atlas/<kỳ>/`, `/atlas/<kỳ>/doc/` (bản đọc HTML) — tương tự với `/nhat-san/` và `/chi-so-do-thi/`.
- Nút ✕ trên trang bài: quay lại trang trước nếu người đọc đến từ Cẩm nang, ngược lại về trang chủ.

## 6A. Ấn phẩm theo kỳ (World Atlas, Nhật san, Chỉ số đô thị)

- Mỗi kỳ là một thư mục `publications/<atlas|nhat-san>/<kỳ>/`, gồm `info.txt` (tieu-de, so, ngay, mo-ta, trang-thai), `bia.jpg`, và nội dung: PDF, ảnh `trang-NN.jpg`, hoặc một file `.html` tự chứa. Chi tiết trong `publications/README.md`.
- `trang-thai: nhap`: trang vẫn được tạo để xem thử qua link, nhưng gắn `noindex`, không hiện trong thư viện, không có trong sitemap. `trang-thai: cong-bo`: công bố.
- File `.html` của kỳ được giữ nguyên thiết kế. Khi build, ảnh Base64 bên trong được tự tách ra file.
- Khi thư viện trống, trang hiện đúng nội dung "Chưa có ấn phẩm được công bố" như bản trước.
- Tên mục, nhãn và mô tả của World Atlas / Nhật san nằm trong `site.config.json` → `publications`.

## 7. SEO & chia sẻ mạng xã hội

Mỗi trang bài được build với: `<title>`, `description`, `canonical`, `og:title`, `og:description`, `og:image` (1200×630, URL tuyệt đối), `og:url`, `og:type=article`, `twitter:card` và JSON-LD. Tất cả nằm sẵn trong HTML, **không phụ thuộc JavaScript**. Bài có status `stub` hoặc `archived` được gắn `noindex, follow` và không có trong `sitemap.xml`. Build cũng sinh `robots.txt` và `sitemap.xml`.

**Trang riêng (từ 2.5.0)** — khai báo trong `data/pages.json` (lane Nội dung): `profile` = hồ sơ tác giả `/nguyen-anh-tu/` (`ProfilePage`, trỏ tới `Person` bằng `@id`; mọi bài và trang chủ đều link tới đây qua tên tác giả); `hub` = trang chủ đề/pillar, hiện `/bat-dong-san/tphcm/` (`CollectionPage` + `ItemList`). Mô tả từng bài trong hub lấy tự động từ `description` của bài, chỉ bài `published` được đưa vào; bài nằm trong hub tự có dòng "Thuộc chủ đề: …" cuối bài để trỏ ngược về pillar. Thêm hub mới = thêm một mục vào `pages.json`, không sửa code. Địa chỉ trang riêng là vĩnh viễn (§6B nếu đổi).

**JSON-LD (từ 2.4.0)** — một `@graph` mỗi trang bài: `WebSite` + `Person` (Nguyễn Anh Tú, có `sameAs`) + `WebPage` + `Article` + `BreadcrumbList`, nối với nhau bằng `@id` (`https://nguyenanhtu.vn/#website`, `…/#person`). Trang chủ: `WebSite` + `Person`. **Không tạo `Organization`** cho tới khi có tổ chức xuất bản thật được Tú xác nhận. Muốn thêm hồ sơ chính thức (TikTok, LinkedIn, Zalo OA…): thêm URL https vào `author.sameAs` trong `site.config.json` — mọi trang tự cập nhật.

**Tiêu đề ngữ nghĩa (từ 2.4.0)** — mỗi trang chỉ có 1 `<h1>`. Build tự đổi `<p class="p-h2">` thành `<h2 class="p-h2">` (không sửa file nội dung, hiển thị không đổi); bài dự án có vạch 01–04 thì vạch là `<h2 class="p-sec">` còn `p-h2` là `<h3>`; `p-h2` cỡ 13px (tiểu mục) là `<h3>`. Build báo lỗi nếu bài không có đúng 1 `<h1>`.

**Breadcrumb (từ 2.4.0)** — đầu mỗi trang bài: Trang chủ › chương › các bài cha đã `published` (theo `parent`) › bài hiện tại, kèm `BreadcrumbList`. Chương chỉ hiện chữ vì chưa có URL riêng; JSON-LD chỉ gồm URL canonical thật.

Sau khi đăng bài quan trọng: dán URL vào Facebook Sharing Debugger rồi bấm "Scrape Again" để Facebook lấy ảnh và tiêu đề mới.

## 8. Chuẩn biên tập (bất biến)

### 8.1 Phân tầng nguồn — bắt buộc (dùng để chọn dữ liệu, không để dẫn giải trong bài)
Văn bản pháp lý chính thức (Nghị quyết, Quyết định, Nghị định, Luật) mang giá trị pháp lý. Tài liệu tư vấn (BCG, Roland Berger, Knight Frank, CBRE) là **đề xuất/dự báo**. Báo chí thứ cấp có thể sai và phải đối chiếu lại. Không trộn lẫn các tầng nguồn. Phân tầng này là việc kiểm chứng **trước khi viết**; trong bài chỉ cần nói đúng bản chất ("đã có quyết định", "mới là đề xuất"), không kể lại nguồn.

### 8.1A Giọng tác giả và dữ kiện (Tú chốt 12/12/2026, áp dụng mọi bài, Nhật san, Atlas và khi sửa bài cũ)
1. **Dữ kiện mâu thuẫn → báo Tú chọn trước khi viết.** Khi các nguồn vênh nhau (số liệu, mốc, diện tích, tên gọi, số khu…), Claude liệt kê ngắn từng chỗ vênh kèm phương án, hỏi Tú chọn, rồi mới viết. Không tự chọn, không viết đoạn "các nguồn vênh nhau" vào bài.
2. **Dữ kiện phục vụ luận điểm của Tú.** Bài nói theo góc nhìn và nhận định của Tú; số liệu chỉ được đưa vào khi đỡ cho luận điểm. Không liệt kê dữ kiện cho đủ.
3. **Không dẫn giải nguồn trong thân bài.** Không viết "theo báo X", "VnEconomy ghi", "CafeLand cho biết", không đặt link nguồn sau từng câu, không viết khối "Phân tầng nguồn" hay chú thích dài về nguồn và sai số. Văn bản pháp lý được gọi tên khi tên văn bản là một phần của sự việc (vd "Quyết định 5787"), không phải để trích dẫn.
4. Danh sách nguồn (nếu có) chỉ một dòng ngắn cuối bài; không bắt buộc.
5. Chú thích ảnh, biểu đồ chỉ nói ảnh cho thấy gì; không ghi phương pháp, sai số hay nguồn trừ khi Tú yêu cầu.

### 8.2 Kiến trúc nội dung
Chương Chiến Lược & Quy Hoạch giải thích logic quy hoạch và **chức năng** của vùng: vùng *làm gì* cho đô thị đứng trước, hạ tầng đứng sau. Khuyến nghị dự án nằm riêng ở Dự Án Chọn Lọc, hai phần nối với nhau bằng link. Mỗi phân tích xoay quanh một khung phân tích có tên. Góc nhìn chủ đạo: "nhà phát triển nền tảng đô thị".

**Khung chuẩn bài dự án (5 phần):**
1. Lời giới thiệu (ảnh/clip + Prologue).
2. Tổng quan: vị trí, quy mô (diện tích, loại hình, hệ số sử dụng đất, số sản phẩm theo loại), nhà phát triển (CĐT, phát triển, thiết kế, tổng thầu), giai đoạn.
3. Chi tiết: phối cảnh, tiện ích, loại hình sản phẩm, chính sách.
4. "Vì sao tôi chọn [dự án]", chia cho cư dân và cho nhà đầu tư.
5. SWOT + thang điểm 1–5, gồm: CĐT uy tín; pháp lý; chính sách; vị trí (5 chỉ số con); lợi ích cư dân (7 chỉ số con); lợi ích nhà đầu tư (4 chỉ số con); điểm trung bình.

### 8.3 Màu
Dự án `#b05040` · Nhà phát triển `#9b72cf` · Chiến lược `#4aaa7f` · Pháp luật `#5280c8` · Vàng thương hiệu `#c8993a`.

### 8.4 Xử lý ảnh (trước khi `add`)
Tông ấm: multiply, điểm trắng kem RGB 245,238,226, tương phản ×1.18+0.02, đỏ ×1.03, xanh dương ×0.94. Với bản đồ, áp ở cường độ 70%. Xóa logo bằng OpenCV `INPAINT_TELEA` bán kính 7.

## 9. Hiệu năng (ưu tiên mobile)

- Trang chủ hiện tải khoảng **62 KB gzip** (HTML + CSS + JS + chân dung, chưa tính font). Con số này **không được tăng theo số bài**, trừ phần menu (khoảng 0,3 KB mỗi bài).
- Không thêm thư viện JS/CSS nếu Tú chưa duyệt. Không nhân bản CSS/JS: chỉ có 1 file CSS và 2 file JS.
- Google Fonts tải không chặn hiển thị (`rel=preload as=style` + `onload`, có `<noscript>`); tạo ở `fontsLink` trong `build.mjs`. Ảnh LCP của bài đã được phát hiện sớm nhờ `fetchpriority="high"` ở ảnh đầu tiên — **không preload hàng loạt ảnh**.
- JS luôn dùng `defer`. Search index tải lười. Ảnh luôn `lazy` (trừ ảnh đầu bài).
- Cache: `/assets/css|js/*` 1 năm (cache-bust bằng `?v=<version>`), ảnh 30 ngày, HTML không cache (`dist/_headers`).
- **Tăng `version` trong `site.config.json` mỗi khi sửa CSS/JS**, nếu không người đọc sẽ thấy CSS/JS cũ trong cache.

## 10. Versioning

- `2.0.0` là kiến trúc nền. Tăng số giữa (`2.1.0`) khi thêm chức năng mới, tăng số cuối (`2.1.1`) khi sửa lỗi.
- **Thêm hoặc sửa bài thì KHÔNG tăng version**, chỉ ghi vào `CHANGELOG.md` mục "Nội dung".
- Duy trì **một** project source duy nhất. Không bao giờ tạo lại một file HTML khổng lồ.

## 11. Phân làn công việc (Claude ⇄ ChatGPT)

| Làn | Phạm vi được sửa | Không được sửa |
|---|---|---|
| **Nội dung** (mặc định: Claude) | `content/articles/`, `data/articles.json`, `data/categories.json`, `data/redirects.json`, ảnh qua `scripts/images.py`, `CHANGELOG.md` | CSS, JS, templates, scripts |
| **Ấn phẩm theo kỳ** (Tú đăng; GPT/Claude có thể giúp biên soạn nội dung kỳ) | `publications/<mục>/<kỳ>/` | Mọi thứ khác |
| **Kỹ thuật** (Claude hoặc ChatGPT, khi Tú yêu cầu) | `assets/css`, `assets/js`, `templates/`, `scripts/`, `tests/`, cấu hình deploy, `site.config.json` | Nội dung bài (trừ khi đổi schema; khi đó phải cập nhật §3 và chuyển đổi toàn bộ dữ liệu) |

**Không AI nào tự deploy lên hosting.** Website chỉ được cập nhật bằng cách đẩy lên GitHub `main`; Cloudflare Pages tự build. Trước 2.0, bản GPT được host trên nền tảng của OpenAI (bản ghi `_openai-site-verification` và `_cf-custom-hostname`). Bản đó ngừng dùng sau khi chuyển tên miền.

Các làn **không bao giờ làm song song trên hai bản khác nhau**. Mỗi phiên luôn bắt đầu từ `main` mới nhất. Nếu hết hạn mức, AI kia có thể làm thay bất kỳ làn nào, miễn tuân thủ file này.

### 11.0 Vai trò của Tú — giữ đơn giản nhất

Tú chỉ làm 2 việc: **(1) gửi nội dung, (2) thả gói cập nhật lên GitHub.** Mọi việc kỹ thuật còn lại là của AI.

| Tú nói | AI làm | Tú nhận |
|---|---|---|
| "Thêm bài này vào Cẩm nang" + nội dung/ảnh/tài liệu | Viết bài theo §8, tích hợp theo §11.1, build 0 lỗi, chạy kiểm thử | `update-….zip` + 1–2 câu tóm tắt đã thay đổi gì |
| "Sửa bài [tên bài]: …" | Sửa nội dung, cập nhật `updatedDate` | `update-….zip` |
| "Đăng kỳ Atlas/Nhật san" + file bìa/PDF/HTML | Tạo thư mục kỳ trong `publications/`, viết `info.txt` (mặc định `nhap`) | `update-….zip` + link xem thử bản nháp |
| "Công bố kỳ [tên kỳ]" | Đổi `trang-thai: cong-bo` | `update-….zip` |

Sau khi nhận gói, Tú: giải nén **đè** vào thư mục kho trên máy → GitHub Desktop → Summary → **Commit to main** → **Push origin**. Khoảng 1–2 phút sau website cập nhật.

AI luôn phải: lấy bản mới nhất từ GitHub trước khi làm; chỉ đưa vào gói các file đã đổi; nói rõ nếu có file cần **xóa** (kèm `DELETED_FILES.txt`); không bắt Tú chạy lệnh hay sửa file.

**Bài dự án (từ 24/12/2026):** phân công giữa Tú và Claude theo `docs/RULE-Norton-Park.md` §7.

### 11.1 Quy trình "Thêm bài này vào Cẩm nang"
1. Lấy source mới nhất: `git clone --depth 1 https://github.com/nguyenanhtu0104-design/website-nguyenanhtu-2.0.0-source.git`. Kho công khai, không cần mật khẩu.
2. `node scripts/new-article.mjs --title … --category … [--parent …] [--nav] [--star]` để tạo slug, metadata và file khung.
3. Viết nội dung vào `content/articles/<slug>.html` theo §4 và §8. Điền `description`, `seoDescription`, `searchKeywords`.
4. Ảnh: xử lý tông màu, rồi `python3 scripts/images.py add <slug> …`, rồi dán các thẻ `data-img`.
5. `python3 scripts/images.py og <slug>`.
6. Nếu cần: cập nhật link từ bài vùng/hub cha và `badge` chương trong `categories.json`.
7. `node scripts/build.mjs` phải báo 0 lỗi. Nên chạy thêm `python3 tests/smoke.py`.
8. Ghi `CHANGELOG.md`. Chạy `bash scripts/make-update.sh` để có `update-*.zip`, rồi giao cho Tú kèm danh sách file.

## 12. Nguyên tắc tuyệt đối — KHÔNG ĐƯỢC PHÁ VỠ

1. Không quay lại mô hình một file HTML chứa toàn bộ nội dung và dữ liệu.
2. Không Base64 cho ảnh, dù chỉ một ảnh.
3. Không làm mất dữ liệu: không xóa bài, chỉ chuyển sang `archived`.
4. Không đổi slug đã xuất bản nếu không có redirect.
5. Không tự ý đổi giao diện đã duyệt: menu, màu, font, khối tác giả, footer, bố cục trang bài.
6. Giữ nguyên thông tin liên hệ: Hotline/Zalo 0978 618 149, Facebook, Fanpage, YouTube @nguyenanhtu.kienphat, profile Nguyễn Anh Tú.
7. Không sửa `dist/` bằng tay. Không commit `dist/`.
8. Không giao bản nào mà `node scripts/build.mjs` còn báo lỗi.
9. Không thêm thư viện, tracking hay script bên thứ ba khi Tú chưa duyệt.
10. Nội dung pháp lý và quy hoạch phải tuân thủ phân tầng nguồn (§8.1).
11. Không deploy thẳng lên hosting bằng bất kỳ đường nào khác ngoài GitHub `main`.
12. Không xóa hay đổi địa chỉ `/cam-nang/`, `/atlas/`, `/nhat-san/`.
13. Không làm mất URL đã xuất bản hay đổi canonical của chúng mà không có mục trong `data/redirects.json` (§6B) và sự đồng ý của Tú.

## 13. Checklist trước khi giao

- [ ] `node scripts/build.mjs` → 0 lỗi, đã đọc các cảnh báo
- [ ] `node scripts/check-dist.mjs` → ĐẠT (khóa URL, canonical, noindex, JSON-LD, link hỏng)
- [ ] `node tests/cong-vao.mjs` → ĐẠT (cổng vào Maps và 3D, §21)
- [ ] Bài mới có `description`, ảnh OG, link từ menu hoặc từ bài cha
- [ ] Nếu sửa CSS/JS: đã tăng `version`
- [ ] Đã ghi `CHANGELOG.md`
- [ ] `update-*.zip` chỉ chứa file đã đổi, không chứa `dist/`

## 14. Nhật ký thay đổi nguyên tắc
- 2027-01-01 — **2.208.0** Khu Sala: phối cảnh và sa bàn thật khác nhau thì theo sa bàn thật Tú chụp. Lô cạnh Sarene là bản đối xứng của Sarene qua đường giữa hai lô (`sala_moi.sarene(True)`, cụm `tt-sarene2`); sửa mặt đứng Sarene thì chạy lại cả hai cụm.
- 2027-01-01 — **2.207.0** Dựng nốt các khối chưa xây của Sala theo phối cảnh. Phối cảnh vẽ lệch thực địa tới khoảng 20 m ở Bắc Sala, nên mỗi lô phải ép riêng bốn góc vào ranh lô trên ảnh vệ tinh, không dùng một phép khớp chung. Cụm `tt-sbac`, `tt-svien`, `tt-smct`, `scripts/mo-hinh/sala_bac.py`.
- 2027-01-01 — **2.206.0** Khối chưa xây của Sala được dựng theo phối cảnh (Tú chọn), luôn kèm nhãn "Theo phối cảnh · chưa xây"; hai dãy xây thô vẫn giữ màu bê tông. Chiều cao giải từ góc máy phối cảnh phải quy đổi theo một công trình đã biết cao độ (ở đây là Savila 42,4 m). Cụm `tt-ben`, `scripts/mo-hinh/sala_ben.py`.
- 2027-01-01 — **2.205.0** Khu Sala dựng đúng hiện trạng (Tú chọn phương án A): khu xây thô giữ màu bê tông, lô trống để nguyên. Dãy nhà phố đo trên ảnh vệ tinh đã xoay theo trục phố, tính cả sân thượng sau. Phần bổ sung ở `scripts/mo-hinh/sala_them.py`, cụm `tt-vas`, `tt-sunave`. The Sun Avenue là dự án Novaland, không thuộc quy định bỏ chữ "Sun".
- 2027-01-01 — **2.204.0** Sáu dự án khu Old Money dựng ở `scripts/mo-hinh/old_money_moi.py`; chân nhà và số tầng vẫn ở `old_money.py`. Công trình còn che lưới hoặc chưa xây thì theo phối cảnh chủ đầu tư và ghi rõ trong CHANGELOG. The Mett **23 tầng** (Tú xác nhận).
- 2027-01-01 — **2.203.0** (Tú chọn phương án A) Dự án đã xây xong thì màu và mặt đứng theo **ảnh chụp công trình**, phối cảnh chỉ dùng cho phần chưa xây: The River trong phối cảnh màu be, ngoài đời ốp nâu gốm. Chiều cao tháp chưa công bố có thể giải từ một ảnh chụp thấy nhiều tháp đã biết vị trí chân; vẫn ghi là ước tính. Mô-đun mặt đứng chỉ dựng mặt nhìn thấy (hàm `mot` trong `metropole.py`) để điện thoại tải đủ cụm. Mô hình ở `scripts/mo-hinh/metropole.py`, `suro_river.py`.
- 2026-12-30 — **2.185.0** Sarene, Savila dựng ở `scripts/mo-hinh/sala_moi.py`. Có sa bàn thật thì theo sa bàn thật, phối cảnh chỉ bổ sung chỗ khuất. Tầng lặp lại dựng thành một phần rồi đặt nhiều lần cho nhẹ.
- 2026-12-31 — **2.201.0** (Tú yêu cầu) Dự án liên quan Sun Group **ngoài Blanca City** không ghi chữ "Sun" ở chỗ người xem đọc được: dùng Khu 2C Thủ Thiêm, Khu đô thị Thanh Đa, Khu đô thị Hiệp Phước, Dự án Nam Sài Gòn. Slug `sun-*` giữ nguyên. Bài `sun-group` và nội dung Blanca City giữ nguyên tên.
- 2026-12-31 — **2.194.0** Khu thấp tầng có giỏ hàng, chính sách và phiếu tính giá thì giữ khung `SB_DA`, bật `nhaMau: true`, khai `nha: true` cho phân khu nhà ở và cụm mô hình có `lo: 1`: chạm vào nhà là mở thẻ lô, không trải ảnh mặt bằng. Tháp trong cùng sa bàn vẫn bóc tầng. Vị trí lô phải soi lại bằng mái nhà đã xây trên ảnh vệ tinh; sai số ghi theo tính toán cũ ở Waterpoint là 6 m nhưng thực tế 12–17 m. Dữ liệu Waterpoint: `scripts/mat-bang/waterpoint/` (`xuat.py`, `khai.py`), mô hình `scripts/mo-hinh/waterpoint.py`. Đổi giỏ hàng thì sửa `can-ho.json` như cũ.
- 2026-12-31 — **2.193.0** Sân bay Long Thành trong sa bàn Altus City: `scripts/mo-hinh/san_bay.py`, cụm `lt-*`, lớp vật liệu `lt-lop.webp`. Vùng có cụm ở xa khai `VUNG.nut` (nút bay tới) và `VUNG.xaNhat`; cụm chỉ là mặt nền khai `khongBong`. Công trình cùng cụm ở xa mang cờ `cum` để xếp lên đầu danh sách. Phần chưa xây phải ghi "quy hoạch" hoặc "minh hoạ".
- 2026-12-31 — **2.192.0** Vật liệu và lá cây nướng riêng cho một khu: `scripts/mo-hinh/lop_blender.py` xuất mỗi lớp 512 px, khai `M.lop` và kiểu 11–14 trong `bo.py`. Bồn cây thấp chụp thẳng vào ảnh nền (`luong` trong `altus.py`). Mỗi cụm vẫn dưới 450.000 tam giác, 63 vật liệu.
- 2026-12-31 — **2.191.0** Khu thấp tầng có mã lô: khai `moSan`, `tamNhan` (khoảng cách bắt đầu hiện mã lô), `khac` và `loaiKhac` (nhà chưa có mã) trong tệp `-can.json` để chạm vào nhà là mở mặt bằng.
- 2026-12-31 — **2.190.0** Đô thị có phân khu con: khai sa bàn trong `data/project-inventory.json` cho **cả đô thị lẫn phân khu**, rồi mở thử `/tim-nha/#<mã>` của từng mục. Altus City từng thiếu nên Tìm nhà không có nút mở 3D.
- 2026-12-31 — **2.189.0** The Orbis: chỉ đăng ba mức chiết khấu, lãi suất gói VIP, lịch thanh toán dự kiến; điều khoản hợp đồng vay không đăng.
- 2026-12-31 — **2.188.0** Metronas, ga Thủ Thiêm dựng ở `scripts/mo-hinh/metronas_moi.py`; khu ga chưa có thiết kế duyệt nên để khối nhạt màu, nhãn "ý tưởng".
- 2026-12-30 — **2.187.0** Altus City: tiện ích quanh The Alto dựng trong `scripts/mo-hinh/altus_ti.py`, chân đế ở `scripts/mat-bang/altus/tien_ich.json` (sinh bằng `tien_ich.py`). Khi brochure và sa bàn nhà mẫu khác nhau, Tú chọn theo sa bàn.
- 2026-12-30 — **2.186.0** Altus City là sa bàn vùng riêng (`SB_VUNG` có `home`, `gonNhan`), cụm `al-*` dựng bằng `scripts/mo-hinh/altus.py`. Tọa độ nhà ở `scripts/mat-bang/altus/altus.json`; `xuat.py` sinh `du-an.json`, `the-alto-can.json`, `cong-trinh.json`, ảnh sơ đồ và layout, không sửa tay. Mã lô: 04, 13, 14 thay bằng 03A, 12A, 12B. Có giá hoặc tình trạng lô thì thêm `gioHang` vào `the-alto-can.json`. Cụm dài quá 650 m tính từ tâm phải tăng `M.ti`.
- 2026-12-30 — **2.184.0** Chuẩn dựng tòa nhà: (1) đường bao từng cánh lấy từ mặt bằng tầng hoặc tổng mặt bằng; (2) khớp lên ảnh vệ tinh, đo độ nghiêng theo sống dọc của tháp; (3) mặt đứng, mái theo ảnh thực tế; (4) so lại cùng góc với ảnh thật trước khi giao. Mẫu: `lt()`, `cn()` trong `scripts/mo-hinh/empire.py`.
- 2026-12-30 — **2.183.0** The Harmonie: chính sách sửa ở `scripts/mat-bang/harmonie_cs.py`, không sửa tay `chinh-sach.json`. Có bản vẽ mặt đứng thì cao độ tầng lấy theo bản vẽ. Tệp tầng đã có `p`, `mau` thì chỉ thay phần cần đổi, không ghi đè cả tệp bằng kết quả `harmonie.py`.
- 2026-12-30 — **2.182.0** Mặt sát đất của cụm `song-*` (cỏ, lối, quảng trường) nướng bằng Blender thành `song-*-nen.webp`, không xếp nhiều mặt phẳng chồng nhau. Dựng lại bằng `BPY=<python có bpy> python3 bo_song.py <cụm>`. Ảnh nền tối đa 4096 điểm mỗi cạnh. Ranh vẽ phải bám mép lô trên ảnh vệ tinh.
- 2026-12-30 — **2.181.0** Mô hình Old Money ở `scripts/mo-hinh/old_money.py`, cụm `om-*` (khai trong `mo-hinh-vung.json`, vùng Thủ Thiêm). Chạy `old_money.py khoi` để lấy `ll`, `toa` cho `vung-trung-tam/du-an.json`. Ảnh vệ tinh nghiêng khác nhau từng mảnh: đo chân nhà theo đường bao bản đồ hoặc mặt bằng, không đo theo mái. Không đăng bản vẽ có dấu của đơn vị môi giới khác.
- 2026-12-30 — **2.180.0** Vùng Thủ Thiêm gộp Old Money và hai bờ sông. Công trình công cộng khai ở `vung-thu-thiem/cong-trinh.json` (`nhan` có chữ "phương án" khi chưa xây), mô hình `scripts/mo-hinh/bo_song.py`, cụm `song-*`; `nhe: true` cho cụm luôn vẽ. `region.json` thêm `congTrinh`, `phu`, `home`. Trước khi đóng gói phải `git fetch` và ghép theo từng mục: ba gói liên tiếp trong ngày đã ghi đè tệp dùng chung của nhau.
- 2026-12-30 — **2.179.0** Chọn căn ở sa bàn Thủ Thiêm dùng chung `canBoc` với Thành phố mới: khai trong `vung-trung-tam/du-an.json`, dữ liệu ở `assets/tools/vung-thu-thiem/tang/`, đường dẫn ảnh ghi từ gốc `/assets/`. Mô hình lấy đường bao từ `scripts/mo-hinh/bao-thu-thiem.json`, cùng phép khớp với mặt bằng (`scripts/mat-bang/thu-thiem/`). **Trước khi đóng gói phải lấy lại bản mới nhất trên GitHub và gộp theo từng mục** trong `articles.json`, `project-profiles.json`, `mo-hinh-vung.json`, `CHANGELOG.md`; không chép đè cả tệp dùng chung.
- 2026-12-30 — **2.177.0** (Tú chốt): **làm dự án là làm trọn một bộ**: 3D, mọi tầng, chọn căn, layout, bài, bản tính, Maps, Tìm nhà. Chuẩn chọn căn trên sa bàn vùng: mỗi căn trong `tang/<dự án>.json` phải có đa giác `p` (chạy `scripts/mat-bang/da_giac.py`, đối chiếu diện tích, soát ảnh `/tmp/dg-*.jpg`), mỗi mẫu có `mau[..].anh`; `dx:1` là căn thật đối xứng với bản vẽ; thiếu bản vẽ thì ghi `thieuLay`. `lo` là phần khoét trống, `toMau` tô nhạt theo loại căn. The Harmonie mở qua `the-harmonie-sa-ban/index.html` (chuyển sang sa bàn vùng); đổi tệp tầng thì chạy lại `harmonie_gio.py`. Không ghi `du-an-nen.json` bằng `open(...,"w")` trước khi dựng xong chuỗi.
- 2026-12-30 — **2.178.0** (Tú chốt): **làm dự án là làm trọn một bộ**: 3D, mọi tầng, chọn căn, layout, bài, bản tính, Maps, Tìm nhà. Chuẩn chọn căn trên sa bàn vùng: mỗi căn trong `tang/<dự án>.json` phải có đa giác `p` (chạy `scripts/mat-bang/da_giac.py`, đối chiếu diện tích, soát ảnh `/tmp/dg-*.jpg`), mỗi mẫu có `mau[..].anh`; `dx:1` là căn thật đối xứng với bản vẽ; thiếu bản vẽ thì ghi `thieuLay`. `lo` là phần khoét trống, `toMau` tô nhạt theo loại căn. The Harmonie mở qua `the-harmonie-sa-ban/index.html` (chuyển sang sa bàn vùng); đổi tệp tầng thì chạy lại `harmonie_gio.py`. The Ten cùng cách: `the-ten-sa-ban/`, `layout_the_ten.py`, `the_ten_gio.py`. Mỗi gói phải dựng trên bản GitHub mới nhất: hai gói làm song song mà thả lần lượt sẽ đè tệp dùng chung của nhau. Không ghi `du-an-nen.json` bằng `open(...,"w")` trước khi dựng xong chuỗi.
- 2026-12-30 — **2.177.0** Thủ Thiêm đợt 2, `scripts/mo-hinh/thu_thiem.py`. Vị trí dự án đang xây lấy theo ranh công trường trên ảnh vệ tinh, không giải từ hai ga metro; đổi neo thì sửa cùng lúc `SB_DA.neo` và `georef.json`. Dự án chưa có tổng mặt bằng công bố (Lotte 2A, Sun 2C, phần còn lại của Metronas) phải ghi minh họa. Khối đơn giản và mô hình chi tiết sinh từ cùng một bộ số.
- 2026-12-30 — **2.176.0** Bắt đầu dựng vùng Thủ Thiêm theo chuẩn §19.1 (Tú giao 30/12). Đợt 1: Empire City. Cụm mô hình khai ở `data/mo-hinh-vung.json` khóa `vung-thu-thiem`; trường `toa` cho phép nhiều cụm chia nhau một dự án; dự án đưa lên đầu sa bàn khai `noiBat` trong `region.json`. Các đợt sau: Sala (Sarene, Savila) và The Metropole, rồi Metronas.
- 2026-12-30 — **2.175.0** Khu nhà thấp tầng trên sa bàn vùng chọn theo **lô**: tệp `tang/<dự án>.json` có `lo:true`, mỗi lô có đa giác `p`; mô hình nhà giữ nguyên, không cắt. Nhà dựng theo đúng mẫu ghi trên sơ đồ lô, không rải một mẫu cho cả dãy. Diện tích "điển hình của mẫu" (`dh`) phải ghi rõ, không trình bày như diện tích từng lô. Mặt bằng lấy trên mạng chỉ dùng khi là bản vẽ của chủ đầu tư, tổng căn đối chiếu được, đường bao khớp ảnh vệ tinh; cắt bỏ phần có dấu của đơn vị khác. Thiếu tầng nào ghi rõ tầng đó.
- 2026-12-30 — **2.174.0** Mặt bằng tầng chỉ được coi là xong khi **tổng căn đếm từ bản vẽ bằng số căn chủ đầu tư công bố**. Tầng lẻ và tầng chẵn có thể khác mã căn vì duplex: phải có bản vẽ từng nhóm tầng. Trước khi báo thiếu, mở hết thư mục con trong link Tú gửi, gồm brochure.
- 2026-12-30 — **2.173.0** Mặt bằng từng tầng trên sa bàn vùng: dự án khai `canBoc` trong `du-an-nen.json`, dữ liệu dựng bằng `scripts/mat-bang/` (dùng lại phép đặt bản vẽ của `scripts/mo-hinh/`). Chỉ làm dự án có mặt bằng của chủ đầu tư; tầng chưa có bản vẽ thì không hiện, không suy ra từ tầng khác. Tú báo: Artisan Park cụm K5 đang xây; lô G9B.209 là SH3a. Tầng giật cấp Nam Mekong lấy theo mặt bằng tầng 21–30.
- 2026-12-29 — **2.171.0** Artisan Park: SH là shophouse, TH là townhouse có sân đậu xe (Tú chốt). Số sau mã là kiểu mái: 1 nhọn, 2 ngang, 3 nghiêng. Mã từng lô ở `MA` trong `scripts/mo-hinh/artisan.py`, không tự chia xen kẽ.
- 2026-12-29 — **2.170.0** Thứ tự Sycamore trên bản đồ: Heights, Hill (hai tháp ở giữa), Grand. Khu có tổng mặt bằng và sơ đồ căn: khớp ranh lô vào mép đường vệ tinh trước, rồi đặt từng căn. Sửa `tuyen` trong `metro.json` thì sửa `lech(s)` trong `a1.py` cùng lúc.
- 2026-12-29 — **2.169.0** Tú chốt số The Ten theo chủ đầu tư: 300 căn, đất 13.654 m². Có bản vẽ từng mẫu căn thì khai cửa theo mẫu căn rồi lặp theo mặt bằng tầng (`the_nest.py`).
- 2026-12-29 — **2.168.0** Mặt bằng tầng chỉ có dạng ảnh vẫn đọc được: khóa tỷ lệ theo diện tích căn hoặc khoảng cách ghi trên bản vẽ, đặt theo tổng mặt bằng, rồi chiếu lại lên ảnh vệ tinh. Công trình đã xây thì ảnh thực tế là chuẩn mặt đứng.
- 2026-12-29 — **2.167.0** Tú yêu cầu đúng vị trí và khoảng cách các tòa; dự án nào đủ dữ liệu thì dựng chính xác. Có mặt bằng tầng thì đọc tường, cửa sổ, ban công thẳng từ bản vẽ, không chia đều. Ngưỡng sai số ở §19.1.
- 2026-12-29 — **2.165.0** Khu có giỏ hàng từng lô: dựng nhà chi tiết nhưng phải giữ dấu màu của lô còn trong quỹ và lô đang chọn (`ap` trong `mo-hinh-vung.json`). Tú xác nhận thứ tự tháp Sycamore từ phía công viên: Heights, Hill, Grand.
- 2026-12-29 — **2.164.0** Một đồ án có thể có nhiều bản vẽ sử dụng đất (lấy ý kiến, trình duyệt). Trước khi thay bản vẽ trên Maps phải so cách chia lô, bảng ký hiệu và ngày đăng; chỉ dùng tờ gần quyết định duyệt nhất.
- 2026-12-29 — **2.163.0** Đợt 2 vùng chuẩn. Tổng mặt bằng của chủ đầu tư được nắn lên ảnh vệ tinh bằng đường nội khu hiện hữu, sai số ghi lại; bản vẽ môi giới và phối cảnh chủ đầu tư vênh nhau thì theo phối cảnh chủ đầu tư (thứ tự ba cụm tháp Sycamore). Tài liệu đào tạo nội bộ chỉ dùng để xem hình khối, không đăng ảnh, giá, tỷ lệ bán.
- 2026-12-29 — **2.162.0** Tú chốt: từ nay làm sa bàn theo **vùng** gồm nhiều dự án; Thành phố mới Bình Dương là chuẩn. Nền giữ ảnh vệ tinh; dự án và công trình Tú chỉ định phải đúng phối cảnh về kiến trúc và cảnh quan. Xem §19.1.
- 2026-12-28 — **2.158.0** Khu đô thị bán theo từng phân khu: sa bàn chỉ dựng phân khu có mặt bằng phân lô. Văn bản đủ điều kiện bán phải đối chiếu đúng phân khu, không lấy văn bản của phân khu khác. Phương án thanh toán chưa có tỷ lệ từng đợt thì ghi trong bài, không đưa vào bản tính.
- 2026-12-27 — **2.157.0** Hồ sơ “Celesta” trên MY ERA là Celesta Gold, không dựng hai lần. Trang khu đô thị dẫn sang công cụ của phân khu đang bán.
- 2026-12-27 — **2.156.0** Khu nhiều phân khu mà giỏ chỉ có một phần: sa bàn chỉ dựng căn cho phần có mặt bằng, phần còn lại vẽ khối và ghi rõ minh họa. Căn chưa có diện tích và layout thì gắn `khongMau`, không mượn hình căn gần giống. Hàng chuyển nhượng: bài nêu rõ ai là bên bán, số còn phải trả chủ đầu tư và tình trạng thế chấp.
- 2026-12-27 — **2.155.0** Dự án đã bàn giao nhưng chủ đầu tư còn bán: bài nêu việc cần kiểm tra trên giấy tờ (sổ, thế chấp) ngay đầu trang. Đợt thanh toán chưa có ngày thì hiện "Theo thông báo", không đặt ngày giả định. Tháp cao trên ảnh vệ tinh: khớp mái trước, rồi dời về chân theo chiều cao (khoảng 0,43 điểm ảnh mức 19 cho mỗi mét, về phía bắc).
- 2026-12-27 — **2.154.0** Dự án ký hợp đồng thuê dài hạn trước, mua bán sau: giá đại diện trên thẻ, giỏ và biểu đồ là tổng giá mua bán gồm VAT, giá thuê ghi riêng; bài phải nói ngay đầu trang loại hợp đồng khách ký hôm nay. Bản tính tách khách Việt Nam và khách nước ngoài.
- 2026-12-27 — **2.153.0** Chính sách bán hàng đã quá ngày hiệu lực mà chưa có bản mới thì vẫn dựng được bản tính, nhưng bài, biểu đồ và bản tính đều phải ghi ngày hết hiệu lực và "cần xác nhận lại"; phương thức còn được xác nhận đứng đầu. Tên chủ đầu tư ghi theo văn bản pháp lý, không theo tên nhà phát triển trên hệ thống giỏ hàng (Westique: TD ICONIC, VCRE là nhà phát triển).
- 2026-12-27 — **2.152.0** Diện tích trên giỏ hàng phải đối chiếu với mặt bằng của chủ đầu tư và đơn giá/m² trước khi đăng (Arcadia: cột diện tích trên hệ thống bị lệch dòng). Tầng 4, 13 ghi theo mã giỏ hàng (3A, 12A), bài nêu rõ tên trong bản vẽ. Hoàn tiền chưa rõ ngày trả thì trừ vào đợt nhận nhà.
- 2026-12-29 — **2.172.0** (Tú duyệt): Maps và sa bàn 3D cần mở lượt xem, theo §21.
- 2026-12-27 — **2.151.0** (Tú duyệt "cách A"): bộ đếm duy nhất được thêm là PostHog qua `assets/js/do-luong.js`, cấu hình ở `site.config.json > doLuong`. Khách chưa đồng ý cookie thì chạy chế độ không lưu gì trên máy (persistence memory), không ghi màn hình, không tự bắt mọi cú bấm, không gửi tên, số điện thoại, email. Bật khóa thì phải cập nhật Chính sách bảo mật mục 4 và 5 cùng lúc.
- 2026-12-25 — **2.129.0** Trước khi đặt sa bàn phải xác định đúng khu đất bằng ít nhất hai dấu mốc độc lập (đường, rạch, công trình kề bên, ảnh công trường của Tú), không tin ghim ước lượng hay toạ độ trang rao bán. Mẫu "stacking plan" không có giá và ngày thì không coi là tình trạng bán. Có lịch thanh toán chính thức của chủ đầu tư thì thay ngay các mốc giả định trong bản tính.
- 2026-12-25 — **2.130.0** Khi bản vẽ có nhiều tỷ lệ (sơ đồ nhỏ, mặt bằng chi tiết, tổng mặt bằng), khoá tỷ lệ theo mặt bằng chi tiết có diện tích công bố rồi truyền sang các trang khác qua lõi thang, không ước từng tháp riêng. Mẫu căn chưa có layout thì dùng ảnh đường bao ghi rõ "chưa có bản vẽ nội thất", không để khung tự lấy layout của mẫu khác. `khung.xoay` ngược dấu với góc quay thuận kim đồng hồ: luôn chụp từ trên xuống để kiểm mặt bằng nằm đúng trên khối.
- 2026-12-25 — **2.131.0** Dự án thấp tầng chưa có bản phân lô: nắn phối cảnh tổng thể lên ảnh vệ tinh bằng từ 6 giao lộ trở lên, kiểm lại bằng diện tích công bố, rồi dựng theo dãy nhà với `loMinhHoa` và `loaiNha`. Không đặt mã lô, không nêu số căn; khu chưa công bố thì ghi "chưa công bố loại". `khuView.ty` = 540 − y.
- 2026-12-25 — **2.132.0** Danh mục căn trên hệ thống đại lý có thể có mã trùng (012A và 12A) hoặc thiếu mã: luôn đếm lại theo mặt bằng và cơ cấu công bố trước khi dùng. Căn có trên bản vẽ mà thiếu mã thì dựng khối, ghi "chưa có mã trong danh mục", không tự đặt mã.
- 2026-12-25 — **2.133.0** Gắn mã căn lên mặt bằng phải theo đường chỉ dẫn từ nhãn đến căn trên bản vẽ, không suy theo diện tích hay thứ tự số (các căn cùng mẫu có diện tích gần bằng nhau). Mã tầng đối chiếu danh mục căn: Masteri CT2 dùng 08A cho tầng 7, 12A cho tầng 13.
- 2026-12-25 — **2.134.1** Rổ hàng che số tầng thì đăng đúng mã trong rổ và khoảng tầng, không đoán tầng, không thắp sáng một căn cụ thể trên sa bàn. Dữ liệu đặt ở `can-ho.json` trường `ro`.
- 2026-12-25 — **2.135.0** Mã căn có thể lệch số tầng (Eaton Park: số giữa mã = tầng trừ một); luôn đối chiếu nhãn tầng trên bản vẽ. Tháp đã xây thì áp sơ đồ định vị vào mái tháp trên ảnh vệ tinh, sau đó dịch về chân công trình vì mái bị nghiêng theo góc chụp.
- 2026-12-25 — **2.136.0** Dự án đã bàn giao, không có chính sách thanh toán: hồ sơ đặt `mode: "manual"`, giá từng căn vẫn nạp sẵn vào bản tính vốn. Rổ MY ERA có dòng đảo cột tim tường và thông thủy (The MarQ): số lớn hơn là tim tường, luôn đối chiếu bản vẽ mẫu căn. Ảnh vệ tinh chụp nghiêng: đo độ nghiêng trên một mặt đứng thấy đủ từ mái đến chân rồi mới dời khối về chân.
- 2026-12-25 — **2.137.0** Căn bán theo hình thức chuyển nhượng hợp đồng mua bán (Grand Marina): giá gồm VAT đặt `vatKpbt: 1`, `vat: 0`, kinh phí bảo trì tính theo hợp đồng gốc nên không cộng, ghi rõ trong phiếu. `khung.xoay` của mặt bằng ngược dấu với góc trục x đo trên bản đồ (y xuống nam): trục x lệch 42,8° về nam thì ghi -42.8. Số căn đổi vị trí theo nhóm tầng: mẫu căn phải kèm nhóm tầng.
- 2026-12-25 — **2.138.0** Dự án từng đổi thiết kế: đối chiếu tổng số căn và số phòng của mặt bằng với số công bố hiện hành trước khi dùng. Mặt bằng One Central đang lan truyền (10 căn mỗi tầng, khách sạn 250 phòng) không khớp 214 căn và 231 phòng, không dựng căn từ bản đó.
- 2026-12-25 — **2.139.0** Dự án chỉ có phối cảnh tổng thể nhìn xiên: chuyển vị trí tháp sang ảnh vệ tinh bằng phép chiếu, khóa theo góc thửa, mép đường và tháp đã có sa bàn, rồi so diện tích đường bao với số công bố trước khi dùng. Chiều cao chưa công bố thì ghi minh họa ngay trên thẻ khối. Khu đô thị có phân khu đã dựng căn: lấy khối từ sa bàn phân khu, không dựng lại.
- 2026-12-27 — **2.150.0** Dự án chưa ký hợp đồng mua bán: đầu bài phải nói rõ đang ký loại giấy tờ gì, giá ghi là "giá tham khảo", nhãn căn ghi "trong giỏ" thay vì "mở bán". Bản tính: `truKyQuy` trừ tiền ký quỹ vào đợt ký, `htls` đặt trong từng phương thức khi thời gian hỗ trợ lãi khác nhau. Phối cảnh "ven sông" phải đối chiếu khoảng cách thật trên bản đồ.
- 2026-12-27 — **2.149.0** (Tú: nền bản đồ của 3D bị mờ) Nền sa bàn gồm bốn lớp: trong dự án z18–z19, vành sát dự án `osmGan` z17 (điện thoại z16), vành giữa z15, vành xa z12. Kiểm nền bằng ảnh chụp toàn cảnh sau khi tải đủ bốn lớp, trên máy tính và điện thoại. Nơi Esri chưa có z19 (LA Home, Waterpoint, Solaria Rise, Green Paradise) khai `nen.zMax: 18`; muốn nét hơn phải có khoá Google Map Tiles.
- 2026-12-26 — **2.148.0** Văn bản đủ điều kiện bán có liệt kê mã căn thì phải đối chiếu từng mã trong giỏ; căn không có trong danh sách phải nêu rõ trong bài và báo Tú. Diện tích đất lấy theo kích thước in trên mặt bằng phân lô khi giỏ hàng gán một số chung cho cả loại nhà.
- 2026-12-26 — **2.147.0** Bản tính: đợt cố định hằng tháng dùng `moiThang` (`soTien`, `den`), đợt đóng cho đủ tỷ lệ dùng `denDu`, phương thức có bảng giá riêng dùng `giaGoi` (bảng theo giá niêm yết, căn thiếu thì công thức suy từ bảng và phải ghi rõ trong bản tính). Văn bản đủ điều kiện bán phải đọc đúng lô được cấp, không lấy văn bản của nhà phố ghi cho căn hộ.
- 2026-12-26 — **2.146.0** Bản tính: phí bảo trì theo m² dùng `kpbtM2` (nhân diện tích thông thủy), ưu đãi theo m² dùng `ck[].soM2` và `toiDa`. Tháp cùng thiết kế xoay hướng thì số hóa một mặt bằng rồi xoay hoặc lật, kiểm số căn từng tầng. Trang trống có thể ghi sai chủ đầu tư, luôn đối chiếu giấy phép trước khi viết.
- 2026-12-26 — **2.145.0** Khi mã giỏ hàng và mã trên tổng mặt bằng lệch nhau thì lấy tổng mặt bằng của chủ đầu tư làm chuẩn cho mẫu nhà, diện tích; dùng giá để đối chiếu khu. Hai khu có tên gần giống nhau (A và A2) phải ghi rõ trong bài.
- 2026-12-26 — **2.144.0** Chính sách hoàn tiền: dùng `ckThanhToan` và `truTT`, không ghi thành chiết khấu giá, để VAT và giá hợp đồng giữ nguyên. Công văn miễn giấy phép xây dựng phải ghi đúng là miễn, không ghi thành giấy phép. Đường dẫn trang đã có thì giữ nguyên khi đổi tên hiển thị.
- 2026-12-26 — **2.143.0** Hai tháp đánh số tầng khác nhau (12, 13, 14 và 12A, 12B, 12C): đặt `locTang: true` và `tangCao` trong `SB_DA`. La bàn trên bản vẽ bán hàng có thể chỉ là minh họa: hướng căn lấy theo góc đã khớp trên ảnh vệ tinh. Lịch thanh toán chỉ thấy trên trang môi giới thì không đăng, dùng `mode: manual` và ghi rõ đang chờ văn bản. Tên loại căn theo chủ đầu tư, nếu bản vẽ ghi khác thì nêu trong bài.
- 2026-12-26 — **2.142.0** Tháp đang xây thấy rõ trên ảnh vệ tinh: khớp mặt bằng vào bốn góc mái, rồi dời theo độ nghiêng của ảnh về chân tháp; tỷ lệ khóa theo diện tích tim tường. Kiểm diện tích từng căn bằng tổng diện tích sàn công bố. Diện tích chủ đầu tư chưa công bố thì để trống. `ban-tinh.js` hỗ trợ đợt sau bàn giao (`sauBanGiao`), VAT kèm giải ngân (`vatThem` ở đợt ngân hàng). Văn bản đủ điều kiện bán ghi đất đang thế chấp thì nêu trong bài.
- 2026-12-25 — **2.140.0** Khu biệt thự có tổng mặt bằng: số hóa đủ mọi lô, đếm khớp văn bản đủ điều kiện bán, chỉ thắp sáng căn có trong rổ. Căn có giá trong file chủ đầu tư nhưng không có trong rổ ERA thì không đăng. Mẫu nhà chưa có bản vẽ hiện mẫu gần nhất và ghi rõ là tham khảo. Sa bàn thấp tầng mới phải thêm vào danh sách `book.low` trong `scripts/project-tools.mjs`. Tiến độ trong văn bản nhà nước lệch lịch bàn giao thì nêu trong bài.
- 2026-12-24 — **2.128.0** Mặt bằng phải lấy theo **từng nhóm tầng**, không dùng tầng điển hình cho mọi tầng: số căn có thể dồn lại ở tầng trên của duplex và tầng áp mái. Kiểm bằng tổng số căn cộng qua mọi tầng so với số công bố, và diện tích từng căn trong giỏ. Ảnh tổng thể nhìn thẳng từ trên xuống dùng được để đặt vị trí khi đường bao tháp vector trùng mái trong 1 m; tỷ lệ ảnh khoá theo kích thước tháp. Mẫu căn chưa có layout riêng thì lấy nét vector của chính căn đó trên bản vẽ chủ đầu tư.
- 2026-12-24 — **2.127.0** Dự án chỉ có ảnh mặt bằng tầng và sơ đồ vị trí tháp: số hoá đường bao căn trên ảnh, kiểm bằng diện tích tim tường (sai dưới 2%); tỷ lệ sơ đồ vị trí khoá theo diện tích khu đất công bố và kích thước tháp, không theo hàng rào trên ảnh vệ tinh. Căn có giá nhưng chưa có mặt bằng tầng (shoplot, penthouse) ghi `chuaLayout: true`: vào danh sách và phiếu giá, không vẽ vị trí. Căn thuộc nhóm chính sách khác nhau trong cùng tháp dùng `pt` theo từng căn.
- 2026-12-24 — **2.126.0** Dự án có bản CAD tầng tô màu từng căn: tách đường bao căn từ lớp tô màu, kiểm bằng diện tích tim tường (sai dưới 1%) trước khi gán mã. Chiết khấu có điều kiện khai ở `chinh-sach.json > khu.*.tuyChon` (`muc` = [tên, tỷ lệ], `tru` = phương thức không áp dụng), trừ lần lượt trước chiết khấu của phương thức. Tên loại căn hiển thị khai ở `project-profiles.json > typeNames`.
- 2026-12-24 — **2.125.1** (Tú chốt): Norton Park là tiêu chuẩn cho mọi dự án từ cấu trúc trình bày, bản tính, layout, giỏ hàng đến 3D; Claude làm trước các phần này. Tú gửi lời mở bài, clip đầu bài, mục 03 "Vì sao tôi chọn", SWOT và chấm điểm qua bảng nhập liệu. Claude không tự viết phần của Tú, báo tiến độ từng dự án mỗi lần giao gói. Chi tiết: [RULE-Norton-Park §7](docs/RULE-Norton-Park.md).
- 2026-12-24 — **2.122.0** (Tú chốt khi đối chiếu rổ hàng): căn đã rời rổ đại lý mà còn giá thì đặt `tinhTrang: "dot-truoc"`, giữ giá để tham khảo và ghi rõ ngày của đợt; không tính vào `primaryCount`, không ghi "đang mở bán". Rổ đổi kỳ thì đổi cùng lúc bài, bản tính, sa bàn, `project-inventory.json` và `project-profiles.json`.
- 2026-12-24 — **2.121.2** (Tú chốt, Altus City): bài dự án chỉ nêu có những loại sản phẩm nào và dẫn liên kết; diện tích, thiết kế, mặt bằng từng loại đặt ở trang mặt bằng & layout. Dự án nhiều phân khu có bài riêng cho từng phân khu, trang chính liệt kê phân khu. Phân khu dùng chung trang layout của dự án: `staticPlan` ghi slug của trang đó.
- 2026-12-24 — **2.121.1** (Tú chốt): (1) **mọi dự án theo cấu trúc hồ sơ và cách chấm điểm của Norton Park**, tổng điểm = trung bình cộng 19 chỉ số (3 nền tảng, 5 vị trí, 7 cư dân, 4 nhà đầu tư), không dùng cách trung bình 6 tiêu chí; (2) giữ thao tác sa bàn một ngón xoay, hai ngón kéo và thu phóng; (3) không đặt liên kết hệ thống nội bộ (MY ERA, Drive) vào bài công khai.
- 2026-12-21 — **2.113.0** Chuẩn hóa các hồ sơ dự án và phân khu khác theo Norton Park. Giữ nguyên trạng thái công bố, đường dẫn, điểm tác giả, nội dung vùng và các công cụ chuyên biệt.
- 2026-12-21 — **2.112.1** Khi sửa Norton Park, chạy `node tests/norton-park.mjs` để kiểm tra mã căn, diện tích, giá theo phương thức và điều hướng. Số căn theo thiết kế không thể hiện tình trạng còn bán.
- 2026-12-20 — Lấy Norton Park làm mẫu bắt buộc khi lập và rà hồ sơ dự án. Đọc [quy tắc Norton Park](docs/RULE-Norton-Park.md). Giữ bốn mục và toàn bộ công cụ chuyên biệt, trả về đúng đoạn đọc. Điểm tác giả tính theo 19 chỉ số.
- 2026-12-20 — **2.111.0** Theo yêu cầu đưa The Orbis vào Tìm nhà: thêm cờ `timNha` và `timNhaRegion` cho project-inventory, giữ dự án con khỏi hàng dự án trên trang chủ. Sa bàn vùng chỉ dùng footprint/vị trí minh họa nếu chưa có tổng mặt bằng được khớp; không tạo giá, tình trạng căn hoặc dữ liệu giao dịch khi chưa có nguồn.
- 2026-12-20 — **2.110.0** Bát trạch mặc định tắt. Dùng cùng chuẩn Bắc địa lý với sa bàn. Tách hướng camera, hướng đo theo hai điểm và hướng nhập tay. Không tự gán hướng cửa theo khối tháp. Đổi căn phải bỏ phép đo cũ. Không đưa năm sinh và giới tính vào URL, lưu trữ trình duyệt hay dữ liệu tư vấn.
- 2026-12-20 — **2.109.4** Dùng kinh tuyến trên nền bản đồ làm chuẩn Bắc địa lý. Góc đặt tháp chỉ xoay hình học và mặt bằng. Giữ hướng nhìn khi chuyển dự án và tầng trên nền chung.
- 2026-12-19 — **2.109.2** Thủ Thiêm tải chi tiết và vùng xa qua API bản đồ theo phần nhìn thấy. Giữ sơ đồ minh họa khi ảnh mất kết nối và kiểm tra mức phủ 2D lẫn 3D sau thay đổi camera.
- 2026-12-19 — **2.109.1** Khôi phục mặc định bản đồ thật theo mục 15 cho Thủ Thiêm. Sơ đồ dự phòng chỉ để định hướng. Nếu đổi hai mốc trong georef.json của Sala, đồng bộ region-map.js và kiểm tra lại cả 3D và 2D.
- 2026-12-19 — **2.109.0** Tìm nhà ưu tiên tìm kiếm và lối vào sa bàn. Dùng ảnh xem trước để tránh khởi tạo WebGL khi duyệt danh sách. Khối tháp Thủ Thiêm theo đường bao mặt bằng phải phân biệt với phối cảnh chính thức.
- 2026-12-19 — **2.108.0** Thí điểm xem tầng và căn trực tiếp trên nền chung Thủ Thiêm theo yêu cầu của Tú. Tách dữ liệu theo dự án, giữ sa bàn chi tiết hiện có.
- 2026-12-19 — **2.107.0** Chi tiết mặt đứng Blanca là minh họa, tạo trong trình duyệt từ các khối hiện có. Tách khỏi dữ liệu căn, chế độ xem tình trạng và mặt cắt. Giữ nguyên quy tắc giỏ hàng §16.
- 2026-12-18 — **2.106.0** Blanca dùng vật liệu minh họa tạo tại chỗ. Sa bàn chung Thủ Thiêm sinh từ region.json, danh mục tư vấn và khung tháp khi build. Giữ dữ liệu căn và giá tại trang chi tiết. Kiểm tra bằng tests/nat-architecture.mjs.
- 2026-12-18 — **2.105.1** thay quy ước nút chuyển xoay/kéo từ 2.102.0 trên 14 sa bàn dùng showroom.js. Một ngón xoay và nghiêng, hai ngón dời tâm và thu phóng, chạm căn trên mặt bằng để đặt tâm xoay. Chuột trái kéo, chuột phải xoay. Giữ nguyên dữ liệu. Kiểm tra bằng tests/nat-upgrade.mjs và tests/nat-touch-browser.js.
- 2026-12-18 — **2.105.0** tích hợp các thay đổi từ 2.103.0 vào nền 2.104.0. Trang theo vùng dùng `source: "project-directory"` trong `data/pages.json`, tự lấy hồ sơ đã công bố từ cùng danh mục với Tìm nhà. Khoảng cách đến ga Metro 1 là đường chim bay, chỉ tính với tọa độ đã xác minh. Sa bàn lưu góc nhìn trên máy, giữ nguyên hình học, giá và công thức. Hai tờ quy hoạch dùng để đối chiếu nội dung cùng bộ. Xem CHANGELOG.md.
- 2026-12-18 — **2.102.0** (Tú yêu cầu kiểm toán, nâng cấp UX/SEO/3D): thêm lối vào nhanh, nền đọc sáng thử nghiệm tùy chọn (giữ tối mặc định và giao diện riêng dự án/ấn phẩm), đếm dự án chính tự động; Tìm nhà chỉ vào sitemap khi đã công bố. Sa bàn giữ thao tác kéo bản đồ một ngón mặc định, thêm nút xoay; không đổi geometry, mã căn, nguồn giá, trạng thái, quy tắc định vị và hồ sơ pháp lý. Không thêm thư viện, không tự deploy. Xem docs/NAT-UPGRADE-2.102.0.md.
- 2026-12-15 — **2.92.0** (Tú: "các hình khối của tìm nhà, nguyên tắc để build khối là lấy từ đường nét layout căn hộ trên mặt bằng tầng"; duyệt phương án, làm mẫu Masteri Grand View trước): **khối toà cao tầng dựng từ đường bao căn hộ, hành lang, lõi thang của từng nhóm tầng**, thay cho hộp ghép và đường bao trên tổng mặt bằng (§17.2 bước 3, bước 15). Không có mặt bằng tầng thật thì giữ khối minh hoạ và ghi rõ. Nhà thấp tầng giữ theo lô. Các dự án còn lại chuyển sang sau khi Tú duyệt mẫu.
- 2026-12-12 — Không đổi version (nguyên tắc biên tập, Tú: "dẫn chứng nguồn báo quá nhiều… dữ kiện mâu thuẫn hãy báo lại cho tôi quyết chọn… mọi dữ kiện chỉ phục vụ những luận điểm của tôi… đừng cố dẫn giải nguồn"): thêm **§8.1A Giọng tác giả và dữ kiện**; §8.1 giữ phân tầng nguồn làm bước kiểm chứng trước khi viết, không dẫn giải trong bài. Áp dụng cho mọi bài mới và mỗi lần sửa bài cũ.
- 2026-12-09 — **2.84.0** (Tú: "dò lại vị trí ga, hướng tuyến cho chính xác nhất ở thời điểm hiện tại, tránh việc đi lấn lên các phần đất ở (nếu không phải là ga ngầm) làm ở tất cả các tuyến"): thay nguyên tắc "không cần hướng tuyến chính xác tối đa" của 2.76.0. **Tuyến metro trên bản đồ đi trên cao hoặc chưa rõ nổi/ngầm phải nằm trên trục đường hoặc hành lang nêu trong hồ sơ, không cắt qua khu dân cư**: đoạn đi theo trục đường bám tim đường OpenStreetMap (giữa hai làn khi đường có dải phân cách); đoạn ngầm cắt khối nhà, đoạn vượt sông, đoạn không có đường đi kèm giữ theo hồ sơ, đồ án. Tuyến quy hoạch dài hạn giữ nguyên nét đồ án trong khoảng 5,5 km quanh Bến Thành (nhiều khả năng đi ngầm). Ga chiếu lên tim tuyến mới; ga dời trên 100 m phải ghi trong ghi chú tuyến. Mỗi tuyến ghi rõ đoạn nào bám đường, đoạn nào giữ theo nguồn.
- 2026-12-05 — **2.83.0** (Tú: nền mờ do mây, thêm Rivera Nagomi, thử nền Google, đo lại vị trí căn): nền sa bàn chọn bản Wayback ít mây hoặc ảnh Google (khi có khoá); phân khu định vị lô từ nhãn mã căn trên mặt bằng của chủ đầu tư; mã căn dựng từ flycam phải đối chiếu mặt bằng chủ đầu tư (§17.2 bước 14).
- 2026-12-04 — **2.82.0** (Tú giao "làm 3D toàn khu Global", nguồn MY ERA, "không đủ thì search thêm bên ngoài"): **đại đô thị nhiều phân khu chưa có tổng mặt bằng gắn toạ độ** dựng chung một sa bàn toàn khu, mỗi nhóm toà một khu (mỗi ảnh mặt bằng tối đa 64 ô căn); vị trí toà số hoá trên ảnh vệ tinh z17 đối chiếu phối cảnh tổng thể của chủ đầu tư, ghi sai số trong `georef.json`. Khi chưa có layout chính thức: dựng **sơ đồ vị trí căn minh hoạ** (ghi rõ trên ảnh), không cắt từ mặt bằng; thẻ căn báo chưa có layout. Phân khu khác của khu đô thị dựng khối minh hoạ trong `cong-trinh.json`.
- 2026-12-04 — **2.81.0** (Tú gửi thegio.vn và 3 ghim, "tiếp"): khi trang của chủ đầu tư có **lớp SVG căn hộ trên ảnh mặt bằng**, lấy đường bao từng căn từ lớp đó thay vì số hoá tay; tỷ lệ ảnh kiểm chéo bằng diện tích tim tường của các căn. Ghim không ghi chú thích thì đặt theo nhãn công trình trên mặt bằng (cổng) và dùng ghim còn lại đo sai số. Loại căn lấy theo mặt bằng chủ đầu tư khi giỏ hàng đại lý ghi khác.
- 2026-12-04 — **2.80.0** (Tú giao Waterpoint từ MY ERA): **dự án có trang 360° flycam của ERA nhưng chưa có tổng mặt bằng gắn toạ độ** được định vị lô từ đường bao căn vẽ trên ảnh flycam (toạ độ góc ath/atv quy về mặt đất), rồi khớp phép đồng dạng vào ảnh vệ tinh bằng ít nhất 3 điểm đã thi công, ghi sai số. Ưu đãi chủ đầu tư đã hết hạn không đưa vào phiếu, ghi rõ trong bài.
- 2026-12-04 — Không đổi nguyên tắc nào: Tú gửi link 360° Waterpoint, thêm host `waterpoint.era.com.vn` vào `embedHosts` (chế độ nhúng).
- 2026-12-03 — **2.78.0** (Tú: "dựng khối, chia mặt bằng" Vinhomes Green Paradise; chọn "toàn dự án, minh hoạ" và "Claude tự khớp bờ biển"): **khu đất lấn biển chưa hiện trên ảnh vệ tinh** được định vị bằng phép đồng dạng vào công trình đã thi công quanh khu đất (đường ven biển, phần đã san lấp, đê lấn biển), ghi sai số từng mốc trong `georef.json`. Cùng ngày Tú gửi 3 ghim nút giao đã thi công (ảnh Google mới hơn Esri) nên đã giải lại từ ghim (`trangThai: giai-tu-3-ghim-tu-gui`); ghim ưu tiên hơn mốc tự chọn. Ghim dồn một phía thì phải ghi sai số phía xa ghim. Dự án chưa có bảng hàng dựng toàn bộ lô minh hoạ theo §17.2 bước 11.
- 2026-12-01 — **2.76.0** (Tú: "hiện trạng quan trọng có 9 tuyến… ghi rõ cụm tuyến dự kiến triển khai trong giai đoạn 2030, các tuyến còn lại để ở cụm tuyến dài hạn"): bản đồ metro chia **cụm đến 2030** (`cum:"2030"`, nhóm `metro`, mặc định hiện) và **cụm dài hạn** (nhóm `plan`, mặc định ẩn). Danh sách cụm 2030 theo sơ đồ Tú gửi; thêm/bớt tuyến chỉ khi Tú cập nhật sơ đồ. Tuyến chưa khởi công trong cụm 2030 dùng trạng thái `chuan-bi`. Không cần hướng tuyến chính xác tối đa; giữ ghi chú "gần đúng".
- 2026-11-28 — **2.68.1** (Tú: "mức độ lệch của nền bản đồ quy hoạch và map… khắc phục được không"): **sai số gắn tọa độ phải đo bằng đối tượng chi tiết** (đường tim sông, hồ, bờ biển OpenStreetMap), không đo trên ranh hành chính giản lược — cách đo cũ báo 370 m trong khi lệch thật khoảng 820 m. Ảnh công bố được nắn theo trường hiệu chỉnh cục bộ khi tờ gốc co giãn không đều; đối tượng vẽ lại từ tờ đó (như VĐ5) phải dời theo cùng phép nắn.
- 2026-11-28 — **2.69.0** (Tú: thêm VĐ3.5, "soi ở thành phố mới Bình Dương đường Võ Nguyên Giáp"): tuyến vẽ lại từ bản đồ công bố, nếu có đoạn trùng đường hiện hữu thì **đối chiếu với đường thật trên OpenStreetMap và khớp đoạn đó theo đường thật**, ghi rõ trong ghi chú.
- 2026-11-25 — Không đổi nguyên tắc nào: Tú gửi link bản 360° Blanca City, thêm host `360blancacity.com` vào `embedHosts` (chế độ mở tab mới, như Nam Mekong và SkySOLIS).
- 2026-11-24 — **2.66.0** (Tú giao dò lại hạ tầng trên bản đồ): **hình học tuyến lấy lại từ bản đồ công bố phải ghi là "vẽ ước lượng"** (`st:"uoc"`), kèm sai số vị trí và nguồn là tờ bản đồ cụ thể. Số đo chiều dài tính trên tuyến vẽ lại phải nói rõ **không phải số liệu trong hồ sơ** (§8.1: không nâng số do mình đo lên ngang số liệu chính thức).
- 2026-11-24 — **2.64.0** (Tú: "việc xác nhận màu cần chính xác cao để không sai khi tư vấn quy hoạch. nếu không thể đúng 100% thì bỏ luôn cách lựa chọn đất"): **bản đồ quy hoạch lên web bằng chính ảnh công bố đã gắn tọa độ, không vector hoá loại đất theo màu.** Đo trên tờ 16: màu đọc được lệch dưới 7 đơn vị RGB so với chú giải và hai màu chú giải gần nhau nhất cách 21 đơn vị, nên **không lẫn giữa các loại đất**; nhưng vài màu nhạt trùng với nền bản đồ — hồng nhạt "sân golf" bắt được 97% diện tích là nền, không phải sân golf. Vì không loại hết được nhầm lẫn với nền, lớp vector suy ra từ ảnh chỉ được dùng làm công cụ xem nhanh và phải ghi rõ "chỉ tham khảo"; lớp dùng để tư vấn là ảnh gốc.
- 2026-11-24 — **2.62.0** (Tú: "giao diện dễ sử dụng, nút cập nhật rổ hàng, check căn trên 3D không thấy"; duyệt: đọc thẳng Google Sheet, lọc căn còn trống, gọn nút điện thoại, kiểm nền bản đồ mờ): tra căn phải bay tới đúng căn và cắm ghim; trên điện thoại công cụ phụ gom vào nút "Thêm".
- 2026-11-24 — **2.61.0** (Tú: "đọc đúng quy tắc cấu trúc mẫu ở dự án Nam Mekong… dò lại tất cả dự án đã làm xong"): mọi sa bàn dự án dựng theo khung Nam Mekong (§17.2 bước 8), mỗi dự án một sa bàn riêng; bản tính hiện trực tiếp trong thẻ căn của Tìm nhà, kể cả Artisan Park. Bóc tầng trên sa bàn vùng (2.59–2.60) thôi dùng.
- 2026-11-21 — **2.55.0** (Tú giao: quét mọi vùng trên web và dựng sa bàn tiếp nối, cần gì hỏi): **mỗi nhóm vùng một sa bàn**, dùng chung `assets/tools/nam-mekong/showroom.js` qua `window.SB_VUNG` (xem §19). Thứ tự: 1 Trung tâm TP.HCM · 2 Thủ Đức · 3 Bình Dương (QL13, Mỹ Phước – Tân Vạn) · 4 Phía Nam · 5 Long Thành – Đại Phước · 6 Tây Bắc, Miền Tây · 7 Kinh tế biển. Toạ độ dự án: dùng toạ độ có nguồn đã có trong bản đồ dự án của website, còn lại xin Tú (Google Maps); không đặt theo ước lượng.
- 2026-11-21 — **2.54.0** (Tú duyệt: nền tảng có nút hiện tất cả dự án, chạm khối mở hồ sơ, giỏ hàng; sau này Tìm nhà đi theo vùng): **dự án chưa có giỏ hàng vào sa bàn bằng toạ độ Tú gửi** (Google Maps), không tự đoán vị trí khi ảnh vệ tinh cũ hơn công trình. Khối minh hoạ phải nhẹ, ưu tiên thao tác mượt; thẻ dự án ghi rõ "khối minh hoạ, chưa theo mặt bằng". Khi có bảng hàng mới bật chọn căn.
- 2026-11-21 — **2.53.0** (Tú gửi mặt bằng tầng 1, 2 và phối cảnh 360° vòng xoay A1): mặt bằng khối đế của chủ đầu tư được **khớp vào đường bao khối đế bằng phép đồng dạng tối ưu theo cạnh ảnh**, cắt theo đường bao, ngoài khối trong suốt, giữ nhãn diện tích. **Công trình mốc ngoài dự án** (ga, WTC, Trung tâm Hành chính) để trong `cong-trinh.json`: vị trí số hoá trên ảnh vệ tinh (ghi rõ gần đúng), số tầng theo nguồn công bố, chỉ ghi điều nguồn nói. Phối cảnh chủ đầu tư ghi rõ "phối cảnh chủ đầu tư"; khối dựng theo phối cảnh mà không có số đo ghi "minh hoạ".
- 2026-11-21 — **2.52.0** (Tú chốt: "chung một sa bàn", giỏ Artisan theo bảng tính 108 căn): **dự án cùng nền tảng dựng chung một sa bàn** trên cùng nền ảnh vệ tinh. Sa bàn Thành phố mới Bình Dương nằm ở `assets/tools/nam-mekong/` (Nam Mekong + Artisan Park, `artisan.json`). Dự án nhà phố đã xây xong: số hoá ranh từng dãy trên ảnh vệ tinh, chia đều theo số lô của mặt bằng phân lô, đối chiếu mã căn của quỹ đại lý với số lô (phải khớp 100%). Dự án dùng chung sa bàn khai báo `saBanTrang` kèm `#<khu>` và `anhSaBan` (thư mục ảnh đại diện riêng) trong `data/project-inventory.json`; ở Tìm nhà các dự án cùng nền tảng có sa bàn luôn hiện cạnh nhau.
- 2026-11-21 — **2.51.0** (Tú yêu cầu): nhóm dự án theo nền tảng trong Tìm nhà. Mở một dự án thuộc nền tảng thì chỉ hiện dự án đó, có nút bật các dự án khác cùng nền tảng.

- 2026-11-21 — **2.50.0** (Tú: minh hoạ khối đế và nhà ga, tuyến metro): hạ tầng quy hoạch trên sa bàn (metro, nhà ga) là **phương án theo tài liệu nguồn**, dựng trong `metro.json` có ghi nguồn; trên giao diện chỉ một dòng "phương án đang tham vấn" (§8.1), khối minh hoạ (đoàn tàu, mái ga) ghi rõ là minh hoạ. Khối dùng màu thật đặt `mau: 1` (alpha màu < 1 trong shader).
- 2026-11-21 — **2.49.0** (Tú: "Dựng nội dung tìm nhà cho Nam Mekong… giao diện sạch hơn"): sa bàn Nam Mekong `assets/tools/nam-mekong/` theo §17. **Có GCN thì ranh dựng từ sơ đồ thửa (độ dài cạnh, diện tích) rồi chỉ tịnh tiến lên ảnh vệ tinh**, giữ hướng Bắc của GCN. Toà cao tầng nằm xiên so với hướng Bắc thì đặt góc `xoay` trong `chan-thap.json`, không dựng bậc thang. Dự án chỉ có bảng giá theo trục: giá ghi "giá từ", căn ngoài bảng ghi "Liên hệ", **không thắp ô đèn khi chưa có tình trạng căn**. **Giao diện sa bàn không hiện ghi chú kỹ thuật** (phép chiếu, số ô ảnh, nguồn dựng khối); những thông tin đó nằm trong `georef.json` và CHANGELOG. Chỉ giữ dòng ghi nguồn ảnh nền mà nhà cung cấp bắt buộc.
- 2026-11-20 — **2.48.0**: Tú công bố trang Tự đánh giá dự án (`danhGia.congBo: true`).
- 2026-11-20 — **2.47.0** (Tú yêu cầu): dữ kiện tham khảo bật/tắt được; dữ kiện chỉ là thông tin, không điều hướng (build kiểm từ ngữ).
- 2026-11-20 — **2.46.0** (Tú chốt): bước đầu chỉ chọn dự án + nhu cầu; hồ sơ cá nhân ở cuối, câu hỏi theo nhu cầu (`apDung`).
- 2026-11-20 — **2.45.0**: bộ 29 thẻ theo tài liệu duyệt Tú đã sửa; lựa chọn thiên kiến có thể lấy theo dữ kiện từng dự án (`theoDuAn`).
- 2026-11-20 — **2.44.0** (Tú chốt): thang điểm tổng quan trong bài giữ nguyên, tách khỏi bộ chi tiết; nút sang bộ chi tiết đặt sau thang điểm; hồ sơ nhu cầu 11 câu (§18).
- 2026-11-20 — **2.43.0** (Tú chốt): khung 2.0 — 27 thẻ theo 6 chủ đề, hồ sơ nhu cầu tách riêng, 3 biểu đồ theo màu, giải nghĩa màu ở tổng kết, Tú chấm theo trọng số của khách (§18 viết lại).
- 2026-11-20 — **2.42.0** (Tú chốt): khách chỉ tự chấm, không nhận định tự động, không ghi tên tầng; thêm bước chọn dự án + nhu cầu có ghi chú trọng số, nút "Xem đánh giá của Tú", dự án tương tự (§18).
- 2026-11-20 — **2.41.0** (Tú yêu cầu "phát triển bộ tiêu chí đánh giá và tích hợp vào web"): thêm trang Tự đánh giá dự án `/danh-gia-du-an/` theo §18 (ngoại lệ có chủ đích của §9: `danh-gia.css` và `danh-gia.js` chỉ nạp ở trang này, không thư viện ngoài, không tăng trang chủ). Cờ `danhGia.congBo` mặc định `false` (bản xem thử, noindex, không có trong menu).

- **19/11/2026 — Chuẩn hoá quy trình dựng sa bàn dự án mới (§17).** Mọi dự án sau làm theo đúng §17: đầu vào xin trước, ba tầng định vị, tiêu chí nghiệm thu, ảnh đại diện chụp từ khối 3D, tự động hoá ký gửi bằng email.

- **19/11/2026 — Mốc định vị chỉ lấy trên công trình đã thi công.** Ghim đặt ở vị trí công trình chưa xây là ước lượng từ chính tổng mặt bằng, đưa vào phép giải sẽ tự khẳng định cái sai của mình. Chỉ dùng nút giao, vòng xoay, công trình đã có trên ảnh vệ tinh. Mốc càng xa nhau càng chắc.
- **19/11/2026 — Tương quan ảnh chỉ dùng để tinh chỉnh tịnh tiến, trong cửa sổ hẹp.** Dò tự động toàn ảnh, theo vùng hay theo từng khối đều hỏng: lưới lô lặp đều nên tương quan có nhiều đỉnh ngang nhau, lệch nhau đúng một dãy. Chỉ dùng sau khi điểm mốc đã cho hướng Bắc và tỷ lệ, tìm trong bán kính nhỏ hơn bước dãy, và chỉ nhận khi mười đỉnh cao nhất tụ trong 3 m, không chạm biên, tương quan tăng ít nhất 1,5 lần (`scripts/khop-sa-ban.py dich` tự kiểm ba điều kiện này).

- **19/11/2026 — Hình khối lấy từ bản vẽ trực giao, không lấy từ ảnh phối cảnh.** (Thay cho dòng cũ cùng ngày cho rằng mảng màu trên tổng mặt bằng là cảnh quan — sai, đã kiểm lại.) Phối cảnh là ảnh vẽ xiên nên không đo được. Tổng mặt bằng thì đo được: mảng tô công trình trên đó chính là đường bao chân công trình, dùng được. Mặt bằng tầng điển hình trong hồ sơ dùng để đối chiếu thứ tự toà con và hình dáng. *(Từ 2.92.0: toà cao tầng lấy hình khối từ mặt bằng tầng, tổng mặt bằng chỉ để đặt vị trí, xem §17.2 bước 15.)* Thiếu dữ liệu thì ghi rõ "chưa công bố", không đoán.
- **19/11/2026 — Ảnh nền bản đồ phải đi qua `/api/nen`.** Không nhúng thẳng đường dẫn ô ảnh của nhà cung cấp vào mã chạy ở trình duyệt: khoá sẽ lộ và không đổi được nhà cung cấp. Đặt mẫu đường dẫn ở biến môi trường `NEN_TILE_URL`, dòng ghi nguồn ở `NEN_GHI_NHAN`, loại ảnh ở `NEN_KIEU`. Không đặt gì thì chạy OpenStreetMap.
- **19/11/2026 — Không dùng ô ảnh vệ tinh Google.** Đường dẫn ô ảnh Google lưu truyền trên mạng không có giấy phép cho trang thương mại; muốn dùng Google phải qua Map Tiles API có tính tiền. Trang này đi đường khác (xem §15).

- 2026-11-19 — **2.33.0** (Tú: "dựng đi rồi up lên web luôn để test hoàn thiện"): khối tháp trong sa bàn dựng từ **số tầng công bố trong hồ sơ chủ đầu tư**, quy đổi bằng công thức cố định (2 tầng khối đế 5 m, tầng căn hộ 3,6 m) chia cho tỷ lệ trong `georef.json`. **Không đoán số tầng**: toà nào hồ sơ chưa công bố thì ghi "chưa có số tầng công bố", như cụm B5 · B6 · B7. Mặt bằng chân tháp còn là khối hộp; khi dựng theo hình gấp khúc thật phải ghi nguồn trang bản vẽ.
- 2026-11-19 — **2.31.0** (Tú hỏi: định vị khu đất sao phức tạp vậy, dự án sau có phải làm tay không): từ nay **định vị sa bàn phải giải bằng `scripts/dinh-vi-sa-ban.mjs` từ ít nhất 2 điểm mốc**, không đọc hoa gió trên bản vẽ, không ước lượng tỷ lệ từ bước lặp lô. Mỗi dự án có `diem-moc.json` trong thư mục công cụ. **Phải có mốc thứ ba để đo sai số**; chưa đo được sai số thì `georef.json` ghi `trangThai: giai-tu-2-moc-chua-do-sai-so` và không được công bố số đo khoảng cách hay diện tích suy từ phép chiếu.
- 2026-11-19 — **2.30.0**: thêm `assets/tools/casa-blanca/ranh-du-an.json` (ranh Blanca City từ KML Tú vẽ trong My Maps) và vẽ lên sa bàn. **Ranh vẽ tay là tham chiếu, không phải ranh pháp lý — mọi nơi hiển thị phải nói rõ.** Phép chiếu sa bàn ↔ WGS84 hiện **có mâu thuẫn chưa giải**: hoa gió trên bản vẽ cho hướng Bắc 44°, còn khớp vào ranh thật cho khoảng 34°. Giữ 44° và ghi mâu thuẫn trong `georef.json` (`mauThuanCanGiaiQuyet`). **Cấm công bố số đo khoảng cách hay diện tích tính từ phép chiếu này cho tới khi chốt được hướng bằng 2–3 điểm mốc đối chiếu được.**
- 2026-11-19 — **2.29.0** (Tú quyết: "Bỏ gió, up công khai"): **gỡ bỏ hoàn toàn tính năng gió** khỏi sa bàn và xoá `functions/api/thoi-tiet.js`, vì giấy phép Open-Meteo miễn phí chỉ cho phi thương mại mà website này là thương mại. Hệ quả: **sa bàn không gọi dịch vụ bên thứ ba nào ngoài ô bản đồ OpenStreetMap**. Nắng giữ lại vì tính bằng thuật toán NOAA ngay trong trang, không phụ thuộc nguồn ngoài. Muốn làm lại phần gió thì phải mua gói Open-Meteo trả phí hoặc nguồn khác có giấy phép thương mại rồi ghi lại vào đây. `timNha.congBo` đặt `true` — Tìm nhà đã công bố.
- 2026-11-19 — **2.28.0** (Tú yêu cầu: "Tìm nhà vẫn đang phát triển nên tạm chưa công bố"): thêm cờ `timNha.congBo` trong `site.config.json`. Đặt `false` thì build **gỡ Tìm nhà khỏi menu**, **gỡ nút "Xem giỏ hàng · Ký gửi căn"** khỏi mọi trang bài, **gỡ mọi liên kết tới sa bàn `/assets/tools/casa-blanca/` nằm trong nội dung bài** (bỏ cả đoạn nếu đoạn chỉ có nút đó; bỏ thẻ `<a>` nhưng giữ nguyên chữ nếu liên kết nằm giữa câu) và gắn `noindex, nofollow` cho `/tim-nha/` kèm dải báo "đang hoàn thiện". **Trang vẫn được tạo** để xem thử qua link trực tiếp — cùng cách làm với kỳ ấn phẩm `trang-thai: nhap` ở §6C. Đổi cờ thành `true` là công bố lại, mọi liên kết tự trở lại, không phải sửa nội dung bài. URL `/tim-nha/` chưa nằm trong `tests/published-urls.json` nên không cần redirect.
- 2026-11-19 — **2.27.0** (Tú yêu cầu giao diện và tính năng theo mẫu sa bàn trên nền bản đồ thật, phần trình bày giữ concept riêng): sa bàn Blanca đổi sang bố cục thanh trên / dải phân khu / dải công cụ trái / thanh cao độ phải / thanh dưới. **Nền bản đồ thật là mặc định**, ô OpenStreetMap được tô lại theo tông thương hiệu trong shader (không thư viện ngoài, không CDN, chỉ ở trang công cụ `noindex`). Khoảng giá trên nhãn phân khu chỉ lấy từ `inventory.json` → `giaPhanKhu`; **không có số thì phải ghi "Chưa có bảng giá"**, cấm điền giá ước lượng. Khói gió chỉ chạy khi có dữ liệu gió thật. Ghi nguồn OpenStreetMap ở dòng chú thích đáy trang.
- 2026-11-19 — **2.26.0** (Tú yêu cầu: nắng và gió phải mô phỏng theo điều kiện thời tiết thật của địa phương, la bàn theo bản đồ thật, dùng nền OpenStreetMap): sa bàn Blanca tính vị trí mặt trời bằng thuật toán NOAA ngay trong trang (không dữ liệu ngoài); lấy gió hiện thời và hoa gió nhiều năm từ Open-Meteo **qua `functions/api/thoi-tiet.js` của chính website**, máy khách không gọi thẳng bên thứ ba; nền bản đồ dùng ô OpenStreetMap tải trực tiếp, **chỉ khi người xem bật lớp đó**, kèm ghi nguồn (ngoại lệ có chủ đích của §12.9, cùng tinh thần mục 2026-10-15 cho công cụ bản đồ; vẫn không thư viện ngoài, không theo dõi). Phép chiếu sa bàn ↔ WGS84 nằm trong `assets/tools/casa-blanca/georef.json` kèm cách đo và mức tin cậy; **mọi nơi hiển thị phải ghi rõ đây là đối chiếu sơ bộ, chưa đo sai số bằng điểm khống chế độc lập**. Không hiển thị số gió khi chưa lấy được nguồn. **Giấy phép Open-Meteo miễn phí chỉ cho phi thương mại**; dùng cho website thương mại phải điền `OPEN_METEO_KEY` của gói trả phí.
- 2026-11-18 — **2.25.0** (Tú yêu cầu "giỏ hàng cập nhật hiện đại, trực quan bằng 3D, tư vấn trực tiếp, nhận yêu cầu căn và ký gửi"): sa bàn Blanca City dựng lại bằng **WebGL2 thuần** trong `assets/tools/casa-blanca/` (ngoại lệ có chủ đích của §9 và §12.9, cùng tinh thần `zoom.js` và công cụ bản đồ: **không thư viện ngoài, không CDN, không theo dõi**, chỉ nạp ở trang công cụ `noindex`, không tăng trang chủ). Thêm `functions/api/tim-nha.js` nhận yêu cầu căn / đặt lịch / ký gửi, dùng lại Google Sheet và Resend của hệ thống lead — **chỉ báo "đã nhận" khi Sheet xác nhận đã ghi**. Mã căn trên sa bàn là mã mô phỏng, phải ghi rõ chưa phải mã căn chính thức. Tình trạng còn/đã bán chỉ hiện khi `inventory.json` có dữ liệu nguồn. Sửa `showroom.js`/`showroom.css` thì tăng `?v=` trong `blanca.html`.
- 2026-11-02 — Không đổi nguyên tắc nào (Tú yêu cầu): công cụ bản đồ `ban-do-du-an-hcm` cập nhật Tuyến 4 / 4B và đồng bộ cách trình bày tuyến, ga, vành đai (ngoại lệ có chủ đích của §12.5, chỉ trong trang công cụ, không thư viện mới). Hướng tuyến Tuyến 4 dò từ ảnh bản đồ tổng thể và chỉ là vị trí tham chiếu; 4B chưa có nguồn chính thức.
- 2026-10-20 — **2.20.0** (Tú yêu cầu): mục 03 trang Bản tính tài chính có khối tổng kết kỳ chốt bán và so sánh với gửi ngân hàng cùng dòng tiền. Lãi gửi chỉ là giả định của người dùng hoặc số niêm yết mục 01; không trình bày như cam kết của ngân hàng.
- 2026-10-20 — **2.19.0** (Tú yêu cầu): mục 01 trang Bản tính tài chính có ngày cập nhật tự động (`__BUILD_DATE__` thay lúc build ở mục `direct`; ngày rà soát/độ mới tính từ dữ liệu). Không đổi số lãi suất; vẫn cấm đưa số nguồn thứ cấp vào cột chính thức.
- 2026-10-25 — **2.22.0** (Tú yêu cầu): màn mở đầu bằng clip cho bài dự án qua trường `introClip` trong `articles.json` (ngoại lệ có chủ đích của §12.5; `intro.css`/`intro.js` chỉ nạp ở bài có trường này, không tăng trang chủ, không thư viện ngoài). Hiện dùng cho Nam Mekong Grand Plaza.
- 2026-10-17 — Không đổi nguyên tắc nào (Tú yêu cầu): thêm khối "Vay ngân hàng" cho bảng tính dự án bằng một file JS dùng chung `assets/tools/shared/vay-ngan-hang.js` (ngoại lệ có chủ đích của §9 "không nhân bản JS", cùng tinh thần `zoom.js`: chỉ nạp ở trang công cụ `noindex`, không tăng trang chủ, không thư viện ngoài). Lãi suất trong khối này là giả định người dùng nhập, không được ghi như báo giá ngân hàng. Sửa file này thì tăng `?v=` trong các bảng tính gọi nó.
- 2026-10-17 — **2.15.0** (Tú yêu cầu): thêm menu "Atlas Banking" `/atlas-banking/` (mục ấn phẩm thứ năm, cùng cơ chế §6A, nằm sau Atlas VietNam trên thanh NAT; địa chỉ mới là vĩnh viễn, §6B nếu đổi). Kỳ đầu để `nhap`. Không đổi nguyên tắc nào khác.
- 2026-10-18 — **2.17.0** (Tú yêu cầu): menu "Atlas ▾" gộp World Atlas + Atlas VietNam; "Atlas Banking" đổi thành "Bản tính tài chính" `/ban-tinh-tai-chinh/` (mục `direct:true`, không kỳ, nguồn `src: atlas-banking`; địa chỉ cũ chuyển hướng 301 theo §6B). Đầu trang luôn giữ khung miễn trừ "bản mô phỏng tham khảo, không phải báo giá ngân hàng" — không được gỡ.
- 2026-10-20 — **2.18.0** (Tú yêu cầu): mọi bảng tính dự án có phần "Chuyển sang Bản tính tài chính" (module `vay-ngan-hang.js`, gói dữ liệu v1 qua `#nhan=`); bản tính tài chính nhận và kiểm tra gói đó. Khi đổi cấu trúc gói phải sửa cả hai phía và tăng `v`; tool mới có khối vay tự có phần này.
- 2026-10-17 — **2.16.0** (Tú yêu cầu): chuẩn hoá bảng tính các dự án theo Norton Park; thêm khối vay ngân hàng + PDF trình bày cho Nam Mekong, Norton Park, Palm River, SkySOLIS, Artisan Park. Ngoại lệ §9 (đã ghi ở mục trước) mở rộng thêm tệp dùng chung `assets/tools/shared/bang-tinh.css` (bản sao CSS Norton Park) và `assets/tools/shared/zalo-qr.js` (mã QR Zalo tự viết cho PDF) — vẫn không thư viện ngoài, không theo dõi. Khi đổi JS/CSS dùng chung phải tăng `?v=` ở các trang bảng tính.
- 2026-10-08 — **2.13.0** (Tú yêu cầu): mọi trang bài và trang riêng hiện **watermark chân dung tác giả** (ảnh `assets/images/site/tac-gia-nguyen-anh-tu.webp` của trang chủ) mờ phía sau nội dung, góc dưới bên phải khung bài. Làm bằng một khối CSS cuối `main.css` (`#panel.page::after`, `z-index:-1`, độ mờ .07, ẩn khi in/xuất PDF); không sửa template hay nội dung bài. Đổi ảnh chân dung ở trang chủ thì watermark đổi theo.
- 2026-10-07 — **2.12.0** (Tú ủy quyền SEO "tự làm"): thẻ `<title>` chỉ gắn hậu tố "| Nguyễn Anh Tú" khi tổng ≤ 60 ký tự (hàm `withSuffix` trong `build.mjs`); khi viết `seoTitle` nên giữ ≤ 52 ký tự để còn chỗ cho hậu tố. Không đổi URL, giao diện hay nguyên tắc nào khác.
- 2026-10-06 — **2.11.1** (Tú yêu cầu): bài Norton Park dùng giao diện riêng theo nhận diện dự án (nền xanh rêu đậm, chữ kem, dải họa tiết lá #545748 ở đầu trang). Thêm trường `theme` trong `articles.json` + class `theme-<tên>` ở build; chỉ bài có `theme` mới đổi, các bài khác và trang chủ giữ nguyên giao diện đã duyệt (§12.5). Menu NAT giữ nguyên.
- 2026-10-05 — **2.10.0** (Tú yêu cầu): (1) thêm menu "Atlas VietNam" `/atlas-viet-nam/` (mục ấn phẩm thứ tư, cùng cơ chế §6A, nằm sau World Atlas trên thanh NAT; địa chỉ mới là vĩnh viễn, §6B nếu đổi); (2) thư viện ấn phẩm: kỳ chỉ có bản đọc HTML thì thẻ mở thẳng `/<mục>/<kỳ>/doc/` (2 lần nhấp thay vì 3), trang `/<mục>/<kỳ>/` vẫn giữ để chia sẻ; (3) hover chỉ áp dụng cho thiết bị có chuột. Không đổi nguyên tắc nào khác.
- 2026-10-05 — **2.9.0** (Tú yêu cầu): thêm menu "Chỉ số đô thị" `/chi-so-do-thi/` (mục ấn phẩm thứ ba, cùng cơ chế §6A, nằm sau Nhật san trên thanh NAT). Địa chỉ mới là vĩnh viễn (§6B nếu đổi). Không đổi nguyên tắc nào khác; báo cáo HTML đưa vào không được tải thư viện/CDN ngoài (§12.9).
- 2026-10-03 — Không đổi nguyên tắc. Tú yêu cầu gỡ bài trùng `dong-tien-la-vua-…` (chương Tư duy đầu tư): áp dụng §6B (301 sang bài giữ lại + xóa file nội dung, theo tiền lệ `the-solis` → `skysolis`) thay vì chuyển `archived`, vì URL đã xuất bản bị khóa trong `tests/published-urls.json` (archived sẽ noindex và rơi khỏi sitemap).
- 2026-10-02 — **2.7.0** (Tú duyệt): (1) thang chữ trang bài lớn hơn (đoạn văn 16px, thẻ/hỏi đáp 15px, nhãn nhỏ nhất 12px, `p-h2` 22px), chỉ trong thân bài; (2) khối `.p-price` / `.p-offers` cho mục giá và ưu đãi; (3) hiệu ứng hiện dần khi lướt trong `article.js`, tôn trọng "giảm chuyển động" và không ẩn nội dung khi tắt JS (ngoại lệ có chủ đích của §12.5); (4) SEO trang dự án: thêm mục "❓ Hỏi & Đáp" cuối mục 04, title dạng "Tên dự án: Giá, Pháp Lý, Tiến Độ 2026", và trong mục 02 đưa "Giá Bán & Chính Sách" lên đầu (thứ tự mới thay cho thứ tự ở §8.2: Giá & Chính sách → Loại hình → Phối cảnh → Tiện ích → Ngoại khu → Tham quan 360°). Clip giới thiệu dự án trên Facebook luôn được giữ ở đầu bài.
- 2026-10-02 — **2.6.0** (Tú yêu cầu): thêm `assets/js/zoom.js` (xem ảnh lớn, tự gắn cho ảnh nội dung trang bài; ngoại lệ có chủ đích của §9 "2 file JS" vì chỉ tải ở trang bài, không tăng trang chủ), khối `.p-cta-box`/`.p-cta` (nút mở công cụ) và nâng khung trang bảng tính trong `assets/tools/`. Ảnh nội dung trang bài nên nạp bản gốc đủ lớn (tới 2048px) để phóng to đọc được.
- 2026-10-02 — Tú duyệt thêm host `360.skysolis.my` vào `embedHosts` (SkySOLIS, chế độ mở tab mới) và cho phép trang công cụ tĩnh `assets/tools/<tên>/` (HTML tự chứa của Tú, `noindex`, ảnh tách file, không Base64). Không đổi nguyên tắc nào khác.
- 2026-10-02 — **2.5.0** (Tú: "tự làm" SEO, ủy quyền Claude): SEO Phase 2 — trang `/nguyen-anh-tu/` (hồ sơ tác giả, `ProfilePage`) và `/bat-dong-san/tphcm/` (pillar, `CollectionPage`, 27 bài chia 6 nhóm), `data/pages.json`, dòng "Thuộc chủ đề" cuối bài trong hub, link tên tác giả ở footer bài và trang chủ, thêm một dòng giới thiệu hai trang mới ở đầu trang chủ (ngoại lệ có chủ đích của §12.5). Không đổi URL nào đã xuất bản.
- 2026-10-01 — **2.4.0** (Tú yêu cầu SEO Phase 1, không đổi URL, không migrate `/cam-nang/`): tiêu đề ngữ nghĩa h2/h3 (ngoại lệ có chủ đích của §12.5: thêm breadcrumb đầu bài), breadcrumb + `BreadcrumbList`, JSON-LD `WebSite`/`Person`/`WebPage`/`Article` nối bằng `@id` + `sameAs`, Google Fonts không chặn hiển thị, `_redirects` 301 thật từ `data/redirects.json` (§6B), `scripts/check-dist.mjs` + `tests/published-urls.json` (khóa 80 URL), `scripts/audit-links.mjs`. Nội dung: viết lại 72 meta description bị cắt "…", thêm `alt` cho 47 ảnh, đổi `<title>` bản lưu trữ bị trùng.
- 2026-09-28 — Ban hành 2.0.0 (migration từ v57). Tên miền nguyenanhtu.vn. Phân làn Claude (nội dung) / ChatGPT (kỹ thuật, tùy chọn).
- 2026-09-29 — Lên GitHub + Cloudflare Pages. Vai trò của Tú rút gọn còn "gửi nội dung → thả gói cập nhật" (§11.0).
- 2026-10-01 — **Ngừng dùng CamNangBDS v64 làm nguồn nội dung.** Đã đồng bộ toàn bộ v64 vào kho (180 bài). Từ nay mọi thêm/sửa bài chỉ thực hiện trên kho GitHub `main` (§1, §11). Đồng bộ nhãn tác giả thành "ERA Vietnam · Project Director" (khối tác giả, theo bản v64 của Tú).
- 2026-10-01 — **2.3.1**: Nam Mekong chuyển khối 360° sang chế độ mở tab mới vì trang Tech3Art lỗi khi nhúng; bỏ `sandbox`.
- 2026-10-01 — **2.3.0** (Tú duyệt nhúng 360°): khối `.p-360` nhúng trang 3D của Tech3Art (360nmkbd.tech3art.com) vào mục 02 của Nam Mekong; ngoại lệ có kiểm soát của §4.7.
- 2026-10-01 — **2.2.0** (Tú yêu cầu "áp dụng cho cả bài thường"): mọi bài rộng 860px trên laptop; bài có ≥ 3 tiêu đề `p-h2` có mục lục cột phải tự sinh (build gắn `id="h-N"`, không viết tay). Trang chủ giữ nguyên.
- 2026-10-01 — **2.1.1** (Tú yêu cầu): bố cục máy tính cho trang dự án (≥ 1100px): khung 1180px, cột phải dính (mục lục + liên hệ). Bài không có đủ mục 01–04 giữ cột 640px như cũ.
- 2026-10-01 — **2.1.0** (Tú duyệt, nâng cấp bố cục trang dự án — ngoại lệ có chủ đích của §12.5): thanh CTA cố định trên điện thoại (nhóm Dự Án Chọn Lọc), thanh điều hướng nổi trong bài, dải số liệu `facts`, thanh tỷ lệ cho bảng có cột "Tỷ lệ", khối `p-travel` (vị trí theo phút), build cảnh báo SWOT "Chưa ghi nhận". Sửa lỗi 2.0.0: hiệu ứng `pageIn` làm trang rộng 418px trên điện thoại. Hoàn thiện mẫu cho Nam Mekong Grand Plaza và Artisan Park; các dự án khác set sau.
- 2026-09-29 — Gộp phần vỏ website đang chạy (bản GPT): thanh menu NAT, nút Liên hệ, World Atlas, Nhật san, nút "Sao chép liên kết", dòng tác giả "Nguyễn Anh Tú · Tư vấn bất động sản". URL bài giữ `/cam-nang/<slug>/` như bản đang chạy. Thêm cơ chế đăng ấn phẩm theo kỳ bằng thư mục.
- 2026-10-12 — **2.14.0**: thêm lớp `.p-hscroll` (dải cuộn ngang) cho thẻ/ảnh trong bài; chỉ dùng cho nhóm ≥ 5 mục cùng loại.
- 2026-10-15 — Không đổi nguyên tắc nào (Tú duyệt): được dùng **Leaflet 1.9.4 + nền OpenStreetMap** cho công cụ bản đồ `assets/tools/ban-do-du-an-hcm/` (ngoại lệ có chủ đích của §9 và §12.9: thư viện lưu sẵn trong thư mục công cụ, không dùng CDN, chỉ nạp ở trang công cụ, không tăng trang chủ). Google Maps chưa dùng vì cần API key và thẻ thanh toán.

## 15. Ảnh nền bản đồ cho sa bàn

Sa bàn 3D cần ảnh nền thực địa. Ô ảnh luôn đi qua `/api/nen/{z}/{x}/{y}` (Cloudflare Pages Function), không gọi thẳng từ trình duyệt.

| Biến môi trường | Ý nghĩa |
| --- | --- |
| `ARCGIS_API_KEY` | Khoá ArcGIS Location Platform. Đặt riêng biến này là đủ để có ảnh vệ tinh. |
| `NEN_TILE_URL` | (tuỳ chọn) Mẫu đường dẫn ô ảnh của nhà cung cấp khác, dùng `{z}` `{x}` `{y}`, kèm khoá. Bỏ trống cả hai → OpenStreetMap. |
| `NEN_GHI_NHAN` | Dòng ghi nguồn hiện dưới sa bàn. Bắt buộc đúng theo yêu cầu của nhà cung cấp. |
| `NEN_KIEU` | `ve-tinh` hoặc `duong-pho`. Ảnh vệ tinh không bị tô lại màu. |

Nhà cung cấp đã khảo sát:

- **OpenStreetMap** (mặc định hiện nay) — miễn phí, nhưng chính sách dùng ô ảnh của họ chỉ dành cho lưu lượng nhỏ, không phù hợp lâu dài cho trang thương mại. Chỉ là bản chạy tạm.
- **Esri ArcGIS Location Platform** — ảnh vệ tinh World Imagery, độ phân giải đủ thấy từng lô nền ở Blanca City. Tài khoản miễn phí, không cần thẻ, 2 triệu ô ảnh mỗi tháng, cho phép dùng thương mại ở mức miễn phí; vượt thì 0,15 USD cho 1.000 ô. Bắt buộc ghi nguồn "Esri, Vantor, Earthstar Geographics và cộng đồng GIS". **Đây là hướng nên chọn.**
- **Google** — chỉ hợp lệ qua Map Tiles API có tính tiền. Đường dẫn ô ảnh lưu truyền trên mạng không có giấy phép, không dùng.
- **Mapbox Satellite** — 50.000 lượt tải bản đồ mỗi tháng miễn phí, điều khoản rõ ràng. Phương án dự phòng.

Lớp gần lấy z18 trong ranh dự án (§17.4). Có khoá rồi thì vào Cloudflare Pages → Settings → Environment variables, thêm `ARCGIS_API_KEY`, deploy lại. Không phải sửa mã, không phải đụng gói cập nhật.

**Tuyệt đối không đặt khoá vào gói cập nhật hay bất kỳ file nào trong kho nguồn.** Kho `website-nguyenanhtu-2.0.0-source` là kho công khai: khoá đẩy lên đó coi như đã lộ và phải thu hồi ngay.

## 16. Nguyên tắc mục "Tìm nhà" (Tú giao 19/11/2026)

**Mục tiêu:** nền tảng kiểm tra tình trạng giỏ hàng sơ cấp và thứ cấp của một dự án; nhận ký gửi sản phẩm thứ cấp; lấy insight khách quan tâm. Làm chuẩn trên Blanca City rồi nhân ra các dự án khác.

### 16.1 Công khai và không công khai
- **Cần mở lượt xem (Tú chốt 29/12/2026):** Maps và mọi sa bàn 3D, theo §21. Bài viết, danh mục Tìm nhà, bản tính và mặt bằng vẫn mở.
- **Công khai:** xem giỏ hàng; check căn; làm bản tính; bản cân đối tài chính. Hai lối vào: khách tự thao tác hết rồi yêu cầu xuất tài liệu, hoặc chọn căn qua thanh lọc/tìm căn trống rồi yêu cầu gửi tài liệu.
- **Không công khai:** dữ liệu người ký gửi thứ cấp. Không bao giờ đưa ra trang công khai, không đưa vào kho nguồn.
- **Dự án con chỉ hiện trong Tìm nhà khi được khai báo rõ:** `data/project-inventory.json` có thể dùng `timNha: true` và `timNhaRegion: "<slug bài vùng đã công bố>"` để thêm dự án con vào danh mục Tìm nhà mà không thêm dự án đó vào hàng dự án trên trang chủ/CH04. Chỉ dùng khi Tú yêu cầu; dữ liệu công khai vẫn phải ghi rõ phần nào chưa có giá, bảng hàng hoặc tình trạng.

### 16.2 Giỏ hàng trên khối 3D
- Phân biệt sơ cấp và thứ cấp; thứ cấp tách tiếp bán và cho thuê. Loại căn phải đánh dấu nhận biết được ngay trên khối 3D.
- Căn đã bán hoặc chưa mở bán: **để trống** trên khối 3D.
- Cập nhật giỏ hàng định kỳ **thứ Sáu hàng tuần**, kèm nút cập nhật ngay.
- Xem được layout từng tầng trên khối 3D.
- Nhấp vào căn đang sáng đèn "mở": có hiệu ứng mở tầng trên khối 3D và hiện chi tiết kỹ thuật loại căn đó.

### 16.3 Mặt bằng tầng
- Mặt cắt tầng phải dán layout thật vào, chọn được căn ngay trên mặt bằng đó.
- Nhập mã căn cũng ra đúng căn đó.

### 16.4 Bản tính
- Chọn hoặc nhập căn thì chạy ra bản tính cụ thể của căn, dùng lại bản tính đã có trên web (`assets/tools/shared/` và các `*-bang-tinh`).
- Mở rộng tiếp sang phần vay và phương án tài chính.

### 16.5 Form ký gửi
Ưu tiên xác minh người gửi. Trường bắt buộc:
- Tên người ký gửi, số điện thoại, email
- Thông tin căn: mã căn; giá mua gồm VAT và phí bảo trì (giá trên hợp đồng); giá bán (giá mua + chênh lệch); **giá chênh do hệ thống tự tính**; ô tích thương lượng / giá net
- Hình ảnh thực tế căn nếu có — **không nhận ảnh phối cảnh**
- Tài liệu xác minh căn (công khai được): ảnh trên hợp đồng, tiêu đề hợp đồng, bảng tính căn, ngày ký hợp đồng
- Tài liệu xác minh chính chủ (**bảo mật**): CCCD hoặc VNeID, phần thông tin cá nhân trên hợp đồng
- Mọi mục chụp ảnh đều phải có mẫu hướng dẫn vị trí chụp

### 16.6 Hoa hồng môi giới
Tính trên tỷ lệ % của giá bán cuối cùng = giá mua + chênh lệch (giá mua **chưa** gồm VAT và phí bảo trì). Bảng tích chọn:
- Giao dịch trong 30 ngày: 3% · 2% · 1%
- Giao dịch sau 30 ngày: 3% · 2% · 1%

Hệ thống lấy giá cuối trên hợp đồng cộng mức chênh mong muốn đã nhập để tính ra số tiền hoa hồng cho mỗi mức tỷ lệ — gọi là **mức hoa hồng dự tính**.

### 16.7 Tự động
- Gửi email và Zalo xác nhận đã đăng ký ký gửi, cảm ơn, kèm lời chúc sớm thanh khoản.
- Sau ngày đăng ký 15 ngày: tự nhắc chăm sóc, hỏi lại căn đã bán chưa để cập nhật hệ thống.

- **Sa bàn chung theo nền tảng (từ 2.52.0):** dự án mới thuộc nền tảng đã có sa bàn thì thêm vào sa bàn đó (khối, nhãn, phân khu, rổ giá riêng), không dựng sa bàn mới. Thành phố mới Bình Dương: `assets/tools/nam-mekong/nam-mekong.html` (`#artisan` mở Artisan Park). Căn còn trong quỹ tô màu loại căn, căn đã bán, đang khoá và lô ngoài quỹ để trống.
- **Nền tảng dự án (từ 2.51.0):** mỗi dự án thuộc một nền tảng khai báo bằng `"nenTang": "<id>"` trong `data/project-inventory.json`; tên nền tảng và bài đầu vào định nghĩa trong `data/nen-tang.json`. Khi Tú nói dự án thuộc nền tảng nào, chỉ thêm `nenTang` cho dự án đó, không tạo nền tảng mới trừ khi Tú yêu cầu. Dự án chưa có trong CH04 vẫn vào Tìm nhà nhờ `nenTang`. Đã gắn: Thành Phố Mới Bình Dương (`tp-moi-binh-duong`).

## 17. Quy trình dựng sa bàn cho dự án mới (chuẩn từ Blanca City, 19/11/2026)

Blanca City là bản mẫu. Dự án sau sao chép khung `assets/tools/casa-blanca/` rồi thay dữ liệu, không viết lại mã.

### 17.1 Đầu vào Tú gửi — xin theo thứ tự này
1. **Bản đồ quy hoạch tổng mặt bằng 1/500 có bảng toạ độ VN-2000**, ghi rõ kinh tuyến trục (Bà Rịa – Vũng Tàu: 107°45′, EPSG:5899). Có bản này là định vị chính xác đến mét, bỏ qua bước ghim. Xin chủ đầu tư hoặc ban quản lý dự án.
2. **Ranh dự án** vẽ trên Google My Maps theo bản đồ thật, tải KMZ về đính kèm.
3. **Tổng mặt bằng** (ảnh) và **hồ sơ tư vấn PDF** có mặt bằng tầng điển hình, số tầng, số căn từng toà.
4. **Ít nhất hai ghim** trên My Maps đặt tại công trình **đã thi công**, nhìn rõ trên ảnh vệ tinh: nút giao, vòng xoay, góc toà nhà đã xây. Cách nhau càng xa càng tốt. Ghim thứ ba trở đi dùng để đo sai số. Không ghim vào công trình chưa xây. Không ghim theo mã căn khi chưa có bảng hàng.
5. **Bảng hàng .xlsx** (Mã căn, Toà, Tầng, Căn, Loại căn, diện tích thông thuỷ và tim tường, giá đã gồm VAT và KPBT, tình trạng). Tải về rồi đính kèm — môi trường làm việc của Claude không mở được link Google.
6. **Chính sách bán hàng** và nói rõ **đợt nào đang áp dụng** cho quỹ đó.

### 17.2 Các bước Claude làm
1. **Khung thư mục** `assets/tools/<du-an>/`: `plan.webp`, `geometry.json`, `georef.json`, `ranh-du-an.json`, `diem-moc.json`, `chan-thap.json`, `can-ho.json`, `inventory.json`.
2. **Định vị — ba tầng, tầng sau chỉ làm khi tầng trước xong:**
   - Tầng 1, khung. Có toạ độ VN-2000: `python3 scripts/khop-sa-ban.py vn2000 moc.csv --ktt 107-45 > moc.kml`, rồi `node scripts/dinh-vi-sa-ban.mjs <thu-muc> moc.kml --ghi`. Không có: giải từ các ghim đã thi công.
   - Tầng 2, tịnh tiến. `khop-sa-ban.py anh <thu-muc>` rồi `khop-sa-ban.py dich <thu-muc>`. Công cụ tự từ chối khi kết quả không tin được. Nhận thì thêm `--ghi`.
   - Tầng 3, nghiệm thu. `khop-sa-ban.py soi <thu-muc>` ra bảng ảnh từng khối có lưới đo. Ghi kết quả vào `georef.json` mục `nghiemThu`: khối khớp, khối lệch bao nhiêu, khối chưa kiểm được.
3. **Khối 3D.** Căn thấp tầng theo tổng mặt bằng. **Toà cao tầng: khối lấy từ đường nét layout căn hộ trên mặt bằng tầng (bước 15)**; tổng mặt bằng chỉ dùng để đặt vị trí, hướng và tỷ lệ. Số tầng theo hồ sơ, đối chiếu thứ tự toà con với mã căn trên mặt bằng tầng điển hình.
4. **Giỏ hàng.** Chuyển xlsx sang `can-ho.json`, ghi rõ `phamVi` (quỹ đại lý hay toàn bộ giỏ hàng). Thẻ dự án ở Tìm nhà dùng nhãn "Quỹ đại lý" khi không phải toàn bộ.
5. **Góc nhìn.** Đặt `PHUONG_BIEN` = phương vị hướng view chính (pháp tuyến bờ biển, sông, công viên) đo trên ảnh vệ tinh. Kiểm hai nút 500 m và 1 km nhìn đúng hướng đó.
6. **Ảnh đại diện.** Sau khi deploy: `python3 scripts/chup-anh-sa-ban.py https://nguyenanhtu.vn/assets/tools/<du-an>/<trang>.html assets/tools/<du-an>`, rồi thêm `"saBan": "<du-an>"` cho dự án trong `data/project-inventory.json`. Thẻ dự án và ảnh chia sẻ tự lấy ảnh này.
7. Kiểm thử, đóng gói như §13.

8. **Khung chuẩn là Nam Mekong (từ 2.61.0, Tú chốt "đúng cấu trúc đã duyệt trên Nam Mekong", "sa bàn riêng từng dự án").** Dự án có giỏ hàng hoặc bản tính làm thư mục `assets/tools/<du-an>-sa-ban/` gồm `index.html` (sinh từ `nam-mekong.html`, đặt `window.SB_DA`, nạp `../nam-mekong/showroom.js`, `ban-tinh.js`, `showroom.css`), `chan-thap.json`, `mat-bang.json` (mỗi khu: `mb[]` có `tang`, `anh` có nền trong suốt ngoài đường bao, `khung` riêng nếu khác khổ ảnh, `can[]` có `poly`; `hop[]` = [x, y, rộng, sâu, góc độ, tầng từ, tầng đến] dựng khối), `can-ho.json` (mỗi căn `mau` nếu bản tính ghi mẫu căn), `layout.json` (`mau[]` hoặc `truc[]`), `chinh-sach.json` (phương thức dạng `ban-tinh.js`). Không dựng bóc tầng riêng trên sa bàn vùng; sa bàn vùng chỉ dẫn link sang sa bàn dự án. `SB_DA`: `ten, dc, bai, ma, neo, khu[], cao{tang,de,soTangDe}, tang[], tangMacDinh, dsTang, floors, home, phuong, loaiTen, maMau, viDu, dtGia, banTinh, congTrinh, vung, oDen`. Thẻ căn luôn có: layout, giá từ, giá cuối từng phương thức, phiếu tính giá + cân đối tài chính trong thẻ, chọn căn tham vấn. Ô đèn chỉ bật (`oDen`) khi có tình trạng căn từ giỏ hàng. Kiểm: `python3 tests/sa_ban_luong.py assets/tools/<du-an>-sa-ban/index.html` đạt, và Nam Mekong vẫn đạt.

9. **Mặt bằng tầng là PDF vector (từ 2.63.0, Habitat):** lấy đường bao căn từ chính các hình tô màu trong PDF (mỗi phòng tô theo loại căn) thay vì tách theo màu ảnh; ghim căn theo đường dẫn từ ô nhãn tới chấm đen trong căn; tỷ lệ mét/điểm ảnh tính từ diện tích tim tường. Ảnh vệ tinh chụp xiên: khớp khối vào mái rồi dời về chân nhà theo độ nghiêng đo trên mặt đứng.

10. **Dự án thấp tầng trên khung sa bàn riêng (từ 2.72.0, Salacia Villas):** mỗi dãy là một khu; `mat-bang.json > hop` mỗi lô một hộp, phần tử thứ 9 là mã căn (chạm vào mở thẻ căn); `mb[]` một ảnh mặt bằng lô cho cả dãy (`tang: ["1"]`). `SB_DA.thapTang: true`, `mauLoai`, `nhanThe` (nhãn thẻ căn: diện tích đất, diện tích xây dựng…), `chiTrongMacDinh`. Căn có trong bảng giá ghi `tinhTrang: "trong"` và tô màu loại cả khối nhà; lô khác trắng. Giá đã gồm VAT: `vatKpbt: 1, vat: 0`, KPBT cố định `kpbtCo`, `lamTron` theo bảng tính chủ đầu tư, `dotTuKy` khi đợt ký HĐMB là đợt 1. Nhiều chính sách cùng dãy: gộp vào một `pol`, mỗi căn khai `pt` các phương thức được áp. Loại chưa có layout, giá thì dựng minh hoạ bằng `cong-trinh.json`, không đưa vào `can-ho.json`.

11. **Đại đô thị chưa có bảng hàng, dựng minh hoạ toàn dự án (từ 2.78.0, Vinhomes Green Paradise):** mỗi phân khu là một khu; `mat-bang.json > hop` mỗi lô một hộp `[x, y, rộng, sâu, góc, 1, tầng, 0, 0, loại]`, phần tử thứ 10 là loại lô khai trong `SB_DA.loMinhHoa` (`ten`, `mau`); lô này không mở thẻ căn. Lô bóc từ màu loại hình trên tổng mặt bằng (liền kề, song lập, đơn lập, lô chưa công bố loại hình), xếp theo đường giữa từng dãy với bề ngang lô quy ước, chiều sâu đo trên bản vẽ; ghi rõ "minh hoạ" và chưa phải mặt bằng phân lô. Khu đất rộng nhiều km: `SB_DA.khuView` (góc bay từng phân khu), `ranh` (`diem` lat/lon, `dienTichHa`, `nguon`), `nenToiDa` (số ô ảnh lớp gần), `xaNhat` (kéo xa nhất, m). Khối khách sạn, tiện ích chỉ dựng khi tổng mặt bằng ghi số tầng; còn lại không dựng.

12. **Định vị lô từ flycam 360° của ERA (từ 2.80.0, Waterpoint):** khi chưa có tổng mặt bằng gắn toạ độ nhưng có trang 360° flycam vẽ đường bao căn, đổi mỗi đỉnh (ath, atv) ra mặt đất theo độ cao bay (r = cot atv, phương vị = ath + lệch Bắc), lấy hộp chữ nhật nhỏ nhất làm khối nhà; giải phép đồng dạng (tỷ lệ, xoay, tịnh tiến) bằng ít nhất 3 điểm đã thi công nhìn thấy trên cả ảnh flycam và ảnh vệ tinh (hồ bơi, sân, vòng xoay, cầu tàu), ghi sai số từng khu trong `chan-thap.json > nguon`. Mặt bằng lô dựng thành sơ đồ từ chính các hộp đó. Ưu đãi số tiền cố định ghi `ck[].so`; phương thức dùng giá riêng ghi `heSoGia`.

13. **Sa bàn toàn khu nhiều phân khu (từ 2.82.0, The Global City):** `SB_DA.tangCao` = nhãn tầng → số tầng thật (3A = 4, 6A = 7, 12A = 13, 12B = 14) khi các toà đánh số khác nhau; `maMau` dùng `{tangP}` để thêm số 0 đầu cho nhãn một chữ số (03A, 05) như mã căn chủ đầu tư; `ck[].soLoai` = ưu đãi số tiền theo loại căn (quà nội thất). Giỏ hàng MY ERA ghi giá chưa VAT, chưa KPBT: `can-ho.json > gia` = giá chưa VAT × 1,12 (`vatKpbt: 1.12`), giữ `giaChuaVat`. Cọc thoả thuận 5% giá chưa VAT khấu trừ khi nhận sổ: dòng `dot` có `chuaVat`, đợt bàn giao `vatThem: 0.05`, không có dòng cấp sổ.
14. **Nền vệ tinh ít mây và lô từ mặt bằng tổng thể (từ 2.83.0, Waterpoint):** nền bị mây thì chấm mây các bản chụp Esri World Imagery Wayback trên vài ô z17 quanh dự án, chọn bản ít mây, kiểm lệch z18 với nền hiện tại (dưới 2 px), khai `SB_DA.nen = {wayback, zMax: 18, ghiNhan}`; dự án nhiều phân khu chưa có ranh khai thêm `nen.khung` (4 góc lat/lon) và `nen.oCao` (số ô tối đa lớp nét). Phân khu có mặt bằng tổng thể PDF còn lớp chữ: lấy toạ độ nhãn lô và mã mẫu nhà từ lớp chữ, giải phép đồng dạng bằng ít nhất 3 điểm (nút giao, hồ bơi, khúc quẹo đường), kích thước lô theo bảng mẫu nhà; chồng thử khung lô lên ảnh vệ tinh trước khi giao. Có `GOOGLE_MAPS_API_KEY` trên máy chủ thì `nen.google: true` dùng ảnh Google qua Map Tiles API, Wayback là đường lui. **Mã căn phải kiểm theo mặt bằng của chủ đầu tư** (khớp đồng dạng nhãn mã → vị trí, sai lệch trung bình phải dưới vài mét), không tin nhãn tự đánh trên ảnh flycam.
15. **Khối toà cao tầng từ layout căn hộ (từ 2.92.0, mẫu Masteri Grand View):** chạy `python3 scripts/khoi-tu-layout.py <thu-muc> <khu> --tu <tầng trên khối đế> --den-cuoi <tầng cao nhất> --khe R,G,B --ten "…" --toa "…" --xem anh.png`, xem ảnh đường đỏ phải bám nét tường, rồi thêm `--ghi`. Công cụ gộp căn + hành lang + lõi thang, bỏ khe thông tầng (`--khe` = màu nền của khe trên bản vẽ), nắn theo đường tường, lược khấc dưới 0,9 m, tách theo nhóm tầng (điển hình, giật cấp, cầu nối). Kết quả ghi vào `mat-bang.json`: `bao[]` = `{ten, tu, den, dinh}` của phân khu và `den` (mảng ô đèn) của từng căn; `hop` chỉ còn khối đế. Tầng chưa có bản vẽ lấy theo bản vẽ liền dưới, ghi vào CHANGELOG. Khối đế giữ hộp khi bản vẽ cho thấy đế chữ nhật. Có `bao` thì khai `SB_DA.matBang: "mat-bang.json?v=<bản>"`. Nghiệm thu: bóc từng nhóm tầng, mặt bằng phải nằm khít trong khối; đối chiếu dáng với phối cảnh chính thức. Nhãn tầng bằng số là tầng thật (27 = tầng 27), chỉ nhãn chữ (3A, 12A…) khai trong `tangCao`.
16. **Dự án có mặt bằng tầng nhưng chưa có bảng hàng (từ 2.94.0, Sarene, Savila):** `can-ho.json` đủ mã, loại, diện tích, `gia` và `tinhTrang` để `null`; `oDen: false`; `chinh-sach.json` để `khu: {}`; khai `SB_DA.tinhTay` (link bảng tính có sẵn `?…`) và `tinhLoai` (mẫu căn → mã loại của bảng tính) để thẻ căn mở bảng tính nhập giá tay. Tháp cạnh xiên, vát góc: ghi `bao` bằng đường bao tách từ bản vẽ, không nắn vuông.

### 17.3 Tiêu chí nghiệm thu
- Tầng 2 hội tụ: lệch tịnh tiến còn dưới 1,5 m. Bảng soi từng khối đã xem và ghi kết quả. Khu nào lệch thì ghi rõ trong `georef.json`, không giấu.
- Không công bố số đo khoảng cách, diện tích lấy từ phép chiếu (§14).
- Ảnh nền lớp gần đạt z18 trong ranh dự án trên máy tính; điện thoại yếu được phép giữ z17.
- Giỏ hàng ghi rõ phạm vi. Căn đã bán hoặc chưa mở bán để trống trên khối 3D (§16.2).
- Ảnh đại diện chụp ở z18, không lộ nút hay chữ của giao diện.

### 17.4 Ảnh nền và độ cao
- Lớp gần: z18 (0,6 m mỗi điểm ảnh) trong ranh dự án nới 15%, nạp z17 trước cho nhanh rồi thay bằng z18. Lớp xa: z14, rộng gấp bốn khu đất.
- Độ cao camera hiện bằng mét ở thanh dưới. Kéo xa nhất 7,9 km.
- Tông nước biển chuẩn hoá trong shader (lấy tông vùng rộng qua mipmap) để giấu các mảng ghép ảnh nhiều ngày của Esri. Mép lớp gần mờ dần vào lớp xa.

### 17.5 Tự động hoá ký gửi không cần Zalo OA
- Zalo cá nhân không có API. Nhắn Zalo tự động phải có Zalo OA và ZNS (trả phí theo tin, mẫu tin phải được duyệt). Không dùng.
- Thay bằng email qua Resend, dùng biến đã có (`RESEND_API_KEY`, `MAIL_FROM`, `NOTIFY_TO`), thêm `ZALO_TU` nếu đổi số:
  - Ngay khi nhận phiếu: thư cảm ơn và xác nhận cho chủ nhà (trả lời thư là về Tú); thư báo Tú kèm tệp lịch `.ics` nhắc chăm sóc 9:00 ngày thứ 15.
  - Ngày thứ 15, 9:00: Resend tự gửi thư nhắc Tú, và thư hỏi chủ nhà căn đã giao dịch chưa. Hẹn giờ bằng `scheduled_at` của Resend, tối đa 30 ngày, không cần máy chủ hẹn giờ.
- Ảnh giấy tờ: chủ nhà gửi qua Zalo của Tú kèm mã phiếu, nút mở Zalo có sẵn sau khi gửi.
- Lỗi gửi thư không làm mất phiếu đã lưu; API trả về cờ `auto` cho biết thư nào đã đi.

## 18. Tự đánh giá dự án (Tú giao 20/11/2026, khung 2.0)

**Mục tiêu:** bộ tiêu chí chuẩn giúp người mua tự thẩm định dự án theo hoàn cảnh của chính họ, rồi so với bản đánh giá của Tú; tăng tương tác; mọi lần xuất bản đánh giá đi qua form và vào CRM. Tài liệu duyệt bộ thẻ: "Bộ vấn đề đặt ra — phản biện và bản đề xuất". Phương pháp: `docs/DANH_GIA_DU_AN.md`.

- **Nội dung tách khỏi mã:** `data/danh-gia/khung.json` chứa hồ sơ nhu cầu (`hoSo`), 6 chủ đề (`chuDe`), các thẻ (`the`: mã A1…F6, chủ đề, tầng, câu hỏi, dữ kiện gợi ý, kiểu thiên kiến `mot`/`nhieu`/`viet` + lựa chọn, trọng số gợi ý `w` và lý do `lyDo` theo từng nhu cầu). `data/danh-gia/du-an.json` chứa dữ kiện và điểm của Tú theo mã thẻ. Đổi bộ thẻ thì tăng `phienBan` (link mở lại của phiên bản cũ sẽ không mở nữa).
- **Bước đầu chỉ gồm chọn dự án và nhu cầu mua** (Mua ở · Đầu tư · Tích sản; dự án: dự án đang bán trong `assets/lead/lead-data.json` + mọi bài dự án có "Thang Điểm Đánh Giá 1–5"). Nhu cầu đặt trọng số gợi ý và quyết định bộ câu **hồ sơ cá nhân ở cuối** (sau các thẻ, trước tổng kết): mỗi câu có `apDung` theo nhu cầu — Mua ở hỏi hoàn cảnh sống, mong muốn; Đầu tư hỏi cách khai thác; Tích sản hỏi mục tiêu dài hạn. Hồ sơ không chấm điểm, không có trong bản của Tú, vào CRM.
- **Thang Điểm Đánh Giá 1–5 trong bài dự án là nhận định tổng quan của Tú, giữ nguyên, không liên quan và không được dùng làm điểm cho bộ chi tiết.** Khi công bố, build tự chèn nút "Tự đánh giá chi tiết dự án này" ngay sau thang điểm đó.
- **Mỗi thẻ đủ 5 phần theo thứ tự:** vấn đề · dữ kiện · mức quan trọng (x1–x3, có ghi chú nâng/hạ theo nhu cầu) · nhận định (ô chọn sẵn, mỗi ô mở dòng "vì sao", hoặc viết tự do) · mức hài lòng 1–5, kèm nút "Chưa đủ dữ kiện — bỏ qua" (không tính điểm).
- **Màu:** mỗi thẻ tô theo câu hỏi "khách dựa vào đâu để trả lời" — xanh dương Logic (kiểm chứng được hôm nay), vàng Niềm tin (lời hứa, tương lai), xanh lá Phù hợp (cuộc sống của chính khách). Khi chấm chỉ hiện màu; **ý nghĩa ba màu chỉ giải thích ở màn tổng kết**.
- **Tổng kết không kết luận:** điểm tổng + Ở thực / Đầu tư + 3 biểu đồ riêng cho 3 màu (mỗi biểu đồ: mức hài lòng có trọng số và mức quan trọng **trung bình mỗi thẻ**, không cộng dồn). Không "điểm mù", không "phong cách", không "nên/không nên mua" ở bất kỳ chỗ nào khách thấy; các insight đó chỉ trong email báo Tú và CRM.
- **Bản của Tú:** mở khi khách chấm ≥ `nguong.moTu` thẻ. Điểm hài lòng của Tú × trọng số của khách (đặt Tú vào trường hợp của khách), so trên các thẻ cả hai cùng chấm. `chuyenGia.duyet: false` là bản nháp, chỉ hiện khi trang chưa công bố; không AI nào tự đặt `duyet: true`.
- **Dữ kiện theo §8.1, chỉ ở mức thông tin:** chỉ ghi dữ liệu, số liệu, tài liệu đã có trong bài dự án hoặc hồ sơ chủ đầu tư; chưa có thì ghi "chưa có số liệu"; không lời khuyên, không đánh giá, không diễn giải (build chặn từ điều hướng như "nên", "tốt", "tiềm năng", "chỉ có"…). Khách luôn có thể ẩn dữ kiện để tự đánh giá. Liên kết chỉ trỏ trong site (build kiểm).
- **Công thức chung cho trang và máy chủ:** `assets/js/danh-gia.js` và `functions/api/danh-gia.js`; sửa một bên thì sửa bên kia và chạy `node tests/danh-gia-api.mjs`.
- **Xuất bản đánh giá phải qua form** `/api/danh-gia`; máy chủ tính lại điểm. Email khách tự động; Zalo do Tú gửi tay (§17.5); nhắc ngày 3 (khách) và ngày 7 (Tú). Nhận định viết tay của khách không đi vào link mở lại.
- **Công bố:** `danhGia.congBo: true` → hiện mục "Đánh giá" trên menu, nút ở bài dự án đang bán, vào sitemap, bỏ noindex.

### 18.x Mẫu nhập đánh giá (Tú gửi kèm khi hoàn thiện dự án)
- Mẫu trắng: `docs/mau-nhap-lieu/Mau-nhap-danh-gia-du-an.docx` (tạo lại bằng `node docs/mau-nhap-lieu/gen.js` từ `data.json`).
- Phần 1 (SWOT + Thang điểm 1–5, 19 chỉ số) → đưa vào bài dự án trong `content/articles/<slug>.html` (khối `swot-grid` và danh sách thang điểm; tính trung bình từng nhóm và tổng bằng trung bình cộng 19 chỉ số như Norton Park).
- Phần 2 (29 thẻ) → `data/danh-gia/du-an.json`: cột Dữ kiện → `the.<id>.duKien` (qua lint trung lập); Điểm/Nhận xét → `chuyenGia.the.<id>.{s,nx}`; ô "Có, công bố" → `duyet:true`, ngược lại `duyet:false`.
- Ô trống: Claude bổ sung từ hồ sơ/bài web, liệt kê để Tú duyệt; không tự chấm điểm thay Tú.

## 19. Sa bàn vùng (từ 2.55.0)

- **Thủ Thiêm từ 2.108.0** dùng một cảnh 3D. Build tạo danh mục riêng có mã băm từ nguồn sa bàn gốc. Chỉ khi chọn tháp mới tải danh mục và ảnh tầng. Mỗi mục tham vấn theo khóa `unit:<slug>:<mã căn>`. Không dùng mã căn độc lập để truy vấn xuyên dự án. Nguồn hiện có ở Sarene và Savila chỉ là danh mục mặt bằng. Khi có nguồn tồn kho hoặc chính sách mới, cập nhật bộ chuyển đổi trong `scripts/build-thu-thiem.mjs` và kiểm tra lại `tests/nat-thu-thiem.mjs`. Chỉ nhận dữ liệu có định danh dự án khớp, ngày cập nhật và phạm vi áp dụng rõ ràng.

- Mỗi vùng một thư mục `assets/tools/vung-<ten>/` gồm `index.html` (sao từ `vung-trung-tam/index.html`, sửa `SB_VUNG` và tiêu đề) và `du-an.json`.
- `SB_VUNG = { ten, phu, bai, neo: [lat, lon], duAn: 'du-an.json?v=…' }`; `neo` là tâm vùng, ảnh vệ tinh nạp quanh mốc này.
- `du-an.json` → `duAn[]`: `id` (trùng slug bài nếu có), `ten`, `bai` (slug hồ sơ), `cdt`, `ll` [lat, lon], `loai` (`thap` | `thap-tang`), `thap` (số tháp), `tang` [số tầng từng tháp], `caoMet` (tuỳ chọn, chiều cao công bố), `dienTich` (ha, cho thấp tầng), `tt` (tình trạng), `quyMo` (một câu, chỉ số liệu có nguồn), `xoay` (độ, theo lưới đường), `saBan` (tuỳ chọn: link sa bàn riêng có giỏ hàng).
- Dự án trong vùng: thêm `saBan: 'vung-<ten>'`, `saBanTrang: 'index.html#da=<id>'` vào `data/project-inventory.json` để Tìm nhà mở đúng chỗ.
- Khối minh hoạ phải nhẹ (tháp + khối đế; thấp tầng là dãy nhà). Ưu tiên thao tác mượt hơn chi tiết.
- **Dựng theo mặt bằng tổng thể (từ 2.58.0):** có sơ đồ tổng thể của chủ đầu tư (ảnh, SVG trong trang 3D…) thì khớp sơ đồ lên ảnh vệ tinh theo đường, ranh đã thi công quanh khu đất, rồi khai `toa[]` trong `du-an.json` (`hop` = các hộp ghép theo đường bao, toạ độ mét Đông/Bắc so với `ll`, góc tính từ hướng Đông). Kiểm tỷ lệ bằng số liệu công bố (số căn/tầng, mật độ xây dựng) trước khi giao. Tên toà theo mặt bằng tầng; chưa có tên công bố thì giữ số trên sơ đồ.
- **Bóc tầng trên sa bàn vùng (2.59.0–2.60.0, thôi dùng từ 2.61.0 — dùng sa bàn riêng §17.2 bước 8):** dự án có bản tính kèm mặt bằng tầng thì sinh `<vùng>/<dự án>-can.json` (nhóm tầng, ảnh, `khung` = [Đông, Bắc, rộng, cao m, góc] so với `ll`, `vien` = đường bao toà trên ảnh, `can` theo định dạng PU của bản tính, `mau`, `gia`) và khai `canBoc` trong `du-an.json`. Mỗi ảnh mặt bằng khớp riêng vào đường bao toà (ảnh của chủ đầu tư thường lệch khung giữa các tầng). Mã căn giữ đúng định dạng bản tính; nút bản tính mở `?can=<mã>`.
- **Rổ hàng sống (từ 2.62.0):** dự án có Google Sheets giỏ hàng xem được bằng link thì khai `SB_DA.roHang: "/api/ro-hang?da=<du-an>"` và đặt biến môi trường `RO_HANG_<DU_AN>` = link sheet trên Cloudflare (link không vào kho). Hàm đọc khối "Mã căn / NFA / Giá bán" và màu chú thích "Đang lock", "Đã bán"; `/api/ro-hang?da=<du-an>&xem=1` để soi khi sheet đổi mẫu. Không đọc được thì sa bàn dùng `can-ho.json` lưu sẵn và ghi ngày rổ.
- **Giỏ hàng định kỳ (từ 2.60.0):** dự án có giỏ hàng của đại lý (Google Sheets) thì link lưu ở tài liệu Project `nguon-gio-hang.md` (không ghi vào kho mã vì kho công khai). Mỗi kỳ: lấy rổ căn mới (bản xuất hoặc đọc trực tiếp khi sheet đã chia sẻ cho tài khoản Google đang kết nối), cập nhật `gioHang` + `gioNgay` trong `<vùng>/<dự án>-can.json` và bảng giá `LISTED` + `LIST_DATE` trong bản tính; khi có CSBH mới thì đối chiếu chiết khấu và tiến độ với sheet PTTT bằng một căn mẫu (khớp tới đồng) trước khi giao.
- **Công trình mốc trên sa bàn vùng:** `SB_VUNG.congTrinh` trỏ tới `cong-trinh.json`; mỗi công trình khai `ll` và `khoiM` ([Đông, Bắc, dài, rộng, góc, z0, z, màu, 1] mét). Công trình quy hoạch chưa có kích thước (ga metro…) ghi rõ là khối minh hoạ, kèm nguồn và ngày báo cáo.

### 19.1 Chuẩn vùng chi tiết (Tú chốt 29/12/2026, từ 2.162.0)

- **Đơn vị làm việc là vùng**, không phải từng dự án lẻ. Hoàn chỉnh Thành phố mới Bình Dương rồi mới nhân sang vùng khác.
- **Nền là ảnh vệ tinh.** Không thay bằng nền vẽ. Đường, sông, cây hiện hữu để nguyên trên ảnh.
- **Chỉ dựng chi tiết công trình Tú chỉ định.** Phải khớp phối cảnh gốc: dáng khối, nhịp mặt đứng, màu, mái, tiện ích, cây xanh, lối đi. Công trình còn lại giữ khối đơn giản.
- **Định vị trước, trang trí sau:** chân công trình khớp ranh thửa hoặc ảnh vệ tinh, tầng cao theo mặt bằng tầng.
- **Ngưỡng sai số vị trí:** nhà thấp và khối đế khoảng 1 m, tháp cao khoảng 2 m, khoảng cách giữa các tòa cũng vậy. Mái trên ảnh vệ tinh bị nghiêng khỏi chân nên phải trừ độ nghiêng theo cao độ, rồi chiếu ngược mô hình lên ảnh để kiểm. Công trình chưa xây đặt theo ranh lô và mép đường; thiếu mặt bằng có tỷ lệ thì ghi vị trí ước tính.
- Không chép mô hình của trang khác. Phần chưa có thiết kế được duyệt ghi rõ là phương án hoặc mô phỏng.
- Lớp chi tiết không được làm mất chọn căn, bóc tầng, nắng, bát trạch. Máy yếu phải còn khối đơn giản.
- Dời khối chi tiết thì sửa cả khối đơn giản (`kienTruc` trong `du-an-nen.json`), vì khối đơn giản nhận lượt chạm và hiện trên máy yếu.
- Cả vùng không quá 1,6 triệu tam giác cùng lúc, điện thoại 600 nghìn và 4 cụm (`mo-hinh.js` tự lo).
- Cách dựng và giới hạn dung lượng: `scripts/mo-hinh/README.md`.

## 20. Tra soát nhà đất (Tú giao 01/12/2026, khung RELI tinh gọn)

Trang `/tra-soat-nha-dat/` trong nhóm "Công cụ chọn BĐS". Phương pháp và phần đã tinh gọn: `docs/TRA_SOAT.md`.

- **Nội dung tách khỏi mã:** `data/tra-soat/khung.json` gồm 8 khối kết quả, 6 nhu cầu, loại đất, 5 khu vực tách thửa với danh sách 168 phường/xã (QĐ 67/2026/QĐ-UBND), bảng mật độ, trình tự từng nhu cầu, đơn giá dịch vụ, sổ căn cứ (`canCu`). Build chặn khi phường bị trùng, thiếu trình tự, hoặc mã dùng căn cứ chưa khai báo.
- **Một nhãn mỗi dòng:** `xm` Đã xác minh · `tt` Tạm tính · `cd` Chưa có dữ liệu · `mt` Mâu thuẫn. Không dùng lại F0–F5, E0–E4, điểm 100.
- **Web chỉ tự tính quy định chung** (pháp lý cho nhu cầu, hệ số, trình tự, chi phí). Lịch sử, tình trạng, quy hoạch luôn là `cd` kèm nơi tra cứu — không giả lập kết quả tra cứu GIS.
- **Ba cách cho khách (Tú chốt 01/12/2026, 2.75.1):** (1) tự nhập thông số trên web, xem kết quả ngay; (2) gửi ảnh/PDF sổ qua Zalo để Tú tra soát; (3) sau khi xem kết quả, gửi hồ sơ cho Tú qua form. Web **không** nhận hay đọc tệp sổ (không dùng AI trả phí trên web; bản 2.75.0 có nút đọc sổ đã gỡ ở 2.75.1).
- **Bảo mật:** thông số khách tự nhập chỉ nằm trên máy khách; chỉ vào CRM khi khách tích đồng ý và bấm gửi. Hồ sơ gửi qua Zalo thì Tú được lưu để thực hiện dịch vụ.
- **Dịch vụ tra soát qua Zalo:** Tú đưa ảnh/PDF sổ khách gửi vào Project "website xuất bản" kèm lệnh **"Tra soát hồ sơ này"** + nhu cầu của khách. Claude đọc sổ, áp đúng `data/tra-soat/khung.json` (8 trang, một nhãn mỗi dòng, căn cứ + ngày hiệu lực), tra thêm phần quy hoạch/pháp lý có nguồn công khai, rồi trả **một file HTML độc lập** (mở được trên máy, không cần mạng), cùng bố cục trang web (bìa, Tổng hợp, 8 trang, Phụ lục căn cứ), có nút **Xuất PDF** in khổ A4 từng trang hoặc cả bộ. Mỗi hồ sơ khách làm trong **một chat mới** của Project này để không lẫn dữ liệu giữa các khách. Báo cáo không ghi tên chủ, CCCD, mã QR; mục chưa tra được ghi "Chưa có dữ liệu" kèm việc Tú cần làm. Không đưa hồ sơ khách vào kho mã công khai.
- **Form gửi Tú không kèm ảnh sổ;** Khách gửi ảnh qua Zalo. `/api/tra-soat` báo Tú (email + WhatsApp), ghi Sheet (tab "Tra soát nhà đất" tự tạo), gửi bản sao cho khách nếu có email. Kiểm thử: `node tests/tra-soat-api.mjs`.
- **Đơn giá dịch vụ** (`donGia`) là số tham khảo; `duyet: false` thì trang ghi "chờ Tú duyệt". Không AI nào tự đặt `duyet: true`.
- **Khi quy định đổi** (bảng giá đất, quy chế kiến trúc TP.HCM thay QĐ 56/2021, QCVN 01:2026 từ 01/01/2027, nghị quyết lệ phí): sửa `khung.json`, tăng `phienBan`, cập nhật `ngay`.
- **Công bố:** `site.config.json > traSoat.congBo: true` → hiện trong menu, bỏ noindex, vào sitemap.

---

## 21. Cổng vào Maps và sa bàn 3D (Tú chốt 29/12/2026)

**Mục đích:** biết ai vào xem (khách, nhà đầu tư, môi giới) và hạn chế quét dữ liệu.

- **Phạm vi:** Maps, bản đồ quy hoạch và mọi sa bàn 3D. Bài viết, Tìm nhà, bản tính, mặt bằng để mở.
- **Một lượt:** điền form (tên, số Zalo, vai trò, khu vực) và đồng ý cookie cần thiết, xem 10 phút hoặc 5 dự án, tùy điều kiện nào đến trước. Mỗi số Zalo và mỗi máy một lượt một ngày. Trang nhiều dự án (Maps, sa bàn vùng, Thành phố mới) đếm khi chọn dự án.
- **Đồng ý riêng từng mục đích:** ô cấp lượt xem là bắt buộc; ô liên hệ tư vấn và ô cookie đo lường không bắt buộc, không tích sẵn. Không gộp ba ô (Luật 91/2025/QH15).
- **Mở thêm:** khách bấm nhắn Zalo, Tú nhận email có sẵn tin kèm link 24 giờ để gửi khách. Mỗi link tối đa 20 dự án, 2 máy.
- **Máy của Tú:** vào `/may-cua-toi/`, link gửi về `NOTIFY_TO`, mở trên từng máy cần miễn. IP của Tú đặt ở biến `CONG_IP_CHU` trên Cloudflare (Tú yêu cầu 30/12/2026), cả mạng đó được miễn; mở `/may-cua-toi/` khi đang ở mạng này thì máy được miễn luôn, đổi mạng vẫn dùng được.
- **Cách khoá:** `scripts/khoa.mjs` chạy cuối build, chuyển trang thật và mọi `.json` của `assets/tools/` sang `dist/kho/`; `functions/kho/` kiểm lượt rồi mới trả. Thư mục tên `<du-an>-sa-ban` hoặc `vung-…` tự được khoá. **Không đặt giá, mã căn vào file `.js` hoặc ảnh để ngoài.** Số giới hạn nằm ở đầu `functions/_cong.js`.
- **Bản tính và bộ chọn căn** đọc `can-ho.json`, `chinh-sach.json`, `catalog.json`, `sr.json`, `ct2.json` không cần form, tối đa 20 dự án mỗi giờ cho một mạng.
- **Kiểm thử:** `node tests/cong-vao.mjs` trên bản build thường. Các bài kiểm thử sa bàn cũ cần `node scripts/build.mjs --khong-khoa`; không bao giờ đưa bản này lên web.
- **Kho GitHub phải ở chế độ riêng tư**, nếu công khai thì khoá trên web không còn tác dụng.
- Không chặn được chụp màn hình hay người đổi máy và đổi số. Không hứa "chống sao chép tuyệt đối".
