"""Mat bang tung tang Orchard Hill, Heights, Grand. Cach dung: python3 sycamore.py thu_muc_ban_ve (h1.png, h2.png, heights-tang.jpg, L04..L24.pdf, grand-05.jpg, grand-06.jpg)"""
import sys; from chung import *
import fitz
SRC=sys.argv[1]; mo=lambda f:Image.open(os.path.join(SRC,f)).convert('RGB'); MH=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mo-hinh'); L=lambda m:'Căn hộ 1PN' if m[0]=='1' else 'Duplex' if 'DUP' in m else 'Penthouse' if m[:2]=='PH' else f'{m[0]}PN'
LOAI=lambda m:'DUP' if 'DUP' in m else 'PH' if m[:2]=='PH' else m[0]+'PN'
TEN={'1PN':'1 phòng ngủ','2PN':'2 phòng ngủ','3PN':'3 phòng ngủ','DUP':'Duplex','PH':'Penthouse'}
NG='Mã căn, diện tích và mặt bằng theo bản vẽ tầng của CapitaLand. Số căn, tầng có thể được điều chỉnh theo phê duyệt.'
def hill():
    # tang 7-12, 14-23 lay ban ve net cao h1, h2; cac tang con lai lay mat bang trong brochure CapitaLand (hi*.png, hii*.png), khop chan toa theo vien khoi
    J=json.load(open(MH+'/orchard-hill.json')); D=DuAn('orchard-hill',(-647.4,1893.2),52.9,12.5)
    h={'h1':lambda x,y:(-90.4+(x*.3-196)*.0797,21.6+(y*.3-857)*.0797),'h2':lambda x,y:(12.3+(x*.3-168)*.0704,-24.3+(y*.3-333)*.0704)}
    n={'h1':lambda X,Y:(((X+90.4)/.0797+196)/.3,((Y-21.6)/.0797+857)/.3),'h2':lambda X,Y:(((X-12.3)/.0704+168)/.3,((Y+24.3)/.0704+333)/.3)}
    A,B=mo('h1.png'),mo('h2.png'); V={k:[h[k](x+J[k]['x0'],y+J[k]['y0']) for x,y in J[k]['v']] for k in h}
    from shapely.geometry import Polygon
    vien=lambda v:list(Polygon(v).buffer(.45,join_style=2).exterior.coords); C={k:vien(V[k]) for k in h}
    T1='''01 798 850 2BR_C 82.14 93.19|02 615 850 2BR_B 83.22 93.35|03 455 850 2BR_D 86.03 95.80|04 262 840 3BR_D 101.90 114.80|05 312 635 2BR_B 83.22 94.34|06 280 400 2BR_B 83.22 93.35|07 252 228 2BR_A 83.10 94.46|08 445 245 3BR_A 100.56 112.72|09 480 450 2BR_D(M) 86.03 97.08|10 640 630 2BR_S1(M) 90.80 101.59|11 822 630 2BR_S1 90.71 101.25|12 983 630 2BR_S1(M) 90.71 101.25|13 1168 630 2BR_S1 90.80 101.59|14 1330 450 2BR_D 86.03 97.08|15 1365 245 3BR_A(M) 100.56 112.72|16 1555 265 3BR_E 110.96 125.82|17 1525 470 2BR_B 83.22 94.62|18 1485 655 1BR_D 55.64 63.88|19 1550 840 3BR_D(M) 101.90 114.80|20 1355 850 2BR_D(M) 86.03 95.80|21 1192 850 2BR_B(M) 83.22 93.35|22 1010 850 2BR_C(M) 82.14 93.19'''
    T2='''01 475 560 2BR_D 86.03 97.13|02 243 560 3BR_C(M) 112.50 125.55|03 243 325 3BR_C 112.50 125.55|04 478 325 2BR_S1 90.71 101.30|05 657 325 2BR_S2 90.50 101.30|06 866 325 2BR_S1 90.71 101.30|07 1043 325 2BR_S1(M) 90.71 101.30|08 1250 325 2BR_B 83.22 93.39|09 1455 335 3BR_F 112.56 124.22|10 1490 520 1BR_C 56.25 64.77|11 1450 700 1BR_B 60.23 68.08|12 1475 815 1BR_B(M) 60.23 66.91|13 1500 985 3BR_B 101.26 113.35|14 1310 1010 2BR_E 88.60 98.46|15 1265 850 2BR_D 86.03 95.73|16 1225 670 1BR_A 55.64 63.88|17 1025 550 2BR_B(M) 83.22 94.29|18 818 560 2BR_D(M) 86.03 97.66'''
    def doc(t,k):
        r={}
        for l in t.split('|'): so,x,y,m,d,s=l.split(); X,Y=h[k](250+float(x)*2.5,550+float(y)*2.5); r[so]=(X,Y,m,LOAI(m),float(s),float(d))
        return r
    c1,c2=doc(T1,'h1'),doc(T2,'h2'); P1=np.array(V['h1']); P=np.array(V['h1']+V['h2'])
    # he anh brochure: (ti le px/m, dx, dy); neo theo hai dau day can duoi (thap I) hoac day can tren (thap II)
    neo=lambda L,R,Y,X0,X1,Y0:(lambda s:(s,L-X0*s,Y-Y0*s))((R-L)/(X1-X0)); I_=(-90.422,-1.737,11.312); II=(12.416,88.803,-13.681)
    F={'hi4':neo(33,1402,614,*I_),'hi5':neo(49,1330,587,*I_),'hi13':(14.07233,1340.446,417.818),'hi24':neo(22,1311,590,*I_),'hii4':neo(53,1201,213,*II),'hii5':neo(33,1335,211,*II),'hii6':(17.12314,-169.598,442.2625),'hii13':neo(38,1358,205,*II),'hii24':(34.24627,-339.196,884.525)}
    ra=lambda f:(lambda X,Y:(X*F[f][0]+F[f][1],Y*F[f][0]+F[f][2])); m=lambda f,x,y:((x-F[f][1])/F[f][0],(y-F[f][2])/F[f][0])
    def anh(f,che=()):
        im=mo(f+'.png'); from PIL import ImageDraw
        for b in che: ImageDraw.Draw(im).rectangle(b,fill=(244,236,220))
        return im
    da=lambda f,ds:[m(f,x,y) for x,y in ds]
    V4={'HI':da('hi4',[(12,45),(30,28),(168,28),(172,42),(1160,42),(1160,28),(1427,28),(1427,610),(1412,610),(1412,807),(48,807),(12,770)]),'HII':da('hii4',[(24,21),(1212,21),(1250,58),(1250,763),(1212,801),(975,801),(975,775),(49,775),(49,383),(24,383)])}
    V5={'HI':da('hi5',[(47,76),(178,54),(1199,54),(1199,37),(1356,37),(1356,590),(1331,590),(1331,744),(1166,744),(1166,734),(211,734),(211,744),(48,744),(48,587),(118,566)]),'HII':da('hii5',[(33,54),(123,54),(123,27),(244,27),(244,60),(268,60),(268,27),(592,27),(592,60),(616,60),(616,27),(939,27),(964,38),(1022,38),(1122,28),(1243,28),(1243,54),(1335,54),(1335,238),(1355,238),(1355,355),(1290,380),(1358,655),(1358,808),(1035,845),(33,845)])}
    def sua(c,ds,duoi='',**k):              # doi so: moi = cu
        r={}
        for cap in ds.split(): a,b=cap.split('='); r[a]=c[b][:2]+(c[b][2].replace('(M)','')+duoi+('(M)' if '(M)' in c[b][2] else ''),)+c[b][3:]
        return r
    def moi(f,t): return {so:(*m(f,float(x),float(y)),M,LOAI(M),float(s),float(d),*([g.replace('_',' ')] if g!='-' else [])) for so,x,y,M,d,s,g in (l.split() for l in t.split('|'))}
    D2='-'
    a4=moi('hi4','''01 625 690 DUP_6 160.28 181.84 -|02 455 690 DUP_5 171.41 192.39 -|03 300 690 DUP_4 177.74 198.07 -|04 118 700 3BR_PES4 113.46 125.26 -|05 125 520 2BR_PES3 129.69 142.09 -|06 130 300 2BR_PES4 131.40 146.05 -|07 105 130 2BR_PES5 91.33 102.92 -|08 1318 700 3BR_PES5 114.07 125.81 -|09 1140 690 DUP_4(M) 177.74 198.07 -|10 975 690 DUP_5(M) 171.41 192.39 -|11 812 690 DUP_6(M) 160.28 181.84 -''')
    b4=moi('hii4','''01 145 130 3BR_PES1 122.08 135.26 -|02 332 130 DUP_1 165.90 186.32 -|03 475 130 DUP_2 153.62 172.16 -|04 638 130 DUP_1 165.90 186.32 -|05 780 130 DUP_2 153.62 172.16 -|06 945 130 DUP_3 169.07 190.14 -|07 1120 130 3BR_PES2 134.95 146.90 -|08 1145 290 1BR_PES1 69.90 80.76 -''')
    a5={**sua(c1,'02=05 03=06 04=07 01=04 11=19'),**moi('hi5','''05 465 480 2BR_PES6 110.10 121.76 -|06 622 480 2BR_PES7 98.99 108.92 -|07 760 480 2BR_PES7(M) 98.99 108.92 -|08 910 480 2BR_PES6(M) 110.10 121.76 -|09 1225 345 2BR_PES8 141.92 157.43 -|10 1230 515 1BR_PES3 95.67 104.95 -''')}
    b5={**sua(c2,'03=03 04=09 05=10'),**moi('hii5','''01 345 335 2BR_PES1 112.52 124.35 -|02 138 335 3BR_PES3 133.37 145.48 -|06 840 335 2BR_PES2 101.06 112.29 -|07 655 335 2BR_PES1(M) 112.52 124.83 -''')}
    b6=dict(c2); b6['16']=c2['16'][:2]+('1BR_PES2','1PN',72.52,63.81)
    a13=sua(c1,'01=03 02=04 03=05 04=06 05=07 06=08 07=09 08=10 09=11 10=12 11=13 12=14 13=15 14=16 15=17 16=18 17=19 18=20','1'); a13={k:(*v[:2],v[2].replace('S11','S1_1'),*v[3:]) for k,v in a13.items()}
    b13=sua(c2,'01=01 02=02 03=03 04=04 05=05 06=06 07=07 08=08 09=09 10=10 11=17 12=18','1'); b13={k:(*v[:2],v[2].replace('S11','S1_1').replace('S21','S2_1'),*v[3:]) for k,v in b13.items()}
    # 2BR_D, 2BR_B: brochure tang 13 ghi dien tich nhu tang dien hinh, rieng can 01, 18 thap I la 97,08 m2
    for k in('01','18'): v=a13[k]; a13[k]=(*v[:4],97.08,v[5])
    a24=sua(c1,' '.join(f'{i:02d}={i:02d}' for i in range(1,11))+' 11=13 12=14 13=15 14=16 15=17 16=18 17=19 18=20 19=21 20=22')
    t24=json.load(open(os.path.join(SRC,'hii24.json'))); PH={'01':(216.06,236.30),'02':(221.41,240.32),'03':(285.35,311.96),'04':(263.18,289.78),'05':(232.67,254.56),'06':(248.50,271.15),'07':(186.23,204.37)}
    b24={k:(*m('hii6',*t24[k]),'PH-'+k[1],'PH',s,n_) for k,(n_,s) in PH.items()}; x,y=m('hii6',1140,125); b24['04']=(x,y,*b24['04'][2:])
    kh=lambda *v:(lambda P:(*(P.min(0)-1.5),*(P.max(0)+1.5)))(np.array([p for d in v for x in d.values() for p in x])); VV={'HI':V['h1'],'HII':V['h2']}; K=kh(VV)
    dong=lambda k,r:Polygon(V[k]).buffer(r,join_style=2).buffer(-r,join_style=2)       # khep khe giua cac can
    vp=lambda k,g:list(Polygon(V[k]).union(g).buffer(.02,join_style=2).exterior.coords)
    W6=vp('h2',dong('h2',1.2).intersection(Polygon(da('hii6',[(925,440),(1145,440),(1145,545),(925,545)])))); W13=vp('h1',Polygon(da('hi13',[(386,578),(1000,578),(1000,738),(386,738)]))); X13=list(dong('h2',1.2).exterior.coords); X24=X13
    che5=[(430,232,655,354),(724,232,952,354),(1405,260,1455,565)]; che5b=[(236,478,352,597),(545,478,652,597),(730,478,842,597)]+[(x-1,441,x+1,480) for x in(268,575,759)]
    D.them('4','Tầng 4, căn sân vườn và duplex',[4],kh(V4),[(anh('hi4'),ra('hi4'),vien(V4['HI'])),(anh('hii4'),ra('hii4'),vien(V4['HII']))],V4,{'HI':a4,'HII':b4})
    D.them('5','Tầng 5, hồ bơi và tiện ích',[5],kh(V5),[(anh('hi5',che5),ra('hi5'),vien(V5['HI'])),(anh('hii5',che5b),ra('hii5'),vien(V5['HII']))],V5,{'HI':a5,'HII':b5})
    D.them('6','Tầng 6',[6],K,[(A,n['h1'],C['h1']),(anh('hii6'),ra('hii6'),vien(W6))],{'HI':V['h1'],'HII':W6},{'HI':c1,'HII':b6})
    D.them('7','Tầng 7–12 và 14–23',[*range(7,13),*range(14,24)],K,[(A,n['h1'],C['h1']),(B,n['h2'],C['h2'])],VV,{'HI':c1,'HII':c2})
    D.them('13','Tầng 13, vườn trên cao',[13],K,[(anh('hi13'),ra('hi13'),vien(W13)),(anh('hii13'),ra('hii13'),vien(X13))],{'HI':W13,'HII':X13},{'HI':a13,'HII':b13})
    D.them('24','Tầng 24, penthouse và sky lounge',[24],K,[(anh('hi24'),ra('hi24'),C['h1']),(anh('hii24'),ra('hii24'),vien(X24))],{'HI':V['h1'],'HII':X24},{'HI':a24,'HII':b24})
    Z=lambda f:17+3.3*(f-5)+(.9 if f>13 else 0)
    D.luu(toa=['HI','HII'],tenToa={'HI':'Orchard Hill I','HII':'Orchard Hill II'},loai=TEN,cao={4:13.7,**{f:round(Z(f),2) for f in range(5,25)}},maMau='{toa}.{tang2}.{so}',nguon=NG+' Căn duplex chiếm tầng 4 và 5, mã theo tầng 4; phần không có mã trên tầng 5 là tầng trên của duplex.'); soat(D,'/tmp/hill.png')
def heights():
    # ban ve vector tung tang cua CapitaLand (hh4.pdf ... hh24.pdf); (ti le px/m, dx, dy) khop theo vien khoi, tang 4 va 24 khop theo loi thang
    from PIL import ImageDraw; from shapely.geometry import Polygon
    K,X0,Y0=.05443,990,470; q=lambda x,y:((x-800-X0)*K,(y-680-Y0)*K); D=DuAn('orchard-heights',(-752.7,2041.3),52.9,15); g=lambda x:2*X0-x
    tr_=[(45,196),(45,47),(112,47),(112,22),(229,22),(229,195),(280,195),(255,170),(255,25),(507,25),(714,25),(714,195),(741,195),(741,25),(977,25),(977,195),(990,195)]
    tr_=[(45,196),(45,47),(112,47),(112,22),(229,22),(229,195),(352,195),(302,153),(302,25),(714,25),(714,156),(741,195),(741,25),(977,25),(977,195),(990,195)]
    du=[(990,402),(379,402),(379,300),(337,300),(337,528),(400,528),(400,739),(409,780),(409,910),(173,910),(173,820),(100,820),(100,767),(21,767),(21,196)]
    V=tr_[:-1]+[(g(x),y) for x,y in tr_[:-1][::-1]]+[(g(x),y) for x,y in du[::-1][:-1]]+du; V=[q(x+800,y+680) for x,y in V]
    Z,GOC=5,fitz.Rect(20,340,650,680); F={'7':(14.09206678,910.50548276,505.3771051),'5':(14.29162636,956.49755615,511.22401923),'6':(14.19788085,919.36771461,507.9190035),'8':(14.14650157,949.73950343,509.80911654),'10':(14.19920396,917.02674837,507.93755805),'12':(14.29876206,958.1573673,512.35183725)}
    def anh(f):
        p=fitz.open(os.path.join(SRC,f'hh{f}.pdf'))[0]
        for w in p.get_text('words'): p.add_redact_annot(fitz.Rect(w[:4]),fill=False)
        p.apply_redactions(images=0,graphics=0,text=0); px=p.get_pixmap(matrix=fitz.Matrix(Z,Z),clip=GOC); return Image.frombytes('RGB',(px.width,px.height),px.samples)
    IM={f:anh(f) for f in('4','5','6','7','8','24')}
    # loi thang tang 4, 24 so voi tang 7: tuong xam day
    from scipy import ndimage as nd; from scipy.optimize import minimize
    def tuong(f): a=np.array(IM[f]).astype(int); return nd.binary_opening((np.abs(a-a.mean(2,keepdims=True)).max(2)<14)&(a.mean(2)<200)&(a.mean(2)>120),iterations=1)
    k=Z/3; W7=tuong('7'); ys,xs=np.where(W7); mx,my=(xs/k-F['7'][1])/F['7'][0],(ys/k-F['7'][2])/F['7'][0]; ok=(np.abs(mx)>30)&(np.abs(mx)<44)&(my>-12)&(my<5); mx,my=mx[ok][::7],my[ok][::7]
    for f,p0 in(('4',(13.56,911,501)),('24',(14.28,985,505))):
        dt=np.minimum(nd.distance_transform_edt(~tuong(f)),25)
        def c(p): X,Y=((mx*p[0]+p[1])*k).astype(int).clip(0,dt.shape[1]-1),((my*p[0]+p[2])*k).astype(int).clip(0,dt.shape[0]-1); return dt[Y,X].mean()
        best=min(((c((s,x,y)),s,x,y) for s in np.linspace(p0[0]*.98,p0[0]*1.02,9) for x in range(p0[1]-40,p0[1]+41,4) for y in range(p0[2]-40,p0[2]+41,4)))
        r=minimize(c,best[1:],method='Nelder-Mead',options={'initial_simplex':[np.array(best[1:])+d for d in([0,0,0],[.05,0,0],[0,2,0],[0,0,2])],'maxiter':300}); F[f]=tuple(r.x); print('khop',f,r.x,'lech px',r.fun)
    n=lambda f:(lambda X,Y:((X*F[f][0]+F[f][1])*k,(Y*F[f][0]+F[f][2])*k)); m=lambda f,x,y:((x*3/2-F[f][1])/F[f][0],(y*3/2-F[f][2])/F[f][0])   # x,y: px anh soat 2 px/pt
    for f in('4',):     # bo vong tron so can nam trong san vuon
        d=ImageDraw.Draw(IM[f]); w=IM[f].getpixel((3,3))
        for x,y in((371,1632),(482,1632),(575,1632),(666,1632)): x,y=x*1.584/3*Z,(y-1287)*1.584/3*Z; d.ellipse((x-26,y-26,x+26,y+26),fill=w)
    R={'2BR_1':(75.3,84.0),'2BR_2':(74.6,83.7),'2BR_3':(76.1,85.0),'3BR_1':(97.9,107.8),'3BR_2':(97.8,108.7),'3BR_3':(94.7,105.7),'3BR_4':(107.2,117.9),'DUP1':(130.0,150.6),'DUP2':(129.5,149.8),'DUP3':(160.6,181.2),'2BR_PES1':(82.2,90.5),'2BR_PES1(M)':(82.2,91.4),'2BR_PES2':(78.9,88.4),'2BR_PES3':(82.9,92.4),'2BR_PES4':(101.0,111.0),'3BR_PES1':(108.1,118.5),'3BR_PES2':(109.5,120.7),'PH1':(266.1,290.3),'PH2':(251.6,275.9),'PH3':(311.4,341.3)}
    # tam can (m) thap A, thap B doi xung
    T={a:q(350+x*2900/1900,350+y*2900/1900) for a,x,y in(('a',500,640),('b',485,770),('c',365,660),('d',365,545),('e',365,400),('f',385,295),('g',550,285),('h',685,285),('i',855,285),('j',893,420),('k',755,425),('l',605,425))}
    gu=lambda p:(-p[0],p[1]); doi=lambda M:M[:-3] if M.endswith('(M)') else M+'(M)'
    MA=dict(a='2BR_1(M)',b='3BR_3',c='2BR_1(M)',d='2BR_1',e='2BR_2(M)',f='DUP1',g='2BR_3(M)',h='3BR_1',i='3BR_2',j='DUP2',k='2BR_3(M)',l='2BR_1')
    def can(t,ds,th):
        r={}
        for i,o in enumerate(ds.split()):
            a,_,M=o.partition(':'); M=M or MA[a]; M=M if t=='A' or _ else doi(M); P=T[a] if t=='A' else gu(T[a]); d,s=R.get(M) or R[M.replace('(M)','')]; r[f'{i+1:02d}']=(*P,M,LOAI(M),s,d)
        return r
    le={'A':can('A','a b c d e g h i k l',0),'B':can('B','l k i h g e d c b a',0)}
    ch=lambda A,B:{'A':can('A',f'a {A} c d e f g h i j k l',0),'B':can('B',f'l k j i h g f e d c {B} a',0)}
    t4={'A':can('A','e:2BR_PES2(M) f:DUP1 g:2BR_PES3(M) h:3BR_PES1 i:3BR_PES2 j:DUP3 k:2BR_PES4(M)',0),'B':can('B','k:2BR_PES4 j:DUP3(M) i:3BR_PES2(M) h:3BR_PES1(M) g:2BR_PES3 f:DUP1(M) e:2BR_PES2 d:2BR_PES1(M) c:2BR_PES1',0)}
    P=lambda M,p:(*p,M,'PH',R[M.replace('(M)','')][1],R[M.replace('(M)','')][0]); xm=T['h'][0]*.75+T['i'][0]*.25
    t24={'A':{'01':P('PH1',(T['b'][0]-.5,T['a'][1]+3)),'02':P('PH2',(T['e'][0],T['e'][1])),'03':P('PH3',(xm,T['h'][1]))},'B':{'01':P('PH3(M)',(-xm,T['h'][1]))}}
    C=lambda v:list(Polygon(v).buffer(.45,join_style=2).exterior.coords); kh=lambda v:(lambda P:(*(P.min(0)-1.5),*(P.max(0)+1.5)))(np.array(v)); vien={'A':V}
    # tang 4: vien khoi de; tang 24: vien can + san thuong
    v4=[m('4',x*1.584*2/3,(y-1287)*1.584*2/3) for x,y in((115,1405),(135,1383),(1015,1383),(1035,1405),(1035,1800),(1022,1815),(135,1815),(115,1800))]
    v24=[m('24',x*1.584*2/3,(y-1931)*1.584*2/3) for x,y in((146,2104),(158,2104),(158,2030),(191,2030),(191,2018),(249,2018),(249,2103),(283,2103),(283,2018),(962,2018),(962,2103),(996,2103),(996,2016),(1053,2016),(1053,2027),(1089,2027),(1089,2104),(1101,2104),(1101,2384),(1023,2384),(1023,2458),(908,2458),(908,2280),(943,2280),(943,2268),(943,2208),(720,2208),(393,2208),(301,2208),(301,2280),(332,2280),(332,2380),(337,2380),(337,2456),(220,2456),(220,2384),(146,2384))]
    D.them('4','Tầng 4, căn sân vườn và tiện ích',[4],kh(v4),[(IM['4'],n('4'),C(v4))],{'A':v4},t4)
    KV=kh(V); X=C(V); U=list(Polygon(V).union(Polygon([q(x+800,y+680) for x,y in((110,760),(180,760),(180,912),(105,912))])).buffer(.45,join_style=2).exterior.coords); U2=[(-x,y) for x,y in U]
    D.them('5','Tầng 5',[5],KV,[(IM['5'],n('5'),X)],vien,le)
    D.them('6','Tầng 6, 10, 14, 18, 22',[6,10,14,18,22],KV,[(IM['6'],n('6'),U)],vien,ch('b:3BR_4','b'))
    D.them('7','Tầng 7, 9, 11, 13, 15, 17, 19, 21, 23',[*range(7,24,2)],KV,[(IM['7'],n('7'),X)],vien,le)
    D.them('8','Tầng 8, 12, 16, 20',[8,12,16,20],KV,[(IM['8'],n('8'),U2)],vien,ch('b','b:3BR_4(M)'))
    D.them('24','Tầng 24, penthouse và sân thượng',[24],kh(v24+V),[(IM['24'],n('24'),C(v24))],{'A':v24},t24)
    D.luu(toa=['A','B'],tenToa={'A':'Block A','B':'Block B'},loai=TEN,cao={4:15.2,**{f:round(18.7+3.3*(f-5),2) for f in range(5,25)}},maMau='{toa}.{tang2}.{so}',nguon=NG+' Căn duplex mang mã tầng dưới; phần không có mã là tầng trên của duplex.'); soat(D,'/tmp/heights.png')
def grand():
    J=json.load(open(MH+'/orchard-grand.json')); D=DuAn('orchard-grand',(-562.4,1817.6),52.9,14); pdf=lambda f:(lambda p:Image.frombytes('RGB',(p.width,p.height),p.samples))(fitz.open(os.path.join(SRC,f))[0].get_pixmap(dpi=300))
    m_=lambda ptx,pty:((ptx*110/72-99)*.10391,(pty*110/72-1014)*.10391); r_=lambda X,Y:((X/.10391+99)*72/110,(Y/.10391+1014)*72/110)
    nP=lambda dx=0,dy=0:(lambda X,Y:(lambda p:((p[0]+dx)*300/72,(p[1]+dy)*300/72))(r_(X,Y)))
    # khung hinh hoc tung can (px 100 dpi, goc cat 20,230 pt; lay tang 24, 13 lam goc)
    v=lambda x,y:m_(20+x*.72,230+y*.72); G={'b1':(170,200),'b2':(258,200),'b3':(168,300),'b4':(168,385),'b5':(262,300),'b6':(170,505),'b7':(257,510),'b8':(355,510),'b9':(440,510),'b10':(525,510),'b11':(615,510),'b12':(325,420),'b13':(395,420),'b14':(510,420),'b15':(590,425),'a1':(720,175),'a2':(812,175),'a3':(900,175),'a4':(982,175),'a5':(1068,175),'a6':(1150,195),'a7':(1200,275),'a8':(1212,355),'a9':(1240,470),'a10':(1155,495),'a11':(1130,395),'a12':(730,265),'a13':(823,265),'a14':(937,265),'a15':(1020,265)}
    M={'3BR_A':(111.3,123.1),'3BR_A(M)':(111.3,123.1),'2BR_A1a':(73.6,82.4),'2BR_A1a(M)':(73.6,82.4),'2BR_B2':(73.5,82.8),'3BR_B':(108.0,120.2),'2BR_A1':(73.4,82.4),'2BR_B1':(73.8,82.8),'2BR_B1(M)':(73.8,82.8),'2BR_DUP':(95.9,110.1),'2BR_DUP(M)':(95.9,110.1),'3BR_C':(108.6,119.7),'2BR_C':(75.5,84.6),'3BR_D':(113.2,125.8),'2BR_A2':(75.1,84.4)}
    mau=dict(b1='3BR_A',b2='3BR_A(M)',b3='2BR_A1a(M)',b4='2BR_A1a',b5='2BR_B2',b6='3BR_B',b7='2BR_A1',b8='2BR_A1a(M)',b9='2BR_B1',b10='2BR_DUP(M)',b11='3BR_C',b12='2BR_DUP(M)',b13='2BR_DUP',b14='2BR_A1',b15='2BR_C',a1='3BR_C',a2='2BR_DUP(M)',a3='2BR_B1',a4='2BR_B1(M)',a5='2BR_DUP',a6='3BR_D',a7='2BR_A1a',a8='2BR_A1a(M)',a9='3BR_A',a10='3BR_A(M)',a11='2BR_B1',a12='2BR_C',a13='2BR_A1',a14='2BR_DUP',a15='2BR_A2')
    def c(s): return {f'{i+1:02d}':(*v(*G[k]),mau[k],LOAI(mau[k]),M[mau[k]][1],M[mau[k]][0]) for i,k in enumerate(s.split())}
    leB='b12 b13 b14 b15 b11 b10 b9 b8 b7 b6 b4 b3 b1 b2 b5'; leA='a15 a14 a13 a12 a1 a2 a3 a4 a5 a6 a7 a8 a9 a10 a11'; chB='b14 b15 b11 b9 b8 b7 b6 b4 b3 b1 b2 b5'; chA='a15 a13 a12 a1 a3 a4 a6 a7 a8 a9 a10 a11'
    PH=[('01',823,265,'PH_06',275.9,307.1),('02',755,175,'PH_01',310.6,338.6),('03',940,175,'PH_02',286.4,315.4),('04',1110,185,'PH_03',318.1,348.2),('05',1205,310,'PH_04',277.9,306.2),('06',1200,485,'PH_05',494.5,552.2)]
    ph=lambda ghi=None:{s:(*v(x,y),m,'PH',g,n,*([ghi] if ghi else [])) for s,x,y,m,n,g in PH}
    def tay(ds): return {s:(*v(x+dX,y+dY),m,LOAI(m),g,n) for s,x,y,m,n,g in ds}
    Vi=lambda k,p:{f'{p}{i}':o['v'] for i,o in enumerate(J[k])}; P=np.array([p for k in('05','24') for o in J[k] for p in o['v']]); K=(*(P.min(0)-1.5),*(P.max(0)+1.5))
    def mau_(f,x0,x1,y0,y1):     # anh mau: khop theo mep trai, phai (toa A dau duoi), tren, duoi (px hien thi 2211)
        im=mo(f); t=im.width/2211; L_,R_=v(127.5,0)[0],v(1294,0)[0]; Tt,Bb=v(0,136)[1],v(0,553)[1]; k=(x1-x0)/(R_-L_); k2=(y1-y0)/(Bb-Tt); print('ti le mau',k,k2); return im,lambda X,Y:((x0+(X-L_)*k)*t,(y0+(Y-Tt)*k)*t)
    a5,f5=mau_('grand-05.jpg',351.5,1857,562,1099); a6,f6=mau_('grand-06.jpg',323.5,1854.5,551,1098)
    dX,dY=0,0
    # tang 4: ban ve lech so voi cac tang tren, khop theo loi thang
    dx4,dy4=11,-45
    c4B=[('01',450+0,470,'2BR_B1a',73.8,82.8),('02',367,470,'2BR_A1c(M)',73.6,82.4),('03',270+0,470,'2BR_A1b',73.4,82.4),('04',182,455,'3BR_B_PES',119.2,133.5),('05',180,345,'2BR_A1a_PES',85.5,95.7),('06',180,255,'2BR_A1a(M)_PES',85.5,95.7),('07',185,140,'3BR_A_PES',122.5,136.6),('08',272,140,'3BR_A(M)_PES2',133.2,147.5)]
    c4A=[('01',1155,140,'3BR_D_PES',124.2,138.5),('02',1212,230,'2BR_A1_PES',81.4,91.8),('03',1228,310,'2BR_A1_PES(M)',81.4,91.8),('04',1250,430,'3BR_A1',111.3,123.1),('05',1165,455,'3BR_A(M)_PES1',129.0,142.8),('06',1135,340,'2BR_B1a_PES',93.4,104.3)]
    dX,dY=-dx4,-dy4
    p=lambda x,y:v(x-dx4,y-dy4); V4={'P':[p(*q) for q in((127,93),(135,90),(1205,85),(1240,105),(1308,468),(1140,512),(1090,490),(690,512),(130,510))]}
    Q=np.array(V4['P']); K4=(*(Q.min(0)-1),*(Q.max(0)+1))
    D.them('4','Tầng 4, sân vườn và tiện ích',[4],K4,[(pdf('L04.pdf'),nP(dx4*.72,dy4*.72),None)],V4,{'A':tay(c4A),'B':tay(c4B)})
    D.them('5','Tầng 5, 7, 9, 11, 15, 17, 19, 21',[5,7,9,11,15,17,19,21],K,[(a5,f5,None)],Vi('05','V'),{'A':c(leA),'B':c(leB)})
    D.them('6','Tầng 6, 8, 10, 12, 16, 18, 20, 22',[6,8,10,12,16,18,20,22],K,[(a6,f6,None)],Vi('05','V'),{'A':c(chA),'B':c(chB)})
    D.them('13','Tầng 13, vườn treo',[13],K,[(pdf('L13.pdf'),nP(),None)],Vi('05','V'),{'A':c('a15 a14 a13 a12 a1 a2 a3 a4 a5 a6 a7'),'B':c('b12 b13 b14 b15 b11 b10 b9 b8 b7 b6 b4')})
    D.them('14','Tầng 14',[14],K,[(pdf('L14.pdf'),nP(),None)],Vi('05','V'),{'A':c('a15 a13 a12 a1 a3 a4 a6 a7'),'B':c('b14 b15 b11 b9 b8 b7 b6 b4')})
    D.them('23','Tầng 23, tầng dưới penthouse',[23],K,[(pdf('L23.pdf'),nP(),None)],Vi('05','V'),{'A':ph(),'B':c(leB)})
    D.them('24','Tầng 24, tầng trên penthouse',[24],K,[(pdf('L24.pdf'),nP(),None)],Vi('24','V'),{'A':ph('Tầng trên của căn penthouse tầng 23'),'B':c(chB)})
    D.luu(toa=['A','B'],tenToa={'A':'Aura (Block A)','B':'Bliss (Block B)'},loai=TEN,cao={f:round(17.5 if f<=4 else 21.5+3.3*(f-5),2) for f in range(4,25)},maMau='{toa}.{tang2}.{so}',nguon=NG+' Phần không có mã trên tầng chẵn là tầng trên của căn duplex tầng dưới.'); soat(D,'/tmp/grand.png')
if __name__=="__main__":
    for f in (sys.argv[2:] or ["hill","heights","grand"]): globals()[f]()

