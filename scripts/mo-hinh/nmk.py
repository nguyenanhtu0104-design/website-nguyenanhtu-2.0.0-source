"""Nam Mekong Grand Plaza: khoi theo mat bang tang, mat dung theo phoi canh va bang mau cua chu dau tu."""
from banve import *
import sys
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/'); J=lambda f:json.load(open(R+f)); W=lambda y:540-y
ct=J('chan-thap.json'); M=MoHinh((478,265)); vl=M.vl; caycoi(M); rng=np.random.default_rng(11)
KEM=vl('kem','#d9bb97'); NAU=vl('nau','#97765f'); NAUD=vl('nauDam','#6f5446'); HONG=vl('hong','#d6aa8b'); TOI=vl('toi','#241d1a'); KINH=vl('kinh','#2c3a40',8); REM=vl('rem','#cfc6b8',8); TRANG=vl('trang','#ece7dd'); LAN=vl('lanCan','#5e8287',1); KLT=vl('kinhTrang','#d5dbdc',1); CO=vl('hang','#3f5a2a',6); DA=vl('da','#a3a099',4); DAD=vl('daDam','#5b5a5a',4); SAN=vl('sanMai','#8a857c'); NUOC=vl('nuoc','#1c9db0',3); TIM=vl('hongSan','#c886b0'); SHOP=vl('shop','#ffffff',5); DEN=vl('bienDen','#17130f'); VANG=vl('mai','#c58a3e'); COI=vl('co','#58743a',6); GO=vl('go','#a9794f',7)
H=3.6; Z=lambda f:10+(f-3)*H
# ---- mo-dun mat dung: rong 3.3, cao 3.6, mat ngoai o y=0, huong ra ngoai la -y
mo_cua(M,'cs',.65,2.75,KINH,HONG); mo_cua(M,'csNho',1.3,2.4,KINH,HONG,False)
L=M.p('cs'); L.hop(0,-.08,.38,1.12,.24,.22,HONG); L.tu((-.12,-.07,.7),(.2,-.07,.7),(.2,-.07,2.7),(-.12,-.07,2.7),REM)
L=M.p('ban'); L.tu((-.5,0,0),(.5,0,0),(.5,0,H),(-.5,0,H),TOI,.8); L.tu((-.42,-.03,.1),(.3,-.03,.1),(.3,-.03,2.65),(-.42,-.03,2.65),KINH); L.hop(0,-.5,-.12,1,1,.2,NAU,day=True); L.hop(0,-.96,.08,1,.05,1.0,LAN); L.hop(0,-.97,1.08,1,.08,.07,NAUD)
L=M.p('banT'); L.tu((-.5,0,0),(.5,0,0),(.5,0,H),(-.5,0,H),NAUD,.7); L.tu((-.45,-.03,.1),(.42,-.03,.1),(.42,-.03,2.7),(-.45,-.03,2.7),KINH); L.hop(0,-.56,-.2,1.02,1.16,.55,TRANG,day=True); L.hop(0,-1.1,.35,1.02,.05,.7,LAN); L.hop(0,-1.1,1.05,1.02,.08,.06,TRANG)
L=M.p('cayBan',vua=1); L.hop(0,0,0,1,.5,.75,CO); L.hop(.1,-.28,-.45,.7,.14,.7,CO)
def bo_mat(khung,B,kieu,loi):
    """khung: g1|g2; B: o giat cap (x0,y0,x1,y1,tang cuoi); loi: o loi thang (px,tang cuoi). Duong bao va cua doc tu mat bang tang dien hinh (nmk-tang.json)."""
    t,r,c,xo=ct['khoi'][khung]['tam'],ct['khoi'][khung]['rong'],ct['khoi'][khung]['cao'],rad(ct['khoi'][khung]['xoay'])
    tr=lambda x,y:(t[0]+(x-.5)*r*math.cos(xo)-(.5-y)*c*math.sin(xo),W(t[1])+(x-.5)*r*math.sin(xo)+(.5-y)*c*math.cos(xo))
    D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nmk-tang.json')))[khung]; ww,hh=D['ww'],D['hh']; q=lambda x,y:tr(x/ww,y/hh); S=M.p('than'); U=ops.unary_union
    P0=Polygon([q(*p) for p in D['v']]).buffer(0); o=lambda x0,y0,x1,y1:Polygon([tr(x0,y1),tr(x1,y1),tr(x1,y0),tr(x0,y0)]); OB=[(o(*b[:4]).buffer(.35,join_style=2),b[4]) for b in B]+[(o(b[0]/ww,b[1]/hh,b[2]/ww,b[3]/hh),b[4]) for b in loi]
    VE={'T':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}; vec=lambda v:np.array((v[0]*math.cos(xo)+v[1]*math.sin(xo),v[0]*math.sin(xo)-v[1]*math.cos(xo))); mo=[]
    for k,s in D['mo'].items():
        for e in s.split(','): l,a,b=e.split(); a,b,z=float(a),float(b),float(k[1:]); n=vec(VE[k[0]]); mo.append((l,np.array(q(a,z) if k[0] in'TD' else q(z,a)),np.array(q(b,z) if k[0] in'TD' else q(z,b)),n))
    moc=sorted({x[1] for x in OB}); tu=3; dem=0
    for F in moc:
        P=P0.intersection(U([p for p,f in OB if f>=F])).buffer(-.4,join_style=2).buffer(.4,join_style=2); tren=P0.intersection(U([p for p,f in OB if f>F]+[Polygon()])).buffer(-.4,join_style=2).buffer(.4,join_style=2); za,zb=Z(tu),Z(F+1); ho_=[]; dat=[]; da=[]
        for l,a,b,n in mo:
            m=(a+b)/2; vo=P.boundary; g_=vo.interpolate(vo.project(Point(m))); lech=np.array((g_.x,g_.y))-m; u=(b-a)/np.hypot(*(b-a))
            if np.hypot(*lech)>1.9 or abs(lech@u)>.25 or P.contains(Point(m+lech+n*.4)) or not P.contains(Point(m+lech-n*.8)): continue
            m=m+n*(lech@n); w=float(np.hypot(*(b-a))); an=math.atan2(n[0],-n[1]); tx=np.array((math.cos(an),math.sin(an))); da.append((m,w,tx)); dem+=1; st=kieu(m,n,F,P)
            if l in'BT': 
                e=lambda s_,o_:tuple(m+tx*s_+n*o_); sau=1.25; ho_.append(Polygon([e(-w/2,.4),e(w/2,.4),e(w/2,-sau),e(-w/2,-sau)])); bac=l=='T' or st=='B'; dat.append(('banT' if bac else 'ban',m-n*sau,an,(w,sau,1),m,n,tx,w,st))
            else: dat.append(('cs' if l=='W' else 'csNho',m,an,(max(.8,w-.7) if l=='W' else .75,1,1),m,n,tx,w,st))
        T=P.difference(U(ho_)) if ho_ else P
        for T1 in getattr(T,'geoms',None) or [T]:
            if T1.area<6: continue
            for A,b,d,a in canh(orient(T1),.02):
                n=np.array((math.sin(a),-math.cos(a))); m=(np.array(A)+b)/2; khe=P.contains(Point(m+n*3)); st=kieu(m,n,F,P); S.tu((*A,za),(*b,za),(*b,zb),(*A,zb),NAUD if khe else KEM if st=='K' else NAU,.8 if khe else 1)
                trong=U(ho_).distance(Point(m))>.6 if ho_ else True      # canh moi lo ra o tang giat: chia cua deu
                if d>3.2 and trong and not khe and min((np.hypot(*(m-x[0]))-x[1]/2-d/2 for x in da),default=9)>-.6:
                    k=max(1,round(d/3.6)); tx=np.array((math.cos(a),math.sin(a))); [dat.append(('cs',np.array(A)+tx*d*(j+.5)/k,a,(1.6,1,1),np.array(A)+tx*d*(j+.5)/k,n,tx,1.6,st)) for j in range(k)]
        for ten,p,an,s3,m,n,tx,w,st in dat:
            for f in range(tu,F+1):
                M.dat('kinhK' if st=='K' and f>27 and ten=='cs' else ten,*p,Z(f),an,s3)
                if ten in('ban','banT'):
                    hang=ten=='ban' and f in(8,15,22) and st=='N' and khung=='g1'
                    if hang or rng.random()<(.5 if ten=='banT' else .16): e=m+n*(-.35 if ten=='ban' else .05); M.dat('cayBan',*e,Z(f)+(.35 if ten=='ban' else .3),an,(w*(1 if hang else rng.uniform(.45,.95)),1.3 if hang else 1,1.5 if hang else rng.uniform(.8,1.3)))
            if st!='B': [S.hop(*(m+tx*(w/2+.12)*s_+n*.12),za,.26,.62,zb-za+(.9 if F==30 else .3),KEM if st=='K' else NAU if ten=='ban' else NAUD,an) for s_ in(-1,1)]
        # mai, vuon bac thang
        ro=P.difference(tren.buffer(.05)); 
        for g_ in getattr(ro,'geoms',None) or [ro]:
            if g_.is_empty or g_.area<5: continue
            S.phang(g_,zb+.02,SAN); trong=g_.buffer(-.5); 
            for A,b,d,a in [e for p_ in (getattr(P,'geoms',None) or [P]) for e in canh(orient(p_),.6)]:
                m=((A[0]+b[0])/2,(A[1]+b[1])/2)
                if g_.distance(Point(m))<.3: S.hop(m[0]-math.sin(a)*.1,m[1]+math.cos(a)*.1,zb-.35,d+.3,.75,1.4,KEM if F==30 else NAU,a)
            if F<30 and not trong.is_empty:
                v=trong.intersection(P.boundary.buffer(2.6)); S.khoi(v.buffer(-.1),zb,zb+.7,NAUD,CO); rai_cay(M,trong,int(trong.area/16)+1,rng,(2.6,5),zb+.5,ten=('cay','cay2','buiCay'))
            elif F==30 and not trong.is_empty: S.phang(trong,zb+.05,COI,.9); rai_cay(M,trong.buffer(-1),int(trong.area/45)+1,rng,(3,5),zb+.1,ten=('cay','buiCay'))
        if F==30:
            for A,b,d,a in canh(orient(max(getattr(P,'geoms',[P]),key=lambda g_:g_.area)),14):     # gian lam trang tren mai canh dai
                n=np.array((math.sin(a),-math.cos(a)))
                if abs(n@vec((1,0)))>.9 and (n@vec((1,0))<0)==(khung=='g1'):
                    ux=np.array((math.cos(a),math.sin(a))); [S.hop(*(np.array(A)+ux*s_-n*.3),zb+.9,.22,.3,4.4,TRANG,a) for s_ in np.arange(.5,d,1.9)]; S.hop(*((np.array(A)+b)/2-n*.3),zb+5.2,d,.35,.3,TRANG,a,day=True)
        tu=F+1
    for x0,y0,x1,y1,F in loi: S.khoi(orient(o((x0+30)/ww,(y0+30)/hh,(x1-30)/ww,(y1-30)/hh)),Z(F+1),Z(F+1)+3.6,NAUD,SAN)
    print(khung,'tang dien hinh',round(P0.area),'m2, mo',dem); return tr,xo
L=M.p('kinhK'); L.hop(0,-.06,.1,1.5,.2,H-.2,KLT); L.hop(0,-.12,0,1.55,.3,.25,KEM)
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
def kieu(khung,B):
    """K: dau canh nam mau kem; B: canh giat cap, ban cong trang; N: mat nau"""
    t,r,c,xo=ct['khoi'][khung]['tam'],ct['khoi'][khung]['rong'],ct['khoi'][khung]['cao'],rad(ct['khoi'][khung]['xoay'])
    def k(m,n,F,P):
        dx,dy=m[0]-t[0],m[1]-W(t[1]); x=(dx*math.cos(xo)+dy*math.sin(xo))/r+.5; y=.5-(-dx*math.sin(xo)+dy*math.cos(xo))/c; ny=-(-n[0]*math.sin(xo)+n[1]*math.cos(xo))
        dai=x<.32 if khung=='g1' else x>.64
        if dai and (y>.955 or ny>.7 and y>.8): return 'K'
        return 'N' if dai or ny<-.7 and y<.1 else 'B'
    return k
tr1,x1=bo_mat('g1',g1,kieu('g1',g1),[(250,320,515,680,30),(1195,320,1460,680,25),(246,1560,320,1800,30)]); tr2,x2=bo_mat('g2',g2,kieu('g2',g2),[(320,335,655,790,26),(1330,335,1667,790,30),(1600,1455,1672,1610,30)]); K=ct['khoi']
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
