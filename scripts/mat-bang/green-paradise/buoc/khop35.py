import cv2,json,numpy as np,math
A='/home/claude/site/assets/'
im=cv2.imread(A+'images/articles/vinhome-green-paradise/35-1913.webp'); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
H=json.load(open(A+'tools/green-paradise-sa-ban/mat-bang.json'))['green-bay']['hop']
P=np.array([[h[0],540-h[1]] for h in H]); print(P.min(0),P.max(0))
m=((hsv[...,1]>110)&(hsv[...,2]>60)).astype(np.uint8); m[:, 1510:]=0; m[:120,:]=0
# bo dai bien
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
n,l,s,c=cv2.connectedComponentsWithStats(m); 
ys,xs=np.nonzero(m); print('mask',xs.min(),xs.max(),ys.min(),ys.max(),m.sum())
D=cv2.distanceTransform(1-m,cv2.DIST_L2,5); D=np.minimum(D,25)
# tham so: s (px/m), goc, tx, ty ; anh y xuong
from scipy.optimize import minimize
def tf(p,Q): 
    s,a,tx,ty=p; c_,s_=math.cos(a),math.sin(a); x=Q[:,0]*c_-Q[:,1]*s_; y=Q[:,0]*s_+Q[:,1]*c_; return s*x+tx,-s*y+ty
def f(p):
    x,y=tf(p,P); xi=np.clip(x,0,im.shape[1]-1).astype(int); yi=np.clip(y,0,im.shape[0]-1).astype(int); return D[yi,xi].mean()
best=None
sx=(xs.max()-xs.min())/(P[:,0].max()-P[:,0].min())
for k in np.linspace(.94,1.06,13):
    for a in np.radians([-3,-2,-1,0,1,2,3]):
        s=sx*k; x,y=tf((s,a,0,0),P); p=(s,a,(xs.min()+xs.max())/2-(x.min()+x.max())/2,(ys.min()+ys.max())/2-(y.min()+y.max())/2)
        v=f(p)
        if best is None or v<best[0]: best=(v,p)
print(best)
p=np.array(best[1])
for _ in range(4):
    r=minimize(lambda q:f(q*np.array([1,1,1,1])),p,method='Nelder-Mead',options=dict(initial_simplex=[p]+[p+d for d in np.diag([p[0]*.01,.01,6,6])],xatol=1e-6,fatol=1e-6,maxiter=2000)); p=r.x; print(r.fun,p)
print('deg',math.degrees(p[1]),'m/px',1/p[0]); json.dump(list(p),open('k35.json','w'))
o=im.copy()
x,y=tf(p,P)
for a,b in zip(x,y): cv2.circle(o,(int(a),int(b)),1,(0,0,255),-1)
cv2.imwrite('k35.jpg',o[350:1261,150:1450])
