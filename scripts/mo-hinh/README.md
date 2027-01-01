# Mô hình chi tiết cho sa bàn vùng

Chuẩn đầu tiên: Thành phố mới Bình Dương (2.162.0). Nền luôn là ảnh vệ tinh; chỉ công trình Tú chỉ định mới dựng chi tiết.

- `bo.py`: bộ dựng chung. Vật liệu, khối, mái, ống, tường kính, cây, dừa, người, xe, đèn, dù. Vùng nào cũng dùng lại.
- `atlas.py`: bảng hình chung `assets/tools/shared/mo-hinh/vat-lieu.webp`, tự vẽ, không dùng nhãn hiệu thật.
- `nmk.py`, `a1.py`: Nam Mekong và vòng xoay A1. Làm mẫu cho tháp cao tầng và quảng trường, nhà ga.
- `nha.py`: bộ dựng nhà dùng chung. `o_cua`, `o_ban`, `o_kinh` tạo mô-đun mặt đứng; `thap` phủ mô-đun lên đa giác bất kỳ; `de_shop`, `ho`, `rai_cay`, `hang_cay`, `tum` cho đế, hồ, cây, mái.
- `hanh_chinh.py`, `wtc.py`, `ga_s2.py`, `midori.py` (glory), `sycamore.py` (thap). Mẫu cho công sở, trung tâm triển lãm, nhà ga, căn hộ cao tầng, chung cư thấp tầng dạng cong, khu nhà phố và biệt thự.
- `sora.py` (sora, sc), `pho.py` (haruka): tháp mái lượn sóng, trung tâm thương mại, nhà phố theo dãy và theo từng lô có mã.
- `banve.py`: dựng tháp thẳng từ mặt bằng tầng. `BanVe` đặt bản vẽ vào vị trí thật, `khoet` khoét ban công, `cua` đặt từng cửa sổ, `vom` làm vòm mái. Mẫu: `orchard_heights.py` (số đo ghi trong tệp), `orchard_grand.py` (số đo trong `orchard-grand.json`, đọc từ bản vẽ véc-tơ), `orchard_hill.py` (số đo trong `orchard-hill.json`, đọc từ ảnh mặt bằng 5.000 px, có cánh xiên), `the_ten.py` (đường bao riêng cho từng tầng, giật cấp), `the_nest.py` (cửa sổ, ban công khai theo từng mẫu căn), `nmk.py` (số đo cửa trong `nmk-tang.json`, giật cấp theo ô).
- `orchard_collection.py` + `orchard-collection.json`: 108 căn mỗi tầng đọc từ sơ đồ véc-tơ, cửa và ban công khai theo mẫu căn (`MAU`), tự nhận bản soi gương từ hình căn. Mẫu cho chung cư thấp tầng dạng cong.
- `a1.py`: vị trí các khối ghi theo bán kính và góc so với trục đông bắc, đo từ sơ đồ công năng; `lech(s)` là độ lệch tim ray, phải khớp `tuyen` trong `metro.json`.
- `artisan.py`: 349 căn, sáu mẫu (T, S × kiểu mái 1, 2, 3), bản soi gương và căn đầu hồi. Mẫu cho khu nhà phố có mã lô. `pho.py` chỉ còn Haruka.
- `nest.json`, `sycamore-lo.json`: đường bao tầng The Nest và vị trí nền nhà Sycamore đã nắn lên ảnh vệ tinh.
- Kết quả là tệp `.bin` nén trong `assets/tools/shared/mo-hinh/`, khai trong `data/mo-hinh-vung.json`.
- `assets/tools/shared/mo-hinh.js` tải tệp khi máy ảnh tới gần, tự đổ bóng theo giờ nắng, sáng đèn ban đêm.

## Đo vị trí trên ảnh vệ tinh
Ảnh chụp nghiêng nên mái lệch khỏi chân. Độ dời (mét, mỗi mét cao): khu SORA 0,378 về tây; Midori Park 0,278 về tây và 0,267 về nam; Trung tâm hành chính 0,33 về tây; WTC 0,09 về tây. Đo điểm trên mái rồi cộng lại `độ dời × cao độ` mới ra vị trí chân. Tỷ lệ này khác nhau theo từng mảnh ảnh, vùng mới phải đo lại từ một cạnh tường đứng nhìn thấy cả đỉnh lẫn chân.

Thủ Thiêm, khu Empire City (`empire.py`): mái lệch về nam 0,078 và về tây 0,032 mỗi mét cao. Điểm đo lấy theo điểm ảnh z19 của Esri World Imagery, hàm `px` đổi sang hệ sa bàn; `python3 empire.py khoi` in khối đơn giản cho `vung-trung-tam/du-an.json`.

`metronas_moi.py`: cụm `metronas` (Metronas, The Orbis) và `ga` (ga Thủ Thiêm, cụm tháp ý tưởng), thay phần Metronas cũ trong `thu_thiem.py`.

`thu_thiem.py` (nhập hàm từ `empire.py`): 11 cụm còn lại của Thủ Thiêm: `meta`, `metb` (The Metropole), `sarene` (kèm Sadora), `savila`, `salat`, `salad` (Sala đã có cư dân), `suro`, `river`, `metronas`, `lotte`, `sun`. Bảng `ANH` ghi góc ô z19 của từng ảnh, `g(ảnh, điểm, cao)` đổi điểm trên mái ra chân nhà. Độ nghiêng khu này: mái lệch nam 0,11 và tây 0,02 mỗi mét cao. `villa-sala.json` là 175 mái ngói Sala dò tự động theo màu. `python3 thu_thiem.py khoi` in khối đơn giản, tâm cụm và neo Sarene, Savila. Sarene, Savila, The Opera, Metronas lấy đường bao từ `mat-bang.json` của sa bàn riêng.

## Thêm một công trình
1. Gom phối cảnh, mặt bằng, bảng màu của chủ đầu tư. Lấy chân công trình trên ảnh vệ tinh hoặc ranh thửa.
2. Viết `<ma>.py` theo mẫu gần nhất. Trục X hướng Đông, Y hướng Bắc, đơn vị mét. Mặt đứng dựng theo mô-đun một gian, một tầng rồi đặt lặp lại.
3. Xuất `.bin`, giữ dưới 500 KB mỗi cụm và dưới 450 nghìn tam giác. Chi tiết nhỏ gắn `nho=1` hoặc `vua=1` để tự ẩn khi nhìn xa.
4. Khai cụm trong `data/mo-hinh-vung.json`: `zone`, `ga`, `ct`, `da`, `ap`, `boQua` là khối cũ được thay.
5. Chụp cùng góc với phối cảnh gốc rồi so từng phần: dáng khối, nhịp mặt đứng, màu, mái, cảnh quan.

Vùng khác đang dùng khung `nam-mekong/showroom.js`: thêm khóa mới theo tên thư mục sa bàn là chạy.

## Mặt bằng từng tầng
- `scripts/mat-bang/chung.py`: lớp `DuAn` ghép ảnh bản vẽ vào hệ mét của dự án, xuất ảnh `.webp` và `<dự án>.json` vào `assets/tools/nam-mekong/tang/`. Mẫu: `sycamore.py` (Hill, Heights, Grand), `collection.py` (đặt bản vẽ từng mẫu căn), `ten.py`, `nest.py`. `hill24.py` ghép tầng penthouse Orchard Hill II từ bản vẽ từng căn (chạy trước `sycamore.py`).
- Mỗi tệp khai `cao` (cao độ sàn từng tầng, trùng mô hình), `nhom` (nhóm tầng, ảnh, khung, đường bao, vị trí căn), `maMau`. Sửa cao độ trong `scripts/mo-hinh/` thì sửa `cao` theo.
- Bản vẽ gốc không để trong kho. Hàm `soat` xuất ảnh chồng mã căn để kiểm bằng mắt trước khi đóng gói.
- `tokyu.py`: The Glory, SORA gardens I, II; giữ đường bao tháp (`vien_map`) mà `scripts/mo-hinh/midori.py`, `sora.py` dùng chung, phép khớp ở `tokyu-khop.json`.
- `thap_tang.py`: chọn lô The Orchard, Orchard Mansion từ `scripts/mo-hinh/sycamore-thap.json` (sinh bằng `scripts/mat-bang/sycamore-thap/`: tach, orch, loai, man, dl). Mô hình: `python3 sycamore.py orchard|mansion tep.bin`.

## 2.177.0 – 2.179.0
- `the_harmonie.py`: The Harmonie, đọc đường bao từ `scripts/mat-bang/harmonie.py` (khớp móng 5 tháp trên ảnh vệ tinh, `harmonie-khop.json`). Tường đặc lấy theo nét tường đen trên mặt bằng. Sau đó chạy `harmonie.py`, `layout_harmonie.py`, `da_giac.py the-harmonie`, `harmonie_khai.py`, `harmonie_gio.py`.
- `tim-metro.py`: đã nắn `metro.json` về dải phân cách Hùng Vương, chỉ chạy một lần. Sau khi đổi ga S2 chạy lại `ga_s2.py` và sửa `tam` cụm `ga-s2`.
- `scripts/mat-bang/layout_sycamore.py`: layout Orchard Grand, Heights, Hill từ PDF "mặt bằng căn hộ".
- `scripts/mat-bang/thu-thiem/`: Suro, The River. `dung.py` ghép ảnh chụp bản vẽ (không để trong kho) theo ảnh vệ tinh, xuất ảnh tầng, đa giác từng căn và đường bao tháp.
- `the_ten.py`: thêm `HIEN` (hiên và hồ bơi 7 penthouse tầng 10, theo mặt bằng tầng 10), mép sàn màu than theo phối cảnh. Dữ liệu căn: `scripts/mat-bang/layout_the_ten.py <pdf> <thư mục ảnh S, X>` rồi `the_ten_gio.py`.

## 2.180.0 Hai bờ sông Sài Gòn
- `bo_song.py`: bốn cầu, công viên hai bờ, quảng trường, trung tâm hành chính, hồ. `python3 bo_song.py het` xuất mọi cụm; `python3 bo_song.py qt,hc` xuất từng cụm. Tọa độ X đông, Y bắc đọc trên ảnh vệ tinh z18; trong `mo-hinh-vung.json` và `cong-trinh.json` thì y = 540 − Y.
- Trục quảng trường và ranh khu hồ lấy theo sơ đồ vị trí 1/500 khu trung tâm chính trị hành chính: quảng trường nằm phía bắc lô 2A (Lotte), nhà hát ở góc Mai Chí Thọ và Nguyễn Cơ Thạch.
- Kích thước ba khối tòa hành chính đo theo phối cảnh, cao 178,9 m. Đường bờ hồ, hướng tuyến Thủ Thiêm 4 phía Tân Thuận, bố trí Khánh Hội là ước tính.

## 2.181.0 Old Money
`old_money.py`: cụm `marq gm mct gr vic one sunw gmh lli lle`, xuất `om-<cụm>.bin`. Chân nhà lấy từ `mat-bang.json` của sa bàn riêng (Marq, Lake, dãy L4A, Sunwah), mặt bằng tầng (Aqua, Lux 6, Grand Manhattan, Lincoln, Legacy) và ảnh vệ tinh (Cove, Lagoon, L4B, Marina Central, biệt thự, One Central). Độ nghiêng từng mảnh ảnh ghi ở đầu tệp. Chiều cao Aqua, Grand Manhattan, Lincoln, Legacy, The Marq là ước tính theo số tầng.

## 2.182.0 Nền nướng bằng Blender
`bo_song.nuong` gom mọi mặt phẳng dưới 0,45 m (trừ nước) và gọi `nen_blender.py` (Cycles, `pip install bpy`) chụp từ trên xuống. Ánh sáng trời đều, tán cây chỉ để đổ bóng mềm; nắng và bóng mặt trời vẫn tính trực tiếp trên web. Bảng `NEN` ghi số mét mỗi điểm ảnh và độ đậm của cỏ từng cụm. Đầu tệp `.bin` có khóa `anh`, lưới có phần `nen`; `mo-hinh.js` vẽ phần này trước và không ghi độ sâu.

## 2.184.0 Empire City theo mặt bằng
`khop(S0,D0,k,g)` đổi điểm ảnh trên bản vẽ sang hệ sa bàn; bảng `LT`, `COV` ghi hình chữ nhật từng cánh. Độ nghiêng đúng của khu Empire: chân = mái + cao x (0,018 đông; 0,14 bắc), thay số cũ (0,032; 0,078). Bốn thấp tầng Tilia lệch bản vẽ 3,5 m, chỉnh bằng `F_T2`. Nướng nền: `python3 bo_song.py lt,cn,mu`; `bt` chạy bằng `empire.py bt`.

## 2.185.0 Sarene, Savila
`sala_moi.py` (gọi từ `thu_thiem.py`). Xuất và nướng nền: `python3 bo_song.py savila` và `python3 bo_song.py sarene` (thêm thư mục đích). Savila: hệ riêng từng tháp, +u là đầu ngoài có đồng hồ; đế 13,6 m, tầng căn 3,6 m, sàn mái 42,4 m, đỉnh mũ cột 51,6 m (ước theo tỷ lệ sa bàn). Sarene: `KHE` là khe vườn đọc từ mặt bằng tầng 5; đế 12,7 m, tầng 4 cao 7,4 m, tầng căn 3,5 m, đỉnh vương miện khoảng 100,7 m (đọc từ mặt cắt).

## 2.192.0 Bộ lớp vật liệu riêng của cụm
`python3 lop_blender.py ra.webp [lớp,...]` nướng 18 lớp (đá, bông gió, lam, gạch, cửa kính, sáu cụm lá, tàu cọ, hàng rào, gạch hồ) rồi chép thành `al-lop.webp`. Kiểu vật liệu: 11 lặp theo mét (`LOP_MET`), 12 ô kính theo uv, 13 lá cây, 14 nước có gạch; phần lẻ là số lớp, ví dụ 11.02. `tam` tự gán uv cho cửa và tách lan can kính sang phần `...k` trong suốt. Dựng: `python3 altus.py alto,q3 <thư mục>`.

## 2.193.0 Sân bay Long Thành (`san_bay.py`)
- `python3 lop_blender.py lt-lop.webp sb` nướng 16 lớp; `python3 san_bay.py het <thư mục>` xuất `lt-nen`, `lt-t1`…`lt-t4`, `lt-tay`, `lt-dong`, `lt-nam`, `lt-bac`.
- Hệ riêng u, v: u dọc đường băng số 1 về đông bắc, v về tây bắc, gốc giữa đường băng 1. T2 lặp T1, T3 và T4 xoay 180° qua trục v = −1308.
- Kiểu vật liệu 15: vách kính lặp theo mét. Phần `nen=1` vẽ theo thứ tự thêm vào, không cần ảnh nền.
- Đo: đường băng 1, nhà ga T1 theo ảnh vệ tinh. Theo tổng mặt bằng ACV: các đường băng còn lại, đường lăn, vị trí nhà ga, phân khu. Minh hoạ: T2–T4, nhà phụ trợ, máy bay, cây.

## 2.194.0 Waterpoint
`waterpoint.py`: chín cụm `wp-*`. `nha_vuon` dựng biệt thự từ đa giác nền bất kỳ (mái dốc hoặc mái bằng có tầng lùi), `mai_doc` chia mái theo chữ nhật có hàng ngói, `san_vuon` hàng rào và cỏ, `pho_rn` nhà phố, `day_mh`, `biet_mh` cho phân khu minh hoạ. Dữ liệu `scripts/mat-bang/waterpoint/waterpoint.json`; `khop.json` là phép đổi điểm trên mặt bằng The Aqua (ảnh 8.000 px) sang hệ sa bàn. Các tệp trong `buoc/` là bước đọc mặt bằng, cần bản vẽ gốc (không để trong kho).

## 2.196.0 Grand Marina Saigon
`grand_marina.py` (gọi từ `old_money.py gm|mct`). `mai(x,y,z)` đổi điểm thấy trên ảnh Esri z19 ở cao độ z ra chân nhà: đông 0,212 z, nam 0,2785 z. `canh_go` là nẹp kim loại kiểu cành cây, `o_luoi` khung lưới có ban công lõm, `sanh` tầng trệt. Marina Central: đế 25 m, tầng 6–35 cao 4,0 m, tầng 36–44 cao 4,39 m, tầng 45–55 cao 4,67 m (ước theo tổng 240 m và ảnh). Nhịp nẹp, cao độ từng dải là ước tính.

## 2.197.0 Sala đã có cư dân
`sala_cu.py`: `sadora` (gọi từ `sala_moi.sarene`, nướng nền bằng `bo_song.py sarene`), `sala_dong`, `cau_lac_bo`, `pho` (nhà phố dùng chung, gọi từ `thu_thiem.py salad|salat`). `ng(p,z)` đổi điểm trên mái ra chân (đông 0,02 z, bắc 0,11 z). Chiều cao tháp Thisofic theo số công bố 112–119 m, dùng 112 m. Ước tính: mặt đứng Sarina, nhà câu lạc bộ; thứ tự tháp Sadora 25 và 22 tầng suy từ độ dài mặt bắc thấy trên ảnh.

## 2.198.0 One Central, cầu Thủ Thiêm 3
`one_central.py` (gọi từ `old_money.py one`): cao độ đo trên mặt cắt có ghi tầng, lấy tháp Tây 235 m làm mốc tỷ lệ. Sa bàn riêng dùng chung `om-one.bin` qua khoá `dat` trong `data/mo-hinh-vung.json` (x Đông, y Bắc của sa bàn riêng).
`cau_tt3.py` (gọi từ `bo_song.py tt3`): đổi tuyến ở `TIM`; đổi xong phải dựng lại `dong,kh` để bỏ cây trong hành lang. Cao độ, tháp, nhánh lên là ước tính.

## 2.199.0 Vinhomes Central Park
`central_park.py l81,vcp`: Landmark 81 khai theo ống ở `DINH` (tên ô a1 đến f6, cao độ đỉnh); đổi một ống chỉ cần sửa số ở đó. 17 tòa còn lại ở `TOA` (cao, tầng, góc mái đo trên ảnh Esri, đã trừ độ lệch 0,145 m mỗi mét cao). Hai cụm `vcp-l81` (luôn vẽ) và `vcp-toa`.

## 2.200.0 Green Paradise
`green_paradise.py het`: cụm `gp-nen`, `gp-vn` (nền ảnh, `gp-vn` thêm đường nét), `gp-cau`, `gp-hat`, `gp-108`, `gp-n0`…`gp-n6` (nhà Vịnh Ngọc). Màu từng mẫu ở `KIEU`. Phép chiếu, lớp mặt nước và đường ở `scripts/mat-bang/green-paradise/`; `buoc/` là các bước tính (chạy trong thư mục tạm: `dv.py`, `chieu.py`, `son.py`, `capnhat.py`). `cum.json` ghi tâm, bán kính cụm, phải khớp `tamLo` trong `data/mo-hinh-vung.json`.

## 2.202.0 Green Paradise đợt 2
`green_paradise_2.py` (được `green_paradise.py` nạp): nền `gp-vw`, `gp-vt`, `gp-tt`, `gp-dao`, `gp-mui` (ảnh + đường nét); `gp-t0`…`t5` nhà Vịnh Tiên (`KT` là màu từng mẫu, `loMau: haven-bay`); `gp-m0`…`m17` khối nhà minh họa; `gp-vui`, `gp-golf`, `gp-kst`, `gp-ttam`, `gp-vmec`, `gp-qtl`, `gp-ritz`, `gp-ic`. Mốc đọc trên bản A0 ở `moc-a0.json`, lớp nền ở `lop-*.npz`, dãy nhà minh họa ở `nha-minh-hoa.json`. Thứ tự tính trong `buoc/`: loA, loD, ocr, ocr2, ma, chot (lô có mã); lop2, lop3, lop4 (lớp nền); nha, moc, cau, son2, son.

## 2.203.0 The Metropole, The River, Suro
`metropole.py meta|metb`: Galleria, Crest, Mett, Hallmark; The Opera, OpusK. Chân nhà vẫn lấy từ `GA`, `OPE` trong `thu_thiem.py`. `OB` là mặt bằng tháp Opera (trục x từ đầu sông, trục y từ mặt ngoài vào sân, đơn vị điểm ảnh bản vẽ), `OL` là ban công tam giác từng căn. `ZCR, ZMT, ZHM` là chiều cao Crest, Mett, Hallmark.
`suro_river.py suro|river`: đường bao từng nhóm tầng Suro đọc từ `tang/suro.json`. Không đổi chiều cao tầng (3,35 và 3,45 m) vì chọn căn dùng chung. Hàm `vt` đổi điểm ảnh vệ tinh Esri ra hệ sa bàn.

## 2.204.0 Old Money dựng lại
`old_money_moi.py` (gọi từ `old_money.py gr|marq|sunw|gmh|lli|lle`): chân nhà lấy từ các hàm `aqua, sb, gmh_, li_, lg_` của `old_money.py`, tệp này chỉ dựng mặt đứng, mái, đế, sân. `vs(khung, W, nghiêng, z)` đổi điểm ảnh vệ tinh ra chân nhà. `nan_dinh` là màn nan quanh mái, `dai_` là gờ ngang quanh thân, `nhip` thêm ô lồi cho tháp Lincoln. Mặt đứng Lux 6 và các mặt không có ảnh là ước tính.

## 2.205.0 Khu Sala bổ sung
`sala_them.py` (gọi từ `thu_thiem.py vas|sunave|salat|salad`): `NPM` là 20 dãy nhà phố trong hệ `uv` (xoay 24,5 độ quanh điểm ảnh 1400,1400 của ảnh ghép; u dọc phố), thêm ba dãy gãy góc trong `nha_pho_moi`. `DAI` là hai dãy xây thô: `bac` các khe lõm, `dong` các khối vát đầu đông, `de` khối thấp. `vas` trường Việt Úc, `the_thao`, `vuon_clb`, `biet_thu_bang`. `sun_ave` tám tháp The Sun Avenue, mái lệch nam 0,13 mỗi mét cao. Ước tính: số tầng, chiều cao hai dãy xây thô và trường.

## 2.206.0 Bến du thuyền Sala
`sala_ben.py` (gọi từ `thu_thiem.py ben`, cụm `tt-ben`): `W(x,y)` đổi điểm ảnh phối cảnh nhìn thẳng (`sala-dai-quang-minh/01`, 1942 x 1293) ra tọa độ thật bằng phép khớp affine, sai số khoảng 6 m; dùng lại được cho các khối còn lại của Sala. `nhan4` ép lô nhà vào đúng bốn góc lô trên ảnh vệ tinh. Chiều cao ước tính: tháp cong 96 m, dãy căn hộ 42,4 m, nhà vỏ sò 22 m, tháp mũi bến 35 m.

## 2.207.0 Bắc Sala, bệnh viện, dọc Mai Chí Thọ
`sala_bac.py` (gọi từ `thu_thiem.py sbac|svien|smct`): lớp `Lo(A,B)` ép bốn góc lô trên phối cảnh nhìn thẳng (1942 x 1293) vào bốn góc lô trên ảnh vệ tinh ghép 0,5 m (gốc mercator 11880250, 1207450). `lo_bac` giữ bảy lô Bắc Sala, `mct` ba khối đế. Chiều cao giải từ góc máy phối cảnh đêm rồi nhân khoảng 0,72, suy từ Savila. Ước tính: tháp đôi 130 m, các lô cao tầng 84 đến 96 m, tháp bệnh viện 66 m, khối đế 24,7 m.

## 2.208.0 Sala theo sa bàn thật
`sala_moi.sarene(doi)`: `doi=True` dựng lô cạnh Sarene (`thu_thiem.py sarene2`), `_guong` đối xứng qua tim đường, `_thap_cong` uốn tháp bắc. Mặt đứng Sarene dùng chung: `sK`, `sk`, `sC` khung xanh đen, `sG` vách be. `sala_bac.py`: bỏ lô F cũ, kiểu `N` kính khung xanh đen, kiểu `Y` tháp bệnh viện. Ước tính: số tầng lô cạnh Sarene lấy bằng Sarene, độ dịch trục 4,8 m để vừa ranh lô.
