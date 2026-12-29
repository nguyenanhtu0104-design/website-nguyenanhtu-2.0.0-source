"""Sycamore: ba cum cao tang doc Hung Vuong, Orchard Collection, The Orchard va Orchard Mansion.
Hinh khoi theo phoi canh va tong mat bang cua chu dau tu, khop duong noi khu tren anh ve tinh.
Cach dung: python3 sycamore.py cao|oc|thap tep.bin"""
from nha import *
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); AI=sys.argv[1]; ra=sys.argv[2]; XO=53.1; g0=rad(XO)
def mo(tam): M=MoHinh(tam); caycoi(M); return M,M.vl
def cao():
    M,vl=mo((-645,W(1897))); rng=np.random.default_rng(3); H=3.3
    XT=vl('xamTrang','#d8d3c9'); DO=vl('doDat','#a5492e'); KINH=vl('kinh','#37454e',8); KS=vl('kinhSang','#b9c2c3',8); XAM=vl('xam','#8b8883'); XD=vl('xamDam','#4b4a49'); KEM=vl('kem','#e4dcc8'); XANH=vl('xanhLa','#8fa04a'); LAN=vl('lanCan','#5b666a',1); NAU=vl('nau','#4c3d36'); NAUS=vl('nauSang','#7d6456'); DONG=vl('dong','#b8623a'); SAN=vl('sanMai','#a19c92'); HANG=vl('hang','#3f5a2a',6); CO=vl('co','#5b7a3c',6); NUOC=vl('nuoc','#1fa3b8',3); DA=vl('da','#c3bbad',4); SHOP=vl('shop','#ffffff',5); GO=vl('go','#a9794f',7); TRANG=vl('trang','#f0ece2')
    S=M.p('than'); de_all=[]
    # mo-dun
    o_cua(M,'hTrang',3.3,H,XT,KINH,XT,.7,.35,H-.35,gom=TRANG); o_cua(M,'hXam',3.3,H,XAM,KS,XT,.6,gom=XT); L=o_ban(M,'hCay',3.6,H,DO,KINH,XT,LAN,1.6,None,HANG); o_cua(M,'hDo',3.3,H,DO,KINH,DO,.42)
    o_cua(M,'iKem',3.3,H,KEM,KINH,TRANG,.58,gom=TRANG); o_ban(M,'iBan',3.3,H,XAM,KINH,KEM,LAN,1.3,KEM); L=o_ban(M,'iXanh',3.3,H,XANH,KINH,KEM,LAN,1.3,XANH); o_cua(M,'iTim',3.3,H,XD,KINH,XAM,.6)
    o_cua(M,'gDam',3.3,H,NAU,KINH,NAUS,.62,gom=NAUS); o_cua(M,'gSang',3.3,H,NAUS,KS,XT,.55,gom=NAU); o_ban(M,'gBan',3.3,H,NAU,KINH,NAUS,LAN,1.2,NAUS)
    def khu(x,y,L,B): # L doc duong, B sau; v duong = phia tay bac (duong noi khu)
        T=truc(x,y,XO); return T,lambda a,b,c,d:orient(Polygon([T(a,b),T(c,b),T(c,d),T(a,d)]))
    def nen(T,R,L,B,de):
        lo=R(-L/2,-B/2,L/2,B/2); S.phang(lo.difference(de),.1,DA); hang_cay(M,[T(-L/2+3,B/2-1.5),T(L/2-3,B/2-1.5)],9,rng,(5,7)); de_all.append(lo)
        for k in range(16): M.dat('nguoi',*T(rng.uniform(-L/2,L/2),-B/2+rng.uniform(0,3)),.12,k,1,int(rng.integers(1,9)))
    # === Orchard Heights: chu U mo ra Hung Vuong, ho boi 50 m tren de
    T,R=khu(-755,2044.5,0,0); de=R(-49,-23,49,23); z0=11; nen(T,R,128,54,de)
    de_shop(M,de,0,z0,DO,rng,SHOP,6,DA,TRANG,TRANG)
    for k in range(3): S.vach(de.buffer(1.1-.25*k,join_style=2),4.8+k*2.6,5.3+k*2.6,TRANG if k%2 else DO); S.vach(de.buffer(.9,join_style=2),5.3+k*2.6,6.2+k*2.6,HANG)
    canhL,canhR=R(-48,-13.5,-31.5,22),R(31.5,-13.5,48,22); giua=R(-20.5,2,20.5,22); b1,b2=R(-31.5,3.5,-20.5,20),R(20.5,3.5,31.5,20)
    tat=ops.unary_union([canhL,canhR,giua,b1,b2])
    def ch(i,k,n,f,N,a):
        w=(a-XO)%360
        if 250<w<290: return 'hTrang'
        if n>9 and k in(n//2-1,n//2) : return ['hDo']
        return 'hCay' if (f%4==0 and k%2==0) else 'hDo' if k in(0,n-1) else 'hTrang' if k%3 else 'hXam'
    for p,n in((canhL,24),(canhR,24),(giua,20),(b1,18),(b2,18)):
        thap(M,p,z0,n,H,(lambda i,k,nk,f,N,a:'hDo' if nk>8 and k in(3,nk-4) else 'hXam' if k%2 else 'hTrang') if p in(giua,b1,b2) else ch,3.3,SAN,DO,che=tat.buffer(-.3),vien_cao=1.5,goc=DO)
        zt=z0+n*H; tum(M,p,zt,XT,.4,3); b=p.buffer(-1.5); rai_cay(M,b,int(b.area/22),rng,(2.5,4.5),zt)
    for p,n in((canhL,24),(canhR,24),(giua,20)):          # vom dat nung tren mai
        zt=z0+n*H+1.4; x0,y0=-1,1
        for A,B,d,a in canh(p,14):
            m=max(2,int(d/7)); 
            for k in range(m):
                c=(k+.5)*d/m; G=[]
                for t in np.linspace(0,math.pi,9): e=c-math.cos(t)*2.9; zc=zt+3.6*math.sin(t)**.7; G.append([(A[0]+math.cos(a)*e,A[1]+math.sin(a)*e,zc),(A[0]+math.cos(a)*e,A[1]+math.sin(a)*e,zt+5)])
                S.luoi(G,DO); P0=(A[0]+math.cos(a)*c,A[1]+math.sin(a)*c); S.hop(*P0,zt+4.9,d/m,.7,.6,DO,a,day=True); [S.hop(P0[0]+math.cos(a)*e,P0[1]+math.sin(a)*e,zt,.7,.7,5,DO,a) for e in(-d/m/2+.3,d/m/2-.3)]
    for s in(-1,1):                                         # ban cong vuon o hai dau hoi
        for f in range(0,24,4):
            for v in(-6,4,14): S.hop(*T(s*49.6,v),z0+f*H+1,3.4,6.5,.35,TRANG,g0,day=True); S.hop(*T(s*50.9,v),z0+f*H+1.3,.6,6.2,.8,HANG,g0); M.dat('cay',*T(s*50.2,v),z0+f*H+1.3,f+v,rng.uniform(5,7))
    w=orient(Polygon([T(*q) for q in((-24,-7),(-26,0),(24,0),(26,-6),(20,-10),(6,-9),(-8,-10.5),(-18,-10))])).buffer(1.5); ho(M,w,z0+.05,TRANG,NUOC)
    v=de.buffer(-1.5).difference(tat.buffer(1)).difference(w.buffer(1.5)); S.phang(v,z0+.04,CO); rai_cay(M,v,60,rng,(3,6),z0); [M.dat('du',*T(-22+k*5,-12.3),z0,k,1,1 if k%2 else 128) for k in range(9)]
    # === Orchard Hill: hai toa kem, diem xanh la, san ho giua
    T,R=khu(-642,1897.5,0,0); de=R(-80,-22,80,23); nen(T,R,182,54,de); z0=11
    de_shop(M,de,0,5,NAUS,rng,SHOP,6); 
    for A,B,d,a in canh(de.buffer(-.3,join_style=2)):
        n=int(d/1.5); S.tu((*A,5),(*B,5),(*B,z0),(*A,z0),XD,.8); [S.hop(A[0]+math.cos(a)*(k+.5)*d/n,A[1]+math.sin(a)*(k+.5)*d/n,5.4,.28,.5,z0-6,GO if k%7<4 else XAM,a) for k in range(n)]
    S.vach(de.buffer(.9,join_style=2),z0-.6,z0+1.0,KEM); S.phang(de.buffer(.9,join_style=2),z0,DA); S.vach(de.buffer(.9,join_style=2),4.8,5.5,GO)
    tat=[]
    for s in(-1,1):
        q=lambda a,b,c,d:R(*((s*a,b,s*c,d) if s>0 else (s*c,b,s*a,d)))
        p=orient(ops.unary_union([q(22,-6,78,10),q(24,-20,42,10),q(58,-20,76,10),q(30,8,48,21),q(56,8,74,21)]).buffer(.05,join_style=2).buffer(-.05,join_style=2)); tat.append(p); n=24
        def ch(i,k,nk,f,N,a,s=s):
            if (i*3+k)%5==0: return 'iXanh' if (f//3+i)%2==0 else 'iBan'
            if (i+k)%4==1: return 'iTim'
            return 'iBan' if k%2 else 'iKem'
        thap(M,p,z0,n,H,ch,3.3,SAN,KEM,vien_cao=1.6,goc=KEM); zt=z0+n*H; tum(M,affinity.scale(p,.8,.6),zt,XT,.35,3.6)
        for a,b in((28,-14),(66,-14),(39,15),(65,15)): S.hop(*T(s*a,b),zt+.2,13,9,3.4,KEM,g0); S.hop(*T(s*a,b),zt+3.6,14.5,10.5,.4,TRANG,g0,day=True)
    t2=ops.unary_union(tat); w=R(-17,-17,17,-4).buffer(-2).buffer(2); ho(M,w,z0+.05,TRANG,NUOC); v=de.buffer(-1).difference(t2.buffer(1.2)).difference(w.buffer(1.2)); S.phang(v,z0+.04,CO); rai_cay(M,v,70,rng,(3,6),z0)
    # === Orchard Grand: hai toa nau, vien dong
    T,R=khu(-546,1744.5,0,0); de=R(-52,-22,52,23); nen(T,R,116,54,de); z0=12
    de_shop(M,de,0,z0,NAU,rng,SHOP,5.5,DA,DONG,DONG)
    for A,B,d,a in canh(de): n=int(d/2.2); [S.hop(A[0]+math.cos(a)*(k+.5)*d/n+math.sin(a)*.2,A[1]+math.sin(a)*(k+.5)*d/n-math.cos(a)*.2,5.6,.35,.5,z0-6,DONG if k%5==0 else NAUS,a) for k in range(n)]
    tat=[]
    for s in(-1,1):
        q=lambda a,b,c,d:R(*((s*a,b,s*c,d) if s>0 else (s*c,b,s*a,d))); p=orient(ops.unary_union([q(12,-8,50,9),q(32,-20,50,9),q(12,-3,28,21)])); tat.append(p); n=23
        thap(M,p,z0,n,H,lambda i,k,nk,f,N,a:('gBan' if (k+i)%3==1 else 'gDam') if f<9+(i%3)*2 else('gBan' if (k+i)%3==1 else 'gSang' if k%2 else 'gDam'),3.3,SAN,NAU,vien_cao=2.8,goc=NAUS); zt=z0+n*H; tum(M,p,zt,NAUS,.35,3.8)
        for A,B,d,a in canh(p,7):
            nx,ny=math.sin(a),-math.cos(a); z1=z0+(11 if d>15 else 8)*H; S.hop((A[0]+B[0])/2+nx*.7,(A[1]+B[1])/2+ny*.7,z1,d+.8,1.2,.7,DONG,a,day=True)
            for t in(0,d): S.hop(A[0]+math.cos(a)*t+nx*.5,A[1]+math.sin(a)*t+ny*.5,z0,.6,.8,z1-z0,DONG,a)
            for t in np.arange(0,d,3.3): S.hop(A[0]+math.cos(a)*t+nx*.05,A[1]+math.sin(a)*t+ny*.05,zt,.35,.35,2.8,NAUS,a)
    t2=ops.unary_union(tat); w=R(-10,-18,28,-10).difference(t2.buffer(2)).buffer(-1).buffer(1); ho(M,w,z0+.05,TRANG,NUOC); v=de.buffer(-1).difference(t2.buffer(1.2)).difference(w.buffer(1)); S.phang(v,z0+.04,CO); rai_cay(M,v,50,rng,(3,5.5),z0)
    return M
def oc():
    """Orchard Collection: hai dai cong om vuon ho, theo mat bang trong tai lieu gioi thieu"""
    M,vl=mo((-1000,W(2170))); rng=np.random.default_rng(3); H=3.4
    # doi diem anh mat bang sang the gioi: hai moc (960,835)->(790,765), (88,1180)->(175,985) tren anh ve tinh 0,6 m
    a=complex(960,835); b=complex(88,1180); A=complex(-1280+786*.6,1640+772*.6); B=complex(-1280+178*.6,1640+986*.6); k=(B-A)/(b-a); f=lambda p:(lambda z:(z.real,W(z.imag)))(A+k*(complex(*p)-a)); print('ty le',abs(k))
    NAU=vl('nau','#5b4840'); NAUS=vl('nauSang','#8a6f60'); DONG=vl('dong','#b07a55'); KINH=vl('kinh','#3a464c',8); KS=vl('kinhSang','#b6b7af',8); LAN=vl('lanCan','#59605f',1); XT=vl('xamTrang','#cbbfae'); MAI=vl('maiDam','#46423f'); SAN=vl('sanMai','#6d6761'); HANG=vl('hang','#3f5a2a',6); CO=vl('co','#64803f',6); NUOC=vl('nuoc','#2a93a5',3); DA=vl('da','#b9ac9a',4); SHOP=vl('shop','#ffffff',5); TRANG=vl('trang','#ece7dc'); GACH=vl('gach','#9a6b50',4); CAT=vl('cat','#d9bd83',4)
    o_ban(M,'cBan',3.4,H,NAU,KINH,XT,LAN,1.35,NAUS); o_ban(M,'cBanCay',3.4,H,NAU,KINH,XT,LAN,1.35,NAUS,HANG); o_cua(M,'cNau',3.4,H,NAU,KINH,NAUS,.55,gom=NAUS); o_cua(M,'cSang',3.4,H,XT,KINH,DONG,.55,gom=NAUS); o_kinh(M,'cSanh',3.4,H+.6,KS,DONG)
    S=M.p('than')
    dai=[[(893,882),(840,874),(780,872),(720,879),(660,892),(600,907),(552,923)],[(456,962),(400,1008),(350,1054),(300,1104),(255,1158),(218,1200)],[(842,1014),(780,1006),(720,1009),(660,1021),(600,1040),(545,1062),(492,1090),(441,1138),(395,1196),(365,1246),(340,1300)],[(150,1203),(150,1318),(262,1318)],[(892,860),(892,910)]]
    W2=9.6; nhaa=[]
    for i,d in enumerate(dai):
        L=LineString([f(p) for p in d]); n=max(1,round(L.length/27)); 
        if i==3: ph=[orient(L.buffer(W2-1,cap_style=2,join_style=2))]
        elif i==4: continue
        else:                                   # cat thanh tung khoi 27 m, xe nhip lui ra vao nhu mat bang
            ph=[]
            for j in range(n):
                e0,e1=L.interpolate(j*L.length/n),L.interpolate((j+1)*L.length/n); dx,dy=e1.x-e0.x,e1.y-e0.y; q=math.hypot(dx,dy); nx,ny=-dy/q,dx/q; ch=(.9 if j%2 else -.9); ph.append(orient(Polygon([(e0.x+nx*(W2+ch),e0.y+ny*(W2+ch)),(e0.x-nx*(W2-ch),e0.y-ny*(W2-ch)),(e1.x-nx*(W2-ch),e1.y-ny*(W2-ch)),(e1.x+nx*(W2+ch),e1.y+ny*(W2+ch))])))
        U=ops.unary_union(ph)
        for j,p in enumerate(ph):
            F=10; che=U.difference(p).buffer(-.4)
            thap(M,p,0,1,4.0,lambda *a:'cSanh',3.4,che=che); 
            thap(M,p,4.0,F-1,H,lambda i_,k,nk,ff,N,a,j=j:'cSang' if (k%4==0 and j%3==1) else 'cNau' if k%4==3 or k==0 else 'cBanCay' if (ff*3+k*5+j)%7==0 else 'cBan',3.4,SAN,NAU,che=che,vien_cao=1.3,goc=NAUS)
            zt=4+(F-1)*H; r=p.minimum_rotated_rectangle.buffer(-2.6,join_style=2); 
            if i==3: r=p.buffer(-3,join_style=2)
            S.khoi(r,zt,zt+3.2,NAUS if j%2 else NAU,MAI); 
            for A0,B0,q,an in canh(p,12): 
                if not che.contains(Point((A0[0]+B0[0])/2+math.sin(an),(A0[1]+B0[1])/2-math.cos(an))): S.hop((A0[0]+B0[0])/2,(A0[1]+B0[1])/2,zt+3.4,q*.55,2.6,.4,DONG,an,day=True); [S.hop(A0[0]+(B0[0]-A0[0])*t,A0[1]+(B0[1]-A0[1])*t,zt,.4,.4,3.4,DONG,an) for t in(.24,.41,.59,.76)]
            nhaa.append(p)
    U=ops.unary_union(nhaa)
    lo=Polygon([f(p) for p in((88,1178),(130,1168),(190,1140),(300,1005),(430,905),(560,845),(700,812),(800,812),(958,836),(808,1056),(700,1062),(610,1085),(520,1135),(455,1200),(405,1310),(385,1332),(105,1366))]); 
    S.phang(lo.difference(U),.08,GACH); trong=Polygon([f(p) for p in((880,905),(780,905),(660,925),(560,960),(470,1005),(380,1080),(300,1160),(250,1230),(330,1240),(400,1150),(470,1085),(560,1030),(660,990),(780,975),(860,985))]).difference(U.buffer(1.5)); S.phang(trong,.12,CO)
    for ps in([(610,955),(660,940),(720,925),(790,915),(800,935),(730,950),(660,970),(615,975)],[(320,1150),(360,1100),(420,1060),(450,1050),(440,1080),(380,1130),(340,1175)]): ho(M,Polygon([f(p) for p in ps]).buffer(3).buffer(-1.5).difference(U.buffer(3)),.12,TRANG,NUOC)
    for p,r in(((524,997),9.5),((752,934),5),((845,950),8),((292,1240),12)): 
        c=Point(f(p)); S.phang(c.buffer(r),.16,DA); S.khoi(c.buffer(r*.45),.1,.6,TRANG,HANG); M.dat('cay',c.x,c.y,.6,1,7)
    rai_cay(M,trong,150,rng,(5,8.5),.1); hang_cay(M,LineString(lo.buffer(-2.5).exterior.coords),8,rng,(7,10),tranh=U.buffer(3))
    c=f((500,940)); an=math.atan2(f((500,940))[1]-f((524,997))[1],f((500,940))[0]-f((524,997))[0]); S.hop(*c,0,21,11,5.5,KS,an); S.hop(*c,5.5,23,13,.7,DONG,an,day=True)
    # cong vien phia Hung Vuong
    vien=Polygon([(-838,W(2095)),(-800,W(2118)),(-905,W(2262)),(-985,W(2290)),(-1130,W(2305)),(-1168,W(2282)),(-1085,W(2260)),(-1040,W(2210)),(-985,W(2150)),(-905,W(2115))]).difference(lo.buffer(2)); S.phang(vien,.09,CO)
    for ps in([(-850,2110),(-930,2160),(-1000,2215),(-1060,2280)],[(-930,2160),(-880,2215)],[(-1000,2215),(-960,2275)]):
        l=LineString([(x,W(y)) for x,y in ps]); s=l.buffer(26).buffer(-24.2); S.phang(l.buffer(1.6).intersection(vien),.13,DA)
    for x,y,r,m in((-905,2185,15,CAT),(-880,2160,8,GACH),(-965,2240,17,CO)): S.phang(Point(x,W(y)).buffer(r),.14,m)
    ho(M,Point(-1010,W(2235)).buffer(11).union(Point(-1022,W(2243)).buffer(9)),.12,TRANG,NUOC)
    G=[[(-868+u*9*math.cos(v*2)*1.0,W(2140)+u*8*math.sin(v*2),4.5-3.2*u+1.8*math.cos(v*6)*u) for v in np.linspace(0,math.pi,19)] for u in np.linspace(.05,1,6)]; S.luoi(G,TRANG)
    rai_cay(M,vien.buffer(-2),190,rng,(5,9),.1,tranh=ops.unary_union([Point(x,W(y)).buffer(r+1) for x,y,r in((-905,2185,15),(-880,2160,8),(-965,2240,17),(-1012,2238,19),(-868,2140,9))]))
    for k in range(40): p=lo.exterior.interpolate(rng.random(),normalized=True); M.dat('nguoi',p.x,p.y,.1,k,1,int(rng.integers(1,9)))
    return M
def thap_tang():
    """The Orchard (368 can) va Orchard Mansion: vi tri tung nen theo tong mat bang"""
    M,vl=mo((-880,W(1910))); rng=np.random.default_rng(3); D=json.load(open(os.path.join(HERE,'sycamore-lo.json')))
    KEM=vl('kem','#e6ddcf'); NAU=vl('nau','#8d6c57'); NAUD=vl('nauDam','#5d463b'); KINH=vl('kinh','#3a474d',8); MAI=vl('mai','#6f675f'); SANH=vl('sanh','#c9beaf'); LAN=vl('lanCan','#5c6a6c',1); GO=vl('go','#a9794f',7); HANG=vl('hang','#4a6a30',6); CO=vl('co','#6b8745',6); NHUA=vl('nhua','#4a4a4b'); HE=vl('he','#bdb5a8',4); NUOC=vl('nuoc','#1fa3b8',3); TRANG=vl('trang','#f0ece3'); DO=vl('ngoi','#a4694a')
    # nha don vi 1x1 (x rong, y sau), cao met; mat truoc o -y
    def nhaTT(ten,than,vien,mai,t,cua,giat=.16,**kw):
        L=M.p(ten,**kw); h=3.4
        for f in range(t):
            y0=-.5+(giat if f==t-1 else 0); d=.5-y0; L.hop(0,(y0+.5)/2,f*h,.96 if f<t-1 else .8,d,h,than); 
            for s in(-1,1):                    # cua truoc, sau
                yy=y0-.004 if s<0 else .504
                for x,w in cua: L.tu(*[(x+u*w/2,yy,f*h+z) for u,z in((-1,.35),(1,.35),(1,2.75),(-1,2.75))][::1 if s<0 else -1],KINH,.9)
            for s in(-1,1): x=s*(.481 if f<t-1 else .401); L.tu(*[(x,y,f*h+z) for y,z in((-.12,.9),(.1,.9),(.1,2.6),(-.12,2.6))][::s],KINH,.9)
            L.hop(0,(y0+.5)/2-.03,(f+1)*h-.28,1.0 if f<t-1 else .86,d+.09,.32,vien,day=True)
            if f: L.hop(0,-.5-.045,f*h,.7,.09,.95,LAN if f%2 else HANG)
        L.hop(.1,.12,t*h+.05,.3,.22,1.5,mai); L.hop(0,.06,t*h+.04,.74,.7,.06,mai); L.hop(-.24,-.52,0,.05,.05,h,GO); L.hop(.3,-.56,0,.22,.1,2.5,GO)
        return L
    nhaTT('nPho',KEM,TRANG,MAI,3,[(-.2,.32),(.24,.3)]); nhaTT('nPho2',SANH,NAU,MAI,3,[(-.2,.32),(.24,.3)])
    nhaTT('nSong',KEM,NAU,MAI,3,[(-.26,.3),(.26,.3)],.2); nhaTT('nDon',SANH,NAUD,MAI,3,[(-.22,.4),(.28,.24)],.24)
    nhaTT('nGar',NAU,KEM,NAUD,4,[(-.24,.34),(.24,.34)],.18); nhaTT('nHill',NAUD,KEM,DO,4,[(-.22,.36),(.24,.3)],.22); nhaTT('nGrand',SANH,NAUD,DO,4,[(-.3,.26),(0,.26),(.3,.26)],.2)
    N=M.p('nen'); O=D['orchard']; tb=[]
    # nen khu va duong noi khu: vung trong tru nha va san
    def ve(ds,ten,k,dam):
        """ds: x,y,w,h,goc. Quay mat truoc ra duong (nguoc phia nha gan nhat)"""
        for i,(x,y,w,h,a) in enumerate(ds):
            t=ten[i%len(ten)] if isinstance(ten,list) else ten; g=rad(a); o=[(X,Y) for X,Y,*_ in ds if 0<math.hypot(X-x,Y-y)<34]; s=sum((-math.sin(g)*(X-x)-math.cos(g)*(Y-y))/(math.hypot(X-x,Y-y)**2) for X,Y in o)
            if s<0: g+=math.pi                 # lung (truc +y) huong ve nha gan nhat
            M.dat(t,x,W(y),.12,g,(w*k,h*k,1)); tb.append(affinity.translate(affinity.rotate(hb(-w/2,-h/2,w/2,h/2),a,origin=(0,0)),x,W(y)))
    ve(O['don'],'nDon',1.12,0); ve(O['song'],'nSong',1.0,0); ve(O['pho'],['nPho','nPho','nPho2','nPho'],1.0,0)
    ve(D['garden'],'nGar',1.0,0); ve(D['hillside'],'nHill',1.05,0); ve(D['grand'],'nGrand',1.0,0)
    U=ops.unary_union(tb); 
    lo1=orient(Polygon([(x,W(y)) for x,y in D['ranhOrchard']])); lo2=orient(Polygon([(x,W(y)) for x,y in D['ranhMansion']]))
    N.phang(ops.unary_union([lo1,lo2]).difference(U),.05,NHUA)
    vuon=ops.unary_union([U.buffer(2.6,join_style=2).intersection(ops.unary_union([lo1,lo2]))]); N.phang(vuon.buffer(1.3,join_style=2).difference(vuon),.09,HE); N.phang(vuon.difference(U),.1,CO)
    # khoang rong khong nha: vuon, clubhouse, dao canh quan
    trong=ops.unary_union([lo1,lo2]).difference(U.buffer(11)); trong=trong.buffer(-3).buffer(5); trong=ops.unary_union([q for q in getattr(trong,'geoms',[trong]) if q.area>150]).intersection(ops.unary_union([lo1,lo2])).difference(U.buffer(5)); N.phang(trong,.11,CO); rai_cay(M,trong.buffer(-1),170,rng,(5,8),.1)
    T=D['clubhouse']; c=(T[0],W(T[1])); N.phang(Point(c).buffer(24).difference(U.buffer(4)),.13,HE); ho(M,affinity.rotate(affinity.scale(Point(c).buffer(9),1.5,.7),XO).difference(U.buffer(5)),.14,TRANG,NUOC); s=(c[0]-11,c[1]+12)
    N.hop(*s,.1,20,9,4.2,KINH,g0); N.hop(*s,4.3,24,13,.6,TRANG,g0,day=True); 
    m=D['mansionClub']; c=(m[0],W(m[1])); g=rad(m[2]); N.hop(*c,.1,24,13,4,KINH,g); N.hop(*c,4.1,28,17,.6,DO,g,day=True); N.hop(*c,4.7,20,10,3.4,NAUD,g); N.hop(*c,8.1,23,13,.5,DO,g,day=True); e=truc(m[0],m[1],m[2]); ho(M,orient(Polygon([e(-14,-22),e(14,-22),e(12,-13),e(-14,-13)])),.14,TRANG,NUOC)
    for x,y,r in D['tieuDao']: N.phang(Point(x,W(y)).buffer(r),.14,HE); N.khoi(Point(x,W(y)).buffer(r*.45),.1,.5,TRANG,NUOC)
    # cay doc duong
    k=0
    for q in getattr(vuon,'geoms',[vuon]):
        L=LineString(q.buffer(.6).exterior.coords)
        for j in range(int(L.length/9)):
            p=L.interpolate(j*9+3); 
            if k<900: M.dat('cay' if k%2 else 'cay2',p.x,p.y,.1,k,rng.uniform(4,6.5)); k+=1
    for q in(lo1,lo2): hang_cay(M,LineString(q.buffer(3).exterior.coords),8,rng,(7,10))
    for j in range(60):
        p=vuon.geoms[j%len(vuon.geoms)].buffer(3).exterior.interpolate(rng.random(),normalized=True) if hasattr(vuon,'geoms') else Point(0,0)
        if lo1.contains(p) or lo2.contains(p): M.dat('xe',p.x,p.y,.1,g0+(0 if j%2 else math.pi/2),1,int(rng.integers(1,9)))
    return M
{'cao':cao,'oc':oc,'thap':thap_tang}[AI]().xuat(ra)
