"""Vung Old Money tren nen Thu Thiem: The Marq, Grand Marina (Lake, Sea, Cove, Lagoon, Marina Central), Vinhomes Golden River (Aqua, Lux 6, The Victoria), One Central, The Grand Manhattan, hai Lancaster, Sunwah Pearl.
Chan nha: Marq, Grand Marina, One Central, Sunwah lay bao trong sa ban rieng; con lai lay mat bang tang dien hinh, dat theo duong bao nha OpenStreetMap va anh ve tinh Esri z19.
Do nghieng anh z19 (mai lech so voi chan, moi met cao): Ba Son phia tay (-.22,+.28), Ba Son phia dong va Sunwah (0,-.18), Co Giang (-.24,+.30), Nguyen Trai (-.21,+.22).
Golden River, Marq, Sunwah, Grand Manhattan, hai Lancaster dung trong old_money_moi.py; tep nay giu chan nha va ham chung.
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
def gr(): import old_money_moi; return old_money_moi.gr()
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
def gm(): import grand_marina; return grand_marina.gm()      # dung lai theo anh ve tinh va phoi canh
def mct(): import grand_marina; return grand_marina.mct()
# ================================================================ MARQ, ONE CENTRAL, SUNWAH
def sb(t,X,Y,k,i): j=json.load(open(f'{GOC_}/{t}-sa-ban/mat-bang.json')); return orient(Polygon([(X+x-480,Y-(y-270)) for x,y in j[k]['bao'][i]['dinh']]).buffer(0))
def marq(): import old_money_moi; return old_money_moi.marq()
def one(): import one_central; return one_central.one()       # xem one_central.py
def sunw(): import old_money_moi; return old_money_moi.sunw()
# ================================================================ GRAND MANHATTAN, LANCASTER
def gmh_():
    K=khung((794,300),(-2382,-978.5),.1747,-49); A1=K((565,240),(690,240),(690,236),(900,236),(900,240),(1023,240),(1023,354),(955,354),(955,361),(845,361),(845,354),(742,354),(742,361),(686,361),(686,354),(565,354)); A2=K((313,213),(441,213),(441,452),(313,452)); A3=K((313,473),(441,473),(441,585),(656,585),(656,705),(313,705)); return K,A1,A2,A3
def gmh(): import old_money_moi; return old_money_moi.gmh()
def khLi(px,py): L=(.47,.883); Up=(.883,-.47); s=.1524; u,v=(1285-px)*s,(250-py)*s; return -363+u*L[0]+v*Up[0],-1609+u*L[1]+v*Up[1]
def li_(): R=lambda x0,y0,x1,y1:orient(Polygon([khLi(*q) for q in hcn(x0,y0,x1,y1)])); return R,R(557,291,990,417),R(1108,333,1236,705),R(990,305,1236,400),R(752,478,933,693)
def lli(): import old_money_moi; return old_money_moi.lli()
LGR=(.30,.954); LGU=(-.954,.30)
def lgF(C,V,s=.45,o=(0,0)): return orient(Polygon([(C[0]+s*((x-o[0])*LGR[0]+(o[1]-y)*LGU[0]),C[1]+s*((x-o[0])*LGR[1]+(o[1]-y)*LGU[1])) for x,y in V]).buffer(0))
def lg_():
    A=lgF((-3236,-847),[(363,470),(385,470),(385,467),(398,467),(398,470),(477,470),(477,524),(465,524),(465,531),(440,531),(440,526),(372,526),(372,517),(363,517),(363,505),(396,505),(396,490),(363,490)],o=(420,531)); B=lgF((-3227,-900),[(282,505),(300,505),(300,516),(313,516),(313,526),(343,526),(343,536),(346,548),(344,590),(341,602),(326,602),(326,578),(300,578),(300,602),(284,602),(284,572),(280,560)],o=(313,602)); C=lgF((-3284,-875),[(299,422),(314,422),(314,427),(322,427),(322,422),(342,422),(342,497),(299,497)],s=.46,o=(321,459)); return A,B,C
def lle(): import old_money_moi; return old_money_moi.lle()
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
    o=d['one']; muc('one-central-saigon',[('Tháp Tây',56,[o['manh'],o['canh']],235),('Tháp Đông',47,[o['d']],225),('Khối đế',7,[o['de']],55.4)],X); out['one-central-saigon']['toa'][0]['hop'][1][-1]=136
    s=d['sunw']; muc('sunwah-pearl',[('White House',50,[s['w']],164.7),('Silver House',45,[s['s']],148.4),('Golden House',50,[s['g']],164.7),('Khối đế',6,[s['de']],21.3)],X)
    h=d['gmh']; muc('the-grand-manhattan',[(f'A{i+1}',38,[p] if i<2 else [p],h['z']) for i,p in enumerate(h['a'])],X)
    l=d['lli']; muc('lancaster-lincoln',[('Tháp A',39,[l['a']],l['z']+3.4),('Tháp B',38,[l['b']],l['z']),('Khối văn phòng',8,[l['o']],32)],G)
    l=d['lle']; muc('lancaster-legacy',[('Aristo',38,[l['a']],l['z'][0]),('Belve',38,[l['b']],l['z'][1]),('Celes',38,[l['c']],l['z'][2]),('Khối đế',5,[l['de']],25)],N)
    print(json.dumps(dict(khoi=out,tam=tam),ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='khoi': khoi_()
    else: CUMO[sys.argv[1]]()[0].xuat(sys.argv[2])
