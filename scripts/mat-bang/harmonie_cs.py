"""Chinh sach The Harmonie theo CSBH cua Ruby (ap dung tu 14/03/2026), lich thanh toan 9 ky va ban thong tin san pham thap A1, A4 (8 ky)."""
import json,os
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/the-harmonie-sa-ban/chinh-sach.json')
KY=60      # ngay ky HDMB tinh tu ngay coc: ban dat coc dot dau ghi 19/04 -> 20/06/2026
K9=[('2026-07-05',.04),('2026-10-05',.04),('2027-01-05',.04),('2027-04-05',.03),('2027-07-05',.03),('2027-10-05',.03),('2028-01-05',.03),('2028-04-05',.03),('2028-07-05',.03)]
K8=[('2026-10-05',.04),('2027-01-05',.04),('2027-04-05',.04),('2027-07-05',.04),('2027-10-05',.04),('2028-01-05',.04),('2028-04-05',.03),('2028-07-05',.03)]
def lich(k,nh):
    assert abs(sum(p for _,p in k)-.3)<1e-9
    d=[{'loai':'coc'},{'loai':'dot','pt':.05,'ngay':4,'truCoc':True,'tenDot':'Đủ 5%','ghi':'trong 3 ngày, đã gồm tiền cọc'},{'loai':'dot','pt':.15,'ngay':KY,'tenDot':'Ký HĐMB, đủ 20%'},{'loai':'hdmb','sau':KY-3,'ghi':'ngày ký theo bản đặt cọc'}]
    d+=[{'loai':'nganHang','pt':p,'ngayCo':t,'ngay':KY,'ghi':'giải ngân theo kỳ'} if nh else {'loai':'dot','pt':p,'ngayCo':t,'ngay':KY} for t,p in k]
    if nh: d+=[{'loai':'nganHang','pt':.4,'theo':'banGiao','ghi':'khi nhận nhà'}]
    return d+[{'loai':'banGiao','pt':.05 if nh else .45,'vatThem':.05},{'loai':'gcn','pt':.05,'chuaVat':True}]
P=[]; T={}
for k,ds,ten in(('9',K9,'9 kỳ'),('8',K8,'8 kỳ')):
    T['tt'+k]=lich(ds,0); T['nh'+k]=lich(ds,1)
    P+=[{'id':'tt'+k,'ten':'Theo tiến độ','phu':f'20% khi ký, 30% chia {ten} mỗi 3 tháng, 45% khi nhận nhà','ck':[],'tienDo':'tt'+k,'tom':f'20% khi ký · 30% chia {ten} · 45% ngày 05/10/2028 · 5% khi có sổ'},
        {'id':'nh'+k,'ten':'Vay ngân hàng 70%','phu':'Tự có 30%, lãi suất 0% và chưa trả gốc đến 05/10/2028','ck':[],'tienDo':'nh'+k,'tom':'20% khi ký · ngân hàng giải ngân 70% · 5% khi nhận nhà · 5% khi có sổ'}]
C={'ten':'The Harmonie','ma':'Chính sách bán hàng áp dụng từ 14/03/2026','tu':'2026-03-14','tieuDe':'THE HARMONIE','banTinh':'/assets/tools/the-harmonie-bang-tinh/',
 'nguon':'Chính sách bán hàng dự án Khu căn hộ Phú Hưng (Harmonie) của Công ty TNHH Đầu tư Kinh doanh Ruby, áp dụng từ 14/03/2026 đến khi có chính sách mới. VAT trong phiếu lấy đủ 10%; hợp đồng thấp hơn vì tiền sử dụng đất không chịu VAT. Phiếu giả định ký hợp đồng sau ngày cọc 60 ngày, các kỳ đã qua dồn vào ngày ký. Cách ngân hàng chia 70% theo kỳ là minh họa.',
 'ghiGia':'Nhập tổng giá đã gồm VAT và phí bảo trì. Chủ đầu tư chưa công bố bảng giá từng căn.','vatKpbt':1.12,'vat':.1,'kpbt':.02,'coc':{'*':50000000},'hdmbSau':1,'nhanNha':'2028-10-05','banGiao':'2028-10-05','htls':{'tyLeVay':.7,'thang':36,'den':'2028-10-05','nhieuLan':True},
 'uuDai':['Các kỳ đã qua ngày được dồn vào ngày ký hợp đồng. Phiếu giả định ký sau ngày cọc 60 ngày; ngày thật ghi trong bản đặt cọc.',
  'Vay ngân hàng: tối đa 70%, lãi suất 0% và chưa trả gốc từ khi ký hợp đồng đến 05/10/2028. Chỉ dành cho khách mua trực tiếp chủ đầu tư. Cách chia 70% theo từng kỳ trong phiếu là minh họa.',
  'Không vay: có chiết khấu riêng, trừ khi nhận nhà. Văn bản không ghi mức, cần hỏi lại.',
  'Miễn phí quản lý 24 tháng, từ 05/10/2028 đến 04/10/2030, khi đóng tiền và nhận nhà đúng hạn.',
  'Chiết khấu trong chính sách tính trên giá chưa gồm tiền sử dụng đất, nên số thật thấp hơn một chút so với phiếu.'],
 'tuyChon':[{'ten':'Tri ân','muc':[['Không thuộc diện',0],['Đã mua nhà Phú Mỹ Hưng · 1%',.01],['Thường trú hoặc chủ doanh nghiệp tại Bình Dương · 1%',.01]]},{'ten':'Mua nguyên tầng','muc':[['Không',0],['Từ 1 sàn ở nhóm tầng cao · 1%',.01]]}],'pttt':P,'tienDo':T}
s=json.dumps({'capNhat':'2026-12-30','khu':{'h':C}},ensure_ascii=False,indent=1); open(O,'w').write(s)
