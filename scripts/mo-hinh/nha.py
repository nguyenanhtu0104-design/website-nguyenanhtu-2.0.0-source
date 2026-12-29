"""Bo dung nha dung chung cho moi vung: mat dung theo o cua, thap tren da giac, nha thap tang, san vuon.
Toa do the gioi: x Dong, Y = 540 - y ban do. Da giac shapely, met."""
from bo import *
from shapely.geometry import box as hb
from shapely.geometry.polygon import orient
W=lambda y:540-y
def nha(x,y,w,h,xo): return affinity.translate(affinity.rotate(hb(-w/2,-h/2,w/2,h/2),xo,origin=(0,0)),x,W(y))
def truc(x,y,xo):
    """Ham doi (doc truc, ngang truc) sang the gioi; xo do nguoc chieu kim dong ho"""
    c,s=math.cos(rad(xo)),math.sin(rad(xo)); return lambda u,v:(x+u*c-v*s,W(y)+u*s+v*c)
def o_cua(M,ten,w,H,tuong,kinh,khung=None,cw=.6,z0=.75,z1=None,gom=None,day=False,**kw):
    """O cua so: tuong phang, kinh lui, be cua; gom = mau gioi tang"""
    L=M.p(ten,**kw); z1=z1 or H-.55; a=w/2; b=w*cw/2; k=khung if khung is not None else tuong
    L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),tuong); L.tu((-b,-.03,z0),(b,-.03,z0),(b,-.03,z1),(-b,-.03,z1),kinh,.85)
    L.hop(0,-.1,z0-.16,2*b+.2,.3,.16,k); L.tu((-.05,-.06,z0),(.05,-.06,z0),(.05,-.06,z1),(-.05,-.06,z1),k)
    if gom is not None: L.hop(0,-.09,H-.32,w,.24,.32,gom)
    return L
def o_ban(M,ten,w,H,tuong,kinh,san,lan,sau=1.25,ben=None,cay=None,**kw):
    """O ban cong: cua kinh cao, san dua ra, lan can, vach ben"""
    L=M.p(ten,**kw); a=w/2
    L.tu((-a,.05,0),(a,.05,0),(a,.05,H),(-a,.05,H),tuong,.7); L.tu((-a*.86,.02,.1),(a*.8,.02,.1),(a*.8,.02,H-.6),(-a*.86,.02,H-.6),kinh,.75)
    L.hop(0,-sau/2,-.12,w,sau,.24,san,day=True); L.tu((-a,-sau,.12),(a,-sau,.12),(a,-sau,1.1),(-a,-sau,1.1),lan); L.hop(0,-sau,1.08,w,.07,.06,san)
    if ben is not None: L.hop(-a,-sau/2,.1,.16,sau,H-.2,ben)
    if cay is not None: L.hop(.1,-sau+.3,.12,w*.8,.5,.85,cay)
    return L
def o_kinh(M,ten,w,H,kinh,dam,**kw):
    """O vach kinh van phong"""
    L=M.p(ten,**kw); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),kinh); L.tu((-a,-.03,H-.75),(a,-.03,H-.75),(a,-.03,H),(-a,-.03,H),dam,.9)
    L.hop(-a,-.08,0,.09,.16,H,dam); return L
def canh(poly,min_=1.0):
    P=orient(poly,1.0); 
    for vong in(P.exterior,*P.interiors):
        c=list(vong.coords)
        for A,B in zip(c,c[1:]):
            d=math.hypot(B[0]-A[0],B[1]-A[1])
            if d>=min_: yield A,B,d,math.atan2(B[1]-A[1],B[0]-A[0])
def thap(M,poly,z0,n,H,chon,rong=3.3,mai=None,vien=None,che=None,vien_cao=1.1,goc=None):
    """Thap: chon(i canh, k o, nk, f tang, n, goc do) -> ten mo-dun, danh sach, hoac None. che: vung da co khoi cao hon"""
    S=M.p('than')
    for g in(getattr(poly,'geoms',None) or [poly]):
        for i,(A,B,d,a) in enumerate(canh(g)):
            ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; nk=max(1,round(d/rong)); s=d/nk/rong; gd=math.degrees(a)%360
            for k in range(nk):
                t=(k+.5)*d/nk; X,Y=A[0]+ux*t,A[1]+uy*t
                if che is not None and che.contains(Point(X+nx*.6,Y+ny*.6)): continue
                for f in range(n):
                    q=chon(i,k,nk,f,n,gd)
                    for ten in(q if isinstance(q,(list,tuple)) else [q]):
                        if ten: M.dat(ten,X,Y,z0+f*H,a,(s,1,1))
            if goc is not None: S.hop(*A,z0,.55,.55,n*H,goc,a)
        z=z0+n*H; S.phang(g,z+.02,mai if mai is not None else M.vl('sanMai','#8f8b83'),.9)
        if vien is not None:
            S.vach(g.buffer(.18,join_style=2),z-.35,z+vien_cao,vien); S.vach(g.buffer(-.25,join_style=2),z,z+vien_cao,vien,.75); S.phang(g.buffer(.18,join_style=2).difference(g.buffer(-.25,join_style=2)),z+vien_cao,vien)
def tum(M,poly,z,mat,ty=.25,h=3.2):
    """Tum thang may va hop ky thuat tren mai"""
    r=poly.minimum_rotated_rectangle; c=r.centroid; e=max(canh(r),key=lambda q:q[2]); L=e[2]; b=r.area/L; S=M.p('than')
    S.hop(c.x,c.y,z,L*ty,b*.42,h,mat,e[3]); S.hop(c.x+math.cos(e[3])*L*.3,c.y+math.sin(e[3])*L*.3,z,L*.12,b*.3,h*.55,mat,e[3])
def de_shop(M,poly,z0,z1,tuong,rng,shop_mat,rong=6,mai=None,vien=None,ngang=None):
    """Khoi de thuong mai: tu kinh co anh, tru, gio mai"""
    S=M.p('than')
    for g in(getattr(poly,'geoms',None) or [poly]):
        for A,B,d,a in canh(g,1.5):
            ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; n=max(1,round(d/rong)); at=lambda t,o:(A[0]+ux*t+nx*o,A[1]+uy*t+ny*o)
            S.tu((*A,z0),(*B,z0),(*B,z1),(*A,z1),tuong,.8)
            for k in range(n):
                u0,v0,u1,v1=shop(int(rng.integers(0,8))); p,q=at(k*d/n+.45,.06),at((k+1)*d/n-.45,.06); zt=min(z1-.7,z0+4.4)
                S.tu((*p,z0+.25),(*q,z0+.25),(*q,zt),(*p,zt),shop_mat,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]); S.hop(*at(k*d/n,.25),z0,.7,.7,z1-z0,tuong,a)
            if ngang is not None: S.hop(*at(d/2,.45),min(z1-.6,z0+4.6),d,1.1,.4,ngang,a,day=True)
        S.phang(g,z1,mai if mai is not None else tuong)
        if vien is not None: S.vach(g.buffer(.35,join_style=2),z1-.5,z1+.95,vien); S.vach(g.buffer(.05,join_style=2),z1,z1+.95,vien,.8); S.phang(g.buffer(.35,join_style=2).difference(g.buffer(.05,join_style=2)),z1+.95,vien)
def rai_cay(M,vung,n,rng,cao=(4,7),z=.1,tranh=None,ten=('cay','cay2')):
    x0,y0,x1,y1=vung.bounds; k=dem=0
    while dem<n and k<n*40:
        k+=1; p=Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
        if vung.contains(p) and(tranh is None or not tranh.contains(p)): M.dat(ten[dem%len(ten)],p.x,p.y,z,rng.uniform(0,6),rng.uniform(*cao)); dem+=1
def hang_cay(M,duong,buoc,rng,cao=(5,8),z=.1,tranh=None,ten=('cay','cay2')):
    L=duong if hasattr(duong,'interpolate') else LineString(duong)
    for k in range(int(L.length/buoc)):
        p=L.interpolate((k+.5)*buoc)
        if tranh is None or not tranh.contains(p): M.dat(ten[k%len(ten)],p.x,p.y,z,k*1.7,rng.uniform(*cao))
def ho(M,poly,z,da,nuoc):
    S=M.p('than'); S.khoi(poly.buffer(.7),z-.1,z+.12,da); S.phang(poly,z+.16,nuoc)
