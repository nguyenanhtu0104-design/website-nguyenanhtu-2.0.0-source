"""Thap doi Trung tam hanh chinh: khop anh ve tinh, mat dung theo anh chup hien trang."""
from nha import *
import sys
M=MoHinh((-178,W(890))); vl=M.vl; caycoi(M); rng=np.random.default_rng(3); XO=-56.9
KEM=vl('kem','#cdb489'); KEMN=vl('kemNhat','#dccaa6'); KINH=vl('kinh','#1f5f86',8); KD=vl('kinhDam','#1a4562'); TOI=vl('toi','#22323d'); TRANG=vl('trang','#e9e6de'); SAN=vl('sanMai','#b9b2a2'); CO=vl('co','#5b7a3c',6); DA=vl('da','#b9b4a9',4); SHOP=vl('kinhDe','#33454e',8); HANG=vl('hang','#3f5a2a',6)
S=M.p('than'); T=truc(-180,898,XO); R=lambda u0,v0,u1,v1:Polygon([T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)]); g=rad(XO)
# truc u doc mat tien (bac -> nam), v: + la phia dong bac
de=ops.unary_union([R(-75,-25,75,22),R(-108,18,108,70)]); H=4.0
L=o_kinh(M,'oDe',5.4,12,SHOP,KEM); L.hop(-2.7,-.45,0,1.5,1.1,12,KEM); L.hop(0,-.2,5.4,5.4,.5,1.3,KEM); L.hop(0,-.25,10.6,5.4,.7,1.4,KEMN)
thap(M,de,0,1,12,lambda *a:'oDe',5.4,SAN,KEMN,vien_cao=1)
S.phang(R(-104,58,104,66),12.1,CO); 
for k in range(8): S.hop(*T(-92+k*26.3,46),12,5,5,1.6,TOI,g); S.hop(*T(-92+k*26.3,46),13.6,5.4,5.4,.3,KEMN,g)
o_kinh(M,'oK',3.5,H,KINH,KD)
T0,T=T,truc(-175,898.75,XO)                      # thap: mai do tren anh 139,5 x 38,3 m, tru do nghieng 0,33 m moi met cao
for s in(-1,1):
    p=R(*sorted((s*24.5,s*66)),-17,17) if 0 else Polygon([T(s*24.5,-17),T(s*66,-17),T(s*66,17),T(s*24.5,17)]); p=orient(p)
    thap(M,p,12,18,H,lambda *a:'oK',3.5,SAN,KD,vien_cao=.6)
    for v,sg in((-17,-1),(17,1)):            # cot kem doi tren hai mat dai
        for k in range(8): S.hop(*T(s*(29+k*4.7),v+sg*.55),10,1.25,1.5,81+(k%2)*1.2,KEM,g)
    for v in(-15,-5,5,15): S.hop(*T(s*66.4,v),12,.9,1.1,72,KD,g)
    thap(M,orient(Polygon([T(s*30,-12),T(s*61,-12),T(s*61,12),T(s*30,12)])),84,1,5.4,lambda *a:'oK',3.5,SAN)
    for k in range(6):
        for v in(-14.5,14.5): S.hop(*T(s*(29+k*7),v),84,1.3,1.3,9,KEM,g)
# khoi noi hai thap, sanh
cau=R(-25,-10,25,10); thap(M,cau,44,8,H,lambda i,k,n,f,F,a:'oK' if n>8 else None,3.5,SAN,KD,vien_cao=.6); S.phang(cau,44,KD,.6)
T_,T=T,T0
S.hop(*T(0,-24),0,34,9,15,TRANG,g); S.hop(*T(0,-28.8),0,25,1,11,SHOP,g); S.hop(*T(0,-31),11.4,38,15,1.5,TRANG,g,day=True)
for u in(-17,17): S.hop(*T(u,-37),0,1.6,1.6,11.4,TRANG,g)
# mai lon mau kem, hai dau vat
T=T_
m0=R(-67,-17.3,67,17.3); m1=R(-69.75,-19.15,69.75,19.15)
S.phang(m0,92.6,KEM,.55); a=np.array(orient(m0).exterior.coords); b=np.array(orient(m1).exterior.coords)
S.luoi([np.c_[a,np.full(5,92.6)],np.c_[b,np.full(5,95.4)],np.c_[b,np.full(5,97.2)]],KEM); S.phang(m1,97.2,KEMN)
S.phang(R(-8,-9,8,9),97.25,TOI,.6); S.phang(Point(T(46,2)).buffer(11,32).difference(Point(T(46,2)).buffer(10.4,32)),97.28,TRANG); 
for u in(-63.5,63.5): 
    for k in range(14): S.hop(*T(u+np.sign(u)*3,-17+k*2.6),97.2,4,.5,.5,TOI,g)
T=T0
# san truoc: bac cap, bon hoa, cot co
for k in range(8): S.hop(*T(0,-42-k*1.3),0,30,1.35,2.4-.3*k,DA,g)
for s in(-1,1):
    S.khoi(R(*((-60,-40,-20,-30) if s<0 else (20,-40,60,-30))),0,1.6,TRANG,HANG)
    for k in range(9): M.dat('buiCay',*T(s*(22+k*4.4),-35),1.6,k,1.8); 
    for k in range(5): M.dat('cay',*T(s*(26+k*8),-34),1.6,k,rng.uniform(4,5.5))
    hang_cay(M,[T(s*82,-24),T(s*82,14)],7,rng); hang_cay(M,[T(s*6,76),T(s*104,76)],8,rng,(6,8))
L=M.p('co_',nho=1); L.hop(0,0,0,.12,.12,14,TRANG); L.tu((0,0,11.4),(3.2,0,11.4),(3.2,0,13.6),(0,0,13.6),vl('coDo','#c5232b'))
for k in range(5): M.dat('co_',*T(-10+k*5,-49),0,g)
for k in range(30): M.dat('nguoi',*T(rng.uniform(-45,45),rng.uniform(-70,-54)),.05,k,1,int(rng.integers(1,9)))
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'hanh-chinh.bin')
