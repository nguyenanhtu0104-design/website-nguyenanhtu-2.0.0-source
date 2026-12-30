"""Empire City, Thu Thiem: Linden, Tilia, Cove (mai do tren anh ve tinh, tru do nghieng), Narra (mat bang tang 4-17, 21-27), MU5-MU6
(ranh lo tren anh ve tinh + ban do quy hoach, dang khoi theo hai phoi canh), cum thap bieu tuong MU1-MU3 (minh hoa).
Cach dung: python3 empire.py lt|cn|mu|bt tep.bin   |   python3 empire.py khoi  (in khoi don gian cho du-an.json)"""
from banve import *
import sys
NEO=(10.775,106.721); N19=2**19; X0,Y0=417548,246360     # goc anh ve tinh z19 da ghep
f_=rad(NEO[0]); MLAT=111132.92-559.82*math.cos(2*f_)+1.175*math.cos(4*f_); MLON=111412.84*math.cos(f_)-93.5*math.cos(3*f_)
def px(x,y):
    """diem anh z19 -> the gioi (X dong, Y bac)"""
    la=math.degrees(math.atan(math.sinh(math.pi*(1-2*(Y0+y/256)/N19)))); lo=(X0+x/256)/N19*360-180
    return 480+(lo-NEO[1])*MLON, 270+(la-NEO[0])*MLAT
c1=lambda p:px(1650+p[0]/2,1480+p[1]/2); c2=lambda p:px(1700+p[0]/1.6,2000+p[1]/1.6); hf=lambda p:px(p[0]*2,p[1]*2)
NGH=(.032,.078)     # do nghieng anh: chan = mai + cao x (dong, bac)
def pl(f,V,z=0): return orient(Polygon([(q[0]+z*NGH[0],q[1]+z*NGH[1]) for q in map(f,V)]).buffer(0))
U=ops.unary_union; em=lambda P,r:P.buffer(-r).buffer(2*r).buffer(-r)
def vuong(P):
    """thang hoa thanh hinh chu nhat"""
    return orient(P.minimum_rotated_rectangle)
# ---- so lieu
HL,HT,HB,HC,HN,HM=3.4,3.4,3.35,3.5,3.4,3.5
# Linden, Tilia, Cove: duong bao tung canh thap lay theo mat bang tong the chu dau tu (don vi: diem anh ban ve), khop len anh ve tinh.
# Do nghieng that cua anh o khu nay: chan = mai + cao x (.018,.14), do theo song dung mat tien Linden 1A va Tilia 1C (so cu .078 lam chan lech 7 m).
def khop(S0,D0,k,g):
    c,s=k*math.cos(rad(g)),k*math.sin(rad(g)); return lambda x,y:(D0[0]+(x-S0[0])*c+(y-S0[1])*s,D0[1]+(x-S0[0])*s-(y-S0[1])*c)
F_L=khop((520,337),(-331.6,-348),.134,-61.5); F_T=khop((592,1010),(-437,-374),.1387,-61.1); F_C=khop((1450,340),(-406.5,-592.2),.130,-45.8)
lech=lambda f,dx,dy:(lambda x,y:(lambda p:(p[0]+dx,p[1]+dy))(f(x,y))); F_T2=lech(F_T,3.5,.5)
# moi thap: T tay (trai ban ve), B bac (tren), D dong (phai), N nam (duoi), loi
LT={'Linden 1':(F_L,34,dict(T=(164,83,231,210),B=(253,83,405,152),D=(338,175,405,302),N=(164,235,316,302),loi=(231,152,338,235))),
'Linden 2':(F_L,34,dict(T=(636,371,703,497),B=(727,371,877,440),D=(810,463,877,590),N=(636,521,787,588),loi=(703,440,810,521))),
'Linden thấp tầng 1':(F_L,7,dict(T=(163,512,231,637),B=(163,412,238,487),D=(338,418,405,545),N=(255,568,405,637),loi=(231,487,338,568))),
'Linden thấp tầng 2':(F_L,7,dict(B=(637,38,788,106),B2=(444,38,622,112),D=(810,133,877,265),D2=(810,37,877,118),T=(636,130,703,257),loi=(622,106,810,130),loi2=(703,106,810,190))),
'Tilia 1':(F_T,30,dict(T=(207,777,271,900),B=(286,777,435,841),D=(369,854,433,977),N=(207,912,357,977),loi=(271,841,369,912))),
'Tilia 2':(F_T,30,dict(T=(753,1010,818,1133),B=(831,1010,980,1077),D=(916,1093,980,1218),N=(753,1150,903,1218),loi=(818,1077,916,1150))),
'Tilia thấp tầng 1':(F_T2,7,dict(T=(205,1151,271,1271),T2=(205,1063,271,1140),D=(368,1063,432,1188),N=(291,1211,466,1271),loi=(271,1140,368,1211))),
'Tilia thấp tầng 2':(F_T2,7,dict(B=(774,745,901,812),B2=(681,757,758,825),D=(916,745,980,823),D2=(916,838,980,916),T=(754,838,819,916),loi=(758,812,916,870)))}
hcf=lambda f,r:orient(Polygon([f(r[0],r[1]),f(r[2],r[1]),f(r[2],r[3]),f(r[0],r[3])]))
CTL={k:{q:hcf(f,r) for q,r in v.items()} for k,(f,n,v) in LT.items()}
COV={'Cove 1':[(1087,100,1215,168),(1335,100,1452,178),(1097,197,1403,269),(1200,112,1335,200)],'Cove 2':[(1602,218,1725,560),(1700,212,1806,608)]}
COVE=[orient(U([hcf(F_C,r) for r in v]).buffer(.7,join_style=2).buffer(-.7,join_style=2)) for v in COV.values()]; COVE=[max(q.geoms,key=lambda g:g.area) if hasattr(q,'geoms') else q for q in COVE]
fp=lambda f,V:orient(Polygon([f(*q) for q in V]).buffer(0))
DE_C=fp(F_C,[(1040,25),(1465,60),(1525,60),(1800,65),(1810,610),(1795,610),(1795,668),(1620,668),(1620,565),(1565,565),(1565,500),(1527,500),(1527,602),(1480,600),(1480,580),(1410,580),(1410,568),(1335,568),(1335,550),(1255,550),(1255,535),(1180,535),(1180,520),(1085,520),(1085,300),(1060,280)])
SAN_C=fp(F_C,[(1135,290),(1565,290),(1565,468),(1385,468),(1370,435),(1230,435),(1215,405),(1135,405)])
# Narra: mat bang tren anh 1396 px, khop voi thanh ho mong
G_N=-52.5; K_N=.2130; O_N=hf((1119,1050)); B_N=lambda M:BanVe(M,(O_N[0],W(O_N[1])),G_N); n_=lambda x,y:((x-595)*K_N,(y-272)*K_N)
RN=lambda B,V:B.P([n_(*p) for p in V]); hcn=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def narra(B):
    a=U([RN(B,hcn(*r)) for r in((618,316,702,361),(618,360,702,523),(618,522,839,575),(711,483,839,524))]); b=U([RN(B,hcn(*r)) for r in((955,358,1038,406),(955,405,1040,567))])
    a2=RN(B,hcn(618,316,702,567)); b2=RN(B,hcn(956,361,1041,567)); de=U([RN(B,hcn(597,277,703,610)),RN(B,hcn(597,575,846,608)),RN(B,hcn(955,420,1086,600))]); return [orient(q) for q in(a,b,a2,b2)]+[de]
# MU5-MU6
LO=orient(Polygon([hf(p) for p in((1163,1036),(1262,974),(1374,1104),(1277,1190))])); CM=LO.centroid; G_M=math.degrees(math.atan2(hf((1374,1104))[1]-hf((1262,974))[1],hf((1374,1104))[0]-hf((1262,974))[0]))
# truc x doc dai lo (bac->nam), truc y huong ra xa dai lo (vao Narra)
B_M=lambda M:BanVe(M,(CM.x,W(CM.y)),G_M)
def mu(B):
    de=B.P([(-46,-29),(46,-29),(46,29),(-46,29)]).intersection(LO.buffer(-2.5)); de=orient(em(de.buffer(-9).buffer(9),1))
    A=[(-41,-23),(-20,-23),(-20,-11),(-16,-11),(-16,21),(-20,21),(-20,25),(-37,25),(-37,16),(-41,16)]
    return de,B.P(A),B.P([(-x,y) for x,y in A[::-1]])
def nen(M,cx):
    vl=M.vl
    return dict(KINH=vl('kinh','#3f5361',8),XAM=vl('xamKhung','#8d8c88'),DAM=vl('xamDam','#3a3b3d'),SANG=vl('kemSang','#ddd8cc'),SAN=vl('san','#cfc9bd'),LAN=vl('lanCan','#93a9b3',1),DA=vl('da','#bdb5a6',4),CO=vl('co','#5f8440',6),HANG=vl('hang','#4c7431',6),NUOC=vl('nuoc','#1f8fb8',3),GO=vl('go2','#a97a50',7),DONG=vl('dong','#8a5a38'),SHOP=vl('shop','#ffffff',5),MAI=vl('mai','#a19c92'))
def o_mat(M,ten,w,H,KINH,KHUNG,SAN,LAN=None,lam=0,LAM=None,sau=1.2):
    """O mat dung: kinh cao tran, gio san, nep doc; LAN: ban cong; lam: so thanh lam doc"""
    L=M.p(ten); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),KINH,.95); L.hop(0,-.1,H-.42,w,.34,.42,SAN)
    for x in(-a,0): L.tu((x-.05,-.05,0),(x+.05,-.05,0),(x+.05,-.05,H),(x-.05,-.05,H),KHUNG)
    if LAN is not None: L.hop(0,-sau/2,-.2,w,sau,.24,SAN,day=True); L.tu((-a,-sau,.04),(a,-sau,.04),(a,-sau,1.1),(-a,-sau,1.1),LAN); L.hop(0,-sau,1.08,w,.06,.06,KHUNG)
    for k in range(lam): L.hop(-a+(k+.5)*w/lam,-.32,0,.16,.42,H,LAM)
def mai_xanh(M,P,z,T,rng,cay=0):
    S=M.p('than'); S.phang(P,z+.02,T['SAN']); q=P.buffer(-1.3,join_style=2); S.phang(q,z+.12,T['CO']); S.vach(P.buffer(.12,join_style=2),z-.3,z+1.1,T['SANG']); r=P.minimum_rotated_rectangle.centroid
    if P.contains(r): 
        k=r.buffer(4.2,cap_style=3).intersection(P); S.khoi(orient(k) if k.geom_type=='Polygon' else k,z,z+2.6,T['XAM'],T['MAI'])
    if cay: rai_cay(M,q,cay,rng,(1.5,3),z+.1,ten=('buiCay','cay'))
def san_vuon(M,P,z,T,rng,tranh,n):
    S=M.p('than'); q=P.difference(tranh.buffer(.5)); S.phang(q,z+.02,T['DA']); v=q.buffer(-1.5); g=v.difference(v.buffer(-4)); S.phang(g,z+.09,T['CO']); rai_cay(M,g,n,rng,(3,6),z,ten=('cay','cay2','dua','buiCay'))
def viahe(M,L,buoc,rng,tranh): hang_cay(M,L,buoc,rng,(5.5,8),.05,tranh=tranh)
def goc_khung(M,P,z0,z1,mat,d=.9):
    S=M.p('than')
    for A,b,l,a in canh(P): S.hop(*A,z0,d,d,z1-z0,mat,a)
def phia(f,a):
    """huong ngoai cua canh (goc a) theo ban ve: T trai, D phai, B tren, N duoi"""
    n=(math.sin(a),-math.cos(a)); o=f(0,0); x=(f(1,0)[0]-o[0],f(1,0)[1]-o[1]); y=(f(0,-1)[0]-o[0],f(0,-1)[1]-o[1]); p,q=n[0]*x[0]+n[1]*x[1],n[0]*y[0]+n[1]*y[1]
    return ('D' if p>0 else 'T') if abs(p)>abs(q) else ('B' if q>0 else 'N')
def lt():
    """Linden (MU4) va Tilia (MU7): moi thap la bon canh chong chong quanh loi, khe sau giua cac canh; mat dai kinh xanh va ban cong lom, dau hoi tam xam"""
    TC=U([q for v in CTL.values() for q in v.values()]); M=MoHinh((round(TC.centroid.x,1),round(TC.centroid.y,1))); caycoi(M); T=nen(M,0); vl=M.vl; S=M.p('than'); rng=np.random.default_rng(5); w=3.35
    KG=vl('kinhLT','#2c5a66',8); KG2=vl('kinhLT2','#4d8a93',8); KH=vl('khungLT','#5c5754'); TX=vl('tamXam','#8f9193'); TXD=vl('tamXamDam','#6f7173'); GI=vl('gianMai','#5a4d45'); BE=vl('beMai','#c9c0b2'); LAMX=vl('lamXam','#7a7672'); LC_=vl('lanCanTeal','#4f7078',1)
    for ten,H in(('l',HL),('t',HB)):
        for kk,G in(('K',KG),('k',KG2)):                      # o kinh cao tran, khung xam nau
            L=M.p(ten+kk); a=w/2; L.tu((-a,.12,0),(a,.12,0),(a,.12,H),(-a,.12,H),G,.95); L.hop(0,-.02,H-.5,w,.3,.5,KH); [L.hop(x,-.05,0,.17,.4,H,KH) for x in(-a+.08,a-.08)]; L.hop(.35,0,0,.07,.22,H-.5,KH)
        L=M.p(ten+'B'); a=w/2; L.tu((-a,1.35,0),(a,1.35,0),(a,1.35,H),(-a,1.35,H),KG,.6)        # ban cong lom
        L.hop(0,.6,-.14,w,1.5,.28,TXD,day=True); [L.hop(x,.6,0,.2,1.5,H,KH) for x in(-a+.1,a-.1)]; L.tu((-a,-.12,.05),(a,-.12,.05),(a,-.12,1.12),(-a,-.12,1.12),LC_); L.hop(0,-.12,1.1,w,.07,.07,KH)
        L=M.p(ten+'X'); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),TX,1); L.tu((-a,-.02,H-.09),(a,-.02,H-.09),(a,-.02,H),(-a,-.02,H),TXD); L.hop(a-.04,-.03,0,.07,.1,H,TXD); L.hop(-a/3,-.03,0,.05,.08,H,TXD)     # dau hoi tam nhom xam
        L=M.p(ten+'W'); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),TX,1); L.tu((-a,-.02,H-.09),(a,-.02,H-.09),(a,-.02,H),(-a,-.02,H),TXD); L.hop(.5,-.03,.95,.6,.1,1.45,KG)
        L=M.p(ten+'S'); L.tu((-a,.1,0),(a,.1,0),(a,.1,H),(-a,.1,H),TXD,.7); [L.hop(-a+(k+.5)*w/6,-.05,0,.12,.3,H,LAMX) for k in range(6)]                       # lam doc
    def canh_(ten,q,P,n,H,cao):
        f=LT[ten][0]; pre='t' if n==7 else 'l'; ngoai=q[0]
        def chon(i,k,nk,fl,nn,g):
            p=phia(f,rad(g))
            if p==ngoai:
                if fl>=nn-2 and n>7: return pre+('k' if (k+fl)%3==0 else 'K')
                g1=nk//2-1; g2=nk//2
                if nk<4: return pre+('B' if k==1 and fl else 'K')
                return pre+('B' if k in(g1,g2) and fl else 'k' if (k*3+fl*5)%7==0 else 'K')
            if ngoai in'TD' and p in'BN' or ngoai in'BN' and p in'TD':     # dau hoi: goc ngoai la kinh, giua tam xam, cot cua nho
                return pre+('W' if k==(nk//2) else 'X')
            return pre+('W' if k%2 else 'X')
        thap(M,P,0,n,H,chon,w,T['MAI'],None); return n*H
    def gian(P,z,h,suon=True):
        """khung gian tren mai: cot, dam vien, dam ngang"""
        r=vuong(P.buffer(-.2,join_style=2)); e=list(canh(r))
        for A,b_,d,a in e:
            m=max(2,round(d/2.75))
            for k in range(m): S.hop(A[0]+(b_[0]-A[0])*k/m,A[1]+(b_[1]-A[1])*k/m,z,.34,.42,h,GI,a)
            S.hop((A[0]+b_[0])/2,(A[1]+b_[1])/2,z+h-.1,d+.4,.45,.6,GI,a,day=True); S.hop((A[0]+b_[0])/2,(A[1]+b_[1])/2,z+h*.5,d,.16,.2,GI,a,day=True)
        if suon:
            c=sorted(e,key=lambda t_:-t_[2]); A,b_,d,a=c[0]; Lk=c[-1][2]; m=round(d/2.75)
            for k in range(1,m): x,y=A[0]+(b_[0]-A[0])*k/m-math.sin(a)*Lk/2,A[1]+(b_[1]-A[1])*k/m+math.cos(a)*Lk/2; S.hop(x,y,z+h-.05,.4,Lk,.55,BE,a,day=True)
    for ten,ds in CTL.items():
        f,n,_=LT[ten]; H=HL if n>7 else HB; Z=n*H; lin=ten.startswith('Linden')
        for q,P in ds.items():
            if q.startswith('loi'):
                z1=Z+(3.6 if n>7 else 2.6); S.vach(P,0,z1,TXD,.8); S.phang(P,z1,T['MAI'])
                for k in range(5): p=P.centroid; S.hop(p.x+rng.uniform(-3,3),p.y+rng.uniform(-2.5,2.5),z1,rng.uniform(1.4,3),rng.uniform(1.2,2.4),rng.uniform(.8,1.8),TXD if k%2 else T['XAM'],rad(-61))
                continue
            canh_(ten,q,P,n,H,0); S.vach(P.buffer(.1,join_style=2),Z-.3,Z+1,BE if n>7 else TX); S.vach(P.buffer(-.2,join_style=2),Z,Z+1,TXD,.7)
            v=P.buffer(-.9,join_style=2)
            if n==7: S.phang(v,Z+.16,T['CO']); rai_cay(M,v,5,rng,(1,1.8),Z+.1,ten=('buiCay',)); continue
            if q in('T','D'): S.phang(v,Z+.1,T['GO']); rai_cay(M,v,4,rng,(1.6,2.8),Z+.1,ten=('cay','buiCay')); gian(P,Z,6.6 if (q=='D')==lin else 5.2)
            elif q=='B':       # san penthouse: ho boi nho, gian thap mot nua
                S.phang(v,Z+.1,T['SAN']); x0,y0,x1,y1=LT[ten][2][q]; ho(M,hcf(f,(x0+10,y0+10,x0+48,y0+34)),Z+.2,BE,T['NUOC']); gian(hcf(f,(x0+(x1-x0)*.5,y0,x1,y1)),Z,4.6); rai_cay(M,hcf(f,(x0+10,y0+42,x0+64,y1-8)),5,rng,(1.5,2.6),Z+.1,ten=('buiCay','cay'))
            else: S.phang(v,Z+.1,T['SAN'] if lin else T['CO']); gian(P,Z,3.4,False)
    # canh thap 4 tang truoc Linden 2, Tilia 2: san vuon tang 5
    for f,r in((F_L,(636,588,787,640)),(F_L,(810,590,877,638)),(F_T,(753,1218,903,1258)),(F_T,(916,1218,980,1258))):
        P=hcf(f,r); ng='N'; thap(M,P,0,4,HB,lambda i,k,nk,fl,nn,g,f=f:('tB' if k==nk//2 and fl else 'tk' if (k+fl)%4==0 else 'tK') if phia(f,rad(g))=='N' else 'tK' if k%2 else 'tX',w,T['MAI'],TX); S.phang(P.buffer(-.9,join_style=2),4*HB+.16,T['CO']); rai_cay(M,P.buffer(-1),7,rng,(1.2,3),4*HB+.1,ten=('buiCay','cay'))
    CAO=U([TC]+[hcf(f,r) for f,r in((F_L,(636,588,787,640)),(F_L,(810,590,877,638)),(F_T,(753,1218,903,1258)),(F_T,(916,1218,980,1258)))])
    # san vuon mat dat: ho boi, loi di, san tennis theo ban ve
    lo_=[fp(F_L,[(100,55),(205,20),(884,20),(884,645),(12,645),(60,250)]),fp(F_T,[(165,735),(985,735),(985,1268),(28,1268)])]
    lat=[[(405,60,637,640),(231,302,338,412),(703,190,810,371),(140,60,164,640)],[(433,757,681,1268),(271,977,368,1140),(818,870,916,1010),(190,757,207,1050)]]
    HO_=[hcf(F_L,(466,120,578,490)),fp(F_L,[(66,268),(125,268),(125,452),(38,452)]),hcf(F_T,(534,872,642,1232)),hcf(F_T,(600,1066,634,1120))]; TEN=hcf(F_T,(92,1022,206,1256)); H_=U(HO_)
    for lo,ls,f in zip(lo_,lat,(F_L,F_T)):
        S.phang(lo.difference(CAO.buffer(-.3)),.04,T['CO']); L_=U([hcf(f,r) for r in ls]).intersection(lo).difference(CAO.buffer(-.3)); S.phang(L_,.1,T['LAT_'] if 'LAT_' in T else T['DA']); S.phang(CAO.buffer(1.6,join_style=2).intersection(lo).difference(CAO.buffer(-.3)),.12,T['DA'])
        b_=L_.buffer(-4).difference(U([H_.buffer(4),CAO.buffer(3)])); g=b_.intersection(U([hcf(f,(x,y,x+34,y+26)) for x in range(410,760,62) for y in range(60,1260,52)])); S.phang(g,.18,T['CO']); rai_cay(M,g,46,rng,(3,6),.1,ten=('cay','buiCay','dua','cay2'))
        rai_cay(M,lo.buffer(-1.5).difference(U([L_,CAO.buffer(3),TEN.buffer(1),H_.buffer(2)])),70,rng,(4,8),.05,ten=('cay','cay2','cay','dua')); viahe(M,LineString(lo.buffer(3).exterior.coords),8,rng,CAO.buffer(2))
    for q in HO_: S.phang(q.buffer(2.2,join_style=2),.2,T['GO']); ho(M,q,.1,BE,T['NUOC'])
    S.phang(TEN,.2,vl('sanTennisVien','#b98a5a')); S.phang(TEN.buffer(-2.2,join_style=2),.24,vl('sanTennis','#3f6fae')); c=vuong(TEN.buffer(-3.4,join_style=2)); S.phang(c.difference(c.buffer(-.12)),.26,T['SANG']); S.vach(TEN,0,3,LC_)
    return M
def cn():
    """Cove (MU11) va Narra (MU8)"""
    M=MoHinh((U(COVE+[Point(hf((1130,1165)))]).centroid.x,hf((1080,1200))[1])); caycoi(M); vl=M.vl; T=nen(M,0); S=M.p('than'); rng=np.random.default_rng(8); w=3.5
    # Cove: de 4 tang (mat ho boi la hop trang giat cap, mat duong tam xam nep dong), 11 tang can ho, tang penthouse cao
    CAM=vl('nepDong','#b3622b'); XD=vl('xamCove','#4b4c51'); XD2=vl('xamCove2','#3b3c41'); GC=vl('kinhCove','#3a5a70',8); TRC=vl('trangCove','#dedad1'); HD=3.8; ZP=4*HD; n=11; LC_=vl('lanCanCove','#3f5664',1)
    for ten,nep in(('cF',1),('cG',0)):
        L=M.p(ten); a=w/2; L.tu((-a,.9,0),(a,.9,0),(a,.9,HC),(-a,.9,HC),GC,.7); L.hop(0,-.25,-.18,w,2.3,.3,XD2,day=True); L.tu((-a,-1.3,.12),(a,-1.3,.12),(a,-1.3,1.2),(-a,-1.3,1.2),LC_); L.hop(0,-1.3,1.16,w,.06,.06,XD2)
        if nep: L.hop(-a+1.25,-1.3,.1,2.3,.16,HC-.28,CAM); L.hop(-a+.1,-.2,.1,.22,2.2,HC-.28,CAM)
    L=M.p('cS'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,HC),(-a,0,HC),XD,1); L.tu((-a,-.02,HC-.1),(a,-.02,HC-.1),(a,-.02,HC),(-a,-.02,HC),XD2); L.hop(a-.04,-.03,0,.07,.1,HC,XD2)
    L=M.p('cX'); L.tu((-a,.1,0),(a,.1,0),(a,.1,HD),(-a,.1,HD),XD,1); L.hop(-a+.3,-.25,0,.5,.7,HD,CAM); L.hop(a*.35,-.1,0,.16,.35,HD,XD2)
    L=M.p('cY'); L.tu((-a,1.2,0),(a,1.2,0),(a,1.2,HD),(-a,1.2,HD),GC,.7); L.hop(0,-.1,HD-.75,w,2.6,.75,TRC,day=True); L.hop(0,.5,-.1,w,1.4,.2,TRC); L.tu((-a,-.9,.1),(a,-.9,.1),(a,-.9,1.1),(-a,-.9,1.1),LC_)
    L=M.p('cZ'); L.tu((-a,1.2,0),(a,1.2,0),(a,1.2,HD),(-a,1.2,HD),GC,.7); L.hop(0,-.1,HD-.75,w,2.6,.75,TRC,day=True); L.hop(-a+.5,-.2,0,1.0,2.6,HD,TRC); L.hop(a-.35,.4,0,.35,1.4,HD,CAM)
    L=M.p('cP'); L.tu((-a,1.0,0),(a,1.0,0),(a,1.0,5),(-a,1.0,5),GC,.8); L.hop(-a+.15,-.2,0,.3,1.6,5,CAM); L.tu((-a,-.9,0),(a,-.9,0),(a,-.9,1.1),(-a,-.9,1.1),LC_)
    de=DE_C.difference(SAN_C); thap(M,DE_C,0,4,HD,lambda i,k,nk,f,nn,g:(('cZ' if (k+f)%2 else 'cY') if f else 'cY') if phia(F_C,rad(g))=='N' else 'cX',3.3,None)
    S.phang(de,ZP+.02,T['DA']); S.vach(DE_C.buffer(.35,join_style=2),ZP-.5,ZP+.7,TRC); S.vach(DE_C.buffer(-.1,join_style=2),ZP,ZP+.7,TRC,.8); S.phang(DE_C.buffer(.35,join_style=2).difference(DE_C.buffer(-.1,join_style=2)),ZP+.7,TRC)
    S.vach(SAN_C,HD,ZP,XD,.7); S.phang(SAN_C,HD,T['DA']); S.phang(hcf(F_C,(1150,300,1340,370)),HD+.1,T['CO']); S.phang(hcf(F_C,(1250,410,1550,425)),HD+.1,T['CO']); rai_cay(M,hcf(F_C,(1150,300,1340,370)),10,rng,(3,5),HD)
    San=U(COVE); HO_C=fp(F_C,[(1152,482),(1527,497),(1527,598),(1484,596),(1484,576),(1412,576),(1412,564),(1337,564),(1337,546),(1257,546),(1257,531),(1184,531),(1184,518),(1152,516)])
    ho(M,HO_C,ZP+.05,TRC,T['NUOC']); ho(M,hcf(F_C,(1092,460,1142,514)),ZP+.05,TRC,T['NUOC']); ho(M,hcf(F_C,(1540,82,1585,158)),ZP+.05,TRC,T['NUOC']); S.phang(U([hcf(F_C,(1085,405,1225,455)),hcf(F_C,(1230,437,1370,478)),hcf(F_C,(1403,205,1530,268)),hcf(F_C,(1690,70,1790,185))]),ZP+.1,T['GO'])
    xanh=U([fp(F_C,[(1045,32),(1462,64),(1462,95),(1080,92),(1080,280),(1062,276)]),hcf(F_C,(1455,95,1470,180)),hcf(F_C,(1525,64,1540,190)),hcf(F_C,(1540,64,1796,78)),hcf(F_C,(1778,78,1798,190)),hcf(F_C,(1105,280,1130,400)),hcf(F_C,(1622,640,1790,664))]).intersection(de); S.phang(xanh,ZP+.12,T['CO']); rai_cay(M,xanh.buffer(-.6),66,rng,(2.6,5.2),ZP,ten=('cay','buiCay','cay2','dua'))
    for c,(P,ho_) in enumerate(zip(COVE,('N','T'))):
        def chon(i,k,nk,f,nn,g):
            p=phia(F_C,rad(g)); dai=(p in'BN') if c==0 else (p in'TD')
            if dai: return 'cF' if (k+f)%2 else 'cG'
            return 'cS' if nk>4 and nk*.3<k<nk*.68 else 'cG' if (k+f)%3 else 'cF'
        thap(M,P,ZP,n,HC,chon,w,None); Z=ZP+n*HC; S.phang(P.buffer(1.3,join_style=2),Z,XD2); S.phang(P.buffer(1.3,join_style=2),Z-.3,XD2)
        thap(M,P.buffer(-.6,join_style=2),Z,1,5,lambda i,k,nk,f,nn,g,h=ho_:'cP' if phia(F_C,rad(g))==h else None,w,None)
        for A,b_,d,a in canh(P.buffer(-.6,join_style=2)):
            if phia(F_C,a)!=ho_: S.tu((*A,Z),(*b_,Z),(*b_,Z+6.2),(*A,Z+6.2),XD,1); S.hop((A[0]+b_[0])/2,(A[1]+b_[1])/2,Z+3,d,.08,.08,XD2,a)
        S.phang(P,Z+5.2,XD2,.6); m=vuong(P); e=max(canh(m),key=lambda t_:t_[2]); 
        for A,b_,d,a in canh(m):      # mai dua trang phia ho boi
            if phia(F_C,a)==ho_: S.hop((A[0]+b_[0])/2+math.sin(a)*1.2,(A[1]+b_[1])/2-math.cos(a)*1.2,Z+5,d+1.5,3.6,.55,TRC,a,day=True)
        v=P.buffer(-2.6,join_style=2); S.phang(v,Z+5.4,T['CO']); q=vuong(P); S.hop(q.centroid.x,q.centroid.y,Z+5.4,e[2]*.5,3.4,1.5,XD,e[3]); [S.hop(q.centroid.x+rng.uniform(-9,9)*math.cos(e[3]),q.centroid.y+rng.uniform(-9,9)*math.sin(e[3]),Z+5.4,rng.uniform(2,4),rng.uniform(1.5,3),rng.uniform(1.4,2.4),T['XAM'],e[3]) for _ in range(6)]
    # Narra: de 3 tang, than den san 18, tang 18-19 tien ich va cau noi, tang 20-28, mai che
    B=B_N(M); a,b,a2,b2,de=narra(B); XANH=vl('kinhXanh','#6f93ad',8); TR=vl('trangNarra','#e6e6e2'); DAN=vl('damNarra','#6d6a63')
    o_mat(M,'nK',w,HN,XANH,TR,TR); o_mat(M,'nB',w,HN,XANH,TR,TR,T['LAN'],sau=1.3); o_mat(M,'nD',w,HN,T['KINH'],TR,DAN,lam=3,LAM=TR); o_mat(M,'nX',w,4.2,vl('kinhAm','#c9a36a',8),DAN,DAN,lam=3,LAM=DAN)
    for q in(getattr(de,'geoms',None) or [de]): q=orient(q); thap(M,q,0,3,4.2,lambda i,k,nk,f,nn,g:'nX',w,None); S.phang(q,12.6,T['DA']); S.vach(q.buffer(.2),12.4,13.7,DAN)
    Z4=12.6; n1=14; Z18=Z4+n1*HN
    for P in(a,b): thap(M,P,Z4,n1,HN,lambda i,k,nk,f,nn,g:'nD' if (k+i)%7==3 else 'nB' if k in(1,nk-2) else 'nK',w,T['DA'],T['LAN'],che=None)
    kh=RN(B,hcn(702,520,956,575)); S.khoi(orient(kh),Z18-4.6,Z18-4,TR); S.vach(kh,Z18-4,Z18-.2,XANH); S.phang(kh,Z18,T['DA']); S.vach(kh,Z18,Z18+1.1,T['LAN'])
    for A,l,d,an in canh(kh):
        m=max(1,round(d/5)); 
        for k in range(m):
            p=[(A[0]+math.cos(an)*d*(k+t)/m+math.sin(an)*.1,A[1]+math.sin(an)*d*(k+t)/m-math.cos(an)*.1) for t in(0,1)]; S.ong([(*p[k%2],Z18-4),(*p[1-k%2],Z18-.2)],.13,TR,4)
    ho(M,RN(B,hcn(706,535,835,566)),Z18+.1,TR,T['NUOC']); rai_cay(M,RN(B,hcn(840,530,950,565)),16,rng,(2,4),Z18,ten=('cay','buiCay')); S.khoi(RN(B,hcn(713,484,838,522)),Z18,Z18+4,DAN,TR)
    for P in(a2,b2):
        for A,l,d,an in canh(P): [S.hop(A[0]+math.cos(an)*t,A[1]+math.sin(an)*t,Z18,.7,.7,2*HN,TR,an) for t in np.arange(.4,d,6)]
        S.khoi(orient(P.buffer(-4,join_style=2)),Z18,Z18+2*HN,DAN); z=Z18+2*HN; S.phang(P,z,TR); thap(M,P,z,9,HN,lambda i,k,nk,f,nn,g:'nB' if k in(0,nk-1) else 'nD' if (k+i)%6==3 else 'nK',w,T['MAI'],TR); z+=9*HN
        q=P.buffer(-1.5,join_style=2)
        for A,l,d,an in canh(q): [S.hop(A[0]+math.cos(an)*t,A[1]+math.sin(an)*t,z,.5,.5,5.5,TR,an) for t in np.arange(0,d,5)]
        S.khoi(orient(P.buffer(-5,join_style=2)),z,z+4.5,DAN); S.vach(P.buffer(1.5,join_style=2),z+5.5,z+6.1,TR); S.phang(P.buffer(1.5,join_style=2),z+5.5,T['GO']); S.phang(P.buffer(1.5,join_style=2),z+6.1,TR)
    lo=RN(B,[(603,272),(1097,275),(1130,310),(1150,596),(607,610),(588,590),(587,290)]); H=U([a,b,de]); S.phang(lo.difference(de),.08,T['DA']); g=RN(B,hcn(716,378,940,480)).difference(H); S.phang(g.buffer(-3),.14,T['CO']); rai_cay(M,g,16,rng,(4,7))
    td=RN(B,hcn(712,284,1075,372)); S.khoi(orient(td),0,5,DAN,T['DA']); ho(M,em(RN(B,hcn(868,332,966,366)),2),5.1,TR,T['NUOC']); rai_cay(M,td.difference(RN(B,hcn(860,325,975,370))),46,rng,(2,4.5),5,ten=('cay','buiCay','dua'))
    viahe(M,LineString(lo.buffer(5,join_style=2).exterior.coords),8,rng,H.buffer(2)); viahe(M,LineString(DE_C.buffer(4).exterior.coords),8,rng,DE_C.buffer(1))
    return M
def mu_():
    """MU5 - MU6: hai thap dat nung, de hang cot dung bo goc, ho boi giua"""
    M=MoHinh((CM.x,CM.y)); caycoi(M); vl=M.vl; T=nen(M,0); S=M.p('than'); rng=np.random.default_rng(15); B=B_M(M); de,ta,tb=mu(B); w=3.3
    DN=vl('datNung','#a65a36'); DND=vl('datNungDam','#7d4027'); KX=vl('kinhXanh','#5f8199',8); TROI=vl('goTran','#b8794f',7); AM=vl('kinhAm','#d6a566',8)
    o_mat(M,'mK',w,HM,KX,T['DAM'],DND); o_mat(M,'mB',w,HM,KX,T['DAM'],DND,T['LAN'],sau=1.5)
    L=M.p('mD'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,HM),(-a,0,HM),DN,.95); L.hop(-a+.35,-.35,0,.7,.9,HM,DN); L.hop(a-.35,-.35,0,.7,.9,HM,DN); [L.hop(-.45+k*.45,-.12,0,.16,.26,HM,DND) for k in range(3)]
    o_mat(M,'mX',w,4.6,AM,DND,DND); M.p('mX').hop(0,-1.5,0,.75,1.0,4.6,DN)
    # de: 3 tang, hang cot dung, dai mai bo goc nho ra
    thap(M,de.buffer(-1.5),0,3,4.6,lambda i,k,nk,f,nn,g:'mX',3.2,None); ZD=13.8; S.phang(de.buffer(1.2),ZD-.5,TROI); S.vach(de.buffer(1.2),ZD-.5,ZD+.5,DN); S.vach(de.buffer(1.2),4.3,4.9,DN); S.phang(de.buffer(1.2).difference(de.buffer(-1.5)),4.9,DN); S.phang(de.buffer(1.2),ZD+.02,T['DA']); S.phang(de.buffer(1.2).difference(de.buffer(.2)),ZD+.5,DN)
    n=30; ZT=ZD+n*HM
    for sg,P in((-1,ta),(1,tb)):
        def chon(i,k,nk,f,nn,g):
            if nk<=2: return 'mD' if i%2 else 'mK'
            if k==(0 if i%2 else nk-1): return 'mD'
            if nk>=7 and k==nk//2: return 'mD'
            return 'mB' if (k in(1,nk-2) or nk<6 or k%4==2) and f>0 else 'mK'
        thap(M,P,ZD,n,HM,chon,w,T['MAI'],None); S.vach(P.buffer(.2,join_style=2),ZT,ZT+3.2,KX); S.vach(P.buffer(.4,join_style=2),ZT-.3,ZT+.4,DN); S.phang(P.buffer(-1,join_style=2),ZT+.05,T['DA'])
        x=lambda v:v*-sg     # soi guong
        for V in([(-43,-25.5),(-18.5,-25.5),(-18.5,-14),(-43,-14)],[(-39,17),(-18,17),(-18,27),(-39,27)]):      # mai dua hai lop o hai dau
            q=B.P([(x(p),y) for p,y in V])
            for z in(ZT+3.2,ZT-2*HM): S.vach(q.buffer(.0),z,z+.6,DN); S.phang(q,z,TROI); S.phang(q,z+.6,DN)
        q=orient(P.buffer(-4.5,join_style=2)); S.khoi(q,ZT,ZT+4.2,DND,T['MAI'])
        for y0,y1 in((-8,-5.6),(4,6.4)):     # song dung dat nung chay vuot mai
            q=B.P([(x(p),y) for p,y in((-41.6,y0),(-15.4,y0),(-15.4,y1),(-41.6,y1))]).intersection(P.buffer(.7,join_style=2)); S.vach(q,ZD,ZT+4.6,DN); S.phang(q,ZT+4.6,DN)
    CAO=U([ta,tb]); g=de.buffer(-1); san_vuon(M,g,ZD,T,rng,CAO,70)
    # ho boi treo noi hai thap phia dai lo + ho vuon
    hb=B.P([(-15,-20),(15,-20),(15,-13.5),(-15,-13.5)]); S.khoi(orient(hb.buffer(1.4,join_style=2)),ZD+4,ZD+5,DN,T['DA']); S.vach(hb.buffer(1.4,join_style=2),ZD+5,ZD+6.1,T['LAN']); ho(M,hb,ZD+5.1,T['SANG'],T['NUOC']); [S.hop(*B.F((x,y)),ZD,.8,.8,4,DN,B.g) for x in(-13,0,13) for y in(-20,-13.5)]
    rai_cay(M,B.P([(-15,-11),(15,-11),(15,24),(-15,24)]),44,rng,(3,6),ZD,ten=('cay','cay2','dua','buiCay'))
    # san truoc va via he
    S.phang(LO.buffer(1).difference(de),.07,T['DA']); viahe(M,LineString(LO.buffer(3.5,join_style=2).exterior.coords),7.5,rng,de.buffer(2)); viahe(M,LineString(LO.buffer(-1.2).exterior.coords),9,rng,de.buffer(1.6))
    for k in range(26): M.dat('nguoi',*B.F((rng.uniform(-44,44),rng.uniform(-32,-30))),.1,k,1,int(rng.integers(1,9)))
    return M
# Vi tri theo phoi canh toan khu va sa ban that Tu gui 30/12/2026: goc lo K o giao lo Tran Bach Dang, truc u doc canh dong nam, v vao trong lo
K_B,uB,vB=(-150,-453),(.778,.628),(-.628,.778); vB_=lambda a,b:(K_B[0]+uB[0]*a+vB[0]*b,K_B[1]+uB[1]*a+vB[1]*b); G_B=math.degrees(math.atan2(uB[1],uB[0]))
BT=dict(mu1=(vB_(185,40),88,333,43,43),mu2=(vB_(62,116),36,165,58,42),mu3=(vB_(44,42),28,124,50,38))
def bt():
    """Cum thap bieu tuong MU1-MU3 (minh hoa): ba thap bo goc dai trang, vuon treo o 2/3 thap cao, de ruong bac thang uon quanh san trong"""
    c=[BT[k][0] for k in('mu1','mu2','mu3')]; M=MoHinh((round(sum(p[0] for p in c)/3,1),round(sum(p[1] for p in c)/3,1))); caycoi(M); vl=M.vl; T=nen(M,0); S=M.p('than'); rng=np.random.default_rng(20); KX=vl('kinhXanh','#7d9fb8',8); KT=vl('kinhToi','#33495a',8); TR=vl('trangBT','#eceeed'); w=3.8; H=3.75; a=w/2
    # dai lan can trang quan quanh thap, khe toi truot theo tang
    for ten,b_,m_ in(('bK',1.25,KX),('bB',.95,KT),('bW',2.5,KX)): L=M.p(ten); y=.75 if ten=='bB' else .1; L.tu((-a,y,0),(a,y,0),(a,y,H),(-a,y,H),m_,.8 if ten=='bB' else .95); L.hop(0,-.22,-.35,w+.12,.5 if ten!='bB' else 1.9,b_,TR,day=True)
    dc=np.random.default_rng(4).integers(0,97,400)
    def chon(i,k,nk,f,nn,g): q=(k+i*7+int(dc[f]))%23; return 'bB' if q<5 else 'bW' if 9<q<15 and (f+i)%2 else 'bK'
    khoi_=lambda p,x,y,r,g=G_B:orient(affinity.translate(affinity.rotate(hb(-x/2,-y/2,x/2,y/2).buffer(-r).buffer(r,8),g,origin=(0,0)),*p))
    p=BT['mu1'][0]; P=khoi_(p,43,43,12); n1=52; thap(M,P,15,n1,H,chon,w,TR); z=15+n1*H
    hinh=[khoi_((0,0),58,50,20,20),khoi_((3,-2),64,54,24,60),khoi_((-4,3),60,60,26,-10),khoi_((4,2),66,52,22,35),khoi_((-1,-3),56,52,20,80)]      # nam san vuon treo hinh hoa
    for k,h in enumerate((4.6,4.8,5.2,4.8,4.6)):
        q=orient(affinity.translate(hinh[k],*p)); S.phang(q,z,TR); S.vach(q,z,z+.8,TR); S.phang(q,z+.8,T['CO'] if k%2 else T['DA']); S.vach(q.buffer(-.1),z+.8,z+1.9,T['LAN']); g_=P.buffer(-7); S.vach(g_,z+.8,z+h,KX)
        for a_ in np.arange(0,TAU,TAU/10): S.ong([(p[0]+17*math.cos(a_),p[1]+17*math.sin(a_),z+.8),(p[0]+17*math.cos(a_),p[1]+17*math.sin(a_),z+h*.55),(p[0]+18*math.cos(a_),p[1]+18*math.sin(a_),z+h)],[.7,.45,1.0],TR,6)
        rai_cay(M,q.difference(P.buffer(-1)),16,rng,(2,3.6),z+.8,ten=('cay','buiCay','dua')); z+=h
    P2=khoi_((p[0]+1.2,p[1]-1),43,43,12); S.phang(P2,z,TR); n=int((329-z)/H); thap(M,P2,z,n,H,chon,w,TR); z+=n*H; S.vach(P2.buffer(-.2),z,333,KX); S.phang(P2.buffer(-1.5),z+1,T['CO'])
    for k in('mu2','mu3'):
        q,_,h,x,y=BT[k]; Q=khoi_(q,x,y,8); n=int((h-18)/H)
        if k=='mu3': thap(M,Q,18,n,H,chon,w,T['MAI'],TR); z=18+n*H; S.khoi(orient(Q.buffer(-8)),z,z+3.4,T['XAM'],T['MAI']); continue
        m=int(n*.56); thap(M,Q,18,m,H,chon,w,TR); z=18+m*H                       # khe ho hai tang giua thap, than tren truot ra
        S.vach(Q.buffer(-4),z,z+7,KX); Q2=orient(affinity.translate(Q,2.6*uB[0]-2*vB[0],2.6*uB[1]-2*vB[1])); S.phang(Q.buffer(1),z+.1,T['CO']); rai_cay(M,Q.difference(Q.buffer(-4)),18,rng,(1.8,3),z,ten=('cay','buiCay')); z+=7; S.phang(Q2,z,TR); m2=n-m-2; thap(M,Q2,z,m2,H,chon,w,T['MAI'],TR); z+=m2*H; S.khoi(orient(Q2.buffer(-9)),z,z+3.4,T['XAM'],T['MAI'])
    # de ruong bac thang: vong uon qua ba thap va mot go cao, san trong o giua
    go=vB_(138,98); san=orient(Polygon(cong_(([vB_(*q) for q in((84,62),(120,56),(146,62),(134,84),(108,92),(86,84))]),60)))
    ngoai=orient(Polygon(cong_([vB_(*q) for q in((8,22),(40,4),(88,14),(130,20),(176,2),(222,18),(224,62),(190,76),(172,108),(140,132),(104,124),(78,150),(34,144),(26,108),(18,68))],160)).buffer(0))
    dinh=U([Point(c[1]).buffer(36),Point(c[2]).buffer(32),Point(c[0]).buffer(29),Point(go).buffer(26)])
    for k in range(5):
        q=ngoai.buffer(-k*4.4).difference(san.buffer(k*4.2)); q=q if k<2 else q.intersection(dinh.buffer(16-k*4.5)); z=k*3.6
        for g_ in ds_e(q):
            S.vach(g_,z,z+2.5,KX); v=orient(g_.buffer(1.2)); S.phang(v,z+2.5,TR,.7); S.vach(v,z+2.5,z+3.6,TR); S.phang(v,z+3.6,TR); S.phang(orient(g_.buffer(.1)).difference(g_.buffer(-4)),z+3.72,T['CO']); rai_cay(M,g_.difference(g_.buffer(-4)),max(6,int(g_.length/11)),rng,(1.8,4),z+3.6,ten=('cay','buiCay','dua'))
    for k in range(5,8):
        for g_ in ds_e(Point(go).buffer(26-(k-4)*5.2)): z=k*3.6; S.vach(g_,z,z+2.5,KX); S.phang(g_.buffer(1.2),z+2.5,TR,.7); S.vach(g_.buffer(1.2),z+2.5,z+3.6,TR); S.phang(g_.buffer(1.2),z+3.6,T['GO'] if k==7 else TR)
    S.phang(san,.6,T['DA']); g_=san.buffer(-6); S.phang(g_,.7,T['CO']); rai_cay(M,g_,18,rng,(5,9),.6); viahe(M,LineString(ngoai.buffer(7).exterior.coords),9,rng,ngoai.buffer(3)); return M
def ds_e(q): return [orient(g) for g in(getattr(q,'geoms',None) or [q]) if g.geom_type=='Polygon' and g.area>25]
def cong_(P,n):
    from scipy.interpolate import splprep,splev
    A=np.array(P,float); A=np.r_[A,A[:1]]; t_,_=splprep(A.T,s=0,per=True); return np.array(splev(np.linspace(0,1,n+1),t_)).T
def khoi():
    M=MoHinh((0,0)); B=B_N(M); a,b,a2,b2,_=narra(B); de,ta,tb=mu(B_M(M)); r=lambda v:round(v,2)
    def hop(P,O,z0,z1):
        q=orient(P.minimum_rotated_rectangle); c=q.centroid; e=max(canh(q),key=lambda t:t[2]); return [r(c.x-O[0]),r(c.y-O[1]),r(e[2]),r(q.area/e[2]),r(math.degrees(e[3])),z0,r(z1)]
    O=px(*(lambda la,lo:(((lo+180)/360*N19-X0)*256,((1-math.asinh(math.tan(rad(la)))/math.pi)/2*N19-Y0)*256))(10.768641942352172,106.71316028330627)); X=[.55,.56,.57]; NA=[.60,.40,.29]; t=[]
    for ten,ds in CTL.items(): n=LT[ten][1]; h=n*(HL if n>7 else HB); t.append(dict(ten=ten,nhan=ten,tang=n,mau=X if n>7 else [.50,.52,.53],hop=[hop(P,O,0,h) for P in ds.values()]))
    for ten,v in COV.items(): t.append(dict(ten=ten,nhan=ten,tang=16,mau=NA,hop=[hop(hcf(F_C,r),O,0,58.7) for r in v]))
    zn=12.6+14*HN
    for k,(P,Q) in enumerate(((a,a2),(b,b2))): t.append(dict(ten=f'Narra {k+1}',nhan=f'Narra tháp {k+1}',tang=28,mau=[.62,.72,.80],hop=[hop(P,O,0,zn),hop(Q,O,zn,zn+11*HN)]))
    for k,nh in(('mu1','Empire 88'),('mu2','Tháp MU2'),('mu3','Tháp MU3')): q,n,h,x,y=BT[k]; t.append(dict(ten=nh,nhan=nh,tang=n,mau=[.80,.85,.88],hop=[[r(q[0]-O[0]),r(q[1]-O[1]),x,y,r(G_B),0,h]]))
    la,lo=NEO[0]+(CM.y-270)/MLAT,NEO[1]+(CM.x-480)/MLON; C=(CM.x,CM.y); D=[.66,.36,.22]
    m=[dict(ten='Tháp bắc',nhan='Tháp phía bắc',tang=33,mau=D,hop=[hop(ta,C,0,13.8+30*HM)]),dict(ten='Tháp nam',nhan='Tháp phía nam',tang=33,mau=D,hop=[hop(tb,C,0,13.8+30*HM)]),dict(ten='Khối đế',nhan='Khối đế',tang=3,mau=D,hop=[hop(de,C,0,13.8)])]
    print(json.dumps(dict(empire=t,mu=m,ll=[round(la,7),round(lo,7)],tam={k:[round(q.tam[0],1),round(540-q.tam[1],1)] for k,q in(('lt',lt()),('cn',cn()),('mu',mu_()),('bt',bt()))}),ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='khoi': khoi()
    else: dict(lt=lt,cn=cn,mu=mu_,bt=bt)[sys.argv[1]]().xuat(sys.argv[2])
