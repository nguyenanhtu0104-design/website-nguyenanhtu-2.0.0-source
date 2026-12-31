"""Sala Dai Quang Minh, phan da co cu dan, dung lai 31/12/2026: Sadora, Sarimi, Sarica, Sarina, Thiso Mall, thap Thisofic (ten cu Sofic), nha trung bay, nha pho, nha cau lac bo, cong vien Sala. Goi tu thu_thiem.py va sala_moi.py.
Chan nha do tren anh Esri z19 co luoi met; mai lech nam 0,11 va tay 0,02 moi met cao (ng). Mat dung theo phoi canh va anh chup; Sarina chua co anh ro nen theo cung ngon ngu voi Sarica."""
from thu_thiem import *
from grand_marina import o_luoi
q2=lambda u,v,z:ng((900+(u-546)/5.45,500-(v-330)/5.49),z)
q3=lambda u,v,z:ng((600+(u-69)/6.82,-300-(v-276)/6.87),z)
s2=lambda u,v,z:ng((740+(u-70)/6.82,100-(v-275)/6.86),z)
s3=lambda u,v,z:ng((900+(u-410)/6.85,-200-(v-549)/6.85),z)
def ng(p,z): return p[0]+z*NG[0],p[1]+z*NG[1]
def cat(V,n=3):
    for _ in range(n): V=[q for a,b in zip(V,V[1:]+V[:1]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]
    return V
def dg(*P): q=Polygon(P).buffer(0); return orient(q if q.geom_type=='Polygon' else max(q.geoms,key=lambda t:t.area))
def lon(q): return orient(max(ds(q),key=lambda t:t.area))
def vien_(S,P,z,h,mat,d=.3): S.vach(P.buffer(d,join_style=2),z-.4,z+h,mat); S.phang(P.buffer(d,join_style=2).difference(P.buffer(-.3,join_style=2)),z+h,mat); S.vach(P.buffer(-.3,join_style=2),z,z+h,mat,.75)
def gian(S,P,z,h,mat,buoc=2.4,rong=4.2):
    """khung gian trang tren mai: dam vien va suon ngang o dai ngoai"""
    I=P.buffer(-rong,join_style=2)
    for A,b,d,a in canh(P,5):
        ux,uy=math.cos(a),math.sin(a); S.hop((A[0]+b[0])/2,(A[1]+b[1])/2,z+h-.45,d+.4,.45,.45,mat,a,day=True); n=max(1,round(d/buoc))
        for k in range(n+1):
            t=k*d/n; X,Y=A[0]+ux*t,A[1]+uy*t
            if k%3==0: S.hop(X-uy*.2,Y+ux*.2,z,.4,.4,h,mat,a)
            c=(X-uy*rong/2,Y+ux*rong/2)
            if P.contains(Point(X-uy*rong,Y+ux*rong)): S.hop(*c,z+h-.35,.22,rong,.3,mat,a,day=True)
    for A,b,d,a in canh(I,5): S.hop((A[0]+b[0])/2,(A[1]+b[1])/2,z+h-.45,d,.4,.45,mat,a,day=True)
def may(S,P,z,mat,n=5):
    c=P.buffer(-5,join_style=2)
    if c.is_empty: return
    e=max(canh(orient(P.minimum_rotated_rectangle)),key=lambda t:t[2])[3]; r=lon(c) if ds(c) else None
    if r is None: return
    for k in range(n): p=r.exterior.interpolate((k+.4)/n,normalized=True); S.hop(p.x,p.y,z,4.2,2.6,2.4 if k%2 else 3.2,mat,e)
def nhom(k,nk,mau): return mau[k%len(mau)]
# ---------------------------------------------------------------- Sadora
def sd_bao():
    z=85; R=lambda V:dg(*[q2(u,v,z) for u,v in V])
    return [R([(418,400),(565,440),(722,488),(712,535),(752,552),(732,628),(690,615),(697,592),(612,578),(615,565),(490,535),(492,520),(445,515),(438,545),(403,537),(425,460),(405,435)]),
            R([(672,625),(728,634),(720,678),(738,650),(785,660),(742,805),(695,942),(632,915),(538,892),(578,738),(622,747),(618,792),(640,740)]),
            R([(197,555),(268,570),(262,620),(255,650),(238,740),(212,760),(185,893),(132,885),(70,862),(110,740),(118,718),(135,640),(172,632)]),
            R([(128,895),(170,905),(168,940),(222,955),(224,978),(250,980),(255,912),(280,912),(408,952),(385,1055),(370,1060),(362,1117),(105,1045),(110,1030),(88,1030),(98,993),(110,985)])]
def sadora(M,T,S,rng,NSD):
    SD=sd_bao(); vl=M.vl; TR=vl('trangSD','#eceae4'); XA=vl('xamSD','#7d8587'); K=vl('kinhSD','#6f9490',8); LK=vl('lanSD','#a9c4bd',1); DA_=vl('deSD','#cfc8bb'); AM=vl('kinhAm','#c9a36a',8); DEN=vl('khungSD','#4a5254'); H=3.4; w=3.5; ZD=12
    o_cua(M,'dW',w,H,TR,K,TR,.52,.8,2.75); o_cua(M,'dX',w,H,XA,K,TR,.6,.5,2.9); o_luoi(M,'dB',w,H,K,TR,1.4,LK,.3,.35); L=M.p('dS'); a=3.6; L.tu((-a,.4,0),(a,.4,0),(a,.4,4),(-a,.4,4),AM,.95); L.hop(-a,0,0,.8,.9,4,DA_); L.hop(0,0,3.3,7.2,.9,.7,DA_)
    de=dg(*[(q2(u,v,0)) for u,v in((418,345),(735,415),(757,556),(803,640),(790,740),(748,960),(545,905),(415,1000),(372,1122),(82,1048),(62,870),(105,700),(192,500),(278,455),(402,440))])
    thap(M,de,0,3,4,lambda *_:'dS',7.2,None,None); S.phang(de,ZD,T['DA']); vien_(S,de,ZD,1.1,TR); vuon=de.difference(U(SD).buffer(2)); hb_=dg(*[q2(u,v,ZD) for u,v in((390,588),(440,545),(470,530),(468,592),(435,740),(408,822),(330,800),(370,650))]); co=vuon.buffer(-1.6).difference(hb_.buffer(5)); S.phang(co,ZD+.12,T['CO']); S.phang(hb_.buffer(4),ZD+.2,T['GO'] if 'GO' in T else T['GACH']); ho(M,hb_,ZD+.25,TR,T['NUOC']); rai_cay(M,co,70,rng,(4,8),ZD,ten=('cay','cay2','dua'))
    mau=('dW','dB','dX','dB','dW','dX')
    for i,(P,n) in enumerate(zip(SD,NSD)):
        m=n-round(ZD/H); thap(M,P,ZD,m,H,lambda j,k,nk,f,nn,a:nhom(k+j,nk,mau) if nk>1 else 'dW',w,None,None); z=ZD+m*H; S.phang(P,z,T['MAI']); vien_(S,P,z,1.3,TR); gian(S,P,z,4.6,DEN if i%2 else TR,3.2,3.4); may(S,P,z,T['XAM'],4)
        for A,b,d,a in canh(P,9):      # khung trang chay doc, diem nhan cua mat dung
            for t in(.12,.88): S.hop(A[0]+math.cos(a)*d*t+math.sin(a)*.35,A[1]+math.sin(a)*d*t-math.cos(a)*.35,ZD+4,.7,.7,m*H-4,TR,a)
    viahe(M,LineString(de.buffer(6).exterior.coords),8,rng,de.buffer(2)); return SD,de
# ---------------------------------------------------------------- nha pho
def pho(M,T,S,P,n=4,H=3.6,co_mau=None):
    """nha pho thuong mai: hang hien, vach ngan nha, tang tren lui, khung dam trang mat duong"""
    vl=M.vl; TR=vl('trang','#ece6d8'); AM=vl('kinhAm','#c9a36a',8); K=vl('kinhNP','#4b5c66',8); NA=vl('nauNP','#6a4a38'); r=orient(P.minimum_rotated_rectangle); e=max(canh(r),key=lambda t:t[2]); a=e[3]; D=e[2]; W_=r.area/D; c=r.centroid; m=max(1,round(D/6.1)); s=D/m; f=lambda u,v:(c.x+u*math.cos(a)-v*math.sin(a),c.y+u*math.sin(a)+v*math.cos(a))
    if 'phA' not in M.phan:
        b=3.05; L=M.p('phA'); L.tu((-b,1.4,0),(b,1.4,0),(b,1.4,4.3),(-b,1.4,4.3),AM,.9); L.hop(-b,.25,0,.5,.6,4.4,TR); L.hop(0,.2,4.0,6.1,.7,.6,TR); L.tu((-b,0,4.0),(-b,1.4,4.0),(b,1.4,4.0),(b,0,4.0),NA)
        L=M.p('phB'); L.tu((-b,.5,0),(b,.5,0),(b,.5,H),(-b,.5,H),K,.95); L.hop(-b,.1,0,.34,1.0,H,TR); L.hop(0,.05,H-.5,6.1,.9,.5,TR); L.tu((-b*.5,-.35,.1),(b*.9,-.35,.1),(b*.9,-.35,1.1),(-b*.5,-.35,1.1),T['LAN']); L.hop(b*.2,-.1,-.05,b*1.4,.7,.2,TR)
        L=M.p('phC'); L.tu((-b,.3,0),(b,.3,0),(b,.3,H),(-b,.3,H),TR); L.tu((-1.9,.27,.7),(-.3,.27,.7),(-.3,.27,2.9),(-1.9,.27,2.9),K); L.tu((.4,.27,.1),(2.3,.27,.1),(2.3,.27,2.9),(.4,.27,2.9),K); L.hop(0,.1,H-.35,6.1,.6,.35,TR); L.hop(1.3,-.15,-.05,2.2,.9,.2,TR); L.tu((.2,-.6,.1),(2.4,-.6,.1),(2.4,-.6,1.1),(.2,-.6,1.1),T['LAN'])
    ten=lambda i,k,nk,ff,nn,g:('phA' if ff==0 else('phB' if (k//3+i)%2 else 'phC')) if nk>2 else None
    thap(M,r,0,1,4.6,ten,6.1,None,None); thap(M,r,4.6,n-2,H,lambda i,k,nk,ff,nn,g:ten(i,k,nk,1,nn,g),6.1,None,None); z=4.6+(n-2)*H
    for q in canh(r):
        if q[2]<D*.6: S.tu((*q[0],0),(*q[1],0),(*q[1],z),(*q[0],z),TR,.92)
    S.phang(r,z,T['DA']); I=orient(r.intersection(Polygon([f(-D/2,-W_/2+3.2),f(D/2,-W_/2+3.2),f(D/2,W_/2-2.2),f(-D/2,W_/2-2.2)]))); S.vach(I,z,z+3.3,TR); S.phang(I.buffer(.35,join_style=2),z+3.3,TR); S.vach(r,z,z+1.05,T['LAN'])
    for k in range(m+1):
        u=-D/2+k*s; S.hop(*f(u,0),z,.22,W_,3.6 if k%2 else 1.4,TR,a)
        if k<m: S.tu(*[(*f(u+s*q,-W_/2+3.17),z+h) for q,h in((.2,.1),(.8,.1),(.8,2.6),(.2,2.6))],K); S.hop(*f(u+s*.5,W_/2-4.6),z+3.3,s*.55,2.6,2.2 if k%3 else 1.3,TR,a); k%4==1 and S.hop(*f(u+s*.5,-1),z+3.32,s*.8,4,.12,vl('pinMT','#2d3b52',1),a)
    S.hop(*f(0,-W_/2+.2),z+3.2,D,.32,.35,TR,a,day=True)
# ---------------------------------------------------------------- Thiso Mall va thap Thisofic
def thiso(M,T,S,rng):
    vl=M.vl; TR=vl('trang','#ece6d8'); K=vl('kinhThiso','#7f9db0',8); XK=vl('xamThiso','#59616a'); XB=vl('kinhXanh','#8fb6cc',8); KT=vl('kinhVP','#7fa6c4',1); AM=vl('kinhAm','#c9a36a',8); PV=vl('pinMT','#2d3b52',1); GR=vl('suonVP','#dfe4e6')
    A=lambda *V:dg(*[ng(p,33) for p in V]); ma=A((490,-73.3),(511,-62),(605.6,-20.4),(612,-26),(619.6,-52),(628,-54),(637.4,-69.5),(600,-89),(540.4,-117.7),(535,-113),(513,-124),(508,-121),(501.6,-117),(490.6,-93),(497,-91)); hall=A((515.5,-72),(607,-26),(620,-52),(532,-104)).intersection(ma)
    L=M.p('tsK'); a=3; L.tu((-a,0,0),(a,0,0),(a,0,6),(-a,0,6),K,.95); [L.hop(x,-.12,0,.14,.3,6,XK) for x in(-a,-1,1)]; L.hop(0,-.08,5.4,6,.3,.6,XK)
    L=M.p('tsX'); L.tu((-a,0,0),(a,0,0),(a,0,6.5),(-a,0,6.5),XK); L.tu((-a+.8,-.05,.6),(-a+1.9,-.05,.6),(-a+1.9,-.05,5.8),(-a+.8,-.05,5.8),K); L.tu((-a,-.06,6.2),(a,-.06,6.2),(a,-.06,6.5),(-a,-.06,6.5),GR)
    L=M.p('tsA'); L.tu((-a,.3,0),(a,.3,0),(a,.3,5),(-a,.3,5),AM,.95); L.hop(-a,0,0,.7,.8,5,XK); L.hop(0,-.7,4.5,6,2.4,.35,GR,day=True)
    thap(M,ma,0,1,5,lambda *_:'tsA',6,None,None); thap(M,ma,5,2,6,lambda *_:'tsK',6,None,None); thap(M,ma,17,1,6.5,lambda *_:'tsX',6,None,None); z=23.5; S.phang(ma,z,vl('maiThiso','#b9b3a6')); vien_(S,ma,z,1.2,GR); thap(M,hall,z,1,6.5,lambda *_:'tsX',6,None,None,); zh=30; S.vach(hall,zh,zh+3.5,XK); S.phang(hall,zh+3.5,TR); vien_(S,hall,zh+3.5,.7,TR)
    e=max(canh(orient(hall.minimum_rotated_rectangle)),key=lambda t:t[2])[3]; c0=ng((553,-73),33); ux,uy=math.cos(e),math.sin(e)
    if ux<0: ux,uy,e=-ux,-uy,e+math.pi
    for j in range(8): S.hop(c0[0]-uy*(j-3.5)*3.5,c0[1]+ux*(j-3.5)*3.5,zh+3.6,64,2.8,.18,PV,e)
    # dai kinh nghieng mat Mai Chi Tho
    p=[ng(t,30) for t in((512,-62.5),(605.5,-20.6),(607,-26.5),(515.5,-72))]; [S.luoi([[(p[0][0]+(p[1][0]-p[0][0])*t,p[0][1]+(p[1][1]-p[0][1])*t,23.6) for t in np.linspace(0,1,25)],[(p[3][0]+(p[2][0]-p[3][0])*t,p[3][1]+(p[2][1]-p[3][1])*t,32) for t in np.linspace(0,1,25)]],KT)]
    for t in np.linspace(0,1,25): S.ong([(p[0][0]+(p[1][0]-p[0][0])*t,p[0][1]+(p[1][1]-p[0][1])*t,23.75),(p[3][0]+(p[2][0]-p[3][0])*t,p[3][1]+(p[2][1]-p[3][1])*t,32.15)],.12,GR,4)
    kt=A((541,-116),(599,-88),(596,-81),(537,-108)).intersection(ma); rk=lon(kt).exterior
    for t in np.linspace(.04,.96,18): q=rk.interpolate(t,normalized=True); S.hop(q.x-uy*3,q.y+ux*3,z,4.4,2.4,2.2,T['SANG'] if t<.6 else XK,e)
    for V in(((516,-133),(532,-127),(536,-135),(520,-141)),((538,-129),(546,-126),(548.5,-131),(541,-134.5)),((602.5,-90.5),(668,-61.5),(670.5,-66),(604,-98))): q=dg(*[ng(t,5) for t in V]); S.khoi(q,4.8,5.2,GR,KT); [S.hop(x,y,0,.35,.35,4.8,GR) for x,y in list(q.buffer(-.8,join_style=2).exterior.coords)[:-1]]
    # thap: 20 tang, san tang 20 o 103,7 m, dinh vuong mien 112 m
    zt=112; vp=dg(*[ng(t,zt) for t in((635.8,-4.7),(676.5,-18.4),(689.6,-41),(689,-50.8),(673.2,-57.8),(621.1,-39.5),(611.3,-26.5),(613.8,-15.2))]); vp=orient(vp.buffer(-9).buffer(9,quad_segs=5).simplify(.05)); H=5.05; w=3.2; a=w/2
    L=M.p('vpK'); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),KT,.96); L.hop(0,-.35,H-1.15,w,.8,1.0,GR,day=True); L.tu((-a,-.04,0),(-a+.08,-.04,0),(-a+.08,-.04,H),(-a,-.04,H),GR)
    L=M.p('vpD'); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),K,.9); L.hop(0,-.7,0,w,1.4,.25,GR,day=True); L.hop(0,-1.1,.25,w,.55,.6,T['CO'])
    S.vach(vp.buffer(-1),0,8,AM); [S.hop(q.x,q.y,0,1,1,8,GR) for q in(vp.buffer(-.6).exterior.interpolate(t,normalized=True) for t in np.linspace(0,1,22,endpoint=False))]; S.phang(vp,8,GR,.6)
    thap(M,vp,8,19,H-.02,lambda i,k,nk,ff,nn,g_:'vpD' if 195<g_<330 and ff%1==0 and nk<=5 else 'vpK',w,None,None); zz=8+19*(H-.02); S.phang(vp,zz,T['MAI']); vo=vp.buffer(1.4); n=64
    ring=lambda P,zz_:[(q.x,q.y,zz_) for q in(P.exterior.interpolate(t,normalized=True) for t in np.linspace(0,1,n,endpoint=False))]
    for h in np.linspace(zz-1,zt,6): S.ong(ring(vp.buffer(.2+1.3*(h-zz+1)/(zt-zz+1)),h)+ring(vp.buffer(.2+1.3*(h-zz+1)/(zt-zz+1)),h)[:1],.13,GR,4)
    A_,B_=ring(vp.buffer(.2),zz-1),ring(vp.buffer(1.5),zt); S.luoi([A_+A_[:1],B_+B_[:1]],vl('manThiso','#aebdc2')); S.luoi([B_+B_[:1],A_+A_[:1]],vl('manThiso'),.7); [S.ong([p1,p2],.12,GR,4) for p1,p2 in zip(A_,B_)]; q=lon(vp.buffer(-6)); S.khoi(q,zz,zz+4.2,T['XAM'],T['MAI']); may(S,vp,zz,T['SANG'],6)
    # vom don mai quay o goc nga tu
    c=ng((695,-49),4); S.luoi([[(c[0]+4.6*math.cos(r_)*math.cos(t),c[1]+4.6*math.cos(r_)*math.sin(t),5.2*math.sin(r_)) for t in np.linspace(0,TAU,17)] for r_ in np.linspace(0,1.45,5)],T['SANG'])
    return ma,vp
def showroom(M,T,S):
    P=dg(*[s2(u,v,11) for u,v in((15,740),(35,680),(430,463),(512,478),(545,560),(592,640),(668,820),(340,995),(280,990),(205,1035),(175,1052))]); vl=M.vl; TR=vl('trang','#ece6d8'); K=vl('kinhXanh','#8fb6cc',8); L=M.p('srK'); a=3; L.tu((-a,0,0),(a,0,0),(a,0,8.2),(-a,0,8.2),K,.95); L.hop(-a,-.1,0,.16,.3,8.2,vl('khungSR','#2f3438')); L.tu((-a,-.12,4),(a,-.12,4),(a,-.12,4.25),(-a,-.12,4.25),vl('khungSR'))
    thap(M,P,0,1,8.2,lambda *_:'srK',6,None,None); S.khoi(orient(P.buffer(.9,join_style=2)),8.2,11,TR,TR); I=dg(*[s2(u,v,11) for u,v in((170,720),(500,552),(655,815),(335,990))]); S.khoi(orient(I),11,12.4,TR,TR); return P
# ---------------------------------------------------------------- Sarimi, Sarica, Sarina
def sarimi(M,T,S,SI,rng):
    vl=M.vl; TR=vl('trangSI','#f1efe9'); XA=vl('xamSI','#8d9195'); K=vl('kinhSI','#58717c',8); DA_=vl('daSI','#d8c39a'); AM=vl('kinhAm','#c9a36a',8); LN=vl('lanSI','#b9ced3',1); w,H=3.5,3.25; ZD=13.2
    o_cua(M,'iW',w,H,TR,K,TR,.42,.8,2.6); o_cua(M,'iX',w,H,XA,K,TR,.5,.6,2.7); o_ban(M,'iB',w,H,XA,K,TR,LN,1.2); L=M.p('iS'); a=3; L.tu((-a,.5,0),(a,.5,0),(a,.5,4.4),(-a,.5,4.4),AM,.95); L.hop(-a,.05,0,.9,1.1,4.4,DA_); L.hop(0,.05,3.6,6,1.1,.8,DA_)
    L=M.p('iT'); L.tu((-a,0,0),(a,0,0),(a,0,4.4),(-a,0,4.4),DA_); [L.tu((x-.9,-.04,.7),(x+.9,-.04,.7),(x+.9,-.04,3.4),(x-.9,-.04,3.4),K) for x in(-1.5,1.5)]; L.hop(0,-.1,4,6,.4,.4,TR)
    out=[]
    for i,j,hb_ in((0,1,dg(*[s2(u,v,ZD) for u,v in((372,1455),(455,1410),(480,1435),(500,1610),(455,1625),(405,1570))])),(2,3,dg(*[s3(u,v,ZD) for u,v in((415,1215),(478,1175),(550,1225),(545,1290),(470,1322),(425,1290))]))):
        A_,B_=SI[i],SI[j]; de=[orient(q) for q in ds(U([A_.buffer(3.6,join_style=2),B_.buffer(3.6,join_style=2),hb_.buffer(5,join_style=2)]).buffer(4,join_style=2).buffer(-4,join_style=2))]
        for q in de:
            thap(M,q,0,1,4.4,lambda *_:'iS',6,None,None); thap(M,q,4.4,2,4.4,lambda *_:'iT',6,None,None); S.phang(q,ZD,T['DA']); vien_(S,q,ZD,1.1,TR); v=q.difference(U([A_,B_]).buffer(.8)).buffer(-.9); S.phang(v.difference(hb_.buffer(2.5)),ZD+.1,T['CO']); rai_cay(M,v.difference(hb_.buffer(3)),16,rng,(2.5,5),ZD,ten=('dua','cay','buiCay'))
        ho(M,hb_,ZD+.15,TR,T['NUOC']); out+=de
    mau=('iW','iB','iX','iW','iB','iX','iX')
    for P in SI: thap(M,P,ZD,9,H,lambda i,k,nk,f,nn,a:nhom(k+2*i,nk,mau) if nk>1 else 'iW',w,None,None); z=ZD+9*H; S.phang(P,z,T['MAI']); vien_(S,P,z,1.2,TR); gian(S,P,z,4.2,TR,2.2,4.4); may(S,P,z,T['XAM'],4)
    return out
def thap_tang(M,T,S,DS,cao,td,mau_de,rng,ten,cay,cot=True):
    """khoi can ho thap tang: de da, tang vuon co cot, than khung trang ban cong rong, mai vuon"""
    vl=M.vl; TR=vl('trangSI','#f1efe9'); XA=vl('xamSC','#6f777d'); K=vl('kinhSI','#58717c',8); LN=vl('lanSI','#b9ced3',1); AM=vl('kinhAm','#c9a36a',8); n,H=td; ZD,HD=mau_de; w=4.2; DA_=vl('daSC','#cdb893')
    if ten+'B' not in M.phan:
        o_ban(M,ten+'B',w,H,XA,K,TR,LN,1.7); o_cua(M,ten+'W',w,H,XA,K,TR,.62,.4,H-.6); o_luoi(M,ten+'K',w,H,K,TR,.6,LN,.5,.45); L=M.p(ten+'S'); a=3.2; h=ZD/2; L.tu((-a,.4,0),(a,.4,0),(a,.4,h),(-a,.4,h),AM,.95); L.hop(-a,0,0,1.1,1,h,DA_); L.hop(0,0,h-.8,6.4,1,.8,DA_)
    for P in DS:
        d=orient(P.buffer(2.4,join_style=2)); thap(M,d,0,2,ZD/2,lambda *_:ten+'S',6.4,None,None); S.phang(d,ZD,T['DA']); S.vach(d.buffer(-.1),ZD,ZD+1.05,LN); q=d.difference(P.buffer(-1.5)); S.phang(q.buffer(-.4),ZD+.1,T['CO']); z0=ZD+HD
        for A,b,l,a in canh(P,3):
            for k in range(round(l/6)+1): t=k*l/max(1,round(l/6)); S.hop(A[0]+math.cos(a)*t-math.sin(a)*.6,A[1]+math.sin(a)*t+math.cos(a)*.6,ZD,.6,.6,HD,TR,a)
        S.vach(orient(P.buffer(-2.6,join_style=2)),ZD,z0,AM); S.phang(P,z0,TR,.7); r=d.buffer(-.9,join_style=2).exterior; [M.dat('buiCay',p.x,p.y,ZD+.1,t,rng.uniform(1,1.8)) for t in np.arange(0,r.length,2.6) for p in(r.interpolate(t),)]
        thap(M,P,z0,n,H,lambda i,k,nk,f,nn,a:ten+('B' if k%4 in(0,1) else 'W' if k%4==2 else 'K') if nk>1 else ten+'W',w,None,None); z=z0+n*H; mai_xanh(M,P,z,T,rng,cay); gian(S,P,z,3.4,TR,2.6,2.6)
def cong_vien(M,T,S,rng,tranh):
    """cong vien Sala: vom hoa tren cau, du nam, cay hai ben rach"""
    vl=M.vl; DO=vl('doHoa','#c8393f'); c=ng((939.7,-147.2),7); n=60; tam_=lambda r,z,g:[(c[0]+(r+g*abs(math.sin(2.5*t)))*math.cos(t),c[1]+(r+g*abs(math.sin(2.5*t)))*math.sin(t),z) for t in np.linspace(0,TAU,n)]
    S.phang(Point(c).buffer(16.5).difference(Point(c).buffer(5)),.1,vl('nhuaCau','#77756f'))
    S.luoi([tam_(5.4,7.2,0),tam_(7,9.6,.4),tam_(10,10.4,.9),tam_(12.8,8.8,1.6),tam_(13,7.0,1.7),tam_(10,5.8,.9),tam_(6.4,6.2,.2),tam_(5.4,7.2,0)],DO); [S.ong([(c[0]+14*math.cos(t),c[1]+14*math.sin(t),0),(c[0]+10.5*math.cos(t),c[1]+10.5*math.sin(t),6.6)],.35,T['SANG'],6) for t in(.75,1.95,3.9,5.1)]
    for t in(.45,2.02): S.ong([(c[0]+5.6*math.cos(t)*k,c[1]+5.6*math.sin(t)*k,7.3) for k in(-1,1)],.25,T['SANG'],4)
    for u,v in((826,838),(820,866),(842,870),(877,866),(867,908),(846,918),(870,940)): x,y=s3(u,v,3); S.ong([(x,y,0),(x,y,2.6)],.14,T['SANG'],5); t=np.linspace(0,TAU,17); S.luoi([[(x,y,3.4)]*17,[(x+2.1*math.cos(q),y+2.1*math.sin(q),2.7) for q in t]],T['SANG'])
    for V in(((850,85),(905,92),(925,40),(893,30),(880,-60),(885,-125),(862,-118),(850,-60),(838,-20),(842,40)),((1000,110),(985,30),(965,-30),(968,-120),(950,-125),(938,-60),(935,20),(945,90)),((895,-165),(930,-160),(945,-215),(985,-275),(1000,-300),(975,-300),(935,-250),(910,-200)),((965,-150),(985,-155),(1010,-220),(1040,-290),(1020,-300),(992,-240))): rai_cay(M,dg(*V),20,rng,(4,8),tranh=tranh)
def cau_lac_bo(M,T,S):
    """nha cau lac bo hinh hat dau: hai khoi mai cong, giua la mai luoi vong"""
    vl=M.vl; TR=vl('trang','#ece6d8'); K=vl('kinhNP','#4b5c66',8); BT=vl('maiCLB','#b5b1a4'); LU=vl('luoiCLB','#33424c'); KT=vl('kinhVP','#7fa6c4',1); h=9.5; tr=lambda V,z:orient(dg(*cat([q3(u,v,z) for u,v in V])).buffer(1.2).simplify(.06))
    A=tr([(105,195),(150,165),(210,180),(255,230),(275,300),(272,352),(225,358),(165,415),(140,380),(115,320),(95,270)],h); B=tr([(395,478),(440,510),(465,570),(455,640),(420,700),(360,725),(310,700),(290,650),(270,610),(265,580),(310,560),(350,530)],h)
    for P in(A,B): S.vach(P.buffer(-1.4),0,h-.6,K); S.khoi(orient(P.buffer(.8)),4.5,5,TR,TR); S.khoi(orient(P.buffer(1)),h-.7,h+.5,TR,TR); S.phang(P.buffer(-.6),h+.55,BT); [S.hop(q.x,q.y,0,.35,.35,h-.7,TR) for q in(P.exterior.interpolate(t,normalized=True) for t in np.linspace(0,1,22,endpoint=False))]
    a=[(165,415),(195,388),(225,358),(275,352)]; b=[(180,460),(215,440),(255,420),(300,390)]; c=[(210,520),(255,490),(300,465),(350,435)]; d=[(250,568),(310,560),(350,530),(408,470)]; Z=(h,h-2.6,h-2.4,h)
    S.luoi([[(*q3(*p,z),z) for p in r] for r,z in zip((a,b,c,d),Z)],LU); M_=dg(*[q3(*p,h-2) for p in(*a,*[r[-1] for r in(b,c)],*d[::-1],*[r[0] for r in(c,b)])]); S.vach(orient(M_.buffer(-1.2)),0,h-2.7,K)
    can=[(280,315),(330,340),(370,370),(400,460)]; tro=[(278,352),(300,390),(350,435),(405,468)]; S.luoi([[(*q3(*p,5),4.6) for p in can],[(*q3(*p,h),h-.6) for p in tro]],KT)
    x,y=q3(535,205,0); S.phang(Point(x,y).buffer(5.6),.2,T['DA']); [S.khoi(Point(x,y).buffer(r),0,z,vl('gachDP','#a5623f'),T['NUOC'] if z<1 else vl('gachDP')) for r,z in((5.4,.7),(3.2,1.7),(1.3,3.2))]; return U([A,B])
def sala_dong():
    """Thiso Mall, thap Thisofic, Sarimi, Sarica, Sarina, nha pho, biet thu tho phia dong"""
    k=.95; o=(1350,1100); SI=[g('sala',V,42,k,o) for V in([(72,130),(230,65),(245,150),(270,195),(268,275),(205,280),(190,170),(110,187)],[(230,340),(290,325),(325,420),(362,510),(295,540),(255,450)],[(360,650),(420,620),(460,690),(520,780),(460,805),(420,760)],[(525,880),(570,835),(640,920),(705,980),(690,1010),(560,1070),(530,1025),(620,985),(600,960)])]
    SC=[dg(*[ng(p,29) for p in V]) for V in([(979,-357),(1000,-350),(1008,-352),(1014,-363),(1023,-383),(1030,-397),(1028,-419),(1012,-426),(1009,-418),(1013,-409),(1008,-398),(1003,-390),(996,-371),(983,-370)],[(1033.5,-466),(1049,-458),(1060,-461),(1068,-475),(1075,-489),(1083,-505),(1078.5,-517),(1071,-535),(1062.5,-531),(1066,-514),(1061,-500),(1056,-485),(1047.5,-472),(1037,-474)])]
    SN=[g('sala',V,34,1.4,(2080,350)) for V in([(105,692),(485,492),(520,575),(135,772)],[(590,455),(930,278),(968,355),(635,505)],[(1035,222),(1375,35),(1428,120),(1078,290)])]
    np_=[dai(t,a,b,44,14) for t,a,b in NP]+[g('sala',V,14) for V in([(2134,1011),(2208,983),(2199,1169),(2143,1172)],[(2160,1258),(2218,1221),(2276,1347),(2213,1384)])]
    M,T,S,rng=moi(*SI,*SC,*SN,*np_[:-4],dg((480,-20),(690,20),(690,-130),(480,-130)),seed=36); vl=M.vl; TR=vl('trang','#ece6d8'); K=vl('kinhNP','#4b5c66',8)
    ma,vp=thiso(M,T,S,rng); le=showroom(M,T,S); de=sarimi(M,T,S,SI,rng); thap_tang(M,T,S,SC,29,(5,3.5),(8.2,3.3),rng,'sc',46); thap_tang(M,T,S,SN,35,(7,3.5),(7.2,3.3),rng,'sc',46)
    for V in([(945,245),(1020,212),(1048,300),(985,330)],[(500,500),(575,455),(608,535),(545,560)]):
        q=g('sala',V,6,1.4,(2080,350)).difference(U(SN).buffer(3)); [S.khoi(t.buffer(2.2,join_style=2),0,5.6,vl('daSC','#cdb893'),T['DA']) or ho(M,t,5.6,TR,T['NUOC']) for t in ds(q)]
    hs=dg(*[(1015,-436),(1035,-426),(1048,-418),(1057,-436),(1045,-441),(1020,-449)]).difference(U(SC).buffer(2)); [ho(M,t,.3,TR,T['NUOC']) for t in ds(hs)]
    for P in np_: pho(M,T,S,P)
    XT=vl('xiMang','#8d8579'); XD=vl('xiMangDam','#5d574f'); M.p('bd')
    for a,b in(((150,625),(1215,85)),((318,950),(1420,385))):
        A=_cs(a[0]/1.15+2180,a[1]/1.15+1000); B=_cs(b[0]/1.15+2180,b[1]/1.15+1000); an=math.atan2(B[1]-A[1],B[0]-A[0]); D=math.dist(A,B); n=round(D/30.4)
        for i in range(n+1):
            for h_ in(-1,1): t=D*i/n+(h_*7); y=h_*16.5; M.dat('bd',A[0]+math.cos(an)*t-math.sin(an)*y,A[1]+math.sin(an)*t+math.cos(an)*y,0,an+(0 if h_<0 else math.pi),(1.22,1.4,1))
        for sg in(-1,1): viahe(M,LineString([(A[0]+math.cos(an)*t-math.sin(an)*sg*37,A[1]+math.sin(an)*t+math.cos(an)*sg*37) for t in(-10,D+10)]),9,rng)
    L=M.p('bd'); L.hop(0,0,0,20,16,3.6,XT); L.hop(-2,1,3.6,16,14,7,XT); L.hop(-2,1,10.6,17,15,.5,XD); L.hop(2,3,11,8,7,2.8,XT); L.hop(12,0,0,8,12,3.3,XD)
    for x in(-7,-2.4,2.2):
        for z in(.5,4.2,7.6): L.tu((x-1.6,-8.06 if z<1 else -6.06,z),(x+1.6,-8.06 if z<1 else -6.06,z),(x+1.6,-8.06 if z<1 else -6.06,z+2.5),(x-1.6,-8.06 if z<1 else -6.06,z+2.5),K); L.tu((x+1.6,8.06,z),(x-1.6,8.06,z),(x-1.6,8.06,z+2.5),(x+1.6,8.06,z+2.5),K)
    tr=U([*SC,*SN,*np_,*de,ma,vp,le]).buffer(2.8); cong_vien(M,T,S,rng,tr)
    for a,b in(((2120,860),(3060,380)),((1700,1120),(1790,1560)),((1840,1700),(2170,2090)),((1420,1300),(1560,1640)),((1700,1800),(1900,2180)),((2090,1000),(2130,1400))): viahe(M,LineString([_cs(*a),_cs(*b)]),8,rng,tr)
    for t,a,b in NP:
        d=math.dist(a,b); n=(-(b[1]-a[1])/d*38,(b[0]-a[0])/d*38); viahe(M,LineString([px((ANH[t][0]-417548)*256+p[0]+n[0],(ANH[t][1]-246360)*256+p[1]+n[1]) for p in(a,b)]),10,rng,tr)
    return M,dict(ma=ma,vp=vp,si=SI,sc=SC,sn=SN,z=(33.5,112,42.4,29,35))
_cs=lambda x,y:px((ANH['sala'][0]-417548)*256+x,(ANH['sala'][1]-246360)*256+y)
