"""Nam Mekong Grand Plaza: khoi theo mat bang tang, mat dung theo phoi canh va bang mau cua chu dau tu."""
from bo import *
import sys
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/'); J=lambda f:json.load(open(R+f)); W=lambda y:540-y
ct=J('chan-thap.json'); M=MoHinh((478,265)); vl=M.vl; caycoi(M); rng=np.random.default_rng(11)
KEM=vl('kem','#d9bb97'); NAU=vl('nau','#97765f'); NAUD=vl('nauDam','#6f5446'); HONG=vl('hong','#d6aa8b'); TOI=vl('toi','#241d1a'); KINH=vl('kinh','#2c3a40',8); REM=vl('rem','#cfc6b8',8); TRANG=vl('trang','#ece7dd'); LAN=vl('lanCan','#5e8287',1); KLT=vl('kinhTrang','#d5dbdc',1); CO=vl('hang','#3f5a2a',6); DA=vl('da','#a3a099',4); DAD=vl('daDam','#5b5a5a',4); SAN=vl('sanMai','#8a857c'); NUOC=vl('nuoc','#1c9db0',3); TIM=vl('hongSan','#c886b0'); SHOP=vl('shop','#ffffff',5); DEN=vl('bienDen','#17130f'); VANG=vl('mai','#c58a3e'); COI=vl('co','#58743a',6); GO=vl('go','#a9794f',7)
H=3.6; Z=lambda f:10+(f-3)*H
# ---- mo-dun mat dung: rong 3.3, cao 3.6, mat ngoai o y=0, huong ra ngoai la -y
def oN():
    L=M.p('oNau'); 
    L.tu((-1.05,.55,0),(.1,.55,0),(.1,.55,H),(-1.05,.55,H),TOI,.6)               # lo gia lui
    L.tu((-.95,.5,.1),(.0,.5,.1),(.0,.5,2.5),(-.95,.5,2.5),KINH,.8)
    L.hop(-.48,.2,0,1.16,.75,.16,NAU,ao=.8); L.hop(-.48,-.1,.16,1.12,.05,.95,LAN); L.hop(-.5,-.12,1.1,1.14,.09,.06,NAUD)
    L.tu((.28,.0,0),(1.46,.0,0),(1.46,.0,H),(.28,.0,H),NAUD,.95)
    L.tu((.42,-.03,.75),(1.3,-.03,.75),(1.3,-.03,2.75),(.42,-.03,2.75),REM); L.hop(.86,-.03,.6,1.04,.2,.12,NAU)
    return L
oN(); L=M.p('oNauCay',vua=1); L.hop(-.5,-.25,0,1.25,.5,.75,NAUD); L.hop(-.5,-.3,.7,1.2,.6,.45,CO)
L=M.p('cotNau'); L.hop(0,.0,0,.44,1.0,1,NAU); L=M.p('cotManh'); L.hop(0,.05,0,.22,.62,1,NAU)
L=M.p('oKem'); L.tu((-1.65,0,0),(1.65,0,0),(1.65,0,H),(-1.65,0,H),KEM); L.tu((-.75,-.02,0),(-.02,-.02,0),(-.02,-.02,H),(-.75,-.02,H),NAU,.95); L.tu((.0,-.04,.55),(.78,-.04,.55),(.78,-.04,2.85),(.0,-.04,2.85),KINH); L.hop(.4,-.1,.35,.95,.3,.2,HONG); L.hop(-.4,-.03,1.4,.6,.06,1.2,REM)
L=M.p('oKemCay',vua=1); L.hop(.4,-.32,0,.9,.55,.5,HONG); L.hop(.4,-.32,.5,.85,.55,.45,CO)
L=M.p('oBan'); L.tu((-1.65,.1,0),(1.65,.1,0),(1.65,.1,H),(-1.65,.1,H),NAUD,.65); L.tu((-1.3,.07,.12),(1.2,.07,.12),(1.2,.07,2.7),(-1.3,.07,2.7),KINH,.85)
L.hop(0,-.75,-.2,3.3,1.7,.62,TRANG,day=True); L.hop(0,-1.55,.42,3.3,.05,.62,LAN); L.hop(0,-1.55,1.02,3.3,.09,.06,TRANG)
L=M.p('oBanCay',vua=1); L.hop(0,-1.35,.4,2.6,.6,.85,CO); L.hop(.3,-1.66,.05,1.7,.16,.9,CO)
L=M.p('oKinh'); L.tu((-1.65,-.05,0),(1.65,-.05,0),(1.65,-.05,H),(-1.65,-.05,H),KLT); L.hop(0,-.1,0,3.3,.2,.3,KEM)
def bo_mat(khung,B,kieu):
    t,r,c,xo=ct['khoi'][khung]['tam'],ct['khoi'][khung]['rong'],ct['khoi'][khung]['cao'],rad(ct['khoi'][khung]['xoay'])
    tr=lambda x,y:(t[0]+(x-.5)*r*math.cos(xo)-(.5-y)*c*math.sin(xo),W(t[1])+(x-.5)*r*math.sin(xo)+(.5-y)*c*math.cos(xo))
    S=M.p('than'); cao=lambda x,y:max([b[4] for b in B if b[0]<x<b[2] and b[1]<y<b[3]] or [0])
    for bi,(x0,y0,x1,y1,F) in enumerate(B):
        poly=Polygon([tr(x0,y1),tr(x1,y1),tr(x1,y0),tr(x0,y0)])
        S.phang(poly,Z(F+1)+.02,SAN,.9)
        for ca in range(4):   # 0 nam,1 dong,2 bac,3 tay
            ngang=ca%2==0; a0,a1=(x0,x1) if ngang else (y0,y1); co={0:y1,1:x1,2:y0,3:x0}[ca]; dv=(.4/c if ngang else .4/r)*(1 if ca<2 else -1)
            cut=sorted({a0,a1,*(q for b in B for q in((b[0],b[2]) if ngang else (b[1],b[3])) if a0<q<a1)}); sp=[]
            for p,q in zip(cut,cut[1:]):
                m=(p+q)/2; h=cao(m,co+dv) if ngang else cao(co+dv,m)
                if sp and sp[-1][2]==h: sp[-1][1]=q
                else: sp.append([p,q,h])
            for p,q,h in sp:
                if h>=F: continue
                f0=max(3,h+1); A,Bq=(tr(p,co),tr(q,co)) if ngang else (tr(co,p),tr(co,q))
                if ca in(1,2): A,Bq=Bq,A
                if ca==1: pass
                dx,dy=Bq[0]-A[0],Bq[1]-A[1]; Lm=math.hypot(dx,dy); g=math.atan2(dy,dx)
                n=max(1,round(Lm/3.3)); s=Lm/n/3.3; ux,uy=dx/Lm,dy/Lm; nx,ny=uy,-ux
                # chac chan phap tuyen huong ra ngoai
                mid=((A[0]+Bq[0])/2+nx*.5,(A[1]+Bq[1])/2+ny*.5)
                if poly.contains(Point(mid)): A,Bq=Bq,A; g+=math.pi; ux,uy=-ux,-uy; nx,ny=-nx,-ny
                st0=kieu(bi,ca,(p+q)/2,F)
                for k in range(n):
                    d=(k+.5)*Lm/n; X,Y=A[0]+ux*d,A[1]+uy*d; st=st0
                    if st0=='N' and kieu(bi,ca,None,F)=='goc' and Lm-d<4.5: st='K'
                    if st0=='N' and kieu(bi,ca,None,F)=='goc2' and d<4.5: st='K'
                    for f in range(f0,F+1):
                        z=Z(f); t3=(s,1,1)
                        if st=='N':
                            M.dat('oNau',X,Y,z,g,t3)
                            hang=f in(8,15,22) and F==30 and n>9 and n*.18<k<n*.72
                            if hang: 
                                M.dat('oNauCay',X,Y,z,g,(2.4*s,1.5,1.5))
                            elif rng.random()<.16: M.dat('oNauCay',X,Y,z,g,t3)
                        elif st=='K':
                            M.dat('oKinh' if f>F-3 and F==30 else 'oKem',X,Y,z,g,t3)
                            if f<=F-3 and rng.random()<.4: M.dat('oKemCay',X,Y,z,g,t3)
                        else:
                            M.dat('oBan',X,Y,z,g,t3)
                            if rng.random()<.62: M.dat('oBanCay',X,Y,z,g,(s*rng.uniform(.5,1),1,rng.uniform(.7,1.4)))
                    if st=='N':
                        e=(k+.5)*Lm/n; zz=(1,1,(F-f0+1)*H)
                        for o,ten in((-1.4*s,'cotNau'),(.2*s,'cotManh')): M.dat(ten,X+ux*o,Y+uy*o,Z(f0),g,(1,1,1) if 0 else (1,1,zz[2]))
                # goc, diem mai
                for E in(A,Bq): S.hop(E[0],E[1],Z(f0),.7,.7,(F-f0+1)*H+1.0,KEM if st0=='K' else NAU,g)
                S.hop((A[0]+Bq[0])/2+nx*.1,(A[1]+Bq[1])/2+ny*.1,Z(F+1)-.35,Lm+.6,.9,1.35,KEM if F==30 or st0=='K' else NAU,g)
                if F<30 and Lm>5:   # vuon bac thang
                    S.hop((A[0]+Bq[0])/2-nx*1.2,(A[1]+Bq[1])/2-ny*1.2,Z(F+1),Lm-1.6,1.4,1.0,NAUD,g); S.hop((A[0]+Bq[0])/2-nx*1.2,(A[1]+Bq[1])/2-ny*1.2,Z(F+1)+1,Lm-1.8,1.3,.6,CO,g)
                    for k in range(int(Lm/4)): d=2+k*4+rng.uniform(-.8,.8); M.dat('cay2' if k%2 else 'cay',A[0]+ux*d-nx*1.4,A[1]+uy*d-ny*1.4,Z(F+1)+.8,rng.uniform(0,6),rng.uniform(3,5))
        if F==30 and (x1-x0)*r>8 and (y1-y0)*c>14:   # khung gian mai
            z=Z(31)+.9; mx,my=(x0+x1)/2,(y0+y1)/2; a,b=(x1-x0)*r,(y1-y0)*c; O=tr(mx,my); cc,ss=math.cos(xo),math.sin(xo)
            q=lambda u,v:(O[0]+u*cc-v*ss,O[1]+u*ss+v*cc)
            for v in np.arange(-b/2+.5,b/2,2.4):
                for u in(-a/2+.3,): 
                    if kieu(bi,3,None,F)=='san': S.hop(*q(u,v),z,.22,.3,4.4,TRANG,xo)
            for v in np.arange(-b/2+3,b/2-2,5):
                M.dat('cay',*q(rng.uniform(-a/4,a/4),v),z-.6,rng.uniform(0,6),rng.uniform(3.5,5))
            S.phang(Polygon([q(-a/2+1.5,-b/2+1.5),q(a/2-1.5,-b/2+1.5),q(a/2-1.5,b/2-1.5),q(-a/2+1.5,b/2-1.5)]),z-.55,COI,.9)
    return tr,xo
def khung_kem(tr,xo,x0,y0,x1,y1,r,c):
    """Khung goc mau kem tren mai canh nam"""
    S=M.p('than'); mx,my=(x0+x1)/2,(y0+y1)/2; O=tr(mx,my); a,b=(x1-x0)*r,(y1-y0)*c; cc,ss=math.cos(xo),math.sin(xo); q=lambda u,v:(O[0]+u*cc-v*ss,O[1]+u*ss+v*cc); z=Z(31)
    for u in(-a/2,-a/6,a/6,a/2):
        for v in(-b/2,b/2): S.hop(*q(u,v),z,.9,.9,7.2,KEM,xo)
    for v in(-b/2,b/2): S.hop(*q(0,v),z+6.4,a+.9,1.0,1.0,KEM,xo,day=True); S.hop(*q(0,v),z+3.4,a,.4,.35,KEM,xo,day=True)
    for u in(-a/2,a/2): S.hop(*q(u,0),z+6.4,1.0,b,1.0,KEM,xo,day=True)
    for u in np.linspace(-a/2+1,a/2-1,9): S.hop(*q(u,0),z+6.7,.2,b,.35,KEM,xo,day=True)
g1=[(-.004,.05,.155,.39,30),(-.004,.37,.155,.86,30),(-.004,.86,.155,1.003,30),(.155,.36,.30,.49,24),(.155,.49,.305,.86,30),(.155,.86,.315,1.003,30),(.155,.05,.27,.18,29),(.27,.05,.39,.333,29),(.39,.05,.50,.333,28),(.50,.05,.69,.19,26),(.50,.19,.69,.333,28),(.69,.05,.845,.19,26),(.845,.05,.985,.30,25),(.845,.30,.985,.585,23),(.69,.365,.845,.615,23)]
g2=[(-.003,-.003,.53,.187,27),(.53,-.003,.655,.187,28),(.655,-.003,.815,.175,29),(.815,-.003,.972,.42,30),(.815,.42,.985,.80,30),(.815,.80,.985,.98,30),(.67,.415,.815,.80,30),(.655,.80,.815,.98,30),(.325,.187,.45,.37,28),(.45,.187,.55,.37,29),(.55,.187,.66,.36,30),(-.003,.187,.155,.335,26),(-.003,.335,.155,.56,23),(.155,.41,.33,.56,23),(-.003,.56,.345,.715,24),(.165,.715,.345,.785,24)]
def k1(b,ca,m,F):
    if m is None: return 'goc' if b in(2,) and ca==3 else 'goc' if b==5 and ca==1 else 'san' if b in(0,1,2) and ca==3 else ''
    if b in(2,5) and ca==0: return 'K'
    if F<=26: return 'B' if not(b in(9,11) and ca==2) else 'N'
    return 'N'
def k2(b,ca,m,F):
    if m is None: return 'san' if b in(3,4) and ca==1 else ''
    if b in(5,7): return 'K' if ca in(0,1,3) else 'N'
    if F<=27: return 'B' if not(b==0 and ca==2) else 'N'
    return 'N'
# k mat 'san': gian lam tren mai canh tay G1; doi voi G2 dung canh dong
tr1,x1=bo_mat('g1',g1,k1); tr2,x2=bo_mat('g2',g2,k2); K=ct['khoi']
khung_kem(tr1,x1,.0,.87,.31,1.0,K['g1']['rong'],K['g1']['cao']); khung_kem(tr2,x2,.66,.82,.98,.975,K['g2']['rong'],K['g2']['cao'])
S=M.p('than')
# ---- cau noi tang 20
A=np.array(tr1(.93,.50)); B=np.array(tr2(.10,.47)); d=B-A; Lc=np.hypot(*d); g=math.atan2(d[1],d[0]); m=(A+B)/2; z=Z(20)
S.hop(*m,z-1.1,Lc+4,7.5,1.1,NAUD,g,day=True); S.hop(*m,z-1.6,Lc+4,5,.5,VANG,g,day=True)
nn=np.array([-math.sin(g),math.cos(g)])
for sgn in(-1,1):
    S.hop(*(m+nn*sgn*3.6),z,Lc+4,.25,1.3,HONG,g); S.hop(*(m+nn*sgn*2.6),z,Lc,1.2,.8,CO,g)
for k in range(8): e=A+d*(k+.5)/8; M.dat('cay',*(e+nn*(1.8 if k%2 else -1.8)),z,k,4.2)
# ---- khoi de hai tang
from shapely.geometry import box as hb
de=ops.unary_union([affinity.translate(affinity.rotate(hb(-w/2-.1,-h/2-.1,w/2+.1,h/2+.1),xo,origin=(0,0)),x,W(y)) for x,y,w,h,xo,*_ in ct['khoiDe']['hop']]); 
r=J('ranh-du-an.json')['diem']; rr=math.radians(11.0623736); mx=111412.84*math.cos(rr)-93.5*math.cos(3*rr); my=111132.92-559.82*math.cos(2*rr)+1.175*math.cos(4*rr)
lo=Polygon([(480+(b-106.6883557)*mx,270+(a-11.0623736)*my) for a,b in r])
chan=ops.unary_union([Polygon([t(b[0],b[3]),t(b[2],b[3]),t(b[2],b[1]),t(b[0],b[1])]) for t,B_ in((tr1,g1),(tr2,g2)) for b in B_])
lk=LineString([tr1(.9,.35),tr2(.08,.35)]).buffer(5,cap_style=2)
de=ops.unary_union([de.buffer(-1).buffer(1,join_style=2),chan.buffer(1.4,join_style=2),lk]).intersection(lo.buffer(-.4)); de=de.buffer(1.6,join_style=2).buffer(-1.6,join_style=2).simplify(1.9)
print('de',de.geom_type,round(de.area),[len(g.exterior.coords) for g in getattr(de,'geoms',[de])])
L=M.p('de'); L.phang(de,10.05,SAN,.95)
def mat_de(P,Q,poly):
    dx,dy=Q[0]-P[0],Q[1]-P[1]; Lm=math.hypot(dx,dy)
    if Lm<1.2: 
        L.tu((*P,0),(*Q,0),(*Q,10.6),(*P,10.6),HONG,.9); return
    g=math.atan2(dy,dx); ux,uy=dx/Lm,dy/Lm; nx,ny=uy,-ux
    if poly.contains(Point((P[0]+Q[0])/2+nx*.3,(P[1]+Q[1])/2+ny*.3)): nx,ny=-nx,-ny
    n=max(1,round(Lm/6.4)); s=Lm/n
    at=lambda d,o:(P[0]+ux*d+nx*o,P[1]+uy*d+ny*o)
    L.tu((*P,0),(*Q,0),(*Q,10),(*P,10),TOI,.7)
    lat=(ux*ny-uy*nx)>0
    for k in range(n):
        c=(k+.5)*s
        for z0,z1 in((.35,4.0),(5.5,9.1)):
            u0,v0,u1,v1=shop(int(rng.integers(0,8))+(8 if z0>5 else 0)); a,b=at(k*s+.5,.05),at((k+1)*s-.5,.05); uv=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]
            if lat: uv=[uv[1],uv[0],uv[3],uv[2]]
            L.tu((*a,z0),(*b,z0),(*b,z1),(*a,z1),SHOP,1,uv)
        L.hop(*at(c,.25),4.05,s-1,.5,.75,DEN,g,day=True)
        for j in(1,2): L.hop(*at(k*s+j*s/3,.12),.3,.12,.2,8.9,NAUD,g)
    for k in range(n+1): L.hop(*at(k*s,.45),0,1.0,1.3,10.2,HONG,g)
    L.hop(*at(Lm/2,.5),4.85,Lm,1.2,.6,HONG,g,day=True); L.hop(*at(Lm/2,.55),9.2,Lm+1,1.6,1.1,HONG,g,day=True); L.hop(*at(Lm/2,.8),10.3,Lm,.08,1.0,LAN,g)
    if Lm>9:
        L.hop(*at(Lm/2,-1.3),10.05,Lm-3,1.5,.55,CO,g)
        for k in range(int(Lm/5)): M.dat('buiCay',*at(3+k*5,-1.6),10.4,k,1.8)
for g in getattr(de,'geoms',[de]):
    for r in(g.exterior,*g.interiors):
        c=list(r.coords)
        for P,Q in zip(c,c[1:]): mat_de(P,Q,g)
# ---- san trong ranh
r=J('ranh-du-an.json')['diem']; rr=math.radians(11.0623736); mx=111412.84*math.cos(rr)-93.5*math.cos(3*rr); my=111132.92-559.82*math.cos(2*rr)+1.175*math.cos(4*rr)
lo=Polygon([(480+(b-106.6883557)*mx,270+(a-11.0623736)*my) for a,b in r]); print('lo',round(lo.area),'de trong lo',round(de.intersection(lo).area/de.area,3))
gr=lambda x,y:(394.4+.307*x-.0551*y,W(172.52+.05333*x+.2899*y)); pc=gr(330,324); mo=lo.buffer(1.5).difference(de)
G=M.p('san'); G.phang(mo,.12,DA)
for k in range(9):
    b=Point(pc).buffer(13+k*4.4,48).difference(Point(pc).buffer(11.2+k*4.4,48)).intersection(mo); G.phang(b,.15,DAD if k%2 else vl('daSang','#c6c3bb',4))
def tron(p,r,z,h,mv,mt): G.khoi(Point(p).buffer(r,24),z,z+h,mv,mt)
tron(pc,10.2,.1,.55,TRANG,TRANG); tron(pc,9.4,.3,.5,NUOC,NUOC)
F=M.p('phun',nho=1); PH=vl('tiaNuoc','#e9f7ff',7)
for q,R0,h in((36,6.5,4.0),(18,3,7.5)):
    for j in range(q):
        a=j*TAU/q; F.ong([(pc[0]+(R0*(1-t*.8))*math.cos(a),pc[1]+(R0*(1-t*.8))*math.sin(a),.8+4*h*t*(1-t)) for t in np.linspace(0,1,7)],.05,PH,3)
for x,y,R1 in((228,272,7.4),(444,349,6.4),(287,406,5.3),(413,411,5.3)):
    p=gr(x,y); tron(p,R1,.14,.05,TIM,TIM); tron(p,R1*.72,.15,.09,vl('hongNhat','#e2b3cf'),vl('hongNhat')); tron(p,R1*.42,.2,.6,TRANG,COI); M.dat('cay',*p,.7,x,6)
    for k in range(6): M.dat('buiCay',p[0]+R1*.25*math.cos(k),p[1]+R1*.25*math.sin(k),.7,k,1.3)
for k,(x,y) in enumerate([(211,253),(250,231),(260,265),(237,308),(274,298),(264,367),(369,396),(392,377),(433,388),(462,325),(445,441),(241,427)]):
    p=gr(x,y); tron(p,1.1,.12,.4,TRANG,COI); M.dat('dua',*p,.4,k*1.7,8.5+k%3)
c=np.array(lo.buffer(-1.3).exterior.coords); Ls=LineString(c)
for k in range(int(Ls.length/8.5)):
    p=Ls.interpolate(k*8.5)
    if de.distance(p)>2.6 and Point(pc).distance(p)>30 or de.distance(p)>2.6 and k%2: tron((p.x,p.y),.9,.12,.25,TRANG,COI); M.dat('cay' if k%2 else 'cay2',p.x,p.y,.2,k,rng.uniform(6.5,8.5))
ao=[1,2,3,4,5,6,7,8]
n=0
while n<130:
    p=(rng.uniform(420,540),rng.uniform(190,340))
    if mo.contains(Point(p)) and Point(pc).distance(Point(p))>11: M.dat('nguoi',*p,.15,rng.uniform(0,6),rng.uniform(.9,1.08),int(rng.choice(ao))); n+=1
for k in range(9):
    a=rng.uniform(0,TAU); p=(pc[0]+15*math.cos(a),pc[1]+15*math.sin(a))
    if mo.contains(Point(p)): M.dat('du',*p,.15,a,1.1,1 if k%2 else 128)
M.xuat(sys.argv[1] if len(sys.argv)>1 else 'nmk.bin')
