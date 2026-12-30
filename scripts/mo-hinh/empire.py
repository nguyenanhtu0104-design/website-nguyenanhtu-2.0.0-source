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
LIN=[vuong(pl(c1,V,34*HL+6)) for V in([(1130,300),(1310,225),(1400,400),(1235,490)],[(1100,795),(1280,705),(1370,900),(1195,980)])]
TIL=[vuong(pl(c1,V,30*HT+6)) for V in([(395,405),(575,340),(668,522),(490,618)],[(445,990),(625,905),(725,1085),(545,1185)])]
ZLB=7*HB+1
THAP_L=[pl(c1,V,ZLB) for V in([(885,345),(1000,295),(1055,250),(1130,380),(1155,440),(1045,495),(975,530),(920,405)],[(1412,350),(1472,322),(1645,662),(1465,757),(1395,630),(1490,585),(1480,500)])]
THAP_T=[pl(c1,V,ZLB) for V in([(198,545),(275,505),(268,425),(340,385),(385,470),(440,570),(335,625),(355,670),(288,692)],[(705,780),(790,750),(760,670),(815,640),(845,700),(870,700),(950,895),(880,925),(795,965),(770,900),(740,830)])]
DE_T=em(pl(c1,[(82,305),(290,240),(560,190),(620,200),(650,265),(660,330),(700,640),(530,700),(350,700),(280,700),(175,520)],5),1.5)
DE_L=em(pl(c1,[(820,190),(870,150),(1050,115),(1330,110),(1400,200),(1470,320),(1545,470),(1645,662),(1465,757),(1300,610),(1050,560),(975,530),(885,345)],5),1.5)
COVE=[vuong(pl(c2,V,16*HC+2)) for V in([(370,715),(460,630),(640,830),(545,900)],[(455,1150),(655,965),(760,1060),(555,1245)])]
DE_C=em(pl(c2,[(235,790),(470,535),(850,965),(560,1285)],9),3)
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
def lt():
    """Linden (phia dai lo) va Tilia"""
    M=MoHinh((U(LIN+TIL).centroid.x,U(LIN+TIL).centroid.y)); caycoi(M); T=nen(M,0); S=M.p('than'); rng=np.random.default_rng(5); w=3.6
    o_mat(M,'lK',w,HL,T['KINH'],T['DAM'],T['XAM'],lam=2,LAM=T['XAM']); o_mat(M,'lB',w,HL,T['KINH'],T['DAM'],T['XAM'],T['LAN']); o_mat(M,'lP',w,HL,T['KINH'],T['DAM'],T['DAM'],lam=4,LAM=T['SANG'])
    o_mat(M,'tK',w,HB,T['KINH'],T['DAM'],T['DONG'],lam=2,LAM=T['DONG']); o_mat(M,'tB',w,HB,T['KINH'],T['DAM'],T['DONG'],T['LAN'],sau=1.0)
    for ds,n in((LIN,34),(TIL,30)):
        for P in ds:
            thap(M,P,0,n,HL,lambda i,k,nk,f,nn,g:'lP' if k in(0,nk-1) else 'lB' if (k+i)%4 in(1,2) and f>1 else 'lK',w,T['MAI'],T['SANG'],goc=T['SANG']); z=n*HL
            for A,b,d,a in canh(P):      # vuong mien lam doc tren dinh
                for t in np.arange(.4,d,1.5): S.hop(A[0]+math.cos(a)*t,A[1]+math.sin(a)*t,z,.32,.5,6.4,T['SANG'],a)
                S.hop((A[0]+b[0])/2,(A[1]+b[1])/2,z+6.2,d+.6,.8,.5,T['SANG'],a,day=True)
            q=P.buffer(-7,join_style=2); S.khoi(orient(q),z,z+4.4,T['XAM'],T['MAI']); r=vuong(P); e=list(canh(r))
            for t in np.linspace(.12,.88,7): A,b,d,a=e[0]; c=e[1]; m=(A[0]+(b[0]-A[0])*t+(c[1][0]-c[0][0])/2,A[1]+(b[1]-A[1])*t+(c[1][1]-c[0][1])/2); S.hop(*m,z+5.9,.35,c[2],.45,T['SANG'],a,day=True)
    for ds in(THAP_L,THAP_T):
        for P in ds:
            thap(M,P,0,7,HB,lambda i,k,nk,f,nn,g:'tB' if (k+i*2)%3==1 and f else 'tK',w,None,goc=T['DONG']); mai_xanh(M,P,7*HB,T,rng,10)
    CAO=U(LIN+TIL+THAP_L+THAP_T)
    for D in(DE_T,DE_L):
        S.vach(D,0,5,T['SAN'],.9); S.vach(D.buffer(.1),5,6,T['LAN']); san_vuon(M,D,5,T,rng,CAO,46)
    for V,k in(([(470,625),(655,550),(695,640),(520,685)],0),([(555,200),(610,205),(640,245),(590,262)],0),([(985,145),(1045,125),(1070,200),(1010,225)],0),([(1180,480),(1420,395),(1420,425),(1215,520)],0)):
        q=pl(c1,V,5).difference(CAO.buffer(.8)); [ho(M,orient(g),5.1,T['SANG'],T['NUOC']) for g in(getattr(q,'geoms',None) or [q]) if g.area>15]
    t=vuong(pl(c1,[(150,355),(300,280),(330,345),(180,410)],5)); S.phang(t.buffer(3,join_style=2).intersection(DE_T),5.1,M.vl('sanTennisVien','#2f7d6b')); S.phang(t,5.14,M.vl('sanTennis','#3f6fae')); S.vach(t.buffer(3,join_style=2).intersection(DE_T),5,8,T['LAN'])
    tr=U([CAO,DE_T,DE_L]).buffer(1.5)
    for V in([(60,330),(300,1130),(480,1320)],[(700,230),(1000,960)],[(790,240),(1110,960)],[(1440,190),(1700,660)],[(560,1330),(980,1150)],[(1380,960),(1700,800)]): viahe(M,LineString([c1(p) for p in V]),8,rng,tr)
    return M
def cn():
    """Cove va Narra"""
    M=MoHinh((U(COVE+[Point(hf((1130,1165)))]).centroid.x,hf((1080,1200))[1])); caycoi(M); vl=M.vl; T=nen(M,0); S=M.p('than'); rng=np.random.default_rng(8); w=3.5
    NAU=vl('coveNau','#8a563b'); NEN_=vl('coveDam','#4a443f'); o_mat(M,'cK',w,HC,T['KINH'],NEN_,NEN_,lam=3,LAM=NAU); o_mat(M,'cB',w,HC,T['KINH'],NEN_,NAU,T['LAN'],sau=1.5); o_mat(M,'cD',w,HC,T['KINH'],T['DAM'],T['DAM'])
    o_mat(M,'cX',w,4.4,T['KINH'],NEN_,NEN_,lam=5,LAM=NAU)
    thap(M,DE_C,0,2,4.4,lambda i,k,nk,f,nn,g:'cX',w,None); S.vach(DE_C.buffer(.3),8.5,9.7,NAU); San=U(COVE)
    for P in COVE:
        thap(M,P,8.8,14,HC,lambda i,k,nk,f,nn,g:'cD' if f>11 else 'cB' if (k+f//2)%3 else 'cK',w,None,goc=NAU); mai_xanh(M,P,8.8+14*HC,T,rng,14)
    san_vuon(M,DE_C,8.8,T,rng,San,36)
    for V in([(245,800),(285,770),(460,1005),(420,1060)],[(320,770),(345,750),(480,925),(455,950)]):
        q=pl(c2,V,9).intersection(DE_C.buffer(-1.5)).difference(San.buffer(1)); [ho(M,orient(g),8.95,T['SANG'],T['NUOC']) for g in(getattr(q,'geoms',None) or [q]) if g.area>12]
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
BT=dict(mu1=(hf((1600,790)),88,333),mu2=(hf((1455,845)),36,165),mu3=(hf((1490,965)),34,124))
def bt():
    """Cum thap bieu tuong: khoi minh hoa, vi tri uoc tinh theo so do phan lo"""
    c=[BT[k][0] for k in('mu1','mu2','mu3')]; M=MoHinh((sum(p[0] for p in c)/3,sum(p[1] for p in c)/3)); caycoi(M); vl=M.vl; T=nen(M,0); S=M.p('than'); rng=np.random.default_rng(20); KX=vl('kinhXanh','#8fb0c4',8); TR=vl('trangBT','#e9ebea'); w=3.8
    o_mat(M,'bK',w,3.75,KX,TR,TR); o_mat(M,'bB',w,3.75,KX,TR,TR,T['LAN'],sau=1.1)
    def sq(p,a,r,g=-40): return orient(affinity.translate(affinity.rotate(hb(-a/2,-a/2,a/2,a/2).buffer(-r).buffer(r,8),g,origin=(0,0)),*p))
    chon=lambda i,k,nk,f,nn,g:'bB' if (i*5+k*3+f//3)%5==0 else 'bK'
    p=BT['mu1'][0]; P=sq(p,43,13); H=3.75; thap(M,P,18,53,H,chon,w,TR); z=18+53*H
    for k,(d,h) in enumerate(((3,3.2),(8,3.4),(12,3.6),(6,3.4),(10,3.2))):      # vom san troi giua thap
        q=affinity.translate(P.buffer(d),2.5*math.cos(k*2.1),2.5*math.sin(k*2.1)); S.phang(q,z,TR); S.vach(q,z,z+.9,TR); S.phang(q,z+.9,T['CO'] if k%2 else T['DA']); S.vach(P.buffer(-4),z+.9,z+h+.9,KX); rai_cay(M,q.difference(P.buffer(1)),14,rng,(2,3.5),z+.9,ten=('cay','buiCay')); z+=h+.9
    n=int((333-10-z)/H); thap(M,P.buffer(-1.5),z,n,H,chon,w,TR); z+=n*H; S.vach(P.buffer(-1.5),z,333,KX); S.phang(P.buffer(-2.5),z+1,T['MAI'])
    for k,a in(('mu2',34),('mu3',36)):
        q,_,h=BT[k]; Q=sq(q,a,3); n=int((h-18)/H); m=n//2; thap(M,Q,18,m,H,chon,w,TR); S.khoi(Q.buffer(2),18+m*H,18+m*H+1,TR,T['CO']); Q2=affinity.translate(Q,2.2,-1.4); thap(M,Q2,19+m*H,n-m-1,H,chon,w,T['MAI'],TR)
    nen_=em(U([Point(q).buffer(r) for q,r in((c[0],48),(c[1],46),(c[2],44),(((c[0][0]+c[1][0])/2,(c[0][1]+c[1][1])/2),34),(((c[1][0]+c[2][0])/2,(c[1][1]+c[2][1])/2),34))]),14)
    for k in range(5):                 # de ruong bac thang uon luon
        q=nen_.buffer(-k*4.6); S.vach(q,k*3.6,k*3.6+2.7,KX); S.vach(q.buffer(1.3),k*3.6+2.7,k*3.6+3.6,TR); S.phang(q.buffer(1.3),k*3.6+3.6,TR); S.phang(q.buffer(.2).difference(q.buffer(-4)),k*3.6+3.66,T['CO']); rai_cay(M,q.difference(q.buffer(-4)),26,rng,(1.8,4),k*3.6+3.6,ten=('cay','buiCay','dua'))
    viahe(M,LineString(nen_.buffer(7).exterior.coords),9,rng,nen_.buffer(3)); return M
def khoi():
    M=MoHinh((0,0)); B=B_N(M); a,b,a2,b2,_=narra(B); de,ta,tb=mu(B_M(M)); r=lambda v:round(v,2)
    def hop(P,O,z0,z1):
        q=orient(P.minimum_rotated_rectangle); c=q.centroid; e=max(canh(q),key=lambda t:t[2]); return [r(c.x-O[0]),r(c.y-O[1]),r(e[2]),r(q.area/e[2]),r(math.degrees(e[3])),z0,r(z1)]
    O=px(*(lambda la,lo:(((lo+180)/360*N19-X0)*256,((1-math.asinh(math.tan(rad(la)))/math.pi)/2*N19-Y0)*256))(10.768641942352172,106.71316028330627)); X=[.55,.56,.57]; NA=[.60,.40,.29]; t=[]
    for ten,ds,n,h,m in(('Linden',LIN,34,34*HL,X),('Linden thấp tầng',THAP_L,7,7*HB,NA),('Tilia',TIL,30,30*HT,X),('Tilia thấp tầng',THAP_T,7,7*HB,NA),('Cove',COVE,16,8.8+14*HC,NA)):
        for k,P in enumerate(ds): t.append(dict(ten=f'{ten} {k+1}',nhan=f'{ten} {k+1}',tang=n,mau=m,hop=[hop(P,O,0,h)]))
    zn=12.6+14*HN
    for k,(P,Q) in enumerate(((a,a2),(b,b2))): t.append(dict(ten=f'Narra {k+1}',nhan=f'Narra tháp {k+1}',tang=28,mau=[.62,.72,.80],hop=[hop(P,O,0,zn),hop(Q,O,zn,zn+11*HN)]))
    for k,nh in(('mu1','Empire 88'),('mu2','Tháp MU2'),('mu3','Tháp MU3')): q,n,h=BT[k]; t.append(dict(ten=nh,nhan=nh,tang=n,mau=[.80,.85,.88],hop=[[r(q[0]-O[0]),r(q[1]-O[1]),38,38,-40,0,h]]))
    la,lo=NEO[0]+(CM.y-270)/MLAT,NEO[1]+(CM.x-480)/MLON; C=(CM.x,CM.y); D=[.66,.36,.22]
    m=[dict(ten='Tháp bắc',nhan='Tháp phía bắc',tang=33,mau=D,hop=[hop(ta,C,0,13.8+30*HM)]),dict(ten='Tháp nam',nhan='Tháp phía nam',tang=33,mau=D,hop=[hop(tb,C,0,13.8+30*HM)]),dict(ten='Khối đế',nhan='Khối đế',tang=3,mau=D,hop=[hop(de,C,0,13.8)])]
    print(json.dumps(dict(empire=t,mu=m,ll=[round(la,7),round(lo,7)],tam={k:[round(q.tam[0],1),round(540-q.tam[1],1)] for k,q in(('lt',lt()),('cn',cn()),('mu',mu_()),('bt',bt()))}),ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='khoi': khoi()
    else: dict(lt=lt,cn=cn,mu=mu_,bt=bt)[sys.argv[1]]().xuat(sys.argv[2])
