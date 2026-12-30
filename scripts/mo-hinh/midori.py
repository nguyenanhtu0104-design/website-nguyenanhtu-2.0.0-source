"""Midori Park The Glory (theo anh ve tinh hien trang). The Nest o the_nest.py, The Ten o the_ten.py.
Cach dung: python3 midori.py glory tep.bin"""
from nha import *
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mat-bang'))
from tokyu import vien_map,canh4
vm=lambda k,t:orient(Polygon([(x,W(y)) for x,y in vien_map(k,t)]))   # duong bao thap theo mat bang tang, khop anh ve tinh
AI=sys.argv[1]; ra=sys.argv[2]
def chung(tam):
    M=MoHinh(tam); caycoi(M); vl=M.vl; return M,vl
def glory():
    M,vl=chung((-252.3,W(-667.2))); rng=np.random.default_rng(3); c=lambda px,py:(-360+px/4.5,W(-780+py/4.5)); q=lambda ps,d=(0,0):orient(Polygon([c(x+d[0],y+d[1]) for x,y in ps]))
    TR=vl('trang','#edf1f0'); XG=vl('xanhGhi','#5e7f82'); KINH=vl('kinh','#294b50',8); LAN=vl('lanCan','#3c5557',1); SAN=vl('sanMai','#c5c2b6'); CO=vl('co','#5b7a3c',6); HANG=vl('hang','#3f5a2a',6); NUOC=vl('nuoc','#35b6cc',3); DA=vl('da','#c4bfb4',4); TOI=vl('toi','#2c3c40'); SHOP=vl('shop','#ffffff',5); CAM=vl('camNhat','#d98a6b'); XAM=vl('xam','#8b9494'); VANG=vl('vang','#d9a441')
    H=3.35; o_cua(M,'oC',3.3,H,TR,KINH,XG,.6,.5,gom=TR); L=o_ban(M,'oB',3.3,H,XG,KINH,TR,LAN,1.1,TR); L.hop(1.5,-.55,.1,.3,1.1,H-.2,TR)
    d=(107,-105); e_=(14,-14)   # anh nghieng (0,278 tay; 0,267 nam) met tren met cao: mai cao 86 m va san de cao 11 m, tra ve vi tri chan
    B=[[(90,245),(185,235),(195,315),(455,315),(490,510),(400,530),(385,405),(135,400)],[(415,590),(505,570),(555,768),(342,852),(358,960),(262,985),(230,830),(446,752)]]
    de=q([(172,165),(516,66),(688,806),(368,905)],e_); S=M.p('than'); z0=11.2
    S.phang(de,z0,DA); de_shop(M,de.buffer(-1.4,join_style=2),0,5,TOI,rng,SHOP,6)
    S.vach(de.buffer(-1.6,join_style=2),5,z0,TOI,.8)
    for k in range(6):                       # nan song ngang trang
        p=de.exterior; n=int(p.length/3); z=4.9+k*1.05; o=orient(de).exterior; pts=[]; 
        for j in range(n+1):
            a=o.interpolate(j*o.length/n); b=o.interpolate(min(o.length,j*o.length/n+.05)) ; pts.append((a.x,a.y,z+.22*math.sin(j*.5+k*.8)))
        G=np.array(pts); ctr=np.array([de.centroid.x,de.centroid.y]); r=G[:,:2]-ctr; r/=np.linalg.norm(r,axis=1)[:,None]; e=.5+.35*np.sin(np.arange(n+1)*.5+k*.8)
        O=np.c_[G[:,:2]+r*e[:,None],G[:,2]]; I=np.c_[G[:,:2]-r*.6,G[:,2]]; S.luoi([I,O,O+[0,0,.5],I+[0,0,.5]],TR)
    S.vach(de,z0-.2,z0+1.1,TR); 
    n=21                                     # tang 4 den tang 24
    ths=[]
    for ps in B:
        p=vm('gl','N' if ps is B[0] else 'S'); ths.append(p)
        thap(M,p,z0,n,H,lambda i,k,nk,f,N,a:'oB' if (k+i)%2 else 'oC',3.3,SAN,TR,vien_cao=2.6,goc=TR)
        zt=z0+n*H
        for f in range(1,n+1): S.vach(p.buffer(.42,join_style=2),z0+f*H-.28,z0+f*H,TR,.95); 
        for A,Bq,l,a in canh(p,5):
            for k in range(int(l/5)): S.hop(A[0]+math.cos(a)*(2.5+k*5)+.0,A[1]+math.sin(a)*(2.5+k*5),zt+2.4,.5,.5,2.2,TR,a)
        v=p.buffer(.9,join_style=1); S.vach(v,zt+4.4,zt+5.5,TR); S.phang(v.difference(p.buffer(-1.7,join_style=2)),zt+5.5,TR); S.phang(v.difference(p.buffer(-1.7,join_style=2)),zt+4.4,TR,.6)
        for x,y in((150,300),(420,360),(445,480)) if ps is B[0] else ((290,900),(480,650),(500,760)): e=c(x+d[0],y+d[1]); S.hop(*e,zt,7,5,3.6,XAM,rad(12))
    # cau noi tren cao giua hai thap
    # vuon tren cao noi hai thap o tang 22; phong tap noi hai thap o tang 4 (theo mat bang tang)
    u=vm('gl','cau'); S.khoi(u.buffer(-.1),z0+18*H-1.1,z0+18*H,TR,DA); S.vach(u,z0+18*H-1.1,z0+18*H+1.15,TR,.9); S.phang(u.buffer(-.8).difference(u.buffer(-2.6)),z0+18*H+.35,HANG); rai_cay(M,u.buffer(-1.2),5,rng,(2,3.2),z0+18*H)
    o_kinh(M,'gym',3.3,H,KINH,TR); thap(M,u,z0,1,H,lambda *a:'gym',3.3,SAN,TR,vien_cao=1.1,goc=TR)
    che=ops.unary_union(ths+[u])
    # ho boi, san the thao tren de
    q4=lambda t:orient(Polygon([(x,W(y)) for x,y in canh4(t)])); tr=de.buffer(-1.2).difference(che.buffer(1)); cat=lambda t,b=0:q4(t).buffer(b).intersection(tr)
    dao=q4('dao'); w=q4('ho').buffer(2).buffer(-2).intersection(tr).difference(dao.buffer(.6)); hs=[w,cat('be',1.5),cat('nuoc1'),cat('nuoc2')]; GO=vl('sanGo','#8a6a4c',7)
    for h in hs:
        for g in getattr(h,'geoms',[h]):
            if g.area>8: ho(M,orient(g),z0,TR,NUOC)
    S.khoi(orient(dao),z0,z0+.35,GO,GO); S.phang(cat('tennis'),z0+.06,CAM); S.phang(cat('san'),z0+.09,vl('sanTT','#4c8a52')); vuon=[]
    for k in range(1,7):
        g=cat(f'co{k}').difference(ops.unary_union(hs).buffer(1.2)); S.phang(g,z0+.06,CO); vuon.append(g)
    rai_cay(M,ops.unary_union(vuon).buffer(-.8),70,rng,(3,5.5),z0)
    bo=q4('ho').buffer(1.6).exterior
    for k in range(26):
        p=bo.interpolate(k/26,normalized=True)
        if tr.contains(p) and not any(h.contains(p) for h in hs): M.dat('du',p.x,p.y,z0,k,1,128)
    # tuong nuoc mat tay
    A,Bq=np.array(c(225,360)),np.array(c(292,615)); m=(A+Bq)/2; g=math.atan2(*(Bq-A)[::-1]); nn=np.array([math.sin(g),-math.cos(g)]); nn=nn if np.dot(nn,m-[de.centroid.x,de.centroid.y])>0 else -nn
    S.hop(*(m+nn*1.0),.3,np.hypot(*(Bq-A)),1.0,z0+.2,vl('tuongDa','#6e7672'),g); S.hop(*(m+nn*1.6),7,4,.2,2.6,VANG,g); S.hop(*(m+nn*3.4),.0,np.hypot(*(Bq-A))+2,4,.5,TR,g); S.hop(*(m+nn*3.4),.4,np.hypot(*(Bq-A))+1,3.4,.15,NUOC,g)
    ngo=de.buffer(9,join_style=2); hang_cay(M,LineString(ngo.buffer(-3).exterior.coords),7,rng,(5,8))
    return M
import os
HERE=os.path.dirname(os.path.abspath(__file__))
{'glory':glory}[AI]().xuat(ra)
