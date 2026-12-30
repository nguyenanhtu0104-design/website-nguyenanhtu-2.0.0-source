"""The Harmonie (Phu My Hung): 5 thap 32-34 tang tren khoi de 3 tang, vuon tang 4, cau lam go A1-A5, ho boi giua khu.
Duong bao thap, khoi de, vuon, ho boi doc thang tu mat bang tang (scripts/mat-bang/harmonie.py), dat khop mong 5 thap tren anh ve tinh.
Cach dung: python3 harmonie.py <thu muc anh nguon> tep.bin"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mat-bang'))
from nha import *
import cv2, harmonie as HM_
from shapely.geometry import box
SRC=sys.argv[1]; ra=sys.argv[2]; HM=HM_; K=HM.K; CAO=HM.CAO
tg=lambda x,y:(lambda q:(q[0],W(q[1])))(HM.the(x,y))                      # met ban ve -> the gioi
def P_(g): return Polygon([tg(*q) for q in g.exterior.coords],[[tg(*q) for q in r.coords] for r in g.interiors]).buffer(0)
px=lambda a,ps:Polygon([tg(*HM.ve5(a,p)) for p in ps])
def mang(anh,dk,min_=6,dong=.5,mo=.5,mem=0):
    """Vung mau tren ban ve -> da giac (co lo)"""
    a=cv2.imread(os.path.join(SRC,anh+'.jpg')).astype(int); f=1/(abs(HM.KH[anh][0][0])*K); m=dk(a[...,2],a[...,1],a[...,0]).astype('uint8'); o=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(1,round(r*f)),)*2)
    m=cv2.morphologyEx(np.pad(m,40),cv2.MORPH_CLOSE,o(dong)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,o(mo)); c,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); O=[]
    if h is None: return O
    d=lambda x:[HM.ve5(anh,q) for q in cv2.approxPolyDP(x,.22*f,True)[:,0,:]-40.]
    for i,x in enumerate(c):
        if h[0][i][3]>=0 or cv2.contourArea(x)<min_*f*f: continue
        lo=[]; j=h[0][i][2]
        while j>=0:
            if cv2.contourArea(c[j])>min_*f*f and len(d(c[j]))>3: lo.append(d(c[j]))
            j=h[0][j][0]
        if len(d(x))<4: continue
        g=Polygon(d(x),lo).buffer(0)
        if mem: g=g.buffer(mem).buffer(-2*mem).buffer(mem)
        if not g.is_empty: O.append(P_(g) if g.geom_type=='Polygon' else ops.unary_union([P_(z) for z in g.geoms]))
    return O
C=(-3319.95,W(2969.0)); M=MoHinh(C); caycoi(M); vl=M.vl; rng=np.random.default_rng(11); S=M.p('than')
XD=vl('xamDam','#7f7c80'); XN=vl('xamNhat','#bfc3c7'); TR=vl('trang','#efefec'); KEM=vl('kem','#d9d2c4'); DEK=vl('deKem','#cfc8ba'); GOL=vl('lamGo','#8d6a4e',7); KINH=vl('kinh','#4c626f',8); KD=vl('kinhDe','#3b5058',1); LAN=vl('lanCan','#3a3d42',1); SAN=vl('sanMai','#bdb8ae'); DA=vl('lat','#cbc6bb',4); DUONG=vl('duong','#55575a'); CO=vl('co','#5f8040',6); HANG=vl('hang','#41602c',6); NUOC=vl('nuoc','#2fa9d6',3); VANG=vl('chay','#d8a21c'); TOI=vl('toi','#34373b'); DO=vl('chuDo','#b3212c'); SHOP=vl('shop','#ffffff',5); CAMD=vl('camDo','#c9562f')
H=3.15; z4,z5=CAO[4],CAO[5]
o_cua(M,'oC',3.3,H,XD,KINH,TR,.62,.62,H-.5); o_cua(M,'oC2',3.3,H,XD,KINH,TR,.34,.9,H-.6); L=o_ban(M,'oB',3.3,H,XD,KINH,XN,LAN,1.05,None)
for t,c in(('pT',TR),('pX',XN),('pK',KEM),('pD',XD)): M.p(t).tu((-1.65,-.12,0),(1.65,-.12,0),(1.65,-.12,H),(-1.65,-.12,H),c)
kh=M.p('khung')                                      # khung trang om nhieu tang tren mat dung (thiet ke CUBIC)
for x in(-1.6,1.6): kh.hop(x,-.32,0,.22,.55,5*H,TR)
for z in(0,5*H-.2): kh.hop(0,-.32,z,3.4,.55,.22,TR,day=True)
T={t:P_(HM.vien_thap(SRC,t).simplify(.35)) for t in HM.VT}; NT={'A1':33,'A2':34,'A3':32,'A4':32,'A5':32}
def dac(t):
    """Do dam cua tuong tren ban ve (tuong chiu luc to den = mat dac, khong cua)"""
    a=cv2.imread(os.path.join(SRC,t+'.jpg'),0); d=cv2.erode(a,np.ones((5,5),'uint8')); b=(cv2.morphologyEx((a<70).astype('uint8'),cv2.MORPH_OPEN,np.ones((7,7),'uint8'))>0); f=HM.nguoc(t); c,s=math.cos(rad(HM.GOC)),math.sin(rad(HM.GOC))
    def q(X,Y):
        u,v=X-HM.TAM[0],W(Y)-HM.TAM[1]; x,y=f(u*c-v*s,u*s+v*c); x,y=int(x),int(y); w=b[max(0,y-3):y+4,max(0,x-3):x+4]; return w.size>0 and w.any()
    return q
def dung_thap(t):
    p=T[t]; q=dac(t); N=NT[t]; o={}
    for i,(A,B,d,a) in enumerate(canh(p)):
        nk=max(1,round(d/3.3)); ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux
        for k in range(nk):
            h=[any(q(A[0]+ux*u-nx*e,A[1]+uy*u-ny*e) for e in(.1,.25,.4)) for u in np.linspace((k+.12)*d/nk,(k+.88)*d/nk,7)]; o[i,k]='d' if np.mean(h)>.55 else 'n' if d/nk<2.1 else 'b' if (i*3+k)%4==1 else 'c'
        ds=[k for k in range(nk) if o[i,k]=='c']
        for k in ds:
            if (i+k)%2==0:
                X,Y=A[0]+ux*(k+.5)*d/nk,A[1]+uy*(k+.5)*d/nk
                for f0 in range(int(rng.integers(0,3)),N-5-5,int(rng.integers(8,12))):
                    if f0<=9<f0+5: continue
                    M.dat('khung',X,Y,CAO[5+f0],a,(d/nk/3.3,1,1))
    def chon(goc):
        def g(i,k,nk,f,n,gd):
            v=o[i,k]; F=f+goc
            if v=='d': return ['pT','pX','pT','pK','pD','pT','pX'][((F+i*2)//5+i+k)%7]
            return {'n':'pD' if (i+k)%2 else 'oC2','b':'oB','c':'oC'}[v]
        return g
    thap(M,p,z5,9,H,chon(0),3.3,SAN,None); z14=CAO[14]; zs=CAO[15]; S.vach(p,z5+9*H,z14,XN)
    S.phang(p,z14,SAN); S.khoi(p.buffer(-2.6,join_style=2),z14,zs,TOI); S.vach(p.buffer(.1,join_style=2),z14,z14+1.0,XN); S.vach(p.buffer(.15,join_style=2),zs-.6,zs,XD); rai_cay(M,p.buffer(-.5).difference(p.buffer(-2.2)),46,rng,(1.6,2.7),z14,ten=('buiCay','buiCay','cay2'))
    for A,B,d,a in canh(p,3):
        for k in range(int(d/6)+1): u=min(d,k*6); S.hop(A[0]+math.cos(a)*u+math.sin(a)*-.35*-1*-1,A[1]+math.sin(a)*u+math.cos(a)*.35,z14,.7,.7,zs-z14,XD,a)
    n=N-14; thap(M,p,zs,n,H,chon(10),3.3,SAN,XD,vien_cao=1.4); zt=zs+n*H+.75; S.vach(p,zs+n*H,zt,XN); S.phang(p,zt,SAN); tum(M,p.buffer(-3),zt,XN,.3,4)
    ng=p.buffer(.35,join_style=2); r=ng.difference(p.buffer(-1.0,join_style=2)); mz=zt+5.2     # khung mai trang
    hm=[]                                                # chi che cac khoi nhoi ra o hai dau nhu phoi canh
    R=p.minimum_rotated_rectangle; e=max(canh(R),key=lambda q:q[2]); ax=np.array([math.cos(e[3]),math.sin(e[3])]); cc=np.array([R.centroid.x,R.centroid.y])
    for sg in(-1,1):
        c0=cc+ax*sg*e[2]*.36; hm.append(affinity.rotate(box(c0[0]-e[2]*.17,c0[1]-60,c0[0]+e[2]*.17,c0[1]+60),math.degrees(e[3]),origin=tuple(c0)))
    r=r.intersection(ops.unary_union(hm)); S.phang(r,mz+.8,TR); S.phang(r,mz,TR,.6); S.vach(r,mz,mz+.8,TR)
    for A,B,d,a in canh(p,3):
        for k in range(int(d/5)+1):
            u=min(d-.3,k*5+.3); X,Y=A[0]+math.cos(a)*u-math.sin(a)*.25,A[1]+math.sin(a)*u+math.cos(a)*.25
            if r.buffer(.2).contains(Point(X,Y)): S.hop(X,Y,zt+1,.55,.55,mz-zt-1,TR,a)
    return zt
ZT={t:dung_thap(t) for t in T}
# ---- khoi de: duong bao tang 4 (co san giua), cau A1-A5
de=ops.unary_union(mang('t4',lambda r,g,b:(np.minimum(np.minimum(r,g),b)<196)|((np.maximum(np.maximum(r,g),b)-np.minimum(np.minimum(r,g),b))>44),300,2.0,1.4)); de=ops.unary_union([de,*T.values()]).buffer(.6,join_style=2).buffer(-.6,join_style=2).simplify(.4)
cau=px('t4',[(757,247),(790,247),(790,432),(757,432)]); de=de.difference(cau.buffer(.05)); de=ops.unary_union([g for g in getattr(de,'geoms',[de]) if g.area>200])
sg=px('t4',[(289,184),(545,184),(545,245),(757,245),(757,432),(662,432),(662,580),(722,580),(722,915),(320,915),(289,880)]); de=de.difference(sg)
print('khoi de',round(de.area),'san giua',round(sg.area))
de_shop(M,de.buffer(-1.1,join_style=2),.15,CAO[2]+.2,DEK,rng,SHOP,6.2,ngang=XD)
ng=de.buffer(-.7,join_style=2); S.vach(ng,CAO[2]+.2,z4,DEK,.95); S.vach(de,z4-.9,z4+.95,KEM); S.phang(de.difference(ng),z4-.9,KEM,.6); S.phang(de,z4,DA)
for g in getattr(ng,'geoms',[ng]):                   # kinh tang 2, lam go tang 3
    for A,B,d,a in canh(g,4):
        n=max(1,round(d/7)); ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux
        for k in range(n):
            u=(k+.5)*d/n; X,Y=A[0]+ux*u,A[1]+uy*u; w=d/n*.72
            S.hop(X+nx*.05,Y+ny*.05,CAO[2]+.7,w,.16,2.9,KD,a)
            if (k+int(d))%2==0:
                S.hop(X+nx*.05,Y+ny*.05,CAO[3]+.2,w,.12,2.4,TOI,a)
                for j in range(int(w/.55)): v=(j-w/.55/2+.5)*.55; S.hop(X+ux*v+nx*.25,Y+uy*v+ny*.25,CAO[3]+.1,.13,.3,2.6,GOL,a)
cho=ops.unary_union(list(T.values()))
# tang 4: than thap, phong tien ich giua A2-A3 va phong tre em, mai vuon
ti=ops.unary_union([px('t4',[(112,360),(265,360),(265,525),(243,525),(243,670),(265,670),(265,752),(256,858),(112,858)]),px('t4',[(752,592),(832,592),(832,782),(752,782)])]).difference(cho.buffer(.05))
for t,p in T.items(): o_cua(M,'o4',3.3,z5-z4,XD,KINH,TR,.62,.3,3.3) if 'o4' not in M.phan else None; thap(M,p,z4,1,z5-z4,lambda i,k,*a:'o4',3.3,None if 0 else SAN)
o_kinh(M,'ok',3.3,z5-z4,KD,KEM); thap(M,ti,z4,1,z5-z4,lambda *a:'ok',3.3,CO,KEM,che=cho,vien_cao=1.0); rai_cay(M,ti.buffer(-2),16,rng,(2.5,4),z5)
hong=de.difference(ops.unary_union([cho,ti]).buffer(.3))
la=lambda r,g,b:(g>r+8)&(g>b+28)&(g<175)
v4=[g.intersection(hong) for g in mang('t4',la,8,.9,.9,.3)]; [S.phang(g,z4+.12,CO) for g in v4]; vv=ops.unary_union(v4); rai_cay(M,vv.buffer(-.7),120,rng,(2.4,4.2),z4+.1); rai_cay(M,de.buffer(-.5).difference(de.buffer(-1.6)).difference(cho.buffer(.5)),190,rng,(1.1,1.7),z4+.1,ten=('buiCay',))
mv=[g.intersection(ops.unary_union([hong,cau.buffer(1)])) for g in mang('t4',lambda r,g,b:(r>165)&(g>115)&(b<95)&(r>g+15),10,.8,.6,.2)]; [S.phang(g.difference(cau),z4+.18,VANG) for g in mv]
[S.phang(g.intersection(hong),z4+.16,NUOC) for g in mang('t4',lambda r,g,b:(b>r+45)&(b>120)&(r<110),12,.8,.6,.2)]
# cau di bo lam go A1-A5
b=cau.minimum_rotated_rectangle; e=max(canh(b),key=lambda q:q[2]); cx,cy=b.centroid.x,b.centroid.y; a=e[3]; Lc=e[2]; ux,uy=math.cos(a),math.sin(a); nx,ny=-uy,ux
S.khoi(cau,z4-.7,z4,KEM); S.phang(cau.buffer(-.7),z4+.05,VANG)
for k in range(int(Lc/.62)):
    u=(k+.5)*.62-Lc/2; g=.5+.5*math.cos(u*TAU/Lc*1.0); h=2.0+1.5*g; r=1.9+.5*g; R0=[]
    for q in np.linspace(0,TAU,13): R0.append((cx+ux*u+nx*r*1.25*math.cos(q),cy+uy*u+ny*r*1.25*math.cos(q),z4+.9+h*.95*math.sin(q)))
    M.p('nanCau').ong(R0,.085,GOL,4)
# ---- mat dat
dat=px('t1',HM.KHU_DAT); S.phang(dat,.05,DUONG); 
gach=mang('t1',lambda r,g,b:(np.minimum(np.minimum(r,g),b)>165)&(np.maximum(np.maximum(r,g),b)-np.minimum(np.minimum(r,g),b)<26),20,1.4,.9,.3); gach=ops.unary_union([*gach,sg]).intersection(dat).buffer(.3).simplify(.3); S.phang(gach,.12,DA)
la1=ops.unary_union(mang('t1',la,8,1.0,.9,.4)).intersection(dat); nuoc=ops.unary_union(mang('t1',lambda r,g,b:(b>r+45)&(b>150)&(g>110),12,1.2,.9,.4)).intersection(sg.buffer(6)).difference(de.buffer(.5)); la1=la1.difference(nuoc.buffer(.8)).difference(de)
S.phang(la1,.2,CO)
for g in getattr(nuoc,'geoms',[nuoc]):
    if g.area>12: S.khoi(g.buffer(.6),.05,.3,TR); S.phang(g,.34,NUOC)
S.phang(ops.unary_union(mang('t1',lambda r,g,b:(r>170)&(b<70)&(g<175)&(r>g+30),10,.6,.5,.2)).intersection(sg),.24,CAMD)
rai_cay(M,la1.intersection(sg),60,rng,(5,8.5),.2,ten=('cay','dua','cay2')); rai_cay(M,la1.difference(sg),48,rng,(5,8),.2); rai_cay(M,la1,150,rng,(.9,1.6),.2,ten=('buiCay',)); hang_cay(M,LineString([tg(*HM.ve5('t1',p)) for p in((110,40),(955,75))]),8,rng,(5,8)); hang_cay(M,LineString([tg(*HM.ve5('t1',p)) for p in((945,450),(890,1120))]),9,rng,(5,8))
bo=nuoc.buffer(2).exterior if nuoc.geom_type=='Polygon' else max(nuoc.geoms,key=lambda g:g.area).buffer(2).exterior
for k in range(16):
    p=bo.interpolate(k/16,normalized=True)
    if sg.contains(p) and not la1.contains(p): M.dat('du',p.x,p.y,.15,k)
for k in range(26):
    p=Point(rng.uniform(*sg.bounds[::2]),rng.uniform(*sg.bounds[1::2]))
    if sg.contains(p) and not nuoc.contains(p) and not la1.contains(p): M.dat('nguoi',p.x,p.y,.15,k,1,k%12)
for x,y,g in((55,400,90),(140,600,90),(330,75,12),(700,90,5),(910,520,-85),(905,800,-85),(410,1015,100),(620,1075,10)): p=tg(*HM.ve5('t1',(x,y))); M.dat('xe',*p,.06,rad(g+HM.GOC),1,(x//10)%12)
# bang ten do tren dinh thap A5
from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
tp=TextPath((0,0),'Harmonie',size=3.4,prop=FontProperties(family='serif',style='italic',weight='bold')); ds=sorted([Polygon(q) for q in tp.to_polygons() if len(q)>3],key=lambda g:-g.area); chu=[]
for g in ds:
    g=g.buffer(0); i=next((i for i,h in enumerate(chu) if h.contains(g)),None)
    if i is None: chu.append(g)
    else: chu[i]=chu[i].difference(g)
p=T['A5']; ngoai=np.array([math.cos(rad(HM.GOC)),math.sin(rad(HM.GOC))]); e=max((q for q in canh(p.convex_hull.simplify(2),6)),key=lambda q:np.dot([math.sin(q[3]),-math.cos(q[3])],ngoai)*8+q[2]*.1); w=ds and max(g.bounds[2] for g in chu); m=((e[0][0]+e[1][0])/2,(e[0][1]+e[1][1])/2); a=e[3]; zz=ZT['A5']+6.0; S.hop(m[0]-math.sin(a)*.9*-1*-1,m[1]+math.cos(a)*.9,ZT['A5']+5.2,w+3,.8,.8,TR,a); [S.hop(m[0]+math.cos(a)*u-math.sin(a)*.9,m[1]+math.sin(a)*u+math.cos(a)*.9,ZT['A5'],.5,.5,5.3,TR,a) for u in(-w/2,0,w/2)]
for g in chu:
    Q=lambda x,y,o:(m[0]+math.cos(a)*(x-w/2)+math.sin(a)*o,m[1]+math.sin(a)*(x-w/2)-math.cos(a)*o,zz+y); rs=[np.array(r.coords)[:-1] for r in(g.exterior,*g.interiors)] if g.geom_type=='Polygon' else []
    if not rs: continue
    V=np.concatenate(rs); tr=ec.triangulate_float64(V,np.cumsum([len(r) for r in rs]).astype(np.uint32)); 
    for of,dao in((-.9,0),(-1.2,1)): o=S.dinh([Q(x,y,of) for x,y in V],DO); S.i+=[o+int(t) for t in (tr if not dao else tr[::-1])]
M.xuat(ra)
