"""Tien ich quanh The Alto theo sa ban nha mau (Tu gui 30/12/2026): khach san va khu dich vu 24/7, truong lien cap, mam non, san bong, bai xe.
Chan de do o scripts/mat-bang/altus/tien_ich.json. Cao do tang uoc theo ty le tren anh sa ban: tang tret 4,4 m, cac tang tren 3,6 m."""
from bo_song import *
HERE_=os.path.dirname(os.path.abspath(__file__)); TI=json.load(open(os.path.join(HERE_,'../mat-bang/altus/tien_ich.json')))
def bang_mau(M,V):
    for t,m,k in(('BE','#cdc2b3',0),('BEM','#b9aa97',0),('DONG','#8f7154',0),('XAMD','#48494b',0),('DECK','#6a5e54',0),('LAM','#7c6856',7),('BGD','#9a7857',7),('NAU','#74503f',0),('XAMG','#50514f',7),('KSA','#dfe3dc',8),('LANG','#a7b7b4',1),('DECK2','#7d654f',0),('BGM','#a78560',0),('SANB','#5c7f4b',6),('SANX','#4d8088',0),('DOXE','#8a9470',4),('xXDUONG','#2f69a3',0),('xLUC','#6f8f45',0),('xDO','#8e4238',0),('xVANG','#c9ad63',0),('xTIM','#9c6d99',0),('xHONG','#d28d8c',0),('PV2','#1f2738',0)): V.b[t]=(t if t[0]=='x' else 'x'+t,m,k)
    return V
def bo_goc(P,r=1.4): P=Polygon(P) if not hasattr(P,'area') else P; q=P.buffer(0).buffer(-r,join_style=2).buffer(r,quad_segs=4); return orient(q if q.geom_type=='Polygon' else P)
def canh_(P): C=np.array(orient(P).exterior.coords); return [(a,b,math.dist(a,b),math.atan2(b[1]-a[1],b[0]-a[0])) for a,b in zip(C[:-1],C[1:])]
def cua_so(S,P,z,h,m,rong=4.2,buoc=5.6,vien=None,cay=None):
    """O kinh lon chia deu tren cac canh dai cua khoi nha, vien dong, bon cay duoi cua"""
    for A,B,d,a in canh_(P):
        n=int((d-.8)//buoc)
        if n<1:
            if d<3.2: continue
            n=1
        w=min(rong,(d-1)/n-.9); ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux
        for k in range(n):
            t=d*(k+.5)/n; c=(A[0]+ux*t,A[1]+uy*t); q=lambda s,o,zz:(c[0]+ux*s*w/2+nx*o,c[1]+uy*s*w/2+ny*o,zz)
            if vien is not None: e=(w+.5)/w; S.tu(q(-e,.05,z-.22),q(e,.05,z-.22),q(e,.05,z+h+.22),q(-e,.05,z+h+.22),vien)
            S.tu(q(-1,.09,z),q(1,.09,z),q(1,.09,z+h),q(-1,.09,z+h),m if S.cua is None else S.cua,1,[(0,1),(1,1),(1,0),(0,0)])
            if cay is not None and k%2==0: S.hop(c[0]+nx*.35,c[1]+ny*.35,z-.3,w*.9,.6,.55,cay,a)
def mai_noi(S,V,P,z,day=.7,chan=2.6,m='DECK'):
    """Mai bay bo goc: vien be, duong chi dong, mat mai sam, chan tuong lui vao"""
    P=bo_goc(P,1.5); T=P.buffer(-1.9,join_style=2); S.vach(T,z-chan,z,V['KSA']); S.phang(P,z,V['DONG'],.7) if 0 else None
    S.vach(P,z,z+day*.45,V['DONG']); S.vach(P,z+day*.45,z+day,V['BE']); S.phang(P.difference(P.buffer(-.7)),z+day,V['BEM']); S.phang(P.buffer(-.7),z+day-.12,V[m]); C=np.array(P.exterior.coords)[:-1]; o=S.dinh(np.c_[C,np.full(len(C),z)],V['DONG'],.6); S.i+=[v for k in range(1,len(C)-1) for v in(o,o+k+1,o+k)]
def lam_mai(S,V,p,a,z,w=5,d=3): S.hop(*p,z,w,d,.5,V['BE'],a); S.hop(*p,z+.5,w*.86,d*.78,.08,V['LAM'],a)
def khoi_tm(S,V,P,z,tang,mai,h0=4.4,h=3.8,tret=True):
    """Khoi thuong mai bo goc: tuong be, o kinh lon, ban cong co cay, san mai co tuong chan"""
    P=bo_goc(P,1.6); zz=0
    for f in range(tang):
        hh=h0 if f==0 else h; S.vach(P,zz,zz+hh,V['BE']); cua_so(S,P,zz+(.25 if f==0 else .75),hh-(1.1 if f==0 else 1.25),V['KSA'],4.6,5.8,V['DONG'],V['HANG'] if f else None)
        b=P.buffer(.28,join_style=2); S.vach(b,zz+hh-.32,zz+hh+.08,V['DONG' if f%2 else 'BE']); S.phang(b.difference(P.buffer(-.1)),zz+hh+.08,V['BEM']); zz+=hh
    S.vach(P,zz,zz+1.0,V['BE']); S.vach(P.buffer(-.35),zz,zz+1.0,V['BEM']); S.phang(P.difference(P.buffer(-.35)),zz+1,V['DONG']); S.phang(P.buffer(-.35),zz+.12,V['DECK'])
    for m in mai: mai_noi(S,V,m,zz+3.0,.75,3.0); q=Polygon(m); r=q.minimum_rotated_rectangle.exterior.coords; e=max(((r[i],r[i+1]) for i in range(4)),key=lambda t:math.dist(*t)); a=math.atan2(e[1][1]-e[0][1],e[1][0]-e[0][0]); c=q.centroid; lam_mai(S,V,(c.x+math.cos(a)*3.5,c.y+math.sin(a)*3.5),a,zz+3.7)
    return P
def khach_san(M,V,S,rng,pho):
    """Tra ve (chan de cac nha, quang truong)"""
    J=TI; g=lambda k,t='P':orient(Polygon(J[k][t]).buffer(0)); O=[]
    # nha dai mai dong nhat
    d=bo_goc(g('dai'),.8); O.append(d); a=canh_dai(d); hD=13
    S.vach(d.buffer(-.9),0,hD,V['BEM'])
    for f in range(3): z=[0,4.6,8.8][f]; cua_so(S,d.buffer(-.9),z+.4,3.0,V['KSA'],4.4,5.4,V['BE'],V['HANG'] if f else None); f and (S.vach(d,z-.35,z+.1,V['BE']),S.phang(d.difference(d.buffer(-1)),z+.1,V['BEM']),S.phang(d.difference(d.buffer(-1)),z-.35,V['BEM'],.6),S.vach(d.buffer(-.05),z+.1,z+1.1,V['LANG']))
    r=d.buffer(.5,join_style=2); S.vach(r,hD,hD+.7,V['DONG']); S.phang(r,hD+.7,V['BGM'])
    # hai khoi thuong mai canh Altus Boulevard, hai khoi phia Quoc lo 51
    for k,t in(('tay',3),('bac',3),('nam',3),('dong',3)):
        P=g(k)
        if k=='tay': P=P.difference(g('them').buffer(-.2)).buffer(0); P=max(ds_n(P),key=lambda q:q.area)
        if k=='dong': P=P.difference(g('chinh').buffer(1.2)); P=max(ds_n(P),key=lambda q:q.area)
        O.append(khoi_tm(S,V,orient(P),0,t,J[k]['mai'],4.4,3.8))
    # khach san: be nen cao 4,4 m, khoi chinh, khoi truoc hinh chu U om san trong, sanh tron, ho boi tren cao
    C=g('chinh'); U_=g('truoc'); san=orient(Polygon(J['truoc']['san'])); H=g('ho'); t=J['truoc']['tron']; c=t[0]; R=(math.dist(t[1],t[2])+math.dist(t[3],t[4]))/4
    de=U([U_.buffer(.5,join_style=2),H,C.buffer(-1)]).buffer(1.5).buffer(-1.5).difference(U(O).buffer(.6)); de=max(ds_n(de),key=lambda q:q.area); de=orient(de); O.append(de)
    S.vach(de,0,4.3,V['BE']); cua_so(S,de,.4,2.9,V['KSA'],4.4,5.4,V['DONG']); S.phang(de.difference(H.buffer(-.7)),4.3,V['LATT']); S.vach(H.intersection(de),4.3,4.75,V['BE']); S.phang(H.buffer(-.5).intersection(de).difference(tron(*c,R)),4.6,V['NUOC'])
    W=C.buffer(-1.7); S.vach(W,4.3,16.6,V['BE'])
    for z in(4.7,9.0,12.9): cua_so(S,W,z,3.2,V['KSA'],4.0,5.0,V['DONG'],V['HANG'] if z>5 else None)
    B=bo_goc(C,2); S.vach(B,16.6,17.0,V['DONG']); S.vach(B,17.0,17.6,V['BE']); S.phang(B.difference(B.buffer(-.8)),17.6,V['BEM']); S.phang(B.buffer(-.8),17.45,V['DECK']); K=np.array(B.exterior.coords)[:-1]; o=S.dinh(np.c_[K,np.full(len(K),16.6)],V['DONG'],.55); S.i+=[v for k in range(1,len(K)-1) for v in(o,o+k+1,o+k)]
    a=canh_dai(C); p=ct=C.centroid; lam_mai(S,V,(p.x+math.cos(a)*2,p.y+math.sin(a)*2),a,17.5,7,3); S.hop(p.x-math.sin(a)*5,p.y+math.cos(a)*5,17.5,6.5,2.8,.35,V['BE'],a); S.hop(p.x-math.sin(a)*5,p.y+math.cos(a)*5,17.86,5.8,2.2,.05,V['KSA'],a)
    E_=orient(Polygon(J['chinh']['mai'][0]).buffer(0)); S.vach(E_.buffer(-.6),4.3,16.9,V['KSA']); mai_noi(S,V,E_.buffer(.3),16.9,.7,.2)      # sanh kinh cao
    for A,Bq,d_,a_ in canh_(E_.buffer(-.55,join_style=2)):
        for k in range(int(d_/1.6)+1): x,y=A[0]+math.cos(a_)*k*1.6,A[1]+math.sin(a_)*k*1.6; S.hop(x+math.sin(a_)*.12,y-math.cos(a_)*.12,4.3,.16,.24,12.5,V['BE'],a_)
    u=orient(U_.difference(san).buffer(0)); u=max(ds_n(u),key=lambda q:q.area); un=u.difference(C.buffer(-1.5)); w=un.buffer(-1.3,join_style=2); S.vach(w,4.3,8.6,V['KSA']); S.vach(un,8.5,9.3,V['DONG']); S.phang(un,9.3,V['DECK2']); S.phang(un,8.5,V['BEM'],.6)
    for A,Bq,d_,a_ in [q for g_ in ds_n(w) for q in canh_(g_)]:
        for k in range(1,int(d_/3.2)+1): x,y=A[0]+math.cos(a_)*k*3.2,A[1]+math.sin(a_)*k*3.2; S.hop(x,y,4.3,.35,.35,4.2,V['BE'],a_)
    T=tron(*c,R,10); S.vach(T.buffer(-.6),4.3,9.3,V['KSA']); S.vach(T.buffer(.5),9.3,10.1,V['DONG']); S.phang(T.buffer(.5),10.1,V['DECK2'])
    for k in range(20): q=k*TAU/20; S.hop(c[0]+(R-.55)*math.cos(q),c[1]+(R-.55)*math.sin(q),4.3,.18,.3,5,V['BE'],q+math.pi/2)
    for q in J['truoc']['cua']: Q=tron(*q,2.6,5); S.khoi(Q,9.3,9.75,V['BE'],V['KSA'])
    S.phang(san.buffer(-.3),4.42,V['COM']); [M.dat('cay',*(p:=diem_(san.buffer(-2),rng)),4.4,k,float(rng.uniform(3.5,4.8))) for k in range(4)]; [M.dat('buiCay',*(p:=diem_(san.buffer(-1),rng)),4.4,k,float(rng.uniform(.8,1.3))) for k in range(10)]
    # thac nuoc truoc sanh tron
    v=np.array(c)-np.array([ct.x,ct.y]); v/=np.linalg.norm(v); hc=np.array(H.exterior.interpolate(H.exterior.project(Point(c[0]+v[0]*25,c[1]+v[1]*25))).coords[0]); a=math.atan2(v[1],v[0])+math.pi/2; n_=np.array([math.cos(a),math.sin(a)]); q=hc+v*.35
    S.tu((*(q-n_*2.4),.3),(*(q+n_*2.4),.3),(*(q+n_*2.4),4.7),(*(q-n_*2.4),4.7),V['NUOC']); S.tu((*(q+n_*2.4),.3),(*(q-n_*2.4),.3),(*(q-n_*2.4),4.7),(*(q+n_*2.4),4.7),V['NUOC']); be=cn_(*(hc+v*3.4),9,5.5,math.degrees(a)); S.khoi(be,0,.45,V['BE']); S.phang(be.buffer(-.45),.5,V['NUOC'])
    # them cao phia dong bac: du cafe, lan can kinh, cua hang phia duoi
    tm=orient(g('them').difference(O[1].buffer(-.1)).buffer(0)); tm=max(ds_n(tm),key=lambda q:q.area); tm=orient(tm.difference(O[-1])) if tm.intersects(O[-1]) else tm; tm=max(ds_n(tm),key=lambda q:q.area); O.append(tm); S.vach(tm,0,4.3,V['BE']); cua_so(S,tm,.4,2.9,V['KSA'],4.2,5.2,V['DONG']); S.phang(tm,4.3,V['LATT']); S.vach(tm.buffer(-.2),4.3,5.35,V['LANG'])
    for k in range(9): q=diem_(tm.buffer(-2.2),rng); M.dat('du',*q,4.3,k,1.15,int(1+k%2)); M.dat('nguoi',q[0]+1.4,q[1]+.6,4.3,k,1,int(rng.integers(1,9)))
    # 8 can pho 4 tang
    q=J['pho']['P']; A,B_=np.array(q[1]),np.array(q[2])   # canh phia nam (gian lam huong ra quang truong)
    A2,B2=np.array(q[0]),np.array(q[3]); a=math.atan2(*(B2-A2)[::-1]); L_=math.dist(A2,B2); m0=(np.array(q[0])+np.array(q[1]))/2; m1=(np.array(q[2])+np.array(q[3]))/2; f=(A2+B2-A-B_)/2; gh=math.degrees(math.atan2(f[1],f[0]))
    for k in range(8): x,y=m0+(m1-m0)*(k+.5)/8; pho(x,y,gh,L_/8,k)
    O.append(bo_goc(q,.3)); n1=g('nho'); O.append(n1); S.khoi(n1,0,4.2,V['BE'],V['DECK']); cua_so(S,n1,.4,2.6,V['KSA'],3.6,4.6)
    qt=U(O).convex_hull.buffer(7).buffer(4).buffer(-4)
    # hoa van quang truong, bon cay, co, ham xe
    k0=TI['vong']; 
    for r in(10,7.6,5.2,3): v_=tron(*k0,r,24); S.phang(v_.difference(v_.buffer(-.28)),.135,V['XAMD'])
    hx=orient(Polygon(TI['ham']).buffer(1.5)); S.phang(hx,.14,V['NHUA']); S.vach(hx,0,.9,V['BE'])
    return O,qt
def diem_(P,rng):
    x0,y0,x1,y1=P.bounds
    for _ in range(400):
        p=Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
        if P.contains(p): return p.x,p.y
    c=P.representative_point(); return c.x,c.y
def canh_dai(P): e=max(canh_(P.simplify(.5)),key=lambda q:q[2]); return e[3]
GS=rad(14.5); OS=(149.,1217.)
def sw(e,n): c,s=math.cos(GS),math.sin(GS); return OS[0]+e*c-n*s,OS[1]+e*s+n*c
def sP(*P): return orient(Polygon([sw(*p) for p in P]).buffer(0))
def sH(e0,n0,e1,n1): return sP((e0,n0),(e1,n0),(e1,n1),(e0,n1))
def truong(M,V,S,rng):
    """Truong lien cap (ba day lop hoc noi bang hanh lang), san bong, san nho, mam non ba khoi khung nau, bai xe"""
    O=[]; H=14.4; box=lambda e,n,z,w,h,t,m,**k:S.hop(*sw(e,n),z,w,h,t,m,GS,**k)
    def o(p,q,z0,z1,m,l=.06):        # tam dung tren mat tu p den q (nhin tu ngoai trai sang phai)
        a,b=np.array(sw(*p)),np.array(sw(*q)); d=(b-a)/np.linalg.norm(b-a); n=np.array([d[1],-d[0]])*l; a,b=a+n,b+n; S.tu((*a,z0),(*b,z0),(*b,z1),(*a,z1),m)
    for e,nc,L in((33,1,57),(0,0,56),(-30.5,3,48)):
        w=14.4; n0,n1=nc-L/2,nc+L/2; O.append(sH(e-w/2,n0,e+w/2,n1)); trang=e<-20
        box(e,nc,0,w,L-24,H-.5,V['BE']); box(e,nc,H-.5,w,L-24,.12,V['DECK'])
        for s in(1,-1): box(e,nc+s*(L/2-6),0,w,12,H+.6,V['BE']); box(e,nc+s*(L/2-6),H+.6,w-.8,11.2,.1,V['DECK'] if trang else V['BEM'])
        # dau hoi xam gan soc, o kinh trang
        for y,s in((n1,-1),(n0,1)):
            f=lambda a,b,z0,z1,m,l:o((e+s*a,y),(e+s*b,y),z0,z1,m,l)
            if not trang: f(-w/2+.5,w/2-.5,.6,H+.1,V['XAMG'],.05)
            for a,b,z0,z1 in((-4.6,-1.2,11.2,12.2),(1.6,2.9,10.6,12.6),(1.6,2.9,6.4,9),(1.6,2.9,2,4.8)): f(a,b,z0,z1,V['KSA'],.1)
        for f in range(4):
            z=f*3.6
            for x,p,q in((e+w/2,n0+.8,n1-.8),(e-w/2,n1-.8,n0+.8)): o((x,p),(x,q),z+1.0,z+2.9,V['KSA'] if f else V['KI'],.06)
            box(e+w/2+.8,nc,z+3.45,1.6,L-25,.2,V['XAMD'],day=True); o((e+w/2+1.6,n0+12.5),(e+w/2+1.6,n1-12.5),z+3.6,z+4.6,V['LANG'],.02) if f<3 else None
        for k in range(8): box(e+w/2+1.5,n0+13+k*(L-26)/7,0,.3,.3,H-.6,V['XAMD'])
    for e0,e1 in((-23.3,-7.2),(7.2,25.8)):          # hanh lang noi ba tang tren cot
        O.append(sH(e0,16,e1,24)); c=(e0+e1)/2
        for z in(3.6,7.2,10.8): box(c,20,z-.15,e1-e0,8,.3,V['XAMD'],day=True); o((e1,24),(e0,24),z+.15,z+1.15,V['LANG'],.02); o((e0,16),(e1,16),z+.15,z+1.15,V['LANG'],.02); o((e1,21),(e0,21),z+.2,z+2.9,V['KSA'],0)
        box(c,20,14.0,e1-e0,8.6,.4,V['DECK'],day=True)
        for k in range(5):
            for n in(16.4,23.6): box(e0+.8+(e1-e0-1.6)*k/4,n,0,.35,.35,14,V['XAMD'])
    g=sH(-44,3,-37.6,25); O.append(g); S.vach(g,0,11,V['KSA']); S.phang(g,11,V['DECK'])       # khoi kinh giat bac goc tay
    for z in(3.6,7.2,11): S.vach(g.buffer(.2,join_style=2),z-.3,z+.15,V['BE'])
    g2=sH(-42,8,-37.6,25); S.vach(g2,11,14.2,V['KSA']); S.phang(g2,14.2,V['DECK'])
    # san bong co duong chay
    R=lambda r:orient(LineString([sw(-4,45.5),sw(22,45.5)]).buffer(r,quad_segs=12)); S.phang(R(11.4),.1,V['THD']); S.phang(R(8.6),.12,V['SANB'])
    for r in(11.2,10.5,9.8,9.1): S.phang(R(r).difference(R(r-.12)),.13,V['VACH'])
    f=sH(-9.5,38.9,27.5,52.1); L_=[f.difference(f.buffer(-.14,join_style=2)),orient(LineString([sw(9,38.9),sw(9,52.1)]).buffer(.07)),(q:=tron(*sw(9,45.5),3,12)).difference(q.buffer(-.14))]+[(k:=sH(*b)).difference(k.buffer(-.14,join_style=2)) for b in((-9.5,41.5,-4.5,49.5),(22.5,41.5,27.5,49.5))]
    for g in L_: S.phang(g.intersection(R(8.5)),.14,V['VACH'])
    for e in(-10,28): box(e,45.5,.05,.9,4,.1,V['VACH']); [box(e,45.5+t,0,.14,.14,2,V['VACH']) for t in(-2,2)]; box(e,45.5,1.95,.14,4.1,.14,V['VACH'])
    for k in range(16): M.dat('nguoi',*sw(rng.uniform(-7,25),rng.uniform(40,51)),.1,k,1,int(1+k%2*3))
    for i,(e0,e1) in enumerate(((-16,-3),(-1.8,11.2),(12.4,22.5))):     # ba san nho co tuong da
        q=sH(e0,58.4,e1,66.2); S.vach(q,0,1.3,V['BEM']); S.vach(q.buffer(-.4),0,1.3,V['BEM']); S.phang(q.difference(q.buffer(-.4)),1.3,V['BEM']); S.phang(q.buffer(-.4),.11,V['THD']); S.phang(q.buffer(-1.2),.125,V['SANX']); c=(e0+e1)/2; S.phang((h:=tron(*sw(c,62.3),1.5,8)).difference(h.buffer(-.12)),.14,V['VACH']); [M.dat('nguoi',*sw(rng.uniform(e0+1.5,e1-1.5),rng.uniform(59.5,65)),.12,k,1,3+k%2) for k in range(3)]
        if i<2: [ (box(e,62.3,0,.16,.16,3.2,V['XD']),box(e+(.4 if e<c else -.4),62.3,2.6,.12,1.7,1.1,V['XD'])) for e in(e0+.8,e1-.8)]
        else: box(c,62.3,.1,.1,6,.95,V['VACH'])
    # mam non
    H=8.8; ct=[V['xXDUONG'],V['xLUC'],V['xDO'],V['xVANG']]
    def oval(p,q,z,r,m,l):
        a,b=np.array(sw(*p)),np.array(sw(*q)); d=(b-a)/np.linalg.norm(b-a); n=np.array([d[1],-d[0]])*l; c=(a+b)/2+n; P=[(*c,z)]+[(*(c+d*r*math.cos(k*TAU/12)),z+r*math.sin(k*TAU/12)) for k in range(12)]; o_=S.dinh(P,m); S.i+=[v for k in range(12) for v in(o_,o_+1+k,o_+1+(k+1)%12)]
    for i,e in enumerate((5.3,-12.4,-31)):
        O.append(sH(e-7.2,77,e+7.2,91)); box(e,84,0,14.4,14,H,V['NAU']); box(e,84,H,13.4,13,.06,V['DECK']); S.vach(sH(e-7.2,77,e+7.2,91),H,H+.7,V['NAU']); S.vach(sH(e-6.7,77.5,e+6.7,90.5),H,H+.7,V['NAU']); q=sH(e-7.2,77,e+7.2,91); S.phang(q.difference(q.buffer(-.5,join_style=2)),H+.7,V['NAU'])
        for y,s in((77,1),(91,-1)):
            f=lambda a,b,z0,z1,m,l:o((e+s*a,y),(e+s*b,y),z0,z1,m,l); f(-6.3,6.3,.3,H-.8,V['KSA'],.05); [f(-6.4,6.4,z,z+.5,V['VACH'],.1) for z in(3.9,)]
            for k,(a,z) in enumerate(((-4.6,.5),(-1.2,4.6),(4.3,3.2))): f(a-1.5,a+1.5,z,z+3.2,ct[(i+k)%4],.14); oval((e+s*(a-1),y),(e+s*(a+1),y),z+1.6,1.05,V['KSA'],.2)
        if i<2: e2=e-8.85 if i==0 else e-9.3; [box(e2+(k-1.5)*.7,84,H-1.2,.25,11,.3,V['BE']) for k in range(4)]; box(e2,84,0,3,10,H-1.6,V['BE'])
    q=sH(-44,55,-23,76.5); O.append(q); box(-33.5,65.7,0,21,21.5,9.6,V['VACH']); box(-33.5,65.7,9.6,20,20.5,.1,V['DECK']); S.vach(q,9.6,10.2,V['VACH']); S.vach(q.buffer(-.5),9.6,10.2,V['VACH']); S.phang(q.difference(q.buffer(-.5)),10.2,V['VACH'])
    for a,b in(((-23,57),(-23,75)),((-44,75),(-44,57))): o(a,b,5.2,7.8,V['KSA']); o(a,b,1,3.4,V['KSA'])
    for k,e in enumerate((-41,-36,-31,-26)): o((e-1.6,55),(e+1.6,55),.6,8.6,V['KSA'],.05); o((e+1.7,55),(e+2.4,55),.2,9,ct[k],.2)
    q=sH(-47.5,53,-44,92); O.append(q); box(-45.7,72.5,0,3.5,39,3.8,V['NAU']); box(-45.7,72.5,3.8,3,38.4,.05,V['DECK'])
    for b,m in(((-19,67.5,-8,76),'SANX'),((-8,67.5,2,76),'CAT'),((2,67.5,13,76),'xTIM'),((-14,70,-5,74),'CAT'),((4,69,10,73),'SANX')): S.phang(sH(*b),.12 if b[1]==67.5 else .13,V[m])
    for k in range(9): box(rng.uniform(-18,12),rng.uniform(68.5,75),.1,rng.uniform(.9,2.6),rng.uniform(.7,1.2),rng.uniform(.6,1.5),ct[k%4] if k%3 else V['xHONG'],)
    # bai xe
    b=sH(-30,96,17,134); S.phang(b,.105,V['COM']); duong=U([sH(-29,97,-24,133),sH(-10,97,-4,133),sH(11,97,16,133),sH(-29,96.5,16,101),sH(-29,129,16,133.5)]); S.phang(duong,.12,V['NHUA'])
    for e0,rot in((-21.2,0),(-12.9,0),(-1.2,0),(8.1,0)):
        S.phang(sH(e0-2.7,102,e0+2.7,128),.115,V['DOXE'])
        for k in range(10): n=103.4+k*2.6; S.phang(orient(LineString([sw(e0-2.6,n-1.3),sw(e0+2.6,n-1.3)]).buffer(.06)),.125,V['VACH']); rng.random()<.86 and M.dat('xe',*sw(e0,n),.12,GS+(0 if k%2 else math.pi),1,int(rng.integers(1,9)))
    for e in(-17,3.4):
        for n in(104,112,120,127): M.dat('cay',*sw(e,n),.1,n,float(rng.uniform(4.4,5.6)))
    q=sH(-45,112,-36,134); O.append(q); S.vach(q,0,11.4,V['BE']); S.phang(q,11.4,V['DECK']); [cua_so(S,q,z,2.2,V['KSA'],2.6,4.2,V['DONG']) for z in(.7,4.4,8)]
    return O,sP((-51,-34),(43,-34),(43,12),(32,60),(18,94),(16,137),(-51,137))
