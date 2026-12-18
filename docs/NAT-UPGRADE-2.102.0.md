# NAT — Kiểm toán và nâng cấp 2.102.0 (đợt 1)

Ngày 18/12/2026. Mốc mã nguồn đọc qua GitHub: `nguyenanhtu0104-design/website-nguyenanhtu-2.0.0-source`, `main`, `site.config.json` 2.101.0. Website công khai: https://nguyenanhtu.vn/. Đây là gói sửa nguồn có điều kiện, không phải bản sao đầy đủ của website. Mã nguồn gốc đã được khôi phục từ ZIP source và ZIP images (10.801 file). SHA site.config.json khớp main trên GitHub, 8 blob lõi khớp preflight. Build toàn kho đã chạy trước/sau; chưa kiểm trên Safari thật hoặc đo Search Console. Không có commit/push nào do ChatGPT thực hiện.

## 1. Kết quả kiểm toán có căn cứ

| Hạng mục | Phát hiện từ nguồn | Xử lý đợt 1 |
|---|---|---|
| Kiến trúc | Static generator Node, Cloudflare Pages; `dist` sinh tự động. Repo `nguyenanhtu.vn` không phải kho source vận hành. | Giữ nguyên, không thêm dependency. |
| SEO | `scripts/build.mjs` sinh canonical, OG, robots, sitemap, Article/Person/WebSite/BreadcrumbList; `check-dist.mjs` khóa URL. | Kế thừa, không làm lại. |
| Tìm nhà | `templates/tim-nha.html` thiếu canonical/mô tả/OG; build tạo route công khai nhưng sitemap bỏ sót. | Bổ sung metadata, sitemap theo `timNha.congBo`, liên kết HTML tĩnh đến hồ sơ published. |
| Số dự án | `data/categories.json`: 19 vùng, 86 mục dự án chính duy nhất, tagline 88 nhưng badge 86. | Sửa số nguồn và sinh cả hai số từ dữ liệu khi build. Không tính phân khu là dự án mới. |
| Test | `tests/smoke.py` đang kỳ vọng 19 vùng/80 dự án, đã lỗi thời so với dữ liệu đọc được. | Đọc số mục thực tế từ categories. Bổ sung kiểm thử lưu nền sáng. |
| Điều hướng | `templates/partials/global-nav.html` có menu theo nhóm, trang chủ 5 chương. | Giữ menu, thêm 6 lối vào nhanh theo nhu cầu (ẩn Tìm nhà nếu cờ công bố tắt), tăng vùng chạm và chữ mobile. |
| Nền sáng | `main.css` khóa nền tối; nhiều bài dùng màu viết trực tiếp. | Tối mặc định; sáng thử nghiệm, hệ thống; áp dụng trang chủ và trang bài/page chung; giữ nguyên ấn phẩm độc lập, giao diện riêng, bản đồ và công cụ chuyên biệt. |
| Sa bàn | WebGL2 thuần, hai engine `casa-blanca/showroom.js` và `nam-mekong/showroom.js`; engine sau dùng chung dự án/vùng. Có anchor pinch, pan, quán tính ở Nam Mekong, `touch-action:none`, chế độ tối, nút Bắc/toàn cảnh. | Thêm lựa chọn kéo/xoay bằng một ngón, giữ pinch và pan cũ; xử lý mất pointer capture, hạn chế chọn nhầm, chỉnh ngưỡng kéo Blanca; chỉnh nhẹ ánh sáng/bóng và DPR mobile Blanca. |
| Hình khối | PROJECT_RULES §17 quy định đường bao tầng từ layout và georeference; không được đoán. | Không sửa geometry, số tầng, ranh, tọa độ, bố trí căn, giá, trạng thái hay chính sách. Chỉ tinh chỉnh shader; không hứa render phối cảnh thật. |

## 2. Nguyên tắc giữ nguyên

- Nguồn chân lý là GitHub main mới nhất; chỉ sửa nguồn, không commit `dist/`, không xóa/đổi URL, không thay cờ công bố, không thêm tracking/CDN/dependency.
- Không đưa thông tin khách, bí mật, link giỏ hàng riêng hoặc key bản đồ vào repo. Không đổi API, CRM, biểu mẫu ký gửi, bản tính tài chính.
- Không tự tạo chi tiết kiến trúc không có nguồn. Giữ mã căn, màu trạng thái chọn/rổ/ô đèn và render picking. Tông ánh sáng mới chỉ thay mỹ thuật, không biểu thị trạng thái giao dịch.
- Chế độ đọc sáng là tùy chọn thử nghiệm, không ép đổi nhận diện và không đảo màu hình ảnh/bản đồ/biểu đồ. Những màu inline chưa kiểm chứng không tự chuyển hàng loạt.
- Quy hoạch Đồng Nai và các lớp bản đồ mới của 2.101.0 không bị sửa. Không đổi quy tắc địa giới, số tờ quy hoạch hoặc độ tin cậy vị trí.
- `PROJECT_RULES.md` vẫn là hiến pháp chính; ghi nhận ngoại lệ đợt 1 vào §14. Không thay nội dung biên tập.

## 3. Cổng nghiệm thu (không được bỏ qua)

Gói áp dụng kiểm tra đúng site, version, blob SHA của các file lõi, các vị trí sửa phải duy nhất, repo không có thay đổi tracked. Chạy build và check-dist trước/sau; kiểm tra JS syntax, `git diff --check`, metadata Tìm nhà, sitemap/cờ công bố, số dự án hiển thị. Nếu lỗi sau khi sửa, trả lại nguồn trước đó. Không tự commit/push; người vận hành tự duyệt.

**Chưa nghiệm thu ở thời điểm bàn giao:** smoke.py trên trình duyệt, shader compile trên GPU, tương phản toàn bộ bài, Safari/WebKit thực tế, FPS, Web Vitals, dữ liệu Search Console. Build và check-dist đã nghiệm thu. Kiểm tra trên máy có source đầy đủ:

| Test | Tiêu chí chấp nhận |
|---|---|
| URL/SEO | Build 0 lỗi, check-dist đạt, 1 canonical, sitemap không trùng, tool noindex giữ nguyên, cờ tắt Tìm nhà thì không vào sitemap. |
| Trang chủ | 5 chương còn nguyên; 19 vùng và 86 dự án chính ở snapshot; lối vào nhanh đúng link; chưa tăng request JS/CSS; search index vẫn tải lười. |
| Giao diện đọc | 320/390/768/1280 px, không tràn ngang; Sáng/Tối/Hệ thống giữ lựa chọn sau reload và chuyển bài; nút tìm kiếm, menu liên hệ, mục lục, drawer phân khu, CTA/PDF hoạt động. |
| Tương phản | WCAG AA 4.5:1 chữ thường, 3:1 chữ lớn và thành phần giao diện phù hợp; kiểm bài pháp lý, vùng, dự án, bảng, SWOT, inline màu. Nếu lỗi tương phản chưa sửa, giữ nền tối khi xuất bản. |
| Sa bàn | Safari iPhone thật + Android Chrome + desktop: kéo một ngón, bật xoay rồi vuốt, pinch theo tâm, chuyển 2→1 ngón không chọn nhầm, hủy thao tác không kẹt, Bắc/toàn cảnh, chọn căn/giá/bản tính, no WebGL fallback. |
| Sa bàn mỹ thuật | So ảnh trước/sau ở cùng camera/giờ nắng; bóng không che mã, ô đèn và picking giữ đúng; đúng tầng mặt bằng; không thêm chi tiết tưởng tượng. |
| Hiệu suất | Đo trên thiết bị thật: mục tiêu ≥30 FPS ổn định tầm trung, 60 FPS khi đủ GPU; không tăng đáng kể bộ nhớ, không mất WebGL context. |
| API/hồi quy | Smoke hiện hữu và các test danh-gia-api/tra-soat-api liên quan; form/CRM test với dữ liệu giả, không gửi nhầm khách thật. |

Lệnh browser test của kho: `python3 tests/smoke.py http://localhost:8080` khi đã phục vụ `dist` ở cổng 8080, có Playwright/Chromium. Không được đánh dấu đạt chỉ vì `node --check` thành công. Các mục smoke cũ khác có thể đã lạc hậu; phân loại lỗi baseline trước khi sửa, không hạ tiêu chí để ép xanh.

## 4. Các đợt tiếp theo (chưa thực hiện)

**P0 — SEO và đo lường:** lấy Search Console (Performance theo page/query/device, Coverage, sitemaps, CWV), crawl cả site, kiểm www/non-www HTTP/redirect với Cloudflare, đo Lighthouse/CrUX mobile và desktop, audit-links cho orphan/backlinks; phân tích keyword dựa trên dữ liệu thật. Không đưa sitemap của preview/noindex vào index. Mục tiêu LCP ≤2,5s, INP ≤200ms, CLS ≤0,1 ở p75 theo dữ liệu thực tế.

**P1 — thiết kế hệ thống:** kiểm tất cả bài và công cụ riêng trước khi mở rộng nền sáng; refactor token hard-coded có chọn lọc, giữ semantics của màu phân loại, thiết kế mobile navigation không chồng CTA; thiết kế hệ thống icon đồng bộ. Đánh giá UI Tìm nhà trên thiết bị thật, bottom sheet/fullscreen phù hợp iOS. Ưu tiên thao tác tìm/so sánh căn; không biến toàn web thành một SPA.

**P1 — 3D:** audit toàn bộ dự án dùng renderer, GPU/DOM labels/texture, cải tiến LOD dựa trên phép đo, chất liệu mặt đứng theo bản vẽ thật, chế độ kiến trúc/giỏ hàng/phân tích tách rõ. Không đổi dữ liệu geometry hàng loạt. Mỗi dự án kiểm đường bao theo layout, sai số geo, số tầng, ảnh so sánh; nén tài nguyên theo điều kiện thật. Tách renderer dùng chung chỉ khi có test tương thích đầy đủ, không thay WebGL2 bằng Three.js vì chưa cần.

**P2 — Atlas/dữ liệu:** liên kết vùng ↔ dự án ↔ quy hoạch ↔ hạ tầng ↔ chủ đầu tư; thêm hub theo `data/pages.json` với bài published đã kiểm tra, không sinh bài rỗng; ID thống nhất, kiểm trùng dự án/phân khu. Lưu/chia sẻ trạng thái map, compare quy hoạch cũ-mới, đo tiếp cận giao thông theo dữ liệu đã xác minh. Không đánh đồng dữ liệu minh họa và pháp lý. Bản đồ giữ nguồn ảnh quy hoạch công bố và các ghi chú sai số.

**P2 — tư vấn:** tận dụng các công cụ sẵn có (`danh-gia-du-an`, `tra-soat-nha-dat`, `ban-tinh-tai-chinh`) trước khi phát triển so sánh dự án, dashboard thị trường, lưu hồ sơ. Không thay công thức chấm điểm khi chưa có yêu cầu của Tú.

## 5. Handoff tương lai cho Claude/AI khác

Khi tiếp tục: clone/pull main mới nhất, đọc PROJECT_RULES.md, CHANGELOG.md, tài liệu này; xem git log/diff phiên bản 2.102.0; không dùng gói này làm bản source mới độc lập. Đối chiếu từng mục chưa nghiệm thu. Chỉ khi Tú duyệt mới mở rộng UI, thay dữ liệu hoặc deploy. Khi đã commit, phiên bản repo mới là nguồn duy nhất; gói chuyển giao sau phải lấy đúng commit đó, không lấy snapshot cũ.


## 6. Biên bản kiểm tra source thực tế — 18/12/2026

- Khôi phục chính xác 10.801 file (gồm 1.974 file images); đúng version 2.101.0. Dùng Git index cục bộ để đối chiếu thay đổi, **không commit, không push**.
- Build trước và sau: 245 bài, 596 khóa ảnh, 5 chương; 19 vùng, 86 slug dự án chính duy nhất. Trang chủ HTML từ 58,5 KB lên khoảng 61,8 KB (chưa nén); search index 111,3 KB, vẫn tải lười. Không thêm dependency hay request asset mới ở trang chủ. Không suy diễn Web Vitals từ kích thước.
- check-dist trước/sau: 307 trang HTML; 82 URL khóa, 247 JSON-LD hợp lệ, 0 lỗi h1, 0 lỗi nhảy cấp heading, 0 link/asset hỏng, 1.267 ảnh (0 thiếu alt). Cờ Tìm nhà bật/tắt thử trong bản làm việc: cả build và check-dist đạt, menu/quick link/canonical/sitemap/noindex đúng yêu cầu; đã trả lại giá trị true ban đầu.
- Test mới `node tests/nat-upgrade.mjs`: chạy logic theme và lưu lựa chọn, theme riêng giữ nguyên, link tĩnh từ Tìm nhà chỉ tới hồ sơ published, sitemap không trùng; mô phỏng pointer input trên cả 2 engine: tap, pan, orbit, pinch, ngón thứ ba, capture loss, chuột phải. **Đây là kiểm thử logic VM, không phải render GPU.**
- 5 kiểm thử Node hiện hữu đạt: danh-gia-api, tra-soat-api, sala-bang-tinh, sensa-bang-tinh, solaria-bang-tinh. API dùng fixture/mock, không gửi liên hệ thật.
- audit-links: 104 bài published, 0 bài published mồ côi; 7 bài published chỉ có liên kết từ menu, cần tăng liên kết ngữ cảnh ở đợt biên tập. 1 stub và 12 archive mồ côi, không tự công bố lại.
- Thay đổi bổ sung: dùng một partial cho bootstrap theme (không thêm request); màu tiêu đề/chip/search sáng; giới hạn panel menu mobile; accordion có aria-expanded và điều khiển bàn phím; search có thể thử lại khi mạng lỗi; ngăn mất capture và pointer thứ ba gây nhầm thao tác. Nền sáng vẫn là thử nghiệm, giữ tối mặc định, không tự sửa nội dung inline hoặc màu dữ liệu pháp lý.
- Playwright Python có sẵn nhưng không có Chromium executable. Cố cài trình duyệt bị HTTP 403 từ CDN. Do đó chưa đạt cổng nghiệm thu giao diện trực quan: không tuyên bố đã kiểm tương phản mọi bài, shader GPU, Safari/iPhone hay FPS. Chưa có ảnh chụp QA. Không nên push thẳng vào main trước khi kiểm tra thực tế theo §3.
- Không thay geometry, dữ liệu giỏ hàng, công thức, API, địa giới, layer quy hoạch, tọa độ hay nội dung. Atlas chỉ mở nhanh tới hai bản đồ hiện hữu và hồ sơ published; chưa triển khai compare quy hoạch, lưu/chia sẻ trạng thái, số đo giao thông; chưa có Search Console/CrUX hoặc phép đo LOD để thực hiện các đợt P0–P2 còn lại.
- Gói chỉ gồm file mới/đổi so với source ZIP gốc đã phục hồi; không xóa file, không chứa dist, Git index, ZIP media hay bộ mã nguồn nguyên vẹn.
