"""Orchard Hill I, II (Sycamore): duong bao, cua so, ban cong doc tu mat bang tang dien hinh (orchard-hill.json, ty le khoa theo dien tich can);
dat hai thap theo mat bang tien ich tang 1, 4, 5, 13, 24; mau theo phoi canh. Cach dung: python3 orchard_hill.py tep.bin"""
from banve import *
import sys,os,json
TAM=(-647.4,1893.2); G=52.9; Z5=17.0; H=3.3
Z=lambda f:Z5+H*(f-5)+(.9 if f>13 else 0); ZT=Z(25)+.3
s1=lambda x,y:((x-904)*.11185,(y-333)*.11185)       # tong mat bang tang 1
hill=lambda k:(lambda x,y:(-90.4+(x*.3-196)*.0797,21.6+(y*.3-857)*.0797)) if k=='h1' else (lambda x,y:(12.3+(x*.3-168)*.0704,-24.3+(y*.3-333)*.0704))
def dung():
    M=MoHinh((-647,W(1893))); caycoi(M); vl=M.vl; S=M.p('than'); rng=np.random.default_rng(12); B=BanVe(M,TAM,G); F,PF,g=B.F,B.P,B.g; U=ops.unary_union
    KEM=vl('kem','#e6dfd1'); XAM=vl('xam','#77726e'); NAU=vl('nau','#4d4038'); DEN=vl('nauDen','#2a2421'); XANH=vl('xanh','#7da52b'); LAMD=vl('lamDe','#6a5546'); KINH=vl('kinh','#43525d',8); KHUNG=vl('khung','#4a4a4b'); LAN=vl('lanCan','#6b5a4e'); LAM=vl('lam','#3f3a37'); SAN=vl('san','#cfc7ba'); MAI=vl('sanMai','#9d968c'); KA=vl('kinhAm','#c2a878',8); SHOP=vl('shop','#ffffff',5); HANG=vl('hang','#56772e',6); CO=vl('co','#5f8a3c',6); NUOC=vl('nuoc','#2590bb',3); NUOC2=vl('nuocNhat','#5fb9d6',3); DA=vl('da','#cbc3b8',4); DAN=vl('daNau','#8f7a68',4); DO=vl('doGach','#93452c'); NHUA=vl('nhua','#6d6c69',4); GO=vl('go','#6e4c38',7); KC=vl('kinhCa','#9fb3b5',1)
    mo_cua(M,'cs',.55,2.75,KINH,KHUNG); mo_cua(M,'csNho',1.35,2.2,KINH,KHUNG,False); mo_ban(M,'ban',H,KINH,NAU,SAN,LAN,LAM); mo_ban(M,'banX',H,KINH,XAM,XANH,LAN,LAM); M.p('banX').hop(0,-.96,-.5,1.02,.1,.62,XANH,day=True)      # nep xanh day duoi ban cong cum giua
    J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'orchard-hill.json'))); thp={}
    for k in('h1','h2'):
        r=J[k]; h=hill(k); L=[h(x+r['x0'],y+r['y0']) for x,y in r['v']]; V=[F(p) for p in L]; n=len(V); P=orient(Polygon(V).buffer(0)); KK=.0797*.3 if k=='h1' else .0704*.3; print(k,'dien tich tang',round(P.area),[round(q,1) for q in np.ptp(np.array(L),0)])
        def tren(i,a,b):
            A,b_=np.array(V[i]),np.array(V[(i+1)%n]); d=np.hypot(*(b_-A)); t=(b_-A)/d; p,q=A+t*a*KK,A+t*b*KK; an=math.atan2(t[1],t[0]); m=(p+q)/2
            if P.contains(Point(m[0]+math.sin(an)*.3,m[1]-math.cos(an)*.3)): an+=math.pi
            return m,abs(b-a)*KK,an
        if k=='h1': kh=PF([h(x/.3,y/.3) for x,y in((348,722),(1160,722),(1160,870),(348,870))]).intersection(P); nho={13:kh}
        else: kh=PF([h(x/.3,y/.3) for x,y in((925,770),(1262,683),(1300,1000),(980,1040))]).intersection(P); nho={24:kh}
        ho_=[]; bn=[]
        for i,a,b,d in r['ban']:
            m,w,an=tren(i,a,b); d*=KK; nx,ny=math.sin(an),-math.cos(an); tx,ty=math.cos(an),math.sin(an); at=lambda t,o:(m[0]+tx*t+nx*o,m[1]+ty*t+ny*o); w2=w/2-.12; ho_.append(Polygon([at(-w2,.6),at(w2,.6),at(w2,-d),at(-w2,-d)])); bn.append((at(0,-d),w2*2,d,an,m,w))
        T=P.difference(U(ho_).buffer(.02)); T=orient(max(getattr(T,'geoms',[T]),key=lambda q:q.area))
        cu=[tren(*c) for c in r['cua']]; ngoai=lambda f,m:f in nho and nho[f].buffer(.7).contains(Point(m))
        # phoi canh: dau hoi kem sang; mat dai xam dam o 16 m hai dau, giua xen mang kem
        Lx=[p[0] for p in L]; xa,xb=min(Lx),max(Lx)
        def tuong(m,a,d):
            if abs(math.cos(a-g))<.5: return KEM if d>2.2 else XAM
            u=B.nguoc(m)[0]; return XAM if min(u-xa,xb-u)<16 or d<1.4 else KEM
        # tuong theo doan tang
        doan=[(Z5,Z(13),T),(Z(13),Z(14),T.difference(kh)),(Z(14),ZT,T)] if k=='h1' else [(Z5,Z(24),T),(Z(24),ZT,T.difference(kh))]
        for za,zb,Q in doan:
            for q in(getattr(Q,'geoms',None) or [Q]):
                if q.area<4: continue
                for A,b,d,a in canh(orient(q),.02):
                    m=((A[0]+b[0])/2,(A[1]+b[1])/2); nx,ny=math.sin(a),-math.cos(a); khe=P.contains(Point(m[0]+nx*3.6,m[1]+ny*3.6)) or P.contains(Point(m[0]+nx*1.8,m[1]+ny*1.8)); S.tu((*A,za),(*b,za),(*b,zb),(*A,zb),NAU if khe else tuong(m,a,d),.86 if khe else 1)
        for f in range(5,25):
            for m,w,an in cu:
                if ngoai(f,m): continue
                M.dat('csNho' if w<1.05 else 'cs',*m,Z(f),an,(min(w,3.4),1,1.22 if f==13 else 1))
            for p,w,d,an,m,w0 in bn:
                if not ngoai(f,m): M.dat('banX' if w0>5.4 else 'ban',*p,Z(f),an,(w,d,1))
        # vach dung nau den hai ben ban cong, chay vuot mai; dai ngang mai tren cum ban cong rong
        for j,(p,w,d,an,m,w0) in enumerate(bn):
            tx,ty=math.cos(an),math.sin(an); nx,ny=ty,-tx
            for s in(-1,1):
                cao=ZT+(4.6 if (j+(s>0))%2 else 2.4); q=(m[0]+tx*(w0/2+.05)*s+nx*.05,m[1]+ty*(w0/2+.05)*s+ny*.05); zz=[(Z5,cao)]
                if k=='h1' and ngoai(13,m): zz=[(Z5,Z(13)),(Z(14)-.3,cao)]
                if k=='h2' and ngoai(24,m): zz=[(Z5,Z(24)+1.2)]
                for z0,z1 in zz: S.hop(*q,z0,.5,1.5,z1-z0,DEN if (j+(s>0))%2 else NAU,an)
            if w0>5.4 and not(k=='h2' and ngoai(24,m)): S.hop(m[0]-nx*1.2,m[1]-ny*1.2,ZT+1.7,w0+.6,3.2,.35,DEN,an,day=True); [S.hop(m[0]+tx*t-nx*.2,m[1]+ty*t-ny*.2,Z5,.14,.3,ZT-Z5,NAU,an) for t in(-w0*.16,-w0*.08)]
        for f in range(6,25,1):        # net ngang mong moi tang tren mang tuong lon
            if f%4==1: S.vach(P.buffer(.05,join_style=2).difference(nho.get(f,Polygon()).buffer(1)),Z(f)-.06,Z(f)+.06,XAM)
        # mai
        M1=P if k=='h1' else P.difference(kh); S.phang(M1,ZT-.02,MAI)
        for q in(getattr(M1,'geoms',None) or [M1]): S.vach(q,ZT,ZT+1.3,KEM); S.phang(q.difference(q.buffer(-.25)),ZT+1.3,SAN); S.vach(orient(Polygon(q.buffer(-.25).exterior.coords[::-1])) if q.buffer(-.25).geom_type=='Polygon' else q,ZT,ZT+1.3,SAN,.7)
        for x0,y0,x1,y1 in(((455,575,490,705),(1012,575,1048,705),(725,728,770,835),(395,590,425,700),(1078,590,1110,700)) if k=='h1' else ((500,508,622,645),(912,508,1130,560))): S.khoi(PF([h(x/.3,y/.3) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]),ZT,ZT+3.6,NAU,MAI)
        # san troi
        f0=13 if k=='h1' else 24; z=Z(f0); S.phang(kh,z+.03,DAN); C=kh.buffer(-.5); C=max(getattr(C,'geoms',[C]),key=lambda q:q.area); S.vach(kh.buffer(-.15),z,z+1.15,KC); rai_cay(M,C,34 if k=='h2' else 26,rng,(1.8,3.0) if k=='h1' else (2.5,5),z,ten=('cay','buiCay','dua')); hg=C.difference(C.buffer(-1.6)); S.khoi(hg,z,z+.6,SAN,HANG)
        if k=='h1':
            S.phang(kh,Z(14)-.02,GO,.75); xs=np.linspace(-62,-31,9)
            for x in xs: [S.hop(*F((x,y)),z,.7,.7,Z(14)-z,NAU,g) for y in(12.5,20.2)]
        thp[k]=(P,T)
    # ---- khoi de bon tang
    Q1=lambda V:PF([s1(*p) for p in V]); D1=U([Q1([(168,113),(886,113),(886,527),(97,527),(97,300),(160,288)]),thp['h1'][0].buffer(.2)]).buffer(1.2,join_style=2).buffer(-1.2,join_style=2); D2=U([Q1([(1013,113),(1692,113),(1700,292),(1726,502),(1536,535),(1520,527),(1013,527)]),thp['h2'][0].buffer(.2)]).buffer(1.5,join_style=2).buffer(-1.5,join_style=2)
    don_=[Q1([(326,100),(612,100),(612,192),(326,192)]),Q1([(1270,100),(1484,100),(1484,150),(1270,150)])]
    for D,dn,k in((D1,don_[0],'h1'),(D2,don_[1],'h2')):
        S.phang(D,Z5-.03,DA); thap_=D.difference(dn); S.phang(D,5.4,GO,.7)
        for q in(getattr(thap_,'geoms',None) or [thap_]):
            for A,b,d,a in canh(orient(q),2):
                S.tu((*A,0),(*b,0),(*b,5.4),(*A,5.4),NAU,.8); m=max(1,round(d/6)); w=d/m; at=lambda t,o=.08:(A[0]+math.cos(a)*t+math.sin(a)*o,A[1]+math.sin(a)*t-math.cos(a)*o)
                for j in range(m): u0,v0,u1,v1=shop(int(rng.integers(0,8))); S.tu((*at(j*w+.5),.25),(*at((j+1)*w-.5),.25),(*at((j+1)*w-.5),4.2),(*at(j*w+.5),4.2),SHOP,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]); S.hop(*at(j*w,.1),0,.7,.5,5.2,DEN,a)
        for A,b,d,a in canh(orient(D),1.2):
            S.tu((*A,5.4),(*b,5.4),(*b,Z5),(*A,Z5),NAU); at=lambda t,o=.08:(A[0]+math.cos(a)*t+math.sin(a)*o,A[1]+math.sin(a)*t-math.cos(a)*o); m=max(1,round(d/4.2)); w=d/m
            for j in range(m):
                if (j*7+int(d))%5<2:
                    for t in np.arange(j*w+.2,(j+1)*w-.1,.42): S.hop(*at(t,.14),5.9,.16,.24,Z5-6.4,LAMD,a)
                else:
                    for zz in(6.1,9.8,13.4): p0,p1=at(j*w+.4),at((j+1)*w-.4); S.tu((*p0,zz),(*p1,zz),(*p1,zz+2.7),(*p0,zz+2.7),KA if (j+int(zz))%3==0 else KINH); S.hop(*at((j+.5)*w,.35),zz-.35,w-.8,.6,.55,HANG if (j+int(zz))%2 else SAN,a)
            for zz in(5.35,Z5-.35): S.hop(*at(d/2,.2),zz,d+.6,.8,.35,DEN,a,day=True)
        S.vach(D.buffer(.3,join_style=2),Z5,Z5+1.15,KC); e=dn.intersection(D); [S.ong([(p.x,p.y,0),(p.x,p.y,5.4)],.45,NAU,10) for p in[LineString(e.buffer(-1.2).exterior.coords).interpolate(t,normalized=True) for t in np.linspace(0,1,9)[:-1]]]
        c=F(s1(470,118) if k=='h1' else s1(1377,118)); S.hop(*c,4.9,26 if k=='h1' else 21,9,.5,DO,g,day=True); S.hop(*c,5.4,26.4 if k=='h1' else 21.4,9.4,.18,DEN,g)
    # ---- san tang 5
    q1=lambda x,y:(-90.4+(x-86)*.1515,21.6+(y-413)*.1515); q2=lambda x,y:(12.3+(x-806)*.1468,-24.3+(y-88)*.1468); A1=lambda V:PF([q1(*p) for p in V]); A2=lambda V:PF([q2(*p) for p in V]); em=lambda P,r=.9:P.buffer(-r).buffer(2*r).buffer(-r)
    v1=D1.buffer(-1).difference(thp['h1'][0].buffer(.3)); v2=D2.buffer(-1).difference(thp['h2'][0].buffer(.3)); p1=A1([(228,106),(556,106),(552,178),(520,178),(452,168),(400,196),(355,182),(312,190),(290,152),(234,150)]).intersection(v1); p2=A2([(816,318),(870,322),(905,312),(960,328),(1005,342),(1060,322),(1100,340),(1150,348),(1156,404),(816,404)]).intersection(v2)
    for P_,r in((p1,'1'),(p2,'2')): ho(M,P_,Z5+.02,DA,NUOC); S.phang(P_.buffer(-1.6).intersection(A1([(290,150),(520,150),(520,200),(290,200)]) if r=='1' else A2([(900,300),(1160,300),(1160,358),(900,358)])),Z5+.24,NUOC2)
    for V,A in(([(466,190),(488,176),(512,190),(514,212),(486,222),(466,208)],A1),([(970,290),(985,270),(1015,270),(1032,290),(1020,318),(985,320)],A2)): ho(M,em(A(V)).intersection(v1 if A is A1 else v2),Z5+.02,DA,NUOC2)
    S.phang(A1([(168,108),(226,108),(226,170),(168,170)]).intersection(v1),Z5+.02,GO); S.phang(em(A2([(1070,296),(1110,284),(1150,300),(1140,324),(1085,326)])).intersection(v2),Z5+.03,DAN)
    X1=U([em(A1(V)) for V in([(230,185),(300,178),(390,205),(330,225),(240,225)],[(330,228),(400,212),(500,222),(510,240),(340,244)],[(440,180),(465,176),(460,215),(445,212)],[(228,236),(510,240),(510,252),(228,252)])]).intersection(v1).difference(p1.buffer(1)); X2=U([em(A2(V)) for V in([(808,252),(960,252),(950,275),(870,282),(820,300),(808,320)],[(870,300),(955,290),(950,318),(880,318)],[(1030,250),(1160,252),(1160,275),(1060,285)],[(1160,320),(1180,320),(1180,405),(1160,405)],[(806,300),(822,310),(815,345),(806,345)])]).intersection(v2).difference(p2.buffer(1))
    for X in(X1,X2): S.khoi(X,Z5,Z5+.4,SAN,CO); rai_cay(M,X,46,rng,(2.6,5.5),Z5+.3,ten=('cay','cay2','buiCay','dua'))
    for j in range(8): M.dat('du',*F(q1(330+j*22,206)),Z5,j,1,128); M.dat('du',*F(q2(1060+j*12,340)),Z5,j,1,128) if j<5 else None
    # ---- san dat theo tong mat bang tang 1
    lo=Q1([(10,12),(1798,12),(1798,655),(10,655)]).buffer(-5).buffer(5); de=U([D1,D2]); S.phang(lo.difference(de.buffer(-2)),.08,DA); em2=lambda V,r=1.2:em(Q1(V),r)
    dx=U([Q1(V) for V in([(385,10),(780,10),(720,56),(720,110),(612,113),(612,192),(326,192),(326,113),(180,110),(180,58),(385,58)],[(10,200),(60,200),(60,70),(170,70),(165,285),(70,298),(50,242),(10,242)],[(1290,10),(1700,10),(1690,56),(1745,90),(1745,330),(1700,345),(1692,113),(1484,113),(1484,150),(1270,150),(1270,113),(1115,110),(1115,58),(1290,58)],[(1655,385),(1700,345),(1800,330),(1800,388),(1700,440),(1655,450)])]).intersection(lo).difference(U([D1.difference(don_[0]),D2.difference(don_[1])])); S.phang(dx,.12,NHUA)
    ch=Q1([(890,56),(1008,56),(1008,600),(890,600)]); S.phang(ch,.12,vl('daChinh','#d8d0c4',4)); [S.khoi(em2(V,.6),.1,.45,GO) for V in([(916,440),(965,428),(972,500),(945,515),(916,505)],[(915,240),(948,250),(948,330),(915,330)],[(950,170),(995,165),(990,225),(955,225)],[(845,80),(905,85),(905,112),(860,115)])]
    x=[[(50,585),(1735,585),(1735,560),(50,560)],[(44,330),(78,330),(78,560),(44,560)],[(1700,430),(1748,430),(1748,560),(1700,560)],[(180,50),(385,50),(385,64),(180,64)],[(1110,50),(1290,50),(1290,64),(1110,64)],[(1500,50),(1700,50),(1700,64),(1500,64)],[(780,60),(880,60),(880,110),(780,120)],[(1005,70),(1112,60),(1112,110),(1030,112)],[(1742,90),(1760,90),(1760,330),(1742,330)]]
    X=U([Q1(V) for V in x]).intersection(lo).difference(U([dx.buffer(.5),de.buffer(1)])); X=X.difference(U([Q1([(a,555),(a+62,555),(a+62,572),(a,572)]) for a in range(130,1700,165)])); S.khoi(X,.08,.4,DAN,CO); rai_cay(M,X,70,rng,(4.5,8),.3); rai_cay(M,X,110,rng,(.7,1.4),.3,ten=('buiCay',)); hang_cay(M,LineString([F(s1(60,612)),F(s1(1740,612))]),9,rng,(6.5,8.5),.1)
    for a in range(130,1700,165): S.khoi(Q1([(a,556),(a+60,556),(a+60,571),(a,571)]),.08,.35,GO); M.dat('du',*F(s1(a+18,563)),.3,a,1,128); M.dat('du',*F(s1(a+44,563)),.3,a,1,1)
    S.vach(LineString([F(s1(x,y)) for x,y in((182,68),(330,68))]).buffer(.12),.1,2.2,DO); S.vach(LineString([F(s1(x,y)) for x,y in((1500,68),(1690,68),(1738,95),(1738,320))]).buffer(.12),.1,2.2,DO)
    for j in range(46): M.dat('nguoi',*F(s1(rng.uniform(80,1720),rng.uniform(538,552)) if j%3 else s1(rng.uniform(900,1000),rng.uniform(70,560))),.13,j,1,int(rng.integers(1,9)))
    for x,y,a in((430,85,0),(560,95,0),(110,150,1.57),(1350,85,0),(1560,85,0),(1718,200,1.57)): M.dat('xe',*F(s1(x,y)),.13,g+a,1,int(rng.integers(1,9)))
    M.D1,M.D2,M.thp,M.lo=D1,D2,thp,lo; return M
if __name__=='__main__': dung().xuat(sys.argv[1])
