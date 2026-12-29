"""Orchard Heights (Sycamore): theo mat bang tang dien hinh (ty le khoa theo dien tich can), mat bang tien ich tang 4 va phoi canh chinh dien.
Cach dung: python3 orchard_heights.py tep.bin"""
from banve import *
import sys
K=.05443; X0,Y0=990,470; H=3.3; Z4=15.2; Z=lambda f:Z4 if f<=4 else Z4+3.5+H*(f-5)
q=lambda x,y:((x-X0)*K,(y-Y0)*K); guong=lambda x:2*X0-x
def dung():
    M=MoHinh((-752.7,W(2041.3))); caycoi(M); vl=M.vl; S=M.p('than'); rng=np.random.default_rng(8); B=BanVe(M,(-752.7,2041.3),52.9); F,PF=B.F,B.P
    TR=vl('trang','#e9e5dc'); XS=vl('xamSang','#c4beb4'); XN=vl('xamNau','#75675a'); XL=vl('xamLila','#aaa7ad'); DO=vl('doDat','#94361f'); DOD=vl('doDam','#742a19'); KINH=vl('kinh','#465564',8); KHUNG=vl('khung','#eceae5'); LAN=vl('lanCan','#6a7378',1); LAM=vl('lam','#4a4b4d'); SAN=vl('san','#dcd7cd'); MAI=vl('sanMai','#a79f93'); DEN=vl('den','#3a3330'); SHOP=vl('shop','#ffffff',5); HANG=vl('hang','#5b7a30',6); CO=vl('co','#5f8a3c',6); NUOC=vl('nuoc','#2392bd',3); DA=vl('da','#cfc8bb',4); KS=vl('kinhSanh','#a5bac3',1); COT=vl('cot','#8d8b88'); CAT=vl('cat','#cdb48a',4)
    mo_cua(M,'cs',.8,2.75,KINH,KHUNG); mo_cua(M,'csNho',1.45,2.2,KINH,KHUNG,False); mo_ban(M,'ban',H,KINH,XS,SAN,LAN,LAM); mo_cua(M,'csPH',.5,5.6,KINH,KHUNG); mo_ban(M,'banPH',H*2,KINH,XS,SAN,LAN,LAM)
    L=M.p('chau',nho=1); [L.ong([(0,0,0),(0,0,.5),(0,0,1.1)],[.3,.45,.4],TR,8)]; L.hop(0,0,1.05,.55,.55,.7,HANG)
    trai=[(990,22+3),(977,25),(977,156),(890,156),(890,195),(741,195),(741,25),(714,25),(714,156),(628,156),(628,195),(352,195),(352,153),(302,153),(302,25)]
    tr=[(45,196),(45,47),(112,47),(112,22),(229,22),(229,195),(352,195),(352,153),(302,153),(302,25),(714,25),(714,156),(628,156),(628,195),(741,195),(741,25),(977,25),(977,156),(890,156),(890,195),(990,195)]
    du=[(990,402),(859,402),(859,313),(822,313),(822,233),(741,233),(741,276),(795,276),(795,404),(611,404),(611,381),(560,381),(560,404),(379,404),(379,279),(433,279),(433,233),(337,233),(337,528),(230,528),(230,608),(272,608),(272,558),(400,558),(400,739),(356,739),(356,780),(409,780),(409,910),(173,910),(173,767),(21,767),(21,408),(148,408),(148,460),(192,460),(192,348),(148,348),(148,380),(21,380),(21,196)]
    V=tr[:-1]+[(guong(x),y) for x,y in tr[:-1][::-1]]+[(guong(x),y) for x,y in du[1:][::-1]]+du[1:]; V=[q(*p) for p in V]
    bn=[(112,22,229,47,'y-'),(418,25,480,50,'y-'),(483,25,545,50,'y-'),(745,25,803,50,'y-'),(497,378,556,404,'y+'),(611,378,668,404,'y+'),(865,376,928,402,'y+'),(21,204,46,260,'x-'),(21,525,46,585,'x-'),(21,590,46,648,'x-'),(375,675,400,735,'x+'),(176,885,234,910,'y+')]
    cu=[*[(a,25,b,'y-') for a,b in((330,40),(390,42),(572,35),(630,40),(683,45),(830,40),(888,38),(945,40))],*[(a,y,b,'y+') for a,y,b in((409,404,42),(467,404,45),(702,404,45),(762,404,45),(960,402,50),(264,910,40),(320,910,46),(377,910,45))],*[(21,a,b,'x-') for a,b in((291,42),(348,46),(437,45),(495,40),(676,42),(736,46))],*[(45,a,b,'x-') for a,b in((85,48),(155,48))],(400,587,45,'x+'),(400,645,40,'x+'),(409,803,14,'x+'),(409,860,14,'x+'),(302,95,14,'x-'),(714,130,14,'x+'),(741,130,14,'x-'),(977,130,14,'x+'),(379,330,14,'x-'),(795,300,14,'x+'),(229,120,14,'x+'),(822,280,14,'x-'),(173,848,60,'x-')]
    dao={'x-':'x+','x+':'x-','y+':'y+','y-':'y-'}
    ban=[]; cua=[]
    for x0,y0,x1,y1,h in bn: a,b=q(x0,y0),q(x1,y1); ban.append((*a,*b,h)); a,b=q(guong(x1),y0),q(guong(x0),y1); ban.append((*a,*b,dao[h]))
    for x,y,w,h in cu: cua+=[(*q(x,y),w*K,h),(*q(guong(x),y),w*K,dao[h])]
    P=PF(V); T,o=B.khoet(V,ban); print('dien tich tang',round(P.area))
    tang=[*range(5,23)]
    for p,w,s,a,h in o: [M.dat('ban',*p,Z(f),a,(w,s,1)) for f in tang]; M.dat('banPH',*p,Z(23),a,(w,s,1))
    B.cua(cua,'cs',tang,Z,'csNho'); B.cua([c for c in cua if c[2]>1],'csPH',[23],Z)
    sau=[c for c in cua if c[1]<q(0,300)[1]]; B.cua(sau,'cs',[4],Z,'csNho'); [M.dat('ban',*p,Z(4),a,(w,s,1)) for p,w,s,a,h in o if B.nguoc(p)[1]<q(0,480)[1]]
    # tuong: mau theo mat
    def mau(m,h):
        x,y=B.nguoc(m); X=x/K+X0; Y=y/K+Y0; X=min(X,guong(X))
        if h=='y+': return XS if Y>850 else XN if X<590 else XL if X>800 else XS
        if h in('x+','x-') and X<420 and Y>540 and X>350: return XN
        if h in('x+','x-') and 220<X<1000 and Y<420: return DO
        return XS
    for A,b,d,a in canh(T,.02):
        m=((A[0]+b[0])/2,(A[1]+b[1])/2); S.tu((*A,Z4),(*b,Z4),(*b,Z(25)),(*A,Z(25)),mau(m,B.huong(a)))
    zt=Z(25); S.phang(P,zt,MAI)
    for A,b,d,a in canh(P,1.2):
        ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; at=lambda t,o_=.1:(A[0]+ux*t+nx*o_,A[1]+uy*t+ny*o_); m=at(d/2); h=B.huong(a); x,y=B.nguoc(m); X=min(x/K+X0,guong(x/K+X0)); Y=y/K+Y0
        if P.contains(Point(*at(d/2,2.6))): continue
        vien=TR if mau(m,h) not in(XN,DO) else DO; n=max(1,round(d/2.9)); lon=d>4.5
        for f in range(5,24): S.hop(*at(d/2,.08),Z(f)-.2,d,.42 if lon else .25,.2,vien,a,day=lon)
        # vach dung: do o dau canh, trang giua cac o
        for t in((.2,d-.2) if d>2 else ()): S.hop(*at(t,.1),Z(5)-.4,.5,.62,zt-Z(5)+.4,DO if lon or mau(m,h)==DO else vien,a)
        if lon:
            cs=sorted(t for t in ((B.F((c[0],c[1]))[0]-A[0])*ux+(B.F((c[0],c[1]))[1]-A[1])*uy for c in cua if P.exterior.distance(Point(B.F((c[0],c[1]))))<.3 and abs((B.F((c[0],c[1]))[0]-A[0])*nx+(B.F((c[0],c[1]))[1]-A[1])*ny)<.3) if 0<t<d)
            ds=[(u+v)/2 for u,v in zip(cs,cs[1:]) if v-u>1.6]
            for t in ds: S.hop(*at(t,.12),Z(5)-.4,.22,.5,zt-Z(5)+.4,vien,a)
        S.hop(*at(d/2,.12),zt-.3,d+.5,.7,.6,DO,a,day=True)
        noi=(Y>540 and X<420) or X>735                            # vom cuon: hai canh truoc va khoi giua
        if noi and d>4: vom(S,at(0,0),a,d,zt+.3,4.6 if Y>540 else 4.2,DO,.7,6.4)
        else: S.hop(*at(d/2,-.1),zt+.2,d,.35,1.5,DO,a)
    for a0,b0,c0,d0 in((230,240,337,525),(560,240,611,330)):
        for s in(0,1): x0,x1=(a0,c0) if not s else (guong(c0),guong(a0)); S.khoi(PF([q(x0,b0),q(x1,b0),q(x1,d0),q(x0,d0)]),zt,zt+(5 if a0==230 else 3.4),XN,MAI)
    R=lambda x0,y0,x1,y1,r=0:PF([q(x0,y0),q(x1,y0),q(x1,y1),q(x0,y1)]).buffer(-r).buffer(r)
    vm=P.buffer(-1.8); rai_cay(M,vm.intersection(ops.unary_union([R(173,560,409,910),R(1571,560,1807,910),R(800,30,1180,402)])),46,rng,(2.5,4.6),zt)
    # vuon tren khong moi 4 tang: hai canh ngoai va khe thong gio phia noi khu
    for s in(0,1):
        X=(lambda x:x) if not s else guong
        for i,f in enumerate(range(5,24,4)):
            g=PF([q(X(x),y) for x,y in((45,790),(176,790),(176,905),(45,905))]).buffer(-1.4).buffer(1.4).union(PF([q(X(x),y) for x,y in((120,790),(176,790),(176,905),(120,905))]))
            z=Z(f)-.35; S.khoi(g,z,z+.5,TR,DA); S.phang(g,z,TR,.8); S.vach(g.buffer(-.15),z+.5,z+1.5,LAN); S.vach(g.buffer(.12),z+.2,z+.8,HANG)
            for x,y,c in((85,825,5.5),(70,880,4.2),(125,872,6.4)): M.dat('cay2' if x>80 else 'cay',*F(q(X(x),y)),z+.5,f+x,c)
            g=PF([q(X(x),y) for x,y in((229,70),(262,70),(262,195),(229,195))]); S.khoi(g,z,z+.5,TR,CO); M.dat('cay',*F(q(X(246),110)),z+.5,f,4.6); M.dat('buiCay',*F(q(X(246),160)),z+.5,f,1.3)
        S.hop(*F(q(X(62),845)),Z4,.9,.9,Z(21)-Z4,COT,B.g)
    # ---- de: hai tang xe thoang, dai do luon, chau cay trang, day leo
    lm=lambda x,y:((x-749)*.138,(y-273.5)*.138); de=[lm(364,97),lm(1134,97),lm(1138,101),lm(1138,448),lm(1134,453)]
    for t in np.linspace(0,1,25): x=1080-(1080-418)*t; de.append(lm(x,455-24*math.exp(-((x-749)/42)**4)))
    de+=[lm(364,453),lm(360,448),lm(360,101)]; D=PF(de); S.phang(D,Z4-.05,DA); lo_=D.buffer(-1.6)
    S.vach(D.buffer(-2.2),0,Z4-1,DEN,.75)
    for A,b,d,a in canh(D.buffer(-1.7,join_style=2),3):
        n=max(1,round(d/7)); [S.hop(A[0]+(b[0]-A[0])*k/n,A[1]+(b[1]-A[1])*k/n,0,.9,.9,Z4-1,XN,a) for k in range(n)]
        for k in range(n): u0,v0,u1,v1=shop(int(rng.integers(0,8))); at=lambda t,o_=.1:(A[0]+(b[0]-A[0])*t/d+math.sin(a)*o_,A[1]+(b[1]-A[1])*t/d-math.cos(a)*o_); w=d/n; S.tu((*at(k*w+.6),.3),(*at((k+1)*w-.6),.3),(*at((k+1)*w-.6),4),(*at(k*w+.6),4),SHOP,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)])
    for za,zb,ra in((5.0,6.9,.5),(8.9,10.6,.25),(12.4,14.9,0)):
        g=D.buffer(-ra,join_style=1); S.vach(g,za+.25,zb,DO); S.vach(g.buffer(.18),za,za+.28,TR); S.phang(g.buffer(.18),za,TR,.6); S.phang(g.buffer(.18).difference(g.buffer(-1.5)),za+.28,TR); S.phang(g.difference(g.buffer(-.35)),zb,TR)
        if za>12: S.vach(g.buffer(.15),13.5,13.75,TR); S.vach(g.buffer(.3),14.5,15.35,HANG); S.phang(g.buffer(.3).difference(g.buffer(-.8)),15.35,HANG); S.vach(g.buffer(-.9),15.2,16.4,LAN)
        else:
            C=LineString(g.buffer(.45).exterior.coords)
            for k in range(int(C.length/14)):
                for j in range(4):
                    p=C.interpolate(k*14+j*1.5+za%5); 
                    if k%3!=2: M.dat('chau',p.x,p.y,za+.3,0,1.15)
                if k%3==2: e=[C.interpolate(k*14+j*2) for j in range(5)]; g2=LineString(e).buffer(.55); S.khoi(g2,za+.3,za+1.7,HANG)
    # ---- san tang 4
    L4=lambda pts:PF([lm(*p) for p in pts]); em=lambda g,r=1.5:g.buffer(-r).buffer(2*r).buffer(-r)
    hb=em(L4([(585,262),(640,272),(700,262),(800,264),(860,272),(940,260),(952,300),(935,345),(860,350),(800,340),(700,342),(600,348),(562,312)]),1.2); ho(M,hb,Z4,DA,NUOC)
    xanh=[em(L4(p)) for p in([(560,365),(690,355),(700,385),(640,400),(570,392)],[(570,398),(690,392),(700,410),(660,428),(580,428)],[(795,370),(860,362),(868,400),(850,430),(800,415)],[(868,378),(930,370),(942,405),(925,428),(870,425)],[(500,190),(570,190),(570,245),(505,240)],[(925,190),(990,190),(985,255),(930,250)],[(380,398),(520,398),(520,440),(380,440)],[(1075,400),(1125,400),(1125,440),(1075,440)])]
    ngoai=D.buffer(-1.2).difference(P.buffer(.8)).difference(hb.buffer(1)); X=ops.unary_union(xanh).intersection(ngoai); S.khoi(X,Z4,Z4+.35,DA,CO); rai_cay(M,ngoai.difference(X.buffer(-3)).intersection(D.buffer(-1.2).difference(D.buffer(-7)).union(hb.buffer(5))),70,rng,(3,6.5),Z4); rai_cay(M,ngoai,60,rng,(.8,1.3),Z4,ten=('buiCay',))
    ho(M,xanh[0].buffer(-1.2),Z4+.36,DA,NUOC)
    for (x,y),r,c in(((640,380),6.5,4.2),((705,398),4.8,3.2),((800,385),6.2,4.0),((880,395),5,3.3)):   # vo so trang uon cong
        p=F(lm(x,y)); G=[]
        for u in np.linspace(.12,1,8): G.append([(p[0]+r*u*math.cos(v),p[1]+r*u*math.sin(v),Z4+.3+c*(1-u**5*(.55+.45*math.cos(3*v)))) for v in np.linspace(0,TAU,37)[:-1]])
        S.luoi(G,TR,kin=True); S.luoi([g[::-1] for g in G],TR,.8,kin=True)
    for V_ in([(173,560),(400,560),(400,900),(173,900)],[(1580,560),(1807,560),(1807,900),(1580,900)]):
        g=PF([q(*p) for p in V_]).intersection(P.buffer(-.4)); S.vach(g,Z4,Z(5)-.4,KS)
    for k in range(9): M.dat('du',*F(lm(620+k*34,254 if k%2 else 352)),Z4,k,1,0 if k%2 else 128)
    # ---- via he
    lo=B.P([(-68,-27.8),(68,-27.8),(68,27.8),(-68,27.8)]).buffer(-3).buffer(3); S.phang(lo.difference(D.buffer(-3)),.1,DA); g=lo.buffer(-.5).difference(lo.buffer(-2.6)).difference(B.P([(-60,20),(60,20),(60,30),(-60,30)])); S.khoi(g,.1,.45,DA,CO); hang_cay(M,LineString(lo.buffer(-1.7).exterior.coords),8,rng,(6,8.5),.3)
    for k in range(20): M.dat('nguoi',*F((rng.uniform(-55,55),rng.uniform(25.4,27))),.12,k,1,int(rng.integers(1,9)))
    M.PA,M.de=P,D; return M
if __name__=='__main__': dung().xuat(sys.argv[1])
