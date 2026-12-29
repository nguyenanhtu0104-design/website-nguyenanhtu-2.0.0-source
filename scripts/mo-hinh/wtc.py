"""WTC Tower va WTC EXPO: chan cong trinh theo anh ve tinh, mat dung theo phoi canh vong xoay A1."""
from nha import *
import sys
M=MoHinh((345,W(790))); vl=M.vl; caycoi(M); rng=np.random.default_rng(3); XO=53.1; g=rad(XO)
KINH=vl('kinh','#41616c',8); KN=vl('kinhNhat','#7f9ba1',8); KD=vl('gioKinh','#9fb0b1'); TRANG=vl('trang','#eef0ee'); XAM=vl('xam','#9da3a5'); TOI=vl('toi','#263238'); SAN=vl('sanMai','#c9cac6'); PV=vl('pinMT','#2b3440'); CO=vl('co','#5b7a3c',6); DA=vl('da','#b7b4ac',4); SHOP=vl('shop','#ffffff',5); HANG=vl('hang','#3f5a2a',6); KEM=vl('kem','#d9d4c6')
S=M.p('than'); T=truc(360.6,743.5,XO); P=lambda *q:orient(Polygon([T(*a) for a in q])); R=lambda u0,v0,u1,v1:P((u0,v0),(u1,v0),(u1,v1),(u0,v1))
# u + ve vong xoay A1 (dong bac), v + ve duong Hung Vuong (tay bac)
H=3.9; o_kinh(M,'oK',3,H,KINH,KD); o_kinh(M,'oKN',3,H,KN,KD)
L=o_kinh(M,'oS',4.2,7.6,KINH,XAM); L.hop(-2.1,-.3,0,.8,.8,7.6,TRANG)
de=R(-52,-24,50,24); thap(M,de,0,1,7.6,lambda *a:'oS',4.2,SAN); 
S.vach(R(-53,-25.5,51,25.5),7.6,13.6,TRANG); S.phang(R(-53,-25.5,51,25.5),7.6,XAM,.6); S.phang(R(-53,-25.5,51,25.5),13.6,SAN)
for k in range(24): S.hop(*T(-50+k*4.2,25.6),9.6,2.6,.2,1.5,TOI,g); S.hop(*T(-50+k*4.2,-25.6),9.6,2.6,.2,1.5,TOI,g)
def song(p,z0,n,cot):                         # khoi kinh vien trang
    thap(M,p,z0,n,H,lambda i,k,nk,f,F,a:'oKN' if (f*7+k*3)%11==0 else 'oK',3,SAN,TRANG,vien_cao=1.8)
    for A,B,d,a in canh(p):
        nx,ny=math.sin(a),-math.cos(a)
        for t in cot(d): S.hop(A[0]+math.cos(a)*t+nx*.4,A[1]+math.sin(a)*t+ny*.4,z0,.9,1.1,n*H+1.4,TRANG,a)
giua=P((8,-22),(44,-22),(52,22),(8,22)); song(giua,17.5,13,lambda d:(0,d*.28,d))
nam=R(-50,-22,-22,18); song(nam,13.6,2,lambda d:(0,d)); 
# tang nhay trang giua de va khoi kinh
S.vach(P((8,-20.5),(43,-20.5),(50.5,20.5),(8,20.5)),13.6,17.5,TOI,.8)
for k in range(9): S.hop(*T(11+k*4.2,22.2),14.2,2.9,.4,2.4,KEM,g)
cao=P((-22,-14),(14,-20),(17,22),(-22,22)); song(cao,13.6,28,lambda d:(0,d*.31,d*.36,d*.66,d*.71,d))
z=13.6+28*H; S.vach(cao.buffer(-3,join_style=2),z,z+4,KD); S.phang(cao.buffer(-3,join_style=2),z+4,XAM)
S.hop(*T(-2,2),z+4,.35,.35,14,TRANG)
for k in range(12): S.hop(*T(-47+k*2.1,-2),13.6+2*H,1.3,30,.8,TRANG,g)
L=M.p('chuWTC'); 
# ---- san, cay
dat=R(-56,-31,58,34); S.phang(dat.difference(de),.1,DA); 
for v in(31,): hang_cay(M,[T(-54,v),T(56,v)],8,rng,(6,8))
for k in range(8): M.dat('dua',*T(57+(k%2)*3,-22+k*6),.1,k,9+k%3)
for k in range(26): M.dat('nguoi',*T(rng.uniform(-50,56),rng.choice([27,28.5,-28])),.1,k,1,int(rng.integers(1,9)))
# ==== EXPO: hai sanh lon, nha noi, mai che rang cua
def sanh(x,y,w,h,z,pin=True):
    t=truc(x,y,XO); q=lambda u0,v0,u1,v1:orient(Polygon([t(u0,v0),t(u1,v0),t(u1,v1),t(u0,v1)])); p=q(-w/2,-h/2,w/2,h/2)
    thap(M,p,0,1,z,lambda i,k,n,f,F,a:'oE',6,SAN,TRANG,vien_cao=1.2); S.vach(p.buffer(1.2,join_style=2),z-3.2,z+.4,TRANG); S.phang(p.buffer(1.2,join_style=2).difference(p),z-3.2,XAM,.6); S.phang(p.buffer(1.2,join_style=2).difference(p),z+.4,TRANG)
    S.phang(q(-w/2+3,-.8,w/2-3,.8),z+.35,TRANG)
    if pin:
        n=int((w-12)/8.6)
        for k in range(n):
            u=-w/2+8+k*8.8
            for v in(-h*.24,h*.24): S.hop(*t(u+2,v),z+.5,7.6,h*.36,.18,PV,g); [S.hop(*t(u+2+e,v),z+.69,.12,h*.36,.02,XAM,g) for e in(-1.9,1.9)]
    return t,q
L=o_kinh(M,'oE',6,13.4,KN,XAM); L.hop(-3,-.4,0,.7,.9,13.4,TRANG); L.hop(0,-.2,6,6,.5,.8,TRANG)
for x,y,w,h in((400,795,118,64),(260,901,112,63)):
    t,q=sanh(x,y,w,h,14.5); 
    for u,l in((-w*.28,24),(w*.05,20),(w*.33,18)): S.hop(*t(u,-h/2-5),0,l,9,8.5,TRANG,g); S.hop(*t(u,-h/2-9.6),1,l*.8,.2,4,TOI,g)
sanh(330,846,70,35,11)
t=truc(312,785,XO)
for k in range(9): a,b=t(-18+k*4.2,17),t(-18+k*4.2,-17); c,d=t(-14.4+k*4.2,-17),t(-14.4+k*4.2,17); S.tu((*a,7.6),(*b,7.6),(*c,9.4),(*d,9.4),TRANG); S.tu((*d,9.4),(*c,9.4),(*b,7.7),(*a,7.7),XAM,.7)
for u in(-17,0,17):
    for v in(-15,15): S.hop(*t(u,v),0,.5,.5,7.8,TRANG,g)
t=truc(290,815,XO)
for k in range(9): M.dat('xe',*t(-26+k*5.5,34),.05,g+math.pi/2,1,int(rng.integers(1,9)))
for a,b in(((228,820),(150,925)),((160,930),(190,955))): hang_cay(M,[(a[0]+8,W(a[1])),(b[0]+30,W(b[1]))],8,rng,(5,7))
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'wtc.bin')
