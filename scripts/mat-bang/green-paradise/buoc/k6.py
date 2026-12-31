exec(open('k5.py').read().split("# khop:")[0])
from scipy.optimize import minimize
c=cv2.imread(I+'04-2048.webp'); hc=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); w4=((hc[...,0]>94)&(hc[...,0]<112)&(hc[...,1]>120)&(hc[...,2]>170)).astype(np.float32); cv2.imwrite('w4.png',w4*255)
T4=cv2.GaussianBlur(w4,(0,0),2); H,W=w4.shape; f35=w35.astype(np.float32)
val=np.zeros_like(f35); val[540:1200,180:1330]=1   # chi vung Vinh Ngoc
def warp(p,s=2):
    k,t,x,y=p; q=k*math.sin(t); r=k*math.cos(t); M=np.float32([[r,-q,x],[q,r,y]]); return cv2.GaussianBlur(cv2.warpAffine(f35,M,(W,H)),(0,0),s),cv2.warpAffine(val,M,(W,H))
def f(p): u,v=warp(p); m=v>.5; return float(((u-T4)[m]**2).mean())
k=1.2308; p=np.array([k,0,1587-1172*k,938-833*k]); print(f(p))
for _ in range(4):
    r=minimize(f,p,method='Nelder-Mead',options=dict(initial_simplex=[p]+[p+d for d in np.diag([.02,.01,12,12])],xatol=1e-5,fatol=1e-8)); p=r.x
print(r.fun,p); u,v=warp(p); o=np.zeros((H,W,3),np.uint8); o[...,2]=T4*255; o[...,1]=u*255; cv2.imwrite('k6.jpg',cv2.resize(o,None,fx=.7,fy=.7))
k,t,x,y=p; M=np.array([[k*math.cos(t),-k*math.sin(t),x],[k*math.sin(t),k*math.cos(t),y],[0,0,1]]); N=np.array([[.2304,0,1176.24],[0,.2304,177.37],[0,0,1]]); Q=N@M; np.save('T35.npy',Q); print(Q, math.hypot(Q[0,0],Q[1,0])*7.3894)
