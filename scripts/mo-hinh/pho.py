"""Nha pho: Haruka (vi tri tung day theo anh ve tinh). Artisan Park co tep rieng artisan.py.
Cach dung: python3 pho.py haruka tep.bin"""
from nha import *
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); AI,ra=sys.argv[1:3]
def mat(L,s,ds,z,m,ao=.9,y=.5):
    """o cua tren mat truoc (s=-1) hoac mat sau (s=1) cua nha don vi 1x1: ds (tam x, rong, z0, z1)"""
    yy=s*(y+.004)
    for x,w,a,b in ds:
        P=[(x-w/2,yy,z+a),(x+w/2,yy,z+a),(x+w/2,yy,z+b),(x-w/2,yy,z+b)]; L.tu(*(P if s<0 else [P[1],P[0],P[3],P[2]]),m,ao)
def haruka():
    M=MoHinh((-534,W(-640))); caycoi(M); vl=M.vl; rng=np.random.default_rng(3)
    TR=vl('trang','#efede6'); BE=vl('be','#cfc3b0'); GACH=vl('gachDe','#a66f55'); NAU=vl('nau','#6f5a4a'); KINH=vl('kinh','#3b4a52',8); NGOI=vl('ngoi','#b0532f'); XAM=vl('xam','#8f9090'); SAN=vl('sanMai','#d6d2c8'); HANG=vl('hang','#4f722d',6); CO=vl('co','#6b8a45',6); CUA=vl('cuaCuon','#d9d7d1'); LAN=vl('lanCan','#7a6a5b'); DA=vl('da','#c7bcab',4)
    h=3.4
    def khung(L,t,than):
        L.hop(0,0,0,1,.985,h,GACH); L.hop(0,0,h,1,.985,h*(t-2),than); L.hop(0,.1,h*(t-1),1,.72,h*.92,than)
        for s in(-1,1):
            mat(L,s,[(-.22,.42,.1,2.6)],0,CUA if s<0 else KINH,.95); mat(L,s,[(.28,.2,.1,2.4)],0,NAU)
            for f in range(1,t-1): mat(L,s,[(-.2,.34,.35,2.7),(.28,.24,.8,2.6)],f*h,KINH); L.hop(-.2,s*.54,f*h-.1,.5,.09,.2,TR,day=True); L.hop(-.2,s*.58,f*h+.1,.5,.012,.9,LAN)
        L.hop(0,0,h*(t-1)-.12,1.0,1.03,.24,TR)
    L=M.p('hT'); khung(L,4,TR); L.hop(0,.1,h*3.92,1,.76,.2,TR); mat(L,-1,[(-.1,.5,.2,2.5)],h*3,KINH,.8,.262)
    L.luoi([[(-.5,-.36,h*3.9),(.5,-.36,h*3.9)],[(-.5,.06,h*3.9+1.9),(.5,.06,h*3.9+1.9)],[(-.5,.3,h*3.9+.4),(.5,.3,h*3.9+.4)]],NGOI)
    for x in(-.5,.5): L.dinh([(x,-.36,h*3.9),(x,.06,h*3.9+1.9),(x,.3,h*3.9+.4)],TR,.9); L.i+=[L.n-3,L.n-2,L.n-1]
    L=M.p('hP'); khung(L,4,TR); L.hop(0,.1,h*3.92,1,.76,.9,TR); L.hop(-.2,.1,h*3.92+.9,.4,.4,1.2,SAN); L.hop(.28,-.42,h*3,.34,.1,.8,HANG)
    L=M.p('hR'); khung(L,4,BE); L.hop(0,.1,h*3.92,.92,.7,.4,TR); L.hop(-.38,0,h*3.92,.05,.8,1.1,TR); L.hop(.38,0,h*3.92,.05,.8,1.1,TR); L.hop(0,.1,h*3.92+.4,.5,.4,.5,XAM)
    # +3,7 / -3,5 m: tru do nghieng cua anh ve tinh o cao mai 13,4 m
    c=lambda px,py:(-700+px/2+3.7,-800+py/2-3.5); N=M.p('nen'); nha_=[]; kt=[]
    def day(ten,a,b,rong,sau,n=None,lat=False):
        A,B=c(*a),c(*b); L=math.hypot(B[0]-A[0],B[1]-A[1]); n=n or max(1,round(L/rong)); g=math.atan2(-(B[1]-A[1]),B[0]-A[0])
        for k in range(n): t=(k+.5)/n; M.dat(ten,A[0]+(B[0]-A[0])*t,W(A[1]+(B[1]-A[1])*t),.06,g+(math.pi if lat else 0),(L/n*.995,sau,1))
        x,y=(A[0]+B[0])/2,(A[1]+B[1])/2; kt.append([round(x,2),round(y,2),round(L,2),sau,round(math.degrees(g),1),0,15.6]); nha_.append(nha(x,y,L,sau,math.degrees(g)))
    for a,b in(((124,117),(209,97)),((214,96),(300,76)),((306,75),(396,54))): day('hT',a,b,6,15)
    for a,b in(((177,341),(262,321)),((267,320),(354,300)),((360,299),(449,279))): day('hT',a,b,6,15)
    for a,b in(((448,30),(456,85)),((458,92),(487,226)),((489,236),(502,300))): day('hT',a,b,6,15,lat=True)
    for x0,y0,x1,y1 in((161,175,187,293),(200,163,226,281),(355,123,379,247),(393,113,417,237)): day('hP',(x0,y0),(x1,y1),6,16.5,lat=x0 in(200,393))
    for a,b in(((226,418),(336,392)),((344,391),(476,361)),((241,489),(361,461)),((367,460),(486,432)),((247,520),(369,492)),((373,491),(494,462)),((264,581),(382,553)),((388,552),(512,523))): day('hP',a,b,6.2,13)
    for x,y in((77,131),(86,168),(94,205),(102,240),(110,274),(118,309),(125,343),(134,377),(182,436),(190,473),(197,508),(203,543),(209,577),(214,602),(512,357),(518,387),(525,418),(531,448),(538,476),(545,504)):
        X,Y=c(x,y); w=11.5 if x>400 else 13; s=11 if x<400 or 1 else 12; g=rad(12.2); M.dat('hR',X,W(Y),.06,g+math.pi/2*(1 if x>400 else -1),(s,w,1)); kt.append([X,Y,round(w,1),s,12.2,0,14]); nha_.append(nha(X,Y,w,s,12.2))
    U=ops.unary_union(nha_); 
    cv=orient(Polygon([(x,W(y)) for x,y in(c(243,142),c(316,121),c(350,250),c(275,272))])); N.phang(cv,.08,CO); rai_cay(M,cv.buffer(-1),26,rng,(5,8)); N.phang(Point(cv.centroid).buffer(7),.12,DA); 
    kenh=orient(Polygon([(x,W(y)) for x,y in(c(210,382),c(490,316),c(494,330),c(214,398))])).difference(U.buffer(2)); N.phang(kenh,.08,CO); rai_cay(M,kenh.buffer(-1),34,rng,(5,8))
    for p in nha_:
        if p.area>200: 
            hang_cay(M,LineString(p.buffer(4.2,join_style=2).exterior.coords),9,rng,(3.2,5),tranh=U.buffer(1.5))
    for k in range(40): p=nha_[k%len(nha_)].buffer(6).exterior.interpolate(rng.random(),normalized=True); M.dat('xe' if k%2 else 'nguoi',p.x,p.y,.08,rad(12.2)+(k%4>1)*math.pi/2,1,int(rng.integers(1,9)))
    return M
{'haruka':haruka}[AI]().xuat(ra)
