# NAT 2.104.0 — Báo cáo bàn giao bản ứng viên (18/12/2026)

**Kết luận: đạt cổng build, hồi quy tĩnh và kiểm thử offline mẫu; chưa đủ điều kiện nghiệm thu FINAL. Không commit/push.**
Gói tích lũy từ 2.101.0 + 2.102.0-review + thay đổi mới. Không có tệp 2.103.0 trong đầu vào nên không giả định đã tích hợp bản đó. Chọn 2.104.0 để tránh trùng tên bản cũ chưa đối chiếu.

## 1. Nguồn và phạm vi

- Khôi phục 10.801 tệp gốc từ ZIP source và images; chồng 34 tệp của 2.102.0-review.
- `site.config.json` gốc 2.101.0 có Git blob SHA `8f6a95280a9d4bbf310721aeebd8a2e06b283a06`, khớp GitHub main khi kiểm tra. Chỉ đối chiếu SHA tệp này trong phiên hiện tại, không khẳng định toàn bộ cây GitHub khớp.
- Chỉ sửa source, giữ `CODE ≠ DATA ≠ CONTENT ≠ MEDIA`; không đụng dữ liệu quy hoạch, hình học, giỏ hàng, giá, công thức tài chính, API hay CRM. Không thêm dependency vào website.
- Không có tệp bị xóa. Không có dist, ảnh media, khóa bí mật hay dữ liệu khách trong ZIP thay đổi.

## 2. Thay đổi mới ngoài 2.102.0-review

1. Tìm nhà: đối chiếu 2–3 dự án theo khu vực, hồ sơ, sa bàn, sơ cấp theo nguồn, quỹ đại lý, thứ cấp, giá chào bình quân, ngày dữ liệu, ghi chú phạm vi. Không đồng nhất nguồn cung, không suy ra giá/m² hoặc khẳng định chung đã gồm VAT. Dữ liệu thiếu hiển thị “Chưa cập nhật”. Khóa trùng, chia sẻ lựa chọn qua URL. Thêm guard khi danh mục chưa tải thành công và fallback dự án mặc định.
2. Dữ liệu liên kết: thêm regionSlug, profileStatus, regionStatus vào danh mục build; 93 mục, 18 hồ sơ published và 75 stub. Không tự công bố stub. Liên kết vùng/hồ sơ published trong bảng so sánh.
3. Atlas: chia sẻ riêng tọa độ trung tâm, zoom, nền vệ tinh/đường và trạng thái/opacity lớp sử dụng đất đô thị. Giữ hash cũ của dự án/ga/tuyến; không thay lớp bản đồ hoặc số liệu. Chưa chia sẻ tất cả các lớp, chưa so sánh hai thời kỳ.
4. Hub `/nghien-cuu/phat-trien-do-thi/` từ 15 bài published có sẵn; liên kết trang chủ, sitemap và liên kết ngược từ bài. Không thêm bài nghiên cứu giả.
5. Kiểm thử offline Chromium, sửa khởi chạy smoke dùng Chromium hệ thống nếu thiếu bản đóng gói. Smoke không được ghi đạt.

## 3. Kết quả kiểm thử thực tế

| Hạng mục | Kết quả |
|---|---|
| Build Node | Exit 0: 245 bài, 596 khóa ảnh, 5 chương; HTML trang chủ 61,9 KB, search index 111,3 KB (chưa nén). |
| check-dist | Exit 0: 308 HTML, 82 URL khóa, 248 JSON-LD hợp lệ, 0 lỗi h1, 0 lỗi nhảy cấp heading, 0 link/asset hỏng theo phạm vi check-dist, 1.269 ảnh, 0 thiếu alt. |
| Sáu bộ test Node | 6/6 đạt: danh-gia-api, nat-upgrade, sala-bang-tinh, sensa-bang-tinh, solaria-bang-tinh, tra-soat-api. API dùng mock, không gửi dữ liệu khách thật. |
| Chromium offline | 34/34 trường hợp: 32 kiểm bố cục 4 trang mẫu × 4 kích thước × 2 chế độ nền, 2 kiểm so sánh (3 cột dự án, không trùng, thiếu dữ liệu, ngưỡng ít nhất 2 dự án). HTML/CSS từ dist, fetch danh mục mock; không điều hướng HTTP, không tải ảnh/font thật, không đo tương phản toàn bộ. |
| Map | Inline JS parse đạt; dữ liệu JSON parse đạt; VM kiểm restore, URL bounds, hash cũ, chia sẻ. Chưa thử map tương tác thật, tile/network, renderer. |
| Sa bàn | VM kiểm logic pointer/tap/pan/orbit/pinch/capture loss trên hai engine; KHÔNG phải render WebGL2. |
| Audit links | 104 published, 0 orphan theo audit-links; 7 chỉ có link từ menu theo phạm vi đo hiện tại (chưa tính hub mới); 1 stub và 12 archived orphan, không tự mở công bố. |
| Smoke HTTP | BLOCKED: Chromium khởi chạy nhưng Page.goto local báo ERR_BLOCKED_BY_ADMINISTRATOR. Không bỏ qua assertion để ép đạt. |
| GPU / FPS | BLOCKED: Chromium offline trả về không có WebGL2 context; không có dữ liệu FPS/GPU đáng tin. |
| Thiết bị vật lý, WebKit, Firefox | Chưa kiểm thử. |
| Search Console / CrUX | Chưa có quyền/dữ liệu; phải kiểm sau khi triển khai hợp lệ. |

## 4. Roadmap 13 giai đoạn — đối chiếu trạng thái

| # | Hạng mục | Trạng thái |
|---|---|---|
| 01 | Kiểm toán kiến trúc | Đã kiểm source snapshot, SHA config và build; chưa crawl production đầy đủ. |
| 02 | Giao diện sáng/tối | Đã triển khai thử nghiệm, VM và offline layout mẫu đạt; chưa kiểm tương phản toàn bộ. |
| 03 | Trang chủ | Đã thêm lối vào nhanh, đếm vùng/dự án tự động và hub; chưa smoke HTTP. |
| 04 | Mobile | Đã tối ưu một số control và khung sa bàn; 32 layout mẫu đạt, chưa thiết bị thật. |
| 05 | Bản đồ / thao tác 3D | Đã thêm chia sẻ khung nhìn và thao tác pointer; VM đạt, chưa tương tác renderer thật. |
| 06 | Chất lượng 3D | Chỉ tinh chỉnh shader/DPR từ gói review; chưa nghiệm thu shader, LOD/FPS hoặc vật liệu thực. |
| 07 | Sa bàn cấp 2 | Kế thừa cấu trúc hiện hữu; chưa hoàn thành kiểm đường bao, tầng, georef từng dự án theo §17; thiếu tài liệu đối chiếu. |
| 08 | SEO kỹ thuật | Đã bổ sung metadata Tìm nhà, sitemap và hub; check-dist đạt; chưa đo Search Console. |
| 09 | Hiệu năng | Chưa đo LCP/INP/CLS thật, GPU, bộ nhớ, tải mạng. |
| 10 | Dữ liệu dự án | Đã liên kết slug vùng/hồ sơ và so sánh theo nguồn; chưa chuẩn hóa toàn kho, dữ liệu thị trường hoặc ID phân khu đa nguồn. |
| 11 | Atlas | Đã chia sẻ khung nhìn một phần, thêm hub; chưa đối chiếu quy hoạch cũ-mới hay đo tiếp cận giao thông. |
| 12 | Central Data System | Chưa xây dựng hoàn chỉnh; dùng dữ liệu SSG hiện hữu, không thay API hoặc CRM. |
| 13 | Nghiệm thu tổng thể | Chưa đạt cổng FINAL; build, static regression, Node và offline fixture đã đạt. |

## 5. Cổng còn lại trước khi commit main

- Chạy `node scripts/build.mjs`, `node scripts/check-dist.mjs`, sáu bộ `tests/*.mjs`, `python3 tests/nat-offline.py`.
- Chạy server dist và `python3 tests/smoke.py http://localhost:8080` trên môi trường cho phép HTTP local; kiểm toàn bộ luồng, ảnh, console, request, desktop và mobile.
- Kiểm bản đồ và sa bàn từng dự án bằng dữ liệu thật, shader compile, picking, cảnh nền, FPS, điện thoại iOS/Android thật; kiểm đối chiếu geometry theo tài liệu chủ đầu tư. Không thay geometry khi chưa đủ nguồn.
- Đo Lighthouse/Web Vitals, kiểm tương phản WCAG, URL redirect/live SEO; Search Console dùng quyền của chủ website và dữ liệu sau deploy.
- Đối chiếu main mới nhất, không ghi đè thay đổi mới hơn. Gói này là ứng viên để review, **không nên commit trực tiếp lên main khi các cổng nghiệm thu trên chưa đạt**.

## 6. Danh sách tệp

ZIP có 39 tệp thay đổi hoặc mới (34 sửa, 5 mới), 0 tệp xóa.

- `CHANGELOG.md`
- `PROJECT_RULES.md`
- `assets/css/main.css`
- `assets/js/home.js`
- `assets/js/tim-nha.js`
- `assets/tools/ban-do-du-an-hcm/index.html`
- `assets/tools/casa-blanca/blanca.html`
- `assets/tools/casa-blanca/showroom.css`
- `assets/tools/casa-blanca/showroom.js`
- `assets/tools/global-city-sa-ban/index.html`
- `assets/tools/green-paradise-sa-ban/index.html`
- `assets/tools/habitat-sa-ban/index.html`
- `assets/tools/nam-mekong/nam-mekong.html`
- `assets/tools/nam-mekong/showroom.css`
- `assets/tools/nam-mekong/showroom.js`
- `assets/tools/norton-park-sa-ban/index.html`
- `assets/tools/salacia-villas-sa-ban/index.html`
- `assets/tools/sarene-sa-ban/index.html`
- `assets/tools/savila-sa-ban/index.html`
- `assets/tools/skysolis-sa-ban/index.html`
- `assets/tools/the-gio-sa-ban/index.html`
- `assets/tools/vung-binh-duong/index.html`
- `assets/tools/vung-trung-tam/index.html`
- `assets/tools/waterpoint-sa-ban/index.html`
- `data/categories.json`
- `data/pages.json`
- `docs/NAT-UPGRADE-2.102.0.md`
- `docs/NAT-UPGRADE-2.104.0.md`
- `scripts/build.mjs`
- `site.config.json`
- `templates/article.html`
- `templates/home.html`
- `templates/page.html`
- `templates/partials/global-nav.html`
- `templates/partials/theme-head.html`
- `templates/tim-nha.html`
- `tests/nat-offline.py`
- `tests/nat-upgrade.mjs`
- `tests/smoke.py`
