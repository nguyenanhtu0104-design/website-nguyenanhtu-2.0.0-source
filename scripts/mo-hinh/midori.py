"""Midori Park: The Nest (duong bao theo mat bang tung tang), The Glory (theo anh ve tinh hien trang), The Ten (theo phoi canh).
Cach dung: python3 midori.py nest|glory|ten tep.bin"""
from nha import *
import sys
AI=sys.argv[1]; ra=sys.argv[2]
def chung(tam):
    M=MoHinh(tam); caycoi(M); vl=M.vl; return M,vl
def nest():
    M,vl=chung((-281.6,W(-501.6))); rng=np.random.default_rng(3); F={f['ten']:f for f in json.load(open(os.path.join(HERE,'nest.json')))['floors']}; P=lambda t:orient(Polygon(F[t]['p']).buffer(0).simplify(.35)); H=3.3; Z0=3.6*3
    XN=vl('xamNhat','#b9b7b0'); XD=vl('xamDam','#4a4846'); TRANG=vl('trang','#f0efeb'); KINH=vl('kinh','#39444a',8); KS=vl('kinhSang','#c9cdc9',8); LAN=vl('lanCan','#5b666a',1); CAM=vl('cam','#c4511f'); SAN=vl('sanMai','#8d8a84'); HANG=vl('hang','#3f5a2a',6); CO=vl('co','#5b7a3c',6); NUOC=vl('nuoc','#1fa3b8',3); DA=vl('da','#bdb8ae',4); SHOP=vl('shop','#ffffff',5)
    o_cua(M,'oS',3.2,H,XN,KINH,TRANG,.62,gom=TRANG); o_cua(M,'oS2',3.2,H,XN,KS,TRANG,.62,gom=TRANG); o_ban(M,'oD',3.2,H,XD,KINH,XN,LAN,1.2,XD); o_cua(M,'oD2',3.2,H,XD,KINH,XN,.55,gom=XN); o_ban(M,'oC',3.2,H,XD,KINH,XN,LAN,1.2,XD,HANG)
    S=M.p('than'); ong=M.p('ong'); de_p=[]
    def chon(i,k,n,f,N,a):
        bac=120<a<240
        if bac and n<9: return 'oS2' if (k*5+f*3)%7==0 else 'oS'
        if k in(0,) and (a<60 or a>300) or bac: return 'oD2'
        return ('oC' if (f*3+k*7)%13==0 else 'oD') if (k+i)%3 else 'oD2'
    def bo_ong(A,B,d,a,z0,z1,n):                 # bo ong trang chay doc, uon tren dinh
        ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; at=lambda t,o,z:(A[0]+ux*t+nx*o,A[1]+uy*t+ny*o,z)
        for b,(c0,s) in enumerate(((d*.22,-1),(d*.74,1))):
            for j in range(3):
                t=c0+s*j*1.15; r=1.6+j*1.1; dinh=z1+5.2-j*1.5; P=[at(t,.55,z0+3+j*.8),at(t,.55,dinh-r)]+[at(t-s*(r*(1-math.cos(q))),.55-(3.2*math.sin(q)*.4),dinh-r+r*math.sin(q)) for q in np.linspace(.2,math.pi/2,5)]+[at(t-s*(r+2.4),-.6,dinh)]
                ong.ong(P,.3,TRANG,5)
                q=[at(t,.55,z0+3+j*.8),at(t+s*.4,.7,z0+1.6+j*.5),at(t+s*(1.6+j*.4),.9,z0-.6+j*.4),at(t+s*(1.9+j*.4),.9,z0-6+j*.7),at(t+s*(3+j*.5),.9,z0-8.2+j*.7),at(t+s*(d*.22),.9,z0-8.6+j*.7)]; ong.ong(q,.3,TRANG,5)
    for th,cao in(('East',(('tầng 5',4,1),('tầng 6–24',5,19),('tầng 25',24,1))),('West',(('tầng 4',3,1),('tầng 5',4,1),('tầng 6–15',5,10),('tầng 16',15,1)))):
        de=P(f'Tháp {th} · khối đế'); fd=F[f'Tháp {th} · khối đế']['den']; zd=Z0 if fd==3 else Z0+H
        de_shop(M,de,0,zd,XD,rng,SHOP,5.5,DA,TRANG,TRANG); de_p.append(de)
        for z in(5.2,7.4,9.4): S.vach(de.buffer(.5,join_style=2),z,z+.45,TRANG)
        for t,f0,n in cao:
            p=P(f'Tháp {th} · {t}'); z=Z0+(f0-3)*H; last=t==cao[-1][0]
            thap(M,p,z,n,H,chon,3.2,SAN if last else DA,TRANG if last else None,vien_cao=1.6,goc=XN)
        zt=Z0+(cao[-1][1]+1-3)*H; p=P(f'Tháp {th} · {cao[-1][0]}'); main=P(f'Tháp {th} · '+('tầng 6–24' if th=='East' else 'tầng 6–15'))
        for A,B,d,a in canh(main,6):
            if 120<math.degrees(a)%360<240 and d<22: bo_ong(A,B,d,a,Z0+1.5*H,zt,3)
        sau=affinity.scale(p,.5,.32); tum(M,sau,zt,XD,.3,3.4)
        # gian la tren mai: thanh ngang
        for A,B,d,a in canh(p,9):
            nx,ny=math.sin(a),-math.cos(a); S.hop((A[0]+B[0])/2-nx*1.6,(A[1]+B[1])/2-ny*1.6,zt+3.2,d-1,3.2,.25,XD,a,day=True)
            for k in range(int(d/4)): S.hop(A[0]+math.cos(a)*(2+k*4)-nx*.4,A[1]+math.sin(a)*(2+k*4)-ny*.4,zt+1.4,.25,.25,1.9,XD,a)
        # san vuon va ho boi tren de
        san=de.difference(P(f'Tháp {th} · '+cao[0][0]).buffer(1.5)).buffer(-1); g=max(getattr(san,'geoms',[san]),key=lambda q:q.area); r=affinity.scale(g.minimum_rotated_rectangle,.62,.34); 
        S.phang(g,zd+.05,CO); ho(M,r.intersection(g),zd+.1,TRANG,NUOC); rai_cay(M,g,16,rng,(3,5),zd,r.buffer(1)); 
        for k in range(8): 
            q=g.exterior.interpolate(k/8,normalized=True); M.dat('du',q.x*.8+g.centroid.x*.2,q.y*.8+g.centroid.y*.2,zd,k,1,1)
        # diem nhan cam: hoc san vuon
        for A,B,d,a in canh(main,9):
            if 120<math.degrees(a)%360<240 and d>=9:
                nx,ny=math.sin(a),-math.cos(a); mx,my=(A[0]+B[0])/2,(A[1]+B[1])/2
                S.hop(mx+nx*1.0,my+ny*1.0,zd+3.2,d*.96,2.2,.4,CAM,a,day=True); [S.hop(A[0]+math.cos(a)*t+nx*.9,A[1]+math.sin(a)*t+ny*.9,zd,.3,2,3.3,CAM,a) for t in np.linspace(.6,d-.6,4)]
                if th=='East': S.hop(mx+nx*.9,my+ny*.9,zt-.4,d,2,1.1,CAM,a,day=True)
    lo=ops.unary_union(de_p).convex_hull.buffer(7,join_style=2); hien=ops.unary_union(de_p); S.phang(lo.difference(hien),.08,DA); 
    hang_cay(M,LineString(lo.buffer(-1.5).exterior.coords),8,rng,(6,8.5),tranh=hien.buffer(2.5))
    for k in range(50):
        q=lo.exterior.interpolate(rng.random(),normalized=True); M.dat('nguoi',q.x*.98+lo.centroid.x*.02,q.y*.98+lo.centroid.y*.02,.1,k,1,int(rng.integers(1,9)))
    return M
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
    n=22
    ths=[]
    for ps in B:
        p=q(ps,d); ths.append(p)
        thap(M,p,z0,n,H,lambda i,k,nk,f,N,a:'oB' if (k+i)%2 else 'oC',3.3,SAN,TR,vien_cao=2.6,goc=TR)
        zt=z0+n*H
        for f in range(1,n+1): S.vach(p.buffer(.42,join_style=2),z0+f*H-.28,z0+f*H,TR,.95); 
        for A,Bq,l,a in canh(p,5):
            for k in range(int(l/5)): S.hop(A[0]+math.cos(a)*(2.5+k*5)+.0,A[1]+math.sin(a)*(2.5+k*5),zt+2.4,.5,.5,2.2,TR,a)
        v=p.buffer(.9,join_style=1); S.vach(v,zt+4.4,zt+5.5,TR); S.phang(v.difference(p.buffer(-1.7,join_style=2)),zt+5.5,TR); S.phang(v.difference(p.buffer(-1.7,join_style=2)),zt+4.4,TR,.6)
        for x,y in((150,300),(420,360),(445,480)) if ps is B[0] else ((290,900),(480,650),(500,760)): e=c(x+d[0],y+d[1]); S.hop(*e,zt,7,5,3.6,XAM,rad(12))
    # cau noi tren cao giua hai thap
    a,b=np.array(c(448+d[0],515+d[1])),np.array(c(462+d[0],590+d[1])); m=(a+b)/2; l=np.hypot(*(b-a)); g=math.atan2(*(b-a)[::-1]); zc=z0+18*H
    S.hop(*m,zc-1.2,l+3,5,1.4,XG,g,day=True); nn=np.array([-math.sin(g),math.cos(g)])
    for s in(-1,1): S.hop(*(m+nn*s*2.4),zc+.2,l+2,.1,1.2,LAN,g); S.hop(*(m+nn*s*1.6),zc+.2,l,.9,.7,HANG,g)
    che=ops.unary_union(ths)
    # ho boi, san the thao tren de
    w=orient(q([(262,400),(300,395),(330,470),(420,540),(400,600),(330,640),(312,630)],e_)).buffer(3).buffer(-1).difference(che.buffer(2)); ho(M,w,z0,TR,NUOC)
    for k in range(5): S.ong([(*c(314+20*math.cos(t)+k*3,466+34*math.sin(t)),z0+4*abs(math.sin(t*1.0+k*.1))) for t in np.linspace(0,math.pi,7)],.14,TR,4)
    v=q([(300,165),(505,105),(535,215),(330,232)],e_).buffer(-3); S.phang(v.difference(che.buffer(1)),z0+.06,vl('sanTT','#4c6b4c')); S.phang(q([(430,125),(505,105),(530,205),(460,215)],e_).buffer(-3).difference(che),z0+.08,CAM)
    t=q([(560,700),(650,670),(680,790),(590,815)],e_).buffer(-3).difference(che.buffer(2)); S.phang(t,z0+.06,CO)
    vt=de.buffer(-2).difference(che.buffer(2)).difference(w.buffer(2)).difference(v); rai_cay(M,vt,46,rng,(3,5.5),z0)
    for k in range(12): p=w.exterior.interpolate(k/12,normalized=True) if w.geom_type=='Polygon' else w.geoms[0].exterior.interpolate(k/12,normalized=True); M.dat('du',p.x,p.y,z0,k,1,128)
    # tuong nuoc mat tay
    A,Bq=np.array(c(225,360)),np.array(c(292,615)); m=(A+Bq)/2; g=math.atan2(*(Bq-A)[::-1]); nn=np.array([math.sin(g),-math.cos(g)]); nn=nn if np.dot(nn,m-[de.centroid.x,de.centroid.y])>0 else -nn
    S.hop(*(m+nn*1.0),.3,np.hypot(*(Bq-A)),1.0,z0+.2,vl('tuongDa','#6e7672'),g); S.hop(*(m+nn*1.6),7,4,.2,2.6,VANG,g); S.hop(*(m+nn*3.4),.0,np.hypot(*(Bq-A))+2,4,.5,TR,g); S.hop(*(m+nn*3.4),.4,np.hypot(*(Bq-A))+1,3.4,.15,NUOC,g)
    ngo=de.buffer(9,join_style=2); hang_cay(M,LineString(ngo.buffer(-3).exterior.coords),7,rng,(5,8))
    return M
def ten():
    M,vl=chung((-485.6,W(-439.1))); rng=np.random.default_rng(3); XO=12.2; T=truc(-492,-446,XO); R=lambda a,b,c,d:orient(Polygon([T(a,b),T(c,b),T(c,d),T(a,d)]))
    NAU=vl('nau','#9a6a4c'); KEM=vl('kem','#e2d6c4'); KINH=vl('kinh','#6d7d80',8); KA=vl('kinhAm','#d8bf8e',8); LAN=vl('lanCan','#93a5a4',1); XAM=vl('xam','#8f8377'); SAN=vl('sanMai','#a49a8c'); CO=vl('co','#5b7a3c',6); HANG=vl('hang','#3f5a2a',6); NUOC=vl('nuoc','#1fa3b8',3); DA=vl('da','#c3b8a6',4); SHOP=vl('shop','#ffffff',5); TOI=vl('toi','#40362e'); HOA=vl('hoa','#b05a7a',6)
    H=3.35; o_ban(M,'oB',4.0,H,KEM,KINH,KEM,LAN,1.5,KEM); o_ban(M,'oBA',4.0,H,KEM,KA,KEM,LAN,1.5,None,HANG); o_cua(M,'oC',4.0,H,KEM,KINH,XAM,.6,.4); L=o_kinh(M,'oK',4.0,H,KINH,XAM)
    S=M.p('than'); de_p=[]
    for s in(-1,1):                          # hai toa doi xung, giua la loi di va dai phun
        q=lambda a,b,c,d:R(*( (s*a,b,s*c,d) if s>0 else (s*c,b,s*a,d))); de=q(11,-34,84,30); de_p.append(de)
        de_shop(M,de,0,8,XAM,rng,SHOP,6,DA,NAU,NAU); S.vach(de.buffer(1.6,join_style=2),4.5,5,NAU); S.phang(de.buffer(1.6,join_style=2),5,NAU); S.phang(de.buffer(1.6,join_style=2),4.5,NAU,.6)
        # chu U mo ve bac, giat cap dau ngoai
        for f in range(8):
            g=0 if f<4 else 7*(f-3) if f<6 else 14; x1=80-g; u=ops.unary_union([q(14,-31,x1,-14),q(14,-31,30,25),q(x1-18,-31,x1,25 if f<6 else 14)]); z=8+f*H
            tren=None if f==7 else ops.unary_union([q(14,-31,80-(0 if f+1<4 else 7*(f-2) if f+1<6 else 14),-14),q(14,-31,30,25),q((80-(0 if f+1<4 else 7*(f-2) if f+1<6 else 14))-18,-31,(80-(0 if f+1<4 else 7*(f-2) if f+1<6 else 14)),25 if f+1<6 else 14)])
            thap(M,u,z,1,H,lambda i,k,nk,ff,n,a,f=f:'oK' if f==7 else 'oBA' if (k*5+f*3)%6==0 else 'oC' if (k+2*i)%4==3 else 'oB',4.0,DA)
            v=u.buffer(1.9,join_style=2); S.vach(v,z-.2,z+.22,NAU if f in(0,2,4,6,7) else KEM); S.phang(v.difference(u.buffer(-.2)),z+.22,KEM); S.phang(v,z-.2,NAU,.6)
            if tren is not None:
                b=u.difference(tren.buffer(1.5)).buffer(-.4); 
                if b.area>20: S.phang(b,z+H+.05,CO); rai_cay(M,b,int(b.area/16),rng,(2.2,3.6),z+H); [M.dat('buiCay',*p.exterior.interpolate(k/12,normalized=True).coords[0],z+H,k,1.2) for p in getattr(b,'geoms',[b]) if p.area>10 for k in range(12)]
        z=8+8*H; v=u.buffer(2.6,join_style=2); S.vach(v,z,z+.9,NAU); S.phang(v,z+.9,SAN); S.phang(v,z,NAU,.6); tum(M,q(20,-29,52,-17),z+.9,XAM,.4,2.6); 
        for k in range(12): S.hop(*T(s*(24+k*3),-23),z+4.2,.3,11,.4,NAU,rad(XO))
        w=q(38,-8,56,12); ho(M,w,8.05,KEM,NUOC); san=de.buffer(-1).difference(u.buffer(6)).difference(w.buffer(2)); S.phang(san,8.03,CO); rai_cay(M,san,14,rng,(3,5),8)
    hien=ops.unary_union(de_p); lo=R(-97,-51,97,39); S.phang(lo.difference(hien),.08,vl('coNen','#6d8a4a',6)); loi=ops.unary_union([R(-8,-51,8,39),R(-97,31.5,97,35),R(-97,-42,97,-36)]).difference(hien); S.phang(loi,.12,DA)
    ho(M,Point(T(0,-40)).buffer(4.5),.12,KEM,NUOC); 
    vuon=lo.difference(hien.buffer(2)).difference(loi.buffer(.5)); rai_cay(M,vuon,110,rng,(4.5,7.5)); 
    for k in range(60): q=vuon.representative_point(); u=rng.uniform(-94,94); v=rng.choice([rng.uniform(-51,-43),rng.uniform(36,38.5)]); p=T(u,v); M.dat('buiCay',*p,.1,k,rng.uniform(1,2)); 
    for k in range(10):
        a=R(-90+k*18,-50,-78+k*18,-45).difference(loi); S.khoi(a,.08,.6,HOA if k%2 else HANG,HOA if k%2 else HANG)
    hang_cay(M,LineString(lo.buffer(-1).exterior.coords),9,rng,(6,8))
    for k in range(50): M.dat('nguoi',*T(rng.uniform(-90,90),rng.uniform(31.5,35)) if k%2 else T(rng.uniform(-7,7),rng.uniform(-50,38)),.12,k,1,int(rng.integers(1,9)))
    return M
import os
HERE=os.path.dirname(os.path.abspath(__file__))
{'nest':nest,'glory':glory,'ten':ten}[AI]().xuat(ra)
