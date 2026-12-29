"""Sycamore: The Orchard va Orchard Mansion (Orchard Collection, Hill, Heights, Grand co tep rieng).
Hinh khoi theo phoi canh va tong mat bang cua chu dau tu, khop duong noi khu tren anh ve tinh.
Cach dung: python3 sycamore.py thap tep.bin"""
from nha import *
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); AI=sys.argv[1]; ra=sys.argv[2]; XO=52.9; g0=rad(XO)
def mo(tam): M=MoHinh(tam); caycoi(M); return M,M.vl
def thap_tang():
    """The Orchard (368 can) va Orchard Mansion: vi tri tung nen theo tong mat bang"""
    M,vl=mo((-880,W(1910))); rng=np.random.default_rng(3); D=json.load(open(os.path.join(HERE,'sycamore-lo.json')))
    KEM=vl('kem','#e6ddcf'); NAU=vl('nau','#8d6c57'); NAUD=vl('nauDam','#5d463b'); KINH=vl('kinh','#3a474d',8); MAI=vl('mai','#6f675f'); SANH=vl('sanh','#c9beaf'); LAN=vl('lanCan','#5c6a6c',1); GO=vl('go','#a9794f',7); HANG=vl('hang','#4a6a30',6); CO=vl('co','#6b8745',6); NHUA=vl('nhua','#4a4a4b'); HE=vl('he','#bdb5a8',4); NUOC=vl('nuoc','#1fa3b8',3); TRANG=vl('trang','#f0ece3'); DO=vl('ngoi','#a4694a')
    # nha don vi 1x1 (x rong, y sau), cao met; mat truoc o -y
    def nhaTT(ten,than,vien,mai,t,cua,giat=.16,**kw):
        L=M.p(ten,**kw); h=3.4
        for f in range(t):
            y0=-.5+(giat if f==t-1 else 0); d=.5-y0; L.hop(0,(y0+.5)/2,f*h,.96 if f<t-1 else .8,d,h,than); 
            for s in(-1,1):                    # cua truoc, sau
                yy=y0-.004 if s<0 else .504
                for x,w in cua: L.tu(*[(x+u*w/2,yy,f*h+z) for u,z in((-1,.35),(1,.35),(1,2.75),(-1,2.75))][::1 if s<0 else -1],KINH,.9)
            for s in(-1,1): x=s*(.481 if f<t-1 else .401); L.tu(*[(x,y,f*h+z) for y,z in((-.12,.9),(.1,.9),(.1,2.6),(-.12,2.6))][::s],KINH,.9)
            L.hop(0,(y0+.5)/2-.03,(f+1)*h-.28,1.0 if f<t-1 else .86,d+.09,.32,vien,day=True)
            if f: L.hop(0,-.5-.045,f*h,.7,.09,.95,LAN if f%2 else HANG)
        L.hop(.1,.12,t*h+.05,.3,.22,1.5,mai); L.hop(0,.06,t*h+.04,.74,.7,.06,mai); L.hop(-.24,-.52,0,.05,.05,h,GO); L.hop(.3,-.56,0,.22,.1,2.5,GO)
        return L
    nhaTT('nPho',KEM,TRANG,MAI,3,[(-.2,.32),(.24,.3)]); nhaTT('nPho2',SANH,NAU,MAI,3,[(-.2,.32),(.24,.3)])
    nhaTT('nSong',KEM,NAU,MAI,3,[(-.26,.3),(.26,.3)],.2); nhaTT('nDon',SANH,NAUD,MAI,3,[(-.22,.4),(.28,.24)],.24)
    nhaTT('nGar',NAU,KEM,NAUD,4,[(-.24,.34),(.24,.34)],.18); nhaTT('nHill',NAUD,KEM,DO,4,[(-.22,.36),(.24,.3)],.22); nhaTT('nGrand',SANH,NAUD,DO,4,[(-.3,.26),(0,.26),(.3,.26)],.2)
    N=M.p('nen'); O=D['orchard']; tb=[]
    # nen khu va duong noi khu: vung trong tru nha va san
    def ve(ds,ten,k,dam):
        """ds: x,y,w,h,goc. Quay mat truoc ra duong (nguoc phia nha gan nhat)"""
        for i,(x,y,w,h,a) in enumerate(ds):
            t=ten[i%len(ten)] if isinstance(ten,list) else ten; g=rad(a); o=[(X,Y) for X,Y,*_ in ds if 0<math.hypot(X-x,Y-y)<34]; s=sum((-math.sin(g)*(X-x)-math.cos(g)*(Y-y))/(math.hypot(X-x,Y-y)**2) for X,Y in o)
            if s<0: g+=math.pi                 # lung (truc +y) huong ve nha gan nhat
            M.dat(t,x,W(y),.12,g,(w*k,h*k,1)); tb.append(affinity.translate(affinity.rotate(hb(-w/2,-h/2,w/2,h/2),a,origin=(0,0)),x,W(y)))
    ve(O['don'],'nDon',1.12,0); ve(O['song'],'nSong',1.0,0); ve(O['pho'],['nPho','nPho','nPho2','nPho'],1.0,0)
    ve(D['garden'],'nGar',1.0,0); ve(D['hillside'],'nHill',1.05,0); ve(D['grand'],'nGrand',1.0,0)
    U=ops.unary_union(tb); 
    lo1=orient(Polygon([(x,W(y)) for x,y in D['ranhOrchard']])); lo2=orient(Polygon([(x,W(y)) for x,y in D['ranhMansion']]))
    N.phang(ops.unary_union([lo1,lo2]).difference(U),.05,NHUA)
    vuon=ops.unary_union([U.buffer(2.6,join_style=2).intersection(ops.unary_union([lo1,lo2]))]); N.phang(vuon.buffer(1.3,join_style=2).difference(vuon),.09,HE); N.phang(vuon.difference(U),.1,CO)
    # khoang rong khong nha: vuon, clubhouse, dao canh quan
    trong=ops.unary_union([lo1,lo2]).difference(U.buffer(11)); trong=trong.buffer(-3).buffer(5); trong=ops.unary_union([q for q in getattr(trong,'geoms',[trong]) if q.area>150]).intersection(ops.unary_union([lo1,lo2])).difference(U.buffer(5)); N.phang(trong,.11,CO); rai_cay(M,trong.buffer(-1),170,rng,(5,8),.1)
    T=D['clubhouse']; c=(T[0],W(T[1])); N.phang(Point(c).buffer(24).difference(U.buffer(4)),.13,HE); ho(M,affinity.rotate(affinity.scale(Point(c).buffer(9),1.5,.7),XO).difference(U.buffer(5)),.14,TRANG,NUOC); s=(c[0]-11,c[1]+12)
    N.hop(*s,.1,20,9,4.2,KINH,g0); N.hop(*s,4.3,24,13,.6,TRANG,g0,day=True); 
    m=D['mansionClub']; c=(m[0],W(m[1])); g=rad(m[2]); N.hop(*c,.1,24,13,4,KINH,g); N.hop(*c,4.1,28,17,.6,DO,g,day=True); N.hop(*c,4.7,20,10,3.4,NAUD,g); N.hop(*c,8.1,23,13,.5,DO,g,day=True); e=truc(m[0],m[1],m[2]); ho(M,orient(Polygon([e(-14,-22),e(14,-22),e(12,-13),e(-14,-13)])),.14,TRANG,NUOC)
    for x,y,r in D['tieuDao']: N.phang(Point(x,W(y)).buffer(r),.14,HE); N.khoi(Point(x,W(y)).buffer(r*.45),.1,.5,TRANG,NUOC)
    # cay doc duong
    k=0
    for q in getattr(vuon,'geoms',[vuon]):
        L=LineString(q.buffer(.6).exterior.coords)
        for j in range(int(L.length/9)):
            p=L.interpolate(j*9+3); 
            if k<900: M.dat('cay' if k%2 else 'cay2',p.x,p.y,.1,k,rng.uniform(4,6.5)); k+=1
    for q in(lo1,lo2): hang_cay(M,LineString(q.buffer(3).exterior.coords),8,rng,(7,10))
    for j in range(60):
        p=vuon.geoms[j%len(vuon.geoms)].buffer(3).exterior.interpolate(rng.random(),normalized=True) if hasattr(vuon,'geoms') else Point(0,0)
        if lo1.contains(p) or lo2.contains(p): M.dat('xe',p.x,p.y,.1,g0+(0 if j%2 else math.pi/2),1,int(rng.integers(1,9)))
    return M
{'thap':thap_tang}[AI]().xuat(ra)
