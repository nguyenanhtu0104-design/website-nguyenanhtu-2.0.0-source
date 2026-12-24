# Chuẩn hồ sơ dự án Norton Park
Ngày 20/12/2026. Áp dụng khi lập hồ sơ mới và cải tạo hồ sơ đang có trên nguyenanhtu.vn.

## 1. Mốc đối chiếu
Dùng bài `content/articles/norton-park.html`, giao diện bài chung, công cụ Norton và dữ liệu Tìm nhà trên main 2.111.0 làm mốc. Gói 2.112.0 là phương án chưa nghiệm thu. Khi triển khai lại, đối chiếu main mới nhất, giữ tài nguyên và tính năng đã hoạt động. Không dùng bản tóm tắt để ghi đè bài nguồn.

## 2. Trang đọc chính
Giữ thứ tự, font, màu chủ đề, hình bìa, clip, đường dẫn, nút chia sẻ, PDF, đóng, liên hệ, mục lục và bốn tab hiện có. Giữ nguyên URL đã công bố. Không thêm tab thứ năm cho điểm.

| Phần | Nội dung và cách trình bày |
|---|---|
| Đầu bài | Giỏ hàng và ký gửi, vị trí và metro, nhà phát triển. Clip hoặc ảnh, tên, định vị, các số liệu chính, dẫn bài bằng tình huống thực tế. |
| 01 Tổng quan | Vị trí, khoảng cách và trạng thái hạ tầng, quy mô, vai trò pháp nhân, pháp lý, tiến độ và hình thực tế có ngày. |
| 02 Chi tiết | Quy mô và cơ cấu trước, giá và chính sách sau. Dùng đồ thị diện tích hoặc số lượng, khoảng giá theo loại, lịch thanh toán theo mốc. Hai nút Bản tính mẫu và Xem mặt bằng & layout. Giữ phối cảnh, tiện ích, ảnh, mẫu căn, tầng và 360° theo hồ sơ. |
| 03 Góc nhìn | Vì sao tác giả chọn. Tách nhu cầu cư dân và nhà đầu tư. Mỗi luận điểm có bằng chứng, điều kiện và hạn chế. Giữ nội dung tư vấn đã duyệt. |
| 04 SWOT | Bốn nhóm SWOT, điểm tác giả 1–5, liên kết tự đánh giá nếu có, hỏi đáp theo nhóm và liên hệ. |

Giá phải kèm kỳ, phạm vi, cơ sở diện tích, thuế, phí và ưu đãi. Tách chính thức, dự kiến, tin thị trường và giả định. B2 của Norton là dự kiến, B1 và B3 là tin thị trường theo hồ sơ tháng 12/2026. Không áp chính sách, điểm hoặc số căn Norton cho dự án khác.

## 3. Giữ tính năng và ngữ cảnh
| Công cụ mẫu | Yêu cầu nghiệm thu |
|---|---|
| /assets/tools/norton-park-bang-tinh/ | Chọn mẫu hoặc mã, đơn giá nhập tay, so sánh phương thức theo hồ sơ, VAT, bảo trì, lịch vay và in. Norton có 5 phương thức. |
| /assets/tools/norton-park-mat-bang/ | Chọn loại, tháp, nhóm tầng, tô đúng vị trí, phóng lớn layout, hiển thị diện tích và hướng. Gửi đúng mã sang bản tính và nhận lại lựa chọn. |
| /tim-nha/#norton-park | Chọn đúng dự án, giỏ sơ cấp, thứ cấp, ký gửi, ngày cập nhật. Số căn thiết kế không đại diện tồn kho. |
| /assets/tools/norton-park-sa-ban/index.html | Giữ sa bàn riêng và liên kết cấp căn. Phân biệt sa bàn vùng, khối minh họa và mô hình chọn căn. |
| Vị trí, chủ đầu tư, giá trị cốt lõi | Bản đồ mở đúng điểm. Điều hướng đúng hồ sơ nhà phát triển. Giữ nội dung gốc trên bài và liên kết chi tiết khi có. |

Lưu URL dự án, mục, vị trí cuộn, mã căn và phương thức trước khi chuyển. Đóng lớp ảnh trước, rồi đóng công cụ để về đúng đoạn đọc kể cả qua nhiều trang. Mở trực tiếp phải có đường về dự án. Không phụ thuộc duy nhất vào referrer hoặc history.back. Giữ tham số và hash. Không tự chạy lại clip khi quay về. Kiểm tra trên điện thoại và máy tính.

## 4. Nguồn và dữ liệu
- Mỗi dự án một bản sao Excel. Khóa liên kết gồm slug, phân khu, tháp hoặc dãy, tầng và mã căn. Mẫu layout có thể dùng cho nhiều căn. Theo dõi riêng phiên bản giá, phương thức, thời điểm giỏ và mã nguồn chứng cứ.
- Dùng chung dữ liệu cho biểu đồ, bảng tính, giỏ, 3D và so sánh. Khi đổi giá, cập nhật cả kỳ và nguồn. Giữ lịch sử. Chưa có dữ liệu thì để trống hoặc null, phân biệt với 0. Thiếu bảng giá vẫn giữ chế độ nhập tay. Không dựng tình trạng bán, hướng hay hình học giả.
- Căn hộ tách tim tường và thông thủy. Nhà thấp tầng tách đất và sàn. Không cộng diện tích sân vườn vào diện tích sở hữu nếu chưa có căn cứ. Xác định Bắc theo bản đồ, lưu góc cửa và ban công riêng. Bát Trạch chỉ bật theo yêu cầu.
- Ảnh và bản vẽ dùng đúng phiên bản, có nguồn, chú thích, alt, bản lớn và bản nhẹ. Giữ ảnh bìa, OG, clip, 360°, PDF, SEO và liên kết cũ. Không đưa thông tin riêng người ký gửi vào dữ liệu công khai.

## 5. Điểm và bằng chứng
Điểm tác giả là trung bình cộng 19 chỉ số thuộc bốn nhóm 3, 5, 7 và 4. Tính trên điểm gốc, làm tròn hai chữ số ở kết quả. Norton có 79,5/19 = 4,18. Thiếu điểm thì chờ tác giả duyệt. Tự đánh giá của khách dùng riêng khung 2.4 với 29 thẻ, 6 chủ đề và 5 cấu phần. Không chuyển kết quả giữa hai thang.

## 6. Rà soát và bàn giao
1. Kiểm kê từng URL, ảnh, công cụ, mã dự án và dữ liệu trước khi sửa. Tách vùng, dự án, phân khu, bản nháp và bài lưu trữ. Không tự công bố bản nháp.
2. Ưu tiên phục hồi chức năng cũ và sửa sai dữ liệu. Sau đó xử lý phần thiếu, tối ưu biểu đồ và ảnh. Bản tính chung không thay thế bản tính chuyên biệt đã có.
3. Chọn ít nhất một căn có đủ dữ liệu để đi từ mặt bằng đến bản tính, giỏ, 3D rồi về bài. Đối chiếu mã, diện tích, số tiền, điều kiện và vị trí đọc. Thử thêm trường hợp chưa có giá hoặc giỏ. Kiểm tra liên kết trực tiếp, chia sẻ, PDF, điều hướng di động và máy tính.
4. Ghi rõ bằng chứng sau build, check-dist và thao tác trình duyệt. Chỉ đánh dấu đạt khi đã quan sát kết quả. Đóng gói tệp thay đổi và giữ phiên bản có thể khôi phục.

## 7. Phân công từng dự án (Tú chốt 24/12/2026)
| Người làm | Phần việc |
|---|---|
| Claude, làm trước | Cấu trúc trình bày mục 01 và 02, biểu đồ, giá, lịch thanh toán, ảnh, bản tính, bản loại căn (layout) và mặt bằng, giỏ hàng, sa bàn 3D riêng, hỏi đáp. Tất cả theo Norton Park. |
| Tú gửi | Lời mở bài, clip đầu bài, mục 03 "Vì sao tôi chọn" (cư dân, nhà đầu tư), SWOT, chấm điểm 19 chỉ số. |

- Claude không tự viết phần của Tú và không tự chấm điểm. Chưa có thì để trống trên bài, ghi "Thiếu" trong bảng tiến độ.
- Tú nhập vào bảng "Nhập liệu và tiến độ dự án" (đường dẫn trong tài liệu dự án `claude/chuan-norton-park.md`). Ô trống nghĩa là giữ nội dung đang có trên web. Tú nhắn "Đưa [tên dự án] lên web" thì Claude đọc bảng, đưa đúng chữ của Tú vào bài, chỉ sửa chính tả và định dạng.
- Claude chỉ báo một dự án xong phần mình khi đủ: biểu đồ và thanh toán, bản tính, layout, 3D riêng, giỏ hàng. Thiếu dữ liệu thì nêu rõ thiếu gì. Không báo hoàn thành khi mới có chữ và bảng giá.
- Mỗi lần giao gói, Claude cập nhật bảng tiến độ và báo dự án đó còn thiếu gì, của ai.
