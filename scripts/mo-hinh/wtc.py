"""WTC Tower va WTC EXPO: chan cong trinh theo anh ve tinh, mat dung theo phoi canh vong xoay A1."""
from nha import *
import sys
M=MoHinh((345,W(790))); vl=M.vl; caycoi(M); rng=np.random.default_rng(3); XO=53.1; g=rad(XO)
KINH=vl('kinh','#41616c',8); KN=vl('kinhNhat','#7f9ba1',8); KD=vl('gioKinh','#9fb0b1'); TRANG=vl('trang','#eef0ee'); XAM=vl('xam','#9da3a5'); TOI=vl('toi','#263238'); SAN=vl('sanMai','#c9cac6'); PV=vl('pinMT','#2b3440'); CO=vl('co','#5b7a3c',6); DA=vl('da','#b7b4ac',4); SHOP=vl('shop','#ffffff',5); HANG=vl('hang','#3f5a2a',6); KEM=vl('kem','#d9d4c6')
S=M.p('than'); T=truc(360.6,743.5,XO); P=lambda *q:orient(Polygon([T(*a) for a in q])); R=lambda u0,v0,u1,v1:P((u0,v0),(u1,v0),(u1,v1),(u0,v1))
# u + ve vong xoay A1 (dong bac), v + ve duong Hung Vuong (tay bac)
H=3.9; o_kinh(M,'oK',3,H,KINH,KD); o_kinh(M,'oKN',3,H,KN,KD)
L=o_kinh(M,'oS',4.2,7.6,KINH,XAM); L.hop(-2.1,-.3,0,.8,.8,7.6,TRANG)
# chan tung khoi do tren anh ve tinh 0,5 m, da tru do nghieng (0,09 m dong, -0,02 m nam moi met cao)
Q=lambda ps:orient(Polygon([(x,W(y)) for x,y in ps]))
de=Q([(298.5,758),(327,720),(349,695.8),(362,675),(386,681.5),(401,691.5),(404,709.5),(392.5,723),(385,733),(340,790)]); thap(M,de.buffer(-1.4,join_style=2),0,1,7.6,lambda *a:'oS',4.2,SAN)
S.vach(de,7.6,13.6,TRANG); S.phang(de,7.6,XAM,.6); S.phang(de,13.6,SAN); S.vach(de.buffer(-.4),13.6,14.8,TRANG)
for A,B,d,a in canh(de,9):
    for k in range(int(d/4.2)): t=2.1+k*4.2; S.hop(A[0]+math.cos(a)*t+math.sin(a)*.1,A[1]+math.sin(a)*t-math.cos(a)*.1,9.6,2.6,.25,1.5,TOI,a)
def song(p,z0,n,cot):                         # khoi kinh vien trang
    thap(M,p,z0,n,H,lambda i,k,nk,f,F,a:'oKN' if (f*7+k*3)%11==0 else 'oK',3,SAN,TRANG,vien_cao=1.8)
    for A,B,d,a in canh(p):
        nx,ny=math.sin(a),-math.cos(a)
        for t in cot(d): S.hop(A[0]+math.cos(a)*t+nx*.4,A[1]+math.sin(a)*t+ny*.4,z0,.9,1.1,n*H+1.4,TRANG,a)
giua=Q([(354.3,695.3),(366,681.9),(403,707.8),(377.2,739.8),(359.3,726.9)]); song(giua,17.5,12,lambda d:(0,d*.28,d))
S.vach(giua.buffer(-1,join_style=2),13.6,17.5,TOI,.8)
nam=Q([(337.5,775),(350.5,749),(364.5,754),(341,783.5)]); song(nam,13.6,2,lambda d:(0,d))
for k in range(9): S.hop(*T(2+k*0+(-34)+k*2.1,-9),13.6+2*H,1.2,9,.8,TRANG,g)
cao=Q([(336.8,717.5),(356.8,731.7),(332.7,766.7),(312.7,752.5)]); song(cao,13.6,28,lambda d:(0,d*.31,d*.36,d*.66,d*.71,d))
z=13.6+28*H; lo_=cao.buffer(-5,join_style=2); S.khoi(lo_,z,z+4.5,KD,XAM); c=cao.centroid
for A,B,d,a in canh(cao): S.hop((A[0]+B[0])/2,(A[1]+B[1])/2,z+5,d+.8,.8,.7,TRANG,a,day=True); [S.hop(A[0]+math.cos(a)*t,A[1]+math.sin(a)*t,z,.5,.5,5,TRANG,a) for t in np.linspace(0,d,max(3,round(d/6)))]   # khung thep tren mai
S.hop(c.x,c.y,z+4.5,.35,.35,13,TRANG)
# ---- san, cay
dat=de.buffer(6,join_style=2); S.phang(dat.difference(de),.1,DA); 
hang_cay(M,LineString(dat.buffer(-1).exterior.coords),8,rng,(5,7))
for k in range(8): M.dat('dua',397+k*3.4+(k%2)*2,W(684+k*4.6-(k%2)*2),.1,k,9+k%3)
for k in range(26): p=dat.buffer(-2.5).exterior.interpolate(rng.random(),normalized=True); M.dat('nguoi',p.x,p.y,.1,k,1,int(rng.integers(1,9)))
# ==== EXPO: hai sanh lon, nha noi, mai che rang cua
def sanh(x,y,w,h,z,pin=True,xo=XO):
    t=truc(x,y,xo); g=rad(xo); q=lambda u0,v0,u1,v1:orient(Polygon([t(u0,v0),t(u1,v0),t(u1,v1),t(u0,v1)])); p=q(-w/2,-h/2,w/2,h/2)
    thap(M,p,0,1,z,lambda i,k,n,f,F,a:'oE',6,SAN,TRANG,vien_cao=1.2); S.vach(p.buffer(1.2,join_style=2),z-3.2,z+.4,TRANG); S.phang(p.buffer(1.2,join_style=2).difference(p),z-3.2,XAM,.6); S.phang(p.buffer(1.2,join_style=2).difference(p),z+.4,TRANG)
    S.phang(q(-w/2+3,-.8,w/2-3,.8),z+.35,TRANG)
    if pin:
        n=int((w-12)/8.6)
        for k in range(n):
            u=-w/2+8+k*8.8
            for v in(-h*.24,h*.24): S.hop(*t(u+2,v),z+.5,7.6,h*.36,.18,PV,g); [S.hop(*t(u+2+e,v),z+.69,.12,h*.36,.02,XAM,g) for e in(-1.9,1.9)]
    return t,q
L=o_kinh(M,'oE',6,13.4,KN,XAM); L.hop(-3,-.4,0,.7,.9,13.4,TRANG); L.hop(0,-.2,6,6,.5,.8,TRANG)
for x,y,w,h,xo in((401.4,795.8,113,61.5,53.5),(263.2,899.4,105,59.5,54.2)):
    t,q=sanh(x,y,w,h,14.5,True,xo); 
    for u,l in((-w*.28,24),(w*.05,20),(w*.33,18)): S.hop(*t(u,-h/2-5),0,l,9,8.5,TRANG,g); S.hop(*t(u,-h/2-9.6),1,l*.8,.2,4,TOI,g)
sanh(320.8,846.6,47,27.5,11); sanh(337.6,813.7,26,16.7,9,False)
t=truc(312,785,XO)
for k in range(9): a,b=t(-18+k*4.2,17),t(-18+k*4.2,-17); c,d=t(-14.4+k*4.2,-17),t(-14.4+k*4.2,17); S.tu((*a,7.6),(*b,7.6),(*c,9.4),(*d,9.4),TRANG); S.tu((*d,9.4),(*c,9.4),(*b,7.7),(*a,7.7),XAM,.7)
for u in(-17,0,17):
    for v in(-15,15): S.hop(*t(u,v),0,.5,.5,7.8,TRANG,g)
t=truc(290,815,XO)
for k in range(9): M.dat('xe',*t(-26+k*5.5,34),.05,g+math.pi/2,1,int(rng.integers(1,9)))
for a,b in(((228,820),(150,925)),((160,930),(190,955))): hang_cay(M,[(a[0]+8,W(a[1])),(b[0]+30,W(b[1]))],8,rng,(5,7))
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'wtc.bin')
