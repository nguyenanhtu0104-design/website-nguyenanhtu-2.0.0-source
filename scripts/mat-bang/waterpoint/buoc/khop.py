import json,numpy as np,cv2
G=json.load(open('aqua.json')); mb=json.load(open('/home/claude/src/assets/tools/waterpoint-sa-ban/mat-bang.json'))
old={}
for k in('aqua1','aqua2'):
    for h in mb[k]['hop']: old[h[8].replace('AQU-','').replace('.','-')]=(h[0],540-h[1])
A=[];B=[]
for o in G:
    if o['ma'] in old: P=np.array(o['P']); A.append(o['c']); B.append(old[o['ma']])
A=np.array(A);B=np.array(B)
def aff(A,B,w=None):
    X=np.c_[A,np.ones(len(A))]; w=np.ones(len(A)) if w is None else w; return np.linalg.lstsq(X*w[:,None],B*w[:,None],rcond=None)[0]
k1=lambda x,y:((x+1050)/4-400,100-(y+950)/4)
k2=lambda x,y:((x+2750)/4-400,100-(y+750)/4)
CP=[((4256,1708),k1(1781,452)),((4256,400),k2(12,60)),((7424,3028),k2(1585,1080)),((2254,2020),k1(892,704)),((6132,1930),k2(940,650)),((2030,1936),k1(789,682)),((5660,1874),k2(725,652))]
A=np.array([c[0] for c in CP],float);B=np.array([c[1] for c in CP]); M=aff(A,B); print('moc',np.linalg.norm(np.c_[A,np.ones(len(A))]@M-B,axis=1).round(2)); r=np.linalg.norm(np.c_[A,np.ones(len(A))]@M-B,axis=1); print(len(A),'du cu',r.mean(),r.max()); print(M)
S=2.; X0,Y1=-400,100; im=cv2.imread('sat_aq.png'); g=cv2.GaussianBlur(im,(0,0),1.0).astype(float); gx=np.abs(cv2.Sobel(g,cv2.CV_64F,1,0)).max(2);gy=np.abs(cv2.Sobel(g,cv2.CV_64F,0,1)).max(2); E=np.minimum(np.hypot(gx,gy),160)
toS=lambda P:np.c_[(P[:,0]-X0)*S,(Y1-P[:,1])*S]
def den(P,s=60):
    Q=[]; P=np.array(P,float)
    for a,b in zip(P,np.roll(P,-1,0)):
        n=max(2,int(np.linalg.norm(b-a)/10)); Q+= [a+(b-a)*t for t in np.arange(n)/n]
    return np.array(Q)
def diem(Q): 
    x=np.clip(Q[:,0],0,E.shape[1]-2);y=np.clip(Q[:,1],0,E.shape[0]-2); return cv2.remap(E.astype(np.float32),x[None].astype(np.float32),y[None].astype(np.float32),cv2.INTER_LINEAR).mean()
for it,R in enumerate((3.5,3,2.5)):
    src=[];dst=[];w=[]
    for o in G:
        q=toS(np.c_[den(o['P']),np.ones(len(den(o['P'])))]@M); st=.5; d=np.arange(-R*S,R*S+.1,1.); U_,V_=np.meshgrid(d,d); Z=E[np.clip(np.rint(q[:,1][:,None,None]+V_),0,E.shape[0]-1).astype(int),np.clip(np.rint(q[:,0][:,None,None]+U_),0,E.shape[1]-1).astype(int)].mean(0); j=np.unravel_index(Z.argmax(),Z.shape); pk=Z.max(); ct=(pk-Z.mean())/(Z.std()+1e-6)
        if 0<j[0]<len(d)-1 and 0<j[1]<len(d)-1 and pk>28 and ct>2.0: src.append(o['c']);dst.append(np.array([*o['c'],1])@M+[d[j[1]]/S,-d[j[0]]/S]);w.append(1); o['ks']=pk
    src=np.array(src);dst=np.array(dst); ok=np.ones(len(src),bool)
    for _ in range(12):
        M2=aff(src[ok],dst[ok]); r=np.linalg.norm(np.c_[src,np.ones(len(src))]@M2-dst,axis=1); ok=r<max(2.5*np.median(r),1.2)
    M=M2; print(it,len(src),ok.sum(),'tb dich',(dst-np.c_[src,np.ones(len(src))]@M).mean(0).round(2),'median',np.median(r[ok]).round(2),'max',r[ok].max().round(2))
print(M, 'ty le',np.linalg.norm(M[0]),np.linalg.norm(M[1]),'goc',np.degrees(np.arctan2(M[0,1],M[0,0])),np.degrees(np.arctan2(M[1,0],-M[1,1])))
json.dump(M.tolist(),open('M.json','w'))
b=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
for o in G: q=toS(np.c_[np.array(o['P']),np.ones(len(o['P']))]@M)*2; cv2.polylines(b,[q.round().astype(np.int32)],True,(0,255,255),2)
cv2.imwrite('kh1.jpg',b[950:2250,1050:2950]);cv2.imwrite('kh2.jpg',b[750:2050,2750:4450])
