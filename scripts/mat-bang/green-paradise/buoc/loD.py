from c2 import *
import pickle
from scipy import ndimage as nd
A_=cv2.imread('KA.png'); mp=0.2595; oy,ox=4400,800; a=A_[oy:9100,ox:13200]
hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); vang=((hs[...,0]>22)&(hs[...,0]<33)&(hs[...,1]>100)&(hs[...,2]>190)).astype(np.uint8); del hs
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)
kh=cv2.morphologyEx(vang,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); kh=cv2.morphologyEx(kh,cv2.MORPH_OPEN,np.ones((25,25),np.uint8))
n,L,st,ce=cv2.connectedComponentsWithStats(kh,connectivity=4); R=[]; dem=[]
for b in range(1,n):
    x,y,w,h,ar=st[b]
    if ar*mp*mp<140: continue
    p=30; Y0,Y1,X0,X1=max(0,y-p),y+h+p,max(0,x-p),x+w+p; M=(L[Y0:Y1,X0:X1]==b).astype(np.uint8); G=g[Y0:Y1,X0:X1]
    c=max(cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); r=cv2.minAreaRect(c.astype(np.float32)); an=r[2]; (rw,rh)=r[1]
    if rw<rh: an+=90; rw,rh=rh,rw
    # goc chinh xac theo net: thu quanh an
    S=3; W,H=int((rw+60)*S),int((rh+60)*S)
    def xoay(an): 
        T=cv2.getRotationMatrix2D(r[0],an,S); T[:,2]+=np.array([W/2,H/2])-np.array(r[0]); return T
    T=xoay(an); Mr=cv2.warpAffine(M,T,(W,H),flags=cv2.INTER_NEAREST); Gr=cv2.warpAffine(G,T,(W,H),flags=cv2.INTER_CUBIC,borderValue=255)
    cot=np.nonzero(Mr.any(0))[0]; x0,x1=cot[0],cot[-1]; t=Mr.argmax(0); d=H-Mr[::-1].argmax(0); xs=np.arange(x0,x1+1)
    # bien tren/duoi tron: trung vi roi da thuc
    def tron(v,sg):
        v=v[xs].astype(float); k=(xs>x0+30*S)&(xs<x1-30*S) if x1-x0>120*S else np.ones(len(xs),bool); q=np.polyfit(xs[k]-W/2,v[k],4 if x1-x0>400*S else 2 if x1-x0>150*S else 1)
        for _ in range(3): e=v-np.polyval(q,xs-W/2); kk=k&(np.abs(e)<max(4*S,2*np.std(e[k]))); q=np.polyfit(xs[kk]-W/2,v[kk],len(q)-1)
        return np.polyval(q,xs-W/2)
    yt,yb=tron(t,1),tron(d,-1); Hs=240; vv=np.linspace(0,1,Hs)[:,None]
    # phap tuyen: dich x theo do doc cua truc
    ym=(yt+yb)/2; dy=np.gradient(ym); off=-(vv-.5)*(yb-yt)[None]*dy[None]
    mx=(xs[None]+off).astype(np.float32); my=(yt[None]+(yb-yt)[None]*vv).astype(np.float32)
    U=cv2.remap(Gr,mx,my,cv2.INTER_LINEAR); D=np.clip((205-U)/90,0,1); sau=np.median(yb-yt)/S*mp
    def vach(D):       # nghieng nhe +-6 deg, diem toi doc het chieu sau
        h_=D.shape[0]; best=np.zeros(D.shape[1]); D=nd.maximum_filter1d(D,3,axis=1)
        for k in np.linspace(-1,1,13):
            sh=(np.linspace(-.5,.5,h_)*k*S*8); B=np.empty_like(D)
            for i in range(0,h_): B[i]=np.roll(D[i],int(round(sh[i])))
            q=np.percentile(B,18,axis=0)*.7+B.mean(0)*.3; best=np.maximum(best,q)
        return best
    def dinh(p,mn):
        o=[]; q=p.copy()
        while q.max()>.42: i=int(q.argmax()); o.append(i); q[max(0,i-mn):i+mn]=0
        return sorted(o)
    N=len(xs); mn=int(3.6/mp*S); giua=nd.maximum_filter1d(D,5,axis=0)[int(Hs*.40):int(Hs*.60)]
    nua=[(0,.5),(.5,1)]; ds_=[]
    # hang doi?
    gm=nd.uniform_filter1d(giua,31*S//3,axis=1).max(0); vm=nd.uniform_filter1d(giua,151,axis=1).mean(1)
    im_=int(Hs*.40)+int(vm.argmax())
    sauc=(yb-yt)/S*mp; doi=(gm>.8)&(sauc>22.5); 
    V1=dinh(vach(D[8:im_-6]),mn); V2=dinh(vach(D[im_+6:-8]),mn); VA=dinh(vach(D[8:-8]),mn)
    def o_(V): 
        e=[0]+[i for i in V if mn*.7<i<N-mn*.7]+[N-1]; return list(zip(e,e[1:]))
    fm=lambda i,v:(float(mx[int(v*(Hs-1)),i]),float(my[int(v*(Hs-1)),i]))
    Ti=cv2.invertAffineTransform(T)
    def them(i,j,v0,v1):
        q=np.array([fm(i,v0),fm(j,v0),fm(j,v1),fm(i,v1)]); q=q@Ti[:,:2].T+Ti[:,2]+[X0+ox,Y0+oy]; R.append((q,b,sau))
    co2=[doi[i:j].mean()>.6 for i,j in o_(VA)]; vmid=im_/(Hs-1)
    # doan don / doan doi
    if np.mean(doi)<.25: [them(i,j,0,1) for i,j in o_(VA)]; k='don'
    elif np.mean(doi)>.8: [them(i,j,0,vmid) for i,j in o_(V1)]; [them(i,j,vmid,1) for i,j in o_(V2)]; k='doi'
    else:
        k='lan'; A1=o_(V1); A2=o_(V2)
        for i,j in A1:
            if doi[i:j].mean()>.55: them(i,j,0,vmid)
            else: them(i,j,0,1)
        for i,j in A2:
            if doi[i:j].mean()>.55: them(i,j,vmid,1)
    dem.append((b,k,round(rw*mp),round(sau,1),len(V1),len(V2)))
print(len(R)); print(dem)
def rong(q): return (np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/2*mp,(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))/2*mp
w=np.array([rong(q[0]) for q in R]); print(np.percentile(w[:,0],[1,5,25,50,75,95,99]),np.percentile(w[:,1],[1,5,50,95]))
# cum TD3: sau lo xep ngang dau khoi
tam=lambda q:q.mean(0); K=[i for i,(q,b,s_) in enumerate(R) if 1400<tam(q)[0]<1600 and 5600<tam(q)[1]<5790 and rong(q)[0]>12]; print('TD3',[(R[i][0].astype(int).tolist()) for i in K])
if len(K)==2:
    a_,c_=sorted((R[i][0] for i in K),key=lambda q:tam(q)[1]); q=np.array([a_[0],a_[1],c_[2],c_[3]]); f=np.cumsum([0,160.5,107,107,107,107,187.5])/775.5*1.0; b_=R[K[0]][1]; R=[r for i,r in enumerate(R) if i not in K]+[(np.array([q[0]+(q[3]-q[0])*u,q[1]+(q[2]-q[1])*u,q[1]+(q[2]-q[1])*v,q[0]+(q[3]-q[0])*v]),b_,0) for u,v in zip(f,f[1:])]
pickle.dump(R,open('loD.pkl','wb')); o=A_.copy()
for q,b,s in R: ww=rong(q)[0]; cv2.polylines(o,[np.int32(q)],True,(0,130,0) if 4.6<ww<11 else (0,0,255),2)
cv2.imwrite('kt.jpg',np.vstack([o[5300:6000,900:2900],o[7300:8000,8000:10000],o[5900:6600,4000:6000]]))
cv2.imwrite('kt2.jpg',cv2.resize(o[4700:9100,800:13000],None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA)[:, :2000])
