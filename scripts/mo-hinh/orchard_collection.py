"""Orchard Collection (Sycamore): 8 khoi A1 A2 B1 B2 C1 C2 C3 D, 108 can moi tang dien hinh doc tu so do vi tri can (Unit Plan),
cua va ban cong theo tung mau can, soi guong dung theo ban ve; canh quan theo tong mat bang tien ich, cong vien theo ban do 50 tien ich.
Vi tri: khop mep duong noi khu tren anh ve tinh. Du lieu: orchard-collection.json. Cach dung: python3 orchard_collection.py tep.bin"""
from banve import *
import sys,os,json
H=3.3; Z1=4.2; ZT=Z1+9*H; Z=lambda f:Z1+(f-2)*H          # tang 2..10
# mau can: khoang (tu, den, loai) theo be rong; c = cua, b = ban cong (sau lui)
MAU={'2A':[(.03,.35,'c'),(.38,.63,'c'),(.65,.985,'b',1.7)],'2B':[(.03,.18,'c'),(.22,.61,'b',1.5),(.66,.96,'c')],'2C':[(.03,.26,'c'),(.30,.985,'b',1.6)],'2D':[(.03,.35,'c'),(.38,.63,'c'),(.65,.985,'b',1.2)],
'2E1':[(.015,.61,'b',1.5),(.66,.96,'c')],'2E2':[(.015,.61,'b',2.0),(.66,.96,'c')],'3A1':[(.03,.27,'c'),(.29,.49,'c'),(.51,.985,'b',1.7)],'3A2':[(.03,.27,'c'),(.29,.49,'c'),(.51,.985,'b',1.7)],
'3B':[(.03,.26,'c'),(.29,.45,'c'),(.47,.985,'b',1.7)],'3BP':[(.03,.26,'c'),(.29,.45,'c'),(.47,.985,'b',1.7)],'3C':[(.015,.39,'b',1.9),(.42,.56,'c'),(.59,.77,'c'),(.80,.97,'c')],'3CP':[(.015,.39,'b',1.9),(.42,.56,'c'),(.59,.77,'c'),(.80,.97,'c')],
'3D':[(.02,.15,'c'),(.28,.43,'c'),(.46,.61,'c'),(.63,.985,'b',1.7)],'4A':[(.03,.2,'c'),(.23,.39,'c'),(.42,.56,'c'),(.58,.985,'b',1.7)]}
def dung():
    J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'orchard-collection.json'))); TAM=(-990,W(2200)); M=MoHinh(TAM); caycoi(M); vl=M.vl; S=M.p('than'); rng=np.random.default_rng(21); U=ops.unary_union
    NAU=vl('nau','#5e4e47'); NAUD=vl('nauDam','#483d38'); BE=vl('be','#cdbda9'); TR=vl('trangAm','#d9d2c7'); KINH=vl('kinh','#4a565c',8); KHUNG=vl('khung','#3b3634'); LAN=vl('lanCan','#6f7b7b',1); SAN=vl('san','#6e5a4d'); DONG=vl('dong','#a9764f'); GO=vl('goLam','#8a6046'); AM=vl('tranAm','#e2bd8c'); MAI=vl('mai','#8d857a'); SHOP=vl('shop','#ffffff',5); HANG=vl('hang','#4a6a30',6); CO=vl('co','#6b8c42',6); NUOC=vl('nuoc','#2c9a8d',3); NUOC2=vl('nuocXanh','#3aa3bd',3); DA=vl('da','#c3b8a8',4); DAN=vl('daNau','#94806d',4); DAT=vl('daToi','#4c4a49',4); NHUA=vl('nhua','#66635f'); TUONG=vl('tuongRao','#c8b8a2'); CAT=vl('cat','#dcc79a',4); CAM=vl('cam','#d9703a'); HOA=vl('hoa','#a24f8b',6); COR=vl('coRung','#5c7a3c',6); VACH=vl('vach','#efece4')
    mo_cua(M,'cs',.6,2.75,KINH,KHUNG); mo_cua(M,'csNho',1.0,2.55,KINH,KHUNG,False); mo_ban(M,'ban',H,KINH,NAUD,SAN,LAN,DONG)
    L=M.p('banCay'); [L.hop(x,-.8,.05,.14,.24,.75,HANG) for x in(-.36,.3)]
    def hop(x,y,z,w_,h_,t,mat,rot=0,day=True):      # hop don vi lap lai theo vat lieu: nhe hon luoi rieng
        ten=f'hop{mat}'
        if ten not in M.phan: M.p(ten).hop(0,0,0,1,1,1,mat,day=True)
        M.dat(ten,x,y,z,rot,(w_,h_,t))
    w=lambda P:[(x,W(y)) for x,y in P]; pg=lambda P:orient(Polygon(w(P)).buffer(0)); em=lambda P,r=1:P.buffer(-r).buffer(2*r,quad_segs=5).buffer(-r)
    K={}
    for k,t,l,c,g,P in J['can']:
        n=np.array([math.cos(rad(g)),math.sin(rad(g))]); tx=np.array([-n[1],n[0]]); P=np.array(P); G=Polygon(P); x0,y0,x1,y1=G.bounds; f=lambda u,v,c=np.array(c),tx=tx,n=n:(lambda p:(p[0],W(p[1])))(c+tx*u+n*v)
        def dinh(u,G=G,xm=(x0+x1)/2,o=3):       # mep ngoai (o=3) hoac mep trong (o=1) cua can tai hoanh do u
            for t in(0,.04,.1,.2): 
                q=LineString([(u+(xm-u)*t,-20),(u+(xm-u)*t,20)]).intersection(G)
                if not q.is_empty: return q.bounds[o]
        phai=dinh(x1-.3)>dinh(x0+.3)+.15; bang=abs(dinh(x1-.3)-dinh(x0+.3))<=.15
        thuong=(not phai) if l in('3C','3CP') else phai if not bang else dinh(x1-.3,o=1)>dinh(x0+.3,o=1)      # soi guong hay khong
        an=math.atan2(n[0],n[1]); ds=[]          # phap tuyen (nx,-ny): sin a = nx, -cos a = -ny
        for m in MAU[l]:
            a,b=(m[0],m[1]) if thuong else (1-m[1],1-m[0]); a,b=x0+a*(x1-x0),x0+b*(x1-x0); v=min(dinh(a+(b-a)*q) for q in(.12,.5,.88)); ds.append((a,b,v,m[2],m[3] if len(m)>3 else 0))
        K.setdefault(k,[]).append(dict(t=t,l=l,P=orient(Polygon([f(*p) for p in P])),f=f,an=math.atan2(n[0],n[1]),ds=ds,x=(x0,x1),y=(y0,y1),dinh=dinh,n=n))
    tat=[]; nen=[]
    for k,cs in K.items():
        D=U([c['P'].buffer(.12,join_style=2) for c in cs]); truoc=U([Polygon([c['f'](u,v) for u,v in((c['x'][0]-.1,c['dinh'](sum(c['x'])/2)),(c['x'][1]+.1,c['dinh'](sum(c['x'])/2)),(c['x'][1]+.1,c['y'][1]+4),(c['x'][0]-.1,c['y'][1]+4))]) for c in cs])
        lap=D.buffer(3.1,join_style=2).buffer(-3.1,join_style=2).difference(truoc).difference(D); lap=U([q for q in getattr(lap,'geoms',[lap]) if q.area>1.2]); hanh=lap.buffer(.15,join_style=2); E=D.union(hanh).buffer(.05,join_style=2)
        E=U([Polygon(q.exterior) for q in getattr(E,'geoms',[E]) if q.area>40]).simplify(.08); tat.append(E)
        ho_=[Polygon([c['f'](a,v+.8),c['f'](b,v+.8),c['f'](b,v-s),c['f'](a,v-s)]) for c in cs for a,b,v,lo,s in c['ds'] if lo=='b']; T=E.difference(U(ho_)); T=U([q for q in getattr(T,'geoms',[T]) if q.area>15])
        may=U([c['P'].buffer(.3,join_style=2) for c in cs if k=='D' and c['t'] in('04','05','06','07','08')]) if k=='D' else Polygon()
        doan=[(0,Z1,T),(Z1,ZT,T)] if k!='D' else [(0,Z1,T),(Z1,Z(7),T),(Z(7),Z(8),T.difference(may)),(Z(8),ZT,T)]
        for za,zb,Q in doan:
            for q in(getattr(Q,'geoms',None) or [Q]):
                if q.area<6: continue
                for A,b,d,a in canh(orient(q),.05):
                    m=((A[0]+b[0])/2,(A[1]+b[1])/2); nx,ny=math.sin(a),-math.cos(a); khe=D.buffer(-.3).contains(Point(m[0]+nx*2.4,m[1]+ny*2.4)); S.tu((*A,za),(*b,za),(*b,zb),(*A,zb),NAUD if khe or d<1.3 else NAU,.85 if khe else 1)
        print(k,len(cs),'can, san tang',round(E.area))
        S.phang(E,ZT,MAI); S.vach(E.buffer(-.1),ZT,ZT+1.2,NAU); 
        for q in(getattr(hanh.buffer(-.2),'geoms',None) or [hanh]):
            if q.area>14: S.khoi(q,ZT,ZT+2.9,NAUD,MAI)
        for i,c in enumerate(sorted(cs,key=lambda c:c['t'])):
            f,an=c['f'],c['an']; x0,x1=c['x']; troi=k=='D' and c['t'] in('04','05','06','07','08'); nx,ny=c['n'][0],-c['n'][1]
            for a,b,v,lo,s in c['ds']:
                for fl in range(2,11):
                    if troi and fl==7: continue
                    if lo=='c': M.dat('csNho' if b-a<1.75 else 'cs',*f((a+b)/2,v+.21),Z(fl),an,(b-a-.25,1,1))
                    else:
                        M.dat('ban',*f((a+b)/2,v-s),Z(fl),an,(b-a,s+.25,1)); 
                        if (fl*3+i*5)%4<1: M.dat('banCay',*f((a+b)/2,v-s),Z(fl),an,(b-a,s+.1,1))
                if lo=='c':            # ban ngang trang am moi hai tang
                    for fl in(3,5,7,9): 
                        if not(troi and fl==7): hop(*f((a+b)/2,v+.24),Z(fl)-.12,b-a+.5,.34,.24,TR,an)
                    S.tu(*[(*f(u,v+.24),z) for u,z in((a,.5),(b,.5),(b,3.5),(a,3.5))][::1],KINH)
                else: S.tu(*[(*f(u,v-s+.06),z) for u,z in((a,.1),(b,.1),(b,3.6),(a,3.6))],KINH)
            # nep dung trang am o ranh cac khoang, tuong ben nau dong khung ca can
            vt=c['dinh'](sum(c['ds'][0][:2])/2)
            for (a,b,v,*_),(a2,b2,v2,*_) in zip(sorted(c['ds']),sorted(c['ds'])[1:]):
                for za,zb in(((Z1,Z(7)),(Z(8),ZT)) if troi else ((Z1,ZT),)): hop(*f((b+a2)/2,max(v,v2)+.22),za,.2,.42,zb-za,TR,an)
            vm=c['y'][1]; cao=ZT+(4.6 if i%3 else 3.7); da=vm+.45
            for u in(x0+.16,x1-.16):
                vd=c['dinh'](u); 
                for za,zb in(((Z1-.4,Z(7)),(Z(8)-.3,cao)) if troi else ((Z1-.4,cao),)): hop(*f(u,(vd+vd-.9)/2+.45),za,.3,1.35,zb-za,NAUD,an)
            # khung dinh mai: vach, tran sang am, lam go dung
            um=(x0+x1)/2; vd=min(c['dinh'](x0+.3),c['dinh'](x1-.3)); W_=x1-x0-.2
            hop(*f(um,vm-1.3),cao-.35,W_,4.1,.38,NAUD,an,day=True); S.tu(*[(*f(u,v_),cao-.37) for u,v_ in((x0+.35,vm+.6),(x0+.35,vm-3),(x1-.35,vm-3),(x1-.35,vm+.6))],AM); hop(*f(um,vm-3.1),ZT,W_,.25,cao-ZT-.3,NAUD,an); S.tu(*[(*f(u,vm-2.94),z) for u,z in((x0+.35,ZT+.1),(x1-.35,ZT+.1),(x1-.35,cao-.38),(x0+.35,cao-.38))],AM)
            for u in(x0+.33,x1-.33): hop(*f(u,vm-1.4),ZT,.06,3.3,cao-ZT-.4,AM,an)
            for j in range(int(W_/.62)):
                u=x0+.6+j*.62
                if u<x1-.5: hop(*f(u,vm-1.5),ZT+.2,.13,.5,cao-ZT-.8,GO,an)
            for (a,b,*_),(a2,*_) in zip(sorted(c['ds']),sorted(c['ds'])[1:]): hop(*f((b+a2)/2,vm-.9),ZT,.18,2.4,cao-ZT-.35,TR,an)
        if k=='D':
            S.phang(may,Z(7)+.03,DAN); S.phang(may,Z(8)-.03,GO,.8); S.vach(may.buffer(-.2),Z(7),Z(7)+1.15,LAN); rai_cay(M,may.buffer(-.9),34,rng,(1.5,2.7),Z(7),ten=('cay','buiCay','dua'))
            for c in cs:
                if c['t'] in('04','05','06','07','08'): [hop(*c['f'](u,v),Z(7),.55,.55,H,NAUD,c['an']) for u in(c['x'][0]+.4,c['x'][1]-.4) for v in(-4.5,3.8)]
    N=U(tat); M.nhaa=tat
    # ---- san vuon trong lo
    lo=pg(J['lo']); g=w(J['giua']); nam=Polygon([*g,(g[-1][0]+100,g[-1][1]-300),(g[0][0]-100,g[0][1]-300)]).buffer(0)
    S.phang(lo.difference(N.buffer(-1)),.07,DA); bac=lo.buffer(-5.2).difference(lo.buffer(-12.6)).difference(nam); sud=lo.buffer(-2.2).difference(lo.buffer(-9.6)).intersection(nam); xe=U([em(pg(P),1.2) for P in J['xe']]+[Point(w([v['c']])[0]).buffer(v['r'],32) for v in J['vong']]); duong=U([bac,sud,xe]).difference(N.buffer(.6)).intersection(lo.buffer(3)); S.phang(duong,.12,NHUA)
    for i,v in enumerate(J['vong']):
        c=Point(w([v['c']])[0]); [S.phang(c.buffer(r,32).difference(c.buffer(r-.35,32)),.15,TR) for r in np.arange(v['r']-.4,3.6,-2.0)]
        if i==0: S.khoi(c.buffer(3.2),.1,.6,TR,NUOC2); S.ong([(c.x,c.y,.5),(c.x,c.y,2.4)],[.9,.25],DONG,10)
        else: S.khoi(c.buffer(3.1),.1,.7,DAT,HANG); M.dat('cay',c.x,c.y,.6,i,9.5); rai_cay(M,c.buffer(2.6),14,rng,(.8,1.5),.6,ten=('buiCay',))
    for P,m in zip(J['dai'],(TR,DAN)): q=pg(P); S.khoi(q,.1,.5,TR,m); rai_cay(M,q.buffer(-.8),10,rng,(1,1.8),.5,ten=('buiCay',))
    ren=U([lo.difference(lo.buffer(-5)).difference(nam),lo.difference(lo.buffer(-2)).intersection(nam)]).difference(duong.buffer(.3)); S.khoi(ren,.07,.35,DA,CO); hang_cay(M,LineString(lo.buffer(-2.6).exterior.coords),6.5,rng,(6,9),.3,tranh=duong.buffer(.8)); rai_cay(M,ren,170,rng,(.8,1.5),.3,ten=('buiCay',))
    vuon=U([em(pg(P),.8) for P in J['vuon']]); 
    hoL=U([em(pg(J['hoLon']),1.2),em(pg(J['suoi']),.8),em(pg(J['hoNho']),.8)]); hoC=pg(J['hoC']); nuoc=U([hoL,hoC]); loi=U([LineString(w(P)).buffer(1.15) for P in J['loi']])
    xanh=vuon.union(N.buffer(3.2,join_style=2).difference(N.buffer(.1))).difference(U([nuoc.buffer(1.3),loi,duong.buffer(1),N])).intersection(lo); S.khoi(xanh,.07,.4,DA,HANG); S.phang(loi.difference(N),.13,DA)
    ho(M,hoL.difference(N.buffer(1)),.1,DAN,NUOC); ho(M,hoC.difference(N.buffer(1)),.1,DAN,NUOC2)
    for P in J['co']: S.phang(em(pg(P),.8).difference(N),.44,CO)
    S.phang(em(pg(J['sanChoi']),.8),.46,CAT); [S.khoi(em(pg(P),.8),.1,.5,DAN,vl('sanGo','#8f7355',7)) for P in J['daGo']]
    for i,v in enumerate(J['cayTron']):
        c=Point(w([v['c']])[0]); S.khoi(c.buffer(v['r']),.1,.55,TR,CO)
        if i>1: M.dat('cay',c.x,c.y,.5,i,8)
    rai_cay(M,xanh.intersection(vuon),150,rng,(4,7.5),.35); rai_cay(M,xanh,330,rng,(.8,1.7),.35,ten=('buiCay',)); ria=nuoc.buffer(2.2).difference(nuoc.buffer(1.4)).intersection(vuon).difference(loi); S.khoi(ria,.1,.7,DA,HOA)
    p0=hoC.exterior; [M.dat('du',*p0.interpolate(t).coords[0],.4,t,1,1) for t in np.arange(6,p0.length*.42,6)]
    # mai don uon cong, cot dong
    for P in J['mai']:
        q=np.array(w(P))
        for _ in range(3): q=np.concatenate([q[:1],np.stack([q[:-1]*.75+q[1:]*.25,q[:-1]*.25+q[1:]*.75],1).reshape(-1,2),q[-1:]])
        l=LineString(q); b=l.buffer(1.75,cap_style=2).difference(N.buffer(-1)); S.vach(b,3.5,3.95,DONG); S.phang(b,3.95,BE); S.phang(b,3.5,GO,.8)
        for t in np.arange(1.5,l.length,4.2):
            c=l.interpolate(t); d=l.interpolate(t+.1); e=math.atan2(d.y-c.y,d.x-c.x); [S.hop(c.x-math.sin(e)*o,c.y+math.cos(e)*o,.1,.18,.18,3.5,DONG) for o in(-1.4,1.4)]
    q=pg(J['nhaXe']); S.khoi(q,0,4.2,NAU,MAI); S.vach(q.buffer(.3,join_style=2),3.8,4.7,BE)
    # cong chinh mai dai, tuong rao be xen hang lam nau
    A,B=w(J['cong']); d=math.hypot(B[0]-A[0],B[1]-A[1]); a=math.atan2(B[1]-A[1],B[0]-A[0]); c=((A[0]+B[0])/2+math.sin(a)*4,(A[1]+B[1])/2-math.cos(a)*4); S.hop(*c,4.6,d+4,7,.5,BE,a,day=True); S.hop(*c,4.55,d+4.2,7.2,.16,DONG,a,day=True); [S.hop(c[0]+math.cos(a)*o,c[1]+math.sin(a)*o,.1,1.6,2.4,4.5,TUONG,a) for o in(-d/2,0,d/2)]
    R=orient(lo.buffer(-.4)).exterior; ho2=duong.buffer(.5); n=int(R.length/4)
    for j in range(n):
        p,q=R.interpolate(j*R.length/n),R.interpolate((j+1)*R.length/n); m=((p.x+q.x)/2,(p.y+q.y)/2); e=math.atan2(q.y-p.y,q.x-p.x); d=math.hypot(q.x-p.x,q.y-p.y)
        if Point(m).distance(Point(c))<d+13 or ho2.contains(Point(m)): continue
        if j%4: hop(*m,0,d+.1,.28,2.3,TUONG,e)
        else: [hop(p.x+(q.x-p.x)*t,p.y+(q.y-p.y)*t,0,.14,.3,2.2,GO,e) for t in np.linspace(.06,.94,9)]
    # ---- cong vien phia Hung Vuong
    C=J['cv']; V=pg(C['ranh']).difference(lo.buffer(.3)); S.phang(V,.06,COR); hv=pg(C['chay']); tr=lambda P,b,b0=0:LineString(w(P)).buffer(b)
    def cong(P,kin=True,lap=3):
        q=np.array(w(P)); q=np.concatenate([q,q[:1]]) if kin else q
        for _ in range(lap): q=np.concatenate([([] if kin else [q[0]]) or np.zeros((0,2)),np.stack([q[:-1]*.75+q[1:]*.25,q[:-1]*.25+q[1:]*.75],1).reshape(-1,2),([] if kin else [q[-1]]) or np.zeros((0,2))]); q=np.concatenate([q,q[:1]]) if kin else q
        return LineString(q)
    ch=cong(C['chay']); O=Polygon(ch.coords).buffer(0); S.phang(U([ch.buffer(1.5),cong(C['chay2'],0).buffer(1.5),cong(C['chay3'],0).buffer(1.5)]).intersection(V),.13,CAM); tg=O.buffer(-3).difference(O.buffer(-5)); S.phang(tg,.12,DA); S.phang(O.buffer(-5),.09,CO)
    lv=U([cong(P,0).buffer(1.2) for P in C['loi']]); S.phang(lv.intersection(V.buffer(9)),.14,DA); bai=Polygon(cong(C['bai']).coords); S.phang(bai,.12,vl('coBai','#86a552',6)); S.phang(bai.buffer(1.3).difference(bai),.13,DA)
    b=Polygon(cong(C['buom']).coords)
    for j in range(5): S.khoi(b.buffer(-j*1.7),.08+j*.35,.43+j*.35,DA,HOA if j%2 else HANG)
    for p in C['choi']:               # choi non lam go nhu phoi canh Welcome Park
        x,y=w([p])[0]; S.phang(Point(x,y).buffer(4.2),.16,DA)
        for t in range(28): a=t*TAU/28; S.ong([(x+3.7*math.cos(a),y+3.7*math.sin(a),.1),(x+3.2*math.cos(a+.1),y+3.2*math.sin(a+.1),2.8),(x+.5*math.cos(a+.3),y+.5*math.sin(a+.3),5.6)],.08,GO,4)
    P=pg(C['xe']); S.phang(P,.12,NHUA); r=P.minimum_rotated_rectangle; e=max(canh(r),key=lambda q:q[2]); 
    for j in range(int(e[2]/2.6)):
        for o in(4,14): x,y=e[0][0]+math.cos(e[3])*(j*2.6+1.5)-math.sin(e[3])*o,e[0][1]+math.sin(e[3])*(j*2.6+1.5)+math.cos(e[3])*o; (P.buffer(-3).contains(Point(x,y)) and (S.hop(x-math.cos(e[3])*1.3,y-math.sin(e[3])*1.3,.12,.12,4.8,.03,VACH,e[3]),(j*7+o)%3 and M.dat('xe',x,y,.13,e[3]+math.pi/2,1,int(rng.integers(1,9)))))
    x,y=w([C['tron']])[0]; S.phang(Point(x,y).buffer(8.6).difference(Point(x,y).buffer(6)),.14,CAM); S.khoi(Point(x,y).buffer(5),.1,.6,TR,HANG); M.dat('cay',x,y,.5,1,8)
    q=pg(C['san']); S.phang(q.buffer(-3).buffer(3),.13,CAM); [S.phang(q.buffer(-j).difference(q.buffer(-j-.15)),.16,VACH) for j in(2,)]; c=q.centroid; S.phang(c.buffer(2).difference(c.buffer(1.85)),.16,VACH)
    S.phang(em(pg(C['cat']),1.5),.13,CAT); b=em(pg(C['bac']),1.5); [S.khoi(b.buffer(-j*1.8),.08+j*.3,.38+j*.3,DA,DAN if j%2 else DA) for j in range(4)]
    for j,p in enumerate(C['choiTre']):
        x,y=w([p])[0]; S.phang(Point(x,y).buffer(5),.13,(CAT,DAN,CAT)[j]); S.hop(x,y,.1,2,2,3.2,(CAM,DONG,NUOC2)[j],j); S.ong([(x+1,y,3),(x+3.4,y+1,1.2),(x+4.4,y+2.2,.2)],.4,(NUOC2,CAM,CAM)[j],6)
    D=pg(C['dong']); S.phang(D,.06,CO); S.phang(D.buffer(-4).difference(D.buffer(-5.6)),.12,DA); rai_cay(M,D.buffer(-1),22,rng,(5,8))
    cam=U([tg.buffer(1.5),ch.buffer(2.5),lv.buffer(1),bai,P,pg(C['san']).buffer(1),pg(C['cat']),pg(C['bac']),pg(C['buom']),Point(w([C['tron']])[0]).buffer(9),*[Point(w([p])[0]).buffer(6) for p in C['choi']+C['choiTre']]])
    rai_cay(M,V.buffer(-2).difference(U([O,cam])),330,rng,(6,10),.05,tranh=cam); rai_cay(M,O.buffer(-6),60,rng,(3.5,6),.05,tranh=cam); hang_cay(M,LineString(bai.buffer(3).exterior.coords),9,rng,(5,7),.05,tranh=U([ch.buffer(2),lv]))
    for j in range(60):
        p=(ch if j%3==0 else lo.buffer(-24).boundary if j%3==1 else LineString(bai.exterior.coords)).interpolate(rng.random(),normalized=True)
        if not N.buffer(1).contains(p) and not nuoc.contains(p): M.dat('nguoi',p.x,p.y,.13,j,1,int(rng.integers(1,9)))
    for j in range(12):
        p=(bac if j%2 else sud).representative_point() if j<2 else lo.buffer(-8.9 if j%2 else -5.9).exterior.interpolate(j/12,normalized=True)
        if duong.buffer(-1.2).contains(p): q=lo.buffer(-8.9 if j%2 else -5.9).exterior; e=q.interpolate((q.project(p)+.5)%q.length); M.dat('xe',p.x,p.y,.13,math.atan2(e.y-p.y,e.x-p.x),1,int(rng.integers(1,9)))
    M.lo,M.N,M.V=lo,N,V; return M
if __name__=='__main__': dung().xuat(sys.argv[1])
