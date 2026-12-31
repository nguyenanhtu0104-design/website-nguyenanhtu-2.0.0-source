"""Altus City (Frasers Property): The Alto dung tung nha theo ban phan lo co ma lo, phan con lai cua ba quan minh hoa theo phoi canh tong the.
Vi tri: scripts/mat-bang/altus/altus.json (sinh bang so_hoa.py). He the gioi: X dong, Y bac, met. Mat dung theo phoi canh chu dau tu: Garden Home, Premium Garden Home,
Retail Home (Altus Boulevard), Twin Villa, Oasis Villa. Cao do: tret 4,2 m, cac tang tren 3,6 m (tai lieu ban hang 12/2026).
Cach dung: python3 altus.py alto|q3|q2|q1|het [thu muc]   (nen co, duong, quang truong nuong bang Blender qua bo_song.nuong)"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../mat-bang/altus'))
import bo_song
from bo_song import *
from so_hoa import an
import altus_ti; from altus_ti import bang_mau
D=json.load(open(os.path.join(HERE,'../mat-bang/altus/altus.json')))
V_=lambda P:[an(*p) for p in P]                       # diem tren anh ban phan lo 2400 -> the gioi
def vu(P): return orient(Polygon(V_(P)).buffer(0))
def mem(P,n=70): return vung(V_(P),n)
def du(P,w,n=80,cap=2): return LineString(cong(V_(P),n)).buffer(w/2,cap_style=cap)
class Vat:       # bang vat lieu chi nap mau khi dung toi (moi cum toi da 63 mau)
    def __init__(s,vl,b=None,d=None): s.vl,s.b,s.d=vl,{} if b is None else b,d or {}
    def __getitem__(s,k): return s.vl(*s.b[s.d.get(k,k)])
    def __contains__(s,k): return k in s.b
    def doi(s,**d): return Vat(s.vl,s.b,{**s.d,**d})
def moi_(tam):
    M=MoHinh(tam); caycoi(M); V=Vat(M.vl); vl=lambda *a:a; S=M.p('than'); V.b.update(
    TR=vl('trangA','#eeebe4'),TRT=vl('maiTrang','#f1f0ec'),DO=vl('dongA','#b8764a'),DA=vl('daXam','#5e5c5a'),XT=vl('xamToi','#3f4144'),BG=vl('bongGio','#b67e4f',7),GO=vl('goLam','#a4774d',7),KI=vl('kinhA','#55666c',8),KA=vl('kinhAm','#c39a5c',8),LC=vl('lanCanA','#a9bcbc',1),
    CAM=vl('gachCam','#c98a5c'),PV=vl('pinMT','#2c4a8c',1),RAO=vl('raoDong','#8d6a45',7),HANG=vl('hangRao','#4d6e33',6),SHOP=vl('shop','#ffffff',5),NHUA=vl('nhua','#55575a'),VACH=vl('vachKe','#e8e6de'),VH=vl('viaHe','#b9b2a6',4),LAT=vl('lat','#cfc8bb',4),LATT=vl('latSang','#ddd6c8',4),GACH=vl('gachDat','#a9785a',4),
    CO=vl('co','#6c8c46',6),COM=vl('coMin','#7fa04a',6),SAN=vl('sanNha','#c5bfb4',4),XD=vl('xeDap','#79a9c4'),NU=vl('nuocHo','#3f97b5',3),GO3=vl('goSan','#a8794e',7),CAT=vl('cat','#cbb48c'),MD=vl('maiDo','#b5593f'),MX=vl('maiXam','#77787c'),BT=vl('beTongA','#cfccc4'),THD=vl('thamDo','#b5523c'),SX=vl('sanXanh','#3f7f9a'),
    NUOC=vl('nuocBe','#2f9fc4',3)); return M,V,S,rngs(11)
LOP_MET=[3,3,1.2,1.2,2.4,2.4,1,1,1,1,1,1,1,1,1,1.6,1.8,1]      # met moi o cua tung lop, theo thu tu LOP trong lop_blender.py
UV1=[(0,1),(1,1),(1,0),(0,0)]
def lop_(k,so): return ('l'+k,'#ffffff',k_:=dict(met=11,o=12,la=13,nuoc=14)[so[0]]+so[1]/100)
def vat_lop(M,V):       # vat lieu nuong rieng cua Altus, thay mau phang
    M.lop=dict(tep='al-lop.webp',met=LOP_MET)
    V.b.update(BE=lop_('BE',('met',0)),XAMD=lop_('XAMD',('met',1)),BGD=lop_('BGD',('met',2)),LAM=lop_('LAM',('met',3)),DECK=lop_('DECK',('met',4)),CUA=lop_('CUA',('o',6)),CUAH=lop_('CUAH',('o',7)),CUAN=lop_('CUAN',('o',17)),HANG=lop_('HANG',('met',15)),NUOCG=('nuocGach','#ffffff',14.16)); M.p('than').cua=V['CUA']
def cay_lop(M):         # cay dung tu cum la nuong bang Blender: tan nhieu mang la, than co nhanh
    than=M.vl('than','#6b5743'); la=lambda k:M.vl(f'la{k}','#ffffff',13+k/100)
    def tan(ten,ds,n,tam,ban,co,seed,cao,nhanh=3,day=.5):
        L=Luoi(); g=np.random.default_rng(seed); L.ong([(0,0,0),(0,0,cao)] if nhanh==0 else [(0,0,0),(.012,.01,cao*.6),(0,0,cao)],[.026,.014] if nhanh==0 else [.026,.02,.014],than,5 if nhanh else 3,.85)
        for k in range(nhanh): a=k*TAU/nhanh+seed; L.ong([(0,0,cao*.72),(.17*math.cos(a),.17*math.sin(a),cao+.16)],[.013,.006],than,3,.8)
        for k in range(n):
            z=1-2*(k+.5)/n; a=k*2.399+seed; q=math.sqrt(1-z*z)*(.82+.3*g.uniform()); c=np.array([q*ban[0]*math.cos(a),q*ban[0]*math.sin(a),tam+z*ban[1]]); d=np.array([q*math.cos(a),q*math.sin(a),z*.7+.45]); d/=np.linalg.norm(d); t=np.cross(d,[0,0,1.]); t/=np.linalg.norm(t)+1e-9; b=np.cross(t,d); w=g.uniform(0,TAU); e1=t*math.cos(w)+b*math.sin(w); e2=np.cross(d,e1); h=co*g.uniform(.85,1.15)
            L.tu(*(c+h*(sx*e1+sy*e2)+d*(.0 if sx*sy>0 else -.05) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))),la(ds[k%len(ds)]),[day+(1.08-day)*(z*.5+.5)]*4,UV1)
        M.phan[ten]=(L,dict(la=1))
    tan('cay',(8,),19,.66,(.29,.21),.24,1,.5,2); tan('cay2',(9,8,9),17,.66,(.33,.16),.24,7,.5,2)
    tan('cayXa',(8,),12,.64,(.27,.2),.29,3,.45,0); tan('cayXa2',(9,8),12,.64,(.31,.16),.29,6,.45,0); [M.th.setdefault(t,[]) for t in('cayXa','cayXa2')]      # rung ven duong: it mang la hon
    for ten,k,s_ in(('cayHoa',10,5),('cayCam',11,9),('cayTim',12,13),('cayVang',13,17)): tan(ten,(k,k,k,8) if k in(12,13) else (k,),12,.66,(.26,.19),.25,s_,.46,2,.62); M.th.setdefault(ten,[])
    # cau, dua: tau la nuong, moi tau hai nua gap chu V
    L=Luoi(); L.ong([(0,0,0),(.015,0,.4),(.02,.005,.80)],[.028,.018,.014],than,6,.9)
    for k in range(14):
        a=k*2.399; nh=(1.35,.85,.35)[k%3]; R=.33-.03*(k%3==0); ca,sa=math.cos(a),math.sin(a); G=[];U_=[]
        for j in range(4): t=j/3; x=R*t; z=.80+nh*x-1.15*t*t*R*(1.05-nh*.25); G.append([(.02+ca*x-sa*q*R*.34,.005+sa*x+ca*q*R*.34,z-abs(q)*.05*(.6+t)) for q in(-1,0,1)]); U_.append([(.02+.96*t,.5+.40*q) for q in(-1,0,1)])
        L.luoi(G,la(14),.95 if k%3 else 1.05,U_)
    M.phan['dua']=(L,dict(la=1))
    for ten,k in(('buiCay',9),('buiHoa',10),('buiCam',11)):
        L=Luoi()
        for q in range(3): a=q*TAU/3; ca,sa=math.cos(a),math.sin(a); L.tu(*((x*.62*ca-(.25-.35*y)*sa,x*.62*sa+(.25-.35*y)*ca,y*1.15-.1) for x,y in((-1,0),(1,0),(1,1),(-1,1))),la(k),[.55,.55,1.05,1.05],UV1)
        L.tu((-.55,-.55,.62),(.55,-.55,.7),(.55,.55,.62),(-.55,.55,.7),la(k),1.08,UV1); M.phan[ten]=(L,dict(la=1,vua=1)); M.th.setdefault(ten,[])
    thep=M.vl('thep','#c9ced2'); L=M.p('denV',nho=1); L.hop(0,0,0,.12,.12,.55,M.vl('ao','#ffffff')); L.hop(0,0,.55,.16,.16,.16,M.vl('denSang','#fff1cf',5))
    L=M.p('ghe',nho=1); g_=M.vl('go','#a9794f',7); L.hop(0,0,.38,1.8,.5,.09,g_); L.hop(0,.24,.6,1.8,.07,.35,g_); [L.hop(x,0,0,.1,.45,.38,M.vl('quan','#30343c')) for x in(-.7,.7)]
def luong(M,P,rng,day=1.6,mau=None,co=(.5,.95)):      # bon cay thap: chup thang vao anh nen bang Blender. mau: dai loai cay theo cum
    if not hasattr(M,'bui'): M.bui=[]
    mau=mau or (0,1,0,2,1,3,0,1,4,0,5)
    for g in ds_n(P):
        x0,y0,x1,y1=g.bounds; p0=g.buffer(0)
        for _ in range(int(g.area*day*(x1-x0)*(y1-y0)/max(g.area,.1))):
            p=Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
            if p0.contains(p): t=math.sin(p.x*.31+2*math.sin(p.y*.17))+math.sin(p.y*.37+p.x*.11); M.bui.append((p.x,p.y,float(rng.uniform(*co)),mau[int((t+2)/4.001*len(mau))]))
def da_be(M,V):       # bang mau nha theo sa ban nha mau 30/12/2026: da be, vach xam dam, vien dong, gach bong gio dong, san mai sam
    bang_mau(M,V); vat_lop(M,V); return V.doi(KI='CUA',KA='CUA',SHOP='CUAH',TR='BE',TRT='DECK',DO='DONG',DA='XAMD',XT='XAMD',BG='BGD',GO='LAM',CAM='DECK',RAO='LAM',BT='BEM',LC='LANG',MD='DECK',PV='DECK')
def khung(L,xa,xb,z0,z1,y0,y1,r,t,m1,m2,trai=True,phai=True,n=4,chan=(True,True)):
    """Khung vien trang bo goc (chu U up): mat ngoai va mat truoc m1, long trong m2. y0 la mat truoc"""
    def vien(d):
        P=[]; a,b,zz=xa+d,xb-d,z1-d; q=max(r-d,.05)
        if trai: P+=[(a,z0)] if chan[0] else []; P+=[(a+q-q*math.cos(k/n*math.pi/2),zz-q+q*math.sin(k/n*math.pi/2)) for k in range(n+1)]
        else: P+=[(xa,zz)]
        if phai: P+=[(b-q+q*math.sin(k/n*math.pi/2),zz-q+q*math.cos(k/n*math.pi/2)) for k in range(n+1)]; P+=[(b,z0)] if chan[1] else []
        else: P+=[(xb,zz)]
        return P
    A,B=vien(0),vien(t); f=lambda P,y:[(x,y,z) for x,z in P]
    L.luoi([f(A,y1),f(A,y0)],m1); L.luoi([f(A,y0),f(B,y0)],m1); L.luoi([f(B,y0),f(B,y1)],m2,.8)
def moc(L,s):      # s=-1: ban soi guong qua truc x; dao thu tu tam giac de giu huong mat
    if s>0: return L
    class G:
        def tu(_,a,b,c,d,m,ao=1,uv=None): q=[(-p[0],*p[1:]) for p in(a,b,c,d)]; L.tu(q[1],q[0],q[3],q[2],m,ao,[uv[1],uv[0],uv[3],uv[2]] if uv else None)
        def hop(_,x,y,z,w,h,t,m,rot=0,ao=1,day=False,aoDuoi=None): L.hop(-x,y,z,w,h,t,m,-rot,ao,day,aoDuoi)
        def luoi(_,g,m,ao=1,uv=None,kin=False): L.luoi([[(-p[0],*p[1:]) for p in h] for h in g],m,ao)
    return G()
class xoay:      # quay 180 do quanh truc dung: dung mat sau bang chinh ham cua mat truoc
    def __init__(s,L): s.L=L
    def hop(s,x,y,z,w,h,t,m,rot=0,ao=1,day=False,aoDuoi=None): s.L.hop(-x,-y,z,w,h,t,m,rot,ao,day,aoDuoi)
    def luoi(s,g,m,ao=1,uv=None,kin=False): s.L.luoi([[(-p[0],-p[1],p[2]) for p in h] for h in g],m,ao)
def tam(L,x0,x1,y,z0,z1,m,sau=False,ao=1,uv=None):      # tam dung quay ra truoc (-y) hoac sau
    vl=getattr(L,'bang',None)
    if vl:
        if m==vl.get('LANG') and L.kinh is not None: tam(L.kinh,x0,x1,y,z0,z1,m,sau,ao); z0=z1-.07; m=vl['DO']      # lan can: kinh trong va tay vin dong
        elif m==vl['CUA']: m=vl['CUAN'] if x1-x0<1.15 else m; uv=UV1; ao=1
        elif m==vl['CUAH']: uv=UV1; ao=1
    if sau: L.tu((x1,y,z0),(x0,y,z0),(x0,y,z1),(x1,y,z1),m,ao,uv)
    else: L.tu((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),m,ao,uv)
def phan_nha(M,V,ten,s=1,nho=False):
    L=moc(M.p(ten,**(dict(nho=1) if nho else {})),s)
    if 'CUAH' not in V: return L
    L.bang=dict(LANG=V['LANG'],CUA=V['CUA'],CUAN=V['CUAN'],CUAH=V['CUAH'],DO=V['DO']); L.kinh=None if nho else moc(M.p(ten+'k',trong=1),s); return L
def khoi_nha(L,V,w,F,B,H,vien=.9):       # than nha rong, tuong chan mai, dai gach cam truoc sau
    L.hop(0,(F+B)/2,0,w,B-F,H,V['TR']); a=w/2
    for x in(-a+.06,a-.06): L.hop(x,(F+B)/2,H,.12,B-F,vien,V['TR'])
    for y in(F+.08,B-.08): L.hop(0,y,H,w,.16,vien,V['TR'])
    L.tu((-a+.12,F+.16,H+.03),(a-.12,F+.16,H+.03),(a-.12,B-.16,H+.03),(-a+.12,B-.16,H+.03),V['TRT'])
    for y in(F+1.1,B-1.1): L.tu((-a+.12,y-.95,H+.06),(a-.12,y-.95,H+.06),(a-.12,y+.95,H+.06),(-a+.12,y+.95,H+.06),V['CAM'])
def garden(M,V,ten,s,b,truoc,don=False):
    """Garden Home 6 m: ba tang, khung trang bo goc phia ngoai, cot gach bong gio, ban cong kinh, lam go. b: be sau khoi nha; truoc: san truoc"""
    L=phan_nha(M,V,ten,s); F=-b/2; B=b/2; W1=F+1.35; H=11.75
    khoi_nha(L,V,6,W1,B-.9,H); tam(L,-3,3,W1-.02,0,H-.05,V['DA'],ao=.85)
    khung(L,-3,3,0,4.45,F-.1,W1,.95,.36,V['TR'],V['DO'],False,True)                        # cong tang tret
    khung(L,-2.75 if don else -3,1.95,4.1,12.55,F-.25,W1,.95,.36,V['TR'],V['DO'],don,True)      # khung lon tang 2, 3: khung don mot nha hoac khung doi vat qua hai nha
    khung(L,-2.79 if don else -3,1.99,4.06,12.6,F-.2,F-.12,.98,.1,V['DO'],V['DO'],don,True)      # chi dong vien ngoai
    L.hop(2.47,(F+W1)/2,4.45,1.04,W1-F-.1,7.3,V['BG'])                                      # cot gach bong gio
    L.hop(-.52,(F+W1)/2-.05,7.72,4.9,W1-F+.1,.34,V['TR'],day=True)                          # san ban cong tang 3
    for z in(4.5,8.06): tam(L,-2.95,1.55,F,z,z+1.0,V['LC'])
    tam(L,-2.8,1.5,W1-.35,10.35,12.1,V['GO'])                                                # lam go tren cung
    for z in(4.55,8.1): tam(L,-2.3,.35,W1-.05,z,z+2.35,V['KI'])
    tam(L,.75,1.4,W1-.05,9.3,10.2,V['KI']); tam(L,.1,1.5,F+.45,4.5,7.7,V['GO'])
    tam(L,-.2,2.45,W1-.05,.15,3.5,V['KA']); tam(L,-2.35,-.95,W1-.06,.05,2.75,V['GO']); L.hop(-2.95,(F+W1)/2,0,.12,W1-F,H,V['XT'])
    # mat sau: ban cong nho, cua, tuong bong gio
    tam(L,-3,3,B-.88,0,H,V['TR'],True)
    for z in(4.2,7.8): L.hop(-.9,B-.45,z-.1,3.9,.95,.24,V['TR'],day=True); tam(L,-2.8,1.0,B,z+.14,z+1.1,V['LC'],True); tam(L,-2.4,.6,B-.84,z+.2,z+2.5,V['KI'],True)
    L.hop(2.1,B-.5,4.1,1.6,.75,7.5,V['BG']); tam(L,-2.6,1.6,B-.84,.15,2.8,V['KI'],True); L.hop(-.5,.6,H,2.6,1.7,.4,V['BEM']); L.hop(-.5,.6,H+.4,2.2,1.3,.06,V['LAM'])
    khung(L,-3,3,4.0,12.2,B+.12,B-.9,.8,.3,V['TR'],V['DO'],True,True) if 0 else L.hop(0,B-.35,H+.2,6,1.5,.32,V['DO'],day=True)
    khung(xoay(L),-1.7 if don else -2.9,2.9 if don else 3,4.0,11.6,-B-.12,-B+.88,.85,.32,V['TR'],V['DO'],don,don)          # khung sau
    # san truoc, rao dong, cong, tru trang, san sau
    G=moc(M.p(ten+'n',nho=1),s); Y=F-truoc
    tam(G,-3,1.9,Y,.25,1.95,V['RAO']); tam(G,1.9,-3,Y+.05,.25,1.95,V['RAO'],False,.7); G.hop(2.45,Y,0,1.05,.4,2.15,V['TR']); G.hop(2.45,Y,2.15,1.2,.55,.1,V['DO']); G.tu((2.2,Y-.21,.25),(2.7,Y-.21,.25),(2.7,Y-.21,1.4),(2.2,Y-.21,1.4),V['XT'])
    G.hop(-3,(F+Y)/2,0,.1,truoc,1.7,V['BT']); G.hop(-3,B+.8,0,.1,1.7,1.7,V['BT']); G.hop(0,B+1.6,0,6,.08,1.4,V['HANG'])
    G.hop(-1.9,F-.5,0,1.7,.7,1.1,V['HANG']); G.hop(-2.2,F+.35,8.06,.5,.4,1.3,V['HANG']); G.hop(-2.1,F+.35,4.5,.5,.4,1.2,V['HANG'])
def retail(M,V,ten,s,b,don=False):
    """Retail Home 6 m: tret cua hang, ba tang tren, khung trang tu dat, san bo goc, bon cay"""
    L=phan_nha(M,V,ten,s); F=-b/2; B=b/2; W1=F+1.5; H=14.6; khoi_nha(L,V,6,W1,B-.6,H); tam(L,-3,3,W1-.02,0,H,V['DO'],ao=.9)
    khung(L,-2.8 if don else -3,2.9,0,15.4,F-.1,W1,1.1,.36,V['TR'],V['DO'],don,True); khung(L,-2.84 if don else -3,2.94,0,15.45,F-.06,F+.03,1.13,.1,V['DO'],V['DO'],don,True)
    L.hop(-.2,(F+W1)/2,4.25,5.7,W1-F+.15,.42,V['TR'],day=True); L.hop(2.2,(F+W1)/2+.1,4.6,.85,W1-F-.3,6.9,V['BG'])
    khung(L,-3,1.75,4.6,8.35,F-.02,W1,.8,.3,V['TR'],V['DO'],False,True); L.hop(-.65,(F+W1)/2,11.2,4.6,W1-F+.1,.36,V['TR'],day=True)
    for z in(4.68,8.36,11.56): tam(L,-2.95,1.6,F+.03,z,z+1.0,V['LC']); tam(L,-2.95,1.6,F-.03,z,z+.3,V['HANG'])
    for z in(4.7,8.4,11.6): tam(L,-2.5,1.1,W1-.05,z,z+2.5,V['KI'])
    tam(L,-2.8,2.4,W1-.3,14.0,15.0,V['GO']); L.hop(-2.95,(F+W1)/2,0,.16,W1-F,H,V['XT'])
    tam(L,-2.6,2.5,W1-.06,.15,3.85,V['SHOP'])
    tam(L,-3,3,B-.58,0,H,V['TR'],True)
    for z in(4.6,8.0,11.4): L.hop(-.4,B-.3,z-.2,4.8,.7,.24,V['TR'],day=True); tam(L,-2.6,1.8,B,z+.05,z+1.0,V['LC'],True); tam(L,-2.3,1.2,B-.54,z+.1,z+2.5,V['KI'],True)
    tam(L,-2.6,2.3,B-.54,.15,3.4,V['KA'],True); L.hop(-.4,.4,H,2.6,1.7,.4,V['BEM']); L.hop(-.4,.4,H+.4,2.2,1.3,.06,V['LAM'])
    khung(xoay(L),-2.85,2.85 if don else 3,0,11.7,-B-.2,-B+.55,.95,.34,V['TR'],V['DO'],True,don,3)
    # gian lam dong phu san sau tang 4 (thay ro tren sa ban)
    for y in(B-.35,B-3.3): L.hop(0,y,H+.75,6,.3,.3,V['DO'],day=True)
    L.hop(2.85,B-1.8,H+.75,.3,3.2,.3,V['DO'],day=True); L.hop(-1.6,B-1.8,H+.78,2.4,2.8,.2,V['DO'],day=True)
    for k in range(7): L.hop(1.15,B-.75-k*.36,H+.8,3.1,.13,.16,V['DO'],day=True)
def twin(M,V,ten,s,b):
    """Twin Villa: nua can song lap rong 6,2 m, vach chung ben x=-3,1"""
    L=phan_nha(M,V,ten,s); F=-b/2; B=b/2; W1=F+1.5; H=11.75; khoi_nha(L,V,6.2,W1,B-.8,H); tam(L,-3.1,3.1,W1-.02,0,H,V['DA'],ao=.85)
    khung(L,-3.05,3.3,0,4.4,F-.15,W1,.9,.36,V['TR'],V['DO'],True,False); khung(L,-3.05,3.3,4.0,12.6,F-.3,W1,1.0,.38,V['TR'],V['DO'],True,False)
    khung(L,.1,3.3,4.2,8.1,F-.1,W1,.8,.3,V['TR'],V['DO'],True,False); L.hop(.2,(F+W1)/2,7.75,6.1,W1-F+.1,.3,V['TR'],day=True)
    for z in(4.45,8.05): tam(L,-2.7,3.2,F-.05,z,z+1.05,V['LC'])
    for x0,x1 in((-2.4,.0),(1.6,2.3)):
        for z in(4.5,8.1): tam(L,x0,x1,W1-.05,z,z+2.5,V['KI'])
    tam(L,-2.7,3.0,W1-.3,10.6,12.2,V['GO']); tam(L,.6,2.6,W1-.05,.1,2.9,V['KA']); tam(L,-2.2,-.2,W1-.05,.8,2.4,V['KA'])
    L.hop(-3.1,(F+W1)/2,0,.2,W1-F,H,V['XT'])
    for y in(-3,0,3.5):
        for z in(1.2,4.9,8.5): L.tu((3.12,y-.45,z),(3.12,y+.45,z),(3.12,y+.45,z+1.7),(3.12,y-.45,z+1.7),V['CUAN'],1,UV1)
    for z in(4.2,7.8): L.hop(0,B-.4,z-.1,5.6,.85,.24,V['TR'],day=True); tam(L,-2.7,2.7,B,z+.14,z+1.1,V['LC'],True); tam(L,-2.2,2.0,B-.75,z+.2,z+2.5,V['KI'],True)
    tam(L,-3.1,3.1,B-.78,0,H,V['DA'],True); khung(xoay(L),-3.2,3.05,4.0,12.1,-B-.18,-B+.8,1.0,.36,V['TR'],V['DO'],False,True); L.hop(2.75,B-.4,4.3,.6,.7,7.2,V['BG']); tam(L,-2.4,2.4,B-.75,.1,3,V['KI'],True); L.hop(.4,1,H,2.6,2.2,.45,V['BEM']); L.hop(.4,1,H+.45,2.2,1.8,.06,V['LAM'])
    G=moc(M.p(ten+'n',nho=1),s); Y=F-2.6; G.hop(0,Y,0,6.4,.22,1.75,V['TR']); G.hop(1.7,Y-.02,0,1.7,.3,1.85,V['RAO']); G.hop(0,Y-.7,0,6.2,.8,.7,V['HANG']); G.hop(2.6,F-.6,0,.9,.8,1.6,V['HANG'])
def san_tron(L,V,x0,x1,y0,y1,z,day=.42,r=.95,sau=False):      # san ban cong bo goc phia truoc, vien da be, chi dong, day dong
    P=orient(hb(x0,y0,x1,y1).buffer(-r).buffer(r,quad_segs=4)); C=np.array(P.exterior.coords); n=len(C); f=lambda z_:np.c_[C,np.full(n,z_)]
    L.luoi([f(z),f(z+.1)],V['DO']); L.luoi([f(z+.1),f(z+day)],V['TR']); q=f(z+day)[:-1]; o=L.dinh(q,V['SAN']); L.i+=[v for k in range(1,len(q)-1) for v in(o,o+k,o+k+1)]; o=L.dinh(f(z)[:-1],V['DO'],.6); L.i+=[v for k in range(1,len(q)-1) for v in(o,o+k+1,o+k)]; return C
def oasis(M,V,ten,a,b):
    """Oasis Villa theo mo hinh nha mau: be trai la gara co san hien rong tang 2, giua la khoi lui voi hai ban cong tron goc va mai bay lon,
    be phai la khoi da be cao suot co hai dai gach bong gio kep o kinh, phong khach cao hai tang. Mat sau: khung be bo goc, ban cong kinh, choi vuon"""
    L=phan_nha(M,V,ten); F=-b/2; B=b/2; A=a/2; y1=F+1.6
    # khoi da be ben phai (cao 3 tang ruoi, vach ben gan dac)
    x0,x1=A-4.1,A; L.hop((x0+x1)/2,(y1+B)/2+.2,4.3,x1-x0,B-y1-.4,8.6,V['TR']); L.hop((x0+x1)/2,(y1+B)/2+.9,0,x1-x0,B-y1-1.8,4.3,V['DA'])
    for x in(x0+.3,x1-.3): L.hop(x,y1+.5,0,.6,1.8,4.4,V['TR'])
    L.hop((x0+x1)/2,(y1+B)/2,12.9,x1-x0+.1,B-y1+.1,.14,V['DO'])
    f=y1-.0
    for u0,u1 in((x0+.35,x0+1.2),(x1-1.2,x1-.35)): tam(L,u0,u1,f-.03,4.9,12.6,V['BG'])
    tam(L,x0+1.25,x1-1.25,f-.02,4.6,12.7,V['DA']); tam(L,x0+1.45,x1-1.45,f-.05,6.6,9.6,V['KI']); tam(L,x0+1.45,x1-1.45,f-.05,10.4,12.2,V['KI']); L.hop((x0+x1)/2,f-.35,6.0,1.7,.8,.35,V['DO'],day=True); tam(L,x0+1.3,x1-1.3,f-.76,6.35,7.4,V['LC'])
    tam(L,x0+.75,x1-.75,f+.12,.1,5.9,V['KA']); [L.hop(x,f+.05,.1,.09,.14,5.8,V['DO']) for x in(x0+.8,(x0+x1)/2,x1-.8)]; [L.hop((x0+x1)/2,f+.05,z,x1-x0-1.5,.14,.12,V['DO']) for z in(3.1,5.8)]
    # gara va san hien
    g0,g1=-A,x0; L.hop((g0+g1)/2,F+4.2,0,g1-g0,5,3.5,V['DA']); tam(L,g0+.4,g0+3.2,F+1.68,.05,3.0,V['XT']); tam(L,g1-2.3,g1-.6,F+1.68,.05,3.1,V['DO']); L.hop(g0+.12,F+1.6,0,.24,3.4,4.0,V['TR'])
    L.hop((g0+g1)/2,(F+B)/2-.4,3.5,g1-g0,b-1.4,.7,V['TR'],day=True); L.hop((g0+g1)/2,F+.33,3.42,g1-g0,.1,.12,V['DO']); tam(L,g0+.1,g1-.1,F+.36,4.2,5.25,V['LC']); L.hop(g0+1,F+.8,4.2,1.4,.5,.75,V['HANG'])
    # khoi lui, hai ban cong tron goc, mai bay
    c0,c1=g0+.9,g1; w0=F+3.6; L.hop((c0+c1)/2,(w0+B)/2-.2,4.2,c1-c0,B-w0-.6,7.6,V['DA'])
    for z in(4.35,8.1): tam(L,c1-3.4,c1-.5,w0-.04,z,z+2.8,V['KI']); tam(L,c0+.4,c0+1.2,w0-.04,z+.6,z+2.6,V['KI'])
    for z in(7.55,11.3): san_tron(L,V,c0-.55,c1+.4,F+1.5,w0+2,z); tam(L,c0-.2,c1-.05,F+1.56,z+.42,z+1.42,V['LC']); L.tu((c0-.5,w0+1.4,z+.42),(c0-.5,F+2.4,z+.42),(c0-.5,F+2.4,z+1.42),(c0-.5,w0+1.4,z+1.42),V['LC'])
    L.hop((c0+c1)/2+.4,(w0+B)/2+.6,11.7,(c1-c0)*.7,(B-w0)*.45,2.7,V['DA']); L.hop(c0+.6,w0-.3,11.7,.35,.5,2.7,V['DA']); san_tron(L,V,c0-.9,c1+1.6,F+1.1,B-3.2,14.4,.5,1.1)
    # mat sau: khung be bo goc, vach xam nhat, ban cong kinh, dai gach bong gio
    khung_sau=lambda xa,xb,z0,z1:[L.hop(xa+.2,B+.1,z0,.4,1.1,z1-z0,V['TR']),L.hop(xb-.2,B+.1,z0,.4,1.1,z1-z0,V['TR']),L.hop((xa+xb)/2,B+.1,z1-.45,xb-xa,1.1,.45,V['TR'],day=True),L.hop((xa+xb)/2,B+.12,z1-.95,xb-xa-.8,1.0,.5,V['DO'],day=True)]
    khung_sau(-A+.6,A-3,3.7,11.4); tam(L,-A+1,A-3.4,B-.42,4,10.5,V['BT'],True); L.hop((-A+A-3)/2+.3,B+.1,3.4,a-3.6,1.1,.5,V['TR'],day=True)
    for x in(-A+1.6,-A+3.6): tam(L,x,x+.8,B-.38,4.6,6.8,V['KI'],True); tam(L,x,x+.8,B-.38,8,10.2,V['KI'],True)
    tam(L,A-5.6,A-3.8,B-.38,7.7,10.4,V['KI'],True); tam(L,A-6,A-3.4,B+.66,7.4,8.4,V['LC'],True); L.hop(A-4.7,B+.1,7.1,2.8,1.1,.3,V['TR'],day=True); tam(L,A-3.3,A-2.7,B+.02,4.2,11.2,V['BG'],True)
    for x in(A-2.4,A-1.1): tam(L,x,x+.8,B+.02,5,7,V['KI'],True); tam(L,x,x+.8,B+.02,8.6,10.8,V['KI'],True)
    for x in(-A+1,-A+3.4,A-5): tam(L,x,x+1.5,B-.38,.4,3,V['KI'],True)
    # cong, tuong rao, vuon, choi san sau
    G=M.p(ten+'n',nho=1); Y=F-2.4; G.hop(-A+.4,Y+.2,0,3,.5,2.3,V['TR']); G.hop(-A+1.5,Y+.2,2.3,5.6,1.3,.25,V['TR'],day=True); G.hop(1.6,Y,0,a-4.4,.2,1.7,V['RAO']); G.hop(A+.5,(F+B)/2-1,0,.22,b+4,1.7,V['TR']); G.hop(0,B+3.0,0,a+1.2,.2,1.7,V['TR'])
    for x in(-A+1.2,-A+4.2):
        for y in(B+.9,B+2.7): G.hop(x,y,0,.18,.18,2.6,V['XT'])
    G.hop(-A+2.7,B+1.8,2.6,3.6,2.3,.16,V['XT'],day=True); G.hop(-A+2.7,B+1.8,2.76,3.1,1.8,.05,V['LANG']); G.hop(2,F-1.6,0,3,.8,.8,V['HANG']); G.hop(A-1,F-1.4,0,1.4,1.4,1.2,V['HANG'])
def don_gian(M,V,ten,kieu,s):
    if kieu in('gh','do','rh'): V=da_be(M,V)
    return don_gian_(M,V,ten,kieu,s)
def don_gian_(M,V,ten,kieu,s):
    """Nha minh hoa cua cac phan khu chua cong bo thiet ke: 6 x 12 m"""
    L=phan_nha(M,V,ten,s); n,mai,H={'gh':(3,'t',11.6),'do':(3,'d',11.2),'rh':(4,'t',14.8),'pv':(3,'p',11.4),'tm':(3,'g',10.4),'gf':(4,'g',12.6),'ng':(3,'n',10)}[kieu]; F,B=-6,6; W1=F+1.2
    L.hop(0,(W1+B)/2,0,6,B-W1,H,V['TR']); tam(L,-3,3,W1-.02,0,H,V['DA'] if kieu in('gh','rh','do','pv') else V['BT'],ao=.9)
    for f in range(1,n): z=H/n*f; L.hop(0,F+.6,z-.12,5.9,1.25,.3,V['TR'],day=True); tam(L,-2.8,2.8,F,z+.18,z+1.1,V['LC']); tam(L,-2.3,1.6,W1-.05,z+.25,z+2.4,V['KI']); tam(L,-2.3,1.6,B+.02,z+.25,z+2.3,V['KI'],True)
    tam(L,-2.6,2.5,W1-.05,.1,3.0,V['KA']); L.hop(-2.92,F+.6,0,.16,1.3,H,V['TR'] if kieu!='gf' else V['CAM']); tam(L,1.75,2.8,F+.1,H/n,H-.4,V['BG'])
    if mai=='g' or mai=='n':
        m=V['MX'] if mai=='g' else V['MD']; z=H+1.9
        L.luoi([[(-3.1,F-.2,H),(-3.1,B+.2,H)],[(0,F-.2,z),(0,B+.2,z)],[(3.1,F-.2,H),(3.1,B+.2,H)]],m)
        for y,q in((F-.05,0),(B+.05,1)): P=[(-3,y,H),(3,y,H),(0,y,z-.1)]; P=P if (q==0) else P[::-1]; L.tu(*P,P[2],V['TR'])
    else:
        L.hop(0,F+.55,H,6,1.2,.35,V['TR'],day=True)
        L.tu((-2.9,W1,H+.12),(2.9,W1,H+.12),(2.9,B-.1,H+.12),(-2.9,B-.1,H+.12),V['TRT'] if mai=='t' else V['MD'] if mai=='d' else V['PV']); [L.hop(x,(W1+B)/2,H,.12,B-W1,.55,V['TR']) for x in(-2.94,2.94)]
        if kieu in('gh','do','rh'): L.hop(0,B-.15,H,6,.3,.8,V['TR']); L.hop(0,W1+.4,H,6,.8,.8,V['TR']); L.hop(-.4,1,H+.1,2.4,1.6,.4,V['BEM'] if 'BEM' in V else V['TR'])
def dat(M,ten,x,y,g,s3=(1,1,1)): M.dat(ten,x,y,.05,rad(g)+math.pi/2,s3); ten+'k' in M.phan and M.dat(ten+'k',x,y,.05,rad(g)+math.pi/2,s3)        # g: huong mat tien; mat tien mau quay ve -y
def o_dat(q,tr,sa):       # o dat (hinh chu nhat) cua mot nha
    c,s=math.cos(rad(q['g'])),math.sin(rad(q['g'])); u=(q['b']/2+tr-(q['b']/2+sa))/2; return cn_(q['x']+c*u,q['y']+s*u,q['b']+tr+sa,q['a'],q['g'])
SAN_=dict(GH=(2.6,1.6),PGH=(6.0,.9),RH=(.3,.3),TV=(2.6,1.2),OV=(1.6,1.4))
def alto():
    N=D['nha']; X=[(q['x'],q['y']) for q in N]; tam_=((min(x for x,_ in X)+max(x for x,_ in X))/2,(min(y for _,y in X)+max(y for _,y in X))/2); M,V,S,rng=moi_(tam_)
    VN=da_be(M,V); cay_lop(M)
    for s in(1,-1): garden(M,VN,f'g{s}',s,12.7,2.6); garden(M,VN,f'p{s}',s,13.6,6.0); retail(M,VN,f'r{s}',s,13.2); twin(M,VN,f't{s}',s,16.3); garden(M,VN,f'gd{s}',s,12.7,2.6,True); garden(M,VN,f'pd{s}',s,13.6,6.0,True); retail(M,VN,f'rd{s}',s,13.2,True)
    oasis(M,VN,'o',11.6,14.7); lo_=[]; nhaU=[]
    # so thu tu trong day de lat guong tung doi
    for k,q in enumerate(N):
        tr,sa=SAN_[q['l']]; lo_.append(o_dat(q,tr,sa)); nhaU.append(o_dat(q,0,0)); P=N[k-1] if k else None
        ke=P and P['l']==q['l'] and math.hypot(P['x']-q['x'],P['y']-q['y'])<q['a']*1.35; q['k']=P['k']+1 if ke else 0; q['s']=1 if q['k']%2 else -1; q['don']=q['k']%5 in(0,1,2) if q['l'] in('GH','PGH','RH') else False
    # nhip mat dung theo sa ban: ba khung don roi mot khung doi. Nua khung doi phai mo ve phia can ghep
    for k,q in enumerate(N):
        if q['l'] not in('GH','PGH','RH') or q['don']: continue
        p=N[k+1] if q['k']%5==3 and k+1<len(N) and N[k+1]['k']==q['k']+1 else N[k-1] if q['k']%5==4 else None
        if p is None: q['don']=True; continue
        a=rad(q['g'])+math.pi/2; q['s']=1 if (p['x']-q['x'])*math.cos(a)+(p['y']-q['y'])*math.sin(a)<0 else -1
    # Twin Villa: vach chung phai quay ve can ghep doi (cach nhau dung 6,2 m)
    TV=[q for q in N if q['l']=='TV']
    for q in TV:
        p=min((p for p in TV if p is not q),key=lambda p:math.hypot(p['x']-q['x'],p['y']-q['y'])); a=rad(q['g'])+math.pi/2; q['s']=1 if (p['x']-q['x'])*math.cos(a)+(p['y']-q['y'])*math.sin(a)<0 else -1
    for q in N:
        l=q['l']; b0={'GH':12.7,'PGH':13.6,'RH':13.2,'TV':16.3}.get(l)
        if l=='OV': dat(M,'o',q['x'],q['y'],q['g'],(q['a']/11.6,q['b']/14.7,1)); dat(M,'on',q['x'],q['y'],q['g'],(q['a']/11.6,1,1)); continue
        w=6.2 if l=='TV' else 6; t={'GH':'g','PGH':'p','RH':'r','TV':'t'}[l]+('d' if q['don'] else '')+str(q['s']); dat(M,t,q['x'],q['y'],q['g'],(q['a']/w,q['b']/b0,1))
        if l!='RH': dat(M,t+'n',q['x'],q['y'],q['g'],(q['a']/w,1,1))
        if l in('GH','PGH') and q['i']%5 not in(1,3):
            c,s=math.cos(rad(q['g'])),math.sin(rad(q['g'])); f=q['b']/2+(SAN_[l][0]-4.2 if l=='GH' else 1.9); u=1.0*q['s']*q['a']/6; M.dat('xe',q['x']+c*f-s*-u*-1,q['y']+s*f+c*-u*-1*-1,.12,rad(q['g']),1,int(rng.integers(1,9)))
    LO=U(lo_).buffer(.02); NH=U(nhaU)
    # ---- duong
    R=dict(tay=([(400,470),(430,600),(455,700),(480,800),(506,900),(535,1000),(562,1100),(592,1200),(622,1300),(652,1400),(684,1500),(714,1600),(744,1700),(774,1800),(802,1900),(832,2000),(862,2100),(885,2190)],12,4),
     bac=([(250,555),(400,522),(500,500),(600,480),(700,458),(900,405),(1000,385),(1100,360),(1250,322),(1400,280),(1500,252),(1600,222),(1700,190),(1790,160)],12,4),
     club=([(500,882),(600,868),(700,852),(850,812),(1000,768),(1100,742),(1180,722)],8,3),
     dailo=([(880,130),(940,260),(1000,385),(1060,490),(1112,600),(1172,720),(1232,850),(1290,955),(1340,1060),(1392,1170),(1448,1280),(1503,1390),(1558,1500),(1608,1600),(1645,1710),(1665,1885)],15,4),
     nam=([(850,2098),(1000,2062),(1200,2008),(1400,1950),(1540,1915),(1665,1885),(1800,1838),(1900,1800),(2000,1768),(2100,1738),(2200,1706),(2290,1682)],10,4),
     twin=([(765,865),(790,980),(815,1100),(838,1200),(866,1300),(893,1400),(920,1500),(947,1600),(973,1700),(998,1800),(1022,1900),(1046,2050)],7,2.5),
     zen=([(806,1036),(880,1026),(950,1012),(1000,1030),(1050,1082),(1100,1180),(1158,1300),(1208,1400),(1258,1500),(1300,1590),(1330,1660),(1312,1722),(1250,1760),(1180,1782),(1100,1802),(1000,1812)],6.5,2.5),
     tro=([(1210,350),(1245,420),(1292,520),(1336,600),(1384,700),(1432,800),(1482,900),(1532,1000),(1580,1080),(1626,1180),(1676,1290),(1732,1400),(1782,1500),(1830,1600),(1878,1700),(1905,1795)],7,2.5),
     b3=([(1530,240),(1560,320),(1605,500),(1638,620),(1665,700),(1692,800),(1722,900),(1758,1000),(1795,1100),(1822,1200),(1852,1300),(1882,1400),(1912,1500),(1935,1560)],7,3),
     n1=([(1290,505),(1400,476),(1500,450),(1592,425)],7,2.5), dong=([(1745,170),(1778,290),(1806,400),(1834,500),(1862,600),(1890,700),(1914,800),(1940,900),(1972,1000),(2004,1080),(2038,1180),(2072,1300),(2104,1400),(2136,1500),(2166,1600),(2196,1700),(2222,1790)],8,4),
     g1=([(1735,925),(1850,896),(1945,880)],7,2), g2=([(1815,1585),(1900,1562),(2000,1534),(2100,1506),(2150,1494)],7,2.5),
     ql=([(262,700),(300,830),(332,950),(370,1080),(402,1180),(450,1350),(504,1550),(545,1700),(592,1870),(630,2000),(682,2170)],7,2))
    LG=U([du(p,w) for p,w,v in R.values()]); VG=U([du(p,w+2*v) for p,w,v in R.values()]); xx=an(1665,1885); vx=tron(*xx,31); LG=U([LG,vx]).buffer(-2).buffer(2).buffer(3).buffer(-3); VG=U([VG,tron(*xx,37)]).buffer(4).buffer(-4)
    LG=LG.difference(LO.buffer(1.2)); daot=tron(*xx,9.6); KHU=vu([(230,560),(400,440),(880,320),(960,330),(1300,280),(1720,150),(1800,140),(1850,380),(1960,780),(2010,1000),(2120,1330),(2290,1720),(1900,1860),(1660,2010),(1500,1960),(900,2130),(730,2140),(690,2200),(620,2110),(520,1750),(390,1260),(310,950),(270,760)])
    S.phang(KHU.difference(NH),.05,V['CO']); S.phang(VG.difference(NH),.07,V['VH']); S.phang(LO.difference(NH),.08,V['SAN']); S.phang(LG.difference(daot),.11,V['NHUA'])
    khe=U([q.buffer(6) for q in lo_]).buffer(-5.6).difference(LO).difference(VG); S.phang(khe,.075,V['COM'])
    # vach ke, vach qua duong
    for k in('tay','bac','dailo','nam','dong','club','b3','tro'):
        l=LineString(cong(V_(R[k][0]),120))
        for a in np.arange(3,l.length-5,8):
            g=ops.substring(l,a,a+3.2).buffer(.09,cap_style=2)
            if not g.within(vx.buffer(4)): S.phang(g,.13,V['VACH'])
    for x,y,k in((905,410,'bac'),(705,455,'bac'),(478,505,'bac'),(405,565,'tay'),(500,845,'tay'),(545,935,'tay'),(650,1385,'tay'),(720,1620,'tay'),(860,2065,'tay'),(1015,455,'dailo'),(1125,680,'dailo'),(1205,825,'dailo'),(1595,1640,'dailo'),(1035,2055,'nam'),(1120,2030,'nam'),(1450,1940,'nam'),(1850,1810,'nam'),(1930,1790,'nam'),(2160,1720,'nam'),(1755,230,'dong'),(1935,850,'dong'),(2135,1470,'dong'),(785,845,'club'),(1030,755,'club')):
        l=LineString(cong(V_(R[k][0]),120)); s0=l.project(Point(an(x,y))); p,q=l.interpolate(s0),l.interpolate(s0+1); a=math.atan2(q.y-p.y,q.x-p.x); w=R[k][1]
        for j in np.arange(-w/2+.6,w/2-.3,1.0): S.phang(cn_(p.x-math.sin(a)*j,p.y+math.cos(a)*j,3.2,.5,math.degrees(a)),.135,V['VACH'])
    S.phang(daot.buffer(.6),.14,V['LAT']); S.khoi(daot,0,.5,V['BT'],V['CO']); rai_cay(M,daot.buffer(-2),12,rng,(4,7),.5)
    # dai xe dap xanh, quang truong doc Altus Boulevard
    bk=[(1042,405),(1100,520),(1152,650),(1212,770),(1266,880),(1322,990),(1388,1130),(1440,1230),(1492,1330),(1542,1440),(1590,1540),(1628,1605)]; quay=[(1112,392),(1182,560),(1292,800),(1402,1010),(1502,1230),(1622,1460),(1772,1782)]
    dd=vu(bk+[(1660,1690),(1720,1760),(1770,1790)]+quay[::-1]); dd=dd.difference(LO).difference(LG); S.phang(dd,.09,V['LATT']); S.phang(du(bk,2.8).difference(LG),.12,V['XD']); S.phang(du([(x+22,y-8) for x,y in bk],3.2).difference(LO),.1,V['CO'])
    dv=LineString(cong(V_([(x+58,y-14) for x,y in bk]),100))
    for a in np.arange(10,dv.length-12,17): p,q=dv.interpolate(a),dv.interpolate(a+1); g=cn_(p.x,p.y,10,5.5,math.degrees(math.atan2(q.y-p.y,q.x-p.x))); g=vong_mem(g).intersection(dd); S.phang(g,.11,V['CO']); rai_cay(M,g,4,rng,(4,6.5),.1); rai_cay(M,g,3,rng,(.7,1.2),.1,ten=('buiCay',))
    rai_cay(M,dd.buffer(-1),46,rng,(6,9),.1,ten=('dua',),tranh=du(bk,5))
    for a in np.arange(6,dv.length-6,9): p=dv.interpolate(a); g=p.buffer(6); M.dat('du',p.x+rng.uniform(3,6),p.y+rng.uniform(0,3),.1,a,1,1 if int(a)%2 else 128); M.dat('nguoi',p.x+rng.uniform(1,7),p.y+rng.uniform(-3,3),.1,a,1,int(rng.integers(1,9)))
    for t_,n_h in(('cayHoa',26),('cayCam',22),('cayTim',14)): rai_cay(M,dd.buffer(-1.2),n_h,rng,(3.4,5.2),.1,ten=(t_,),tranh=du(bk,5))
    # cay vang hai ben dai lo
    for d_ in(-9.3,9.3):
        l=LineString(cong(V_(R['dailo'][0][2:-1]),120)).parallel_offset(abs(d_),'left' if d_>0 else 'right'); hang_cay(M,l,10,rng,(5.5,7.5),.1,tranh=U([LO.buffer(1.5),vx.buffer(2)]),ten=('cayVang',))
    for k in range(30):
        a=k*TAU/30; p=(xx[0]+34*math.cos(a),xx[1]+34*math.sin(a)); (not LG.contains(Point(p)) and not LO.buffer(1.5).contains(Point(p))) and M.dat('cayVang',*p,.1,a,6.2)
    # cay duong
    for k,b in(('tay',9),('bac',9),('club',8),('nam',9),('twin',9),('zen',9),('tro',8.5),('b3',9),('n1',9),('dong',10),('g1',9),('g2',9)):
        p,w,v=R[k]; l=LineString(cong(V_(p),120))
        for d_ in(1,-1):
            o=l.parallel_offset(w/2+min(v,2)*.55,'left' if d_>0 else 'right'); [hang_cay(M,q,b,rng,(4.6,7),.1,tranh=U([LG,LO.buffer(1.1),dd])) for q in(getattr(o,'geoms',None) or [o])]
    # ---- Clubhouse
    kh=vu([(640,630),(700,612),(1035,515),(1085,700),(1100,722),(1000,748),(850,790),(700,832),(600,850),(560,740)]).difference(LO).difference(VG); S.phang(kh,.09,V['COM']); pl=vu([(545,612),(985,492),(1000,520),(700,608),(598,642),(560,640)]).difference(LO); S.phang(pl,.1,V['GACH'])
    A=vu([(712,602),(960,528),(980,600),(735,668)]); clubpv(M,V,S,A,9.4)
    hc=np.array(an(618,728)); hu=np.array(an(596,650))-hc; hu/=np.linalg.norm(hu); hv=np.array([hu[1],-hu[0]]); hP=lambda *P:orient(Polygon([tuple(hc+hu*y+hv*x) for x,y in P]).buffer(0))       # ho boi dai 25 m, dau bac phinh ra; hv ve phia dong
    hd=U([hP((-3.2,-12.5),(3.2,-12.5),(3.2,12.5),(-3.2,12.5)),Point(*(hc+hu*6+hv*4)).buffer(4.6),Point(*(hc+hu*9+hv*.5)).buffer(4.2)]).buffer(1).buffer(-1); S.phang(hd.buffer(1.5),.11,V['LAT']); S.phang(hd,.17,V['NUOCG'])
    for k in range(4): q=hc-hv*6.2+hu*(-9+k*4.6); M.dat('du',*q,.1,k,1.1,8); S.hop(*(q+hu*1.6),.1,.8,2,.35,V['TR'],math.atan2(hv[1],hv[0])+math.pi/2)
    ho_=tron(*an(877,700),10.8); S.phang(ho_.buffer(1.8),.11,V['CAT']); S.phang(ho_,.16,V['NUOCG']); h2=tron(*an(975,680),5.6); S.phang(h2.buffer(1.2),.11,V['LAT']); S.phang(h2,.13,V['CAT'])
    lo2=U([du(p,1.8,60) for p in([(690,690),(760,690),(830,740),(900,760),(980,720),(1020,640),(960,610),(860,630),(800,650),(740,680)],[(700,640),(715,720),(730,810)],[(1000,680),(1060,700),(1090,720)])]).intersection(kh); S.phang(lo2,.105,V['LAT']); tr=U([A.buffer(2),ho_.buffer(2.5),h2.buffer(1.5),lo2.buffer(.8),hd.buffer(4)])
    rai_cay(M,kh.buffer(-1),44,rng,(4,7.5),.1,tr); rai_cay(M,kh.buffer(-1),10,rng,(4,5.5),.1,tr,ten=('cayHoa',)); rai_cay(M,kh.buffer(-1),5,rng,(3.5,5),.1,tr,ten=('cayCam',)); rai_cay(M,kh.buffer(-1),9,rng,(5,8),.1,tr,ten=('dua',)); rai_cay(M,kh.buffer(-1),50,rng,(.6,1.2),.1,tr,ten=('buiCay',))
    vien_=lambda g,a,b:U(g).buffer(b).difference(U(g).buffer(a))
    luong(M,vien_([lo2],.25,1.5).intersection(kh).difference(U([hd.buffer(2.6),ho_.buffer(2.2),h2.buffer(1.4),A.buffer(.6)])),rng); luong(M,vien_([A],.5,2.6).intersection(kh).difference(U([ho_.buffer(2.2),lo2.buffer(.25),hd.buffer(2.6)])),rng,mau=(0,1,0,3,1)); luong(M,kh.difference(kh.buffer(-1.5)).difference(U([lo2.buffer(.2),pl])),rng,1.3,(0,0,1,0,2))
    # ---- Zen Garden
    z=mem([(925,1085),(955,1040),(1000,1045),(1050,1105),(1100,1205),(1158,1330),(1208,1430),(1256,1530),(1298,1620),(1304,1690),(1240,1738),(1150,1762),(1106,1700),(1078,1600),(1038,1480),(1000,1380),(985,1280),(955,1180)],110).difference(LO).difference(VG); S.phang(z,.09,V['COM'])
    h1=mem([(1050,1400),(1080,1375),(1125,1372),(1160,1395),(1160,1430),(1135,1455),(1085,1455),(1055,1435)],50); h3=mem([(1122,1502),(1160,1486),(1195,1510),(1200,1560),(1195,1600),(1225,1632),(1225,1672),(1180,1692),(1150,1668),(1152,1620),(1145,1582),(1112,1578),(1090,1558),(1098,1522)],80)
    dz=U([du(p,2,60) for p in([(960,1090),(1000,1150),(985,1230),(1010,1320),(1070,1345),(1160,1350),(1190,1400)],[(1070,1345),(1040,1410),(1060,1480),(1110,1470),(1190,1470),(1220,1540)],[(1060,1480),(1070,1540),(1120,1640),(1130,1720),(1200,1715),(1262,1670),(1240,1590),(1220,1540)])]).intersection(z.buffer(2)); S.phang(dz,.105,V['LAT'])
    for h in(h1,h3): S.phang(h.buffer(1.3),.115,V['LATT']); S.phang(h,.17,V['NUOCG'] if h is h1 else V['NU'])
    sv=mem([(985,1150),(1040,1130),(1070,1190),(1075,1260),(1045,1330),(1010,1300),(1000,1230)],40); S.phang(sv,.1,V['CAT'])
    for x,y,g in((1010,1155,-15),(1032,1205,-15)): p=an(x,y); choi(M,V,S,p,g,11.5,9)
    for x,y,g in((1268,1648,-25),(1245,1685,-35),(1204,1693,0)): p=an(x,y); choi(M,V,S,p,g,5.2,4.6,'MD')
    luong(M,vien_([dz],.25,1.7).intersection(z).difference(U([h1.buffer(1.5),h3.buffer(1.5),sv.buffer(.4)])),rng); luong(M,vien_([h3],1.4,2.8).intersection(z).difference(dz.buffer(.2)),rng,mau=(1,0,6,0,1,3)); luong(M,vien_([sv],.3,1.5).intersection(z).difference(dz.buffer(.2)),rng); luong(M,z.difference(z.buffer(-1.8)).difference(dz.buffer(.3)),rng,1.3,(0,0,1,0,4,0,2))
    cau=LineString(cong(V_([(1088,1512),(1112,1518),(1135,1540),(1145,1570)]),24)); C_=np.array(cau.coords); n_=phap(C_); zc=.5+1.1*np.sin(np.linspace(0,math.pi,len(C_))); S.luoi([np.c_[C_+n_*1.1,zc],np.c_[C_-n_*1.1,zc]],V['GO3']); [S.luoi([np.c_[C_+n_*q,zc],np.c_[C_+n_*q,zc+1]],V['RAO']) for q in(1.1,-1.1)]
    tr=U([h1.buffer(2),h3.buffer(2),dz.buffer(.8),sv.buffer(1)]); rai_cay(M,z.buffer(-1),64,rng,(3.8,7),.1,tr); rai_cay(M,z.buffer(-1),26,rng,(5,8),.1,tr,ten=('dua',)); rai_cay(M,z.buffer(-1),22,rng,(3.6,5.4),.1,tr,ten=('cayHoa',)); rai_cay(M,z.buffer(-1),9,rng,(3.4,5),.1,tr,ten=('cayCam',)); rai_cay(M,z.buffer(-1),6,rng,(3,4.4),.1,tr,ten=('cayTim',)); rai_cay(M,z.buffer(-.6),110,rng,(.6,1.3),.1,tr,ten=('buiCay',))
    for t in np.arange(.03,1,.05): p=max(getattr(dz,'geoms',[dz]),key=lambda q:q.area).exterior.interpolate(t,normalized=True); M.dat('nguoi',p.x,p.y,.1,t*30,1,int(rng.integers(1,9)))
    # ---- Forum Garden
    f=vu([(1345,618),(1480,585),(1520,555),(1562,640),(1600,740),(1650,900),(1690,1000),(1728,1100),(1766,1230),(1806,1390),(1822,1500),(1845,1575),(1805,1520),(1752,1420),(1690,1290),(1640,1190),(1590,1080),(1540,985),(1490,885),(1440,790),(1390,690)]).difference(LO).difference(LG); S.phang(f,.085,V['CO']); tham=mem([(1402,700),(1430,665),(1462,672),(1492,770),(1525,870),(1556,950),(1590,1060),(1565,1068),(1510,960),(1455,850),(1412,750)],80); t2=mem([(1640,1172),(1692,1190),(1722,1262),(1712,1300),(1690,1300),(1658,1235)],40); S.phang(U([tham,t2]),.1,V['COM'])
    lf=U([du(p,2.1,80) for p in([(1345,645),(1430,648),(1505,690),(1545,760),(1572,840),(1580,930),(1605,1070),(1640,1130),(1700,1172),(1738,1250),(1755,1340),(1748,1390),(1715,1425)],[(1505,690),(1520,790),(1540,880),(1580,930)])]).intersection(f.buffer(3)); S.phang(lf,.11,V['LAT'])
    luong(M,vien_([lf],.25,1.8).intersection(f).difference(tham.buffer(-1)),rng); luong(M,vien_([tham,t2],-.4,1.1).intersection(f).difference(lf.buffer(.25)),rng,mau=(1,0,3,0,2,1)); luong(M,f.difference(f.buffer(-1.6)).difference(lf.buffer(.3)),rng,1.2,(0,0,1,0,5,0))
    for a in np.arange(12,500,7.5):     # loi rieng tu san sau ra vuon
        l=LineString(cong(V_([(1555,640),(1600,740),(1660,900),(1700,1005),(1750,1180),(1800,1380)]),80)); 
        if a>l.length: break
        p=l.interpolate(a); q=nearest(lf,p); g=LineString([p,q]).buffer(.45,cap_style=2); g.length<60 and S.phang(g.intersection(f),.095,V['GACH'])
    TP=[an(1597,888),an(1650,1052),an(1598,1066)]; o=S.dinh([(*p,4.6) for p in TP],V['BT']); S.i+=[o,o+2,o+1]; S.vach(Polygon(TP),4.25,4.6,V['TR']); o=S.dinh([(*p,4.25) for p in TP],V['GO3'],.8); S.i+=[o,o+1,o+2]; [S.hop(x+(sum(p[0] for p in TP)/3-x)*.15,y+(sum(p[1] for p in TP)/3-y)*.15,0,.3,.3,4.3,V['TR']) for x,y in TP]
    tr=U([tham,t2,lf.buffer(.8),Polygon(TP).buffer(1.5)]); rai_cay(M,f.buffer(-1),80,rng,(4,7.5),.1,tr); rai_cay(M,f.buffer(-1),24,rng,(5,8),.1,tr,ten=('dua',)); rai_cay(M,f.buffer(-1),20,rng,(3.6,5.4),.1,tr,ten=('cayHoa',)); rai_cay(M,f.buffer(-1),9,rng,(3.4,5),.1,tr,ten=('cayCam',)); rai_cay(M,f.buffer(-1),7,rng,(3,4.4),.1,tr,ten=('cayTim',)); rai_cay(M,f.buffer(-.6),90,rng,(.6,1.3),.1,tr,ten=('buiCay',))
    for x,y in((1665,1180),(1700,1250),(1690,1220)): p=an(x,y); S.hop(*p,.1,.5,2.6,2.2,V['CAM'],rng.uniform(0,3))
    for t in np.arange(.02,1,.045): p=max(getattr(lf,'geoms',[lf]),key=lambda q:q.area).exterior.interpolate(t,normalized=True); M.dat('nguoi',p.x,p.y,.1,t*30,1,int(rng.integers(1,9)))
    # ---- dai cay ven Quoc lo 51 va rung doc cao toc
    d1=vu([(255,560),(300,560),(395,900),(505,1300),(600,1650),(740,2120),(690,2190),(610,1900),(520,1580),(420,1200),(345,950),(285,740)]).difference(VG).difference(LO.buffer(1)); vet=U([mem(p,40) for p in([(330,840),(355,870),(352,960),(385,1040),(402,1100),(375,1110),(335,1010),(318,960)],[(425,1180),(455,1185),(480,1260),(485,1340),(530,1400),(545,1560),(565,1630),(550,1660),(500,1560),(485,1430),(440,1330),(425,1260)])]).intersection(d1); S.phang(vet,.1,V['COM']); rai_cay(M,d1.buffer(-1),230,rng,(4.5,8),.1,vet.buffer(-1),ten=('cayXa','cayXa2'))
    d2=vu([(1800,140),(1930,120),(2080,180),(2180,470),(2290,800),(2360,1040),(2400,1200),(2400,1640),(2290,1720),(2170,1420),(2060,1130),(1965,850),(1890,560)]).difference(VG); S.phang(d2,.06,V['CO']); v2=U([mem(p,50) for p in([(1900,280),(1990,250),(2050,330),(2090,480),(2110,600),(2060,640),(1990,560),(1920,460)],[(1905,590),(1960,590),(2030,680),(2055,770),(1990,800),(1960,720)],[(2130,830),(2230,860),(2300,1080),(2280,1200),(2180,1180),(2120,1000)],[(2070,890),(2090,920),(2075,1040),(2045,980)],[(2160,1300),(2220,1310),(2240,1400),(2195,1400)])]); S.phang(v2.intersection(d2),.1,V['COM'])
    tk=du([(1830,160),(1890,300),(1900,430),(1950,540),(2040,620),(2090,720),(2110,830),(2080,900),(2100,1010),(2140,1150),(2200,1260),(2280,1330),(2330,1430)],2.4,120).intersection(d2); S.phang(tk,.12,V['GACH']); rai_cay(M,d2.buffer(-1),300,rng,(5,9),.1,U([v2.buffer(-1),tk.buffer(1)]),ten=('cayXa','cayXa2')); rai_cay(M,v2.intersection(d2),22,rng,(5,8),.1,tk.buffer(1)); rai_cay(M,d2.buffer(-1),60,rng,(.7,1.4),.1,tk,ten=('buiCay',))
    l=max(getattr(tk,'geoms',[tk]),key=lambda q:q.area).exterior
    for t in np.arange(.02,1,.06): p=l.interpolate(t,normalized=True); M.dat('nguoi',p.x,p.y,.1,t*30,1,int(rng.integers(1,9)))
    luong(M,vien_([tk],.3,1.6).intersection(d2),rng,1.0,(0,1,0,0,2,0,1)); luong(M,khe.buffer(-.5),rng,.8,(0,0,1,0)); luong(M,LO.buffer(1.7).difference(LO.buffer(.7)).intersection(U([z,f,kh])),rng,1.4,(0,0,0,1))
    rh=U([o_dat(q,5.5,-3) for q in N if q['l']=='RH']).buffer(1).buffer(-1).difference(LO).difference(LG).difference(VG); S.phang(rh,.095,V['LATT'])      # san lat truoc cua hang
    co_=KHU.difference(U([LO.buffer(.3),VG,LG,kh,z,f,dd,rh,d1,d2,daot,vx])).buffer(-.7).buffer(.5)      # dai co doc duong va sau nha: bui thap sat hang rao, cay nho co hoa
    luong(M,co_.intersection(LO.buffer(2.0)),rng,1.2,(0,0,1,0,2,0,0,1,4,0)); luong(M,co_.difference(LO.buffer(2.0)).intersection(VG.buffer(1.3)),rng,1.0,(1,0,1,0,5,1)); tn_=U([LO.buffer(1.3),VG.buffer(.6)])
    rai_cay(M,co_,70,rng,(3.4,5),.08,tn_,ten=('cayHoa','cay2','cayCam','cay','cayTim','cay2')); rai_cay(M,co_,150,rng,(.7,1.3),.08,LO.buffer(.8),ten=('buiCay','buiHoa','buiCay'))
    for g_,b_,tr_ in((dz,9,z),(lf,9,f),(lo2,8,kh),(tk,13,d2)):      # den vuon, ghe doc loi dao
        for q_ in ds_n(orient(g_) if g_.geom_type=='Polygon' else g_):
            e_=q_.exterior
            for i,a in enumerate(np.arange(3,e_.length,b_)):
                p,q=e_.interpolate(a),e_.interpolate(a+.5); t_=math.atan2(q.y-p.y,q.x-p.x); o_=(p.x+math.sin(t_)*.5,p.y-math.cos(t_)*.5)
                if not tr_.contains(Point(o_)) or g_.contains(Point(o_)): continue
                M.dat('denV',*o_,.1,t_); i%4==1 and M.dat('ghe',o_[0]+math.sin(t_)*.35,o_[1]-math.cos(t_)*.35,.1,t_+math.pi)
    for ten_,n_ in(('buiHoa',70),('buiCam',36)):
        for g_,t_ in((z.buffer(-1),U([h1.buffer(2),h3.buffer(2),dz.buffer(.8),sv])),(f.buffer(-1),U([lf.buffer(.8),tham])),(kh.buffer(-1),U([A.buffer(1.5),ho_.buffer(2.2),h2.buffer(1.4),lo2.buffer(.8),hd.buffer(3)]))): rai_cay(M,g_,n_//3,rng,(.7,1.25),.08,t_,ten=(ten_,))
    # xe chay
    for k,b in(('tay',46),('bac',40),('dailo',34),('nam',44),('dong',70),('ql',60)):
        l=LineString(cong(V_(R[k][0]),120))
        for j,a in enumerate(np.arange(14,l.length-10,b)):
            d_=1 if j%2 else -1; p,q=l.interpolate(a),l.interpolate(a+1); g=math.atan2(q.y-p.y,q.x-p.x); w=R[k][1]*.24*d_; M.dat('xe',p.x+math.sin(g)*w,p.y-math.cos(g)*w,.12,g+(0 if d_>0 else math.pi),1,int(rng.integers(1,9)))
    for k in('tay','dailo','nam','dong'):
        l=LineString(cong(V_(R[k][0]),120)).parallel_offset(R[k][1]/2+.6,'left'); [M.dat('den',(p:=l.interpolate(a)).x,p.y,.1,a,1) for a in np.arange(15,l.length,32) if not LO.buffer(1).contains(l.interpolate(a)) and not LG.contains(l.interpolate(a))]
    print('nha',len(N),'tam',tam_); return M
def nearest(g,p): return ops.nearest_points(g,p)[0]
def vong_mem(g): return orient(g.buffer(-1.6).buffer(1.6))
def vang(M):       # cay osaka vang, cay bang lang tim hong: cung hinh cay, la mau rieng (khong dung atlas)
    if 'cayVang' in M.phan: return
    than=M.vl('than','#6b5743')
    for ten,c1,seed in(('cayVang','#d3a02b',5),('cayHoa','#d9a596',9),('cayCam','#c4562c',13),('cayTim','#9a4f8a',17)):
        L=M.p(ten,la=1); g=np.random.default_rng(seed); L.ong([(0,0,0),(.01,.01,.45)],[.028,.018],than,5,.8); m=M.vl('tan'+ten,c1,6)
        for k in range(7):
            z=1-2*(k+.5)/7; a=k*2.399; r=math.sqrt(1-z*z)*.23; o=(r*math.cos(a),r*math.sin(a),.64+z*.17); R=g.uniform(.15,.2); n=6; P=[(o[0],o[1],o[2]+R*.85)]
            for h,w in((.42,.82),(-.28,.92)): P+=[(o[0]+R*w*math.cos((q+h)*TAU/n),o[1]+R*w*math.sin((q+h)*TAU/n),o[2]+R*h) for q in range(n)]
            b=L.dinh(P,m,[1.08]+[.98]*n+[.72]*n); L.i+=[v for q in range(n) for v in(b,b+1+q,b+1+(q+1)%n,b+1+q,b+1+n+q,b+1+n+(q+1)%n,b+1+q,b+1+n+(q+1)%n,b+1+(q+1)%n)]
def clubpv(M,V,S,P,h):
    """Clubhouse The Alto theo sa ban: mot khoi vach kinh hai tang, mai phang vien trang rong, phu pin mat troi, lam luon song"""
    P=orient(P); T=P.buffer(-1.5,join_style=2); S.vach(T,0,h-.7,V['KSA']); S.vach(T.buffer(.06,join_style=2),4.3,4.6,V['TR'])
    S.vach(P,h-.8,h,V['TR']); S.phang(P,h-.8,V['TR'],.75); S.phang(P,h,V['TRT']); q=P.buffer(-2.3,join_style=2); S.khoi(q,h,h+.3,V['XAMD'],V['PV2']); r=q.minimum_rotated_rectangle.exterior.coords; e=max(((r[i],r[i+1]) for i in range(4)),key=lambda t:math.dist(*t)); a=math.atan2(e[1][1]-e[0][1],e[1][0]-e[0][0]); L_=math.dist(*e); W_=q.area/L_; c=q.centroid
    for k in range(1,round(L_/2.1)): t=-L_/2+k*2.1; S.hop(c.x+math.cos(a)*t,c.y+math.sin(a)*t,h+.3,.12,W_-.3,.05,V['XAMD'],a)
    for k in range(1,round(W_/1.8)): t=-W_/2+k*1.8; S.hop(c.x-math.sin(a)*t,c.y+math.cos(a)*t,h+.3,L_-.3,.1,.05,V['XAMD'],a)
    for A_,B_,d,b in canh(T,2):
        n=int(d/1.8); f=lambda t,o,z:(A_[0]+math.cos(b)*t+math.sin(b)*o,A_[1]+math.sin(b)*t-math.cos(b)*o,z)
        for k in range(n+1): x,y,_=f(d*k/max(n,1),.12,0); S.hop(x,y,0,.12,.3,h-.7,V['TR'],b)
        if d>12: m=int(d/1.5); zz=[3.6+2.4*math.sin(k/m*TAU*1.5) for k in range(m+1)]; S.luoi([[f(d*k/m,.4,zz[k]) for k in range(m+1)],[f(d*k/m,.4,zz[k]+.4) for k in range(m+1)]],V['TR'])
def club(M,V,S,P,h,vuon=None):
    """Khoi clubhouse: vach kinh, lam go dung, mai trang dua, vuon tren mai"""
    P=orient(P); T=P.buffer(-1.1,join_style=2); S.vach(T,0,h-.5,V['KA']); S.vach(P,h-.55,h,V['TR']); S.phang(P,h,V['TRT']); S.phang(P,h-.55,V['DO'],.8)
    for A_,B_,d,a in canh(T,2):
        n=int(d/2.2)
        for k in range(n+1): x,y=A_[0]+math.cos(a)*d*k/max(n,1),A_[1]+math.sin(a)*d*k/max(n,1); S.hop(x+math.sin(a)*.2,y-math.cos(a)*.2,0,.14,.5,h-.5,V['GO'],a)
    if vuon is not None: S.khoi(vuon,h,h+.35,V['TR'],V['COM'])
def choi(M,V,S,p,g,w,d,mai='GO3'):
    S.hop(*p,3.0,w,d,.28,V[mai],rad(g),day=True); S.hop(*p,.05,w*.92,d*.92,.12,V['GO3'],rad(g)); c,s=math.cos(rad(g)),math.sin(rad(g))
    for a in(-.42,.42):
        for b in(-.42,.42): S.hop(p[0]+c*a*w-s*b*d,p[1]+s*a*w+c*b*d,0,.18,.18,3,V['XT'])
def day_nha(M,V,k,rng):
    """Dat cac day nha minh hoa cua mot quan. Tra ve dau chan"""
    O=[]
    for d in D['day']:
        if d['k']!=k: continue
        A,B=d['A'],d['B']; L_=math.dist(A,B); n=max(1,round(L_/6)); a=math.atan2(B[1]-A[1],B[0]-A[0]); w=L_/n; nx,ny=-math.sin(a),math.cos(a)
        if nx<0: nx,ny=-nx,-ny                  # phap tuyen ve phia dong
        for h in range(d['n']):
            lech=0 if d['dung'] else 6.2+h*13.2; g=math.degrees(math.atan2(-ny,-nx)) if h==0 else math.degrees(math.atan2(ny,nx))
            for j in range(n):
                t=(j+.5)/n; x,y=A[0]+(B[0]-A[0])*t+nx*lech,A[1]+(B[1]-A[1])*t+ny*lech; s=1 if j%2 else -1; kd=d['kieu'] if not(h and d['kieu']=='rh') else 'do'
                ten=f'{kd}{s}'; ten in M.phan or don_gian(M,V,ten,kd,s); dat(M,ten,x,y,g,(w/6,1,1))
            m=((A[0]+B[0])/2+nx*lech,(A[1]+B[1])/2+ny*lech); O.append(cn_(*m,L_,12.4,math.degrees(a)))
    return O
def chung_cu(M,V,S,ds,H,sau=17):
    O=[]
    for q in ds:
        P=orient(LineString(q).buffer(sau/2,cap_style=2,join_style=2)); O.append(P); n=round(H/3.4); h=H/n; S.vach(P.buffer(-.9,join_style=2),0,H,V['KI']); 
        for f in range(1,n+1): S.vach(P,f*h-.55,f*h+.35,V['TR']); S.phang(P.difference(P.buffer(-1.2,join_style=2)),f*h+.05,V['BT'],.9); S.phang(P.difference(P.buffer(-1.2,join_style=2)),f*h-.55,V['BT'],.6)
        for A_,B_,d,a in canh(P,8):
            for k in range(1,int(d/8.5)+1): x,y=A_[0]+math.cos(a)*d*k/(int(d/8.5)+1),A_[1]+math.sin(a)*d*k/(int(d/8.5)+1); S.hop(x-math.sin(a)*.5,y+math.cos(a)*.5,0,.3,1.1,H,V['TR'],a)
        S.phang(P,H+.36,V['TRT']); c=P.centroid; S.hop(c.x,c.y,H+.3,6,6,2.8,V['TR'],math.atan2(q[1][1]-q[0][1],q[1][0]-q[0][0]))
    return O
def khoi_ho(S,V,ds,H,mai='TRT',ngang=True):
    O=[]
    for q,h in zip(ds,H):
        P=orient(Polygon(q).buffer(0)); O.append(P); S.vach(P.buffer(-.7,join_style=2),0,h,V['KI']); n=max(1,round(h/4))
        for f in range(1,n+1): S.vach(P,f*h/n-.7,f*h/n+.25,V['TR']); S.phang(P.difference(P.buffer(-1,join_style=2)),f*h/n-.7,V['BT'],.7)
        S.phang(P,h+.25,V[mai])
    return O
def san_nen(M,V,S,khu,O,duong_,rng,cay,co=.05,tranh=None):
    LG=U([LineString(cong(p,120)).buffer(w/2,cap_style=2) for p,w in duong_]) if duong_ else Polygon(); O_=U(O); VG=LG.buffer(3.2); khu=khu.buffer(0)
    S.phang(khu.difference(O_),co,V['CO']); S.phang(O_.buffer(2.6,join_style=2).intersection(khu).difference(O_),.07,V['SAN']); S.phang(VG.intersection(khu).difference(O_),.08,V['VH']); S.phang(LG.intersection(khu).difference(O_.buffer(1)),.11,V['NHUA'])
    for p,w in duong_:
        l=LineString(cong(p,120))
        for d_ in('left','right'):
            o=l.parallel_offset(w/2+1.5,d_); [hang_cay(M,q,10,rng,(4.6,7),.1,tranh=U([LG,O_.buffer(1.5)])) for q in(getattr(o,'geoms',None) or [o])]
    rai_cay(M,khu.buffer(-2),cay,rng,(4.5,8),.1,U([VG,O_.buffer(2.2)]+([tranh] if tranh is not None else []))); return LG,O_,VG
def spine(i,j): return D['spine'][i:j]
def ranh(P): from_=__import__('so_hoa'); return orient(Polygon([(480+(b-from_.NEO[1])*from_.mLon,270+(a-from_.NEO[0])*from_.mLat) for a,b in P]))
def q3():
    M,V,S,rng=moi_((330,830)); VN=da_be(M,V); O=day_nha(M,V,'q3',rng); O+=chung_cu(M,V,S,D['chung']['bac'],36); cay_lop(M); Q=lambda d,l:[(d['A'][0]+l*(-(q:=phap2(d))[0]),d['A'][1]-l*q[1]),(d['B'][0]-l*q[0],d['B'][1]-l*q[1])]
    for s in(1,-1): retail(M,VN,f'r{s}',s,13.2); retail(M,VN,f'rd{s}',s,13.2,True)
    pho=lambda x,y,g,w,k:dat(M,f"r{'' if k%4 in(2,3) else 'd'}{1 if k%2 else -1}",x,y,g,(w/6,1,1))
    T1,qt=altus_ti.khach_san(M,V,S,rng,pho); T2,kt=altus_ti.truong(M,V,S,rng); T=T1+T2; G=[d for d in D['day'] if d['k']=='q3']
    P=[(q['x'],q['y']) for q in D['nha']]; bo_=U([Polygon(P).convex_hull.buffer(14)]); b=U([U([q.buffer(22) for q in O+T]).buffer(24).buffer(-24),kt,qt]).buffer(12).buffer(-12)
    # duong phia bac: Altus Boulevard keo dai, hai duong song song hai ben truong va can ho, duong ranh gioi. Doc theo sa ban va phoi canh
    r2,r3,r5,r0=G[2],G[3],G[5],G[0]; J=altus_ti.TI; hB=J['duongB']; dB=lambda p,h:tuple(np.array(p)+np.array(h))
    e2=[lech(r2['B'],r2,25),lech(r2['A'],r2,25)]; bd=[an(1000,385),an(940,260),e2[0],e2[1],tuple(np.array(e2[1])+(np.array(e2[1])-np.array(e2[0]))*.05)]; w3=[lech(r5['B'],r5,25),lech(r3['A'],r3,25)]; tay=[an(405,500),(82,1250),(62,1330)]
    R=[(spine(0,5),12),(bd[2:],14),([an(1215,350),*w3],9),(tay,11),(hB[1:],12)]
    LG,O_,VG=san_nen(M,V,S,b.difference(bo_),O+T,R,rng,190,tranh=U([kt.buffer(-1),qt.buffer(-1)])); S.phang(kt.difference(O_).difference(LG),.09,V['LATT']); q_=qt.difference(O_).difference(LG); S.phang(q_,.12,V['LATT'])
    for i_,l in((0,8),(1,8.8)):
        for d in('left','right'): o=LineString(cong(R[i_][0],90)).parallel_offset(l,d); hang_cay(M,o,8,rng,(5.5,7),.1,tranh=U([O_.buffer(1.5),LG]),ten=('cayVang',))
    cx=b.difference(bo_).difference(U([O_.buffer(2.7),VG,LG,kt,qt])).buffer(-.6).buffer(.4)      # dai co con lai: bui thap doc nha, doc via he, quanh san truong
    luong(M,cx.intersection(O_.buffer(4.4)),rng,1.1,(0,0,1,0,2,0,1,4,0)); luong(M,cx.intersection(kt.buffer(2)),rng,1.2,(0,1,0,5,0,2)); luong(M,cx.intersection(VG.buffer(1.4)),rng,1.0,(1,0,0,3,1,0)); rai_cay(M,cx,60,rng,(3.4,5),.08,None,ten=('cayHoa','cay2','cayCam','cay2','cayTim')); rai_cay(M,cx,120,rng,(.7,1.3),.08,None,ten=('buiCay','buiHoa','buiCay','buiCam'))
    # dai vuon hoa giua duong va day nha phia dong
    dv=orient(Polygon([lech(r2['B'],r2,33),lech(r2['A'],r2,33),lech(r3['A'],r3,-1.5),lech(r5['B'],r5,-1.5)]).buffer(0)).difference(O_.buffer(1)).difference(LG.buffer(.8)); S.phang(dv,.1,V['CO']); lo_v=LineString(cong([((a[0]+c[0])/2+(3 if k%2 else -3),(a[1]+c[1])/2) for k,(a,c) in enumerate(zip([lech_(r2,t,33) for t in(1,.8,.6,.4,.2,0)],[lech_(r3 if t<.35 else r5,(t/.35 if t<.35 else (t-.35)/.65),-1.5) for t in(1,.8,.6,.4,.2,0)]))],60)).buffer(1.1); S.phang(lo_v.intersection(dv),.12,V['LAT']); luong(M,lo_v.buffer(1.9).difference(lo_v.buffer(.25)).intersection(dv),rng); luong(M,dv.difference(dv.buffer(-1.6)).difference(lo_v.buffer(.3)),rng,1.2,(0,0,1,0,4,0,2))
    for t_,n in(('cayHoa',14),('cayCam',12),('cayTim',8),('dua',14),('buiCay',40)): rai_cay(M,dv.buffer(-1),n,rng,(5,8) if t_=='dua' else (.7,1.3) if t_=='buiCay' else (3.4,5),.1,lo_v.buffer(.5),ten=(t_,))
    # san cum can ho: lat gach, cac dao co
    ch=orient(U([LineString(q).buffer(15) for q in D['chung']['bac']]).convex_hull).difference(O_).difference(LG.buffer(2)).difference(bo_); S.phang(ch,.09,V['LAT'])
    for x_,y_,a_,b_ in((300,1325,14,8),(330,1262,16,8),(365,1300,12,18),(352,1345,14,8),(300,1285,8,12)): e=orient(affinity.scale(Point(x_,y_).buffer(1),a_,b_)).intersection(ch).difference(O_.buffer(3)); S.phang(e,.12,V['COM']); luong(M,e.difference(e.buffer(-1.4)),rng,1.3,(0,1,0,2,0,3)); e.area>30 and rai_cay(M,e.buffer(-1.5),4,rng,(5,7),.1)
    # quang truong khach san: cum co, cay co cao, hoa
    v=np.array(J['vong']); c_=np.array(J['nam']['P']).mean(0); p_=np.array(J['pho']['P']).mean(0); g0=orient(Polygon([tuple(v),tuple(c_),tuple(p_)]).buffer(0)).buffer(12).intersection(q_).difference(tron(*v,13)).difference(U(T1).buffer(2)); bon=[]
    for k in range(9):
        con=g0.difference(U([Point(0,0)]+[e.buffer(3.4) for e in bon])).buffer(-3)
        if con.area<4: break
        p=altus_ti.diem_(con,rng); e=orient(affinity.rotate(affinity.scale(Point(p).buffer(1),4.6,3,1),k*50)).intersection(q_); bon.append(e); S.khoi(orient(e),0,.4,V['BE'],V['COM']) if e.geom_type=='Polygon' and e.area>8 else None; M.dat('dua',*p,.4,k,float(rng.uniform(6.5,8.5))); M.dat(('cayHoa','cayCam','dua')[k%3],p[0]+2,p[1]+1,.4,k,float(rng.uniform(4,6))); [M.dat('buiCay',p[0]+rng.uniform(-3,3),p[1]+rng.uniform(-2,2),.4,0,float(rng.uniform(.8,1.4))) for _ in range(5)]
    [luong(M,e,rng,1.6,(0,2,1,3,0,4),(.4,.8)) for e in bon]; vien=q_.buffer(-2.5); ring=orient(U(ds_n(vien)[:1]).convex_hull); hang_cay(M,LineString(ring.exterior.coords),9,rng,(5,7),.1,tranh=U([O_.buffer(1.5),LG.buffer(.5)]+bon))
    for k in range(46): p=altus_ti.diem_(vien,rng); O_.contains(Point(p)) or M.dat('nguoi',*p,.12,k,1,int(rng.integers(1,9)))
    for k in range(9): p=altus_ti.diem_(vien.difference(U(bon).buffer(1)),rng); M.dat('du',*p,.12,k,1.1,1+k%2)
    # truong: cay bong mat, cay san trong
    for e in(-15.5,17):
        for n in(-20,-10,0,9): M.dat('cay',*altus_ti.sw(e+(-2.5 if n%20 else 2.5),n),.1,n,float(rng.uniform(4.5,5.6)))
    for e in np.arange(-20,28,5.5): M.dat('cay',*altus_ti.sw(e,67+rng.uniform(-.4,.4)),.1,e,float(rng.uniform(4.8,6.2)))
    for n in np.arange(-24,132,8.5): p=altus_ti.sw(-49.5,n); (O_.buffer(1).contains(Point(p)) or LG.contains(Point(p))) or M.dat('cay',*p,.1,n,float(rng.uniform(5,6.4)))
    lg=tron(*an(1990,2070),16); S.phang(lg.intersection(b),.1,V['CAT']); print('nha q3',len(O),'tien ich',len(T)); return M
def phap2(d): A,B=d['A'],d['B']; l=math.dist(A,B); n=(-(B[1]-A[1])/l,(B[0]-A[0])/l); return n if n[0]>=0 else (-n[0],-n[1])
def lech(p,d,l): n=phap2(d); return (p[0]+n[0]*l,p[1]+n[1]*l)
def lech_(d,t,l): A,B=np.array(d['A']),np.array(d['B']); return lech(tuple(A+(B-A)*t),d,l)
def ds_n(g): return [q for q in(getattr(g,'geoms',None) or [g]) if q.geom_type=='Polygon' and q.area>.05]
def diem(P,rng):
    x0,y0,x1,y1=P.bounds
    while 1:
        p=Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
        if P.contains(p): return p
def cua(k,O,r):
    dg=45 if k in('q1','q2') else 18; g=U([q.buffer(r) for q in O]).buffer(dg).buffer(-dg); q=max(getattr(g,'geoms',[g]),key=lambda q:q.area); return orient(Polygon(q.exterior) if dg>18 else q)
def cap(k,w):
    """Duong noi khu minh hoa: di giua hai day nha song song gan nhau"""
    return []
def q2():
    M,V,S,rng=moi_((600,-150)); M.ti=.024; O=day_nha(M,V,'q2',rng); vang(M)
    don_gian_bt(M,V)
    for i,(x,y) in enumerate(D['biet']): g=(i*37%9)-4; M.dat('bt',x,y,.05,rad(75+g)+math.pi/2,(1,1,1)); O.append(cn_(x,y,12,11,75+g))
    c=D['khoi']['club2'][0]; club(M,V,S,Polygon(c).buffer(0),6); O.append(Polygon(c).buffer(0)); b=cua('q2',O,24); R=[(spine(4,19),13)]
    LG,O_,VG=san_nen(M,V,S,b,O,R,rng,330); sp=LineString(cong(spine(4,19),160))
    for d in('left','right'): hang_cay(M,sp.parallel_offset(8.2,d),8.5,rng,(5.5,7.5),.1,tranh=O_.buffer(1.2),ten=('cayVang',))
    # Linear Park doc cao toc
    import so_hoa as H_; lp=orient(Polygon([H_.pc(x,y) for x,y in((2330,2010),(2700,1985),(3300,1960),(3900,1935),(4290,1915),(4330,2040),(4350,2140),(4150,2085),(3900,2060),(3600,2050),(3300,2050),(2900,2065),(2600,2090),(2380,2095))]).buffer(0)).difference(U(O).buffer(4)); S.phang(lp.difference(b),.05,V['CO']); d_=LineString(cong([H_.pc(x,y) for x,y in((2350,2050),(2600,2030),(2850,2045),(3150,2000),(3450,2030),(3700,1985),(3950,2020),(4200,1975),(4320,2060))],160)).buffer(1.5); S.phang(d_,.11,V['GACH']); v=U([Point(q).buffer(r) for q,r in(((720,60),24),((760,-180),30),((800,-420),30),((830,-620),24))]).buffer(9).intersection(lp); S.phang(v,.09,V['COM']); rai_cay(M,lp.buffer(-1),380,rng,(5,9),.1,U([d_.buffer(1),v.buffer(-3)])); return M
def don_gian_bt(M,V):
    L=M.p('bt'); L.hop(0,0,0,9.5,10,9.6,V['TR']); [tam(L,x,x+2.6,-5.03,z,z+2.4,V['KI']) for z in(.4,3.8,7) for x in(-4.1,-1.3,1.6)]; [tam(L,x,x+2.6,5.03,z,z+2.4,V['KI'],True) for z in(.4,3.8,7) for x in(-4.1,1.6)]
    for z in(3.2,6.5): L.hop(0,-5.5,z,9.2,1.2,.3,V['TR'],day=True); tam(L,-4.5,4.5,-6.1,z+.3,z+1.2,V['LC'])
    for a in range(4): c,s=[(1,0),(0,1),(-1,0),(0,-1)][a]; P=[(-5.2,-5.4),(5.2,-5.4)]; r=lambda x,y:(x*c-y*s,x*s+y*c); p,q=r(*P[0]),r(*P[1]); L.tu((*p,9.6),(*q,9.6),(0,0,12.6),(0,0,12.6),V['MX'])
def q1():
    M,V,S,rng=moi_((400,-560)); O=day_nha(M,V,'q1',rng); C=chung_cu(M,V,S,D['chung']['nam'],36); O+=C; O+=khoi_ho(S,V,D['khoi']['k12n'],(14,14,16)); vang(M)
    for q,h in zip(D['khoi']['club1'],(7,5,6)): P=Polygon(q).buffer(0); club(M,V,S,P,h); O.append(P)
    # Sieu trung tam thuong mai: de cong, bon khoi, vom, duong chay tren mai
    de=vung(D['khoi']['mall'][0],90); mai_mall(M,V,S,de,18); O.append(de)
    for i,(q,h) in enumerate(zip(D['khoi']['pod'],(21,19,21,23))): P=orient(Polygon(q).buffer(-6).buffer(6)); mai_mall(M,V,S,P,h,san=('COM','CAT','SX','THD')[i]); O.append(P)
    a,b_=D['du']['vom'][0]; r=math.dist(a,b_)/2; cx,cy=(a[0]+b_[0])/2+9,(a[1]+b_[1])/2; G=[[(cx+r*math.cos(t)*math.cos(p),cy+r*.72*math.sin(t)*math.cos(p),18.3+9*math.sin(p)) for t in np.linspace(0,TAU,29)] for p in np.linspace(0,math.pi/2,8)]; S.luoi(G,V['PV'])
    sq=vung(D['du']['san'][0],50); S.phang(sq,.1,V['THD']); S.phang(sq.buffer(-7),.12,V['COM']); O.append(sq); h=vung(D['du']['hoS'][0],60); h=h.difference(U(C).buffer(2)); 
    b=cua('q1',O,24); qt=orient(Polygon([(q[0],q[1]) for q in D['khoi']['mall'][0]]).buffer(34)).difference(U(O[:-1]).buffer(5)); LG,O_,VG=san_nen(M,V,S,b,O,[(spine(18,24),13)],rng,340); S.phang(qt.difference(O_),.095,V['LATT']); S.phang(h.buffer(2).difference(O_),.1,V['GO3']); S.phang(h.difference(O_),.16,V['NUOC']); sp=LineString(cong(spine(18,24),120))
    for d in('left','right'): hang_cay(M,sp.parallel_offset(8.2,d),8.5,rng,(5.5,7.5),.1,tranh=O_.buffer(1.2),ten=('cayVang',))
    rai_cay(M,qt.buffer(-2),40,rng,(6,9),.1,O_.buffer(2),ten=('dua',)); return M
def mai_mall(M,V,S,P,h,san=None):
    P=orient(P); T=P.buffer(-1.6); S.vach(T,0,h-.6,V['KA']); n=max(2,round(h/5.5))
    for f in range(1,n+1): z=f*h/n; S.vach(P,z-1.1,z,V['TR']); S.phang(P.difference(T.buffer(-.5)),z-1.1,V['BT'],.7); S.phang(P.difference(T.buffer(-.5)),z-.3,V['COM'])
    S.phang(P,h,V['TRT']); q=P.buffer(-4)
    if san is None: S.phang(q,h+.05,V['COM']); S.phang(q.buffer(-4).difference(q.buffer(-8)),h+.09,V['THD'])
    else: S.phang(q,h+.05,V[san]); S.phang(q.buffer(-2).difference(q.buffer(-2.4)),h+.09,V['VACH'])
CA=dict(alto=(alto,'al-alto'),q3=(q3,'al-q3'),q2=(q2,'al-q2'),q1=(q1,'al-q1'))
bo_song.CUM.update(CA); bo_song.NEN.update(alto=(.2,.98),q3=(.28,.95),q2=(.55,.93),q1=(.5,.94))
if __name__=='__main__':
    ra=sys.argv[2] if len(sys.argv)>2 else os.path.join(HERE,'../../assets/tools/shared/mo-hinh')
    for k in(CA if sys.argv[1]=='het' else sys.argv[1].split(',')): nuong(k,ra)
