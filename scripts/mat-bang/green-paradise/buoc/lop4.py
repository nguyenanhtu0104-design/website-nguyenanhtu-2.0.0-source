"""gop mot ban do lop duy nhat (m/px 0,97) -> lop4.npz"""
from vung2 import *
from scipy import ndimage as nd
z=np.load('lop3.npz'); r=z['r'].copy(); G,V,mv=z['G'],z['V'],z['mv']; X0,Y0=z['goc']; y,x=z['gk']; a,c=z['vk']
bg=np.array([0,20,21,22,23,24,1,26],np.uint8); m=G>0; r[y:y+G.shape[0],x:x+G.shape[1]][m]=bg[G[m]]
h=cv2.cvtColor(V,cv2.COLOR_BGR2HSV).astype(int); H,S,v=h[...,0],h[...,1],h[...,2]; g=cv2.cvtColor(V,cv2.COLOR_BGR2GRAY); q=np.full(H.shape,31,np.uint8)
q[(H>28)&(H<90)&(S>50)&(v<150)]=30; q[(H>30)&(H<90)&(S>25)&(v>=150)]=31
q[(S<45)&(v>190)]=32; q[(H>18)&(H<32)&(S>=30)&(v>170)]=32; q[(H>=22)&(H<=33)&(S<50)&(v>225)]=35; q[(H>84)&(H<112)&(S>55)&(v>140)]=1
q[(v<70)]=34; q[(S<28)&(v<=212)&(v>150)]=15; q[(S<60)&(v<150)]=34; q[(S<28)&(v>78)&(v<152)]=15; q[(H>=6)&(H<=21)&(S>38)&(S<=95)&(v>175)]=32; q[(H>=8)&(H<=21)&(S>95)&(v>185)]=5; q[((H<8)|(H>174))&(S>110)&(v>150)]=38
q=cv2.medianBlur(q,7)
# nui da: vung lien quanh tam nui
t1=lambda P:np.array([(200+x/.7,4000+y/.7) for x,y in P])
NUI=t1([(548,408),(600,392),(660,380),(700,398),(716,430),(712,480),(685,520),(650,525),(615,505),(570,455)]); mm=np.zeros(q.shape,np.uint8); cv2.fillPoly(mm,[np.int32(NUI-[X0+c,Y0+a])],1); 
nui2=cv2.dilate(mm,np.ones((3,3)))>0; q[(q==34)&~nui2]=30; q[(mm>0)&(q!=1)]=np.where(q[(mm>0)&(q!=1)]==30,30,34)
def bo(lop,ar,thay):
    n,L,st,_=cv2.connectedComponentsWithStats((q==lop).astype(np.uint8),connectivity=4); b=np.zeros(n,bool); b[np.nonzero(st[:,4]<ar)[0]]=1; b[0]=0; q[b[L]]=thay
bo(35,350,32); bo(38,120,32); bo(5,120,32); bo(15,900,32); bo(1,60,32); bo(30,25,31); bo(34,40,30)
r[a:a+q.shape[0],c:c+q.shape[1]][mv]=q[mv]; print(np.bincount(q[mv]))
w=np.zeros(r.shape,np.uint8); cv2.fillPoly(w,[np.int32(WEL-[X0,Y0])],1); T=cv2.imread('T.png')[Y0:Y0+r.shape[0],X0:X0+r.shape[1]]; ys,xs=np.nonzero(w); sl=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; t=cv2.medianBlur(T[sl],5); hh=cv2.cvtColor(t,cv2.COLOR_BGR2HSV).astype(int); k=np.full(t.shape[:2],16,np.uint8); k[(hh[...,1]<22)&(hh[...,2]>150)]=26; k[(hh[...,0]>85)&(hh[...,0]<115)&(hh[...,1]>28)&(hh[...,2]>110)]=1; k=cv2.medianBlur(k,5)
n,L,st,_=cv2.connectedComponentsWithStats((k==1).astype(np.uint8)); b=np.zeros(n,bool); b[np.nonzero(st[:,4]<900)[0]]=1; b[0]=0; k[b[L]]=16; g=w[sl]>0; r[sl][g]=k[g]; cv2.imwrite('l8.jpg',np.hstack([cv2.resize(T[sl],None,fx=2,fy=2),cv2.resize((k*9)[...,None].repeat(3,2),None,fx=2,fy=2)]))
hat=np.zeros(r.shape,np.uint8); cv2.fillPoly(hat,[np.int32(np.array([(6090,3960),(6220,3770),(6350,3640),(6690,3530),(6840,3510),(6815,3700),(6620,3900),(6330,3990),(6110,4050)])-[X0,Y0])],1); hg=(hat>0)&~np.isin(r,[16,8]); r[hg]=32
np.savez_compressed('lop4.npz',r=r,goc=[X0,Y0])
C=np.zeros((40,3),np.uint8); C[:17]=[(0,0,0),(110,175,249),(160,150,205),(90,90,230),(235,225,170),(245,170,100),(240,200,195),(240,140,210),(90,150,80),(255,120,110),(120,230,210),(200,240,170),(250,220,60),(250,120,150),(200,200,200),(90,90,95),(60,200,60)]
C[20:27]=[(110,150,70),(180,205,110),(150,230,120),(45,75,35),(240,225,180),(110,170,220),(150,150,150)]; C[30:39]=[(40,90,40),(130,180,90),(245,230,190),(0,0,0),(60,60,65),(235,235,215),(0,0,0),(0,0,0),(200,60,50)]
cv2.imwrite('l5.jpg',cv2.resize(C[r[a:a+q.shape[0],c:c+q.shape[1]]][...,::-1],None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA)); cv2.imwrite('l6.jpg',cv2.resize(C[r][...,::-1],None,fx=.15,fy=.15,interpolation=cv2.INTER_AREA))
