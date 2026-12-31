import cv2,numpy as np,pickle,re,subprocess,tempfile,os,sys,random
from multiprocessing import Pool
A_=cv2.imread('KA.png').max(2); L=pickle.load(open('ma0.pkl','rb'))
def chu(im,psm):
    f=tempfile.mktemp(suffix='.png'); cv2.imwrite(f,im); r=subprocess.run(['tesseract',f,'-','--psm',str(psm),'--dpi','300','-c','tessedit_char_whitelist=0123456789SXVTDLA-'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout; os.unlink(f); return r
R=re.compile(r'(SX|VT|T[D01]|TL)(\d{0,2}A?)-(\d{1,4})$')
def anh(i,lat=0,S=8):
    q=np.float32(L[i]['q']); w=(np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/2; h=(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))/2
    v=q[3]-q[0]; k=(2,3,0,1) if v[0]<0 else (0,1,2,3); 
    if lat: k=tuple((x+2)%4 for x in k)
    p=q[list(k)]; e=2; wi,hi=int(w*S),int(h*S); M=cv2.getPerspectiveTransform(np.float32([p[1],p[2],p[3],p[0]]),np.float32([[0,e*S],[hi,e*S],[hi,wi+e*S],[0,wi+e*S]])); im=cv2.warpPerspective(A_,M,(hi,wi+2*e*S),flags=cv2.INTER_CUBIC,borderValue=255); return im,wi,hi
def dong(im,wi,S=8):
    """tach dong ma: bo net ke, tim khe giua hai dong chu"""
    g=cv2.normalize(im,None,0,255,cv2.NORM_MINMAX); b=g<140; e=2*S
    # xoa net ke ngang dai (nghieng nhe) va net doc
    H,W=b.shape; ke=cv2.morphologyEx(b.astype(np.uint8),cv2.MORPH_OPEN,np.ones((1,15*S),np.uint8)); 
    for t in(-3,-2,-1,1,2,3):
        k=np.zeros((abs(t)*S//2+1,15*S),np.uint8); cv2.line(k,(0,0 if t>0 else k.shape[0]-1),(k.shape[1]-1,k.shape[0]-1 if t>0 else 0),1); ke|=cv2.morphologyEx(b.astype(np.uint8),cv2.MORPH_OPEN,k)
    dc=cv2.morphologyEx(b.astype(np.uint8),cv2.MORPH_OPEN,np.ones((int(H*.86),1),np.uint8)); ke=cv2.dilate(ke|dc,np.ones((7,7),np.uint8)); g=g.copy(); g[ke>0]=245
    r=(g<140).sum(1).astype(float); r=cv2.GaussianBlur(r[:,None],(1,0*2+9),0)[:,0]; mid=(e+wi/2); lo_=int(max(0,mid-4*S)); hi_=int(mid+4*S); s=lo_+int(np.argmin(r[lo_:hi_]+np.abs(np.arange(lo_,hi_)-mid)*.6)); top=max(0,s-int(11*S)); return g[top:s+2]
def doc(i):
    for lat in(0,1):
        im,wi,hi=anh(i,lat); g=dong(im,wi); g=cv2.copyMakeBorder(g,30,30,50,50,cv2.BORDER_CONSTANT,value=245); g=cv2.resize(g,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)
        for th in(0,1):
            s=chu(cv2.threshold(g,0,255,cv2.THRESH_OTSU)[1] if th else g,7).strip().replace(' ',''); m=R.search(s)
            if m: return (m.groups(),0,s)
    return (None,0,s)
if __name__=='__main__':
    I=[i for i,l in enumerate(L) if l['lh']=='LK' and l['dt']<1500]
    if len(sys.argv)>1: random.seed(1); I=random.sample([i for i in I if L[i]['doc'] is None],60)
    with Pool(2) as p: r=p.map(doc,I,chunksize=4)
    print(sum(x[0] is not None for x in r),len(r)); print([x[2] for x in r][:40]); pickle.dump(dict(zip(I,r)),open('ocr2.pkl' if len(sys.argv)<2 else 'ocr2t.pkl','wb'))
    if len(sys.argv)>1: cv2.imwrite('m3.jpg',np.vstack([np.hstack([cv2.resize(dong(*anh(i)[:2]),(330,90)) for i in I[j:j+5]]) for j in range(0,30,5)]))
