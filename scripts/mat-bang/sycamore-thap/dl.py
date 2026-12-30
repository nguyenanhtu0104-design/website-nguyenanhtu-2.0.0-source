"""Gop lo The Orchard va Orchard Mansion ra scripts/mo-hinh/sycamore-thap.json (met tren sa ban vung: x dong, y nam)."""
import json,math,numpy as np
from shapely.geometry import Polygon,Point,MultiPoint
from shapely import ops,affinity
import cv2,shapely
N=json.load(open('nha.json')); lo=json.load(open('lo.json')); Mo,to=[np.array(v) for v in json.load(open('khop.json'))]; U=json.load(open('man.json')); Mm,tm=[np.array(v) for v in json.load(open('khopm.json'))]
_p=Polygon(U['nha']['SD9-17']); _x=425*2485/1900      # hai can dinh nhau khi tach mau
from shapely.geometry import box as _b
U['nha']['SD9-18']=[list(c) for c in _p.intersection(_b(0,0,_x-2,9999)).exterior.coords[:-1]]; U['nha']['SD9-17']=[list(c) for c in _p.intersection(_b(_x+2,0,9999,9999)).exterior.coords[:-1]]
wo=lambda p:(np.asarray(p,float)@Mo.T+to); wm=lambda p:(np.asarray(p,float)@Mm.T+tm)
CH={}
def chu(p,a,b,s):
    r=range(a,b+1) if a<=b else range(a,b-1,-1); s=s.replace(' ',''); assert len(s)==len(r),(p,a,len(s),len(r))
    for i,c in zip(r,s): CH[f'{p}-{i:02d}']=c
chu('T1',1,9,'ABCAABCCA'); chu('T1',16,10,'ABBACCA'); chu('T2',1,15,'AACCABB ABBCCBCA'); chu('T2',30,16,'ACBBCAA BBABBACA'); chu('T3',1,24,'AAABBCBB AABCCAABAA BACBBA'); chu('T3',50,25,'ACBCCBBB AABCCAAABB ABABBCCA')
chu('T4',1,53,'ACAABAA BCBBACBBB ACCACBBCA ACAABBAAA ABBAABBCCA BABCCABCA'); chu('T5',1,19,'ABCAB ABCCABCAAB ABBA')
def mau(m):
    k=lo.get(m); 
    if m[0]=='T':
        k={'TT2':'TT','TG2':'TG','TGM2':'TGM','TC2':'TC','TCM2':'TCM',None:'TTM'}.get(k,k); return k+'-'+CH[m]
    if k is None: return 'SDM' if m[:2]=='SD' else 'V1M'
    return {'V31':'V3.1','V31M':'V3.1M','V32':'V3.2','V32M':'V3.2M'}.get(k,k)
def huong(m):
    p,i=m.split('-'); i=int(i)
    if p=='T1': return (0,-1) if i<=9 else (0,1)
    if p=='T2': return (0,-1) if i<=15 else (0,1)
    if p=='T3': return (0,-1) if i<=24 else (0,1)
    if p in('T4','T5'): return (0,-1)
    if p in('SD1','SD3'): return (0,-1) if i<=8 else (0,1)
    if p=='SD2': return (0,-1) if i<=10 else (0,1)
    if p=='SD4': return (0,-1) if i<=16 else (0,1)
    if p=='SD5': return (.87,.45) if i<=6 else (-.87,-.45) if i<=18 else (.5,-.86) if i<=30 else (-.5,.86)
    if p=='SD6': return (-.8,.55) if i<=8 else (.85,-.5)
    if p=='SD7': return (-.9,.3) if i<=4 else (0,1)
    return {'DV1':(.87,.45),'DV2':(-.5,.86),'DV11':(-.55,.83),'DV3':(.5,-.86),'DV4':(-.5,.86),'DV5':(.87,.45),'DV6':(.5,-.86),'DV7':(0,-1),'DV8':(0,1),'DV9':(-.6,.8),'DV10':(.6,-.8)}[p]
def huongm(m):
    p,i=m.split('-'); i=int(i)
    if p=='SD8': return (.1,-1) if i<=8 else (-.1,1)
    if p=='SD9': return (.1,-1) if i<=8 else (0,1)
    if p=='SD10': return (0,-1) if i<=6 else (0,1)
    if p=='SD11': return (1,0)
    if p=='SD12': return (-.6,-.8)
    return {'DV12':(.87,.5),'DV13':(-.87,.4),'DV14':(0,1),'DV15':(0,-1),'DV16':(0,-1),'DV17':(0,1),'DV18':(0,-1),'DV19':(0,1),'DV20':(-.7,-.7)}[p]
KT={'T':(6,10.5),'SD':(8,11),'V1':(8.02,11.02),'V2':(10.7,10.4),'V3.1':(10.42,9.6),'V3.2':(10.72,9.6)}
KM={'SD1A':(8,11),'SD1B':(8,11),'SD1C':(8,11),'V1A':(9,11),'V1B':(9,11),'V2A':(9.9,11),'V2B':(9.9,11)}
ds=[]
def nha(ma,mk,P,h,w,d,da,cap=None,**kw):
    r=cv2.minAreaRect(np.array(P if cap is None else np.r_[P,cap],np.float32)); a=math.radians(r[2]); best=max(((math.cos(a+k*math.pi/2),math.sin(a+k*math.pi/2)) for k in range(4)),key=lambda v:v[0]*h[0]+v[1]*h[1])
    F=best; R=(-F[1],F[0])                       # R: ben phai nguoi dung ngoai duong nhin vao nha (ban do y nam)
    R=(-F[1],F[0]); 
    Q=np.array(P); u=Q@np.array(R); v=Q@np.array(F); ds.append(dict(ma=ma,mau=mk,da=da,F=[round(F[0],4),round(F[1],4)],R=R,u=(u.min(),u.max()),v=(v.min(),v.max()),w=w,d=d,P=[[round(float(x),2),round(float(y),2)] for x,y in P],**kw))
for m,P in N.items():
    cap=None
    if m[:2]=='SD': q=min((x for x in N if x!=m and x[:3]==m[:3]),key=lambda x:Polygon(N[x]).distance(Polygon(P))*50+math.dist(np.mean(N[x],0),np.mean(P,0))); cap=wo(N[q])
    k=mau(m); hF=wo([huong(m)])[0]-to; b=k.split('-')[0]; t='T' if m[0]=='T' else 'SD' if m[:2]=='SD' else b.rstrip('M'); nha(m,k,wo(P),hF,*KT[t],'o',cap)
for m,P in U['nha'].items(): k,dat,san=U['ds'][m]; Z=U['nha']; q=min((x for x in Z if x!=m and x.split('-')[0]==m.split('-')[0]),key=lambda x:Polygon(Z[x]).distance(Polygon(P))*50+math.dist(np.mean(Z[x],0),np.mean(P,0))) if m[:2]=='SD' else None; nha(m,k,wm(P),huongm(m),*KM[k],'m',wm(Z[q]) if q else None,dat=dat,san=san)
# nhin tu duong vao: duong o phia F, nguoi nhin theo -F; ben phai = quay (-F) theo chieu kim dong ho tren ban do (x dong, y nam): right = (-(-F_y)... kiem bang tich
C={o['ma']:o for o in ds}
def phai(F): d=(-F[0],-F[1]); return (-d[1],d[0])   # ban do y nam: quay phai cua (dx,dy) la (-dy,dx)
for o in ds:
    F=o['F']; R=phai(F); Q=np.array(o['P']); u=Q@np.array(R); v=Q@np.array(F); u0,u1,v0,v1=u.min(),u.max(),v.min(),v.max(); k=o['mau']; m=-1 if (k.startswith(('TTM','TGM')) or k.startswith(('TC-','TC2')) or k in('SD','SDC','SDF','V1','SD1C','V1A','V2B')) else 1
    if k.startswith('TC-'): m=-1
    if k in('V2','V3.1','V3.2'): m=1
    if k in('V2M','V3.1M','V3.2M'): m=-1
    if k=='V1M': m=-1
    if k=='V1': m=1
    o['m']=m; o['g']=round(math.atan2(F[0],F[1]),4)   # truc -y cua mo hinh ve huong F (Y bac = -y nam)
    w,d=o['w'],o['d']; tuong=k.startswith('T') or k.startswith('SD')
    cu=(u0+u1)/2; cv_=(v0+v1)/2
    if k.startswith(('TC','SD')) :                  # sat tuong chung: ben trai neu m=1, ben phai neu m=-1
        cu=u0+w/2 if m==1 else u1-w/2
    if k.startswith('SD1') or k.startswith('V') and o['da']=='m': cv_=(v0+v1)/2
    c=np.array(R)*cu+np.array(F)*cv_; o['tam']=[round(float(c[0]),2),round(float(c[1]),2)]
    for q in('R','u','v'): o.pop(q)
    o['xet']=(u1-u0,v1-v0)
# kiem: can song lap, tuong chung phai la phia ke can ben canh
def ke(o):
    b=min((q for q in ds if q is not o and q['da']==o['da'] and q['ma'].split('-')[0]==o['ma'].split('-')[0]),key=lambda q:Polygon(q['P']).distance(Polygon(o['P']))*100+math.dist(np.mean(q['P'],0),np.mean(o['P'],0))); return b
sai=[]
for o in ds:
    if o['ma'][:2]=='SD':
        b=ke(o); R=phai(o['F']); s=np.dot(np.array(np.mean(b['P'],0))-np.mean(o['P'],0),R); 
        if (s>0)==(o['m']==1): sai.append((o['ma'],o['mau'],b['ma']))
for a,_,_ in sai: o=C[a]; o['m']*=-1; R=phai(o['F']); o['tam']=[round(o['tam'][0]+R[0]*0,2),o['tam'][1]]
print('tuong chung sai phia',len(sai),sai[:12])
# lo dat: vung gan nha nhat, trong khoang lui san vuon
def chia(da,bf):
    A=[o for o in ds if o['da']==da]; pts=[];own=[]
    for i,o in enumerate(A):
        L=Polygon(o['P']).buffer(-.25).exterior; n=int(L.length/.5)
        for k in range(n): q=L.interpolate(k*.5); pts.append((q.x,q.y)); own.append(i)
    V=None; z_=dict.fromkeys((round(a,2),round(b,2)) for a,b in pts); m_={}
    for (a,b),i in zip(pts,own): m_.setdefault((round(a,2),round(b,2)),i)
    pts=list(m_); own=list(m_.values())
    if V is None:
        from scipy.spatial import cKDTree
        G=list(ops.voronoi_diagram(MultiPoint(pts)).geoms); T=cKDTree(pts); cell=[[] for _ in A]
        for g in G: cell[own[T.query(g.representative_point().coords[0])[1]]].append(g)
    else:
        cell=[[] for _ in A]
        for g,i in zip(V,own): cell[i].append(g)
    for o,c in zip(A,cell):
        P=Polygon(o['P']); F=np.array(o['F']); q=ops.unary_union([P.buffer(bf,join_style=2),affinity.translate(P,*(F*bf*1.15)).buffer(bf*.7,join_style=2)]).intersection(ops.unary_union(c)).simplify(.25); q=q if q.geom_type=='Polygon' else max([g for g in getattr(q,'geoms',[]) if g.area>1] or [P],key=lambda g:g.area); o['lo']=[[round(x,2),round(y,2)] for x,y in q.exterior.coords[:-1]]; o['Slo']=q.area
chia('o',1.9); chia('m',2.5)
for t in('T4-10','SD2-05','DV2-05','DV1-04'): print(t,round(C[t]['Slo'],1),C[t]['xet'])
print('Mansion lo do/cong bo',np.percentile([o['Slo']/o['dat'] for o in ds if o['da']=='m'],[0,25,50,75,100]).round(2))
t3=lambda *p:wo([(x/1.5+440,y/1.5+240) for x,y in p]).round(2).tolist(); t4=lambda *p:wo([(x/1.33333+1440,y/1.33333+560) for x,y in p]).round(2).tolist(); t5=lambda *p:wo([(x/1.6+2240,y/1.6+1000) for x,y in p]).round(2).tolist()
f=2485/1900; a1=lambda *p:wm([(x*f,y*f) for x,y in p]).round(2).tolist(); a2=lambda *p:wm([(x*f,y*f+1700) for x,y in p]).round(2).tolist()
cq=dict(ranhO=wo([(563,1808),(3190,1808),(3232,1790),(3150,1560),(2950,1350),(2560,1140),(2180,960),(867,268),(845,300),(590,890),(330,1210),(300,1290),(560,1790)]).round(2).tolist(),
 ranhM=a1((1130,480),(1162,480),(1205,555),(1262,660))+a2((1650,178),(1692,330),(1665,362),(1570,378),(1390,448),(1150,558),(960,692),(760,872),(610,1048),(490,1168),(385,1188),(355,700),(352,320),(420,250),(580,90))+a1((660,1232),(780,1062),(1060,540)),
 dao=t3((930,850),(1000,850),(1280,1040),(1270,1100),(870,1100),(850,1010)),club=t4((668,935),(780,935),(1030,1045),(1100,1085),(1080,1160),(1040,1180),(668,1180)),
 hoClub=[t4((785,955),(830,955),(890,990),(905,1025),(860,1010),(785,975)),t4((850,1105),(940,1095),(970,1070),(1030,1080),(1070,1130),(1060,1160),(845,1155)),t4((830,1060),(880,1045),(915,1065),(910,1085),(835,1085))],nhaClub=t4((690,960),(830,960),(830,1160),(690,1160)),trung=t4((800,1040))[0],
 pier=t5((888,715),(935,735),(975,790),(1060,850),(1040,890),(940,880),(915,800)),congNuoc=[t4((805,745),(860,750),(890,790),(885,850),(855,855),(865,800),(840,765)),t4((975,905),(985,850),(1030,820),(1075,830),(1070,850),(1020,850),(1000,905))],cong=t4((985,690),(940,740)),
 doi=a1((1160,800),(1062,1005),(1290,1020)),hoDoi=a1((1160,890))[0],hoMc=a2((445,285),(550,150),(610,165),(590,205),(545,225),(520,250)),nhaMc=a2((565,165),(665,180),(645,285),(560,280)),qt=a2((585,768))[0],qtv=a2((500,715),(690,715),(710,740),(525,915),(495,900)),
 le=[a2((740,105),(1000,155)),a2((1050,160),(1390,185))])
json.dump({'nha':ds,'canh':cq},open('/home/claude/web/scripts/mo-hinh/sycamore-thap.json','w'),ensure_ascii=False,separators=(',',':')); import os; print(os.path.getsize('/home/claude/web/scripts/mo-hinh/sycamore-thap.json')//1024,'KB',len(ds))
from collections import Counter; print(Counter(o['mau'] for o in ds))
