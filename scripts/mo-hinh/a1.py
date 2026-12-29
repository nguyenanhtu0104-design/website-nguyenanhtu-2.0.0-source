"""Vong xoay A1 va ga S1. Theo phoi canh ga-s1-toan-canh, a1-quang-truong-ga, a1-toan-canh, a1-ga-mai-vuon.
Khop dao vong xoay hien huu tren anh ve tinh (ban kinh 157 m). Phuong an tham van."""
from bo import *
import sys
C0=(434.11,540-499.36); AX=rad(53.1); RAY=12.5; M=MoHinh(C0); vl=M.vl; caycoi(M); rng=np.random.default_rng(5); cx,cy=C0
pt=lambda r,a:(cx+r*math.cos(a+AX),cy+r*math.sin(a+AX)); q_=lambda r0,r1,a0,a1,n=None:quat(cx,cy,r0,r1,a0+AX,a1+AX,n)
DA=vl('da','#a9a69e',4); DAD=vl('daDam','#5c5c5b',4); DAS=vl('daSang','#c9c6bd',4); GACH=vl('gach','#957a63',4); CO=vl('co','#58743a',6); HANG=vl('hang','#3f5a2a',6); GO=vl('go','#978066',7); TRANG=vl('trang','#ece9e2'); NHUA=vl('nhua','#3d3e41'); VACH=vl('vach','#e8e6df'); NUOC=vl('nuoc','#1c9db0',3); KINH=vl('kinh','#5d7f88',1); KTOI=vl('kinhToi','#22333b',8); SHOP=vl('shop','#ffffff',5); XAM=vl('xam','#8d9296'); BT=vl('beTong','#bdb9b1'); VANG=vl('vang','#c79a4b'); DEN=vl('den','#1b1c1f'); COM=vl('coMai','#5f7a3b',6); CHU=vl('chu','#ffffff',9)
N=M.p('nen')
isl=Point(C0).buffer(157,128); N.phang(isl,.1,DA)
H=math.pi
# ---- nua dong bac: hai khoi thuong mai mai vuon, duong don khach
TR=.20; duong=q_(57,71,-H*.5,H*.5).union(q_(57,157.5,H*.5-.10,H*.5+.02)).union(q_(57,157.5,-H*.5-.02,-H*.5+.10))
duong=duong.buffer(5,join_style=1).buffer(-5).intersection(isl); N.phang(duong,.16,NHUA)
for a in np.arange(-H*.5+.16,H*.5-.12,.085): N.phang(q_(63.8,64.2,a,a+.045),.19,VACH)
for s in(-1,1):
    a=s*(H*.5-.04)
    for r in np.arange(76,150,7): L=M.p('nen'); P=[pt(r,a-.0016),pt(r+3.4,a-.0012),pt(r+3.4,a+.0012),pt(r,a+.0016)]; N.phang(Polygon(P),.19,VACH)
    for k in range(9): N.phang(q_(146,149.5,a-.055+k*.0125,a-.049+k*.0125),.19,VACH)
for s in(-1,1):
    a0,a1=s*.27,s*1.33; lo,hi=min(a0,a1),max(a0,a1)
    g=q_(77,148,lo,hi).buffer(-7).buffer(7,join_style=1); N.phang(q_(72,157,lo-.05,hi+.05).difference(duong),.14,DAS)
    T=M.p('thuongMai'); T.phang(g,5.6,DA)
    # mai: co ria ngoai, loi dao trong
    T.phang(g.intersection(q_(122,150,lo,hi)).buffer(-1.4),5.75,CO); T.phang(g.intersection(q_(96,100,lo+.1,hi-.1)),5.72,DAD)
    T.vach(g,0.1,5.6,KTOI,.9,.6); T.vach(g.buffer(1.3),4.9,6.3,TRANG); T.phang(g.buffer(1.3).difference(g.buffer(-.3)),6.3,TRANG); T.phang(g.buffer(1.3),4.9,TRANG,.7)
    B=np.array(g.exterior.coords); Ls=LineString(B); n=int(Ls.length/5.5)
    for k in range(n):
        A,Q=Ls.interpolate(k*Ls.length/n+.3),Ls.interpolate((k+1)*Ls.length/n-.3); dx,dy=Q.x-A.x,Q.y-A.y; l=math.hypot(dx,dy); nx,ny=dy/l,-dx/l
        if g.contains(Point((A.x+Q.x)/2+nx,(A.y+Q.y)/2+ny)): nx,ny=-nx,-ny
        u0,v0,u1,v1=shop(int(rng.integers(0,16))); uv=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]
        if dx*ny-dy*nx>0: uv=[uv[1],uv[0],uv[3],uv[2]]
        T.tu((A.x+nx*.12,A.y+ny*.12,.3),(Q.x+nx*.12,Q.y+ny*.12,.3),(Q.x+nx*.12,Q.y+ny*.12,4.7),(A.x+nx*.12,A.y+ny*.12,4.7),SHOP,1,uv); T.hop(A.x+nx*.3,A.y+ny*.3,.1,.35,.35,5,TRANG)
    for b0,b1,r0,r1 in((.42,.72,100,117),(.86,1.2,98,118)):
        p=q_(r0,r1,*sorted((s*b0,s*b1))); T.khoi(p,5.6,9.2,KTOI); T.khoi(p.buffer(1.5,join_style=2),9.2,10.1,TRANG,TRANG); T.phang(p.buffer(.6,join_style=2),10.2,COM); T.phang(p.buffer(-3,join_style=2),10.24,GO if b0>.8 else COM)
    for k in range(34):
        a=rng.uniform(lo+.06,hi-.06); r=rng.choice([rng.uniform(124,143),rng.uniform(84,90)]); M.dat('cay' if k%2 else 'cay2',*pt(r,a),5.6,k,rng.uniform(3.2,5.5) if r<100 else rng.uniform(4.5,7))
    for k in range(40): a=lo+.05+(hi-lo-.1)*k/39; M.dat('buiCay',*pt(79.5,a),5.7,k,1.7)
    for k in range(26): M.dat('nguoi',*pt(rng.uniform(90,121),rng.uniform(lo+.08,hi-.08)),5.7,k,1,int(rng.integers(1,9)))
    # mai luoi trang vat qua duong
    G=[];nn=15
    for i in range(nn):
        t=i/(nn-1); w=.13+.10*t; G.append([(*pt(47+35*t,s*(.62+(j/8-.5)*2*w)),7.6+1.3*math.sin(t*H)+.9*math.cos((j/8-.5)*H)) for j in range(9)])
    G=np.array(G); L=M.p('maiLuoi')
    for i in range(nn):
        L.ong(G[i],.12,TRANG,4)
    for j in range(9): L.ong(G[:,j],.12,TRANG,4)
    for i in range(nn-1):
        for j in range(8): L.ong([G[i][j],G[i+1][j+1]],.07,TRANG,4); L.ong([G[i+1][j],G[i][j+1]],.07,TRANG,4)
    for r,d in((50,.1),(50,-.1),(80,.18),(80,-.18)): x,y=pt(r,s*(.62+d)); M.p('thuongMai').hop(x,y,.1,.4,.4,8.3,TRANG)
# ---- ga: dai kinh, vo lam tim, mai vuon
S=M.p('ga'); n=72; A=np.linspace(0,TAU,n+1)
vg=lambda prof,mat,ao=1:S.luoi([[(*pt(r,a),z) for a in A] for r,z in prof],mat,ao)
vg([(34.5,.1),(34.5,28.5)],KTOI); 
for z in(6.6,11.8,17,22.2,27.4): vg([(34.5,z),(36.3,z),(36.3,z+.6),(34.5,z+.6)],TRANG)
for k in range(48): S.hop(*pt(34.8,k*TAU/48),.1,.3,.5,28,TRANG,k*TAU/48+AX)
vg([(46,6.2),(46,7.0),(35,7.0)],vl('sanGo','#8f7355',7)); vg([(35,6.2),(46,6.2)],TRANG,.7)
for k in range(20): x,y=pt(43.5,k*TAU/20); S.hop(x,y,.1,.8,.8,6.2,BT)
vg([(36.3,28),(39.2,28.6),(39.2,29.6),(37.6,29.9)],TRANG); vg([(37.6,29.9),(26,30.6),(15.6,30.9)],COM); vg([(15.6,30.9),(15.4,32.1),(14,32.2),(12.6,31.4),(9.6,29.2),(8.4,24)],TRANG); vg([(8.4,24),(.1,24)],KINH)
LAM=[vl(f'lam{i}',tuple(np.interp(i/9,[0,.45,.75,1],c) for c in zip((.46,.12,.74),(.56,.20,.86),(.54,.42,.93),(.50,.66,.97)))) for i in range(10)]
nl=132; L=M.p('lam')
for k in range(nl):
    a=k*TAU/nl; m=11; T=np.linspace(0,1,m); R0=37.6+6.6*T**2.2-1.0*np.sin(T*H); z=6.4+28.8*T; da=.07*T**1.5
    for e in range(10):
        i0,i1=e,e+2; G=[]
        for i in range(i0,i1):
            aa=a+da[i]; d=1.05+.5*T[i]; c,s_=math.cos(aa+AX+.5),math.sin(aa+AX+.5); x,y=pt(R0[i],aa); tx,ty=-s_*.14,c*.14
            G.append([(x+tx,y+ty,z[i]),(x+tx+c*d,y+ty+s_*d,z[i]),(x-tx+c*d,y-ty+s_*d,z[i]),(x-tx,y-ty,z[i])])
        L.luoi(G,LAM[e],1,kin=True)
u0,v0,u1,v1=UV['chu']
for a0 in(-1.12+H,1.12+.0+H-0,1.02,-1.02):
    G=[];U=[]
    for i in range(17):
        t=i/16; a=a0+(t-.5)*.86; G.append([(*pt(41.4+.25*0,a),18.6),(*pt(42.2,a),23.6)]); U.append([(u0+(u1-u0)*t,v1),(u0+(u1-u0)*t,v0)])
    S.luoi(G,CHU,1,U)
# ---- hai ong kinh cheo o hai dau ga
for s in(0,1):
    a=s*H; ca,sa=math.cos(a+AX),math.sin(a+AX); o=lambda r,d,z:(cx+r*ca-d*sa,cy+r*sa+d*ca,z); m,k_=17,16; G=[]
    for i in range(m):
        t=i/(m-1); w=3.2+4.6*math.sin(t*H)**.8; h=2.2+5.4*math.sin(t*H)**.8; G.append([o(34+46*t,w*math.cos(k*TAU/k_+t*.9),RAY+1.8+h*math.sin(k*TAU/k_+t*.9)) for k in range(k_+1)])
    G=np.array(G); T=M.p('ongKinh',trong=1); T.luoi(G,KINH); K=M.p('khungOng')
    for i in range(0,m-1,2):
        for j in range(0,k_,2):
            for P in((G[i][j],G[i+1][j+1],G[i+2][j+2]),(G[i+2][j],G[i+1][j+1],G[i][j+2])): K.ong(P,.17,vl('khung','#24403f'),4)
# ---- ray va tau
D=M.p('ray')
for s in(-1,1):
    for r in range(36,212,8):
        x,y=pt(r+4,0 if s>0 else H); 
        for d in(-5.2,5.2): D.hop(x-d*math.sin(AX),y+d*math.cos(AX),RAY,8,.3,1.0,BT,AX)
        for d in(-3.1,-1.7,1.7,3.1): D.hop(x-d*math.sin(AX),y+d*math.cos(AX),RAY,8,.14,.18,DEN,AX)
        D.hop(x,y,RAY-2.05,8,10.9,2.1,BT,AX)
        if r%32==20: D.hop(x,y,.1,2.2,3.4,10.4,BT,AX); D.hop(x,y,9,3,9,1.5,BT,AX)
for k in range(4):
    x,y=pt(108+k*20.2,H); x+=2.4*math.sin(AX); y-=2.4*math.cos(AX); D.hop(x,y,RAY+.4,19.6,2.9,3.5,TRANG,AX); D.hop(x,y,RAY+1.7,19.4,3.0,1.1,KTOI,AX); D.hop(x,y,RAY+3.9,18,2.4,.25,XAM,AX); D.hop(x,y,RAY+.7,19.65,2.96,.45,vl('soc','#2f62b5'),AX)
# ---- nua tay nam: quang truong bac tron
V=lambda r0,r1,a0,a1,z,mat,t='nen':M.p(t).phang(q_(r0,r1,H+a0,H+a1),z,mat)
w=1.42
V(46,157,-w,w,.13,DAS)
for i in range(6):                       # bac ngoi
    r=50+i*3.2; z=2.0-.32*i; g=q_(r,r+3.25,H-w*.86,H+w*.86); N.khoi(g,.1,z,DAD,DAS if i%2 else DA)
for a0,a1 in((-1.22,-.36),(.36,1.22)):
    g=q_(74,80,H+a0,H+a1); N.khoi(g,.1,.75,DAD,HANG)
    for k in range(9): a=H+a0+(a1-a0)*(k+.5)/9; M.dat('dua',*pt(77,a),.7,k*2.1,rng.uniform(10,12.5)); [M.dat('buiCay',*pt(77+rng.uniform(-2,2),a+rng.uniform(-.03,.03)),.7,k+j,rng.uniform(1.4,2.1)) for j in range(4)]
g=q_(74,78,H-.27,H+.27); N.khoi(g,.1,.7,DAD,HANG)
for a in(-.2,-.08,.08,.2): M.dat('dua',*pt(76,H+a),.7,a*9,11)
for i,r in enumerate(range(81,98,3)): V(r,r+.5,-w,w,.16,DAD)
for k in range(74):
    a=-w+2*w*k/73; V(81,99,a,a+.004,.165,DAD)
    if k%2 and abs(a)>.3: V(81+3*(k%5),84+3*(k%5),a,a+.036,.17,GACH if k%3 else DAD)
for sgn in(-1,1):                         # vanh cho go cong
    a0,a1=sorted((sgn*.42,sgn*1.32)); K=M.p('gian')
    for k in range(61):
        a=H+a0+(a1-a0)*k/60; x,y=pt(103.2,a); K.hop(x,y,4.1,6.6,.22,.28,GO,a+AX,day=True)
    for r in(100.6,105.8): K.luoi([[(*pt(r+d,H+a),z) for a in np.linspace(a0,a1,40)] for d,z in((-.15,3.8),(.15,3.8),(.15,4.1),(-.15,4.1),(-.15,3.8))],GO)
    for k in range(11):
        for r in(100.6,105.8): K.hop(*pt(r,H+a0+(a1-a0)*k/10),.1,.28,.28,3.8,GO)
    for j in range(4):                    # kiosk mai go vien co
        b0=sgn*(.40+j*.245); b1=b0+sgn*.215; lo,hi=sorted((b0,b1)); p=q_(111,127,H+lo,H+hi); T=M.p('thuongMai')
        T.khoi(p.buffer(-1.4,join_style=2),.1,4.2,KTOI); T.khoi(p,4.2,4.9,TRANG,HANG); T.phang(p,4.2,TRANG,.6); T.phang(p.buffer(-1.0,join_style=2),5.0,GO)
        for r in(112.3,125.7):
            for k in range(4):
                e0,e1=lo+(hi-lo)*(k+.12)/4,lo+(hi-lo)*(k+.92)/4; P,Q=pt(r+(.06 if r>120 else -.06),H+e0),pt(r+(.06 if r>120 else -.06),H+e1); a_,b_,c_,d_=shop(int(rng.integers(0,16))); uv=[(a_,d_),(c_,d_),(c_,b_),(a_,b_)]
                if r<120: uv=[uv[1],uv[0],uv[3],uv[2]]
                T.tu((*P,.3),(*Q,.3),(*Q,4),(*P,4),SHOP,1,uv)
        for k in range(3): M.dat('du',*pt(131.5,H+lo+(hi-lo)*(k+.5)/3),.13,k,1.25,1 if (j+k)%2 else 128)
for a0,a1 in((-.33,-.11),(.11,.33)):      # be nuoc doc truc ray
    N.khoi(q_(108,122,H+a0,H+a1),.1,.45,TRANG,TRANG); V(108.7,121.3,a0+.006,a1-.006,.5,NUOC)
for a0,a1 in((-.62,-.2),(.2,.62)): N.khoi(q_(46.6,49.4,H+a0,H+a1),.1,2.2,TRANG,NUOC)
for k in range(30):                       # o lat vanh ngoai
    a=-w+2*w*k/30; V(134,151,a+.006,a+2*w/30-.006,.16,(GACH,DAD,DAS)[k%3]); V(129.5,133,a+.01,a+2*w/30-.01,.16,(DAD,GACH)[k%2])
for sgn in(-1,1):                         # cum mai doc va bon cay tam giac
    a=H+sgn*1.36; p=Polygon([pt(66,a),pt(118,a-sgn*.02),pt(118,a+sgn*.10),pt(92,a+sgn*.10)]); T=M.p('thuongMai'); T.vach(p.buffer(-.6,join_style=2),.1,3.2,SHOP if 0 else KTOI); x=np.array(p.exterior.coords)[:-1]; T.phang(p.buffer(.5,join_style=2),4.6,XAM); T.vach(p.buffer(.5,join_style=2),3.4,4.6,TRANG); T.phang(p.buffer(.5,join_style=2),3.4,TRANG,.6)
    b=Polygon([pt(122,a-sgn*.01),pt(149,a-sgn*.03),pt(149,a+sgn*.06),pt(124,a+sgn*.07)]); N.khoi(b,.1,.7,TRANG,HANG); 
    for k in range(6): M.dat('cay',*pt(126+k*4,a+sgn*.02),.6,k,rng.uniform(6,8))
# ---- cot hoa vang
Y=M.p('cotHoa')
for k in range(13): a=k*TAU/13; Y.ong([(.35*math.cos(a),.35*math.sin(a),0),(.45*math.cos(a+.6),.45*math.sin(a+.6),4.6),(1.5*math.cos(a+.9),1.5*math.sin(a+.9),7),(4.3*math.cos(a+1),4.3*math.sin(a+1),8.5)],[.13,.1,.09,.07],VANG,4)
for k in range(10):
    a=k*TAU/10; r=3.6; 
    for j in range(8): b=j*TAU/8; Y.ong([(r*math.cos(a),r*math.sin(a),8.5),(r*math.cos(a)+1.3*math.cos(b),r*math.sin(a)+1.3*math.sin(b),8.75)],.06,VANG,3)
    Y.ong([(r*math.cos(a)+1.3*math.cos(j*TAU/10),r*math.sin(a)+1.3*math.sin(j*TAU/10),8.75) for j in range(11)],.08,VANG,3)
for a in(-1.0,-.62,-.26,.26,.62,1.0): M.dat('cotHoa',*pt(51.5,H+a),.1,a*3,(1.15,1.15,1.1))
# ---- cay vien, nguoi, xe, den
for k in range(74):
    a=k*TAU/74; p=Point(pt(153.6,a))
    if duong.distance(p)<2.5: continue
    N.khoi(p.buffer(1.1,4),.1,.5,TRANG,HANG); M.dat('cay' if k%3 else 'cay2',p.x,p.y,.3,k*1.3,rng.uniform(7,10))
    if k%3==0: M.dat('den',*pt(156,a),.1,a+AX,1)
n=0
while n<360:
    r=rng.uniform(47,152); a=rng.uniform(0,TAU); p=Point(pt(r,a)); al=(a+H)%TAU-H
    if duong.contains(p) or 72<r<150 and .25<abs(al)<1.36: continue
    M.dat('nguoi',p.x,p.y,.18,a,rng.uniform(.9,1.08),int(rng.integers(1,9))); n+=1
for k in range(16):
    a=-H*.5+.2+k*(H-.4)/15+rng.uniform(-.04,.04); M.dat('xe',*pt(60.6 if k%2 else 67.4,a),.16,a+AX+H/2+(0 if k%2 else H),1,int(rng.integers(1,9)))
for s in(-1,1):
    for k in range(5): r=84+k*14; M.dat('xe',*pt(r,s*(H*.5-.04)+(.022 if k%2 else -.022)),.16,s*H*.5+AX+(H if k%2 else 0),1,int(rng.integers(1,9)))
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'a1.bin')
