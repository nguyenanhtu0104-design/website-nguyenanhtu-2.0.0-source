"""Vung Old Money, dung lai 01/01/2027: Vinhomes Golden River (Aqua, Lux 6), The Marq, Sunwah Pearl, The Grand Manhattan, Lancaster Lincoln, Lancaster Legacy.
Chan nha, so tang, cao do tang giu theo old_money.py (mat bang tang dien hinh, doi chieu lai anh ve tinh Esri). Mat dung theo anh chup cong trinh (Aqua, Marq, Sunwah, Legacy) va phoi canh chu dau tu (Grand Manhattan, Lincoln).
Uoc tinh: mat dung Lux 6, cac mat khuat khong co anh, chieu cao nha thap tang."""
from metropole import *
from old_money import moi_,quanh,tum_,mai_ho,cn_,don,gom,hcn,aqua,sb,gmh_,li_,lg_,lgF,GRX,ds,san_vuon,mai_xanh,bong_ng
def vs(b,W,tilt=(0,0),z=0):
    """diem anh ve tinh (khung b EPSG:3857, canh W diem) -> the gioi, tru do nghieng cua mai cao z"""
    def f(x,y): mx,my=b[0]+x/W*(b[2]-b[0]),b[3]-y/W*(b[3]-b[1]); return 480+(mx/111319.490793-NEO[1])*MLON-tilt[0]*z,270+(math.degrees(2*math.atan(math.exp(my/6378137))-math.pi/2)-NEO[0])*MLAT-tilt[1]*z
    return lambda *V:orient(Polygon([f(*q) for q in V]).buffer(0))
def nep(S,P,z0,z1,mat,buoc,w=.3,sau=.5,ra=.25,loc=None,min_=3):
    """song dung cao suot quanh thap"""
    for i,(A,B,d,a) in enumerate(canh(P,min_)):
        if loc and not loc(i,d,a): continue
        n=max(1,round(d/buoc))
        for k in range(n+1): t=k/n; S.hop(A[0]+(B[0]-A[0])*t+math.sin(a)*ra,A[1]+(B[1]-A[1])*t-math.cos(a)*ra,z0,w,sau,z1-z0,mat,a)
def dai_(S,P,z,h,mat,ra=.3): R=ngoai(P,ra); S.vach(R,z,z+h,mat); S.phang(R,z,mat,.6); S.phang(R.difference(P.buffer(-.15)),z+h,mat)
def nan_dinh(S,P,z0,z1,mat,buoc=1.2,w=.16,sau=.35):
    """man nan dung quanh mai, chi mat ngoai"""
    for A,B,d,a in canh(P):
        n=max(1,round(d/buoc)); ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux
        for k in range(n+1):
            x,y=A[0]+ux*d*k/n,A[1]+uy*d*k/n; f=lambda u,o:(x+ux*u+nx*o,y+uy*u+ny*o)
            S.tu((*f(-w,sau),z0),(*f(w,sau),z0),(*f(w,sau),z1),(*f(-w,sau),z1),mat); S.tu((*f(w,sau),z0),(*f(w,0),z0),(*f(w,0),z1),(*f(w,sau),z1),mat,.8); S.tu((*f(-w,0),z0),(*f(-w,sau),z0),(*f(-w,sau),z1),(*f(-w,0),z1),mat,.8)
# ================================================================ GOLDEN RIVER
BGR=[11878856,1207746,11879212,1208103]
def gr():
    A,L=aqua(); M,T,S,rng=moi_(*A,L,seed=51); vl=M.vl; LA=T['LAN']; X=vl('kinhAqua','#2c4a55',8); X2=vl('kinhAqua2','#3f626d',8); KD=vl('kinhToi','#1f2d33',8); KH=vl('khungAqua','#242c30'); SA=vl('sanAqua','#a3aaa9'); DA=vl('deAqua','#b5b1a6'); AM=vl('kinhAm','#c9a36a',8); VG=vl('chuVang','#c9a13c'); GLX=vl('kinhLux','#3d5a66',8); w,H=3.5,3.3; a=w/2
    m=mot(M,'aK'); tam_(m,w,0,H,X); tam_(m,w,H-.55,H,KH,-.04); [tam_(m,w,0,H,KH,-.1,.9,x-.06,x+.06) for x in(-a,0)]
    m=mot(M,'aJ'); tam_(m,w,0,H,X2); tam_(m,w,H-.55,H,KH,-.04); [tam_(m,w,0,H,KH,-.1,.9,x-.06,x+.06) for x in(-a,a*.3)]
    m=mot(M,'aB'); tam_(m,w,0,H,KD,.7,.8); m.hop(0,-.15,-.14,w,1.7,.3,SA,day=True); m.tu((-a,-.98,.16),(a,-.98,.16),(a,-.98,1.15),(-a,-.98,1.15),LA); tam_(m,w,0,H,SA,-.3,.85,-a,-a+.28)
    m=mot(M,'aD'); tam_(m,w,0,H,KH); [tam_(m,w,z,z+.18,SA,-.05,.6) for z in(.6,1.4,2.2)]
    m=mot(M,'aL'); tam_(m,w,0,H,GLX); tam_(m,w,H-.7,H,KH,-.03); [tam_(m,w,0,H,SA,-.16,.85,x-.05,x+.05) for x in(-a,)]
    m=mot(M,'aS'); tam_(m,4.4,0,5,AM,1,.6); m.hop(-2.2,.2,0,.7,.7,5,DA); m.hop(0,-.1,4.1,4.4,.9,.9,DA,day=True)
    zt=[]
    for j,(P,n) in enumerate(zip([*A,L],(50,50,42,36,50))):
        P=don(P,.35); lux=j==4; kt=23 if n>40 else 18; z=5+(n-1)*H
        def ch(i,k,nk,f,nn,g):
            if f==kt-2: return 'aD'
            if lux: return 'aL'
            if nk<=2: return 'aB' if nk==2 and k==i%2 else 'aK'
            u=(k*3+i)%8; return 'aB' if u in(2,3,6) else 'aJ' if u in(0,5) else 'aK'
        thap(M,P,0,1,5,lambda *_:'aS',4.4,None); dai_(S,P,4.35,1.1,DA,.5); thap(M,P,5,n-1,H,ch,w,T['MAI'],None)
        # dinh: dai toi, tren la man nan sang lech bac theo anh chup
        S.vach(P.buffer(.12,join_style=2),z-.2,z+1.5,KH); S.vach(trong(P,.3),z,z+1.5,KH,.7); nan_dinh(S,P,z+.9,z+3.9,SA,1.9,.12,.2); dai_(S,P,z+3.7,.4,SA,.2)
        q=trong(P,3.2); S.khoi(q,z,z+3,KH,T['MAI']); mai_ky(S,M,q,z+3,rng,SA,T['XAM'],12,(.6,1.8)); zt.append(z)
        if j==3:      # thap thap nhat co dai bien hieu huong song: chi goi y mau vang, khong viet chu
            e=max(canh(P),key=lambda t:t[2]); [S.hop(e[0][0]+math.cos(e[3])*t+math.sin(e[3])*.3,e[0][1]+math.sin(e[3])*t-math.cos(e[3])*.3,z-.1,.5,.2,1.4,VG,e[3]) for t in np.arange(1.5,e[2]-1,.95)]
    v=vs(BGR,1096); KEM=T['KEM']; XA=vl('xanhMai','#a9cfc0'); TR=vl('trangTruong','#e3dfd5'); CAM=vl('camTruong','#c98f5f'); PV=vl('mangNang','#6f7b80',8)
    # nha sinh hoat, nha the thao mai xanh, truong hoc hanh lang, mang nang
    a1=v((520,655),(570,700),(510,765),(460,720)); a2=v((577,722),(655,795),(607,858),(525,775)); a3=v((785,652),(838,690),(692,850),(635,905),(605,862)); a4=v((690,597),(765,655),(718,690),(650,636)); tr=[a1,a2,a3]
    m=mot(M,'hK'); tam_(m,w,0,3.5,TR); tam_(m,w,.9,2.9,X2,-.03,.9,-a*.75,a*.75); m.hop(0,-.15,-.1,w,.5,.25,TR,day=True)
    m=mot(M,'hL'); tam_(m,w,0,3.5,X2,1.1,.6); m.hop(0,.2,-.15,w,1.9,.35,TR,day=True); m.tu((-a,-.7,.2),(a,-.7,.2),(a,-.7,1.2),(-a,-.7,1.2),KEM); m.hop(-a,-.4,0,.3,.5,3.5,TR)
    thap(M,a1,0,2,3.8,lambda i,k,nk,f,nn,g:'hK' if k%3==2 else 'hL',w,T['MAI'],TR); mai_ky(S,M,a1,7.6,rng,TR,T['XAM'],8,(.8,1.8))
    thap(M,a2,0,2,4.2,lambda *_:'hK',w,None); S.vach(ngoai(a2,.5),8.2,9.1,TR); S.phang(ngoai(a2,.5),9.1,XA)
    thap(M,a3,0,5,3.5,lambda i,k,nk,f,nn,g:'hL' if nk>6 else 'hK',w,T['LAT'],TR); e=max(canh(a3.minimum_rotated_rectangle),key=lambda t:t[2]); c=a3.centroid
    for t in np.arange(-e[2]*.44,e[2]*.24,4.2): S.hop(c.x+math.cos(e[3])*t,c.y+math.sin(e[3])*t,17.5,.9,11,1.8,CAM if int(t/4.2)%3==0 else TR,e[3])
    r=a4.minimum_rotated_rectangle; S.phang(a4,4.6,PV); S.phang(a4,4.4,SA,.6); S.vach(a4,4.4,4.6,SA); [S.hop(*p,0,.4,.4,4.5,SA,0) for p in list(r.exterior.coords)[:4]]
    san_=v((800,727),(842,760),(752,840),(715,806)); sb_=v((868,682),(918,640),(880,705),(842,740),(822,722)); S.phang(san_,.14,T['CO']); S.phang(sb_,.16,vl('sanTap','#5f9fa6')); vb=v((650,650),(708,695),(655,755),(600,710)); S.phang(vb,.13,T['CO']); rai_cay(M,vb,16,rng,(2,4.5),ten=('cay','buiCay'))
    hb_=[v((475,598),(500,632),(480,655),(450,676),(440,655),(455,628)),v((803,492),(832,505),(852,535),(842,588),(815,595),(800,572)),v((325,705),(345,735),(285,782),(270,760)),v((222,740),(266,770),(252,782),(218,757))]; hb_=[orient(q.buffer(-1.5).buffer(1.5)).difference(U([*A,L]).buffer(1)) for q in hb_]; hb_=[max(ds(q),key=lambda t:t.area) for q in hb_ if ds(q)]; [(S.phang(q.buffer(1.6),.17,T['LAT']),ho(M,q,.2,T['TRANG'],T['NUOC'])) for q in hb_]
    [M.dat('du',*q.exterior.coords[k],.2,0,1,k%4) for q in hb_ for k in range(0,len(q.exterior.coords)-1,5)]
    from bo_song import lo,duong
    lo_=lo((-752,1590),(-735,1622),(-600,1631),(-515,1640),(-470,1625),(-438,1600),(-462,1562),(-520,1468),(-552,1448),(-622,1508),(-660,1478)); D=U([*A,L,*tr,a4,san_,sb_,*hb_]); dg=duong([(-748,1606),(-690,1553),(-645,1506)],11,30).union(duong([(-742,1612),(-600,1622),(-515,1629),(-462,1612)],9)); S.phang(dg.difference(D.buffer(.3)),.16,T['NHUA']); D=D.union(dg); quanh(M,T,S,lo_,D,rng,230,7,False); [M.dat('xe',*LineString([(-742,1612),(-600,1622),(-515,1629)]).interpolate(q).coords[0],.2,.07,1,int(q)%16) for q in(20,75,130,180)]
    bong_ng(M,lo_.difference(D.buffer(1)),50,rng); return M,dict(a=A,l=L,z=zt)
# ================================================================ THE MARQ
def marq():
    A,B=[don(sb('the-marq',-1911,1619,k,0),.9) for k in 'ab']; CA,CB=[sb('the-marq',-1911,1619,k,3) for k in 'ab']; M,T,S,rng=moi_(A,B,seed=55); vl=M.vl; LA=T['LAN']; X=vl('kinhMarq','#33424b',8); X2=vl('kinhMarq2','#5d7683',8); KT=vl('manKinh','#31545a',8); DO=vl('dongMarq','#64504a'); BE=vl('beMarq','#cbb59c'); DA=vl('daMarq','#8b8580'); DG=vl('dongNep','#8a6a45'); AM=vl('kinhAm','#c9a36a',8); w,H=3.5,3.5; a=w/2; z0=H*1.6
    # anh chup: dai be tong be moi tang, kinh toi lien; dau hoi la tuong nau dac; mat trong la vach kinh dung
    m=mot(M,'qK'); tam_(m,w,0,H,X); m.hop(0,-.12,2.55,w,.4,1.1,BE,day=True); [tam_(m,w,0,2.55,DO,-.05,.8,x-.05,x+.05) for x in(-a,0)]
    m=mot(M,'qB'); tam_(m,w,0,H,X,.9,.7); m.hop(0,-.1,2.55,w,1.9,1.1,BE,day=True); m.tu((-a,-.95,.15),(a,-.95,.15),(a,-.95,1.1),(-a,-.95,1.1),LA); tam_(m,w,0,2.55,DO,-.2,.8,-a,-a+.2)
    m=mot(M,'qD'); tam_(m,w,0,H,DO); tam_(m,w,H-.06,H,X,-.02,.7)
    m=mot(M,'qE'); tam_(m,w,0,H,DO); tam_(m,w,.7,2.6,X,-.03,.9,-.6,.6); m.hop(0,-.1,2.6,w,.3,.25,BE)
    m=mot(M,'qG'); tam_(m,w,0,H,KT); [tam_(m,w,0,H,DG,-.14,.85,x-.06,x+.06) for x in(-a,-a/3,a/3)]; tam_(m,w,H-.5,H,X,-.03)
    m=mot(M,'qT'); tam_(m,w,0,H,X2); tam_(m,w,0,H,DO,-.06,.8,-a-.05,-a+.05); tam_(m,w,H-.3,H,BE,-.06)
    m=mot(M,'qS'); tam_(m,4.2,0,z0,AM,.8,.6); m.hop(-2.1,.1,0,.9,.9,z0,DA); m.hop(0,-.3,z0-1,4.2,1.4,1,DG,day=True)
    D=U([A,B]); g0=-46
    for P,C in((A,CA),(B,CB)):
        def ch(i,k,nk,f,nn,g):
            d=abs((g-g0)%180); d=min(d,180-d); doc=d<30             # canh song song truc day
            if nk<=1: return 'qD' if i%2 else 'qG'
            if f>=nn-2: return 'qT'
            if nk<=3: return 'qE' if (i+k)%2 else 'qG'
            if nk>=10 and k<3: return 'qD'
            return 'qB' if k%4==2 else 'qK'
        thap(M,P,0,1,z0,lambda *_:'qS',4.2,None); dai_(S,P,z0-.5,.7,BE,.35); thap(M,P,z0,24,H,ch,w,T['LAT'],None); z=z0+24*H; S.vach(P.buffer(.2,join_style=2),z-.9,z+1.2,BE); S.vach(trong(P,.25),z,z+1.2,BE,.75); S.phang(P.buffer(.2,join_style=2).difference(trong(P,.25)),z+1.2,BE)
        C=orient(C.intersection(P.buffer(-1.2))); q=trong(C,.3); S.vach(q,z,z+7.6,KT); nan_dinh(S,q,z,z+8.2,DG,1.15,.1,.35); S.phang(q,z+6.9,T['MAI']); S.vach(trong(q,.15),z+6.9,z+7.6,KT,.6); mai_ky(S,M,q,z+6.9,rng,T['XAM'],BE,10,(.5,1.1)); v=P.buffer(-.8).difference(C.buffer(1.2)); S.phang(v.difference(v.buffer(-2)),z+.12,T['CO']); rai_cay(M,v,26,rng,(1.2,3.4),z,ten=('buiCay','cay','buiCay','dua'))
    hb_=orient(cn_(-1939,1639,24,5,-46).intersection(A.buffer(-1.2))); z=z0+24*H+.05; hb_=orient(hb_.difference(CA.buffer(.6))); hb_.area>30 and ho(M,hb_,z,T['TRANG'],T['NUOC'])
    lo_=orient(D.convex_hull.buffer(5)); quanh(M,T,S,lo_,D,rng,50,3,False); q=D.centroid; c=min(D.convex_hull.exterior.coords,key=lambda p:p[1]); S.hop(c[0]-6,c[1]+6,4.2,13,5,.45,DG,r_(-46),day=True); [S.hop(c[0]-6+t,c[1]+6-t,0,.7,.7,4.2,DA,r_(-46)) for t in(-4,4)]; bong_ng(M,lo_.difference(D.buffer(1)),16,rng); return M,dict(a=A,b=B,z=z0+24*H+8.2)
r_=math.radians
# ================================================================ SUNWAH PEARL
BSW=[11879668,1207966,11879933,1208231]
def sunw():
    f=lambda k,i:don(sb('sunwah-pearl',147,1740,k,i),.8); De,WH,SH,GH,G2=f('w',0),f('w',1),f('s',0),f('g',0),f('g',1); M,T,S,rng=moi_(De,seed=57); vl=M.vl; LA=T['LAN']; X=vl('kinhSunw','#2a4a5e',8); X2=vl('kinhSunw2','#1d3441',8); XT=vl('kinhDinh','#3d7180',8); TR=vl('trangSunw','#dfe2e3'); XA=vl('xamSunw','#9aa4aa'); DE=vl('deSunw','#2b3136'); GO=vl('goSunw','#b98a4c'); AM=vl('kinhAm','#c9a36a',8); w,H=3.5,3.26; z0=21.3; a=w/2
    # anh chup: hai canh thap la dai trang xen kinh xanh tham, giua la mang kinh toi lien; de toi vien trang
    m=mot(M,'pK'); tam_(m,w,0,H,X); m.hop(0,-.1,2.45,w,.28,.95,TR); tam_(m,w,0,2.45,TR,-.08,.9,-a,-a+.32); tam_(m,w,0,2.45,DE,-.04,.8,a*.2,a*.2+.07)
    m=mot(M,'pB'); tam_(m,w,0,H,X2,.8,.75); m.hop(0,-.15,2.75,w,1.8,.5,TR,day=True); m.tu((-a,-.95,0),(a,-.95,0),(a,-.95,1),(-a,-.95,1),LA); tam_(m,w,0,2.75,TR,-.25,.9,-a,-a+.35)
    m=mot(M,'pG'); tam_(m,w,0,H,X2); tam_(m,w,H-.35,H,DE,-.03,.8); [tam_(m,w,0,H,DE,-.08,.9,x-.05,x+.05) for x in(-a,0)]
    m=mot(M,'pD'); tam_(m,w,0,H,TR); tam_(m,w,.8,2.45,X2,-.03,.9,-.5,.5)
    m=mot(M,'pT'); tam_(m,w,0,H,XT); tam_(m,w,H-.3,H,TR,-.05); [tam_(m,w,0,H,TR,-.07,.85,x-.05,x+.05) for x in(-a,)]
    h5=z0/5
    m=mot(M,'pS'); tam_(m,4.2,0,h5,AM,.8,.6); m.hop(-2.1,.1,0,.6,.9,h5,DE); m.hop(0,-.1,h5-.8,4.2,.9,.8,DE,day=True)
    m=mot(M,'pP'); tam_(m,4.2,0,h5,X2); m.hop(0,-.12,h5-.75,4.2,.34,.55,TR); tam_(m,4.2,0,h5,DE,-.1,.9,-2.1,-1.75); tam_(m,4.2,1,1.15,DE,-.05)
    c3=U([WH,SH,GH]); thap(M,De,0,5,h5,lambda i,k,nk,f_,n,g:'pP' if f_ else 'pS',4.2,T['DA'],DE); 
    v=vs(BSW,1096,(0,-.15),z0); hb_=[orient(q.difference(c3.buffer(1.5))) for q in(v((452,442),(530,405),(540,430),(450,470)),v((515,452),(545,445),(635,622),(606,642)))]; san_vuon(M,De,z0,T,rng,U([c3,*[t.buffer(1.5) for t in hb_]]),90); [ho(M,max(ds(q),key=lambda t:t.area),z0+.15,T['TRANG'],T['NUOC']) for q in hb_]
    v0=vs(BSW,1096,(0,-.15),10); mh=v0((530,712),(675,640),(688,664),(545,740)); S.khoi(mh,9.2,9.9,GO,GO); S.phang(mh,9.2,GO,.6); e=max(canh(mh),key=lambda t:t[2]); [S.hop(*q,0,.6,.6,9.2,DE,e[3]) for q in list(mh.buffer(-.8).exterior.coords)[:4]]
    for t in(.2,.42,.64,.86): c=mh.centroid; x,y=c.x+math.cos(e[3])*(t-.53)*e[2],c.y+math.sin(e[3])*(t-.53)*e[2]; S.phang(cn_(x,y,3.2,3.2,math.degrees(e[3])+45),9.95,DE)
    tp=v0((610,705),(680,672),(697,715),(628,750)); S.phang(tp,.18,T['CO']); ho(M,tp.buffer(-1.5),.22,T['TRANG'],T['NUOC'])
    def pt(n_):
        def ch(i,k,nk,f_,nn,g):
            tr_=f_>=nn-4
            if nk>=7: return 'pT' if tr_ else 'pG' if nk*.36<=k<nk*.64 else 'pB' if (k*3+i)%4==1 else 'pK'
            if nk>=3: return 'pT' if tr_ else 'pB' if (k+i)%3==1 else 'pK'
            return 'pG' if i%3 else 'pD'
        return ch
    def dinh_(P,z,h=4.4):       # khung trang noi cao hon mai, goc mo, khoi ky thuat ben trong
        khung_dinh(S,trong(P,.3),z,z+h,TR,.7); S.vach(trong(P,2.2),z,z+h-1.2,XA); S.phang(trong(P,2.2),z+h-1.2,T['LAT']); mai_ky(S,M,trong(P,2.6),z+h-1.2,rng,T['XAM'],TR,12,(.6,1.8)); S.vach(P.buffer(.15),z-.3,z+1.1,TR); S.vach(trong(P,.2),z,z+1.1,TR,.8)
    for P,n in((WH,44),(SH,39),(GH,39)):
        thap(M,P,z0,n,H,pt(n),w,T['LAT'],None); z=z0+n*H
        if P is not GH: dinh_(P,z)
        else: P_=max(ds(P.difference(G2.buffer(-.5))),key=lambda t:t.area); S.vach(P_.buffer(.15),z-.3,z+1.1,TR); S.vach(trong(P_,.2),z,z+1.1,TR,.8)
    thap(M,G2,z0+39*H,5,H,lambda *_:'pT',w,T['LAT'],TR); z=z0+44*H; c=G2.centroid; t=np.linspace(0,TAU,37); S.phang(trong(G2,.4),z+.15,DE); S.phang(orient(c.buffer(7.5,24).difference(c.buffer(6.5,24))),z+.3,vl('vangBai','#e2b93b')); e=max(canh(G2.minimum_rotated_rectangle),key=lambda q:q[2]); [S.phang(cn_(c.x+math.cos(e[3])*u,c.y+math.sin(e[3])*u,.8,6,math.degrees(e[3])),z+.3,T['TRANG']) for u in(-1.8,1.8)]; S.phang(cn_(c.x,c.y,3.6,.8,math.degrees(e[3])),z+.3,T['TRANG'])
    # mai phia nam Golden House: vuon va khoi penthouse trang
    z=z0+39*H; v2=GH.difference(G2.buffer(1)).buffer(-1.5); q=max(ds(v2),key=lambda t_:t_.area); eg=max(canh(GH.minimum_rotated_rectangle),key=lambda t_:t_[2]); gc=GH.minimum_rotated_rectangle.centroid; sg=1 if math.sin(eg[3])<0 else -1; pc=max(ds(q.intersection(cn_(gc.x+sg*math.cos(eg[3])*eg[2]*.4,gc.y+sg*math.sin(eg[3])*eg[2]*.4,eg[2]*.24,60,math.degrees(eg[3])))),key=lambda t_:t_.area); S.phang(v2,z+.1,T['GO'] if 'GO' in T else GO); S.khoi(trong(pc,1.2),z,z+4.2,TR,T['LAT']); mai_ky(S,M,trong(pc,2),z+4.2,rng,GO,TR,6,(.5,1.4)); w_=v2.difference(pc.buffer(1)); S.phang(w_.difference(w_.buffer(-3)),z+.18,T['CO']); rai_cay(M,w_,30,rng,(1.4,3.4),z,ten=('cay','buiCay','dua'))
    from bo_song import lo
    lo_=lo((78,1772),(130,1800),(190,1800),(252,1712),(205,1672),(126,1655)); D=U([De,mh,tp]); quanh(M,T,S,lo_,D,rng,120,6,False); bong_ng(M,lo_.difference(D.buffer(1)),24,rng); return M,dict(w=WH,s=SH,g=GH,de=De,z=(164.7,148.4))
# ================================================================ THE GRAND MANHATTAN
def gmh():
    K,A1,A2,A3=gmh_(); d1=K((311,211),(562,211),(562,585),(658,585),(658,707),(311,707)); d2=K(*hcn(562,236,1025,402)); M,T,S,rng=moi_(A1,A2,A3,seed=58); vl=M.vl; LA=T['LAN']; X=vl('kinhGMH','#5f8291',8); KD=vl('kinhToi','#1f2c33',8); XA=vl('xamGMH','#33383e'); XB=vl('xanhNhom','#47535f'); TR=vl('trangGMH','#e3e2dd'); XL=vl('kinhAvani','#3c8f8b',8); XL2=vl('kinhAvani2','#5fb0a6',8); AM=vl('kinhAm','#c9a36a',8); DE=vl('deGMH','#33383d'); w,H=3.5,3.3; a=w/2
    # phoi canh: tuong nhom xam xanh dam, ban cong trang lech trai phai tung tang, khung trang cao suot dut o cac tang khac nhau
    m=mot(M,'hK'); tam_(m,w,0,H,XA); tam_(m,w,.45,2.85,X,-.04,.95,-a*.72,a*.72); tam_(m,w,0,.1,XB,-.05)
    m=mot(M,'hQ'); tam_(m,w,0,H,XB); tam_(m,w,.45,2.85,X,-.04,.95,-a*.2,a*.85); tam_(m,w,0,.1,XA,-.05)
    for t_,s in(('hZ',1),('hY',-1)):
        m=mot(M,t_); tam_(m,w,0,H,KD,.7,.75); x0,x1=(-a,a*.25) if s>0 else(-a*.25,a); c=(x0+x1)/2; m.hop(0,0,-.12,w,1.3,.26,TR,day=True); m.hop(c,-1.05,-.12,x1-x0,.9,.26,TR,day=True); m.tu((x0,-1.45,.1),(x1,-1.45,.1),(x1,-1.45,1.1),(x0,-1.45,1.1),LA); xa=a if s>0 else -a; tam_(m,w,0,H,TR,-.3,.9,min(xa,xa-s*.5),max(xa,xa-s*.5))
    m=mot(M,'hD'); tam_(m,w,0,H,XA); tam_(m,w,.9,2.3,KD,-.03,.9,-.4,.4)
    m=mot(M,'hV'); tam_(m,3.4,0,3.7,XL); tam_(m,3.4,1.8,3.7,XL2,-.02,.9,0,1.7); [tam_(m,3.4,0,3.7,TR,-.3,.95,x-.07,x+.07) for x in(-1.7,)]; tam_(m,3.4,3.35,3.7,DE,-.05)
    m=mot(M,'hS'); tam_(m,4.5,0,4.8,AM,1,.6); m.hop(-2.25,.1,0,.6,.9,4.8,DE); m.hop(0,-.2,4,4.5,1,.8,DE,day=True)
    m=mot(M,'hA'); tam_(m,w,0,4.4,AM,1.6,.65); m.hop(-a,.3,0,.5,.6,4.4,DE); m.hop(0,-.1,-.2,w,.5,.4,DE,day=True)
    thap(M,d1,0,2,4.8,lambda *_:'hS',4.5,None); thap(M,d1,9.6,4,3.7,lambda *_:'hV',3.4,T['DA'],None); z=24.4; thap(M,d2,0,2,4.8,lambda *_:'hS',4.5,T['DA'],DE); q=K(*hcn(565,238,1023,361)); thap(M,q,9.6,4,3.7,lambda *_:'hV',3.4,None)
    for r in(d1,q): dai_(S,r,9.2,.7,DE,.35); dai_(S,r,z-.3,1.3,DE,.3)
    hp=[K(*hcn(*b)) for b in((482,348,548,570),(463,262,548,322))]; san_vuon(M,d1,z,T,rng,U([A2,A3,*[t.buffer(1.5) for t in hp]]),46); [ho(M,t,z+.1,T['TRANG'],T['NUOC']) for t in hp]
    zt=z+32*H
    for j,P in enumerate((A1,A2,A3)):
        H0=4.4; H2=(zt-z-H0)/32*1.0; n=32; hh=(zt-z)/n
        def ch(i,k,nk,f,nn,g):
            if f==0: return None
            if nk<=2: return 'hD' if nk==1 or k else 'hK'
            u=(k+i*2)%7
            if u in(1,4): return 'hZ' if f%2 else 'hY'
            return 'hQ' if u in(2,6) else 'hK'
        thap(M,P,z,n,hh,ch,w,T['MAI'],None); thap(M,P,z,1,hh,lambda *_:'hA',w,None)
        # khung trang cao suot, dinh giat bac
        for i,(A,B,d,an) in enumerate(canh(P,9)):
            nk=max(1,round(d/w)); 
            for k in range(nk+1):
                u=(k+i*2)%7
                if u in(1,2,5): t=k/nk; zz=(zt+5.2,zt-7*hh,zt+2)[(k+i)%3]; S.hop(A[0]+(B[0]-A[0])*t+math.sin(an)*.55,A[1]+(B[1]-A[1])*t-math.cos(an)*.55,z+hh,.45,1.3,zz-z-hh,TR if u!=5 else XB,an)
        S.vach(P.buffer(.1,join_style=2),zt-.2,zt+2.2,XA); S.vach(trong(P,.3),zt,zt+2.2,XA,.75); S.phang(P.buffer(.1,join_style=2).difference(trong(P,.3)),zt+2.2,XA)
        r=orient(P.minimum_rotated_rectangle); e=max(canh(r),key=lambda t:t[2]); c=r.centroid
        for u,l in((-.24,.3),(.2,.34)):      # hai khoi dinh cao hon mai
            b=cn_(c.x+math.cos(e[3])*e[2]*u,c.y+math.sin(e[3])*e[2]*u,e[2]*l,40,math.degrees(e[3])).intersection(P.buffer(-1.4))
            for q_ in ds(b): hk=5.6 if u<0 else 4.2; S.khoi(q_,zt,zt+hk,XA,T['MAI']); nan_dinh(S,q_,zt,zt+hk+.3,XB,2.4,.12,.25); mai_ky(S,M,q_,zt+hk,rng,T['XAM'],TR,6,(.6,1.6))
    hm=K(*hcn(322,402,432,446)).intersection(A2.buffer(-1)); ho(M,orient(hm),zt+.6,T['TRANG'],T['NUOC'])       # ho boi mai thay tren anh ve tinh
    cv=K((565,405),(1050,405),(1050,585),(660,585),(660,570),(565,570)); S.phang(cv,.08,T['DA']); [S.phang(K(*hcn(*b)),.14,T['CO']) for b in((628,445,698,500),(750,440,850,490),(855,425,905,520),(925,440,1010,512),(575,510,735,525),(750,512,900,530))]; S.phang(K(*hcn(1012,453,1034,540)),.14,T['NUOC']); rai_cay(M,cv.buffer(-2),60,rng,(3.5,7),ten=('dua','cay','cay2')); bong_ng(M,cv,46,rng)
    lo_=K(*hcn(285,205,1062,728)); D=U([d1,d2,cv]); S.phang(lo_.difference(D.buffer(.4)).difference(K(*hcn(700,585,1062,728))),.05,T['LAT']); viahe(M,LineString(K(*hcn(290,215,1055,720)).exterior.coords),9,rng,D.buffer(1.5)); return M,dict(a=[A1,A2,A3],z=zt+4)
# ================================================================ LANCASTER LINCOLN
def nhip(P,ds_,ra=.9):
    """them o loi doc hai canh dai: ds_ = [(t0,t1,phia)]"""
    r=orient(P.minimum_rotated_rectangle); E=sorted(canh(r),key=lambda t:-t[2])[:2]; o=[P]
    for t0,t1,s in ds_:
        A,B,d,a=E[s]; f=lambda t,u:(A[0]+math.cos(a)*d*t+math.sin(a)*u,A[1]+math.sin(a)*d*t-math.cos(a)*u); o.append(Polygon([f(t0,-.5),f(t1,-.5),f(t1,ra),f(t0,ra)]))
    return orient(U(o).buffer(.3,join_style=2).buffer(-.3,join_style=2).simplify(.08))
def lli():
    R,A,B,N,O=li_(); M,T,S,rng=moi_(A,B,O,seed=59); vl=M.vl; LA=T['LAN']; X=vl('kinhLin','#3c4d59',8); KD=vl('kinhToi','#2a353c',8); NA=vl('nauLin','#a39384'); NA2=vl('nauLin2','#c0b2a1'); BE=vl('beLin','#d3c6b2'); XO=vl('kinhVP','#6f8790',8); DG=vl('dongLin','#9a7a55'); AM=vl('kinhAm','#c9a36a',8); w,H=3.5,3.4; a=w/2
    # phoi canh: tru dung mau nau xam suot than, o kinh hep, tu tang 31 chuyen mau kem va giat cap, dai phao moi bac
    def mod(t,m1,m2):
        m=mot(M,t+'C'); tam_(m,w,0,H,m1); [tam_(m,w,.5,2.85,X,-.04,.9,x-.55,x+.55) for x in(-a*.48,a*.48)]; tam_(m,w,0,H,m2,-.28,.95,-a,-a+.34); tam_(m,w,H-.28,H,m2,-.1)
        m=mot(M,t+'B'); tam_(m,w,0,H,KD,.7,.75); m.hop(0,-.1,-.15,w,1.6,.32,m2,day=True); m.tu((-a,-.88,.16),(a,-.88,.16),(a,-.88,1.1),(-a,-.88,1.1),LA); tam_(m,w,0,H,m1,-.25,.95,-a,-a+.4)
        m=mot(M,t+'W'); tam_(m,w,0,H,m1); tam_(m,w,.8,2.5,X,-.04,.9,-.45,.45); tam_(m,w,H-.28,H,m2,-.1)
    mod('i',NA,NA2); mod('j',BE,T['TRANG'])
    m=mot(M,'iG'); tam_(m,4,0,5,AM,.9,.6); m.hop(-2,.1,0,.8,.9,5,NA); m.hop(0,-.2,4.2,4,1.1,.8,NA2,day=True)
    ch=lambda t:(lambda i,k,nk,f,nn,g:t+'W' if nk==1 else t+'B' if k%4==1 else t+'C')
    zt=0
    for P,n,nh in((A,39,((0,.13,0),(.2,.32,0),(.45,.55,0),(.68,.8,0),(.87,1,0),(0,.13,1),(.24,.36,1),(.5,.62,1),(.87,1,1))),(B,38,((0,.14,0),(.25,.38,0),(.6,.74,0),(.86,1,0),(0,.14,1),(.3,.42,1),(.58,.7,1),(.86,1,1)))):
        z0=5+7*H; ch8=ngoai(nhip(P,nh),.5); thap(M,ch8,0,1,5,lambda *_:'iG',4,None); dai_(S,ch8,4.6,.8,NA2,.4); thap(M,ch8,5,7,H,ch('i'),w,T['DA'],None); dai_(S,ch8,z0-.5,1.3,BE,.5); z=z0; q=nhip(P,nh)
        for m_,co,t in((22,1.5,'i'),(5,1.9,'j'),(n-35,2.2,'j')):
            thap(M,q,z,m_,H,ch(t),w,T['LAT'],None); z+=m_*H; dai_(S,q,z-.6,1.5,BE,.55); e=q; tr=orient(q.buffer(-co,join_style=2)); v=q.buffer(-.7).difference(tr); rai_cay(M,v,12,rng,(1.1,2.2),z,ten=('buiCay',)); q=tr
        # vom dinh: khoi ky thuat va cot tru kieu co dien
        S.khoi(trong(q,.8),z,z+5,BE,T['MAI']); nan_dinh(S,trong(q,.6),z,z+5.4,T['TRANG'],3.4,.3,.6); dai_(S,trong(q,.6),z+4.6,1,T['TRANG'],.8); mai_ky(S,M,trong(q,2),z+5,rng,T['XAM'],BE,9,(.6,1.4)); zt=z+5
    # khoi van phong, tien ich 8 tang bo cong, song dong thau dung, ho boi mai
    O=orient(O.buffer(-7).buffer(7,quad_segs=8)); m=mot(M,'iO'); tam_(m,2.4,0,4,XO); [tam_(m,2.4,0,4,DG,-.25,.95,x-.07,x+.07) for x in(-1.2,0)]; m.hop(0,-.1,3.55,2.4,.3,.45,DG)
    m=mot(M,'iV'); tam_(m,2.4,0,4,AM,.9,.6); tam_(m,2.4,0,4,DG,-.1,1,-1.2,-.95); m.hop(0,-.25,3.4,2.4,1,.6,DG,day=True)
    thap(M,O,0,8,4,lambda i,k,nk,f,nn,g:'iO' if f else 'iV',2.4,T['LAT'],None); dai_(S,O,31.4,1.6,DG,.35); hm=R(770,515,858,678).intersection(O.buffer(-2.5)); ho(M,orient(hm),32,T['TRANG'],T['NUOC']); rai_cay(M,O.buffer(-1),18,rng,(1.5,3.4),32,tranh=hm.buffer(1),ten=('buiCay','dua','cay'))
    gz=R(1000,345,1095,392); S.khoi(gz,3.6,4.1,DG,T['CO']); [S.hop(*p,0,.35,.35,3.6,DG,0) for p in list(gz.buffer(-.6).exterior.coords)[:4]]
    cv=R(950,470,1098,700); S.phang(cv,.1,T['CO']); ho(M,R(1035,627,1095,655),.15,T['LAT'],T['NUOC']); D=U([ngoai(A,1.6),ngoai(B,1.6),O,gz]); lo_=R(690,245,1290,745); quanh(M,T,S,lo_,D,rng,100,4,False); bong_ng(M,lo_.difference(D.buffer(1)),24,rng); return M,dict(a=A,b=B,o=O,z=zt)
# ================================================================ LANCASTER LEGACY
BLE=[11876231,1205349,11876414,1205533]
def lle():
    from bo_song import lo
    A,B,C=lg_(); de=lo((-3268,-797),(-3246,-800),(-3224,-826),(-3203,-834),(-3205,-868),(-3221,-882),(-3216,-894),(-3222,-924),(-3234,-926),(-3280,-908),(-3308,-893),(-3314,-862),(-3290,-840)); de=orient(U([de,A.buffer(1),B.buffer(1),C.buffer(1)]).buffer(-7).buffer(7,quad_segs=7).union(U([A,B,C]).buffer(.8)).buffer(-2.5).buffer(2.5,quad_segs=5).simplify(.12)); M,T,S,rng=moi_(de,seed=60); vl=M.vl; LA=T['LAN']
    X=vl('kinhLeg','#34536a',8); X2=vl('kinhLeg2','#4c7695',8); KD=vl('kinhToi','#1d282f',8); DE=vl('denLeg','#3a3e42'); XA=vl('xamLeg','#6d7174'); TR=vl('trangLeg','#dadbd8'); CU=vl('dongLeg','#b4694a'); DA=vl('daLeg','#b9b2a6'); w,H=3.4,3.45; a=w/2
    # anh chup: thap kinh xanh tham, ban cong trang, mang tuong xam dac; de bo cong, hai tang duoi kinh toi, ba dai gom dong, tang tren kinh lon nep dong
    m=mot(M,'yK'); tam_(m,w,0,H,X); tam_(m,w,H-.35,H,DE,-.04); [tam_(m,w,0,H,DE,-.22,.9,x-.06,x+.06) for x in(-a,-a/3,a/3)]
    m=mot(M,'yB'); tam_(m,w,0,H,X2,.7,.75); m.hop(0,-.2,-.16,w,1.8,.34,TR,day=True); m.tu((-a,-1.08,.18),(a,-1.08,.18),(a,-1.08,1.15),(-a,-1.08,1.15),LA); tam_(m,w,0,H,DE,-.3,.9,-a,-a+.22)
    m=mot(M,'yD'); tam_(m,w,0,H,DE); tam_(m,w,0,H,XA,-.03,.9,-a*.3,a*.3); tam_(m,w,.9,2.3,KD,-.06,.9,a*.45,a*.85)
    m=mot(M,'yN'); tam_(m,w,0,H,DE); [tam_(m,w,0,H,XA,-.14,1,x-.05,x+.05) for x in(-a*.75,-a*.25,a*.25,a*.75)]
    m=mot(M,'yG'); tam_(m,2.4,0,5,KD); tam_(m,2.4,0,5,DE,-.05,.9,-1.2,-1.1); tam_(m,2.4,4.85,5,DE,-.05)
    m=mot(M,'yP'); tam_(m,2.4,0,4.4,X2); tam_(m,2.4,0,4.4,DE,-.06,.9,-1.2,-1.12); tam_(m,2.4,3.4,4.4,DA,-.06)
    m=mot(M,'yT'); tam_(m,2.4,0,7,X2); tam_(m,2.4,0,7,CU,-.3,1,-1.2,-.98); tam_(m,2.4,3.4,3.55,DE,-.05)
    for z_,t_ in((0,'yG'),(5,'yG'),(10.6,'yP'),(15.6,'yT')): thap(M,de,z_,1,1,lambda *_,t_=t_:t_,2.4,None)
    S.phang(de,25,T['DA'])
    for z_,h_ in((10,.6),(15,.6),(22.6,.5)): dai_(S,de,z_,h_,CU,.75)
    S.vach(de.buffer(.15),23.1,26.1,DE); nan_dinh(S,de.buffer(.15),23.1,26,XA,1.6,.08,.16); S.vach(de.buffer(-.15),25,26.1,DE,.7); S.phang(de.buffer(.15).difference(de.buffer(-.15)),26.1,DE)
    CA=U([A,B,C]); z=25; v=vs(BLE,381,(-.21,.22),25); hb_=v(*[(x-466,y-269) for x,y in((745,403),(775,403),(781,410),(774,442),(755,470),(736,488),(720,484),(728,440))]); hb_=max(ds(hb_.intersection(de.buffer(-1.5)).difference(CA.buffer(1.5))),key=lambda t:t.area); san_vuon(M,de,z,T,rng,U([CA,hb_.buffer(2)]),60); ho(M,orient(hb_),z+.15,T['TRANG'],T['NUOC']); zs=[]
    for j,P in enumerate((A,B,C)):
        n=33
        def ch(i,k,nk,f,nn,g):
            if f==14: return 'yN'
            if nk<=2: return 'yD' if i%2 else 'yN'
            if f>=nn-3 and j: return 'yN' if k%2 else 'yK'
            if nk<=4: return 'yK' if k%2 else 'yD'
            return 'yB' if (k%5) in(1,2,3) else 'yK' if k%5==0 else 'yN'
        thap(M,P,z,n,H,ch,w,T['LAT'],None); zt=z+n*H; zs.append(zt+7); S.vach(P.buffer(.1,join_style=2),zt-.3,zt+1.2,DE); S.vach(trong(P,.25),zt,zt+1.2,DE,.75); S.phang(P.buffer(.1,join_style=2).difference(trong(P,.25)),zt+1.2,DE); dai_(S,P,z+14*H,.35,TR,.35)
        if j: nan_dinh(S,P,zt+1,zt+7,XA,1.25,.1,.25); dai_(S,P,zt+6.6,.5,DE,.3); q=trong(P,2.4); S.khoi(q,zt,zt+4,DE,T['MAI']); mai_ky(S,M,q,zt+4,rng,T['XAM'],TR,9,(.6,1.6))
        else:
            hm=orient(lgF((-3236,-847),[(405,522),(470,522),(470,508),(405,508)],o=(420,531)).intersection(P.buffer(-1))); ho(M,hm,zt+.6,T['TRANG'],T['NUOC']); v=P.buffer(-1.2); tu=max(ds(P.buffer(-3).difference(hm.buffer(2.5))),key=lambda t:t.area); S.khoi(tu,zt,zt+5,DE,T['MAI']); nan_dinh(S,tu,zt,zt+7,XA,1.4,.1,.25); mai_ky(S,M,tu,zt+5,rng,T['XAM'],TR,9,(.6,1.6)); rai_cay(M,v.difference(tu.buffer(.5)),22,rng,(1.2,2.8),zt,tranh=hm.buffer(.8),ten=('dua','buiCay','buiCay'))
    # mai don sanh hai ben mui thuyen, lat san xoe dong
    lo_=orient(de.convex_hull.buffer(7)); quanh(M,T,S,lo_,U([de,Point(-3211,-888).buffer(6),Point(-3222,-820).buffer(6)]),rng,46,3,False)
    for x,y,g in((-3211,-888,20),(-3222,-820,-55)): S.hop(x,y,5.2,9,6,.4,TR,r_(g),day=True); [S.hop(x+t*math.cos(r_(g)),y+t*math.sin(r_(g)),0,.35,.35,5.2,TR,0) for t in(-3.5,3.5)]; S.phang(cn_(x,y,14,9,g).difference(de.buffer(.2)),.14,CU)
    bong_ng(M,lo_.difference(de.buffer(1)),20,rng); return M,dict(a=A,b=B,c=C,de=de,z=zs)
if __name__=='__main__': globals()[sys.argv[1]]()[0].xuat(sys.argv[2])
