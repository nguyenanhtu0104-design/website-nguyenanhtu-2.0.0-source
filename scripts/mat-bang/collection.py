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
    x0=x1-1169 if k=='3A1' else x0; AN[k]=im.crop((x0,y0,x1+1,y1+1)).point(lambda v:int((v/255)**2.6*255)); e=im.crop((max(0,x0-30),max(0,y0-30),x1+30,y1+30)); e.thumbnail((900,900)); f=f'oc-{k.lower()}.webp'; e.save(os.path.join(RA,f),quality=80); g_=next(Polygon(c[5]).bounds for c in J['can'] if c[2]==(k if k!='2D' else '2A')); print(k,AN[k].size,'ti le',round(AN[k].width/AN[k].height,3),round((g_[2]-g_[0])/(g_[3]-g_[1]),3)); mau[ten]={'anh':'tang/'+f+'?v=2.173.0'}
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
tang('2','Tầng 2',[2],loc(t2)); tang('3','Tầng 3–6',[3,4,5,6],G); tang('7','Tầng 7',[7],loc(t7)); tang('8','Tầng 8–10',[8,9,10],loc(t8))
D.luu(toa=['A1','A2','B1','B2','C1','C2','C3','D'],tenToa={},loai={f'{n}PN':f'{n} phòng ngủ' for n in(2,3,4)},cao={1:0,**{f:round(4.2+(f-2)*3.3,2) for f in range(2,11)}},maMau='{toa}.{tang2}.{so}',mau=mau,nguon='Mã căn, mẫu căn và diện tích theo tài liệu mẫu căn của CapitaLand. Tầng 1 (61 căn sân vườn và nhà phố) chưa dựng. Số căn, tầng có thể được điều chỉnh theo phê duyệt.')
soat(D,'/tmp/oc.png')
