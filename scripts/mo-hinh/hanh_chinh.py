"""Thap doi Trung tam hanh chinh: vi tri do tren anh ve tinh (da tru do nghieng 0,33 m moi met cao),
ty le va mat dung theo bon anh chup thuc te Tu gui 29/12/2026."""
from nha import *
import sys
M=MoHinh((-178,W(890))); vl=M.vl; caycoi(M); rng=np.random.default_rng(3); XO=-56.9; g=rad(XO)
KEM=vl('kem','#cbb27f'); KEMN=vl('kemNhat','#ddcfa6'); KD_=vl('kemDam','#a48f64'); KINH=vl('kinh','#2675a8',8); KINH2=vl('kinh2','#2a7db0',8); KD=vl('khungKinh','#144a70'); TOI=vl('toi','#2a3338'); TR=vl('trang','#eceff0'); KE=vl('ke','#c3c9cc'); SAN=vl('sanMai','#b9b2a2'); CO=vl('co','#5b7a3c',6); DA=vl('da','#b9b4a9',4); DAX=vl('daXam','#8c8f8d'); SHOP=vl('kinhDe','#2d3f49',8); HANG=vl('hang','#4a6d2c',6); DO=vl('do','#c21f2a'); VANG=vl('vang','#f1c232')
S=M.p('than'); kh=lambda x,y:truc(x,y,XO)
T0=kh(-180,898); T=kh(-175,898.75); Rq=lambda T,u0,v0,u1,v1:orient(Polygon([T(min(u0,u1),min(v0,v1)),T(max(u0,u1),min(v0,v1)),T(max(u0,u1),max(v0,v1)),T(min(u0,u1),max(v0,v1))]))
# u doc mat tien (bac -> nam); v am la phia quang truong (tay nam)
ZD=13.5; ZK=82; ZM=86
# ---- de: tru kem ba song, kinh lui, dai o vuong duoi mai
de=ops.unary_union([Rq(T0,-75,-25,75,22),Rq(T0,-108,18,108,70)])
L=o_kinh(M,'oDe',5.0,ZD,SHOP,KEM); 
for x in(-2.5,-1.9,1.9): L.hop(x,-.3,0,.42,.9,ZD-3.2,KEM)
L.hop(0,-.35,ZD-3.3,5,1.0,.5,KEMN); L.tu((-2.5,-.3,ZD-2.8),(2.5,-.3,ZD-2.8),(2.5,-.3,ZD-.5),(-2.5,-.3,ZD-.5),KEM); L.hop(0,-.4,ZD-.55,5,1.1,.55,KEMN)
for x in(-1.2,1.2): L.tu((x-.65,-.33,ZD-2.4),(x+.65,-.33,ZD-2.4),(x+.65,-.33,ZD-1.1),(x-.65,-.33,ZD-1.1),KD_)
L.hop(0,-.2,5.2,3.8,.25,.5,KEMN)
thap(M,de,0,1,ZD,lambda *a:'oDe',5.0,SAN,KEMN,vien_cao=.9); S.phang(Rq(T0,-104,58,104,66),ZD+.1,CO)
for k in range(8): S.hop(*T0(-92+k*26.3,46),ZD,5,5,1.6,TOI,g); S.hop(*T0(-92+k*26.3,46),ZD+1.6,5.4,5.4,.3,KEMN,g)
# ---- hai thap kinh 48 x 34 m
n=17; H=(ZK-ZD)/n; nk=10
for ten,m in(('oK',KINH),('oK2',KINH2)):
    L=M.p(ten); L.tu((-1,0,0),(1,0,0),(1,0,H),(-1,0,H),m); L.hop(-1,-.03,0,.07,.08,H,KD); L.hop(0,-.03,0,2,.08,.1,KD); L.hop(0,-.03,H*.5,2,.06,.06,KD)
chon=lambda i,k,N,f,F,a:'oK2' if (f*5+k*3+i)%13==0 else 'oK'
for s in(-1,1):
    p=Rq(T,s*15.4,-17,s*63.5,17); ho_=Rq(T,s*60.5,-3.8,s*64,3.8); duoi=orient(p.difference(ho_))
    thap(M,duoi,ZD,nk,H,chon,2.0,SAN); thap(M,p,ZD+nk*H,n-nk,H,chon,2.0,SAN,KD,vien_cao=.5); S.phang(p.buffer(-.01),ZD+nk*H,KD,.6)
    for v in(-2.7,-.9,.9,2.7): S.hop(*T(s*62.2,v),ZD,2.2,.75,nk*H,KEM,g)       # khe loe tuong kem o dau hoi
    for v,sg in((-17,-1),(17,1)):                                               # nam cap cot kem, dinh cot la khoi kem do mai
        for k in range(5):
            u=s*(23.9+k*8.3)
            for e in(-.95,.95): S.hop(*T(u+e,v+sg*.75),ZD-1,.95,1.5,ZK-ZD+1.2,KEM,g)
            S.hop(*T(u,v+sg*.35),ZD,1.1,.7,ZK-ZD,KD_,g); S.hop(*T(u,v+sg*.1),ZK,3.0,2.8,ZM-ZK+.6,KEM,g)
    q=Rq(T,s*19.5,-12.5,s*59.5,12.5); S.vach(q,ZK,ZM+.5,TOI); [S.hop(*T(s*(20+k*3.3),v),ZK,.3,.3,ZM-ZK,KE,g) for k in range(12) for v in(-12.7,12.7)]
# ---- khoi noi tren cao
cau=Rq(T,-15.6,-13,15.6,13); m=6; hc=25/m; L=M.p('oC'); L.tu((-1,0,0),(1,0,0),(1,0,hc),(-1,0,hc),KINH); L.hop(-1,-.03,0,.07,.08,hc,KD); L.hop(0,-.03,0,2,.08,.1,KD)
thap(M,cau,50,m,hc,lambda i,k,N,f,F,a:'oC' if N>13 else None,2.0,SAN,KD,vien_cao=.9); S.phang(cau,50,KD,.55); S.vach(cau.buffer(.1),49.6,50.2,KD)
# ---- mai: day vat, go dung, lo thong o giua
lo=(-9,-8.5,9,8.5); vg=lambda a,b:np.array([T(-a,-b),T(a,-b),T(a,b),T(-a,b),T(-a,-b)]); hz=lambda P,z:np.c_[P,np.full(len(P),z)]
day_,ngoai=vg(61.8,15.6),vg(69.75,19.15); S.luoi([hz(day_,ZM),hz(ngoai,93.6),hz(ngoai,97.2)],KEMN,[1]*10+[1]*5)
lk=Rq(T,*lo); S.phang(Polygon(day_).difference(lk),ZM,KEMN,.72); S.phang(Polygon(ngoai).difference(lk),97.2,KEMN); S.vach(orient(lk,-1),ZM,97.2,KEM,.8); S.vach(lk.buffer(.5,join_style=2),97.2,98,KEMN)
for a in range(1,24):                                                           # khe gach op mat vat
    for sg in(-1,1):
        t=a/24*2-1; A,B=T(t*61.8,sg*15.63),T(t*69.75,sg*19.2); o=.05
        S.tu((A[0]-math.cos(g)*o,A[1]-math.sin(g)*o,ZM),(A[0]+math.cos(g)*o,A[1]+math.sin(g)*o,ZM),(B[0]+math.cos(g)*o,B[1]+math.sin(g)*o,93.6),(B[0]-math.cos(g)*o,B[1]-math.sin(g)*o,93.6),KD_)
for s in(-1,1):                                                                 # lam thong gio hai dau
    for k in range(13): S.hop(*T(s*64.6,-15+k*2.5),97.2,4.6,.7,.5,TOI,g)
    A=T(s*64.1,-9); B=T(s*64.1,9); C=T(s*67.4,9); D_=T(s*67.4,-9); S.tu((*A,ZM+2.05),(*B,ZM+2.05),(*C,ZM+5.2),(*D_,ZM+5.2),TOI) if s>0 else S.tu((*B,ZM+2.05),(*A,ZM+2.05),(*D_,ZM+5.2),(*C,ZM+5.2),TOI)
S.phang(Point(T(40,2)).buffer(11,32).difference(Point(T(40,2)).buffer(10.4,32)),97.25,TR)
# huy hieu: dia do vien vang, khong ve chi tiet
def dia(r,o,mat):
    c=np.array([*T(0,-19.2-o),95.2]); e=np.array([math.cos(g),math.sin(g),0]); P=[c+e*r*math.cos(t)+np.array([0,0,1])*r*math.sin(t) for t in np.linspace(0,TAU,25)[:-1]]; k=S.dinh([c,*P],mat); S.i+=[q for j in range(24) for q in(k,k+1+j,k+1+(j+1)%24)]
dia(2.3,.05,VANG); dia(1.95,.1,DO)
# ---- cong trang ke o, sanh kinh
T=T0; ZC=21.5
for s in(-1,1):
    S.hop(*T(s*17.6,-32),0,3.6,16,ZC,TR,g)
    for z in np.arange(1.4,ZC,1.4): S.hop(*T(s*17.6,-32),z,3.66,16.06,.07,KE,g)
    for v in np.arange(-39,-25,1.6): S.hop(*T(s*17.6,v),0,3.66,.07,ZC,KE,g)
    S.hop(*T(s*9,-25.6),2.4,9,1,8.4,SHOP,g); [S.hop(*T(s*(5+k*2.2),-26.2),2.4,.14,.2,8.4,TR,g) for k in range(5)]
S.hop(*T(0,-32),ZC-4.6,38.8,16,4.6,TR,g,day=True)
for z in np.arange(ZC-4.6,ZC+.1,1.15): S.hop(*T(0,-32),z-.03,38.86,16.06,.07,KE,g)
for u in np.arange(-19,19.1,1.9): S.hop(*T(u,-32),ZC-4.6,.07,16.06,4.62,KE,g)
S.hop(*T(0,-30),11.2,31,11,.9,TR,g,day=True); [S.hop(*T(u,-34.5),2.4,.9,.9,8.8,TR,g) for u in(-11,-4,4,11)]
# ---- be mat tien, bac cap, bon cay, duong doc, cot co
be=ops.unary_union([Rq(T,-60,-40.5,60,-25),Rq(T,-22,-44,22,-25)]); S.khoi(be,0,2.4,DAX,DA)
for k in range(8): S.hop(*T(0,-44.6-k*1.25),0,34,1.3,2.1-.27*k,DA,g)
for s in(-1,1):
    S.khoi(Rq(T,s*24,-39.5,s*59,-36),2.4,3.1,DAX,HANG); S.khoi(Rq(T,s*24,-31,s*72,-28),2.4,3.0,DAX,CO); S.khoi(Rq(T,s*18.5,-56,s*21,-44),0,2.6,DAX,HANG)
    for k in range(9): M.dat('buiCay',*T(s*(26+k*4),-37.8),3.1,k,1.6)
    for k in range(5): M.dat('cay2',*T(s*(27+k*8),-29.5),3,k,rng.uniform(4,5.2))
    hang_cay(M,[T(s*82,-24),T(s*82,14)],7,rng); hang_cay(M,[T(s*6,76),T(s*104,76)],8,rng,(6,8))
L=M.p('co_',nho=1); L.hop(0,0,0,.12,.12,14,TR); L.tu((0,0,11.4),(3.2,0,11.4),(3.2,0,13.6),(0,0,13.6),vl('coDo','#c5232b'))
for u in(-34,-28,-22,24,30,36): M.dat('co_',*T(u,-41.5),2.4,g)
for k in range(30): M.dat('nguoi',*T(rng.uniform(-45,45),rng.uniform(-70,-56)),.05,k,1,int(rng.integers(1,9)))
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'hanh-chinh.bin')
