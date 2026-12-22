# Waterpoint — đợt 1 tích hợp nội dung (22/12/2026)

Gói này chuẩn bị **đợt 1** cho nhóm dự án đã đủ hoặc gần đủ dữ liệu trong Waterpoint:
- Waterpoint tổng thể
- Park Village
- Rivera Nagomi
- The Aqua
- Solaria Rise

## Phạm vi gói
- Cập nhật 5 bài viết theo cấu trúc chuẩn website.
- Không thêm ảnh mới và không ghi đè công cụ hiện hữu. Mục tiêu là hoàn thiện **nội dung bài dự án** trước, tận dụng dữ liệu và công cụ đã có trong source hiện hành.
- Có script áp dụng vào source repo, tự tạo backup, chạy build và check-dist trước khi đóng ZIP thay đổi.

## Điều kiện áp dụng
Source đích cần có:
- `PROJECT_RULES.md`
- `data/articles.json`
- `content/articles/`
- `scripts/build.mjs`
- `scripts/check-dist.mjs`

## Cách dùng
1. Giải nén gói.
2. Chạy:
   ```bash
   python apply-waterpoint-dot1.py /duong-dan/source
   ```
3. Script sẽ:
   - backup các file thay đổi;
   - cập nhật metadata cho 5 slug;
   - ghi đè nội dung 5 bài viết;
   - thêm changelog;
   - chạy build và check-dist;
   - chỉ khi thành công mới tạo `update-waterpoint-dot1-2026-12-22.zip`.

Nếu một bài không còn ở trạng thái `stub`, script vẫn cho phép cập nhật vì đây là gói biên tập nội dung. Nếu muốn xem trước trước khi áp dụng, mở `XEM-TRUOC.html`.

## Nguồn dùng để biên tập
- Waterpoint official website (`waterpoint.com.vn`)
- Nam Long Group official website (`namlongvn.com`)
- Các vi mô dự án chính thức / thông tin công khai của chủ đầu tư

## Lưu ý
- Gói này **không tự commit, không tự push**.
- Chưa thêm thư viện ảnh mới vì môi trường hiện tại không đồng bộ được ảnh từ source repo.
- Với Solaria Rise, bài viết tập trung vào nội dung và điều hướng; phần thư viện hình ảnh để khai thác tiếp từ Sales Kit ở đợt sau.
