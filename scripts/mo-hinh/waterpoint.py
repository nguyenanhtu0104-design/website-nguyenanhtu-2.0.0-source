"""Waterpoint (Nam Long, Ben Luc): The Aqua, Park Village, Rivera Nagomi, Solaria Rise dung chi tiet; Aquaria, Rivera, The Pearl, EHome Southgate minh hoa.
Vi tri: scripts/mat-bang/waterpoint/waterpoint.json (sinh bang so_hoa.py). He the gioi: X dong, Y bac, met; neo (10.655, 106.452) = (480, 270).
The Aqua: duong bao tung nha doc tu mat bang chu dau tu, mau nha theo bang "Layout Mat Bang" (mai doc 2 tang, mai bang 2-3 tang), ho boi theo mat bang.
Cach dung: BPY=<python co bpy> python3 waterpoint.py aqua1|aqua2|pv|rn|sr|gd1|het [thu muc]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__))
import bo_song
from bo_song import *
from altus import moi_,da_be,cay_lop,luong,UV1
DL=os.path.join(HERE,'../mat-bang/waterpoint/'); D=json.load(open(DL+'waterpoint.json'))
_f=rad(10.655); mLat=111132.92-559.82*math.cos(2*_f)+1.175*math.cos(4*_f); mLon=111412.84*math.cos(_f)-93.5*math.cos(3*_f)
SR=((106.4481247-106.452)*mLon,(10.6538186-10.655)*mLat)            # sa ban Solaria Rise -> sa ban Waterpoint (X dong, Y bac)
z1=lambda x,y:(-180+x/2,200-y/2); z2=lambda x,y:(-60+x/2,1160-y/2); z3=lambda x,y:(-800+x/2.2,700-y/2.2); z4=lambda x,y:(850+x/2,1150-y/2); k1=lambda x,y:((x+1050)/4-400,100-(y+950)/4); k2=lambda x,y:((x+2750)/4-400,100-(y+750)/4)
pv_=lambda x,y:(450+x/3.2,900-y/3.2); rn_=lambda x,y:(300+x/3.2,1300-y/3.2)
class Dat:
    """Viet luoi trong he rieng cua mot nha: goc (x,y), mat tien huong -y"""
    def __init__(s,L,x,y,g): s.L,s.x,s.y,s.a=L,x,y,rad(g)+math.pi/2; s.c,s.s=math.cos(s.a),math.sin(s.a)
    def q(s,p): return (s.x+p[0]*s.c-p[1]*s.s,s.y+p[0]*s.s+p[1]*s.c,p[2])
    def tu(s,a,b,c,d,m,ao=1,uv=None): s.L.tu(s.q(a),s.q(b),s.q(c),s.q(d),m,ao,uv)
    def hop(s,x,y,z,w,h,t,m,rot=0,ao=1,day=False,aoDuoi=None): X,Y,_=s.q((x,y,0)); s.L.hop(X,Y,z,w,h,t,m,rot+s.a,ao,day,aoDuoi)
    def dg(s,G): return affinity.translate(affinity.rotate(G,s.a,origin=(0,0),use_radians=True),s.x,s.y)
    def phang(s,G,z,m,ao=1): s.L.phang(s.dg(G),z,m,ao)
    def vach(s,G,a,b,m,ao=1,ad=None): s.L.vach(s.dg(G),a,b,m,ao,ad)
def cn4(P):
    """Tach da giac vuong goc thanh vai hinh chu nhat lon chong nhau (he nha), de lop mai don"""
    x=sorted({round(p[0],1) for p in P.exterior.coords}); y=sorted({round(p[1],1) for p in P.exterior.coords}); Q=P.buffer(.35,join_style=2); R=[]
    for a in range(len(x)):
        for b in range(a+1,len(x)):
            if x[b]-x[a]<2.4: continue
            for c in range(len(y)):
                for d in range(c+1,len(y)):
                    if y[d]-y[c]<2.4: continue
                    r=hb(x[a],y[c],x[b],y[d])
                    if Q.contains(r): R.append(r)
    R.sort(key=lambda r:-r.area); O=[]; con=P
    while R and con.area>5 and len(O)<4:
        r=max(R,key=lambda r:r.intersection(con).area+.02*r.area)
        if r.intersection(con).area<5: break
        O.append(r); con=con.difference(r)
    return O or [hb(*P.bounds)]
def mai_doc(C,r,z,m,go,lech=.95,doc=.42):
    x0,y0,x1,y1=r.bounds; x0-=lech;y0-=lech;x1+=lech;y1+=lech; w,h=x1-x0,y1-y0; k=min(w,h)/2; H=z+k*doc; a,b=((x0+k,(y0+y1)/2),(x1-k,(y0+y1)/2)) if w>=h else (((x0+x1)/2,y0+k),((x0+x1)/2,y1-k)); c=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; f=lambda p,q:(*p,q)
    for i in range(4):
        A,B=c[i],c[(i+1)%4]; pa=min((a,b),key=lambda t:math.dist(t,A)); pb=min((a,b),key=lambda t:math.dist(t,B)); n=max(3,round(k/1.3)); P=lambda t:((A[0]+(pa[0]-A[0])*t,A[1]+(pa[1]-A[1])*t,z+(H-z)*t),(B[0]+(pb[0]-B[0])*t,B[1]+(pb[1]-B[1])*t,z+(H-z)*t))
        for j in range(n): (a0,b0),(a1,b1)=P(j/n),P((j+1)/n); C.tu(a0,b0,b1,a1,m,(1.0,.84)[j%2]*(1 if i%2 else .95))
        C.tu(f(A,z-.24),f(B,z-.24),f(B,z),f(A,z),go,.8)
    if math.dist(a,b)>.4: C.hop((a[0]+b[0])/2,(a[1]+b[1])/2,H-.03,abs(b[0]-a[0])+.25,abs(b[1]-a[1])+.25,.14,m)
    C.tu(f(c[3],z-.24),f(c[2],z-.24),f(c[1],z-.24),f(c[0],z-.24),go,.6)
    return H
def canh_(P,m=1.0):
    P=orient(P); c=list(P.exterior.coords)
    for A,B in zip(c,c[1:]):
        d=math.dist(A,B)
        if d>=m: yield A,B,d,(B[0]-A[0])/d,(B[1]-A[1])/d
def mat_dung(C,K,V,P,z,cao,S,tren,ST,san=None):
    """Cua, ban cong mot tang. S: bang vat lieu cua kieu nha; tren: tang tren; san: da giac duoi (khong ve cua trong long nha)"""
    for A,B,d,ux,uy in canh_(P,1.5):
        nx,ny=uy,-ux; doc=abs(ny)>.7; rong=d>=3 and doc or d>=5.2 and ST['ben']; p=lambda t,o,h:(A[0]+ux*t+nx*o,A[1]+uy*t+ny*o,h)
        if rong:
            n=max(1,round(d/3.9)); w=min(3.0,d/n*.8); h0,h1=z+.12,z+min(cao-.55,2.75)
            for k in range(n): t=(k+.5)*d/n; C.tu(p(t-w/2,.05,h0),p(t+w/2,.05,h0),p(t+w/2,.05,h1),p(t-w/2,.05,h1),S['CUA'],1,UV1)
        else:
            n=max(1,round(d/4.4)); w=.95; h0,h1=z+.95,z+2.6
            for k in range(n): t=(k+.5)*d/n; C.tu(p(t-w/2,.05,h0),p(t+w/2,.05,h0),p(t+w/2,.05,h1),p(t-w/2,.05,h1),S['CUAN'],1,UV1)
        if tren and doc and d>=3.4 and not P.contains(Point(A[0]+ux*d/2+nx*.9,A[1]+uy*d/2+ny*.9)):
            q=1.25; a=math.atan2(uy,ux); m=p(d/2,q/2,0); C.hop(m[0],m[1],z-.22,d*.94,q,.26,S['VIEN'],a,1,True); e=d*.47
            K.tu(p(d/2-e,q,z+.05),p(d/2+e,q,z+.05),p(d/2+e,q,z+1.05),p(d/2-e,q,z+1.05),S['LANG']); m=p(d/2,q,0); C.hop(m[0],m[1],z+1.02,2*e,.07,.06,S['DO'],a)
def nha_vuon(M,V,S,P,x,y,g,kieu,tang,ma=0,st='aqua'):
    """Biet thu: P da giac nen (he nha). kieu 'd' mai doc, 'b' mai bang co tang lui. Tra ve chieu cao"""
    C=Dat(M.p('nha'),x,y,g); K=Dat(M.p('kinh',trong=1),x,y,g); ST=dict(ben=st!='aqua'); P=orient(P); a=3.6; b=3.35; day=P.buffer(-.12,join_style=2); L=V[S['TREN']]; mats={k:V[v] for k,v in S.items()}
    C.vach(day,0,a,mats['DUOI'],1,.72); mat_dung(C,K,V,day,0,a,mats,False,ST); C.vach(P.buffer(.12,join_style=2),a-.16,a+.18,mats['VIEN']); C.phang(P.buffer(.12,join_style=2),a-.16,mats['VIEN'],.6)
    F=sorted((e for e in canh_(day,1.8) if e[3]>.8),key=lambda e:-e[2])      # canh mat tien (y nho nhat, phap tuyen ve -y)
    if F:
        A,B_,d,ux,uy=F[0]; t=A[0]+(.95 if ma%2 else d-.95); y0=A[1]; C.hop(t,y0-.05,0,1.5,.16,2.75,mats['GO']); C.hop(t,y0-.75,2.8,2.6,1.5,.2,mats['VIEN'],0,1,True); C.hop(t,y0-.7,0,2.2,1.5,.14,mats['SAN'])
    z=a+.18; C.vach(P,z,a+b,L,1,.9)
    G=sorted((e for e in canh_(P,3.2) if e[3]>.8),key=lambda e:-e[2])
    if G and st!='pv':       # khung vien hop quanh mang kinh tang tren, mang lam go mot ben
        A,B_,d,ux,uy=G[0]; y0=A[1]; [C.hop(A[0]+q,y0-.34,z-.1,.26,.7,b+(.1 if kieu=='b' else -.12),mats['VIEN']) for q in(.14,d-.14)]; q=(d-.75) if ma%2 else .75; C.hop(A[0]+q,y0-.1,z+.1,.95,.14,b-.3,mats['LAM'])
    if G and st=='pv': [C.hop(A_[0]+d_*j/2,A_[1]-.06,a+b-.02,d_*.02+.3,.3,.3,mats['VIEN']) for A_,_b,d_,_u,_v in G for j in range(3)]
    1; mat_dung(C,K,V,P,a+.15,b,mats,True,ST); R=cn4(P)
    if kieu=='d':
        H=max(mai_doc(C,r,a+b+.2,mats['MAI'],mats['GO']) for r in R); C.vach(P.buffer(-.02),a+b,a+b+.12,L)
    else:
        z=a+b; Q=P.buffer(.5,join_style=2); C.vach(Q,z,z+.42,mats['VIEN']); C.phang(Q,z,mats['VIEN'],.62); C.phang(Q,z+.42,mats['VIEN']); C.phang(P.buffer(-.35,join_style=2),z+.45,mats['SAN']); z+=.45
        r=max(R,key=lambda r:r.area); x0,y0,x1,y1=r.bounds; w,h=x1-x0,y1-y0; s=1 if ma%2 else -1
        if tang>=3:
            tw=w*.62; T=hb(x0+(0 if s>0 else w-tw)+.3,y0+h*.34,x0+(0 if s>0 else w-tw)+tw-.3,y1-.3); C.vach(T,z,z+2.95,L,1,.85); mat_dung(C,K,V,T,z,3.1,mats,False,dict(ben=True)); t=T.buffer(.85,join_style=2); C.vach(t,z+2.95,z+3.3,mats['VIEN']); C.phang(t,z+2.95,mats['GO'],.8); C.phang(t,z+3.3,mats['MB']); tc=T.centroid; C.hop(tc.x,tc.y,z+3.3,2.2,1.5,.55,mats['MB']); H=z+3.3
        else: H=z; C.hop((x0+x1)/2-s*w*.18,(y0+y1)/2+h*.1,z,w*.34,h*.3,1.7,mats['MB'])
        for A,B,d,ux,uy in canh_(P.buffer(-.1,join_style=2),1.6):
            K.tu((*A,z),(*B,z),(*B,z+1),(*A,z+1),mats['LANG']); C.hop((A[0]+B[0])/2,(A[1]+B[1])/2,z+.98,d,.07,.06,mats['DO'],math.atan2(uy,ux))
    return H
def san_xe(M,V,S,P,x,y,g,ma,rng,sau=5.2):
    """Gian xe go truoc nha, xe, hang rao cay"""
    x0,y0,x1,y1=P.bounds; C=Dat(M.p('phu',nho=1),x,y,g); s=1 if ma%2 else -1; cx=(x1-2.7) if s>0 else (x0+2.7); yc=y0-sau/2+.2; m={k:V[v] for k,v in S.items()}
    C.hop(cx,yc,2.75,5.2,sau,.16,m['LAM'],0,1,True); [C.hop(cx+a*2.4,y0-sau+.5,0,.16,.16,2.75,m['DUOI']) for a in(-1,1)]
    if ma%3!=1: X,Y,_=C.q((cx-1.1,yc,0)); M.dat('xe',X,Y,.06,C.a+math.pi/2,1,int(rng.integers(1,9)))
AQ=dict(DUOI='NAU',TREN='BE',VIEN='KEM',MAI='MN',GO='GOT',LAM='LAM',CUA='CUA',CUAN='CUAN',LANG='LANG',DO='DEN',SAN='DECK',MB='TRX')
def bang(M,V):
    VN=da_be(M,V); vl=lambda *a:a; V.b.update(NAU=vl('gachNau','#83705f'),KEM=vl('kem','#e4dccb'),MN=vl('maiNau','#6f554a'),GOT=vl('goTran','#8a5f3e'),DEN=vl('thepDen','#3a3835'),TRX=vl('maiXamSang','#cfc8bc'),TUT=vl('tuongTrang','#efeae0'),NGOI=vl('ngoiDo','#b0603f'),PHO=vl('phaoTrang','#f6f2ea'),VANG=vl('maiVang','#a8895a'),DUOI2=vl('beDam','#b3a48e'),NUOCK=vl('nuocKenh','#3d6f63',3),LAK=vl('latDuong','#a99f92',4)); return VN
def ho_boi(M,V,rs):
    for r in rs: q=orient(Polygon(r).buffer(0)); S=M.p('than'); S.phang(q.buffer(.7,join_style=2),.13,V['DECK']); S.phang(q,.17,V['NUOCG'])
def cay_that(M,ds,rng,tranh=None,cao=(5.5,8.5)):
    for i,(x,y) in enumerate(ds):
        if tranh is None or not tranh.contains(Point(x,y)): M.dat(('cay','cay2','cay','cayHoa','cay2','cay','cay2','cay')[i%8] if i%23 else 'dua',x,y,.05,i*2.4,float(rng.uniform(*cao)))
def vach_kinh(S,V,P,h,rong=2.4):
    for A,B,d,ux,uy in canh_(P,.8):
        n=max(1,round(d/rong))
        for j in range(n): a,b=[(A[0]+ux*d*q/n,A[1]+uy*d*q/n) for q in(j,j+1)]; S.tu((*a,0),(*b,0),(*b,h),(*a,h),V['CUAH'],1,UV1)
def san_vuon(M,V,S,P,x,y,g,ma,sau=(3.6,2.3,2.3)):
    """San co, hang rao cay quanh nha. Tra ve da giac vuon"""
    x0,y0,x1,y1=P.bounds; C=Dat(M.p('phu',nho=1),x,y,g); t,h,b=sau; X0,X1,Y0,Y1=x0-h,x1+h,y0-t,y1+b; hg=V['HANG']; [C.hop(q,(y0+Y1)/2-.6,.05,.42,Y1-y0+1.2,1.15,hg) for q in(X0+.2,X1-.2)]; C.hop(0,Y1-.2,.05,X1-X0-.9,.42,1.25,hg); w=(X1-X0)*.42; C.hop(X0+w/2+.3 if ma%2 else X1-w/2-.3,Y0+.25,.05,w,.42,.95,hg)
    return C.dg(hb(X0,Y0,X1,Y1)),C.dg(hb((x1-5.2) if ma%2==0 else x0,Y0,x1 if ma%2==0 else x0+5.2,y0))
def tam_hop(ds): X=np.array(ds); return tuple(((X.min(0)+X.max(0))/2).tolist())
_t=json.load(open(DL+'khop.json')); an=lambda x,y:tuple((np.array([x*4,y*4,1])@np.array(_t)).tolist())       # diem tren mat bang chu dau tu (anh 2000 px) -> the gioi
KENH=[[an(*p) for p in q] for q in([(968,10),(967,120),(966,250),(965,400)],[(967,445),(966,520),(978,545),(1000,556),(1035,562)],[(1103,560),(1190,562)],[(1232,560),(1300,565),(1400,580),(1500,592),(1600,610),(1645,602),(1663,565),(1672,500),(1675,445)],[(1677,405),(1685,300),(1687,200),(1688,120)])]
CHUA=set('D4-01 D4-10 D4-11 D4-12 D13-05 D14-10 D14-11 D15-01 D24-04 D25-04'.split())     # lo con trong tren anh ve tinh, can lot co
def aqua(k):
    N=[o for o in D['aqua'] if (int(o['ma'][1:].split('-')[0])<=15)==(k==1)]; ce=[Polygon(o['P']).centroid for o in N]; M,V,S,rng=moi_(tam_hop([(c.x,c.y) for c in ce])); M.ti=.03; VN=bang(M,V); cay_lop(M); NH=[]; VU=[]
    for i,(o,c) in enumerate(zip(N,ce)):
        P=Polygon(o['P']).buffer(0); NH.append(P); q=affinity.rotate(affinity.translate(P,-c.x,-c.y),-(rad(o['g'])+math.pi/2),origin=(0,0),use_radians=True).simplify(.3); kd=kieu_aqua(o)
        nha_vuon(M,V,AQ,q,c.x,c.y,o['g'],kd[0],kd[1],i); san_xe(M,V,AQ,q,c.x,c.y,o['g'],i,rng,4.2 if o['l'] in('GV','CV') else 5.4); VU.append(san_vuon(M,V,S,q,c.x,c.y,o['g'],i))
    NH=U(NH); hull=NH.buffer(16).buffer(-10); KE=U([LineString(p) for p in KENH]).buffer(4.5); ho_boi(M,V,[r for r in D['hoBoi'] if not KE.intersects(Polygon(r)) and NH.buffer(9).intersects(Polygon(r)) and Polygon(r).intersection(NH).area<3])
    kn=U([LineString(cong(p,40) if len(p)>2 else p).buffer(4.1,cap_style=2) for p in KENH if LineString(p).distance(hull)<14]); kn=kn if k==2 else kn.intersection(hull.buffer(16)); kn=kn.difference(NH.buffer(1)); S.phang(kn.buffer(2.2).difference(kn).difference(NH),.055,V['CO']); S.phang(kn,.09,V['NUOCK'])
    vu,lx=U([v[0] for v in VU]).difference(kn.buffer(.4)),U([v[1] for v in VU]); S.phang(vu.difference(NH),.06,V['COM']); S.phang(lx.difference(NH).difference(kn.buffer(.4)),.09,V['LATT']); luong(M,vu.difference(vu.buffer(-.9)).difference(NH.buffer(.3)).difference(lx),rng,.8,(0,0,1,0,2))
    # clubhouse, san the thao
    cl=dict(a=[k1(870,600),k1(958,598),k1(968,648),k1(876,655)],h=[k1(848,688),k1(930,683),k1(934,722),k1(854,727)],s=[k1(748,622),k1(824,616),k1(832,738),k1(756,745)]) if k==1 else dict(a=[k2(806,612),k2(898,602),k2(905,650),k2(820,668)],h=[k2(916,612),k2(958,609),k2(963,686),k2(925,690)],s=[k2(660,626),k2(780,614),k2(790,676),k2(668,692)])
    A=orient(Polygon(cl['a'])); vach_kinh(S,V,A.buffer(-1.3,join_style=2),4.1); S.vach(A,4.1,4.8,V['KEM']); S.phang(A,4.1,V['GOT'],.7); S.phang(A,4.8,V['TRX'])
    for B0,B1,d,ux,uy in canh_(A.buffer(-1.25,join_style=2),2): 
        for j in range(int(d/2.4)+1): S.hop(B0[0]+ux*j*2.4,B0[1]+uy*j*2.4,0,.16,.3,4.1,V['DEN'],math.atan2(uy,ux))
    h=orient(Polygon(cl['h'])); S.phang(h.buffer(3),.1,V['LATT']); S.phang(h,.17,V['NUOCG']); s_=orient(Polygon(cl['s'])); S.phang(s_,.1,V['SX']); S.phang(s_.buffer(-1.5,join_style=2).difference(s_.buffer(-1.62,join_style=2)),.13,V['VACH'])
    for j in range(6): e=h.buffer(2.1,join_style=2).exterior.interpolate(j*9+3); M.dat('du',e.x,e.y,.1,j,1,8)
    cay_that(M,[p for p in D['cay']['aqua'] if hull.buffer(12).contains(Point(p)) and not Polygon(cl['a']).buffer(1).contains(Point(p)) and not s_.contains(Point(p)) and not h.buffer(2).contains(Point(p))],rng,U([NH.buffer(1.6)]+[Polygon(r).buffer(.8) for r in D['hoBoi']]),(4.8,7.6))
    if k==2:     # cau tau ben song, ben du thuyen
        p,q=k1(1862,1140),k1(1862,1225); a=math.atan2(q[1]-p[1],q[0]-p[0]); S.hop((p[0]+q[0])/2,(p[1]+q[1])/2,.5,math.dist(p,q),2.4,.25,V['GO3'],a); S.hop(*k1(1840,1222),.3,24,3.4,.3,V['GO3'],.08)
        for j,(x,y) in enumerate(((1800,1245),(1850,1248),(1700,1330),(1500,1420))): thuyen(M,*k1(x,y),0); M.th['thuyen'][-1]=(*k1(x,y),0,j*.3+.1,.42,.42,.42,128)
    return M
def kieu_aqua(o):
    m=o['m']; doc=dict([(t,'d') for t in "VB1.2 VB3.2 VB2.2 VB2.2A VC1.1 VC1.1A VC1.1B VC2.2 VC2.2A VC8.1 VA1 VA1A VA4 VA5 VA5A VA6 VB7.2 VB8.1 VB9.2 VC9.1 VC5.1A VC6.2A".split()]); hai=set('VC1.2 VC1.2B VC4.2 VC5.1 VC6.1 VC8.2 VA4A VB8.2 VB7.1 VB9.1'.split())
    if o['l'] in('GV','CV') and not m: return 'd',2       # Garden Villa The Aqua 1: bang mau nha khong ghi, mai doc theo anh ve tinh
    if m=="VC2.2a'": return ('b',3) if o['ma']=='D4-01' else ('d',2)
    return ('d',2) if m in doc else ('b',2 if m in hai else 3)
# ---------- Park Village: Dia Trung Hai, tuong trang, mai ngoi do hoac mai bang phao chi
PV=dict(DUOI='TUT',TREN='TUT',VIEN='PHO',MAI='NGOI',GO='PHO',LAM='GOT',CUA='CUA',CUAN='CUAN',LANG='LANG',DO='DEN',SAN='DECK',MB='PHO')
def chu_l(w,d,s,kieu=0):
    """Nen nha dien hinh: than chinh cong canh nho ra truoc hoac sau"""
    A=hb(-w/2,-d/2+d*.16,w/2,d/2); b=hb(-w/2,-d/2,-w/2+w*.46,0) if s>0 else hb(w/2-w*.46,-d/2,w/2,0); return orient(U([A,b]).simplify(.01))
def nha_lo(M,V,ds,st,rng,ti=(.72,.62),NHA=None):
    O=[]; lo=[]
    for i,q in enumerate(ds): lo.append(cn_(q['x'],q['y'],q['d'],q['w'],q['g']))
    for i,q in enumerate(ds):
        w,d=q['w']*ti[0],q['d']*ti[1]; P=chu_l(w,d,1 if i%2 else -1); g=rad(q['g']); lui=-(q['d']-d)*.08; x,y=q['x']+math.cos(g)*lui,q['y']+math.sin(g)*lui; m=q['m']; kd='d' if (m.endswith('.2') if m else i%5 in(0,2,3)) else 'b'
        nha_vuon(M,V,st,P,x,y,q['g'],kd,2,i,'pv'); san_xe(M,V,st,P,x,y,q['g'],i,rng,4.2); san_vuon(M,V,None,P,x,y,q['g'],i,(3.2,1.7,1.9)); O.append(affinity.translate(affinity.rotate(P,g+math.pi/2,origin=(0,0),use_radians=True),x,y))
    return O,lo
def pv():
    N=D['pv']; M,V,S,rng=moi_(tam_hop([(q['x'],q['y']) for q in N])); VN=bang(M,V); cay_lop(M); O,lo=nha_lo(M,V,N,PV,rng); NH=U(O); LO=U(lo); dao=LO.buffer(46).buffer(-40); dao=orient(Polygon(max(getattr(dao,'geoms',[dao]),key=lambda g:g.area).exterior).buffer(8).buffer(-8))
    DU=[LineString(cong(p,50) if len(p)>2 else p) for p in D['duong']['pv']]; LG=U([l.buffer(3.4) for l in DU]).buffer(3).buffer(-3).difference(NH.buffer(1)); VG=LG.buffer(1.7).difference(NH.buffer(.5)); tr=Point(*pv_(1108,460)).buffer(11); LG=U([LG,tr])
    kenh=dao.buffer(22).difference(dao.buffer(2.2)); cau_=U([DU[-1].buffer(6),LineString([pv_(330,790),pv_(170,650)]).buffer(6)]); kenh=kenh.difference(cau_); S.phang(kenh,.07,V['NUOCK']); S.phang(dao.buffer(2.2).difference(NH),.05,V['CO']); S.phang(LO.intersection(dao).difference(NH).difference(LG),.07,V['COM']); S.phang(U([VG,cau_.intersection(dao.buffer(24))]).difference(LG),.09,V['VH']); S.phang(LG,.11,V['LAK'])
    for l in(LineString([pv_(1230,440),pv_(1330,470)]),):       # cau vao phan khu
        for o in(5.6,-5.6): q=l.parallel_offset(abs(o),'left' if o>0 else 'right'); c=np.array(q.coords); S.hop(*((c[0]+c[-1])/2),.1,q.length,.35,1.1,V['PHO'],math.atan2(*(c[-1]-c[0])[::-1]))
    # clubhouse, ho boi, vong xoay
    A=orient(Polygon([pv_(918,640),pv_(945,612),pv_(1020,670),pv_(985,705)])); S.vach(A.buffer(-.6,join_style=2),0,4.3,V['TUT'],1,.8); vach_kinh(S,V,A.buffer(-.55,join_style=2),3.4,3.2); C=Dat(M.p('nha'),A.centroid.x,A.centroid.y,-42); r=affinity.rotate(affinity.translate(A,-A.centroid.x,-A.centroid.y),-(rad(-42)+math.pi/2),origin=(0,0),use_radians=True); mai_doc(C,hb(*r.buffer(-1).bounds),4.4,V['NGOI'],V['PHO'])
    h=orient(Polygon([pv_(965,630),pv_(1012,578),pv_(1032,590),pv_(985,645)]).buffer(1)); S.phang(h.buffer(3),.12,V['LATT']); S.phang(h,.17,V['NUOCG']); [M.dat('du',(e:=h.buffer(2.2).exterior.interpolate(j*8+2)).x,e.y,.1,j,1,8) for j in range(6)]
    c=tr.centroid; S.khoi(c.buffer(4.4),0,.5,V['PHO'],V['CO']); S.khoi(c.buffer(1.6),.5,1.5,V['PHO'],V['NUOCG']); rai_cay(M,c.buffer(4),6,rng,(.8,1.2),.5,ten=('buiHoa',))
    khac=U([NH.buffer(1.6),LG,h.buffer(3),A.buffer(1.5)]); q=LO.difference(khac); rai_cay(M,dao.buffer(-1),120,rng,(6,9),.06,khac,ten=('dua',)); rai_cay(M,dao.buffer(-1),150,rng,(4,6.5),.06,khac,ten=('cay','cay2','cayHoa','cay')); luong(M,LO.difference(LO.buffer(-1)).difference(khac),rng,1.0,(0,0,1,0,2,0)); rai_cay(M,dao,130,rng,(.7,1.2),.06,khac,ten=('buiCay','buiHoa','buiCay'))
    for l in DU[:4]: [M.dat('den',(p:=l.interpolate(a)).x+3.9,p.y,.1,a,.62) for a in np.arange(12,l.length,34) if not NH.buffer(1).contains(l.interpolate(a))]
    for x,y,g in((420,480,.8),(700,1240,.1),(150,1010,2)): thuyen(M,*pv_(x,y),0); M.th['thuyen'][-1]=(*pv_(x,y),0,g,.16,.2,.3,128)
    return M
# ---------- Rivera Nagomi: Nhat Ban duong dai, khoi be, tang tren lui, ngoi pho cao 4 tang
RN=dict(DUOI='DUOI2',TREN='BE',VIEN='KEM',MAI='MN',GO='GOT',LAM='LAM',CUA='CUA',CUAN='CUAN',LANG='LANG',DO='DEN',SAN='DECK',MB='KEM')
def pho_rn(M,V,S_,w,d,x,y,g,tang,i):
    """Nha pho lien ke mot can: tret cua hang hoac san, khung be, tang tren cung lui"""
    C=Dat(M.p('nha'),x,y,g); K=Dat(M.p('kinh',trong=1),x,y,g); F,B=-d/2,d/2; m={k:V[v] for k,v in S_.items()}; n=tang-1; H=3.9+3.35*(n-1); cua=V['CUAH'] if tang==4 else m['CUA']; W1=F+1.1
    C.hop(0,(W1+B)/2,0,w,B-W1,H,m['TREN'],aoDuoi=.75); C.hop(0,F+.55,3.55,w,1.1,.4,m['VIEN'],0,1,True); C.hop(-w/2+.14,F+.55,0,.28,1.1,H+.5,m['DUOI']); C.tu((-w/2+.5,W1-.04,.1),(w/2-.3,W1-.04,.1),(w/2-.3,W1-.04,3.3),(-w/2+.5,W1-.04,3.3),cua,1,UV1)
    for f in range(1,n):
        z=3.9+3.35*(f-1); a=.45 if (i+f)%3 else -.45; C.tu((-w/2+.6,W1-.04,z+.15),(w/2-.6,W1-.04,z+.15),(w/2-.6,W1-.04,z+2.75),(-w/2+.6,W1-.04,z+2.75),m['CUA'],1,UV1); C.tu((w/2-.8,B+.04,z+.5),(-w/2+.8,B+.04,z+.5),(-w/2+.8,B+.04,z+2.6),(w/2-.8,B+.04,z+2.6),m['CUA'],1,UV1); K.tu((-w/2+.3,F+.02,z),(w/2,F+.02,z),(w/2,F+.02,z+1),(-w/2+.3,F+.02,z+1),m['LANG']); C.hop(.12,F+.02,z+1,w-.3,.07,.06,m['DO']); f>1 and C.hop(0,F+.55,z-.3,w,1.1,.3,m['VIEN'],0,1,True)
    C.hop(0,(F+B)/2,H,w+.02,B-F,.35,m['VIEN'],0,1,True); z=H+.35; C.tu((-w/2,F+.2,z+.02),(w/2,F+.2,z+.02),(w/2,B,z+.02),(-w/2,B,z+.02),m['SAN']); C.hop(0,F+d*.62,z,w*.94,d*.5,2.7,m['TREN']); C.tu((-w*.38,F+d*.37-.04,z+.1),(w*.38,F+d*.37-.04,z+.1),(w*.38,F+d*.37-.04,z+2.4),(-w*.38,F+d*.37-.04,z+2.4),m['CUA'],1,UV1); C.tu((w*.34,F+d*.87+.04,z+.6),(-w*.34,F+d*.87+.04,z+.6),(-w*.34,F+d*.87+.04,z+2.2),(w*.34,F+d*.87+.04,z+2.2),m['CUA'],1,UV1); C.hop(0,F+d*.58,z+2.7,w-.12,d*.62,.28,m['VIEN' if i%3 else 'MB'],0,1,True); i%2 and C.hop(0,F+d*.2,z+2.55,w*.9,d*.3,.1,m['LAM'],0,1,True); C.hop(w*.2,F+d*.66,z+2.98,1.3,1.0,.6,V['XAMD']); C.hop(-w*.1,F+d*.6,z+2.98,w*.5,d*.22,.05,V['DEN']); K.tu((-w/2,F+.12,z),(w/2,F+.12,z),(w/2,F+.12,z+1),(-w/2,F+.12,z+1),m['LANG']); C.hop(0,F+.12,z+1,w,.07,.06,m['DO'])
def rn():
    N=[dict(q) for q in D['rn']]; day={}
    for q in N: day.setdefault(q['ma'].split('.')[0],[]).append(q)
    for ds in day.values():      # huong theo da so trong day
        if ds[0]['w']<=9: c_=sorted(ds,key=lambda q:q['g']); g0=max((sum(abs((p['g']-q['g']+180)%360-180)<30 for p in ds),q['g']) for q in ds)[1]; [q.update(g=g0) for q in ds if abs((q['g']-g0+180)%360-180)>150]
    M,V,S,rng=moi_(tam_hop([(q['x'],q['y']) for q in N])); VN=bang(M,V); cay_lop(M); O=[]; lo=[cn_(q['x'],q['y'],q['d'],q['w'],q['g']) for q in N]
    for i,q in enumerate(N):
        g=rad(q['g']); c,s=math.cos(g),math.sin(g)
        if q['w']<=9: d=q['d']*(.86 if q['t']==4 else .72); lui=-(q['d']-d)/2+(.8 if q['t']!=4 else .4); x,y=q['x']+c*lui,q['y']+s*lui; pho_rn(M,V,RN,q['w']-.02,d,x,y,q['g'],q['t'],i); O.append(cn_(x,y,d,q['w'],q['g'])); continue
        song=9<q['w']<=12; w=q['w']-(2 if song else 4 if q['w']<26 else 9); d=min(q['d'],24)-(5.4 if q['d']<18 else 8); 
        P=chu_l(w,d,1 if i%2 else -1); lui=.2; x,y=q['x']-c*lui+(-s*(1 if i%2 else -1) if song else 0),q['y']-s*lui+(c*(1 if i%2 else -1) if song else 0); nha_vuon(M,V,RN,P,x,y,q['g'],'b',3,i,'aqua'); w>8 and (san_xe(M,V,RN,P,x,y,q['g'],i,rng,3.2),san_vuon(M,V,None,P,x,y,q['g'],i,(2.6,1.7,1.7))); O.append(affinity.translate(affinity.rotate(P,g+math.pi/2,origin=(0,0),use_radians=True),x,y))
    NH=U(O); LO=U(lo); S.phang(LO.buffer(1.2).difference(NH),.06,V['COM']); S.phang(U([l for l,q in zip(lo,N) if q['t']==4]).buffer(.6).difference(NH),.08,V['LATT']); luong(M,LO.difference(LO.buffer(-.9)).difference(NH.buffer(.4)),rng,.9,(0,0,1,0,2))
    DU=U([LineString(p) for p in D['duong']['rn']]); LG=DU.buffer(4.6); cv=orient(Polygon([rn_(*p) for p in((330,280),(390,300),(400,340),(330,440),(290,500),(230,600),(170,520),(260,380))])); S.phang(cv.difference(LG),.05,V['CO']); rai_cay(M,cv,46,rng,(5,8.5),.06,U([LG,NH.buffer(1.5)]),ten=('cay','cay2','cayHoa','cay'))
    for l in(LineString(p) for p in D['duong']['rn']):
        for o in('left','right'):
            q=l.parallel_offset(5.3,o); [hang_cay(M,e,11,rng,(4.6,6.4),.06,U([LG.buffer(-.2),NH.buffer(1.6)]),ten=('cay2','cay','cay2')) for e in(getattr(q,'geoms',None) or [q]) if e.length>8]
        for a in np.arange(20,l.length-8,46): p,e=l.interpolate(a),l.interpolate(a+1); t=math.atan2(e.y-p.y,e.x-p.x); M.dat('xe',p.x+math.sin(t)*1.7,p.y-math.cos(t)*1.7,.1,t,1,int(rng.integers(1,9)))
    rai_cay(M,LO.difference(NH.buffer(1.5)),70,rng,(3.2,5),.06,LG,ten=('cayHoa','cay2')); 
    # truong EMASI Plus, san van dong ben canh: khoi theo anh ve tinh
    for x,y,w,h,z,g,m,c in((1600,395,50,22,14,8,'TRX','CUA'),(1605,490,58,20,14,8,'TRX','CUA'),(1570,592,82,17,11,8,'CAMT','CAMT'),(1595,740,62,34,13,-50,'TRX','CUA')):
        V.b.setdefault('CAMT',('gachCam2','#b5623f')); q=cn_(*rn_(x,y),w,h,g); S.vach(q.buffer(-.5,join_style=2),0,z,V['CAMT'],1,.75); S.phang(q,z+.7,V[m]); S.vach(q,z-.1,z+.7,V['KEM']); S.phang(q,z-.1,V['KEM'],.7)
        for A,B,d,ux,uy in canh_(q.buffer(-.44,join_style=2),6):
            for f in range(int(z/3.6)):
                for j in range(int(d/4.2)): t=(j+.5)*4.2+(d-int(d/4.2)*4.2)/2; a=lambda u,zz:(A[0]+ux*(t+u),A[1]+uy*(t+u),zz); S.tu(a(-1.4,.8+f*3.6),a(1.4,.8+f*3.6),a(1.4,3+f*3.6),a(-1.4,3+f*3.6),V['CUA'],1,UV1)
    S.hop(*rn_(1430,650),0,6,6,30,V['CAMT'],rad(8)); return M
# ---------- Solaria Rise: bon thap theo mat bang tang cua chu dau tu, day can ho hai tang
def sr():
    mb=json.load(open(os.path.join(HERE,'../../assets/tools/waterpoint-sa-ban/mat-bang.json'))); K_=[k for k in('sra','srb','src','srd') if k in mb]; YB=lambda p:(p[0],540-p[1]); T=[(k,orient(Polygon([YB(p) for p in mb[k]['bao'][0]['dinh']]).buffer(0)),mb[k]['bao'][0]['den']) for k in K_]; hop=[h for k in K_ for h in mb[k]['hop'] if h[6]<=2]
    c=U([t[1] for t in T]).centroid; M,V,S,rng=moi_((c.x,c.y)); VN=bang(M,V); cay_lop(M); B=V['DUOI2']; H=3.2
    V.b.update(TS=('tuongSR','#b9ab96'),TB=('bangSR','#efe9de'))
    o_ban(M,'sBan',3.6,H,V['TS'],V['CUA'],V['TB'],V['LANG'],1.35,V['TS']); L=M.p('sBan'); L.u[-0]; o_cua(M,'sCua',3.6,H,V['TS'],V['KI'],V['TB'],.5,.5,2.7); O=[]
    M.phan['sBan']=(Luoi(),{}); L=M.p('sBan'); a=1.8; L.tu((-a,.03,0),(a,.03,0),(a,.03,H),(-a,.03,H),V['TS'],.85); L.tu((-1.5,-.01,.1),(1.5,-.01,.1),(1.5,-.01,2.65),(-1.5,-.01,2.65),V['CUA'],1,UV1); L.hop(0,-.68,-.14,3.6,1.36,.3,V['TB'],0,1,True); L.hop(-1.72,-.65,.1,.14,1.3,2.9,V['TS']); Q=M.p('sLan',trong=1); Q.tu((-1.75,-1.33,.16),(1.75,-1.33,.16),(1.75,-1.33,1.1),(-1.75,-1.33,1.1),V['LANG'])
    for k,P,n in T:
        O.append(P); z0=4.0; S.vach(P.buffer(-.4,join_style=2),0,z0,B,1,.7); S.vach(P.buffer(.5,join_style=2),z0-.45,z0,V['TB']); S.phang(P.buffer(.5,join_style=2),z0-.45,V['TB'],.6)
        for A,B_,d,ux,uy in canh_(P.buffer(-.36,join_style=2),4):
            for j in range(int(d/4.2)): t=(j+.5)*d/int(d/4.2); q=lambda u,zz:(A[0]+ux*(t+u),A[1]+uy*(t+u),zz); S.tu(q(-1.8,.15),q(1.8,.15),q(1.8,3.2),q(-1.8,3.2),V['CUAH'],1,UV1)
        def chon(i,kk,nk,f,nn,gd): return ['sBan','sLan'] if (kk+i)%4!=2 and nk>3 else 'sCua'
        thap(M,P,z0,n-1,H,chon,3.6,V['TRX'],V['TB'],vien_cao=.9); z=z0+(n-1)*H; q=P.buffer(-2.6,join_style=2); S.vach(q,z,z+3.1,V['TS']); e=q.buffer(1.7,join_style=2); S.khoi(e,z+3.1,z+3.5,V['TB'],V['TRX']); S.phang(e,z+3.1,V['TB'],.6); tum(M,P,z+3.5,V['TS'],.16,3.0)
        for A,B_,d,ux,uy in canh_(q.buffer(.05,join_style=2),4):
            for j in range(int(d/3.6)): t=(j+.5)*d/int(d/3.6); w=lambda u,zz:(A[0]+ux*(t+u),A[1]+uy*(t+u),zz); S.tu(w(-1.5,z+.2),w(1.5,z+.2),w(1.5,z+2.7),w(-1.5,z+2.7),V['CUA'],1,UV1)
    tb=U(O)
    for i,h in enumerate(hop):       # can ho hai tang: hop [x, y, rong, sau, goc]
        x,y,w,d,g=h[0],540-h[1],h[2],h[3],h[4]; O.append(cn_(x,y,w,d,g)); u=rad(g)-math.pi/2; s=1 if not tb.intersects(LineString([(x,y),(x+math.cos(u)*22,y+math.sin(u)*22)])) else -1; gg=g-90 if s>0 else g+90
        C=Dat(M.p('nha'),x,y,gg); K=Dat(M.p('kinh',trong=1),x,y,gg); F,B2=-d/2,d/2; C.hop(0,.5,0,w,d-1,3.5,V['NAU'],aoDuoi=.75); C.hop(0,0,3.5,w,d,.4,V['TB'],0,1,True); C.hop(0,.4,3.9,w-.02,d-1.2,3.1,V['KEM']); C.tu((-w/2+.4,F+.94,.1),(w/2-.4,F+.94,.1),(w/2-.4,F+.94,3.1),(-w/2+.4,F+.94,3.1),V['CUAH'],1,UV1); C.tu((-w/2+.7,F+.96,4.1),(w/2-1.2,F+.96,4.1),(w/2-1.2,F+.96,6.6),(-w/2+.7,F+.96,6.6),V['CUA'],1,UV1); C.tu((w/2-.7,B2-.16,4.4),(-w/2+.7,B2-.16,4.4),(-w/2+.7,B2-.16,6.6),(w/2-.7,B2-.16,6.6),V['CUA'],1,UV1)
        C.hop(0,.2,7,w,d-.6,.3,V['TB'],0,1,True); K.tu((-w/2,F+.55,7.3),(w/2,F+.55,7.3),(w/2,F+.55,8.3),(-w/2,F+.55,8.3),V['LANG']); [C.hop(a_*(w/2-.1),F+.8,3.9,.2,.3,6,V['DEN']) for a_ in((-1,1) if i%2 else(1,))]; C.hop(0,F+d*.3,9.75,w,d*.52,.12,V['LAM'],0,1,True)
    ranh_=orient(Polygon([(480+(b-106.452)*mLon,270+(a_-10.655)*mLat) for a_,b in((10.6540645,106.4462272),(10.6544912,106.4498377),(10.6535728,106.4500223),(10.6531461,106.4464118))])); NH=U(O); S.phang(ranh_.difference(NH),.05,V['CO']); t_=[t[1].centroid for t in T]; a=math.atan2(t_[-1].y-t_[0].y,t_[-1].x-t_[0].x); hu=np.array([math.cos(a),math.sin(a)]); hn=np.array([-hu[1],hu[0]]); c0=np.array([(t_[1].x+t_[2].x)/2,(t_[1].y+t_[2].y)/2]); P_=lambda u,v:tuple(c0+hu*u+hn*v)
    dg=U([LineString([P_(-150,-21),P_(150,-21)]).buffer(3.4,cap_style=2)]); S.phang(NH.buffer(3).intersection(ranh_).difference(NH),.08,V['LATT']); S.phang(dg.intersection(ranh_).difference(NH.buffer(.3)),.1,V['LAK'])
    h=vung([P_(*p) for p in((-22,2),(-16,9),(-4,10),(2,6),(9,9),(19,7),(22,0),(15,-7),(6,-5),(-2,-9),(-14,-8),(-21,-4))],80).difference(NH.buffer(3)); S.phang(h.buffer(2.2),.11,V['DECK']); S.phang(h,.17,V['NUOCG']); [M.dat('du',(e:=h.buffer(1.6).exterior.interpolate(j*11)).x,e.y,.1,j,1.1,8) for j in range(9)]
    tr=U([NH.buffer(2.5),dg,h.buffer(2.6)]); rai_cay(M,ranh_.buffer(-1),110,rng,(6,9),.06,tr,ten=('dua','cay','dua','cay2')); rai_cay(M,ranh_.buffer(-1),90,rng,(3.5,5.5),.06,tr,ten=('cayHoa','cayCam','cay2')); rai_cay(M,ranh_,170,rng,(.7,1.3),.06,tr,ten=('buiCay','buiHoa','buiCay')); luong(M,ranh_.difference(tr).difference(ranh_.buffer(-2.2)),rng,.8,(0,1,0,2,3,0))
    for j in range(26): e=ranh_.exterior.interpolate(j/26,normalized=True); M.dat('nguoi',e.x+rng.uniform(-3,3),e.y+rng.uniform(-3,3),.1,j,1,int(rng.integers(1,9)))
    return M
# ---------- Phan khu minh hoa: khoi theo mai nha tren anh ve tinh, mat dung don gian
MH=dict(DUOI='NAU',TREN='KEM',MAI='MN')
def day_mh(M,V,A,B,rong,kieu,tang=2):
    """Day nha A-B (truc giua). kieu d mai doc, v mai phang vang (nha pho thuong mai), t mai trang"""
    L_=math.dist(A,B); g=math.degrees(math.atan2(B[1]-A[1],B[0]-A[0])); C=Dat(M.p('mh'),(A[0]+B[0])/2,(A[1]+B[1])/2,g-90); H=3.5*tang; n=max(1,round(L_/6)); w=L_/n; C.hop(0,0,0,L_,rong,3.4,V['NAU'],aoDuoi=.75); C.hop(0,0,3.4,L_,rong,H-3.4,V['KEM'])
    for s in(-1,1):
        for f in range(tang):
            for j in range(n): x=-L_/2+(j+.5)*w; a,b=(x-w*.33*(-s),x+w*.33*(-s)); y=s*(rong/2+.05); z=f*3.5+.4; C.tu((a,y,z),(b,y,z),(b,y,z+2.4),(a,y,z+2.4),V['CUAH' if f==0 and kieu!='d' else 'CUA'],1,UV1)
        C.hop(0,s*(rong/2+.4),3.3,L_,.8,.25,V['KEM'],0,1,True)
    if kieu=='d':
        r=hb(-L_/2,-rong/2,L_/2,rong/2); mai_doc(C,r,H+.1,V['MN'],V['GOT'],.6,.46); [C.hop(-L_/2+j*w,0,H+.05,.22,rong*.96,rong*.23,V['KEM']) for j in range(1,n) if j%2==0]
    else: C.hop(0,0,H,L_+.6,rong+.8,.4,V['KEM'],0,1,True); C.tu((-L_/2,-rong/2,H+.43),(L_/2,-rong/2,H+.43),(L_/2,rong/2,H+.43),(-L_/2,rong/2,H+.43),V['VANG' if kieu=='v' else 'TRX']); [C.hop(-L_/2+j*w,0,H+.4,.14,rong,.5,V['KEM']) for j in range(n+1)]
    return cn_((A[0]+B[0])/2,(A[1]+B[1])/2,L_,rong,g)
def biet_mh(M,V,x,y,g,w,kieu,st=None):
    C=Dat(M.p('mh'),x,y,g); d=w*.95; t,n=(V['KEM'],V['NAU']) if st is None else (V['TUT'],V['TUT']); C.hop(0,0,0,w*.96,d*.96,3.5,n,aoDuoi=.75); C.hop(0,0,3.5,w,d,3.3,t)
    for f in(0,1):
        for s in(-1,1):
            for j in(-1,1): a,b=(j*w*.25-w*.17*(-s),j*w*.25+w*.17*(-s)); y_=s*(d/2+.05); z=f*3.5+.4; C.tu((a,y_,z),(b,y_,z),(b,y_,z+2.4),(a,y_,z+2.4),V['CUA'],1,UV1); y1,y2=(j*d*.22+.6*s,j*d*.22-.6*s); C.tu((s*(w/2+.05),y2,z+.4),(s*(w/2+.05),y1,z+.4),(s*(w/2+.05),y1,z+2.2),(s*(w/2+.05),y2,z+2.2),V['CUAN'],1,UV1)
    if kieu=='d': mai_doc(C,hb(-w/2,-d/2,w/2,d/2),7,V['MN'] if st is None else V['NGOI'],V['GOT'] if st is None else V['PHO'],.9)
    else: C.hop(0,0,6.8,w+.8,d+.8,.4,V['PHO'],0,1,True); C.hop(w*.1,d*.12,7.2,w*.5,d*.5,2.8,t); C.hop(w*.1,d*.08,10,w*.62,d*.66,.3,V['PHO'],0,1,True)
    return cn_(x,y,d,w,g)
DAY_A=[('v',293-0,(140,293,262,277),(286,278,368,267),(376,267,458,256),(486,255,598,240),(614,238,740,222)),('d',0,(144,325,262,310),(287,303,370,291),(378,292,460,281),(490,285,602,268),(616,268,742,253),(150,385,270,372),(298,368,380,355),(388,352,468,342),(497,344,607,332),(500,367,617,352),(634,330,724,320),(636,353,738,343),(520,431,618,418),(510,455,627,439),(648,414,744,401),(667,438,755,424),(172,579,285,567),(320,561,400,552),(422,550,486,543),(512,515,632,500),(518,540,636,526),(642,501,762,487),(645,524,758,511),(180,638,300,624),(197,661,300,650),(327,621,400,613),(328,645,410,635),(415,611,498,600),(432,635,498,625),(525,598,638,585),(545,622,640,610),(654,583,772,569),(670,608,774,596),(786,278,792,375),(808,470,816,535),(818,545,823,600),(396,694,520,679),(530,677,640,664),(650,664,840,642),(1012,628,1120,615),(1130,613,1225,602),(1232,606,1320,594),(1325,590,1485,570),(1528,569,1640,555),(1005,576,1110,562),(1135,558,1215,548),(1220,546,1305,535),(1328,534,1455,514),(1520,505,1630,490),
 (1155,520,1300,501),(1322,495,1420,480),(1050,485,1140,472),(1165,465,1300,448),(1325,447,1412,436),(1165,432,1300,416),(1318,415,1412,402),(1165,372,1290,357),(1310,355,1395,346),(1160,345,1285,330),(1300,328,1395,318),(1165,292,1285,277),(1298,275,1392,264),(1165,265,1285,251),(1290,250,1395,241)),('v',0,(118,290,123,348),(128,365,136,432),(136,452,146,508),(147,540,153,595),(158,615,166,672))]
SHOP=[(k2,p) for p in((115,128,130,345),(135,360,162,580),(172,695,190,832),(198,925,212,1030))]+[(k1,p) for p in((1650,-60,1668,160),(1675,180,1700,400),(1700,512,1722,658),(1725,738,1748,855))]+[(z1,p) for p in((863,250,872,355),(940,240,958,345),(888,452,902,578),(968,448,980,568))]
VA_=[(152,412,272,396,5),(302,391,380,380,3),(392,381,468,369,3),(162,466,280,449,5),(165,494,285,480,5),(398,439,475,428,3),(402,466,478,455,3),(170,546,285,530,5),(320,529,395,518,3),(410,512,485,502,3)]
RVB=[(615,265),(640,225),(663,192),(687,160),(707,127),(728,92),(750,58),(490,440),(465,465),(433,490),(402,520),(362,560),(337,580),(302,605),(275,632),(238,665),(198,702),(172,728),(122,782),(85,808),(42,848),(518,512),(483,548),(452,576),(410,612),(385,635),(358,668),(330,697),(298,725),(270,697),(70,885),(97,912)]
RVN=[(545,445),(660,328),(632,302),(575,575),(552,592),(530,610),(508,630),(470,668),(448,690),(428,708),(405,727),(635,595),(612,615),(590,637),(566,657),(545,677),(514,712),(492,733),(470,752),(448,772),(217,742),(192,765),(275,765),(255,782),(235,802),(140,805),(118,828),(182,855),(160,875),(138,893),(330,800),(305,830),(275,852),(408,795),(385,818),(362,842),(340,865),(318,890),(220,905),(175,940),(148,985),(262,945),(237,968),(208,990),(180,1015),(205,1040),(343,1030),(318,1055),(292,1080),(242,1085),(265,1108),(383,1080),(357,1098),(328,1120),(300,1142),(985,268),(715,390),(745,418),(890,360),(868,378),(845,395),(823,415),(1060,362),(1035,385),(1003,412),(965,442),(938,472),(910,497),(1065,430),(1030,460),(1005,490),(975,515),(945,540),(680,715),(655,742),(628,768),(592,800),(562,825),(537,848),(720,758),(693,782),(663,808),(630,838),(602,865),(580,890),(480,915),(455,932),(430,958),(402,980),(515,948),(488,970),(460,998),(438,1022)]
RVF=[(785,130),(812,145),(768,160),(795,175),(742,197),(775,213),(725,225),(753,243),(697,260),(728,288),(860,220),(885,240),(850,255),(897,262),(825,275),(873,290),(802,297),(850,305),(780,320),(828,328),(760,343),(807,350),(785,370)]
RVD=[(825,440,1015,275),(880,498,1070,330),(460,795,545,722),(545,718,672,600),(322,922,450,808),(515,842,595,770),(600,765,678,690),(370,970,470,885),(212,1030,300,952),(245,1075,342,998),(690,650,778,728),(468,862,510,905),(512,915,575,975),(835,515,910,595),(765,445,815,492)]
RVV=[(535,370,592,435),(595,318,650,378),(672,398,738,468),(742,465,792,520),(618,455,675,522),(682,520,730,575),(800,540,890,625),(745,590,828,672),(935,595,1060,480),(585,915,665,855),(672,850,790,740)]; RVT=[(468,1040,552,968),(318,1180,405,1105)]
PE_S=[(185,870),(305,843),(360,833),(490,780),(645,722),(705,680),(800,655),(900,605),(1010,545),(1130,440),(1190,395),(1250,345),(1310,295),(1370,245),(1430,190)]
PE_C=[(240,915,250,1030),(330,900,355,1010),(430,885,462,1003),(520,855,555,955),(612,825,645,910),(705,795,742,880),(795,755,835,835),(880,700,925,790),(960,650,1020,740),(1050,600,1110,685),(1190,495,1250,580),(1265,435,1330,515),(1345,375,1400,440),(1415,305,1485,385),(1485,240,1555,310)]
PE_L=[(1340,720,1700,390),(1420,775,1750,460),(810,950,1100,922)]
def gd1():        # Aquaria va truc nha pho D8
    M,V,S,rng=moi_((195,40)); VN=bang(M,V); cay_lop(M); O=[]
    for k,_,*ds in DAY_A:
        for x0,y0,x1,y1 in ds: O.append(day_mh(M,V,z1(x0,y0),z1(x1,y1),9.4 if k=='d' else 10.5,k,2 if k=='d' else 3))
    for f_,p in SHOP: O.append(day_mh(M,V,f_(*p[:2]),f_(*p[2:]),13.5,'t',3))
    for x0,y0,x1,y1,n in VA_:
        for j in range(n): t=(j+.5)/n; O.append(biet_mh(M,V,*z1(x0+(x1-x0)*t,y0+(y1-y0)*t),84,9.4,'d'))
    cay_that(M,D['cay']['a1'],rng,U(O).buffer(1.2),(4.6,7.4)); return M
def gd2():        # Rivera
    M,V,S,rng=moi_((205,870)); VN=bang(M,V); cay_lop(M); O=[]
    for ds,w,k in((RVB,15.5,'d'),(RVN,9.6,'d'),(RVF,8.6,'b')): O+=[biet_mh(M,V,*z2(x,y),-49,w,k) for x,y in ds]
    for ds,w,k,t in((RVD,9.4,'d',2),(RVV,14,'v',3),(RVT,14,'t',3)): O+=[day_mh(M,V,z2(*p[:2]),z2(*p[2:]),w,k,t) for p in ds]
    A=cn_(*z2(905,172),22,16,-50); vach_kinh(S,V,A.buffer(-1,join_style=2),4); S.khoi(A,4,4.6,V['KEM'],V['TRX']); h=orient(Polygon([z2(912,118),z2(930,110),z2(945,140),z2(928,150)])); S.phang(h,.16,V['NUOCG'])
    cay_that(M,D['cay']['rv'],rng,U(O+[A,h]).buffer(1.2),(4.8,7.8)); return M
def gd3():        # The Pearl: bo tri theo duong noi khu da lam, mat dung Dia Trung Hai minh hoa
    M,V,S,rng=moi_((-300,360)); VN=bang(M,V); cay_lop(M); O=[]; ds=[]
    for x,y in PE_S: ds.append((*z3(x,y),17,0))
    for a in PE_C:
        A,B=np.array(z3(*a[:2])),np.array(z3(*a[2:])); L_=np.linalg.norm(B-A); u=(B-A)/L_; n=np.array([-u[1],u[0]])
        for j in range(3): [ds.append((*(A+u*(9+j*17)+n*s*14),12,math.degrees(math.atan2(-n[1]*s,-n[0]*s)))) for s in(-1,1)]
    for a in PE_L:
        A,B=np.array(z3(*a[:2])),np.array(z3(*a[2:])); L_=np.linalg.norm(B-A); u=(B-A)/L_; n=np.array([-u[1],u[0]])
        for j in range(int(L_/17)): [ds.append((*(A+u*(9+j*17)+n*s*14),11.5,math.degrees(math.atan2(-n[1]*s,-n[0]*s)))) for s in(-1,1)]
    for i,(x,y,w,g) in enumerate(ds):
        q=Point(x,y).buffer(w*.62)
        if any(q.intersects(o) for o in O): continue
        g=g if w<17 else -62 if x>-420 else -75; biet_mh(M,V,x,y,g,w,'d' if i%5 not in(1,4) else 'b','pearl'); O.append(q)
    NH=U(O); kh=NH.buffer(9).buffer(-5); S.phang(NH.buffer(3.4).difference(NH.buffer(-2.5)),.05,V['COM']); rai_cay(M,kh,210,rng,(5,8.5),.05,NH.buffer(.6),ten=('dua','cay','cay2','cayHoa')); print('pearl',len(O)); return M
def gd4():        # EHome Southgate: bay khoi, so tang minh hoa
    M,V,S,rng=moi_((1500,430)); VN=bang(M,V); cay_lop(M); O=[]; V.b.update(XN=('maiNgoc','#9fc9c6'),TS=('tuongSR','#b9ab96'),TB=('bangSR','#efe9de')); H=3.1; n=10
    o_cua(M,'eCua',3.4,H,V['KEM'],V['KI'],V['TB'],.55,.7,2.5); L=M.p('eBan'); a=1.7; L.tu((-a,.03,0),(a,.03,0),(a,.03,H),(-a,.03,H),V['TS'],.85); L.tu((-1.4,-.01,.1),(1.4,-.01,.1),(1.4,-.01,2.5),(-1.4,-.01,2.5),V['CUA'],1,UV1); L.hop(0,-.5,-.1,3.4,1,1.1,V['TB'],0,1,True)
    for x,y,g in((1083,1480,28),(1248,1362,28),(1242,1470,28),(1372,1267,28),(1497,1330,-48),(1385,1467,28),(1555,1435,28)):
        c,s=math.cos(rad(g)),math.sin(rad(g)); X,Y=z4(x,y); P=U([cn_(X-c*16+s*4,Y-s*16-c*4,38,16,g),cn_(X+c*16-s*4,Y+s*16+c*4,38,16,g)]); P=orient(P.simplify(.1)); O.append(P); S.vach(P.buffer(-.3,join_style=2),0,4,V['NAU'],1,.7); thap(M,P,4,n-1,H,lambda i,k,nk,f,nn,gd:'eBan' if k%2 else 'eCua',3.4,V['XN'],V['TB'],vien_cao=1); tum(M,P,4+(n-1)*H,V['TS'])
    sat=U(O).convex_hull.buffer(12); rai_cay(M,sat,150,rng,(5,8.5),.05,U(O).buffer(3)); return M
CW=dict(aqua1=(lambda:aqua(1),'wp-aqua1'),aqua2=(lambda:aqua(2),'wp-aqua2'),pv=(pv,'wp-pv'),rn=(rn,'wp-rn'),sr=(sr,'wp-sr'),gd1=(gd1,'wp-aquaria'),gd2=(gd2,'wp-rivera'),gd3=(gd3,'wp-pearl'),gd4=(gd4,'wp-ehome'))
bo_song.CUM.update(CW); bo_song.NEN.update(aqua1=(.25,.95),aqua2=(.25,.95),pv=(.22,.97),rn=(.25,.95),sr=(.2,.97),gd3=(.5,.9))
if __name__=='__main__':
    ra=sys.argv[2] if len(sys.argv)>2 else os.path.join(HERE,'../../assets/tools/shared/mo-hinh')
    for k in(CW if sys.argv[1]=='het' else sys.argv[1].split(',')):
        if k in bo_song.NEN: nuong(k,ra)
        else: CW[k][0]().xuat(ra+'/'+CW[k][1]+'.bin')
