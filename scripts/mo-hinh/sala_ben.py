"""Cum ben du thuyen khu do thi Sala, dung 01/01/2027 THEO PHOI CANH, CHUA XAY (Tu chon phuong an A 01/01/2027: lam cum nay truoc).
Nguon: phoi canh toan khu nhin thang va phoi canh dem trong bai sala-dai-quang-minh (anh 01, 03). W(x,y) doi diem anh 01 (1942 x 1293) ra toa do that, khop theo nga tu, duong va lo dat tren anh ve tinh, sai so khoang 6 m. Lo nha thap tang va day can ho lay thang theo duong da lam tren anh ve tinh (V(x,y), diem anh ghep 1932).
Uoc tinh: moi chieu cao, so tang; quy doi tu goc may phoi canh dem, lay Savila 42,4 m lam thuoc. Chu dau tu cong bo ben 65 cho dau."""
from sala_them import *
from metropole import mot,tam_,ngoai,trong
from bo_song import cong
def _q(u,v,z=0): return mer(11880900+u*.5,1207250-v*.5)
def W(x,y): return _q(1.78844678*x+.779395246*y-2307.44407,-.842052491*x+1.86601516*y+1287.34517)
def V(x,y): k=2000/1932; return _q(x*k,y*k)
def pw(*P): return dg_([W(*p) for p in P])
def mem(*P,n=72): return orient(Polygon(cong([W(*p) for p in P],n,True)).buffer(0))
def nhan4(A,B):
    """anh xa phoi canh tu bon goc A (phoi canh) sang bon goc B (anh ve tinh)"""
    M,b=[],[]
    for (x,y),(u,v) in zip(A,B): M+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; b+=[u,v]
    h=np.linalg.solve(np.array(M,float),np.array(b,float)); return lambda x,y:V((h[0]*x+h[1]*y+h[2])/(h[6]*x+h[7]*y+1),(h[3]*x+h[4]*y+h[5])/(h[6]*x+h[7]*y+1))
def tl(P,k,c=None): c=c or P.centroid; return orient(affinity.scale(P,k,k,origin=(c.x,c.y)))
def vong(P,n=72):
    r=P.exterior; c=P.centroid; s0=max(range(n),key=lambda i:r.interpolate(i/n,normalized=True).x); return np.array([r.interpolate((s0/n+i/n)%1,normalized=True).coords[0] for i in range(n)])
def san_tron(S,P,z,day,mat,duoi=None): S.khoi(P,z,z+day,mat,mat); S.phang(P,z,duoi if duoi is not None else mat,.6)
ZL=.7
def ben():
    dat=pw((1667,414),(1857,418),(1880,470),(1906,522),(1932,562),(1942,600),(1928,634),(1897,645),(1884,621),(1881,598),(1868,591),(1853,573),(1850,551),(1832,541),(1684,541),(1684,727),(1667,727)); dat=orient(dat.buffer(-4).buffer(4,quad_segs=5))
    nuoc=pw((1683,540),(1834,540),(1852,550),(1855,572),(1870,590),(1883,597),(1886,622),(1745,692),(1683,728))
    M,T,S,rng=moi(dat,Point(V(560,1200)),Point(V(560,1420)),seed=91); bo_(M,T); vl=M.vl; TR=vl('trangBen','#eceae4'); K=vl('kinhBen','#5b7f8c',8); K2=vl('kinhBen2','#35525f',8); AM=vl('kinhAm','#c9a36a',8); DA=vl('daBen','#c9bfae'); GO=vl('goBen','#a87c52'); DONG=vl('dongBen','#8a5f43'); CAT=vl('sanVang','#c8a36c'); NX=vl('maiXanhDam','#4f6b53'); DEN=vl('khungBen','#4a4c4d'); NS=vl('nuocVinh','#2a3b34',3); LA=T['LAN']; CO=T['CO']
    # --- mat nuoc, ke, duong dao
    S.phang(nuoc,.1,NS); S.vach(dat,0,ZL,DA); S.phang(dat,ZL,CO); ke=dat.difference(dat.buffer(-2.6)); S.phang(ke,ZL+.05,DA); S.phang(pw((1668,414),(1684,414),(1684,727),(1668,727)).intersection(dat).buffer(-3.6),ZL+.06,T['LAT'])
    dg=pw((1667,506),(1840,506),(1848,500),(1858,508),(1860,521),(1850,533),(1838,530),(1667,530)); S.phang(dg.buffer(-.5).buffer(.5),ZL+.07,vl('nhuaBen','#5a5a58'))
    # --- cau tau, de chan song
    de=pw((1742,677),(1752,677),(1888,616),(1895,633),(1742,697)); S.khoi(de,0,1.1,DA,DA); S.phang(pw((1754,679),(1884,620),(1886,624),(1754,683)),1.16,GO)
    th=[]
    def cau(p,q,w=2.6): a,b=W(*p),W(*q); L=LineString([a,b]).buffer(w/2,cap_style=2); S.khoi(orient(L),.45,.75,GO,GO); return L
    cau((1852,569.5),(1711,569.5),3); cau((1777,668),(1777,590),3); cau((1777,625),(1704,625),3); cau((1830,645),(1830,603),3)
    fa=[1713,1726,1738,1751,1763.5,1775,1787,1799,1811,1823.5,1835]; fb=[1706,1719,1733,1747,1762]
    for xs,y in((fa,569.5),(fb,625)):
        for x in xs: [cau((x,y+s*1),(x,y+s*13),1.3) for s in(-1,1)]
        for a,b in zip(xs,xs[1:]):
            for s in(-1,1): th+=[((a+(b-a)*t),y+s*8.5,s) for t in(.28,.72)]
    for y in(611,627,643): cau((1778,y),(1791,y),1.3)
    for y in(614,631): cau((1829,y),(1817,y),1.3)
    L=M.p('thA')      # du thuyen co buong lai, dai 11 m, mui huong +y
    def than(L,l,b,h,mat):
        R=[(-b/2,-l/2),(b/2,-l/2),(b/2,l*.12),(b*.3,l*.36),(0,l/2),(-b*.3,l*.36),(-b/2,l*.12)]; D=[(x*.72,y*.94) for x,y in R]
        for i in range(7): j=(i+1)%7; L.tu((*D[i],.15),(*D[j],.15),(*R[j],h),(*R[i],h),mat)
        o=L.dinh([(*p,h) for p in R],mat); L.i+=[v for i in range(1,6) for v in(o,o+i,o+i+1)]
    than(L,11,3.5,1.5,TR); L.hop(0,-1,1.5,2.5,5,1.2,K2); L.hop(0,-1.3,2.7,2.7,5.2,.18,TR); L.hop(0,-2.2,2.88,1.9,2,.8,TR)
    L=M.p('thB'); than(L,9.5,2.9,1.2,TR); L.hop(0,-.6,1.2,1.7,3.6,.6,TR); L.hop(0,.5,1.2,.14,.14,11,DEN); L.hop(0,-1.6,2.3,.16,4.2,.2,TR)
    a0=math.atan2(*(np.subtract(W(1713,560),W(1713,580))[::-1]))-math.pi/2
    for i,(x,y,s) in enumerate(th):
        if rng.random()<.8: p=W(x,y); k=rng.uniform(.82,1.08); M.dat('thB' if i%3==1 else 'thA',*p,.05,a0+(0 if s<0 else math.pi),(k,k,k))
    for (x,y,g_) in((1786,619,1),(1786,635,1),(1822,622,1),(1858,604,.3)): M.dat('thA',*W(x,y),.05,a0+g_*math.pi/2,1)
    # --- thap canh quan o mui ben: cac tang hinh la xep lech, dinh la cau kinh co vom cay
    P0=mem((1869,523),(1882,527),(1897,543),(1907,566),(1904,580),(1888,583),(1868,578),(1853,561),(1853,542),(1860,527)); c=Point(W(1880,556)); S.phang(ngoai(P0,2.5),ZL+.08,T['LAT']); z=ZL
    for k,(s,h) in enumerate(((1,4.6),(.84,4.4),(.68,4.2),(.53,4.2))):
        P=tl(P0,s,c); S.vach(orient(tl(P0,s-.07,c)),z,z+h,AM if k==0 else K); san_tron(S,P,z+h,.75,TR); q=P.buffer(-.7); tren=tl(P0,(.84,.68,.53,.3)[k],c); S.phang(q.difference(tren),z+h+.8,(CO,CO,DONG,NX)[k]); S.vach(orient(P.buffer(-.25)),z+h+.75,z+h+1.75,LA); rai_cay(M,q.difference(tren.buffer(.6)),(26,16,0,8)[k],rng,(1.2,2.8),z+h+.75,ten=('buiCay','cay')) if k!=2 else 0; z+=h+.75
    R=8.2; zc=z+R*.72; n=24
    for a,b,mat in((-.8,.45,vl('kinhCau','#7fb4c8',8)),(.45,1.5708,vl('vomCay','#4c7a35',6))): S.luoi([[(c.x+R*math.cos(f)*math.cos(t),c.y+R*math.cos(f)*math.sin(t),zc+R*math.sin(f)) for t in np.linspace(0,TAU,n+1)] for f in np.linspace(a,b,6)],mat)
    zt=zc+R; S.phang(mem((1865,512),(1880,516),(1905,545),(1925,575),(1918,586),(1908,566),(1888,535),(1866,521)),ZL+.1,T['LAT']); rai_cay(M,pw((1895,595),(1935,590),(1936,615),(1920,632),(1898,638),(1890,612)),46,rng,(2.5,6),ZL,ten=('cay','cay2','buiCay','dua')); S.phang(mem((1903,602),(1922,596),(1930,612),(1915,624),(1902,618)),ZL+.1,CAT)
    # --- nha mai vo so
    R0=mem((1684,455),(1690,437),(1708,431),(1750,429),(1795,437),(1832,452),(1853,469),(1843,482),(1810,488),(1768,489),(1722,483),(1692,472)); R3=mem((1693,455),(1697,441),(1712,436),(1752,435),(1788,445),(1812,462),(1790,473),(1755,478),(1712,472),(1697,466)); S.phang(pw((1688,447),(1700,430),(1846,440),(1852,470),(1843,499),(1690,499)),ZL+.1,CAT)
    a,b=vong(R0),vong(R3); tr=lambda t:orient(Polygon(a+(b-a)*t).buffer(0)); z=ZL
    for k,(t,h) in enumerate(((0,4.6),(.34,3.9),(.67,3.6))):
        P=tr(t); S.vach(trong(P,1.9),z,z+h,AM if k==0 else K); san_tron(S,P,z+h,1,TR); S.phang(trong(P,.9).difference(tr(t+.33 if k<2 else 1)),z+h+1.03,DONG); S.vach(trong(P,.3),z+h+1,z+h+1.9,LA); z+=h+1
    S.vach(trong(R3,.5),z,z+2.4,K); z+=2.4; ring=vong(R3); cc=np.array([R3.centroid.x,R3.centroid.y]); S.vach(orient(R3),z-.3,z+.7,TR); S.phang(orient(R3),z-.3,TR,.6); S.luoi([[(*(cc+(p-cc)*s),z+.7+3.2*(1-s*s)) for p in np.r_[ring,ring[:1]]] for s in(1,.85,.68,.5,.3,.001)],vl('maiVoSo','#dfe3e6')); zvs=z+3.9
    rai_cay(M,pw((1690,418),(1850,420),(1852,436),(1800,433),(1700,426)),44,rng,(3,6.5),ZL,ten=('cay','cay2','buiCay')); rai_cay(M,pw((1858,440),(1900,520),(1866,505)),30,rng,(3,6.5),ZL,ten=('cay','cay2')); rai_cay(M,pw((1690,500),(1838,500),(1838,505),(1690,505)),22,rng,(3,5),ZL); [M.dat('dua',*W(x,535),ZL,x,7) for x in range(1692,1832,9)]; [M.dat('dua',*W(1675,y),ZL,y,7) for y in range(545,722,10)]; [S.hop(*W(1680,y),ZL,3.5,7,3,TR,a0) for y in(571,596,658,719)]
    # --- thap cong co ho boi tren de
    DE=orient(pw((1548,416),(1640,416),(1640,497),(1548,497)).buffer(-15).buffer(15,quad_segs=7)); w=4; m=mot(M,'hoA'); tam_(m,w,0,4.6,AM,.9,.6); m.hop(-2,.1,0,.5,.8,4.6,DONG); m.hop(0,-.2,4,w,1,.6,DONG,day=True)
    m=mot(M,'hoB'); tam_(m,w,0,4.6,K2,.2); [tam_(m,w,0,4.6,DONG,-.12,1,x-.09,x+.09) for x in(-2,-1,0,1)]
    thap(M,DE,0,1,4.6,lambda *_:'hoA',w,None); thap(M,DE,4.6,1,4.6,lambda *_:'hoB',w,None); D2=ngoai(DE,1.2); S.khoi(D2,9.2,9.9,TR,TR); S.phang(D2,9.2,TR,.6); S.vach(DE,9.9,14.6,K); san_tron(S,D2,14.6,1.2,TR); ZD=15.8; S.phang(trong(D2,1),ZD+.04,T['LAT']); S.vach(trong(D2,.25),ZD,ZD+1.1,LA)
    H0=mem((1571,474),(1569,452),(1576,433),(1596,424),(1618,423),(1635,429),(1639,442),(1632,453),(1618,453),(1606,459),(1600,471),(1594,482),(1581,484)); hb_=mem((1606,478),(1609,466),(1620,460),(1634,461),(1636,474),(1631,486),(1618,489),(1608,486)); S.phang(hb_.buffer(3.2),ZD+.08,GO); ho(M,hb_,ZD+.1,TR,T['NUOC']); g=pw((1550,425),(1568,425),(1566,490),(1550,490)).intersection(DE.buffer(-1.5)); S.phang(g,ZD+.1,CO); rai_cay(M,g,16,rng,(2,4.5),ZD,ten=('cay','buiCay','dua'))
    HF=3.55; nT=21; zT=ZD
    for f in range(nT+1):
        if f<5: d=4.6-.85*f
        elif f<14: d=.3+.7*math.sin((f-5)*.5)
        else: d=-2.2+.5*math.sin((f-14)*.6)
        if f in(5,14): d+=2.6
        P=orient(H0.buffer(d).simplify(.12)); day=.95 if f not in(5,14,nT) else 1.5
        if f: S.khoi(P,zT-.35,zT-.35+day,TR,TR); S.phang(P,zT-.35,TR,.6)
        if f==nT: break
        I=orient(H0.buffer(d-1.5).simplify(.12)); S.vach(I,zT,zT+HF,K if f%4 else AM if f<2 else K2)
        if f%2 and f>4: S.vach(orient(P.buffer(-.15)),zT+.6,zT+1.2,LA)
        zT+=HF
    zh=zT+1.15; q=trong(H0,5); S.vach(q,zh,zh+3.6,K); S.phang(orient(H0.buffer(-2.6)),zh+3.6,TR,.6); S.khoi(orient(H0.buffer(-2.6)),zh+3.6,zh+4.2,TR,vl('maiThapCong','#8fa3b5')); zh+=4.2
    # --- day can ho noi tiep Savila: ba khoi, de thuong mai chung
    f3=nhan4(((1363,530),(1650,530),(1650,573),(1363,573)),((543,1105),(1012,862),(1040,922),(560,1176))); hcn=lambda f,x0,y0,x1,y1:dg_([f(x0,y0),f(x1,y0),f(x1,y1),f(x0,y1)])
    m=mot(M,'c3G'); tam_(m,w,0,4.8,AM,1,.6); m.hop(-2,.1,0,.7,.9,4.8,TR); m.hop(0,-.2,4.1,w,1.2,.7,TR,day=True)
    m=mot(M,'c3P'); tam_(m,w,0,4.4,K2); [tam_(m,w,0,4.4,DONG,-.15,1,x-.12,x+.12) for x in(-2,-.7,.7)]; m.hop(0,-.15,3.9,w,.5,.5,TR)
    H=3.6; m=mot(M,'c3A'); tam_(m,w,0,H,K2); [tam_(m,w,0,H,DEN,-.22,.95,x-.08,x+.08) for x in(-2,-1.2,-.4,.4,1.2)]; m.hop(0,-.15,-.15,w,.5,.3,TR)
    m=mot(M,'c3B'); tam_(m,w,0,H,K,.9,.7); m.hop(0,-.1,-.15,w,1.8,.3,TR,day=True); m.tu((-2,-.95,.15),(2,-.95,.15),(2,-.95,1.15),(-2,-.95,1.15),LA); m.hop(-2,-.1,0,.3,1.6,H,DEN)
    lo3=hcn(f3,1369,535,1646,569); S.phang(lo3.buffer(4),.08,T['LAT']); thap(M,lo3,0,1,4.8,lambda *_:'c3G',w,None); thap(M,lo3,4.8,2,4.4,lambda *_:'c3P',w,T['LAT'],TR); z0=13.6; KH=[hcn(f3,*b) for b in((1371,539,1469,565),(1479,539,1536,565),(1549,539,1645,565))]; v=lo3.buffer(-1).difference(U(KH).buffer(1)); S.phang(v,z0+.1,CO); rai_cay(M,v,40,rng,(1.4,4),z0,ten=('cay','buiCay','dua'))
    for P,tu,hx in zip(KH,(((1372,1385),(1391,1404),(1437,1448),(1454,1468)),((1481,1494),(1502,1514),(1521,1535)),((1551,1563),(1571,1583),(1614,1626),(1631,1644))),((1405,1436),None,(1584,1613))):
        thap(M,P,z0,8,H,lambda i,k,nk,ff,nn,g_:'c3A' if nk<=3 or k%5 in(0,3) else 'c3B',w,T['LAT'],TR); zr=z0+8*H
        for x0,x1 in tu: t=hcn(f3,x0,542,x1,562); khung_dinh_(S,t,zr,4.2,DEN); q=trong(t,2); S.khoi(q,zr,zr+3.2,DEN,T['MAI'])
        if hx: ho(M,hcn(f3,hx[0]+1,548,hx[1]-1,557),zr+.1,TR,T['NUOC']); rai_cay(M,hcn(f3,hx[0],558,hx[1],563),8,rng,(1.2,2.6),zr,ten=('buiCay','dua'))
    # --- nha pho ven ben: mai doc mau da phien, hai day cuoi la khoi thuong mai
    TU=vl('tuongBenNP','#e6e2da'); DP=vl('maiDaPhien','#66727f'); m=mot(M,'npA'); tam_(m,w,0,4.2,AM,.9,.6); m.hop(-2,.2,0,.4,.7,4.2,TU); m.hop(0,-.1,3.6,w,.8,.6,TU,day=True)
    h=3.5; m=mot(M,'npB'); tam_(m,w,0,h,TU); tam_(m,w,.3,2.8,K2,-.04,.9,-1.6,.5); tam_(m,w,.9,2.6,K2,-.04,.9,.95,1.6); m.hop(-.5,-.3,-.1,2.6,1,.2,TU,day=True); m.tu((-1.8,-.78,.1),(.8,-.78,.1),(.8,-.78,1.1),(-1.8,-.78,1.1),LA)
    m=mot(M,'npC'); tam_(m,w,0,h,TU); tam_(m,w,0,2.9,K,-.04,.9,-1.5,1.5); tam_(m,w,2.9,3.2,DEN,-.08,.9,-1.7,1.7)
    fa_=nhan4(((1353,578),(1648,578),(1648,637),(1325,637)),((568,1203),(1062,948),(1118,1060),(552,1345))); fb_=nhan4(((1308,662),(1648,662),(1648,697),(1300,697)),((560,1385),(1137,1087),(1166,1140),(550,1440))); XX=[(1390,1424),(1430.5,1464.5),(1471,1505),(1511.5,1545.5),(1552,1586)]; np_=[]
    for f,y0,y1,x0 in((fa_,582,600,1356),(fa_,608,630,1342),(fb_,667,689,1309)):
        for a_,b_ in [(1349.5,1383.5)]*(x0<1345 and f is fb_)+[(x0 if f is fa_ else 1311,1383.5 if f is fa_ else 1343)]+XX: np_.append((hcn(f,a_,y0,b_,y1),f,y0<605 or f is fb_))
    for P,f,_ in np_:
        thap(M,P,0,1,4.2,lambda i,k,nk,ff,nn,g_:'npA' if nk>5 else 'npC',w,None); thap(M,P,4.2,2,h,lambda i,k,nk,ff,nn,g_:'npB' if (k//2+ff)%2==0 else 'npC',w,T['MAI']); zr=4.2+2*h; S.vach(P.buffer(.2,join_style=2),zr-.3,zr+.5,TU)
        r=orient(P.minimum_rotated_rectangle); e=max(canh(r),key=lambda t:t[2]); A_,B_,d,an=e; W_=r.area/d; nu=max(1,round(d/8.4)); ux,uy=math.cos(an),math.sin(an); g_=lambda u,v_:(A_[0]+ux*u-uy*v_,A_[1]+uy*u+ux*v_)
        for i in range(nu):
            u0,u1=i*d/nu+.15,(i+1)*d/nu-.15; hh=3.1 if i%2 else 2.3
            for v0,v1 in((.8,W_*.44),(W_*.56,W_-.8)):
                p=[g_(u0,v0),g_(u1,v0),g_(u1,v1),g_(u0,v1)]; zb=zr+1.6; vm=(v0+v1)/2; n0,n1=(*g_(u0,vm),zb+hh),(*g_(u1,vm),zb+hh)
                S.vach(orient(Polygon(p)),zr,zb,TU); S.tu((*p[0],zb),(*p[1],zb),n1,n0,DP); S.tu((*p[2],zb),(*p[3],zb),n0,n1,DP); S.tu((*p[1],zb),(*p[2],zb),n1,n1,TU,.9); S.tu((*p[3],zb),(*p[0],zb),n0,n0,TU,.9)
    for f,b,kt in((fa_,(1592,582,1645,632),1),(fb_,(1591,667,1645,690),0)):
        P=hcn(f,*b); kx=hcn(f,1613,b[1]-1,1623,b[1]+(14 if kt else 6)); P=lon_(P.difference(kx)); thap(M,P,0,1,4.8,lambda *_:'c3G',w,None); thap(M,P,4.8,3,3.9,lambda i,k,nk,ff,nn,g_:'c3B' if k%3==1 else 'npC',w,T['LAT'],TU,None); zr=4.8+11.7; q=trong(P,4); S.khoi(q,zr,zr+3.2,TU,T['MAI']); rai_cay(M,P.buffer(-1).difference(q),14,rng,(1.2,2.6),zr,ten=('buiCay','cay'))
    # --- nen co cac lo, cay duong pho
    for f,b in((fa_,(1340,577,1649,637)),(fb_,(1302,661,1649,697))): L_=hcn(f,*b); S.phang(L_.difference(U([p for p,_,_ in np_])),.06,CO)
    S.phang(ngoai(DE,7).difference(DE),.06,T['LAT'])
    for i,(x,y) in enumerate(((1690,514),(1712,514),(1745,522),(1780,514),(1815,522),(1700,522))): M.dat('xe',*W(x,y),ZL+.1,a0+math.pi/2,1,i*3%16)
    D=U([lo3,DE]+[p for p,_,_ in np_]).buffer(2)
    for f,x0,x1,ys in((f3,1372,1645,(531,573)),(fa_,1356,1645,(577,604,636)),(fb_,1315,1645,(661,696))):
        for y in ys: viahe(M,LineString([f(x,y) for x in np.linspace(x0,x1,12)]),8.5,rng,D)
    for f,x0,x1,y0,y1 in((fa_,1390,1588,601,607),): S.phang(hcn(f,x0,y0,x1,y1),.08,CO)
    return M,dict(dat=dat,nuoc=nuoc,de=de,ho=H0,c3=KH,np=[p for p,_,_ in np_],vs=R0,mui=P0,z=(zh,zvs,zt))
def khung_dinh_(S,P,z,h,mat):
    for A,B,d,a in canh(P): S.hop(*A,z,.4,.4,h,mat,a); S.hop((A[0]+B[0])/2,(A[1]+B[1])/2,z+h-.35,d+.4,.4,.35,mat,a,day=True); [S.hop(A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,z,.18,.3,h,mat,a) for t in(.25,.5,.75)]
