"""xep nha minh hoa doc duong tu ban do lop -> mh.json: [X,Y,w,d,goc do (mat tien -y),loai]"""
from vung2 import *
from scipy import ndimage as nd
z=np.load('lop4.npz'); r=z['r']; X0,Y0=z['goc']; h_,w_=r.shape; mp=.97; occ=np.zeros((h_,w_),np.uint8); road=np.isin(r,[15]); out=[]
# vung khong xep: Vinh Ngoc va Vinh Tien (co lo that), nha hat, van phong
kh=np.zeros((h_,w_),np.uint8)
for P in([(8300,1700),(13200,1700),(13200,3350),(10900,3350),(10300,3230),(9500,2950),(8700,2560)],[(2450,4150),(5050,4150),(5050,5150),(4300,5300),(3150,5230),(2750,4990),(2550,4600)],[(5000,3900),(6100,3900),(6900,3500),(6900,4000),(5500,4600),(5000,4600)],[(6750,2650),(7060,2650),(7060,2850),(6750,2860)]): cv2.fillPoly(kh,[np.int32(np.array(P)-[X0,Y0])],1)
gu,gv=np.meshgrid(np.linspace(-.46,.46,7),np.linspace(.04,.96,7))
def xep(lop,W,D,ten,ti=.9):
    m=((r==lop)&(kh==0)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); n0=len(out)
    for c in cs:
        if cv2.contourArea(c)<250: continue
        P=c[:,0].astype(float); N=len(P); S=nd.gaussian_filter1d(P,3,axis=0,mode='wrap'); t=nd.gaussian_filter1d(P,6,axis=0,mode='wrap'); t=np.roll(t,-2,0)-np.roll(t,2,0); t/=np.hypot(*t.T)[:,None]+1e-9
        nr=np.c_[-t[:,1],t[:,0]]; q=np.int32(S+nr*5).clip(0,[w_-1,h_-1])
        if m[q[:,1],q[:,0]].mean()<.5: nr=-nr
        o=np.int32(S-nr*5).clip(0,[w_-1,h_-1]); ok=road[o[:,1],o[:,0]]
        g_=np.unwrap(np.arctan2(t[:,1],t[:,0])); cu=np.abs(np.roll(t,-8,0)-np.roll(t,8,0)); goc=np.hypot(cu[:,0],cu[:,1])>.42
        J_=np.nonzero(goc)[0]; doan=[]
        if len(J_)==0: doan=[np.arange(N)]
        else:
            k0=J_[0]; seq=(np.arange(N)+k0)%N; gg=goc[seq]; lb,nn=nd.label(~gg); doan=[seq[lb==k+1] for k in range(nn)]+[seq[lb==0]]; doan=sorted(doan[:-1],key=lambda e:-len(e))+[doan[-1]]
        for e in doan:
          for w in W:
            wp,dp=w/mp,D/mp; i_=0
            while i_<len(e):
                i=e[i_]
                if not ok[i]: i_+=1; continue
                p,u,v=S[i],t[i],nr[i]; G=p+gu.ravel()[:,None]*wp*u+gv.ravel()[:,None]*dp*v+v*.8; g=np.int32(np.round(G)); 
                if (g<0).any() or (g[:,0]>=w_).any() or (g[:,1]>=h_).any(): i_+=2; continue
                if m[g[:,1],g[:,0]].mean()>=ti and occ[g[:,1],g[:,0]].mean()<.03:
                    R=np.array([p-u*wp/2,p+u*wp/2,p+u*wp/2+v*dp,p-u*wp/2+v*dp]); cv2.fillConvexPoly(occ,np.int32(np.round(R*16)),1,cv2.LINE_8,4); ce=p+v*dp/2; out.append((ce[0]+X0,ce[1]+Y0,w,D,u[0],u[1],v[0],v[1],ten)); i_+=max(1,int(wp*.93))
                else: i_+=1
    print(ten,len(out)-n0)
xep(5,(20,10,5),15.5,'LK',.9); xep(4,(18.6,9.3),16.8,'BT',.88); xep(7,(22,11),17.5,'KM',.88)
P=np.array([o[:2] for o in out]); XY=pT(P); V_=pT(P+np.array([o[6:8] for o in out]))-XY; J=[]
for o,(x,y),v in zip(out,XY,V_): J.append([round(float(x),1),round(float(y),1),o[2],o[3],round(math.degrees(math.atan2(v[1],v[0]))-90,1),o[8]])
json.dump(J,open('mh.json','w'),separators=(',',':')); print(len(J))
C=np.zeros((h_,w_,3),np.uint8); C[r==1]=(249,175,109); C[r==15]=(120,120,120); C[np.isin(r,[4,5,7])]=(170,220,230); C[occ>0]=(60,90,200)
cv2.imwrite('l7.jpg',np.hstack([C[3000:4000,6000:7000],C[1800:2800,9000:10000]]))
