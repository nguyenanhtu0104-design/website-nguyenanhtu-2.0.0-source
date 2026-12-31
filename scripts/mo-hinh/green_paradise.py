"""Vinhomes Green Paradise, dot 1 (31/12/2026): nen toan khu, 4.473 nha Vinh Ngoc, nha hat, thap 108, ben du thuyen, cau.
Vi tri: xem scripts/mat-bang/green-paradise (phep chieu theo de bao tren anh Esri). Nen ve bang son.py.
Cach dung: python3 green_paradise.py <cum,...|het> [thu muc ra]"""
from old_money import *
MB_=os.path.dirname(os.path.abspath(__file__))+'/../mat-bang/green-paradise/'; SB_=os.path.dirname(os.path.abspath(__file__))+'/../../assets/tools/green-paradise-sa-ban/'
BX0,BY1=700,3500
# mau tuong, tuong phu, vien, mai, kieu mai lien ke, kieu mai biet thu
MA=dict(S='#f4ecdc',T='#54483f',G='#96523b',N='#6d4c3e',X='#565b62',D='#b3a58e')      # vien sang, vien dam; mai ngoi do, nau, xam, san bang
KIEU=dict(CH05=('#e6d3b4', '#d9c09a', 'S', 'D', 'bang', 'no'),
 CH14=('#7d2b30', '#8d383a', 'S', 'N', 'bang', 'no'),
 CH19=('#efe7d6', '#e3d6bd', 'S', 'G', 'doc', 'no'),
 CH20=('#e2b377', '#f0e6d6', 'S', 'G', 'doc', 'no'),
 CH21=('#c79a5e', '#b98a50', 'T', 'N', 'bang2', 'no'),
 CH24=('#e4d6bd', '#d3b48c', 'S', 'D', 'bang', 'no'),
 CH25=('#e6b26c', '#d9a05a', 'S', 'G', 'doc', 'no'),
 CH26=('#dcb684', '#cda270', 'S', 'N', 'bang2', 'no'),
 CH28=('#ece5d8', '#d9bf96', 'T', 'X', 'doc', 'no'),
 CH29=('#e9e8e4', '#cfc3b0', 'T', 'X', 'bang2', 'no'),
 CH30=('#f0eee8', '#e2ddd2', 'T', 'N', 'doc', 'chong'),
 CH31=('#f1efe9', '#b5352e', 'T', 'X', 'doc', 'chong'),
 CH34=('#e8bf98', '#ddab80', 'S', 'G', 'bang2', 'no'),
 CH42=('#eeeeec', '#d9d4c8', 'T', 'X', 'doc', 'chong'),
 CH56=('#dcd2c4', '#6b4a3c', 'T', 'N', 'bang2', 'no'),
 CHX=('#e6e0d4', '#cfc5b4', 'S', 'X', 'doc', 'no'))
def lo_():
    """doc lo Vinh Ngoc, tim mat tien: canh ngan nhin ra duong"""
    H=json.load(open(SB_+'mat-bang.json'))['green-bay']['hop']; z=np.load(MB_+'lop-vinh-ngoc.npz'); dg=z['duong']; nc=z['nuoc']; r=[]
    def do(m,x,y): i,j=int(BY1-y),int(x-BX0); return m[max(0,i-1):i+2,max(0,j-1):j+2].mean() if 0<=i<m.shape[0] and 0<=j<m.shape[1] else 0
    for h in H:
        X,Y,w,d,a=h[0],540-h[1],h[2],h[3],rad(h[4]); 
        if w>d: w,d,a=d,w,a+math.pi/2
        def diem(s): 
            c=(math.sin(a)*s,-math.cos(a)*s); return sum(do(dg,X+c[0]*(d/2+e),Y+c[1]*(d/2+e))-1.5*do(nc,X+c[0]*(d/2+e),Y+c[1]*(d/2+e)) for e in(2,4,6))
        p,q=diem(1),diem(-1)
        if q>p: a+=math.pi; p,q=q,p
        ho_=max(do(nc,X-math.sin(a)*(d/2+e),Y+math.cos(a)*(d/2+e)) for e in(3,6,9))>.3
        so=int(''.join(c for c in h[8].split('-')[-1] if c.isdigit()) or 0); lh='LK' if h[6]>=4 or w<=6.6 else 'DL' if (abs(h[7])>=380 or w>12) else 'SL'
        r.append((X,Y,w,d,a,h[9] if h[9] in KIEU else 'CHX',lh,so,ho_))
    return r
def vat(M):
    vl=M.vl; return dict(K=vl('kinhNha','#3b4a55',8),KS=vl('kinhShop','#c9a874',8),SAN=vl('sanNha','#e8e2d6'),LAN=vl('lanNha','#2f3336'),GO=vl('goNha','#8a6242',7))
def day_mai(L,x0,x1,y0,y1,z,h,mat,cheo=1.):
    """mai bon doc"""
    w,d=x1-x0,y1-y0; k=min(w,d)/2*cheo; cx,cy=(x0+x1)/2,(y0+y1)/2
    if w<d: a,b=(cx,y0+k,z+h),(cx,y1-k,z+h); L.tu((x0,y0,z),(x1,y0,z),a,a,mat,.95); L.tu((x1,y0,z),(x1,y1,z),b,a,mat); L.tu((x1,y1,z),(x0,y1,z),b,b,mat,.95); L.tu((x0,y1,z),(x0,y0,z),a,b,mat)
    else: a,b=(x0+k,cy,z+h),(x1-k,cy,z+h); L.tu((x0,y0,z),(x1,y0,z),b,a,mat); L.tu((x1,y0,z),(x1,y1,z),b,b,mat,.95); L.tu((x1,y1,z),(x0,y1,z),a,b,mat); L.tu((x0,y1,z),(x0,y0,z),a,a,mat,.95)
def cua_(L,x,y,z,w,h,mat,s=-1,ao=1):
    """o kinh tren mat truoc (s=-1) hoac sau (s=1)"""
    y+=s*.05; q=[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)]; L.tu(*(q if s<0 else [q[i] for i in(1,0,3,2)]),mat,ao)
def lien_ke(M,k,V):
    t1,t2,vi,ma,kl,_=KIEU[k]; vl=M.vl; A,B,C,R=vl(t1,t1),vl(t2,t2),vl('gp'+vi,MA[vi]),vl('gp'+ma,MA[ma]); L=M.p(k+'LK'); w=5; y0,y1=-8.6,6.4
    L.hop(0,(y0+y1)/2,0,w,y1-y0,4.2,B); L.hop(0,(y0+y1)/2,4.2,w,y1-y0,10.2 if kl!='doc' else 9.9,A); cua_(L,0,y0,.3,4.2,3.2,V['KS']); L.hop(0,y0-.35,3.9,w,.75,.35,C)
    for f in range(3):
        z=4.2+3.4*f; ba=f<2
        if k in('CH14','CH19','CH20','CH24','CH25'): [cua_(L,x,y0,z+.5,1.35,2.3,V['K']) for x in(-1.2,1.2)]
        else: cua_(L,0,y0,z+.35,3.7,2.45,V['K'])
        if ba: L.hop(0,y0-.45,z-.02,w*.94,.9,.18,V['SAN']); L.tu((-w*.47,y0-.88,z+.16),(w*.47,y0-.88,z+.16),(w*.47,y0-.88,z+1.0),(-w*.47,y0-.88,z+1.0),V['LAN'] if k not in('CH25','CH26','CH14') else C)
        cua_(L,0,y1,z+.7,2.6,1.9,V['K'],1)
    L.hop(-w/2,y0-.15,4.2,.28,.4,10.2,C)
    if kl=='doc': z=14.1; ym=(y0+y1)/2-1; L.tu((-w/2,y0-.8,z-.1),(w/2,y0-.8,z-.1),(w/2,ym,z+2.5),(-w/2,ym,z+2.5),R); L.tu((w/2,y1+.4,z),(-w/2,y1+.4,z),(-w/2,ym,z+2.5),(w/2,ym,z+2.5),R); [L.tu((s*w/2,y0,z),(s*w/2,y1,z),(s*w/2,ym,z+2.5),(s*w/2,ym,z+2.5),A) for s in(-1,1)]
    elif kl=='bang2': L.hop(0,(y0+y1)/2-.3,14.4,w,y1-y0+1.8,.42,R); L.hop(0,1.5,14.8,w*.6,5,2.2,A)
    else: L.hop(0,y0+.1,14.4,w,.35,1.1,C); L.hop(0,(y0+y1)/2,14.4,w,y1-y0,.08,R); L.hop(0,1.5,14.4,w*.6,5,2.4,A)
def biet_thu(M,k,V,don):
    """song lap (rong 9,2) hoac don lap (rong 14): ba tang, mai hai lop"""
    t1,t2,vi,ma,_,kv=KIEU[k]; vl=M.vl; A,B,C,R=vl(t1,t1),vl(t2,t2),vl('gp'+vi,MA[vi]),vl('gp'+ma,MA[ma]); L=M.p(k+('DL' if don else 'SL'))
    w=10.4 if don else 7.4; x=0 if don else .85; y0,y1=-6.6,6.4; yc=(y0+y1)/2; D=y1-y0
    L.hop(x,yc,0,w,D,3.9,B); L.hop(x,yc,3.9,w,D,3.5,A); L.hop(x,yc+.5,7.4,w-1.0,D-1.2,3.2,A)
    for s,y in((-1,y0),(1,y1)):
        cua_(L,x-w*.24,y,.4,w*.36,2.8,V['K'],s); cua_(L,x+w*.24,y,.4,w*.36,2.8,V['K'],s)
        cua_(L,x-w*.24,y,4.3,w*.36,2.4,V['K'],s); cua_(L,x+w*.24,y,4.3,w*.36,2.4,V['K'],s); yy=y0+1.1 if s<0 else y1-.1; cua_(L,x-w*.2,yy,7.9,1.7,1.9,V['K'],s); cua_(L,x+w*.2,yy,7.9,1.7,1.9,V['K'],s)
        L.hop(x,y+s*.7,3.85,w*.9,1.4,.2,V['SAN']); L.tu((x-w*.45,y+s*1.36,4.05),(x+w*.45,y+s*1.36,4.05),(x+w*.45,y+s*1.36,4.95),(x-w*.45,y+s*1.36,4.95),V['LAN'])
    for s in(-1,1): X=x+s*(w/2+.05); L.tu((X,-2,4.5),(X,0,4.5),(X,0,6.5),(X,-2,6.5),V['K'])
    # mai hat tang hai va mai chinh
    e=.75; L.tu((x-w/2-e,y0-e,7.2),(x+w/2+e,y0-e,7.2),(x+w/2-.5,y0+1.2,8.0),(x-w/2+.5,y0+1.2,8.0),R); L.tu((x+w/2+e,y1+e,7.2),(x-w/2-e,y1+e,7.2),(x-w/2+.5,y1-.1,8.0),(x+w/2-.5,y1-.1,8.0),R)
    for s in(-1,1): L.tu((x+s*(w/2+e),y0-e,7.2),(x+s*(w/2+e),y1+e,7.2),(x+s*(w/2-.5),y1-.1,8.0),(x+s*(w/2-.5),y0+1.2,8.0),R,.95)
    a,b,c,d=x-w/2-.6,x+w/2+.6,y0-.2,y1+.6; L.hop(x,(c+d)/2,10.5,b-a,d-c,.28,C); day_mai(L,a,b,c,d,10.78,2.6 if kv=='no' else 3.3,R,.8 if kv=='no' else .55)
    if don: L.hop(x-w/2-1.6,-3,0,3.2,6,3.3,B); L.hop(x-w/2-1.6,-3,3.3,3.5,6.4,.25,C)
    # rao, loi vao
    W=14 if don else 9.2; L.hop(-W*.22,-10.9,0,W*.5,.25,1.1,B); L.hop(W*.47,-10.9,0,.5,.5,1.7,C); L.tu((W*.05,-11,.06),(W*.42,-11,.06),(W*.42,-6.6,.06),(W*.05,-6.6,.06),V['SAN'])
def dua_nhe(M):
    if 'duaN' in M.phan: return
    L=M.p('duaN'); la=M.vl('laDuaN','#5f8236'); la2=M.vl('laDuaN2','#7a9a48'); th=M.vl('than','#6b5743'); L.ong([(0,0,0),(.02,0,.4),(.03,.01,.76)],[.024,.018,.013],th,3,.9)
    for k in range(9):
        a=k*2.399; ca,sa=math.cos(a),math.sin(a); r=.34; u=.10 if k%2 else .02; w=.05; P=lambda t,q,z:(.03+ca*r*t-sa*q*w,.01+sa*r*t+ca*q*w,z)
        L.tu(P(.05,-.4,.76),P(.05,.4,.76),P(.55,1,.80+u),P(.55,-1,.80+u),la if k%3 else la2); L.tu(P(.55,-1,.80+u),P(.55,1,.80+u),P(1,.2,.66+u*.6),P(1,-.2,.66+u*.6),la,.85)
def nha_vn(i,O=[None]):
    """cum nha thu i (0..5), chia theo cum k-means"""
    if O[0] is None:
        R_=lo_(); P=np.array([r[:2] for r in R_]); C=np.array([(1250,1500),(1900,1980),(2050,1250),(2500,1900),(2750,1000),(3080,1450),(3200,2250)],float)
        for _ in range(25): g=np.argmin(((P[:,None]-C[None])**2).sum(2),1); C=np.array([P[g==k].mean(0) if (g==k).any() else C[k] for k in range(len(C))])
        C=np.round(C,1); g=np.argmin(((P[:,None]-C[None])**2).sum(2),1); O[0]=(R_,g,C); print('cum',np.bincount(g))
    R_,g,C=O[0]; L_=[r for r,k in zip(R_,g) if k==i]; P=np.array([r[:2] for r in L_]); c=(P.min(0)+P.max(0))/2; M,T,S,_=mo((round(c[0]),round(c[1])),.03); V=vat(M); rng=rngs(90+i); dua_nhe(M)
    for X,Y,w,d,a,k,lh,so,ho_ in L_:
        ten=k+lh
        if ten not in M.phan: lien_ke(M,k,V) if lh=='LK' else biet_thu(M,k,V,lh=='DL')
        W,D={'LK':(5,20),'SL':(9.2,24),'DL':(14,24)}[lh]; sx=w/W; sy=min(d/D,1.25); co=(D*sy-d)/2 if lh!='LK' else 0      # giu mat truoc sat duong
        f=lambda u,v:(X+u*math.cos(a)-v*math.sin(a),Y+u*math.sin(a)+v*math.cos(a)); x,y=f(0,-(d-D*sy)/2); s=1 if so%2 or lh!='SL' else -1; M.dat(ten,x,y,0,a,(sx*s,sy,1))
        if lh!='LK' and ho_ and rng.random()<.62: x,y=f(rng.uniform(-w*.35,w*.35),d/2-rng.uniform(1.5,4)); M.dat('duaN',x,y,0,rng.uniform(0,6),rng.uniform(6,9))
        elif lh!='LK' and rng.random()<.28: x,y=f(rng.uniform(-w*.4,w*.4),(d/2-1.8)*(-1 if rng.random()<.6 else 1)); M.dat('cay' if rng.random()<.5 else 'cay2',x,y,0,rng.uniform(0,6),rng.uniform(3.5,5.5))
        elif lh=='LK' and rng.random()<.13: x,y=f(0,-d/2-2.2); M.dat('cay',x,y,0,rng.uniform(0,6),rng.uniform(4.5,6.5))
    R=np.hypot(*(P-c).T).max()+20; print('R',round(R)); return M,(c,R,C[i])
def nen_(ten,k):
    x0,y0,x1,y1=k; M=MoHinh(((x0+x1)/2,(y0+y1)/2),.25); L=M.p('nenAnh',nen=1); L.tu((x0,y0,.03),(x1,y0,.03),(x1,y1,.03),(x0,y1,.03),M.vl('nenAnh','#ffffff',10),1,[(0,1),(1,1),(1,0),(0,0)]); return M,None
def da_giac(m,nho,mem=1.2,don=.35):
    '''mat na 1 m/px -> da giac tron canh'''
    from skimage import measure
    from scipy import ndimage as nd
    a=np.pad(nd.gaussian_filter(m.astype(float),mem),2); P=None
    r=sorted((Polygon([(x-2+BX0+.5,BY1-(y-2)-.5) for y,x in c]).buffer(0) for c in measure.find_contours(a,.5) if len(c)>5),key=lambda g:-g.area); o=[]
    for g in r:
        if g.area<nho: break
        o.append(g)
    P=Polygon()
    for g in o: P=P.symmetric_difference(g)       # vong trong khoet lo
    return P.simplify(don).buffer(0)
def nen_vn():
    M,_=nen_('gp-vn',KH['vn']); M.tam=((KH['vn'][0]+KH['vn'][2])/2,(KH['vn'][1]+KH['vn'][3])/2); z=np.load(MB_+'lop-vinh-ngoc.npz'); D=da_giac(z['duong'],300); G=U([g for g in ds(da_giac(z['giua'],120,2.2,.5).buffer(2).buffer(-2.4)) if g.area>260 and g.length/2>40]); N=da_giac(z['nuoc']&z['trong'],1e9) if 0 else None; vl=M.vl
    L=M.p('duongNen',nen=1); L.phang(D,.04,vl('viaHe','#c6bfb0')); nh=D.buffer(-2.3,join_style=2); L.phang(nh.difference(G),.05,vl('nhuaD','#54575a')); L.phang(G.intersection(nh),.06,vl('coGiua','#6f8f4a',6)); print('duong',len(D.wkt)//1000); return M,None
def nha_hat():
    """Nha hat Song Xanh: ba thuy mai trang, mang kinh, theo phoi canh va hinh tren tong mat bang"""
    M,T,S,rng=mo((-1130,20),.03); rng=rngs(7); vl=M.vl; TR=vl('voTrang','#f1f3f4'); XA=vl('voXanh','#a9d0e0'); K=vl('kinhNH','#c8a56a',8); LAM=vl('lamNH','#e9dcc4'); C=np.array([-1140.,25.]); a=rad(33); u_,v_=np.array([math.cos(a),math.sin(a)]),np.array([-math.sin(a),math.cos(a)]); A_,B_=205,82
    # v>0 phia tay bac (duong, quang truong); v<0 phia ho
    vien=lambda t,k=1.:(A_*k*np.sign(math.cos(t))*abs(math.cos(t))**.5,B_*k*np.sign(math.sin(t))*abs(math.sin(t))**.45)
    G=lambda x,c,w:math.exp(-((x-c)/w)**2)
    def cao(x,y):
        s,t=x/A_,y/B_; z=24+15*G(s,-.46,.2)*(.55+.45*G(t,.35,.8))+20*G(s,.42,.2)*(.55+.45*G(t,.35,.8))+22*G(s,-.02,.3)*G(t,-.7,.6); z-=21*G(s,-.02,.2)*G(t,1.05,.75); return max(9,z-9*abs(s)**4-5*G(t,-1.1,.35))
    N,R_=128,18; pts=[[None]*N for _ in range(R_+1)]
    for i in range(R_+1):
        k=i/R_
        for j in range(N): x,y=vien(j*TAU/N,k); z=cao(x,y); pts[i][j]=(*(C+u_*x+v_*y),z)
    P=np.array(pts); 
    for j in range(N):
        s=math.cos(j*TAU/N); 
        for i in range(R_):
            q=(j+1)%N; x,y=vien((j+.5)*TAU/N,(i+.5)/R_); q_=abs(x/A_+.02); m=XA if .17+.10*(1-y/B_)*.5<q_<.40-.07*(1-y/B_) and y>-B_*.55 else TR; S.tu(P[i][j],P[i+1][j],P[i+1][q],P[i][q],m,.96 if (i+j)%2 else 1)
    mep=[vien(j*TAU/N,1.) for j in range(N+1)]; tr=[vien(j*TAU/N,.9) for j in range(N+1)]; f=lambda p,z:(*(C+u_*p[0]+v_*p[1]),z)
    for j in range(N):
        z0,z1=cao(*mep[j]),cao(*mep[j+1]); S.tu(f(mep[j],z0-6),f(mep[j+1],z1-6),f(mep[j+1],z1),f(mep[j],z0),TR); S.tu(f(tr[j],z0-7),f(tr[j+1],z1-7),f(mep[j+1],z1-6),f(mep[j],z0-6),TR,.7)
        S.tu(f(tr[j],0),f(tr[j+1],0),f(tr[j+1],z1-5),f(tr[j],z0-5),K); 
        for e in(0,.5): p=np.array(tr[j])*(1-e)+np.array(tr[j+1])*e; z=z0*(1-e)+z1*e; S.hop(*f(p*1.012,0),.5,.9,z-6,LAM,a)
    # rang thong tang giua mat tien
    for j in range(-15,16): x=-.02*A_+j*3.6; y=B_*.80; z=cao(x,y+B_*.12)-6; S.hop(*f((x,y),0),.6,1.6,max(8,z),LAM,a)
    qt=Polygon([(-1480,-190),(-1380,-20),(-1250,110),(-1100,195),(-900,235),(-800,215),(-800,120),(-860,10),(-960,-90),(-1130,-190),(-1330,-280),(-1490,-300)]).buffer(-8); E=Polygon([f(vien(j*TAU/N,1.03),0)[:2] for j in range(N)])
    S.phang(qt.difference(E),.12,vl('quangTruong','#ddd5c6',4)); 
    for V_ in([(-1440,-160),(-1390,-60),(-1325,-110),(-1375,-170)],[(-1000,195),(-880,215),(-900,130),(-960,100)],[(-1420,-215),(-1330,-190),(-1300,-215),(-1390,-250)],[(-1360,30),(-1270,110),(-1235,95),(-1330,0)]): g=orient(Polygon(V_).buffer(9).buffer(-4)).difference(E.buffer(4)); S.phang(g,.3,T['CO']); rai_cay(M,g,42,rng,(5,9),.2)
    dua_nhe(M); rai_cay(M,qt.difference(E.buffer(6)),130,rng,(7,10),.1,ten=('duaN',)); bong_ng(M,qt.difference(E.buffer(3)),160,rng); return M,None
def bo_vuong(x,y,w,d,g,r=3): return orient(cn_(x,y,w-2*r,d-2*r,g).buffer(r,3))
def thap108():
    """Mui Danh Vong: thap 108 tang (khoi minh hoa theo phoi canh), cum can ho bao quanh, ben du thuyen"""
    M,T,S,rng=mo((4760,-1560),.04); rng=rngs(8); vl=M.vl; K=vl('kinh108','#5d7f86',8); TR=vl('trang108','#eef0ee'); X,Y,g=4650,-1440,57; w=4.6
    L=M.p('o108'); L.tu((-w/2,0,0),(w/2,0,0),(w/2,0,5.2),(-w/2,0,5.2),K); L.hop(0,-.25,4.3,w,.6,.9,TR); L=M.p('oCH'); KC=vl('kinhCH','#7d8b90',8); L.tu((-2.1,0,0),(2.1,0,0),(2.1,0,6.8),(-2.1,0,6.8),KC); [L.hop(0,-.55,z,4.2,1.1,1.1,TR) for z in(0,3.4)]
    S.khoi(bo_vuong(X,Y,96,84,g),0,22,K,TR); S.vach(bo_vuong(X,Y,97.4,85.4,g),19,23.5,TR)
    for z0,n,a in((22,40,60),(230,32,53),(396.4,29,46)):      # ba bac, phoi canh: moc bac o khoang 36% va 62% chieu cao
        P=bo_vuong(X,Y,a,a,g,2.4); thap(M,P,z0,n,5.2,lambda i,k,nk,f,nn,q:'o108',w,TR); S.vach(P.buffer(.7,join_style=2),z0+n*5.2-3,z0+n*5.2+3.6,TR); S.phang(P,z0+n*5.2+.1,TR); [S.hop(X+u*math.cos(rad(g))-v*math.sin(rad(g)),Y+u*math.sin(rad(g))+v*math.cos(rad(g)),z0,2.4,2.4,n*5.2,TR,rad(g)) for u in(-a/2,a/2) for v in(-a/2,a/2)]
    z=396.4+29*5.2; S.khoi(bo_vuong(X,Y,18,18,g,1),z,z+16,TR,TR); S.ong([(X,Y,z+14),(X,Y,598)],[1.6,.35],TR,6)
    for x,y,n,q in((4545,-1395,18,72),(4530,-1455,18,76),(4545,-1512,18,80),(4585,-1562,18,30),(4650,-1575,18,8),(4760,-1555,21,30)):
        P=orient(cn_(x,y,30,.1,q).buffer(11,6)); P=orient(P.simplify(.4)); thap(M,P,9,n,6.8,lambda i,k,nk,f,nn,e:'oCH',4.2,TR); S.khoi(P.buffer(2),0,9,K,TR); S.vach(P.buffer(.8),9+n*6.8,12.5+n*6.8,TR); S.khoi(orient(cn_(x,y,20,9,q)),9+n*6.8,14+n*6.8,TR,TR)
    # ben du thuyen: cau tau va cac nhanh noi
    a,b=np.array([4900.,-1560.]),np.array([5160.,-1905.]); d=(b-a)/np.hypot(*(b-a)); p=np.array([-d[1],d[0]]); gc=math.atan2(d[1],d[0]); GO=vl('goBen','#b49a78',7)
    S.khoi(orient(Polygon([a-p*42,a+p*62,b+p*24,b-p*24])),0,3.2,T['BT'],T['LAT']); S.phang(orient(Polygon([a+d*40-p*8,a+d*40+p*8,b-d*20+p*8,b-d*20-p*8])),3.3,T['CO']); hang_cay(M,LineString([a+d*40,b-d*20]),16,rng,(6,8),3.2)
    nh=orient(Polygon([a+d*20-p*30,a+d*20+p*34,a+d*110+p*22,a+d*110-p*18])); S.khoi(nh,3.2,13,vl('kinhBen','#8fb0bb',8),TR); S.vach(nh.buffer(3),12,14.5,TR); S.phang(nh.buffer(3),14.5,TR)
    for k in range(6):
        for s in(-1,1):
            c=a+d*(175+k*44); e0,e1=c+p*s*24,c+p*s*92; m=(e0+e1)/2; S.hop(*m,.2,68,3.2,1.1,GO,gc+math.pi/2)
            for j in range(4):
                for o in(-1,1):
                    if rng.random()<.72: q=e0+(e1-e0)*(.2+j*.24)+d*o*10; thuyen(M,q[0],q[1],gc+(0 if o>0 else math.pi),rng.uniform(13,22))
    q=b+p*70; thuyen(M,q[0]+30,q[1]+40,gc,64); dua_nhe(M); vm=Polygon([(4420,-1290),(4520,-1600),(4860,-1610),(4900,-1480),(4760,-1290),(4640,-1200)]).buffer(-12); rai_cay(M,vm,170,rng,(5,9),.1,ten=('cay','duaN','cay2'),tranh=U([bo_vuong(X,Y,110,98,g)]+[Point(*t).buffer(30) for t in((4545,-1395),(4530,-1455),(4545,-1512),(4585,-1562),(4650,-1575),(4760,-1555))]))
    return M,None
def cau():
    """cac cau qua ho va cua phai, cay va dua ven ho Vinh Ngoc"""
    from PIL import Image
    M,T,S,rng=mo((700,-200),.12); rng=rngs(9); TR=T['TRANG']
    f=lambda x,y:None
    z=np.load(MB_+'dinh-vi.npz')['S9']; p9=lambda x,y:(z[0]*x+z[1]*y+z[2],z[1]*x-z[0]*y+z[3])
    for (a,b,w,h) in(((1262,446),(1356,533),50,11),((685,738),(709,816),30,8),((1525,489),(1513,516),44,9),((739,908),(757,908),36,8),((1312,703),(1340,690),36,8),((948,800),(950,820),20,6),((1118,715),(1127,740),20,6)):
        A,B=np.array(p9(*a)),np.array(p9(*b)); n=max(8,int(np.hypot(*(B-A))/18)); t=np.linspace(0,1,n); Q=np.c_[A+(B-A)*t[:,None],h*np.clip(np.sin(t*math.pi)*1.6,0,1)+.6]; dam(S,Q,-w/2,w/2,1.6,M.vl('nhuaCau','#85878a'),TR); [lan_can(S,Q,o,T['LAN']) for o in(-w/2,w/2)]; [S.hop(q[0],q[1],-1,2.2,w*.8,q[2],T['BT'],math.atan2(B[1]-A[1],B[0]-A[0])) for q in Q[2:-2:2]]
        dam(S,np.c_[Q[:,:2],Q[:,2]+.06],-1.5,1.5,.05,T['CO'],T['CO'])
    return M,None
def gon(M):
    '''bo vat lieu khong dung, giu bang duoi 64'''
    for t in [t for t,(L,_) in M.phan.items() if L.n and not M.th[t] and max(np.abs(q).max() for q in L.p if q.size)<30]: del M.phan[t],M.th[t]
    d=sorted({int(x) for L,_ in M.phan.values() for a in L.m for x in np.unique(a)}); g={a:i for i,a in enumerate(d)}; f=np.vectorize(g.get)
    for L,_ in M.phan.values(): L.m=[f(a) for a in L.m]
    M.vl.ds=[M.vl.ds[a] for a in d]; assert len(d)<=63,len(d); print('vat lieu',len(d))
KH=json.load(open(MB_+'khung.json'))
CUMG=dict(nen=(lambda:nen_('gp-nen',KH['nen']),'gp-nen'),vn=(nen_vn,'gp-vn'),hat=(nha_hat,'gp-hat'),t108=(thap108,'gp-108'),cau=(cau,'gp-cau'),**{f'n{i}':((lambda i:lambda:nha_vn(i))(i),f'gp-n{i}') for i in range(7)})
if __name__=='__main__':
    ra=sys.argv[2] if len(sys.argv)>2 else '../../assets/tools/shared/mo-hinh'; tt=json.load(open(MB_+'cum.json')) if os.path.exists(MB_+'cum.json') else {}
    for k in(CUMG if sys.argv[1]=='het' else sys.argv[1].split(',')):
        M,q=CUMG[k][0](); t=CUMG[k][1]; gon(M); M.xuat(f'{ra}/{t}.bin',f'{t}.webp' if k in('nen','vn') else None)
        if q: tt[t]=[round(float(M.tam[0]),1),round(float(M.tam[1]),1),round(float(q[1])),float(q[2][0]),float(q[2][1])]; json.dump(tt,open(MB_+'cum.json','w'))
