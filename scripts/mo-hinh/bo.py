"""Bo dung mo hinh vung. Don vi met, X dong, Y bac, Z len. Goc tinh do nguoc chieu kim dong ho.
Moi phan (part) la mot luoi, ve theo the hien (instance). Xuat tep .bin nen gzip cho mo-hinh.js."""
import numpy as np, json, gzip, struct, math
from shapely.geometry import Polygon, MultiPolygon, Point, LineString
from shapely import affinity, ops
import mapbox_earcut as ec
NUONG=[False]     # bat khi nuong anh nen bang Blender (bo_song.nuong)
TAU=2*math.pi; rad=math.radians
class VL:
    """Bang vat lieu: mau va kieu. 0 mo, 1 kinh, 2 la, 3 nuoc, 4 lat nen, 5 anh sang (atlas), 6 co, 7 go, 8 cua so, 10 anh nen; lop nuong rieng cua cum (M.lop, phan le la so lop): 11 lap theo met, 12 o kinh theo uv, 13 la cay, 14 nuoc co gach, 15 vach kinh lap theo met"""
    def __init__(s): s.ten={}; s.ds=[]
    def __call__(s,ten,mau=None,kieu=0):
        if ten not in s.ten:
            if isinstance(mau,str): mau=[int(mau[i:i+2],16)/255 for i in(1,3,5)]
            s.ten[ten]=len(s.ds); s.ds.append([*[round(float(c)**2.2,4) for c in mau],kieu])
        return s.ten[ten]
class Luoi:
    def __init__(s): s.p=[];s.m=[];s.a=[];s.u=[];s.i=[];s.n=0; s.nen=None; s.nuoc=None; s.cua=None
    def dinh(s,P,mat,ao=1,uv=None):
        P=np.asarray(P,float).reshape(-1,3); k=len(P); o=s.n
        s.p.append(P); s.m.append(np.full(k,mat)); s.a.append(np.broadcast_to(np.asarray(ao,float),(k,))); s.u.append(np.zeros((k,2)) if uv is None else np.asarray(uv,float).reshape(-1,2)); s.n+=k; return o
    def tu(s,a,b,c,d,mat,ao=1,uv=None):
        o=s.dinh([a,b,c,d],mat,ao,uv); s.i+=[o,o+1,o+2,o,o+2,o+3]
    def hop(s,x,y,z,w,h,t,mat,rot=0,ao=1,day=False,aoDuoi=None):
        c,q=math.cos(rot),math.sin(rot); P=[]
        for dz in(0,t):
            for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)): u,v=sx*w/2,sy*h/2; P.append((x+u*c-v*q,y+u*q+v*c,z+dz))
        a=[aoDuoi if aoDuoi is not None else ao]*4+[ao]*4; o=s.dinh(P,mat,a)
        for f in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7))+(((3,2,1,0),) if day else ()): s.i+=[o+f[0],o+f[1],o+f[2],o+f[0],o+f[2],o+f[3]]
    def luoi(s,G,mat,ao=1,uv=None,kin=False):
        """G: mang [m][n][3] diem"""
        G=np.asarray(G,float); m,n=G.shape[:2]; o=s.dinh(G.reshape(-1,3),mat,ao if np.isscalar(ao) else np.asarray(ao).reshape(-1),None if uv is None else np.asarray(uv).reshape(-1,2))
        for a in range(m-1):
            for b in range(n if kin else n-1):
                q=(b+1)%n; s.i+=[o+a*n+b,o+a*n+q,o+(a+1)*n+q,o+a*n+b,o+(a+1)*n+q,o+(a+1)*n+b]
    def phang(s,G,z,mat,ao=1):
        """Da giac phang shapely. Khi s.nen la danh sach: mat phang sat dat (duoi 0,45 m, tru nuoc) khong dung luoi, gom lai de nuong anh nen bang Blender"""
        if s.nen is not None and -.05<z<.45 and mat not in(s.nuoc if s.nuoc is not None else [i for t,i in s.vl.ten.items() if t.startswith('nuoc')]): s.nen.append((G,z,mat)); return
        for g in(getattr(G,'geoms',None) or [G]):
            if g.geom_type!='Polygon':
                if hasattr(g,'geoms'): s.phang(g,z,mat,ao)
                continue
            if g.area<.05: continue
            rs=[np.array(r.coords)[:-1] for r in(g.exterior,*g.interiors)]; V=np.concatenate(rs); T=ec.triangulate_float64(V,np.cumsum([len(r) for r in rs]).astype(np.uint32))
            o=s.dinh(np.c_[V,np.full(len(V),z)],mat,ao); s.i+=[o+int(t) for t in T]
    def vach(s,G,z0,z1,mat,ao=1,aoDuoi=None):
        for g in(getattr(G,'geoms',None) or [G]):
            if g.geom_type!='Polygon': continue
            for r in(g.exterior,*g.interiors):
                C=np.array(r.coords)
                s.luoi([np.c_[C,np.full(len(C),z0)],np.c_[C,np.full(len(C),z1)]],mat,np.r_[np.full(len(C),aoDuoi or ao),np.full(len(C),ao)])
    def khoi(s,G,z0,z1,mv,mt=None,ao=1): s.vach(G,z0,z1,mv,ao,ao*.7); s.phang(G,z1,mv if mt is None else mt,ao)
    def ong(s,P,r,mat,n=6,ao=1):
        """Ong theo duong gay P, ban kinh r (so hoac mang)"""
        P=np.asarray(P,float); r=np.broadcast_to(r,(len(P),)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; G=[]
        for p,t,q in zip(P,T,r):
            a=np.cross(t,[0,0,1] if abs(t[2])<.9 else [1,0,0]); a/=np.linalg.norm(a); b=np.cross(t,a); G.append([p+q*(math.cos(k*TAU/n)*a+math.sin(k*TAU/n)*b) for k in range(n)])
        s.luoi(G,mat,ao,kin=True)
class MoHinh:
    def __init__(s,tam,ti=.02): s.tam=tam; s.ti=ti; s.lop=None; s.vl=VL(); s.phan={}; s.th={}
    def p(s,ten,**kw):
        if ten not in s.phan:
            s.phan[ten]=(Luoi(),kw); s.th[ten]=[]
            if NUONG[0] and ten=='than': L=s.phan[ten][0]; L.nen=[]; L.vl=s.vl
        return s.phan[ten][0]
    def dat(s,ten,x,y,z=0,rot=0,s3=(1,1,1),mau=128): s.th[ten].append((x,y,z,(rot+math.pi)%TAU-math.pi,*((s3,)*3 if np.isscalar(s3) else s3),mau))
    def xuat(s,tep,anh=None):
        buf=b''; ds=[]; tg=0; ox,oy=s.tam
        for ten,(L,kw) in s.phan.items():
            if not L.n or (not s.th[ten] and max(np.abs(q).max() for q in L.p if q.size)<30): continue
            P=np.concatenate(L.p); th=s.th[ten]
            if not th: P=P-[ox,oy,0]; ti=max(s.ti,np.abs(P).max()/32000)
            else: ti=min(s.ti,max(1e-4,np.abs(P).max()/32000))
            Q=np.round(P/ti); assert np.abs(Q).max()<32767,(ten,np.abs(P).max())
            V=np.zeros(len(P),dtype=[('p','<i2',3),('m','u1'),('a','u1'),('u','<i2',2)]); V['p']=Q; V['m']=np.concatenate(L.m); V['a']=np.clip(np.concatenate(L.a)*255,0,255); V['u']=np.clip(np.concatenate(L.u),-1,1)*32767
            # gop dinh trung
            _,f,inv=np.unique(V.tobytes() and np.frombuffer(V.tobytes(),dtype='V12'),return_index=True,return_inverse=True); V=V[f]; I=inv[np.array(L.i)]
            T=I.reshape(-1,3); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]; rk=np.full(len(V),-1); k=0
            u,fi=np.unique(T.reshape(-1),return_index=True); od=u[np.argsort(fi)]; rk[od]=np.arange(len(od)); V=V[od]; I=rk[T.reshape(-1)]
            d=dict(ten=ten,v=len(buf),nv=len(V),ti=ti,**kw); buf+=V.tobytes(); buf+=b'\0'*(-len(buf)%4)
            d['i']=len(buf); d['ni']=len(I); d['w']=4 if len(V)>65535 else 2; buf+=I.astype('<u4' if d['w']==4 else '<u2').tobytes(); buf+=b'\0'*(-len(buf)%4)
            if th:
                A=np.array(th,float); assert np.abs(A[:,:2]-[ox,oy]).max()/s.ti<32767,(ten,'vi tri vuot khung, tang ti'); K=np.zeros(len(A),dtype=[('p','<i2',3),('r','<i2'),('s','<i2',3),('c','<i2')]); K['p']=np.round((A[:,:3]-[ox,oy,0])/s.ti); K['r']=np.round(A[:,3]*1e4); assert np.abs(A[:,4:7]).max()<127,ten; K['s']=np.round(A[:,4:7]*256); K['c']=A[:,7]
                d['t']=len(buf); d['nt']=len(A); buf+=K.tobytes()
            tg+=len(T)*max(1,len(th)); ds.append(d); print(f"  {ten:16s} {len(T):7d} tg x {len(th) or 1:5d}")
        H=json.dumps(dict(**({'anh':anh} if anh else {}),**({'lop':s.lop} if s.lop else {}),tam=[round(ox,3),round(oy,3)],ti=s.ti,vl=s.vl.ds,phan=ds),separators=(',',':')).encode(); H+=b' '*(-len(H)%4)
        z=gzip.compress(struct.pack('<4sI',b'NATM',len(H))+H+buf,9,mtime=0); open(tep,'wb').write(z); print(tep.split('/')[-1],len(z)//1024,'KB nen,',tg,'tam giac,',len(ds),'phan')
def quat(cx,cy,r0,r1,a0,a1,n=None):
    n=n or max(3,int(abs(a1-a0)*r1/3.5)); t=np.linspace(a0,a1,n+1); P=[(cx+r1*math.cos(a),cy+r1*math.sin(a)) for a in t]
    if r0>0: P+=[(cx+r0*math.cos(a),cy+r0*math.sin(a)) for a in t[::-1]]
    elif abs(a1-a0)<TAU-1e-6: P+=[(cx,cy)]
    if abs(a1-a0)>=TAU-1e-6 and r0>0: return Point(cx,cy).buffer(r1,64).difference(Point(cx,cy).buffer(r0,64))
    return Polygon(P)
UV=dict(la=(0,0,.5,.6667),co=(.5,0,1,.3333),chu=(.5,.3333,1,.5))   # atlas 1024 x 768
def shop(k): x,y=k%8*.125,2/3+k//8/6; return x+.002,y+.003,x+.123,y+.164
def caycoi(M):
    """Cay tan rong, co dau, cot den, nguoi, xe: dung chung moi vung"""
    vl=M.vl; than=vl('than','#6b5743'); la=vl('la','#6f8f3c',2); u0,v0,u1,v1=UV['la']; rng=np.random.default_rng(4)
    for ten,n,seed in(('cay',22,1),('cay2',18,7)):
        L=M.p(ten,la=1); g=np.random.default_rng(seed); L.ong([(0,0,0),(.01,.02,.2),(.0,.0,.5)],[.028,.022,.014],than,5,.8)
        for k in range(n):
            z=1-2*(k+.5)/n; a=k*2.399+seed; r=math.sqrt(1-z*z)*.33*(.8+.35*((k*7)%5)/5); c=np.array([r*math.cos(a),r*math.sin(a),.60+z*.27]); d=np.array([math.cos(a)*math.sqrt(1-z*z),math.sin(a)*math.sqrt(1-z*z),z*.8+.35]); d/=np.linalg.norm(d)
            t=np.cross(d,[0,0,1]); t/=np.linalg.norm(t)+1e-9; b=np.cross(t,d); q=g.uniform(0,TAU); e1=t*math.cos(q)+b*math.sin(q); e2=np.cross(d,e1); s=g.uniform(.22,.31)
            L.tu(*(c+s*(sx*e1+sy*e2) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))),la,[.55+.45*(z*.5+.5)]*4,[(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
    L=M.p('dua',la=1); L.ong([(0,0,0),(.02,0,.35),(.03,.01,.74)],[.034,.026,.02],than,6,.9); lp=vl('laDua','#6d8a3a',2); u0,v0,u1,v1=UV['co']
    for k in range(15):
        a=k*2.399; nh=[.9,.35,-.15][k%3]; R=.36-.05*(k%3==0); G=[];U=[]
        for j in range(5):
            t=j/4; r=R*t; z=.75+nh*r-1.35*t*t*R*(1.15-nh*.35); w=.085; ca,sa=math.cos(a),math.sin(a)
            G.append([(.03+ca*r-sa*q*w,.01+sa*r+ca*q*w,z-abs(q)*.018) for q in(-1,0,1)]); U.append([(u0+(u1-u0)*t,v0+(v1-v0)*(q+1)/2) for q in(-1,0,1)])
        L.luoi(G,lp,.95,U)
    L=M.p('buiCay',la=1,vua=1); u0,v0,u1,v1=UV['la']
    for k in range(5):
        a=k*TAU/5; L.tu(*((sx*.5*math.cos(a)-.12*math.sin(a)*(1-sy),sx*.5*math.sin(a)+.12*math.cos(a)*(1-sy),sy) for sx,sy in((-1,0),(1,0),(1,1),(-1,1))),la,[.5,.5,1,1],[(u0,v1),(u1,v1),(u1,v0),(u0,v0)])
    L=M.p('nguoi',nho=1); da=vl('ao','#ffffff'); L.hop(0,0,0,.3,.22,.82,vl('quan','#30343c')); L.hop(0,0,.82,.42,.24,.6,da); L.hop(0,0,1.45,.2,.2,.24,vl('nguoiDa','#c99b7a'))
    L=M.p('xe',nho=1); L.hop(0,0,.25,4.3,1.78,.62,da); L.hop(-.2,0,.87,2.3,1.55,.55,vl('kinhXe','#1b2329',1)); L.hop(-.2,0,1.42,2.0,1.45,.05,da)
    for x in(-1.35,1.35):
        for y in(-.8,.8): L.hop(x,y,0,.62,.2,.6,vl('lop','#17181a'))
    L=M.p('den',nho=1); L.hop(0,0,0,.14,.14,8.5,vl('thep','#c9ced2')); L.hop(.8,0,8.4,1.9,.12,.1,vl('thep')); L.hop(1.6,0,8.3,.7,.24,.1,vl('denSang','#fff1cf',5))
    L=M.p('du',nho=1); L.hop(0,0,0,.07,.07,2.3,vl('thep')); do=vl('ao'); G=[[(0,0,2.75)]*8,[(1.6*math.cos(k*TAU/8),1.6*math.sin(k*TAU/8),2.2) for k in range(8)]]; L.luoi(G,do,1,kin=True); L.hop(0,0,.05,.9,.9,.7,vl('go','#a9794f',7))
# mau rieng cho the hien: 128 = giu nguyen; 0..15 chi so bang mau trong mo-hinh.js
