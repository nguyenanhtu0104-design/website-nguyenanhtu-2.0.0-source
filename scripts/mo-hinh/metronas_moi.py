"""Metronas va The Orbis (cum tt-metronas), Ga Thu Thiem y tuong (cum tt-ga).
The Orbis: mat bang tang 1, 7, 8-24, 25-60 va phoi canh cua chu dau tu; vi tri giu theo sa ban The Orbis.
Khu tay: tam thap theo mat bang tong the (ban ve nhin tu tren, nan phep chieu theo bon goc thua, duong bac, mep Mai Chi Tho, hai thap The Orbis), dang thap theo bon phoi canh toan khu.
Chieu cao cac thap ngoai The Orbis uoc theo ty le tren phoi canh, chua co so cong bo. Khu ga: khoi nhat mau, y tuong quy hoach."""
from thu_thiem import *
HM_=[0.5139437502936659,0.1363520141731394,-0.06387821351456455,0.3267054538929749,-0.5256124197864106,0.0018866129750755732,-0.3606717023916495,0.45019234853727813]
def hw(x,y): a,b=(x-900)/1000,(y-750)/1000; h=HM_; d=h[6]*a+h[7]*b+1; return ((h[0]*a+h[1]*b+h[2])/d*1000+2900,(h[3]*a+h[4]*b+h[5])/d*1000+1450)
def hP(*V,cong=0): V=[hw(*p) for p in V]; return orient(Polygon(cong_(V,cong) if cong else V).buffer(0))
def cn(c,w,h,g,r=0): P=hb(-w/2,-h/2,w/2,h/2); P=P.buffer(-r).buffer(r,quad_segs=5) if r else P; return orient(affinity.translate(affinity.rotate(P,g,origin=(0,0)),*c))
# ten: tam tren ban ve, dai, rong, goc, so tang, cao tang
TH=dict(c1=((275,562),36,36,26,78,3.7),c2=((407,655),41,23,-15,28,3.6),c3=((528,730),41,23,-15,31,3.6),c4=((711,511),42,30,66,48,3.7),c5=((849,500),40,27,25,45,3.7))
GA_=dict(b1=((1057,577),41,28,48),b2=((1213,610),46,34,55),b3=((1116,748),39,27,60),b4=((1193,894),26,47,48),b5=((1412,925),37,44,54),b6=((1533,938),34,26,36),b7=((1285,1052),30,62,34),b8=((929,964),36,40,30),b9=((826,1036),24,46,25))
def tam_giac(): return hP((940,570),(985,663),(897,655))
def khu_tay():
    """da giac khu tay, dung chung cho sa ban rieng"""
    d={k:cn(hw(*c),w,h,g,3 if k in('c2','c3') else 0) for k,(c,w,h,g,n,H) in TH.items()}
    d['h1']=cn(hw(760,718),50,42,27,14); d['h2']=cn(hw(710,825),44,44,20,16); c=hw(572,966); d['bieu']=orient(Polygon([(c[0]+27*math.cos(rad(q)),c[1]+27*math.sin(rad(q))) for q in range(0,360,45)])); c=hw(733,1046); d['bt']=orient(Polygon([(c[0]+16*math.cos(rad(q+10)),c[1]+16*math.sin(rad(q+10))) for q in range(0,360,60)])); return d
def vanh(P,n): L=LineString(P.exterior.coords); return [L.interpolate(k*L.length/n).coords[0] for k in range(n)]
def metronas():
    B={k:bao('metronas',MTN,k)[0] for k in('t1','t2')}; D=khu_tay(); M,T,S,rng=moi(*[P for b in B.values() for P,_ in b],*D.values(),seed=39); vl=M.vl
    X=vl('kinhOrb','#74a3c9',8); XS=vl('kinhOrbS','#c3d9e8',8); XT=vl('kinhOrbT','#2f3f4c',8); XA=vl('xamOrb','#6e6c6c'); TRG=vl('trangOrb','#dfe6ea'); DO=vl('dongOrb','#a05f38'); DO2=vl('dongOrb2','#7d4629'); AM=vl('kinhAm','#dba867',8); LC=vl('lanCanOrb','#a9cbe0',1); KH=vl('khungCrown','#7fa6c4',8); w=3.3; H=3.5
    # ------------------------------------------------ o mat dung The Orbis
    L=M.p('oG'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),X,.95); [L.hop(x,-.22,0,.12,.45,H,TRG) for x in(-a,0)]; L.hop(0,-.04,H-.35,w,.1,.35,XA)
    L=M.p('oB'); L.tu((-a,.9,0),(a,.9,0),(a,.9,H),(-a,.9,H),XT,.6); L.hop(0,-.35,-.22,w-.15,2.4,.26,XA); L.tu((-a+.1,-1.5,.04),(a-.1,-1.5,.04),(a-.1,-1.5,1.35),(-a+.1,-1.5,1.35),XS); L.tu((-a+.1,-.2,.04),(-a+.1,-1.5,.04),(-a+.1,-1.5,1.35),(-a+.1,-.2,1.35),XS); L.tu((a-.1,-1.5,.04),(a-.1,-.2,.04),(a-.1,-.2,1.35),(a-.1,-1.5,1.35),XS); L.hop(0,-1.5,1.33,w-.15,.07,.06,TRG)
    L=M.p('oX'); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),XA,.95); L.hop(.5,-.03,.5,.8,.08,2.3,XT); L.hop(-a,-.12,0,.14,.3,H,XA)
    L=M.p('oD'); L.tu((-1.8,1.3,0),(1.8,1.3,0),(1.8,1.3,4.6),(-1.8,1.3,4.6),XT,.7); [L.hop(x,.4,0,.36,1.9,4.6,DO) for x in(-1.8,)]; L.hop(0,.1,4.1,3.6,2.4,.5,DO); L.hop(.1,-1.15,3.95,2.7,1.0,.16,DO2); L.hop(.1,-1.5,4.05,2.7,.12,.5,TRG)      # o khach san: khung dong, bon cay nho ra
    L=M.p('oS'); L.tu((-1.8,.6,0),(1.8,.6,0),(1.8,.6,5),(-1.8,.6,5),AM,.95); [L.hop(x,.25,0,.3,.9,5,DO) for x in(-1.8,-1.45)]; L.hop(.2,.4,3.1,3.2,.3,.12,DO2)
    cy=lambda q,z,n,h=(1.4,2.8):rai_cay(M,q,n,rng,h,z,ten=('buiCay','cay','buiCay','cay2')) if q.area>2 else None
    def may(P,z,m,e=.55,day=DO): S.phang(P,z,day,.75); S.vach(P,z,z+e,m); S.phang(P,z+e,m)
    zo={}
    for k in('t1','t2'):
        de1=U([P for P,t in B[k] if t['den']<=2]).buffer(0); de=orient(U([P for P,t in B[k] if t['tu']==3]).buffer(0)); th=[(P,t) for P,t in B[k] if t['tu']>=8]; P0=orient(max(th,key=lambda q:q[1]['den'])[0]); c=P0.centroid; r0=orient(P0.minimum_rotated_rectangle)
        for q in ds(de1): thap(M,q,0,2,5,lambda i,j,nk,f,nn,g_:'oS',3.6,None); S.phang(q,10,DO,.6)
        may(orient(de.buffer(1.6,join_style=2)),9.6,TRG,.5,DO); thap(M,de,10,4,4.6,lambda i,j,nk,f,nn,g_:'oD',3.6,None); z7=28.4
        for f in range(4):
            for A,b,d,a_ in canh(de,6):
                m=int(d/3.6)
                for j in range(m):
                    if (j+f)%2==0: t=(j+.5)/m; M.dat('buiCay',A[0]+(b[0]-A[0])*t+1.2*math.sin(a_),A[1]+(b[1]-A[1])*t-1.2*math.cos(a_),10+f*4.6+4.1,j*1.3,rng.uniform(.8,1.4))
        S.phang(de,z7,vl('latDeckO','#d9cdb8',4)); S.vach(de.buffer(.25,join_style=2),z7-.5,z7+.9,DO); S.phang(de.buffer(.25,join_style=2).difference(de.buffer(-.5,join_style=2)),z7+.9,DO)
        loi=orient(P0.buffer(-2.6,join_style=2)); [S.vach(q,z7,z7+6.6,XT) for q in ds(loi)]; [S.hop(x,y,z7,.7,.7,6.6,XA) for x,y in vanh(orient(P0.buffer(-.9,join_style=2)) if P0.buffer(-.9,join_style=2).geom_type=='Polygon' else loi,14)]
        g_=orient(de.buffer(-.8)).difference(P0.buffer(4)); [S.phang(q,z7+.1,T['CO']) for q in ds(de.buffer(-.6).difference(de.buffer(-2.6)))]; cy(de.buffer(-.8).difference(de.buffer(-2.4)),z7+.1,70,(1.2,3.6)); cy(g_,z7,8,(3,5))
        z0=z7+6.6; may(orient(P0.convex_hull.buffer(2.2,join_style=2)),z0,DO,.6); cy(P0.convex_hull.buffer(2).difference(P0.buffer(.8)),z0+.6,46,(1.2,2.8)); z0+=.6
        for P,t in th:
            n=t['den']-t['tu']+1; z=z0+(t['tu']-8)*H; E=[(d,a_) for _,_,d,a_ in canh(P)]
            def chon(i,j,nk,f,nn,gd):
                d=E[i][0]
                if d<2.6: return 'oX'
                if nk==1: return 'oB'
                if d>9: return ('oG','oB','oG','oB','oG','oX')[(j+i)%6] if nk>3 else ('oG','oB')[(j+i)%2]
                return 'oB' if (j==0)==(i%2==0) else 'oG'
            thap(M,P,z,n,H,chon,w,None); zt=z+n*H
            if t['den']>=53: S.phang(P,zt,T['SAN'])
        zo[k]=(P0,zt); e=max(canh(r0),key=lambda q:q[2]); u=np.array([math.cos(e[3]),math.sin(e[3])]); v=np.array([-u[1],u[0]]); Lh,Wh=e[2]/2,r0.area/e[2]/2; O=np.array([c.x,c.y])
        def khay(u0,u1,mat,f,sau=5.2):      # tang vuon dong nho ra: doan u0..u1 (ty le doc thap), mat -1/1
            zz=z0+f*H; q=orient(Polygon([O+u*Lh*u0+v*mat*(Wh-3.5),O+u*Lh*u1+v*mat*(Wh-3.5),O+u*Lh*(u1+.03)+v*mat*(Wh+sau-2.4),O+u*Lh*(u0-.03)+v*mat*(Wh+sau-2.4)])); may(q,zz-.35,DO,.7); cy(q.difference(P0.buffer(.2)),zz+.35,16,(1.6,3.6)); cy(q.difference(P0.buffer(.4)),zz+.35,4,(3.5,5))
        n=th[-1][1]['den']-7
        for mat in(-1,1):
            if k=='t1': khay(-.35*mat if mat>0 else -.3,1.02 if mat<0 else .55,mat,int(n*.17)); khay(.25,1.02,mat,int(n*.6)); khay(-1.02,-.7,mat,int(n*.42))
            else: khay(-.98,.12,mat,int(n*.25)); khay(-1.0,-.35,mat,int(n*.67)); khay(.7,1.02,mat,int(n*.33))
        q=orient(r0.buffer(2.4,join_style=2)); may(q,zt,DO,1.1); S.phang(q.buffer(-.4),zt+1.15,T['CO']); cy(q.buffer(-.4).difference(r0.buffer(-4.5)),zt+1.1,54,(1.6,3.6)); cy(q.buffer(-1).difference(r0.buffer(-4)),zt+1.1,12,(3.5,5.5))
        for s0,hh,ww in((-.42,12.5,.62),(.24,14,.62)):      # vuong mien kinh gan dung
            q=cn(tuple(O+u*Lh*s0),Lh*ww,Wh*1.05,math.degrees(e[3])); S.vach(q,zt+1.1,zt+hh,KH); S.phang(q,zt+hh-1.5,XA); [S.hop(x,y,zt+1.1,.12,.12,hh-.6,TRG) for x,y in vanh(q,46)]
    # ho boi va san tang 7, noi hai de
    f7=khop((1657,1297),((zo['t1'][0].centroid.x+zo['t2'][0].centroid.x)/2,(zo['t1'][0].centroid.y+zo['t2'][0].centroid.y)/2),.1987,26.2); f1=lambda x,y:f7(x+1072,y-165); R7=lambda *V:orient(Polygon([f7(*p) for p in V])); R1=lambda *V:orient(Polygon([f1(*p) for p in V]).buffer(0)); C1=lambda V,n=40:orient(Polygon([f1(*p) for p in cong_(V,n)]).buffer(0))
    noi=R7((1470,1172),(1800,1172),(1800,1262),(1610,1258),(1480,1240)); S.khoi(noi,27.6,28.55,DO,vl('latDeckO')); deU=U([P for b in B.values() for P,t in b if t['tu']==3]+[noi]).buffer(-1.2)
    for V in([(1476,1176),(1788,1176),(1788,1205),(1640,1224),(1490,1212)],[(1425,1355),(1532,1366),(1530,1384),(1423,1374)],[(1802,1380),(1920,1356),(1924,1374),(1806,1398)]): [ho(M,q,28.75,TRG,T['NUOC']) for q in ds(R7(*V).intersection(deU))]
    [M.dat('du',*f7(x,1236-(x-1500)*-.04),28.7,0,1,int(rng.integers(0,4))) for x in range(1500,1780,30)]
    # ------------------------------------------------ nam thap can ho theo phoi canh
    KE=vl('kemThap','#d8c4a0'); KE2=vl('kemThap2','#b59c78'); KD=vl('kinhToi','#33424c',8); TB=vl('trangBe','#e9e9e4'); KX=vl('kinhXanhM','#3f76a3',8); KX2=vl('kinhXanhM2','#7fb0cc',8)
    gio=lambda L,y,z,h,m:L.tu((-1.8,y,z),(1.8,y,z),(1.8,y,z+h),(-1.8,y,z+h),m)
    def lam_(L,x,y0,y1,b,h,m): L.tu((x-b,y0,0),(x+b,y0,0),(x+b,y0,h),(x-b,y0,h),m); L.tu((x-b,y1,0),(x-b,y0,0),(x-b,y0,h),(x-b,y1,h),m,.75); L.tu((x+b,y0,0),(x+b,y1,0),(x+b,y1,h),(x+b,y0,h),m,.75)
    for m_ in(1,3):
        h=3.7*m_; L=M.p(f'mC{m_}'); L.tu((-1.8,.5,0),(1.8,.5,0),(1.8,.5,h),(-1.8,.5,h),KD,.85); [lam_(L,x,-.45,.5,.21,h,KE) for x in(-1.35,-.45,.45,1.35)]; [gio(L,.2,(q+1)*3.7-.45,.45,KE2) for q in range(m_)]
        L=M.p(f'mL{m_}'); L.tu((-1.8,.3,0),(1.8,.3,0),(1.8,.3,h),(-1.8,.3,h),KX2,.95); [lam_(L,x,-.25,.3,.16,h,TB) for x in(-1.8,0)]; [gio(L,-.22,(q+1)*3.7-.6,.6,TB) for q in range(m_)]
        L=M.p(f'mK{m_}'); L.tu((-1.8,0,0),(1.8,0,0),(1.8,0,h),(-1.8,0,h),KX,.95); L.tu((-1.85,-.12,0),(-1.73,-.12,0),(-1.73,-.12,h),(-1.85,-.12,h),TB); [gio(L,-.08,(q+1)*3.7-.3,.3,KX2) for q in range(m_)]
    def thap3(P,z,n,H,mo,mai=None,vien=None): b=n//3; thap(M,P,z,b,3*H,lambda *a_:mo+'3',3.6,mai if n%3==0 else None,vien if n%3==0 else None); n%3 and thap(M,P,z+b*3*H,n%3,H,lambda *a_:mo+'1',3.6,mai,vien)
    L=M.p('mW'); L.tu((-1.8,.9,0),(1.8,.9,0),(1.8,.9,3.6),(-1.8,.9,3.6),KD,.8); L.hop(-1.0,.45,0,1.1,.9,3.6,TB)
    # c1: thap bac thang mau kem, sau doan, moi doan mot vanh cay
    c=hw(*TH['c1'][0]); g=TH['c1'][3]; a=rad(g); z=0; may(cn(c,43,43,g,8),0,TB,.4); [(may(cn(c,42-j,42-j,g,8),4+j*4.2,TB,.7),S.vach(cn(c,39-j,39-j,g,7),j*4.2,4+j*4.2,AM)) for j in range(3)]; z=12.6
    for j,(n,s,o_) in enumerate(((13,36,0),(14,35,0),(14,34,0),(13,33,0),(9,32,0),(4,27,2.5),(4,21,5.5),(3,15,8.5))):
        P=cn((c[0]+o_*math.cos(a),c[1]+o_*math.sin(a)),s,s if j<5 else 32-(j-4)*1.5,g); thap3(P,z,n,3.7,'mC'); z+=n*3.7; q=orient(P.buffer(.9,join_style=2)); may(q,z,KE,.5,KE2); cy(q.difference(orient(P.buffer(-2.2))),z+.5,40 if j>3 else 22,(1.2,2.6)); z+=.5
    S.phang(P,z+.02,T['CO']); cy(P,z,14,(2,3.6)); z1=z
    # c2, c3: dai trang luon, goc bo tron, mai vuon
    for k in('c2','c3'):
        P=D[k]; n,HH=TH[k][4:]; [(S.vach(orient(P.buffer(2.6-j*.9)),j*3.4,j*3.4+2.7,AM),may(orient(P.buffer(3.6-j*.9)),j*3.4+2.7,TB,.7)) for j in range(3)]; z=10.2; L_=vanh(P,64)
        L=M.p('sW'+k); c_=P.centroid; q=affinity.translate(P,-c_.x,-c_.y); L.khoi(orient(q.buffer(1.1)),-.35,.75,TB,TB); L.phang(orient(q.buffer(1.1)),-.35,TB,.6)
        S.vach(orient(P.buffer(-.4)),z,z+(n-3)*HH,KD)
        for f in range(n-2): M.dat('sW'+k,c_.x+.5*math.sin(f*.55),c_.y+.5*math.cos(f*.55),z+f*HH,0)
        for f in range(n-3):
            for j,(x,y,qa) in enumerate(((x,y,0) for x,y in L_)):
                if (j+f//2)%4==0: S.hop(x,y,z+f*HH+.7,.9,.9,HH-1,TB)
        z+=(n-3)*HH; S.phang(P,z+.8,vl('latDeckO')); q=orient(P.buffer(-1.2)); S.phang(q.difference(q.buffer(-4)),z+.86,T['CO']); cy(q.difference(q.buffer(-4)),z+.8,34,(1.6,3.6)); S.khoi(cn((c_.x,c_.y),14,8,TH[k][3]),z+.8,z+4.4,TB)
    # c4 kinh xanh, hai mang lech cao; c5 luoi trang mai vuon
    P=D['c4']; g=TH['c4'][3]; c=hw(*TH['c4'][0]); n,HH=TH['c4'][4:]; a=rad(g)
    for sg,dn in((-1,0),(1,-5)): q=cn((c[0]+sg*10.5*math.cos(a),c[1]+sg*10.5*math.sin(a)),20.6,30-2*(sg>0),g); thap3(q,0,n+dn,HH,'mK',T['CO'],KX2); cy(q.buffer(-1),(n+dn)*HH,20,(1.5,3.4)); S.vach(orient(q.buffer(-6,join_style=2)),(n+dn)*HH,(n+dn)*HH+5,KX2); S.phang(orient(q.buffer(-6,join_style=2)),(n+dn)*HH+5,TB)
    P=D['c5']; n,HH=TH['c5'][4:]; thap3(P,0,n,HH,'mL',T['CO'],TB); cy(P.buffer(-1),n*HH,34,(1.6,3.6))
    for k in('c4','c5'): q=orient(D[k].buffer(7,join_style=2)); [(S.vach(orient(q.buffer(-j*1.6)),j*4.6,j*4.6+3.9,AM),may(orient(q.buffer(1-j*1.6)),j*4.6+3.9,TB,.7)) for j in range(3)]; g_=q.buffer(-3.4).difference(D[k].buffer(.8)); S.phang(g_,13.86,T['CO']); cy(g_,13.8,40,(1.4,3.4))
    # ------------------------------------------------ hai thap da nang bo tron va thap bieu tuong
    def ruong(P,n,buoc,H0=4.4,mau=TB):      # de bac thang uon
        for j in range(n): q=orient(P.buffer((n-1-j)*buoc+2.5)); S.vach(q,j*H0,j*H0+H0-.8,AM); may(orient(q.buffer(1.3)),j*H0+H0-.8,mau,.8); g_=q.buffer(1).difference(P.buffer((n-2-j)*buoc+3.6)); cy(g_,(j+1)*H0,16,(.9,1.9))
    def lop(P,ham,n,HH,z,mat,m=64,day=TB):  # than thap thay doi theo cao: ham(t) -> he so buffer
        R=[]; 
        for t in np.linspace(0,1,17): q=orient(P.buffer(ham(t))); L_=LineString(q.exterior.coords); s0=L_.project(Point(q.centroid.x+99,q.centroid.y)); R.append([(*L_.interpolate((s0+j*L_.length/m)%L_.length).coords[0],z+t*n*HH) for j in range(m)])
        S.luoi(R,mat,kin=True); return R
    KT=vl('kinhBT','#4a7ea6',8); KT2=vl('kinhBT2','#2f5f88',8); VT=vl('vienTrang','#f2f5f7')
    for k,n,dai,gn in(('h1',38,TB,1),('h2',60,VT,2)):
        P=D[k]; HH=4.1; ruong(P,4,2.2); z=17.6; ham=(lambda t:0) if k=='h1' else (lambda t:1.6*math.cos(t*math.pi*1.2)+1.2*max(0,.12-t)*20); lop(P,ham,n,HH,z,KT if k=='h1' else KT2)
        for f in range(0,n+1,gn): q=orient(P.buffer(ham(f/n)+.22)); S.vach(q,z+f*HH-(.5 if k=='h1' else .12),z+f*HH+.12,dai)
        zt=z+n*HH; S.phang(P.buffer(ham(1)),zt,T['MAI'])
        if k=='h1': S.vach(orient(P.buffer(.3)),zt,zt+2.4,TB); S.vach(orient(P.buffer(-.5)),zt,zt+2.4,TB); S.khoi(orient(P.buffer(-10)),zt,zt+6,TB)
        else:      # mai luon song
            V=vanh(orient(P.buffer(ham(1))),64); G=[[(*p,zt) for p in V],[(*p,zt+7+4*math.sin(i*TAU/32)) for i,p in enumerate(V)]]; S.luoi(G,KT2,kin=True); S.luoi([[(*p,q[2]) for p,q in zip(V,G[1])],[(*p,q[2]+.5) for p,q in zip(V,G[1])]],VT,kin=True); S.khoi(orient(P.buffer(-6)),zt,zt+6.5,KT)
    c=np.array(hw(572,966)); n,HH=90,4.1; P=D['bieu']; ruong(orient(P.buffer(1)),4,2.6); z=17.6; zt=n*HH; lv=np.linspace(0,1,19); g0=rad(27)
    def mc(t):      # hinh vuong vat goc, do vat doi theo cao: rong o chan va dinh, hep o giua
        s=26-2.2*math.sin(math.pi*t); q=s*(.10+.62*(.5+.5*math.cos(TAU*t))); V=[(s,-s+q),(s,s-q),(s-q,s),(-s+q,s),(-s,s-q),(-s,-s+q),(-s+q,-s),(s-q,-s)]; return [(c[0]+x*math.cos(g0)-y*math.sin(g0),c[1]+x*math.sin(g0)+y*math.cos(g0)) for x,y in V]
    G=[[(*p,z+t*(zt-z)) for p in mc(t)] for t in lv]
    for j in range(8): S.luoi([[g_[j],g_[(j+1)%8]] for g_ in G],(KT,KT2)[j%2])
    for j in range(8): S.ong([g_[j] for g_ in G],.42,VT,5)
    for f in range(4,n,2): t=(f*HH-z)/(zt-z); q=orient(Polygon(mc(t)).buffer(.12,join_style=2)); S.vach(q,f*HH-.16,f*HH+.16,KX2)
    top=mc(1); V=[(*p,zt+(9 if j%2==0 else 4)) for j,p in enumerate(top)]; S.luoi([[(*p,zt) for p in top],V],KT,kin=True); S.ong(V+V[:1],.4,VT,5); S.phang(orient(Polygon(top)),zt,T['MAI']); S.khoi(orient(Polygon(top).buffer(-7)),zt,zt+6,KT2)
    # bao tang: khoi pha le trang
    c=hw(733,1046); G=[[(c[0]+r*math.cos(rad(q*60+o_)),c[1]+r*math.sin(rad(q*60+o_)),h) for q in range(6)] for r,o_,h in((13,10,0),(17,40,5.5),(11,10,12),(2.5,40,16))]
    for r0_,r1_ in zip(G,G[1:]):
        for j in range(6):
            for tri,mm in(((r0_[j],r0_[(j+1)%6],r1_[j]),TB),((r0_[(j+1)%6],r1_[(j+1)%6],r1_[j]),vl('phaLe','#c9d6dd'))): o_=S.dinh(list(tri),mm); S.i.extend([o_,o_+1,o_+2])
    S.phang(orient(Polygon([p[:2] for p in G[-1]])),16,TB)
    # ------------------------------------------------ mat dat: cong vien, ho, pho thuong mai
    LO=hP((325,378),(480,398),(640,425),(892,470),(845,690),(800,880),(772,1088),(445,1078),(470,1000),(545,845),(400,745),(170,612)); nha_=U([P.buffer(1) for b in B.values() for P,_ in b]+[P.buffer(8) for P in D.values()]); S.phang(LO.buffer(2),.05,vl('latVia','#b9b0a2',4)); 
    ho_=[hP((556,572),(604,562),(618,600),(690,640),(655,660),(600,655),(566,625),cong=60),hP((330,535),(380,560),(450,578),(500,590),(498,612),(440,608),(370,585),(318,560),cong=60)]; hO=[C1([(490,1650),(560,1610),(690,1612),(735,1660),(700,1700),(520,1700)])]
    CO_=LO.buffer(-3).difference(U(nha_.buffer(-3) if False else nha_)); 
    dao=[LineString(cong_L) .buffer(w_) for cong_L,w_ in(([hw(725,690),hw(690,740),hw(640,780),hw(605,850)],11),([hw(605,850),hw(650,1000),hw(700,1040)],4),([hw(640,430),hw(650,540),hw(700,590)],5),([hw(320,620),hw(420,600),hw(520,640),hw(600,690),hw(700,700)],2.4),([hw(470,520),hw(520,600),hw(540,680),hw(590,790)],2),([hw(800,880),hw(700,930),hw(620,1000),hw(520,1060)],4))]
    pd=U(dao+[P.buffer(9) for b in B.values() for P,t in b if t['tu']==1]+[D['bieu'].buffer(15),D['bt'].buffer(6),D['h1'].buffer(13),D['h2'].buffer(13)]); co=CO_.difference(pd).difference(U(ho_).buffer(2)); S.phang(co,.12,T['CO']); S.phang(U(dao).intersection(LO).difference(nha_),.16,vl('latSang2','#d9cbb2',4))
    DUONG=vl('nhuaDuong','#6f6d6b',4); vx=[C1([(120,1360),(190,1330),(235,1440),(230,1490),(160,1480),(150,1400)]).difference(C1([(178,1450),(200,1435),(222,1455),(208,1480),(185,1478)])),R1((250,1272),(1050,1272),(1050,1292),(250,1292))]; [S.phang(q,.2,DUONG) for v_ in vx for q in ds(v_.intersection(LO).difference(U([P for b in B.values() for P,_ in b])))]
    truc_=R1((560,1330),(600,1330),(612,1600),(552,1600)); S.phang(truc_,.21,vl('latSang2')); [S.phang(Point(*f1(585,1545)).buffer(r*.2),.22+j*.03,m_) for j,(r,m_) in enumerate(((26,TB),(18,T['NUOC']),(8,TB)))]; S.ong([(*f1(585+22*math.cos(q),1545+22*math.sin(q)),4.2) for q in np.linspace(0,TAU,25)],.35,DO,6); [S.ong([(*f1(585+22*math.cos(q),1545+22*math.sin(q)),0),(*f1(585+22*math.cos(q),1545+22*math.sin(q)),4.2)],.12,DO,5) for q in np.linspace(0,TAU,8,endpoint=False)]
    [ho(M,q,.2,TB,T['NUOC']) for v_ in ho_ for q in ds(v_.intersection(LO).difference(nha_))]
    q=hP((690,588),(760,582),(828,615),(800,632),(730,622),(685,612),cong=50); [(S.vach(orient(q.buffer(3-j*3)),j*4.6,j*4.6+3.8,AM),may(orient(q.buffer(4-j*3)),j*4.6+3.8,TB,.8)) for j in range(2)]; S.phang(q.buffer(-1),9.24,vl('maiHoTM','#6fb3d6',3)); [S.khoi(orient(hP((820+j*8,600),(880,585+j*4),(868,640-j*3),(815+j*8,634))),0,1.2+j*1.2,vl('goBac','#a9784c')) for j in range(4)]
    tranh=U([nha_,U(dao),q.buffer(5),truc_.buffer(1)]+[h.buffer(3) for h in ho_]+[v_.buffer(1) for v_ in vx]); rai_cay(M,co.buffer(-1.5),430,rng,(4.5,9),.1,tranh); rai_cay(M,co.buffer(-1),260,rng,(1,2.4),.1,tranh,ten=('buiCay',)); rai_cay(M,U(ho_).buffer(5).difference(U(ho_).buffer(1)).intersection(LO),40,rng,(5,8),.1,ten=('dua',)); viahe(M,LineString(LO.buffer(-1).exterior.coords),9,rng,nha_)
    di=U(dao+[truc_]).intersection(LO).difference(nha_); k=0
    while k<110: p=Point(rng.uniform(*LO.bounds[::2]),rng.uniform(*LO.bounds[1::2])); k+=1; di.contains(p) and M.dat('nguoi',p.x,p.y,.2,1,1,int(rng.integers(1,9)))
    return M,dict(o=[zo['t1'],zo['t2']])
def ga():
    """Ga Thu Thiem va cum thap quanh ga: y tuong quy hoach, khoi nhat mau"""
    P_={k:cn(hw(*c),w,h,g-27 if False else 27) for k,(c,w,h,g) in GA_.items()}; P_['g1']=tam_giac(); P_['g2']=cn(hw(914,765),42,34,40)
    A0,A1=np.array([2918.,1562.]),np.array([3335.,1792.]); u=(A1-A0)/np.linalg.norm(A1-A0); v=np.array([-u[1],u[0]]); Lg=np.linalg.norm(A1-A0); M,T,S,rng=moi(*P_.values(),LineString([A0,A1]).buffer(45),seed=42); vl=M.vl
    N1=vl('nhatKinh','#c3cfd8'); N2=vl('nhatTrang','#e4e7e9'); N3=vl('nhatVach','#a9b8c4'); GL=vl('maiGaXanh','#7fb7cf',1); XG=vl('maiGaXanhD','#8fbfd4'); CG=vl('coNhat','#8fa67a',6)
    [(M.p(f'gK{m_}').tu((-2,0,0),(2,0,0),(2,0,4*m_),(-2,0,4*m_),N1,.95),[M.p(f'gK{m_}').tu((-2,-.12,q*4+3.2),(2,-.12,q*4+3.2),(2,-.12,q*4+4),(-2,-.12,q*4+4),N2) for q in range(m_)]) for m_ in(1,3)]
    CAO=dict(b1=52,b2=54,b3=56,b4=46,b5=50,b6=36,b7=54,b8=33,b9=26,g1=45,g2=46)
    for k,P in P_.items():
        n=CAO[k]; m=int(n*.42)//3*3; r_=(n-m-1)//3; n=m+1+3*r_; thap(M,P,0,m//3,12,lambda *a:'gK3',4,None); S.vach(orient(P.buffer(-1.2,join_style=2)),m*4,m*4+4,N3); S.phang(P,m*4,N2); thap(M,P,m*4+4,r_,12,lambda *a:'gK3',4,N2,N2); S.phang(P,m*4+4,N2,.6); S.khoi(orient(P.buffer(-7 if k!='g1' else -9,join_style=2)),n*4,n*4+4,N3)
    # mai ga: chin dai uon song song chay doc truc, tru do hai ben
    f=lambda s,t:A0+u*s+v*t; be=lambda s:44-14*(s/Lg)**2; ss=np.linspace(-6,Lg+25,56)
    for i in range(9):
        G=[]
        for s in ss: b=be(min(s,Lg)); t0=-b+2*b*i/9+4.5*math.sin(s/62+i*.35); t1=t0+2*b/9*.93; zz=lambda t:19+3.2*math.sin(s/48+i*.9)+6*(1-(t/b)**2); G.append([(*f(s,t0),zz(t0)),(*f(s,t1),zz(t1))])
        S.luoi([[g_[0] for g_ in G],[g_[1] for g_ in G]],N2 if i%2 else XG); S.luoi([[(*g_[0][:2],g_[0][2]-1) for g_ in G],[g_[0] for g_ in G]],N3)
    than=orient(Polygon([f(s,-be(s)+4) for s in np.linspace(4,Lg,12)]+[f(s,be(s)-4) for s in np.linspace(Lg,4,12)])); S.vach(than,0,15,N1); S.phang(than,15,N2); S.phang(than.buffer(8),.06,vl('latVia','#b9b0a2',4))
    for s in np.arange(12,Lg,24): [S.ong([(*f(s,t*(be(s)-1)),0),(*f(s+4,t*(be(s)+1)),20)],.55,N2,6) for t in(-1,1)]
    ray=[(*f(s,o_),12) for o_ in(0,) for s in(Lg,)]
    for o_ in(-12,8): q=LineString([f(Lg-10,o_),f(Lg+70,o_*.8-6),f(Lg+150,o_*.6-26)]).buffer(5,cap_style=2); S.khoi(orient(q),9.5,11,N3,N2); [S.hop(*q.centroid.coords[0],0,1.6,1.6,9.5,N3)]
    # de thuong mai mai xanh phia Mai Chi Tho, ho va rung do thi
    de=hP((812,985),(975,945),(1230,945),(1235,1105),(815,1092)); q=de.difference(U([P_[k].buffer(.5) for k in('b7','b8','b9')])); [(S.vach(t,0,14,N1),S.phang(t,14,CG)) for t in ds(q)]; [S.vach(orient(t.buffer(.5)),z,z+.7,N2) for t in ds(de) for z in(4.4,9,13.6)]; rai_cay(M,q.buffer(-2),90,rng,(2,5),14,ten=('cay','buiCay','cay2'))
    LG=hP((900,480),(1260,535),(1500,585),(1640,700),(1500,960),(1370,985),(1360,1110),(815,1105),(805,900),(880,690)); g_=LG.difference(U([de.buffer(3),than.buffer(9)]+[P.buffer(5) for P in P_.values()])); S.phang(g_,.08,CG)
    h=hP((860,865),(960,815),(1040,808),(1010,845),(900,885),cong=40); [ho(M,t,.15,N2,T['NUOC']) for t in ds(h.difference(U(list(P_.values())).buffer(2)))]; c=hw(1070,865); [S.khoi(Point(*c).buffer(r),z,z+4,N1,CG) for r,z in((24,0),(19,4),(13,8))]; rai_cay(M,Point(*c).buffer(12),16,rng,(4,8),12)
    rai_cay(M,g_.buffer(-3).difference(h.buffer(4)).difference(Point(*c).buffer(27)),300,rng,(4.5,8.5)); return M,dict(l=P_)
