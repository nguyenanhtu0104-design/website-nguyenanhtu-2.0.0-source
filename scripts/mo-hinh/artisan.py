"""Artisan Park (Gamuda Land): 349 can theo mat bang tong the cua chu dau tu.
Ma mau: SH = shophouse 4 tang; TH = townhouse 3 tang, truoc nha co san dau xe va mai don. So sau ma la kieu mai:
1 mai nhon hai doc (khung nau), 2 mai ngang co tuong chan trang, 3 mai nghieng xam doc ve phia duong. Cao do, be sau theo hai mat cat; hinh khoi theo phoi canh va sa ban that.
292 lo cu lay tu artisan.json; cum K5 (57 can TH) dat theo mat bang tong the, khop anh ve tinh. Cach dung: python3 artisan.py tep.bin"""
from nha import *
import sys,os,json
HERE=os.path.dirname(os.path.abspath(__file__))
MA={'G1a':'123123123123121','G1b':'123123123121','G1c':'123121','G1d':'121321','G1e':'121321','G1f':'121321','G1g':'121321','G9a1':'1321321321','G9a2':'1321321321','G9b':'1321321321321',
'G9c1':'1231231231','G9c2':'1231231231','G9d':'1231231231231','G9e1':'1231231231','G9e2':'1231231231','G9f':'1231231231231','G1h1':'1321321321','G1h2':'1321321321','G1i':'1321321321321','G1j1':'1321321321','G1j2':'1321321321','G1k':'1321321321321',
'G1l':'132132132132131','G1m':'132132132132131','G1n':'1321321321321','G9g':'121321321321321','G1o':'121321321321','K5a':'121321321321321','K5b':'13123123123121','K5c':'13123123123121','K5d':'13123123123121'}
# huong bai xe cua nha TH (vec to dong, nam): hai day doi lung qua cong vien cong dong, bai xe quay ra duong ngoai
HUONG={**{k:(-1,.2) for k in('G1a','G1b','K5a')},**{k:(-.2,-1) for k in('G1d','G1f','G9c1','G9c2','G9d','K5c')},**{k:(.2,1) for k in('G1e','G1g','G9e1','G9e2','G9f','K5b','K5d')}}
K5=[('K5a',293,(319.67,-140.63),77.8,19.63,-78.43),('K5b',308,(383.97,-122.69),76.4,17.48,11.57),('K5c',322,(378.41,-148.2),76.4,17.48,11.57),('K5d',336,(373.02,-183.95),76.4,17.48,11.57)]
def lo_nha():
    A=json.load(open(os.path.join(HERE,'../../assets/tools/nam-mekong/artisan.json'))); L=[]
    for d in A['day']:
        for i,l in enumerate(x for x in A['lo'] if x['lo']==d['ten']):
            k=int(MA[d['ten']][i]); q=(l.get('q') or {}).get('maMB'); q and int(q.upper().split('H')[1][0].replace('L','1'))!=k and print('  ma trong quy lech mat bang:',l['ma'],q,'mat bang: mau',k); L.append(dict(day=d['ten'],i=i,n=len(MA[d['ten']]),so=l['so'],kd=k,sh=l['loai']=='SH',tam=l['tam'],w=l['rong'],d=l['sau'],g=l['xoay']))
    for t,s0,(cx,cy),dai,sau,g in K5:
        n=len(MA[t]); r=dai/n; c,s=math.cos(rad(g)),math.sin(rad(g)); sg=1
        for i in range(n): u=(i-(n-1)/2)*r*sg; L.append(dict(day=t,i=i,n=n,so=s0+i,kd=int(MA[t][i]),sh=False,tam=[cx+u*c,cy-u*s],w=r,d=sau,g=g))
    return A,L
def dung():
    A,L=lo_nha(); tam=(185,W(-70)); M=MoHinh(tam); caycoi(M); vl=M.vl; rng=np.random.default_rng(3)
    TR=vl('trang','#ece8e0'); KEM=vl('kem','#d8d3ca'); NAU=vl('nau','#8a5a42'); VIEN=vl('vienGo','#b98d63'); NGOI=vl('ngoi','#8c6656'); LAMX=vl('lamXam','#a7a8a6'); TOI=vl('xamToi','#5a5653'); BT=vl('beTong','#b9b4ab'); TON=vl('ton','#8a8f94'); KINH=vl('kinh','#4c5a60',8); DEN=vl('den','#2c2c2d'); HANG=vl('hang','#56733a',6); SHOP=vl('shop','#ffffff',5); SAN=vl('sanMai','#b4afa6'); GO=vl('go','#a9794f',7); CO=vl('co','#6b8a45',6); DA=vl('da','#c4beb3',4); DAX=vl('daXe','#8f9192',4); GACH=vl('gach','#a5684e',4); BIEN=[vl('bien0','#24493c'),vl('bien1','#7d2b2a'),vl('bien2','#33343a')]
    def mau(ten,sh,kd,m,goc=0):
        """goc: 0 can giua; +-1 can dau hoi, mat ben phia x duong / am"""
        L=M.p(ten); X=lambda a,b:tuple(sorted((a*m,b*m)))
        def B(a,b,t0,t1,z0,z1,mat,doi=True): a,b=X(a,b) if doi else (a,b); L.hop((a+b)/2,(t0+t1)/2-.5,z0,b-a,t1-t0,z1-z0,mat,day=True)
        def Q(a,b,t,z0,z1,mat,sau=False,uv=None):
            a,b=X(a,b); y=t-.5; P=[(a,y,z0),(b,y,z0),(b,y,z1),(a,y,z1)]
            if sau: P=[P[1],P[0],P[3],P[2]]
            L.tu(*P,mat,1,uv)
        if sh: zt,Z=4.6,(4.6,7.9,11.2); zm=14.6; za,zr,zb=15.6,17.4,16.4; f0,f1,b0,b1=0,.085,.915,1; p1,p2=.30,.65; tt=.44
        else: zt,Z=3.7,(3.7,7.05); zm=10.4; za,zr,zb=11.2,12.95,12.1; f0,f1,b0,b1=.148,.205,.934,.99; p1,p2=.505,.63; tt=.32
        KH={1:NAU,2:LAMX if sh else TOI,3:TR if sh else BT}[kd]; zk=(Z[1] if sh and kd<3 else Z[0])-.25; zs=za if kd==1 else zm+.35
        # than nha: tang trung gian, tang tren cung lui lam san thuong phia truoc
        B(-.5,.5,f1,b0,zt if not sh else 0,Z[-1],TR); B(-.5,.5,tt,b0,Z[-1],zm,TR)
        if sh:
            for t,s in((f1-.001,0),(b0+.001,1)):
                u0,v0,u1,v1=shop((kd*3+s*2+goc)%16); Q(-.44,.44,t,.1,3.3,SHOP,s,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]); B(-.47,.47,*((t-.012,t) if not s else (t,t+.012)),3.4,4.25,BIEN[(kd+s)%3])
        else:
            B(-.5,.5,.30,.913,0,3.7,KEM); Q(-.44,.12,.299,.1,2.9,KINH); Q(.2,.42,.299,.1,2.6,GO); Q(-.4,.2,.9135,.1,2.8,KINH,1); Q(.27,.43,.9135,.1,2.4,GO,1)
            # san dau xe, mai don be tong co cay ru, hang rao cay
            B(-.5,.5,.0,.30,.02,.09,DAX); B(-.5,.5,.245,.30,.09,.2,TR); B(-.5,.5,.03,.155,3.3,3.62,TR); B(-.5,.5,.024,.032,3.22,3.74,HANG); B(-.5,-.47,0,.30,0,1.7,TR); B(-.47,-.2,.004,.03,.05,1.35,HANG); B(-.2,.47,.004,.008,.12,1.4,DEN)
            for x in(-.485,.485): B(x-.015,x+.015,.035,.05,0,3.3,TR)
            B(-.5,.5,.913,1,.02,.1,DA); B(-.5,.28,.985,1,.05,1.25,HANG)
        # san ban cong, lan can, bon cay, cua hai mat
        for i,z in enumerate(Z):
            for s,(p,q) in enumerate(((f0,f1),(b0,b1))):
                B(-.5,.5,p,q,z-.26,z+.04,TR); e=p+.004 if not s else q-.004; B(-.46,.46,e-.002,e+.002,z+.04,z+1.05,DEN if (i+kd)%2 else LAMX if sh else DEN)
                if (i+kd+s)%2 or i==len(Z)-1: B(-.44,.44 if i==len(Z)-1 else .1,e-.009,e+.009,z+.72,z+1.18,HANG)
                t=tt-.001 if not s and i==len(Z)-1 else f1-.001 if not s else b0+.001; Q(-.42,.16,t,z+.1,z+2.7,KINH,s); Q(.24,.42,t,z+.1,z+2.5,GO if kd==1 else KINH,s)
        if sh:                           # bang ten ngang tang tren cung
            for p in((f0-.004,f0+.004),(b1-.004,b1+.004)): B(-.46,.46,*p,Z[2]-.35,Z[2]+.42,TR)
        # khung bao hai mat tien
        tk=.035 if sh else .03
        for p,q in((f0-.006,f1 if kd!=1 else f1+.03),(b0 if kd!=1 else b0-.03,b1+.006)):
            for x in(-.5,.5-tk): B(x,x+tk,p,q,zk,zs,KH,False)
            B(-.5,.5,p,q,zk,zk+.3,KH if kd!=1 else NAU,False)
            if kd==3 or (kd==2 and sh): B(-.5,.5,p,q,zm-.05,zm+.35,KH,False)
        # mai giua: be tong thap hon, tuong chan trang
        B(-.5,.5,p1-.01,p2+.01,zm-.1,zm+.05,SAN); [B(x,x+.03,p1,p2,zm,zm+.75,TR,False) for x in(-.5,.47)]
        khoi=((f0-.006,p1,0),(p2,b1+.006,1)) if not(goc and kd==1) else ((f0-.006,b1+.006,2),)
        for a,b,s in khoi:
            if kd==1:
                for x in(-.5,.47): B(x,x+.03,a+.01,b-.01,zm-.1,za+.02,NAU,False)
                B(-.5,.5,max(a,f1 if s!=1 else a),min(b,b0 if s!=0 else b),zm-.12,zm,TR)
                ya,yb=a-.5,b-.5; e=.525
                L.luoi([[(-e,ya,za),(-e,yb,za)],[(0,ya,zr),(0,yb,zr)],[(e,ya,za),(e,yb,za)]],NGOI); L.luoi([[(-e,ya,za-.22),(-e,yb,za-.22)],[(0,ya,zr-.24),(0,yb,zr-.24)],[(e,ya,za-.22),(e,yb,za-.22)]],VIEN,.75)
                for x in(-e,e): L.luoi([[(x,ya,za-.22),(x,yb,za-.22)],[(x,ya,za),(x,yb,za)]],VIEN)
                for y,sg in((ya,1),(yb,-1)):
                    for x in(-e,e): P=[(x,y,za-.3),(0,y,zr-.32),(0,y,zr+.02),(x,y,za+.02)]; L.tu(*(P if (x<0)==(sg>0) else P[::-1]),VIEN)
                    y2=y+sg*.022; P=[(-.5,y2,za-.1),(.5,y2,za-.1),(0,y2,zr-.15)]; o=L.dinh(P,(LAMX if sh else TOI) if (s==0 and sg>0) or (s==1 and sg<0) or s==2 else TR); L.i+=[o,o+1,o+2] if sg>0 else [o+1,o,o+2]
                for x in(.26,): zq=zr-(zr-za)*x/e+.03; w=.05; dz=(zr-za)/e*w; L.tu(*[(m*(x+u*w),ya+(yb-ya)*v,zq-u*dz) for u,v in((-1,.14),(1,.14),(1,.86),(-1,.86))][::m],DEN)
            elif kd==2:
                c0,c1=(a+.11,b) if s==0 else (a,b-.11); B(-.5,.5,a,b,zm-.1,zm+.3,TR); B(-.5,.5,*((a,a+.012) if s==0 else (b-.012,b)),zm+.3,zm+.5,TR)
                B(-.47,.47,c0+.01,c1-.01,zm+.3,zb-.75,SAN)
                for x in(-.5,.465): B(x,x+.035,c0,c1,zm+.3,zb,TR,False)
                for t in(c0,c1-.012): B(-.5,.5,t,t+.012,zm+.3,zb,TR)
            else:
                lo_,hi=(a,b) if s==0 else (b,a); zl,zh=zm+.38,zr-.45; Y=lambda t:t-.5; P=[(-.47,Y(lo_),zl),(.47,Y(lo_),zl),(.47,Y(hi),zh),(-.47,Y(hi),zh)]; L.tu(*(P if s==0 else P[::-1]),TON)
                for x in(-.5,.47):
                    for xx in(x,x+.03): R=[(xx,Y(lo_),zm-.1),(xx,Y(hi),zm-.1),(xx,Y(hi),zh+.18),(xx,Y(lo_),zl+.18)]; L.tu(*(R if (xx>x)==(s==0) else R[::-1]),TR)
                    R=[(x,Y(lo_),zl+.18),(x+.03,Y(lo_),zl+.18),(x+.03,Y(hi),zh+.18),(x,Y(hi),zh+.18)]; L.tu(*(R if s==0 else R[::-1]),TR)
                R=[(-.5,Y(hi),zm-.1),(.5,Y(hi),zm-.1),(.5,Y(hi),zh+.18),(-.5,Y(hi),zh+.18)]; L.tu(*(R[::-1] if s==0 else R),TR)
                k=.12; q=lambda t:(Y(lo_+(hi-lo_)*t),zl+(zh-zl)*t+.03); (y0,z0),(y1,z1)=q(k),q(k+.13); R=[(-.36,y0,z0),(.36,y0,z0),(.36,y1,z1),(-.36,y1,z1)]; L.tu(*(R if s==0 else R[::-1]),DEN)
        if goc:                          # mat ben: tuong op go nau, khoi trang nho ra, cua so
            g=goc; S=lambda a,b,t0,t1,z0,z1,mat:B(*sorted((g*a,g*b)),t0,t1,z0,z1,mat,False)
            S(.5,.508,f1,b0,zk,zs,NAU); S(.508,.60,.40,.70,zt-.2,zm-.6,TR); S(.60,.604,.47,.63,zt+.3,zt+2.7,KINH); S(.60,.604,.47,.63,Z[-1]+.2,Z[-1]+2.5,KINH)
            for t in(.27,.79):
                for z in Z: S(.508,.512,t,t+.06,z+.5,z+2.6,KINH)
            if sh:
                u0,v0,u1,v1=shop(5)
                for t in(.12,.32,.52,.72): x=g*.503; R=[(x,t-.5,.1),(x,t-.33,.1),(x,t-.33,3.3),(x,t-.5,3.3)]; uv=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]; L.tu(*(R if g>0 else [R[1],R[0],R[3],R[2]]),SHOP,1,uv)
                S(.5,.58,.09,.91,3.45,3.75,TR)
            else: S(.5,.53,0,1,0,1.25,HANG)
    for sh in(0,1):
        for kd in(1,2,3):
            for m in(1,-1): mau(f'{"ST"[1-sh]}{kd}{"m" if m<0 else ""}',sh,kd,m)
        for g in(1,-1): mau(f'{"ST"[1-sh]}G{"p" if g>0 else "t"}',sh,1,1,g)
    N={}; xe=0
    for l in L:
        x,y=l['tam']; g=rad(l['g']); ds=[q for q in L if q['day']==l['day']]
        if not l['sh']:
            hx,hy=HUONG[l['day']]; fx,fy=math.sin(g),math.cos(g)      # mat truoc local -y: (sin g,-cos g) he len = (sin g, cos g) he y xuong
            if fx*hx+fy*hy<0: g+=math.pi
        ex,ey=math.cos(g),-math.sin(g); T='S' if l['sh'] else 'T'
        if l['i'] in(0,l['n']-1): o=ds[1 if l['i']==0 else -2]['tam']; ten=T+'G'+('t' if (o[0]-x)*ex+(o[1]-y)*ey>0 else 'p')
        else: ten=f"{T}{l['kd']}{'m' if l['i']%2 else ''}"
        M.dat(ten,x,W(y),.05,g,(l['w']*.995,l['d'],1)); N.setdefault(l['day'],[]).append(nha(x,y,l['w'],l['d'],l['g']))
        if not l['sh'] and l['so']%5 not in(1,3):
            f=l['d']*(.5-.15); u=l['w']*.17*(1 if not l['i']%2 else -1); px,py=x+math.sin(g)*f+ex*u,y+math.cos(g)*f+ey*u; M.dat('xe',px,W(py),.14,g+math.pi/2,1,int(rng.integers(1,9))); xe+=1
    U={k:ops.unary_union([p.buffer(.05) for p in v]) for k,v in N.items()}; ALL=ops.unary_union(list(U.values())); S=M.p('nen')
    giua=lambda *k:ops.unary_union([U[i] for i in k]).convex_hull.buffer(-.1).difference(ALL.buffer(.05))
    via=ALL.buffer(2.6,join_style=2); S.phang(via.difference(ALL.buffer(-.3)),.05,DA)
    cv=[giua('G1d','G1e'),giua('G1f','G1g'),giua('G9c1','G9e1'),giua('G9c2','G9e2'),giua('G9d','G9f'),giua('K5b','K5c')]; pho=[giua('G1h1','G1j1'),giua('G1h2','G1j2'),giua('G1i','G1k')]
    for c in cv:                          # cong vien cong dong giua hai lung nha TH
        c=max(getattr(c,'geoms',[c]),key=lambda q:q.area); S.phang(c,.07,CO); r=c.minimum_rotated_rectangle; e=max(canh(r),key=lambda q:q[2]); m=r.centroid; l=LineString([(m.x-math.cos(e[3])*e[2]*.5,m.y-math.sin(e[3])*e[2]*.5),(m.x+math.cos(e[3])*e[2]*.5,m.y+math.sin(e[3])*e[2]*.5)]); S.phang(l.buffer(.9),.1,GACH); rai_cay(M,c.buffer(-1),int(c.area/26),rng,(3.5,6),.07,tranh=l.buffer(1.2)); rai_cay(M,c.buffer(-.5),int(c.area/10),rng,(.6,1.2),.07,tranh=l.buffer(1),ten=('buiCay',))
        for t in np.arange(.08,.95,.12): p=l.interpolate(t,normalized=True); M.dat('nguoi',p.x,p.y,.1,t*20,1,int(rng.integers(1,9)))
    for c in pho:                         # pho di bo Alfresco
        c=max(getattr(c,'geoms',[c]),key=lambda q:q.area); S.phang(c,.08,GACH); r=c.minimum_rotated_rectangle; e=max(canh(r),key=lambda q:q[2]); m=r.centroid; l=LineString([(m.x-math.cos(e[3])*e[2]*.47,m.y-math.sin(e[3])*e[2]*.47),(m.x+math.cos(e[3])*e[2]*.47,m.y+math.sin(e[3])*e[2]*.47)]); hang_cay(M,l,8,rng,(4.5,6.5),.1)
        for t in np.arange(4,l.length,8): p=l.interpolate(t); M.dat('du',p.x,p.y,.1,t,1,1 if int(t)%3 else 128); M.dat('nguoi',p.x+1.5,p.y+.8,.1,t,1,int(rng.integers(1,9)))
    for k,u in U.items():
        c=u.buffer(4.2,join_style=2).exterior; hang_cay(M,c,9.5,rng,(3.8,6),.05,tranh=ops.unary_union([ALL.buffer(2.4),*cv,*pho]))
    print('lo',len(L),'xe',xe,{k:sum(l['kd']==k for l in L) for k in(1,2,3)}); return M
if __name__=='__main__': dung().xuat(sys.argv[1])
