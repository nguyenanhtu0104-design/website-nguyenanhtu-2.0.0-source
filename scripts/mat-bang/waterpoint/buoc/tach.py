import numpy as np,cv2,glob,json
a=cv2.imread(glob.glob('/mnt/user-data/uploads/*1411.jpg')[0]); lab=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(int)
leg=dict(RV=(5320,3815),HV=(5320,3922),CV=(5320,4022),CG=(6668,3822),GV=(6668,3922),GG=(6668,4022))
C={k:np.median(lab[y-25:y+25,x-40:x+40].reshape(-1,3),0) for k,(x,y) in leg.items()}; print(C)
C['RV']=np.median(lab[2780:2800,4660:4700].reshape(-1,3),0)
D=np.stack([np.sqrt(((lab-C[k])**2*[.5,1,1]).sum(2)) for k in C],2); cl=D.argmin(2); d=D.min(2); K=list(C); O=[]
for i,k in enumerate(K):
    m=((cl==i)&(d<9)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)))
    cs,h=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        A=cv2.contourArea(c)
        if A<5000 or c[:,0,1].min()>3600: continue
        e=cv2.approxPolyDP(c,7,True)[:,0].tolist(); M=cv2.moments(c); O.append(dict(l=k,P=e,c=[M['m10']/M['m00'],M['m01']/M['m00']],A=A))
import collections;print(collections.Counter(o['l'] for o in O),len(O),sorted(int(o['A']) for o in O)[:12],sorted(int(o['A']) for o in O)[-12:])
json.dump(O,open('nha.json','w'))
b=a.copy()
for i,o in enumerate(O): cv2.polylines(b,[np.array(o['P'],np.int32)],True,(0,0,255),6); cv2.putText(b,str(i),(int(o['c'][0])-40,int(o['c'][1])+60),0,1.6,(255,0,0),5)
cv2.imwrite('chk1.jpg',cv2.resize(b[550:3250,750:4200],(1725,1350),interpolation=cv2.INTER_AREA));cv2.imwrite('chk2.jpg',cv2.resize(b[550:3250,4400:7500],(1550,1350),interpolation=cv2.INTER_AREA))
