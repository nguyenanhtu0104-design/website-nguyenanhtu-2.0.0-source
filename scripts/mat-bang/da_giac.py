"""Ve ranh tung can (truong p) tren mat bang tang: to loang tu tam can trong vung to mau cua can, tuong la vat can; roi gan tuong cho can gan nhat.
python3 da_giac.py <du an> [...]   Doi chieu dien tich da giac voi dien tich ghi tren ban ve; anh soat o /tmp/dg-<du an>.jpg"""
import sys,os,json,math,numpy as np,cv2
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
RA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/tang')
def tach(im,ds,vien,tol=20,co=2,sac=False):
    """im RGB, ds {khoa:(x,y)} px, tra ve {khoa: da giac}"""
    a=np.asarray(im).astype(np.int16); H,W=a.shape[:2]; keys=list(ds)
    mk=Image.new('L',(W,H),0); [ImageDraw.Draw(mk).polygon([tuple(p) for p in v],fill=1) for v in vien]; trong=nd.binary_dilation(np.asarray(mk)>0,iterations=6)
    mau=[]
    for k in keys:                                    # mau nen cua can: mode quanh tam
        x,y=map(int,ds[k]); q=a[max(0,y-26):y+27,max(0,x-26):x+27].reshape(-1,3); q=q[q.max(1)>70]; c=(q//10); u,n=np.unique(c,axis=0,return_counts=True); m=u[n.argmax()]; mau.append(np.median(q[(np.abs(c-m)<=1).all(1)],axis=0))
    mau=np.array(mau); nhom=[]; idx=[]
    for m in mau:
        j=next((i for i,g in enumerate(nhom) if np.abs(g-m).max()<9),None)
        if j is None: nhom.append(m); j=len(nhom)-1
        idx.append(j)
    if sac: nhom=[np.array([238.,238,238])]; idx=[0]*len(keys)
    ra=np.full((H,W),-1,np.int32); bd=np.full((H,W),1e9)
    for j,m in enumerate(nhom):
        ne=nd.binary_opening((a.max(-1)-a.min(-1)>=8)&(a.min(-1)>60)&~((a[...,0]>200)&(a[...,1]<90)),iterations=1) if sac else np.abs(a-m).max(-1)<tol; ne&=trong; vung=nd.binary_closing(ne,iterations=4*co)&trong; L=a.sum(-1); toi=np.clip((m.sum()-L)/max(60,m.sum()),0,1)   # do dam cua net
        cost=1+60*np.clip(nd.gaussian_filter(toi,1.0)*1.6,0,1)**1.3; f=2 if W*H>2.2e6 else 1
        v=vung[::f,::f]; c=cost.reshape(H,W)[::f,::f] if f==1 else cv2.resize(cost,(v.shape[1],v.shape[0]),interpolation=cv2.INTER_AREA); n=np.full(v.shape,-1); ys,xs=np.nonzero(v); n[ys,xs]=np.arange(len(ys)); I=[];J=[];C=[]
        for dy,dx,w in((0,1,1),(1,0,1),(1,1,1.414),(1,-1,1.414)):
            y0=ys;x0=xs;y1=ys+dy;x1=xs+dx; ok=(y1<v.shape[0])&(x1>=0)&(x1<v.shape[1]); y0,x0,y1,x1=y0[ok],x0[ok],y1[ok],x1[ok]; ok=n[y1,x1]>=0; y0,x0,y1,x1=y0[ok],x0[ok],y1[ok],x1[ok]; I.append(n[y0,x0]);J.append(n[y1,x1]);C.append((c[y0,x0]+c[y1,x1])/2*w)
        if not I or not len(ys): continue
        G=coo_matrix((np.concatenate(C),(np.concatenate(I),np.concatenate(J))),shape=(len(ys),)*2).tocsr(); src=[];ten=[]
        for i,k in enumerate(keys):
            if idx[i]!=j: continue
            x,y=ds[k][0]/f,ds[k][1]/f; d=(ys-y)**2+(xs-x)**2; q=np.argsort(d)[:max(1,40//f)]; src+=list(q); ten+=[i]*len(q)
        dd,_,ss=dijkstra(G,directed=False,indices=src,min_only=True,return_predecessors=True); lab=np.full(len(ys),-1); mp=dict(zip(src,ten)); ok=np.isfinite(dd); lab[ok]=[mp[s] for s in ss[ok]]; A=np.full(v.shape,-1); A[ys,xs]=lab; D=np.full(v.shape,1e9); D[ys,xs]=dd
        if f==2: A=np.repeat(np.repeat(A,2,0),2,1)[:H,:W]; D=np.repeat(np.repeat(D,2,0),2,1)[:H,:W]; A=np.pad(A,((0,H-A.shape[0]),(0,W-A.shape[1])),constant_values=-1); D=np.pad(D,((0,H-D.shape[0]),(0,W-D.shape[1])),constant_values=1e9)
        tot=(A>=0)&(D<bd); ra[tot]=A[tot]; bd[tot]=D[tot]
    return ra,bd
def huong(g,x,y,r=70):
    """goc truc tuong quanh (x,y), do, trong [-45,45)"""
    q=g[max(0,int(y-r)):int(y+r),max(0,int(x-r)):int(x+r)].astype(float); gx=cv2.Sobel(q,cv2.CV_64F,1,0); gy=cv2.Sobel(q,cv2.CV_64F,0,1); w=np.hypot(gx,gy); t=np.degrees(np.arctan2(gy,gx))%90
    h,_=np.histogram(t,bins=90,range=(0,90),weights=w*(w>120)); h=nd.gaussian_filter1d(h,1.0,mode='wrap'); m=int(h.argmax()); v=np.arange(m-3,m+4); hh=h[v%90]; a=(v*hh).sum()/hh.sum()+.5; return a if a<45 else a-90
def vuong(m,x,y,goc,px):
    """nan mat na theo truc tuong: dong khe, bo rang cua, bo co hep; tra ve da giac vuong goc. px: so diem anh moi met"""
    H,W=m.shape; ys,xs=np.nonzero(m); r=int(max(np.hypot(xs-x,ys-y).max(),20)+30); R=cv2.getRotationMatrix2D((float(x),float(y)),goc,1); R[0,2]+=r-x; R[1,2]+=r-y
    q=cv2.warpAffine(m.astype('uint8')*255,R,(2*r,2*r),flags=cv2.INTER_LINEAR)>127; o=lambda a:np.ones((max(1,round(a*px)),)*2,'uint8'); q=q.astype('uint8')
    q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,o(1.1)); q=nd.binary_fill_holes(q).astype('uint8'); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,o(2.0)); n,l=cv2.connectedComponents(q)
    if n<2: return None
    c=max(range(1,n),key=lambda i:(l==i).sum()); q=(l==c).astype('uint8'); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,o(1.6)); q=nd.binary_fill_holes(q).astype('uint8'); c,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea); p=cv2.approxPolyDP(c,.32*px,True)[:,0,:].astype(float); p=canh(p); iR=cv2.invertAffineTransform(R); return (p@iR[:,:2].T+iR[:,2])
def canh(p):
    """ep canh gan ngang/doc ve dung ngang/doc"""
    n=len(p); p=p.copy()
    for _ in range(2):
        for i in range(n):
            a,b=p[i],p[(i+1)%n]; dx,dy=abs(a[0]-b[0]),abs(a[1]-b[1])
            if dy<.22*dx: v=(a[1]+b[1])/2; a[1]=b[1]=v
            elif dx<.22*dy: v=(a[0]+b[0])/2; a[0]=b[0]=v
    return p
def bien(im): return cv2.GaussianBlur((255-cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2GRAY).astype(np.float32)),(0,0),1.6)
def khop(E,p):
    """do trung vien da giac voi net tuong"""
    T=0;N=0
    for a,b in zip(p,np.roll(p,-1,0)):
        n=max(2,int(np.hypot(*(b-a))/3)); t=np.linspace(0,1,n)[:,None]; q=(a+(b-a)*t).round().astype(int); ok=(q[:,0]>=0)&(q[:,1]>=0)&(q[:,0]<E.shape[1])&(q[:,1]<E.shape[0]); q=q[ok]; T+=E[q[:,1],q[:,0]].sum(); N+=n
    return T/max(1,N)
def dt(p): p=np.array(p,float); x,y=p[:,0],p[:,1]; return abs(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1)))/2
MD={'orchard-grand':1.0,'orchard-collection':1.08,'the-harmonie':1.0}
SAC={'the-harmonie':('5','6','15','33','34')}      # ban ve to moi can mot mau, loi va hanh lang xam: tach theo do sac
BAT={'the-ten':{('7','A','6'):('7','A','7'),('7','B','7'):('7','B','8'),('8','A','6'):('8','A','7'),('8','B','7'):('8','B','8'),('9','A','4'):('9','A','5'),('9','B','7'):('9','B','8'),('10','A','3'):('8','A','7'),('10','A','4'):('8','A','7'),('10','B','4'):('8','B','8'),('10','B','5'):('8','B','8')}}
def lam(da,**kw):
    f=os.path.join(RA,da+'.json'); J=json.load(open(f)); U=[]; I={}
    for g in J['nhom']:
        im=Image.open(os.path.join(RA,'..',g['anh'].split('?')[0])).convert('RGB'); s=g['khung'][2]/g['rong']; px=1/s; ds={(t,n):(r['x']/100*g['rong'],r['y']/100*g['cao']) for t,c in g['can'].items() for n,r in c.items()}
        cf=f"/tmp/dgc-{da}-{g['id']}.npz"
        if os.path.exists(cf): z=np.load(cf); ra,bd=z['ra'],z['bd']
        else: ra,bd=tach(im,ds,g['vien'].values(),sac=g['id'] in SAC.get(da,())); np.savez_compressed(cf,ra=ra,bd=bd.astype(np.float32))
        gr=np.asarray(im.convert('L')); I[g['id']]=(im,bien(im),s,g)
        for i,(k,(x,y)) in enumerate(ds.items()):
            r=g['can'][k[0]][k[1]]; r.pop('p',None); S=float(r.get('s') or r.get('d') or r.get('dt') or 0)*(.87 if da=='the-harmonie' and g['id'] in('1','4') else 1); m=ra==i; goc=huong(gr,x,y); p=None
            if m.sum()>50:
                p=vuong(m,x,y,goc,px)
            U.append(dict(g=g['id'],k=k,r=r,S=S,x=x,y=y,goc=goc,p=p,ra=(ra,bd,i),kt=dt(p)*s*s/S if p is not None and S else 0,nua='DUP' in r['m'] or r['m'][:2] in('DL','DP','TM','G0') or bool(r.get('ghi')),cach='to'))
    R=[u['kt'] for u in U if u['kt'] and not u['nua']]; md=MD.get(da,np.median(R))
    def tot(u,e=.10):
        e=max(e,{'orchard-collection':.24,'the-harmonie':.17}.get(da,0))
        return u['p'] is not None and (abs(u['kt']/md-1)<e or (u['r']['m'].startswith('PH') and .85<u['kt']/md<1.45) or (u['nua'] and (.36 if da=='the-harmonie' else .42)<u['kt']/md<1.1))
    # lan 2: gioi han loang theo dien tich ghi
    for u in U:
        if tot(u) or not u['S']: continue
        im,E,s,g=I[u['g']]; ra,bd,i=u['ra']; v=np.sort(bd[ra==i]); n=int(u['S']*md*(.5 if u['nua'] else 1)/s/s*.93)
        if len(v)>n:
            p=vuong((ra==i)&(bd<=v[n]),u['x'],u['y'],u['goc'],1/s)
            if p is not None:
                kt=dt(p)*s*s/u['S']
                if abs(kt/md-1)<abs(u['kt']/md-1): u.update(p=p,kt=kt,cach='gh')
    # lan 3: muon hinh cua can cung mau, cung vi tri tang khac; roi can cung mau bat ky (xoay, lat), chon theo do trung net tuong
    chuan=[u for u in U if tot(u) and u['cach']=='to']; ch=lambda m:m.split('_PES')[0].replace('(M)','').rstrip("'\u2019").split('-')[0] if '_PES' not in m else m
    for u in U:
        if tot(u) and u['cach']=='to' and not(u['nua'] and u['kt']/md<.36): continue
        im,E,s,g=I[u['g']]; ks=g['khung']; best=None; X=ks[0]+u['x']*s; Y=ks[1]+u['y']*s
        dem=0
        for v in chuan:
            gv=I[v['g']][3]; sv=I[v['g']][2]; kv=gv['khung']; Xv=kv[0]+v['x']*sv; Yv=kv[1]+v['y']*sv; gan=np.hypot(X-Xv,Y-Yv)
            if v is u or not v['S']: continue
            if gan<2.2 and abs(v['S']/max(u['S'],1)-1)<.25: q=(v['p']*sv+[kv[0]-ks[0],kv[1]-ks[1]])/s; D=[(q,1.25)]
            elif v['r']['m']==u['r']['m'] or (abs(v['S']/max(u['S'],1)-1)<.02 and ch(v['r']['m'])==ch(u['r']['m'])):
                q=(v['p']-[v['x'],v['y']])*sv/s; D=[]
                for lx in(1,-1):
                    for gg in range(4):
                        a=np.radians(gg*90); b=np.radians(-v['goc']); d=np.radians(u['goc']); xoay=lambda P,t:P@np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]); z=xoay(q,b)*[lx,1]; D.append((xoay(z,a+d)+[u['x'],u['y']],1.0))
            else: continue
            if len(D)>1:
                dem+=1
                if dem>4: continue
            for z,w in D:
                for dx in range(-24,25,6):
                    for dy in range(-24,25,6):
                        e=khop(E,z+[dx,dy])*w
                        if best is None or e>best[0]: best=(e,z+[dx,dy],v)
        cu=khop(E,u['p']) if u['p'] is not None else 0
        if best and (not tot(u,.16) or best[0]>cu): u.update(p=best[1],kt=dt(best[1])*s*s/u['S'] if u['S'] else 1,cach='muon')
    tim={(u['g'],)+u['k']:u for u in U}
    for a,b in BAT.get(da,{}).items():
        u,v=tim[a],tim[b]; u.update(p=v['p']-[v['x'],v['y']]+[u['x'],u['y']],kt=v['kt'],cach='muon')
    from shapely.geometry import Polygon,MultiPolygon
    hang={'to':0,'gh':1,'muon':2}
    for gi in I:
        L=sorted((u for u in U if u['g']==gi and u['p'] is not None),key=lambda u:hang[u['cach']]); O=[]; e=.25/I[gi][2]
        for u in L:
            a=Polygon(u['p']).buffer(0); a=max(a.geoms,key=lambda z:z.area) if isinstance(a,MultiPolygon) else a; A0=a.area
            for b in O:
                if a.intersects(b) and a.intersection(b).area>.003*A0: a=a.difference(b.buffer(1,join_style=2)).buffer(-e,join_style=2).buffer(e,join_style=2); a=max(a.geoms,key=lambda z:z.area) if isinstance(a,MultiPolygon) else a
            if a.area>.6*A0: u['p']=np.array(a.simplify(1.5).exterior.coords)[:-1]; O.append(a)
            else: print('  CHONG',gi,u['k'],round(a.area/A0,2)); O.append(Polygon(u['p']).buffer(0))
    for gi,(im,E,s,g) in I.items():
        D=ImageDraw.Draw(im,'RGBA')
        for i,u in enumerate(x for x in U if x['g']==gi):
            if u['p'] is None: continue
            p=[[int(round(a)),int(round(b))] for a,b in u['p']]; u['r']['p']=p; q=[tuple(z) for z in p]; D.polygon(q,fill=[(255,0,0,70),(0,90,255,70),(0,170,0,70),(230,160,0,80),(170,0,200,70)][i%5]); D.line(q+q[:1],fill={'to':(0,0,0,255),'gh':(255,0,0,255),'muon':(0,0,255,255)}[u['cach']],width=3)
    from collections import Counter
    print(da,'can',len(U),'trung vi',round(float(md),3),dict(Counter(u['cach'] for u in U)),'thieu',[(u['g'],)+u['k'] for u in U if u['p'] is None],'lech>12%:',[(u['g'],''.join(u['k']),u['r']['m'],round(float(u['kt']/md),2)) for u in U if not tot(u,.12)],flush=True)
    json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':')); anh=[v[0] for v in I.values()]; W=max(i.width for i in anh); O=Image.new('RGB',(W,sum(i.height for i in anh)),'white'); y=0
    for i in anh: O.paste(i,(0,y)); y+=i.height
    O.save(f'/tmp/dg-{da}.jpg',quality=80)
def nest():
    """The Nest: da co da giac so hoa san o sa ban rieng, chi viec dua ve cung khung anh"""
    f=os.path.join(RA,'the-nest.json'); J=json.load(open(f)); M=json.load(open(os.path.join(RA,'../../midori-the-nest-sa-ban/mat-bang.json'))); anh=[]
    for g in J['nhom']:
        im=Image.open(os.path.join(RA,'..',g['anh'].split('?')[0])).convert('RGB'); D=ImageDraw.Draw(im,'RGBA')
        for t,c in g['can'].items():
            m=max((x for x in M[t.lower()]['mb'] if str(g['tang'][0]) in x['tang']),key=lambda x:len(x['can'])); P={q['so']:np.array(q['poly'],float) for q in m['can']}; k=sorted(set(P)&set(c)); A=[];B=[]
            from shapely.geometry import Polygon as PG
            for n in k: z=PG(P[n]).centroid; w=PG(c[n]['p']).centroid; A.append([z.x,z.y,1]); B.append([w.x,w.y])
            A=np.array(A);B=np.array(B); w=np.ones(len(k),bool)
            for _ in range(4): X=np.linalg.lstsq(A[w],B[w],rcond=None)[0]; e=np.hypot(*(A@X-B).T); w=e<max(3,np.median(e)*2.5)
            print('the-nest',g['id'],t,len(k),len(c),'lech trung vi',np.median(e).round(2),'px  dt',X[:2].round(4).tolist())
            for n in c: p=(np.c_[P[n],np.ones(len(P[n]))]@X).round().astype(int).tolist(); c[n]['p']=p; q=[tuple(z) for z in p]; D.polygon(q,fill=(255,90,0,50)); D.line(q+q[:1],fill=(0,0,0,255),width=3)
        anh.append(im)
    json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':')); O=Image.new('RGB',(max(i.width for i in anh),sum(i.height for i in anh)),'white'); y=0
    for i in anh: O.paste(i,(0,y)); y+=i.height
    O.save('/tmp/dg-the-nest.jpg',quality=80)
if __name__=='__main__':
    for d in sys.argv[1:]: nest() if d=='the-nest' else lam(d)
