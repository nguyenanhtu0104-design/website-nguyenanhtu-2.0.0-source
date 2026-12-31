"""Vinhomes Green Paradise, dot 2 (31/12/2026): Vinh Tien (nha co ma), VinWonders, hai san golf, khach san, Vinmec,
nha minh hoa o Dao Mat Troi, Mui Danh Vong va dai bien. Lop va moc doc tu tong mat bang A0, xem scripts/mat-bang/green-paradise/buoc.
Duoc green_paradise.py goi."""
import green_paradise as G1
from green_paradise import *
MOC=json.load(open(MB_+'moc-a0.json'))
LOP={}
def lop(t):
    if t not in LOP:
        z=np.load(MB_+f'lop-{t}.npz'); h,w=z['hinh']; LOP[t]={k:np.unpackbits(z[k])[:h*w].reshape(h,w)>0 for k in('duong','giua','cay','co') if k in z}; LOP[t]['khung']=z['khung']
        for k in('nuoc','lop'):
            if k in z: LOP[t][k]=z[k] if k=='lop' else np.unpackbits(z[k])[:h*w].reshape(h,w)>0
    return LOP[t]
def da_giac2(m,K,nho,mem=1.2,don=.35):
    from skimage import measure
    from scipy import ndimage as nd
    x0,y0,x1,y1,s=K; a=np.pad(nd.gaussian_filter(m.astype(float),mem/s),2); r=sorted((Polygon([(x0+(x-1.5)*s,y1-(y-1.5)*s) for y,x in c]).buffer(0) for c in measure.find_contours(a,.5) if len(c)>5),key=lambda g:-g.area); P=Polygon()
    for g in r:
        if g.area<nho: break
        P=P.symmetric_difference(g)
    return P.simplify(don).buffer(0)
def nen2(t):
    """anh nen mot o va duong net"""
    z=lop(t); K=[float(v) for v in z['khung']]; M,_=nen_('gp-'+t,K[:4]); M.tam=((K[0]+K[2])/2,(K[1]+K[3])/2); vl=M.vl; don=.35 if K[4]<1.05 else .5 if K[4]<1.5 else 1.1
    D=da_giac2(z['duong'],K,260,1.2,don); G=U([g for g in ds(da_giac2(z['giua'],K,150,2.2,.6).buffer(2).buffer(-2.4)) if g.area>300 and g.length/2>50]); nh=D.buffer(-2.2,join_style=2)
    L=M.p('duongNen',nen=1); L.phang(D,.04,vl('viaHe','#c6bfb0')); L.phang(nh.difference(G),.05,vl('nhuaD','#54575a')); L.phang(G.intersection(nh),.06,vl('coGiua','#6f8f4a',6)); return M,None
# ------------------------------------------------ nha Vinh Tien, 4 kieu theo phoi canh mau
SL_='#5c6470'
KT={'LK-CH01':('#e9d9bb','#d8c49f','man'),'LK-CH01b':('#e9d9bb','#d8c49f','man'),'LK-CH06':('#e6dad6','#d3c5c0','man'),'LK-CH06b':('#e6dad6','#d3c5c0','man'),'LK-CH08':('#efeae2','#c9b6a0','man'),
 'LK-CH02':('#dccab0','#c2ab8b','bang'),'LK-CH03':('#e6dfd0','#cfc2ab','bang'),'LK-CH04':('#ecd3a4','#f1e6d0','bang'),'LK-CH07':('#e6d9d6','#d2c2be','vom'),'LK-CH22':('#e8e0d2','#d2c6b2','vom'),'LK-CH27':('#d6cfbf','#bfb7a6','bang'),'LK-CH31':('#c9c4bd','#a63b30','nhat'),
 'BT-CH01':('#e3d2b2','#c9b48f','man'),'BT-CH08':('#ece7de','#c4b09a','man'),'BT-CH02':('#dacbb4','#bfab90','bang'),'BT-CH03':('#e4d3b6','#cbb795','bang'),'BT-CH22':('#e9e0d6','#d0c4b6','vom'),'BT-CH27':('#d8d2c5','#b9b3a5','bang')}
def cua2(L,x,y,z,w,h,V,s=-1,vien=None):
    cua_(L,x,y,z,w,h,V['K'],s)
    if vien is not None: L.hop(x,y+s*.06,z+h,w+.3,.16,.22,vien)
def vom_(L,x,y,z,w,h,mat,s=-1,n=5):
    """o kinh dau vom"""
    y+=s*.06; r=w/2; P=[(x-r,y,z),(x+r,y,z)]+[(x+r*math.cos(t),y,z+h-r+r*math.sin(t)) for t in np.linspace(0,math.pi,n+1)]; o=L.dinh(P if s<0 else P[::-1],mat); L.i+=[v for i in range(1,len(P)-1) for v in(o,o+i,o+i+1)]
def lk2(M,ma,V):
    t1,t2,k=KT[ma]; vl=M.vl; A,B=vl(t1,t1),vl(t2,t2); C=V['VI']; R=V['DA']; L=M.p('VT-'+ma); w=5.; y0,y1=-7.6,7.0; yc,d=(y0+y1)/2,y1-y0
    L.hop(0,yc,0,w,d,4.1,B); 
    if ma in('LK-CH06','LK-CH06b','LK-CH07'): vom_(L,0,y0,.2,3.7,3.6,V['KS'])
    else: cua_(L,0,y0,.25,4.1,3.1,V['KS'])
    L.hop(0,y0-.3,3.85,w,.7,.32,C); H=10.9 if k=='man' else 14.2
    L.hop(0,yc,4.1,w,d,H-4.1,A)
    for f in range(2 if k=='man' else 3):
        z=4.4+3.3*f
        if k=='vom' and f<2: 
            if f==0: vom_(L,0,y0,4.6,3.2,6.2,V['K'])
        else: [cua2(L,x,y0,z+.2,1.15,2.3,V,-1,C) for x in(-1.15,1.15)]
        if k!='vom' or f==2: L.hop(0,y0-.35,z-.05,3.6,.7,.14,V['SAN']); L.tu((-1.8,y0-.69,z+.1),(1.8,y0-.69,z+.1),(1.8,y0-.69,z+.9),(-1.8,y0-.69,z+.9),V['LAN'])
        cua_(L,0,y1,z+.5,2.4,1.8,V['K'],1)
    L.hop(0,y0-.12,H,w,.5,.4,C); L.hop(0,y1+.1,H,w,.4,.3,C)
    if k=='man':
        z=H+.3; a,b=1.0,3.1; L.tu((-w/2,y0,z),(w/2,y0,z),(w/2,y0+a,z+b),(-w/2,y0+a,z+b),R); L.tu((w/2,y1,z),(-w/2,y1,z),(-w/2,y1-a,z+b),(w/2,y1-a,z+b),R); L.tu((-w/2,y0+a,z+b),(w/2,y0+a,z+b),(w/2,y1-a,z+b),(-w/2,y1-a,z+b),V['SM'])
        for s in(-1,1): q=[(s*w/2,y0,z),(s*w/2,y1,z),(s*w/2,y1-a,z+b),(s*w/2,y0+a,z+b)]; L.tu(*(q if s>0 else q[::-1]),A)
        for x in(-1.2,1.2): L.hop(x,y0+.75,z+.1,1.25,1.3,2.15,C); vom_(L,x,y0+.1,z+.3,.85,1.7,V['K'],-1,4)
        L.hop(0,yc+1,z+b,w*.5,3,1.5,A)
    elif k=='nhat':
        z=14.3; ym=yc; q=1.0; L.tu((-w/2,y0-q,z),(w/2,y0-q,z),(w/2,ym,z+3),(-w/2,ym,z+3),R); L.tu((w/2,y1+q,z),(-w/2,y1+q,z),(-w/2,ym,z+3),(w/2,ym,z+3),R); [L.tu(*[(s*w/2,y0,z),(s*w/2,y1,z),(s*w/2,ym,z+3),(s*w/2,ym,z+3)],A) for s in(-1,1)]; L.hop(0,y0-.5,7.4,w,1.2,.2,R); [L.hop(s*2.3,y0-.2,4.1,.22,.22,10,B) for s in(-1,1)]
    else: L.hop(0,y0+.15,14.5,w,.3,.9,A); L.hop(0,yc,14.4,w,d,.08,V['SM']); L.hop(0,2.2,14.4,w*.62,5,2.5,A); L.hop(0,2.2,16.9,w*.66,5.3,.2,C)
def bt2(M,ma,V,don):
    t1,t2,k=KT[ma]; vl=M.vl; A,B=vl(t1,t1),vl(t2,t2); C=V['VI']; R=V['DA']; L=M.p('VT-'+ma+('D' if don else 'S')); w=10.6 if don else 7.6; x=0 if don else .5; y0,y1=-6.8,6.6; yc,d=(y0+y1)/2,y1-y0; H=10.6
    L.hop(x,yc,0,w,d,3.8,B); L.hop(x,yc,3.8,w,d,H-3.8 if k!='man' else 3.6,A); L.hop(x,yc,3.7,w+.3,d+.3,.25,C); u=w*.29
    for s,y in((-1,y0),(1,y1)):
        for f in range(3 if k!='man' else 2):
            z=.4+3.6*f
            if k=='vom' and f==1: vom_(L,x,y,z+.1,w*.42,5.6,V['K'],s); [cua_(L,x+q*w*.38,y,z+.3,.9,2.3,V['K'],s) for q in(-1,1)]; continue
            if k=='vom' and f==2: [cua_(L,x+q*w*.38,y,z+.3,.9,2.2,V['K'],s) for q in(-1,1)]; continue
            for q in(-1,0,1): (vom_(L,x+q*u,y,z,1.35,2.8,V['K'],s,4) if f==0 and k=='man' else cua2(L,x+q*u,y,z+.15,1.3,2.35,V,s,C if f else None))
        L.hop(x,y+s*.55,3.75,w*.5,1.1,.2,V['SAN']); L.tu((x-w*.25,y+s*1.08,3.95),(x+w*.25,y+s*1.08,3.95),(x+w*.25,y+s*1.08,4.85),(x-w*.25,y+s*1.08,4.85),V['LAN'])
    for s in(-1,1): X=x+s*(w/2+.05); [L.tu(*([(X,a,z),(X,a+1.3,z),(X,a+1.3,z+2),(X,a,z+2)][::s]),V['K']) for a in(-3.6,2.2) for z in(.9,4.5)]
    if k=='man':
        z=7.4; a,b,c,e=x-w/2,x+w/2,y0,y1; L.hop(x,yc,z,w+.6,d+.6,.35,C); z+=.35; q,h=1.0,2.9; P=lambda o,z:[(a+o,c+o,z),(b-o,c+o,z),(b-o,e-o,z),(a+o,e-o,z)]; p,r=P(0,z),P(q,z+h); [L.tu(p[i],p[(i+1)%4],r[(i+1)%4],r[i],R) for i in range(4)]; L.tu(*r,V['SM'])
        for s,y in((-1,y0),(1,y1)): [(L.hop(x+o*w*.27,y-s*.6,z+.1,1.35,1.2,2.0,C),vom_(L,x+o*w*.27,y,z+.25,.95,1.65,V['K'],s,4)) for o in(-1,1)]
    else: L.hop(x,yc,H,w+.7,d+.7,.35,C); L.hop(x,yc,H+.35,w,d,.7,A); L.hop(x,yc,H+1.05,w-.4,d-.4,.05,V['SM']); L.hop(x,yc+1,H+1,w*.45,4.5,1.7,A)
    W=14 if don else 8.5; L.hop(-W*.2,-11.4,0,W*.55,.25,1.2,B); L.hop(W*.47,-11.4,0,.45,.45,1.8,C); L.tu((W*.1,-11.5,.06),(W*.42,-11.5,.06),(W*.42,-6.8,.06),(W*.1,-6.8,.06),V['SAN'])
def vat2(M): V=vat(M); vl=M.vl; V.update(VI=vl('gpVi2','#f3eee2'),DA=vl('gpDa',SL_),SM=vl('gpSM','#b9b4a8')); return V
def lo2():
    H=json.load(open(SB_+'mat-bang.json'))['haven-bay']['hop']; z=lop('vt'); dg,nc=z['duong'],z['nuoc']; x0,y0,x1,y1,s=z['khung']; r=[]
    do=lambda m,x,y:(lambda i,j:m[max(0,i-1):i+2,max(0,j-1):j+2].mean() if 0<=i<m.shape[0] and 0<=j<m.shape[1] else 0)(int((y1-y)/s),int((x-x0)/s))
    for h in H:
        X,Y,w,d,a=h[0],540-h[1],h[2],h[3],rad(h[4]); lh=h[10]
        if w>d and lh!='DL': w,d,a=d,w,a+math.pi/2
        def diem(g): c=(math.sin(g),-math.cos(g)); D=d/2 if abs(math.cos(g-a))>.7 else w/2; return sum(do(dg,X+c[0]*(D+e),Y+c[1]*(D+e))-1.5*do(nc,X+c[0]*(D+e),Y+c[1]*(D+e)) for e in(2,4,6))
        hg=[a,a+math.pi]+([a+math.pi/2,a-math.pi/2] if lh=='DL' else []); g=max(hg,key=diem)
        if lh=='DL' and abs(math.cos(g-a))<.7: w,d=d,w
        a=g; ho_=max(do(nc,X-math.sin(a)*(d/2+e),Y+math.cos(a)*(d/2+e)) for e in(3,6,9))>.3; m=h[9][3:]; so=int(''.join(c for c in h[8].split('-')[-1] if c.isdigit()) or 0)
        r.append((X,Y,w,d,a,m if m in KT else ('LK-CH01' if lh=='LK' else 'BT-CH01'),lh,so,ho_))
    return r
def cum_(P,C):
    for _ in range(25): g=np.argmin(((P[:,None]-C[None])**2).sum(2),1); C=np.array([P[g==k].mean(0) if (g==k).any() else C[k] for k in range(len(C))])
    C=np.round(C,1); return np.argmin(((P[:,None]-C[None])**2).sum(2),1),C
def nha_vt(i,O=[None]):
    if O[0] is None:
        R_=lo2(); P=np.array([r[:2] for r in R_]); g,C=cum_(P,np.array([(-4500,-300),(-3900,-300),(-4400,-800),(-3800,-800),(-3100,-850),(-2500,-650)],float)); O[0]=(R_,g,C); print('cum VT',np.bincount(g),C.tolist())
    R_,g,C=O[0]; L_=[r for r,k in zip(R_,g) if k==i]; P=np.array([r[:2] for r in L_]); c=(P.min(0)+P.max(0))/2; M,T,S,_=mo((round(c[0]),round(c[1])),.03); V=vat2(M); rng=rngs(190+i); dua_nhe(M)
    for X,Y,w,d,a,k,lh,so,ho_ in L_:
        don=lh=='DL'; ten='VT-'+k+('' if lh=='LK' else 'D' if don else 'S')
        if ten not in M.phan: lk2(M,k,V) if lh=='LK' else bt2(M,k,V,don)
        W,D={'LK':(5,15.6),'SL':(8.5,24),'DL':(14,24)}[lh]; sx=min(w/W,1.7); sy=min(d/D,1.2); f=lambda u,v:(X+u*math.cos(a)-v*math.sin(a),Y+u*math.sin(a)+v*math.cos(a)); x,y=f(0,-(d-D*sy)/2 if lh!='LK' else 0); M.dat(ten,x,y,0,a,(sx*(-1 if lh=='SL' and so//2%2 else 1),sy,1))
        if lh!='LK' and ho_ and rng.random()<.6: x,y=f(rng.uniform(-w*.35,w*.35),d/2-rng.uniform(1.5,4)); M.dat('duaN',x,y,0,rng.uniform(0,6),rng.uniform(6,9))
        elif lh!='LK' and rng.random()<.3: x,y=f(rng.uniform(-w*.4,w*.4),(d/2-1.8)*(-1 if rng.random()<.6 else 1)); M.dat('cay' if rng.random()<.5 else 'cay2',x,y,0,rng.uniform(0,6),rng.uniform(3.5,5.5))
        elif lh=='LK' and rng.random()<.14: x,y=f(0,-d/2-2.4); M.dat('cay',x,y,0,rng.uniform(0,6),rng.uniform(4.5,6.5))
    R=np.hypot(*(P-c).T).max()+20; cong_vien(M,'vt',c,R,rng,.6); print('R',round(R)); return M,(c,R,C[i])
def cong_vien(M,t,c,R,rng,k=1.,lp='co',ten=('cay','cay2'),mat_do=110):
    """rai cay tren lop co/cay cua o nen, trong ban kinh R quanh c"""
    z=lop(t); x0,y0,x1,y1,s=z['khung']; m=z[lp]; n=int(math.pi*R*R/mat_do*k); u=rng.uniform(-R,R,(n*2,2)); u=u[np.hypot(*u.T)<R][:n]+c; i=((y1-u[:,1])/s).astype(int); j=((u[:,0]-x0)/s).astype(int); ok=(i>=0)&(i<m.shape[0])&(j>=0)&(j<m.shape[1]); u,i,j=u[ok],i[ok],j[ok]; u=u[m[i,j]]
    for x,y in u: M.dat(ten[int(rng.integers(len(ten)))],x,y,0,rng.uniform(0,6),rng.uniform(5,9))
    return len(u)
# ------------------------------------------------ nha minh hoa
def minh_hoa(i,O=[None]):
    """khoi don gian dat theo day lo tren tong mat bang; khong phai mau nha cong bo"""
    if O[0] is None:
        R_=json.load(open(MB_+'nha-minh-hoa.json')); P=np.array([r[:2] for r in R_]); g,C=cum_(P,np.array([(-6700,-800),(-6100,-1500),(-5000,-600),(-4900,-1900),(-3700,-1900),(-2700,-2200),(-2300,-1500),(-1400,-1950),(-1100,-1300),(-100,-900),(300,-1400),(900,-700),(1700,100),(1800,-700),(2500,-300),(3800,-500),(0,600),(-4300,-2300)],float)); O[0]=(R_,g,C); print('cum MH',np.bincount(g),C.tolist())
    R_,g,C=O[0]; L_=[r for r,k in zip(R_,g) if k==i]; P=np.array([r[:2] for r in L_]); c=(P.min(0)+P.max(0))/2; M,T,S,_=mo((round(c[0]),round(c[1])),.04); vl=M.vl; rng=rngs(290+i); K=vl('kinhMH','#5b6a72',8); KS=vl('kinhMS','#b89a6c',8); W_=[vl(f'tuongMH{j}',m) for j,m in enumerate(('#ebe4d6','#e2d8c6','#ded9d0'))]; VI=vl('viMH','#f6f2ea'); MD=vl('maiMH1','#a4684c'); MX=vl('maiMH2','#747c86'); SM=vl('sanMH','#b8b3a7'); LX=vl('laMH','#7f9a55')
    def lk(n,A,ten):
        L=M.p(ten); w=5*n; y0,y1=-6.7,6.2; L.hop(0,(y0+y1)/2,0,w,y1-y0,13.6,A); L.hop(0,y0-.2,3.9,w,.6,.3,VI); L.hop(0,(y0+y1)/2,13.6,w,y1-y0+.6,.35,VI); L.hop(0,1,13.9,w*.9,5,2.1,SM); L.tu((-w/2+.3,y0-.05,.3),(w/2-.3,y0-.05,.3),(w/2-.3,y0-.05,3.4),(-w/2+.3,y0-.05,3.4),KS)
        for f in range(3): z=4.6+3.1*f; [cua_(L,-w/2+2.5+5*j,y0,z,3.3,2.1,K) for j in range(n)]; L.tu((w/2-.5,y1+.05,z),(-w/2+.5,y1+.05,z),(-w/2+.5,y1+.05,z+1.6),(w/2-.5,y1+.05,z+1.6),K)
    def bt(n,A,R,ten):
        L=M.p(ten); w=9.3*n; ww=w-2.2; L.hop(0,0,0,ww,10.6,7.2,A); L.hop(0,.4,7.2,ww-1,9.4,3.0,A); L.hop(0,0,7.1,ww+.9,11.5,.3,VI); day_mai(L,-ww/2-.1,ww/2+.1,-4.9,5.7,10.2,2.4,R,.8)
        for s,y in((-1,-5.3),(1,5.3)):
            for j in range(2*n): x=-ww/2+(j+.5)*ww/(2*n); [cua_(L,x,y,z,2.2,2.2,K,s) for z in(.5,4.1)]
    def km(n,A,ten):
        L=M.p(ten); w=11*n; ww=w-1.2; y0,y1=-7.6,7.4; L.hop(0,-.1,0,ww,15,18.4,A); L.hop(0,y0-.5,4.3,ww,1.4,.35,VI); L.hop(0,-.1,18.4,ww+.5,15.5,.4,VI); L.hop(0,1,18.7,ww*.5,6,2.4,SM); cua_(L,0,y0,.4,ww-1,3.6,KS)
        for f in range(4):
            z=5.1+3.35*f; [L.tu(*q,K) for q in([(-ww/2+.6,y0-.05,z),(ww/2-.6,y0-.05,z),(ww/2-.6,y0-.05,z+2.3),(-ww/2+.6,y0-.05,z+2.3)],[(ww/2-.6,y1+.05,z),(-ww/2+.6,y1+.05,z),(-ww/2+.6,y1+.05,z+2.3),(ww/2-.6,y1+.05,z+2.3)])]; L.hop(0,y0-.45,z-.35,ww-.4,.9,.16,VI)
        for j in range(n): L.hop(-ww/2+ww*(j+.5)/n,y0-.35,4.7,1.5,.5,13.4,LX)
    f_=dict(LK=lambda n,k,t:lk(n,W_[k],t),BT=lambda n,k,t:bt(n,W_[k],MD if k!=1 else MX,t),KM=lambda n,k,t:km(n,W_[k],t)); dv=dict(LK=5,BT=9.3,KM=11)
    for X,Y,w,d,a,t in L_:
        n=round(w/dv[t]); k=(int(X//160)+int(Y//140))%3; ten=f'mh{t}{n}{k}'
        if ten not in M.phan: f_[t](n,k,ten)
        M.dat(ten,X,Y,0,rad(a),1)
    R=np.hypot(*(P-c).T).max()+25
    for t in('vw','vt','tt','dao','mui'):
        K_=lop(t)['khung']
        if K_[0]<c[0]<K_[2] and K_[1]<c[1]<K_[3]: print('cay',cong_vien(M,t,c,min(R,900),rng,.9,mat_do=130)); break
    print('R',round(R)); return M,(c,R,C[i])
# ------------------------------------------------ san golf
def san_golf():
    M,T,S,rng=mo((-2720,180),.05); rng=rngs(21); vl=M.vl; z=lop('vt'); x0,y0,x1,y1,s=z['khung']; gx=(MOC['golf']); P=orient(Polygon(gx)); c=np.array([-2720,180]); n=cay_golf(M,z,P,rng); print('cay golf',n)
    # nha cau lac bo: mai lon hai canh, theo hinh tren mat bang
    a,b=np.array(MOC['clb'][0]),np.array(MOC['clb'][1]); g=rad(17); f=lambda u,v:(a[0]+u*math.cos(g)-v*math.sin(g),a[1]+8+u*math.sin(g)+v*math.cos(g)); K=vl('kinhCLB','#5f7378',8); TR=vl('trangCLB','#f1ede4'); MA_=vl('maiCLB','#6b5f55'); GO=vl('goCLB','#9a744f',7)
    for u,v,w,d,h in((0,0,46,22,8.5),(-36,-4,34,17,6.5),(36,-4,34,17,6.5)):
        S.khoi(orient(cn_(*f(u,v),w,d,17)),0,h,K,TR); x,y=f(u,v); L=S; e=3.4; q=[f(u+i*(w/2+e),v+j*(d/2+e)) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; r=[f(u+i*(w/2-d*.32),v) for i in(-1,1)]; z0,z1=h,h+5.2
        L.tu((*q[0],z0),(*q[1],z0),(*r[1],z1),(*r[0],z1),MA_); L.tu((*q[2],z0),(*q[3],z0),(*r[0],z1),(*r[1],z1),MA_); L.tu((*q[1],z0),(*q[2],z0),(*r[1],z1),(*r[1],z1),MA_,.92); L.tu((*q[3],z0),(*q[0],z0),(*r[0],z1),(*r[0],z1),MA_,.92); [S.hop(*f(u+t,v-d/2-2.6),0,.5,.5,h,GO,g) for t in np.arange(-w/2,w/2+1,5.6)]
    bai=orient(cn_(*f(4,74),110,58,17)); S.phang(bai,.1,vl('nhuaB','#6b6e70')); [M.dat('xe',*f(4-48+i*3.2,74-22+j*17),.1,g+math.pi/2,1) for i in range(31) for j in range(3) if rng.random()<.6]
    # co lo golf
    L=M.p('coGolf'); L.hop(0,0,0,.12,.12,3.2,TR); L.tu((0,0,2.3),(1.1,0,2.5),(1.1,0,3.0),(0,0,3.2),vl('coDo','#c8322b')); L.tu((0,0,3.2),(1.1,0,3.0),(1.1,0,2.5),(0,0,2.3),vl('coDo'))
    for x,y in MOC['co']: M.dat('coGolf',x,y,0,rng.uniform(0,6),1.6)
    return M,None
def cay_golf(M,z,P,rng):
    m=z['cay']; x0,y0,x1,y1,s=z['khung']; i,j=np.nonzero(m); k=rng.permutation(len(i))[:int(len(i)*s*s/46)]; n=0; from shapely import contains_xy
    X=x0+(j[k]+.5)*s; Y=y1-(i[k]+.5)*s; ok=contains_xy(P,X,Y)
    for x,y in zip(X[ok],Y[ok]): M.dat(('cay','cay2')[n%2],x+rng.uniform(-1,1),y+rng.uniform(-1,1),0,rng.uniform(0,6),rng.uniform(6,11)); n+=1
    return n
# ------------------------------------------------ VinWonders
def tru_nhon(S,x,y,z,r,h,hm,tuong,mai,n=10):
    P=Point(x,y).buffer(r,n//4+1); S.vach(P,z,z+h,tuong); S.vach(P.buffer(.5),z+h-1.2,z+h,mai); C=np.array(P.buffer(.7).exterior.coords); m=len(C); S.luoi([np.c_[C,np.full(m,z+h)],np.c_[(C-[x,y])*.32+[x,y],np.full(m,z+h+hm*.45)],np.c_[(C-[x,y])*.02+[x,y],np.full(m,z+h+hm)]],mai)
def dem_nhieu(x,y): return .5*math.sin(x*.043+1)*math.cos(y*.051)+.3*math.sin(x*.11+y*.07)+.2*math.cos(x*.19-y*.23)
def vinwonders():
    V=MOC['vw']; M,T,S,rng=mo((-6060,-830),.04); rng=rngs(22); vl=M.vl; z=lop('vw'); K=[float(q) for q in z['khung']]; L_=z['lop']; Wt=vl('tuongSB','#e4ddcd'); MS=vl('maiSB','#c9c4b8'); K8=vl('kinhVW','#6b7f88',8); DO=vl('gachVW','#b5563f'); KEM=vl('kemVW','#f0e2c4'); TIM=vl('maiTim','#7a5c9c'); XN=vl('maiNgoc','#2f8f8a'); HO=vl('tuongHong','#e6c3ae'); VA=vl('vangVW','#d6a637'); TH=vl('thepVW','#d9dcde'); DA=[vl(f'da{i}',c) for i,c in enumerate(('#57534e','#6d6861','#4a4743'))]; XA=vl('coNui','#5c7a3e',6)
    ks=lambda m,a:[orient(g) for g in ds(da_giac2(m,K,a,2.4,1.6).buffer(-.5)) if g.area>a]
    for g in ks(L_==35,420): h=float(9+min(9,g.area/900)); S.khoi(g,0,h,Wt,MS); S.vach(g.buffer(.25),h-.9,h+.7,KEM); q=g.buffer(-g.area**.5*.16); [S.khoi(orient(p),h,h+2.2,MS,MS) for p in ds(q) if p.area>150]
    for g in ks(L_==38,200): S.khoi(g,0,8.5,DO,MS); S.vach(g.buffer(.3),7.6,9.3,KEM); S.vach(g.buffer(.12),1,6,K8)
    qt=Polygon(V['san'])
    # pho chinh: day nha mau quanh truc vao
    dai=ks(L_==5,160); mau=[vl(f'pho{i}',c) for i,c in enumerate(('#e2a35f','#d8775f','#8fb7b0','#e8cf8f'))]
    for j,g in enumerate(q for q in dai if q.distance(Point(*V['quatruc'][0]))<230 and q.area<6000): S.khoi(g,0,9,mau[j%4],MS); S.vach(g.buffer(.3),8.2,9.8,KEM); S.vach(g.buffer(.1),.6,3.6,K8); r_=g.minimum_rotated_rectangle; [tru_nhon(S,x,y,9,2.3,3,5,mau[(j+1)%4],XN if j%2 else TIM) for x,y in list(r_.exterior.coords)[:4:2] if g.distance(Point(x,y))<6]
    # lau dai: theo phoi canh so 7
    cx,cy=V['lau'][0]; g0=math.atan2(np.mean(np.array(V['san'])[:,1])-cy,np.mean(np.array(V['san'])[:,0])-cx); f=lambda u,v:(cx+u*math.cos(g0)-v*math.sin(g0),cy+u*math.sin(g0)+v*math.cos(g0)); S.khoi(orient(cn_(cx,cy,34,58,math.degrees(g0)).buffer(3)),0,1.6,Wt,KEM); S.khoi(orient(cn_(*f(0,0),20,44,math.degrees(g0))),1.6,17,KEM,MS); S.khoi(orient(cn_(*f(-3,0),14,24,math.degrees(g0))),17,29,HO,MS)
    for v in(-15,-7.5,7.5,15): vv=f(10.2,v); S.hop(*vv,4,.5,3,6,K8,g0); S.hop(*vv,12,.5,3,3.4,K8,g0)
    S.hop(*f(10.3,0),1.6,.6,8,9,vl('cuaLau','#6a4a78',8),g0)
    for u,v,z0,r,h,hm,t,m in((11,-24,0,3.8,22,13,KEM,TIM),(11,24,0,3.8,22,13,KEM,TIM),(-10,-23,0,4.2,27,15,HO,XN),(-10,23,0,4.2,27,15,HO,XN),(11,-6.5,0,2.4,25,11,KEM,XN),(11,6.5,0,2.4,25,11,KEM,XN),(3,-11,17,2.6,18,12,HO,TIM),(3,11,17,2.6,18,12,HO,TIM),(-4,0,29,5.2,16,22,KEM,TIM),(-9,-9,29,2.2,8,9,KEM,XN),(-9,9,29,2.2,8,9,KEM,XN),(4,0,17,1.8,22,10,KEM,VA)): tru_nhon(S,*f(u,v),z0,r,h,hm,t,m)
    # tuong rong vang
    x,y=V['rong'][0]; t=np.linspace(0,1,34); S.khoi(orient(Point(x,y).buffer(9)),0,3,DA[1],DA[1]); S.ong([(x+(6.5-4.5*q)*math.cos(q*13),y+(6.5-4.5*q)*math.sin(q*13),3+q*24) for q in t],[2.4-1.2*q for q in t],VA,7); S.hop(x+1.5,y,27,5.4,2.6,2.6,VA,.4)
    # nui lua: hai dinh, theo hinh tren mat bang
    N=orient(Polygon(V['nui']).buffer(4)); bx=N.bounds; st=5.5; nx,ny=int((bx[2]-bx[0])/st)+2,int((bx[3]-bx[1])/st)+2; Z=np.zeros((ny,nx)); d1,d2=V['dinh1'][0],V['dinh2'][0]
    for i in range(ny):
        for j in range(nx):
            px,py=bx[0]+j*st,bx[1]+i*st; p=Point(px,py); e=p.distance(N.exterior) if N.contains(p) else 0
            if e: r1,r2=math.hypot(px-d1[0],py-d1[1]),math.hypot(px-d2[0],py-d2[1]); h=min(1,e/60)*(13+46*math.exp(-(r1/40)**1.25)+58*math.exp(-(r2/46)**1.25)); Z[i,j]=max(.5,h*(1+.2*dem_nhieu(px*1.3,py*1.3))-(9*math.exp(-(r2/7)**2)+7*math.exp(-(r1/6)**2)))
    for i in range(ny-1):
        for j in range(nx-1):
            q=[(bx[0]+(j+b)*st,bx[1]+(i+a)*st,Z[i+a,j+b]) for a,b in((0,0),(0,1),(1,1),(1,0))]; zz=[k[2] for k in q]
            if max(zz)>0: dz=max(zz)-min(zz); qx,qy=bx[0]+(j+.5)*st,bx[1]+(i+.5)*st; rr=min(math.hypot(qx-d1[0],qy-d1[1]),math.hypot(qx-d2[0],qy-d2[1])); mt=vl('dungNham','#e0622c',5) if rr<5 else XA if max(zz)<16+6*dem_nhieu(qx*2,qy*2) else DA[int(2.99*(.5+.5*dem_nhieu(qx*.9+7,qy*.9)))]; S.tu(*q,mt,.82+.18*((i+j)%2))
    # du quay
    x,y=V['vong'][0]; R=30.; a=.5; ca,sa=math.cos(a),math.sin(a); hz=R+6; w=[(x+R*math.cos(t)*ca,y+R*math.cos(t)*sa,hz+R*math.sin(t)) for t in np.linspace(0,TAU,41)]
    for o in(-1.3,1.3): W2=[(p-o*sa,q+o*ca,r) for p,q,r in w]; S.ong(W2,.35,TH,4); [S.ong([(x-o*sa,y+o*ca,hz),W2[k]],.12,TH,3) for k in range(0,40,2)]
    for k in range(0,40,2): p=w[k]; S.hop(p[0],p[1],p[2]-2.7,2.2,2.2,2.4,mau[k//2%4],a)
    for s in(-1,1):
        for u in(-13,13): S.ong([(x+u*ca-s*5*sa,y+u*sa+s*5*ca,0),(x-s*1.6*sa,y+s*1.6*ca,hz)],.55,TH,5)
    S.khoi(orient(Point(x,y).buffer(20)),0,1,KEM,KEM)
    # tau luon
    for ten,r,h,m,sd in(('tl1',52,27,'#c23a32',1),('tl2',60,21,'#c23a32',2),('tl3',44,24,'#7a4fa3',3),('tl4',38,20,'#2d5fb8',4),('tl5',42,23,'#2d5fb8',5)):
        x,y=V[ten][0]; m=vl('ray'+ten,m); t=np.linspace(0,TAU,97); o=sd*1.3; Q=np.c_[x+r*np.cos(t)*(1+.28*np.sin(3*t+o))*(1.3 if ten=='tl2' else 1),y+r*np.sin(t)*(.72+.2*np.cos(2*t+o)),4+h*(.5+.5*np.sin(2*t+o))*(.6+.4*np.cos(t-o))+h*.12*np.sin(5*t)+2]; Q[:,2]=np.maximum(Q[:,2],2)
        for d_ in(-.8,.8): D=np.gradient(Q[:,:2],axis=0); D/=np.hypot(*D.T)[:,None]; S.ong(np.c_[Q[:,0]-D[:,1]*d_,Q[:,1]+D[:,0]*d_,Q[:,2]],.22,m,4)
        S.ong(Q-[0,0,.7],.32,m,4)
        for q in Q[:-1:4]: S.hop(q[0],q[1],0,.5,.5,q[2]-.7,TH)
    # cap treo
    A,B,C=[np.array(q) for q in V['cap']]; CB=M.p('cabin'); CB.hop(0,0,-3.4,2.2,1.9,2.2,vl('cabinK','#4a5b66',1)); CB.hop(0,0,-1.3,2.3,2,.25,DO); CB.hop(0,0,-1.1,.12,.12,1.2,TH)
    for p,q in((A,B),(B,C),(C,A)):
        l=np.hypot(*(q-p)); u=(q-p)/l; n=np.array([-u[1],u[0]]); k=max(2,int(l/170)); g=math.atan2(u[1],u[0]); X=[p+u*l*i/k for i in range(k+1)]; Hc=[12]+[34]*(k-1)+[12]
        for i in range(1,k): S.ong([(*X[i],0),(*X[i],35)],[1.0,.6],TH,6); S.hop(*X[i],34.6,.8,8,.7,TH,g)
        for s in(-1,1):
            for i in range(k):
                t=np.linspace(0,1,7); W2=[(*(X[i]*(1-e)+X[i+1]*e+n*3.6*s),Hc[i]*(1-e)+Hc[i+1]*e-3*math.sin(math.pi*e)) for e in t]; S.ong(W2,.09,TH,3)
                for e in(.25,.75): M.dat('cabin',*(X[i]*(1-e)+X[i+1]*e+n*3.6*s),Hc[i]*(1-e)+Hc[i+1]*e-3*math.sin(math.pi*e),g)
    for p in(A,B,C): S.khoi(orient(cn_(*p,26,16,20)),0,11,DO,MS); S.khoi(orient(cn_(*p,30,20,20)),11,12,KEM,KEM)
    # cong vien nuoc: phao dai giua ho va mang truot
    x,y=V['nuoc1'][0]; [S.hop(x+u,y+v,0,3,3,h,DA[1],.3) for u,v,h in((0,0,24),(9,3,18),(-8,5,16),(3,-9,20))]; S.khoi(orient(Point(x,y).buffer(8,3)),0,14,DA[0],DA[1]); tru_nhon(S,x,y,14,4.5,9,10,HO,DO)
    mt=[vl(f'mang{i}',c) for i,c in enumerate(('#2fa7c9','#f0b429','#d94f3d','#46b57c'))]
    for j,(p,h,r,vo) in enumerate([(V['nuoc1'][0],20,20,2.2),(V['nuoc1'][0],17,26,1.6),(V['truot1'][0],19,17,2.4),(V['truot2'][0],17,20,1.8),(V['truot3'][0],22,18,2.1),(V['nuoc2'][0],10,14,1.5)]):
        t=np.linspace(0,1,46); a0=j*1.7; Q=[(p[0]+(4+r*q)*math.cos(a0+vo*TAU*q),p[1]+(4+r*q)*math.sin(a0+vo*TAU*q),h*(1-q)**1.1+.8) for q in t]; S.ong(Q,1.25,mt[j%4],6); [S.hop(q[0],q[1],0,.4,.4,max(.2,q[2]-1),TH) for q in Q[3::7]]; S.khoi(orient(Point(*p).buffer(3.2,3)),0,h+1.5,KEM,DO)
    # cong vao va bai xe
    P=np.array(V['san']); a,b=P[1],P[2]; g=math.atan2(*(b-a)[::-1]); m=(a+b)/2; [S.hop(*(a+(b-a)*q),0,5,7,13,DO,g) for q in(.36,.64)]; S.hop(*m,10.5,float(np.hypot(*(b-a)))*.36,5,3.5,KEM,g); [tru_nhon(S,*(a+(b-a)*q),13,2.6,3,8,KEM,TIM) for q in(.36,.64)]
    i,j=np.nonzero(z['cay']); k=rng.permutation(len(i)); X=K[0]+(j[k]+.5)*K[4]; Y=K[3]-(i[k]+.5)*K[4]; vm=np.isin(L_,[30])[i[k],j[k]]; X,Y=X[vm][:3000],Y[vm][:3000]; dua_nhe(M)
    for q,(x,y) in enumerate(zip(X,Y)):
        if not N.contains(Point(x,y)): M.dat(('cay','cay2','duaN')[q%3],x,y,0,rng.uniform(0,6),rng.uniform(5,9))
    bong_ng(M,orient(qt.buffer(-3)),260,rng); return M,None
# ------------------------------------------------ khach san
def o_ks(M,ten,w,h,K,TR,LAN,ban=1.5):
    L=M.p(ten); L.tu((-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h),K); L.hop(0,-ban/2,0,w,ban,.3,TR); L.hop(-w/2+.12,-ban/2,.3,.24,ban,h-.3,TR); L.tu((-w/2,-ban+.05,.3),(w/2,-ban+.05,.3),(w/2,-ban+.05,1.25),(-w/2,-ban+.05,1.25),LAN); return ten
def ks_cung(M,S,c,g,R,a,sau,n,TR,K,LAN,vl,ten,h=3.6,de=2,vat_=0):
    """khach san dang cung om canh quan, vat_ = so tang tren cung thu ngan dan (mai vat)"""
    cx,cy=c[0]-R*math.cos(g),c[1]-R*math.sin(g); cu=lambda a0,a1,r0,r1:orient(quat(cx,cy,r0,r1,a0,a1,14)); w=4.4; o_ks(M,ten,w,h,K,TR,LAN); z0=de*5.
    S.khoi(cu(g-a*1.12,g+a*1.12,R-sau-9,R+9),0,z0-.8,vl('kinhDe','#8c8472',8),TR); S.vach(cu(g-a*1.13,g+a*1.13,R-sau-10,R+10),z0-1.6,z0,TR); S.phang(cu(g-a*1.12,g+a*1.12,R-sau-9,R+9),z0,vl('vuonMai','#7f9a5a',6))
    P=cu(g-a,g+a,R-sau,R); d=n-vat_; thap(M,P,z0,d,h,lambda i,k,nk,f,nn,q:ten,w,TR)
    for i in range(vat_): e=a*2*(1-math.sqrt(max(0,1-((i+1)/(vat_+.6))**2))); Q=cu(g-a+e,g+a,R-sau,R); thap(M,Q,z0+(d+i)*h,1,h,lambda i,k,nk,f,nn,q:ten,w,TR)
    z=z0+n*h; T_=cu(g+a-(2*a if not vat_ else a*.35),g+a,R-sau,R); S.vach(T_.buffer(.4),z,z+1.4,TR); S.phang(T_,z+.1,TR); return P,z
def vinpearl(M,S,T,vl,rng):
    """Vinpearl Themed Hotel 9 tang: gach hong, mai xanh ngoc, thap nhon, theo phoi canh so 4"""
    P=np.array(MOC['vinpearl']); c=P.mean(0); a=P[3]-P[0]; u=(P[1]+P[2]-P[0]-P[3])/2; u/=np.hypot(*u); v=np.array([-u[1],u[0]]); g=math.atan2(u[1],u[0]); f=lambda s,t:tuple(c+u*s+v*t); HG=vl('tuongVP','#d98c6e'); KE=vl('kemVP','#f1ddbc'); NG=vl('maiVP','#1f8584'); K=vl('kinhVP','#5a4a48',8); gd=math.degrees(g); w=4.6; h=3.6
    L=M.p('oVP'); L.tu((-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h),HG); L.tu((-1.05,-.06,.35),(1.05,-.06,.35),(1.05,-.06,2.9),(-1.05,-.06,2.9),K); L.hop(0,-.5,.05,3,1,.25,KE); L.tu((-1.5,-.98,.3),(1.5,-.98,.3),(1.5,-.98,1.2),(-1.5,-.98,1.2),KE); L.hop(0,-.12,2.95,2.7,.3,.3,KE)
    # mat truoc quay ra duong Hai Vuong (tay), hai canh om ho boi phia bien ho
    for s,t,W,D,n in((-46,0,22,132,9),(6,72,100,20,8),(6,-72,100,20,8),(62,58,20,46,7),(62,-58,20,46,7)):
        q=orient(cn_(*f(s,t),W,D,gd)); S.khoi(q.buffer(.6),0,5,vl('deVP','#c77a5e'),KE); thap(M,q,5,n-1,h,lambda i,k,nk,f_,nn,q_:'oVP',w,KE); z=5+(n-1)*h; S.vach(q.buffer(.5),z-.6,z+1,KE); r=np.array([f(s+i*W/2,t+j*D/2) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]); zz=z+1
        lo,ng=(W,D) if W>D else (D,W); e=ng*.5; m=[f(s+(i*(W/2-e) if W>D else 0),t+(0 if W>D else i*(D/2-e))) for i in(-1,1)]; hh=7.5; q4=[(*x,zz) for x in r]; a_,b_=(*m[0],zz+hh),(*m[1],zz+hh)
        if W>D: S.tu(q4[0],q4[1],b_,a_,NG); S.tu(q4[2],q4[3],a_,b_,NG); S.tu(q4[1],q4[2],b_,b_,NG,.9); S.tu(q4[3],q4[0],a_,a_,NG,.9)
        else: S.tu(q4[1],q4[2],b_,a_,NG); S.tu(q4[3],q4[0],a_,b_,NG); S.tu(q4[0],q4[1],a_,a_,NG,.9); S.tu(q4[2],q4[3],b_,b_,NG,.9)
    for s,t,r,hc,hm in((-57,-14,5.2,42,20),(-57,14,5.2,42,20),(-57,-64,4.6,37,16),(-57,64,4.6,37,16),(56,-78,4.2,34,15),(56,78,4.2,34,15),(70,-36,3.8,29,13),(70,36,3.8,29,13),(-46,0,4.4,50,22),(-34,-82,3.8,34,13),(-34,82,3.8,34,13)): tru_nhon(S,*f(s,t),0,r,hc,hm,HG if hc!=50 else KE,NG,12); S.vach(Point(*f(s,t)).buffer(r+.35),hc*.55,hc*.55+1.2,KE); S.vach(Point(*f(s,t)).buffer(r+.1),hc-6.5,hc-2.5,K)
    S.hop(*f(-58,0),1,1.4,20,17,vl('cuaVP','#4a3a3c',8),g); S.khoi(orient(cn_(*f(-68,0),16,34,gd)),6,7.2,KE,NG); [S.hop(*f(-74,t),0,1,1,6,KE,g) for t in(-14,-5,5,14)]
    ho=orient(Point(*f(28,0)).buffer(24).union(Point(*f(46,14)).buffer(15)).union(Point(*f(48,-15)).buffer(13)).buffer(6).buffer(-6)); S.phang(ho.buffer(3),.3,vl('daHo','#e7dcc6',4)); S.phang(ho,.42,T['HB'] if 'HB' in T else vl('nuocHB','#4fb6c6',3)); vm=orient(Polygon(MOC['vinpearl']).buffer(-6)).difference(ho.buffer(5)); rai_cay(M,vm,170,rng,(5,9),.1,ten=('duaN','cay','cay2'),tranh=U([orient(cn_(*f(s,t),W+6,D+6,gd)) for s,t,W,D in((-46,0,22,132),(6,72,100,20),(6,-72,100,20),(62,58,20,46),(62,-58,20,46))]))
def mini_ks(M,S,P,vl,rng,TR):
    """khach san mini 8 tang: thanh go doc cong, vuon dung, theo phoi canh so 5"""
    G=orient(Polygon(P).buffer(-9)); r=np.array(G.minimum_rotated_rectangle.exterior.coords)[:-1]; e0,e1=r[1]-r[0],r[2]-r[1]
    if np.hypot(*e0)<np.hypot(*e1): r=np.roll(r,-1,0); e0,e1=r[1]-r[0],r[2]-r[1]
    l,d=np.hypot(*e0),np.hypot(*e1); u,v=e0/l,e1/d; n=max(1,int(l/40)); g=math.atan2(u[1],u[0]); K=vl('kinhMini','#4e5e60',8); GO=vl('goMini','#8f7355',7); XA=vl('laMini','#6d9347',6)
    for i in range(n):
        c=r[0]+u*l*(i+.5)/n+e1/2; w=min(26,l/n-9); D=min(24,d-3); q=orient(cn_(*c,w,D,math.degrees(g)).buffer(-2).buffer(2)); 
        if not G.contains(Point(*c)): continue
        S.khoi(q,0,31,K,TR); S.vach(q.buffer(.4),30,32,GO); [S.vach(q.buffer(.7),4.2+3.6*k,4.7+3.6*k,TR) for k in range(8)]; [S.phang(q.buffer(.7).difference(q.buffer(-.2)),4.7+3.6*k,TR) for k in range(8)]
        f=lambda s,t:tuple(c+u*s+v*t)
        for t in(-1,1): S.hop(*f(0,t*(D/2+.5)),5,w*.34,.8,24,XA,g); [S.hop(*f(s*w*.27,t*(D/2+.6)),0,.7,1.4,31.6,GO,g) for s in(-1,1)]; [S.hop(*f(s*w*.45,t*(D/2+.6)),0,.7,1.4,31.6,GO,g) for s in(-1,1)]
        S.khoi(orient(cn_(*c,w*.5,D*.5,math.degrees(g))),31,34,XA,XA)
def ks_tay():
    M,T,S,rng=mo((-5150,-1080),.04); rng=rngs(23); vl=M.vl; TR=vl('trangKS','#f0ece3'); K=vl('kinhKS','#5f7480',8); LAN=vl('lanKS','#a9bcc4',1); dua_nhe(M); vinpearl(M,S,T,vl,rng)
    P=np.array(MOC['ks5t']); c=P.mean(0); g=math.atan2(*(P[1]+P[2]-P[0]-P[3])[::-1]); u=np.array([math.cos(g),math.sin(g)]); tr=[]
    for s,t,R,a in((-20,0,190,.42),): q,z=ks_cung(M,S,c+u*s,g+math.pi,R,a,21,9,TR,K,LAN,vl,'oKS'); tr.append(q.buffer(12))
    ho=orient(Point(*(c+u*52)).buffer(22).union(Point(*(c+u*66+np.array([-u[1],u[0]])*24)).buffer(13)).buffer(5).buffer(-5)); S.phang(ho.buffer(3),.3,vl('daHo','#e7dcc6',4)); S.phang(ho,.42,vl('nuocHB','#4fb6c6',3)); rai_cay(M,orient(Polygon(P).buffer(-6)).difference(ho.buffer(4)),190,rng,(6,10),.1,ten=('duaN','cay'),tranh=U(tr))
    for p in MOC['mini']: mini_ks(M,S,p,vl,rng,TR)
    return M,None
def ks_mot(k,seed,R=170,a=.4,n=9,vat_=0):
    P=orient(Polygon(MOC[k])); c=np.array(P.centroid.coords[0]); M,T,S,rng=mo((round(c[0]),round(c[1])),.03); rng=rngs(seed); vl=M.vl; TR=vl('trangKS','#f0ece3'); K=vl('kinhKS','#5f7480',8); LAN=vl('lanKS','#a9bcc4',1); dua_nhe(M); r=np.array(P.minimum_rotated_rectangle.exterior.coords); e=max((r[1]-r[0],r[2]-r[1]),key=lambda q:np.hypot(*q)); g=math.atan2(e[1],e[0])+math.pi/2; H=np.array([-1500.,-700.]) if k!='ic' else np.array([-4300.,-2700.]); 
    if np.dot([math.cos(g),math.sin(g)],H-c)>0: g+=math.pi
    u=np.array([math.cos(g),math.sin(g)]); l=np.hypot(*e); a=min(a,(l*.36)/R); q,z=ks_cung(M,S,c+u*14,g,R,a,20,n,TR,K,LAN,vl,'oKS',vat_=vat_); ho=orient(cn_(*(c-u*30),38,14,math.degrees(g)+90).buffer(5)); S.phang(ho.buffer(3).intersection(P),.3,vl('daHo','#e7dcc6',4)); S.phang(ho.intersection(P),.42,vl('nuocHB','#4fb6c6',3)); rai_cay(M,orient(P.buffer(-6)).difference(ho.buffer(4)),90,rng,(6,10),.1,ten=('duaN','cay'),tranh=q.buffer(12)); return M,None
def trung_tam():
    """ba khach san 25 tang mai vat, van phong 15 tang, Welcome Park, cung Nha hat"""
    M,T,S,rng=mo((-1430,250),.03); rng=rngs(24); vl=M.vl; TR=vl('trangKS','#f0ece3'); K=vl('kinhKS','#5f7480',8); LAN=vl('lanKS','#a9bcc4',1); dua_nhe(M)
    for k,g in(('ks25a',-.76),('ks25b',-.76),('ks25c',-1.15)): c=np.array(MOC[k]).mean(0); u=np.array([math.cos(g),math.sin(g)]); q,z=ks_cung(M,S,c+u*6,g,74,.42,18,25,TR,K,LAN,vl,'oKS',h=3.4,vat_=11); rai_cay(M,orient(Polygon(MOC[k]).buffer(-3)),22,rng,(6,9),.1,ten=('duaN','cay'),tranh=q.buffer(11))
    # van phong 15 tang: khoi bo cong, lam doc (phoi canh so 20)
    c=np.array([-935.,330.]); q=orient(cn_(*c,40,26,20).buffer(13,8)); KV=vl('kinhVP2','#46586a',8); XD=vl('khungVP2','#2f3a45'); w=3.; L=M.p('oVPh'); L.tu((-1.5,0,0),(1.5,0,0),(1.5,0,3.9),(-1.5,0,3.9),KV); L.hop(-1.4,-.35,0,.16,.7,3.9,XD); L.hop(0,-.3,0,3,.6,.35,XD); S.khoi(q.buffer(-1.5),0,6,KV,TR); thap(M,q,6,14,3.9,lambda i,k,nk,f,nn,q_:'oVPh',w,TR); S.vach(q.buffer(.4),60.6,63.4,XD); S.phang(q,61,TR); S.khoi(orient(cn_(*c,22,12,20)),61,65,XD,TR)
    # Welcome Park: hai canh trang, nha giua ho, day nha thap hai canh
    x,y=-1955.,590.
    for s in(-1,1):
        t=np.linspace(0,1,18); G=[]
        for q_ in t: r=26*(1-q_)**1.5*s+4*s*math.sin(q_*2.6); h=44*q_**1.12*(1 if s>0 else .82); ww=(5.4*(1-q_)**.8+.25); G.append([(x+r*.9+ww*dx,y+r*.45+ww*dy,h) for dx,dy in((-.4,-1),(.5,0),(-.4,1),(-.75,0))])
        S.luoi(G,vl('trangCanh','#f7f7f4'),1,kin=True)
    hx,hy=MOC['welho'][0]; tru=[(hx+9*math.cos(k*TAU/8),hy+9*math.sin(k*TAU/8)) for k in range(8)]; S.khoi(orient(Point(hx,hy).buffer(12)),0,.8,TR,vl('sanGo','#a9835c',7)); [S.hop(*p,.8,.6,.6,5,TR) for p in tru]; C=np.array(Point(hx,hy).buffer(12).exterior.coords); m=len(C); S.luoi([np.c_[C,np.full(m,5.6)],np.c_[(C-[hx,hy])*.4+[hx,hy],np.full(m,8.2)],np.c_[(C-[hx,hy])*.02+[hx,hy],np.full(m,9)]],vl('maiDo','#a8503c'))
    Wp=np.array(MOC['wel']); BR=vl('nauWel','#6f6259'); KW=vl('kinhWel','#8f8a7c',8)
    for a,b,o in((Wp[0],Wp[1],13),(Wp[3],Wp[2],-13)):
        l=np.hypot(*(b-a)); u=(b-a)/l; v=np.array([-u[1],u[0]])*(-1 if o>0 else 1); 
        for i in range(6): c=a+u*l*(i+.5)/6+v*14; q=orient(cn_(*c,l/6-5,15,math.degrees(math.atan2(u[1],u[0])))); S.khoi(q,0,13.5,KW,BR); [S.vach(q.buffer(.6),z,z+.6,BR) for z in(4,7.3,10.6,13.2)]
    rai_cay(M,orient(Polygon(MOC['wel']).buffer(-24)).difference(Point(hx,hy).buffer(42)),170,rng,(5,9),.1); return M,None
def vinmec():
    """Vinmec 7 tang (phoi canh so 10) va Vincom Center Luxury (so 11)"""
    P=np.array(MOC['vinmec']); c=np.array([2245.,-262.]); M,T,S,rng=mo((2320,-180),.03); rng=rngs(25); dua_nhe(M); vl=M.vl; TR=vl('trangVM','#f2f4f3'); K=vl('kinhVM','#6f9db3',8); XL=vl('xanhVM','#2f6f8f',8); VG=vl('vangVM','#d9b25a'); g=rad(-13); f=lambda u,v:(c[0]+u*math.cos(g)-v*math.sin(g),c[1]+u*math.sin(g)+v*math.cos(g)); gd=math.degrees(g); w=3.8; L=M.p('oVM'); L.tu((-1.9,0,0),(1.9,0,0),(1.9,0,3.8),(-1.9,0,3.8),TR); L.tu((-1.3,-.06,.9),(1.3,-.06,.9),(1.3,-.06,3.1),(-1.3,-.06,3.1),K); L.hop(0,-.25,3.3,3.8,.5,.3,TR); L.hop(-1.75,-.2,.6,.25,.4,2.7,VG)
    khoi=[(-62,8,22,70),(62,8,22,70),(0,30,104,20)]; tr=[]
    S.khoi(orient(cn_(*f(0,-20),118,44,gd)),0,12,vl('kinhDeVM','#9fb2b8',8),TR); [S.hop(*f(-57+i*3.4,-42.4),1,.9 if i%3 else 1.9,.6,10.6,(TR,XL,TR,K)[i%4],g) for i in range(34)]; S.khoi(orient(cn_(*f(0,-43),26,3,gd)),2,11.6,VG,TR); S.khoi(orient(cn_(*f(0,-43.4),23,3,gd)),3,10.6,vl('kinhDeVM'),TR)
    for u,v,W,D in khoi: q=orient(cn_(*f(u,v),W,D,gd)); tr.append(q); S.khoi(q,0,4.5,K,TR); thap(M,q,4.5,6,3.8,lambda i,k,nk,f_,nn,q_:'oVM',w,TR); S.khoi(orient(cn_(*f(u,v),W+4,D+4,gd)),27.6,28.6,TR,TR); S.khoi(orient(cn_(*f(u,v),W*.6,D*.5,gd)),28.6,31.5,TR,TR)
    for s in(-1,1): q=orient(cn_(*f(s*62,-28),23,6,gd)); S.khoi(q,4.5,27.4,XL,TR)
    S.phang(orient(Point(*f(0,6)).buffer(11)),12.2,TR); rai_cay(M,orient(Polygon(MOC['vinmec']).buffer(-5)),70,rng,(5,9),.1,ten=('duaN','cay'),tranh=U([orient(cn_(*f(0,2),150,96,gd))]))
    P=orient(Polygon(MOC['luxury']).buffer(-14)); q=orient(P.buffer(-8).buffer(8)); DA_=vl('daVCL','#ddd2bf'); KL=vl('kinhVCL','#c9b48c',8); S.khoi(q,0,24,KL,TR); [S.vach(q.buffer(.7),z,z+1.1,DA_) for z in(5.4,11,16.6)]; S.vach(q.buffer(1),21,26,DA_); C=np.array(q.exterior.segmentize(9).coords); [S.hop(x,y,0,1,1,22,DA_) for x,y in C[::1]]; qc=np.array(q.centroid.coords[0]); S.khoi(orient(q.buffer(-22)),24,27.5,vl('kinhMaiVCL','#9fb9c2',8),TR); rai_cay(M,orient(Polygon(MOC['luxury']).buffer(-3)).difference(q.buffer(5)),46,rng,(6,9),.1,ten=('duaN',)); return M,None
def quang_truong():
    """Quang truong le hoi bien: san khau vom vang, san luon song (phoi canh so 9)"""
    P=np.array(MOC['qt']); G=orient(Polygon(P)); c=np.array(G.centroid.coords[0]); M,T,S,rng=mo((round(c[0]),round(c[1])),.03); rng=rngs(26); vl=M.vl; u=(P[1]-P[0]+P[2]-P[3]); u/=np.hypot(*u); v=np.array([u[1],-u[0]]); f=lambda s,t:tuple(c+u*s+v*t); g=math.atan2(u[1],u[0]); VA=vl('vomVang','#d8a648'); DM=[vl(f'song{i}',m,4) for i,m in enumerate(('#cfc3ae','#b9a98e'))]; s_=G.buffer(-10); S.phang(s_,.15,vl('coQT','#7f9d58',6)); E=orient(Polygon([f(118*math.cos(t),-8+56*math.sin(t)) for t in np.linspace(0,TAU,60)[:-1]]))
    for i in range(14): y0=-66+i*8.6; a=[f(s,y0+3.2*math.sin(s/19+i*.5)) for s in range(-124,125,6)]; b=[f(s,y0+8.6+3.2*math.sin(s/19+(i+1)*.5)) for s in range(124,-125,-6)]; q=Polygon(a+b).buffer(0).intersection(E); S.phang(q,.25,DM[i%2]) if not q.is_empty else 0
    t=np.linspace(-1,1,31); Gd=[]
    for k in range(6): e=k/5; Gd.append([(*f(62*q,46+20*e+10*(1-q*q)),(4+19*(1-q*q))*math.cos((e-.2)*1.25)+1.2) for q in t])
    S.luoi(Gd,VA); S.luoi([r[::-1] for r in Gd],vl('vomDuoi','#8c6a34')); S.khoi(orient(cn_(*f(0,58),70,16,math.degrees(g))),.2,2,vl('sanKhau','#3b3f45'),vl('sanKhau')); [S.ong([(*f(62*q,46+10*(1-q*q)),0),(*f(62*q,46+10*(1-q*q)),(4+19*(1-q*q))*.96)],.5,VA,5) for q in(-.9,-.6,.6,.9)]
    dua_nhe(M); rai_cay(M,orient(s_.difference(E.buffer(5)).difference(Polygon([f(-72,36),f(72,36),f(72,84),f(-72,84)]))),190,rng,(5,9),.1,ten=('cay','duaN','cay2')); bong_ng(M,E.buffer(-6),200,rng); return M,None
CUM2=dict({t:((lambda t:lambda:nen2(t))(t),'gp-'+t) for t in('vw','vt','tt','dao','mui')},golf=(san_golf,'gp-golf'),vui=(vinwonders,'gp-vui'),kst=(ks_tay,'gp-kst'),ttam=(trung_tam,'gp-ttam'),vmec=(vinmec,'gp-vmec'),qtl=(quang_truong,'gp-qtl'),ritz=(lambda:ks_mot('ritz',27),'gp-ritz'),ic=(lambda:ks_mot('ic',28),'gp-ic'),**{f't{i}':((lambda i:lambda:nha_vt(i))(i),f'gp-t{i}') for i in range(6)},**{f'm{i}':((lambda i:lambda:minh_hoa(i))(i),f'gp-m{i}') for i in range(18)})
