"""Grand Marina Saigon, dung lai 31/12/2026: Lake, Sea, Cove, Lagoon, cong vien La Sen (gm) va Marina Central Tower (mct). Goi tu old_money.py.
Vi tri: do lai tren anh Esri z19 co luoi met; mai lech khoi chan 0,212 ve tay va 0,2785 ve bac moi met cao. Hinh dang: ho boi, mai cong toa Sea va tung lop giat cap Marina Central do tren anh ve tinh; mat dung theo phoi canh chu dau tu."""
from old_money import *
NGH=(.212,-.2785)
mai=lambda x,y,z:(x+z*NGH[0],y+z*NGH[1])      # diem thay tren anh o cao do z -> chan nha
e2=lambda u,v,z:mai(-800+(u-622)/8.86,1500-(v-267)/8.93,z)
def o_luoi(M,ten,w,H,KINH,KHUNG,ban=None,LAN=None,cot=.5,dam=.7):
    """khung luoi toi mau, kinh lui; ban: do sau ban cong lom"""
    L=M.p(ten); a=w/2; c=cot/2; s=ban or .22
    L.tu((-a,0,0),(-a+c,0,0),(-a+c,0,H),(-a,0,H),KHUNG); L.tu((a-c,0,0),(a,0,0),(a,0,H),(a-c,0,H),KHUNG); L.tu((-a+c,0,H-dam),(a-c,0,H-dam),(a-c,0,H),(-a+c,0,H),KHUNG)
    L.tu((-a+c,s,0),(a-c,s,0),(a-c,s,H-dam),(-a+c,s,H-dam),KINH,.6 if ban else .95); L.tu((-a+c,0,0),(-a+c,s,0),(-a+c,s,H-dam),(-a+c,0,H-dam),KHUNG,.65); L.tu((a-c,s,0),(a-c,0,0),(a-c,0,H-dam),(a-c,s,H-dam),KHUNG,.65)
    if ban: L.tu((-a+c,0,.02),(a-c,0,.02),(a-c,s,.02),(-a+c,s,.02),KHUNG,.8); L.tu((-a+c,-.04,0),(a-c,-.04,0),(a-c,-.04,1.1),(-a+c,-.04,1.1),LAN)
    else: L.tu((-.04,s-.05,0),(.04,s-.05,0),(.04,s-.05,H-dam),(-.04,s-.05,H-dam),KHUNG)
def canh_go(M,P,z0,n,H,w,mat,seed,day=.42,bo=()):
    """nep kim loai sang chay kieu canh cay gon tren mat dung: than dung suot, canh re ngang hai ben, bo goc roi chay xuong"""
    S=M.p('than'); R=np.random.default_rng(seed)
    for i,(A,B,d,a) in enumerate(canh(P,12)):
        if i in bo: continue
        nk=max(1,round(d/w)); s=d/nk; ux,uy=math.cos(a),math.sin(a); at=lambda k,o=.24:(A[0]+ux*k*s+uy*o,A[1]+uy*k*s-ux*o); zt=z0+n*H
        def dung(k,za,zb): S.hop(*at(k),za,day,.46,zb-za,mat,a)
        def ngang(k0,k1,z): p,q=at(min(k0,k1)),at(max(k0,k1)); S.hop((p[0]+q[0])/2,(p[1]+q[1])/2,z-day,abs(k1-k0)*s+day,.46,day,mat,a,day=True)
        ts=[max(1,round(nk*.28)),min(nk-1,round(nk*.72))] if nk>=9 else [max(1,round(nk*.4))]
        for t in ts:
            dung(t,z0,zt)
            for sg in(-1,1):
                f=n-int(R.integers(2,7)); dung_=[]
                while f>5:
                    k=t; ff=f
                    for _ in range(int(R.integers(1,4))):
                        k2=k+sg*int(R.integers(1,4))
                        if not 0<k2<nk or any(abs(k2-x)<1 and lo_<ff*1. for x,lo_ in dung_): break
                        z=z0+ff*H; ngang(k,k2,z); f2=max(0,ff-int(R.integers(5,12))); dung(k2,z0+f2*H,z); dung_.append((k2,f2)); k=k2; ff=f2
                        if f2==0: break
                    f-=int(R.integers(9,16))
def sanh(M,P,h,T,KH,AM,vien):
    """tang tret va lung: kinh am, cot to, mai hat bo goc"""
    S=M.p('than'); q=orient(P.buffer(-1.2,join_style=2)); S.vach(q,0,h,AM,.95)
    for A,B,d,a in canh(P,3):
        n=max(1,round(d/7.4))
        for k in range(n+1): t=k*d/n; S.hop(A[0]+math.cos(a)*t-math.sin(a)*.5,A[1]+math.sin(a)*t+math.cos(a)*.5,0,.95,.95,h,KH,a)
    m=orient(P.buffer(1.7)); S.khoi(m,h-.55,h,vien,vien); S.phang(m,h-.56,KH,.6)
def gm():
    B=gm_bao(); tp=lambda p:(p[0]+3.2,p[1]-3.0)      # canh tay bac toa Sea: anh ve tinh ngan hon ban cu 4,4 m
    q=list(B['l4b'].exterior.coords)[:-1]; i=sorted(range(4),key=lambda k:q[k][0]-q[k][1])[:2]; B['l4b']=orient(Polygon([tp(p) if k in i else p for k,p in enumerate(q)]))
    M,T,S,rng=moi_(*B.values(),seed=53); vl=M.vl; X=vl('kinhGM','#4a6076',8); KH=vl('khungGM','#2b2f35'); BA=vl('bacGM','#c3c8cc'); LN=vl('lanGM','#9fb4c4',1); AM=vl('kinhAm','#c9a36a',8); XL=vl('kinhLake','#6d8fa6',8); XA=vl('xamLake','#34383d'); GO=vl('goGM','#b98a5e',7); DK=vl('kemGM','#d9d0c0'); w=3.7
    HS=180.3/47; HL=176.4/47; HG=179.2/45
    for k,H in(('s',HS),('g',HG)): o_luoi(M,k+'K',w,H,X,KH); o_luoi(M,k+'B',w,H,X,KH,1.3,LN)
    def pt(k_): return lambda i,k,nk,f,n,g:k_+('B' if nk>=8 and k in(nk//2-2,nk//2-1,nk//2+1,nk//2+2) or(nk<8 and nk>=4 and k==nk//2) else 'K')
    sea=gom(B['sea'],B['l4b']); h0=2*HS
    # ---- Sea: 45 tang can ho, san ho boi vo cuc tang 46 nhin ra song, mai cong che phia sau
    sanh(M,sea,h0,T,KH,AM,BA); thap(M,sea,h0,43,HS,pt('s'),w,DK,None); canh_go(M,sea,h0,43,HS,w,BA,11); zt=45*HS; S.phang(sea,zt+.03,DK); S.vach(sea.buffer(.12,join_style=2),zt-.5,zt+1.15,LN)
    cong=[e2(u,v,zt+8) for u,v in((88,1062),(150,1040),(210,1010),(262,968),(310,925),(355,875),(395,830),(430,785),(462,738),(492,692),(515,655),(528,628))]
    sau=[e2(u,v,zt+8) for u,v in((560,560),(20,300),(-60,900))]; lop=orient(Polygon(cong+sau).buffer(0)); tren=lop.intersection(sea.buffer(.3,join_style=2)); trong=orient(max(ds(lop.buffer(-2.6).intersection(sea.buffer(-.5,join_style=2))),key=lambda t:t.area))
    thap(M,trong,zt,2,HS,lambda *_:'sK',w,None,None); mm=orient(max(ds(tren),key=lambda t:t.area)); S.khoi(mm,zt+2*HS,zt+2*HS+1.1,KH,DK); S.phang(mm,zt+2*HS-.02,GO,.7); S.vach(mm.buffer(-3.2),zt+2*HS+1.1,zt+2*HS+3.2,vl('xamKT','#8b9094'))
    for t,(cw_,ch) in zip(np.linspace(.12,.88,9),((5,3.4),(3,3),(6,3.6),(4,3),(3,3),(6,3.8),(4,3),(5,3.4),(3,3))):      # may moc tren mai
        k=mm.buffer(-5); p=k.exterior.interpolate(t,normalized=True); S.hop(p.x,p.y,zt+2*HS+1.1,cw_,ch,1.7,T['TRANG'],r_(47))
    be=orient(Polygon([e2(u,v,zt) for u,v in((190,1132),(222,1078),(268,1015),(325,948),(390,890),(440,835),(478,798),(525,765),(588,722),(596,728),(400,925),(205,1145))]).buffer(0)).intersection(sea.buffer(-.35,join_style=2)); be=orient(max(ds(be),key=lambda t:t.area)); S.khoi(orient(be.buffer(.35)),zt,zt+.55,T['TRANG']); S.phang(be,zt+.6,T['NUOC'])
    hien=sea.buffer(-.8,join_style=2).difference(U([lop,be.buffer(1.2)])); rai_cay(M,hien,12,rng,(1.1,2.2),zt+.05,ten=('buiCay',)); rai_cay(M,hien,3,rng,(3,4),zt+.05,ten=('dua',))
    for u,v in((250,1075),(300,1010),(350,955),(405,905),(455,850),(500,805)): p=e2(u-16,v-20,zt); M.dat('du',*p,zt+.05)
    # ---- Cove, Lagoon
    for ten,n,H,a,sd in(('cove',47,HS,'s',5),('lagoon',45,HG,'g',8)):
        P=B[ten]; sanh(M,P,2*H,T,KH,AM,BA); thap(M,P,2*H,n-3,H,pt(a),w,DK,None); canh_go(M,P,2*H,n-3,H,w,BA,sd); z=(n-1)*H; S.phang(P,z+.03,DK); mai_ho(M,T,S,P,z,rng,vien=KH); S.vach(P.buffer(.1,join_style=2),z-.4,z+1.15,LN)
        for A,b,d,g_ in canh(P):
            m=round(d/7.4)
            for k in range(m+1): t=k*d/m; S.hop(A[0]+math.cos(g_)*t,A[1]+math.sin(g_)*t,z,.6,.6,H,KH,g_)
        S.khoi(orient(P.buffer(.25,join_style=2)).difference(P.buffer(-3,join_style=2)),z+H-.8,z+H+1.3,KH,KH)
    # ---- Lake: vach kinh, ban cong kinh mo, vach lam than, gio ngang ba tang mot
    L=M.p('lK'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,HL),(-a,0,HL),XL,.96); [L.tu((x-.05,-.05,0),(x+.05,-.05,0),(x+.05,-.05,HL),(x-.05,-.05,HL),XA) for x in(-a+.05,-.4)]; L.tu((-a,-.06,HL-.35),(a,-.06,HL-.35),(a,-.06,HL),(-a,-.06,HL),XA)
    o_luoi(M,'lB',w,HL,XL,XA,1.5,vl('lanLake','#dfe7ea'),.3,.45); L=M.p('lD'); L.tu((-a,0,0),(a,0,0),(a,0,HL),(-a,0,HL),vl('lamLake','#23262a')); [L.hop(-a+(k+.5)*w/6,-.1,0,.12,.2,HL,XA) for k in range(6)]
    def cl(i,k,nk,f,n,g):
        if nk<4: return 'lK' if nk>1 else 'lD'
        t=k/nk; return 'lB' if .36<=t<.5 or .72<=t<.84 else('lD' if .5<=t<.62 else 'lK')
    sanh(M,B['lake'],2*HL,T,XA,AM,XA); thap(M,B['lake'],2*HL,17,HL,cl,w,T['LAT'],None); thap(M,B['lake2'],19*HL,26,HL,cl,w,T['LAT'],None)
    for f in range(4,46,3): P=B['lake'] if f<=19 else B['lake2']; v=orient(P.buffer(.75,join_style=2)); S.vach(v,f*HL-.14,f*HL+.14,XA); G_=v.difference(P.buffer(-.05,join_style=2)); S.phang(G_,f*HL+.14,XA); S.phang(G_,f*HL-.14,XA,.6)
    z=45*HL; q=B['lake2']; mai_ho(M,T,S,q,z,rng,vien=XA)
    for A,b,d,g_ in canh(q,6):
        for k in range(round(d/6)+1): t=k*d/round(d/6); S.hop(A[0]+math.cos(g_)*t-math.sin(g_)*.4,A[1]+math.sin(g_)*t+math.cos(g_)*.4,z,.55,.55,4,DK,g_)
    S.khoi(orient(q.buffer(.2,join_style=2)).difference(q.buffer(-3.4,join_style=2)),z+4,z+2*HL,XA,XA)
    # ---- Cong vien La Sen: san go do, ho nghieng, la sen dong
    cv=lo((-816,1466),(-790,1496),(-775,1502),(-746,1478),(-717,1450),(-728,1436),(-739,1423),(-757,1405),(-764,1410)); dock=lo((-773.5,1500),(-771,1480),(-767,1450),(-763.5,1410),(-757,1403.5),(-739,1423),(-742,1450),(-745.5,1476),(-760,1492)); S.phang(cv.difference(dock),.1,vl('sanDo','#b57a5c')); S.khoi(dock.buffer(.8).difference(dock),0,.5,T['BT']); S.phang(dock,.12,T['NUOC']); CU=vl('senDong','#a5694a')
    for x,y,r in((-783.5,1488,5.6),(-786,1475,5.6),(-791.5,1456,5.6),(-782,1444,5.2),(-766.5,1481.5,3),(-765.5,1471,3.3),(-764.5,1463.5,4.7),(-757,1464,3),(-761.5,1455.5,3),(-755.8,1423.5,7.6),(-762,1433.5,3),(-753,1433.5,3),(-751,1441,3),(-735.5,1450.5,5)):
        S.ong([(x-1.2,y,0),(x-1.2,y,2.4),(x,y,3.1),(x,y,4.2)],.28,CU,6); t=np.linspace(0,TAU,33); f=lambda k,z,g_=.09:[(x+r*k*(1+g_*math.cos(q*8))*math.cos(q),y+r*k*(1+g_*math.cos(q*8))*math.sin(q),z) for q in t]; S.luoi([[(x,y,4.0)]*33,f(.55,4.4),f(1,5.4)],CU); S.luoi([f(1,5.4),f(.55,4.4),[(x,y,4.0)]*33],CU,.7)
    # ---- Nha don khach giua Cove va Lagoon, giua Sea va Cove
    nd=[orient(Polygon([mai(*p,6) for p in V])) for V in(((-855.4,1320),(-844.7,1310),(-853.5,1301.3),(-864.7,1310)),((-831,1361),(-814.5,1349.5),(-820.5,1343),(-836,1354.5)))]
    for P in nd: S.vach(P.buffer(-1.6,join_style=2),0,5.2,AM); S.khoi(orient(P.buffer(.3)),5.2,6,BA,KH); S.phang(P.buffer(.3),5.18,KH,.6)
    D=U([sea,B['cove'],B['lagoon'],B['lake'],*nd]); vung__=lo((-920,1318),(-878,1370),(-830,1440),(-812,1462),(-766,1413),(-757,1402),(-742,1420),(-716,1448),(-745,1482),(-770,1504),(-770,1530),(-742,1535),(-700,1488),(-770,1408),(-872,1276)); quanh(M,T,S,vung__,D.union(cv),rng,150,5,False); rai_cay(M,cv.difference(dock.buffer(1)),16,rng,(3,6)); bong_ng(M,cv.difference(dock.buffer(1)),40,rng); ho(M,cn_(-706,1478,16,6,47),.2,T['TRANG'],T['NUOC'])
    return M,dict(b=B,sea=sea,z=(180.3,176.4,HG*45,180.3))
def mct():
    """Khoi de 5 tang giat bac, tang 6-35 van phong, tang 36-44 san vuon dua ra so le vien vang, tang 45-55 khoi tren"""
    C=(-958.6,1064.7); g=47.5; ca,sa=math.cos(r_(g)),math.sin(r_(g)); P=cn_(*C,51,33.5,g); de=lo((-918,1131.5),(-886,1100),(-960.5,1028),(-991,1058)); f=lambda u,v:(C[0]+u*ca-v*sa,C[1]+u*sa+v*ca)      # v am: mat song
    M,T,S,rng=moi_(P,de,seed=54); vl=M.vl; X=vl('kinhMCT','#6f8b9c',8); KH=vl('khungMCT','#33383c'); VA=vl('vangMCT','#cfae74'); TR=vl('trangMCT','#dcd8ce'); AM=vl('kinhAm','#c9a36a',8); DG=vl('dongMCT','#4b3f37'); NEP=vl('nepMCT','#c9b9a6'); GO=vl('goMCT','#b8946c',7)
    w=3.6; H1,H2,H3=4.0,4.39,4.67; a=w/2
    for t,H in(('1',H1),('3',H3)):
        L=M.p('mK'+t); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),X,.96); L.tu((-a,-.05,H-.55),(a,-.05,H-.55),(a,-.05,H),(-a,-.05,H),KH); [L.hop(x,-.22,0,.12,.44,H,NEP) for x in(-a,0)]
        L=M.p('mD'+t); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),vl('kinhToi','#3a434a',8),.9); [L.hop(-a+(k+.5)*w/5,-.18,0,.2,.36,H,DG) for k in range(5)]; L.hop(0,-.06,H-.4,w,.3,.4,DG)
    L=M.p('mG'); L.tu((-a,0,0),(a,0,0),(a,0,H2),(-a,0,H2),X,.8); L.hop(-a,-.05,0,.1,.12,H2,KH); L.hop(0,-1.4,0,.8,.8,H2,KH)
    L=M.p('deK'); L.tu((-a,0,0),(a,0,0),(a,0,5),(-a,0,5),AM,.95); [L.hop(x,-.25,0,.16,.5,5,VA) for x in(-a,-a/3,a/3)]
    dai_=lambda i,k,nk,f_,n,gd:abs(math.cos(r_(gd-g)))>.7
    mo_=lambda t:lambda *q:('mK' if dai_(*q) else 'mD')+t
    # khoi de: ba lop giat bac, bon hoa tren tung bac
    lop=[orient(de),orient(de.buffer(-2.6,join_style=2)),orient(de.buffer(-5.4,join_style=2))]; Pn=P.buffer(.1,join_style=2)
    for k,(q,z,n) in enumerate(((lop[0],0,2),(lop[1],10,1),(lop[2],15,2))):
        thap(M,orient(q),z,n,5,lambda *_:'deK',w,T['DA'],None,che=Pn); z1=z+5*n; v=orient(q.buffer(1.3,join_style=2)); S.khoi(v.difference(Pn),z1-.7,z1,VA,TR); S.phang(v.difference(Pn),z1-.72,VA,.6); S.vach(v.buffer(-.2,join_style=2).difference(Pn),z1,z1+1.1,T['LAN'])
        if k<2: b_=v.buffer(-.9,join_style=2).difference(U([lop[k+1].buffer(.2,join_style=2),Pn])); S.phang(b_,z1+.35,T['CO']); [M.dat('buiCay',p.x,p.y,z1+.2,rng.uniform(0,6),rng.uniform(1.1,1.9)) for r in ds(b_) for p in(r.exterior.interpolate(t) for t in np.arange(0,r.length,2.2)) if not Pn.contains(p)]
    mv=lop[2].difference(P.buffer(1)); S.phang(mv,25.05,TR); kt=orient(Polygon([mai(*p,28) for p in((-957,1110),(-941,1126),(-912.5,1102.5),(-930,1081.5))])).intersection(lop[2].buffer(-1.5,join_style=2)); [S.vach(t,25,30,KH) or S.phang(t,27,vl('xamKT','#7f868a')) for t in ds(kt)]
    [S.hop(*(lambda c,u,v:(c.x+u*ca-v*sa,c.y+u*sa+v*ca))(kt.centroid,u,v),27,5.6,1.6,1.9,T['TRANG'],r_(g)) for u in(-6,0.5,7) for v in(-8,-5,-2,1,4)]
    [S.hop(*(lambda c:(c[0],c[1]))((-921+k*1.15*.74-3,1112+k*1.15*.67-3)),25.1,.5,15,.25,GO,r_(g)) for k in range(0,9)]
    # than thap
    thap(M,P,0,5,5,lambda *q:'mK1' if dai_(*q) else 'mD1',w,None,None,che=orient(de.buffer(-.6,join_style=2))); thap(M,P,25,30,H1,mo_('1'),w,None,None); z=145; S.phang(P,z,TR)
    Q=orient(P.buffer(-2.6,join_style=2)); thap(M,Q,z,9,H2,lambda *_:'mG',w,None,None); ra=(2.6,1.2,3.4,1.6,3.0,1.2,3.4,1.8,2.4,.3)
    for k in range(10):
        zk=z+k*H2; v=orient(P.buffer(ra[k],join_style=2)); du,dv=((k%3)-1)*.9,((k%2)-.5)*1.2; v=orient(affinity.translate(v,du*ca-dv*sa,du*sa+dv*ca)) if k<9 else v; S.vach(v,zk-.55,zk,VA); S.phang(v,zk,TR); S.phang(v,zk-.56,VA,.7)
        if k<9 and k%2==0: r=v.buffer(-.5,join_style=2); S.vach(r,zk,zk+.55,VA,.8); S.phang(r.difference(r.buffer(-1.1,join_style=2)),zk+.55,T['CO']); [M.dat('buiCay',p.x,p.y,zk+.4,t,rng.uniform(1.2,2)) for t in np.arange(0,r.length,1.9) for p in(r.buffer(-.55,join_style=2).exterior.interpolate(t%(r.length-6)),)]
        elif k<9: S.vach(v.buffer(-.25,join_style=2),zk,zk+1.1,T['LAN'])
    z+=9*H2; thap(M,P,z,10,H3,mo_('3'),w,None,None); z+=10*H3; I=orient(P.buffer(-2.4,join_style=2)); thap(M,I,z,1,H3,lambda *_:'mK3',w,None,None)
    for A,b,d,g_ in canh(P):
        for k in range(round(d/7.2)+1): t=k*d/round(d/7.2); S.hop(A[0]+math.cos(g_)*t,A[1]+math.sin(g_)*t,z,.7,.7,H3,KH,g_)
    S.vach(P,z+H3-.6,z+H3+.5,KH); S.phang(P,z+H3-.6,KH,.6); z+=H3; S.phang(P,z,vl('xamKT')); S.phang(cn_(*f(0,-13),49,6.4,g),z+.06,GO)
    for u in(-18,-6,6,18): S.khoi(cn_(*f(u,-13),4.6,4.6,g),z,z+.5,TR,T['GACH'])
    S.khoi(cn_(*f(0,2.5),43,21,g),z,z+3.2,vl('maiMCT','#c9d2d4')); [S.hop(*f(u,v),z+3.2,cw_,3,1.8,T['TRANG'],r_(g)) for u,v,cw_ in((-14,6,6),(-8,0,4),(-3,8,7),(4,3,5),(10,7,4),(15,-2,6))]
    lo_=lo((-912,1142),(-874,1098),(-965,1005),(-1000,1000),(-1030,1040),(-985,1082)); D=P.union(de); quanh(M,T,S,lo_,D,rng,60,4,False); b=vung([(-996.1,1036.7),(-987.3,1029),(-992.2,1023.6),(-1002.9,1017.8),(-1007.3,1019.7),(-1005.9,1026.5)]); S.khoi(b.buffer(2.4),0,.6,TR); S.phang(b,.62,T['NUOC'])
    for k in(*range(-12,-5),*range(6,13)): S.phang(cn_(-1000+k*2.6*.74,1026-k*2.6*.67,.9,30,g),.13,T['GACH'])
    bong_ng(M,lo_.difference(D.buffer(1)),40,rng); return M,dict(p=P,de=de)
