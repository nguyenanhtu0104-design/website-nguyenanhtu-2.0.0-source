"""Dinh vi lai Green Paradise: anh 09 -> he sa ban (dong dang), sa ban cu -> 09 (SIFT + da thuc), 35 -> 09"""
import cv2,json,numpy as np,math
from scipy.optimize import least_squares
A='/home/claude/site/assets/'; I=A+'images/articles/vinhome-green-paradise/'
def sim(P,Q,w=None):
    P=np.array(P,float);Q=np.array(Q,float); a=[];b=[]
    for (x,y),(X,Y) in zip(P,Q): a+=[[x,y,1,0],[-y,x,0,1]]; b+=[X,Y]    # y anh xuong
    # X= a x + b y + c ; Y = b x - a y + d
    a=[];b=[]
    for (x,y),(X,Y) in zip(P,Q): a+=[[x,y,1,0],[-y,x,0,1]]; b+=[X,Y]
    s,*_=np.linalg.lstsq(np.array(a),np.array(b),rcond=None); return s
ap=lambda s,P:np.c_[s[0]*P[:,0]+s[1]*P[:,1]+s[2], s[1]*P[:,0]-s[0]*P[:,1]+s[3]]
M=[((198,652),(-7120,-428)),((1470,211),(2331,2743)),((1040,590),(-850,0)),((1080,545),(-600,400)),((1180,490),(100,650)),((1863,837),(5120,-2090)),((1742,647),(4420,-230)),((1779,800),(4420,-1760)),((1150,635),(0,-400)),((1100,890),(-485,-2190))]
# do lai: Esri polyline (he sa ban)
S9=sim([m[0] for m in M],[m[1] for m in M]); r=ap(S9,np.array([m[0] for m in M],float))-np.array([m[1] for m in M]); print('s',math.hypot(S9[0],S9[1]),'goc',math.degrees(math.atan2(S9[1],S9[0]))); print(np.round(r))
# phoi-canh -> 09
pc=cv2.imread(A+'tools/green-paradise-sa-ban/phoi-canh.webp',0); a9=cv2.imread(I+'09-2048.webp',0); a92=cv2.resize(a9,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
s=cv2.SIFT_create(40000,contrastThreshold=.015); k1,d1=s.detectAndCompute(pc,None); k2,d2=s.detectAndCompute(a92,None)
m=[u for u,v in cv2.BFMatcher().knnMatch(d1,d2,k=2) if u.distance<.75*v.distance]; P=np.float64([k1[i.queryIdx].pt for i in m]); Q=np.float64([k2[i.trainIdx].pt for i in m])/2
H,I0=cv2.estimateAffine2D(P,Q,ransacReprojThreshold=25,maxIters=20000); k=I0.ravel()>0; P,Q=P[k],Q[k]; print('khop',len(m),k.sum())
Pm=np.c_[-677.3-6610.3+P[:,0]*3.5+0, 672.8+3275.9-P[:,1]*3.5]    # he sa ban cu X,Y
def basis(n,deg): return np.stack([n[:,0]**a*n[:,1]**b for a in range(deg+1) for b in range(deg+1-a)],1)
C=np.array([-700.,-130.]);sc=6600.
for it in range(4):
    B=basis((Pm-C)/sc,7); c,*_=np.linalg.lstsq(B,Q,rcond=None); e=np.hypot(*(B@c-Q).T); print(len(e),np.percentile(e,[50,90,99])); k=e<max(1.0,np.percentile(e,50)*4); Pm,Q=Pm[k],Q[k]
cu9=lambda X:basis((np.array(X,float)-C)/sc,7)@c
# 35 -> 09 qua lo Vinh Ngoc
w=np.load('warp35.npz'); qq,deg,cen,s2=w['q'],int(w['deg']),w['cen'],float(w['sc'])
cu35=lambda X:basis((np.array(X,float)-cen)/s2,deg)@qq
HB=json.load(open(A+'tools/green-paradise-sa-ban/mat-bang.json'))['green-bay']['hop']; X=np.array([[h[0],540-h[1]] for h in HB])
T,_=cv2.estimateAffinePartial2D(cu35(X),cu9(X),ransacReprojThreshold=2); print('35->09',T, math.hypot(T[0,0],T[1,0]),'ngoai',np.percentile(np.hypot(*((cu35(X)@T[:,:2].T+T[:,2])-cu9(X)).T),[50,90,99]))
np.savez('dv.npz',S9=S9,c=c,C=C,sc=sc,T=T)
# ve kiem: anh 09 canh len ve tinh
import ve
def chong(X0,Y0,X1,Y1,z,mpp,out,al=.45):
    v=ve.anh(X0,Y0,X1,Y1,z,mpp).astype(float); W_,H_=v.shape[1],v.shape[0]
    im=cv2.imread(I+'09-2048.webp').astype(np.float32)
    gx,gy=np.meshgrid(X0+(np.arange(W_)+.5)*mpp,Y1-(np.arange(H_)+.5)*mpp); a,b,cc,d=S9; D=a*a+b*b; dx,dy=gx-cc,gy-d
    x=((a*dx+b*dy)/D).astype(np.float32); y=((b*dx-a*dy)/D).astype(np.float32)
    p=cv2.remap(im,x,y,cv2.INTER_LINEAR,borderValue=(255,255,255))
    g=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_BGR2GRAY); 
    o=v*(1-al)+p*al; cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8))
if __name__=='__main__': chong(-7400,-2800,5800,4000,15,6.6,'ch.jpg')
