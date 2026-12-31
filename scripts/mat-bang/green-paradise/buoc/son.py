import os,cv2,numpy as np,json,math
from chieu import *
from ranh9 import R9
from scipy import ndimage as nd
from shapely.geometry import Polygon
I=A+'images/articles/vinhome-green-paradise/'; rng=np.random.default_rng(5)
X0,Y0,X1,Y1,m=-7400,-2900,5600,4000,2.0; W,H=int((X1-X0)/m),int((Y1-Y0)/m)
q=np.float32([[0,0],[1000,0],[0,1000]]); M9=cv2.getAffineTransform(q,np.float32([((x-X0)/m,(Y1-y)/m) for x,y in p9(q)]))
im=cv2.imread(I+'09-2048.webp').copy()
nh=[(1184,518,1294,548),(1058,572,1138,602),(1034,603,1108,634),(984,634,1088,668),(890,674,1032,716)]
nenN=(235,170,107)
for a,b_,c,d in nh: cv2.rectangle(im,(a,b_),(c,d),nenN,-1)
cv2.circle(im,(1237,576),11,nenN,-1); cv2.rectangle(im,(1234,545),(1240,570),nenN,-1)
for P in(((1020,590),(1060,590)),((1012,618),(1036,618)),((1008,585),(1010,640)),((958,625),(960,680)),((966,625),(968,680))): cv2.line(im,P[0],P[1],nenN,3) if 0 else None
mk=np.zeros(im.shape[:2],np.uint8)
for x,y0,y1 in((600,480,590),(702,479,545),(850,385,500),(878,346,440),(906,290,545),(953,243,560),(1021,243,440),(1142,136,330),(1165,243,430),(1396,194,250),(1440,560,740),(1455,560,740)): cv2.line(mk,(round(x/.95),round(y0/.95)),(round(x/.95),round(y1/.95)),255,5)
im=cv2.inpaint(im,mk,5,cv2.INPAINT_TELEA)
a9=cv2.warpAffine(im,M9,(W,H),flags=cv2.INTER_CUBIC,borderValue=(238,253,254))
toP=lambda P,mm=m,x0=X0,y1=Y1:np.int32(np.round(np.c_[(np.array(P)[:,0]-x0)/mm,(y1-np.array(P)[:,1])/mm]))
RN=p9(R9); trong=np.zeros((H,W),np.uint8); cv2.fillPoly(trong,[toP(RN)],1); trong=trong>0
b=cv2.GaussianBlur(a9,(0,0),1.3); hs=cv2.cvtColor(b,cv2.COLOR_BGR2HSV).astype(int); hh,ss,vv=hs[...,0],hs[...,1],hs[...,2]
nuoc=((hh>97)&(hh<113)&(ss>85)&(vv>165)); xanh=((hh>42)&(hh<78)&(ss>90)&(vv<175)); kem=(vv>210)&(ss<36)&(b[...,1]>212)&~((hh>135)|((hh<9)&(ss>9)))
n0=((hh>97)&(hh<113)&(ss>72)&(vv>165)); nuoc=(nd.binary_opening(nd.binary_closing(nuoc,iterations=7),iterations=3)|nd.binary_opening(n0,iterations=2))&trong
# o xanh duong nhat = dat khach san (tim xanh): bo khoi nuoc nho tach roi tren dat
L,n=nd.label(nuoc); s=nd.sum(nuoc,L,range(1,n+1)); 
nuoc=np.isin(L,[k+1 for k in range(n) if s[k]>1200])
_v=np.zeros((H,W),np.uint8); [cv2.fillPoly(_v,[toP(p9(q_))],1) for q_ in([(739,918),(756,918),(756,979),(739,979)],[(1545,512),(1562,520),(1557,528),(1541,520)])]; nuoc|=(_v>0)&trong; kem=nd.binary_opening(kem&trong&~nuoc,iterations=1); L,n=nd.label(kem); s=nd.sum(kem,L,range(1,n+1)); kem=np.isin(L,[k+1 for k in range(n) if s[k]>900])
def vung9(P): v=np.zeros((H,W),np.uint8); cv2.fillPoly(v,[toP(p9(P))],1); return v>0
golf=vung9([(672,602),(720,575),(780,545),(840,515),(885,492),(897,540),(893,600),(880,640),(850,655),(800,668),(750,680),(690,697),(660,660),(655,620)]); vui=vung9([(243,665),(462,662),(440,720),(425,745),(385,742),(368,805),(300,765),(262,735),(243,700)]); qt=vung9([(1012,895),(1035,862),(1085,840),(1092,862),(1060,885),(1030,893)])

# bien: chan de that (Esri)
aP=lambda L:[(900+1.789*x,3700-1.789*y) for x,y in L]
DEB=aP([(1300,130),(1395,165),(1412,260),(1435,350),(1452,470),(1465,560),(1468,700),(1460,850),(1450,1000),(1430,1180),(1400,1300),(1365,1440),(1325,1570),(1290,1690),(1250,1790)])
DEC=[(3050,350),(3010,140),(3100,0),(3600,-120),(4010,-265),(4430,-230),(4800,-830),(4985,-1130),(5050,-1400),(5010,-1560),(4950,-1640),(4840,-1735),(4450,-1750),(4270,-1300),(3900,-950),(3500,-770),(2700,-690),(2300,-760),(1680,-1030)]
DED=[(1230,-1270),(700,-1590),(0,-1990),(-800,-2340),(-1200,-2460)]
tay=p9([(757,948),(738,948),(700,942),(620,931),(540,912),(470,890),(400,862),(330,825),(262,780),(192,718)])
CAT=np.vstack([p9([(198,665),(1000,440),(1500,260),(1575,140)]),DEB,p9([(1545,520)]),DEC,p9([(1335,712)]),DED,tay])
cat=np.zeros((H,W),np.uint8); CAT=np.array(Polygon(CAT).buffer(0).buffer(-45).buffer(90).buffer(-45).exterior.coords) if Polygon(CAT).buffer(0).buffer(-45).buffer(90).buffer(-45).geom_type=='Polygon' else CAT
k=Polygon(RN).buffer(0); cv2.fillPoly(cat,[toP(CAT)],1); cat=(cat>0)&~trong
# chi lay phia bien (khong lay dat lien phia bac)
X=np.broadcast_to((X0+(np.arange(W,dtype=np.float32)+.5)*m)[None],(H,W)); Y=np.broadcast_to((Y1-(np.arange(H,dtype=np.float32)+.5)*m)[:,None],(H,W))
bac=np.array(p9([(198,660),(440,656),(480,650),(620,590),(870,463),(1200,333),(1480,214),(1532,192),(1555,150),(1580,118)])); yb=np.interp(X[0],bac[:,0],bac[:,1]).astype(np.float32); cat&=~((Y>yb[None,:]-5)&(X<bac[-1,0]))
# cua bien thong ra: nuoc trong khe
np.save('cat.npy',np.packbits(cat)); 
on=lambda s_,a:(lambda z:(z-z.mean())/z.std()*np.float32(a))(cv2.GaussianBlur(rng.standard_normal((H,W),dtype=np.float32),(0,0),s_))
N=on(1.2,.025)+on(6,.015)+on(40,.03)
o=np.zeros((H,W,3),np.float32)
def to(mk,c,k=1.): o[mk]=np.array(c,np.float32)*(1+N[mk]*k)[:,None]
dat=trong&~nuoc
to(dat,(176,170,138)); 
to(dat&kem,(128,128,126),.5)
xn=(hh>30)&(hh<50)&(ss>45)&(vv>190); xn=nd.binary_closing(xn&dat,iterations=7)&dat; to(xn&~nd.binary_opening(kem,iterations=3),(136,154,98))
to(dat&xanh,(88,122,62),1.5)
gs=cv2.GaussianBlur(a9,(0,0),1.5).astype(np.float32)[...,::-1]
if 1:
    t=gs[golf]; f=np.clip((t[:,1]-105)/95,0,1)[:,None]; o[golf]=((1-f)*np.array([58,92,44])+f*np.array([122,160,78]))*(1+N[golf])[:,None]
    v=vui&~nuoc; t=gs[v]; o[v]=t*np.array([.72,.74,.62])*(1+N[v])[:,None]
D=cv2.distanceTransform((~nuoc).astype(np.uint8),cv2.DIST_L2,5)*m      # bai cat quanh ho
to(dat&(D<14)&(D>0)&~golf&~vui,(222,206,170))
to(cat,(222,206,168),1.2)
t_=yb[None,:]-Y; to(dat&(t_<42)&(t_>-5),(112,140,82),1.4); to(dat&(((t_>58)&(t_<66))|((t_>92)&(t_<100)))&(X>-7100)&kem,(98,134,70),1.4); mep=trong&~nuoc; De=cv2.distanceTransform(trong.astype(np.uint8),cv2.DIST_L2,5)*m; to(mep&(De<26)&(Y<yb[None,:]-60),(82,116,58),1.6)
Dn=cv2.distanceTransform(nuoc.astype(np.uint8),cv2.DIST_L2,5)*m; f=np.exp(-Dn/45)[...,None]; w=(1-f)*np.array([30,112,138],np.float32)+f*np.array([86,182,186],np.float32); w=w*(1+on(60,.03)+on(9,.012))[...,None]; o[nuoc]=w[nuoc]; del w,f,gs
al=np.zeros((H,W),np.float32); al[trong]=1; al[cat]=1; 
ngoai=cv2.distanceTransform((al>0).astype(np.uint8),cv2.DIST_L2,5)*m; al=np.clip(ngoai/14,0,1)

del b,hs,hh,ss,vv,a9,N,xanh,xn,golf,vui,qt,D,De,t_
_z=np.load('a0_2m.npz'); _a=_z['a'].astype(np.float32)/255; _v=np.zeros((H,W),np.uint8); cv2.fillPoly(_v,[toP([(720,1250),(720,2600),(900,4000),(5600,4000),(5600,480),(3600,560),(1500,700),(720,1150)])],1); _a*=1-cv2.GaussianBlur(_v.astype(np.float32),(0,0),6); _a=_a[...,None]; o=o*(1-_a)+_z['o'].astype(np.float32)*_a; o=o.astype(np.float32); del _a,_v
# ---- Vinh Ngoc chi tiet 1 m/px
z=np.load('nb.npz'); L,nb,pk,lo=z['L'],z['nuoc'],z['park'],z['lo']>0; BX0,BY0,BX1,BY1=700,150,3700,3500; h_,w_=L.shape
tb=np.zeros((h_,w_),np.uint8); cv2.fillPoly(tb,[toP(RN,1,BX0,BY1)],1); tb=tb>0
f35=np.zeros((h_,w_),np.uint8); cv2.fillPoly(f35,[toP(p35([(75,900),(130,962),(178,1008),(300,1122),(425,1238),(462,1238),(500,1200),(560,1158),(690,1122),(850,1152),(960,1188),(1085,1232),(1215,1240),(1300,1240),(1400,900),(1450,560),(1450,400),(1395,3),(1230,3),(905,60),(560,200),(75,420)]),1,BX0,BY1)],1); f35=f35>0
nb=nb|nd.binary_closing(nb,iterations=5)&~lo
ids=np.unique(L); sz=nd.sum(L>0,L,ids); ok=[]; OB=nd.find_objects(L)
for i,k in zip(ids,sz):
    if i==0 or k<1500 or k>3e5: continue
    sl=OB[int(i)-1]; q_=np.pad((L[sl]==i),1); dt=cv2.distanceTransform(q_.astype(np.uint8),cv2.DIST_L2,5).max()
    if dt>21: ok.append(int(i))
print('o pho',len(ok)); khoi=nd.binary_dilation(np.isin(L,ok),iterations=3)&~lo&~nb&~pk
bd=tb&f35&~nb; dg=bd&~lo&~pk&~khoi
np.savez_compressed('lopb.npz',nuoc=nb,park=pk,lo=lo,khoi=khoi,duong=dg,trong=bd)
rn=lambda s_,a:(lambda z:(z-z.mean())/z.std()*np.float32(a))(cv2.GaussianBlur(rng.standard_normal((h_,w_),dtype=np.float32),(0,0),s_))
nn=rn(.8,.03)+rn(5,.03)+rn(50,.03)
del L; dn_=cv2.distanceTransform((~nb).astype(np.uint8),cv2.DIST_L2,5); xa_=dg&(dn_>=13); La,na=nd.label(nd.binary_opening(xa_,iterations=2)); sa=nd.sum(La>0,La,range(1,na+1)); La[~np.isin(La,[k+1 for k in range(na) if sa[k]>500])]=0
bo=dg&(La==0); Lb,nb_=nd.label(bo&(dn_<14)); giu=np.zeros(nb_+1,bool)
for k_,sl in enumerate(nd.find_objects(Lb)):
    sl=tuple(slice(max(0,u.start-3),u.stop+3) for u in sl); q_=nd.binary_dilation(Lb[sl]==k_+1,iterations=2); t_=[t for t in np.unique(La[sl][q_]) if t]; giu[k_+1]=len(t_)>1 and q_.sum()<9000
dg=(La>0)|(giu[Lb]&(Lb>0)&nd.binary_opening(dg,iterations=3)); dg=nd.binary_opening(nd.binary_closing(dg,iterations=2)&bd&~lo,iterations=2)
p=np.zeros((h_,w_,3),np.float32)
def tb_(mk,c,k=1.): p[mk]=np.array(c,np.float32)*(1+nn[mk]*k)[:,None]
tb_(bd,(150,160,112)); tb_(khoi,(136,154,98)); vien=khoi&(cv2.distanceTransform(khoi.astype(np.uint8),cv2.DIST_L2,5)<4); tb_(vien,(188,182,168),.6)
dd=cv2.distanceTransform((dg).astype(np.uint8),cv2.DIST_L2,5); tb_(dg,(104,106,108),.5); tb_(dg&(dd<2.6),(196,190,178),.6)
sg=dg&(dd>11.5)&(dd>=nd.maximum_filter(dd,5)-.6); sg=(nd.binary_dilation(sg,iterations=2)|nd.binary_dilation(sg&(dd>15),iterations=4))&dg; tb_(sg,(98,134,70),1.4)
xl,yl=np.meshgrid(np.arange(w_),np.arange(h_)); YL=BY1-yl-.5; XL=BX0+xl+.5; ybl=np.interp(XL[0],bac[:,0],bac[:,1])[None,:]
tb_v=dg&(YL<ybl-46)&(YL>ybl-150); t_=ybl-YL; tb_(tb_v&(((t_>62)&(t_<69))|((t_>90)&(t_<97))|((t_>116)&(t_<124))),(98,134,70),1.4); bien_=dg&(YL>ybl-46); tb_(bien_,(112,140,82),1.4)      # dai cay giua duong ven bien va khu dan cu cu
De=cv2.distanceTransform(tb.astype(np.uint8),cv2.DIST_L2,5); dx=dg&(De<30)&(YL<ybl-90); tb_(dx,(92,128,66),1.6)
tb_(pk,(104,140,72),1.4); tb_(lo,(126,150,88),1.3)
dn=cv2.distanceTransform((~nb).astype(np.uint8),cv2.DIST_L2,5); ct=bd&((dn<6.5)|((dn<16)&~lo&~pk&~khoi))&~dg; tb_(ct,(228,212,176),.9)
Dw=cv2.distanceTransform(nb.astype(np.uint8),cv2.DIST_L2,5)
# noi mat nuoc voi mat nuoc toan khu: do sau lay theo ban do lon
Dn1=cv2.warpAffine(Dn,np.float32([[m,0,X0-BX0],[0,m,BY1-Y1]]),(w_,h_),flags=cv2.INTER_LINEAR); 
f=np.exp(-Dw/16)*.55+np.exp(-np.maximum(Dw,0)/45)*.45; wt=((1-f)[...,None]*np.array([30,112,138],np.float32)+f[...,None]*np.array([96,194,196],np.float32))*(1+rn(60,.02)+rn(5,.012))[...,None]; p[nb]=wt[nb]
g=bd|(nb&f35); ga=cv2.GaussianBlur(np.clip(cv2.distanceTransform(g.astype(np.uint8),cv2.DIST_L2,5)/18,0,1).astype(np.float32),(0,0),3); 
# ghep vao ban do lon
Mx=np.float32([[1/m,0,(BX0-X0)/m],[0,1/m,(Y1-BY1)/m]]); P2=cv2.warpAffine(cv2.GaussianBlur(p,(0,0),.8),Mx,(W,H),flags=cv2.INTER_LINEAR); G2=cv2.warpAffine(ga*g,Mx,(W,H),flags=cv2.INTER_LINEAR)[...,None]
o=o*(1-G2)+P2*G2
np.savez_compressed('lopb.npz',nuoc=nb,duong=dg&~bien_&~dx,giua=sg&~bien_&~dx,trong=bd)
# mai nha nhin tu xa: to thang vao nen
import re as _r
KM=json.load(open('mau.json')) if os.path.exists('mau.json') else {}
mbx=json.load(open('mb.json'))
def mai(img,x0,y1,mm,ss):
    im_=np.zeros((*img.shape[:2],3),np.uint8); a_=np.zeros(img.shape[:2],np.uint8)
    for kk in('green-bay',):
        for q_,hh_ in enumerate(mbx[kk]['hop']):
            w0,d0=hh_[2],hh_[3]; k_=(1.,.74) if min(w0,d0)<=6.6 else (.8,.6); kw,kd=k_ if w0<d0 else k_[::-1]; t=math.radians(hh_[4]); Xq,Yq=hh_[0],540-hh_[1]
            Pq=[(Xq+u*w0*kw/2*math.cos(t)-v*d0*kd/2*math.sin(t),Yq+u*w0*kw/2*math.sin(t)+v*d0*kd/2*math.cos(t)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
            c_=KM.get(hh_[9]) or ((146,96,72),(104,106,112),(176,158,132),(126,94,78))[sum(map(ord,str(hh_[9])))%4]; j=1+((q_*7)%5-2)*.03; Pq=(np.array([((x-x0)/mm,(y1-y)/mm) for x,y in Pq])*8).astype(np.int32)
            cv2.fillPoly(im_,[Pq],tuple(int(min(255,z_*j)) for z_ in c_),cv2.LINE_AA,3); cv2.fillPoly(a_,[Pq],255,cv2.LINE_AA,3)
    A_=(a_.astype(np.float32)/255)[...,None]*np.float32(ss); return (img*(1-A_)+im_*A_).astype(np.float32)
o_=mai(o,X0,Y1,m,1.)
import son2; o_=son2.mai(o_,X0,Y1,m).astype(np.float32)
o9=cv2.warpAffine(o,np.float32([[m,0,X0-BX0],[0,m,BY1-Y1]]),(w_,h_),flags=cv2.INTER_LINEAR); pf=p*(ga*g)[...,None]+o9*(1-(ga*g)[...,None])
cv2.imwrite('vn.png',pf[...,::-1].clip(0,255).astype(np.uint8))

0 and cv2.imwrite('son9.jpg',cv2.resize((o*al[...,None]+(1-al[...,None])*np.array([110,120,115]))[...,::-1].clip(0,255).astype(np.uint8),None,fx=.31,fy=.31,interpolation=cv2.INTER_AREA))

cv2.imwrite('vn.jpg',cv2.resize(pf[...,::-1].clip(0,255).astype(np.uint8),None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA))

S=4096/W; oo=cv2.resize(np.dstack([o_,al*255]).astype(np.float32),(4096,int(H*S)),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8); from PIL import Image
Image.fromarray(oo,'RGBA').save('gp-nen.webp',quality=82,method=6); 
va=cv2.warpAffine(al.astype(np.float32),np.float32([[m,0,X0-BX0],[0,m,BY1-Y1]]),(w_,h_),flags=cv2.INTER_LINEAR); e=np.minimum.outer(np.minimum(np.arange(h_),np.arange(h_)[::-1])/40,np.ones(w_)); e=np.minimum(e,np.minimum(np.arange(w_),np.arange(w_)[::-1])[None]/40).clip(0,1)
Image.fromarray(np.dstack([mai(pf,BX0,BY1,1.,1.).clip(0,255),va*e*255]).astype(np.uint8),'RGBA').save('gp-vn.webp',quality=80,method=6)
import os; print(oo.shape,os.path.getsize('gp-nen.webp')//1024,os.path.getsize('gp-vn.webp')//1024); np.save('ga.npy',(ga*g>.5))
