"""Vung Thu Thiem, dot 2: The Metropole, Sala (Sarene, Savila, phan da co cu dan), Suro, The River, Metronas; Lotte 2A va Sun 2C minh hoa.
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
def met_a():
    G=[g('metropole',V,HGA) for V in GA]; de=[g('metropole',V,14) for V in([(648,222),(688,172),(760,87),(928,225),(883,317),(858,325),(741,235),(725,216),(690,245)],[(606,322),(660,352),(765,425),(765,478),(700,497),(560,410)],[(440,512),(500,535),(667,632),(622,713),(470,640),(398,598)])]
    thap_=[g('metropole',V,16) for V in([(768,283),(862,347),(825,420),(712,362)],[(645,467),(765,478),(697,593),(602,527)])]
    ZC=9+22*3.5; cr=g('metropole',[(1018,377),(1045,395),(1190,510),(1175,535),(1160,560),(1130,598),(1108,575),(1055,515),(973,462),(959,436),(988,405)],ZC); cd=g('metropole',[(1012,315),(1060,335),(1207,480),(1203,522),(1130,602),(1090,565),(1050,520),(950,442),(985,395)],9); cp=g('metropole',[(905,440),(945,455),(915,500),(878,475)],8)
    ZM=9+20*3.5; mt=g('metropole',[(923,577),(1062,651),(1015,753),(868,671)],ZM); md=g('metropole',[(918,556),(1100,628),(1030,765),(856,680)],9)
    ZH=12+28*4; hm=g('metropole',[(765,731),(960,846),(897,934),(715,832)],ZH); hd=g('metropole',[(768,725),(992,800),(900,936),(712,834)],12)
    M,T,S,rng=moi(*G,cr,mt,hm,seed=31); vl=M.vl; NAU=vl('nauMet','#4a4038'); AM=vl('kinhAm','#c9a36a',8); GOC=vl('damMet','#6b5a4a'); X=vl('kinhXanh','#5d86a6',8); TR=vl('trang','#e3e3df'); GX=vl('maiXanh','#3f8a63'); w=3.5
    o_mat(M,'gK',w,3.6,T['KINH'],NAU,NAU,lam=3,LAM=GOC); o_mat(M,'gB',w,3.6,T['KINH'],NAU,TR,T['LAN']); o_mat(M,'gX',w,4.6,AM,NAU,T['SANG'],lam=2,LAM=T['SANG'])
    o_mat(M,'cK',w,3.5,X,TR,TR); o_mat(M,'cB',w,3.5,X,TR,TR,T['LAN'],sau=1.4); o_mat(M,'cD',w,3.5,X,T['DAM'],T['DAM'],lam=2,LAM=GOC); o_mat(M,'tK',w,3.5,T['KINH'],NAU,GOC,lam=2,LAM=NAU); o_mat(M,'tB',w,3.5,T['KINH'],NAU,GOC,T['LAN'])
    o_kinh(M,'hK',3.6,4,vl('kinhHM','#4d6b80',1),T['DAM'])
    LOT=U(G+thap_)
    for q in de: dat_de(M,q,3,4.6,'gX',T,T['SANG'],rng,26,LOT)
    for P in G:
        thap(M,P,5.5,11,3.6,lambda i,k,nk,f,nn,a:'gB' if (k+i)%3==1 and f>1 else 'gK',w,GX,TR,goc=NAU); q=P.buffer(-4,join_style=2); [S.khoi(t,HGA,HGA+2.6,T['XAM']) for t in ds(q)[:1]]; S.vach(P,0,5.5,AM)
    for P in thap_: thap(M,P,0,5,3.6,lambda i,k,nk,f,nn,a:'gB' if k%2 else 'gK',w,None); mai_xanh(M,P,18,T,rng,12)
    hbo=g('metropole',[(633,232),(655,250),(632,286),(529,436),(503,405)],5); S.khoi(orient(hbo.buffer(3,join_style=2)),0,4.6,NAU,T['DA']); ho(M,hbo,4.7,TR,T['NUOC']); dat_de(M,cd,2,4.5,'gX',T,TR,rng,30,cr); S.khoi(cp,0,8,AM,TR)
    thap(M,cr,9,22,3.5,lambda i,k,nk,f,nn,a:'cD' if nk>5 and k==nk//2 else 'cB' if (k*2+i)%5 in(0,1,3) else 'cK',w,T['MAI'],TR,goc=TR); S.vach(cr,0,9,AM); dinh(M,orient(cr.buffer(-.4)),ZC,4,TR,3.2); tum(M,cr,ZC,T['XAM'])
    for A,b,d,a in canh(cr,14):          # song kinh cheo dac trung
        for t in(.22,.78): S.tu(*[(A[0]+math.cos(a)*(d*t+e)+math.sin(a)*.9,A[1]+math.sin(a)*(d*t+e)-math.cos(a)*.9,z) for e,z in((-1.6,9),(.2,9),(2.4,ZC+4),(.6,ZC+4))],T['LAN'])
    dat_de(M,md,2,4.5,'gX',T,NAU,rng,20,mt); S.vach(mt,0,9,AM); thap(M,mt,9,20,3.5,lambda i,k,nk,f,nn,a:'tB' if k%4 in(1,2) else 'tK',w,T['MAI'],NAU,goc=GOC); tum(M,mt,ZM,T['XAM'],.4)
    dat_de(M,hd,3,4,'gX',T,T['DAM'],rng,12,hm); thap(M,hm,12,28,4,lambda i,k,nk,f,nn,a:'hK',3.6,T['MAI'],T['DAM'],goc=T['XAM']); S.vach(hm,0,12,vl('kinhHM')); tum(M,hm,ZH,T['XAM'],.45,4)
    tr=U(de+[cd,md,hd]+thap_+[hbo]).buffer(2)
    for V in([(440,470),(760,70)],[(790,80),(960,220)],[(1010,290),(1220,460)],[(390,630),(630,740)],[(660,600),(900,330)],[(710,870),(880,970)]): viahe(M,LineString([px((ANH['metropole'][0]-417548)*256+x,(ANH['metropole'][1]-246360)*256+y) for x,y in V]),8,rng,tr)
    rai_cay(M,g('metropole',[(690,250),(735,275),(700,330),(660,310)]),14,rng,(4,7),tranh=tr)
    return M,dict(ga=G,cr=cr,mt=mt,hm=hm,z=(HGA,ZC,ZM,ZH))
OPE=(10.7773994,106.7123817)
def met_b():
    b,h=bao('metropole-thu-thiem',OPE,'o'); T1=[P for P,t in b if t['den']>10]; de=[P for P,t in b if t['den']<=10]+[P for P,t in h]
    na=g('metropole',[(632,944),(824,1050),(765,1153),(571,1047)],12); nd=g('metropole',[(626,915),(645,912),(835,1003),(847,1026),(794,1168),(765,1160),(556,1041)],12); sa=g('metropole',[(544,1168),(744,1244),(703,1341),(515,1256)],12); sd=g('metropole',[(523,1112),(559,1120),(550,1165),(753,1241),(715,1341),(688,1353),(482,1276),(468,1253)],12)
    M,T,S,rng=moi(*T1,na,sa,seed=32); vl=M.vl; X=vl('kinhXanh','#5d86a6',8); TR=vl('trang','#e3e3df'); AM=vl('kinhAm','#c9a36a',8); DO=vl('dongMet','#94714f'); w=3.6
    o_mat(M,'pK',w,3.4,X,TR,TR); o_mat(M,'pB',w,3.4,X,TR,TR,T['LAN'],sau=1.4); o_mat(M,'pX',w,4.7,AM,DO,T['SANG'],lam=2,LAM=DO); o_mat(M,'kK',w,3.7,X,DO,DO,lam=1,LAM=TR); o_mat(M,'kB',w,3.7,X,DO,TR,T['LAN'],sau=1.3)
    CAO=U(T1)
    D=U(de) if de else CAO.buffer(3)
    dat_de(M,D,4,4.7,'pX',T,T['SANG'],rng,60,CAO); z=18.8
    for P in T1: thap(M,P,z,20,3.4,lambda i,k,nk,f,nn,a:'pB' if (k+i*2)%4 in(1,2) else 'pK',w,T['MAI'],TR); dinh(M,orient(P.buffer(-.5)),z+68,3.6,TR,3.4); tum(M,P,z+68,T['XAM'])
    hbo=g('metropole',[(222,845),(243,850),(247,880),(205,905),(160,1010),(140,1000)],19).difference(CAO.buffer(1)).intersection(D.buffer(8)); [ho(M,q,z+.1,TR,T['NUOC']) for q in ds(hbo)]
    for t,d,n in((na,nd,36),(sa,sd,28)):
        dat_de(M,d,3,4.7,'pX',T,DO,rng,24,t); P=orient(t.buffer(-3.5,join_style=2)); S.vach(P,0,14.1,AM); thap(M,P,14.1,n-3,3.7,lambda i,k,nk,f,nn,a:'kB' if k in(0,1,nk-1,nk-2) or k%5==2 else 'kK',w,T['MAI'],DO,goc=TR); zt=14.1+(n-3)*3.7; dinh(M,P,zt,5,DO,2.2); tum(M,P,zt,T['XAM'],.4,4)
    tr=U([D,nd,sd]).buffer(2)
    for q in(D.convex_hull,nd,sd): viahe(M,LineString(orient(q).buffer(5,join_style=2).exterior.coords),8,rng,tr)
    return M,dict(op=T1,na=orient(na.buffer(-3.5,join_style=2)),sa=orient(sa.buffer(-3.5,join_style=2)),z=(z+68,14.1+33*3.7,14.1+25*3.7))
# ---------------------------------------------------------------- Sala: Sarene, Savila, Sadora
def _c(ten,x,y): return px((ANH[ten][0]-417548)*256+x,(ANH[ten][1]-246360)*256+y)
def nguoc(X,Y): return round(NEO[0]+(Y-270)/MLAT,7),round(NEO[1]+(X-480)/MLON,7)
NSR=nguoc(*_c('sarene',735,527)); NSV=nguoc(*_c('savila2',699,912))
def sarene():
    B=[bao('sarene',NSR,k) for k in 'abcd']; Th=[b[0][0] for b,_ in B]; de=[(P,t) for _,h in B for P,t in h]
    SD=[g('sadora',V,72,1.05) for V in([(535,410),(560,408),(640,440),(735,475),(725,500),(700,515),(755,510),(740,565),(690,545),(665,535),(590,505),(550,505),(530,505)],[(690,560),(740,565),(775,575),(755,680),(720,765),(615,735),(640,635),(675,640)],[(385,515),(440,525),(425,600),(400,680),(380,730),(310,720),(350,580)],[(345,740),(405,765),(430,745),(530,770),(500,880),(320,830)])]
    M,T,S,rng=moi(*Th,*SD,seed=33); vl=M.vl; X=vl('kinhXanh','#4f7f9f',8); TR=vl('trang','#e9e7e1'); AM=vl('kinhAm','#d3a765',8); DO=vl('dong2','#8a6443'); BE=vl('beSadora','#cdbfa6'); w=3.4
    o_mat(M,'sK',w,3.5,X,T['DAM'],TR); o_mat(M,'sB',w,3.5,X,T['DAM'],TR,T['LAN'],sau=1.3); o_mat(M,'sX',w,5,AM,DO,DO,lam=1,LAM=T['SANG']); o_mat(M,'dK',w,3.4,T['KINH'],BE,BE,lam=1,LAM=BE); o_mat(M,'dB',w,3.4,T['KINH'],BE,TR,T['LAN'])
    L=M.p('sX'); xanh=M.p('sG'); a=w/2; xanh.tu((-a,.5,0),(a,.5,0),(a,.5,3.5),(-a,.5,3.5),vl('xanhDung','#6f8f55')); xanh.hop(0,-.1,3.1,w,.8,.4,TR)
    D=U([P for P,t in de if 'Pavilion' not in t[7]]); CAO=U(Th)
    D=U([D]+[P.buffer(1) for P in Th]); dat_de(M,D,3,5,'sX',T,DO,rng,110,CAO)
    for q in ds(D): S.phang(q.buffer(1.6,join_style=2),14.4,DO); S.phang(q.buffer(1.6,join_style=2).difference(q),14.8,DO); S.vach(q.buffer(1.6,join_style=2),14.4,14.8,DO)
    for P,t in de:
        if 'Pavilion' in t[7]: P=orient(P); thap(M,P,0,3,4.4,lambda i,k,nk,f,nn,a:'sX',w,None); mai_xanh(M,P,14.6,T,rng,12)
    for P in Th:
        thap(M,P,15,22,3.5,lambda i,k,nk,f,nn,a:'sG' if nk>=9 and k==nk//2 else 'sB' if (k+i)%3 else 'sK',w,T['MAI'],TR); z=15+22*3.5; dinh(M,P,z,5,TR,1.7); [S.khoi(q,z,z+4,T['XAM'],T['MAI']) for q in ds(P.buffer(-6,join_style=2))]
    # ho boi tren de A-B, E1, E2
    c=ll(*NSR); R=lambda u,v:(c[0]+u*math.cos(rad(27.9))-v*math.sin(rad(27.9)),c[1]+u*math.sin(rad(27.9))+v*math.cos(rad(27.9)))
    for V in([(-46,-22),(-37,-22),(-35,12),(-44,16),(-48,4)],[(-14,-48),(6,-48),(6,-41),(-14,-41)]):
        [ho(M,q,15.05,TR,T['NUOC']) for q in ds(Polygon([R(*p) for p in V]).intersection(D.buffer(-2)).difference(CAO.buffer(1.2)))]
    for q in ds(D.buffer(5,join_style=2)): viahe(M,LineString(q.exterior.coords),7.5,rng,D.buffer(2))
    for P in SD:
        thap(M,P,0,21,3.4,lambda i,k,nk,f,nn,a:'dB' if (k+i)%3==1 and f else 'dK',w,TR,TR,goc=BE); tum(M,P,71.4,BE)
    hbo=g('sadora',[(525,520),(575,530),(530,690),(470,675)],1,1.05); S.phang(hbo.buffer(9).difference(U(SD)),.08,T['DA']); ho(M,hbo,.15,TR,T['NUOC']); rai_cay(M,U(SD).convex_hull.difference(U(SD).buffer(3)).difference(hbo.buffer(4)),46,rng,(4,8)); viahe(M,LineString(U(SD).convex_hull.buffer(7).exterior.coords),8,rng,U(SD).buffer(3))
    return M,dict(sr=Th,sd=SD,z=(15+77,71.4))
def savila():
    B=[bao('savila',NSV,k) for k in 'ab']; Th=[b[0][0] for b,_ in B]; D=[orient(P.minimum_rotated_rectangle.buffer(2.2,join_style=2)) for P in Th]
    M,T,S,rng=moi(*Th,seed=34); vl=M.vl; X=vl('kinhXanh','#5b7f8d',8); BE=vl('beSV','#c9b295'); NA=vl('nauSV','#7a5540'); AM=vl('kinhAm','#e0b06c',8); TR=vl('trang','#ebe6db'); w=3.4
    o_mat(M,'vB',w,3.6,X,NA,BE,T['LAN'],sau=1.3); o_mat(M,'vK',w,3.6,X,NA,BE,lam=1,LAM=BE); o_mat(M,'vX',w,4.5,AM,NA,NA,lam=2,LAM=BE); L=M.p('vN'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,3.6),(-a,0,3.6),BE); [L.hop(-1.2+t*.8,-.15,0,.18,.3,3.6,NA) for t in range(4)]
    for P,d in zip(Th,D):
        q=orient(em(d,3)); thap(M,q,0,3,4.5,lambda i,k,nk,f,nn,a:'vX',w,None); S.phang(q.buffer(1.5),13.1,NA); S.vach(q.buffer(1.5),13.1,13.6,NA); S.phang(q.buffer(1.5),13.6,T['DA']); S.vach(q.buffer(1.3),13.6,14.6,T['LAN']); rai_cay(M,q.buffer(1).difference(P.buffer(.5)),50,rng,(1.2,2.6),13.6,ten=('buiCay','cay'))
        thap(M,P,13.6,8,3.6,lambda i,k,nk,f,nn,a:'vN' if nk>=6 and k in(nk//2,) else 'vB' if k%4!=3 else 'vK',w,T['DA'],BE); z=13.6+8*3.6
        r=orient(P.minimum_rotated_rectangle); e=max(canh(r),key=lambda t:t[2]); c=r.centroid; F=lambda u,v:(c.x+u*math.cos(e[3])-v*math.sin(e[3]),c.y+u*math.sin(e[3])+v*math.cos(e[3])); h=lambda u,v,l,b_:orient(Polygon([F(u+a*l/2,v+b*b_/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]))
        for u in(-e[2]*.27,e[2]*.27):
            S.khoi(h(u,0,9,8),z,z+4.2,NA); q=h(u,0,15,13); S.phang(q,z+4.2,TR); S.vach(q,z+4.2,z+4.7,TR); S.phang(q,z+4.7,TR); S.khoi(h(u,0,8.5,7.5),z+4.7,z+7,NA)
        ho(M,h(0,0,e[2]*.32,7.5).intersection(P.buffer(-1)),z+.2,TR,T['NUOC']) if h(0,0,e[2]*.32,7.5).intersection(P.buffer(-1)).geom_type=='Polygon' else None
        for u in(-e[2]*.42,e[2]*.42): rai_cay(M,h(u,0,12,10).intersection(P.buffer(-1)),14,rng,(2,4.5),z,ten=('cay','buiCay','dua'))
    viahe(M,LineString(orient(U(D).minimum_rotated_rectangle).buffer(4.5,join_style=2).exterior.coords),7.5,rng,U(D).buffer(1.5)); return M,dict(sv=Th,z=(13.6+28.8,))
# ---------------------------------------------------------------- Sala da co cu dan
NP=[('sala',(2240,965),(2515,845)),('sala',(2236,1095),(2560,950)),('sala',(2255,1215),(2610,1045)),('sala',(2290,1310),(2655,1130)),('sala',(2575,815),(2745,725)),('sala',(2760,720),(2960,615)),('sala',(2965,610),(3150,520)),('sala',(2605,905),(2790,810)),('sala',(2800,805),(2995,705)),('sala',(3005,690),(3195,590)),('sala',(2690,985),(3010,835)),('sala',(2715,1085),(3040,935)),('sala',(3052,925),(3115,775)),('savila2',(411,1230),(590,1150)),('savila2',(598,1160),(764,1070)),('savila2',(783,1044),(930,960)),('savila2',(930,966),(1067,903))]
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
    for P in st: _pho(M,T,S,P,'npK',mai=T['SANG'])
    for a,b in NT:
        for sg in(-1,1): d=math.dist(a,b); n=(-(b[1]-a[1])/d*48*sg,(b[0]-a[0])/d*48*sg); viahe(M,LineString([_c('sala',p[0]+n[0],p[1]+n[1]) for p in(a,b)]),9,rng,None)
    return M,dict(np=st)
def sala_dong():
    """Thiso Mall, thap van phong, Sarimi, Sarica, Sarina, nha pho va biet thu phia dong"""
    k=.95; o=(1350,1100); ma=g('sala',[(445,1308),(473,1280),(872,1095),(937,1206),(1150,1262),(1113,1336),(612,1521),(557,1540),(464,1382)],24); vp=g('sala',[(900,1104),(974,1057),(1122,1113),(1160,1206),(1113,1215),(928,1187)],90)
    SI=[g('sala',V,40,k,o) for V in([(72,130),(230,65),(245,150),(270,195),(268,275),(205,280),(190,170),(110,187)],[(230,340),(290,325),(325,420),(362,510),(295,540),(255,450)],[(360,650),(420,620),(460,690),(520,780),(460,805),(420,760)],[(525,880),(570,835),(640,920),(705,980),(690,1010),(560,1070),(530,1025),(620,985),(600,960)])]
    SC=[g('sala',V,25,k,o) for V in([(755,1125),(805,1100),(850,1160),(895,1225),(850,1240),(820,1160),(765,1145)],[(860,1290),(910,1275),(935,1340),(880,1350)],[(935,1455),(985,1430),(1020,1500),(985,1515)],[(1010,1525),(1055,1510),(1070,1560),(1025,1575)],[(1030,1610),(1075,1595),(1050,1690),(1025,1680)])]
    SN=[g('sala',V,28,1.4,(2080,350)) for V in([(105,692),(485,492),(520,575),(135,772)],[(590,455),(930,278),(968,355),(635,505)],[(1035,222),(1375,35),(1428,120),(1078,290)])]
    np_=[dai(t,a,b,44,14) for t,a,b in NP]+[g('sala',V,14) for V in([(2134,1011),(2208,983),(2199,1169),(2143,1172)],[(2160,1258),(2218,1221),(2276,1347),(2213,1384)])]; le=g('sala',[(1299,900),(1549,788),(1633,965),(1382,1132)],11); tr_=g('sala',[(937,1447),(1141,1317),(1187,1354),(1271,1475),(1095,1596)],9)
    M,T,S,rng=moi(ma,vp,*SI,*SC,*SN,*np_[:-4],seed=36); vl=M.vl; K=vl('kinhNP','#4b5c66',8); TR=vl('trang','#ece6d8'); NA=vl('nauNP','#6a4a38'); AM=vl('kinhAm','#c9a36a',8); BE=vl('beSala','#c7ab84'); X=vl('kinhXanh','#6d93ab',8); w=3.6
    o_nhe(M,'npK',5.2,3.6,K,TR,TR); o_nhe(M,'npX',5.2,4.6,AM,NA,NA); o_nhe(M,'mlK',5,6,X,TR,TR); o_kinh(M,'vpK',3.6,4,vl('kinhVP','#5f86a0',1),TR); o_mat(M,'iK',w,3.4,T['KINH'],BE,BE,lam=1,LAM=BE); o_mat(M,'iB',w,3.4,T['KINH'],BE,TR,T['LAN']); o_mat(M,'nK',w,3.4,T['KINH'],T['XAM'],T['SAN']); o_mat(M,'nB',w,3.4,T['KINH'],T['XAM'],T['SAN'],T['LAN'],sau=1.6)
    thap(M,ma,0,4,6,lambda i,k,nk,f,nn,a:'mlK',5,TR,TR); q=ma.buffer(-9,join_style=2); [S.khoi(t,24,26.5,X,vl('kinhMai','#a9c6d2',1)) for t in ds(q)]
    thap(M,vp,0,22,4,lambda i,k,nk,f,nn,a:'vpK',3.6,T['MAI'],TR); tum(M,vp,88,T['XAM'],.45,4)
    for P in SI: S.vach(P,0,5,AM); thap(M,P,5,10,3.4,lambda i,k,nk,f,nn,a:'iB' if (k+i)%2 else 'iK',w,T['SAN'],BE,goc=BE); dinh(M,orient(P.buffer(-.3)),39,3,BE,2.6)
    for P in SC: thap(M,P,0,7,3.5,lambda i,k,nk,f,nn,a:'nB' if k%3 else 'nK',w,None); mai_xanh(M,P,24.5,T,rng,10)
    for P in SN: S.vach(P,0,4.6,AM); thap(M,P,4.6,7,3.4,lambda i,k,nk,f,nn,a:'nB' if k%4!=2 else 'nK',w,None); mai_xanh(M,P,28.4,T,rng,46)
    for V,kk,oo in(([(130,160),(165,155),(190,290),(155,245)],k,o),([(480,855),(510,865),(565,925),(535,960),(490,900)],k,o),([(870,1375),(960,1330),(1000,1350),(1000,1400),(890,1415)],k,o),([(500,500),(575,455),(608,535),(545,560)],1.4,(2080,350)),([(945,245),(1020,212),(1048,300),(985,330)],1.4,(2080,350))):
        q=g('sala',V,3,kk,oo).difference(U(SI+SC+SN).buffer(1)); [ho(M,t,.3 if kk==k else 5,TR,T['NUOC']) for t in ds(q)]; kk!=k and [S.khoi(t.buffer(2.2,join_style=2),0,4.9,BE,T['DA']) for t in ds(q)]
    for P in np_: _pho(M,T,S,P,'npK',mai=TR)
    S.vach(le,0,10,TR); S.phang(le,10,TR); r=le.buffer(-7,join_style=2); S.khoi(orient(r),10,12,TR); thap(M,tr_,0,2,4.2,lambda i,k,nk,f,nn,a:'npK',5.2,TR)
    # biet thu san vuon phia dong: hai dai, moi dai hai hang
    XT=vl('xiMang','#8d8579'); XD=vl('xiMangDam','#5d574f')
    M.p('bd')
    for a,b in(((150,625),(1215,85)),((318,950),(1420,385))):
        A=_c('sala',a[0]/1.15+2180,a[1]/1.15+1000); B=_c('sala',b[0]/1.15+2180,b[1]/1.15+1000); an=math.atan2(B[1]-A[1],B[0]-A[0]); D=math.dist(A,B); n=round(D/30.4)
        for i in range(n+1):
            for h_ in(-1,1):
                t=D*i/n+(h_*7); y=h_*16.5; X_,Y_=A[0]+math.cos(an)*t-math.sin(an)*y,A[1]+math.sin(an)*t+math.cos(an)*y; M.dat('bd',X_,Y_,0,an+(0 if h_<0 else math.pi),(1.22,1.4,1))
        for sg in(-1,1): viahe(M,LineString([(A[0]+math.cos(an)*t-math.sin(an)*sg*37,A[1]+math.sin(an)*t+math.cos(an)*sg*37) for t in(-10,D+10)]),9,rng)
    L=M.p('bd'); L.hop(0,0,0,20,16,3.6,XT); L.hop(-2,1,3.6,16,14,7,XT); L.hop(-2,1,10.6,17,15,.5,XD); L.hop(2,3,11,8,7,2.8,XT); L.hop(12,0,0,8,12,3.3,XD)
    for x in(-7,-2.4,2.2):
        for z in(.5,4.2,7.6): L.tu((x-1.6,-8.06 if z<1 else -6.06,z),(x+1.6,-8.06 if z<1 else -6.06,z),(x+1.6,-8.06 if z<1 else -6.06,z+2.5),(x-1.6,-8.06 if z<1 else -6.06,z+2.5),K); L.tu((x+1.6,8.06,z),(x-1.6,8.06,z),(x-1.6,8.06,z+2.5),(x+1.6,8.06,z+2.5),K)
    c=_c('sala',2010,1547); DO=vl('doHoa','#c8393f'); S.ong([(c[0]+11*math.cos(t),c[1]+11*math.sin(t),7) for t in np.linspace(0,TAU,40)],3.4,DO,8)
    tr=U(SI+SC+SN+np_+[ma,vp,le,tr_]).buffer(2.5)
    for a,b in(((2120,860),(3060,380)),((1700,1120),(1790,1560)),((1840,1700),(2170,2090)),((1420,1300),(1560,1640)),((1700,1800),(1900,2180)),((2090,1000),(2130,1400))): viahe(M,LineString([_c('sala',*a),_c('sala',*b)]),8,rng,tr)
    for t,a,b in NP:
        d=math.dist(a,b); n=(-(b[1]-a[1])/d*38,(b[0]-a[0])/d*38); viahe(M,LineString([_c(t,p[0]+n[0],p[1]+n[1]) for p in(a,b)]),10,rng,tr)
    return M,dict(ma=ma,vp=vp,si=SI,sc=SC,sn=SN,z=(24,88,39,24.5,28.4))
# ---------------------------------------------------------------- Suro, The River
def suro():
    f=lambda V,z:g('suro',V,z,2.2,(400,350)); T1=f([(125,550),(215,520),(235,515),(355,445),(385,510),(440,560),(445,630),(350,655),(225,735),(190,660)],86); T2=f([(650,735),(710,720),(725,715),(865,625),(900,690),(915,815),(850,835),(835,860),(695,935),(665,860),(675,805)],110)
    LT=[f(V,h) for V,h in(([(735,160),(765,150),(915,455),(885,475)],14),([(900,505),(935,485),(1015,650),(985,670)],14),([(250,735),(300,700),(450,985),(385,1020)],18),([(465,905),(610,835),(625,885),(485,970)],14))]; BL=[f(V,9) for V in([(395,265),(435,250),(450,280),(410,295)],[(500,210),(540,195),(555,225),(515,240)],[(575,195),(615,175),(635,220),(590,235)])]
    M,T,S,rng=moi(T1,T2,*LT,seed=37); vl=M.vl; X=vl('kinhXanh','#6b8797',8); TR=vl('trang','#e8e5de'); BE=vl('beSuro','#cbbfae'); AM=vl('kinhAm','#c9a36a',8); w=3.4
    o_mat(M,'zK',w,3.35,X,BE,TR,lam=1,LAM=TR); o_mat(M,'zB',w,3.35,X,BE,TR,T['LAN'],sau=1.3); o_mat(M,'zX',w,3.5,AM,BE,TR,T['LAN'],sau=1); L=M.p('zT'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,3.35),(-a,0,3.35),TR); L.tu((-a,-.02,1.6),(a,-.02,1.6),(a,-.02,1.68),(-a,-.02,1.68),BE)
    for P,n in((T1,25),(T2,32)):
        thap(M,P,0,n,3.35,lambda i,k,nk,f,nn,a:'zT' if nk>=4 and (20<a<110 or 200<a<290) and k in(0,nk-1) else 'zB' if (k+i)%3 else 'zK',w,T['SAN'],TR); z=n*3.35; dinh(M,orient(P.buffer(-.5)),z,3.4,TR,3.4); [S.khoi(q,z,z+3,TR) for q in ds(P.buffer(-7))[:1]]
    for P,n in zip(LT,(4,4,5,4)): thap(M,P,0,n,3.5,lambda i,k,nk,f,nn,a:'zX',4,TR if n==4 else T['CO'],TR)
    for P in BL: S.khoi(orient(P),0,8,BE,TR)
    lo=f([(330,330),(720,150),(770,140),(1030,670),(990,705),(700,950),(480,1010),(380,1040),(130,590),(150,470)],0); D=U([T1,T2]+LT+BL); v=lo.difference(D.buffer(1)); S.phang(v,.06,T['DA']); q=v.buffer(-3); S.phang(q.difference(q.buffer(-7)),.12,T['CO']); hbo=f([(480,540),(500,530),(545,600),(520,720),(450,710),(465,640)],2); ho(M,hbo,.2,TR,T['NUOC']); rai_cay(M,q,110,rng,(3,7.5),tranh=U([D,hbo]).buffer(2),ten=('cay','cay2','dua','buiCay')); viahe(M,LineString(lo.buffer(4).exterior.coords),8,rng,D.buffer(2)); return M,dict(t1=T1,t2=T2,lt=LT,z=(25*3.35,32*3.35,14))
def river():
    f=lambda V,z:g('river2',V,z,1.7,(450,430)); SE=[f(V,43) for V in([(330,465),(480,405),(500,440),(590,625),(540,660),(520,690),(440,700),(350,540)],[(465,720),(530,690),(610,650),(725,870),(620,920),(620,950),(560,960),(515,870),(480,780)])]
    HT=[f(V,64) for V in([(665,350),(770,310),(800,330),(885,500),(930,595),(830,640),(835,675),(780,685),(745,600),(690,470),(645,415)],[(865,835),(1000,770),(1045,800),(1110,980),(1105,1010),(1010,1060),(820,1170),(800,1140),(850,1080),(835,1010),(930,960),(905,890)])]
    M,T,S,rng=moi(*SE,*HT,seed=38); vl=M.vl; XA=vl('xamRiver','#54585c'); DN=vl('datNung','#8f5038'); TR=vl('trang','#d9d8d4'); AM=vl('kinhAm','#c9a36a',8); GO=vl('go3','#b08a66',7); w=3.4
    o_mat(M,'rB',w,3.45,T['KINH'],XA,TR,T['LAN'],sau=1.4); o_mat(M,'rK',w,3.45,T['KINH'],XA,XA,lam=2,LAM=XA); L=M.p('rD'); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,3.45),(-a,0,3.45),DN); L.tu((-a,-.03,3.2),(a,-.03,3.2),(a,-.03,3.45),(-a,-.03,3.45),XA)
    for P,n in((SE[0],12),(SE[1],12),(HT[0],18),(HT[1],18)):
        thap(M,P,0,n,3.45,lambda i,k,nk,f,nn,a:'rD' if nk>=5 and k in(0,nk-1) or nk==1 else 'rB' if (k+i)%3 else 'rK',w,TR if n==12 else T['SAN'],XA); z=n*3.45; [S.khoi(q,z,z+3,XA) for q in ds(P.buffer(-6))[:1]]
        r=orient(P.minimum_rotated_rectangle); e=max(canh(r),key=lambda t:t[2]); c=r.centroid; wr=r.area/e[2]
        for sg in(-1,1):          # hai canh mai che lam kim loai o hai dau
            for t in(-1,1):
                X_=c.x+math.cos(e[3])*sg*e[2]*.33-math.sin(e[3])*t*wr*.17; Y_=c.y+math.sin(e[3])*sg*e[2]*.33+math.cos(e[3])*t*wr*.17
                if P.buffer(-3).contains(Point(X_,Y_)): S.hop(X_,Y_,z,e[2]*.13,wr*.2,3,XA,e[3]); S.hop(X_,Y_,z+3,e[2]*.19,wr*.29,.4,XA,e[3],day=True)
    hbo=f([(585,445),(640,425),(745,660),(705,685)],1); D=U(SE+HT); ch=D.convex_hull.buffer(3); v=ch.difference(D.buffer(.8)); S.phang(v,.06,T['DA']); q=v.buffer(-2.5).difference(hbo.buffer(4)); S.phang(q.difference(q.buffer(-6)),.12,T['CO']); ho(M,orient(hbo),.2,T['SANG'],T['NUOC'])
    for V,h in(([(705,710),(770,680),(825,770),(750,810)],5.5),([(480,370),(570,335),(595,385),(540,440)],6.5)): P=orient(f(V,h).difference(D.buffer(.5))); S.vach(P.buffer(-1),0,h-.5,AM); S.phang(P,h-.5,GO); S.vach(P,h-.5,h,XA); S.phang(P,h,GO)
    rai_cay(M,q,90,rng,(3.5,8),tranh=D.buffer(2),ten=('dua','cay','cay2','buiCay')); viahe(M,LineString(ch.buffer(5).exterior.coords),8,rng,D.buffer(2)); return M,dict(se=SE,ht=HT,z=(12*3.45,18*3.45))
# ---------------------------------------------------------------- Metronas, Lotte 2A, Sun 2C (minh hoa tru The Orbis)
MTN=(10.7853225,106.7409896)
def metronas():
    B={k:bao('metronas',MTN,k)[0] for k in('t1','t2','can','hon','bieu','bt')}; M,T,S,rng=moi(*[P for b in B.values() for P,_ in b],seed=39); vl=M.vl; X=vl('kinhXanh','#7fa3bd',8); TR=vl('trang','#dfe2e2'); DO=vl('dongOrbis','#a4673f'); XA=vl('xamOrbis','#7b7f82'); KM=vl('kinhMH','#90aebf',8); AM=vl('kinhAm','#c9a36a',8); w=3.6
    o_mat(M,'oK',w,3.5,X,XA,XA); o_mat(M,'oB',w,3.5,X,XA,TR,T['LAN'],sau=1.2); o_mat(M,'oX',w,4.8,AM,DO,DO,lam=1,LAM=DO); o_nhe(M,'mhK',5.4,3.7,KM,TR,TR)
    zo={}
    for k in('t1','t2'):
        for P,t in B[k]:
            if t['den']<=7: 
                if t['tu']>=3: dat_de(M,P,7,4.6,'oX',T,DO,rng,60,U([q for q,u in B[k] if u['tu']>=8]))
                continue
            z=32.2+(t['tu']-8)*3.5; n=t['den']-t['tu']+1; thap(M,P,z,n,3.5,lambda i,j,nk,f,nn,a:'oB' if (j+i)%3 and nk>1 else 'oK',w,T['SAN'],XA); zt=z+n*3.5; zo[k]=(P,zt); r=orient(P.minimum_rotated_rectangle); c=r.centroid
            e=list(canh(r))
            for j,f_ in enumerate((3,16,31)):      # khay vuon mau dong nho ra tai vai cao do
                if t['tu']+f_>=t['den']: continue
                A=e[j%4][0]; q=affinity.scale(r,.36,.5,origin=(A[0],A[1])).buffer(2.4,join_style=2); zz=z+f_*3.5; S.vach(q,zz-.4,zz+.5,DO); S.phang(q,zz-.4,DO); S.phang(q.difference(P),zz+.5,T['CO']); rai_cay(M,q.difference(P.buffer(.3)),12,rng,(1.5,3),zz+.4,ten=('buiCay','cay'))
            if t['den']>=53: q=r.buffer(3,join_style=2); S.vach(q,zt,zt+1.2,DO); S.phang(q,zt,DO); S.phang(q,zt+1.2,T['CO']); rai_cay(M,q.difference(r.buffer(-3)),30,rng,(2,4),zt+1.2,ten=('cay','buiCay')); q=orient(P.buffer(-4,join_style=2)); [S.khoi(t_,zt+1.2,zt+13,X,TR) for t_ in ds(q)]
    for k,H in(('can',3.7),('hon',3.7),('bieu',3.7)):
        for P,t in B[k]:
            n=t['den']; m=n//2 if k!='bieu' else n//3; thap(M,P,0,m,H,lambda i,j,nk,f,nn,a:'mhK',5.4,TR); Q=orient(P.buffer(-1.6,join_style=2)); thap(M,Q,m*H,n-m,H,lambda i,j,nk,f,nn,a:'mhK',5.4,T['MAI'],TR); S.vach(Q,n*H,n*H+7,KM); q=orient(P.buffer(9,join_style=2)); S.khoi(q,0,16,TR,T['CO']); rai_cay(M,q.difference(P.buffer(1)),16,rng,(2,4.5),16)
    for P,t in B['bt']: c=P.centroid; [S.khoi(orient(affinity.rotate(affinity.scale(P,1-j*.2,1-j*.2),j*14,origin='centroid')),j*5,j*5+4.6,TR) for j in range(3)]
    hu=U([P for b in B.values() for P,_ in b]); viahe(M,LineString(hu.convex_hull.buffer(16).exterior.coords),11,rng); rai_cay(M,hu.convex_hull.buffer(8),220,rng,(4,8),tranh=hu.buffer(11)); return M,dict(o=[zo['t1'],zo['t2']])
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
CUM=dict(meta=met_a,metb=met_b,sarene=sarene,savila=savila,salat=sala_tay,salad=sala_dong,suro=suro,river=river,metronas=metronas,lotte=lotte,sun=sun)
def khoi_():
    r=lambda v:round(v,2); out={}; tam={}
    def hop(P,O,z0,z1): q=orient(P.minimum_rotated_rectangle); c=q.centroid; e=max(canh(q),key=lambda t:t[2]); return [r(c.x-O[0]),r(c.y-O[1]),r(e[2]),r(q.area/e[2]),r(math.degrees(e[3])),z0,r(z1)]
    def muc(id_,ds_,mau,gop=None):
        """ds_: (ten, tang, [da giac], cao)"""
        c=U([p for t in ds_ for p in t[2]]).envelope.centroid; O=(c.x,c.y); out[id_]=dict(ll=nguoc(*O),toa=[dict(ten=t[0],nhan=t[0],tang=t[1],mau=mau,hop=[hop(p,O,0,t[3]) for p in t[2]]) for t in ds_])
    d={}
    for k,f in CUM.items(): M,d[k]=f(); tam[k]=([round(M.tam[0],1),round(540-M.tam[1],1)],round(max(math.hypot(q[0]-M.tam[0],q[1]-M.tam[1]) for t in M.th.values() for q in t)))
    X=[.60,.72,.80]; N=[.42,.36,.31]; TRG=[.85,.86,.85]; a,b=d['meta'],d['metb']
    muc('metropole-galleria',[(f'Galleria {i+1}',12,a['ga'][2*i:2*i+2],a['z'][0]) for i in range(3)],N); muc('metropole-crest',[('The Crest',24,[a['cr']],a['z'][1])],X); muc('metropole-mett',[('The Mett',22,[a['mt']],a['z'][2])],N); muc('metropole-hallmark',[('The Hallmark',30,[a['hm']],a['z'][3])],X)
    muc('metropole-opera',[(f'The Opera {i+1}',24,[p],b['z'][0]) for i,p in enumerate(b['op'])],X); muc('metropole-opusk',[('OpusK 1',36,[b['na']],b['z'][1]),('OpusK 2',28,[b['sa']],b['z'][2])],[.68,.60,.50])
    muc('suro-collection-saigon',[('T1',25,[d['suro']['t1']],d['suro']['z'][0]),('T2',32,[d['suro']['t2']],d['suro']['z'][1])]+[(f'Thấp tầng {i+1}',4 if i!=2 else 5,[p],14 if i!=2 else 17.5) for i,p in enumerate(d['suro']['lt'])],TRG)
    muc('the-river-thu-thiem',[(f'Seine {i+1}',12,[p],d['river']['z'][0]) for i,p in enumerate(d['river']['se'])]+[('Hudson',18,[d['river']['ht'][0]],d['river']['z'][1]),('Thames',18,[d['river']['ht'][1]],d['river']['z'][1])],[.45,.42,.41])
    muc('the-orbis',[(f'The Orbis {i+1}',n,[p],z) for i,(n,(p,z)) in enumerate(zip((53,60),d['metronas']['o']))],[.66,.74,.80])
    s,e=d['sarene'],d['salad']; muc('sala-dai-quang-minh',[('Thiso Mall',4,[e['ma']],24),('Tháp văn phòng',22,[e['vp']],88)]+[(f'Sarimi {i+1}',11,[p],39) for i,p in enumerate(e['si'])]+[(f'Sarica {i+1}',7,[p],24.5) for i,p in enumerate(e['sc'])]+[(f'Sarina {i+1}',8,[p],28.4) for i,p in enumerate(e['sn'])]+[(f'Sadora {i+1}',21,[p],71.4) for i,p in enumerate(s['sd'])],[.80,.73,.63])
    muc('sarene',[('Residence A',25,[s['sr'][0]],92),('Residence B',25,[s['sr'][1]],92),('Edition E2',25,[s['sr'][2]],92),('Edition E1',25,[s['sr'][3]],92)],X); muc('savila',[('Savila A',11,[d['savila']['sv'][0]],42.4),('Savila B',11,[d['savila']['sv'][1]],42.4)],[.79,.70,.58])
    muc('eco-smart-city',[(f'Lô {t[0]}',t[5],[p],19.2+(t[5]-4)*t[6] if t[7]=='L' else 9.6+(t[5]-2)*t[6]) for t,p in d['lotte']['l']],TRG); muc('sun-thu-thiem-2c',[(t[0],t[4],[p],18.4+(t[4]-4)*t[5]) for t,p in d['sun']['l']],[.74,.80,.82])
    print(json.dumps(dict(khoi=out,tam=tam,neoSarene=NSR,neoSavila=NSV),ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='khoi': khoi_()
    else: CUM[sys.argv[1]]()[0].xuat(sys.argv[2])
