"""Ghep mat bang tang 24 (penthouse) Orchard Hill II tu ban ve tung can cua CapitaLand: python3 hill24.py thu_muc_ban_ve
Vao: hill-ph.pdf (7 can, co kich thuoc), hii6.png (mat bang tang 6, lay loi thang va hanh lang). Ra: hii24.png cung he toa do voi hii6.png, gap doi do phan giai."""
import sys,os,json; import numpy as np, fitz
from PIL import Image,ImageDraw,ImageChops
from scipy import ndimage as nd
from scipy.optimize import minimize
SRC=sys.argv[1]; S0,TX,TY=17.12313658,-169.59798407,442.26250325; Q=2
d=fitz.open(os.path.join(SRC,'hill-ph.pdf')); J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mo-hinh/orchard-hill.json')))['h2']
V=np.array([((12.3+((x+J['x0'])*.3-168)*.0704)*S0+TX,(-24.3+((y+J['y0'])*.3-333)*.0704)*S0+TY) for x,y in J['v']])*Q
base=Image.open(os.path.join(SRC,'hii6.png')).convert('RGB'); W,H=base.width*Q//4*4,base.height*Q//4*4; base=base.resize((base.width*Q,base.height*Q),Image.LANCZOS).crop((0,0,W,H))
def ve(i,clip,z):
    p=d[i]; q=[w for w in p.get_text('words')]
    pm=p.get_pixmap(matrix=fitz.Matrix(z,z),clip=clip); a=Image.frombytes('RGB',(pm.width,pm.height),pm.samples); k=ImageDraw.Draw(a)
    return a,q
# so do vi tri: vung kin quanh tung so can
def sodo(i):
    p=d[i]; w=p.get_text('words'); k=[x for x in w if x[4]=='KEYPLAN'][0]; c=fitz.Rect(k[0]-45,k[1]+16,k[0]+160,k[1]+150); z=10
    so={x[4]:((x[0]+x[2])/2,(x[1]+x[3])/2) for x in w if c.contains(fitz.Point(x[0],x[1])) and len(x[4])==2 and x[4].isdigit() and x[4]<'08'}
    for x in w:
        if c.contains(fitz.Point(x[0],x[1])): p.add_redact_annot(fitz.Rect(x[:4]),fill=False)
    p.apply_redactions(images=0,graphics=0,text=0); q=p.get_pixmap(matrix=fitz.Matrix(z,z),clip=c); a=np.frombuffer(q.samples,np.uint8).reshape(q.height,q.width,3)
    vach=a.max(2)<130; lb,_=nd.label(~vach); r={}
    for s,(x,y) in so.items(): r[s]=nd.binary_dilation(lb==lb[int((y-c.y0)*z),int((x-c.x0)*z)],iterations=3)
    return r
K1=sodo(0); K7=sodo(6); K={**K1,'01':K7['01']}; print({k:int(v.sum()) for k,v in K.items()})
chung=np.zeros_like(K['01']); [np.logical_or(chung,v,out=chung) for v in K.values()]
def anh(m): return Image.fromarray((m*255).astype('uint8'))
VP=Image.new('L',(W,H),0); ImageDraw.Draw(VP).polygon([tuple(p) for p in V],fill=255); vp=np.array(VP)[::4,::4]>0
ys,xs=np.where(chung); vy,vx=V[:,1],V[:,0]; s=(vx.max()-vx.min())/(xs.max()-xs.min())
def dat(m,p,size=(W,H),b=1):
    s,tx,ty=p; return anh(m).transform((size[0]//b,size[1]//b),Image.AFFINE,(b/s,0,-tx/s,0,b/s,-ty/s))
def cost(p): a=np.array(dat(chung,p,b=4))>127; return float((a&~vp).sum()+.4*(vp&~a).sum())
p0=np.array([s,vx.min()-xs.min()*s,vy.min()-ys.min()*s]); r=minimize(cost,p0,method='Nelder-Mead',options={'initial_simplex':[p0,p0*[1.02,1,1],p0+[0,20,0],p0+[0,0,20]],'maxiter':300}); PK=r.x; print('so do -> tang',p0,PK,r.fun,vp.sum())
KP={k:np.array(dat(v,PK))>127 for k,v in K.items()}
# nen: giu loi thang, hanh lang; xoa ruot can cu
b=np.array(base).astype(int); kem=np.array([244,236,220]); out=np.full((H,W,3),kem,float)
can6=np.zeros((H,W),bool)
goc=0
from shapely.geometry import Polygon
nen=np.array(base).astype(float); u=np.zeros((H,W),bool); [np.logical_or(u,v,out=u) for v in KP.values()]
ngoai=~(np.array(VP)>0)
mau=(np.abs(b-np.array([178,215,205])).sum(2)<70)|(np.abs(b-np.array([128,150,160])).sum(2)<70)   # mau can cu
mau=nd.binary_dilation(nd.binary_opening(mau,iterations=2),iterations=8); u=nd.binary_dilation(u,iterations=6)
LOI=Image.new('L',(W,H),0)                       # loi thang may, thang bo: giu nguyen net tang 6
for P in ([(441,232),(587,232),(587,406),(441,406)],[(937,232),(1200,232),(1200,352),(1206,396),(1140,418),(1086,352),(966,390),(937,322)]): ImageDraw.Draw(LOI).polygon([(x*Q,y*Q) for x,y in P],fill=255)
nen[(mau&~(np.array(LOI)>0))|u|ngoai]=kem
# dat tung can
DIM={0:23485,1:23475,2:30020,3:23075,4:25340,5:28250,6:20670}; XOAY={0:180,1:0,2:0,3:0,4:75,5:-105,6:180}; tam={}
for i in range(7):
    p=d[i]; n=f'{i+1:02d}'; big=[x for x in fitz.open(os.path.join(SRC,'hill-ph.pdf'))[i].get_text('words') if x[4]==str(DIM[i])][0]; q=fitz.open(os.path.join(SRC,'hill-ph.pdf'))[i]
    for w in q.get_text('words'):
        if 430<w[1]<1330: q.add_redact_annot(fitz.Rect(w[:4]),fill=False)
    q.apply_redactions(images=0,graphics=0,text=0)
    yd=big[3]; z=4; c=fitz.Rect(20,yd-12,1012 if i==3 else 1170,1330 if i==3 else 1240); pm=q.get_pixmap(matrix=fitz.Matrix(z,z),clip=c); a=np.frombuffer(pm.samples,np.uint8).reshape(pm.height,pm.width,3).astype(int); toi=a.max(2)<215
    # vach kich thuoc: hang ngang dai nhat o tren cung; be rong = DIM mm
    h=[(r_,np.where(toi[r_])[0]) for r_ in range(0,120) if toi[r_].sum()>600]; x0,x1=h[0][1].min(),h[0][1].max(); mm=DIM[i]/1000/(x1-x0)         # met moi px
    # than can: bo vach kich thuoc (net manh dai) bang cach giu khoi lien thong lon nhat
    t2=toi.copy(); t2[:h[-1][0]+60]=0; lb,m=nd.label(nd.binary_dilation(t2,iterations=5)); sz=nd.sum(t2,lb,range(1,m+1)); than=(lb==1+int(np.argmax(sz))); than=nd.binary_erosion(nd.binary_fill_holes(nd.binary_dilation(than,iterations=20)),iterations=25)
    than=nd.binary_opening(than,iterations=8); Y,X=np.where(than); cy,cx=(Y.min()+Y.max())/2,(X.min()+X.max())/2; sc=mm*S0*Q; M=KP[n]; yk,xk=np.where(M)
    I=Image.fromarray(np.where(than[...,None]|nd.binary_dilation(than,iterations=8)[...,None],a,255).astype('uint8')); TM=anh(than)
    def xoay(im,g,tx,ty,b=1,fill=0):
        c_,s_=np.cos(np.radians(g)),np.sin(np.radians(g)); k=b/sc      # dich -> nguon
        return im.transform((W//b,H//b),Image.AFFINE,(c_*k,s_*k,cx-(c_*tx+s_*ty)/sc,-s_*k,c_*k,cy-(-s_*tx+c_*ty)/sc),Image.BICUBIC,fillcolor=fill)
    kp=M[::4,::4]; best=None
    for g in ([XOAY[i]] if i not in(4,5) else [XOAY[i]-.6,XOAY[i],XOAY[i]+.6]):
        f=lambda t:float((((np.array(xoay(TM,g,t[0],t[1],4))>127)^kp)).sum())
        t0=np.array([(xk.min()+xk.max())/2,(yk.min()+yk.max())/2]); r=minimize(f,t0,method='Nelder-Mead',options={'initial_simplex':[t0,t0+[30,0],t0+[0,30]],'maxiter':150})
        if best is None or r.fun<best[0]: best=(r.fun,g,r.x)
    e,g,t=best; print(n,'mm/px',round(mm*1000,2),'goc',g,'tam',t.round(1),'lech dien tich',round(e/kp.sum(),3))
    m=np.array(xoay(TM,g,*t))>127; v_=np.array(xoay(I,g,*t,1,(255,255,255))).astype(float); nen[m]=np.array([190,178,170]); mm_=nd.binary_dilation(m,iterations=5); nen[mm_]=nen[mm_]*(v_[mm_]/255); tam[n]=((t[0])/Q,(t[1])/Q)
Image.fromarray(nen.clip(0,255).astype('uint8')).save(os.path.join(SRC,'hii24.png')); json.dump(tam,open(os.path.join(SRC,'hii24.json'),'w')); print(tam)
