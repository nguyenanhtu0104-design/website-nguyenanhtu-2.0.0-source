"""Vinhomes Central Park, dung 31/12/2026. Hai cum: l81 (Landmark 81, dung tung ong) va vcp (17 toa, biet thu, cong vien; dung nhe theo yeu cau cua Tu).
Landmark 81: luoi 6 x 6 ong, moi ong 9 m. Ong nao dung o tang nao doc tu mat bang tung tang (tang 6 den 43); tu tang 44 tro len doc tu anh chup hai phia va mai tren anh ve tinh.
Ten cot a-f: trai sang phai ban ve (tay nam sang dong bac); hang 1-6: tren xuong duoi (tay bac sang dong nam). Ban ve xoay 35 do.
Mai tren anh Esri z19 o khu nay lech khoi chan: 0,012 m ve tay, 0,145 m ve nam moi met cao.
Cach dung: python3 central_park.py l81|vcp|khoi [thu muc ra]"""
from old_money import *
C0=(573.5,2482.0); AZ=rad(35)
U_=np.array([math.cos(AZ),math.sin(AZ)]); V_=np.array([-math.sin(AZ),math.cos(AZ)])
w2=lambda u,v:tuple(np.array(C0)+U_*u+V_*v)
def ztang(f):
    """cao do san tang: tang 6 o 33 m, tang o 3,9 m, tang ky thuat 21 cao 8 m, tang 47 o 201 m"""
    return 33+3.9*(f-6) if f<=21 else 99.5+3.9*(f-22) if f<=46 else 201
Z6,ZC=33,395.2
DINH={'a1':33,'a6':33,'b6':33,'f1':ztang(11),'f6':ztang(15),'e1':ztang(18),'a5':ztang(22),'f2':ztang(22),'b1':ztang(27),'e2':ztang(31),'b5':ztang(42),'e6':ztang(42),
 'a2':201,'a3':201,'a4':201,'c1':201,'d1':201,'c6':201,'d6':201,'f5':240,'b2':240,'e5':286,'c5':286,'f3':293,'f4':293,'c2':293,'d2':293,'b3':340,'b4':340,'d5':376,'c3':ZC,'d3':ZC,'e3':ZC,'c4':ZC,'d4':ZC,'e4':ZC}
assert len(DINH)==36
def uv(o): return -22.5+9*'abcdef'.index(o[0]),22.5-9*(int(o[1])-1)
def ong_(o,l=0,b=1.35):
    """mat cat mot ong: hinh vuong 9 m vat goc, tao khe dung giua cac ong"""
    u,v=uv(o); a=4.5-l; return Polygon([w2(u+x,v+y) for x,y in((-a+b,-a),(a-b,-a),(a,-a+b),(a,a-b),(a-b,a),(-a+b,a),(-a,a-b),(-a,-a+b))])
KYT=((91.5,99.5),(193.5,201),(279,286),(361,368))      # tang ky thuat, lam dung toi mau
DE=[(505,2466),(534,2481),(548,2500),(556,2512),(585,2519),(606,2497),(617,2485),(612,2463),(623,2443),(600,2416),(575,2410),(545,2420),(525,2441)]
def l81():
    M,T,S,rng=mo((573,2470),.03); rng=rngs(81); vl=M.vl; K=vl('kinhL81','#3f6f86',8); K2=vl('kinhL81b','#35596c',8); NEP=vl('nepL81','#a9bcc6'); TOI=vl('toiL81','#1f2d36'); TR=T['TRANG']; AM=vl('kinhAm','#c9a36a',8); DA=vl('daL81','#cfc9bd'); w=1.6
    def o(ten,H,k,san,day=.16):
        L=M.p(ten); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),k,.95); L.tu((-a,-.05,H-day*2.4),(a,-.05,H-day*2.4),(a,-.05,H),(-a,-.05,H),san,.8); L.hop(-a,-.16,0,.11,.3,H,NEP)
    o('lA',7.8,K,NEP); o('lB',7.8,K2,NEP); o('lT',1,TOI,TOI,.02); o('lK',7.8,vl('kinhKhe','#24404f',8),NEP); 
    cao=sorted({0,*DINH.values(),*[z for q in KYT for z in q]})
    for z0,z1 in zip(cao,cao[1:]):
        P=U([ong_(k).buffer(.02) for k,t in DINH.items() if t>=z1]); P=orient(P) if P.geom_type=='Polygon' else P; ky=any(a<=z0 and z1<=b for a,b in KYT)
        n=max(1,round((z1-z0)/7.8)); h=(z1-z0)/n
        for g in ds(P):
            g=orient(Polygon(g.exterior))       # bo khe kin ben trong
            for i,(A,B,d,a) in enumerate(canh(g,.5)):
                nk=max(1,round(d/w))
                for j in range(nk):
                    t=(j+.5)/nk
                    for f in range(n): M.dat('lT' if ky else 'lK' if d<2.2 else 'lA' if (i+j//2)%5 else 'lB',A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,z0+f*h,a,(d/nk/w,1,h/(1 if ky else 7.8)))
    for k,t in DINH.items():         # mai tung ong: lan can kinh, san, cay hoac ho boi
        q=ong_(k,.02); S.phang(q,t+.05,T['DA']); S.vach(q,t,t+1.5,T['LAN']); S.vach(q.buffer(-.3),t,t+.5,NEP)
        if t<ZC and t!=201: S.khoi(ong_(k,1.5),t,t+.5,T['CO'],T['CO']); [M.dat('buiCay',*w2(uv(k)[0]+rng.uniform(-2.5,2.5),uv(k)[1]+rng.uniform(-2.5,2.5)),t+.4,rng.uniform(0,6),rng.uniform(1.2,2.2)) for _ in range(4)]
    ho(M,orient(Polygon([w2(x,y) for x,y in((-25.5,-6.5),(-19.8,-6.5),(-19.8,15),(-25.5,15))])),201.2,T['TRANG'],T['NUOC'])       # ho boi khach san tang 47
    # dinh: hai khoi mai, thap giàn 66 m o ong d4
    for o_,h in((('e3','e4'),5.5),(('c3','c4'),3.6)): S.khoi(U([ong_(k,1.2,.4).buffer(.3) for k in o_]).buffer(.9,join_style=2).buffer(-1.2,join_style=2),ZC,ZC+h,TR)
    S.vach(U([ong_(k) for k in('c3','d3','e3','c4','d4','e4')]).buffer(.05),ZC,ZC+3.2,K); u,v=uv('d4'); a=3.7; goc=[(u-a,v-a),(u+a,v-a),(u+a,v+a),(u-a,v+a)]; ZS=460; VA=vl('thepL81','#e8edf0'); n=13; hz=(ZS-ZC)/n
    for p in goc: S.ong([(*w2(*p),ZC),(*w2(*p),ZS)],.42,VA,4)
    for i in range(n+1):
        z=ZC+i*hz; [S.ong([(*w2(*goc[j]),z),(*w2(*goc[(j+1)%4]),z)],.34,VA,4) for j in range(4)]
        if i<n: S.vach(Polygon([w2(*p) for p in goc]).buffer(-.25,join_style=2),z+.5,z+hz*.62,vl('kinhDinh','#c4d6df',1)); [S.ong([(*w2(*goc[(j+(i%2))%4]),z),(*w2(*goc[(j+1-(i%2))%4]),z+hz)],.16,VA,3) for j in range(4)]
    for j in range(2): S.ong([(*w2(*goc[j]),ZS),(*w2(*goc[j+2]),ZS)],.25,VA,4)
    S.ong([(*w2(u,v),ZS),(*w2(u,v),ZS+1.2)],.3,VA,4)
    # khoi de thuong mai bon tang, vuon mai, ho boi cu dan, mai vom kinh
    E=vung(DE,140); TH=U([ong_(k) for k in DINH]); G=orient(E.difference(TH.buffer(-.5))); G=orient(max(ds(G),key=lambda t:t.area)); 
    o_nhe(M,'pd',4.2,6,vl('kinhDe81','#8fa9b4',8),DA,DA); o_nhe(M,'pa',4.2,6,AM,DA,DA); H1=24
    thap(M,E,0,4,6,lambda i,k,nk,f,n,g:'pa' if f==0 else 'pd',4.2,None); S.phang(G,H1,T['DA']); S.vach(E.buffer(.4),H1-1,H1+1.1,DA); v_=G.buffer(-3); S.phang(v_.difference(v_.buffer(-6)),H1+.1,T['CO']); rai_cay(M,v_,120,rng,(3,6.5),H1,tranh=TH.buffer(3),ten=('cay','cay2','dua','buiCay'))
    S.vach(E.buffer(.55),4.6,5.6,DA)
    ho(M,orient(Polygon([(511,2457),(523,2466),(534,2453),(522,2443)])),H1+.15,T['TRANG'],T['NUOC']); S.phang(Polygon([(510,2467),(525,2477),(531,2470),(516,2460)]),H1+.18,T['GO3'])
    for x,y,r,h in((596,2499,7,7),(612,2447,8,7)): t=np.linspace(0,1,6); S.luoi([[(x+r*math.cos(q)*math.cos(j*1.5),y+r*math.cos(q)*math.sin(j*1.5),H1*(0 if x<600 else 1)+h*math.sin(q)) for q in t*math.pi/2] for j in np.linspace(0,TAU/1.5,17)],vl('kinhVom','#a9cdd6',1))
    san=orient(vung([(488,2466),(532,2500),(568,2536),(612,2516),(626,2484),(628,2428),(600,2399),(545,2404),(510,2432)],120)); S.phang(san.difference(E.buffer(1)),.06,vl('sanL81','#d8d3c8',4)); q=san.difference(E.buffer(7)); rai_cay(M,q,60,rng,(5,8),ten=('cay','dua','cay2')); bong_ng(M,q,70,rng); return M,dict(d=DINH)
# ---------------------------------------------------------------- 17 toa: goc mai tren anh ve tinh (he X, Y), cao, tang
f1=lambda *P:[(290+x/4.60,2600-y/4.63) for x,y in P]; f2=lambda *P:[(380+x/4.60,2310-y/4.63) for x,y in P]; f0=lambda *P:[(-150+x/1.75,2900-y/1.762) for x,y in P]
TOA=[('Landmark 1',176,47,f1((1245,1212),(1543,1220),(1543,1339),(1245,1339))),('Landmark 2',185,52,f1((877,1072),(970,1007),(1020,1080),(1065,1130),(1150,1240),(1055,1315),(995,1232),(952,1175))),('Landmark 3',180,50,f1((627,745),(720,679),(772,752),(815,805),(903,910),(805,985),(745,900),(703,850))),
('Landmark 4',154,45,f1((393,417),(487,347),(555,432),(590,488),(662,577),(570,651),(505,568),(463,508))),('Landmark 5',164,48,f1((577,273),(670,201),(735,285),(770,342),(845,434),(757,502),(690,415),(645,350))),('Landmark 6',171,50,f1((762,122),(857,53),(922,140),(955,195),(1032,285),(945,357),(880,270),(833,205))),
('Landmark Plus',138,38,f1((30,657),(105,607),(213,748),(340,690),(398,768),(212,925),(140,822),(90,745))),('Central 1',137,38,f0((1237,1625),(1265,1598),(1342,1672),(1318,1707))),('Central 2',176,47,f2((510,1310),(580,1233),(690,1305),(825,1400),(770,1497),(655,1430),(595,1375))),('Central 3',169,47,f2((78,195),(182,197),(176,488),(55,486))),
('Park 1',176,47,f2((905,1235),(970,1155),(1275,1370),(1210,1465))),('Park 2',145,40,f2((1080,940),(1230,1010),(1420,1100),(1360,1190),(1180,1110),(1022,1040))),('Park 3',144,42,f2((1040,712),(1165,712),(1240,730),(1415,728),(1410,845),(1240,825),(1038,825))),('Park 4',147,43,f2((1047,483),(1200,483),(1330,468),(1345,575),(1200,580),(1052,590))),
('Park 5',176,47,f2((1002,268),(1230,222),(1252,300),(1020,352))),('Park 6',184,51,f2((750,198),(895,188),(897,270),(915,360),(945,612),(815,617),(800,480),(775,260))),('Park 7',161,47,f2((805,728),(912,745),(895,840),(858,960),(825,1160),(712,1140),(745,985),(780,870)))]
CHAN={t:orient(Polygon([(x+.012*h,y+.145*h) for x,y in P]).buffer(0)) for t,h,n,P in TOA}
BT_=[(700,145),(755,172),(675,185),(803,198),(738,212),(860,225),(780,243),(905,260),(828,272),(970,297),(890,305),(945,348),(590,262),(578,300),(655,300),(625,342),(705,330),(680,372),(760,360),(735,410),(815,392),(785,435),(890,440),(860,485),(485,385),(528,415),(437,440),(488,472),(565,442),(615,470,1),(533,497),(585,525,1),(668,508),(737,537,1),(635,565),(690,595),(808,583,1),(770,648,1),(350,532),(305,595),(403,568),(455,600),(365,635),(408,660),(497,625),(530,650),(445,688),(580,670),(488,710),(625,712),(535,745),(585,768,1),(695,742,1),(662,815,1),(240,722,1),(205,780,1),(298,750),(262,812),(340,772),(385,800),(302,842),(430,822),(335,870),(470,857),(385,900),(432,922),(528,887),(480,955),(592,935,1),(550,1008,1),(165,905,1),(115,978),(235,955,1),(195,1018,1),(318,1012),(275,1075),(395,1050),(350,1120),(475,1100),(440,1165,1),(108,1110),(95,1210),(170,1160),(170,1245),(240,1210),(305,1245),(255,1305,1),(375,1285),(340,1355)]
g3=lambda x,y:(660+x/3.577,2790-y/3.605); g4=lambda x,y:(640+x/3.067,2440-y/3.087)
def vcp():
    M,T,S,rng=mo((660,2360),.04); rng=rngs(82); vl=M.vl; TU=vl('tuongVcp','#d6d2c8'); TU2=vl('tuongVcp2','#a59f94'); K=vl('kinhVcp','#46545f',8); TR=vl('trangVcp','#efece4'); XA=vl('xamVcp','#5b636a'); H0=3.6; w=3.6
    def c(ten,m,ban):
        L=M.p(ten); a=w/2; H=2*H0; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),K,.95)
        for z in(0,H0):
            L.tu((-a,-.06,z+H0-.75),(a,-.06,z+H0-.75),(a,-.06,z+H0),(-a,-.06,z+H0),m)
            if ban: L.hop(0,-.55,z-.15,w,1.1,.3,TR,day=True)
        if not ban: L.tu((a-.9,-.07,0),(a,-.07,0),(a,-.07,H),(a-.9,-.07,H),m)
    c('cA',TU,0); c('cB',TU,1); c('cC',TU2,0)
    for t,h,n,_ in TOA:
        P=CHAN[t]; n2=round((h-9)/(2*H0)); dz=(h-9)/n2/(2*H0); S.vach(P.buffer(.4,join_style=2),0,9,vl('kinhDe81','#8fa9b4',8)); S.vach(P.buffer(.7,join_style=2),8,9.2,TR)
        for i,(A,B,d,a) in enumerate(canh(P,3)):
            nk=max(1,round(d/w))
            for j in range(nk):
                x,y=A[0]+(B[0]-A[0])*(j+.5)/nk,A[1]+(B[1]-A[1])*(j+.5)/nk; q='cC' if j%6 in(2,) else 'cB' if j%6 in(0,4) else 'cA'
                for f in range(n2): M.dat(q,x,y,9+f*2*H0*dz,a,(d/nk/w,1,dz))
        S.phang(P,h,TR); S.vach(P.buffer(.1,join_style=2),h-1.2,h+1.6,TR); r=P.minimum_rotated_rectangle; e=max(canh(r),key=lambda q:q[2]); o=r.centroid if t!='Landmark Plus' else P.representative_point(); b=r.area/e[2]
        for s in(-.27,.02,.3):
            x,y=o.x+math.cos(e[3])*e[2]*s,o.y+math.sin(e[3])*e[2]*s
            if P.buffer(-4).contains(Point(x,y)): S.hop(x,y,h,e[2]*.17,b*.42,4.2,TR if s else TU2,e[3])
        for q in ds(P.buffer(-1.6)): S.vach(q,h+3,h+3.5,TU2)
    D=U(list(CHAN.values()))
    VM=[(f1((400,885),(480,810),(675,1060),(545,1062)),30),(f1((510,1100),(722,1100),(722,1185),(400,1160),(330,935),(370,900)),24)]; VS=[(f2((243,55),(560,58),(560,150),(243,140)),20),(f2((243,140),(362,145),(362,440),(235,440)),16),(f2((395,340),(550,348),(550,440),(395,440)),14),(f2((62,480),(550,488),(545,580),(62,570)),20),(f2((385,580),(505,580),(500,840),(402,822)),18)]
    for ds_v,m in((VM,TR),(VS,vl('maiTruong','#9fc4b4'))):
        for P,h in ds_v: P=orient(Polygon(P).buffer(0)); [S.vach(P,z,z+2.6,K) or S.vach(P.buffer(.25,join_style=2),z+2.6,z+4,TU) for z in np.arange(0,h-3,4)]; S.khoi(P.buffer(.25,join_style=2),h-1.5,h,TU,m)
    # biet thu: khoi ba tang mai phang lech tang
    L=M.p('bt'); L.hop(0,0,0,12,11,7,TR); L.hop(-1,.6,7,9,8.6,3.4,TU); L.hop(0,0,7,12.6,11.6,.35,XA); L.hop(-1,.6,10.4,9.8,9.4,.3,XA)
    for z,h in((.4,2.4),(3.9,2.3)):
        for x in(-3.6,.2,3.8): L.tu((x-1.4,-5.55,z),(x+1.4,-5.55,z),(x+1.4,-5.55,z+h),(x-1.4,-5.55,z+h),K); L.tu((x+1.4,5.55,z),(x-1.4,5.55,z),(x-1.4,5.55,z+h),(x+1.4,5.55,z+h),K)
    L.tu((-4.4,-3.75,7.6),(2.4,-3.75,7.6),(2.4,-3.75,9.9),(-4.4,-3.75,9.9),K)
    nh=[]
    for i,q in enumerate(BT_): x,y=g3(*q[:2]); x+=.1; y+=1.4; s=1.25 if len(q)>2 else 1; M.dat('bt',x,y,0,rad(-30+(180 if i%2 else 0)),(s,s,1)); nh.append(Point(x,y).buffer(9.5*s))
    vv=Polygon([g3(*p) for p in((640,95),(1040,280),(1030,380),(960,430),(740,800),(640,900),(560,1060),(400,1390),(20,1240),(130,800),(360,460))]); rai_cay(M,vv,190,rng,(4,7),tranh=U(nh),ten=('cay','cay2'))
    # cong vien: vong dua quanh bai co, cay, nha vom kinh, thuyen
    cx,cy=g4(690,410)
    for r in(1,1.075):
        for k in range(58): t=k/58*TAU; x,y=74*r*math.cos(t),60*r*math.sin(t); a=rad(-10); M.dat('dua',cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a),0,t*3,rng.uniform(7,9))
    oval=affinity.rotate(affinity.scale(Point(cx,cy).buffer(1,32),84,70),-10); NC=[Polygon([g4(*p) for p in P]) for P in(((290,280),(370,235),(450,270),(465,340),(440,440),(350,465),(300,420)),((300,490),(490,470),(490,600),(330,600)),((430,190),(620,60),(700,20),(690,110),(600,150),(540,250),(470,240)),((330,1370),(450,1365),(420,1450),(330,1450)))]
    duong_=Polygon([g4(*p) for p in((0,60),(90,60),(150,330),(200,540),(280,740),(285,950),(250,1150),(130,1400),(0,1480))])
    cv=[Polygon([g4(*p) for p in P]) for P in(((120,60),(420,150),(500,150),(720,30),(960,20),(990,230),(1040,430),(940,650),(700,1080),(520,1320),(440,1470),(210,1470),(330,1120),(330,800),(250,520),(170,330)),)]+[Polygon([g3(*p) for p in((1140,150),(1340,150),(1330,470),(1290,860),(1190,930),(1070,850),(980,800),(1060,560),(1120,380))])]
    for P,n in zip(cv,(420,150)): rai_cay(M,P.buffer(-4),n,rng,(5,9),tranh=U([oval,*[q.buffer(2) for q in NC],duong_]),ten=('cay','cay2','cay','dua'))
    x,y=g3(942,870); t=np.linspace(-1,1,13); S.luoi([[(x+26*a*math.cos(.95)-13*b*math.sin(.95),y+26*a*math.sin(.95)+13*b*math.cos(.95),.3+9*max(0,1-a*a)**.5*max(0,1-b*b)**.6) for b in t] for a in t],vl('kinhVom','#a9cdd6',1))
    for P in(((590,1130),(645,1065),(700,1090),(640,1165)),((490,1305),(560,1240),(610,1265),(540,1340))): S.khoi(orient(Polygon([g3(*p) for p in P])),0,6,K,TR)
    for x,y,g,l in((1080,945,-.6,18),(1112,955,-.8,11),(1045,1068,-.9,13),(1075,1090,-.9,12),(1112,1092,.75,30),(1140,1135,.75,20),(1150,1215,1.4,24),(1180,1310,1.5,28),(1200,1322,1.5,22),(1245,1015,.8,17),(1005,1000,1,12)): thuyen(M,*g3(x,y),g,l)
    for A,B in(((621,2411),(669,2419)),((700,2131),(746,2131))):     # cau bo hanh qua Nguyen Huu Canh
        P=np.array([(A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,6.2) for t in np.linspace(0,1,5)]); dam(S,P,-3,3,.7,T['LAT'],TR); [lan_can(S,P,o,T['LAN']) for o in(-3,3)]; S.khoi(LineString(P[:,:2]).buffer(3.4,cap_style=2),9.6,9.9,TR); [S.hop(p[0],p[1],0,1.6,4,6,T['BT'],math.atan2(B[1]-A[1],B[0]-A[0])) for p in P[::2]]
    return M,dict(c=CHAN)
CUMC=dict(l81=(l81,'vcp-l81'),vcp=(vcp,'vcp-toa'))
if __name__=='__main__':
    ra=sys.argv[2] if len(sys.argv)>2 else '../../assets/tools/shared/mo-hinh'
    if sys.argv[1]=='khoi':
        def hop(P,z0,z1): q=orient(P.minimum_rotated_rectangle); c=q.centroid; e=max(canh(q),key=lambda t:t[2]); return [round(c.x,1),round(540-c.y,1),round(e[2],1),round(q.area/e[2],1),round(math.degrees(e[3]),1),z0,z1]
        print(json.dumps(dict(toa={t:[hop(CHAN[t],0,h),n] for t,h,n,_ in TOA})))
    else:
        for k in sys.argv[1].split(','): CUMC[k][0]()[0].xuat(f'{ra}/{CUMC[k][1]}.bin')
