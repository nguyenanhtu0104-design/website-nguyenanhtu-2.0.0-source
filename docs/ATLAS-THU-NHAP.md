# Cập nhật Atlas thu nhập theo kỳ

Bản đọc được đưa vào cơ chế ấn phẩm Atlas Việt Nam. Trang thu nhập dùng HTML tĩnh, bảng cuộn trên di động và chạy khi tắt JavaScript.

1. Khi Cục Thống kê ra Sách trắng hoặc Điều tra lao động và việc làm, giữ thư mục kỳ cũ. Tạo kỳ mới trong `publications/atlas-viet-nam/thu-nhap-<năm-dữ-liệu>/` và sao chép `info.txt`, `income.json`.
2. Cập nhật năm số liệu, năm ấn phẩm, đường dẫn, tiêu đề cột và các dòng theo tài liệu gốc. Giữ cả dòng tổng và dòng thành phần. Các giá trị của nguồn chính quy lưu theo nghìn đồng/tháng, bảng ITviec lưu theo triệu đồng/tháng. Dùng `null` khi nguồn bỏ trống. Nếu các nguồn lệch kỳ, ghi rõ kỳ của từng bảng hoặc chờ đủ nguồn trước khi đổi năm dùng chung.
3. Đối chiếu toàn bộ dòng và kiểm tra chỉ số gốc. Khi nguồn đổi cấu trúc, cập nhật mô tả và mã trình bày. Mốc trang của nguồn trong trình sinh HTML cần được đối chiếu lại theo từng ấn phẩm.
4. Chạy `node scripts/build-atlas-thu-nhap.mjs publications/atlas-viet-nam/thu-nhap-<năm-dữ-liệu>` rồi chạy `node scripts/build.mjs`. Đọc thử trang `dist/atlas-viet-nam/thu-nhap-<năm-dữ-liệu>/doc/index.html`.
5. Kiểm tra phiên bản trên điện thoại trước khi duyệt xuất bản.

## Mở rộng khảo sát

- Với trả lương thực tế, ưu tiên bảng lương tổng hợp từ doanh nghiệp hoặc khảo sát employer-reported. Ghi chức danh, level, địa bàn, cỡ mẫu, kỳ, gross cố định, thưởng tiền mặt, thưởng dài hạn, cổ phần và phương pháp tính. Nếu có mẫu phù hợp, dùng P25/P50/P75. Mức chào tuyển và kỳ vọng ứng viên là hai loại quan sát khác.
- Đối với người Việt hồi hương, thu thập riêng nhóm chỉ du học và nhóm đã đi làm ở nước ngoài. Với chuyên gia nước ngoài, ghi loại hợp đồng Việt Nam, local-plus hoặc điều động quốc tế. Ghi theo năm và giữ tách lương gross, tổng tiền mặt và phúc lợi hiện vật. So theo chức danh, cấp bậc, địa bàn, phạm vi trách nhiệm và nhóm doanh nghiệp.
- Thời điểm kiểm tra: theo đợt công bố mới của Cục Thống kê cho dữ liệu chính quy và theo kỳ công bố của từng salary guide cho dữ liệu thị trường. Quy trình hiện tại là nhập liệu có kiểm tra, sau đó tái tạo HTML bằng một lệnh.
