import numpy as np,cv2,json
from PIL import Image
im=np.array(Image.open('b-1.png').convert('RGB')).astype(int)
im=cv2.resize(im.astype(np.uint8),None,fx=1,fy=1).astype(int)
M={'T':(43,108,103),'SD':(92,64,54),'DV':(173,150,50)}
out=[]
lab=im.reshape(-1,3)
H,W=im.shape[:2]
vis=im.astype(np.uint8).copy(); k=0
for ten,c in M.items():
    d=np.abs(im-np.array(c)).max(2); m=(d<38).astype(np.uint8); m[:200]=0; m[:, 2430:][:1000]=0
    m2=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))   # dong chu va vach
    m2=cv2.morphologyEx(m2,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
    n,L,st,ct=cv2.connectedComponentsWithStats(m2)
    for i in range(1,n):
        if st[i,4]<900: continue
        ct_,_=cv2.findContours((L==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cc=max(ct_,key=cv2.contourArea); r=cv2.minAreaRect(cc)
        out.append({'k':k,'loai':ten,'c':r[0],'wh':r[1],'g':r[2],'S':int(st[i,4]),'poly':cv2.approxPolyDP(cc,2.2,True)[:,0].tolist()})
        cv2.polylines(vis,[cv2.approxPolyDP(cc,2.2,True)],True,(255,0,0),2); cv2.putText(vis,str(k),(int(r[0][0])-14,int(r[0][1])+8),0,.75,(255,0,255),2); k+=1
json.dump(out,open('tp.json','w'))
from collections import Counter; print(Counter(o['loai'] for o in out))
for o in out: print(o['k'],o['loai'],[round(v) for v in (*o['c'],*o['wh'],o['g'])],o['S'],end=' | ')
Image.fromarray(vis[200:1840,280:3260]).resize((1980,1090)).save('/tmp/v.png')
