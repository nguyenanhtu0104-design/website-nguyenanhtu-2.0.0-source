"""Vung Old Money tren nen Thu Thiem: The Marq, Grand Marina (Lake, Sea, Cove, Lagoon, Marina Central), Vinhomes Golden River (Aqua, Lux 6, The Victoria), One Central, The Grand Manhattan, hai Lancaster, Sunwah Pearl.
Chan nha: Marq, Grand Marina, One Central, Sunwah lay bao trong sa ban rieng; con lai lay mat bang tang dien hinh, dat theo duong bao nha OpenStreetMap va anh ve tinh Esri z19.
Do nghieng anh z19 (mai lech so voi chan, moi met cao): Ba Son phia tay (-.22,+.28), Ba Son phia dong va Sunwah (0,-.18), Co Giang (-.24,+.30), Nguyen Trai (-.21,+.22).
Cach dung: python3 old_money.py <cum> tep.bin   |   python3 old_money.py khoi"""
from bo_song import *
from thu_thiem import bao,ds,o_nhe,dinh,ll,nguoc,san_vuon,mai_xanh
r_=math.radians
def khung(c,C,s,g):
    """diem mat bang (px, y xuong) -> the gioi; g: huong truc ngang mat bang"""
    a,b=math.cos(r_(g)),math.sin(r_(g)); return lambda *V:orient(Polygon([(C[0]+s*((x-c[0])*a+(y-c[1])*b),C[1]+s*((x-c[0])*b-(y-c[1])*a)) for x,y in V]).buffer(0))
hcn=lambda x0,y0,x1,y1:((x0,y0),(x1,y0),(x1,y1),(x0,y1))
def cung(cx,cy,r,a0,a1,n=6): return [(cx+r*math.cos(r_(t)),cy+r*math.sin(r_(t))) for t in np.linspace(a0,a1,n)]
def don(P,t=.7): return orient(P.simplify(t))
def gom(*P): return orient(U(list(P)).buffer(.05,join_style=2).buffer(-.05,join_style=2))
def moi_(*P,seed=1):
    q=U([t for t in P]).envelope.centroid; M,T,S,_=mo((q.x,q.y)); return M,T,S,rngs(seed)
def quanh(M,T,S,v,D,rng,cay=60,co=5,duong_=True):
    """san lat, dai co, cay quanh chan nha"""
    w=v.difference(D.buffer(.6)); S.phang(w,.06,T['DA']); q=w.buffer(-2.5); S.phang(q.difference(q.buffer(-co)),.12,T['CO']); rai_cay(M,q,cay,rng,(3.5,8),tranh=D.buffer(2),ten=('cay','cay2','dua','buiCay'))
    if duong_: viahe(M,LineString(v.convex_hull.buffer(4).exterior.coords),9,rng,D.buffer(3))
def tum_(S,P,z,h,mat,co=-5):
    for q in ds(P.buffer(co)): S.khoi(q,z,z+h,mat)
def mai_ho(M,T,S,P,z,rng,ho_=.28,vien=None):
    """mai co ho boi va khung che"""
    e=max(canh(P.minimum_rotated_rectangle),key=lambda t:t[2]); c=P.centroid; w=P.minimum_rotated_rectangle.area/e[2]; g=math.degrees(e[3]); S.phang(P,z+.03,T['LAT'])
    f=lambda u:(c.x+math.cos(e[3])*u,c.y+math.sin(e[3])*u); q=cn_(*f(-e[2]*.3),e[2]*ho_,w*.42,g).intersection(P.buffer(-1.5)); ho(M,orient(q),z,T['TRANG'],T['NUOC']); S.khoi(cn_(*f(e[2]*.16),e[2]*.34,w*.5,g).intersection(P.buffer(-1)),z,z+3.4,vien if vien is not None else T['XAM'])
    rai_cay(M,P.buffer(-1.2).difference(q.buffer(1)),10,rng,(1.2,2.4),z,ten=('buiCay','cay'))
# ================================================================ GOLDEN RIVER
GRX=-42.2
def _aq(x0,y0,x1,y1,k,ho_,sd):
    """bao tang Aqua: hai dau bo cong, khe giua hai canh"""
    a,b=k; w=x1-x0; r=(y1-y0)*.2; return [*cung(x0+r,y0+r+(y1-y0)*.05,r,180,270),(x0+w*.155,y0+(y1-y0)*.05),(x0+w*.155,y0),(a,y0),(a,y0+ho_),(b,y0+ho_),(b,y0),(x1,y0),(x1,y0+(y1-y0)*.8),*cung(x1-r-w*.012,y1-r-(y1-y0)*.03,r,0,90),(x1-w*.11,y1-(y1-y0)*.03),(x1-w*.11,y1),(b,y1),(b,y1-ho_),(a,y1-ho_),(a,y1),(x0,y1)]
def aqua():
    s=.0636; A=[]
    for (x0,y0,x1,y1,k,h),C in(((60,387,1244,710,(621,712),50),(-664,1564)),((62,327,1246,738,(612,694),76),(-605,1577))): A.append(khung(((x0+x1)/2,(y0+y1)/2),C,s if C[0]<-650 else .0515,GRX)(*_aq(x0,y0,x1,y1,k,h,0)))
    for C in((-547,1586),(-487,1590)): A.append(khung((652,535),C,.0515,GRX)(*_aq(62,332,1244,740,(612,694),76,0)))
    L=khung((723,465),(-703,1535),.068,GRX)((336,300),(543,300),(543,318),(918,318),(918,300),(1110,300),(1110,376),(1128,376),(1128,440),(1110,440),(1110,488),(1128,488),(1128,553),(1110,553),(1110,630),(918,630),(918,612),(543,612),(543,630),(336,630),(336,580),(318,580),(318,478),(336,478),(336,451),(318,451),(318,350),(336,350)); return A,L
def gr():
    A,L=aqua(); M,T,S,rng=moi_(*A,L,seed=51); vl=M.vl; X=vl('kinhAqua','#4d7f92',8); KH=vl('khungAqua','#32424a'); TR=vl('sanAqua','#b9bfbf'); DA=vl('deAqua','#8d8f8c'); w,H=3.6,3.3
    o_nhe(M,'aK',w,H,X,TR,KH); o_mat(M,'aB',w,H,X,KH,TR,T['LAN'],sau=1.1); L_=M.p('aD'); a=w/2; L_.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),KH); L_.tu((-a,-.03,H-.4),(a,-.03,H-.4),(a,-.03,H),(-a,-.03,H),TR); o_nhe(M,'aS',4.4,5,vl('kinhAm','#c9a36a',8),DA,DA); zt=[]
    for P,n in zip([*A,L],(50,50,42,36,50)):
        P=don(P,.35); kt=23 if n>40 else 18
        thap(M,P,0,1,5,lambda i,k,nk,f,nn,g:'aS',4.4,None); S.vach(orient(P.buffer(.5,join_style=2)),4.4,5.3,DA)
        thap(M,P,5,n-1,H,lambda i,k,nk,f,nn,g:'aD' if f==kt-2 else 'aB' if nk>=2 and (k*7+i)%4==1 else 'aK',w,T['MAI'],KH,vien_cao=2.6); z=5+(n-1)*H; tum_(S,P,z,4.5,DA,-6.2); zt.append(z)
    tr=[cn_(-590,1524,31,26,GRX),cn_(-563,1492,38,30,GRX),cn_(-535,1501,70,17,GRX+90)]
    for q,h,m in zip(tr,(13,9,14),('KEM','CO','KEM')): S.khoi(q,0,h,T['KEM'],T['SANG'] if m=='KEM' else vl('maiVin','#a9d0c0'))
    hb_=[vung([(-630,1546),(-618,1555),(-612,1545),(-622,1528),(-630,1528)]),vung([(-519,1585),(-508,1590),(-503,1575),(-506,1555),(-515,1552),(-519,1565)])]; [ho(M,q,.2,T['TRANG'],T['NUOC']) for q in hb_]; hb_.append(cn_(-674,1497,27,9,48)); ho(M,hb_[-1],.2,T['TRANG'],T['NUOC'])
    lo_=lo((-752,1590),(-735,1622),(-600,1631),(-515,1640),(-470,1625),(-438,1600),(-462,1562),(-535,1480),(-555,1462),(-622,1508),(-660,1478)); D=U([*A,L,*tr,*hb_]); dg=duong([(-748,1606),(-690,1553),(-645,1506)],11,30).union(duong([(-742,1612),(-600,1622),(-515,1629),(-462,1612)],9)); S.phang(dg,.16,T['NHUA']); D=D.union(dg); quanh(M,T,S,lo_,D,rng,260,7,False); [M.dat('xe',*LineString([(-742,1612),(-600,1622),(-515,1629)]).interpolate(q).coords[0],.2,.07,1,int(q)%16) for q in(20,75,130,180)]
    bong_ng(M,lo_.difference(D.buffer(1)),50,rng); return M,dict(a=A,l=L,z=zt)
VIC=[[(-812,1306),(-797,1292),(-783,1277),(-770,1263)],[(-789,1338),(-774,1323),(-759,1309),(-744,1293)],[(-777,1350),(-762,1336),(-746,1321),(-730,1306)],[(-750,1378),(-735,1363),(-719,1347),(-703,1331)],[(-738,1391),(-722,1377),(-707,1364),(-691,1349)],[(-699,1434),(-684,1420),(-669,1405),(-653,1389)],[(-687,1446),(-670,1432),(-655,1418),(-641,1404)],[(-660,1473),(-643,1460),(-628,1446),(-613,1431)],[(-650,1487),(-632,1473),(-615,1459),(-600,1445)]]
def vic_():
    """63 biet thu: moi day mot cap 325+225, hai cap 225 m2 va mot can don lap 437,5 m2 phia song"""
    o=[]; g=GRX; a=r_(g)
    for c in VIC:
        for j,(x,y) in enumerate(c): 
            x+=3; y-=4; f=lambda u:(x+math.cos(a)*u,y+math.sin(a)*u)
            if j==3: o.append(('don',cn_(x,y,15.5,14.5,g)))
            else: d=(-4.8,5.4,11.4,8.6) if j==0 else(-4.35,4.35,8.6,8.6); o+=[('goc' if j==0 else 'song',cn_(*f(d[0]),d[2],14.5,g)),('song',cn_(*f(d[1]),d[3],14.2,g))]
    return o
def vic():
    V=vic_(); M,T,S,rng=moi_(*[p for _,p in V],seed=52); vl=M.vl; KEM=vl('tuongVic','#ddd5c4'); NG=vl('ngoiVic','#83827c'); TR=vl('phaoTrang','#f0ece2'); K=vl('kinhVic','#50626b',8); w,H=2.9,3.5
    L=M.p('vC'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),KEM); L.tu((-.62,-.04,.55),(.62,-.04,.55),(.62,-.04,2.75),(-.62,-.04,2.75),K,.9); L.hop(0,-.1,2.75,1.6,.2,.25,TR); L.hop(0,-.08,H-.2,w,.2,.22,TR)
    L=M.p('vB'); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),KEM); L.tu((-.8,-.04,.1),(.8,-.04,.1),(.8,-.04,2.75),(-.8,-.04,2.75),K,.9); L.hop(0,-.5,-.1,2.2,1,.2,TR,day=True); L.tu((-1.1,-1,.1),(1.1,-1,.1),(1.1,-1,1),(-1.1,-1,1),T['LAN']); L.hop(0,-.08,H-.2,w,.2,.22,TR)
    D=U([p for _,p in V])
    for k,(t,p) in enumerate(V):
        che=D.difference(p.buffer(.3)); thap(M,p,0,3,H,lambda i,q,nk,f,n,g:'vB' if f and (q+i+k)%3==0 else 'vC',w,None,None,che); z=3*H; q=orient(p.buffer(-1.7,join_style=2)); thap(M,q,z,1,3.1,lambda *_:'vC',w,None,None,che); S.phang(p,z+.02,TR); S.vach(p.buffer(.1,join_style=2),z-.2,z+.9,TR)
        r=orient(q.buffer(.55,join_style=2).minimum_rotated_rectangle); c=list(r.exterior.coords)[:4]; C=r.centroid; z+=3.1; n_=[(C.x+(x-C.x)*.42,C.y+(y-C.y)*.42) for x,y in c]
        for i in range(4): j=(i+1)%4; S.tu((*c[i],z),(*c[j],z),(*n_[j],z+2.7),(*n_[i],z+2.7),NG)
        S.phang(lo(*n_),z+2.7,NG)
    for c in VIC:
        x0,y0,x1,y1=*c[0],*c[3]; q=cn_((x0+x1)/2+3,(y0+y1)/2-4,math.hypot(x1-x0,y1-y0)+22,20,GRX); S.phang(q.difference(D.buffer(.2)),.08,T['CO']); rai_cay(M,q,46,rng,(3,6.5),tranh=D.buffer(1.2),ten=('cay','cay2','buiCay')); 
    for a_,b_ in(((-718,1428),(-655,1370)),): ho(M,cn_((a_[0]+b_[0])/2+2,(a_[1]+b_[1])/2-3,66,5,GRX),.15,T['LAT'],T['NUOC'])
    cv=lo((-748,1244),(-566,1432),(-548,1414),(-730,1226)); S.phang(cv,.09,T['CO']); S.phang(duong([(-742,1236),(-560,1424)],3,8),.14,T['LAT']); rai_cay(M,cv,70,rng,(4,8),ten=('dua','cay','cay2')); bong_ng(M,cv,30,rng); return M,dict(v=V)
# ================================================================ GRAND MARINA
NGM=None
def gm_bao():
    j=json.load(open(f'{GOC_}/grand-marina-sa-ban/mat-bang.json')); f=lambda q:don(orient(Polygon([(-762+x-480,1447-(y-270)) for x,y in q])).buffer(0),.8); return dict(sea=f(j['l4a']['bao'][0]['dinh']),l4b=f(j['tk']['bao'][0]['dinh']),cove=f(j['tk']['bao'][1]['dinh']),lagoon=f(j['tk']['bao'][2]['dinh']),lake=f(j['l5']['bao'][0]['dinh']),lake2=f(j['l5']['bao'][1]['dinh']))
import os
GOC_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools')
def gm():
    B=gm_bao(); M,T,S,rng=moi_(*B.values(),seed=53); vl=M.vl; X=vl('kinhGM','#36474f',8); KH=vl('khungGM','#2d3033'); DO=vl('dongGM','#a98452'); XL=vl('kinhLake','#5b8596',8); XA=vl('xamLake','#6d7678'); w=3.7
    HS=180.3/47; HL=176.4/47; HG=179.2/45
    o_nhe(M,'sK',w,HS,X,KH,DO); o_mat(M,'sB',w,HS,X,DO,KH,T['LAN'],sau=.7); o_nhe(M,'lK',w,HL,XL,XA,XA); o_mat(M,'lB',w,HL,XL,XA,XA,T['LAN'],sau=.9); o_nhe(M,'gK',w,HG,X,KH,DO); o_mat(M,'gB',w,HG,X,DO,KH,T['LAN'],sau=.7)
    sea=gom(B['sea'],B['l4b'])
    pt=lambda K,Bn:lambda i,k,nk,f,n,g:Bn if nk>=3 and ((k*5+f//9*3+i)%5==0) else K
    thap(M,sea,0,46,HS,pt('sK','sB'),w,T['LAT'],KH); z=46*HS; S.phang(sea,z+.03,T['LAT']); ho(M,orient(cn_(-812,1412,58,6.5,47.2).intersection(sea.buffer(-1))),z,T['TRANG'],T['NUOC']); S.vach(sea.buffer(.1),z,z+2,X); tum_(S,sea,z,4.2,KH,-7)
    for P,n,H,a in((B['cove'],46,HS,'s'),(B['lagoon'],44,HG,'g')): thap(M,P,0,n,H,pt(a+'K',a+'B'),w,T['LAT'],KH); z=n*H; mai_ho(M,T,S,P,z,rng,vien=KH); S.vach(P.buffer(-.3,join_style=2),z+3.2,z+H,KH)
    thap(M,B['lake'],0,19,HL,pt('lK','lB'),w,T['LAT'],XA); thap(M,B['lake2'],19*HL,26,HL,pt('lK','lB'),w,T['LAT'],XA); z=45*HL; mai_ho(M,T,S,B['lake2'],z,rng,vien=XA); q=B['lake2']; S.vach(q.buffer(-.4),z+3.4,z+2*HL,XA,.9); S.phang(q.buffer(-.4).difference(q.buffer(-2.2)),z+2*HL-.3,DO)
    cv=lo((-816,1470),(-776,1504),(-747,1479),(-717,1450),(-736,1421),(-757,1401),(-766,1408)); dock=lo((-772,1500),(-749,1478),(-741,1455),(-737,1424),(-755,1403),(-764,1412)); S.phang(cv.difference(dock),.1,T['GACH']); S.khoi(dock.buffer(.8).difference(dock),0,.5,T['BT']); S.phang(dock,.12,T['NUOC']); CU=vl('senDong','#a5694a')
    for x,y,r in((-784,1487,5.5),(-786,1475,5.5),(-791,1455,5.5),(-781,1443,5.2),(-765,1472,3.6),(-764,1463,4.4),(-760,1454,3.2),(-755,1423,7.5),(-752,1433,3.2),(-735,1450,5)):
        S.ong([(x,y,0),(x,y,4.2)],.28,CU,6); t=np.linspace(0,TAU,33); S.luoi([[(x,y,4.0)]*33,[(x+r*.55*math.cos(q),y+r*.55*math.sin(q),4.4) for q in t],[(x+r*(1+.09*math.cos(q*8))*math.cos(q),y+r*(1+.09*math.cos(q*8))*math.sin(q),5.4) for q in t]],CU); S.luoi([[(x+r*(1+.09*math.cos(q*8))*math.cos(q),y+r*(1+.09*math.cos(q*8))*math.sin(q),5.4) for q in t],[(x+r*.55*math.cos(q),y+r*.55*math.sin(q),4.4) for q in t],[(x,y,4.0)]*33],CU,.7)
    D=U([sea,B['cove'],B['lagoon'],B['lake']]); lo_=lo((-920,1318),(-830,1405),(-800,1470),(-770,1530),(-742,1535),(-700,1488),(-770,1408),(-872,1276)); quanh(M,T,S,lo_,D.union(cv),rng,130,5,False); rai_cay(M,cv.difference(dock.buffer(1)),16,rng,(3,6)); bong_ng(M,cv.difference(dock.buffer(1)),40,rng); ho(M,cn_(-706,1478,16,6,47),.2,T['TRANG'],T['NUOC']); return M,dict(b=B,sea=sea,z=(180.3,176.4,HG*45,180.3))
def mct():
    P=cn_(-957.5,1063,47.5,34,50); de=lo((-917,1131),(-888,1099),(-960,1028),(-990,1058)); M,T,S,rng=moi_(P,de,seed=54); vl=M.vl; X=vl('kinhMCT','#7f9fae',8); KH=vl('khungMCT','#4a555b'); VA=vl('vangMCT','#c5a36b'); TR=vl('trangMCT','#dfe0dc'); AM=vl('kinhAm','#c9a36a',8); w,H=3.6,4.25
    o_nhe(M,'mK',w,H,X,KH,KH); o_nhe(M,'mD',4.5,5,AM,TR,VA); o_mat(M,'mV',w,H,X,VA,TR,T['LAN'],sau=2.1)
    thap(M,de,0,5,5,lambda *_:'mD',4.5,T['LAT'],TR); S.vach(de.buffer(1.6,join_style=2),4.6,5.6,VA); S.phang(de.buffer(1.6,join_style=2),4.6,VA); san_vuon(M,de,25,T,rng,P,46)
    thap(M,P,25,30,H,lambda *_:'mK',w,T['LAT'],KH); z=25+30*H; Q=orient(P.buffer(-2.4,join_style=2)); thap(M,Q,z,9,H,lambda i,k,nk,f,n,g:'mV' if f%3==0 else 'mK',w,None); [S.phang(P.difference(Q),z+f*H+.05,TR) or S.vach(P,z+f*H-.35,z+f*H+.15,VA) or rai_cay(M,P.buffer(-.6).difference(Q.buffer(.3)),16,rng,(1.2,2.4),z+f*H,ten=('buiCay',)) for f in(0,3,6)]
    z+=9*H; thap(M,P,z,7,H,lambda *_:'mK',w,T['LAT'],KH); z+=7*H; Q=orient(P.buffer(-3,join_style=2)); thap(M,Q,z,2,H,lambda *_:'mV',w,T['LAT'],VA); mai_xanh(M,Q,z+2*H,T,rng,14); S.vach(P.buffer(-.5,join_style=2),z,240,X,.95); zz=z; dinh(M,orient(P.buffer(-.4,join_style=2)),240,2.5,KH,2.4)
    lo_=lo((-912,1142),(-874,1098),(-965,1005),(-1000,1000),(-1030,1040),(-985,1082)); D=P.union(de); quanh(M,T,S,lo_,D,rng,60,4,False); g=vung([(-998,1033),(-985,1027),(-1000,1012),(-1010,1016),(-1008,1026)]); S.khoi(g.buffer(2.2),0,.6,TR); S.phang(g,.62,T['KINH']); [S.phang(cn_(-1000+k*3.1,1022-k*2.7,.8,34,48),.13,T['GACH']) for k in(-9,-8,-7,-6,6,7,8,9)]; bong_ng(M,lo_.difference(D.buffer(1)),40,rng); return M,dict(p=P,de=de)
# ================================================================ MARQ, ONE CENTRAL, SUNWAH
def sb(t,X,Y,k,i): j=json.load(open(f'{GOC_}/{t}-sa-ban/mat-bang.json')); return orient(Polygon([(X+x-480,Y-(y-270)) for x,y in j[k]['bao'][i]['dinh']]).buffer(0))
def marq():
    A,B=[don(sb('the-marq',-1911,1619,k,0),.9) for k in 'ab']; CA,CB=[sb('the-marq',-1911,1619,k,3) for k in 'ab']; M,T,S,rng=moi_(A,B,seed=55); vl=M.vl; X=vl('kinhMarq','#3e4d57',8); DO=vl('dongMarq','#7c5f4d'); BE=vl('beMarq','#c3b5a1'); DA=vl('daMarq','#58534d'); w,H=3.5,3.5
    o_mat(M,'qB',w,H,X,BE,DO,T['LAN'],sau=1); o_mat(M,'qK',w,H,X,BE,DO); o_nhe(M,'qS',4.2,H*1.6,vl('kinhAm','#c9a36a',8),DA,DA); L=M.p('qD'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),DO); L.tu((-a*.5,-.04,.8),(a*.5,-.04,.8),(a*.5,-.04,2.6),(-a*.5,-.04,2.6),X); L.tu((-a,-.04,H-.35),(a,-.04,H-.35),(a,-.04,H),(-a,-.04,H),BE)
    z0=H*1.6
    for P,C in((A,CA),(B,CB)): thap(M,P,0,1,z0,lambda *_:'qS',4.2,None); S.vach(P.buffer(.3,join_style=2),z0-.6,z0+.2,DO); thap(M,P,z0,24,H,lambda i,k,nk,f,n,g:'qD' if nk<=2 or k in(0,) and nk>4 else 'qB' if (k//2+i)%2 else 'qK',w,T['LAT'],BE); z=z0+24*H; C=orient(C.intersection(P.buffer(.1))); q=orient(C.buffer(-1.5)); S.vach(q,z,z+3.4,X); S.khoi(C,z+3.4,z+4.2,DO); mai_xanh(M,C,z+4.2,T,rng,10); rai_cay(M,P.buffer(-1).difference(C),12,rng,(1.5,3),z,ten=('buiCay','cay'))
    hb_=cn_(-1939,1639,24,5,-46); z=z0+24*H+.05; ho(M,orient(hb_.intersection(A.buffer(-1.2))),z,T['TRANG'],T['NUOC']) if hb_.intersection(A.buffer(-1.2)).area>30 else None
    lo_=orient(U([A,B]).convex_hull.buffer(5)); quanh(M,T,S,lo_,U([A,B]),rng,50,3,False); bong_ng(M,lo_.difference(U([A,B]).buffer(1)),16,rng); return M,dict(a=A,b=B,z=z0+25.2*H)
def one():
    D_,W_,De=[don(sb('one-central',-1987,-261,k,0),.5) for k in('dong','tay','de')]; M,T,S,rng=moi_(D_,W_,De,seed=56); vl=M.vl; X=vl('kinhOne','#8fa9bb',8); X2=vl('kinhOne2','#5d6e7a',8); KH=vl('khungOne','#c6ccd0'); DE=vl('denOne','#23272a'); SA=vl('hopSang','#dbe6ec',8); w=3.8; HD=212/47; HW=235/56
    for t,k,H in(('wK',X,HW),('wD',DE,HW),('eK',X2,HD),('eD',DE,HD)): o_nhe(M,t,w,H,k,KH if k!=DE else DE,KH if k!=DE else DE)
    o_nhe(M,'dK',5,5,vl('kinhDe','#d9c29a',8),KH,KH); thap(M,De,0,7,5,lambda *_:'dK',5,T['LAT'],KH); san_vuon(M,De,35,T,rng,U([D_,W_]).buffer(1),50)
    # thap tay: than duoi, dai den, khoi tren lui lech
    n1,n2=30,56-7; f0=math.ceil(35/HW); thap(M,W_,35,n1,HW,lambda i,k,nk,f,n,g:'wD' if f in(21,22,23,24) else 'wK',w,T['CO'],KH); z=35+n1*HW; rai_cay(M,W_.buffer(-1.5),14,rng,(2,4),z,ten=('cay','buiCay')); c=W_.centroid; Q=orient(affinity.rotate(affinity.scale(W_,.84,.84,origin=c),9,origin=c)); m=int((235-z)/HW)
    thap(M,Q,z,m,HW,lambda i,k,nk,f,n,g:'wK',w,T['LAT'],KH); zt=z+m*HW; S.vach(Q,zt,zt+6,X); b=affinity.scale(Q,.5,.62,origin=list(Q.exterior.coords)[2]).buffer(1.6,join_style=2); S.khoi(orient(b),z+4*HW,z+9*HW,SA,KH)
    # thap dong: hop kinh sang nho ra
    m=int((212-35)/HD); thap(M,D_,35,m,HD,lambda i,k,nk,f,n,g:'eD' if f in(14,15) else 'eK',w,T['LAT'],KH); ze=35+m*HD; S.vach(D_,ze,ze+6,X2); q=orient(affinity.scale(D_,.62,1.12,origin=list(D_.exterior.coords)[0]).buffer(1.8,join_style=2)); S.khoi(q,35+23*HD,35+28*HD,SA,KH); S.phang(q,35+23*HD,KH)
    lo_=lo((-2072,-250),(-1932,-188),(-1900,-222),(-2018,-335),(-2036,-318)); quanh(M,T,S,lo_,De,rng,40,3); return M,dict(d=D_,w=W_,de=De,z=(ze+6,zt+6))
def sunw():
    f=lambda k,i:don(sb('sunwah-pearl',147,1740,k,i),.8); De,WH,SH,GH,G2=f('w',0),f('w',1),f('s',0),f('g',0),f('g',1); M,T,S,rng=moi_(De,seed=57); vl=M.vl; X=vl('kinhSunw','#4f8099',8); TR=vl('trangSunw','#e4e6e4'); XA=vl('xamSunw','#8c979c'); w,H=3.5,3.26; z0=21.3
    o_nhe(M,'pK',w,H,X,TR,TR); o_mat(M,'pB',w,H,X,TR,TR,T['LAN'],sau=1.1); L=M.p('pD'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),TR); L.tu((-.45,-.04,.8),(.45,-.04,.8),(.45,-.04,2.4),(-.45,-.04,2.4),X); o_nhe(M,'pS',4.2,z0/5,vl('kinhDe','#8fb0bb',8),TR,XA)
    c3=U([WH,SH,GH]); thap(M,De,0,5,z0/5,lambda *_:'pS',4.2,T['DA'],TR); san_vuon(M,De,z0,T,rng,c3,90); hbo=vung([(141,1762),(158,1766),(166,1752),(180,1722),(172,1716),(158,1740),(150,1755)]); ho(M,orient(hbo.difference(c3.buffer(2))),z0+.1,T['TRANG'],T['NUOC'])
    pt=lambda i,k,nk,f,n,g:'pB' if nk>=2 and (k*3+i)%4==1 else 'pD' if nk==1 and i%3==0 else 'pK'
    for P,n in((WH,44),(SH,39),(GH,39)): thap(M,P,z0,n,H,pt,w,T['LAT'],TR); tum_(S,P,z0+n*H,4,XA,-6)
    thap(M,G2,z0+39*H,5,H,pt,w,T['LAT'],TR); c=G2.centroid; z=z0+44*H; t=np.linspace(0,TAU,37); S.khoi(orient(c.buffer(7.5,24).difference(c.buffer(6.4,24))),z+.2,z+.7,T['VANG']); S.phang(c.buffer(6.4,24),z+.25,XA); rai_cay(M,GH.difference(G2.buffer(1)).buffer(-1.5),26,rng,(1.5,3.2),z0+39*H,ten=('cay','buiCay'))
    lo_=lo((78,1772),(130,1800),(190,1800),(252,1712),(205,1672),(126,1655)); quanh(M,T,S,lo_,De,rng,120,6,False); bong_ng(M,lo_.difference(De.buffer(1)),24,rng); return M,dict(w=WH,s=SH,g=GH,de=De,z=(164.7,148.4))
# ================================================================ GRAND MANHATTAN, LANCASTER
def gmh_():
    K=khung((794,300),(-2382,-978.5),.1747,-49); A1=K((565,240),(690,240),(690,236),(900,236),(900,240),(1023,240),(1023,354),(955,354),(955,361),(845,361),(845,354),(742,354),(742,361),(686,361),(686,354),(565,354)); A2=K((313,213),(441,213),(441,452),(313,452)); A3=K((313,473),(441,473),(441,585),(656,585),(656,705),(313,705)); return K,A1,A2,A3
def gmh():
    K,A1,A2,A3=gmh_(); d1=K(*hcn(311,211,560,240),(560,705),(311,705)) if 0 else K((311,211),(562,211),(562,585),(658,585),(658,707),(311,707)); d2=K(*hcn(562,236,1025,402)); M,T,S,rng=moi_(A1,A2,A3,seed=58); vl=M.vl; X=vl('kinhGMH','#46606b',8); XA=vl('xamGMH','#5a5f63'); TR=vl('trangGMH','#dcdcd6'); XL=vl('kinhAvani','#3f8f8c',8); AM=vl('kinhAm','#c9a36a',8); w,H=3.5,3.3
    o_nhe(M,'hK',w,H,X,XA,TR); o_mat(M,'hB',w,H,X,TR,TR,T['LAN'],sau=1.3); o_nhe(M,'hV',3.4,3.7,XL,XA,TR); o_nhe(M,'hS',4.5,4.8,AM,XA,XA); L=M.p('hD'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),XA); L.tu((-.3,-.04,0),(.3,-.04,0),(.3,-.04,H),(-.3,-.04,H),TR)
    thap(M,d1,0,2,4.8,lambda *_:'hS',4.5,None); thap(M,d1,9.6,4,3.7,lambda *_:'hV',3.4,T['DA'],TR); z=24.4; thap(M,d2,0,2,4.8,lambda *_:'hS',4.5,T['DA'],TR); q=K(*hcn(565,238,1023,361)); thap(M,q,9.6,4,3.7,lambda *_:'hV',3.4,None)
    san_vuon(M,d1,z,T,rng,U([A2,A3]),46); hbo=K(*hcn(482,348,548,570)); ho(M,hbo,z+.1,T['TRANG'],T['NUOC']); ho(M,K(*hcn(463,262,548,322)),z+.1,T['TRANG'],T['NUOC'])
    for P,n in((A1,32),(A2,32),(A3,32)):
        thap(M,P,z,n,H,lambda i,k,nk,f,nn,g:'hD' if nk<=2 else 'hB' if k%3==1 else 'hK',w,T['MAI'],TR); zt=z+n*H; dinh(M,orient(P.buffer(-.2,join_style=2)),zt,4,TR,2.2); tum_(S,P,zt,4,XA,-5.5)
    cv=K((565,405),(1050,405),(1050,585),(660,585),(660,570),(565,570)); S.phang(cv,.08,T['DA']); [S.phang(K(*hcn(*b)),.14,T['CO']) for b in((628,445,698,500),(750,440,850,490),(855,425,905,520),(925,440,1010,512),(575,510,735,525),(750,512,900,530))]; S.phang(K(*hcn(1012,453,1034,540)),.14,T['NUOC']); rai_cay(M,cv.buffer(-2),60,rng,(3.5,7),ten=('dua','cay','cay2')); bong_ng(M,cv,46,rng)
    lo_=K(*hcn(285,205,1062,728)); D=U([d1,d2,cv]); S.phang(lo_.difference(D.buffer(.4)).difference(K(*hcn(700,585,1062,728))),.05,T['LAT']); viahe(M,LineString(K(*hcn(290,215,1055,720)).exterior.coords),9,rng,D.buffer(1.5)); return M,dict(a=[A1,A2,A3],z=zt+4)
def khLi(px,py): L=(.47,.883); Up=(.883,-.47); s=.1524; u,v=(1285-px)*s,(250-py)*s; return -363+u*L[0]+v*Up[0],-1609+u*L[1]+v*Up[1]
def li_(): R=lambda x0,y0,x1,y1:orient(Polygon([khLi(*q) for q in hcn(x0,y0,x1,y1)])); return R,R(557,291,990,417),R(1108,333,1236,705),R(990,305,1236,400),R(752,478,933,693)
def lli():
    R,A,B,N,O=li_(); M,T,S,rng=moi_(A,B,O,seed=59); vl=M.vl; X=vl('kinhLin','#5b6c78',8); NA=vl('nauLin','#8d7a69'); BE=vl('beLin','#c9bba6'); XO=vl('kinhVP','#8aa3ac',8); w,H=3.5,3.4
    o_mat(M,'iB',w,H,X,BE,BE,T['LAN'],sau=.8); L=M.p('iC'); a=w/2
    L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),BE); L.tu((-a*.62,-.04,.5),(a*.62,-.04,.5),(a*.62,-.04,2.8),(-a*.62,-.04,2.8),X,.9); L.tu((-a,-.12,H-.3),(a,-.12,H-.3),(a,-.12,H),(-a,-.12,H),NA)
    L=M.p('iN'); L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),NA); L.tu((-a*.6,-.04,.5),(a*.6,-.04,.5),(a*.6,-.04,2.8),(-a*.6,-.04,2.8),X,.9); o_nhe(M,'iO',4,4,XO,BE,BE)
    chan=gom(A,N,B); z0=5+7*H; thap(M,chan,0,1,5,lambda *_:'iO',4,None); thap(M,chan,5,7,H,lambda *_:'iN',w,T['DA'],BE); san_vuon(M,chan,z0,T,rng,U([A,B]),14)
    for P,n in((A,39),(B,38)):
        z=z0; q=P
        for m,co in((22,1.3),(5,1.6),(n-35,0)): thap(M,q,z,m,H,lambda i,k,nk,f,nn,g:'iB' if nk>3 and (k*3+i)%5==1 else 'iC',w,T['LAT'],BE); z+=m*H; e=q; q=orient(q.buffer(-co,join_style=2)) if co else q
        tum_(S,e,z,5,BE,-3.4); zt=z+5
    thap(M,O,0,8,4,lambda *_:'iO',4,T['LAT'],BE); ho(M,R(770,515,858,678),32,T['TRANG'],T['NUOC']); rai_cay(M,O.buffer(-1),12,rng,(1.5,3),32,ten=('buiCay','dua')); cv=R(950,470,1100,700); S.phang(cv,.1,T['CO']); ho(M,R(1035,627,1095,655),.15,T['LAT'],T['NUOC']); D=U([chan,O]); lo_=R(690,245,1290,745); quanh(M,T,S,lo_,D,rng,80,4,False); bong_ng(M,lo_.difference(D.buffer(1)),20,rng); return M,dict(a=A,b=B,o=O,z=zt)
LGR=(.30,.954); LGU=(-.954,.30)
def lgF(C,V,s=.45,o=(0,0)): return orient(Polygon([(C[0]+s*((x-o[0])*LGR[0]+(o[1]-y)*LGU[0]),C[1]+s*((x-o[0])*LGR[1]+(o[1]-y)*LGU[1])) for x,y in V]).buffer(0))
def lg_():
    A=lgF((-3236,-847),[(363,470),(385,470),(385,467),(398,467),(398,470),(477,470),(477,524),(465,524),(465,531),(440,531),(440,526),(372,526),(372,517),(363,517),(363,505),(396,505),(396,490),(363,490)],o=(420,531)); B=lgF((-3227,-900),[(282,505),(300,505),(300,516),(313,516),(313,526),(343,526),(343,536),(346,548),(344,590),(341,602),(326,602),(326,578),(300,578),(300,602),(284,602),(284,572),(280,560)],o=(313,602)); C=lgF((-3284,-875),[(299,422),(314,422),(314,427),(322,427),(322,422),(342,422),(342,497),(299,497)],s=.46,o=(321,459)); return A,B,C
def lle():
    A,B,C=lg_(); de=lo((-3268,-797),(-3246,-800),(-3224,-826),(-3203,-834),(-3205,-868),(-3221,-882),(-3216,-894),(-3222,-924),(-3234,-926),(-3280,-908),(-3308,-893),(-3314,-862),(-3290,-840)); de=orient(U([de,A.buffer(1),B.buffer(1),C.buffer(1)]).buffer(-4).buffer(4)); M,T,S,rng=moi_(de,seed=60); vl=M.vl; X=vl('kinhLeg','#4a5a66',8); DE=vl('denLeg','#33373b'); TR=vl('trangLeg','#d5d6d3'); CU=vl('dongLeg','#b8704f'); w,H=3.4,3.45
    o_nhe(M,'yK',w,H,X,DE,DE); o_mat(M,'yB',w,H,X,DE,TR,T['LAN'],sau=1.1); L=M.p('yD'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),DE); [L.tu((x-.12,-.05,0),(x+.12,-.05,0),(x+.12,-.05,H),(x-.12,-.05,H),TR) for x in(-1.1,.6)]; o_mat(M,'yS',4.6,5,vl('kinhAm','#c9a36a',8),CU,DE,lam=2,LAM=CU)
    thap(M,de,0,5,5,lambda i,k,nk,f,n,g:'yS',4.6,T['DA'],CU); z=25; san_vuon(M,de,z,T,rng,U([A,B,C]),60); hbo=lo((-3217,-836),(-3206,-839),(-3208,-864),(-3222,-877),(-3228,-872)); ho(M,orient(hbo.intersection(de.buffer(-1.5)).difference(A.buffer(2))),z+.1,T['TRANG'],T['NUOC']); zs=[]
    for P,n in((A,33),(B,33),(C,33)):
        thap(M,P,z,n,H,lambda i,k,nk,f,nn,g:'yD' if nk<=3 or f in(14,) else 'yB' if (k+i)%3==1 else 'yK',w,T['LAT'],DE); zt=z+n*H; zs.append(zt+7); q=orient(P.buffer(-.2,join_style=2))
        if P is not A: dinh(M,q,zt,7,TR,1.7); tum_(S,P,zt,4,DE,-5)
        else: ho(M,orient(lgF((-3236,-847),[(405,520),(470,520),(470,508),(405,508)],o=(420,531)).intersection(P.buffer(-1))),zt,T['TRANG'],T['NUOC']); tum_(S,P,zt,5,DE,-8); rai_cay(M,P.buffer(-1.5),18,rng,(1.5,3),zt,ten=('dua','buiCay'))
    lo_=orient(de.convex_hull.buffer(7)); quanh(M,T,S,lo_,de,rng,46,3,False); bong_ng(M,lo_.difference(de.buffer(1)),20,rng); return M,dict(a=A,b=B,c=C,de=de,z=zs)
CUMO=dict(marq=marq,gm=gm,mct=mct,gr=gr,vic=vic,one=one,sunw=sunw,gmh=gmh,lli=lli,lle=lle)
def khoi_():
    r=lambda v:round(float(v),2); out={}; tam={}; d={}
    hop=lambda P,O,z0,z1:(lambda q,e:[r(q.centroid.x-O[0]),r(q.centroid.y-O[1]),r(e[2]),r(P.area/e[2]) if P.area/q.area<.8 else r(q.area/e[2]),r(math.degrees(e[3])),r(z0),r(z1)])(*(lambda q:(q,max(canh(q),key=lambda t:t[2])))(orient(P.minimum_rotated_rectangle)))
    def muc(id_,ds_,mau): c=U([p for t in ds_ for p in t[2]]).envelope.centroid; O=(c.x,c.y); out[id_]=dict(ll=nguoc(*O),toa=[dict(ten=t[0],nhan=t[0],tang=t[1],mau=mau,hop=[hop(p,O,t[4] if len(t)>4 else 0,t[3]) for p in t[2]]) for t in ds_])
    for k,f in CUMO.items(): M,d[k]=f(); tam[k]=([round(M.tam[0],1),round(540-M.tam[1],1)],round(max(math.hypot(q[0]-M.tam[0],q[1]-M.tam[1]) for t in M.th.values() for q in t)))
    X=[.60,.72,.80]; N=[.45,.40,.36]; G=[.80,.76,.70]; b=d['gm']['b']
    muc('the-marq',[('Tháp A',26,[d['marq']['a']],d['marq']['z']),('Tháp B',26,[d['marq']['b']],d['marq']['z'])],G)
    muc('grand-marina-saigon',[('Lake',47,[b['lake']],176.4),('Sea',47,[b['sea'],b['l4b']],180.3),('Cove',47,[b['cove']],180.3),('Lagoon',45,[b['lagoon']],179.2),('Marina Central',55,[d['mct']['p'],d['mct']['de']],240)],N); out['grand-marina-saigon']['toa'][-1]['hop'][1][-1]=25
    g=d['gr']; muc('vinhomes-golden-river',[(f'Aqua {i+1}',n,[g['a'][i]],g['z'][i]) for i,n in enumerate((50,50,42,36))]+[('Lux 6',50,[g['l']],g['z'][4]),('The Victoria',4,[p for _,p in d['vic']['v']],15)],X)
    o=d['one']; muc('one-central-saigon',[('Tháp Tây',56,[o['w']],235),('Tháp Đông',47,[o['d']],r(o['z'][0])),('Khối đế',7,[o['de']],35)],X)
    s=d['sunw']; muc('sunwah-pearl',[('White House',50,[s['w']],164.7),('Silver House',45,[s['s']],148.4),('Golden House',50,[s['g']],164.7),('Khối đế',6,[s['de']],21.3)],X)
    h=d['gmh']; muc('the-grand-manhattan',[(f'A{i+1}',38,[p] if i<2 else [p],h['z']) for i,p in enumerate(h['a'])],X)
    l=d['lli']; muc('lancaster-lincoln',[('Tháp A',39,[l['a']],l['z']+3.4),('Tháp B',38,[l['b']],l['z']),('Khối văn phòng',8,[l['o']],32)],G)
    l=d['lle']; muc('lancaster-legacy',[('Aristo',38,[l['a']],l['z'][0]),('Belve',38,[l['b']],l['z'][1]),('Celes',38,[l['c']],l['z'][2]),('Khối đế',5,[l['de']],25)],N)
    print(json.dumps(dict(khoi=out,tam=tam),ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='khoi': khoi_()
    else: CUMO[sys.argv[1]]()[0].xuat(sys.argv[2])
