"""Midori Park The Ten: duong bao tung tang theo mat bang tang 1, 3, 4, 8, 10 cua chu dau tu, mat dung theo phoi canh.
Ty le khoa theo khoang cach hai toa ghi tren ban ve (18,5 m tu tang 4); dat theo ranh lo tren anh ve tinh.
Cach dung: python3 the_ten.py tep.bin"""
from banve import *
import sys
K4,K3,K1=.2846,.267,.302; H=3.35; ZD=8.6; Z=lambda f:ZD+H*(f-3)
m4=lambda x,y:((x-1169)*K4,(y-568)*K4); m3=lambda x,y:((x-1176)*K3,(y-539)*K3); m1=lambda x,y:((x-1172)*K1,(y-393)*K1)
TAM=(-396.7,-426.7); XO=12.2
def dung():
    M=MoHinh((-486,W(-440))); caycoi(M); vl=M.vl; S=M.p('than'); rng=np.random.default_rng(3); B=BanVe(M,TAM,XO); F,PF=B.F,B.P; g=B.g
    GO=vl('goTran','#a06a43',7); DEN=vl('vienDen','#4a4845'); GV=vl('goVien','#a8714a',7); TR=vl('trang','#f4eee3'); KEM=vl('kem','#d8c9ae'); DA_=vl('daKem','#c7ac7c'); KINH=vl('kinh','#86a0ae',8); KA=vl('kinhAm','#c9b48a',8); LAN=vl('lanCan','#dfe5e2',1); LAM=vl('lam','#585f61'); SAN=vl('san','#cfc8ba'); MAI=vl('mai','#8d8a83'); CO=vl('co','#6b9040',6); HANG=vl('hang','#4f7a2c',6); NUOC=vl('nuoc','#2596ad',3); DA=vl('da','#c4bfb4',4); DAX=vl('daXam','#a8a7a2',4); SHOP=vl('shop','#ffffff',5); TOI=vl('toi','#33302c'); HOA=vl('hoa','#a8587e',6); CAM=vl('duongXe','#c98a3a'); DO=vl('duongDo','#a4473a'); LED=vl('led','#ffe3ad',5); NHUA=vl('nhua','#8f8f8c',4)
    R=lambda x0,y0,x1,y1:PF([m4(x0,y0),m4(x1,y0),m4(x1,y1),m4(x0,y1)]); U=ops.unary_union
    def don(ps): q=U(ps).buffer(.35,join_style=2).buffer(-.35,join_style=2); return [orient(p) for p in(getattr(q,'geoms',None) or [q]) if p.area>20]
    def toaA(f):
        x0,xl=(498,469) if f<=6 else (530,493) if f<=8 else (569,508); ps=[R(x0,389,791,420),R(x0,419,791,427),R(572,426,791,456),R(541,426,572,532),R(578,471,609,566),R(570,440,580,536),R(xl,528,580,536),R(xl,536,574,566)]
        if xl<532 and f<10: ps.append(R(xl,499,532,529))
        if f>=7: return don([U(ps).difference(U([R(645,388,656,396.5),R(684,388,695,396.5)]))])
        if f==3: return don([U(ps).intersection(R(533,380,800,580))])
        return don(ps)
    def toaB(f):
        x1,yr=(1169,420) if f<=6 else (1155,433) if f<=8 else (1139,450); ps=[R(857,389,x1,420),R(857,419,min(x1,1155),427),R(857,426,888,566),R(888,426,1136,440),R(936,426,1097,456),R(1097,426,1136,455),R(894,461,925,566),R(1101,461,1132,566),R(886,440,896,562),R(1130,440,1140,562),R(1138,yr,1169,566)]
        q=U(ps)
        if f>=7: q=q.difference(U([R(950,388,961,396.5),R(990,388,1001,396.5)]))
        return don([q])
    # ---- mo-dun mat dung: vach trang, cua kinh cao tran, ban cong lan can song
    w=3.7
    def can(ten,kinh,ban,cay):
        L=M.p(ten); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),TR,.82); L.tu((-a+.22,-.04,.1),(a-.22,-.04,.1),(a-.22,-.04,3.0),(-a+.22,-.04,3.0),kinh,.95)
        for x in(-.62,.55): L.hop(x,-.07,.1,.07,.08,2.78,DEN if ban else TR)
        L.hop(-a,-.45 if ban else -.2,0,.26,1.0 if ban else .5,H-.2,TR)
        if ban: L.tu((-a,-1.55,.2),(a,-1.55,.2),(a,-1.55,1.2),(-a,-1.55,1.2),LAN); L.hop(0,-1.55,1.2,w,.07,.07,SAN)
        else: L.hop(0,-.12,.1,w-.6,.16,.75,KEM)
        if cay: L.hop(.6,-1.25,.2,1.9,.45,.62,HANG)
    can('cBan',KINH,1,0); can('cCay',KINH,1,1); can('cAm',KA,1,1); can('cPhang',KINH,0,0); L=M.p('cLam'); L.tu((-w/2,0,0),(w/2,0,0),(w/2,0,H),(-w/2,0,H),TR,.85); [L.hop(-1.5+k*.34,-.12,.1,.12,.2,H-.35,LAM) for k in range(7)]; L.tu((.9,-.03,.2),(1.7,-.03,.2),(1.7,-.03,2.8),(.9,-.03,2.8),KINH)
    def chon(f): 
        def c(i,k,nk,ff,n,a): q=(k*5+f*3+i*2)%11; return 'cAm' if q==0 else 'cLam' if q==4 else 'cPhang' if q in(2,7) else 'cCay' if q in(1,5,8) else 'cBan'
        return c
    def san_dua(P,z,d,mep=.3):
        """san dua rong, mep den, tran op go"""
        v=P.buffer(d,join_style=2); S.vach(v,z-.05,z+mep-.05,DEN); S.phang(v,z-.05,GO,1); S.phang(v.difference(P.buffer(-.3)),z+mep-.05,SAN)
    # hien va ho boi rieng cua 7 penthouse tang 10: hien mo duoi mai dua, ho o mep ngoai
    HIEN=[((772,389,791,420),(781,397,789.5,419)),((541,426,572,440),(543,428,571,436)),((508,536,528,566),(509.5,538,516,565)),((857,389,877,420),(858.5,396,866,418)),((857,542,888,566),(865,556,887,565)),((894,550.5,925,566),(896,556,915,565)),((1101,550.5,1132,566),(1110,556,1131,565))]; hien=U([R(*a) for a,_ in HIEN])
    het=[]
    for toa in(toaA,toaB):
        for f in range(3,11):
            ps=toa(f); tren=U(toa(f+1)) if f<10 else None
            for P in ps:
                for P_ in (don([P.difference(hien.buffer(.2,join_style=2))]) if f==10 else [P]): thap(M,P_,Z(f),1,H,chon(f),w,SAN)
                san_dua(P,Z(f)-.2,2.2 if f>3 else .3)
                if tren is not None:
                    b=P.difference(tren.buffer(.6)).buffer(-.5)
                    for q in(getattr(b,'geoms',None) or [b]):
                        if q.area>18:
                            S.phang(q,Z(f+1)+.03,DA); c=q.buffer(-.8); e=q.difference(c); S.khoi(e.buffer(-.1),Z(f+1),Z(f+1)+.55,KEM,HANG); rai_cay(M,q,int(q.area/14)+1,rng,(1.8,3.6),Z(f+1)+.1,ten=('cay','buiCay','dua')); S.vach(P.buffer(1.5,join_style=2).difference(tren.buffer(2)).intersection(q.buffer(3.2)),Z(f+1)+.1,Z(f+1)+1.15,LAN)
                if f==3: het.append(P)
        zt=Z(11)
        for P in toa(10):          # mai hai lop dua rong, tran go, vet den
            san_dua(P,zt-.1,2.0,.35); S.vach(P.buffer(.1,join_style=2),zt+.2,zt+1.35,LED,.8); san_dua(P,zt+1.3,3.0,.4); S.phang(P.buffer(3,join_style=2),zt+1.68,MAI)
    for a,b in HIEN:
        q=R(*a); S.phang(q,Z(10)+.12,DA); ho(M,R(*b),Z(10)+.14,TR,NUOC); S.vach(q.buffer(-.12,join_style=2),Z(10)+.12,Z(10)+1.3,LAN)
        c=list(q.exterior.coords)[:4]; [S.hop(x,y,Z(10),.45,.45,H,GO,g) for x,y in [(x*.96+q.centroid.x*.04,y*.96+q.centroid.y*.04) for x,y in c]]
    for x0,y0,x1,y1 in((573,428,611,454),(545,508,569,528),(890,428,924,446),(1099,428,1134,453),(668,428,678,454)):
        q=R(x0,y0,x1,y1); S.vach(q,Z(11)+1.6,Z(11)+4.4,LAM); S.phang(q,Z(11)+4.4,MAI)
        for A,b,d,a in canh(q): [S.hop(A[0]+math.cos(a)*t,A[1]+math.sin(a)*t,Z(11)+1.6,.12,.25,2.9,GO,a) for t in np.arange(0,d,.55)]
    # ---- khoi de hai tang
    PA=PF([m3(*p) for p in((463,350),(772,350),(772,539),(628,539),(628,440),(581,440),(581,539),(424,539),(430,500),(430,478),(440,478),(440,450),(448,450),(448,427),(456,427),(456,380),(463,380))]); PB=PF([m3(*p) for p in((840,350),(1176,350),(1176,539),(1098,539),(1098,438),(1049,438),(1049,508),(918,508),(918,539),(840,539))]); de=U([PA,PB])
    for P in(PA,PB):
        S.phang(P,ZD-.02,DA); S.vach(P.buffer(1.0,join_style=2),ZD-.35,ZD+.05,DEN); S.phang(P.buffer(1.0,join_style=2),ZD-.35,GO); S.phang(P.buffer(1.0,join_style=2).difference(P),ZD+.05,SAN); S.vach(P.buffer(.7,join_style=2),ZD-1.9,ZD-.35,LAM); S.vach(P.buffer(.7,join_style=2),ZD+.05,ZD+1.2,LAN)
        for A,b,d,a in canh(P,2):
            n=max(1,round(d/5.4)); ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; at=lambda t,o:(A[0]+ux*t+nx*o,A[1]+uy*t+ny*o); S.tu((*A,0),(*b,0),(*b,ZD-1),(*A,ZD-1),DA_,.9)
            for k in range(n):
                q=d/n; c=(k+.5)*q; u0,v0,u1,v1=shop(int(rng.integers(0,8))); p0,p1=at(k*q+.7,.08),at((k+1)*q-.7,.08); S.tu((*p0,.25),(*p1,.25),(*p1,3.5),(*p0,3.5),SHOP,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]); S.tu((*p0,4.6),(*p1,4.6),(*p1,ZD-2),(*p0,ZD-2),KA if k%2 else KINH); S.hop(*at(k*q,.2),0,.75,.7,ZD-1.8,DA_,a)
                if k%2==0: S.hop(*at(c,.9),4.35,q-1.2,.5,.65,HANG,a)
            S.hop(*at(d/2,.7),3.95,d,1.6,.4,TR,a,day=True)
    U3=U(het)
    # ---- san tang 3: ho 50 m phia tay, vuon A, ho 22 m va vuon toa B
    q3=lambda V:PF([m3(*p) for p in V]); hoA=q3([(466,352),(495,352),(495,537),(428,537),(433,502),(433,480),(443,480),(443,452),(451,452),(451,429),(459,429),(459,382),(466,382)]); hoB=q3([(922,470),(1043,470),(1043,500),(922,500)])
    for h in(hoA,hoB): ho(M,h.buffer(-.3),ZD+.02,TR,NUOC)
    for x,y in((464,388),(462,436),(456,472),(446,496),(441,517)): p=F(m3(x,y)); S.khoi(Point(p).buffer(1.6),ZD,ZD+.6,TR,HANG); M.dat('dua',*p,ZD+.5,x,5)
    S.phang(q3([(496,350),(520,350),(520,440),(545,440),(545,500),(496,539)]).difference(U3),ZD+.03,GO)
    vA=q3([(630,430),(770,430),(770,537),(630,537)]).difference(U3); S.phang(vA,ZD+.02,DAX); S.khoi(q3([(645,440),(715,440),(715,470),(645,470)]).difference(U3),ZD,ZD+.4,TR,CO); tt=q3([(727,436),(750,436),(750,486),(727,486)]); S.phang(tt,ZD+.05,vl('sanTT','#7d8187')); S.vach(tt,ZD,ZD+3,LAN)
    rai_cay(M,vA.difference(tt.buffer(1.5)),64,rng,(2.6,5),ZD,ten=('cay','cay2','buiCay')); vB=q3([(925,426),(1043,426),(1043,466),(925,466)]).difference(U3); S.phang(vB,ZD+.02,DAX); rai_cay(M,vB,34,rng,(2.4,4.6),ZD,ten=('cay','buiCay'))
    for k in range(7): M.dat('du',*F(m3(502,365+k*23)),ZD,k,1,128); M.dat('du',*F(m3(930+k*17,504)),ZD,k,1,1 if k%2 else 128)
    # ---- san vuon mat dat theo mat bang tang 1
    lo=orient(Polygon([(x,W(y)) for x,y in((-600.5,-471),(-398,-515),(-380.5,-425.5),(-597,-380.5))]).buffer(-3).buffer(3)); S.phang(lo.difference(de.buffer(-.5)),.07,DA); q1=lambda V:PF([m1(*p) for p in V]); em=lambda P,r=1.6:P.buffer(-r).buffer(2*r).buffer(-r)
    duong=U([q1([(505,199),(1217,199),(1217,217),(498,217)]),q1([(640,100),(662,100),(662,200),(640,200)]),q1([(1078,100),(1102,100),(1102,200),(1078,200)]),q1([(657,217),(686,217),(686,395),(657,395)]),q1([(1067,217),(1096,217),(1096,395),(1067,395)])]).intersection(lo); S.phang(duong.difference(de),.1,NHUA)
    co_=[em(q1(V)) for V in([(528,165),(600,152),(632,138),(634,150),(620,178),(530,182)],[(680,140),(735,150),(720,172),(680,178)],[(745,165),(800,150),(812,178),(760,180)],[(880,152),(960,150),(1068,132),(1074,172),(960,172),(884,182)],[(1120,150),(1190,135),(1195,178),(1125,182)])]; S.phang(U(co_).intersection(lo),.13,CO)
    xe=LineString([F(m1(*p)) for p in((530,176),(600,170),(690,172),(740,168),(790,180),(845,188),(900,182),(970,170),(1070,176),(1130,174),(1190,150),(1210,120))]).buffer(1.1); S.phang(xe,.16,CAM)
    tr=q1([(818,208),(877,208),(877,393),(818,393)]); S.phang(tr,.12,DAX); 
    for V in([(838,235),(858,235),(858,250),(838,250)],[(836,320),(860,320),(860,345),(836,345)],[(830,373),(866,373),(866,384),(830,384)]): ho(M,q1(V),.12,TR,NUOC)
    for x in(833,865):
        for y in range(218,392,16): p=F(m1(x,y)); M.dat('cay2',*p,.1,y,rng.uniform(4.5,6))
    gt=F(m1(960,160)); [S.ong([(gt[0]+math.cos(g)*r*math.cos(t),gt[1]+math.sin(g)*r*math.cos(t),r+.3+r*math.sin(t)) for t in np.linspace(-1.2,math.pi+1.2,17)],.28,TR,6) for r in(2.6,)]   # cong mat trang
    dai=lo.difference(U([duong.buffer(.6),de.buffer(2.4),tr,xe.buffer(1)])); bac=dai.intersection(q1([(480,95),(1230,95),(1230,199),(480,199)])); rai_cay(M,bac.difference(U(co_).buffer(-2)),60,rng,(5,8)); rai_cay(M,bac,90,rng,(.8,1.5),ten=('buiCay',))
    for k in range(13): p=F(m1(530+k*52,rng.uniform(190,196))); S.khoi(Point(p).buffer(1.7).intersection(lo).difference(duong),.08,.6,HOA if k%2 else HANG,HOA if k%2 else HANG) if lo.contains(Point(p)) and not duong.buffer(1.8).contains(Point(p)) else None
    hang_cay(M,LineString(lo.buffer(-1.8).exterior.coords),8,rng,(6,8),tranh=U([duong.buffer(1),de.buffer(2)]))
    for k in range(50): p=F(m1(rng.uniform(690,1060),rng.uniform(120,195)) if k%2 else m1(rng.uniform(825,870),rng.uniform(210,390))); M.dat('nguoi',*p,.13,k,1,int(rng.integers(1,9)))
    for k in range(10): M.dat('xe',*F(m1(530+k*72,208+(k%2)*5)),.11,g+(math.pi if k%2 else 0),1,int(rng.integers(1,9)))
    M.PA,M.PB,M.lo=PA,PB,lo; return M
if __name__=='__main__': dung().xuat(sys.argv[1])
