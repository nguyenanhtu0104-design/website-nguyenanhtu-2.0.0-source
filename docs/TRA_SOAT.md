# Tra soát nhà đất — khung RELI tinh gọn (v1.0, 01/12/2026)

Nguồn: gói RELI v1.1 Tú gửi (RULE.md, schema.json, 12 mẫu HTML). Bản này rút gọn để khách tự dùng trên web.

## Đã tinh gọn gì so với RELI v1.1
| RELI v1.1 | Bản web |
|---|---|
| 12 chuyên đề × cùng 12 trường (144 ô, lặp cơ quan/chi phí/trình tự ở mọi chuyên đề) | 8 trang cố định, mỗi trang một việc: ① Lịch sử ② Tình trạng ③ Hiện trạng ④ Quy hoạch tương lai ⑤ Pháp lý cho nhu cầu ⑥ Hệ số xây dựng ⑦ Trình tự ⑧ Chi phí; + Tổng hợp + Phụ lục căn cứ |
| 4 thang chồng nhau: F0–F5, E0–E4, điểm 100, confirmed/provisional/missing/conflict | 1 nhãn mỗi dòng: Đã xác minh · Tạm tính · Chưa có dữ liệu · Mâu thuẫn; 1 kết luận sơ bộ: Làm được / Có điều kiện / Khó / Chưa đủ dữ liệu |
| Pipeline 20 bước A01–D05, 15 lớp GIS | Web chỉ tự tính phần quy định chung (⑤⑥⑦⑧); ①②③④ ghi "chưa có dữ liệu" kèm nơi tra cứu, Tú tra khi nhận hồ sơ |
| Chuyên đề 07 Khả năng thay đổi pháp lý, 08 Phương án kiến trúc, 10 Hiệu quả đầu tư | Không đưa lên web (thuộc bản chuyên gia Tú làm tay) |

Giữ nguyên các nguyên tắc RELI: mỗi kết luận có căn cứ và ngày hiệu lực; không suy FAR từ quy hoạch tổng thể; không cam kết kết quả thủ tục; tách chi phí nhà nước / dịch vụ / dự phòng, ghi khoảng thấp–cao; không vẽ bản đồ giả; không nhận giấy tờ cá nhân.

## Đầu vào
- Bắt buộc: phường/xã (168 đơn vị TP.HCM), số tờ, số thửa, diện tích, mục đích sử dụng; thêm thời hạn, thế chấp.
- Thêm chi tiết (tuỳ chọn): năm cấp, thửa cũ, nguồn gốc, mặt tiền, chiều sâu, đường vào, lộ giới, nhà trên sổ / thực tế.
- Nhu cầu (chọn 1): Tra soát trước khi mua · Tách thửa · Hợp thửa · Chuyển mục đích · Xin phép xây dựng · Hoàn công; mỗi nhu cầu có vài ô riêng.
- Ảnh sổ: web không nhận. Khách muốn Tú tra soát thì gửi ảnh/PDF qua Zalo; Tú đưa vào Project, Claude trả báo cáo HTML (có nút xuất PDF) theo chuẩn 8 trang (PROJECT_RULES §20).

## Xuất file
Mỗi trang có nút "Xuất trang này (PDF)"; "Xuất cả bộ (PDF)" in bìa + mục lục + 10 trang A4. Link mở lại hồ sơ nằm trong email gửi Tú (và khách nếu có email).
