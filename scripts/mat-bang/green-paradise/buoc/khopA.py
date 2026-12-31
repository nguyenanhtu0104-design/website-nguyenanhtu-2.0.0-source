import json,cv2,numpy as np,math
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates
A='/home/claude/site/assets/'; im=cv2.imread(A+'images/articles/vinhome-green-paradise/09-2048.webp'); hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(int); h,s,v=hs[...,0],hs[...,1],hs[...,2]
M={'LK':(h>18)&(h<28)&(s>85)&(v>190),'SL':(h>112)&(h<150)&(s>28)&(v>130)&(v<215),'DL':((h>165)|(h<5))&(s>70)&(v>190)}
box=np.zeros(h.shape,bool); box[590:770,470:900]=1; DT={}
for k,m in M.items(): m=(m&box).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2))); print(k,m.sum()); DT[k]=cv2.GaussianBlur(cv2.distanceTransform(1-m,cv2.DIST_L2,5),(0,0),.7).astype(float)
H=json.load(open('cu.json'))['mb']['haven-bay']['hop']; P=np.array([[q[0],540-q[1]] for q in H]); L=np.array([q[10] for q in H]); print({k:(L==k).sum() for k in set(L)})
C=P.mean(0); N=(P-C)/1500
def f(z,cap,N=N): 
    B=np.c_[np.ones(len(N)),N]; xy=B@z.reshape(3,2); r=np.zeros(len(N))
    for k in DT: i=L==k; r[i]=map_coordinates(DT[k],[xy[i,1],xy[i,0]],order=1,mode='nearest')
    return np.minimum(r,cap)
b=None
for s_ in(6.9,7.2,7.5,7.8):
  for cx in range(560,760,5):
    for cy in range(620,740,5):
        z=np.array([cx,cy,1500/s_,0,0,-1500/s_]); q=f(z,25).mean()
        if b is None or q<b[0]: b=(q,z,s_)
print(b[0],b[1],b[2]); z=b[1]
for cap in(25,10,5): z=least_squares(lambda t:f(t,cap),z,diff_step=1e-4,x_scale=[5,5,5,5,5,5]).x
r=f(z,99); print('lech px',r.mean(),np.percentile(r,[50,90]),z, 'm/px',1500/math.hypot(z[2],z[3]),1500/math.hypot(z[4],z[5])); np.savez('A.npz',z=z,C=C)
o=cv2.resize(im[560:800,440:960],None,fx=3.5,fy=3.5,interpolation=cv2.INTER_CUBIC); xy=np.c_[np.ones(len(N)),N]@z.reshape(3,2)
for (x,y) in xy: cv2.circle(o,(int((x-440)*3.5),int((y-560)*3.5)),2,(0,0,0),-1)
cv2.imwrite('kt.jpg',o)
