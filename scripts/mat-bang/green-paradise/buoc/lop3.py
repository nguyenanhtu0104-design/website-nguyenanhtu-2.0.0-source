"""lop2 + san golf, VinWonders, cong vien ve -> lop3.npz (r lop toan khu, G lop golf, V mau VinWonders da lam min)"""
from vung2 import *
from scipy import ndimage as nd
z=np.load('lop2.npz'); r=z['r']; X0,Y0=z['goc']; h_,w_=r.shape; T=cv2.imread('T.png')[Y0:Y0+h_,X0:X0+w_]; trong=z['trong']>0
def vg(P): m=np.zeros((h_,w_),np.uint8); cv2.fillPoly(m,[np.int32(np.array(P)-[X0,Y0])],1); return m>0
gm,vm=vg(GOLF),vg(VW)
hs=cv2.cvtColor(T,cv2.COLOR_BGR2HSV); xh=((hs[...,0]>32)&(hs[...,0]<75)&(hs[...,1]>75)).astype(np.float32); den=cv2.boxFilter(xh,-1,(41,41)); 
cv=(den>.42)&~gm&~vm&trong&(r!=8)&(r!=1)&(r!=15)&(r!=11); cv=nd.binary_opening(nd.binary_closing(cv,iterations=6),iterations=8); L,n=nd.label(cv); s=nd.sum(cv,L,range(1,n+1)); cv=np.isin(L,[i+1 for i in range(n) if s[i]>2500]); print('cong vien',cv.sum()*.94/1e4,'ha')
r=r.copy(); r[cv]=16; del xh,den
# golf
k=np.ones((5,5),np.uint8); g=T.copy(); y0,y1=np.nonzero(gm.any(1))[0][[0,-1]]; x0,x1=np.nonzero(gm.any(0))[0][[0,-1]]; g=g[y0:y1+1,x0:x1+1]; m=gm[y0:y1+1,x0:x1+1]
h=cv2.cvtColor(g,cv2.COLOR_BGR2HSV); chu=(g.max(2)<75)|((h[...,2]>232)&(h[...,1]<45))|((h[...,0]>170)|(h[...,0]<9))&(h[...,1]>70)      # chu den, net trang, cham do
chu=cv2.dilate(chu.astype(np.uint8),np.ones((3,3)))>0; ix=nd.distance_transform_edt(chu,return_distances=False,return_indices=True); g=g[ix[0],ix[1]]; g=cv2.medianBlur(g,7); h=cv2.cvtColor(g,cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
G=np.full(m.shape,1,np.uint8)                       # 1 rough 2 fairway 3 green/tee 4 cay 5 cat 6 nuoc 7 duong
G[(V>195)&(H>30)&(H<46)&(S>70)]=2; G[(V>236)&(H>34)&(S>95)]=3; G[(V<118)]=4; G[(S<45)&(V>165)]=5; G[(H>97)&(H<118)&(S>45)&(V>170)]=6
G=cv2.medianBlur(G,5)
def bo(i,a):
    n,L,st,_=cv2.connectedComponentsWithStats((G==i).astype(np.uint8),connectivity=4); x=np.nonzero(st[:,4]<a)[0]; b=np.zeros(n,bool); b[x]=1; b[0]=0; q=b[L]; G[q]=0
for i,a in((5,30),(6,500),(4,60),(3,60),(2,250)): bo(i,a)
# bunker dai manh = duong xe dien
n,L,st,_=cv2.connectedComponentsWithStats((G==5).astype(np.uint8)); 
for i in range(1,n):
    q=L==i if st[i,4]>400 else None
    if q is not None and st[i,4]/(st[i,2]*st[i,3])<.12: G[q]=7
ix=nd.distance_transform_edt(G==0,return_distances=False,return_indices=True); G=G[ix[0],ix[1]]; G=cv2.medianBlur(G,5); G[~m]=0; print('golf',np.bincount(G.ravel()))
C=np.array([(0,0,0),(110,150,70),(180,205,110),(150,230,120),(45,75,35),(240,225,180),(110,170,220),(150,150,150)],np.uint8)
cv2.imwrite('l4.jpg',cv2.resize(C[G][...,::-1],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA))
# VinWonders: lam min
a,b=np.nonzero(vm.any(1))[0][[0,-1]]; c,d=np.nonzero(vm.any(0))[0][[0,-1]]; v=T[a:b+1,c:d+1]; mv=vm[a:b+1,c:d+1]; v=cv2.medianBlur(v,3); v=cv2.bilateralFilter(v,9,40,5); np.savez_compressed('lop3.npz',r=r,G=G,gk=[y0,x0],V=v,mv=mv,vk=[a,c],goc=[X0,Y0]); cv2.imwrite('l5.jpg',cv2.resize(v,None,fx=.9,fy=.9))
