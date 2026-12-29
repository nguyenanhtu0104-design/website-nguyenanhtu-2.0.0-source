"""Orchard Grand (Sycamore): dung theo mat bang tang cua chu dau tu (orchard-grand.json, do tu ban ve ve net).
Tuong, tung cua so, tung ban cong, san tren khong tang 13 dat dung cho; mat dung theo phoi canh.
Toa do ban ve: met, goc tai dinh lo phia tay nam, x doc Hung Vuong ve dong bac, y xuong phia Hung Vuong.
Cach dung: python3 orchard_grand.py tep.bin"""
from nha import *
import sys,os
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'orchard-grand.json')))
TAM=(-562.4,1817.6); G=rad(52.9); cG,sG=math.cos(G),math.sin(G)          # dat vao lo: khop mep ba con duong va goc vat phia nga tu
def F(p): x,y=p; return (TAM[0]+x*cG+y*sG, W(TAM[1]-x*sG+y*cG))
def PF(V): return orient(Polygon([F(p) for p in V]).buffer(0))
Z4=17.5; H=3.3; Z=lambda f:Z4 if f<=4 else Z4+4+H*(f-5)
# doan mat dung: tam (met ban ve), tang dut vien dong
DOAN=[((15,-13),17),((38,-13),13),((58,-13),8),((58,-20),10),((32,-20),12),((17,-34),14),((17,-48),12.9),((80,-48),10),((82,-39),10),((100,-49),14),((103,-38),12),((118,-49),18),((131,-34),15),((121,-25),14),((130,-14),12.9)]
def cat_vien(x,y): return min(DOAN,key=lambda d:math.hypot(d[0][0]-x,d[0][1]-y))[1]
def dung():
    M=MoHinh(F((70,-30))); caycoi(M); vl=M.vl; S=M.p('than'); rng=np.random.default_rng(5)
    TD=vl('tuongDuoi','#7d685d'); TT=vl('tuongTren','#c0b19c'); DONG=vl('dong','#80452f'); NAU=vl('nau','#563a33'); NEP=vl('nep','#c9c2b8'); KINH=vl('kinh','#3c4b57',8); KHUNG=vl('khung','#e6e4df'); LAN=vl('lanCan','#39434a',1); LAM=vl('lam','#2e3a40'); SAN=vl('san','#a99a88'); MAI=vl('maiSan','#8d8378'); DEN=vl('den','#4a3733'); DAT=vl('datNung','#7f4530'); DATD=vl('datNungDam','#7d3a24'); LUOI=vl('luoi','#5e7f34',6); LUOI2=vl('luoi2','#88994a',6); HOA=vl('hoa','#6f9a3e',6); SHOP=vl('shop','#ffffff',5); KSANH=vl('kinhSanh','#9fb4bd',1); DA=vl('da','#c9c1b4',4); CO=vl('co','#5f8040',6); NUOC=vl('nuoc','#1f9fb6',3); THEP=vl('mai_vu','#7c7f80'); GO=vl('go','#a9794f',7); TRAN=vl('tran','#d9cbb2')
    # ---- mo-dun cua so rong 1 m, cao 1 tang
    def cs(ten,z0,z1,doi=True):
        L=M.p(ten); L.tu((-.5,-.05,z0),(.5,-.05,z0),(.5,-.05,z1),(-.5,-.05,z1),KINH,.95)
        for a,b in((z0-.05,z0+.02),(z1-.02,z1+.05)): L.hop(0,-.06,a,1.02,.12,b-a,KHUNG)
        for x in((-.5,.5)+((-.17,) if doi else ())): L.tu((x-.018,-.1,z0),(x+.018,-.1,z0),(x+.018,-.1,z1),(x-.018,-.1,z1),KHUNG)
        if doi: L.tu((-.5,-.09,z0+.55),(-.17,-.09,z0+.55),(-.17,-.09,z0+.61),(-.5,-.09,z0+.61),KHUNG)
    cs('cs',.75,2.75); cs('cs4',.35,3.3); cs('csNho',1.45,2.2,False)
    L=M.p('ban')          # ban cong rong 1, sau 1 (co theo that): cua kinh, san, lam duoi san, lan can song dung
    L.tu((-.5,0,.05),(.5,0,.05),(.5,0,2.65),(-.5,0,2.65),KINH,.8); L.tu((-.5,-.005,2.65),(.5,-.005,2.65),(.5,-.005,H),(-.5,-.005,H),TT,.7)
    for x in(-.25,0,.25): L.tu((x-.012,-.02,.05),(x+.012,-.02,.05),(x+.012,-.02,2.65),(x-.012,-.02,2.65),LAM)
    L.hop(0,-.5,-.22,1,1,.24,SAN,day=True); L.hop(0,-.97,-.42,1,.06,.2,LAM,day=True); L.hop(0,-.99,1.05,1,.03,.05,LAM)
    L.tu((-.5,-.985,.05),(.5,-.985,.05),(.5,-.985,1.05),(-.5,-.985,1.05),LAN)
    def tuong(P,z0,z1,mat,ao=1): S.vach(P,z0,z1,mat,ao)
    xoay=lambda a:a
    def canh_bv(V):
        """canh ban ve theo chieu ngoai ben phai: tra ve (A,B,dai,goc the gioi,phap tuyen the gioi)"""
        P=Polygon(V); n=len(V)
        for i in range(n):
            A,B=V[i],V[(i+1)%n]; d=math.hypot(B[0]-A[0],B[1]-A[1])
            if d<.02: yield i,None; continue
            wa,wb=F(A),F(B); t=((wb[0]-wa[0])/d,(wb[1]-wa[1])/d); m=((wa[0]+wb[0])/2,(wa[1]+wb[1])/2); nn=(t[1],-t[0]); yield i,(A,B,wa,wb,d,t,nn,m)
    def lam_tang(khoi,ban,tang,tren,bo=lambda x,y:False):
        """khoi: ds {v,cua}; ban: ds hinh chu nhat; tang: ds so tang; dat tuong, cua, ban cong"""
        bw=[]
        for q,_,mep in ban: bw.append(PF(q))
        for o in khoi:
            P=PF(o['v']); ngoai=P.exterior; T=P; vt=[]
            for q in bw:
                if P.distance(q)>.3 or not P.buffer(.5).contains(q.centroid): continue
                r=list(q.minimum_rotated_rectangle.exterior.coords)[:4]; e=[(r[j],r[(j+1)%4]) for j in range(4)]; e=[(a,b) for a,b in e if math.dist(a,b)>1.95 or math.dist(a,b)==max(math.dist(*u) for u in e)]
                a,b=min(e,key=lambda u:-ngoai.distance(LineString(u).interpolate(.5,True)))[:2]   # canh trong (xa mep)
                m=((a[0]+b[0])/2,(a[1]+b[1])/2); c=q.centroid; w=math.dist(a,b); nx,ny=c.x-m[0],c.y-m[1]; l=math.hypot(nx,ny); nx/=l; ny/=l
                s=LineString([m,(m[0]+nx*4,m[1]+ny*4)]).intersection(ngoai); 
                if s.is_empty: continue
                s=min(getattr(s,'geoms',[s]),key=lambda g:g.distance(Point(m))); sau=math.dist(m,(s.x,s.y))
                hw=w/2; t=(-ny,nx); R=Polygon([(m[0]+t[0]*i*hw+nx*k,m[1]+t[1]*i*hw+ny*k) for i,k in((-1,0),(1,0),(1,sau+.4),(-1,sau+.4))]); T=T.difference(R); vt.append((m,w,sau,math.atan2(ny,nx)+math.pi/2))
            T=orient(max(getattr(T,'geoms',[T]),key=lambda g:g.area)); o['T']=T
            for m,w,sau,a in vt:
                for f in tang: M.dat('ban',*m,Z(f),a,(w,sau,1 if f>4 else 1.15))
            for i,c in canh_bv(o['v']):
                if c is None: continue
                A,B,wa,wb,d,t,nn,_=c
                if P.contains(Point((wa[0]+wb[0])/2+nn[0]*.1,(wa[1]+wb[1])/2+nn[1]*.1)): nn=(-nn[0],-nn[1])
                a=math.atan2(nn[1],nn[0])+math.pi/2
                for j,u0,u1 in o['cua']:
                    if j!=i: continue
                    u=(u0+u1)/2; w=u1-u0; p=(wa[0]+t[0]*u,wa[1]+t[1]*u)
                    for f in tang: M.dat('csNho' if w<1.0 else 'cs' if f>4 else 'cs4',*p,Z(f),a,(w,1,1))
                    o.setdefault('mocs',[]).append((p,w,nn,a))
        return khoi
    k05,k14,k24=D['05'],D['14'],D['24']; A05=[o for o in k05 if o['v'][0][0]>66 or Polygon(o['v']).centroid.x>70][0]; B05=[o for o in k05 if o is not A05][0]
    A24=[o for o in k24 if Polygon(o['v']).centroid.x>70][0]
    ba=lambda ds,A:[b for b in ds if (np.mean([q[0] for q in b[0]])>67)==A]
    dup=lambda o:json.loads(json.dumps(o))
    duoi=[4,*range(5,13)]; tren=list(range(15,23))
    # ban cong/cua cua tang 14 lay tu tang 05, tru vung san tren khong
    A1,B1=dup(A05),dup(B05); lam_tang([A1],ba(D['ban05'],1),duoi+tren,None); lam_tang([B1],ba(D['ban05'],0),duoi+tren+[23,24],None)
    con=[PF(o['v']) for o in k14]; U14=ops.unary_union(con)
    b14=[b for b in D['ban05'] if U14.buffer(.3).contains(PF(b[0]).centroid)]; C14=[dup(o) for o in k14]; lam_tang(C14,b14,[13,14],None)
    P24=dup(A24); lam_tang([P24],ba(D['ban24'],1),[23,24],None)
    PA,PB=PF(A05['v']),PF(B05['v'])
    # ---- tuong theo doan mau: duoi vien dong mau dam co nep dung, tren mau sang co khung nau
    def mat(V,T,tu,den,mauT=True,vien=True):
        """tuong tren T tu cao do tang tu -> den; khung, nep theo canh V"""
        z0,z1=Z(tu),Z(den)
        for A,B,d,a in canh(T,.02):
            m=((A[0]+B[0])/2,(A[1]+B[1])/2); zc=min(max(Z(ct(m)+1) if ct(m)<12.9 or ct(m)>=13 else Z(13),z0),z1)
            if zc>z0: S.tu((*A,z0),(*B,z0),(*B,zc),(*A,zc),TD)
            if zc<z1: S.tu((*A,zc),(*B,zc),(*B,z1),(*A,z1),TT)
    def ve_bv(m):   # the gioi -> ban ve
        dx,dy=m[0]-TAM[0],W(m[1])-TAM[1]; return dx*cG-dy*sG,dx*sG+dy*cG
    def ct(m): return cat_vien(*ve_bv(m))
    for o,lay in((A1,((4,13),(15,23))),(B1,((4,13),(15,25)))):
        for tu,den in lay: mat(o['v'],o['T'],tu,den)
    for o in C14: mat(o['v'],o['T'],13,15)
    mat(P24['v'],P24['T'],23,25)
    for o in(A1,B1): S.phang(o['T'],Z(15)+.01,MAI)
    # ---- khung, nep, vien dong
    san13=[g for g in getattr(ops.unary_union([PA,PB]).difference(U14.buffer(.4)).buffer(-.6).buffer(.6),'geoms',[]) if g.area>60]
    def trong_san(p): return any(g.buffer(1).contains(Point(p)) for g in san13)
    for o,P,dinh in((A1,PA,25),(B1,PB,25)):
        for A,B,d,a in canh(P,1.2):
            ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; m=((A[0]+B[0])/2,(A[1]+B[1])/2); c=ct(m); st=c==12.9; zc=Z(13) if st else Z(c+1); at=lambda t,o_=.12:(A[0]+ux*t+nx*o_,A[1]+uy*t+ny*o_)
            ngoai_=not P.buffer(6).difference(P.buffer(.05)).is_empty and not P.contains(Point(*at(d/2,2.2)))   # bo khe hep
            if not ngoai_: continue
            zt=Z(25); lay=[(max(zc,Z(15)) if st else zc,zt)] 
            # khung nau: ngang moi 2 tang, dung o hai dau
            for za,zb in lay:
                f=5
                while Z(f)<zb-.5:
                    if Z(f)>za+.5 and f%2==1 and not(trong_san(m) and f in(13,14)): S.hop(*at(d/2,.1),Z(f)-.32,d+.2,.34,.4,NAU,a,day=True)
                    f+=1
                if d>2.4:
                    for t in((.2,d-.2) if d<9 else (.2,d/2,d-.2) if d<13 and d%2>1 else (.2,d-.2)): S.hop(*at(t,.14),za,.45,.42,zb-za,NAU,a)
            if d>2.4:
                for t in(.32,d-.32): S.hop(*at(t,.2),Z4,.62,.6,zc-Z4,DONG,a)
                S.hop(*at(d/2,.45),zc-.3,d+1.0,1.3,.45,DONG,a,day=True)
                if st: S.hop(*at(d/2,.45),Z(15)-.25,d+1.0,1.3,.5,DONG,a,day=True)
            else: S.hop(*at(d/2,.2),zc-.3,d+.6,.8,.45,DONG,a,day=True)
        da=[]
        for p,w,nn,a in o.get('mocs',[]):       # nep dung xam sang hai ben cua so, chi phan duoi
            c=ct(p); zc=Z(13) if c==12.9 else Z(c+1)
            if w<1.0: continue
            for s in(-1,1):
                q=(p[0]+math.cos(a)*s*(w/2+.32),p[1]+math.sin(a)*s*(w/2+.32))
                if any(math.dist(q,r)<.8 for r in da) or P.exterior.distance(Point(q))>.25: continue
                da.append(q); S.hop(q[0]+nn[0]*.12,q[1]+nn[1]*.12,Z4,.2,.4,zc-Z4,NEP,a)
    # ---- san tren khong tang 13, 14
    for g in san13:
        g=orient(g.buffer(.9,join_style=2)); S.khoi(g,Z(13)-.75,Z(13)+.05,DONG,DA); S.phang(g.buffer(-.05),Z(13)-.76,TRAN); S.vach(g,Z(15)-.55,Z(15)+.1,DONG); S.phang(g,Z(15)-.56,TRAN); S.phang(g,Z(15)+.1,MAI); S.vach(g.buffer(-.3,join_style=2),Z(13),Z(13)+1.25,LAN)
        v=g.buffer(-1.6); rai_cay(M,v,int(v.area/16),rng,(2.2,4.2),Z(13),ten=('cay','buiCay','cay2'))
    for c in D['cot14']: S.vach(PF(c),Z(13),Z(15),NEP)
    for V in(((9,-52.6),(17.6,-52.6),(17.6,-42.5),(9,-42.5)),((131.4,-20.2),(137.6,-21.6),(139.8,-11.6),(131.2,-9.6))): 
        g=PF(V); S.vach(g,Z(13),Z(15)-.5,KSANH)
        for A,B,d,a in canh(g): [S.hop(A[0]+math.cos(a)*t,A[1]+math.sin(a)*t,Z(13),.1,.14,2*H-.5,NEP,a) for t in np.arange(0,d,1.45)]
    # ---- mai va khung mai
    PH=PF(P24['v']); zt=Z(25); S.phang(PA,zt,MAI); S.phang(PB,zt,MAI)
    for P in(PA,PB):
        for A,B,d,a in canh(P,1.2):
            ux,uy=math.cos(a),math.sin(a); m=((A[0]+B[0])/2,(A[1]+B[1])/2); bv=ve_bv(m); cao=3.0 if (ct(m) in(17,18,15,12.9) and bv[0]>100) or ct(m)==17 else 1.35
            at=lambda t,o_=0:(A[0]+ux*t+uy*o_,A[1]+uy*t-ux*o_)
            S.hop(*at(d/2,.1),zt-.32,d+.3,.5,.5,NAU,a); S.hop(*at(d/2,.1),zt+cao-.4,d+.5,.5,.45,NAU,a,day=True)
            S.tu((*at(0),zt),(*at(d),zt),(*at(d),zt+cao-.3),(*at(0),zt+cao-.3),KSANH if cao>2 else TT); S.tu((*at(d,-.12),zt),(*at(0,-.12),zt),(*at(0,-.12),zt+cao),(*at(d,-.12),zt+cao),NAU,.7)
            for t in np.linspace(.2,d-.2,max(2,round(d/4.2)+1)): S.hop(*at(t,.12),zt,.42,.45,cao,NAU,a)
    for V,h in((((18.5,-40),(27,-40),(27,-20),(18.5,-20)),5.2),(((40.5,-25),(44.5,-25),(44.5,-15.5),(40.5,-15.5)),3.6),(((118.4,-42),(127,-43.6),(130,-30.5),(121,-28.5)),5.2),(((91,-43),(95.5,-43),(95.5,-35.5),(91,-35.5)),3.6)): S.khoi(PF(V),zt,zt+h,TT,MAI); S.vach(PF(V).buffer(.15,join_style=2),zt+h-.4,zt+h+.2,NAU)
    rai=lambda P,n:[S.hop(p.x,p.y,zt,2.2,1.1,1.1,THEP,G) for p in[P.buffer(-3).representative_point()]]
    # ---- de
    de=PF([(1.5,-50),(4,-53.8),(68,-53.8),(68,-54.6),(127.5,-54.6),(132.5,-50.5),(141.6,-9.5),(121.2,-5),(119.5,-5.6),(60,-5.6),(4,-5.6),(1.5,-8)]); ZD=16.9; DTHAP=ops.unary_union([PA,PB]); GOCV=D
    S.phang(de.buffer(-.3),ZD,DA)
    for A,B,d,a in canh(de,1):
        ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; at=lambda t,o_=0:(A[0]+ux*t+nx*o_,A[1]+uy*t+ny*o_)
        tu=lambda t0,t1,z0,z1,mat,o_=0,ao=1,uv=None:S.tu((*at(t0,o_),z0),(*at(t1,o_),z0),(*at(t1,o_),z1),(*at(t0,o_),z1),mat,ao,uv)
        bv=ve_bv(at(d/2,0)); hv=bv[1]>-8 and bv[0]>50 or bv[0]>134     # mat Hung Vuong va mat nga tu co cua hang
        if hv and d>60:                                   # mat Hung Vuong: khoi B kin cay (0-60), doan giua man dat nung (70-119), khoi A
            pass
        tu(0,d,0,ZD+.6,DEN,-.35,.7)
        n=max(1,round(d/5.6)); w=d/n
        for k in range(n):
            t0,t1=k*w,(k+1)*w; xb=ve_bv(at((t0+t1)/2))[0]; yb=ve_bv(at((t0+t1)/2))[1]; giua=70<xb<119.5 and yb>-10; giuaB=29<xb<68 and yb<-50; man=giua or giuaB
            # tang 1
            if yb>-10 and xb<62 or yb<-50 and xb<68: tu(t0+.3,t1-.3,.2,4.9,DEN,-.1); 
            else:
                u0,v0,u1,v1=shop(int(rng.integers(0,8))); tu(t0+.55,t1-.55,.3,4.0,SHOP,-.15,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)]); tu(t0+.55,t1-.55,4.0,4.7,DATD,-.05)
                for x in np.arange(t0+.6,t1-.5,.28): tu(x,x+.08,4.75,5.35,NEP,-.02)
            S.hop(*at(t0,.05),0,.95,.8,5.6,DEN,a)
            if not man:                                   # luoi day leo giua cot dong
                tu(t0+.5,t1-.5,5.9,13.2,vl('kinhToi','#1c2327'),-.3,.9); m_=4; gw=(w-1.1)/m_
                for j in range(m_):
                    x=t0+.55+j*gw; h=6.8*rng.uniform(.55,1); tu(x+.08,x+gw-.08,6.0,6.2+h,LUOI if (j+k)%3 else LUOI2,.02); tu(x+.05,x+.1,6,13,THEP,.03); tu(x+gw-.1,x+gw-.05,6,13,THEP,.03)
                S.hop(*at((t0+t1)/2,.45),5.95,w-1.1,.7,.75,HOA,a)
                for x in(t0-.28,t0+.28): S.hop(*at(x,.2),5.6,.26,.5,Z4-5.6,DONG,a)
                S.hop(*at((t0+t1)/2,.2),5.6,.16,.3,7.7,DONG,a)
                for j in range(1,4): S.hop(*at(t0+j*w/4,.02),13.4,.14,.2,Z4-13.5,DATD,a)
            else:                                         # man dat nung duc lo, hai hang so le, bon hoa treo
                for r_,(za,zb) in enumerate(((6.0,10.2),(11.2,16.0))):
                    s=.2 if (k+r_)%2 else 1.9; mw=w-2.3; S.tu((*at(t0+s,.55),za),(*at(t0+s+mw,.55),za),(*at(t0+s+mw,.55),zb),(*at(t0+s,.55),zb),DAT); S.hop(*at(t0+s+mw/2,.3),za,mw,.45,zb-za,DATD,a)
                    for x in np.arange(s,s+mw+.01,mw/7): S.hop(*at(t0+x,.58),za,.07,.08,zb-za,DONG,a)
                    S.hop(*at(t0+s+mw/2,.62),(za+zb)/2,mw,.07,.09,DONG,a); S.hop(*at(t0+s+mw/2,.9),za-.95,mw+.2,.9,.75,HOA,a); S.hop(*at((t0+t1)/2,.4),za-.35,w,.9,.22,DEN,a,day=True)
                for x in(-.3,0,.3): S.hop(*at(t0+x,.75),5.6,.16,.3,ZD-4.6,NAU if x else DONG,a)
        S.hop(*at(d/2,.75),5.45,d+1.6,2.1,.4,DONG,a,day=True)
        # dai tren: dong vien o chan thap; doan giua be tong ho boi
        cat=[(k*w,(k+1)*w) for k in range(n)]
        for t0,t1 in cat:
            xb,yb=ve_bv(at((t0+t1)/2)); man=(70<xb<119.5 and yb>-10) or (29<xb<68 and yb<-50)
            if man: S.hop(*at((t0+t1)/2,.25),16.1,w,1.2,.9,DEN,a,day=True); tu(t0,t1,17,18.2,LAN,.5)
            else: S.hop(*at((t0+t1)/2,.35),13.2,w+.4,.95,.4,DONG,a,day=True); S.hop(*at((t0+t1)/2,.45),Z4-.35,w+.4,1.25,.42,DONG,a,day=True); tu(t0,t1,13.6,Z4-.3,DEN,0)
    # ---- san tang 4: ho vo cuc, vu vien thac, vuon
    TR=lambda V:PF([(x,y) for x,y in V]); q=lambda px,py:(px/1.492*M_110+ (155-99)*M_110,(py/1.492+430-1014)*M_110)
    ho_=TR([q(800,392),q(1545,392),q(1520,470),q(1475,500),q(1240,500),q(1180,556),q(1060,556),q(1030,505),q(990,480),q(830,475),q(795,440)]).difference(DTHAP.buffer(2)); ho(M,ho_.buffer(-.6).buffer(.6),ZD+.05,DA,NUOC)
    v=de.buffer(-1.6).difference(DTHAP.buffer(1.2)).difference(ho_.buffer(1.6)); vu=TR([q(1226,556),q(1443,556),q(1443,710),q(1226,710)]); S.phang(v,ZD+.03,vl('datVuon','#b8a88f',4))
    bon=[TR([q(*p) for p in V]) for V in(((375,60),(500,60),(500,130),(375,130)),((520,130),(720,130),(720,215),(520,215)),((490,235),(735,235),(735,395),(490,395)),((830,190),(945,190),(945,260),(830,260)),((960,340),(1540,340),(1540,372),(960,372)),((345,230),(440,230),(440,400),(345,400)),((950,600),(1190,600),(1190,680),(950,680)),((800,560),(900,560),(900,690),(800,690)),((1480,520),(1600,520),(1600,680),(1480,680)))]
    B_=ops.unary_union(bon).buffer(1).buffer(-.4).intersection(v).difference(vu.buffer(1)); S.khoi(B_,ZD,ZD+.45,DA,CO); rai_cay(M,B_,75,rng,(3,6.5),ZD+.4); rai_cay(M,B_,60,rng,(.7,1.2),ZD+.4,ten=('buiCay',))
    c=vu.centroid; ho(M,vu.buffer(-1.6),ZD+.3,DA,NUOC); S.khoi(vu.buffer(-1.2),ZD-.6,ZD+.35,DA); S.hop(c.x,c.y,ZD+4.3,vu.area**.5*1.28,vu.area**.5*.95,.35,THEP,G,day=True)
    e=truc(c.x,W(c.y),math.degrees(G))
    for u in np.arange(-6,6.1,1.5):
        for vv in(-3.8,3.8): S.hop(*e(u,vv),ZD+.3,.1,.1,4.1,THEP,G)
    for u in(-6,6): [S.hop(*e(u,vv),ZD+.3,.1,.1,4.1,THEP,G) for vv in np.arange(-3.8,3.9,.76)]
    for k in range(8): M.dat('du',*F(q(830+k*88,515 if 1<k<4 else 372)),ZD,k,1,1 if k%2 else 128)
    # ---- le duong, cay, nguoi
    lo=PF([(0,-54.55),(4.6,-59.2),(130.9,-59.2),(136.5,-54.5),(147.3,-9.0),(140.6,0),(5.6,0),(0,-5.6)]); S.phang(lo.difference(de.buffer(-.4)),.1,DA)
    vien=lo.buffer(-.4).difference(lo.buffer(-2.2)); kk=vien.difference(TR([(62,-6),(150,-14),(150,4),(62,4)])); S.khoi(kk,.1,.5,DA,CO)
    hang_cay(M,LineString(lo.buffer(-1.5).exterior.coords),7.5,rng,(6,8.5),.3)
    for t in range(70,140,9): p=F((t,-2)); S.khoi(Point(p).buffer(1.5),.1,.6,DA,HOA)
    for k in range(24): M.dat('nguoi',*F((rng.uniform(62,138),rng.uniform(-4,-1))),.12,k,1,int(rng.integers(1,9)))
    M.PA,M.PB,M.de=PA,PB,de
    return M
M_110=0.026458*432/110
if __name__=='__main__': dung().xuat(sys.argv[1])
