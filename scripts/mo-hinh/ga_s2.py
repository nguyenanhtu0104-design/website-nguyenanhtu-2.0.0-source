"""Ga S2: ga thuong tren cao, mai canh hong tim theo phoi canh a1-metro-hung-vuong. Mo phong, chua co thiet ke duyet."""
from nha import *
import sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/')
_g=next(g for g in json.load(open(os.path.join(R,'metro.json')))['ga'] if g['ten']=='Ga S2'); (X,Y),XO=_g['tam'],_g['xoay']; M=MoHinh((X,W(Y))); vl=M.vl; caycoi(M); rng=np.random.default_rng(3); g=rad(XO); T=truc(X,Y,XO); RAY=12.5
BT=vl('beTong','#bdb9b1'); DEN=vl('den','#1b1c1f'); TRANG=vl('trang','#eceae4'); KINH=vl('kinh','#6d8f99',8); TIM=vl('tim','#b23aa8'); TIMD=vl('timDam','#7c3aa6'); XAM=vl('xam','#8d9296'); TOI=vl('toi','#2a333a'); GO=vl('go','#b98a55',7); DA=vl('da','#b5b1a8',4); HANG=vl('hang','#3f5a2a',6)
D=M.p('ray')
for r in range(-90,90,8):
    p=T(r+4,0)
    for d in(-5.2,5.2): D.hop(*T(r+4,d),RAY,8,.3,1,BT,g)
    for d in(-3.1,-1.7,1.7,3.1): D.hop(*T(r+4,d),RAY,8,.14,.18,DEN,g)
    D.hop(*p,RAY-2.05,8,10.9,2.1,BT,g)
for r in range(-75,91,30): D.hop(*T(r,0),0,2.2,3.4,10.4,BT,g); D.hop(*T(r,0),9,3,9,1.5,BT,g)
S=M.p('than'); L=62.5
# tang sanh cho va hai ke ga
S.hop(*T(0,0),6,L*1.5,22,.6,BT,g,day=True); o_kinh(M,'oK',4,4.2,KINH,TRANG); thap(M,Polygon([T(-44,-10.5),T(44,-10.5),T(44,10.5),T(-44,10.5)]),6.6,1,4.2,lambda *a:'oK',4)
for s in(-1,1):
    S.hop(*T(0,s*8.4),RAY-.3,2*L,6.4,1.45,TRANG,g,day=True); S.hop(*T(0,s*5.5),RAY+1.16,2*L-6,.12,1.5,KINH,g); S.hop(*T(0,s*11.5),RAY+1.1,2*L,.12,1.6,KINH,g); S.hop(*T(0,s*8.4),RAY+1.16,2*L-4,.5,.03,vl('vangDi','#e2b53c'),g)
    for k in range(9): u=-56+k*14; S.ong([(*T(u,s*11.2),6),(*T(u,s*12.4),RAY+3),(*T(u,s*9.4),RAY+7.2),(*T(u,s*2),RAY+8.4)],.22,GO,5)
    # canh mai cong hai lop
    G=[]
    for i in range(27):
        t=i/26*2-1; u=t*(L+4); lo=1.0-.30*abs(t)**3; ro=[]
        for j in range(10):
            q=j/9; v=2.1+(13.6-2.1)*math.sin(q*math.pi/2)*lo; z=RAY+8.7-6.6*q**2.6*(1-.35*abs(t)**4)+.5*abs(t)**2; ro.append((*T(u,s*v),z))
        G.append(ro)
    m=M.p('mai'); G=np.array(G)
    for j in range(9): m.luoi(G[:,j:j+2],TIM if j<7 else TIMD); m.luoi(G[:,j:j+2]-[0,0,.35],TIMD,.7)
    m.ong(G[:,-1],.22,TRANG,5); m.ong(G[0],.2,TRANG,5); m.ong(G[-1],.2,TRANG,5)
    # cau thang, mat duong
    for k in range(20):
        for u in(-36,36): S.hop(*T(u+(k*.62 if u<0 else -k*.62),s*16),0,.66,3.4,.34*(k+1),BT,g)
    for u in(-23,23): S.hop(*T(u,s*13),6.1,5,6,.4,BT,g,day=True); S.hop(*T(u*1.25,s*16),9.6,16,4,.25,TRANG,g,day=True)
S.phang(Polygon([T(-L-3,-2.1),T(L+3,-2.1),T(L+3,2.1),T(-L-3,2.1)]),RAY+8.95,TRANG); 
for u in np.arange(-L,L+1,5): S.hop(*T(u,0),RAY+8.9,.2,4.2,.15,XAM,g)
for u in(-30,-9.6,10.8): 
    z=RAY+.4; o=lambda v,z0,w,h,t,mt:S.hop(*T(u,v),z0,w,h,t,mt,g); o(-2.4,z,19.6,2.9,3.5,TRANG); o(-2.4,z+1.3,19.4,3,1.1,TOI); o(-2.4,z+.3,19.65,2.96,.45,vl('soc','#2f62b5'))
for k in range(46): M.dat('nguoi',*T(rng.uniform(-55,55),rng.choice([-1,1])*rng.uniform(7,10.6)),RAY+1.15,k,1,int(rng.integers(1,9)))
for k in range(14): M.dat('nguoi',*T(rng.uniform(-50,50),rng.choice([-1,1])*rng.uniform(19,22)),.1,k,1,int(rng.integers(1,9)))
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'ga-s2.bin')
