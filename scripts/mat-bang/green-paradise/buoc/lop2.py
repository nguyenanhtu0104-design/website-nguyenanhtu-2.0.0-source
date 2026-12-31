"""Tach lop tong mat bang A0 (T.png, 0,97 m/px) -> lop2.npz"""
import cv2,numpy as np,math
from ranh9 import R9
X0,Y0,X1,Y1=150,1750,13150,6600
T=cv2.imread('T.png')[Y0:Y1,X0:X1]; h_,w_=T.shape[:2]
T9=np.load('T9.npy'); M=cv2.invertAffineTransform(T9.astype(float)); R=np.array(R9,float)@M[:,:2].T+M[:,2]-[X0,Y0]
trong=np.zeros((h_,w_),np.uint8); cv2.fillPoly(trong,[np.int32(R)],1)
# che nhan vang, huy hieu so
HOP=[(6302,4150,7065,4372),(6862,3678,7430,3862),(6715,3912,7210,4096),(5606,4452,6105,4735),(6137,4452,6640,4735),(7815,3262,8632,3474)]
HH=[(1143,4622),(1837,5276),(2385,4907),(2346,5114),(2499,4381),(2058,5679),(5700,3143),(6086,3535),(6413,3467),(6566,3477),(6120,3780),(6058,3858),(6654,3440),(6443,3775),(7092,2705),(6938,5757),(10082,3811),(9986,3988),(12431,5130),(12798,5365),(4400,3658),(8227,3685),(8227,2627),(3118,6098)]
an=np.zeros((h_,w_),np.uint8)
for a,b,c,d in HOP: cv2.rectangle(an,(a-X0-8,b-Y0-8),(c-X0+8,d-Y0+8),1,-1)
for x,y in HH: cv2.circle(an,(x-X0,y-Y0),41,1,-1)
b_,g_,r_=[T[...,i] for i in range(3)]; dam=((r_<60)&(g_<115)&(g_>50)&(b_>35)).astype(np.uint8); an|=cv2.dilate(dam,np.ones((5,5),np.uint8)); 
mx,mn=T.max(2),T.min(2); d=(mx-mn); net=((mx<205)&(d<45)).astype(np.uint8)
hs=cv2.cvtColor(T,cv2.COLOR_BGR2HSV); H,S=hs[...,0],hs[...,1]; mau=(d>9)&(an==0)
box=lambda m,k:cv2.boxFilter(m.astype(np.float32),-1,(k,k))
co=1-an.astype(np.float32); nen=np.maximum(box(co*(1-net),9),.05)
def md(m,k=9): return box(m&(net==0),k)/nen
K={}
nc=(H>=100)&(H<=111)&(S>22)&(b_>225); K['nuoc']=(md(nc)>.8)
K['tim']=md((H>=112)&(H<=126)&(S>40))>.75; K['ks']=(md((H>=112)&(H<=118)&(S>60)&(b_>222))>.8)
K['kem']=md(mau&(H>=22)&(H<=34)&(S>14)&(S<75))>.33
K['cam']=md(mau&(H>=12)&(H<=20)&(S>35))>.42
K['cong']=md(mau&((H<=11)|(H>=175))&(S>12))>.38
K['bt']=(md(mau&(H>=140)&(H<=174)&(S>12))>.16)
K['vien']=md((H>=50)&(H<=62)&(S>85)&(g_<185))>.8
K['do']=md((H<=6)&(S>58)&(r_>248)&(g_>190)&(g_<205))>.85
K['ngoc']=md((H>=80)&(H<=90)&(S>50))>.85
K['tru']=md((H>=40)&(H<=48)&(S>40)&(S<60)&(g_>230))>.8
K['vang']=md((H>=23)&(H<=30)&(S>110)&(r_>220))>.6
K['hong']=md(((H>=168)|(H<=1))&(S>75)&(r_>225))>.6
K['xam']=md((d<=9)&(mx>=205)&(mx<226))>.55
trangm=((mn>246)&(net==0)); K['duong']=(cv2.erode((~mau|(d<14)).astype(np.uint8),np.ones((5,5)))>0)&(md(trangm,7)>.62)&(md(mau&(d>14),7)<.12)
ten=['','nuoc','tim','ks','kem','cam','cong','bt','vien','do','ngoc','tru','vang','hong','xam','duong']
mk=np.zeros((h_,w_),np.int32)
for i in(15,14,6,4,5,7,2,3,9,10,11,12,13,8,1): mk[K[ten[i]]&(an==0)&(net==0)]=i
# bo moc vun
for i in range(1,16):
    n,L,st,_=cv2.connectedComponentsWithStats((mk==i).astype(np.uint8),connectivity=4); nho=np.nonzero(st[:,4]<(60 if i!=15 else 25))[0]; bo=np.zeros(n,bool); bo[nho]=1; bo[0]=0; mk[bo[L]]=0
del K,nen,co
anh=np.repeat(((net>0)*255).astype(np.uint8)[...,None],3,2); cv2.watershed(anh,mk); mk[mk<0]=0
r=mk.astype(np.uint8); 
# lap duong bien watershed
k0=r==0; from scipy import ndimage as nd
ix=nd.distance_transform_edt(k0,return_distances=False,return_indices=True); r=r[ix[0],ix[1]]; r=cv2.medianBlur(r,5); r[trong==0]=0
np.savez_compressed('lop2.npz',r=r,net=net,trong=trong,goc=[X0,Y0]); print(np.bincount(r.ravel()))
C=np.array([(0,0,0),(110,175,249),(160,150,205),(90,90,230),(235,225,170),(245,170,100),(240,200,195),(240,140,210),(90,150,80),(255,120,110),(120,230,210),(200,240,170),(250,220,60),(250,120,150),(200,200,200),(90,90,95)],np.uint8)
cv2.imwrite('l2.jpg',cv2.resize(C[r][...,::-1],None,fx=.155,fy=.155,interpolation=cv2.INTER_AREA)); a=C[r][...,::-1]
cv2.imwrite('l3.jpg',np.vstack([np.hstack([a[2500:3100,5900:6900],a[1500:2100,9000:10000]]),np.hstack([a[3300:3900,1600:2600],a[2400:3000,11000:12000]])]))
