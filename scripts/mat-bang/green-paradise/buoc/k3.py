import cv2,json,numpy as np,math
from scipy.optimize import least_squares
A='/home/claude/site/assets/'
im=cv2.imread(A+'images/articles/vinhome-green-paradise/35-1913.webp').astype(int)
H=json.load(open(A+'tools/green-paradise-sa-ban/mat-bang.json'))['green-bay']['hop']
leg={'CH34':147,'CH25':180,'CH31':213,'CH26':246,'CH30':279,'CH28':312,'CH29':346,'CH05':379,'CH19':412,'CH14':446,'CH20':479,'CH21':512,'CH24':545,'CH42':579,'CH56':612,'CHX':682}
k=1913/1900; cols={c:im[int(y*k),int(1812*k)] for c,y in leg.items()}
names=list(leg); d=np.stack([np.abs(im-cols[c]).sum(2) for c in names]); lab=d.argmin(0); ok=d.min(0)<70; ok[:,1510:]=False
DT={}
for i,c in enumerate(names):
    m=((lab==i)&ok).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2)))
    DT[c]=cv2.GaussianBlur(cv2.distanceTransform(1-m,cv2.DIST_L2,5),(0,0),1).astype(float); print(c,m.sum())
P=np.array([[h[0],540-h[1]] for h in H]); cl=np.array([h[9] for h in H]); cen=np.array([2400.,2000.]); sc=1300.
N=(P-cen)/sc
def basis(n,deg): return np.stack([n[:,0]**a*n[:,1]**b for a in range(deg+1) for b in range(deg+1-a)],1)
from scipy.ndimage import map_coordinates
def res(q,deg,cap,B):
    q=q.reshape(-1,2); xy=B@q; r=np.zeros(len(P))
    for c in DT:
        i=cl==c
        if i.any(): r[i]=map_coordinates(DT[c],[xy[i,1],xy[i,0]],order=1,mode='nearest')
    return np.minimum(r,cap)
# khoi tao affine: CH14 -> (1172,833); 0.5126 px/m dong, 0.45 bac
best=None
for sx in(.46,.49,.52):
  for sy in(.42,.45,.48):
    for a in(-.06,-.03,0,.03):
      for ox in(-40,0,40):
        q=np.zeros((3,2)) ; B=basis(N,1); # thu tu: 1, y, x
        A2=np.array([[sx,-a*sy],[-a*sx,-sy]])  # [x;y]=A2*[X;Y]
        q[2]=A2[:,0]*sc; q[1]=A2[:,1]*sc; q[0]=np.array([1172+ox,833])-A2@(np.array([3107.6,1668.6])-cen)
        v=res(q,1,60,B).mean()
        if best is None or v<best[0]: best=(v,q.copy(),(sx,sy,a,ox))
print(best[0],best[2]); q=best[1]
def up(q,d0,d1):
    ks=[(a,b) for a in range(d0+1) for b in range(d0+1-a)]; k2=[(a,b) for a in range(d1+1) for b in range(d1+1-a)]; o=np.zeros((len(k2),2))
    for i,t in enumerate(ks): o[k2.index(t)]=q[i]
    return o
for d0,deg,cap in((1,1,60),(1,1,30),(1,2,30),(2,3,20),(3,4,12),(4,6,10)):
    q=up(q,d0,deg); B=basis(N,deg); r=least_squares(lambda z:res(z,deg,cap,B),q.ravel(),x_scale=1,diff_step=1e-4,max_nfev=60); q=r.x.reshape(-1,2); v=res(q,deg,999,B); print(deg,v.mean(),np.percentile(v,[50,90,97]))
np.savez('warp35.npz',q=q,deg=deg,cen=cen,sc=sc)
o=im.astype(np.uint8).copy()
R=[]
for h in H:
    X,Y=h[0],540-h[1]; t=math.radians(h[4]); R+= [(X+u*h[2]/2*math.cos(t)-v*h[3]/2*math.sin(t),Y+u*h[2]/2*math.sin(t)+v*h[3]/2*math.cos(t)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
xy=basis((np.array(R)-cen)/sc,deg)@q
o=cv2.resize(o,None,fx=2,fy=2)
for i in range(0,len(xy),4): cv2.polylines(o,[(xy[i:i+4]*2).astype(int)],True,(0,0,0),1)
cv2.imwrite('k35.jpg',o[900:2400,300:2800])
