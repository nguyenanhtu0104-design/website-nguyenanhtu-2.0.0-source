import cv2,numpy as np,json,math
from chieu import *
from scipy import ndimage as nd
I=A+'images/articles/vinhome-green-paradise/'
BX0,BY0,BX1,BY1=700,150,3700,3500; W,H=BX1-BX0,BY1-BY0       # 1 m/px
im=cv2.imread(I+'35-1913.webp'); im[:,1503:]=(238,253,254); im[150*0:0]=0
q=np.float32([[0,0],[1000,0],[0,1000]]); d=p35(q); M=cv2.getAffineTransform(q,np.float32([(x-BX0,BY1-y) for x,y in d]))
b=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderValue=(238,253,254)); cv2.imwrite('b35.png',b)
hop=json.load(open('mb.json'))['green-bay']['hop']
def goc(h,k=1.,e=0):
    t=math.radians(h[4]); X,Y=h[0],540-h[1]; return [(X+u*(h[2]*k/2+e)*math.cos(t)-v*(h[3]*k/2+e)*math.sin(t),Y+u*(h[2]*k/2+e)*math.sin(t)+v*(h[3]*k/2+e)*math.cos(t)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
px=lambda P:np.int32(np.round(np.c_[np.array(P)[:,0]-BX0,BY1-np.array(P)[:,1]]))
lo=np.zeros((H,W),np.uint8); [cv2.fillPoly(lo,[px(goc(h))],1) for h in hop]
B=b.astype(int); bl=cv2.GaussianBlur(b,(0,0),1.2).astype(int)
nuoc=(bl[...,0]>bl[...,2]+4)&(bl.min(2)>195)&(bl.max(2)<246); 
cv_=cv2.cvtColor(bl.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(int)
park=(cv_[...,0]>32)&(cv_[...,0]<52)&(cv_[...,1]>45)&(cv_[...,1]<110)&(cv_[...,2]>185)&(lo==0)
bien=(cv_[...,0]>10)&(cv_[...,0]<24)&(cv_[...,1]>60)&(cv_[...,2]>235)&(lo==0)
nuoc=nd.binary_opening(nd.binary_closing(nuoc,iterations=4),iterations=2)&(lo==0); park=nd.binary_opening(nd.binary_closing(park,iterations=3),iterations=3); bien=nd.binary_opening(bien,iterations=8)
xam=B.min(2); vach=(xam<228)|nuoc|(lo>0)|park|bien
L,n=nd.label(~vach); s=nd.sum(~vach,L,range(1,n+1)); od=np.argsort(-s)[:60]; print([(int(k)+1,int(s[k])) for k in od[:60]])
rng=np.random.default_rng(3); C=rng.integers(60,255,(n+1,3)); C[0]=0; o=C[L].astype(np.uint8)
for k in range(n):
    if s[k]<600: pass
o[nuoc]=(230,160,60); o[park]=(60,160,60); o[lo>0]=(40,40,200); o[bien]=(120,200,240)
for k in od[:60]:
    cy,cx=nd.center_of_mass(L==k+1); cv2.putText(o,str(k+1),(int(cx),int(cy)),0,.9,(0,0,0),3)
cv2.imwrite('nb.jpg',cv2.resize(o,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
np.savez_compressed('nb.npz',L=L,nuoc=nuoc,park=park,bien=bien,lo=lo)
