from c2 import *
import pickle,json,collections,re
from scipy.spatial import cKDTree
L=pickle.load(open('ma.pkl','rb')); mp=.2595; K=.97*.2675  # khong dung
r=[];
grp=collections.Counter(l['ma'][0] for l in L if 'ma' in l)
def chac(l):
    if 'ma' not in l: return False
    p,n=l['ma']
    if (p=='TL' and not 700<n<1300) or (p=='TĐ1A' and not 1000<n<1450) or (p[:2] in('SX','VT') and n>290): return False
    if l['ma'] in(l['doc'],l['macu']): return grp[l['ma'][0]]>=4
    return grp[l['ma'][0]]>=4 and l['tin']>=.35 and l['sc']>=2
H=json.load(open('hop_cu.json')); XX=np.array([l['X'] for l in L]); T=cKDTree(XX)
for l in L:
    l['mau']=l['cu'][9] if l['e']<(2.3 if l['lh']=='LK' else 6) else None
    if l['mau']=='VT-X' or (l['mau'] and (('BT' in l['mau'])!=(l['lh']!='LK'))): l['mau']=None
co=[i for i,l in enumerate(L) if l['mau']]; print('co mau',len(co),'/',len(L))
for loai in('LK','B'):
    J=[i for i in co if (L[i]['lh']=='LK')==(loai=='LK')]; t=cKDTree(XX[J])
    for i,l in enumerate(L):
        if l['mau'] is None and (l['lh']=='LK')==(loai=='LK'): d,j=t.query(XX[i],3); l['mau']=L[J[j[0]]]['mau']; l['suyMau']=1
# vong tron lac
out=[]; bo=0
for l in L:
    q=l['q']; 
    if l['lh']=='LK':
        w=(np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/2*mp; h=(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))/2*mp; A=cv2.contourArea(q)*mp*mp; c=q.mean(0); u=(q[1]-q[0])+(q[2]-q[3])
    else:
        A=l['dt']; P=np.float32(l['cn']).reshape(-1,2); m=cv2.moments(P); c=np.array([m['m10'],m['m01']])/m['m00']; a,b=np.hypot(*(q[1]-q[0]))*mp,np.hypot(*(q[2]-q[1]))*mp; f=math.sqrt(min(1,A/(a*b))); w,h=a*f,b*f; u=q[1]-q[0]
    if A>1500 or (l['lh']=='LK' and (w>16 or h>40 or w<3.2)): bo+=1; continue
    X=pK([c])[0]; v=pK([c+u])[0]-X; g=math.degrees(math.atan2(v[1],v[0])); 
    if g>90: g-=180
    if g<=-90: g+=180
    ch=chac(l); ma=f"{l['ma'][0]}-{l['ma'][1]:02d}" if ch else ''
    o=l['ocr'][2]; dt=round(float(o),1) if o and abs(o-A)/A<.12 else (l['cu'][7] if l['e']<1.5 and l['cu'][7]>0 and abs(l['cu'][7]-A)/A<.15 else -round(float(A)))
    out.append([round(float(X[0]),1),round(540-float(X[1]),1),round(float(w),1),round(float(h),1),round(g,2),1,4 if l['lh']=='LK' else 3,dt,ma,l['mau'],l['lh'],int(ch and l['ma'] not in(l['doc'],l['macu']))])
pickle.dump([(l,chac(l)) for l in L],open('chac.pkl','wb')); print('bo',bo,'lo',len(out),collections.Counter(o[10] for o in out),'ma',sum(bool(o[8]) for o in out),'dt that',sum(o[7]>0 for o in out)); M=[o[8] for o in out if o[8]]; assert len(M)==len(set(M))
json.dump(out,open('haven.json','w'),ensure_ascii=False)
w=np.array([o[2:4] for o in out]); print(np.percentile(w,[0,50,100],axis=0))
