import numpy as np,cv2,json
from PIL import Image
tp=json.load(open('tp.json')); im=np.array(Image.open('b-1.png').convert('L')).astype(int)
R=lambda p,a,b:[f'{p}-{i:02d}' for i in(range(a,b+1) if a<=b else range(a,b-1,-1))]
def row(typ,y,x0,x1,tol=30): return sorted([o for o in tp if o['loai']==typ and abs(o['c'][1]-y)<tol and x0<o['c'][0]<x1],key=lambda o:o['c'][0])
RONG={'T1-01':0,'T1-06':-1,'T2-01':0,'T2-08':-1,'T3-01':0,'T3-19':-1,'T1-16':0,'T1-13':-1,'T2-30':0,'T2-23':-1,'T3-50':0,'T3-32':-1,'T4-01':0,'T4-17':-1,'T4-26':0,'T4-45':-1,'T5-01':0,'T5-16':-1}
def split(o,n,goc=None,dau=''):
    """cat khoi thanh n can theo vach trang; tra ve ds da giac (px) tu dau nay sang dau kia theo truc dai"""
    P=cv2.convexHull(np.array(o['poly'],np.float32))[:,0].astype(float); r=cv2.minAreaRect(P.astype(np.float32)); (cx,cy),(w,h),a=r; a=np.radians(a); u=np.array([np.cos(a),np.sin(a)]); v=np.array([-u[1],u[0]])
    if w<h: u,v=v,-u; w,h=h,w
    if goc is not None and np.dot(u,goc)<0: u=-u; v=-v
    c=np.array([cx,cy]); ds=[-w/2,w/2]
    if n>2:
        e=RONG.get(dau); g=32.0 if e is not None else w/n; ds=[-w/2+(w-n*g if e==0 else 0)*(i>0)+g*i for i in range(n)]+[w/2]
    elif n>1:
        t=np.arange(int(-w/2)+8,int(w/2)-8); pr=[]
        for q in t:
            s=[im[int(round(p[1])),int(round(p[0]))] for k in np.linspace(-h*.42,h*.42,40) for p in[c+u*q+v*k]]; pr.append(np.percentile(s,35))
        pr=np.array(pr,float); pr-=cv2.blur(pr.reshape(1,-1),(25,1)).ravel(); cand=[]
        for i in np.argsort(-pr):
            if all(abs(t[i]-x)>(w/n)*.55 for x in cand): cand.append(t[i])
            if len(cand)==n-1: break
        ds=[-w/2]+sorted(cand)+[w/2]
    from shapely.geometry import Polygon
    G=Polygon(P).buffer(0); out=[]
    for a_,b_ in zip(ds,ds[1:]):
        q=Polygon([c+u*x+v*y for x,y in((a_,-h),(b_,-h),(b_,h),(a_,h))]).intersection(G); out.append(q if q.geom_type=='Polygon' else max(q.geoms,key=lambda g:g.area))
    return out,np.diff(ds)
U={}
def gan(ds,ma,dem,goc=None):
    i=0
    for o,n in zip(ds,dem):
        ps,w=split(o,n,goc,ma[i]); 
        for p in ps: U[ma[i]]=p; i+=1
        if n>2: print(ma[i-n],ma[i-1],np.round(w))
    assert i==len(ma),(i,len(ma),ma[0])
X=np.array([1.,0])
t=row('T',1535,0,9999); print([round(o['c'][0]) for o in t]); gan(t,R('T1',1,9)+R('T2',1,15)+R('T3',1,24),[5,4,7,8,8,10,6],X)
t=row('T',1623,0,9999); gan(t,R('T1',16,10)+R('T2',30,16)+R('T3',50,25),[3,4,7,8,8,10,8],X)
t=row('T',1770,0,9999); gan(t,R('T4',1,53)+R('T5',1,19),[7,9,9,9,10,9,5,10,4],X)
t=row('SD',1304,0,2000,8); gan(t,R('SD1',1,8)+R('SD2',1,10)+R('SD3',1,8),[2]*13,X)
t=row('SD',1384,0,2000,8); gan(t,R('SD1',16,9)+R('SD2',20,11)+R('SD3',16,9),[2]*13,X)
t=row('SD',1068,900,1900,8); gan(t,R('SD4',16,1),[2]*8,X)
t=row('SD',1149,900,2000,8); gan(t,R('SD4',17,34),[2]*9,X)
k={o['k']:o for o in tp}; S=lambda i,a,b,g: gan([k[i]],[f'SD{a}-{b[0]:02d}',f'SD{a}-{b[1]:02d}'],[2],np.array(g,float))
for i,b in((24,(18,17)),(28,(16,15)),(32,(14,13)),(37,(12,11)),(39,(10,9)),(48,(8,7)),(35,(1,2)),(38,(3,4)),(49,(5,6))): S(i,5,b,(-.4,.9))
for i,b in((23,(19,20)),(25,(21,22)),(26,(23,24)),(29,(25,26)),(31,(27,28)),(34,(29,30)),(27,(38,37)),(30,(36,35)),(33,(34,33)),(36,(32,31))): S(i,5,b,(.86,.5))
for i,b in((59,(8,7)),(74,(6,5)),(90,(4,3)),(91,(2,1)),(73,(9,10)),(89,(11,12)),(92,(13,14)),(88,(1,2)),(93,(3,4))): S(i,7 if i in(88,93) else 6,b,(.5,.85))
S(94,7,(5,6),(1,0))
from shapely.geometry import Polygon
dv=[o for o in tp if o['loai']=='DV']; P=lambda o:Polygon(o['poly']).convex_hull
sp={'DV3-01':103,'DV4-01':109,'DV5-01':117,'DV6-01':123,'DV7-01':131,'DV8-01':137,'DV9-01':141,'DV10-01':143}
for m,i in sp.items(): U[m]=P(k[i])
con=[o for o in dv if o['k'] not in sp.values()]; d1=sorted([o for o in con if o['c'][0]<870 and o['c'][1]>420],key=lambda o:o['c'][1]); d11=sorted([o for o in con if o['c'][0]>2250],key=lambda o:o['c'][0]); d2=sorted([o for o in con if o not in d1 and o not in d11],key=lambda o:o['c'][0])
print(len(d1),len(d2),len(d11))
for p,d in(('DV1',d1),('DV2',d2),('DV11',d11)):
    for i,o in enumerate(d): U[f'{p}-{i+1:02d}']=P(o)
print(len(U))
json.dump({m:[list(c) for c in p.exterior.coords[:-1]] for m,p in U.items()},open('nha.json','w'))
from PIL import ImageDraw
v=Image.open('b-1.png').convert('RGB'); d=ImageDraw.Draw(v)
for m,p in U.items(): d.line(list(p.exterior.coords),fill='red',width=3); c=p.centroid; d.text((c.x-14,c.y+14),m[-5:],fill='yellow')
v.crop((330,240,3260,1820)).resize((1980,1068)).save('/tmp/v.png'); v.crop((1500,1100,3260,1820)).save('/tmp/v2.png')
