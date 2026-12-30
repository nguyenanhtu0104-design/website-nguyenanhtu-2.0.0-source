"""Vong xoay A1 va ga S1. Theo phoi canh ga-s1-toan-canh, a1-quang-truong-ga, a1-toan-canh, a1-ga-mai-vuon.
Vi tri tung khoi do tu so do cong nang co thuoc ty le (ban kinh, goc so voi truc dong bac; dien tich khop so ghi tren so do):
trung tam thuong mai 8.156 m2, nha da nang 7.705 m2, hai cong trinh dich vu, 8 kiosk, tuyen ray lech ve dong nam tam ga 18,5-25,6 m.
Khop dao vong xoay hien huu tren anh ve tinh (ban kinh 157 m). Phuong an tham van."""
from bo import *
from shapely.geometry.polygon import orient
import sys
C0=(434.11,540-499.36); AX=rad(53.1); RAY=12.5; M=MoHinh(C0); vl=M.vl; caycoi(M); rng=np.random.default_rng(5); cx,cy=C0
pt=lambda r,a:(cx+r*math.cos(a+AX),cy+r*math.sin(a+AX)); q_=lambda r0,r1,a0,a1,n=None:quat(cx,cy,r0,r1,a0+AX,a1+AX,n)
NH=1.65                                   # hai nhanh duong noi bo, goc so voi truc dong bac
lech=lambda s:21.6-.0175*s; GR=AX+.0175; tim=lambda s,d=0:(cx+s*math.cos(AX)+(lech(s)+d)*math.sin(AX),cy+s*math.sin(AX)-(lech(s)+d)*math.cos(AX))   # tim tuyen ray
DA=vl('da','#a9a69e',4); DAD=vl('daDam','#5c5c5b',4); DAS=vl('daSang','#c9c6bd',4); GACH=vl('gach','#957a63',4); CO=vl('co','#58743a',6); HANG=vl('hang','#3f5a2a',6); GO=vl('go','#978066',7); TRANG=vl('trang','#ece9e2'); NHUA=vl('nhua','#3d3e41'); VACH=vl('vach','#e8e6df'); NUOC=vl('nuoc','#1c9db0',3); KINH=vl('kinh','#5d7f88',1); KTOI=vl('kinhToi','#22333b',8); SHOP=vl('shop','#ffffff',5); XAM=vl('xam','#8d9296'); BT=vl('beTong','#bdb9b1'); VANG=vl('vang','#c79a4b'); DEN=vl('den','#1b1c1f'); COM=vl('coMai','#5f7a3b',6); CHU=vl('chu','#ffffff',9)
N=M.p('nen')
isl=Point(C0).buffer(157,128); N.phang(isl,.1,DA)
H=math.pi
# ---- nua dong bac: hai khoi thuong mai mai vuon, duong don khach
TR=.20; duong=q_(57,71,-NH,NH).union(q_(57,157.5,NH-.06,NH+.06)).union(q_(57,157.5,-NH-.06,-NH+.06))
duong=duong.buffer(5,join_style=1).buffer(-5).intersection(isl); N.phang(duong,.16,NHUA)
for a in np.arange(-NH+.16,NH-.12,.085): N.phang(q_(63.8,64.2,a,a+.045),.19,VACH)
for s in(-1,1):
    a=s*NH
    for r in np.arange(76,150,7): L=M.p('nen'); P=[pt(r,a-.0016),pt(r+3.4,a-.0012),pt(r+3.4,a+.0012),pt(r,a+.0016)]; N.phang(Polygon(P),.19,VACH)
    for k in range(9): N.phang(q_(146,149.5,a-.055+k*.0125,a-.049+k*.0125),.19,VACH)
COTV=[]
for s in(-1,1):
    a0,a1=(.17,1.515) if s>0 else (-.21,-1.545); lo,hi=min(a0,a1),max(a0,a1)
    cung=lambda R_,a,b:[pt(R_,t) for t in np.linspace(a,b,max(3,int(abs(b-a)*R_/3.5)))]
    if s>0: g=Polygon(cung(140,.17,1.515)+cung(82.5,1.43,.27))                       # trung tam thuong mai
    else: g=Polygon(cung(140,-.215,-.565)+[pt(124.2,-.603),pt(122,-.70),pt(124.4,-.79)]+cung(140,-.835,-1.54)+cung(80,-1.44,-.82)+cung(94.5,-.79,-.612)+cung(80,-.575,-.357)+[pt(84,-.318),pt(102.2,-.297),pt(106.2,-.237),pt(127.2,-.229)])   # nha da nang, hai khuyet
    g=orient(g.buffer(0)).buffer(-2).buffer(2,join_style=1); print('khoi',round(g.area)); N.phang(q_(72,157,lo-.05,hi+.05).difference(duong),.14,DAS)
    T=M.p('thuongMai'); T.phang(g,5.6,DA)
    T.vach(g,0.1,5.6,KTOI,.9,.6); T.vach(g.buffer(1.3),4.9,6.3,TRANG); T.phang(g.buffer(1.3).difference(g.buffer(-.3)),6.3,TRANG); T.phang(g.buffer(1.3),4.9,TRANG,.7)
    B=np.array(g.exterior.coords); Ls=LineString(B); n=int(Ls.length/5.5)
    for k in range(n):
        A,Q=Ls.interpolate(k*Ls.length/n+.3),Ls.interpolate((k+1)*Ls.length/n-.3); dx,dy=Q.x-A.x,Q.y-A.y; l=math.hypot(dx,dy); nx,ny=dy/l,-dx/l
        if g.contains(Point((A.x+Q.x)/2+nx,(A.y+Q.y)/2+ny)): nx,ny=-nx,-ny
        u0,v0,u1,v1=shop(int(rng.integers(0,16))); uv=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]
        if dx*ny-dy*nx>0: uv=[uv[1],uv[0],uv[3],uv[2]]
        T.tu((A.x+nx*.12,A.y+ny*.12,.3),(Q.x+nx*.12,Q.y+ny*.12,.3),(Q.x+nx*.12,Q.y+ny*.12,4.7),(A.x+nx*.12,A.y+ny*.12,4.7),SHOP,1,uv); T.hop(A.x+nx*.3,A.y+ny*.3,.1,.35,.35,5,TRANG)
    if s>0:                               # tay bac: nha lon mai cong trang, lam ngang (hai phoi canh Tu gui 30/12/2026)
        T.vach(g.buffer(-2.2),5.6,19.2,KTOI)
        for z in np.arange(6.4,18.9,1.25): T.vach(g.buffer(.15),z,z+.42,XAM); T.phang(g.buffer(.15).difference(g.buffer(-.9)),z+.42,XAM,.9)
        for z in(9.9,14.4): T.vach(g.buffer(-.3),z-.3,z+.3,TRANG)
        Ng=140.4
        for k in range(9):                # man hinh, bien quang cao mat ngoai
            a=.30+k*.135; u0,v0,u1,v1=shop((k*5)%16); P,Q=pt(Ng,a),pt(Ng,a+.075); T.tu((*P,7.6),(*Q,7.6),(*Q,14),(*P,14),SHOP,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)])
        m_,n_=20,5; G=[]
        for i_ in range(m_+1):
            t=i_/m_; a=.12+1.47*t; e=abs(2*t-1)**2.6; ri,ro=78+27*e,145-12*e; G.append([(*pt(ri+(ro-ri)*j_/n_,a),19.6+3.0*math.sin(j_/n_*H)*(1-.6*e)) for j_ in range(n_+1)])
        G=np.array(G); T.luoi(G,TRANG); T.luoi(G-np.array([0,0,.9]),XAM,.8)
        for b in(G[:,0],G[:,-1],G[0],G[-1]): T.luoi(np.array([b,b-np.array([0,0,.9])]),TRANG)
        L=M.p('maiLuoi')
        for i_ in range(0,m_): 
            for j_ in range(n_): L.ong([G[i_][j_]+[0,0,.06],G[i_+1][j_+1]+[0,0,.06]],.09,XAM,3); L.ong([G[i_+1][j_]+[0,0,.06],G[i_][j_+1]+[0,0,.06]],.09,XAM,3)
        T.phang(g.buffer(-3),19.2,XAM)
    else:                                 # dong nam: nha vo lam xam mai kinh doc, sanh mai kinh o cheo, bac thang o giua
        LAMX=vl('lamXam','#8a8782'); KM=vl('kinhMai','#a9c4dc'); a_=(-.87,-1.17,-1.47); P=[pt(86,x) for x in a_]+[pt(136,x) for x in a_[::-1]]; hz=[25,26,24.5,20,21,20]; m=len(P); C_=np.mean(P,0)
        for k in range(m):
            A,B_=np.array(P[k]),np.array(P[(k+1)%m]); za,zb=hz[k],hz[(k+1)%m]; d=np.hypot(*(B_-A)); an=math.atan2(*(B_-A)[::-1]); no=np.array([math.sin(an),-math.cos(an)]); no=no if no@(A-C_)>0 else -no
            T.tu((*A,5.6),(*B_,5.6),(*B_,za*0+9.2),(*A,9.2),KTOI); T.tu((*A,9.2),(*B_,9.2),(*B_,zb),(*A,za),DAD,.95); nk=max(2,round(d/1.25))
            for q in range(nk): t=(q+.5)/nk; T.hop(*(A+(B_-A)*t+no*.35),9.0,.3,.75,za+(zb-za)*t-8.6,LAMX,an)
            if k in(0,5):                 # bien quang cao lon mat phia sanh va mat duong noi bo
                u0,v0,u1,v1=shop(3 if k else 9); e=[A+(B_-A)*t+no*.8 for t in(.3,.72)]; T.tu((*e[0],11),(*e[1],11),(*e[1],17.5),(*e[0],17.5),SHOP,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)])
        o=T.dinh([(*p,h) for p,h in zip(P,hz)],LAMX); T.i+=[o,o+1,o+4,o,o+4,o+5,o+1,o+2,o+3,o+1,o+3,o+4]
        for x0,x1,ha,hb in((0,1,(25,26),(20,21)),(1,2,(26,24.5),(21,20))):       # mai kinh chia o
            q=lambda u,v:(*((np.array(P[x0])*(1-u)+np.array(P[x1])*u)*(1-v)+(np.array(P[5-x0])*(1-u)+np.array(P[5-x1])*u)*v),(ha[0]*(1-u)+ha[1]*u)*(1-v)+(hb[0]*(1-u)+hb[1]*u)*v+.12); G=np.array([[q(.1+.8*i_/7,.12+.74*j_/7) for j_ in range(8)] for i_ in range(8)]); T.luoi(G,KM); L=M.p('maiLuoi'); [L.ong(G[i_]+[0,0,.05],.08,TRANG,3) for i_ in range(8)]; [L.ong(G[:,j_]+[0,0,.05],.08,TRANG,3) for j_ in range(8)]
        for k in range(46):               # man lam cong om phia ngoai, cao dan
            t=k/45; x,y=pt(140.5+1.5*math.sin(t*H),-.92-.60*t); T.hop(x,y,5.6,.3,.9,7+12*t**.8,LAMX,-.92-.60*t+AX+H/2)
        pv=Polygon([pt(91,-.36),pt(108,-.30),pt(130,-.275),pt(131,-.40),pt(129,-.53),pt(96,-.545)]); T.vach(pv.buffer(-1.2),5.6,8.0,KTOI); c=pv.centroid; uu=np.array([math.cos(AX-.4),math.sin(AX-.4)]); vv=np.array([-uu[1],uu[0]]); L=M.p('maiLuoi'); cz=lambda p:8.0+1.5*min(1,max(0,pv.exterior.distance(Point(*p))/9)); b_=4.2
        for i_ in range(-9,10):
            for j_ in range(-9,10):       # o kinh cheo hinh thoi, chua lo cho cay o giua
                e=np.array((c.x,c.y))+(uu+vv)*b_/1.414*i_*.5+(uu-vv)*b_/1.414*j_*.5; h_=b_*.5/1.414; o4=[e+uu*h_*2*0+(uu+vv)*h_*.5*sx+(uu-vv)*h_*.5*sy for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
                o4=[e+((uu+vv)*sx+(uu-vv)*sy)*b_/1.414*.25 for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
                if not pv.contains(Polygon(o4)) or Point(e).distance(c)<4.2: continue
                q4=[(*p,cz(p)) for p in o4]; T.tu(*q4,KM); [L.ong([q4[z_],q4[(z_+1)%4]],.07,TRANG,3) for z_ in range(4)]
        T.phang(pv,7.98,KM); M.p('maiLuoi').ong([(*p,8.05) for p in pv.exterior.coords],.22,TRANG,4); T.vach(pv,7.6,8.05,TRANG); M.dat('cay',c.x,c.y,5.6,1,6.5)
        for k in range(10): T.khoi(q_(122+k*2,124.2+k*2,-.785,-.612),.1,5.4-k*.55,DAS,DAS)                    # bac thang xuong duong
        for k in range(7): COTV.append(pt(100+(k%3)*8,-.60-.036*k))
        for k in range(14): M.dat('cay' if k%2 else 'cay2',*pt(134+(k%2)*3,-.24-.022*k),5.6,k,rng.uniform(3.5,5))
        for k in range(26): q=pt(rng.uniform(97,121),rng.uniform(-.84,-.58)); g.contains(Point(q)) and M.dat('nguoi',*q,5.7,k,1,int(rng.integers(1,9)))
        for k in range(8): M.dat('du',*pt(112+(k%4)*3,-.83+.03*k),5.7,k,1.1,1 if k%2 else 128)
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
# cau noi mai luoi giua hai khoi, thu eo o giua (mau cam tren so do cong nang)
G=[]
for i in range(17):
    t=i/16; a=.185-.42*t; e=abs(t-.45)/.55; G.append([(*pt(108.5-6*e**1.6+(3.5+18*e**1.6)*j/6+0*t,a),6.4+1.5*math.sin(t*H)+.5*math.sin(j/6*H)) for j in range(7)])
G=np.array(G); L=M.p('maiLuoi')
for i in range(17): L.ong(G[i],.13,VANG,4)
for j in range(7): L.ong(G[:,j],.13,VANG,4)
for i in range(16):
    for j in range(6): L.ong([G[i][j],G[i+1][j+1]],.07,VANG,4)
M.p('thuongMai').phang(Polygon([*[p[:2] for p in G[:,0]],*[p[:2] for p in G[::-1,-1]]]).buffer(-.2),5.6,TRANG); M.p('thuongMai').vach(Polygon([*[p[:2] for p in G[:,0]],*[p[:2] for p in G[::-1,-1]]]),5.2,5.62,TRANG)
N.phang(q_(74,150,-.2,.16).difference(duong),.13,XAM)      # khu ky thuat duoi cau noi
# ---- ga: dai kinh, vo lam tim, mai vuon
S=M.p('ga'); n=72; A=np.linspace(0,TAU,n+1)
vg=lambda prof,mat,ao=1:S.luoi([[(*pt(r,a),z) for a in A] for r,z in prof],mat,ao)
vg([(34.5,.1),(34.5,28.5)],KTOI); 
for z in(6.6,11.8,17,22.2,27.4): vg([(34.5,z),(36.3,z),(36.3,z+.6),(34.5,z+.6)],TRANG)
for k in range(48): S.hop(*pt(34.8,k*TAU/48),.1,.3,.5,28,TRANG,k*TAU/48+AX)
vg([(46,6.2),(46,7.0),(35,7.0)],vl('sanGo','#8f7355',7)); vg([(35,6.2),(46,6.2)],TRANG,.7)
for k in range(20): x,y=pt(43.5,k*TAU/20); S.hop(x,y,.1,.8,.8,6.2,BT)
vg([(36.3,28),(39.2,28.6),(39.2,29.6),(37.6,29.9)],TRANG); vg([(37.6,29.9),(26,30.6),(15.6,30.9)],COM); vg([(15.6,30.9),(15.4,32.1),(14,32.2),(12.6,31.4),(9.6,29.2),(8.4,24)],TRANG); vg([(8.4,24),(.1,24)],KINH)
# mau vo ga theo phoi canh ban ngay: tren xanh non, giua xanh ngoc va tim, duoi hong do; doi sac dan quanh vong
SAC=[((.50,.16,.34),(.30,.36,.46),(.36,.52,.30)),((.56,.14,.20),(.50,.24,.30),(.42,.50,.22)),((.36,.18,.42),(.16,.42,.44),(.30,.50,.34)),((.20,.30,.42),(.12,.46,.40),(.34,.52,.26))]
LAM=[[vl(f'lam{q}{i}',tuple(np.interp(i/4,[0,.5,1],c) for c in zip(*SAC[q]))) for i in range(5)] for q in range(4)]
nl=132; L=M.p('lam')
for k in range(nl):
    a=k*TAU/nl; m=6; T=np.linspace(0,1,m); R0=37.6+6.6*T**2.2-1.0*np.sin(T*H); z=6.4+28.8*T; da=.07*T**1.5
    for e in range(5):
        i0,i1=e,e+2; G=[]
        for i in range(i0,i1):
            aa=a+da[i]; d=1.05+.5*T[i]; c,s_=math.cos(aa+AX+.5),math.sin(aa+AX+.5); x,y=pt(R0[i],aa); tx,ty=-s_*.14,c*.14
            G.append([(x+tx,y+ty,z[i]),(x+tx+c*d,y+ty+s_*d,z[i]),(x-tx+c*d,y-ty+s_*d,z[i]),(x-tx,y-ty,z[i])])
        L.luoi(G,LAM[int((a/TAU*8+.7*math.sin(k*2.4)*.35)%8)//2%4][e],1,kin=True)
u0,v0,u1,v1=UV['chu']
for a0 in(-1.12+H,1.12+.0+H-0,1.02,-1.02):
    G=[];U=[]
    for i in range(17):
        t=i/16; a=a0+(t-.5)*.86; G.append([(*pt(41.4+.25*0,a),18.6),(*pt(42.2,a),23.6)]); U.append([(u0+(u1-u0)*t,v1),(u0+(u1-u0)*t,v0)])
    S.luoi(G,CHU,1,U)
# ---- hai ong kinh cheo om tuyen ray o hai dau ga, theo tim lech
for d0,d1 in((-28,-95),(28,64)):
    m,k_=17,16; G=[]; ca,sa=math.cos(GR),math.sin(GR)
    for i in range(m):
        t=i/(m-1); w=3.6+4.4*math.sin(t*H)**.8; h=2.4+5*math.sin(t*H)**.8; x,y=tim(d0+(d1-d0)*t); G.append([(x-w*math.cos(k*TAU/k_+t*.9)*sa,y+w*math.cos(k*TAU/k_+t*.9)*ca,RAY+2.2+h*math.sin(k*TAU/k_+t*.9)) for k in range(k_+1)])
    G=np.array(G); T=M.p('ongKinh',trong=1); T.luoi(G,KINH); K=M.p('khungOng')
    for i in range(0,m-1,2):
        for j in range(0,k_,2):
            for P in((G[i][j],G[i+1][j+1],G[i+2][j+2]),(G[i+2][j],G[i+1][j+1],G[i][j+2])): K.ong(P,.17,vl('khung','#24403f'),4)
# ---- ray va tau: chay thang qua ga, lech dong nam tam ga
D=M.p('ray')
for r in range(-212,212,8):
    for d in(-5.2,5.2): D.hop(*tim(r+4,d),RAY,8.05,.3,1.0,BT,GR)
    for d in(-3.1,-1.7,1.7,3.1): D.hop(*tim(r+4,d),RAY,8.05,.14,.18,DEN,GR)
    x,y=tim(r+4); D.hop(x,y,RAY-2.05,8.05,10.9,2.1,BT,GR,day=True); a=math.hypot(x-cx,y-cy)
    if r%32==20 and a>40 and duong.distance(Point(x,y))>2: D.hop(x,y,.1,2.2,3.4,10.4,BT,GR); D.hop(x,y,9,3,9,1.5,BT,GR)
for k in range(4):
    x,y=tim(-112-k*20.2,2.4); D.hop(x,y,RAY+.4,19.6,2.9,3.5,TRANG,GR); D.hop(x,y,RAY+1.7,19.4,3.0,1.1,KTOI,GR); D.hop(x,y,RAY+3.9,18,2.4,.25,XAM,GR); D.hop(x,y,RAY+.7,19.65,2.96,.45,vl('soc','#2f62b5'),GR)
# ---- nua tay nam: quang truong bac tron
V=lambda r0,r1,a0,a1,z,mat,t='nen':M.p(t).phang(q_(r0,r1,H+a0,H+a1),z,mat)
w=1.11; V(46,157,-1.42,1.42,.13,DAS)          # quang truong mo 127 do, hai ben la nha dich vu va bon cay
for i in range(6):                       # bac ngoi
    r=50+i*3.2; z=2.0-.32*i; g=q_(r,r+3.25,H-w*.86,H+w*.86); N.khoi(g,.1,z,DAD,DAS if i%2 else DA)
for a0,a1 in((-1.02,-.40),(.30,1.02)):
    g=q_(74,80,H+a0,H+a1); N.khoi(g,.1,.75,DAD,HANG)
    for k in range(9): a=H+a0+(a1-a0)*(k+.5)/9; M.dat('dua',*pt(77,a),.7,k*2.1,rng.uniform(10,12.5)); [M.dat('buiCay',*pt(77+rng.uniform(-2,2),a+rng.uniform(-.03,.03)),.7,k+j,rng.uniform(1.4,2.1)) for j in range(4)]
g=q_(74,78,H-.13,H+.24); N.khoi(g,.1,.7,DAD,HANG)
for a in(-.09,.03,.14,.21): M.dat('dua',*pt(76,H+a),.7,a*9,11)
for i,r in enumerate(range(81,98,3)): V(r,r+.5,-w,w,.16,DAD)
for k in range(74):
    a=-w+2*w*k/73; V(81,99,a,a+.004,.165,DAD)
    if k%2 and abs(a)>.3: V(81+3*(k%5),84+3*(k%5),a,a+.036,.17,GACH if k%3 else DAD)
for sgn in(-1,1):                         # vanh cho go cong
    a0,a1=sorted((sgn*.40,sgn*1.06)); K=M.p('gian')
    for k in range(61):
        a=H+a0+(a1-a0)*k/60; x,y=pt(103.2,a); K.hop(x,y,4.1,6.6,.22,.28,GO,a+AX,day=True)
    for k in range(56):                   # day leo phu gian theo phoi canh Tu gui
        a=H+a0+(a1-a0)*(k+.5)/56; [M.dat('buiCay',*pt(r_,a),4.2,k,1.9) for j_,r_ in enumerate((101.5,103.9)) if (k*7+j_*3)%5]
    for r in(100.6,105.8): K.luoi([[(*pt(r+d,H+a),z) for a in np.linspace(a0,a1,40)] for d,z in((-.15,3.8),(.15,3.8),(.15,4.1),(-.15,4.1),(-.15,3.8))],GO)
    for k in range(11):
        for r in(100.6,105.8): K.hop(*pt(r,H+a0+(a1-a0)*k/10),.1,.28,.28,3.8,GO)
    for j in range(4):                    # kiosk mai go vien co
        c=((-1.05,-.817,-.575,-.336) if sgn<0 else (.276,.522,.763,1.008))[j]*-1; lo,hi=c-.088,c+.088; p=q_(135.7,143.2,H+lo,H+hi); T=M.p('thuongMai')
        T.khoi(p.buffer(-.5,join_style=2),.1,4.2,KTOI); T.khoi(p,4.2,4.9,TRANG,HANG); T.phang(p,4.2,TRANG,.6); T.phang(p.buffer(-1.0,join_style=2),5.0,GO)
        for r in(136.2,142.7):
            for k in range(4):
                e0,e1=lo+(hi-lo)*(k+.12)/4,lo+(hi-lo)*(k+.92)/4; P,Q=pt(r+(.06 if r>140 else -.06),H+e0),pt(r+(.06 if r>140 else -.06),H+e1); a_,b_,c_,d_=shop(int(rng.integers(0,16))); uv=[(a_,d_),(c_,d_),(c_,b_),(a_,b_)]
                if r<140: uv=[uv[1],uv[0],uv[3],uv[2]]
                T.tu((*P,.3),(*Q,.3),(*Q,4),(*P,4),SHOP,1,uv)
        for k in range(3): M.dat('du',*pt(132.6,H+lo+(hi-lo)*(k+.5)/3),.13,k,1.25,1 if (j+k)%2 else 128)
for k in range(15):                       # lat nen truc giua: vach cheo toi nhu phoi canh quang truong
    for e in(-1,1): a=H+(-.30+k*.043); N.phang(Polygon([pt(100,a),pt(100,a+.005),pt(131,a+e*.10+.004),pt(131,a+e*.10)]),.17,DAD)
for k in range(38): a=H-w+2*w*k/37; abs(a-H)>.32 and N.phang(q_(107,131,a,a+.006),.165,DAD)
for r in(107,115,123,131): V(r,r+.5,-w,w,.165,DAD)
for a0,a1 in((-.33,-.03),(.27,.42)):       # hai ho nuoc truoc truc giua, hang dua mep ngoai (phoi canh Tu gui 30/12/2026)
    p=q_(118,127,H+a0,H+a1); N.khoi(p.buffer(.6,join_style=2),.1,.5,TRANG,TRANG); N.phang(p,.55,NUOC)
    for k in range(max(2,round((a1-a0)*124/7))): M.dat('dua',*pt(129.6,H+a0+(a1-a0)*(k+.5)/max(2,round((a1-a0)*124/7))),.2,k*2,9)
for a0,a1 in((-.62,-.2),(.2,.62)): N.khoi(q_(46.6,49.4,H+a0,H+a1),.1,2.2,TRANG,NUOC)
for k in range(30):                       # o lat vanh ngoai
    a=-w+2*w*k/30; V(134,151,a+.006,a+2*w/30-.006,.16,(GACH,DAD,DAS)[k%3]); V(129.5,133,a+.01,a+2*w/30-.01,.16,(DAD,GACH)[k%2])
for sgn in(-1,1):                         # hai cong trinh dich vu mai doc va bon cay tam giac
    q=[(88,1.905),(89,1.858),(108,1.80),(135,1.845),(135,1.93)][::sgn]; P=[pt(r,sgn*a) for r,a in q]; za=lambda r:1.6+3.6*(r-88)/47; T=M.p('thuongMai')
    for(r0,a0),(r1,a1),A,B in zip(q,q[1:]+q[:1],P,P[1:]+P[:1]): T.tu((*A,.1),(*B,.1),(*B,za(r1)),(*A,za(r0)),KTOI); T.tu((*A,za(r0)-.35),(*B,za(r1)-.35),(*B,za(r1)+.35),(*A,za(r0)+.35),TRANG)
    o=T.dinh([(*p,za(r)+.3) for p,(r,_) in zip(P,q)],XAM); T.i+=[o,o+1,o+2,o,o+2,o+3,o,o+3,o+4]
    b=Polygon([pt(110,sgn*1.96),pt(148,sgn*1.955),pt(148,sgn*2.015),pt(114,sgn*2.005)]); N.khoi(b,.1,.7,TRANG,HANG)
    for k in range(6): M.dat('cay',*pt(117+k*5.5,sgn*1.985),.6,k,rng.uniform(6,8))
# ---- cot hoa vang
Y=M.p('cotHoa')
for k in range(13): a=k*TAU/13; Y.ong([(.35*math.cos(a),.35*math.sin(a),0),(.45*math.cos(a+.6),.45*math.sin(a+.6),4.6),(1.5*math.cos(a+.9),1.5*math.sin(a+.9),7),(4.3*math.cos(a+1),4.3*math.sin(a+1),8.5)],[.13,.1,.09,.07],VANG,4)
for k in range(10):
    a=k*TAU/10; r=3.6; 
    for j in range(8): b=j*TAU/8; Y.ong([(r*math.cos(a),r*math.sin(a),8.5),(r*math.cos(a)+1.3*math.cos(b),r*math.sin(a)+1.3*math.sin(b),8.75)],.06,VANG,3)
    Y.ong([(r*math.cos(a)+1.3*math.cos(j*TAU/10),r*math.sin(a)+1.3*math.sin(j*TAU/10),8.75) for j in range(11)],.08,VANG,3)
for p in COTV: M.dat('cotHoa',*p,5.7,p[0],(.9,.9,.8))
for a in(-1.0,-.72,-.12,.26,.62,1.0): M.dat('cotHoa',*pt(51.5,H+a),.1,a*3,(1.15,1.15,1.1))
# ---- cay vien, nguoi, xe, den
for k in range(74):
    a=k*TAU/74; p=Point(pt(153.6,a))
    if duong.distance(p)<2.5: continue
    N.khoi(p.buffer(1.1,4),.1,.5,TRANG,HANG); M.dat('cay' if k%3 else 'cay2',p.x,p.y,.3,k*1.3,rng.uniform(7,10))
    if k%3==0: M.dat('den',*pt(156,a),.1,a+AX,1)
n=0
while n<360:
    r=rng.uniform(47,152); a=rng.uniform(0,TAU); p=Point(pt(r,a)); al=(a+H)%TAU-H
    if duong.contains(p) or 72<r<150 and .15<abs(al)<1.56 or 85<r<150 and 1.78<abs(al)<2.03 or 134<r<145: continue
    M.dat('nguoi',p.x,p.y,.18,a,rng.uniform(.9,1.08),int(rng.integers(1,9))); n+=1
for k in range(16):
    a=-NH+.2+k*(2*NH-.4)/15+rng.uniform(-.04,.04); M.dat('xe',*pt(60.6 if k%2 else 67.4,a),.16,a+AX+H/2+(0 if k%2 else H),1,int(rng.integers(1,9)))
for s in(-1,1):
    for k in range(5): r=84+k*14; M.dat('xe',*pt(r,s*NH+(.022 if k%2 else -.022)),.16,s*NH+AX+(H if k%2 else 0),1,int(rng.integers(1,9)))
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'a1.bin')
