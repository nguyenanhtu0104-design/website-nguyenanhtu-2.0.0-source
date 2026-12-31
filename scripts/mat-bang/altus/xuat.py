"""Xuat du lieu sa ban Altus City tu altus.json: du-an.json, the-alto-can.json (191 lo dot uu tien), cong-trinh.json, anh so do phan lo, layout.
Cach dung: python3 xuat.py <o.json> <anh ban phan lo 8889 px> <thu muc co gh.png, pgh.png>"""
import json,math,sys,os,numpy as np
from PIL import Image
from shapely.geometry import Polygon,LineString,MultiPoint
from shapely import affinity,ops
from so_hoa import *
VS='?v=2.193.0'; RA=os.path.join(H_,'../../../assets/tools/altus-city-sa-ban'); D=json.load(open(os.path.join(H_,'altus.json')))
os.makedirs(RA+'/tang',exist_ok=True); SAN=dict(GH=(2.6,1.6),PGH=(6.0,.9))
N=D['nha']; C=((min(q['x'] for q in N)+max(q['x'] for q in N))/2,(min(q['y'] for q in N)+max(q['y'] for q in N))/2)
ll=lambda x,y:[round(NEO[0]+(y-270)/mLat,7),round(NEO[1]+(x-480)/mLon,7)]
def hop(ds,c): return [[round(x-c[0],1),round(y-c[1],1),round(w,1),round(h,1),round(g,1),0,z] for x,y,w,h,g,z in ds]
# ---------- lo co ma
K=json.load(open(os.path.join(H_,'khop.json'))); rot=K['t'][2]
def odat(q):
    tr,sa=SAN[q['l']]; c,s=math.cos(math.radians(q['g'])),math.sin(math.radians(q['g'])); d=q['b']+tr+sa; u=(tr-sa)/2; X,Y=q['x']+c*u,q['y']+s*u; return [(X+c*a*d/2-s*b*q['a']/2,Y+s*a*d/2+c*b*q['a']/2) for a,b in((1,1),(1,-1),(-1,-1),(-1,1))]
ma=[q for q in N if q['ma']]; P={q['ma']:odat(q) for q in ma}; al=np.array([p for v in P.values() for p in v]); c_,s_=math.cos(rot),math.sin(rot); R_=lambda x,y:((x-C[0])*c_+(y-C[1])*s_,-(x-C[0])*s_+(y-C[1])*c_)   # ve truc ban ve
Q=np.array([R_(*p) for p in al]); x0,y0=Q.min(0)-14; x1,y1=Q.max(0)+14; ppm=4.4; W,H=round((x1-x0)*ppm),round((y1-y0)*ppm)
def px(x,y): u,v=R_(x,y); return (u-x0)*ppm,(y1-v)*ppm
im=Image.open(sys.argv[2]).convert('RGB'); k=im.width/8000.1       # ban ve -> anh: nguoc cua lo()
A,B,Cc=[px(*lo(*p)) for p in((0,0),(8000.1,0),(0,8000.1))]; M=np.array([[(B[0]-A[0])/im.width,(Cc[0]-A[0])/im.width,A[0]],[(B[1]-A[1])/im.width,(Cc[1]-A[1])/im.width,A[1]],[0,0,1]]); I=np.linalg.inv(M); a=im.transform((W,H),Image.AFFINE,tuple(I[:2].ravel()),Image.BICUBIC); a.save(RA+'/tang/the-alto-lo.webp',quality=38,method=6)
can={}
def ghi(q):
    m=q['ma']; g=q['g']%360; d,n=m.split('-'); so=int(n[:2])
    if d=='A6': return 'Dãy sát Quốc lộ 51, có dải cây phía sau; mặt tiền nhìn ra đường 12 m'
    if d=='B5': return 'Dãy ngoài cùng phía cao tốc, mặt tiền nhìn ra dải rừng và đường dạo'
    if so<=11: return 'Dãy ngang phía bắc, gần Forum Garden'
    if so>=63: return 'Dãy ngang phía nam, gần vòng xoay Altus Boulevard'
    return 'Dãy trong, lưng cách dãy B5 một khoảng cây xanh; mặt tiền nhìn ra đường 7 m'
# nha chua co ma: chi loai nha va dau dat, de cham vao la biet mau nha
SAN2=dict(SAN,RH=(.3,.3),TV=(2.6,1.2),OV=(1.6,1.4))
def khac_(q): SAN.update(SAN2); return [q['l'],*[round(t) for v in odat(q) for t in px(*v)]]
HU=lambda g:['Đông','Đông Bắc','Bắc','Tây Bắc','Tây','Tây Nam','Nam','Đông Nam'][round((g%360)/45)%8]
for q in ma:
    t,n=q['ma'].split('-'); p=[px(*v) for v in P[q['ma']]]; X=(sum(v[0] for v in p)/4,sum(v[1] for v in p)/4); f=6 if q['l']=='PGH' else 0
    can.setdefault(t,{})[n]={'m':q['l'],'t':q['l'],'x':round(X[0]/W*100,2),'y':round(X[1]/H*100,2),'p':[[round(u),round(v)] for u,v in p],'dat':123 if q['l']=='PGH' else 102,'dh':1,'xd':229,'ghi':ghi(q),'huong':HU(q['g'])}
U_=ops.unary_union([Polygon([px(*v) for v in p]).buffer(46) for p in P.values()]).buffer(120).buffer(-120); U_=U_ if U_.geom_type=='Polygon' else U_.convex_hull
cx,cy=(x0+x1)/2,(y0+y1)/2; e,n=cx*c_-cy*s_,cx*s_+cy*c_
for t in('gh','pgh'): i=Image.open(f'{sys.argv[3]}/{t}.png').convert('RGB'); i.resize((1600,round(i.height*1600/i.width)),Image.LANCZOS).save(f'{RA}/tang/{t}.webp',quality=82,method=6)
json.dump({'da':'the-alto','tongCan':len(ma),'toa':['A6','B3','B5'],'tenToa':{},'loai':{'GH':'Garden Home','PGH':'Premium Garden Home'},'cao':{'1':.12},'lo':True,'mai':14.6,'coChu':1.6,'maMau':'{toa}-{so}',
 'mau':{'GH':{'anh':'tang/gh.webp'+VS,'ten':'Garden Home 6 × 17 m','phong':'3 phòng ngủ, 3 phòng tắm, 1 WC khách'},'PGH':{'anh':'tang/pgh.webp'+VS,'ten':'Premium Garden Home 6 × 20,5 m','phong':'3 phòng ngủ, 3 phòng tắm, 1 WC khách, sân trong tầng 2'}},
 'banTinh':'/assets/tools/altus-city-bang-tinh/','nguon':'Đợt ưu tiên gồm 127 Garden Home và 64 Premium Garden Home, mã lô theo bản phân lô 27/12/2026. Diện tích là căn điển hình, căn góc có thể khác.',
 'moSan':1,'tamNhan':430,'loaiKhac':{'GH':['Garden Home','Mặt bằng mẫu Garden Home 6 × 17 m: đất 102 m², sàn 229 m². Căn này nằm ngoài đợt ưu tiên, mã lô chưa công bố.'],'RH':['Retail Home','Nhà phố kinh doanh bốn tầng. Diện tích, mặt bằng và mã lô chưa công bố.'],'TV':['Twin Villa','Biệt thự song lập ba tầng. Diện tích, mặt bằng và mã lô chưa công bố.'],'OV':['Oasis Villa','Biệt thự đơn lập quanh Zen Garden. Diện tích, mặt bằng và mã lô chưa công bố.']},
 'nhom':[{'id':'lo','ten':'Sơ đồ phân lô','tang':[1],'anh':'tang/the-alto-lo.webp'+VS,'rong':W,'cao':H,'khung':[round(e,2),round(n,2),round(x1-x0,2),round(y1-y0,2),round(rot,5)],'vien':{'khu':[[round(u),round(v)] for u,v in list(U_.simplify(4).exterior.coords)[:-1]]},'can':can,'khac':[khac_(q) for q in N if not q['ma']]}]},open(RA+'/the-alto-can.json','w'),ensure_ascii=False,separators=(',',':'))
print('lo',len(ma),W,H,os.path.getsize(RA+'/tang/the-alto-lo.webp')//1024,'KB')
# ---------- du an
CAO=dict(GH=12.4,PGH=12.4,RH=15.4,TV=12.4,OV=14.4)
def quan(ks):
    o=[]
    for d in D['day']:
        if d['k']!=ks: continue
        A,B=d['A'],d['B']; L=math.dist(A,B); g=math.degrees(math.atan2(B[1]-A[1],B[0]-A[0])); nx,ny=-(B[1]-A[1])/L,(B[0]-A[0])/L
        if nx<0:nx,ny=-nx,-ny
        for h in range(d['n']): l=0 if d['dung'] else 6.2+h*13.2; o.append(((A[0]+B[0])/2+nx*l,(A[1]+B[1])/2+ny*l,L,12,g,12.5))
    return o
def dgn(q,z): r=Polygon(q).buffer(0).minimum_rotated_rectangle; e=list(r.exterior.coords); w,h=math.dist(e[0],e[1]),math.dist(e[1],e[2]); c=r.centroid; return (c.x,c.y,w,h,math.degrees(math.atan2(e[1][1]-e[0][1],e[1][0]-e[0][0])),z)
def tuyen(q,z,sau=17): return [((a[0]+b[0])/2,(a[1]+b[1])/2,math.dist(a,b)+4,sau,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),z) for a,b in zip(q,q[1:])]
def da(id,ten,bai,cdt,tt,quyMo,ds,c,mau,goc,**k): return dict(mau=mau,nhan=ten.split(',')[0],id=id,ten=ten,bai=bai,cdt=cdt,loai='thap-tang',tang=3,tt=tt,quyMo=quyMo,ll=ll(*c),xoay=0,goc=goc,toa=[dict(ten='nha',nhan=ten,tang=3,mau=mau,hop=hop(ds,c))],**k)
tb=lambda ds:(sum(q[0] for q in ds)/len(ds),sum(q[1] for q in ds)/len(ds))
al=[(q['x'],q['y'],q['b'],q['a'],q['g'],CAO[q['l']]) for q in N]; Q3,Q2,Q1=quan('q3'),quan('q2')+[(x,y,10,10,75,12) for x,y in D['biet']],quan('q1')
GK='Vị trí nắn theo Quốc lộ 51, đường Lê Duẩn, cao tốc và phối cảnh tổng thể, sai lệch ước dưới 10 m. '
j={'vung':'Altus City','neo':list(NEO),'duAn':[
 da('the-alto','The Alto','the-alto','Quận Ba','Nhận đăng ký ưu tiên từ 09/01/2027','561 sản phẩm: Garden Home, Premium Garden Home, Retail Home, Twin Villa, Oasis Villa. 191 lô đợt ưu tiên chọn được theo mã',al,C,[.90,.88,.83],[640,.82,.35],canBoc='the-alto-can.json'+VS,lienKet=[dict(ten='Mặt bằng và layout',href='/assets/tools/altus-city-mat-bang/'),dict(ten='Bản tính dòng tiền',href='/assets/tools/altus-city-bang-tinh/')],ghiKhoi='Từng nhà đặt theo bản phân lô của chủ đầu tư, mặt đứng theo phối cảnh từng loại nhà. '+GK+'Vườn và cây minh hoạ.'),
 da('quan-ba','Quận Ba, ngoài The Alto','altus-city','Altus City','Chưa mở bán','Trường liên cấp 21.000 m², trung tâm dịch vụ 24/7 rộng 2 ha, nhà phố và cụm căn hộ phía bắc',Q3,(420,690),[.80,.55,.45],[620,.8,.35],ghiKhoi='Dựng minh hoạ theo phối cảnh tổng thể. '+GK),
 da('quan-hai','Quận Hai','altus-city','Altus City','Chưa mở bán','Nhà phố và biệt thự hai bên trục 1,6 km, Linear Park 44.000 m² dọc cao tốc, Breeze Garden 20.000 m²',Q2,tb(Q2),[.62,.66,.78],[1050,.82,.35],ghiKhoi='Dựng minh hoạ theo phối cảnh tổng thể. '+GK),
 da('quan-mot','Quận Một','altus-city','Altus City','Chưa mở bán','Trung tâm thương mại 5 ha, trường liên cấp 26.000 m², nhà phố và cụm căn hộ mặt đường Lê Duẩn',Q1,tb(Q1),[.86,.74,.50],[900,.82,.35],ghiKhoi='Dựng minh hoạ theo phối cảnh tổng thể. '+GK)]}
json.dump(j,open(RA+'/du-an.json','w'),ensure_ascii=False,separators=(',',':'))
# ---------- cong trinh, tien ich
ph=lambda x,y:pc(x*5354/2107,y*5354/2107); CT=[]
def ct(id,ten,phu,mo,p,cao,ds,goc): CT.append(dict(id=id,ten=ten,phu=phu,moTa=mo,tam=[round(p[0],1),round(540-p[1],1)],cao=cao,goc=goc,khoi=[[round(x,1),round(540-y,1),round(w,1),round(h,1),round(g,1),0,z,list(m),1] for x,y,w,h,g,z,m in ds]))
TR=(.86,.85,.80); XA=(.50,.66,.42); NU=(.35,.62,.72); KH=D['khoi']; bx=lambda ds,z,m=TR:[(*dgn(q,h)[:5],h,m) for q,h in zip(ds,z)]
A=lambda ds:Polygon([an(*p) for p in ds])
r=[dgn(A(q).exterior.coords,z) for q,z in(([(712,602),(960,528),(980,600),(735,668)],8.6),([(590,650),(640,630),(690,792),(640,805)],7.6))]; p=an(850,660)
ct('clubhouse-alto','Clubhouse The Alto','6.000 m² · dự kiến 2027','Khối nhà kính dài, mái phủ pin mặt trời, đặt giữa vườn. Có hồ tròn và hồ bơi dài 25 m, phòng tập, khu làm việc chung, rạp phim nhỏ, câu lạc bộ trẻ em.',p,8,[(*r[0],TR)],[190,.62,2.9])
p=an(1130,1480); ct('zen-garden','Zen Garden','8.000 m² · dự kiến 2027','Vườn giữa vòng biệt thự: hồ bơi, hồ cảnh có cầu dạo, chòi nghỉ và lối đi dưới tán cây.',p,1,[(p[0],p[1],140,45,-65,.6,XA)],[260,.66,.35])
p=an(1520,850); ct('forum-garden','Forum Garden','8.000 m² · dự kiến 2027','Bãi cỏ dài, thư viện mở dưới mái che, sân chơi và lối dạo nối thẳng ra sân sau của dãy nhà cạnh vườn.',p,1,[(p[0],p[1],170,38,-65,.6,XA)],[270,.66,-.5])
p=an(1330,1000); ct('altus-boulevard','Altus Boulevard','Phố đi bộ, xe đạp và cà phê','Đại lộ chính của The Alto. Phía dãy Retail Home có làn xe đạp, quảng trường cây xanh và chỗ ngồi ngoài trời.',p,1,[(p[0],p[1],250,8,-63,.3,(.6,.75,.82))],[240,.5,-.55])
p=an(2050,560); ct('duong-dao','Đường dạo bộ trong rừng','1,2 km dọc phía cao tốc','Lối đi trong dải cây giữ lại, nằm giữa dãy nhà ngoài cùng và cao tốc Biên Hòa – Vũng Tàu.',p,1,[(p[0],p[1],240,3,-70,.4,(.7,.55,.4))],[330,.7,.35])
p=np.mean([q for k in KH['k12b'] for q in k],0); ct('truong-bac','Trường liên cấp phía bắc','21.000 m² · cách The Alto khoảng 100 m','Ba dãy lớp học nối nhau bằng hành lang, sân bóng có đường chạy, sân bóng rổ và khối mầm non khung nâu, nằm ngay phía bắc The Alto. Đơn vị vận hành chưa công bố.',p,14,bx(KH['k12b'],(14,14,12,6,6)),[230,.6,3.0])
p=np.mean([q for k in KH['tt'] for q in k],0); ct('trung-tam-247','Trung tâm dịch vụ 24/7','2 ha · dự kiến 2028','Khách sạn thương gia ở giữa, có sảnh kính, sân trong và hồ nước trên cao đổ xuống quảng trường. Quanh đó là ngân hàng, mua sắm, chăm sóc sức khỏe, không gian làm việc và dãy phố tám căn.',p,15,bx(KH['tt'],(14,15,15,15,9,7,15,15,12)),[200,.68,3.5])
p=ph(752,850); ct('light-garden','Light Garden','Vườn cạnh trung tâm 24/7','Vườn công cộng giữa các dãy nhà phía nam The Alto.',p,1,[(p[0],p[1],60,30,-75,.5,XA)],[300,.7,.35])
p=ph(1220,775); ct('linear-park','Linear Park','44.000 m² · dọc cao tốc','Dải công viên rừng dài phía đông khu đô thị, thuộc lá chắn xanh 25 ha.',p,1,[(p[0],p[1],420,60,-72,.5,XA)],[620,.75,.35])
p=np.mean(KH['club2'][0],0); ct('clubhouse-quan-hai','Clubhouse Quận Hai','3.000 m²','Clubhouse cạnh Linear Park.',p,6,bx(KH['club2'],(6,)),[260,.7,.35])
p=ph(1529,893); ct('breeze-garden','Breeze Garden','20.000 m²','Công viên giữa các dãy nhà phía nam Quận Hai.',p,1,[(p[0],p[1],120,70,-60,.5,XA)],[380,.75,.35])
p=ph(1653,890); ct('y-te','Cơ sở y tế','Phía nam Quận Hai','Vị trí theo phối cảnh tổng thể.',p,10,[(p[0],p[1],24,14,-70,10,TR)],[300,.7,.35])
p=np.mean(KH['mall'][0],0); ct('mega-mall','Siêu trung tâm thương mại','5 ha · dự kiến 2030','Trung tâm thương mại cấp vùng nằm giữa Quốc lộ 51 và đường Lê Duẩn, có sân thể thao và đường chạy trên mái.',p,20,bx(KH['mall']+KH['pod'],(18,21,19,21,23)),[430,.68,.35])
p=np.mean([q for k in KH['k12n'] for q in k],0); ct('truong-nam','Trường liên cấp phía nam','26.000 m²','Trường nhiều cấp học cạnh trung tâm thương mại. Đơn vị vận hành chưa công bố.',p,15,bx(KH['k12n'],(14,14,16)),[330,.7,.35])
p=np.mean(KH['club1'][0],0); ct('mam-non','Trường mầm non','9.000 m²','Trường mầm non giữa khu nhà phố và cụm căn hộ.',p,7,bx(KH['club1'][:2],(7,5)),[240,.7,.35])
p=np.mean(KH['club1'][2],0); ct('clubhouse-quan-mot','Clubhouse Quận Một','1.000 m²','Clubhouse cạnh cụm căn hộ.',p,6,bx(KH['club1'][2:],(6,)),[240,.7,.35])
for id,ten,k,c,mo in(('can-ho-bac','Cụm căn hộ phía bắc','bac','q3','Cụm căn hộ cao tầng ở rìa bắc khu đô thị.'),('can-ho-nam','Cụm căn hộ Lê Duẩn','nam','q1','Cụm căn hộ cao tầng mặt đường Lê Duẩn, quanh hồ bơi trung tâm.')):
    s=[t for q in D['chung'][k] for t in tuyen(q,36)]; p=tb(s); ct(id,ten,'Cao tầng · từ 2031',mo+' Khối và số tầng minh hoạ.',p,36,[(*t,(.88,.87,.84)) for t in s],[420,.6,.35])
# ---------- san bay Long Thanh khi hoan chinh (mo hinh: scripts/mo-hinh/san_bay.py)
import math as _m
SO,SG=(10727.161956155327,-2560.674894947493),_m.radians(36.06719071136701); sb=lambda u,v:(SO[0]+u*_m.cos(SG)-v*_m.sin(SG),SO[1]+u*_m.sin(SG)+v*_m.cos(SG)); GOC=_m.degrees(SG); QH='Vị trí theo tổng mặt bằng của ACV, chưa có thiết kế riêng nên dựng theo mẫu nhà ga T1.'
def cs(id,ten,phu,mo,u,v,cao,w,h,goc,**k): p=sb(u,v); ct(id,ten,phu,mo,p,cao,[(p[0],p[1],w,h,GOC,min(cao,20),(.90,.92,.93))],goc); CT[-1].update(k,cum='sb')
YB=-SG      # may anh nhin vuong goc truc san bay, tu phia nam len
cs('san-bay-long-thanh','Sân bay Long Thành','Khi hoàn thành toàn bộ · 5.000 ha','Bốn đường cất hạ cánh, bốn nhà ga, công suất quy hoạch 100 triệu khách và 5 triệu tấn hàng mỗi năm. Nhà ga T1 cách The Alto khoảng 11 km đường chim bay. Giai đoạn 1 gồm nhà ga T1 và hai đường cất hạ cánh phía bắc; các phần còn lại dựng theo quy hoạch, chưa xây.',250,-1330,30,300,60,[9200,.92,YB],lienKet=['/cam-nang/khu-kinh-te-dac-biet-long-thanh/','Khu kinh tế đặc biệt Long Thành'])
cs('nha-ga-t1','Nhà ga T1','Giai đoạn 1 · hình hoa sen','Mái năm lớp cánh sen, ô kính hình giọt nước ở giữa, ba nhánh đón máy bay. Sàn khoảng 376.000 m², công suất 25 triệu khách mỗi năm. Hình mái đo trên ảnh vệ tinh, mặt đứng theo phối cảnh công bố.',-779,-930,45,480,220,[1050,.62,YB+.35])
cs('dai-kiem-soat','Đài kiểm soát không lưu','Hình búp sen · cao 123 m','Thân tháp thuôn, phần đỉnh nở hình búp sen, trên cùng là quả cầu ra đa.',130,-1015,123,24,24,[520,.32,YB-.6])
cs('duong-bang-1-2','Đường cất hạ cánh số 1 và số 2','Phía bắc · dài 4 km','Hai đường song song cách nhau khoảng 400 m, thuộc giai đoạn 1.',300,200,1,900,40,[3300,.62,YB])
cs('nha-ga-t2','Nhà ga T2','Quy hoạch',QH,1480,-930,45,480,220,[1050,.62,YB+.35]); cs('nha-ga-t3','Nhà ga T3','Quy hoạch',QH,-779,-1686,45,480,220,[1050,.62,YB+3.14]); cs('nha-ga-t4','Nhà ga T4','Quy hoạch',QH,1480,-1686,45,480,220,[1050,.62,YB+3.14])
cs('duong-bang-3-4','Đường cất hạ cánh số 3 và số 4','Phía nam · quy hoạch','Hai đường song song ở phía nam, vị trí theo tổng mặt bằng của ACV.',960,-2820,1,900,40,[3300,.62,YB+3.14])
cs('hang-hoa-tay','Ga hàng hóa và hậu cần','Phía tây sân bay','Nhà ga hàng hóa, kho giao nhận và khu dịch vụ. Khối nhà minh hoạ theo phân khu chức năng.',-3080,-740,18,600,560,[1500,.68,YB+.4])
cs('bao-tri-dong','Khu bảo trì máy bay','Phía đông sân bay','Hangar bảo trì, suất ăn, cứu hỏa và kỹ thuật mặt đất. Khối nhà minh hoạ.',4100,-740,30,1500,500,[1700,.68,YB-.3])
cs('hangar-nam','Hangar phía nam','Quy hoạch','Dãy hangar bảo trì cạnh đường băng số 4. Khối nhà minh hoạ.',150,-3740,32,2900,500,[2200,.68,YB+3.14])
cs('phu-tro-bac','Kho nhiên liệu và điện mặt trời','Dải phụ trợ phía bắc','Bố trí minh hoạ theo phân khu chức năng.',400,780,12,3000,120,[2400,.62,YB])
json.dump(dict(nguon='Vị trí theo phối cảnh tổng thể của chủ đầu tư, nắn lên ảnh vệ tinh. Khối và chiều cao minh hoạ.',congTrinh=CT),open(RA+'/cong-trinh.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(duAn='Altus City',neo=list(NEO),trangThai='nan-5-nut-giao',phuongPhap='Bản phân lô The Alto (27/12/2026) và phối cảnh tổng thể giải chung với 5 nút giao có thật trên ảnh vệ tinh: Quốc lộ 51 với Long Đức – Lộc An, cao tốc với Long Đức – Lộc An, và ba giao lộ phía nam khu đất. Tỷ lệ lấy từ bề ngang lô 6 m. Quốc lộ 51 và cao tốc trên bản vẽ trùng đường thật khoảng 3 m; dọc trục bắc nam sai lệch ước 5–7 m. Các quận khác đọc từ phối cảnh, sai lệch ước dưới 10 m.',ngay='2026-12-30'),open(RA+'/georef.json','w'),ensure_ascii=False,indent=1)
print('cong trinh',len(CT),[os.path.getsize(RA+'/'+f)//1024 for f in('du-an.json','the-alto-can.json','cong-trinh.json')])
