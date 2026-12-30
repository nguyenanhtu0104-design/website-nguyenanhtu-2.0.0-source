import json,numpy as np,cv2
from PIL import Image
from scipy.spatial import cKDTree
N=json.load(open('nha.json')); from shapely.geometry import Polygon
ma=list(N); C=np.array([Polygon(N[m]).centroid.coords[0] for m in ma]); T=cKDTree(C)
key={}
def do(ks):
    r=[]
    for k in ks:
        a=np.array(Image.open(f'mau/{k}.jpg').convert('RGB')).astype(int)[850:1620,100:1560]; m=((a[...,0]>190)&(a[...,1]<90)&(a[...,2]<100)).astype(np.uint8); m=cv2.erode(m,np.ones((3,3)))
        n,L,st,ct=cv2.connectedComponentsWithStats(m,connectivity=4); r+=[(k,ct[i][0]+100,ct[i][1]+850,st[i,4],st[i,2]) for i in range(1,n) if st[i,4]>60]
    return r
A=do('SD V1 V2 V2M V31 V31M V32 V32M SDC SDCM SDF SDFM TT TT2 TG TG2 TGM TGM2 TC TC2 TCM TCM2'.split())
P=np.array([a[1:3] for a in A],float); X=P*2.15+[585-286*2.15,1770-1570*2.15]
for _ in range(40):
    d,i=T.query(X); o=d<np.percentile(d,80); H=np.linalg.lstsq(np.c_[P[o],np.ones(o.sum())],C[i[o]],rcond=None)[0]; X=np.c_[P,np.ones(len(P))]@H
d,i=T.query(X); print('sai so px',np.median(d),np.sort(d)[-8:]); lo={}
from collections import Counter,defaultdict
for a,dd,j in zip(A,d,i):
    if ma[j] in lo and lo[ma[j]]!=a[0]: print('trung',ma[j],lo[ma[j]],a[0],round(dd))
    lo.setdefault(ma[j],a[0])
print(Counter(lo.values()))
con=[m for m in ma if m not in lo]; print('chua',Counter(m[:2] for m in con)); print(sorted((k,m) for m,k in lo.items() if k[:2] not in('SD','V1','TT') or k in('SDC','SDCM','SDF','SDFM')))
print([a for a in A if a[3]>2500 and a[0][:2]=='SD' and len(a[0])==2][:3])
json.dump(lo,open('lo.json','w'))
