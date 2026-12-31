import cv2,numpy as np,pickle,math,re,subprocess,tempfile,os
from multiprocessing import Pool
A_=cv2.imread('KA.png'); mp=.2595; V=pickle.load(open('loD.pkl','rb')); B=[r for r in pickle.load(open('loA.pkl','rb')) if r[0]!='LK']
L=[]
for q,b,s in V: L.append(dict(lh='LK',q=np.array(q),b=b,dt=cv2.contourArea(np.float32(q))*mp*mp))
for t,ar,d,r,q in B:
    if r[0][1]<5250 and r[0][0]<3300 and t=='DL' and r[0][1]<4300+1.0*(3300-r[0][0])*.55: pass
    L.append(dict(lh=t,q=cv2.boxPoints(r),b=0,dt=ar,cn=q,dien=d))
print(len(L))
def chu(im,psm=6):
    f=tempfile.mktemp(suffix='.png'); cv2.imwrite(f,im); r=subprocess.run(['tesseract',f,'-','--psm',str(psm),'-c','tessedit_char_whitelist=0123456789SXVTLDA-.m '],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout; os.unlink(f); return r
def doc(i):
    l=L[i]; q=np.float32(l['q']); c=q.mean(0); best=None
    e0=q[1]-q[0]; e1=q[2]-q[1]
    if l['lh']=='LK': ax=[(q[3]-q[0]+q[2]-q[1])/2] if np.hypot(*(q[3]-q[0]))>np.hypot(*e0)*.9 else [e0,(q[3]-q[0])]
    else: ax=sorted([e0,e1],key=lambda e:-np.hypot(*e))
    if l['lh']=='DL' : 
        cc=l['cn'].mean(0); c=(cc+c)/2; ax=ax+[np.array([1.,0.])]
    for e in ax:
        t=math.degrees(math.atan2(e[1],e[0])); t=(t+90)%180-90; o_=[e2 for e2 in(e0,e1)]; w=np.hypot(*e) if len(ax)<3 else 90; h=(lambda u,z:abs(u[0]*z[1]-u[1]*z[0]))(e/np.hypot(*e),e1 if abs(np.dot(e/np.hypot(*e),e0))>abs(np.dot(e/np.hypot(*e),e1)) else e0)
        S=5; W,H=int(max(w,74)*S),int(min(max(h,17),60)*S); M=cv2.getRotationMatrix2D((float(c[0]),float(c[1])),t,S); M[:,2]+=[W/2-c[0],H/2-c[1]]
        im=cv2.warpAffine(A_,M,(W,H),flags=cv2.INTER_CUBIC,borderValue=(255,255,255)); g=im.max(2) if l['lh']!='x' else im; g=cv2.normalize(g,None,0,255,cv2.NORM_MINMAX); g=cv2.copyMakeBorder(g,20,20,20,20,cv2.BORDER_REPLICATE); s=chu(g)
        m=re.search(r'([A-Z]{1,3}\d{0,2}A?)-(\d{1,4})',s.replace(' ','')); a=re.search(r'(\d{2,3}\.\d)',s); sc=(2 if m else 0)+(1 if a else 0)
        if best is None or sc>best[0]: best=(sc,m.group(0) if m else '',float(a.group(1)) if a else 0,s.strip().replace('\n','|'))
        if sc==3: break
    return best
if __name__=='__main__':
    with Pool(os.cpu_count()) as p: R=p.map(doc,range(len(L)),chunksize=8)
    for l,r in zip(L,R): l['ocr']=r
    pickle.dump(L,open('ocr.pkl','wb')); print([sum(r[0]==k for r in R) for k in range(4)]); import random; print([ (l['lh'],round(l['dt']),r[1:]) for l,r in random.sample(list(zip(L,R)),25)])
