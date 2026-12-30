"""SORA gardens I, II (chan va mai theo anh ve tinh, mat dung theo anh chup), SORA III (theo phoi canh, vi tri thap uoc trong lo), trung tam thuong mai SORA gardens SC.
Cach dung: python3 sora.py sora|sc tep.bin"""
from nha import *
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mat-bang'))
from tokyu import vien_map
vm=lambda k,t:orient(Polygon([(x,W(y)) for x,y in vien_map(k,t)]))   # duong bao thap theo mat bang tang, khop anh ve tinh
AI,ra=sys.argv[1:3]; c=lambda px,py,d=0:(-635+(px+d)*.2,W(1875+py*.2)); q=lambda ps,d=0:orient(Polygon([c(x,y,d) for x,y in ps]))
NG=.378                                         # anh ve tinh nghieng: diem cao z bi day ve tay NG*z met, cong lai de ra vi tri chan
v8=lambda ps,ox,oy,z:orient(Polygon([(ox+x/8+NG*z,W(oy+y/8)) for x,y in ps]))   # diem do tren anh phong 8 px/m, goc (ox,oy), o cao do z
DE=22.5                                         # san de cao 12 m: dich 4,5 m
def sora():
    M=MoHinh((-475,W(1925))); caycoi(M); vl=M.vl; rng=np.random.default_rng(3); S=M.p('than'); H=3.35
    TR=vl('trang','#eef0ee'); XN=vl('xamNhat','#cfd3d3'); XA=vl('xamXanh','#8f9ca3'); KINH=vl('kinh','#43586a',8); LAN=vl('lanCan','#6d7d86',1); SAN=vl('sanMai','#b3a893'); CO=vl('co','#64833f',6); HANG=vl('hang','#56782f',6); NUOC=vl('nuoc','#2aa5c0',3); DA=vl('da','#c6bfb2',4); SHOP=vl('shop','#ffffff',5); TOI=vl('toi','#394349'); KEM=vl('kem','#ded7c9'); BE=vl('be','#c5bba9'); NAUD=vl('nauDam','#5a5048'); VANG=vl('vang','#c9a566'); CAM=vl('cam','#d9762f'); XTT=vl('sanXanh','#3f78b5')
    o_cua(M,'oC',3.3,H,TR,KINH,TR,.6,.6,gom=XN); o_ban(M,'oB',3.3,H,XA,KINH,TR,LAN,1.2,TR); L=o_cua(M,'oG',3.3,H,TR,KINH,TR,.82,.3,H-.4,gom=TR); L.hop(-1.65,-.25,0,.4,.6,H,TR)
    o_cua(M,'sC',3.3,3.4,KEM,KINH,TR,.5,.7,gom=BE); o_ban(M,'sB',3.3,3.4,XA,KINH,TR,LAN,1.3,KEM); o_kinh(M,'sK',3.3,3.4,KINH,XA)
    def vien_song(p,z,n=.9):                    # mai dua trang luon song tren hang cot, dau an chung cua SORA
        o=p.exterior; m=int(o.length/1.6); G=[]
        for k in range(m+1):
            a=o.interpolate(k*o.length/m); b=o.interpolate((k*o.length/m+.05)%o.length); g=math.atan2(b.y-a.y,b.x-a.x); nx,ny=math.sin(g),-math.cos(g); e=1.0+n*abs(math.sin(k*math.pi/5)); G.append([(a.x-nx*2.6,a.y-ny*2.6,z+.7),(a.x+nx*e,a.y+ny*e,z+1.3),(a.x+nx*e,a.y+ny*e,z+.75),(a.x-nx*2.6,a.y-ny*2.6,z)])
            if k%4==0: S.hop(a.x-nx*.6,a.y-ny*.6,z-3.4,.45,.45,3.7,TR,g)
        S.luoi(G,TR,kin=True)
    def lam_ngang(p,z0,z1,m=6):
        S.vach(p.buffer(-.6,join_style=2),z0,z1,TOI,.8)
        for k in range(m): z=z0+(z1-z0)*k/m; v=p.buffer(.45+.35*math.sin(k*1.3),join_style=2); S.vach(v,z,z+(z1-z0)/m*.55,TR); w=v.difference(p.buffer(-.6,join_style=2)); S.phang(w,z+(z1-z0)/m*.55,TR); S.phang(w,z,TR,.6)
    def toa(body,z0,n,ph=0):                    # ph: so tang penthouse lui vao sau san thuong
        G=lambda i,k,nk,f,N,a:'oG' if (nk>2 and k in(0,nk-1)) or f>=N-2 else 'oB' if ((k+1)//2+i)%2 else 'oC'
        thap(M,body,z0,n-ph,H,G,3.3,SAN,TR,vien_cao=1.1 if ph else 1.2,goc=TR); z=z0+(n-ph)*H; che=body.buffer(-1.2,join_style=2).buffer(1.2,join_style=2)
        if ph:
            t=body.buffer(2,join_style=2).buffer(-3.9,join_style=2); thap(M,t,z,ph,H,lambda i,k,nk,f,N,a:'oK',3.3,SAN,TR,vien_cao=.6,goc=TR)
            for A,B,d,g in canh(body,3): [S.hop(A[0]+(B[0]-A[0])*e-math.sin(g)*.5,A[1]+(B[1]-A[1])*e+math.cos(g)*.5,z,.45,.45,ph*H+1.4,TR,g) for e in(.04,.96)]
            z+=ph*H
        v=body.buffer(3,join_style=2).buffer(-3,join_style=2); v=max(v.geoms,key=lambda q:q.area) if v.geom_type!='Polygon' else v; vien_song(orient(v.simplify(.6)),z+1.6); tum(M,body,z,XN,.34,3.4); return body
    # --- SORA I
    de1=q([(300,650),(480,535),(760,730),(605,962),(400,884),(262,908),(235,862)],DE); z=11.2
    de_shop(M,de1.buffer(-2,join_style=2),0,4.8,TOI,rng,SHOP,6); S.phang(de1,z,DA); lam_ngang(de1,5,z,5); S.vach(de1.buffer(.5,join_style=2),z-.2,z+1,TR)
    o_kinh(M,'oK',3.3,H,KINH,TR); t1=toa(vm('s1','A'),z,21,2); t2=toa(vm('s1','B'),z,21,2); che=t1.union(t2)
    ho1=q([(400,690),(480,640),(505,665),(425,745)],DE).buffer(1).difference(che.buffer(2)); ho(M,ho1,z+.05,TR,NUOC); v=de1.buffer(-1.5).difference(che.buffer(1.5)).difference(ho1.buffer(1.5)); S.phang(v,z+.05,CO); rai_cay(M,v,40,rng,(3,5.5),z)
    # --- SORA II
    de2=q([(650,85),(745,100),(772,215),(1000,285),(1045,330),(955,450),(835,622),(770,625),(520,428),(500,360),(620,300),(625,130)],DE)
    de_shop(M,de2.buffer(-2,join_style=2),0,4.8,TOI,rng,SHOP,6); S.phang(de2,z,DA); lam_ngang(de2,5,z,5); S.vach(de2.buffer(.5,join_style=2),z-.2,z+1,TR)
    a=toa(vm('s2','A'),z,21); b=toa(vm('s2','B'),z,21); cau=vm('s2','cau').buffer(0).difference(a.union(b)); cau=orient(max(getattr(cau,'geoms',[cau]),key=lambda q:q.area))
    thap(M,cau,z,2,H,lambda i,k,nk,f,N,a:'oG',3.3,SAN,TR,vien_cao=1.1,goc=TR)   # nha sinh hoat cong dong tang 4, phong tap tang 5 noi hai thap
    che=a.union(b).union(cau)
    ho2=q([(735,440),(770,455),(790,525),(775,585),(745,560),(728,490)],DE-10).buffer(1).difference(che.buffer(1.5)); ho(M,ho2,z+.05,TR,NUOC); v=de2.buffer(-1.5).difference(che.buffer(1.5)).difference(ho2.buffer(1.5)); S.phang(v,z+.05,CO); rai_cay(M,v,46,rng,(3,5.5),z)
    for p,m in((de1,1),(de2,2)):                 # xanh phu mat de
        for A,B,d,g in canh(p,14):
            nx,ny=math.sin(g),-math.cos(g); S.hop((A[0]+B[0])/2+nx*.9,(A[1]+B[1])/2+ny*.9,z-.9,d*.55,.8,1.4,HANG,g); [M.dat('buiCay',A[0]+(B[0]-A[0])*t+nx*.8,A[1]+(B[1]-A[1])*t+ny*.8,z-.2,t*9,1.8) for t in np.linspace(.2,.8,int(d/6))]
        for k in range(26): t=p.buffer(5).exterior.interpolate(rng.random(),normalized=True); M.dat('nguoi',t.x,t.y,.1,k,1,int(rng.integers(1,9)))
        hang_cay(M,LineString(p.buffer(9).exterior.coords),9,rng,(6,9),tranh=de1.buffer(5).union(de2.buffer(5)))
    # --- SORA III: 4 thap 39 tang quanh san ho boi, de thuong mai
    T=truc(-404.3,1839,53.6); R=lambda a0,b0,a1,b1:orient(Polygon([T(a0,b0),T(a1,b0),T(a1,b1),T(a0,b1)])); z=14; de3=R(-62,-43,62,43); lo=R(-68,-49,68,49); S.phang(lo.difference(de3),.09,DA)
    de_shop(M,de3,0,5.4,KEM,rng,SHOP,6,None,TR); S.vach(de3.buffer(-.3,join_style=2),5.4,z,XA,.9); [S.vach(de3.buffer(.5,join_style=2),h,h+.7,KEM) for h in(5.4,8.2,11)]; S.phang(de3,z,DA); S.vach(de3.buffer(.4,join_style=2),z-.8,z+1.1,TR); ths=[]
    for i,(s,t) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        r=lambda a0,b0,a1,b1:Polygon([T(s*a0,t*b0),T(s*a1,t*b0),T(s*a1,t*b1),T(s*a0,t*b1)]); p=orient(ops.unary_union([r(17,23,53,40),r(41,9,58,35),r(24,21,44,42)]).buffer(.05,join_style=2).buffer(-.05,join_style=2)); ths.append(p); n=35
        thap(M,p,z,n,3.4,lambda i,k,nk,f,N,a:'sK' if f in(17,18) or f>=N-1 else 'sB' if ((k+i)//2)%2 else 'sC',3.3,SAN,KEM,vien_cao=1.8,goc=KEM); zt=z+n*3.4
        S.vach(p.buffer(.35,join_style=2),z+17*3.4-.3,z+17*3.4+.5,NAUD); S.vach(p.buffer(.35,join_style=2),z+19*3.4-.3,z+19*3.4+.3,VANG); tum(M,p,zt,BE,.32,4)
        for A,B,d,g in canh(p,5): nx,ny=math.sin(g),-math.cos(g); S.hop((A[0]+B[0])/2,(A[1]+B[1])/2,zt+4.6,d+.6,.7,.7,VANG if d>15 else TR,g,day=True); [S.hop(A[0]+math.cos(g)*e,A[1]+math.sin(g)*e,zt,.35,.35,4.7,TR,g) for e in np.arange(0,d,3.4)]
    che=ops.unary_union(ths); w=orient(Polygon([T(*e) for e in((-28,-9),(-30,-3),(-24,1),(14,1),(20,4),(25,0),(24,-7),(16,-10))])).buffer(2).buffer(-.5); w2=affinity.scale(Point(T(14,12)).buffer(6),1.4,.8); ho(M,w,z+.05,TR,NUOC); ho(M,w2,z+.05,TR,NUOC)
    v=de3.buffer(-2).difference(che.buffer(1.5)).difference(w.union(w2).buffer(3)); S.phang(v,z+.05,CO); choi=orient(Polygon([T(*e) for e in((-34,7),(-36,14),(-28,17),(-10,15),(-6,11),(-14,8))])).buffer(2); S.phang(choi,z+.09,XTT)
    for u,e,m,r in((-29,11,CAM,4),(-18,12,VANG,3.4),(-10,12.5,CAM,2),(33,8,VANG,4)): S.phang(Point(T(u,e)).buffer(r),z+.12,m)
    rai_cay(M,v,70,rng,(3.5,6),z,tranh=choi,ten=('cay','dua','cay2')); [M.dat('dua',*T(-24+k*6,-12.6),z,k,6.5) for k in range(8)]; [M.dat('du',*T(-20+k*4,4.2),z,k,1,128) for k in range(7)]
    S.hop(*T(0,31),z,17,20,4,KEM,rad(53.6)); S.phang(R(-8,21.5,8,40.5),z+4.05,CO)
    hang_cay(M,LineString(lo.exterior.coords),9,rng,(6,8.5)); return M
def sc():
    M=MoHinh((-565,W(2160))); caycoi(M); vl=M.vl; rng=np.random.default_rng(3); S=M.p('than')
    TR=vl('trang','#f0f1ef'); MAI=vl('mai','#e4e3df',0); XAM=vl('xam','#b6b8b8'); XD=vl('xamDam','#5e6468'); KINH=vl('kinh','#4d7078',8); KHUNG=vl('khung','#39454a'); GO=vl('go','#8d5a3b',7); HONG=vl('hongTim','#c42b78'); DO=vl('do','#c8342f'); XB=vl('xanhBien','#2e6f9e'); DA=vl('da','#c2b7a7',4); GACH=vl('gach','#b0694a',4); CO=vl('co','#64833f',6); HANG=vl('hang','#4f722d',6); LED=vl('led','#ffffff',5); SAN=vl('sanDoXe','#a9a69f'); TOI=vl('toi','#30383c')
    than=q([(236,1165),(470,1335),(480,1335),(735,1478),(590,1700),(560,1685),(430,1775),(255,1645),(110,1568),(5,1500),(95,1370)]); H=6.6
    o_kinh(M,'gK',4,H,KINH,KHUNG); L=M.p('gT'); L.tu((-2,0,0),(2,0,0),(2,0,H),(-2,0,H),TR); L.hop(0,-.05,3.2,4,.1,.08,XAM)
    def chon(i,k,nk,f,n,a): return 'gK' if a>150 and a<300 and i!=4 or 25<a<120 and k<nk*.55 and f==0 or 300<a<350 and k%4<2 and f==0 else 'gT'
    thap(M,than,0,2,H,chon,4,MAI,TR,vien_cao=1.2)
    # cac khoi mai cao
    for ps,z0,z1,m in(([(240,1385),(320,1285),(605,1490),(525,1602)],13.2,17.5,MAI),([(262,1640),(372,1492),(550,1615),(430,1772)],13.2,16.2,MAI),([(4,1500),(62,1398),(178,1465),(108,1566)],13.2,15.6,MAI),([(560,1425),(640,1385),(733,1478),(655,1560)],13.2,14.6,SAN)):
        p=q(ps); S.vach(p.buffer(-.3),z0,z1,TR); S.phang(p.buffer(-.3),z1,m); S.vach(p,z1-.5,z1+.5,TR)
    # mai dua lon goc quang truong tren cot chu V, tran go
    m=q([(245,1112),(505,1302),(462,1345),(312,1290),(178,1470),(48,1385)]); S.vach(m,13.6,15.4,TR); S.phang(m,15.4,MAI); S.phang(m,13.6,GO,.85); S.vach(m.buffer(.12),14.2,14.6,GO)
    for x,y in((225,1165),(150,1275),(85,1365),(330,1195),(420,1262)):
        a=c(x,y); 
        for e in(-3.2,3.2): S.ong([(*a,0),(a[0]+e*.8,a[1]+e*.4,13.7)],[.35,.28],TR,6)
    # bang hieu, man hinh su kien (khong dung nhan hieu that)
    def bien(x,y,x2,y2,z0,z1,m,o=.35):
        A,B=c(x,y),c(x2,y2); g=math.atan2(B[1]-A[1],B[0]-A[0]); nx,ny=math.sin(g),-math.cos(g); S.hop((A[0]+B[0])/2+nx*o,(A[1]+B[1])/2+ny*o,z0,math.hypot(B[0]-A[0],B[1]-A[1]),.3,z1-z0,m,g)
    A,B=c(236,1165),c(95,1370); d=lambda t,o=0:(A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t)
    for t0,t1,z0,z1,mt in((.18,.42,6,11.6,LED),(.55,.66,7.6,10.4,DO),(.7,.8,7.6,10.4,DO)):
        a,b=d(t0),d(t1); g=math.atan2(b[1]-a[1],b[0]-a[0]); s=-1 if than.contains(Point((a[0]+b[0])/2+math.sin(g),(a[1]+b[1])/2-math.cos(g))) else 1; S.hop((a[0]+b[0])/2+s*math.sin(g)*.5,(a[1]+b[1])/2-s*math.cos(g)*.5,z0,math.hypot(b[0]-a[0],b[1]-a[1]),.4,z1-z0,mt if mt!=LED else XB,g)
    A,B=c(5,1500),c(110,1568)
    for t0,t1,mt in((.1,.4,HONG),(.55,.85,XB)): a,b=[(A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t) for t in(t0,t1)]; g=math.atan2(b[1]-a[1],b[0]-a[0]); S.hop((a[0]+b[0])/2-abs(math.sin(g))*.5,(a[1]+b[1])/2-.45,7.4,math.hypot(b[0]-a[0],b[1]-a[1]),.4,4.4,mt,g)
    # nha xe hai tang canh dong
    p=q([(742,1382),(946,1512),(880,1602),(702,1485)]); o_kinh(M,'xe_',5,3.6,TOI,XAM); thap(M,p,0,2,3.6,lambda *a:'xe_',5,SAN,HANG,vien_cao=1.1)
    # quang truong su kien, khan dai cong, bai co hang cay
    G=c(140,1115); S.phang(Point(G).buffer(17),.1,GACH)
    for k in range(6): S.khoi(quat(*G,7+k*1.5,8.4+k*1.5,rad(200),rad(350)),.1,.35+.32*k,DA,CO if k%2 else DA)
    S.khoi(quat(*G,0,6,rad(20),rad(170)),.1,.9,TR,GO); S.phang(q([(60,1130),(215,1040),(245,1110),(170,1215),(60,1230)]).difference(Point(G).buffer(17)),.07,DA)
    for i in range(7):                          # bai xe may co hang cay phia Hung Vuong
        for k in range(8): x,y=-671+i*4.6+k*2.7,2152+i*3.4-k*5.4; M.dat('cay',x,W(y),.1,i+k,rng.uniform(3.4,4.6))
    for k in range(60): a=rng.uniform(0,TAU); r=rng.uniform(6,24); M.dat('nguoi',G[0]+r*math.cos(a),G[1]+r*math.sin(a),.12,a,1,int(rng.integers(1,9)))
    for k in range(18): M.dat('xe',*c(-60+k*13,1640+k*8.4),.06,rad(57),1,int(rng.integers(1,9)))
    return M
{'sora':sora,'sc':sc}[AI]().xuat(ra)
