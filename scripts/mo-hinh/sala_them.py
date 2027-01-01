"""Khu do thi Sala, phan bo sung 01/01/2027: truong Viet Uc (VAS) Sala, hai dai nha xay tho phia nam nha pho, khu the thao canh Thiso, san vuon nha cau lac bo, hai biet thu mai bang, vi tri moi cua cac day nha pho; va khoi don gian The Sun Avenue.
Tat ca so hoa tren anh ve tinh Esri z19 (anh ghep, 2 diem anh moi met EPSG:3857, goc tay bac X0,Y1). he (u,v): xoay 24,5 do quanh diem anh (1400,1400), u doc truc pho Sala.
VAS: mat dung theo anh chup cong trinh (8/2018) va phoi canh; 5 tang, cao khoang 19 m la uoc tinh. Dai xay tho: dung dung hien trang (Tu chon phuong an A 01/01/2027); 4 tang va tum la uoc tinh theo anh chup va bong do.
The Sun Avenue: khoi don gian (Tu yeu cau); so tang 28, 30, 30, 29, 28, 28, 28, 28; cao do 3,3 m moi tang la uoc tinh."""
from thu_thiem import *
X0,Y1=11880076,1207062
def mer(mx,my,z=0,t=(.02,.11)): return 480+(mx/111319.490793-NEO[1])*MLON+z*t[0],270+(math.degrees(2*math.atan(math.exp(my/6378137))-math.pi/2)-NEO[0])*MLAT+z*t[1]
def pz(x,y,z=0): return mer(X0+x/2,Y1-y/2,z)
_c,_s=math.cos(math.radians(24.5)),math.sin(math.radians(24.5))
def uv(u,v,z=0): return pz(1400+u*_c+v*_s,1400-u*_s+v*_c,z)
def dg_(V): q=Polygon(V).buffer(0); return orient(q if q.geom_type=='Polygon' else max(q.geoms,key=lambda t:t.area))
def bo_(M,T):
    vl=M.vl; T.setdefault('LAT',vl('latSang','#d3ccbe',4)); T.setdefault('TRANG',vl('thepTrang','#eceeee'))
def lon_(q): return orient(max(ds(q),key=lambda t:t.area))
# ---------------------------------------------------------------- nha pho: (u dau, u cuoi, v mat tien tai u dau, be sau, huong mat tien: -1 bac, 1 nam)
NPM=[(-218,-175,-64.5,32,-1),(-163,-40,-67.3,32,-1),(-252,-159,21.6,34,1),(-144,-38,15.4,33,1),(-263,-173,69.3,31.5,-1),(-148,-33,63.6,31.5,-1),(-268,-169,154,34.5,1),(-155,-31,147.3,33,1),
     (1,117.5,-76.2,32,-1),(131,261,-83.6,31,-1),(266,388,-91,32,-1),(1,120,7.9,34,1),(127,256,.9,33.5,1),(269,395,-8.3,33.5,1),(4.6,124,55,30.5,-1),(7,126,137.7,34,1),
     (443.5,553,-101,34.5,-1),(560,678,-107.5,33,-1),(691,797,-114,33,-1),(805,884,-120,30,-1)]
DOC=-.0512
def nha_pho_moi(z=14):
    """tra ve [(da giac chan nha, huong mat tien)]"""
    o=[]
    for a,b,v,s,h in NPM:
        f=lambda u,d:uv(u-DOC*(-h*d)*1.0,v+DOC*(u-a)-h*d,z); P=dg_([f(a,0),f(b,0),f(b,s),f(a,s)]); p,q=f(a,0),f(a,s); o.append((P,(p[0]-q[0],p[1]-q[1])))
    d1=dg_([uv(u,w,z) for u,w in((124+14,46.8),(243,41.4),(220,71.5),(138,77))]); o.append((d1,(uv(150,46)[0]-uv(150,70)[0],uv(150,46)[1]-uv(150,70)[1])))
    A=dg_([uv(u,w,z) for u,w in((132,131.3),(239,125.8),(226,91),(132,98))]); o.append((A,(uv(150,130)[0]-uv(150,100)[0],uv(150,130)[1]-uv(150,100)[1])))
    B=dg_([uv(u,w,z) for u,w in((241,124),(319,55),(297,30.5),(219,99.5))]); o.append((lon_(B.difference(A.buffer(.3))) if 0 else B,(uv(280,90)[0]-uv(258,65)[0],uv(280,90)[1]-uv(258,65)[1])))
    return o
# ---------------------------------------------------------------- truong Viet Uc
def g1(V,z=0): return dg_([pz(1780+x/4.5,1010+y/4.5,z) for x,y in V])
HV=(4.2,3.7)
def vas(M,T,S,rng):
    from metropole import mot,tam_
    bo_(M,T); vl=M.vl; TR=vl('trangVAS','#eceae6'); K=vl('kinhVAS','#46565f',8); DEN=vl('xamVAS','#3a4146'); MAU=[vl('vangVAS','#f2c81e'),vl('doVAS','#d8433a'),vl('lucVAS','#3fa45b'),vl('lamVAS','#3a8fc4')]; GA=vl('duongChay','#b65a3c'); SAN=vl('coNhanTao','#4c8a3c'); XB=vl('sanXanhVAS','#5f9fd0'); ZV=19
    ngoai_=g1([(185,850),(192,800),(210,740),(245,690),(290,645),(500,550),(700,450),(860,350),(910,325),(960,315),(1010,314),(1060,322),(1105,345),(1140,380),(1170,430),(1185,480),(1188,525),(1180,570),(1160,612),(1130,650),(1105,690),(1090,720),(1070,760),(1060,800),(1052,850),(1050,900),(1045,960),(1047,1010),(1060,1060),(1062,1110),(1055,1165),(1040,1210),(1015,1255),(980,1290),(930,1315),(880,1325),(825,1322),(770,1305),(690,1240),(620,1150),(520,1090),(420,1040),(330,1020),(280,995),(240,960),(205,920),(190,890)],ZV)
    r1=g1([(710,830),(780,790),(860,760),(985,735),(965,830),(945,920),(900,925),(790,885)],ZV); r2=g1([(530,970),(620,900),(700,955),(760,1000),(765,1030),(690,1075),(600,1020)],ZV); noi=g1([(985,700),(1135,640),(1100,960),(950,930),(968,830)],ZV)
    P=orient(ngoai_.difference(r1).difference(r2)); thap_=lon_(P.intersection(noi)); cao=lon_(P.difference(noi)) if len(ds(P.difference(noi)))==1 else P.difference(noi); w,H=HV; a=w/2
    def o_(ten,cs):      # cs: (x tam, z day, rong, cao, mau vien)
        L=mot(M,ten); tam_(L,w,0,H,TR)
        for x,z,b,h,m in cs:
            tam_(L,w,z,z+h,K,-.03,.85,x-b/2,x+b/2)
            if m is not None: L.hop(x-b/2+.09,-.1,z,.18,.28,h,MAU[m]); L.hop(x,-.1,z+h-.16,b,.28,.16,MAU[m])
    o_('vsA',[(0,.5,2.5,2.7,0)]); o_('vsB',[(-.8,1,1.2,1.4,1)]); o_('vsC',[(.3,.4,2.3,2.7,None)]); o_('vsD',[(.9,.9,1.3,1.5,2),]); o_('vsE',[(-.3,.5,2.4,2.6,3)]); o_('vsF',[(-1.1,1.1,1,1.3,None),(1,.9,1.1,1.3,0)]); o_('vsG',[])
    L=mot(M,'vsT'); tam_(L,w,0,4.2,K,1.3,.6); L.hop(-a,.5,0,.5,.5,4.2,TR)
    bo='ACBDAEFCGBEA'
    ch=lambda i,k,nk,f,nn,gd:'vs'+bo[(i*5+k*3+f*7)%12]
    for Q,n in((cao,4),(thap_,3)):
        for q in ds(Q): che=(thap_ if n==4 else cao).buffer(-.2); thap(M,q,0,1,4.2,lambda *_:'vsT',w,None,None,che); thap(M,q,4.2,n,H,ch,w,None,None,che if n==3 else None) if 1 else 0
    # tuong cua phan cao ho ra tren phan thap: da co vi khong che; mai vuon, lan can trang
    for Q,z in((cao,ZV),(thap_,ZV-H)):
        for q in ds(Q): S.phang(q,z,T['LAT']); S.phang(q,4.2,TR,.6); S.vach(q.buffer(.12),z-.1,z+1.1,TR); S.vach(q.buffer(-.2),z,z+1.1,TR,.8); S.phang(q.buffer(.12).difference(q.buffer(-.2)),z+1.1,TR); e=q.buffer(-.8); S.phang(e.difference(e.buffer(-4)),z+.12,T['CO']); rai_cay(M,e.difference(e.buffer(-4.2)),70 if z==ZV else 14,rng,(1.6,5),z,ten=('cay','buiCay','buiCay','dua'))
    f=lambda x,y,z:pz(1780+x/4.5,1010+y/4.5,z); m=.49/4.5
    def chop(x,y,r,z0,h,mat,n=26,tan=None):      # mai non
        c=f(x,y,z0); R=r*m; p=[(c[0]+R*math.cos(t),c[1]+R*math.sin(t)) for t in np.linspace(0,TAU,n+1)]
        S.vach(Point(c).buffer(R*.94),ZV,z0,K)
        for i in range(n): S.tu((*p[i],z0),(*p[i+1],z0),(*c,z0+h),(*c,z0+h),mat if i%2 or tan is None else tan)
    chop(855,1120,112,ZV+3.6,3.2,TR,32,vl('kinhMaiVAS','#8d979c',8)); chop(390,830,56,ZV+2.6,1.8,TR,24,vl('kinhMaiVAS')); [chop(x,y,42,ZV+3,1.4,TR) for x,y in((810,590),(530,740),(725,1035))]
    s=g1([(460,700),(840,510),(885,620),(560,800)],ZV+2); S.khoi(s.buffer(-.2),ZV,ZV+2.4,TR,TR); e=max(canh(s.minimum_rotated_rectangle),key=lambda t:t[2]); c=s.centroid
    for t in np.arange(-e[2]*.44,e[2]*.45,1.6): S.hop(c.x+math.cos(e[3])*t,c.y+math.sin(e[3])*t,ZV+2.4,.25,e[2]*.24,.35,DEN,e[3])
    # san the thao, duong chay, san xanh
    ov=g1([(1295,345),(1340,310),(1400,300),(1470,320),(1530,370),(1540,430),(1415,830),(1370,960),(1330,1010),(1260,1040),(1190,1040),(1130,1000),(1095,930),(1105,850),(1160,700)]); S.phang(ov.buffer(3.2),.12,GA); S.phang(ov,.15,SAN); sx=g1([(1160,748),(1400,835),(1345,985),(1100,890)]); S.phang(sx,.18,XB); [S.phang(g1(V),.2,GA) for V in([(1225,835),(1290,858),(1275,895),(1210,872)],)]
    for V in([(1350,330),(1510,430)],[(1235,575),(1470,660)],[(1170,735),(1400,820)]): S.phang(LineString([f(*p,0) for p in V]).buffer(.12),.19,T['TRANG'])
    for x,y in((1420,435),(1330,700)): p=f(x,y,0); S.phang(Point(p).buffer(3.1).difference(Point(p).buffer(2.9)),.19,T['TRANG'])
    # ho boi co mai che
    hb_=g1([(1425,65),(1615,-12),(1665,75),(1482,165)]); S.phang(g1([(1245,105),(1630,-45),(1720,85),(1345,275)]),.14,T['DA']); ho(M,hb_,.3,T['TRANG'],T['NUOC'])
    mc=[(1245,105),(1305,80),(1365,52),(1425,42),(1485,178),(1432,222),(1385,240),(1338,270)]
    for i in range(3): S.khoi(g1([mc[i],mc[i+1],mc[6-i],mc[7-i]],4),3.9,4.1,GA if i==1 else T['TRANG'],MAU[1] if i==1 else T['TRANG'])
    [S.hop(*f(x,y,4),0,.25,.25,3.9,DEN) for x,y in((1255,112),(1345,262),(1420,55),(1475,175),(1360,65),(1425,215))]
    bat=g1([(1040,1232),(1125,1300),(1090,1370),(1045,1398),(962,1330)],4); S.khoi(bat,3.9,4.05,vl('batXanh','#2f3f9a'),vl('batXanh')); [S.hop(*q,0,.2,.2,3.9,DEN) for q in list(bat.exterior.coords)[:5]]
    v=g1([(20,690),(160,640),(900,330),(1200,330),(1560,300),(1560,420),(1400,1000),(1180,1260),(1060,1470),(880,1330),(60,1160),(200,930)]); D=U([P.buffer(1),r1,r2,ov.buffer(4),hb_.buffer(4),bat]); rai_cay(M,v.difference(D),80,rng,(3,7),ten=('cay','cay2','buiCay')); rai_cay(M,r1.buffer(-2),8,rng,(4,8)); [M.dat('xe',*f(x,y,0),.2,.07,1,int(x)%16) for x,y in((600,1400),(690,1440),(750,1470),(800,1490))]
    return orient(ngoai_)
# ---------------------------------------------------------------- hai dai nha xay tho
DAI=[dict(v0=190,d=134,p=(-326,183),bac=[(-341,-277),(-262,-216),(-197,-150),(-132,-86),(-66,-20),(-1,44),(63.5,108.5),(129,174)],
      dong=[[(194,195),(239.5,191.6),(268,222),(242,245),(196,249.5)],[(196,260),(219,261),(221,270),(250,270),(252,308.6),(200,311)],[(261,255),(287,254),(312,281),(312,306),(261,307.5)]],de=[(186,190),(240,186),(272,215),(300,243),(330,285),(325,310),(186,317)]),
     dict(v0=373.5,d=128,p=(-323,254),bac=[(-338,-270),(-253,-207),(-187,-143),(-123,-77),(-57,-11),(7,53),(73,119),(138,184),(203,249)],
      dong=[[(265.7,378),(292,373.4),(317,374.5),(318,406),(290.7,408.6),(289.5,425.7),(265.7,427)],[(330.5,370),(357.7,367.7),(377,388),(377,411),(366.8,422),(330.5,424.5)],[(304,438),(317,425.7),(337,442.7),(325,460)],[(267,439),(294,438),(317,452),(326,463),(317,481),(301,488),(273.6,488)]],de=[(256,368),(262,366),(385,358),(395,385),(385,410),(340,460),(320,492),(256,492)])]
def xay_tho(M,T,S,rng):
    from metropole import mot,tam_
    bo_(M,T); vl=M.vl; BT=vl('beTong','#9a9184'); BT2=vl('beTong2','#857c70'); TOI=vl('longNha','#3b3733'); GA=vl('tuongGach','#9c6a50'); w,H,n=4.2,3.8,4; a=w/2; ZB=n*H; out=[]
    for t_,g_ in(('xtA',0),('xtB',1)):
        L=mot(M,t_); tam_(L,w,0,H,TOI,2.2,.75); L.hop(0,.15,H-.42,w,.9,.42,BT,day=True); L.hop(-a,.1,0,.42,.6,H,BT2)
        if g_: tam_(L,w,0,1.3,GA,.2,.9)
    L=mot(M,'xtC'); tam_(L,w,0,H,BT,0,.95); tam_(L,w,.9,2.7,TOI,-.03,.8,-.7,.7)
    for D in DAI:
        f=lambda p,q,z=ZB:uv(p+.0512*q,D['v0']+DOC*p+q,z); hcn=lambda p0,p1,q0,q1,z=ZB:dg_([f(p0,q0,z),f(p1,q0,z),f(p1,q1,z),f(p0,q1,z)])
        khe=[hcn(x0,x1,-4,20) for x0,x1 in D['bac']]+[hcn(x0,x1,69,86) for x0,x1 in D['bac']]; than=lon_(hcn(*D['p'],0,D['d']).difference(U(khe)))
        KH=[than]+[dg_([uv(*q,ZB) for q in V]) for V in D['dong']]; de=lon_(dg_([uv(*q,4) for q in D['de']]).difference(than.buffer(.2)))
        thap(M,de,0,1,H,lambda *_:'xtA',w,BT2,None,U(KH).buffer(-.3)); S.phang(de,H,BT2)
        for i_,P in enumerate(KH):
            thap(M,P,0,n,H,lambda i,k,nk,ff,nn,g:'xtC' if nk<=2 or (k+i)%7==3 else 'xtB' if (k*3+ff*5+i)%6==0 else 'xtA',w,None,None); S.phang(P,ZB,BT); S.vach(P.buffer(.1,join_style=2),ZB-.1,ZB+.9,BT); S.vach(P.buffer(-.15,join_style=2),ZB,ZB+.9,BT,.8); S.phang(P.buffer(.1,join_style=2).difference(P.buffer(-.15,join_style=2)),ZB+.9,BT2)
            if i_: q=lon_(P.buffer(-3.6,join_style=2)); S.vach(q,ZB,ZB+3.3,BT2); S.phang(q.buffer(.3,join_style=2),ZB+3.3,BT); S.vach(q.buffer(.3,join_style=2),ZB+3,ZB+3.3,BT)
        for k,(x0,x1) in enumerate(D['bac']):      # tum mai tren tung khoi, doi guong tung cap
            l=max(x0,D['p'][0]+5) if k==0 else x0
            for q0,q1 in((31,61),(93,117)):
                b=(l+1,l+32) if k%2 else (x1-32,x1-1); r=hcn(*b,q0,q1,ZB+3); S.vach(r,ZB,ZB+3.2,BT2); S.phang(r,ZB+3.2,BT); S.vach(r.buffer(.25,join_style=2),ZB+2.85,ZB+3.2,BT); S.phang(r.buffer(.25,join_style=2),ZB+2.85,BT,.6); c=r.centroid; S.hop(c.x+2,c.y-1,ZB+3.2,4.6,3,2,BT2,math.radians(27)); S.hop(c.x-4,c.y+2,ZB+3.2,3,.9,.5,T['TRANG'],math.radians(27))
        out+=KH+[de]; lo_=U(KH+[de]).convex_hull
        for p0,q in((-7,-1),(D['d']+9,1)): viahe(M,LineString([f(x,p0,0) for x in np.linspace(D['p'][0]+8,D['p'][1]+55,12)]),9,rng,lo_.buffer(1))
    return out
def them():
    """cum tt-vas: truong Viet Uc va hai dai xay tho"""
    K=[dg_([uv(D['p'][0],D['v0']+15),uv(D['p'][1]+120,D['v0']),uv(D['p'][1]+120,D['v0']+120),uv(D['p'][0],D['v0']+D['d'])]) for D in DAI]; M,T,S,rng=moi(*K,g1([(190,300),(1700,-40),(1060,1400)]),seed=71); v=vas(M,T,S,rng); x=xay_tho(M,T,S,rng); return M,dict(vas=v,xt=x)
# ---------------------------------------------------------------- khu the thao canh Thiso, san vuon nha cau lac bo, hai biet thu mai bang
def g3(V,z=0): return dg_([pz(180+x/4,1660+y/4,z) for x,y in V])
def g4(V,z=0): return dg_([pz(330+x/4.4,2020+y/4.4,z) for x,y in V])
def the_thao(M,T,S,rng):
    bo_(M,T); vl=M.vl; GA=vl('duongChay','#9a5340'); SAN=vl('sanCo','#6b8f45'); XT=vl('sanTennis','#7c93a8'); XT2=vl('sanTennis2','#a9bccb'); TR=T['TRANG']; COT=vl('cotSan','#4a5358')
    f=lambda x,y:pz(180+x/4,1660+y/4)
    fd=g3([(790,727),(850,740),(1250,1050),(1085,1295),(1010,1300),(600,1000),(612,950)]); S.phang(fd.buffer(3.4,join_style=2),.11,GA); S.phang(fd,.15,SAN); S.phang(lon_(LineString([f(570,545),(f(1375,1110))]).buffer(2.2,cap_style=2)),.12,GA)
    a,b=f(700,870),f(1130,1190); an=math.atan2(b[1]-a[1],b[0]-a[0]); L=math.dist(a,b); g_=lambda u,v:(a[0]+math.cos(an)*u-math.sin(an)*v,a[1]+math.sin(an)*u+math.cos(an)*v)
    for u in(0,L): S.ong([(*g_(u,-3.6),0),(*g_(u,-3.6),2.4),(*g_(u,3.6),2.4),(*g_(u,3.6),0)],.09,TR,5)
    c=g_(L/2,0); S.phang(Point(c).buffer(6).difference(Point(c).buffer(5.8)),.18,TR); S.phang(LineString([g_(L/2,-17),g_(L/2,17)]).buffer(.1),.18,TR)
    for V,m in(([(410,578),(480,625),(370,785),(297,740)],XT),([(530,665),(603,712),(487,868),(418,825)],XT2)):
        q=g3(V); S.phang(q.buffer(3,join_style=2),.11,vl('sanCo2','#7f9a6c')); S.phang(q,.15,m); S.phang(q.buffer(.05).difference(q.buffer(-.12)),.18,TR); E=sorted(canh(q),key=lambda t:-t[2])[:2]; p=[((e[0][0]+e[1][0])/2,(e[0][1]+e[1][1])/2) for e in E]; S.tu((*p[0],0),(*p[1],0),(*p[1],1),(*p[0],1),T['LAN']); S.tu((*p[1],0),(*p[0],0),(*p[0],1),(*p[1],1),T['LAN'])
        r=q.buffer(3,join_style=2)
        for A,B,d,t in canh(r): [S.hop(A[0]+math.cos(t)*s,A[1]+math.sin(t)*s,0,.1,.1,3,COT,t) for s in np.arange(0,d,4)]; S.hop((A[0]+B[0])/2,(A[1]+B[1])/2,2.9,d,.08,.08,COT,t); S.hop((A[0]+B[0])/2,(A[1]+B[1])/2,1.4,d,.06,.06,COT,t)
    deck=g3([(775,400),(870,420),(1090,560),(1290,730),(1345,770),(1355,890),(1250,960),(690,545),(705,490)]); S.phang(deck,.13,T['LAT'])
    for V in([(775,433),(840,480),(898,555),(880,610),(850,615),(710,525),(735,465)],[(965,562),(1298,795),(1228,897),(893,665)]): ho(M,g3(V),.25,TR,T['NUOC'])
    l=[[f(x+dx,y+dy) for x,y in((965,562),(1298,795))] for dx,dy in((-12,17),(-24,34),(-36,51),(-48,69),(-60,86))]; [S.phang(LineString(q).buffer(.09),.3,TR) for q in l]
    [M.dat('du',*f(x,y),.15,0,1,k%4) for k,(x,y) in enumerate(((1000,545),(1080,605),(1170,665),(1315,850),(905,470)))]; return U([fd.buffer(5),deck,g3([(410,560),(620,700),(490,890),(280,750)]).buffer(4)])
def vuon_clb(M,T,S,rng):
    bo_(M,T); vl=M.vl; GO=vl('goClb','#9a6f4c'); DD=vl('datDo','#b5714f'); TR=T['TRANG']; f=lambda x,y:pz(330+x/4.4,2020+y/4.4)
    deck=orient(g4([(820,1215),(950,1205),(990,1290),(1020,1400),(1050,1560),(1020,1640),(900,1665),(830,1600),(715,1480),(715,1330)]).buffer(-2).buffer(2)); S.phang(deck,.12,T['LAT']); S.phang(g4([(720,1350),(785,1360),(800,1450),(825,1545),(770,1560),(730,1470)]),.15,GO); [S.phang(g4(V).buffer(-.6).buffer(.6),.16,DD) for V in([(990,1370),(1020,1380),(1025,1470),(1000,1460)],[(895,1630),(1030,1580),(1040,1620),(960,1665),(900,1665)],[(585,1220),(640,1210),(655,1270),(620,1295)])]
    hb_=orient(g4([(900,1230),(945,1235),(900,1320),(880,1370),(915,1420),(965,1490),(975,1540),(930,1590),(870,1590),(815,1545),(793,1420),(780,1340),(820,1265)]).buffer(-1.5).buffer(1.5)); ho(M,hb_,.28,TR,T['NUOC'])
    for V in([(682,1358),(718,1358),(736,1452),(695,1462)],[(712,1512),(750,1498),(776,1574),(740,1574)]): q=g4(V,3); S.khoi(q,2.9,3.1,TR,TR); [S.hop(*p,0,.15,.15,2.9,GO) for p in list(q.exterior.coords)[:4]]
    q=g4([(730,760),(800,742),(840,830),(778,858)],3.4); S.khoi(q,3.3,3.45,vl('batXanh','#33489c'),vl('batXanh')); [S.hop(*p,0,.15,.15,3.3,TR) for p in list(q.exterior.coords)[:4]]
    S.phang(g4([(540,540),(620,560),(760,680),(800,780),(810,980),(650,1030),(690,1120),(710,1330),(650,1340),(640,1200),(620,1040),(700,900),(600,640)]),.11,T['LAT'])
    sb_=g4([(1055,420),(1240,357),(1385,650),(1235,780),(1150,640)]); S.phang(sb_,.13,vl('sanCo','#6b8f45')); [M.dat('dua',*f(x,y),.1,k,6+k%3) for k,(x,y) in enumerate(((915,1290),(930,1260),(900,1330),(905,1480),(915,1530),(990,1270),(1010,1340)))]
    rai_cay(M,g4([(960,1230),(1040,1300),(1180,1460),(1060,1560),(1010,1400)]),16,rng,(3,6.5)); rai_cay(M,g4([(960,440),(1060,420),(1230,800),(1400,660),(1400,1000),(1000,760)]).difference(sb_.buffer(1)),26,rng,(4,8)); return U([deck,sb_])
def biet_thu_bang(M,T,S,rng):
    bo_(M,T); vl=M.vl; TU=vl('tuongBT','#e7dcc6'); TR=vl('trang','#ece6d8'); K=vl('kinhNP','#4b5c66',8)
    for V in([(121,1927),(148,1944),(130,1978),(103,1960)],[(718,2817),(747,2796),(758,2822),(727,2843)]):
        P=dg_([pz(*q,7) for q in V]); S.khoi(P,0,6.9,TU,T['LAT'])
        for A,B,d,t in canh(P):
            n=max(2,round(d/3.4)); nx,ny=math.sin(t)*.05,-math.cos(t)*.05
            for k in range(n):
                for z in(.6,4): s=(k+.5)*d/n; p,q=[(A[0]+math.cos(t)*(s+u)+nx,A[1]+math.sin(t)*(s+u)+ny) for u in(-1,1)]; S.tu((*p,z),(*q,z),(*q,z+2.1),(*p,z+2.1),K)
        for z in(3.3,6.8): r=P.buffer(.5,join_style=2); S.vach(r,z,z+.35,TR); S.phang(r,z+.35,TR if z<5 else T['LAT']); S.phang(r,z,TR,.6)
        S.vach(P.buffer(.3,join_style=2),7.15,8.1,T['LAN']); q=lon_(P.buffer(-3.2,join_style=2)); S.khoi(q,7.15,10.1,TU,TR); rai_cay(M,P.buffer(9).difference(P.buffer(2)),7,rng,(2.5,5),ten=('cay','buiCay'))
# ---------------------------------------------------------------- The Sun Avenue
BSU=(11882850,1208050)
def sa_(x,y,z=0): return mer(BSU[0]+(x/2+30)*600/980,BSU[1]-(y/2+294)*600/980,z,(.01,.13))      # diem anh tren ban phong 2x (goc 40,300; le 10,6)
THSA=[((190,770),(65,715),(240,635),28),((425,668),(300,615),(475,533),30),((665,583),(540,528),(718,448),30),((915,513),(790,458),(967,380),29),((1160,432),(1030,385),(1208,297),28),((1370,350),(1280,300),(1413,248),28),((1570,290),(1477,242),(1605,175),28),((1765,240),(1675,203),(1800,150),28)]
def sun_ave():
    """tam thap khoi don gian: chu V (T1 den T7), chu nhat (T8); de 4 tang, dai cam o goc"""
    o=[]
    for i,(C,A,B,n) in enumerate(THSA):
        h=5+3*4.2+(n-4)*3.3; C,A,B=[np.array(sa_(*q,h)) for q in(C,A,B)]; a,b=A-C,B-C; k=.47 if i<5 else .55
        V=[C,C+a,C+a+b*k,C+a*k+b*k,C+a*k+b,C+b] if i<7 else [C,C+a,C+a+b,C+b]; o.append((dg_([tuple(q) for q in V]),h,n,C,a,b))
    M,T,S,rng=moi(*[q[0] for q in o],seed=81); bo_(M,T); vl=M.vl; K=vl('kinhSA','#6d7f8c',8); TR=vl('trangSA','#d9d8d4'); CAM=vl('camSA','#d98a3c'); DE=vl('deSA','#a89a8d'); w=7; L=M.p('saT'); a=w/2; H=3.3
    L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),K,.95); L.tu((-a,-.08,H-1.3),(a,-.08,H-1.3),(a,-.08,H),(-a,-.08,H),TR); L.tu((-a,-.1,0),(-a+1.6,-.1,0),(-a+1.6,-.1,H),(-a,-.1,H),TR)
    for i,(P,h,n,C,u,v) in enumerate(o):
        zd=17.6; thap(M,P,zd,n-4,H,lambda *_:'saT',w,T['MAI'],TR); S.khoi(orient(P.buffer(.8,join_style=2)),0,zd,DE,DE); S.vach(P.buffer(.9,join_style=2),zd-1,zd+.6,TR); cq=dg_([tuple(C+u*.04+v*.04),tuple(C+u*.04+v*.44),tuple(C+u*.44+v*.44),tuple(C+u*.44+v*.04)]); S.khoi(orient(cq),h,h+4,DE,T['MAI'])
        # dai cam cao suot o dau hai canh
        for p,q in((C+u,C+u+v*(.47 if i<5 else .55 if i<7 else 1)),(C+v+u*(.47 if i<5 else .55 if i<7 else 1),C+v)):
            d=(q-p); ln=np.hypot(*d); an=math.atan2(d[1],d[0]); m=p+d*.5; S.hop(m[0],m[1],zd,ln*.3,.7,h-zd,CAM,an)
    de=[]
    for (P,*_),(Q,*_) in zip(o,o[1:]):      # khoi de thuong mai noi hai thap
        c=LineString([P.centroid,Q.centroid]).buffer(11,cap_style=2).difference(U([P,Q]).buffer(1)); [(S.khoi(q,0,9,DE,T['LAT']),de.append(q)) for q in ds(c)]
    for V in([(640,325),(760,265),(775,295),(705,350),(680,365)],[(1205,330),(1225,310),(1318,325),(1200,365)],[(1590,245),(1615,205),(1700,200),(1690,225)]): q=dg_([sa_(*p,9) for p in V]); k=lon_(q.buffer(3,join_style=2).difference(U([t[0] for t in o]).buffer(.9))); S.khoi(k,0,9.05,DE,T['LAT']); ho(M,lon_(q.intersection(k.buffer(-.5))),9.1,TR,T['NUOC'])
    rai_cay(M,U([q[0] for q in o]).convex_hull.buffer(8).difference(U([q[0] for q in o]+de).buffer(3)),40,rng,(4,7)); return M,dict(t=[(q[0],q[1],q[2]) for q in o],de=de)
