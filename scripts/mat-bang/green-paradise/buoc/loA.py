from c2 import *
from scipy import ndimage as nd
A_=cv2.imread('KA.png'); mp=0.2595
hs=cv2.cvtColor(A_,cv2.COLOR_BGR2HSV); h,s,v=hs[...,0],hs[...,1],hs[...,2]
VANG=(h>22)&(h<33)&(s>110)&(v>200); TIM=(h>115)&(h<140)&(s>40)&(s<110)&(v>170); HONG=((h>165)|(h<4))&(s>70)&(s<150)&(v>215)
del hs,h,s,v; R=[]
for ten,m in(('LK',VANG),('SL',TIM),('DL',HONG)):
    m=m.astype(np.uint8); m[:4300]=0; m[:,13400:]=0
    m[5000:,:0]=0
    n,L,st,ce=cv2.connectedComponentsWithStats(m,connectivity=4)
    for i in range(1,n):
        x,y,w,hh,a=st[i]
        if a<450 or a>16000 or w>420 or hh>420: continue
        c,_=cv2.findContours((L[y:y+hh,x:x+w]==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea); ar=cv2.contourArea(c)
        if ar*mp*mp<55: continue
        q=c[:,0]+[x,y]; r=cv2.minAreaRect(q.astype(np.float32)); dien=ar/(r[1][0]*r[1][1]+1e-6); R.append((ten,ar*mp*mp,dien,r,q))
    print(ten,n,sum(r[0]==ten for r in R))
import pickle; pickle.dump(R,open('loA.pkl','wb'))
a=np.array([r[1] for r in R]); print(len(R),np.percentile(a,[1,10,50,90,99]))
o=A_.copy()
for t,ar,d,r,q in R: cv2.polylines(o,[np.int32(cv2.boxPoints(r))],True,(0,0,0) if d>.8 else (0,0,255),4)
cv2.imwrite('kt.jpg',cv2.resize(o[4700:9100,800:13000],None,fx=.16,fy=.16,interpolation=cv2.INTER_AREA))
cv2.imwrite('kt2.jpg',np.vstack([o[5300:6100,900:2900],o[7300:8100,8000:10000]]))
