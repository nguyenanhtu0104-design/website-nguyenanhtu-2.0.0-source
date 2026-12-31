"""ve nen tu lop4 (A0): lop phu 2 m/px cho gp-nen va cac o chi tiet. python3 son2.py [ten o,..]"""
import sys,json,os
from c2 import *
from ranh9 import R9
from scipy import ndimage as nd
from PIL import Image
z=np.load('lop4.npz'); r=z['r']; GX,GY=z['goc']; rng=np.random.default_rng(11); S9_=np.array(p9(R9)); bac=np.array(p9([(198,660),(440,656),(480,650),(620,590),(870,463),(1200,333),(1480,214),(1532,192),(1555,150),(1580,118)]))
KH={'vw':(-7200,-1800,-4950,-230,.95),'vt':(-5280,-1500,-1500,1240,1.0),'tt':(-2300,-800,560,1450,1.0),'dao':(-5400,-2780,1200,-150,1.62),'mui':(950,-1980,5250,920,1.1),'2m':(-7400,-2900,5600,4000,2.0)}
KM=json.load(open('mau.json')); mb=json.load(open('mb2.json')); mh=json.load(open('mh.json')); 
LK=dict(LK=[(170,160,142),(150,142,128),(186,172,150)],BT=[(140,98,76),(112,112,116),(158,120,92)],KM=[(196,190,178),(176,170,160),(206,196,180)])
C={2:(126,150,88),12:(126,150,88),13:(126,150,88),4:(130,152,92),5:(140,150,104),7:(142,154,108),6:(138,154,100),8:(96,132,64),16:(108,142,74),3:(132,152,96),9:(182,174,154),10:(160,166,136),11:(128,150,88),14:(158,158,150),
 20:(98,130,62),21:(136,170,82),22:(160,200,104),23:(72,98,48),24:(230,214,172),26:(196,190,178),30:(76,104,52),31:(120,148,80),32:(212,196,164),34:(96,90,84),35:(204,198,186),38:(166,86,66),15:(104,106,108)}
def nhieu(h_,w_,s,a): 
    k=max(1,int(s//3)); q=cv2.GaussianBlur(rng.standard_normal((h_//k+2,w_//k+2),dtype=np.float32),(0,0),s/k); q=(q-q.mean())/q.std()*a; return cv2.resize(q,((w_//k+2)*k,(h_//k+2)*k),interpolation=cv2.INTER_LINEAR)[:h_,:w_] if k>1 else q[:h_,:w_]
def mai(img,x0,y1,mm):
    H,W=img.shape[:2]; im_=np.zeros((H,W,3),np.uint8); a_=np.zeros((H,W),np.uint8); x1,y0=x0+W*mm,y1-H*mm
    def ve(X,Y,w,d,g,c,j):
        if not(x0-30<X<x1+30 and y0-30<Y<y1+30): return
        t=math.radians(g); P=(np.array([((X+u*w/2*math.cos(t)-v*d/2*math.sin(t)-x0)/mm,(y1-(Y+u*w/2*math.sin(t)+v*d/2*math.cos(t)))/mm) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))])*8).astype(np.int32); cv2.fillPoly(im_,[P],tuple(int(min(255,q*j)) for q in c),cv2.LINE_AA,3); cv2.fillPoly(a_,[P],255,cv2.LINE_AA,3)
    for i,h in enumerate(mb['haven-bay']['hop']): 
        k=(1.,.76) if h[10]=='LK' else (.8,.62); 
        if h[10]!='LK' and h[2]>h[3]: k=k[::-1]
        ve(h[0],540-h[1],h[2]*k[0],h[3]*k[1],h[4],KM.get(h[9],(150,150,150)),1+((i*7)%5-2)*.03)
    for i,(X,Y,w,d,g,t) in enumerate(mh): ve(X,Y,w*(.99 if t=='LK' else .9),d*(.8 if t=='LK' else .68),g,LK[t][(int(X/160)+int(Y/140))%3],1+((i*7)%5-2)*.04)
    A=(a_.astype(np.float32)/255)[...,None]; return img*(1-A)+im_*A
# khoang cach toi bo tinh tren toan ban do
rn=cv2.resize(r,None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST); mp=1.94
nuoc=rn==1; trong=rn>0; Dn=cv2.distanceTransform(nuoc.astype(np.uint8),cv2.DIST_L2,5)*mp; _n,_L,_st,_=cv2.connectedComponentsWithStats(nuoc.astype(np.uint8)); ho=_L==(1+_st[1:,4].argmax()); Dt=cv2.distanceTransform((~ho).astype(np.uint8),cv2.DIST_L2,5)*mp; Dt[~trong]=0; Dr=cv2.distanceTransform((rn==15).astype(np.uint8),cv2.DIST_L2,5)*mp
Rm=cv2.resize(cv2.dilate(cv2.resize(Dr,None,fx=.25,fy=.25),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(rn.shape[1],rn.shape[0]))
q3=np.float32([[0,0],[1000,0],[0,1000]]); 
DUONG={}
def ve_o(ten):
    x0,y0,x1,y1,m=KH[ten]; W,H=int((x1-x0)/m),int((y1-y0)/m); f=lambda P,s:np.c_[(pT(P*s+[GX,GY])[:,0]-x0)/m,(y1-pT(P*s+[GX,GY])[:,1])/m]
    M=cv2.getAffineTransform(q3,np.float32(f(q3,1.))); M2=cv2.getAffineTransform(q3,np.float32(f(q3,1/.5)))
    L=cv2.warpAffine(r,M,(W,H),flags=cv2.INTER_NEAREST); w2=lambda a:cv2.warpAffine(a,M2,(W,H),flags=cv2.INTER_LINEAR); dn,dt=w2(Dn),w2(Dt); dr=w2(Dr); rm=w2(Rm)
    N=1+nhieu(H,W,1.6/m,.022)+nhieu(H,W,7/m,.022)+nhieu(H,W,60/m,.03); o=np.zeros((H,W,3),np.float32)
    for k,c in C.items(): 
        g=L==k
        if g.any(): o[g]=np.array(c,np.float32)*N[g][:,None]
    X=x0+(np.arange(W)+.5)*m; Y=y1-(np.arange(H)+.5)*m; yb=np.interp(X,bac[:,0],bac[:,1]).astype(np.float32)[None]-Y.astype(np.float32)[:,None]
    fw=L==21; so=np.sin((X[None]*.8+Y[:,None]*.6)*2*math.pi/14)>0; o[fw&so]*=1.045
    d=cv2.distanceTransform((L==15).astype(np.uint8),cv2.DIST_L2,5)*m; dg=L==15; 
    def to(g,c): o[g]=np.array(c,np.float32)*N[g][:,None]
    to(dg&(d<2.4),(190,184,172)); s2=dg&(d>11.5)&(d>=nd.maximum_filter(d,5)-.6*m); s2=nd.binary_dilation(s2,iterations=max(1,int(2/m)))&dg; to(s2&(yb>150),(100,134,70)); 
    bd=dg&(yb<150)&(yb>-5); to(bd&(yb<42),(112,140,82)); to(bd&(((yb>62)&(yb<69))|((yb>90)&(yb<97))|((yb>118)&(yb<126))),(98,134,70))
    cat=dg&((rm>25)&(dt>0)&((dt<13)|((dr>24)&(dt<85)))&(yb>200))&(L!=1); to(cat,(228,212,176)); 
    for k in(2,12,13,4,5,7,6,3,9): g=L==k; e=g&(cv2.distanceTransform(g.astype(np.uint8),cv2.DIST_L2,5)*m<1.6); to(e,(186,180,166))
    bo=np.isin(L,[2,13,4])&(dt<4.5); to(bo,(214,204,182)); g=L==8; 
    D_=np.maximum(dn,0); fA=np.exp(-D_/45); fB=np.exp(-D_/14); f=np.where(D_<60,fA*.6+fB*.4,fA); f=np.maximum(fA*.75,f*.95)[...,None]; w=(1-f)*np.array([30,112,138],np.float32)+f*np.array([92,190,192],np.float32); w=w*(1+nhieu(H,W,60/m,.02)+nhieu(H,W,6/m,.012))[...,None]; g=L==1; o[g]=w[g]
    # bong nui, cay: khong can
    DUONG[ten]=(dg&~cat&~(bd&((yb<42)|((yb>62)&(yb<69))|((yb>90)&(yb<97))|(yb>118))),s2&(yb>150)&~cat); al=cv2.GaussianBlur((L>0).astype(np.float32),(0,0),1.2); return o,al,L
if __name__=='__main__':
    for ten in(sys.argv[1].split(',') if len(sys.argv)>1 else KH):
        x0,y0,x1,y1,m=KH[ten]; o,al,L=ve_o(ten)
        if ten=='2m': np.savez_compressed('a0_2m.npz',o=o.clip(0,255).astype(np.uint8),a=(al*255).astype(np.uint8)); continue
        o=cv2.GaussianBlur(o,(0,0),.7); p=mai(o,x0,y1,m); H,W=al.shape; e=lambda n:np.minimum(np.arange(n),np.arange(n)[::-1])*m/45; al=al*np.minimum(np.minimum.outer(e(H),np.full(W,1.)),e(W)[None]).clip(0,1)
        d_,s_=DUONG[ten]; them={}
        if ten=='vt': them['nuoc']=np.packbits(L==1)
        if ten=='vw': them['lop']=L
        np.savez_compressed(f'lop-{ten}.npz',duong=np.packbits(d_&(L>0)),giua=np.packbits(s_),cay=np.packbits(np.isin(L,[23,30])),co=np.packbits(np.isin(L,[16,8])),hinh=d_.shape,khung=KH[ten],**them); Image.fromarray(np.dstack([p.clip(0,255),al*255]).astype(np.uint8),'RGBA').save(f'gp-{ten}.webp',quality=78,method=6); cv2.imwrite(f'x_{ten}.jpg',cv2.resize(p[...,::-1].clip(0,255).astype(np.uint8),None,fx=1500/W,fy=1500/W,interpolation=cv2.INTER_AREA)); print(ten,p.shape,os.path.getsize(f'gp-{ten}.webp')//1024,'KB')
