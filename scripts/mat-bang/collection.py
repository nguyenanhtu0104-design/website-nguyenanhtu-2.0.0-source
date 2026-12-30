"""Mat bang tang Orchard Collection: dat ban ve tung mau can (Unit Plan) vao dung vi tri, huong va ban soi guong cua 108 can.
Cach dung: python3 collection.py unit-plan.pdf"""
import sys; from chung import *
import fitz
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,box
from shapely import ops,affinity
PDF=fitz.open(sys.argv[1]); J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mo-hinh/orchard-collection.json')))
TR={'2A':(1,'2BR-A',91.4,101.0),'2B':(2,'2BR-B',91.3,101.2),'2C':(3,'2BR-C',91.1,101.0),'2D':(4,'2BR-D',81.1,89.6),'2E1':(12,'2BR-E1',104.2,114.7),'2E2':(13,'2BR-E2.P',106.7,117.6),'3A1':(15,'3BR-A1',125.2,136.5),'3A2':(17,'3BR-A2',125.2,136.5),'3B':(22,'3BR-B',126.0,138.3),'3BP':(23,'3BR-B.P',126.0,138.3),'3C':(24,'3BR-C',128.1,140.8),'3CP':(25,'3BR-C.P',128.1,140.5),'3D':(26,'3BR-D.P',129.0,140.1),'4A':(27,'4BR-A',157.2,170.4)}
AN={}; mau={}
for k,(tr,ten,d,s) in TR.items():
    p=PDF[tr-1]; W,H=p.rect.width,p.rect.height; x=p.get_pixmap(dpi=260,clip=fitz.Rect(W*.02,H*.32,W*.98,H*.72)); im=Image.frombytes('RGB',(x.width,x.height),x.samples); a=np.array(im.convert('L'))
    t=a<215; L,n=nd.label(nd.binary_dilation(t,np.ones((13,13)))); sz=nd.sum(t,L,range(1,n+1)); m=t&(L==np.argmax(sz)+1); cot=nd.label(m.sum(0)>m.shape[0]*.02)[0]; o=np.argwhere(m); (y0,x0),(y1,x1)=o.min(0),o.max(0)
    x0=x1-1169 if k=='3A1' else x0; AN[k]=im.crop((x0,y0,x1+1,y1+1)).point(lambda v:int((v/255)**2.6*255)); e=im.crop((max(0,x0-30),max(0,y0-30),x1+30,y1+30)); e.thumbnail((900,900)); f=f'oc-{k.lower()}.webp'; e.save(os.path.join(RA,f),quality=80); g_=next(Polygon(c[5]).bounds for c in J['can'] if c[2]==(k if k!='2D' else '2A')); print(k,AN[k].size,'ti le',round(AN[k].width/AN[k].height,3),round((g_[2]-g_[0])/(g_[3]-g_[1]),3)); mau[ten]={'anh':'tang/'+f+'?v=2.174.0'}
def dat(can,ppm=11.5,le=1.6):
    P=np.array([q for c in can for q in the(c)]); K=(*(P.min(0)-le),*(P.max(0)+le)); return K
def the(c):
    n=np.array([math.cos(math.radians(c[4])),math.sin(math.radians(c[4]))]); t=np.array([-n[1],n[0]]); return [tuple(np.array(c[3])+t*u+n*v) for u,v in c[5]]
def guong(l,P):
    G=Polygon(P); x0,y0,x1,y1=G.bounds; xm=(x0+x1)/2
    def dinh(u,o=3):
        for t in(0,.04,.1,.2):
            q=LineString([(u+(xm-u)*t,-20),(u+(xm-u)*t,20)]).intersection(G)
            if not q.is_empty: return q.bounds[o]
    phai=dinh(x1-.3)>dinh(x0+.3)+.15; bang=abs(dinh(x1-.3)-dinh(x0+.3))<=.15
    return not((not phai) if l in('3C','3CP') else phai if not bang else dinh(x1-.3,1)>dinh(x0+.3,1))
D=DuAn('orchard-collection',(0,0),0,11.5)
def tang(id,ten,ds,can):
    K=dat(J['can']); W,H=round((K[2]-K[0])*D.ppm),round((K[3]-K[1])*D.ppm); q=lambda p:((p[0]-K[0])*D.ppm,(p[1]-K[1])*D.ppm)
    from PIL import ImageDraw
    N=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(N); vien={}
    for t in sorted({c[0] for c in can}):
        U=ops.unary_union([Polygon(the(c)) for c in can if c[0]==t]); S=U.buffer(1.6,join_style=2).buffer(-1.6,join_style=2); 
        for i,g in enumerate(getattr(S,'geoms',[S])): vien[f'{t}{i or ""}']=list(Polygon(g.exterior).simplify(.15).exterior.coords)[:-1]; dr.polygon([q(p) for p in g.exterior.coords],fill='#dcd6cb')
    Y={'2':(240,232,220),'3':(226,238,232),'4':(232,228,243)}
    for c in can:
        k=c[2]; P=c[5]; xs=[p[0] for p in P]; ys=[p[1] for p in P]; im=AN[k]; g=guong(k,P)
        if g: im=im.transpose(Image.FLIP_LEFT_RIGHT)
        n=np.array([math.cos(math.radians(c[4])),math.sin(math.radians(c[4]))]); t=np.array([-n[1],n[0]]); a=(max(xs)-min(xs))/im.width; b=(max(ys)-min(ys))/im.height
        # px ban ve -> can: u=x0+px*a, v=y1-py*b; nghich dao cho transform
        o=np.array(c[3])+t*min(xs)+n*max(ys); M=np.array([t*a*D.ppm,-n*b*D.ppm]).T; I=np.linalg.inv(M); o0=np.array(q(o)); s=I@(-o0)
        z=max(1,np.hypot(*I[0])/1.2); im2=im.resize((round(im.width/z),round(im.height/z)),Image.LANCZOS)
        tt=im2.transform((W,H),Image.AFFINE,(I[0,0]/z,I[0,1]/z,s[0]/z,I[1,0]/z,I[1,1]/z,s[1]/z),Image.BICUBIC,fillcolor='white')
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([q(p) for p in the(c)],fill=255); from PIL import ImageChops; mu=Image.new('RGB',(W,H),Y[k[0]]); N.paste(ImageChops.multiply(tt,mu),(0,0),m); dr.line([q(p) for p in the(c)+the(c)[:1]],fill='#4a4038',width=3)
    r={}
    for c in can: p=Polygon(the(c)).representative_point() if 0 else Polygon(the(c)).centroid; _,ten_,d,s=TR[c[2]]; r.setdefault(c[0],{})[c[1]]=(p.x,p.y,ten_,ten_[0]+'PN',s,d)
    D.them(id,ten,ds,K,[(N,lambda X,Y:q((X,Y)),None)],vien,r)
G=J['can']; so=lambda n:f'{n:02d}'
def doi(c,f):
    c=list(c); n=f(c[0],int(c[1]),c[2]); 
    if n is None: return None
    if isinstance(n,tuple): c[2]=n[1]; n=n[0]
    c[1]=so(n); return c
loc=lambda f:[x for x in(doi(c,f) for c in G) if x]
t2=lambda t,n,l:(None if n==3 else n-1 if n>3 else n) if t=='B1' else (n-2 if n>2 else None) if t=='C2' else n
t7=lambda t,n,l:(None if 4<=n<=8 else n-5 if n>8 else n) if t=='D' else n
t8=lambda t,n,l:(n,'2D') if t=='D' and 4<=n<=8 else n
# ---- tang 1: 61 can san vuon (PES) va nha pho (TH). So do vi tri tang 1 trong Unit Plan cho vi tri, huong; ban ve tung mau dat dung ti le theo kich thuoc ghi tren ban ve
T1={5:('2BR-PES1',99.5,109.4,'A1.05 A1.06 A2.02 A2.03 B1.05 B1.06 B2.02 B2.03 D.01 D.06'),6:('2BR-PES2.P',97.1,108.7,'C1.01'),7:('2BR-PES3',98.5,109.8,'C3.09'),8:('2BR-PES4',97.7,107.7,'A1.07 A2.01 B1.07 B2.01'),9:('2BR-PES5',98.0,108.3,'A1.04 A2.04 B1.04 B2.04 C1.03 C1.04 C2.03 C2.04 C3.06 C3.07'),10:('2BR-PES6',103.0,113.4,'C1.09 C3.01'),11:('2BR-PES7',97.0,107.0,'D.03 D.04'),14:('2BR-E-PES',109.6,120.2,'C1.02 C2.02 C2.05 C3.08 D.02 D.07'),18:('3BR-PES1.P',142.9,155.7,'C2.07 C2.08'),19:('3BR-PES2',128.8,142.2,'D.05'),20:('3BR-PES3',133.7,145.6,'C3.04 C3.05'),21:('3BR-PES3.P',133.7,145.6,'C1.05 C1.06'),29:('4BR-PES1',175.4,190.5,'C3.02 C3.03'),30:('4BR-PES1.P',175.5,190.5,'C1.07 C1.08'),31:('4BR-PES2.P',163.1,176.4,'C2.01 C2.06'),32:('TH-A.P',176.1,193.0,'A1.03 A2.05 B1.03 B2.05'),33:('TH-B.P',174.4,191.0,'A1.02 A2.06 B1.02 B2.06'),34:('TH-C.P',176.1,193.0,'A1.01 A2.07 B1.01 B2.07')}
def tang1():
    from scipy.optimize import minimize
    from PIL import ImageDraw,ImageChops
    doc=fitz.open(sys.argv[1]); z=12; C0=fitz.Rect(40,762,215,885)
    # so do vi tri: vung kin quanh tung so (trang 19 chi to can D.05; can do lay tu trang 34)
    KP={}
    for tr in(34,19):
        p=doc[tr-1]; so=[(w[4],(w[0]+w[2])/2,(w[1]+w[3])/2) for w in p.get_text('words') if len(w[4])==2 and w[4].isdigit() and C0.contains(fitz.Point(w[0],w[1]))]
        for w in p.get_text('words'):
            if C0.contains(fitz.Point(w[0],w[1])): p.add_redact_annot(fitz.Rect(w[:4]),fill=False)
        p.apply_redactions(images=0,graphics=0,text=0); q=p.get_pixmap(matrix=fitz.Matrix(z,z),clip=C0); a=np.frombuffer(q.samples,np.uint8).reshape(q.height,q.width,3)
        vach=a.max(2)<190; vach[:220,:]&=(np.arange(q.width)>700)[None,:]; vach[:600,:220]=0; lb,_=nd.label(~vach)
        for s_,x,y in so: KP.setdefault((round(x),round(y)),(s_,(x-C0.x0)*z,(y-C0.y0)*z,nd.binary_dilation(lb==lb[int((y-C0.y0)*z),int((x-C0.x0)*z)],iterations=3)))
        if tr==34: khoi=~(lb==lb[2,-3])&~(lb==lb[0,0]); khoi=nd.binary_opening(khoi,iterations=6)
    print('so do tang 1:',len(KP),'can')
    # dat so do len sa ban: khop hop cac can tang 1 voi chan cac can tang dien hinh
    K=dat(J['can'],le=6); pp=4; W4,H4=round((K[2]-K[0])*pp),round((K[3]-K[1])*pp); im=Image.new('L',(W4,H4),0); dr=ImageDraw.Draw(im); [dr.polygon([((x-K[0])*pp,(y-K[1])*pp) for x,y in the(c)],fill=255) for c in J['can']]; G4=np.array(im)>0
    gop=np.zeros_like(khoi); [np.logical_or(gop,v[3],out=gop) for v in KP.values()]; KH=Image.fromarray((khoi*255).astype('uint8')); ys,xs=np.where(khoi); gy,gx=np.where(G4)
    def ap(I,v,wh=(W4,H4),k=pp): # v: met moi px so do, x0, y0 (met), goc
        c_,s_=math.cos(v[3]),math.sin(v[3]); r=1/(k*v[0]); ax,ay=K[0]-v[1],K[1]-v[2]; return I.transform(wh,Image.AFFINE,(c_*r,s_*r,(c_*ax+s_*ay)/v[0],-s_*r,c_*r,(-s_*ax+c_*ay)/v[0]))
    GI=Image.fromarray((nd.binary_closing(gop,iterations=10)*255).astype('uint8')); f=lambda v:-float(((np.array(ap(GI,v))>127)&G4).sum())+.25*float(((np.array(ap(KH,v))>127)&~G4).sum())
    s0=(gx.max()-gx.min())/pp/(xs.max()-xs.min()); v0=np.array([s0,K[0]+gx.min()/pp-xs.min()*s0,K[1]+gy.min()/pp-ys.min()*s0,0]); best=None
    for k in(.97,1,1.03):
        for dy in(-6,0,6):
            u=v0.copy(); u[0]*=k; u[2]+=dy; r=minimize(f,u,method='Nelder-Mead',options={'maxiter':350,'initial_simplex':[u]+[u+d for d in([s0*.02,0,0,0],[0,5,0,0],[0,0,5,0],[0,0,0,.03])]})
            if best is None or r.fun<best.fun: best=r
    v=best.x; print('khop so do',v,round(-best.fun/G4.sum(),3)); CS,SN=math.cos(v[3]),math.sin(v[3]); M=lambda x,y:(v[1]+v[0]*(x*CS-y*SN),v[2]+v[0]*(x*SN+y*CS))
    tamJ=[(c[0],np.array(Polygon(the(c)).centroid.coords[0]),c) for c in J['can']]; can={}
    khoiT={'A1','A2','B1','B2','C1','C2','C3','D'}
    # gan toa: theo toa cua cac can dien hinh gan nhat, dam bao moi (toa, so) duy nhat va du theo bang T1
    ds=[]; 
    for s_,x,y,m in KP.values():
        Y,X=np.where(m); P=np.array(M(X.mean(),Y.mean())); ds.append((s_,P,m))
    can_=[(k.split('.')[0],k.split('.')[1]) for t in T1.values() for k in t[3].split()]; from scipy.optimize import linear_sum_assignment
    tt={t:[p for u,p,_ in tamJ if u==t] for t in khoiT}; cost=np.array([[1e6 if s_!=n else min(np.hypot(*(P-p)) for p in tt[t]) for t,n in can_] for s_,P,_ in ds]); i_,j_=linear_sum_assignment(cost); print('gan toa: lon nhat',round(cost[i_,j_].max(),1),'m,',len(i_)); assert cost[i_,j_].max()<30
    viTri={can_[j]:ds[i] for i,j in zip(i_,j_)}
    PP=D.ppm; K2=dat(J['can']); 
    W,H=round((K2[2]-K2[0])*PP),round((K2[3]-K2[1])*PP); N=Image.new('RGB',(W,H),'white'); q=lambda p:((p[0]-K2[0])*PP,(p[1]-K2[1])*PP)
    nenM=np.array(ap(KH,[v[0],v[1]-K2[0]+K[0],v[2]-K2[1]+K[1],v[3]],(W,H),PP).filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(4)))>110; a=np.array(N); a[nenM]=(220,214,203); N=Image.fromarray(a); r_={}; phu=np.zeros((H,W),bool)
    MAU={'2':(240,232,220),'3':(226,238,232),'4':(232,228,243),'T':(246,226,196)}
    for tr,(ten,nsa,gfa,ds_) in T1.items():
        p=doc[tr-1]; wd=p.get_text('words'); so=[w for w in wd if w[4].isdigit() and len(w[4])>=4 and 295<w[1]<740 and w[2]-w[0]>w[3]-w[1]][0]; dai=int(so[4])/1000
        clip=fitz.Rect(60,so[3]-6,700,740); g=p.get_pixmap(dpi=260,clip=fitz.Rect(60,so[1]-4,700,740)); e=Image.frombytes('RGB',(g.width,g.height),g.samples); bb=ImageChops.invert(e.convert('L')).point(lambda t:255 if t>40 else 0).getbbox(); e=e.crop((bb[0]-10 if bb[0]>10 else 0,max(0,bb[1]-10),bb[2]+10,bb[3]+10)); e.thumbnail((900,900)); f_='oc-1-'+ten.lower().replace('.','-')+'.webp'; e.save(os.path.join(RA,f_),quality=80); mau[ten]={'anh':'tang/'+f_+'?v=2.174.0'}
        for w in wd:
            if 295<w[1]<740: p.add_redact_annot(fitz.Rect(w[:4]),fill=False)
        p.apply_redactions(images=0,graphics=0,text=0); g=p.get_pixmap(dpi=260,clip=clip); a=np.frombuffer(g.samples,np.uint8).reshape(g.height,g.width,3).astype(int); t=a.max(2)<225
        hg=[k for k in range(0,90) if t[k].sum()>dai*40]; x0,x1=np.where(t[hg[0]])[0][[0,-1]]; mpx=dai/(x1-x0); t[:hg[-1]+14]=0
        lb,n=nd.label(nd.binary_dilation(t,iterations=4)); sz=nd.sum(t,lb,range(1,n+1)); th=lb==1+int(np.argmax(sz)); th=nd.binary_erosion(nd.binary_fill_holes(nd.binary_dilation(th,iterations=8)),iterations=12); th=nd.binary_opening(th,iterations=7); Y,X=np.where(th); cx,cy=(X.min()+X.max())/2,(Y.min()+Y.max())/2
        im=Image.fromarray(np.where(nd.binary_dilation(th,iterations=6)[...,None],(a/255.)**2*255,255).astype('uint8')); mk=Image.fromarray((th*255).astype('uint8'))
        for k_ in ds_.split():
            to,s2=k_.split('.'); _,P,m=viTri[(to,s2)]; near=min((x for x in tamJ if x[0]==to),key=lambda x:np.hypot(*(x[1]-P))); nn=math.radians(near[2][4]); yk,xk=np.where(m); pts=np.array(M(xk,yk)).T; best=None
            q4=8; bx=(P[0]-14,P[1]-14); T=np.zeros((28*q4,28*q4),bool); ij=((pts-bx)*q4).astype(int); ok=((ij>=0)&(ij<28*q4)).all(1); T[ij[ok][:,1],ij[ok][:,0]]=1; T=nd.binary_closing(T,iterations=3)
            for goc in(nn-math.radians(3),nn,nn+math.radians(3)):
                nv=np.array([math.cos(goc),math.sin(goc)]); tv=np.array([-nv[1],nv[0]])
                for lat in(1,-1):
                    def aff(o,org,k):  # sa ban -> px ban ve: diem = o + tv*u + nv*w ; px = cx+lat*u/mpx, py = cy - w/mpx
                        ax,ay=org[0]-o[0],org[1]-o[1]; return (lat*tv[0]/mpx/k,lat*tv[1]/mpx/k,cx+lat*(tv[0]*ax+tv[1]*ay)/mpx,-nv[0]/mpx/k,-nv[1]/mpx/k,cy-(nv[0]*ax+nv[1]*ay)/mpx)
                    h_=lambda o:float(((np.array(mk.transform((28*q4,28*q4),Image.AFFINE,aff(o,bx,q4)))>127)^T).sum()); r=minimize(h_,P,method='Nelder-Mead',options={'maxiter':90,'initial_simplex':[P,P+[1.2,0],P+[0,1.2]]})
                    if best is None or r.fun<best[0]: best=(r.fun,r.x,lat,aff,goc)
            er,o,lat,aff,goc=best; nv=np.array([math.cos(goc),math.sin(goc)]); tv=np.array([-nv[1],nv[0]]); A_=None
            def aff2(o,org,k): ax,ay=org[0]-o[0],org[1]-o[1]; return (lat*tv[0]/mpx/k,lat*tv[1]/mpx/k,cx+lat*(tv[0]*ax+tv[1]*ay)/mpx,-nv[0]/mpx/k,-nv[1]/mpx/k,cy-(nv[0]*ax+nv[1]*ay)/mpx)
            A_=aff2(o,(K2[0],K2[1]),PP); z_=max(1,1/mpx/PP/1.2); im2=im.resize((round(im.width/z_),round(im.height/z_)),Image.LANCZOS); A2=tuple(t_/z_ for t_ in A_)
            tt_=im2.transform((W,H),Image.AFFINE,A2,Image.BICUBIC,fillcolor='white'); mm=mk.transform((W,H),Image.AFFINE,A_); mn=np.array(mm)>127; phu|=mn; vi=nd.binary_dilation(mn[::1,::1],iterations=2)&~mn; N.paste(ImageChops.multiply(tt_,Image.new('RGB',(W,H),MAU[ten[0]])),(0,0),mm); b_=np.array(N); b_[vi]=(74,64,56); N=Image.fromarray(b_)
            r_.setdefault(to,{})[s2]=(o[0],o[1],ten,'TH' if ten[0]=='T' else ten[0]+'PN',gfa,nsa); print(k_,'lech',round(er/T.sum(),2),'guong' if lat<0 else '',end='; ')
    print()
    import cv2; cs,_=cv2.findContours((nd.binary_closing(nenM|phu,iterations=8)).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); vien={f'k{i}':[(x/PP+K2[0],y/PP+K2[1]) for x,y in cv2.approxPolyDP(c,5,True)[:,0,:]] for i,c in enumerate(cs) if cv2.contourArea(c)>8000}; print('khoi',len(vien))
    D.them('1','Tầng 1, căn sân vườn và nhà phố',[1],K2,[(N,lambda X,Y:q((X,Y)),None)],vien,r_)

tang1()
tang('2','Tầng 2',[2],loc(t2)); tang('3','Tầng 3–6',[3,4,5,6],G); tang('7','Tầng 7',[7],loc(t7)); tang('8','Tầng 8–10',[8,9,10],loc(t8))
D.luu(toa=['A1','A2','B1','B2','C1','C2','C3','D'],tenToa={},loai={**{f'{n}PN':f'{n} phòng ngủ' for n in(2,3,4)},'TH':'Nhà phố 3PN'},cao={1:.1,**{f:round(4.2+(f-2)*3.3,2) for f in range(2,11)}},maMau='{toa}.{tang2}.{so}',mau=mau,nguon='Mã căn, mẫu căn và diện tích theo tài liệu mẫu căn của CapitaLand. Mặt bằng ghép từ bản vẽ từng mẫu căn theo sơ đồ vị trí của chủ đầu tư. Số căn, tầng có thể được điều chỉnh theo phê duyệt.')
soat(D,'/tmp/oc.png')
