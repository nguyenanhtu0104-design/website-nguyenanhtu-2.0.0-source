import json,numpy as np,cv2,glob,math
G=json.load(open('aqua.json')); M=np.array(json.load(open('M.json'))); T=lambda P:np.c_[np.array(P,float),np.ones(len(P))]@M
# ---- tinh chinh theo cum: phan du cuc bo, lay trung binh co trong so cac nha gan (ban kinh 45 m), gioi han 2,2 m
im=cv2.imread('sat_aq.png'); g=cv2.GaussianBlur(im,(0,0),.8).astype(float); E=np.minimum(np.hypot(np.abs(cv2.Sobel(g,cv2.CV_64F,1,0)).max(2),np.abs(cv2.Sobel(g,cv2.CV_64F,0,1)).max(2)),160)
def den(P):
    Q=[];P=np.array(P,float)
    for a,b in zip(P,np.roll(P,-1,0)): n=max(2,int(np.linalg.norm(b-a)/.4)); Q+=[a+(b-a)*t for t in np.arange(n)/n]
    return np.array(Q)
src=[];dl=[];w=[]
for o in G:
    q=den(T(o['P'])); q=np.c_[(q[:,0]+400)*2,(100-q[:,1])*2]; d=np.arange(-6,6.1,1); U,V=np.meshgrid(d,d); Z=E[np.clip(np.rint(q[:,1][:,None,None]+V),0,E.shape[0]-1).astype(int),np.clip(np.rint(q[:,0][:,None,None]+U),0,E.shape[1]-1).astype(int)].mean(0); j=np.unravel_index(Z.argmax(),Z.shape); ct=(Z.max()-Z.mean())/(Z.std()+1e-6)
    c=T([o['c']])[0]; o['k']=Z.max()
    if 0<j[0]<12 and 0<j[1]<12 and ct>2.1 and Z.max()>30: src.append(c);dl.append([d[j[1]]/2,-d[j[0]]/2]);w.append(ct)
src=np.array(src);dl=np.array(dl);w=np.array(w); print('neo',len(src),'du tb',np.linalg.norm(dl,axis=1).mean())
sau=[]
for o in G:
    c=T([o['c']])[0]; r=np.linalg.norm(src-c,axis=1); i=np.argsort(r)[:9]; med=np.median(dl[i],0); k=w[i]*np.exp(-(r[i]/45)**2)*(np.linalg.norm(dl[i]-med,axis=1)<1.6); s=(dl[i]*k[:,None]).sum(0)/(k.sum()+.6); s*=min(1,2.2/(np.linalg.norm(s)+1e-6)); o['s']=s
for p,x in zip(src,dl):
    o=min(G,key=lambda o:np.linalg.norm(T([o['c']])[0]-p)); sau.append(np.linalg.norm(x-o['s']))
print('sau tinh chinh: trung vi',np.median(sau).round(2),'90%',np.percentile(sau,90).round(2))
# ---- mat na duong, ho boi, kenh tren mat bang
a=cv2.imread(glob.glob('/mnt/user-data/uploads/*1411.jpg')[0]); s=cv2.resize(a,(4000,2150),interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV).astype(int); H,S,V=hsv[...,0],hsv[...,1],hsv[...,2]
nhua=((S<60)&(V>95)&(V<185)&((H>100)&(H<140)|(S<28))).astype(np.uint8); lat=((H<16)&(S>25)&(S<95)&(V>170)).astype(np.uint8)
road=cv2.morphologyEx(cv2.morphologyEx(cv2.bitwise_or(nhua,lat),cv2.MORPH_CLOSE,np.ones((13,13))),cv2.MORPH_OPEN,np.ones((19,19)))
nha_=np.zeros(road.shape,np.uint8)
for o in G: cv2.fillPoly(nha_,[(np.array(o['P'])/2).astype(np.int32)],1)
road[cv2.dilate(nha_,np.ones((13,13)))>0]=0; n,lb,st,_=cv2.connectedComponentsWithStats(road); road=np.isin(lb,[i for i in range(1,n) if st[i,4]>16000]).astype(np.uint8)
nuoc=((H>88)&(H<106)&(S>95)&(V>120)).astype(np.uint8); nuoc=cv2.morphologyEx(cv2.morphologyEx(nuoc,cv2.MORPH_CLOSE,np.ones((9,9))),cv2.MORPH_OPEN,np.ones((9,9))); nuoc[1560:]=0; nuoc[:, :90]=0
cv2.imwrite('mask.jpg',cv2.resize(np.dstack([nuoc*255,nha_*160,road*255]),(2000,1075)))
W=[]; 
cs,_=cv2.findContours(nuoc,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for c in cs:
    A=cv2.contourArea(c)
    if A<160: continue
    r=cv2.minAreaRect(c); f=A/(r[1][0]*r[1][1]+1); W.append(dict(A=A*(2*.1138)**2,f=f,r=(cv2.boxPoints(r)*2).tolist(),c=[r[0][0]*2,r[0][1]*2],P=(cv2.approxPolyDP(c,4,True)[:,0]*2).tolist()))
print('nuoc',len(W),sorted(round(x['A']) for x in W)[-12:])
# ---- huong mat tien: phong tia theo 4 truc cua nha
F={}
for o in G:
    P=np.array(o['P'],float); (cx,cy),(rw,rh),ag=cv2.minAreaRect(P.astype(np.float32)); 
    # truc theo canh dai cong don
    e=np.roll(P,-1,0)-P; L=np.linalg.norm(e,axis=1); t=np.arctan2(e[:,1],e[:,0]); ph=np.angle((L**1.5*np.exp(4j*t)).sum())/4; best=[]
    for k in range(4):
        th=ph+k*math.pi/2; d=np.array([math.cos(th),math.sin(th)]); half=max((P-[cx,cy])@d); n=np.array([-d[1],d[0]]); tot=[]
        for off in(-30,0,30):
            h=999
            for r in range(int(half)+10,int(half)+330,6):
                x,y=np.array([cx,cy])+d*r+n*off
                if 0<=int(y/2)<2150 and 0<=int(x/2)<4000:
                    if nha_[int(y/2),int(x/2)]: break
                    if road[int(y/2),int(x/2)]: h=r-half; break
            tot.append(h)
        best.append((sorted(tot)[1],th))
    best.sort(); o['f']=best[0][1]; o['fd']=best[0][0]; o['ph']=ph
print('mat tien xa',[(o['ma'],round(o['fd'])) for o in G if o['fd']>260][:40])
def th(v): q=(np.array([[math.cos(v),math.sin(v),0]])@M)[0]; return math.degrees(math.atan2(q[1],q[0]))
AQ=[]
for o in G: AQ.append(dict(ma=o['ma'],l=o['l'],m=o['mau'],P=(T(o['P'])+o['s']).round(2).tolist(),g=round(th(o['f']),2)))
json.dump(dict(aqua=AQ,nuoc=[dict(A=round(x['A'],1),f=round(x['f'],2),r=T(x['r']).round(2).tolist(),P=T(x['P']).round(2).tolist()) for x in W]),open('wp0.json','w'))
b=cv2.resize(a,(4000,2150))
for o in G:
    c=np.array(o['c'])/2; q=c+np.array([math.cos(o['f']),math.sin(o['f'])])*60; cv2.arrowedLine(b,tuple(c.astype(int)),tuple(q.astype(int)),(0,0,255),5,tipLength=.4)
cv2.imwrite('huong.jpg',cv2.resize(b[250:1650,350:3750],(2000,824)))
