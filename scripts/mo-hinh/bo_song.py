"""Hai bo song Sai Gon: bon cay cau, cong vien ven song, quang truong trung tam, trung tam hanh chinh va ho trung tam.
Toa do doc tren anh ve tinh Esri z18, he sa ban Thu Thiem: X dong, Y bac (met). Phan chua xay dung theo phuong an cong bo, vi tri uoc theo ranh lo.
Cach dung: python3 bo_song.py <cum> tep.bin   |   python3 bo_song.py khoi   (in tam, ban kinh tung cum)"""
from empire import *
from scipy.interpolate import splprep,splev
import os,subprocess
rngs=np.random.default_rng
def cong(P,n=60,kin=False,s=0):
    """duong cong tron qua cac diem"""
    A=np.array(P,float); 
    if kin: A=np.r_[A,A[:1]]
    k=min(3,len(A)-1); t,_=splprep(A.T,s=s,per=kin,k=k); return np.array(splev(np.linspace(0,1,n+(1 if kin else 0)),t)).T
def vung(P,n=80,kin=True): return orient(Polygon(cong(P,n,True)).buffer(0))
def lo(*P): return orient(Polygon(P).buffer(0))
def cn_(x,y,w,h,g=0): return orient(affinity.translate(affinity.rotate(hb(-w/2,-h/2,w/2,h/2),g,origin=(0,0)),x,y))
def tron(x,y,r,n=24): return orient(Point(x,y).buffer(r,n))
def duong(P,w,n=60): return LineString(cong(P,n)).buffer(w/2,cap_style=2)
def mo(tam,ti=.02):
    M=MoHinh(tam,ti); caycoi(M); T=nen(M,0); vl=M.vl; S=M.p('than')
    if NUONG: S.nen=[]
    T['NUOC']=vl('nuocSong','#2f7d98',3)
    T.update(BT=vl('beTong','#c9c5bc'),NHUA=vl('nhua','#4a4c4e'),VACH=vl('vachKe','#e9e7df'),TRANG=vl('thepTrang','#eceeee'),GACH=vl('gachDat','#b27f58',4),LAT=vl('latSang','#d3ccbe',4),GO3=vl('goSan','#a8794e',7),HOA=vl('hoaVang','#c9a227',6),HOA2=vl('hoaHong','#b56a7d',6),DO=vl('do','#c8202a'),VANG=vl('vang','#f2c21c'),NGOI=vl('ngoi','#a4492e'),KEM=vl('tuongKem','#e3d3ae'),XAM2=vl('xamNhat','#a9adad'))
    S.nuoc=(T['NUOC'],T['NUOC']); return M,T,S,rngs(3)
def phap(P):
    P=np.asarray(P,float); t=np.gradient(P[:,:2],axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; return np.c_[-t[:,1],t[:,0]]
def dam(S,P,a,b,day,tren,canh_,duoi=None):
    """ban mat cau theo duong 3 chieu P, tu lech a den lech b (met, trai duong), day (met, so hoac mang)"""
    P=np.asarray(P,float); N=phap(P); day=np.broadcast_to(day,(len(P),)); A=np.c_[P[:,:2]+N*a,P[:,2]]; B=np.c_[P[:,:2]+N*b,P[:,2]]; A2=A-np.c_[0*day,0*day,day]; B2=B-np.c_[0*day,0*day,day]
    S.luoi([A,B],tren); S.luoi([A2,A],canh_,.9); S.luoi([B,B2],canh_,.9); S.luoi([B2,A2],duoi if duoi is not None else canh_,.6)
def lan_can(S,P,a,mat,h=1.1,day=.12):
    P=np.asarray(P,float); N=phap(P); A=np.c_[P[:,:2]+N*a,P[:,2]]; S.luoi([A+[0,0,0],A+[0,0,h]],mat); 
def tai(P,s):
    """diem va huong tai vi tri s (0..1)"""
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1))]; q=s*d[-1]; p=np.array([np.interp(q,d,P[:,k]) for k in range(3)]); e=np.array([np.interp(min(d[-1],q+1),d,P[:,k])-np.interp(max(0,q-1),d,P[:,k]) for k in(0,1)]); return p,math.atan2(e[1],e[0]),d[-1]
def xe_den(M,P,lan,buoc_den=32,mep=None,xe=30,rng=None):
    """den duong hai ben, xe tren cac lan"""
    _,_,L=tai(P,0)
    if mep:
        for k in range(int(L/buoc_den)):
            p,a,_=tai(P,(k+.5)*buoc_den/L)
            for m in mep: M.dat('den',p[0]-math.sin(a)*m,p[1]+math.cos(a)*m,p[2],a+(-math.pi/2 if m>0 else math.pi/2))
    for k in range(xe):
        p,a,_=tai(P,rng.uniform(.02,.98)); m=lan[k%len(lan)]; M.dat('xe',p[0]-math.sin(a)*m,p[1]+math.cos(a)*m,p[2]+.05,a+(math.pi if m>0 else 0),mau=int(rng.integers(0,16)))
def vach_ke(S,P,a,mat,buoc=9,dai=4,w=.18):
    _,_,L=tai(P,0)
    for k in range(int(L/buoc)):
        p,g,_=tai(P,(k+.5)*buoc/L); S.phang(cn_(p[0]-math.sin(g)*a,p[1]+math.cos(g)*a,dai,w,math.degrees(g)),p[2]+.06,mat)
def bong_ng(M,vung_,n,rng,z=.1):
    x0,y0,x1,y1=vung_.bounds; d=0
    for _ in range(n*30):
        p=Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
        if vung_.contains(p): M.dat('nguoi',p.x,p.y,z,rng.uniform(0,6),1,int(rng.integers(0,16))); d+=1
        if d>=n: break
def den_doc(M,P,buoc,a=0):
    L=LineString(P)
    for k in range(int(L.length/buoc)): p=L.interpolate((k+.5)*buoc); M.dat('den',p.x,p.y,.05,a+k*.0,.62)
def thuyen(M,x,y,g,L=38,ten='thuyen'):
    if ten not in M.phan:
        vl=M.vl; K=M.p(ten); q=[(-.5,-.11),(.28,-.11),(.42,-.06),(.5,0),(.42,.06),(.28,.11),(-.5,.11)]; P=lo(*[(a*38,b*38) for a,b in q])
        K.vach(P,0,2.2,vl('voTau','#f2f3f3')); K.phang(P,2.2,vl('goSan','#a8794e',7)); K.khoi(cn_(-2,0,22,5.6),2.2,4.8,vl('kinhTau','#33424d',1),vl('voTau')); K.khoi(cn_(-4,0,13,4.6),4.8,7,vl('kinhTau'),vl('voTau')); K.khoi(P.buffer(.12),0,.7,vl('sonTau','#27566e'))
    M.dat(ten,x,y,0,g,L/38)
def mai_do(S,x,y,w,h,g,z0,z1,tuong,ngoi,cua=None):
    """nha mai ho"""
    P=cn_(x,y,w,h,g); S.vach(P,0,z0,tuong,1,.75); c,s=math.cos(rad(g)),math.sin(rad(g)); f=lambda u,v,z:(x+u*c-v*s,y+u*s+v*c,z); a,b=w/2+1,h/2+1; r=max(0,a-b)
    S.tu(f(-a,-b,z0),f(a,-b,z0),f(r,0,z1),f(-r,0,z1),ngoi); S.tu(f(a,b,z0),f(-a,b,z0),f(-r,0,z1),f(r,0,z1),ngoi); S.i+=[(o:=S.dinh([f(a,-b,z0),f(a,b,z0),f(r,0,z1)],ngoi)),o+1,o+2]; S.i+=[(o:=S.dinh([f(-a,b,z0),f(-a,-b,z0),f(-r,0,z1)],ngoi)),o+1,o+2]
# ================================================================ CAU
TT1=[(26,1850),(60,1760),(110,1650),(166,1540),(221,1430),(277,1320),(333,1208),(388,1098),(430,1015)]
def cau_tt1():
    """Cau Thu Thiem (Thu Thiem 1), hien trang"""
    M,T,S,rng=mo((228,1430),.03); P=cong(TT1,90); s=np.linspace(0,1,90); z=15.5*np.clip(np.sin(math.pi*np.clip((s-.02)/.96,0,1)),0,1)**.72; P=np.c_[P,z+.15]
    tru=[.12,.2,.28,.375,.60,.70,.78,.86]; lon=[.375,.60]; day=1.9+sum(2.6*np.exp(-((s-q)/.035)**2) for q in lon)
    dam(S,P,-14,14,day,T['NHUA'],T['BT']); 
    for a in(-14,14): dam(S,P+[0,0,.35],a-(.9 if a>0 else -.9)*1.6,a,.5,T['LAT'],T['BT']); lan_can(S,P+[0,0,.35],a,T['LAN'])
    dam(S,P+[0,0,.4],-.6,.6,.4,T['BT'],T['BT']); [vach_ke(S,P,a,T['VACH']) for a in(-9.2,-5,5,9.2)]
    for q in tru:
        p,a,_=tai(P,q); h=p[2]-1.8
        if h<2: continue
        for o in(-8,8): S.hop(p[0]-math.sin(a)*o,p[1]+math.cos(a)*o,-1,2.6,5,h+1,T['BT'],a)
        if q in lon: S.khoi(cn_(p[0],p[1],9,34,math.degrees(a)),-1,2.2,T['BT'])
    xe_den(M,P,(-11,-7,-3,3,7,11),34,(-12.6,12.6),46,rng); return M
BS=[(-1100,1035),(-1000,957),(-950,920),(-900,885),(-800,827),(-702,769),(-600,711),(-500,655),(-420,610)]
def cau_bs():
    """Cau Ba Son, thap nghieng ve phia Thu Thiem, cao 113 m"""
    M,T,S,rng=mo((-760,810),.03); P=cong(BS,110); s=np.linspace(0,1,110); z=15*np.clip(np.interp(s,[0,.08,.3,.5,.72,.95,1],[0,.12,.86,1,.86,.12,0]),0,1); P=np.c_[P,z+.15]
    dam(S,P,-13.7,13.7,2.6,T['NHUA'],T['TRANG'],T['BT']); 
    for a in(-13.7,13.7): dam(S,P+[0,0,.3],a-math.copysign(2.4,a),a,.45,T['LAT'],T['TRANG']); lan_can(S,P+[0,0,.3],a,T['LAN'])
    dam(S,P+[0,0,.35],-.8,.8,.4,T['BT'],T['BT']); [vach_ke(S,P,a,T['VACH']) for a in(-8.6,-4.8,4.8,8.6)]
    D=[LineString(P[:,:2]).project(Point(x,y))/LineString(P[:,:2]).length for x,y in((-702,769),(-895,882),(-613,718))]; st,sw,se=D
    p0,a,L=tai(P,st); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); H=113
    truc_=lambda h,b:np.r_[p0[:2]+u*(27*(max(h,0)/H)**2.1-3*math.sin(math.pi*max(h,0)/H))+v*b,h]
    hs=np.linspace(-2,H,34)
    for k in(-1,1):                                    # hai chan thap khum lai o dinh
        S.ong([truc_(h,k*16.5*max(0,1-(max(h,0)/H)**2.6)**.8) for h in hs],[3.4-1.9*max(h,0)/H for h in hs],T['BT'],8)
    S.khoi(tron(*(p0[:2]),21).intersection(cn_(p0[0],p0[1],24,44,math.degrees(a))),-1.5,2.4,T['BT'])
    for k in(-1,1):
        for i in range(28):                           # 56 bo day vang
            h=46+(H-52)*(i%14)/13.; b=k*16.5*max(0,1-(h/H)**2.6)**.8; tren=truc_(h,b)
            q=st+(sw-st)*(.12+.86*(i%14)/13.) if i<14 else st+(se-st)*(.18+.8*(i%14)/13.); d,g_,_=tai(P,q); S.ong([tren,(d[0]-math.sin(g_)*k*11.6,d[1]+math.cos(g_)*k*11.6,d[2]+.5)],.13,T['TRANG'],3)
    for q in(.1,.17,.24,sw,.8,.86,.92):
        p,g_,_=tai(P,q); h=p[2]-2.5
        if h>2: [S.hop(p[0]-math.sin(g_)*o,p[1]+math.cos(g_)*o,-1,2.4,4,h+1,T['BT'],g_) for o in(-7,7)]
    R=cong([(-905,879),(-926,880),(-945,868),(-957,838),(-966,800),(-982,735),(-1000,660)],40); R=np.c_[R,np.linspace(13.2,.2,40)]; dam(S,R,-4.6,4.6,1.5,T['NHUA'],T['TRANG']); [lan_can(S,R,o,T['BT'],.9) for o in(-4.6,4.6)]
    for q in(.15,.32,.48,.64): p,g_,_=tai(R,q); S.hop(p[0],p[1],-1,1.8,3,p[2],T['BT'],g_)
    xe_den(M,P,(-10.5,-6.7,-2.9,2.9,6.7,10.5),34,None,44,rng); return M
TC1,TC2=(-1035,157),(-849,171)
def cau_db():
    """Cau di bo hinh la dua nuoc: ba vom thep, nhip chinh 187 m, duong dan hai bo"""
    M,T,S,rng=mo((-930,140),.02); A,B=np.array(TC1,float),np.array(TC2,float); L=np.linalg.norm(B-A); u=(B-A)/L; v=np.array([-u[1],u[0]]); TR=T['TRANG']; GH=M.vl('gachHong','#c08a66',4)
    n=61; t=np.linspace(0,1,n); f=lambda q,o,z:(*(A+u*L*q+v*o),z)
    rong=lambda q:15*math.sin(math.pi*min(max(q,0),1))**.62; zb=lambda q:6.5+29*4*q*(1-q); zs=lambda q:5+36*4*q*(1-q)-2.5*math.sin(2*math.pi*q)
    song_=[f(q,0,zs(q)) for q in t]; bien={k:[f(q,k*rong(q),zb(q)*.80) for q in t] for k in(-1,1)}
    S.ong(song_,1.0,TR,8); [S.ong(bien[k],1.05,TR,8) for k in(-1,1)]
    for i in range(3,n-3,1):                           # gan la
        for k in(-1,1):
            a_,b_=np.array(song_[i]),np.array(bien[k][min(n-1,i+(1 if i<n/2 else -1))]); m=(a_+b_)/2+[0,0,2.2]; S.ong([a_,(a_+m)/2+[0,0,.7],m,(m+b_)/2+[0,0,.5],b_],.2,TR,4)
    zd=lambda q:8.6+5.2*math.sin(math.pi*q)
    D=[f(q,0,zd(q)) for q in t]; dam(S,D,-5,5,.9,GH,TR); [lan_can(S,D,o,T['LAN'],1.2) for o in(-5,5)]
    for i in range(6,n-6,3): [S.ong([bien[k][i],f(t[i],k*4.9,zd(t[i]))],.06,TR,3) for k in(-1,1)]
    for q,c in((0,A),(1,B)):                           # chan vom xoe
        for k in(-1,1): S.ong([f(q,0,4.8),f(q+(-.07 if q==0 else .07),k*8,.5)],[1.2,.8],TR,6)
        S.khoi(cn_(*(c+u*(6 if q else -6)),20 if q else 14,34 if q else 24,math.degrees(math.atan2(u[1],u[0]))),-1,1.1,T['BT'])
    # bo Thu Thiem: hai nhanh doc roi nhap lai, vuot duong Nguyen Thien Thanh
    for o in(8.5,-8.5):
        E=cong([(*B,),(-822,173+o*.8),(-792,176+o),(-764,177+o*.6),(-742,177),(-716,176),(-688,172)],40); E=np.c_[E,np.interp(np.linspace(0,1,40),[0,.6,.82,1],[8.6,7.6,6.8,.3])]; dam(S,E,-2.9,2.9,.7,GH,TR); [lan_can(S,E,w,T['LAN'],1.15) for w in(-2.9,2.9)]
        for q in(.2,.38,.55,.8): p,a,_=tai(E,q); S.ong([(p[0],p[1],0),(p[0],p[1],p[2]-.6)],.55,TR,6)
    # ben Bach Dang: san tron trong duong doc, xoan oc, cau thang
    E=cong([(*A,),(-1050,166),(-1068,170),(-1079,158),(-1077,135),(-1066,112),(-1055,88),(-1053,55),(-1062,20),(-1078,-12),(-1090,-38)],70); E=np.c_[E,np.interp(np.linspace(0,1,70),[0,.3,1],[8.6,7.2,.2])]; dam(S,E,-3.6,3.6,.8,GH,TR); [lan_can(S,E,w,T['LAN'],1.15) for w in(-3.6,3.6)]
    for q in np.arange(.08,.86,.075): p,a,_=tai(E,q); S.ong([(p[0],p[1],0),(p[0],p[1],p[2]-.6)],.45,TR,6)
    san=vung([(-1042,152),(-1052,161),(-1067,163),(-1073,152),(-1070,134),(-1060,122),(-1048,126),(-1042,138)]); S.khoi(san,6,6.7,TR,T['LAT']); S.vach(san.buffer(-.2),6.7,7.8,T['LAN']); M.dat('cay',-1056,142,6.7,0,8); [S.ong([(x,y,0),(x,y,6)],.7,TR,6) for x,y in((-1050,150),(-1064,152),(-1060,132),(-1050,134))]
    r=[(6+13*q/40)*(1) for q in range(41)]; X=np.array([(-1052+r[i]*math.cos(-1.2+i*.17),203+r[i]*.85*math.sin(-1.2+i*.17),6.6-.0*i) for i in range(41)]); dam(S,X,-3.2,3.2,.6,T['LAT'],TR); lan_can(S,X,-3.2,T['LAN']); [S.ong([(*X[i][:2],0),(*X[i][:2],6)],.4,TR,5) for i in range(2,40,8)]
    for k in range(18): S.hop(-1060-k*.55,182+k*.05,6.4-k*.36,.6,5,.3,T['BT'])
    for k in range(90): 
        q=rng.uniform(.02,.98); p=f(q,rng.uniform(-3.5,3.5),zd(q)); M.dat('nguoi',*p,rng.uniform(0,6),1,int(rng.integers(0,16)))
    thuyen(M,-960,60,1.45,44); thuyen(M,-925,250,-1.6,34); return M
T4=[(1052,-560),(1072,-760),(1052,-900),(1026,-1020),(1034,-1160),(1048,-1300),(1070,-1460),(1108,-1610),(1165,-1720),(1212,-1830),(1240,-1960),(1282,-2110)]
def cau_tt4():
    """Cau Thu Thiem 4, phuong an trung tuyen: ba nhip vom thep, vom chinh hai suon bat cheo"""
    M,T,S,rng=mo((1090,-1420),.04); P=cong(T4,140); s=np.linspace(0,1,140); z=17.5*np.interp(s,[0,.05,.32,.45,.62,.70,.95,1],[0,.03,.86,1,1,.9,.03,0]); P=np.c_[P,z+.15]; TR=T['TRANG']
    for a,b in((4.2,20),(-20,-4.2)): dam(S,P,a,b,2.4,T['NHUA'],T['BT']); [lan_can(S,P,o,T['BT'],.9) for o in(a,b)]; m=(a+b)/2; [vach_ke(S,P,m+o,T['VACH']) for o in(-3.2,.6)]; e=b if b>10 else a; dam(S,P+[0,0,.3],e-math.copysign(2.6,e),e,.4,T['LAT'],T['BT']); lan_can(S,P+[0,0,.3],e,T['LAN'])
    LS=LineString(P[:,:2]); g0=lambda y:LS.project(min((Point(*q) for q in P[:,:2]),key=lambda q:abs(q.y-y)))/LS.length; nut=[g0(y) for y in(-1262,-1328,-1520,-1628)]       # chan vom tu bac xuong nam
    for q in nut[1:3]:
        p,a,_=tai(P,q); S.khoi(cn_(p[0],p[1],10,44,math.degrees(a)),-1,2.5,T['BT'])
        for o in(-1,1): S.ong([(p[0]-math.sin(a)*o*4,p[1]+math.cos(a)*o*4,2),(p[0]-math.sin(a)*o*13,p[1]+math.cos(a)*o*13,p[2]-2.2)],[2.6,3.4],T['BT'],6)
    def vom(q0,q1,H,lech,rong,r0,cap=True,rr=1.6):
        n=46; K=[]
        for i in range(n):
            t=i/(n-1); p,a,_=tai(P,q0+(q1-q0)*t); e=math.log(.5)/math.log(lech); h=H*math.sin(math.pi*t**e)**.86; o=rong*math.sin(math.pi*t); K.append((p[0]-math.sin(a)*o,p[1]+math.cos(a)*o,p[2]-1+h))
        S.ong(K,[rr*(1.25-.35*math.sin(math.pi*i/(n-1))) for i in range(n)],TR,8)
        if cap:
            for i in range(5,n-5,2): t=i/(n-1); p,a,_=tai(P,q0+(q1-q0)*t); o=4.0*(1 if rong>=0 else -1); S.ong([K[i],(p[0]-math.sin(a)*o,p[1]+math.cos(a)*o,p[2]+.3)],.12,T['TRANG'],3)
        return K
    vom(nut[0],nut[1],15,.5,0,1,rr=1.2); vom(nut[1],nut[2],52,.36,7,1); vom(nut[1],nut[2],52,.64,-7,1); vom(nut[2],nut[3],25,.5,0,1,rr=1.4)
    i0,i1=[int(q*139) for q in(nut[0],nut[3])]; G=P[i0-2:i1+3].copy(); G[:,2]-=4.2; dam(S,G,-3.6,3.6,.6,T['GO3'],T['BT']); [lan_can(S,G,o,T['LAN']) for o in(-3.6,3.6)]; dam(S,G[4:-4]+[0,0,.1],-.9,.9,.12,T['NUOC'],T['BT'])
    for q in np.arange(.06,.96,.028):
        if nut[0]+.01<q<nut[3]-.01: continue
        p,a,_=tai(P,q); h=p[2]-2.3
        if h>1.5: [S.hop(p[0]-math.sin(a)*o,p[1]+math.cos(a)*o,-1,2.2,6,h+1,T['BT'],a) for o in(-12,12)]
    xe_den(M,P,(-15.6,-11.5,-7.5,7.5,11.5,15.6),42,(-19.4,19.4),60,rng); thuyen(M,980,-1470,.2,46); return M
# ================================================================ BO DONG
BD=[(-722,540),(-735,450),(-740,400),(-752,350),(-765,300),(-778,250),(-788,200),(-795,100),(-790,0),(-783,-50),(-775,-100),(-757,-150),(-752,-200),(-747,-243)]
DD=[(-698,540),(-700,450),(-707,400),(-714,350),(-722,300),(-728,250),(-733,200),(-739,100),(-736,0),(-729,-50),(-719,-100),(-711,-150),(-701,-200),(-697,-238)]
def cv_dong():
    """Cong vien bo song phia Thu Thiem, tu cau Ba Son den ham Thu Thiem va dai cay xanh toi Empire City"""
    M,T,S,rng=mo((-640,-150),.03); V=lo(*BD,*DD[::-1]); S.phang(V,.05,T['CO']); S.vach(V,-1,.4,T['BT'])
    ke=LineString(BD); kd=LineString(DD); dao=ke.buffer(8,single_sided=False,cap_style=2).intersection(V); S.phang(dao,.12,T['LAT']); S.phang(ke.buffer(2.2,cap_style=2).intersection(V),.16,T['GO3']); S.phang(kd.buffer(4.5,cap_style=2).intersection(V),.11,T['LAT'])
    giua=LineString([((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(BD,DD)]); S.phang(giua.buffer(1.7,cap_style=2).intersection(V),.12,T['GACH'])
    trong=V.difference(dao).difference(kd.buffer(5)); hoa=trong.intersection(lo((-800,325),(-690,325),(-690,520),(-800,520))).buffer(-1.5)
    S.phang(hoa.difference(giua.buffer(2.6)),.2,T['HOA']); 
    for y in range(335,520,16): S.phang(cn_(-722,y,70,1.6).intersection(hoa),.24,T['LAT'])
    h=tron(-750,278,13); S.phang(h,.16,T['GACH']); S.phang(tron(-750,278,9).difference(tron(-750,278,6.5)),.22,T['HOA2']); S.phang(tron(-750,278,3),.24,T['HOA'])
    for x,y,r in((-762,40,14),(-745,-120,11),(-722,-205,12)): S.phang(tron(x,y,r),.18,T['LAT']); S.phang(tron(x,y,r*.55),.22,T['CO']); M.dat('cay',x,y,.2,0,8)
    hang_cay(M,DD,7.5,rng,(6,8.5)); rai_cay(M,trong.difference(hoa).difference(giua.buffer(3)).difference(tron(-750,278,15)),150,rng,(5,9),ten=('cay','cay2','dua','buiCay'),tranh=lo((-860,140),(-700,140),(-700,215),(-860,215)))
    den_doc(M,ke.offset_curve(7 if ke.offset_curve(7).within(V.buffer(9)) else -7).coords,22)
    for (x,y,g) in((-752,420,8),(-800,60,0)): S.khoi(cn_(x-14,y,26,3,g),.4,1,T['GO3']); S.khoi(cn_(x-29,y,7,34,g),.2,.9,T['BT'],T['GO3']); thuyen(M,x-39,y,math.pi/2,30)
    # san noc ham va dai xanh phia nam
    q=lo((-747,-243),(-697,-238),(-655,-252),(-640,-300),(-655,-312),(-738,-310)); S.phang(q,.1,T['LAT']); [S.phang(cn_(-700+k*9,-278,3,46,4).intersection(q),.14,T['GACH']) for k in range(-4,6)]
    BN=[(-733,-312),(-728,-350),(-712,-400),(-695,-450),(-672,-500),(-635,-560),(-605,-600),(-575,-650),(-540,-700),(-495,-750),(-435,-800),(-385,-850),(-330,-900)]; DN=[(-672,-312),(-650,-350),(-624,-400),(-598,-450),(-560,-500),(-520,-552),(-484,-600),(-440,-650),(-386,-700),(-330,-745),(-262,-786),(-215,-812),(-160,-845)]
    N=lo(*BN,*DN[::-1]).buffer(-3); S.phang(N,.05,T['CO']); kn=LineString(BN); dn=kn.buffer(8,cap_style=2).intersection(N); S.phang(dn,.12,T['LAT']); S.phang(kn.buffer(4.6,cap_style=2).intersection(N),.15,T['GO3'])
    gn=cong([((a[0]*.45+b[0]*.55)+(9 if i%2 else -9),(a[1]*.45+b[1]*.55)) for i,(a,b) in enumerate(zip(BN,DN))],90); go=LineString(gn).buffer(1.9); S.phang(go,.12,T['GACH'])
    for i in(2,5,8,11): c=((BN[i][0]+DN[i][0])/2,(BN[i][1]+DN[i][1])/2); S.phang(tron(*c,13),.16,T['LAT']); S.phang(tron(*c,7),.2,T['HOA2'])
    rai_cay(M,N.difference(dn).difference(go.buffer(1)).buffer(-2),330,rng,(6,10),ten=('cay','cay2','cay','dua'),tranh=U([tron((BN[i][0]+DN[i][0])/2,(BN[i][1]+DN[i][1])/2,14) for i in(2,5,8,11)])); bong_ng(M,U([dao,dn]),120,rng); return M
BST=[(-650,760),(-610,825),(-585,900),(-530,960),(-478,1010),(-445,1060),(-392,1110),(-342,1150),(-292,1165),(-252,1200),(-190,1213),(-100,1238),(0,1253),(60,1280),(150,1300),(230,1326),(272,1322)]
def cv_st():
    """Cong vien Sang tao, tu cau Ba Son den cau Thu Thiem"""
    M,T,S,rng=mo((-190,1010),.03); V=lo(*BST,(300,1262),(222,1190),(95,1160),(60,1150),(20,1080),(10,985),(-60,860),(-178,985),(-330,830),(-372,800),(-455,705),(-520,722),(-600,742)); rung=lo((-170,985),(-60,862),(8,985),(15,1080),(58,1150),(90,1165),(20,1195),(-100,1195),(-195,1100))
    S.phang(V.difference(rung).buffer(-1.5).buffer(1.5),.05,T['CO']); ke=LineString(BST); dao=ke.buffer(8,cap_style=2).intersection(V); S.phang(dao,.12,T['LAT']); S.phang(ke.buffer(3,cap_style=2).intersection(V),.16,T['GO3'])
    LOI=[[(-455,712),(-505,735),(-517,790),(-515,840),(-508,872),(-490,896),(-477,922),(-475,952),(-455,970),(-425,1000),(-395,1035),(-372,1062),(-340,1078),(-300,1083),(-255,1080),(-235,1092),(-205,1105)],[(-255,1080),(-257,1040),(-250,1010),(-240,985),(-252,965),(-280,964),(-298,973)],[(-475,952),(-440,950),(-400,942),(-350,946),(-298,973)],[(-205,1105),(-120,1165),(-60,1190),(3,1194),(50,1212),(95,1232),(140,1256),(185,1269),(215,1258),(228,1240)]]
    loi=U([duong(P,4.2,80) for P in LOI]+[duong([(-378,800),(-378,850),(-372,905),(-395,940)],4)]); S.phang(loi.intersection(V.buffer(3)),.13,T['LAT'])
    for x,y,a,b in((34,1181,17,11),(113,1230,20,12)): e=affinity.scale(tron(x,y,1),a,b); S.phang(e.buffer(3).difference(e),.14,T['LAT']); S.phang(e,.15,T['HOA2'] if x<50 else T['HOA'])
    c=tron(180,1224,21); S.phang(c,.13,T['GACH']); S.phang(tron(180,1224,13),.17,T['CO']); [S.vach(tron(180,1224,r).intersection(hb(150,1224,215,1260)),0,h,T['BT']) for r,h in((21,1.6),(17.5,1.1),(14.5,.6))]
    ao=vung([(-306,1012),(-292,1022),(-272,1014),(-262,1002),(-262,985),(-280,980),(-296,990)]); ho(M,ao,.05,T['BT'],T['NUOC']); [S.khoi(tron(x,y,8),0,4.2,T['KINH'],T['SANG']) for x,y in((-252,992),(-250,972))]
    bc=vung([(-512,760),(-508,840),(-490,880),(-470,935),(-415,930),(-386,880),(-385,810),(-440,730),(-490,735)]); S.phang(bc,.09,M.vl('coSang','#7a9a4b',6))
    sq=lo((-398,940),(-352,944),(-372,905)); S.phang(sq,.14,T['LAT'])
    # trung tam trien lam quy hoach va nha dich vu canh do (hien trang)
    P=cn_(-346,905,66,21,52); LAMX=T['XAM2']; o_mat(M,'tl',4,5,T['KINH'],T['XAM'],T['SANG'],lam=3,LAM=T['SANG']); thap(M,P,0,2,5,lambda *k:'tl',4,T['SANG'],T['SANG']); Q=cn_(-361,852,14,40,-14); S.khoi(Q,0,5,T['KINH'],M.vl('maiNgoc','#8cc9bf')); qt=cn_(-316,946,46,28,42); S.phang(qt,.14,T['LAT'])
    tr=U([loi.buffer(1.2),dao,bc,ao.buffer(4),P.buffer(4),Q.buffer(3),qt,c,sq,tron(-251,982,20)]); rai_cay(M,V.difference(rung).buffer(-3),430,rng,(5.5,10),tranh=tr,ten=('cay','cay2','cay','dua')); rai_cay(M,rung,190,rng,(7,12),ten=('cay2','cay')); den_doc(M,LOI[0],20); bong_ng(M,U([loi,sq]).intersection(V),110,rng)
    S.khoi(cn_(-236,1219,5,34,-15),.3,1.1,T['GO3']); thuyen(M,-228,1246,.25,32); return M
# ================================================================ QUANG TRUONG TRUNG TAM
YT=192     # truc quang truong, theo so do vi tri 1/500 khu trung tam chinh tri hanh chinh
def dai_phun(M,S,T,x,y,r,z=.1,cao=26):
    TIA=M.vl('tiaNuoc','#eef6fa'); H=M.p('phun',trong=1); S.khoi(tron(x,y,r+2.2),0,.7,T['BT'],T['LAT']); S.phang(tron(x,y,r),.78,T['NUOC']); S.phang(tron(x,y,r*.36,16),.95,T['XAM2'])
    for k in range(36):                              # man nuoc vom
        a=k*TAU/36; H.ong([(x+math.cos(a)*r*.8*math.cos(q),y+math.sin(a)*r*.8*math.cos(q),.8+r*.42*math.sin(q)) for q in np.linspace(0,1.2,7)],.14,TIA,3)
    for dx,dy,h in((0,0,cao),(5,0,cao*.72),(-5,0,cao*.72),(0,5,cao*.72),(0,-5,cao*.72)): H.ong([(x+dx,y+dy,1+h*t) for t in np.linspace(0,1,6)],[.95,.8,.7,.6,.45,.1],TIA,6)
def qt():
    """Quang truong trung tam: truc tu song Sai Gon den duong To Huu, phuong an 2026. Ba phan khu Cua Dan, Do Dan, Vi Dan"""
    M,T,S,rng=mo((-365,YT),.02)
    # phan khu 1: tu bo song, 169 m x khoang 240 m (chua lai dinh An Khanh phia bac, nha tho Thu Thiem phia nam)
    K1=lo((-713,80),(-622,80),(-622,64),(-560,64),(-560,268),(-640,267),(-697,268),(-711,238)); S.phang(K1,.08,T['LAT']); cx=-640; cy=YT+8
    for a in np.arange(0,TAU,TAU/40): S.phang(LineString([(cx+30*math.cos(a),cy+30*math.sin(a)),(cx+150*math.cos(a),cy+150*math.sin(a))]).buffer(2.1).intersection(K1),.12,T['GACH'])
    dai_phun(M,S,T,cx,cy,25); bon=[tron(cx+68*math.cos(a),cy+62*math.sin(a),13) for a in(.75,2.3,3.9,5.5)]; bon=[b.intersection(K1.buffer(-3)) for b in bon]; [S.phang(b,.2,T['CO']) for b in bon]; rai_cay(M,U(bon),30,rng,(6,8))
    v1=K1.buffer(-2).difference(K1.buffer(-17)).difference(tron(cx,cy,34)).difference(hb(-700,cy-22,-600,cy+22)).difference(hb(-600,YT-30,-555,YT+60)); S.phang(v1,.19,T['CO']); rai_cay(M,v1,80,rng,(6,9))
    # bon tru bieu tuong
    for x,y in((-580,YT+48),(-580,YT+74),(-580,YT-32),(-580,YT-58)):
        for k in range(9): S.hop(x,y,k*3,3.2,11.5-abs(k-4)*.35,2.96,M.vl('truCam','#d9683c') if k<6 else M.vl('truKem','#e8d3c2'),0)
    # phan khu 2: truc nuoc giua hai hang cay
    K2=hb(-560,YT-62,-398,YT+78); S.phang(K2,.08,T['LAT']); truc=YT+8
    for o in(-1,1):
        w=hb(-548,truc+o*24-6.5,-408,truc+o*24+6.5); ho(M,w,.02,T['BT'],T['NUOC']); g_=hb(-552,min(truc+o*36,truc+o*64),-404,max(truc+o*36,truc+o*64)); S.phang(g_,.18,T['CO']); [S.phang(hb(x,g_.bounds[1],x+2.4,g_.bounds[3]),.22,T['LAT']) for x in range(-530,-410,22)]
        for r in(42,51,60): hang_cay(M,[(-550,truc+o*r),(-406,truc+o*r)],9,rng,(6.5,8.5),.2)
        den_doc(M,[(-552,truc+o*33.5),(-404,truc+o*33.5)],20)
    for x in range(-552,-404,12): S.phang(hb(x,truc-16,x+5.5,truc+16),.12,T['GACH'])
    D=lo((-394,96),(-342,96),(-334,180),(-328,250),(-321,308),(-380,316),(-388,250),(-394,180)); S.phang(hb(-400,YT-62,-316,YT+78),.04,T['LAT']); S.phang(D,.05,T['NHUA']); [S.phang(hb(-396,y,-326,y+2.2).intersection(D.buffer(-1.5)),.09,T['VACH']) for y in np.arange(YT-20,YT+38,4.4)]; [S.phang(LineString([(-394+u*52,98),(-394+u*60,180),(-388+u*60,250),(-380+u*58,309)]).buffer(.13).difference(hb(-420,YT-26,-300,YT+44)),.08,T['VACH']) for u in(.17,.34,.5,.66,.83)]     # duong Tran Bach Dang mat dat, ben duoi la ham chui
    # phan khu 3: san le 350 x 245 m
    K3=lo((-318,140),(-34,140),(-32,160),(-26,200),(-20,240),(-13,268),(-17,279),(-50,290),(-100,308),(-186,333),(-198,300),(-202,277),(-318,277)); S.phang(K3,.07,T['CO']); san=hb(-318,YT-52,-20,YT+68).intersection(K3); S.phang(san,.1,T['LAT'])
    for x in range(-312,-40,14): S.phang(hb(x,truc-66,x+1.3,truc+66).intersection(san),.14,T['GACH'])
    S.phang(hb(-318,truc-9,-34,truc+9),.15,T['GACH'])
    for o in(-1,1):
        for r in(66,75,84,93,102,111,120,129): hang_cay(M,LineString([(-318,truc+o*r),(-42,truc+o*r)]).intersection(K3.buffer(-3)),9,rng,(6.5,9),.1)
        den_doc(M,[(-316,truc+o*58),(-40,truc+o*58)],22)
    [S.hop(-52,truc+k*9,0,.3,.3,16,T['XAM2']) for k in range(-6,7)]; C=M.p('coDo'); C.luoi([[(0,0,13),(2.4,.25,13.1),(4.8,-.1,13)],[(0,0,16),(2.4,.3,16.1),(4.8,-.05,16)]],T['DO']); [M.dat('coDo',-52,truc+k*9,0,.4) for k in range(-6,7)]
    bong_ng(M,K1.difference(tron(cx,cy,30)),90,rng); bong_ng(M,san,150,rng); bong_ng(M,hb(-552,truc-16,-404,truc+16),50,rng); return M
# ================================================================ TRUNG TAM HANH CHINH, HO TRUNG TAM
HO=vung([(150,10),(205,-22),(290,-8),(356,36),(392,100),(400,180),(432,255),(500,318),(548,392),(540,470),(470,520),(372,508),(300,440),(262,352),(206,270),(166,170)],140)
KH=lo((44,-92),(120,-72),(230,-38),(350,8),(480,58),(607,110),(600,200),(598,300),(606,420),(604,560),(590,640),(480,628),(380,602),(290,562),(200,508),(128,455),(74,398),(44,320),(28,210),(20,100),(20,0))
def hc():
    """Trung tam hanh chinh 30 tang, cao 178,9 m, va trung tam hoi nghi bieu dien (vi tri nha hat uoc tinh)"""
    M,T,S,rng=mo((250,190),.02); DA2=M.vl('daVoi','#cbb994'); KA=M.vl('kinhAm2','#b98d4f',8); H=4.5; w=4.4; KINH=T['KINH']
    L=M.p('hF'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),KINH,.95); L.hop(0,-.15,H-.55,w,.4,.55,DA2); [L.hop(x,-.55,0,.95,1.1,H,DA2) for x in(-a+.5,.1)]
    L=M.p('hK'); L.tu((-a,.6,0),(a,.6,0),(a,.6,H),(-a,.6,H),KINH,1); L.hop(0,.45,H-.4,w,.3,.4,T['SANG']); o_mat(M,'hD',w,4.6,KA,DA2,DA2)
    G=-9; C0=(82,200); f=lambda u,v,a_,b_:cn_(C0[0]+u,C0[1]+v,a_,b_,G)                          # dai theo truc bac nam
    De=[(lo((30,-34),(24,40),(26,120),(40,215),(62,300),(100,384),(172,396),(168,330),(146,236),(126,130),(114,40),(108,-28)),0,5),(lo((36,-27),(31,42),(33,120),(47,214),(69,298),(105,377),(163,387),(160,331),(138,238),(118,132),(106,42),(101,-22)),5,10)]
    for P,z0,z1 in De: thap(M,P,z0,1,4.6,lambda i,k,nk,f_,n,g:'hD',w,None); S.khoi(P.buffer(1.4,join_style=2),z1-.5,z1+.1,DA2,T['LAT']); S.vach(P.buffer(1.3,join_style=2),z1,z1+1.1,T['LAN']); rai_cay(M,P.buffer(-1).difference(P.buffer(-6)),46,rng,(2.5,4.5),z1,ten=('cay','buiCay','cay2','buiCay'))
    nenC=De[1][0].buffer(2.5,join_style=2); S.khoi(nenC,14.5,18,DA2,T['LAT']); S.phang(nenC,14.5,DA2,.5); rai_cay(M,nenC.buffer(-2).difference(nenC.buffer(-8)),60,rng,(3,5.5),18); [S.hop(p.x,p.y,10,1.2,1.2,4.6,DA2) for p in(nenC.buffer(-5).exterior.interpolate(k*15) for k in range(int(nenC.buffer(-5).exterior.length/15)))]
    def khoi_(P,z0,n,giua=True):
        S.khoi(orient(P.buffer(-6,join_style=2)),z0-5,z0,T['DAM']); S.phang(P,z0,DA2,.5); r=P.centroid
        thap(M,P,z0,n,H,lambda i,k,nk,f_,nn,g:'hK' if giua and nk>14 and abs(k-(nk-1)/2)<nk*.075 else 'hF',w,T['LAT'],DA2,vien_cao=1.6,goc=DA2); z=z0+n*H; rai_cay(M,P.buffer(-1.5).difference(P.buffer(-6)),int(P.length/9),rng,(2.4,4.6),z+.1,ten=('cay','buiCay','cay2','buiCay')); return z
    A=f(0,0,52,214); z=khoi_(A,23,11); B_=f(0,0,48,150); z=khoi_(B_,z+5,11); D=f(0,0,44,88); z=khoi_(D,z+5,9); S.khoi(orient(D.buffer(-9,join_style=2)),z,178.9,T['XAM'],T['MAI'])
    khoi_(cn_(68,30,46,84,-2),23,8,False); khoi_(cn_(125,345,42,56,-17),23,8,False)
    # duong ven, cong vien, ho
    S.phang(KH.difference(HO).difference(De[0][0].buffer(2)),.05,T['CO']); ho(M,HO,.04,T['BT'],T['NUOC'])
    ve=HO.buffer(9).difference(HO.buffer(2.5)); S.phang(ve,.12,T['LAT']); tay=De[0][0].buffer(16).difference(De[0][0]).intersection(KH); S.phang(tay,.11,T['LAT'])
    def san_go(P,w_,z=.9,n=70): q=LineString(cong(P,n)).buffer(w_/2); S.khoi(q,z-.7,z,T['GO3'],T['GO3']); S.vach(q.buffer(-.1),z,z+1,T['LAN']); return q
    go=U([san_go([(140,-6),(178,10),(206,42),(214,84),(200,120),(172,142)],7),san_go([(134,40),(166,52),(184,76),(182,104),(162,122)],5.5),san_go([(410,190),(372,216),(330,216),(300,188),(304,150),(338,132),(378,140),(404,170)],6.5),san_go([(338,132),(322,100),(336,70),(372,64)],5),san_go([(270,362),(318,352),(366,374),(388,420),(372,470),(338,480)],6)])
    TIA=M.vl('tiaNuoc','#eef6fa'); X=M.p('phunHo',trong=1); [X.ong([(270+dx,170+dy,.4+h*t) for t in np.linspace(0,1,8)],[r*(1.05-t) for t in np.linspace(0,1,8)],TIA,7) for dx,dy,h,r in((0,0,74,3.4),(9,3,44,1.8),(-9,-3,44,1.8),(3,-10,36,1.6),(-3,10,36,1.6))]; [X.ong([(270+24*math.cos(a_),170+24*math.sin(a_),.4),(270+18*math.cos(a_),170+18*math.sin(a_),11),(270+9*math.cos(a_),170+9*math.sin(a_),15)],.3,TIA,3) for a_ in np.arange(0,TAU,TAU/20)]
    # trung tam hoi nghi bieu dien: hai lop vo da voi om san khau kinh
    N=(520,165); S.phang(vung([(425,92),(500,70),(596,118),(592,200),(588,262),(520,268),(448,232),(418,160)]),.12,T['LAT'])
    for k,(rx,ry,z0,z1) in enumerate(((62,46,0,7),(55,40,7,15),(47,34,15,24),(37,27,24,33))):
        e=affinity.rotate(affinity.scale(tron(N[0]+k*2.5,N[1]+k,1,20),rx,ry),24); S.vach(e.buffer(-2),z0,z1-1.6,KA); S.khoi(e,z1-1.6,z1,DA2,T['LAT'] if k<3 else T['SANG']); S.phang(e,z1-1.6,DA2,.55)
        for a_ in np.arange(0,TAU,TAU/64): p=e.exterior.interpolate((a_/TAU)*e.exterior.length); S.hop(p.x,p.y,z0,.4,1.4,z1-z0-1.4,DA2,math.atan2(p.y-N[1],p.x-N[0])+math.pi/2)
        if k<3: rai_cay(M,e.buffer(-1).difference(e.buffer(-5)),20,rng,(1.6,3),z1,ten=('buiCay','cay'))
    # loi dao cong vien phia bac, dong
    LOI=[[(96,402),(130,440),(210,500),(310,556),(430,592),(560,610)],[(140,400),(210,380),(250,420),(300,500),(380,560),(470,580),(560,560),(582,470),(575,380),(560,310),(480,285)],[(210,500),(230,440),(262,400)],[(470,580),(480,540)],[(582,470),(556,440)]]
    loi=U([duong(P,4.4,80) for P in LOI]).intersection(KH.buffer(-2)); S.phang(loi.difference(HO),.13,T['LAT']); hoa=[vung([(x+r*math.cos(a_)*(1+.25*math.sin(3*a_)),y+r*math.sin(a_)) for a_ in np.arange(0,TAU,TAU/9)],30) for x,y,r in((180,440,14),(330,548,13),(560,360,12),(520,560,14),(250,470,11),(440,560,10))]; [S.phang(h.difference(loi),.17,T['HOA2'] if i%2 else T['HOA']) for i,h in enumerate(hoa)]
    tr=U([HO.buffer(10),De[0][0].buffer(17),loi.buffer(1.5),tron(520,165,86),*hoa]); rai_cay(M,KH.buffer(-4),620,rng,(6,10.5),tranh=tr,ten=('cay','cay2','cay','dua')); rai_cay(M,HO.buffer(16).difference(HO.buffer(10)).intersection(KH).difference(tay),70,rng,(5,8),ten=('dua','cay')); mep=HO.difference(HO.buffer(-5)); rai_cay(M,mep.difference(go.buffer(2)),110,rng,(1.5,3),ten=('buiCay',),z=0)
    bong_ng(M,U([ve,tay]),130,rng); bong_ng(M,go.buffer(-1.5),60,rng,.9); return M
# ================================================================ BO TAY
def cv_bd():
    """Cong vien Ben Bach Dang (mo rong ra song theo phuong an), Me Linh, Cot co Thu Ngu"""
    M,T,S,rng=mo((-1050,260),.02)
    DT=[(-958,800),(-976,735),(-995,680),(-1012,620),(-1030,540),(-1046,470),(-1058,400),(-1070,350),(-1080,300),(-1084,200),(-1087,100),(-1092,0),(-1098,-60),(-1103,-120),(-1108,-180),(-1110,-215)]; BT_=[(-938,815),(-944,735),(-955,680),(-966,620),(-985,540),(-1002,470),(-1014,400),(-1020,350),(-1022,300),(-1034,200),(-1040,100),(-1052,0),(-1062,-60),(-1070,-120),(-1078,-180),(-1088,-215)]
    V=lo(*DT,*BT_[::-1]); S.khoi(V,-1,.12,T['BT'],T['CO']); ke=LineString(BT_); kd=LineString(DT); dao=ke.buffer(9,cap_style=2).intersection(V); S.phang(dao,.18,T['LAT']); S.phang(kd.buffer(4,cap_style=2).intersection(V),.18,T['LAT'])
    for k in range(4): S.khoi(ke.buffer(1.4*(4-k),cap_style=2).difference(V),-1,.1-.28*(3-k) if k else -.7,T['BT'])                # bac ke xuong nuoc
    gi=cong([(a[0]*.5+b[0]*.5+(5 if i%2 else -5),a[1]*.5+b[1]*.5) for i,(a,b) in enumerate(zip(DT,BT_))],140); lg=LineString(gi).buffer(1.8).intersection(V); S.phang(lg,.19,T['GACH'])
    cau=lo((-1100,-45),(-1100,212),(-1028,222),(-1028,60),(-1040,-45)); nha_=[]
    for y0 in(250,455,600):
        q=V.intersection(hb(-1100,y0-34,-930,y0+34)).buffer(-1); S.phang(q,.21,T['LAT']); b=q.centroid; [S.phang(tron(b.x,b.y,r).difference(tron(b.x,b.y,r-1.6)).intersection(q),.25,T['GACH']) for r in(22,16,10)]; S.phang(tron(b.x,b.y,5),.27,T['HOA2']); nha_.append(q)
    S.phang(cau.intersection(V),.2,T['LAT']); [S.phang(hb(-1100,y,-1028,y+1.6).intersection(V).intersection(cau),.24,T['GACH']) for y in range(-40,215,10)]
    trong=V.difference(U([dao,lg.buffer(1),kd.buffer(4.5),cau,*[n.buffer(-10) for n in nha_]])); rai_cay(M,trong,230,rng,(6,10),z=.15,ten=('cay','cay2','cay','dua')); hang_cay(M,kd.offset_curve(-3) if kd.offset_curve(-3).within(V.buffer(1)) else kd.offset_curve(3),9,rng,(7,9.5),.15,tranh=cau); den_doc(M,gi,24); bong_ng(M,U([dao,*nha_]),130,rng,.2)
    # ben tau thuy va san ngam song
    for y,x in((-80,-1049),(-185,-1060)): S.khoi(cn_(x+13,y,14,56),.2,1,T['BT'],T['GO3']); S.khoi(cn_(x+13,y,9,38),4.6,5,T['SANG'],T['SANG']); [S.hop(x+13+o,y+k,1,.4,.4,3.6,T['XAM2']) for o in(-4,4) for k in(-17,-6,6,17)]; S.khoi(cn_(x-2,y,18,3),.4,1,T['GO3']); thuyen(M,x+27,y+10,math.pi/2,32)
    for a,b,c,d in((-957,650,20,86),(-1000,330,22,60)): q=cn_(a,b,c,d,-9 if b>400 else -3); S.khoi(q,-1,1.1,T['BT'],T['GO3']); [M.dat('du',q.centroid.x+rng.uniform(-6,6),b+k*8,1.1,0,1,int(rng.integers(0,16))) for k in range(-3,4)]
    thuyen(M,-930,560,1.75,60)
    # mui dat Cot co Thu Ngu
    m=vung([(-1110,-222),(-1100,-250),(-1093,-285),(-1097,-318),(-1116,-336),(-1150,-343),(-1166,-338),(-1146,-305),(-1128,-262),(-1120,-228)]); S.phang(m,.08,T['CO']); S.phang(m.difference(m.buffer(-4)),.13,T['LAT']); c=(-1124,-296)
    for r,z0,z1 in((9.5,0,1.2),(6,1.2,6)): S.khoi(tron(*c,r,2),z0,z1,T['KEM'],T['LAT'])
    S.vach(tron(*c,6.1,2),6,6.9,T['KEM']); S.ong([(*c,6),(*c,46)],[.45,.16],T['TRANG'],6); S.ong([(c[0]-7,c[1],30),(c[0]+7,c[1],30)],.14,T['TRANG'],4)
    co=[[(c[0]+.2+x,c[1]+.5*math.sin(x*.9),z) for x in np.linspace(0,9,8)] for z in(39,45)]; S.luoi(co,T['DO']); s5=[]
    for k in range(10): a=math.pi/2+k*TAU/10; r=1.7 if k%2==0 else .66; s5.append((c[0]+4.7+r*math.cos(a),42+r*math.sin(a)))
    for e in(-.62,.62):
        o=S.dinh([(4.7+c[0],c[1]+e,42)]+[(x,c[1]+e,z) for x,z in s5],T['VANG']); [S.i.extend([o,o+1+k,o+1+(k+1)%10]) for k in range(10)]
    [S.phang(Polygon([(c[0]+r*math.cos(a+q),c[1]+r*math.sin(a+q)) for q,r in((0,11),(.18,17),(0,24),(-.18,17))]),.16,T['HOA'] if k%2 else T['HOA2']) for k,a in enumerate(np.arange(0,TAU,TAU/8)) if m.buffer(-4).contains(Point(c[0]+22*math.cos(a),c[1]+22*math.sin(a)))]; rai_cay(M,m.buffer(-6).difference(tron(*c,26)),12,rng,(5,8))
    # cong vien Me Linh, tuong dai Tran Hung Dao
    ml=orient(U([tron(-1118,300,1).buffer(0),affinity.scale(tron(0,0,1,30),43,54,origin=(0,0))]).geoms[0] if False else affinity.translate(affinity.scale(tron(0,0,1,30),43,54,origin=(0,0)),-1118,300)).intersection(hb(-1165,240,-1094,360)); ml=orient(ml); S.phang(ml,.1,T['LAT'])
    for r0,r1,mat in((40,34,'CO'),(30,25,'GACH')): S.phang(tron(-1108,300,r0).difference(tron(-1108,300,r1)).intersection(ml.buffer(-2)),.15,T[mat])
    nuoc=tron(-1108,300,19).intersection(ml); ho(M,orient(nuoc),.1,T['BT'],T['NUOC']); S.khoi(tron(-1108,300,4.2,3),0,1.6,T['BT']); S.ong([(-1108,300,1.6),(-1108,300,11)],[2.3,1.7],T['XAM2'],3); D=M.vl('tuongDong','#4f5a55'); S.ong([(-1108,300,11),(-1108,300,13.4),(-1108,300,15.2),(-1108,300,16),(-1108,300,16.8)],[1.0,.85,.75,.4,.5],D,7); S.ong([(-1108,300,14.8),(-1106.4,300,14.9),(-1105,300,14.2)],.24,D,5)
    for a in np.arange(.3,TAU,TAU/22): p=(-1118+38*math.cos(a),300+48*math.sin(a)); (M.dat('cay',*p,.1,a,6) if ml.contains(Point(p)) and math.hypot(p[0]+1108,p[1]-300)>24 else None)
    return M
BNR=[(-1168,-428),(-1140,-420),(-1080,-416),(-1047,-430),(-1028,-446),(-1003,-470),(-988,-505),(-965,-545),(-945,-600),(-918,-660),(-888,-720),(-852,-782),(-815,-832),(-790,-862)]
DNR=[(-1176,-452),(-1150,-505),(-1126,-560),(-1106,-618),(-1082,-690),(-1054,-770),(-1026,-812),(-930,-862),(-850,-905)]
def tau(M,x,y,g):
    """tau Amiral Latouche-Treville phuc dung"""
    vl=M.vl; S=M.p('tauCu'); q=[(-59,-4),(-54,-7),(40,-7.5),(52,-4.5),(60,0),(52,4.5),(40,7.5),(-54,7),(-59,4)]; P=lo(*q); S.vach(P,-1,6,vl('thanTau','#20262b')); S.vach(P.buffer(.1),-1,1.2,vl('sonDo','#7c2f27')); S.phang(P,6,vl('goSan','#a8794e',7)); W_=vl('voTau','#f2f3f3')
    for a,b,w,h,z0,z1 in((2,0,46,11,6,9),(4,0,34,9.5,9,12),(16,0,9,9,12,15),(-46,0,14,9,6,9)): S.khoi(cn_(a,b,w,h),z0,z1,vl('kinhTau','#33424d',1) if z0>8 else W_,W_); S.vach(cn_(a,b,w+.2,h+.2),z1-.9,z1,W_)
    S.ong([(0,0,12),(-1.4,0,25)],2.1,vl('ongKhoi','#8d5b32'),10); S.ong([(-1.2,0,23.4),(-1.5,0,25.4)],2.2,vl('thanTau'),10)
    for m in(38,-32): S.ong([(m,0,6),(m-1,0,32)],[.4,.2],W_,5); [S.ong([(m-1,0,30),(m+dx,dy,6)],.07,vl('thanTau'),3) for dx in(-14,14) for dy in(-5,5)]
    M.dat('tauCu',x,y,0,g)
def cv_nr():
    """Ben Nha Rong va cong vien van hoa, theo phoi canh cong bo thang 7/2026"""
    M,T,S,rng=mo((-985,-640),.02); V=lo(*BNR,*DNR[::-1]); S.khoi(V,-1,.06,T['BT'],T['CO']); ke=LineString(BNR); dao=ke.buffer(9,cap_style=2).intersection(V); S.phang(dao,.13,T['LAT']); kd=LineString(DNR[:7]); S.phang(kd.buffer(5,cap_style=2).intersection(V),.13,T['LAT'])
    # bao tang Nha Rong
    N=(-1072,-475); g=22; f=lambda u,v:(N[0]+u*math.cos(rad(g))-v*math.sin(rad(g)),N[1]+u*math.sin(rad(g))+v*math.cos(rad(g))); S.phang(cn_(*N,62,48,g),.15,T['LAT']); o=M.p('nrV'); a=2.1; KEM,TR=T['KEM'],T['TRANG']; DEN=M.vl('cuaToi','#4b4038')
    o.tu((-a,0,0),(a,0,0),(a,0,4.6),(-a,0,4.6),KEM); o.tu((-1.35,-.04,0),(1.35,-.04,0),(1.35,-.04,3),(-1.35,-.04,3),DEN); ov=o.dinh([(0,-.04,3)]+[(1.35*math.cos(q),-.04,3+1.1*math.sin(q)) for q in np.linspace(0,math.pi,9)],DEN); [o.i.extend([ov,ov+1+k,ov+2+k]) for k in range(8)]; o.hop(0,-.18,4.3,4.2,.36,.3,TR); o.hop(-a,-.16,0,.5,.32,4.6,TR)
    R=cn_(*N,38,25,g); thap(M,R,0,2,4.6,lambda *k:'nrV',4.2,T['NGOI']); S.vach(R.buffer(.5,join_style=2),9.0,9.6,TR); mai_do(S,*N,41,28,g,9.4,14.5,KEM,T['NGOI']); mai_do(S,*N,24,13,g,14.6,18.6,KEM,T['NGOI']); S.vach(cn_(*N,22,11,g),11.5,14.7,KEM)
    for q in(-1,1): S.ong([(*f(q*6,0),18.5),(*f(q*4,0),19.7),(*f(q*2.4,0),19.2),(*f(q*1,0),20)],[.5,.42,.36,.2],M.vl('rongMen','#3f8f86'),5)
    S.ong([(*f(0,0),18.6),(*f(0,0),20.2)],.7,T['VANG'],7)
    # tru so Cang Sai Gon cai tao
    C=cn_(-1098,-560,30,30,22); o_mat(M,'csg',3.6,4,T['KINH'],T['TRANG'],T['SANG'],lam=2,LAM=T['TRANG']); thap(M,C,0,8,4,lambda *k:'csg',3.6,T['NGOI'],T['SANG'])
    # dai vong nhin song
    X=cong([(-1012,-556),(-1022,-572),(-1016,-592),(-998,-594),(-990,-578),(-998,-558),(-1010,-540),(-1004,-522),(-986,-524),(-976,-544)],70); X=np.c_[X,np.interp(np.linspace(0,1,70),[0,.55,1],[.4,7,11])]; dam(S,X,-2.2,2.2,.6,T['LAT'],T['TRANG']); [lan_can(S,X,w,T['TRANG'],1.1) for w in(-2.2,2.2)]; [S.ong([(p[0],p[1],0),(p[0],p[1],p[2]-.5)],.5,T['TRANG'],6) for p in X[22::9]]
    # san khau tron giua cong vien
    c=(-1022,-640)
    for r,mat,z in((36,'LAT',.16),(31,'CO',.2),(27,'LAT',.24),(22,'CO',.28),(18,'LAT',.32)): S.phang(tron(*c,r),z,T[mat])
    dai_phun(M,S,T,*c,8,cao=9); [S.vach(quat(*c,r,r+1.2,.4,2.6),0,h,T['BT']) for r,h in((20,.9),(24,1.5),(29,2.1))]
    # quang truong ngoi sao va cot bieu tuong
    s=(-958,-716); gs=math.atan2(-60,42); P5=[(s[0]+(50 if k%2==0 else 21)*math.cos(gs+k*TAU/10),s[1]+(50 if k%2==0 else 21)*math.sin(gs+k*TAU/10)) for k in range(10)]; sao=lo(*P5); S.phang(sao.buffer(7,join_style=2),.14,T['CO']); S.phang(sao.buffer(4,join_style=2),.2,T['XAM2']); S.phang(sao.buffer(2.6,join_style=2),.24,T['NUOC']); S.khoi(sao,.1,.5,T['TRANG'],T['LAT'])
    k_=(-908,-792); hoN=lo(*[(k_[0]+r*math.cos(q),k_[1]+r*math.sin(q)) for q,r in zip(np.arange(0,TAU,TAU/9),(30,26,33,28,31,27,34,26,30))]); S.phang(hoN.buffer(9),.16,T['LAT']); ho(M,hoN,.1,T['BT'],M.vl('nuocToi','#20343c',3)); S.phang(LineString([(s[0]+44*math.cos(gs),s[1]+44*math.sin(gs)),k_]).buffer(4),.36,T['LAT'])
    G=[[(k_[0]+w*sx*math.cos(gs)-w*sy*math.sin(gs),k_[1]+w*sx*math.sin(gs)+w*sy*math.cos(gs),z) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))] for w,z in((5,.2),(3.6,6),(2.9,22),(2.3,55))]; S.luoi(G,T['DO'],kin=True); S.phang(lo(*[q[:2] for q in G[-1]]),55,T['DO'])
    tau(M,-862,-700,math.atan2(-62,36))
    LOI=[[(-1150,-470),(-1110,-505),(-1060,-520),(-1030,-560),(-1040,-600),(-1022,-640),(-1000,-690),(-1010,-745),(-960,-800),(-900,-842)],[(-1105,-600),(-1060,-628),(-1022,-640),(-960,-630),(-938,-622)],[(-1075,-690),(-1030,-700),(-985,-660),(-938,-640)],[(-1050,-770),(-1000,-770),(-950,-765)]]; loi=U([duong(P,4,60) for P in LOI]).intersection(V.buffer(-1)); S.phang(loi,.15,T['LAT'])
    for x,y in((-1062,-600),(-1052,-660),(-1040,-735)): S.phang(cn_(x,y,24,13,-68).intersection(V),.18,T['GACH'])
    tr=U([dao,loi.buffer(1),cn_(*N,64,50,g),C.buffer(6),tron(*c,37),sao.buffer(9),hoN.buffer(11),LineString(X[:,:2]).buffer(4),kd.buffer(5)]); rai_cay(M,V.buffer(-2),330,rng,(6,10.5),tranh=tr,ten=('cay','cay2','cay','dua')); hang_cay(M,kd.offset_curve(4) if kd.offset_curve(4).within(V) else kd.offset_curve(-4),9,rng,(7,9)); den_doc(M,LOI[0],20); bong_ng(M,U([dao,sao,tron(*c,30).difference(tron(*c,12)),loi]),170,rng); return M
BKH=[(-790,-862),(-735,-915),(-690,-945),(-640,-992),(-585,-1045),(-530,-1090),(-460,-1135),(-395,-1178),(-320,-1222),(-240,-1255),(-170,-1285),(-90,-1325),(0,-1365),(80,-1412),(160,-1452),(230,-1492),(295,-1532)]
KHO=[(-600,-1125,30,76),(-548,-1165,30,72),(-495,-1220,30,72),(-428,-1240,32,80),(-370,-1290,30,76),(-232,-1358,32,80),(-170,-1392,34,80),(-107,-1422,34,82)]
def cv_kh():
    """Khanh Hoi: dai cong vien ven song, giu vo kho cu, san the thao, bai tam (theo phoi canh cong bo)"""
    M,T,S,rng=mo((-250,-1240),.03); ke=LineString(BKH); dai_=ke.buffer(30,cap_style=2,single_sided=True); dai_=dai_ if dai_.centroid.y<ke.centroid.y else ke.buffer(-30,cap_style=2,single_sided=True); D=dai_.buffer(0); D=orient(D if D.geom_type=='Polygon' else max(D.geoms,key=lambda q:q.area)); NAM=lo((-20,-1382),(80,-1420),(160,-1458),(230,-1498),(293,-1540),(286,-1590),(246,-1622),(196,-1640),(120,-1672),(60,-1640),(-30,-1580),(-88,-1530),(-60,-1450)); V=U([D,NAM]); 
    for q in ds_(V): S.khoi(q,-.8,.07,T['BT'],T['CO'])
    dao=ke.buffer(9,cap_style=2).intersection(V); S.phang(dao,.14,T['LAT']); S.phang(ke.buffer(3,cap_style=2).intersection(V),.18,T['GO3']); lg=LineString(cong([(p[0]-(17 if i%2 else 12)*.55,p[1]-(17 if i%2 else 12)*.84) for i,p in enumerate(BKH)],150)).buffer(1.9).intersection(V); S.phang(lg,.16,T['GACH'])
    # kho cu giu vo: mai do hai doc, tuong gach
    GD=M.vl('gachDo','#8f4632'); MK=M.vl('maiKho','#7a3527'); o_mat(M,'kho',5,6.5,T['KINH'],GD,GD,lam=1,LAM=GD)
    for x,y,w,h in KHO:
        g=-29; P=cn_(x,y,w,h,g); S.phang(P.buffer(6,join_style=2),.1,T['LAT']); thap(M,P,0,1,6.5,lambda i,k,nk,f,nn,a:'kho',5,None); c_,s_=math.cos(rad(g)),math.sin(rad(g)); f=lambda u,v,z:(x+u*c_-v*s_,y+u*s_+v*c_,z); a,b=w/2+.6,h/2+.6
        for sg in(-1,1): S.tu(f(sg*a,-b,6.4),f(sg*a,b,6.4),f(0,b,11),f(0,-b,11),MK); S.i+=[(o:=S.dinh([f(-a+.6,sg*(b-.6),6.4),f(a-.6,sg*(b-.6),6.4),f(0,sg*(b-.6),11)],GD)),o+1,o+2]
        S.khoi(cn_(x,y,3,h*.8,g),10.4,12,T['KINH'],T['SANG'])
    # bai tam, ho boi, san the thao phia nam
    CAT=M.vl('catTrang','#e6d6b2'); cat_=vung([(120,-1475),(180,-1492),(238,-1520),(262,-1552),(238,-1588),(180,-1580),(132,-1540),(108,-1505)]); S.phang(cat_,.16,CAT); boi=vung([(150,-1492),(200,-1508),(236,-1540),(222,-1562),(184,-1556),(152,-1526)]); ho(M,boi,.1,T['LAT'],M.vl('nuocBoi','#35b5d6',3)); [M.dat('du',p.x,p.y,.2,0,1,int(rng.integers(0,16))) for p in(Point(rng.uniform(110,260),rng.uniform(-1588,-1476)) for _ in range(90)) if cat_.buffer(-2).contains(p) and not boi.buffer(3).contains(p)]
    S.khoi(tron(110,-1562,17).difference(tron(110,-1562,8)),0,5,T['GO3'],T['GO3']); S.phang(tron(110,-1562,20),.14,T['LAT'])
    for k,(x,y) in enumerate(((-8,-1470),(22,-1490),(52,-1510))): q=cn_(x-18,y-34,20,38,-29); S.phang(q.buffer(2.5,join_style=2),.15,M.vl('sanVien','#a8553a')); S.phang(q,.19,M.vl('sanXanh','#2f7f6a') if k<2 else M.vl('sanLam','#3a6ea8')); S.vach(q.buffer(2.5,join_style=2),0,3,T['LAN'])
    c=(18,-1412); [S.vach(quat(*c,r,r+1.4,2.2,5.2),0,h,T['BT']) for r,h in((14,.6),(18,1.2),(22,1.8),(26,2.4))]; S.phang(tron(*c,12),.18,T['GO3'])
    tr=U([dao,lg.buffer(1),cat_,tron(110,-1562,21),tron(*c,28)]+[cn_(x-18,y-34,26,44,-29) for x,y in((-8,-1470),(22,-1490),(52,-1510))]+[cn_(x,y,w+12,h+12,-29) for x,y,w,h in KHO]); rai_cay(M,V.buffer(-2),520,rng,(6,10),tranh=tr,ten=('cay','cay2','dua','cay')); den_doc(M,ke.buffer(9,cap_style=2).exterior.coords[:0] or cong(BKH,80)-[4,7],26); bong_ng(M,U([dao,cat_]),130,rng)
    S.khoi(LineString(cong([(262,-1560),(300,-1548),(322,-1580),(318,-1622)],30)).buffer(3),.3,1.1,T['GO3']); thuyen(M,-560,-1035,-.68,70); thuyen(M,-95,-1300,-.45,46); thuyen(M,330,-1500,.3,24); return M
def ds_(q): return [orient(t) for t in(getattr(q,'geoms',None) or [q]) if t.geom_type=='Polygon' and t.area>8]
def tt3(): import cau_tt3; return cau_tt3.cau_tt3()
def tranh_tt3(f):
    """bo cay, nguoi, den nam trong hanh lang cau Thu Thiem 3"""
    def g():
        import cau_tt3; H=cau_tt3.hanh_lang(20); M=f(); M.bui=[b for b in getattr(M,'bui',[]) if not H.contains(Point(b[0],b[1]))]
        for k,v in M.th.items(): M.th[k]=[p for p in v if not H.contains(Point(p[0],p[1]))]
        return M
    return g
CUM=dict(ttt1=(cau_tt1,'song-tt1'),bs=(cau_bs,'song-bs'),db=(cau_db,'song-db'),tt3=(tt3,'song-tt3'),tt4=(cau_tt4,'song-tt4'),dong=(tranh_tt3(cv_dong),'song-dong'),st=(cv_st,'song-st'),qt=(qt,'song-qt'),hc=(hc,'song-hc'),bd=(cv_bd,'song-bd'),nr=(cv_nr,'song-nr'),kh=(tranh_tt3(cv_kh),'song-kh'))
NUONG=False
# Cum co mat nen nuong bang Blender: met moi diem anh, do dam cua co (1 che het, nho hon thi thay anh ve tinh o duoi)
NEN=dict(dong=(.36,.9),st=(.35,.5),qt=(.25,1),hc=(.32,.95),bd=(.3,.95),nr=(.2,.95),kh=(.4,.92),lt=(.14,.97),cn=(.13,.97),mu=(.13,.97),sarene=(.16,.97),savila=(.14,.97),metronas=(.2,.97),ga=(.24,.85))
def _tt(k): import thu_thiem; return thu_thiem.CUM[k]()[0]
CUM.update(lt=(lt,'emp-lt'),cn=(cn,'emp-cn'),mu=(mu_,'emp-mu'),sarene=(lambda:_tt('sarene'),'tt-sarene'),savila=(lambda:_tt('savila'),'tt-savila'),metronas=(lambda:_tt('metronas'),'tt-metronas'),ga=(lambda:_tt('ga'),'tt-ga'))
def nuong(k,ra):
    """Dung cum k: mat phang sat dat thanh mot anh nen, phan con lai thanh luoi. Can Blender (pip install bpy) o bien BPY"""
    global NUONG
    import pickle,tempfile
    import bo; bo.NUONG[0]=not CUM[k][1].startswith('song'); NUONG=not bo.NUONG[0]; M=CUM[k][0](); NUONG=bo.NUONG[0]=False; S=M.p('than'); ten=CUM[k][1]; mp,co=NEN[k]; loai={}
    for a,i in M.vl.ten.items(): loai[i]=(a,M.vl.ds[i])
    S_=[(g,z,m,j) for j,(g,z,m) in enumerate(S.nen)]; S_.sort(key=lambda q:(round(q[1],3),q[3])); U_=U([g.buffer(0) for g,*_ in S_ if g.area>0])
    x0,y0,x1,y1=U_.bounds; x0-=2;y0-=2;x1+=2;y1+=2; W_=round((x1-x0)/mp); H_=round((y1-y0)/mp); lop=[]
    for r,(g,z,m,_) in enumerate(S_):
        L=Luoi(); L.phang(g,0,0); ds=[(L,loai[m])]
        if loai[m][0] in('lat','latSang','da','gachDat') and g.area>40: V=Luoi(); V.phang(g.difference(g.buffer(-.28)),0,0); ds.append((V,('vien',[.42,.39,.34,0])))
        for q,(a,v) in ds:
            if q.n: lop.append((np.concatenate(q.p)[:,:2],np.array(q.i).reshape(-1,3),a,v,r))
    cay=[(x,y,h) for t_ in('cay','cay2','cayXa','cayXa2','dua','buiCay','cayHoa','cayCam','cayTim','cayVang') for x,y,z,_,h,*_ in M.th.get(t_,[]) if z<1.2]
    tam=tempfile.mkdtemp(); pickle.dump(dict(khung=(x0,y0,x1,y1),co=(W_,H_),lop=lop,cay=cay,bui=getattr(M,'bui',[])),open(tam+'/v.pkl','wb'))
    subprocess.run([os.environ.get('BPY','python3'),'nen_blender.py',tam+'/v.pkl',tam+'/r.png'],check=True)
    from PIL import Image,ImageDraw
    from scipy import ndimage as nd
    A=np.array(Image.open(tam+'/r.png').convert('RGBA')); f=lambda c:[((x-x0)/mp,(y1-y)/mp) for x,y in c]
    la=np.zeros((H_,W_),bool)
    for g,z,m,_ in S_: # diem nao lop tren cung la co
        im=Image.new('L',(W_,H_)); d=ImageDraw.Draw(im)
        for q in ds_n(g): 
            d.polygon(f(q.exterior.coords),fill=1); [d.polygon(f(r.coords),fill=0) for r in q.interiors]
        n_=np.array(im)>0; la[n_]=loai[m][1][3]==6
    trong=A[...,3]>127; kc=nd.distance_transform_edt(trong)*mp; nh=nd.gaussian_filter(np.random.default_rng(1).normal(size=trong.shape),2/mp); nh/=nh.std()
    mem=nd.gaussian_filter(la.astype(float),1/mp); a=np.clip(kc/.35,0,1)*(1-mem)+mem*np.clip((kc+nh*.7)/3.2,0,1)*co
    ix=nd.distance_transform_edt(~trong,return_distances=False,return_indices=True); rgb=A[...,:3][ix[0],ix[1]]
    Image.fromarray(np.dstack([rgb,(a*trong*255).astype(np.uint8)])).save(f'{ra}/{ten}-nen.webp',quality=80,alpha_quality=80,method=6,exact=True)
    Q=M.p('nenAnh',nen=1); Q.tu((x0,y0,.03),(x1,y0,.03),(x1,y1,.03),(x0,y1,.03),M.vl('nenAnh','#ffffff',10),1,[(0,1),(1,1),(1,0),(0,0)])
    M.xuat(f'{ra}/{ten}.bin',f'{ten}-nen.webp'); print(ten,'anh nen',W_,H_,os.path.getsize(f'{ra}/{ten}-nen.webp')//1024,'KB')
def ds_n(g): return [q for q in(getattr(g,'geoms',None) or [g]) if q.geom_type=='Polygon' and q.area>.05]
if __name__=='__main__':
    ra=sys.argv[2] if len(sys.argv)>2 else '../../assets/tools/shared/mo-hinh'
    for k in([q for q in CUM if CUM[q][1].startswith('song')] if sys.argv[1]=='het' else sys.argv[1].split(',')): nuong(k,ra) if k in NEN else CUM[k][0]().xuat(ra+'/'+CUM[k][1]+'.bin')
