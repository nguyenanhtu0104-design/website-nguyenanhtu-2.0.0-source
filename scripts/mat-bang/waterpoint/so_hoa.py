# Buoc cuoi doc du lieu Waterpoint: can cac tep trung gian do buoc/*.py tao ra tu mat bang goc (khong de trong kho).
import json,numpy as np,cv2,math,re
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union as U
D=json.load(open('wp0.json')); S='/home/claude/src/assets/tools/'
# ---------- The Aqua: mat tien theo ten duong tren mat bang chu dau tu
R={}
def f(d,h,*n): 
    for k in n: R[f'D{d}-{k:02d}']=h
r=lambda a,b:range(a,b+1)
f(1,'L',*r(1,6));f(2,'L',*r(1,8));f(3,'R',*r(1,4));f(4,'R',*r(1,6));f(4,'U',*r(7,12));f(5,'D',*r(1,10));f(7,'D',*r(1,10));f(6,'U',*r(1,7));f(6,'D',*r(8,14));f(8,'U',1,2,3);f(8,'D',4,5,6);f(9,'L',*r(1,4));f(9,'R',*r(5,8));f(10,'L',*r(1,4))
f(11,'U',*r(1,7));f(11,'D',*r(8,14));f(12,'U',1,2,3);f(12,'D',4,5,6);f(13,'L',1,2,3,4);f(13,'R',14,15,16);f(13,'U',10,11,12,13);f(13,'D',5,6,7,8,9);f(14,'U',1,2,3);f(14,'L',4,5,6,11);f(14,'R',7,8,9,10);f(14,'D',12,13,14);f(15,'U',*r(1,8));f(15,'L',*r(9,13))
f(16,'R',1,2);f(17,'R',*r(1,4));f(18,'D',*r(1,10));f(19,'D',*r(1,5));f(19,'L',*r(6,10));f(20,'U',*r(1,7));f(20,'D',*r(8,14));f(21,'U',1,2,3);f(21,'D',4,5,6);f(22,'U',*r(1,7));f(22,'D',*r(8,14));f(23,'U',1,2,3);f(23,'D',4,5,6)
f(24,'L',1);f(24,'U',*r(2,8));f(25,'U',1,2,3,4);f(25,'L',5,6);f(26,'D',*r(1,5));f(27,'D',*r(1,5));f(27,'R',*r(6,10));f(28,'R',1,2);f(28,'U',*r(3,8));f(29,'U',*r(1,7));f(29,'L',*r(8,13));f(30,'R',*r(1,6));f(30,'D',7,8);f(30,'L',*r(9,13))
XO=6.6; H=dict(L=180+XO,R=XO,U=90+XO,D=-90+XO)
for o in D['aqua']:
    P=np.array(o['P']); e=np.roll(P,-1,0)-P; L=np.hypot(*e.T); ph=math.degrees(np.angle((L**1.5*np.exp(4j*np.arctan2(e[:,1],e[:,0]))).sum())/4); h=H[R[o['ma']]]
    o['g']=round(min((ph+90*k for k in range(-4,8)),key=lambda a:abs((a-h+180)%360-180)),2)
    q=Polygon(P).buffer(0); o['P']=[[round(x,2),round(y,2)] for x,y in q.simplify(.35).exterior.coords[:-1]]
AQ=U([Polygon(o['P']).buffer(0) for o in D['aqua']])
kenh=[x for x in D['nuoc'] if x['A']>60 and x['f']<.62 or x['A']>280]; ho=[x['r'] for x in D['nuoc'] if 14<x['A']<130 and x['f']>.6]
print('ho boi',len(ho),'kenh',len(kenh))
# ---------- Park Village, Nagomi: tam lo cu, mat tien theo tim duong tren anh ve tinh
mb=json.load(open(S+'waterpoint-sa-ban/mat-bang.json')); can={c['ma']:c for c in json.load(open(S+'waterpoint-sa-ban/can-ho.json'))['can']}
pv_=lambda P:[(450+x/3.2,900-y/3.2) for x,y in P]; rn_=lambda P:[(300+x/3.2,1300-y/3.2) for x,y in P]
DP=dict(pv=[pv_(p) for p in([(430,905),(560,740),(700,590),(850,440),(1000,310),(1075,262),(1130,290),(1160,380),(1130,450)],[(590,1012),(660,870),(800,690),(900,590),(1040,465),(1110,460)],[(810,690),(980,850),(1010,842)],[(210,705),(300,800),(430,905),(520,965),(590,1012),(700,1012),(850,930),(960,850),(1010,842),(1060,690),(1110,560),(1120,470)],[(430,905),(330,1000),(250,960)],[(330,1000),(420,1060)],[(1160,420),(1360,480)])],
 rn=[rn_(p) for p in([(130,500),(230,360),(310,242),(440,270),(490,185),(560,180),(750,210),(830,280),(985,470),(1160,650)],[(440,280),(320,540),(420,625),(520,718)],[(560,288),(650,350),(760,480),(858,590)],[(440,330),(530,455),(640,595)],[(520,712),(620,595),(745,520),(858,590)],[(540,900),(700,760),(860,610),(985,480)],[(640,990),(790,860),(945,725),(955,690),(880,605)],[(700,1110),(900,920),(1150,730)])])
KQ={}
for k in('pv','rn'):
    TL=[LineString(p) for p in DP[k]]; KQ[k]=[]
    for h in mb[k]['hop']:
        x,y,w,d,g,_,t,_,ma=h[:9]; Y=540-y; a=math.radians(g)+math.pi/2; best=min(((min(l.distance(Point(x+math.cos(b)*d*.5,Y+math.sin(b)*d*.5)) for l in TL),b) for b in(a,a+math.pi)))
        c=can.get(ma); KQ[k].append(dict(ma=ma,x=round(x,2),y=round(Y,2),w=w,d=d,g=round(math.degrees(best[1])%360,2),t=t,m=(c or {}).get('mauEra') or ''))
# ---------- khu da xay: mai do tren anh ve tinh
def mai(tep,x0,y1,vung,dk):
    im=cv2.imread(tep); a=cv2.GaussianBlur(im,(0,0),.8); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(int); B,G,R_=[a[...,i].astype(int) for i in range(3)]
    m=dk(hsv,R_,G,B).astype(np.uint8); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((3,3))); M=np.zeros(m.shape,np.uint8); cv2.fillPoly(M,[np.array([((x-x0)*2,(y1-y)*2) for x,y in vung],np.int32)],1); m*=M
    O=[]; dt=cv2.distanceTransform(m,cv2.DIST_L2,5); n,lb=cv2.connectedComponents((dt>3.2).astype(np.uint8)); ws=cv2.watershed(im.copy(),np.where((dt>3.2),lb,0).astype(np.int32)+0) if 0 else None
    for i in range(1,n):
        c,_=cv2.findContours(cv2.dilate((lb==i).astype(np.uint8),np.ones((7,7))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea); A=cv2.contourArea(c)/4
        if A<40: continue
        (cx,cy),(w,h),g=cv2.minAreaRect(c); f=A*4/(w*h+1)
        if w<h: w,h,g=h,w,g+90
        O.append([round(x0+cx/2,2),round(y1-cy/2,2),round(w/2,2),round(h/2,2),round(-g,2),round(f,2)])
    return O
nau=lambda h,R_,G,B:(R_-G>16)&(R_>85)&(R_<185)&(h[...,1]>45)&(h[...,1]<130)&(h[...,0]<14)
vang=lambda h,R_,G,B:(h[...,0]>14)&(h[...,0]<24)&(h[...,1]>60)&(R_>120)&(R_-B>38)&(R_-G>8)
s=lambda P:[(-180+x/2.4,200-y/2.4) for x,y in P]; s2=lambda P:[(-60+x/2,1160-y/2) for x,y in P]
A1=s([(110,320),(900,255),(1010,250),(1010,775),(190,820)]); 
A1m=mai('z1.png',-180,200,A1,nau); A1v=mai('z1.png',-180,200,A1,vang); RV=s2([(0,840),(520,380),(700,30),(800,60),(1080,240),(1080,460),(320,1190),(0,900)]); RVm=mai('z2.png',-60,1160,RV,nau); RVv=mai('z2.png',-60,1160,RV,vang)
for t,q in(('A1 nau',A1m),('A1 vang',A1v),('RV nau',RVm),('RV vang',RVv)): print(t,len(q),sorted(round(x[2]) for x in q)[-15:],sorted(round(x[3]) for x in q)[-15:])
# ---------- cay that
def cay(tep,x0,y1,tranh,cach,toiDa,vung=None):
    im=cv2.imread(tep); b=cv2.GaussianBlur(im,(0,0),1.6).astype(int); B,G,R_=b[...,0],b[...,1],b[...,2]; v=(G-(R_+B)/2); s_=((v>9)&(G<92)).astype(float)*(140-G); O=[]; q=np.argwhere(s_>0); w=s_[s_>0]; o=np.argsort(-w); ban=np.zeros(s_.shape,bool); r=int(cach*2)
    for i in o:
        y,x=q[i]
        if ban[y,x]: continue
        ban[max(0,y-r):y+r,max(0,x-r):x+r]=True; p=(x0+x/2,y1-y/2)
        if vung is not None and not vung.contains(Point(p)): continue
        if tranh.contains(Point(p)): continue
        O.append([round(p[0],1),round(p[1],1)])
        if len(O)>=toiDa: break
    return O
hc=lambda q:U([Polygon(cv2.boxPoints(((x,y),(w,h),g)).tolist()) for x,y,w,h,g,_ in q])
CA=dict(aqua=cay('sat_aq.png',-400,100,AQ.buffer(1.8),6.5,900,AQ.buffer(26)),a1=cay('z1.png',-180,200,hc(A1m+A1v).buffer(1),7,520,Polygon(A1).buffer(4)),rv=cay('z2.png',-60,1160,hc(RVm+RVv).buffer(1),7,620,Polygon(RV).buffer(10)))
print({k:len(v) for k,v in CA.items()})
json.dump(dict(neo=[10.655,106.452],aqua=D['aqua'],kenh=[x['P'] for x in kenh],hoBoi=ho,pv=KQ['pv'],rn=KQ['rn'],duong={k:[[[round(a,1),round(b,1)] for a,b in p] for p in v] for k,v in DP.items()},aquaria=A1m,aquariaPho=A1v,rivera=RVm,riveraPho=RVv,cay=CA),open('/home/claude/src/scripts/mat-bang/waterpoint/waterpoint.json','w'),separators=(',',':'))
for tep,x0,y1,ds,o in(('z1.png',-180,200,A1m+A1v,'k1.jpg'),('z2.png',-60,1160,RVm+RVv,'k2.jpg')):
    b=cv2.imread(tep)
    for x,y,w,h,g,_ in ds: cv2.polylines(b,[cv2.boxPoints((((x-x0)*2,(y1-y)*2),(w*2,h*2),-g)).astype(np.int32)],True,(0,255,255),1)
    cv2.imwrite(o,b)
