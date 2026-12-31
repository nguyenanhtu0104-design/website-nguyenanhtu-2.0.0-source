import warnings; warnings.filterwarnings("ignore",category=DeprecationWarning)
"""San bay Long Thanh khi hoan chinh: 4 duong cat ha canh, 4 nha ga, theo tong mat bang giai doan tong the cua ACV.
He rieng: u doc duong bang so 1 ve dong bac, v vuong goc ve tay bac, goc giua duong bang 1 (do tren anh ve tinh: duong bang 1, nha ga T1 co that). Met.
Duong bang 1 v=0, duong bang 2 v=403, truc duong giua v=-1308, duong bang 3 v=-2616, duong bang 4 v=-3019. T1 (u=-779) dung hinh mai do tren anh ve tinh; T2, T3, T4 theo cung mau, chua co thiet ke.
Cum: nen (mat dat, duong bang, duong lan, vach son), t1..t4 (nha ga, san do, may bay, canh quan), tay, dong, nam (hang hoa, bao tri, phu tro).
Cach dung: python3 san_bay.py nen,t1,...|het <thu muc>"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from bo_song import *
import altus
O_,G_=(10727.161956155327,-2560.674894947493),36.06719071136701; CG,SG=math.cos(rad(G_)),math.sin(rad(G_))
tg=lambda u,v:(O_[0]+u*CG-v*SG,O_[1]+u*SG+v*CG)
TRUC=-1308; GA=dict(t1=(-779,1),t2=(1480,1),t3=(-779,-1),t4=(1480,-1)); BANG=[(0,0),(0,403),(706,-2616),(1215,-3019)]
MET=[6,4,30,24,110,8,4,1,1,1,1,1,1.6,1.8,4,1]
W3=lambda P:[(*tg(p[0],p[1]),*p[2:]) for p in P]
def tw(g): return affinity.affine_transform(g,[CG,-SG,SG,CG,O_[0],O_[1]])
def moi(tam,ti=.02):
    M=MoHinh(tg(*tam),ti); M.lop=dict(tep='lt-lop.webp',met=MET); vl=M.vl; caycoi(M); V=dict(
      MAI=vl('mai','#eef0f1',11.00),KINH=vl('kinh','#ffffff',15.01),BT=vl('beTong','#ffffff',11.02),NHUA=vl('nhuaD','#ffffff',11.03),CO=vl('coR','#ffffff',11.04),TON=vl('ton','#ffffff',11.05),KM=vl('kinhMai','#ffffff',11.06),RAO=vl('rao','#ffffff',11.12),NUOC=vl('nuocG','#ffffff',14.13),PIN=vl('pin','#ffffff',11.14),
      TR=vl('tr','#eceeee'),XA=vl('xa','#8b9196'),XD=vl('xd','#4a4f55'),VA=vl('vang','#d9a514'),SON=vl('son','#f2f2ee'),LAT=vl('lat','#cfc9bd',4),HO=vl('ho','#3d7f94',3),XANH=vl('xanhD','#4d7fa8'),BE=vl('be','#d8cfc0'),CAM=vl('cam','#c9653a'),COM=vl('coDam','#dfe9cf',11.04),TONX=vl('tonX','#9cc3df',11.05),DAT=vl('dat','#b08a63'))
    la=lambda k:vl(f'la{k}','#ffffff',13+k/100); cay_sb(M,la); return M,V,rngs(7)
def cay_sb(M,la):
    than=M.vl('than')
    def tan(ten,ds,n,tam,ban,co,seed,cao,day=.5):
        L=Luoi(); g=np.random.default_rng(seed); L.ong([(0,0,0),(0,0,cao)],[.026,.014],than,3,.85)
        for k in range(n):
            z=1-2*(k+.5)/n; a=k*2.399+seed; q=math.sqrt(1-z*z)*(.82+.3*g.uniform()); c=np.array([q*ban[0]*math.cos(a),q*ban[0]*math.sin(a),tam+z*ban[1]]); d=np.array([q*math.cos(a),q*math.sin(a),z*.7+.45]); d/=np.linalg.norm(d); t=np.cross(d,[0,0,1.]); t/=np.linalg.norm(t)+1e-9; b=np.cross(t,d); w=g.uniform(0,TAU); e1=t*math.cos(w)+b*math.sin(w); e2=np.cross(d,e1); h=co*g.uniform(.85,1.15)
            L.tu(*(c+h*(sx*e1+sy*e2) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))),la(ds[k%len(ds)]),[day+(1.08-day)*(z*.5+.5)]*4,altus.UV1)
        M.phan[ten]=(L,dict(la=1)); M.th.setdefault(ten,[])
    tan('cay',(7,),14,.64,(.28,.2),.27,1,.45); tan('cay2',(8,7),13,.64,(.32,.16),.27,7,.45); tan('cayHoa',(9,),11,.64,(.27,.18),.26,5,.45,.62); tan('cayVang',(10,10,8),11,.64,(.27,.18),.26,9,.45,.62)
    L=Luoi(); L.ong([(0,0,0),(.015,0,.4),(.02,.005,.80)],[.028,.018,.014],than,5,.9)
    for k in range(12):
        a=k*2.399; nh=(1.35,.85,.35)[k%3]; R=.33-.03*(k%3==0); ca,sa=math.cos(a),math.sin(a); G=[];U_=[]
        for j in range(4): t=j/3; x=R*t; z=.80+nh*x-1.15*t*t*R*(1.05-nh*.25); G.append([(.02+ca*x-sa*q*R*.34,.005+sa*x+ca*q*R*.34,z-abs(q)*.05*(.6+t)) for q in(-1,0,1)]); U_.append([(.02+.96*t,.5+.40*q) for q in(-1,0,1)])
        L.luoi(G,la(11),1,U_)
    M.phan['dua']=(L,dict(la=1))
class He:      # ve trong he u, v (hoac he rieng cua mot nha ga) roi dat vao the gioi
    def __init__(s,M,f=None,g=0): s.M=M; s.S=M.p('than'); s.f=f or (lambda u,v:(u,v)); s.g=g+rad(G_)      # g: goc xoay them cua he con
    def P(s,p): return tg(*s.f(*p))
    def G(s,g): return orient_(ops.transform(lambda x,y:tuple(np.array([s.P(q) for q in zip(np.atleast_1d(x),np.atleast_1d(y))]).T),g))
    def hop(s,u,v,z,w,h,t,m,rot=0,**k): s.S.hop(*s.P((u,v)),z,w,h,t,m,s.g+rot,**k)
    def khoi(s,g,z0,z1,mv,mt,ao=1): s.S.khoi(s.G(g),z0,z1,mv,mt,ao)
    def vach(s,g,z0,z1,m,ao=1,ad=None): s.S.vach(s.G(g),z0,z1,m,ao,ad)
    def phang(s,g,z,m,ao=1): s.S.phang(s.G(g),z,m,ao)
    def luoi(s,G,m,ao=1,uv=None): s.S.luoi([[(*s.P(p[:2]),p[2]) for p in h] for h in G],m,ao,uv)
    def dat(s,ten,u,v,z=0,rot=0,k=1,mau=128): s.M.dat(ten,*s.P((u,v)),z,s.g+rot,k,mau)
def orient_(g):
    if g.geom_type=='Polygon': return orient(g)
    return type(g)([orient(q) for q in g.geoms if q.geom_type=='Polygon' and q.area>.1]) if hasattr(g,'geoms') else g
hb_=lambda u0,v0,u1,v1:Polygon([(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
def mem_(P,n=60): return LineString(cong(P,n))
def dai(P,w,n=60,cong_=True): return (mem_(P,n) if cong_ and len(P)>2 else LineString(P)).buffer(w/2,cap_style=2,quad_segs=6)
RANH=Polygon([(-4640,880),(-3190,880),(-3190,960),(3260,960),(3260,960),(5060,960),(5060,-2230),(4900,-3460),(5120,-3500),(5080,-4080),(-2200,-4060),(-3450,-3990),(-4480,-3960),(-4540,-1500),(-4560,-100)])
# ---------- duong lan
def nuabang(c,dau,du_=0):
    """Duong lan cua mot cap duong bang. c: tam duong bang trong, dau: +1 phia bac (duong bang 1, 2), -1 phia nam (3, 4) doi guong qua truc. Tra ve (day cac dai, tim duong)"""
    y=lambda v:v if dau>0 else 2*TRUC-v; L=[]      # (diem, rong, cong)
    a=lambda P,w=44,k=True:L.append(([(u+0,y(v)) for u,v in P],w,k))
    c2=c+du_
    a([(c-1985,-205),(c+1985,-205)]); a([(c-2000,-290),(c+2000,-290)]); a([(c-1985,204),(c+1985,204)])
    for u in(c-1965,c-1160,c+1230,c+1965): a([(u,-22),(u,-205)],50,False); a([(u,22),(u,204)],50,False)
    for u in(c2-1965,c2-760,c2+830,c2+1965): a([(u,204),(u,380)],50,False)
    for k in(-850,-320,210):      # loat thoat nhanh 30 do, moi huong ba nhanh
        for s in(1,-1):
            for v0,v1,c_ in((-10,-205,c),(393,204,c2)): b=c_+s*(k+640) if s>0 else c_-(k+640)+0; a([(b-s*330,v0),(b-s*200,v0-(v0-v1)*.12),(b,v0-(v0-v1)*.62),(b+s*120,v1)],34)
    return L
def lan():
    L=nuabang(0,1)+nuabang(706,-1,509)
    n=lambda P,w=44,k=True:L.append((P,w,k))
    for u in(-1960,345,2654):      # duong lan bac nam vuot truc giua
        for d in(-46,46): n([(u+d,-290),(u+d,2*TRUC+290)],44,False)
        for v in(-560,-830,-1080,-1536,-1786,-2056): n([(u-46,v),(u+46,v)],40,False)
    # vong ngoai phia tay, phia dong (duong bang 1, 2), lay theo ban ve va anh ve tinh
    n([(-1985,204),(-2500,262),(-3180,352)]); n([(-3180,352),(-3290,330),(-3300,240)]); n([(-3300,260),(-3300,-310)],44,False); n([(1985,204),(2500,262),(3150,360)]); n([(3150,360),(3275,340),(3290,240)]); n([(3290,260),(3290,-360)],44,False)
    n([(-1960,-205),(-2330,-228),(-2720,-285),(-3300,-292),(-4060,-292)]); n([(-1960,-290),(-2330,-314),(-2720,-368),(-3300,-378),(-3900,-378)]); n([(1960,-205),(2650,-232),(3000,-300),(3330,-352),(4980,-352)]); n([(1960,-290),(2650,-318),(2960,-372),(3330,-420),(4980,-420)])
    for u in(-3100,-3700,-4040): n([(u,-292),(u,-400)],44,False)
    # phia nam
    n([(-1294,2*TRUC+205),(-2100,-2330),(-2700,-2215),(-3380,-2200)]); n([(-1300,2*TRUC+290),(-2100,-2245),(-2700,-2140),(-3380,-2125)]); n([(2700,2*TRUC+205),(3500,-2360),(4400,-2290)]); n([(2700,2*TRUC+290),(3500,-2275),(4330,-2215)])
    for d in(-46,46): n([(-2720+d,-2140),(-2720+d,-3400)],44,False)
    n([(-1294,-2820),(-2000,-2860),(-2720,-2870)]); n([(2690,-2820),(3500,-2790),(4430,-2745)]); n([(4430,-2280),(4430,-3420)],44,False); n([(3905,-2310),(3905,-2770)],44,False)
    n([(-2720,-3240),(4430,-3240)]); n([(-2720,-3330),(4430,-3330)])
    for u in(-770,-420,20,480,900,1400,2200,3200): n([(u,-3019),(u,-3330)],44,False)
    return L
APR=lambda:Polygon([(-1000,-310),(1000,-310),(1000,-800),(620,-1165),(300,-1040),(-300,-1040),(-620,-1165),(-1000,-800)])      # san do mot nha ga, truc du
def fga(k): c,s=GA[k]; return lambda x,y:(c+s*x,y if s>0 else 2*TRUC-y)
DAO=[Polygon([(d*s_,v) for d,v in((215,-372),(395,-372),(420,-430),(330,-545),(235,-470))]).buffer(-14).buffer(14) for s_ in(1,-1)]+[Polygon([(d*s_,v) for d,v in((880,-372),(700,-372),(690,-420),(790,-560),(890,-600))]).buffer(-14).buffer(14) for s_ in(1,-1)]      # dao co tam giac trong san do
CHU={'0':[(0,0,1,0),(1,0,1,2),(1,2,0,2),(0,2,0,0)],'5':[(1,2,0,2),(0,2,0,1),(0,1,1,1),(1,1,1,0),(1,0,0,0)],'2':[(0,2,1,2),(1,2,1,1),(1,1,0,1),(0,1,0,0),(0,0,1,0)],'3':[(0,2,1,2),(1,2,1,0),(1,0,0,0),(0,1,1,1)],'R':[(0,0,0,2),(0,2,1,2),(1,2,1,1),(1,1,0,1),(.3,1,1,0)],'L':[(0,2,0,0),(0,0,1,0)]}
def son_bang(c,v,ten):
    G=[]
    for s in(1,-1):
        e=c-s*2000
        for k in range(16): o=(k-7.5)*3.5+(1.2 if k>7 else -1.2); G.append(hb_(e+s*6,v+o-.9,e+s*36,v+o+.9))
        for d,n in((150,3),(300,0),(450,2),(600,2),(750,1),(900,1)):
            for q in range(n):
                for w in(1,-1): G.append(hb_(e+s*d,v+w*(9+q*3.4)-1,e+s*(d+22.5),v+w*(9+q*3.4)+1))
        for w in(1,-1): G.append(hb_(e+s*400,v+w*13.5-4,e+s*455,v+w*13.5+4))
        for i,ch in enumerate(ten[0 if s>0 else 1] if ten else ''):
            for x0,y0,x1,y1 in CHU[ch]:
                f=lambda x,y:(e+s*(48+(20 if i<2 else 0)+y*6.5),v-s*((x-.5)*4.2+((-3.4 if i==0 else 3.4) if i<2 else 0))); G.append(LineString([f(x0,y0),f(x1,y1)]).buffer(.75,cap_style=1,quad_segs=2))
    for a in np.arange(c-1880,c+1880,50): G.append(hb_(a,v-.6,a+30,v+.6))
    for w in(1,-1): G.append(hb_(c-2000,v+w*29.2-.6,c+2000,v+w*29.2+.6))
    return [orient(g.buffer(0)) for g in G]
def nen():
    M,V,rng=moi((250,-1500),.17); H=He(M); N=M.p('nenLuoi',nen=1); S0=H.S; H.S=N
    H.phang(RANH,.40,V['CO']); L=lan(); DL=U([dai(P,w,60,k) for P,w,k in L]); AP=[]
    for k in GA: f=fga(k); AP.append(U([ops.transform(lambda x,y:tuple(np.array([f(a,b) for a,b in zip(np.atleast_1d(x),np.atleast_1d(y))]).T),APR())]))
    dv=U([U([hb_(-3330,-1030,-2800,-400)]),hb_(-4110,-1000,-3640,-400),hb_(-3400,-2100,-2790,-1540),hb_(-3400,-3800,-2790,-2150),hb_(3300,-1040,5000,-420),hb_(-1430,-4040,1720,-3360)])
    PV=U([DL,*AP,dv]).buffer(14,join_style=1).buffer(-14); dao=U([ops.transform(lambda x,y:tuple(np.array([fga(k)(a,b) for a,b in zip(np.atleast_1d(x),np.atleast_1d(y))]).T),d) for k in GA for d in DAO]); PV=PV.difference(dao)
    # le vat lieu nhua hai ben duong lan, mat be tong
    H.phang(PV.buffer(7.5),.42,V['NHUA'],.9); H.phang(PV,.43,V['BT'])
    for i,(c,v) in enumerate(BANG): H.phang(hb_(c-2110,v-37.5,c+2110,v+37.5),.44,V['NHUA'],.86); H.phang(hb_(c-2000,v-30,c+2000,v+30),.45,V['NHUA'],.72)
    for i,(c,v) in enumerate(BANG):
        for g in son_bang(c,v,[('05R','23L'),('05L','23R'),None,None][i]): H.phang(g,.47,V['SON'])
        for s in(1,-1):
            for k in range(4): x=c+s*(2024+k*24); [H.phang(orient(LineString([(x,v+w*28),(x+s*-14,v)]).buffer(.9,cap_style=2)),.47,V['VA']) for w in(1,-1)]
    TIM=U([ (mem_(P,60) if k and len(P)>2 else LineString(P)).buffer(.55,cap_style=2) for P,w,k in L]).difference(U([hb_(c-2110,v-38,c+2110,v+38) for c,v in BANG])); H.phang(TIM,.46,V['VA'])
    # truc duong giua: hai chieu xe, giai cay, tuyen duong sat o giua
    T=TRUC
    for d in(-34,34): H.phang(hb_(-4760,T+d-11.5,5060,T+d+11.5),.48,V['NHUA']); [H.phang(hb_(-4760,T+d+w-.12,5060,T+d+w+.12),.49,V['SON']) for w in(-11,11)]; [H.phang(hb_(a,T+d+w-.1,a+6,T+d+w+.1),.49,V['SON']) for w in(-3.7,3.7) for a in range(-4750,5050,16)]
    H.phang(hb_(-4760,T-7,5060,T+7),.48,V['LAT']); [H.phang(hb_(-4760,T+w-.35,5060,T+w+.35),.49,V['XD']) for w in(-3.6,-2.1,2.1,3.6)]
    # duong noi khu tay, dong, bac, nam va vanh dai trong hang rao
    ng=[([(-4500,-1090),(-2080,-1090)],14),([(-4500,-1526),(-2080,-1526)],14),([(2790,-1100),(4980,-1100)],14),([(2790,-1516),(4480,-1516)],14),([(-4500,590),(-4500,-3560)],10),([(-3560,-1526),(-3560,-3560)],12)]+[([(u,-1090),(u,TRUC)],12) for u in(-3950,-3480,-2700,-2080,2800,3900)]+[([(u,-1526),(u,TRUC)],12) for u in(-3560,-2700,-2080,2800,3900)]
    H.phang(U([dai(P,w,cong_=False) for P,w in ng]),.44,V['NHUA']); vd=orient(Polygon(RANH.exterior).buffer(-22,join_style=2)); H.phang(vd.difference(vd.buffer(-8)),.41,V['NHUA'])
    # den tiep can hai dau duong bang (cac thanh trang tren co)
    for c,v in BANG:
        for s in(1,-1):
            for a in range(150,900,30): w=15 if a in(300,600) else 2.2; H.phang(hb_(c+s*(2000+a)-.8,v-w,c+s*(2000+a)+.8,v+w),.46,V['SON'])
    # ho dieu hoa, vung cay
    for P in(Polygon([(-3870,560),(-3240,560),(-3240,290),(-3520,290),(-3520,70),(-3870,70)]),hb_(-1910,-4010,-1490,-3500),hb_(-4470,-3420,-4240,-2740)): q=P.buffer(-30).buffer(30); H.phang(q.buffer(9),.42,V['LAT']); H.phang(q,.46,V['HO'])
    H.S=S0
    # hang rao, day cay bao quanh
    H.vach(RANH,0,2.6,V['XA'],.8); e=RANH.buffer(-40,join_style=2).exterior
    for a in np.arange(0,e.length,34): p=e.interpolate(a); H.dat('cay' if int(a/34)%3 else 'cay2',p.x+rng.uniform(-5,5),p.y+rng.uniform(-5,5),0,a,float(rng.uniform(9,14)))
    for u in np.arange(-4600,5000,17):
        for d in(-54,54):
            if any(abs(u-c)<560 for c,_ in GA.values()) or any(abs(u-x)<85 for x in(-1960,345,2654)): continue
            H.dat(('cay','cayVang','cay','dua')[int(u/17)%4],u+rng.uniform(-3,3),TRUC+d+rng.uniform(-3,3),0,u,float(rng.uniform(8,12)))
    # cau duong lan vuot truc giua
    for u in(-1960,345,2654): H.hop(u,TRUC,.5,140,104,.02,V['BT']) if 0 else None
    return M
# ---------- nha ga
CS=[ # canh sen: bien trai (trong), bien phai (ngoai) theo v, dinh cao, mep truoc. Do tren anh ve tinh, doi xung qua truc
 dict(R=[(28,-800),(45,-830),(70,-870),(90,-920),(103,-960),(105,-1000),(97,-1040),(78,-1070)],H=45,z0=23,T=[(0,-800),(0,-1052)]),
 dict(R=[(38,-803),(75,-838),(140,-875),(166,-905),(180,-950),(183,-1000),(171,-1040),(147,-1078)],H=38,z0=20,T=[(18,-803),(84,-1062)]),
 dict(R=[(60,-832),(140,-875),(205,-893),(233,-915),(249,-950),(253,-990),(244,-1040),(210,-1088)],H=31,z0=18,T=[(50,-832),(152,-1066)])]
TRUOT=[(0,-832),(10,-850),(19,-890),(33,-930),(37,-960),(33,-1002),(0,-1002)]
def ndt(P,n=40):      # duong cong min qua diem, n+1 diem deu
    L=mem_(P,120); return np.array([L.interpolate(k/n,normalized=True).coords[0] for k in range(n+1)])
def cao_mai(k,t,s):      # t doc canh 0..1, s ngang 0 (truc) .. 1 (mep ngoai)
    t=min(max(t,0),1); s=min(abs(s),1)
    q=CS[k]; z=q['z0']+(q['H']-q['z0'])*math.sin(min(t/.72,1)*math.pi/2)**1.25-(3.2*max(0,t-.72)/.28)**1.0; return z-(5.5+5*t*(1-.35*t))*s**2.4
def nha_ga(M,V,H,rng,k):
    S=H.S; n=26; m=9
    for i in(2,1,0):
        q=CS[i]; R=ndt(q['R'],n); L=ndt(q['T'],n) if len(q['T'])>2 else np.array([np.array(q['T'][0])*(1-t)+np.array(q['T'][1])*t for t in np.linspace(0,1,n+1)])
        if i: L=np.c_[ndt(CS[i-1]['R'],n)[:,0]-16,ndt(CS[i-1]['R'],n)[:,1]]; L[:,1]=np.minimum(L[:,1],-800-(np.arange(n+1)/n)*250)
        for s in(1,-1):
            G=[[(s*(L[a][0]+(R[a][0]-L[a][0])*b/m),L[a][1]+(R[a][1]-L[a][1])*b/m,cao_mai(i,a/n,b/m if i==0 else .25+.75*b/m)) for b in range(m+1)] for a in range(n+1)]
            G=G if s<0 else [h[::-1] for h in G]; sang=lambda w:(1-.10*w) if i==0 else min(1,.52+max(0,w-.10)*1.9)-.08*w; ao=[[sang(b/m if s<0 else 1-b/m) for b in range(m+1)] for a in range(n+1)]; H.luoi(G,V['MAI'],ao); H.luoi([[(x,y,z-1.6) for x,y,z in h][::-1] for h in G],V['TR'],.55)      # mat duoi mai
            e=[(s*R[a][0],R[a][1],cao_mai(i,a/n,1)) for a in range(n+1)]; e2=[(x,y,z-1.6) for x,y,z in e]; H.luoi([e2,e] if s<0 else [e,e2],V['TR'])
            f=G[-1]; f2=[(x,y,z-2.2) for x,y,z in f]; H.luoi([f2,f],V['TR'])
    # o kinh hinh giot nuoc giua mai
    R=ndt(TRUOT,20)
    for s in(1,-1):
        G=[]
        for a in range(21):
            t=(-800-R[a][1])/255; G.append([(s*R[a][0]*b/4,R[a][1],cao_mai(0,min(max(t,0),1),R[a][0]*b/4/105)+.6) for b in range(5)])
        G=G if s<0 else [h[::-1] for h in G]; H.luoi(G,V['KM'])
    # than nha: vach kinh lui vao, san tang
    P=Polygon([*[(x,y) for x,y in CS[2]['R'][2:]],(150,-1060),(80,-1050),(0,-1040),(-80,-1050),(-150,-1060),*[(-x,y) for x,y in CS[2]['R'][2:][::-1]],(-75,-838),(-30,-803),(30,-803),(75,-838)]).buffer(0); T=orient(P.buffer(-13))
    C=np.array(LineString(T.exterior.coords).segmentize(7).coords)
    def zm(x,y):
        a=abs(x); t=min(max((-800-y)/270,0),1); b=[np.interp(-y,[-p[1] for p in CS[i]['R']],[p[0] for p in CS[i]['R']]) for i in range(3)]
        for i in range(3):
            if a<=b[i]: return cao_mai(i,t,a/b[i] if i==0 else .25+.75*max(0,(a-b[i-1]+16)/(b[i]-b[i-1]+16)))
        return 16
    H.luoi([[(x,y,0) for x,y in C],[(x,y,max(12,zm(x,y)-1.2)) for x,y in C]],V['KINH'])
    for z in(8,15.5): H.phang(T.buffer(.7),z+.5,V['TR'],.8); H.vach(T.buffer(.7),z,z+.5,V['TR'])
    for s in(1,-1):
        for x,y in((12,-1045),(45,-1052),(78,-1056),(112,-1058),(146,-1064),(180,-1066),(208,-1070)): S.ong([(*H.P((s*x,y+14)),9),(*H.P((s*x,y+3)),max(14,zm(x,y+6)-1))],.75,V['TR'],6)
    # ba nhanh: giua, hai canh
    def nhanh(A,B,w0,w1,cao=21):
        A,B=np.array(A,float),np.array(B,float); d=B-A; Lg=np.hypot(*d); d/=Lg; o=np.array([-d[1],d[0]]); K=max(6,int(Lg/24)); hh=lambda t:cao-3.5*t+2.2*max(0,(t-.86)/.14)
        wr=lambda t:w0+(w1-w0)*min(t/.16,1)+7*max(0,(t-.84)/.16); G=[[(*(A+d*Lg*t+o*wr(t)*x),hh(t)-4.2*abs(x)**2.6) for x in np.linspace(1,-1,9)] for t in np.linspace(0,1,K+1)]; H.luoi(G,V['MAI']); H.luoi([[(x,y,z-1.2) for x,y,z in h][::-1] for h in G],V['TR'],.6)
        for i_ in(0,-1): e=[g[i_] for g in G]; e2=[(x,y,z-1.2) for x,y,z in e]; H.luoi([e2,e] if i_ else [e,e2],V['TR'])
        g=orient(Polygon([tuple(A+d*Lg*t+o*(wr(t)-5)) for t in np.linspace(0,1,K+1)]+[tuple(A+d*Lg*t-o*(wr(t)-5)) for t in np.linspace(1,0,K+1)])).buffer(0); g=max(ds_(g),key=lambda q:q.area); H.vach(g,5.2,cao-6.5,V['KINH']); H.vach(g.buffer(-2),0,5.2,V['XD'],.8); H.phang(g.buffer(1.5),5.2,V['XA'],.6); H.vach(g.buffer(1.5),5.0,5.8,V['TR'])
        return A,d,o,Lg,wr
    N=[(nhanh((0,-815),(0,-392),32,21),5),(nhanh((236,-958),(652,-694),38,24),5),(nhanh((-236,-958),(-652,-694),38,24),5)]
    # may bay cap ong long
    j=0
    for (A,d,o,Lg,wr),_ in N:
        for s in(1,-1):
            t0=95 if d[0]==0 else (150 if s*d[0]>0 else 190); i_=0
            for a in np.arange(t0,Lg-18,69):
                q=A+d*a; b=wr(a/Lg); r=q+o*s*(b+30); goc=math.atan2(-o[1]*s,-o[0]*s); S_=He.P(H,r)
                H.hop(*(q+o*s*(b+13)-d*13),6,27,3.6,3.1,V['TR'],math.atan2(o[1],o[0]),day=True); H.hop(*(q+o*s*(b+27)-d*9.5),6,3.8,11,3.1,V['TR'],math.atan2(o[1],o[0]),day=True); H.hop(*(q+o*s*(b+26)-d*13),0,1.6,1.6,6,V['XA'])
                H.dat('mb',*(q+o*s*(b+45)),.45,goc,1,[1,4,8,5,128,7][j%6]); j+=1
                [H.hop(*(q+o*s*(b+x_)+d*y_),.45,w_,2.4,z_,V[c_],math.atan2(o[1],o[0])) for x_,y_,w_,z_,c_ in((30,17,7,2.6,'TR'),(58,21,6,2.2,'VA'),(18,12,5,2,'XANH'))]
        e=A+d*(Lg+38); H.dat('mb',*e,.45,math.atan2(-d[1],-d[0]),1,4) if d[0]==0 and 0 else None
    # may bay do xa
    for s in(1,-1):
        for x,y,g in((930,-420,math.pi/2),(930,-500,math.pi/2),(930,-580,math.pi/2),(930,-660,math.pi/2),(560,-1010,2.3),(640,-930,2.3),(720,-850,2.3),(800,-770,2.3)): H.dat('mbn' if x==930 else 'mb',s*x,y,.45,g if x==930 and s<0 else (math.pi-g if x!=930 and s<0 else (0 if 0 else g)),1,[1,5,4,8][int(abs(y)/80)%4])
def ds_(g): return [q for q in(getattr(g,'geoms',None) or [g]) if q.geom_type=='Polygon' and q.area>1]
def may_bay(M):
    """May bay than rong (dai 66 m, sai canh 64 m) va than hep, khong mang mau hang nao. Mui huong +x, mau duoi doi theo the hien"""
    tr=M.vl('mbTr','#f3f5f6'); d=M.vl('ao','#ffffff'); x_=M.vl('mbX','#b9c1c7'); k_=M.vl('mbK','#1c242c',1); dc=M.vl('mbD','#59626b')
    def lam(ten,L_,B,r,z0,dau=8):
        L=M.p(ten); X=[(.5,.05,-.25),(.485,.45,-.15),(.455,.78,-.05),(.41,.98,0),(.30,1,0),(-.18,1,0),(-.33,.78,.18),(-.44,.38,.5),(-.5,.10,.68)]
        G=[[(x*L_,r*q*math.cos(a),z0+r*h+r*q*math.sin(a)) for a in np.linspace(0,TAU,dau,endpoint=False)] for x,q,h in X[::-1]]; L.luoi(G,tr,1,kin=True)
        L.tu((.462*L_,-r*.5,z0+r*.36),(.462*L_,r*.5,z0+r*.36),(.44*L_,r*.55,z0+r*.70),(.44*L_,-r*.55,z0+r*.70),k_)
        for s in(1,-1):
            w=lambda P,m,t:(lambda Q:(L.luoi([Q,[(x,y,z+t) for x,y,z in Q]],m,.9,kin=True),[L.tu(*(q if s>0 else q[::-1]),m) for q in([(x,y,z+t) for x,y,z in Q],)],[L.tu(*(q[::-1] if s>0 else q),m,.7) for q in(Q,)]))(P)
            w([(.13*L_,s*r*.7,z0-r*.45),(-.08*L_,s*B*.5,z0+B*.035),(-.12*L_,s*B*.5,z0+B*.035),(-.13*L_,s*r*.7,z0-r*.45)][::s],x_,.5 if L_>50 else .35)
            w([(-.38*L_,s*r*.3,z0+r*.5),(-.47*L_,s*B*.165,z0+r*.85),(-.495*L_,s*B*.165,z0+r*.85),(-.475*L_,s*r*.3,z0+r*.5)][::s],x_,.25)
            e=(.055*L_,s*B*.155,z0-r*.95); G=[[(e[0]+a,e[1]+q*r*math.cos(t),e[2]+q*r*math.sin(t)) for t in np.linspace(0,TAU,7,endpoint=False)] for a,q in((-r*.95,.34),(-r*.2,.52),(r*.95,.50))]; L.luoi(G,x_,1,kin=True); q=[(e[0]+r*.9,e[1]+.46*r*math.cos(t),e[2]+.46*r*math.sin(t)) for t in np.linspace(0,TAU,7,endpoint=False)]; o=L.dinh(q,k_); L.i+=[v for k in range(1,6) for v in(o,o+k,o+k+1)]
            L.hop(-.03*L_,s*r*1.2,0,1.6,.9,z0-r*.6,dc)
        L.hop(.40*L_,0,0,.9,.5,z0-r*.6,dc); F=[(-.375*L_,z0+r*.8),(-.455*L_,z0+r*.8+B*.135),(-.495*L_,z0+r*.8+B*.135),(-.475*L_,z0+r*.75)]
        for s in(1,-1): Q=[(x,s*.16,z) for x,z in F]; L.tu(*(Q if s<0 else Q[::-1]),d)
    lam('mb',66,64,3.0,5.4); lam('mbn',40,36,2.0,3.7,7)
def vuon(M,V,H,rng):
    """Phia truoc nha ga: cau can di doc mat truoc, bai xe mai xanh hinh elip, khoi noi ga, duong vong"""
    c=np.array([(x,-1112-.00018*x*x) for x in np.linspace(-560,560,41)]); cc=LineString(c); W=orient(cc.buffer(11,cap_style=2)); H.khoi(W,7.6,8.6,V['TR'],V['NHUA']); H.vach(W.buffer(.1),8.6,9.5,V['TR']); H.vach(orient(Polygon(W.exterior)),8.6,9.5,V['TR'])
    for a in np.arange(12,cc.length,28): p=cc.interpolate(a); H.hop(p.x,p.y,0,2,9,7.6,V['TR'])
    for s in(1,-1):      # duong dan len cau can, duong vong quanh nga giua truc
        P=[(s*560,-1168.4),(s*700,-1215),(s*860,-1252),(s*1060,-1268)]; l=ndt(P,24); z=np.linspace(8.6,.6,25); o=phap(l); H.luoi([[(*(q+n_*7*w),zz) for w in((1,-1) if s<0 else (-1,1))] for q,n_,zz in zip(l,o,z)][::1],V['NHUA']); [H.luoi([[(*(q+n_*7*w),zz-1.2) for q,n_,zz in zip(l,o,z)],[(*(q+n_*7*w),zz+.8) for q,n_,zz in zip(l,o,z)]][::(1 if w*s<0 else -1)],V['TR']) for w in(1,-1)]
    E=lambda r:orient(affinity.scale(Point(0,TRUC+8).buffer(1,48),292+r,1).intersection(hb_(-600,-3000,600,3000))) if 0 else None
    bai=orient(Polygon([(292*math.cos(t),-1196+58*math.sin(t)*(1 if math.sin(t)>0 else .95)) for t in np.linspace(0,TAU,64,endpoint=False)]))
    for a,b in((-292,-205),(-198,-118),(-111,-38),(38,111),(118,198),(205,292)):
        g=orient(bai.intersection(hb_(a,-1300,b,-1100))); H.khoi(g,0,9.2,V['BE'],V['XA']); H.vach(g.buffer(.3),3.2,4.2,V['TR']); H.vach(g.buffer(.3),6.6,7.6,V['TR']); t_=orient(g.buffer(-2.2)); 
        gi=orient(affinity.scale(hb_((a+b)/2-7,-1232,(a+b)/2+7,-1160),1,1)); gi=gi.intersection(t_); H.phang(t_.difference(gi.buffer(1)),9.5,V['CO']); H.phang(gi,9.4,V['BE'])
        for k in range(9):
            for _ in range(20):
                p=(rng.uniform(a,b),rng.uniform(-1250,-1140))
                if t_.buffer(-3).contains(Point(p)) and not gi.buffer(4).contains(Point(p)): H.dat(('cay2','cayHoa','cay','cayVang')[k%4],*p,9.5,k,float(rng.uniform(4,6.5))); break
    G=[[(x*(27+13*abs((y+1194)/62)**1.6),y,13.5+5.5*(1-x*x)-abs(y+1194)*.02) for x in np.linspace(-1,1,9)][::-1] for y in np.linspace(-1262,-1122,13)]; H.luoi(G[::-1] if 0 else [h[::-1] for h in G],V['MAI']); g=orient(Polygon([(-24,-1255),(24,-1255),(20,-1194),(24,-1130),(-24,-1130),(-20,-1194)])); H.vach(g,0,14,V['KINH'])      # khoi noi giua nha ga va ga tau
    # ga tau tren truc giua (mot nua phia nay)
    G=[[(x,TRUC+y,.5+13*math.cos(y/19*math.pi/2)**.7) for y in np.linspace(-19,19,11)] for x in np.linspace(-110,110,12)]; H.luoi([h[::-1] for h in G],V['MAI']); [H.hop(x,TRUC,.5,2,30,2.2,V['TR']) for x in(-108,108)]
    # san truoc: lat da, ho sen, bon cay, bai co
    nen_=U([hb_(-700,-1262,700,-1090)]).difference(Polygon([(-700,-1090),(-700,-1165),(-560,-1090)])).difference(Polygon([(700,-1090),(700,-1165),(560,-1090)])); H.phang(nen_.difference(bai.buffer(7)),.42,V['COM']); H.phang(bai.buffer(7).difference(bai),.44,V['LAT'])
    for s in(1,-1):
        for r_,m,z in((62,V['LAT'],.44),(52,V['HO'],.47)): H.phang(affinity.scale(Point(s*430,-1205).buffer(1,32),r_*1.25,r_*.62),z,m)
        for k in range(8): a=k*TAU/8; q=(s*430+34*math.cos(a),-1205+16*math.sin(a)); P=[(q[0]+15*math.cos(a+w),q[1]+9*math.sin(a+w)) for w in(-.5,0,.5)]; H.luoi([[(s*430+12*math.cos(a+w),-1205+6*math.sin(a+w),.8) for w in(-.35,0,.35)],[(x,y,2.6) for x,y in P]],V['TR'])
    for k in range(150):
        for _ in range(12):
            p=(rng.uniform(-690,690),rng.uniform(-1258,-1140)); q=Point(p)
            if not bai.buffer(12).contains(q) and not W.buffer(6).contains(q) and abs(abs(p[0])-430)>86 and p[1]<-1138-.00018*p[0]**2-6 and abs(p[1]+1168+(abs(p[0])-560)*.33)>20: H.dat(('cay','cay2','cayHoa','dua','cayVang')[k%5],*p,.4,k,float(rng.uniform(7,12))); break
    for a in np.arange(-540,541,20): H.dat('dua',a,-1254,.4,a,float(rng.uniform(8,11)))
def ga(k):
    c,s=GA[k]; M,V,rng=moi(fga(k)(0,-800),.04); may_bay(M); H=He(M,fga(k),0 if s>0 else math.pi)
    if s<0: H.f=lambda x,y:(c-x,2*TRUC-y)
    nha_ga(M,V,H,rng,k); vuon(M,V,H,rng); N=M.p('nenLuoi',nen=1); S0=H.S; H.S=N
    # vach san do: tim duong vao vi tri do
    for (A,B,t0) in(((0,-815),(0,-392),95),((236,-958),(652,-694),150),((-236,-958),(-652,-694),150)):
        A,B=np.array(A,float),np.array(B,float); d=B-A; Lg=np.hypot(*d); d/=Lg; o=np.array([-d[1],d[0]])
        for w in(1,-1):
            t1=95 if d[0]==0 else (150 if w*d[0]>0 else 190)
            for a in np.arange(t1,Lg-18,69): q=A+d*a; H.phang(orient(LineString([tuple(q+o*w*34),tuple(q+o*w*125)]).buffer(.4,cap_style=2)),.46,V['VA']); H.phang(orient(LineString([tuple(q+o*w*30+d*34),tuple(q+o*w*108+d*34)]).buffer(.25,cap_style=2)),.46,V['SON'])
            H.phang(orient(LineString([tuple(A+d*(t1-40)+o*w*128),tuple(B+d*60+o*w*128)]).buffer(.5,cap_style=2)),.46,V['VA'])
    H.S=S0
    if k=='t1': dai_ks(M,V,He(M))
    return M
def dai_ks(M,V,H):      # dai kiem soat khong luu: than thuon, bup sen, cau radar; hai nha thap hinh chu V
    u,v=130,-1015; S=H.S; vong=lambda r,z,n=20:[(*H.P((u+r*math.cos(a),v+r*math.sin(a))),z) for a in np.linspace(0,TAU,n,endpoint=False)]
    H.phang(Point(u,v).buffer(34),.46,V['LAT']); S.luoi([vong(r,z) for r,z in((8.6,0),(7.2,30),(6.4,60),(6.6,78),(9.4,88),(11.2,95),(11.4,99))],V['TR'],kin=True); S.luoi([vong(r,z) for r,z in((11.4,99),(10.8,103.5))],V['KINH'],kin=True)
    for z,r in((84,9.0),(88.5,10.4),(93,11.6),(99,12.2),(103.5,12)): S.luoi([vong(r-.8,z),vong(r,z+.1),vong(r,z+.9),vong(r-.8,z+1)],V['TR'],kin=True)
    S.luoi([vong(r,z) for r,z in((12,104.4),(9,106),(7.4,107),(7.2,111))],V['TR'],kin=True); S.luoi([vong(max(5.6*math.cos(a),.05),116.6+5.6*math.sin(a)) for a in np.linspace(-1.1,math.pi/2,8)],V['TR'],kin=True)
    for g,rr in((.5,1),(math.pi-.5,1)): c=(u+46*math.cos(-g),v+46*math.sin(-g)); H.hop(*c,.4,58,22,8,V['KINH'],-g); H.hop(*c,8.4,64,27,1.6,V['XD'],-g)
# ---------- khu phu tro
def kho(H,V,u,v,w,h,z,m='TON',rot=0):      # nha kho, hangar mai vom thap
    G=[[(x,y,z+min(w,h)*.10*(1-(2*(y-v)/h)**2)) for y in np.linspace(v-h/2-1,v+h/2+1,7)][::-1] for x in(u-w/2-1,u+w/2+1)]; H.luoi([h_[::-1] for h_ in G],V[m]) ; H.hop(u,v,0,w,h,z,V['TR']); 
    for s in(1,-1): P=[(u+s*(w/2),y,z+min(w,h)*.10*(1-(2*(y-v)/h)**2)) for y in np.linspace(v-h/2,v+h/2,7)]; H.luoi([[(x,y,z-.2) for x,y,_ in P],P][::(1 if s>0 else -1)],V['TR'])
    H.hop(u,v,1,w+.4,h*.94,min(4.6,z*.4),V['XANH']) if m!='TON' else H.hop(u,v,.5,w+.4,h*.94,min(4.4,z*.4),V['XA'])
def vp(H,V,u,v,w,h,tang,rng):      # van phong, khach san
    z=tang*4; P=hb_(u-w/2,v-h/2,u+w/2,v+h/2); H.vach(P,0,z,V['KINH']); H.phang(P,z,V['TR']); H.vach(P,z,z+1.2,V['TR']); H.hop(u,v,z,w*.35,h*.35,3,V['XA']); [H.vach(P.buffer(.5,join_style=2),a*4-.5,a*4+.3,V['TR']) for a in range(1,tang+1) if tang<9 or a%2==0]
def cay_o(H,g,n,rng,cao=(8,12),ten=('cay','cay2','cay','cayHoa')):
    x0,y0,x1,y1=g.bounds; d=0
    for _ in range(n*20):
        p=(rng.uniform(x0,x1),rng.uniform(y0,y1))
        if g.contains(Point(p)): H.dat(ten[d%len(ten)],*p,.35,d,float(rng.uniform(*cao))); d+=1
        if d>=n: break
def do_thi(H,V,u0,u1,v,s,rng,O):      # dai do thi san bay hai ben truc giua: minh hoa
    a=u0
    while a<u1-60:
        w=float(rng.uniform(46,80)); 
        if all(abs(a+w/2-x)>w/2+16 for x in(-3950,-3480,-3560,-2700,-2080,2800,3900)) and abs(a+w/2+1960)>150: h=float(rng.uniform(34,52)); vp(H,V,a+w/2,v,w,h,int(rng.integers(5,13)),rng); O.append(hb_(a,v-h/2,a+w,v+h/2))
        a+=w+float(rng.uniform(26,44))
def tay():
    M,V,rng=moi((-3300,-1450),.1); may_bay(M); H=He(M); O=[]
    for u,m in((-3420,'TONX'),(-2720,'TONX')):      # ga hang hoa bac
        for v in(-500,-640,-780,-920): kho(H,V,u,v,120,118,17,m); O.append(hb_(u-60,v-59,u+60,v+59))
    for v in(-470,-565,-660,-755,-850,-945): H.dat('mb',-3235,v,.45,math.pi,1,[1,4,8,5,7,128][int(-v/95)%6]); H.dat('mb',-2915,v,.45,0,1,[5,128,1,4,8,7][int(-v/95)%6])
    for v in(-480,-620,-760,-900): kho(H,V,-3580,v,84,112,14,'TON')
    for v in(-470,-560,-650): H.dat('mbn',-3960,v,.45,0,1,5); H.dat('mbn',-3760,v,.45,math.pi,1,1)
    for u in(-2560,-2440,-2320,-2200):      # nha dieu hanh, co quan
        for v in(-560,-680,-800,-920): vp(H,V,u,v,70,46,int(rng.integers(3,7)),rng); O.append(hb_(u-35,v-23,u+35,v+23))
    for u,m in((-3480,'TONX'),(-2700,'TONX')):      # ga hang hoa nam
        for v in(-1620,-1760,-1900,-2040): kho(H,V,u,v,120,118,17,m)
    for v in(-1600,-1700,-1800,-1900,-2000): H.dat('mb',-3280,v,.45,math.pi,1,[4,1,128,8,5][int(-v/100)%5]); H.dat('mb',-2900,v,.45,0,1,[1,8,4,5,128][int(-v/100)%5])
    for v in(-2500,-2900,-3700): kho(H,V,-3100,v,520,120,24,'TONX'); [H.dat('mb',-3300+k*95,v+130,.45,math.pi/2,1,[1,4,128,8,5][k%5]) for k in range(5)]
    for u in(-4420,-4320,-4120,-4020,-3800,-3700):      # kho van giao nhan
        for v in range(-1620,-3500,-118):
            if -4470<u<-4240 and v<-2700: continue
            if u>-3850 and u<-3600 and 0: continue
            kho(H,V,u,v,74,96,11,'TON')
    do_thi(H,V,-4480,-2060,-1165,1,rng,O); do_thi(H,V,-4480,-2060,-1450,1,rng,O); cay_o(H,hb_(-4480,-1255,-2060,-1215),110,rng); cay_o(H,hb_(-4480,-1405,-2060,-1365),110,rng); cay_o(H,hb_(-2600,-1040,-2150,-430).difference(U([o.buffer(8) for o in O])),70,rng,(6,9)); return M
def dong():
    M,V,rng=moi((3850,-1250),.08); may_bay(M); H=He(M); O=[]
    for u in(3480,4300,4860):      # hangar bao tri
        for v in(-560,-740,-920): kho(H,V,u,v,150,150,30,'TONX')
    for u in(3680,3780,4060,4500,4640):
        for v in(-540,-660,-780,-900): H.dat('mb' if u!=4640 else 'mbn',u,v,.45,0 if u in(4060,4640) else math.pi,1,[1,4,8,5,128][int(u/10-v/100)%5])
    for u in(2820,2950,3080):      # suat an, cuu hoa, ky thuat mat dat
        for v in(-560,-690,-820,-950): kho(H,V,u,v,92,86,12,'TON') if (u+v)%3 else vp(H,V,u,v,70,50,4,rng)
    for v in(-1580,-1700,-1820,-1940,-2060): kho(H,V,2830,v,96,78,12,'TON')
    for i in range(5):      # khu ky thuat, kho nhien lieu, dien mat troi
        for j in range(2):
            u,v=3080+i*100,-1610-j*110; S=H.S; P=Point(u,v).buffer(32,12); H.khoi(P,0,16,V['TR'],V['TR']); H.vach(Point(u,v).buffer(44,12),0,2.2,V['BE'])
    for i in range(9):
        for j in range(7): u,v=3680+i*88,-1590-j*72; H.luoi([[(u-38,v-26,1.2),(u-38,v+26,7.5)],[(u+38,v-26,1.2),(u+38,v+26,7.5)]][::-1],V['PIN'])
    do_thi(H,V,2790,4980,-1175,1,rng,O); do_thi(H,V,2790,4420,-1445,1,rng,O); cay_o(H,hb_(2790,-1258,4980,-1216),95,rng); cay_o(H,hb_(2790,-1400,4420,-1360),80,rng); cay_o(H,hb_(3060,-2080,3620,-1860),60,rng); return M
def nam():
    M,V,rng=moi((150,-3700),.08); may_bay(M); H=He(M)
    for u in(-1290,-330,150,1050,1530):      # hangar bao tri phia nam
        for v in(-3560,-3745,-3930): kho(H,V,u,v,150,165,32,'TONX')
    for u,g in((-1130,math.pi),(-1010,math.pi),(-700,math.pi/2),(-490,0),(330,math.pi),(440,math.pi),(620,math.pi/2),(890,0),(1230,math.pi),(1360,0)):
        for v in(-3520,-3640,-3760,-3880): H.dat('mb',u,v,.45,g,1,[1,4,8,5,128,7][int(abs(u)/100-v/120)%6])
    # dai phia bac duong bang 2: kho nhien lieu, dien mat troi, cuu hoa
    return M
def bac():
    M,V,rng=moi((400,780),.05); H=He(M)
    for i in range(9):
        for j in range(3): P=Point(-1260+i*70,690+j*70).buffer(25,12); H.khoi(P,0,15,V['TR'],V['TR'])
    for i in range(12):
        for j in range(3): u,v=1720+i*88,725+j*66; H.luoi([[(u-38,v-25,1.2),(u-38,v+25,7)],[(u+38,v-25,1.2),(u+38,v+25,7)]][::-1],V['PIN'])
    for u in(-1860,-1700,640,780,920): kho(H,V,u,790,110,80,11,'TON')
    cay_o(H,hb_(-400,660,500,880),90,rng); cay_o(H,hb_(1050,660,1600,880),60,rng); return M
CA=dict(nen=(nen,(250,-1500),5300),t1=(lambda:ga('t1'),None,1010),t2=(lambda:ga('t2'),None,1010),t3=(lambda:ga('t3'),None,1010),t4=(lambda:ga('t4'),None,1010),tay=(tay,(-3300,-1450),2500),dong=(dong,(3850,-1250),1500),nam=(nam,(150,-3700),1650),bac=(bac,(400,780),2400))
if __name__=='__main__':
    ra=sys.argv[2]
    for k in(CA if sys.argv[1]=='het' else sys.argv[1].split(',')): M=CA[k][0](); M.xuat(f'{ra}/lt-{k}.bin'); print(k,'tam',[round(x,2) for x in M.tam],'vl',len(M.vl.ds))
