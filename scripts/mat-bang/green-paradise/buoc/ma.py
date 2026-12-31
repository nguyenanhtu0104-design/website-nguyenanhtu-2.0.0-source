from c2 import *
import pickle,re,json,collections
from scipy.spatial import cKDTree
O=pickle.load(open('ma0.pkl','rb')); _2=pickle.load(open('ocr2.pkl','rb')); _o=[o for o in pickle.load(open('ocr.pkl','rb')) if o['lh']=='LK']; _t=cKDTree([np.array(o['q']).mean(0) for o in _o])
for i,o in enumerate(O):
    if o['lh']=='LK':
        d,j=_t.query(np.array(o['q']).mean(0)); oc=_o[j]['ocr'] if d<6 else (0,'',0,'')
        x=_2.get(i,(None,0,''))[0]; o['ocr']=(0,(x[0]+x[1]+'-'+x[2]) if x else oc[1],o['tay'][1] if 'tay' in o else oc[2],oc[3])
        if x: o['ocr2']=1; mp=.2595; L=[]
for o in O:
    q=np.float32(o['q']); 
    if o['lh']!='LK':
        a,b=sorted([np.hypot(*(q[1]-q[0]))*mp,np.hypot(*(q[2]-q[1]))*mp]); 
        if a<(5.5 if o['lh']=='SL' else 9): continue
    o['q']=q; o['c']=q.mean(0); L.append(o)
C=np.array([l['c'] for l in L]); X=pK(C); print(len(L),collections.Counter(l['lh'] for l in L))
H=[h for h in json.load(open('/tmp/gp/hop_cu.json'))]; HX=np.array([[h[0],540-h[1]] for h in H])
def sach(s,dt):
    m=re.match(r'^.*?(SX|X|VT|T[DĐ01]|TL)(\d{0,2}A?)-(\d{1,4})$',s); 
    if not m: return None
    p,k,n=m.groups(); p={'X':'SX','TD':'TĐ','T0':'TĐ','T1':'TĐ'}.get(p,p)
    if p=='TĐ' and k not in('1','1A','3'): return None
    if p=='SX' and (k in('','0') or int(k.rstrip('A') or 0)>32): return None
    if k=='A': return None
    if p=='VT' and k and (not 38<=int(k.rstrip('A'))<=65): return None
    if len(n)>3 and p not in('TL','TĐ'): return None
    if int(n)==0: return None
    return p+k,int(n)
for l in L: l['doc']=sach(l['ocr'][1],l['dt'])
print('doc',sum(l['doc'] is not None for l in L))
# lech cuc bo giua bo cu va bo moi
for h in H:
    if h[8]: h[8]=h[8].replace('TĐ47','VT47').replace('VT141','VT41')
cu={}; [cu.setdefault(h[8],i) for i,h in enumerate(H) if h[8]]
P=[];D=[]
for i,l in enumerate(L):
    if l['doc']:
        k=f"{l['doc'][0]}-{l['doc'][1]:02d}"
        if k in cu: d=HX[cu[k]]-X[i]; P.append(X[i]);D.append(d)
P,D=np.array(P),np.array(D); T=cKDTree(P); md=np.array([np.median(D[T.query(p,9)[1]],0) for p in P]); ok=np.hypot(*(D-md).T)<3.5; print('khop ma',len(P),ok.sum(),np.median(D[ok],0),np.percentile(np.hypot(*D[ok].T),[5,50,95]))
P,D=P[ok],D[ok]; T=cKDTree(P); d,j=T.query(X,7); w=1/(d+5)[...,None]; dd=(D[j]*w).sum(1)/w.sum(1)
TH=cKDTree(HX); e,jj=TH.query(X+dd,1); print('du',np.percentile(e,[25,50,75,90,95]),(e<2.2).sum())
for i,l in enumerate(L):
    l['X']=X[i]; l['e']=e[i]; h=H[jj[i]]; l['cu']=h; m=re.match(r'(.+?)-(\d+)',h[8] or ''); l['macu']=(m.group(1),int(m.group(2))) if m and e[i]<(2.2 if l['lh']=='LK' else 5) and h[7]>0 or (m and e[i]<1.6) else None
# chuoi ke nhau
TT=cKDTree(C); nb=collections.defaultdict(list)
for i,l in enumerate(L):
    q=l['q']; 
    for j in TT.query_ball_point(C[i],100 if l['lh']!='LK' else 60):
        if j==i or (L[j]['lh']=='LK')!=(l['lh']=='LK'): continue
        r=L[j]['q']; E=lambda q:[(q[a],q[(a+1)%4]) for a in range(4)]
        # canh dai chung
        b=9e9
        for a1,a2 in E(q):
            if np.hypot(*(a1-a2))*mp<11: continue
            for b1,b2 in E(r):
                if np.hypot(*(b1-b2))*mp<11: continue
                b=min(b,max(min(np.hypot(*(a1-b1)),np.hypot(*(a1-b2))),min(np.hypot(*(a2-b1)),np.hypot(*(a2-b2)))))
        if b*mp<(2.2 if l['lh']=='LK' else 5): nb[i].append((b,j))
for i in nb: nb[i]=[j for b,j in sorted(nb[i])[:2]]
G={i:[j for j in nb.get(i,[]) if i in nb.get(j,[])] for i in range(len(L))}
seen=set(); ch=[]
for i in sorted(G,key=lambda i:len(G[i])):
    if i in seen: continue
    c=[i];seen.add(i)
    while True:
        k=[j for j in G[c[-1]] if j not in seen]
        if not k: break
        c.append(k[0]);seen.add(k[0])
    ch.append(c)
print('chuoi',len(ch),sorted(map(len,ch))[-20:])
def bo(i): return [(v,w) for v,w in((L[i]['doc'],1.),(L[i]['macu'],.7)) if v]
for c in ch:
    n=len(c); con=set(range(n))
    while con:
        best=(0,)
        for k in con:
            for v,_ in bo(c[k]):
                for s in(2,-2,1,-1):
                    sc=0; hs=[]
                    # mo rong lien tuc, cho phep trat 3 lo
                    for dr in(1,-1):
                        miss=0;t=k if dr==1 else k-1; buf=[]
                        while 0<=t<n and t in con:
                            u=(v[0],v[1]+s*(t-k)); 
                            if u[1]<=0: break
                            b=bo(c[t]); g=sum(w for x,w in b if x==u); bad=bool(b) and g==0
                            buf.append(t)
                            if g: sc+=g; hs+=buf; buf=[]; miss=0
                            elif bad: miss+=1; sc-=.35
                            if miss>3: break
                            t+=dr
                    if sc>best[0]: best=(sc,k,v,s,hs)
        if best[0]<=0: break
        sc,k,v,s,hs=best
        # o trong o dau/cuoi khong doc duoc: keo them neu khong ai nhan
        for t in hs: L[c[t]]['ma']=(v[0],v[1]+s*(t-k)); L[c[t]]['tin']=sc/len(hs); L[c[t]]['sc']=sc; L[c[t]]['buoc']=s
        con-=set(hs)
    for dr in(range(1,n),range(n-2,-1,-1)):
        for t in dr:
            p=t-1 if dr.step==1 else t+1
            a=L[c[t]];b=L[c[p]]
            if 'ma' not in a and 'ma' in b:
                u=(b['ma'][0],b['ma'][1]+b['buoc']*(1 if dr.step==1 else -1))
                if u[1]>0 : a['ma']=u;a['buoc']=b['buoc'];a['sc']=0;a['tin']=0
# trung ma: giu diem cao
D_=collections.defaultdict(list)
for i,l in enumerate(L):
    if 'ma' in l: D_[l['ma']].append(i)
tr=0
for k,v in D_.items():
    if len(v)>1:
        v.sort(key=lambda i:-(2*(L[i]['doc']==k)+(L[i]['macu']==k)+.1*L[i]['sc']))
        for i in v[1:]: del L[i]['ma']; tr+=1
print('trung',tr); g=lambda f:sum(map(f,L))
print('co ma',g(lambda l:'ma' in l),'doc dung chuoi',g(lambda l:'ma' in l and l['doc']==l['ma']),'cu dung',g(lambda l:'ma' in l and l['macu']==l['ma']),'ca hai',g(lambda l:'ma' in l and l['macu']==l['ma']==l['doc']),'doc khac',g(lambda l:l['doc'] is not None and l.get('ma')!=l['doc']),'cu khac',g(lambda l:l['macu'] is not None and l.get('ma')!=l['macu']))
pickle.dump(L,open('ma.pkl','wb'))
s=collections.defaultdict(list)
for l in L:
    if 'ma' in l: s[l['ma'][0]].append(l['ma'][1])
print({k:(len(v),max(v)) for k,v in sorted(s.items())})
