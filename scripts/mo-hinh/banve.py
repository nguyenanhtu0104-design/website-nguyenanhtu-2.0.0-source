"""Dung thap tu mat bang tang: dat ban ve vao vi tri that, dat tung cua so, tung ban cong dung cho.
Ban ve: met, x phai, y xuong. Goc g (do, nguoc kim) la huong truc x ban ve tren the gioi."""
from nha import *
class BanVe:
    def __init__(s,M,tam,g): s.M,s.tam,s.g=M,tam,rad(g); s.c,s.s=math.cos(s.g),math.sin(s.g)
    def F(s,p): x,y=p; return (s.tam[0]+x*s.c+y*s.s, W(s.tam[1]-x*s.s+y*s.c))
    def nguoc(s,m): dx,dy=m[0]-s.tam[0],W(m[1])-s.tam[1]; return dx*s.c-dy*s.s,dx*s.s+dy*s.c
    def P(s,V): return orient(Polygon([s.F(p) for p in V]).buffer(0))
    def huong(s,a):
        """phap tuyen ngoai cua canh (goc a) trong he ban ve: 'x+','x-','y+','y-'"""
        nx,ny=math.sin(a),-math.cos(a); q=(nx*s.c+ny*s.s, -(-nx*s.s+ny*s.c)); return ('x+' if q[0]>0 else 'x-') if abs(q[0])>abs(q[1]) else ('y+' if q[1]>0 else 'y-')
    def khoet(s,V,ban):
        """V: duong bao; ban: ds (hinh chu nhat ban ve x0,y0,x1,y1, huong mo). Tra ve tuong da khoet va ds o ban cong (tam canh trong, rong, sau, goc)"""
        T=s.P(V); o=[]
        for x0,y0,x1,y1,h in ban:
            e=.5; R={'y-':(x0,y0-e,x1,y1),'y+':(x0,y0,x1,y1+e),'x-':(x0-e,y0,x1,y1),'x+':(x0,y0,x1+e,y1)}[h]; T=T.difference(s.P([(R[0],R[1]),(R[2],R[1]),(R[2],R[3]),(R[0],R[3])]))
            m={'y-':((x0+x1)/2,y1),'y+':((x0+x1)/2,y0),'x-':(x1,(y0+y1)/2),'x+':(x0,(y0+y1)/2)}[h]; r=(x1-x0,y1-y0) if h[0]=='y' else (y1-y0,x1-x0); a=s.g+{'y+':0,'x+':math.pi/2,'y-':math.pi,'x-':-math.pi/2}[h]; o.append((s.F(m),*r,a,h))
        return orient(max(getattr(T,'geoms',[T]),key=lambda q:q.area)),o
    def cua(s,ds,ten,tang,Z,nho=None,nguong=1.0):
        """ds: (x,y,rong,huong) tam cua tren mat tuong"""
        for x,y,w,h in ds:
            a=s.g+{'y+':0,'x+':math.pi/2,'y-':math.pi,'x-':-math.pi/2}[h]; p=s.F((x,y))
            for f in tang: s.M.dat(nho if nho and w<nguong else ten,*p,Z(f),a,(w,1,1))
def mo_cua(M,ten,z0,z1,KINH,KHUNG,doi=True):
    L=M.p(ten); L.tu((-.5,-.05,z0),(.5,-.05,z0),(.5,-.05,z1),(-.5,-.05,z1),KINH,.95)
    for a,b in((z0-.05,z0+.02),(z1-.02,z1+.05)): L.hop(0,-.06,a,1.02,.12,b-a,KHUNG)
    for x in((-.5,.5)+((-.17,) if doi else ())): L.tu((x-.018,-.1,z0),(x+.018,-.1,z0),(x+.018,-.1,z1),(x-.018,-.1,z1),KHUNG)
    if doi: L.tu((-.5,-.09,z0+.55),(-.17,-.09,z0+.55),(-.17,-.09,z0+.61),(-.5,-.09,z0+.61),KHUNG)
def mo_ban(M,ten,H,KINH,TUONG,SAN,LAN,LAM,san=True):
    L=M.p(ten); L.tu((-.5,0,.05),(.5,0,.05),(.5,0,2.65),(-.5,0,2.65),KINH,.8); L.tu((-.5,-.005,2.65),(.5,-.005,2.65),(.5,-.005,H),(-.5,-.005,H),TUONG,.7)
    for x in(-.25,0,.25): L.tu((x-.012,-.02,.05),(x+.012,-.02,.05),(x+.012,-.02,2.65),(x-.012,-.02,2.65),LAM)
    if san: L.hop(0,-.5,-.22,1,1,.24,SAN,day=True)
    L.hop(0,-.99,1.05,1,.03,.05,LAM); L.tu((-.5,-.985,.05),(.5,-.985,.05),(.5,-.985,1.05),(-.5,-.985,1.05),LAN)
def vom(S,A,a,d,z,cao,mat,day=.7,buoc=6.5):
    """hang vom cuon tren mai doc canh dai d tu A huong a"""
    m=max(1,round(d/buoc)); w=d/m; r=w/2-.55
    for k in range(m):
        c=(k+.5)*w; G=[];K=[]
        for t in np.linspace(0,math.pi,11):
            e=c-math.cos(t)*r; zc=z+(cao-.9)*math.sin(t)**.75; q=lambda o,zz:(A[0]+math.cos(a)*e-math.sin(a)*o*-1,A[1]+math.sin(a)*e-math.cos(a)*o,zz); G.append([q(0,zc),q(0,z+cao)]); K.append([q(-day,zc),q(0,zc)])
        G2=[[(p[0]-math.sin(a)*day,p[1]+math.cos(a)*day,p[2]) for p in g[::-1]] for g in G]; S.luoi(G,mat); S.luoi(G2,mat); S.luoi(K,mat,.7)
        for e in(c-w/2+.275,c+w/2-.275): S.hop(A[0]+math.cos(a)*e-math.sin(a)*day/2,A[1]+math.sin(a)*e+math.cos(a)*day/2,z,.55,day,cao,mat,a)
    S.hop(A[0]+math.cos(a)*d/2-math.sin(a)*day/2,A[1]+math.sin(a)*d/2+math.cos(a)*day/2,z+cao-.05,d,day,.2,mat,a)
