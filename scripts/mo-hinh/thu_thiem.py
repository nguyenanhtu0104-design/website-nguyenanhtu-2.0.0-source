"""Vung Thu Thiem, dot 2 (Metropole, Suro, River: xem metropole.py, suro_river.py): The Metropole, Sala (Sarene, Savila, phan da co cu dan), Suro, The River, Metronas; Lotte 2A va Sun 2C minh hoa.
Mai nha do tren anh ve tinh z19 (goc o anh trong ANH), tru do nghieng NG. Sarene, Savila, The Opera, Metronas lay bao tu mat-bang.json cua sa ban.
Cach dung: python3 thu_thiem.py <cum> tep.bin   |   python3 thu_thiem.py khoi   (khoi don gian cho du-an.json)"""
from empire import *
import os
GOC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')
ANH=dict(metropole=(417554,246351),savila2=(417577,246355),sarene=(417572,246353),suro=(417564,246347),river2=(417562,246344),sala=(417566,246358),sadora=(417571,246354),lot=(417549,246358),sun=(417555,246366))
NG=(.02,.11)
def g(ten,V,z=0,k=1,o=(0,0)):
    """da giac tren anh (k, o: ty le va goc cua ban xem luoi) -> the gioi, chan nha"""
    a=ANH[ten]; P=Polygon([(q[0]+z*NG[0],q[1]+z*NG[1]) for q in(px((a[0]-417548)*256+x/k+o[0],(a[1]-246360)*256+y/k+o[1]) for x,y in V)]).buffer(0)
    return orient(P if P.geom_type=='Polygon' else max(P.geoms,key=lambda t:t.area))
def ll(la,lo): return 480+(lo-NEO[1])*MLON,270+(la-NEO[0])*MLAT
def bao(da,neo,khoa):
    j=json.load(open(f'{GOC}/assets/tools/{da}-sa-ban/mat-bang.json')); c=ll(*neo); f=lambda x,y:(c[0]+x-480,c[1]-(y-270))
    b=[(orient(Polygon([f(*p) for p in t['dinh']]).buffer(0)),t) for t in j[khoa].get('bao',[])]; h=[(affinity.translate(affinity.rotate(hb(-t[2]/2,-t[3]/2,t[2]/2,t[3]/2),t[4],origin=(0,0)),*f(t[0],t[1])),t) for t in j[khoa].get('hop',[])]
    return b,h
def dai(ten,a,b,w,z=0):
    """dai nha: hai dau truc giua va be rong, tinh theo diem anh"""
    d=math.hypot(b[0]-a[0],b[1]-a[1]); n=(-(b[1]-a[1])/d*w/2,(b[0]-a[0])/d*w/2); return g(ten,[(a[0]+n[0],a[1]+n[1]),(b[0]+n[0],b[1]+n[1]),(b[0]-n[0],b[1]-n[1]),(a[0]-n[0],a[1]-n[1])],z)
def moi(*ds,seed=1,tam=None):
    q=U(list(ds)).envelope.centroid if tam is None else Point(tam); M=MoHinh((q.x,q.y)); caycoi(M); return M,nen(M,0),M.p('than'),np.random.default_rng(seed)
def o_nhe(M,ten,w,H,KINH,SAN,dung=None):
    """o mat dung nhe cho khoi minh hoa va van phong"""
    L=M.p(ten); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),KINH,.95); L.tu((-a,-.12,H-.7),(a,-.12,H-.7),(a,-.12,H),(-a,-.12,H),SAN)
    if dung is not None: L.tu((-a,-.3,0),(-a+.4,-.3,0),(-a+.4,-.3,H),(-a,-.3,H),dung); L.tu((-a+.4,-.3,0),(-a+.4,0,0),(-a+.4,0,H),(-a+.4,-.3,H),dung,.7)
def dinh(M,P,z,h,mat,buoc=1.6,vien=None):
    """vuong mien nan dung"""
    S=M.p('than')
    for A,b,d,a in canh(P):
        for t in np.arange(.3,d,buoc): S.hop(A[0]+math.cos(a)*t,A[1]+math.sin(a)*t,z,.3,.45,h,mat,a)
        S.hop((A[0]+b[0])/2,(A[1]+b[1])/2,z+h-.3,d+.5,.8,.5,vien if vien is not None else mat,a,day=True)
def viahe(M,L,buoc,rng,tranh=None): hang_cay(M,L,buoc,rng,(5.5,8),.05,tranh=tranh)
def ds(q): return [orient(t) for t in(getattr(q,'geoms',None) or [q]) if t.geom_type=='Polygon' and t.area>8]
def dat_de(M,P,n,H,mo,T,vien,rng=None,cay=0,tranh=None):
    """khoi de + san vuon tren mai"""
    S=M.p('than')
    for q in ds(P): thap(M,q,0,n,H,lambda i,k,nk,f,nn,gd:mo,3.6,None); S.phang(q,n*H,T['DA']); S.vach(q.buffer(.25,join_style=2),n*H-.4,n*H+1.05,vien)
    if cay: san_vuon(M,P,n*H,T,rng,tranh or Point(0,0).buffer(.1),cay)
# ---------------------------------------------------------------- The Metropole
GA=[[(747,122),(779,152),(725,216),(691,187)],[(785,171),(845,205),(838,226),(855,226),(900,255),(878,290),(858,320),(815,292),(741,225),(756,192)],
    [(613,330),(652,357),(600,427),(563,405)],[(663,372),(743,418),(724,455),(700,490),(640,455),(622,430),(645,400)],
    [(448,519),(490,540),(447,618),(406,595)],[(503,554),(552,580),(602,598),(598,618),(645,618),(640,640),(610,700),(470,625),(478,597),(497,585)]]
HGA=5.5+11*3.6
def met_a(): import metropole; return metropole.met_a()      # dung theo anh chup cong trinh va mat bang, xem metropole.py
OPE=(10.7773994,106.7123817)
def met_b(): import metropole; return metropole.met_b()
# ---------------------------------------------------------------- Sala: Sarene, Savila, Sadora
def _c(ten,x,y): return px((ANH[ten][0]-417548)*256+x,(ANH[ten][1]-246360)*256+y)
def nguoc(X,Y): return round(NEO[0]+(Y-270)/MLAT,7),round(NEO[1]+(X-480)/MLON,7)
NSR=nguoc(*_c('sarene',735,527)); NSV=nguoc(*_c('savila2',699,912))
NSD=(25,25,22,22)   # Sadora: hai tháp 25 tầng, hai tháp 22 tầng; thứ tự tháp là ước
def sarene(): import sala_moi; return sala_moi.sarene()      # dung theo mat bang va phoi canh
def savila(): import sala_moi; return sala_moi.savila()      # dung theo sa ban that
# ---------------------------------------------------------------- Sala da co cu dan
NT=[((1215,1321),(1364,1531)),((1366,1553),(1471,1774)),((1508,1863),(1639,2084)),((1645,2105),(1760,2331)),((1808,2410),(1924,2632)),((1934,2663),(2187,3142)),((2208,3182),(2328,3432)),((2018,2295),(2140,2542)),((2140,2563),(2260,2790)),((2276,2810),(2403,3034))]
def _pho(M,T,S,P,o,H=3.6,n=4,mai=None):
    thap(M,P,0,1,4.6,lambda i,k,nk,f,nn,a:'npX',5.2,None); r=orient(P); thap(M,r,4.6,n-1,H,lambda i,k,nk,f,nn,a:o,5.2,mai,T['SANG'],vien_cao=.8)
    q=orient(P.minimum_rotated_rectangle); e=max(canh(q),key=lambda t:t[2]); c=q.centroid; z=4.6+(n-1)*H
    for k in range(int(e[2]/10.4)): u=(k+.5)*10.4-e[2]/2; S.hop(c.x+math.cos(e[3])*u,c.y+math.sin(e[3])*u,z,4.6,5,2.7,T['SANG'],e[3])
def sala_tay():
    """biet thu mai ngoi va nha pho doc Nguyen Co Thach, phia nam"""
    V=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/villa-sala.json')); st=[dai('sala',a,b,60,14) for a,b in NT]
    M,T,S,rng=moi(*st,*[Point(v[:2]).buffer(5) for v in V],seed=35); vl=M.vl; NG_=vl('ngoi','#b8583c'); TU=vl('tuongBT','#e7dcc6'); K=vl('kinhNP','#4b5c66',8); TR=vl('trang','#ece6d8'); NA=vl('nauNP','#6a4a38')
    o_nhe(M,'npK',5.2,3.6,K,TR,TR); o_nhe(M,'npX',5.2,4.6,vl('kinhAm','#c9a36a',8),NA,NA)
    L=M.p('bt'); K_=.5; L.hop(0,0,0,.86,.86,7.2,TU)      # mot biet thu chuan 1x1 m, cao 10,6 m
    for sg in(-1,1):
        for x in(-.24,.0,.24):
            for z0 in(.9,4.3): L.tu(*[(x+a*.075,sg*.434,z) for a,z in((-1,z0),(1,z0),(1,z0+2),(-1,z0+2))],K); L.tu(*[(sg*.434,x+a*.075,z) for a,z in((-1,z0),(1,z0),(1,z0+2),(-1,z0+2))],K)
    L.hop(0,0,3.35,.93,.93,.35,TR); L.hop(0,0,7.0,1.0,1.0,.28,TR); G=[(-.52,-.52,7.28),(.52,-.52,7.28),(.52,.52,7.28),(-.52,.52,7.28)]; A,B=(-.12,0,10.6),(.12,0,10.6)
    L.tu(G[0],G[1],B,A,NG_); L.tu(G[2],G[3],A,B,NG_); L.tu(G[1],G[2],B,B,NG_,.85); L.tu(G[3],G[0],A,A,NG_,.85)
    for x,y,a,b,r in V: M.dat('bt',x,y,0,rad(r),(a,b,1)); [M.dat(('cay','cay2','buiCay')[k%3],x+math.cos(rad(r+t))*(a*.5+3.2),y+math.sin(rad(r+t))*(a*.5+3.2),.05,t,rng.uniform(2.5,5)) for k,t in enumerate((38,142,221,318))]
    import sala_cu,sala_them; sala_them.the_thao(M,T,S,rng); sala_them.vuon_clb(M,T,S,rng); sala_them.biet_thu_bang(M,T,S,rng); sala_cu.cau_lac_bo(M,T,S); [sala_cu.pho(M,T,S,P) for P in st]
    for a,b in NT:
        for sg in(-1,1): d=math.dist(a,b); n=(-(b[1]-a[1])/d*48*sg,(b[0]-a[0])/d*48*sg); viahe(M,LineString([_c('sala',p[0]+n[0],p[1]+n[1]) for p in(a,b)]),9,rng,None)
    return M,dict(np=st)
def sala_dong(): import sala_cu; return sala_cu.sala_dong()      # Thiso, Thisofic, Sarimi, Sarica, Sarina, nha pho: dung theo anh ve tinh va phoi canh
# ---------------------------------------------------------------- Suro, The River
def hudson_khoi(): return [orient(Polygon(q)) for q in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/bao-thu-thiem.json'))['hudson_khoi']]
def bao_mb(*k): d=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/bao-thu-thiem.json')); return [orient(Polygon(d[t])) for t in k]
def suro(): import suro_river; return suro_river.suro()      # dung lai 01/01/2027, xem suro_river.py
def river(): import suro_river; return suro_river.river()
# ---------------------------------------------------------------- Metronas, Lotte 2A, Sun 2C (minh hoa tru The Orbis)
MTN=(10.7853225,106.7409896)
def metronas(): import metronas_moi; return metronas_moi.metronas()      # The Orbis theo mat bang, khu tay theo mat bang tong the va phoi canh
def ga(): import metronas_moi; return metronas_moi.ga()      # y tuong quy hoach
E2=_c('lot',2110,1530); GE=math.atan2(_c('lot',2560,1460)[1]-E2[1],_c('lot',2560,1460)[0]-E2[0])
def _e(u,v,a,b,r=0): c=(E2[0]+u*math.cos(GE)-v*math.sin(GE),E2[1]+u*math.sin(GE)+v*math.cos(GE)); return orient(affinity.translate(affinity.rotate(hb(-a/2,-b/2,a/2,b/2),math.degrees(GE)+r,origin=(0,0)),*c))
LOTTE=[('2-1 A',45,170,36,34,60,4.2,'L'),('2-1 B',112,128,46,34,22,4.4,'L'),('2-3 A',118,205,40,32,52,4.2,'L'),('2-3 B',188,205,48,36,24,4.4,'L'),('2-2 A',32,38,34,24,38,3.5,'N'),('2-2 B',40,82,34,24,40,3.5,'N'),('2-4 A',112,38,34,22,22,3.5,'N'),('2-4 B',118,76,34,22,20,3.5,'N'),('2-6 A',188,40,40,22,15,3.5,'N'),('2-6 B',206,82,34,24,13,3.5,'N')]
def lotte():
    P_=[(t,_e(*t[1:5])) for t in LOTTE]; M,T,S,rng=moi(*[p for _,p in P_],seed=40); vl=M.vl; X=vl('kinhLT','#a9c3d0',8); TR=vl('trang','#eeeeea'); DO=vl('dongLT','#a87a55'); AM=vl('kinhAm','#d6a566',8); w=3.8
    o_nhe(M,'lL',3.8,4.2,X,TR,TR); o_nhe(M,'lM',3.8,4.4,X,TR,TR); o_mat(M,'lN',w,3.5,T['KINH'],TR,TR); o_mat(M,'lB',w,3.5,T['KINH'],DO,TR,T['LAN'],sau=1.4); o_mat(M,'lX',w,4.8,AM,DO,TR,lam=2,LAM=TR)
    de=[_e(78,150,132,84),_e(152,205,124,76),_e(36,60,58,82),_e(115,57,56,76),_e(198,60,66,76)]; de[1]=orient(de[1].difference(de[0].buffer(9))); CAO=U([p for _,p in P_])
    for k,q in enumerate(de): dat_de(M,q,4 if k<2 else 2,4.8,'lX',T,TR,rng,60 if k<2 else 40,CAO)
    for (ten,u,v,a,b,n,H,kieu),P in P_:
        z=19.2 if kieu=='L' else 9.6; m=n-(4 if kieu=='L' else 2)
        if kieu=='L':
            o='lL' if H<4.3 else 'lM'; c=[m//3,m//3,m-2*(m//3)] if n>40 else [m//4,m-m//4]; q=P
            for j,f_ in enumerate(c): thap(M,q,z,f_,H,lambda i,k,nk,f,nn,g_:o,3.8,T['CO'] if j<len(c)-1 else T['MAI'],TR); z+=f_*H; q=orient(q.buffer(-1.7,join_style=2)); 
            dinh(M,orient(q.buffer(1.7,join_style=2)),z,8,TR,2)
        else: thap(M,P,z,m,H,lambda i,k,nk,f,nn,g_:'lB' if (k+i*2)%4 in(1,2) else 'lN',w,None); mai_xanh(M,P,z+m*H,T,rng,14)
    for q in(_e(77,57,18,5),_e(158,66,30,6)): ho(M,q,.2,TR,T['NUOC'])
    v=_e(125,130,262,252); S.phang(v.difference(U(de).buffer(1)),.06,T['DA']); q=v.difference(U(de).buffer(3)).buffer(-1); S.phang(q.difference(q.buffer(-3)),.12,T['CO']); rai_cay(M,q,170,rng,(4,8),ten=('cay','cay2','dua')); viahe(M,LineString(v.buffer(5,join_style=2).exterior.coords),8,rng); return M,dict(l=[(t,p) for t,p in P_])
SUN=[('Tháp 69 tầng',(1000,1230),44,42,69,3.9,40),('Condotel 1',(760,1180),46,24,25,3.6,42),('Condotel 2',(860,1430),46,24,25,3.6,42),('Căn hộ 1',(1290,1430),40,26,45,3.5,32),('Căn hộ 2',(1330,1680),40,26,42,3.5,32)]
def sun():
    P_=[(t,orient(affinity.translate(affinity.rotate(hb(-t[2]/2,-t[3]/2,t[2]/2,t[3]/2).buffer(-5).buffer(5,2),-t[6],origin=(0,0)),*_c('sun',*t[1])))) for t in SUN]; M,T,S,rng=moi(*[p for _,p in P_],seed=41); vl=M.vl; X=vl('kinhSun','#9fb9c6',8); TR=vl('trang','#ecebe6'); VA=vl('vangSun','#c4a064')
    o_nhe(M,'uK',4,3.9,X,TR,VA); o_nhe(M,'uC',4,3.6,X,TR,TR)
    for t,P in P_:
        d=orient(P.buffer(12)); [S.vach(d,k*4.6,k*4.6+3.6,X) or S.vach(d.buffer(1),k*4.6+3.6,k*4.6+4.6,TR) or S.phang(d.buffer(1),k*4.6+4.6,TR) for k in range(4)]; S.phang(d.buffer(-1).difference(P),18.5,T['CO']); rai_cay(M,d.buffer(-2).difference(P.buffer(1)),40,rng,(2,5),18.4,ten=('cay','buiCay','dua')); n=t[4]-4; H=t[5]; z=18.4
        if t[4]>60:
            for j in range(3): m=n//3+(n%3 if j==2 else 0); thap(M,orient(P.buffer(-j*2.6)),z,m,H,lambda i,k,nk,f,nn,g_:'uK',4,TR,TR); z+=m*H
            q=orient(P.buffer(-7.8)); S.vach(q,z,z+9,X); S.phang(q,z+7,TR)
        else: thap(M,P,z,n,H,lambda i,k,nk,f,nn,g_:'uC',4,T['MAI'],TR)
    return M,dict(l=P_)
def vas(): import sala_them; return sala_them.them()      # truong Viet Uc, hai dai nha xay tho
def sunave(): import sala_them; return sala_them.sun_ave()      # khoi don gian
def ben(): import sala_ben; return sala_ben.ben()      # ben du thuyen, theo phoi canh, chua xay
def sarene2(): import sala_moi; return sala_moi.sarene(True)   # lo canh Sarene, doi xung, theo sa ban that
def sbac(): import sala_bac; return sala_bac.bac('ABC')  # Bac Sala, theo phoi canh, chua xay
def svien(): import sala_bac; return sala_bac.bac('DGV')   # Bac Sala phia dong va to hop benh vien
def smct(): import sala_bac; return sala_bac.mct()      # ba khoi de doc Mai Chi Tho, theo phoi canh
CUM=dict(meta=met_a,metb=met_b,sarene=sarene,savila=savila,salat=sala_tay,salad=sala_dong,suro=suro,river=river,metronas=metronas,ga=ga,lotte=lotte,sun=sun,vas=vas,sunave=sunave,ben=ben,sarene2=sarene2,sbac=sbac,svien=svien,smct=smct)
def khoi_():
    r=lambda v:round(v,2); out={}; tam={}
    def hop(P,O,z0,z1): q=orient(P.minimum_rotated_rectangle); c=q.centroid; e=max(canh(q),key=lambda t:t[2]); return [r(c.x-O[0]),r(c.y-O[1]),r(e[2]),r(q.area/e[2]),r(math.degrees(e[3])),z0,r(z1)]
    def muc(id_,ds_,mau,gop=None):
        """ds_: (ten, tang, [da giac], cao)"""
        c=U([p for t in ds_ for p in t[2]]).envelope.centroid; O=(c.x,c.y); out[id_]=dict(ll=nguoc(*O),toa=[dict(ten=t[0],nhan=t[0],tang=t[1],mau=mau,hop=[hop(p,O,0,t[3]) for p in t[2]]) for t in ds_])
    d={}
    for k,f in CUM.items(): M,d[k]=f(); tam[k]=([round(M.tam[0],1),round(540-M.tam[1],1)],round(max(math.hypot(q[0]-M.tam[0],q[1]-M.tam[1]) for t in M.th.values() for q in t)))
    X=[.60,.72,.80]; N=[.42,.36,.31]; TRG=[.85,.86,.85]; a,b=d['meta'],d['metb']
    muc('metropole-galleria',[(f'Galleria {i+1}',12,a['ga'][2*i:2*i+2],a['z'][0]) for i in range(3)],N); muc('metropole-crest',[('The Crest',24,[a['cr']],a['z'][1])],X); muc('metropole-mett',[('The Mett',23,[a['mt']],a['z'][2])],N); muc('metropole-hallmark',[('The Hallmark',30,[a['hm']],a['z'][3])],X)
    muc('metropole-opera',[(f'The Opera {i+1}',24,[p],b['z'][0]) for i,p in enumerate(b['op'])],X); muc('metropole-opusk',[('OpusK bắc',28,[b['na']],b['z'][1]),('OpusK nam',36,[b['sa']],b['z'][2])],[.68,.60,.50])
    muc('suro-collection-saigon',[('T1',25,[d['suro']['t1']],d['suro']['z'][0]),('T2',32,[d['suro']['t2']],d['suro']['z'][1])]+[(f'Thấp tầng {i+1}',4 if i!=2 else 5,[p],14 if i!=2 else 17.5) for i,p in enumerate(d['suro']['lt'])],TRG)
    muc('the-river-thu-thiem',[('Seine',12,d['river']['se'],d['river']['z'][0])]+[('Thames',18,[d['river']['ht'][0]],d['river']['z'][1]),('Hudson',18,hudson_khoi(),d['river']['z'][1])],[.45,.42,.41])
    muc('the-orbis',[(f'The Orbis {i+1}',n,[p],z) for i,(n,(p,z)) in enumerate(zip((53,60),d['metronas']['o']))],[.66,.74,.80])
    s,e=d['sarene'],d['salad']; muc('sala-dai-quang-minh',[('Thiso Mall',8,[e['ma']],33.5),('Sofic Tower',20,[e['vp']],112)]+[(f'Sarimi {i+1}',12,[p],42.4) for i,p in enumerate(e['si'])]+[(f'Sarica {i+1}',8,[p],29) for i,p in enumerate(e['sc'])]+[(f'Sarina {i+1}',10,[p],35) for i,p in enumerate(e['sn'])]+[(f'Sadora {i+1}',NSD[i],[p],NSD[i]*3.4) for i,p in enumerate(s['sd'])],[.80,.73,.63])
    muc('sarene',[('Residence A',25,[s['sr'][0]],s['z'][0]),('Residence B',25,[s['sr'][1]],s['z'][0]),('Edition E2',25,[s['sr'][2]],s['z'][0]),('Edition E1',25,[s['sr'][3]],s['z'][0])],X); muc('savila',[('Savila A',11,[d['savila']['sv'][0]],42.4),('Savila B',11,[d['savila']['sv'][1]],42.4)],[.79,.70,.58])
    muc('eco-smart-city',[(f'Lô {t[0]}',t[5],[p],19.2+(t[5]-4)*t[6] if t[7]=='L' else 9.6+(t[5]-2)*t[6]) for t,p in d['lotte']['l']],TRG); muc('sun-thu-thiem-2c',[(t[0],t[4],[p],18.4+(t[4]-4)*t[5]) for t,p in d['sun']['l']],[.74,.80,.82])
    print(json.dumps(dict(khoi=out,tam=tam,neoSarene=NSR,neoSavila=NSV),ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='khoi': khoi_()
    else: CUM[sys.argv[1]]()[0].xuat(sys.argv[2])
