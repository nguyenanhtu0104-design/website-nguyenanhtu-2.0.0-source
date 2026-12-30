"""Sycamore thap tang: The Orchard (368 can) va Orchard Mansion (94 can), dung tung can theo so do phan lo co ma cua chu dau tu.
Vi tri, huong, mau, tuong chung: sycamore-thap.json (tao bang scripts/mat-bang/sycamore-thap/). Than nha theo mat bang tung tang cua mau, mat dung theo phoi canh; cao do tung tang uoc theo phoi canh.
Cach dung: python3 sycamore.py orchard|mansion tep.bin"""
from nha import *
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(os.path.join(HERE,'sycamore-thap.json'))); K=D['canh']
AI,ra=sys.argv[1:3]
PG=lambda p:orient(Polygon([(x,W(y)) for x,y in p]).buffer(0))
class Nha:
    """Mot mau nha: met, goc giua khoi nha, mat truoc -y, x sang phai khi dung ngoai duong nhin vao; m=-1 lat guong"""
    def __init__(s,M,ten,m,w,d): s.L=M.p(ten); s.m=m; s.w,s.d=w,d
    def B(s,x0,x1,y0,y1,z0,z1,mat,ao=1): s.L.hop(s.m*(x0+x1)/2,(y0+y1)/2,z0,x1-x0,y1-y0,z1-z0,mat,ao=ao,day=z0>.5)
    def T(s,x0,x1,z0,z1,y,mat,ao=.92,sau=False): x0,x1=sorted((s.m*x0,s.m*x1)); P=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]; s.L.tu(*(P if not sau else [P[1],P[0],P[3],P[2]]),mat,ao)      # o tren mat truoc / sau
    def H(s,x,y0,y1,z0,z1,mat,ao=.92): s.L.tu(*[(s.m*x,y,z) for y,z in((y0,z0),(y1,z0),(y1,z1),(y0,z1))],mat,ao)                                    # o tren mat hong
    def lam(s,x0,x1,y,z0,z1,n,mat,b=.09,t=.22): [s.B(x0+(x1-x0)*k/(n-1)-b/2,x0+(x1-x0)*k/(n-1)+b/2,y-t/2,y+t/2,z0,z1,mat) for k in range(n)]
    def khung(s,x0,x1,y,z0,z1,mat,b=.18,t=.5): s.B(x0,x1,y-t/2,y+t/2,z0,z0+b,mat); s.B(x0,x1,y-t/2,y+t/2,z1-b,z1,mat); s.B(x0,x0+b,y-t/2,y+t/2,z0+b,z1-b,mat); s.B(x1-b,x1,y-t/2,y+t/2,z0+b,z1-b,mat)
    def gian(s,x0,x1,y0,y1,z0,z1,mat,n=7,m=3):       # gian mai lam, doc tu z0 (truoc) len z1 (sau)
        for k in range(n):
            y=y0+(y1-y0)*k/(n-1); z=z0+(z1-z0)*k/(n-1); s.B(x0,x1,y-.05,y+.05,z,z+.12,mat)
        for k in range(m):
            x=x0+(x1-x0)*k/(m-1); s.L.tu(*[(s.m*(x+u),y,z) for u,y,z in((-.07,y0,z0+.14),(.07,y0,z0+.14),(.07,y1,z1+.14),(-.07,y1,z1+.14))],mat)
def nen_khu(M,ranh,lo,le,vl,rng,cay):
    """Duong noi khu, he, vuon tung lo; tra ve phan dat trong"""
    N=M.p('nen'); U=ops.unary_union(lo); he=U.buffer(1.7,join_style=1).intersection(ranh); N.phang(ranh.difference(he),.05,vl('nhua','#4b4b4d')); N.phang(he.difference(U),.09,vl('he','#c1b9ac',4)); return U
def the_orchard():
    ds=[o for o in D['nha'] if o['da']=='o']; tam=(-786,1872); M=MoHinh((tam[0],W(tam[1]))); caycoi(M); vl=M.vl; rng=np.random.default_rng(3)
    KEM=vl('kem','#ddd2bd'); KEMS=vl('kemSang','#ebe4d5'); NAUD=vl('nauDam','#4b4038'); KINH=vl('kinh','#47606c',8); TR=vl('trang','#e6e4de'); XAMD=vl('xamDa','#4d4b49'); DONG=vl('dong','#8a6a4c'); DONGS=vl('dongSang','#a98560'); HNAU=vl('hongNau','#8d6757'); HNAUD=vl('hongNauDam','#3f3835'); LAN=vl('lanCan','#8fa6ae',1); HANG=vl('hang','#55783a',6); SAN=vl('sanMai','#b9b0a2'); BT=vl('beTong','#a79e90'); GO=vl('go','#8a6446',7); TOI=vl('toi','#2f2c2a'); CO=vl('co','#6b8745',6); LAT=vl('lat','#b5a896',4)
    # --- nha lien ke 6 x 10,5 m: khoi kem, o loi 72% be rong co lam doc, gian mai nghieng
    def lienke(ten,m,kieu,dau):
        q=Nha(M,ten,m,6,10.5); B,T=q.B,q.T; z1,z2,z3=3.6,7.0,10.4
        B(-3,3,-1.4,5.25,0,z1,KEM); B(-3,-2.7,-7.7,-1.4,0,z1-.4,KEM); B(2.75,3,-5.25,-1.4,0,z1,KEM); T(-1.6,.0,.1,2.6,-1.42,GO); T(.4,2.7,.1,2.8,-1.42,TOI,.7)
        B(-3,3,-5.25,5.25,z1,z3,KEM); B(-3,3,-5.25,5.25,z1-.35,z1,NAUD)
        for z in(z1,z2): T(-2.45,-2.05,z+.9,z+2.3,-5.27,KINH)
        B(-1.35,2.95,-5.55,-5.25,z1+.05,z3+.95,KEMS); T(-1.2,2.8,z1+.25,z2-.35,-5.57,KINH); T(-1.2,2.8,z2+.15,z3-.45,-5.57,KINH)
        n={'A':5,'B':7,'C':9}[kieu]; q.lam(-1.3,2.9,-5.72,z1+.1 if kieu!='A' else z2-.5,z3-.3 if kieu!='C' else z3+.95,n,KEMS)
        for z in(z2-.3,z3-.35): B(-1.4,3,-5.85,-5.5,z,z+.18,KEMS)
        if kieu=='A': q.lam(-1.3,2.9,-5.72,z1+.1,z1+1.15,9,KEMS); B(-1.4,3,-5.85,-5.6,z1+1.1,z1+1.22,KEMS)
        T(-1.3,2.9,z3+.05,z3+.95,-5.6,LAN); B(-1.3,2.8,-5.2,-4.6,z3,z3+.8,HANG); B(-3,-.4,-2.2,2.3,z3,z3+2.7,KEM); B(2.8,3,-5.4,5.2,z3,z3+(3.1 if not dau else 1.1),KEMS); B(-3,3,5.05,5.25,z3,z3+1,KEM)
        q.gian(-2.9,2.95,-5.9,1.6,z3+2.75,z3+3.6,NAUD,8,4); B(-2.8,-2.65,-5.0,-4.85,z3,z3+2.8,NAUD)
        for z in(0,z1,z2): T(-2.4,.2,z+.8,z+2.6,5.27,KINH,.9,True); T(1.1,2.1,z+1.2,z+2.5,5.27,KINH,.9,True)
        if dau: 
            for z in(z1,z2): [q.H(3.02,y,y+1.7,z+.5,z+2.7,KINH) for y in(-3.4,-.6,2.4)]
            [q.H(3.02,y,y+2.4,.2,2.8,KINH) for y in(-1,2.2)]
        B(-3,-2.1,-7.75,-7.55,0,2.1,KEM); B(-2.1,-.3,-7.72,-7.6,0,2.0,NAUD)
        return q
    for m,h in((1,''),(-1,'M')):
        for k in 'ABC': lienke(f't{k}{h}',m,k,0)
        lienke('tG'+h,m,'B',0); lienke('tK'+h,m,'A',1)
    # --- song lap 8 x 11 m: nua ngoai la hop dong tang 3 vuon len gian mai ho, nua trong op tam sang lui sau
    def song(ten,m):
        q=Nha(M,ten,m,8,11); B,T=q.B,q.T; z1,z2,z3=3.6,7.0,10.4
        B(-4,4,-3,5.2,0,z1,TR); T(.3,3.6,.1,2.9,-3.02,TOI,.7); T(-2.3,-.6,.1,2.7,-3.02,GO); B(-4,4,-5.9,-3,z1-.55,z1-.15,TR); B(3.7,3.95,-5.6,-5.3,0,z1-.5,NAUD)
        B(-3.95,-.15,-4.6,5.2,z1,z3-.6,TR); B(-3.95,-.15,-2.6,4.8,z3-.6,z3+.2,TR); B(-4,-3.35,-4.75,-4.3,z1,z3+1.3,XAMD); B(-1.4,-.9,-4.72,-4.5,z1,z3-.4,XAMD); T(-2.7,-2.1,z2+.8,z2+2.2,-4.62,KINH); T(-3.2,-1.6,z1+.7,z1+2.3,-4.62,KINH)
        B(-3.9,-.3,-4.5,-2.7,z3-.6,z3+.1,HANG); 
        B(.1,4,-4.1,5.4,z1,z2,TR); T(.35,3.8,z1+.1,z2-.35,-4.12,KINH); B(.1,4,-5.5,-4.1,z1-.1,z1+.1,TR); T(.15,3.95,z1+.1,z1+1.05,-5.48,LAN)
        B(-.15,4.1,-5.55,5.5,z2-.1,z2+.15,DONG); B(3.9,4.1,-5.55,5.5,z2,z3+1.2,DONG); B(-.15,.05,-5.55,5.5,z2,z3+1.2,DONG); B(.05,3.9,-4.2,5.0,z2,z3,DONGS); T(.2,3.75,z2+.3,z3-.4,-4.23,KINH); q.lam(.25,3.7,-5.35,z2+.15,z3-.5,9,DONGS); B(.05,3.9,-5.5,-5.2,z3-.6,z3-.45,DONG)
        q.khung(-.15,4.1,-5.35,z2-.1,z3+3.2,DONG,.2,.4); q.khung(-.15,4.1,5.35,z2-.1,z3+3.2,DONG,.2,.3)
        for y in np.linspace(-5,4.9,7): B(3.92,4.1,y-.3,y+.3,z3+1.2,z3+3.1,DONG)
        B(3.92,4.1,-5.5,5.5,z3+3,z3+3.2,DONG); B(-.15,.05,-5.5,5.5,z3+3,z3+3.2,DONG); q.gian(0,4,-4.9,.8,z3+3.05,z3+3.05,DONGS,9,2); B(.3,3.6,-4.9,-4.1,z3,z3+.8,HANG)
        B(-4,-.2,-1.4,2.0,z3+.2,z3+2.9,TR); T(-3.8,3.7,0,2.0,5.22,KINH,.9,True); T(-3.2,-2,z1+.9,z1+2.4,5.22,KINH,.9,True); T(.6,3.4,z1+.6,z1+2.7,5.42,KINH,.9,True); T(.6,3.4,z2+.5,z3-.6,5.02,KINH,.9,True)
        for z,x in((.2,4.02),(z1+.3,4.02),(z2+.6,4.12)): [q.H(x,y,y+1.6,z,z+2.2,KINH) for y in(-1.8,1.4)]
        B(-4,-2.9,-8.0,-6.4,0,2.1,TR); q.lam(-2.8,3.9,-8.05,0,1.8,16,NAUD,.07,.07)
    song('sD',1); song('sDM',-1)
    # --- don lap V1 8 x 11 m: thap cau thang va hop dau doc, khe toi o giua
    def dondoc(q,x0,x1,y0,y1,z0,za,zb,toi,z3,ben=1):
        """hop mai doc: za o x0, zb o x1; mat truoc la cop, ban cong"""
        L=q.L; m=q.m; F=[]
        for y,nh in((y0,.9),(y1,.9)): F.append([(m*x0,y,z0),(m*x1,y,z0),(m*x1,y,zb),(m*x0,y,za)])
        a,b=F
        for i,j in((0,1),(1,2),(2,3),(3,0)): L.tu(a[i],a[j],b[j],b[i],HNAU)
        L.tu(*b,HNAUD); yi=y0+1.35; L.tu(*[(x,yi,z) for x,_,z in a],HNAUD)
        q.T(x0+.45,x1-.45,z3+.15,z3+2.5,yi-.02,KINH); q.T(x0+.45,x1-.45,z0+.15,z3-.5,yi-.02,KINH); q.B(x0+.1,x1-.1,y0+.05,yi,z3-.25,z3,HNAU); q.B(x0+.15,x1-.15,y0+.1,y0+.16,z3+.95,z3+1.05,HNAUD); q.lam(x0+.2,x1-.2,y0+.13,z3,z3+1,12,HNAUD,.05,.05)
        for k in range(9):
            z=z3+2.75+k*.32; f=lambda x:za+(zb-za)*(x-x0)/(x1-x0); 
            if z<min(za,zb)-.15: q.B(x0+.15,x1-.15,y0+.2,y0+.3,z,z+.1,DONG)
            elif z<max(za,zb)-.3: xs=x0+(z-za)/(zb-za)*(x1-x0); q.B(*((xs+.3,x1-.15) if zb>za else (x0+.15,xs-.3)),y0+.2,y0+.3,z,z+.1,DONG)
    def v1(ten,m):
        q=Nha(M,ten,m,8.02,11.02); B,T=q.B,q.T; z1,z2,z3=3.5,6.9,7.0
        B(-4,4,-3.3,5.4,0,z1,HNAUD); B(-4,-1.35,-4.9,-3,0,z1,HNAU); T(.4,3.7,.1,2.9,-3.32,TOI,.7); T(-1.2,.1,.1,2.7,-3.32,GO); B(-4,4,-6.6,-3,z1-.35,z1+.15,HNAU)
        B(-4,-1.35,-4.9,-1.0,z1,13.4,HNAU); T(-2.2,-1.7,z1+.4,12.6,-4.92,KINH); B(-4,-.1,-1,5.4,z1,10.4,HNAU); B(-1.35,.1,-3.4,-1,z1,10.4,HNAUD); q.lam(-1.25,0,-3.5,z1+3.4,10.2,8,TR,.05,.08)
        dondoc(q,.1,4,-5.6,5.5,z1+.3,14.0,12.4,0,6.95)
        B(-3.9,-.2,1.0,5.3,10.4,11.3,HNAU); q.gian(-3.9,0,.2,5.2,12.9,12.9,DONG,7,3); B(-3.6,-1,3.6,5,11.2,11.9,HANG)
        for z in(.2,3.9,7.3): T(.7,3.5,z+.3,z+2.4,5.52,KINH,.9,True); T(-3,-1.8,z+.9,z+2.3,5.42,KINH,.9,True)
        [q.H(4.02,y,y+.5,z+.8,z+2,KINH) for z in(z1,7) for y in(-2,2)]; [q.H(-4.02,y,y+1.4,z+.6,z+2.2,KINH) for z in(z1,7) for y in(.5,3)]
        B(-4,-3,-8.0,-7.8,0,2.2,HNAU); q.lam(-2.9,4,-7.95,0,1.9,18,HNAUD,.07,.07)
    v1('v1',1); v1('v1M',-1)
    def v2(ten,m):
        q=Nha(M,ten,m,10.7,10.4); B,T=q.B,q.T; z1=3.5
        B(-5.35,5.35,-3.7,5.2,0,z1,HNAUD); B(1.4,5.35,-4.4,-3.7,0,z1,HNAU); B(-2,5.35,-6.8,-3.7,z1-.35,z1+.1,HNAU); T(-5,-1,.2,3,-3.72,KINH); T(-.4,1.1,.1,2.7,-3.72,GO)
        dondoc(q,-5.35,-.4,-5.1,5.3,z1+.2,12.4,14.2,0,6.95); B(-.4,5.35,-4.1,5.2,z1,10.4,HNAU); B(-.3,3,-5.2,-4.1,z1,z1+.2,HNAUD); T(-.2,2.9,z1+.2,z1+1.1,-5.18,LAN); T(0,2.8,z1+.2,z1+2.7,-4.12,KINH); T(0,2.6,7.2,9.7,-4.12,KINH); B(3.1,5.35,-4.4,-1,z1,13.4,HNAU); T(3.9,4.4,z1+.5,12.6,-4.42,KINH); B(2.6,5.3,1.2,5.1,10.4,13,HNAU); q.gian(-.3,3.1,-3.8,3,13,13,DONG,8,3); B(-.2,2.8,-3.9,-3.2,10.4,11.2,HANG)
        for z in(.2,3.9,7.3): T(-4.6,-1.2,z+.3,z+2.4,5.32,KINH,.9,True); T(.6,2,z+.9,z+2.3,5.22,KINH,.9,True)
        [q.H(-5.37,y,y+2,z,z+2.4,KINH) for z in(.3,3.9,7.4) for y in(-3,0,2.8)]; [q.H(5.37,y,y+1,z,z+1.6,KINH) for z in(4.2,7.6) for y in(-.5,3)]
    v2('v2',1); v2('v2M',-1)
    def v3(ten,m):
        q=Nha(M,ten,m,10.6,9.6); B,T=q.B,q.T; z1=3.5
        B(-5.3,-1,-3.7,3.1,0,z1,HNAUD); B(-1,5.3,-3.9,4.8,0,z1,HNAU); B(-1,5.3,-6.8,-3.9,z1-.35,z1+.1,HNAU); T(-4.9,-1.4,.2,3,-3.72,KINH); T(-.8,.8,.1,2.7,-3.92,GO); T(1.4,4.9,.1,2.8,-3.92,TOI,.7)
        B(-5.3,-1,-3.7,3.1,z1,10.4,HNAU); T(-4.9,-1.4,z1+.2,9.7,-3.72,KINH); q.khung(-5.4,-1,-4.4,6.8,10.7,HNAUD,.22,1.3); B(-5.4,-1,-5.0,-3.7,6.75,6.95,HNAU); T(-5.2,-1.1,6.95,7.9,-4.98,LAN); B(-1,5.3,-3.9,4.8,z1,10.4,HNAU); dondoc(q,-1,2.9,-5.1,4.6,6.7,12.4,14.0,0,6.95); T(-.6,2.6,z1+.2,6.4,-3.93,KINH); B(2.9,5.3,-4.1,.5,z1,13.2,HNAU); T(3.8,4.3,z1+.4,12.4,-4.12,KINH); B(-5.2,-1.2,-3.5,3,10.4,11.2,HANG,.9); B(2.9,5.2,.5,4.6,10.4,11.3,HNAU)
        for z in(.2,3.9,7.3): T(-.4,2.4,z+.3,z+2.4,4.82,KINH,.9,True); T(-4.4,-1.8,z+.3,z+2.4,3.12,KINH,.9,True); q.H(-5.32,-2.6,2,z,z+2.5,KINH); q.H(5.32,1,2.2,z+.6,z+2.1,KINH)
    v3('v3',1); v3('v3M',-1)
    # --- dat tung can
    lo=[]
    for o in ds:
        k,m=o['mau'],o['m']; h='M' if m<0 else ''; x,y=o['tam']; b=k.split('-')[0]
        ten='tK'+h if b in('TC','TCM') else 'tG'+h if b in('TG','TGM') else 't'+k[-1]+h if k[0]=='T' else 'sD'+h if k[:2]=='SD' else 'v'+k[1]+h
        g=o['g']; 
        if k[0]=='V': cy=.4
        M.dat(ten,x,W(y),.1,g); lo.append(PG(o['lo']))
    ranh=ops.unary_union([PG(K['ranhO']),*[p.buffer(.8) for p in lo]]).buffer(1).buffer(-1); U=nen_khu(M,ranh,lo,None,vl,rng,1); N=M.p('nen')
    nha_=ops.unary_union([orient(affinity.translate(affinity.rotate(hb(-o['w']/2-.1,-o['d']/2,o['w']/2+.1,o['d']/2),math.degrees(o['g']),origin=(0,0)),o['tam'][0],W(o['tam'][1]))) for o in ds])
    truoc=ops.unary_union([affinity.translate(affinity.rotate(hb(-o['w']/2,-o['d']/2-4,o['w']/2,-o['d']/2+3),math.degrees(o['g']),origin=(0,0)),o['tam'][0],W(o['tam'][1])) for o in ds]).intersection(U)
    N.phang(U.difference(truoc),.1,CO); N.phang(truoc,.11,LAT)
    # tuong rao giua cac lo biet thu, thap
    R=M.p('rao'); 
    for o,p in zip(ds,lo):
        if o['mau'][0]=='T': continue
        F=np.array([o['F'][0],-o['F'][1]]); c=np.array([o['tam'][0],W(o['tam'][1])])
        for A,B_,d,g in canh(p,1.2):
            mid=(np.array(A)+B_)/2; n=np.array([math.sin(g),-math.cos(g)])
            if n@F>.75 or not nha_.disjoint(LineString([A,B_]).buffer(.1)): continue
            R.hop(*mid,.1,d,.16,1.7,BT if o['mau'][0]=='S' else HNAUD,g); R.hop(*(mid-n*.45),.1,max(.5,d-1),.6,1.1,HANG,g)
    # dao canh quan, clubhouse, ho, cong
    dao=PG(K['dao']); N.phang(dao.buffer(2).difference(dao),.1,vl('he')); N.phang(dao,.12,CO); c=dao.centroid; N.phang(Point(c).buffer(9).intersection(dao),.14,vl('sanChoi','#c98b52')); N.phang(Point(c.x+7,c.y-4).buffer(5).intersection(dao),.15,vl('sanXanh','#4d8a86'))
    for e in range(3): N.hop(c.x-6+e*5,c.y+3,.14,1.6,1.6,1.2+e*.4,DONGS,e)
    club=PG(K['club']); N.phang(club.buffer(1).difference(U),.12,LAT); NUOC=vl('nuoc','#2496b8',3); S=M.p('than')
    for q in K['hoClub']: ho(M,PG(q),.14,TR,NUOC)
    for q in K['congNuoc']: ho(M,PG(q).buffer(.01),.14,XAMD,NUOC)
    ho(M,PG(K['pier']),.14,GO,vl('ho','#2f8290',3)); pc=PG(K['pier']).centroid
    for a,b in((0,0),(5,3),(-4,5)): S.hop(pc.x+a,pc.y+b,.3,3.2,3.2,.2,GO,.5); [S.hop(pc.x+a+u,pc.y+b+v,.5,.12,.12,2.3,GO) for u in(-1.3,1.3) for v in(-1.3,1.3)]; S.hop(pc.x+a,pc.y+b,2.8,3.6,3.6,.2,DONG,.5,day=True)
    nc=PG(K['nhaClub']); r=nc.minimum_rotated_rectangle; A=list(r.exterior.coords); e=max(canh(r),key=lambda q:q[2]); g=e[3]; c0=r.centroid; at=lambda u,v:(c0.x+math.cos(g)*u-math.sin(g)*v,c0.y+math.sin(g)*u+math.cos(g)*v); BM=lambda u0,u1,v0,v1,z0,z1,m:S.hop(*at((u0+u1)/2,(v0+v1)/2),z0,u1-u0,v1-v0,z1-z0,m,g,day=True)
    Lc=e[2]/2; Bc=r.area/e[2]/2; BM(-Lc,Lc,-Bc,Bc,.1,3.6,KINH); BM(-Lc-1.5,Lc+1.5,-Bc-1.5,Bc+1.5,3.6,4.0,NAUD); BM(-Lc+2,Lc-6,-Bc+1,Bc-1,4,7.4,KINH); BM(-Lc,Lc-3,-Bc-1,Bc+1,7.4,7.75,NAUD); BM(-Lc+1,-Lc+11,-Bc-2,Bc,7.75,12.6,DONGS); BM(-Lc+13,-Lc+21,-Bc,Bc+2,7.75,11.4,DONG)
    for k in range(12): u=-Lc+1+k*.9; BM(u,u+.12,-Bc-2.2,-Bc-2,7.9,12.4,NAUD)
    for u in np.linspace(-Lc-1,Lc+1,6): [BM(u-.15,u+.15,v-.15,v+.15,.1,3.6 if abs(u)>Lc else 7.4,KEMS) for v in(-Bc-1.2,Bc+1.2)]
    t=(K['trung'][0],W(K['trung'][1]))            # nha trung dan lam
    for k in range(16): a=k*TAU/16; S.ong([(t[0]+rr*math.cos(a+z*.05),t[1]+rr*math.sin(a+z*.05),.2+z) for z,rr in((0,1.3),(2.2,2.6),(5,3),(8,2.3),(10.6,1.7))],.07,DONGS,3)
    for z,rr in((1,2),(3,2.8),(5,3.02),(7,2.6),(9,2.05)): S.vach(Point(t).buffer(rr+.06,6),z,z+.14,DONGS)
    ca,cb=[(x,W(y)) for x,y in K['cong']]; g=math.atan2(cb[1]-ca[1],cb[0]-ca[0]); mm=((ca[0]+cb[0])/2,(ca[1]+cb[1])/2); S.hop(*mm,5.2,15,9,.45,DONG,g+math.pi/2,day=True); S.hop(*mm,5.65,13,7,.25,NAUD,g+math.pi/2)
    for u in(-6.5,0,6.5): [S.hop(mm[0]-math.sin(g)*u+math.cos(g)*v,mm[1]+math.cos(g)*u+math.sin(g)*v,.1,.4,.4,5.1,KEMS,g) for v in(-3.4,3.4)]
    S.hop(*mm,.1,3,2.2,3,KINH,g)
    # cay: quanh dao, club, doc he duong
    rai_cay(M,dao.buffer(-1),26,rng,(5,8),.12); rai_cay(M,PG(K['club']).buffer(4).difference(U.buffer(1)).difference(ops.unary_union([PG(q).buffer(1) for q in K['hoClub']]+[nc.buffer(3)])),34,rng,(5,9),.12)
    khoi=U.buffer(1.7).buffer(-.9).intersection(ranh.buffer(-1)); 
    for q in getattr(khoi,'geoms',[khoi]): hang_cay(M,LineString(q.exterior.coords),8.2,rng,(4.2,6.2),.1,tranh=nha_.buffer(1.6))
    hang_cay(M,LineString(ranh.buffer(2.6).exterior.coords),9,rng,(6,9),tranh=PG(K['ranhO']).buffer(-1).union(U))
    dg=ranh.difference(U.buffer(3)); 
    for j in range(46):
        o=ds[int(rng.integers(0,len(ds)))]; s=-1 if o['mau'][:3] in('TTM','TGM') else 1; u=o['m']*o['w']*.24; v=-o['d']/2-.3; g=o['g']; M.dat('xe',o['tam'][0]+math.cos(g)*u-math.sin(g)*v,W(o['tam'][1])+math.sin(g)*u+math.cos(g)*v,.12,g+math.pi/2,.95,int(rng.integers(1,9)))
    return M
def mansion():
    ds=[o for o in D['nha'] if o['da']=='m']; M=MoHinh((-1071,W(2045))); caycoi(M); vl=M.vl; rng=np.random.default_rng(5)
    BE=vl('be','#b3a48f'); DA=vl('daXam','#8f8d8b'); DONG=vl('dong','#8f6a49'); DONGS=vl('dongSang','#b08a62'); NAUD=vl('nauDam','#453b35'); NAU=vl('nau','#6d5a4d'); KINH=vl('kinh','#4b626d',8); LAN=vl('lanCan','#8fa6ae',1); HANG=vl('hang','#4f7236',6); TOI=vl('toi','#2b2826'); GO=vl('go','#7d553a',7); CO=vl('co','#64823f',6); LAT=vl('lat','#9d968c',4); NUOC=vl('nuoc','#2aa3cf',3); BT=vl('beTong','#a59c90'); TR=vl('trang','#ddd6ca')
    def garden(ten,m):
        q=Nha(M,ten,m,8,11); B,T=q.B,q.T; z1,z2,z3=3.6,7.1,10.6
        B(-4,.8,-5.5,5.5,0,z1,DA); B(.8,4,-3,5.5,0,z1,DA); T(-3.7,-2.5,.8,2.6,-5.52,KINH); T(-.7,.6,.1,2.7,-5.52,GO); T(1,3.8,.1,2.8,-3.02,TOI,.7); q.H(4.02,-2.4,4.8,.1,3.1,KINH)
        B(-.6,7.2,-8.7,-3.1,z1-.45,z1-.15,DONG); B(-.6,7.2,-8.7,-8.5,z1-.5,z1,NAUD); [B(x,x+.2,-8.3,-8.1,0,z1-.45,NAUD) for x in(-.3,6.7)]
        B(-4,4,-5.4,5.5,z1,z2,NAUD); q.khung(-4,4.1,-5.75,z1,z2+.15,DONG,.22,.75); T(-3.6,.2,z1+.35,z2-.3,-5.42,KINH); T(1.6,2.5,z1+.8,z2-.8,-5.42,KINH); q.lam(.9,3.7,-5.8,z1+.2,z2,7,DONGS,.12,.35)
        B(-4,1.0,-5.5,5.5,z2+.15,z3,BE); B(1.0,4,-3.4,5.5,z2+.15,z3,BE); T(-3.6,.4,z2+.4,z3-.5,-5.52,KINH); T(1.5,3.4,z2+.3,z3-.6,-3.42,KINH); T(1.1,3.95,z2+.2,z2+1.25,-5.4,LAN); q.H(3.98,-5.4,-3.4,z2+.2,z2+1.25,LAN); B(-4.1,1.2,-6.3,-5.4,z3-.35,z3-.1,BE)
        B(-4,4,-5.5,5.5,z3,z3+.15,BE); q.lam(-3.8,3.8,-5.2,z3+.1,z3+1.15,16,NAUD,.05,.05); B(-3.8,3.8,-5.24,-5.16,z3+1.1,z3+1.2,NAUD); B(-3.6,3.6,-4.95,-4.4,z3+.1,z3+.95,HANG); B(3.9,4,-5.2,5.4,z3+.1,z3+1.1,LAN)
        B(-4,1.0,-2.4,5.0,z3+.1,z3+3,NAU); T(-3.6,.7,z3+.3,z3+2.5,-2.42,TOI,.8); B(-4.2,2.4,-3.9,5.2,z3+3,z3+3.25,BE); B(-3.9,.8,-1.6,4.8,z3+3.25,z3+3.9,NAU)
        for z in(.3,z1+.4,z2+.5): T(-1.6,3.2,z,z+2.3,5.52,KINH,.9,True); T(-3.4,-2.3,z+.7,z+2,5.52,KINH,.9,True)
        [q.H(4.02,y,y+2.2,z+.4,z+2.8,KINH) for z in(z1,z2+.1) for y in(-1.8,1.8)]
        B(-4,-2.6,-8.25,-7.3,0,2.3,NAU); q.lam(-2.4,5.4,-8.2,0,1.7,20,NAUD,.06,.06); B(-2.5,5.4,-8.24,-8.16,.9,1.0,NAUD)
    garden('gA',1); garden('gM',-1)
    def hill(ten,m,w,khuyet):
        """m=1: san vuon, ho boi, phong khach ben phai; gara ben trai"""
        a=w/2; q=Nha(M,ten,m,w,11); B,T=q.B,q.T; z1,z2,z3=5.0,8.6,12.2
        B(-a,a,-2.6,5.5,0,z1,DA); B(.9,a,-5.5,-2.6,0,z1,DA); B(-a,.9,-5.5,-2.6,3.0,z1,DA); T(-a+.3,.7,.1,2.8,-2.62,TOI,.7); T(1.4,2.5,.1,2.8,-5.52,GO); T(2.9,a-.3,.4,z1-.5,-5.52,KINH); T(-a+.6,.2,3.5,z1-.4,-5.52,KINH); B(-a-.4,1.4,-7.8,-5.4,2.8,3.05,DONG); q.H(a+.02,-4.6,4.6,.2,z1-.4,KINH)
        yb=2.4 if khuyet else 5.5
        B(-a,a,-5.5,yb,z1,z3,NAUD); 
        if khuyet: B(-a,a-1.8,yb,5.5,z1,z3,NAUD)
        # vo khung dong om mat truoc va mat vuon, cach than 1,1 m
        q.khung(-a+2.2,a+1.15,-6.55,z1-.05,z3+.35,DONG,.28,.35); B(-a+2.2,a+1.15,-6.7,-5.5,z1-.1,z1+.1,DONG); B(-a+2.2,a+1.2,-6.75,-5.5,z3+.1,z3+.4,DONGS); B(a,a+1.2,-6.7,yb+(1 if not khuyet else 0),z1-.1,z1+.1,DONG); B(a,a+1.2,-6.75,yb+(1 if not khuyet else 0),z3+.1,z3+.4,DONGS)
        q.lam(-a+2.6,-a+4.6,-6.5,z1,z3+.2,5,DONGS,.16,.4); q.lam(a-1.6,a+.9,-6.5,z1,z3+.2,4,DONGS,.16,.4)
        for y in(-6.4,-3.9,-3.4,-.4,.1,2.3)+((5.2,6.2) if not khuyet else ()): B(a+.95,a+1.15,y-.2,y+.2,z1,z3+.2,DONGS)
        for z in(z1+.3,z2+.25): T(-a+.5,-.6,z,z+2.7,-5.52,KINH); T(.4,a-.4,z,z+2.7,-5.52,KINH); q.H(a+.02,-4.8,-1.6,z,z+2.7,KINH); q.H(a+.02,-.8,yb-.6,z,z+2.7,KINH); T(-a+.8,a-2.2,z+.2,z+2.3,5.52,KINH,.9,True); q.H(-a-.02,-3,-1.4,z+.5,z+2.2,KINH); q.H(-a-.02,2,3.4,z+.5,z+2.2,KINH)
        B(-a+2.6,a-1.8,-6.5,-5.5,z2-.15,z2+.05,NAUD); T(-.4,a-1.9,z2+.05,z2+1.05,-6.45,LAN); B(a,a+1,-1,1.6,z2-.15,z2+.05,NAUD)
        B(-a,a,-5.5,yb,z3,z3+.3,BE); q.lam(-a+.3,a-.2,-5.1,z3+.3,z3+1.3,18,NAUD,.05,.05); B(-a+.5,a-.5,-4.8,-4.1,z3+.3,z3+1.2,HANG); B(a-.7,a-.1,-4.6,yb-.4,z3+.3,z3+1.15,HANG)
        B(-a,1.6,-1.8,3.4,z3+.3,z3+3.2,NAU); T(-a+.4,1.2,z3+.5,z3+2.6,-1.82,TOI,.8); B(-a-.3,3,-3.4,3.8,z3+3.2,z3+3.45,BE); B(-a+1,1,-.8,2.6,z3+3.45,z3+4.4,NAU)
    hill('h1',1,9,0); hill('h1M',-1,9,0); hill('h2',1,9.9,1); hill('h2M',-1,9.9,1)
    lo=[]; S=M.p('than'); nha_=[]; truoc=[]; bon=[]
    for o in ds:
        k=o['mau']; h='M' if o['m']<0 else ''; x,y=o['tam']; M.dat({'SD':'gM' if h else 'gA','V1':'h1'+h,'V2':'h2'+h}[k[:2]],x,W(y),.1,o['g']); p=PG(o['lo']); lo.append(p); f=lambda b:orient(affinity.translate(affinity.rotate(b,math.degrees(o['g']),origin=(0,0)),x,W(y)))
        w=o['w']; m=o['m']; nha_.append(f(hb(-w/2-1.3,-6.8,w/2+1.3,6.6)) if k[0]=='V' else f(hb(-4.1,-6.2,4.1,5.5))); a,b=((-w/2-.4,1.4) if k[0]=='V' else (-4,5.4)); a,b=sorted((a*m,b*m)); truoc.append(f(hb(a,-10,b,-2.4)).intersection(p))
        if k in('V1A','V2B') or k[0]=='V' and o['dat']>300:      # ho boi ben vuon theo mat bang mau V1A, V2B
            u=sorted((m*(w/2+1.7),m*(w/2+5.2))); z=f(hb(u[0],-3.6,u[1],4.6)).intersection(p.buffer(-.7)); 
            if z.geom_type=='Polygon' and z.area>12: ho(M,z,.18,DA,NUOC); bon.append(z.buffer(.8))
    ranh=ops.unary_union([PG(K['ranhM']),*[p.buffer(.9) for p in lo]]).buffer(1).buffer(-1); U=nen_khu(M,ranh,lo,None,vl,rng,1); N=M.p('nen'); NH=ops.unary_union(nha_); TT=ops.unary_union(truoc)
    N.phang(U.difference(TT),.1,CO); N.phang(TT,.12,LAT); R=M.p('rao')
    for o,p in zip(ds,lo):
        F=np.array([o['F'][0],-o['F'][1]])
        for A,B_,d,g in canh(p,1.2):
            n=np.array([math.sin(g),-math.cos(g)]); s=LineString([A,B_])
            if n@F>.6 or s.buffer(.2).intersects(NH.buffer(-1.6)): continue
            mid=(np.array(A)+B_)/2-n*.35; R.hop(*mid,.1,d,.7,1.5,HANG,g)
    # cong vien dinh doi, suon doi, truc xanh, Mansion Club
    dv=PG(K['doi']); N.phang(dv.buffer(3).intersection(ranh).difference(U),.12,CO); ho(M,Point(K['hoDoi'][0],W(K['hoDoi'][1])).buffer(4.2,12),.15,BT,vl('ho','#3d8fae',3)); rai_cay(M,dv.buffer(1),40,rng,(5,9),.12,tranh=Point(K['hoDoi'][0],W(K['hoDoi'][1])).buffer(5.5)); c=dv.centroid; N.phang(Point(c.x+2,c.y+3).buffer(4),.14,LAT)
    qv=PG(K['qtv']); N.phang(qv.buffer(1).difference(U),.12,LAT); q0=Point(K['qt'][0],W(K['qt'][1])); N.phang(q0.buffer(12).intersection(qv),.14,CO); ho(M,q0.buffer(4.4,12),.16,TR,vl('ho')); S.ong([(q0.x,q0.y,.2),(q0.x+.6,q0.y,2.2),(q0.x-.5,q0.y+.3,4.2)],[.5,.3,.1],DONGS,6); rai_cay(M,q0.buffer(12).intersection(qv).difference(q0.buffer(5.5)),14,rng,(4,7),.14)
    for q in K['le']: l=LineString([(x,W(y)) for x,y in q]); t=l.buffer(1.6).difference(U); N.phang(t,.12,CO); hang_cay(M,l,5.5,rng,(4,6.5))
    hc=PG(K['hoMc']); ho(M,hc,.3,GO,NUOC); N.phang(hc.buffer(4).intersection(ranh).difference(hc.buffer(.7)).difference(U),.13,LAT); nm=PG(K['nhaMc']); r=nm.minimum_rotated_rectangle; e=max(canh(r),key=lambda q:q[2]); g=e[3]; L_=e[2]; b=r.area/L_; c=r.centroid
    S.hop(c.x,c.y,.1,L_,b,4.2,KINH,g); S.hop(c.x,c.y,4.3,L_+3,b+3,.5,DONG,g,day=True); S.hop(c.x,c.y,4.8,L_*.8,b*.8,3.6,NAUD,g); S.hop(c.x,c.y,5.2,L_*.81,b*.81,2.2,KINH,g); S.hop(c.x,c.y,8.4,L_*.95,b,.45,DONGS,g,day=True)
    for u in np.linspace(-L_/2-1,L_/2+1,6): [S.hop(c.x+math.cos(g)*u-math.sin(g)*v,c.y+math.sin(g)*u+math.cos(g)*v,.1,.3,.3,4.2,DONGS,g) for v in(-b/2-1.1,b/2+1.1)]
    khoi=U.buffer(1.7).buffer(-.7).intersection(ranh.buffer(-1))
    for q in getattr(khoi,'geoms',[khoi]): hang_cay(M,LineString(q.exterior.coords),7.4,rng,(5,7.5),.1,tranh=TT.buffer(.6))
    hang_cay(M,LineString(ranh.buffer(2.6).exterior.coords),8,rng,(7,10)); vn=U.difference(NH.buffer(.8)).difference(TT.buffer(.5)); rai_cay(M,vn,120,rng,(2.6,4.4),.1,tranh=ops.unary_union(bon) if bon else None)
    for o in ds[::3]: u=-o['m']*o['w']*.2 if o['mau'][0]=='V' else o['m']*2.4; v=-6.6; g=o['g']; M.dat('xe',o['tam'][0]+math.cos(g)*u-math.sin(g)*v,W(o['tam'][1])+math.sin(g)*u+math.cos(g)*v,.13,g+math.pi/2,.95,int(rng.integers(1,9)))
    return M
{'orchard':the_orchard,'mansion':mansion}[AI]().xuat(ra)
