"""The Metropole Thu Thiem: Galleria, Crest, Mett, Hallmark (cum meta); The Opera, OpusK (cum metb). Dung lai 01/01/2027.
Chan nha: mai tren anh ve tinh Esri (GA, CR, MT, HM cua thu_thiem.py, lech duoi 1 m), The Opera theo mat bang tang 6-22.
Mat dung: anh chup cong trinh (Galleria, Crest, Mett, Hallmark), phoi canh chu dau tu (The Opera, OpusK).
Chieu cao Crest, Mett, Hallmark giai tu anh chup co ba thap (khoang 93, 95, 120 m); OpusK uoc theo ty le phoi canh."""
from thu_thiem import *
ZCR,ZMT,ZHM=93,95,120; ZDE=16.5
CR_=[(1018,377),(1045,395),(1190,510),(1175,535),(1160,560),(1130,598),(1108,575),(1055,515),(973,462),(959,436),(988,405)]
MT_=[(923,577),(1062,651),(1015,753),(868,671)]; HM_=[(765,731),(960,846),(897,934),(715,832)]
def tam_(L,w,z0,z1,mat,y=0,ao=.95,x0=None,x1=None): a=w/2; x0=-a if x0 is None else x0; x1=a if x1 is None else x1; L.tu((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),mat,ao)
kr=lambda p,q:p[0]*q[1]-p[1]*q[0]
def mot(M,ten):
    """mo-dun mat dung: hop mong chi dung mat nhin thay, bot mat khuat cho dien thoai"""
    L=M.p(ten); goc_=type(L).hop
    def hop(x,y,z,w,h,t,mat,rot=0,ao=1,day=False,aoDuoi=None):
        x0,x1,y0,y1=x-w/2,x+w/2,y-h/2,y+h/2; z1=z+t
        if w<=.17 and h<=.35: L.tu((x0,y0,z),(x1,y0,z),(x1,y0,z1),(x0,y0,z1),mat,ao)
        elif w<=1.2 and t>1.5: L.tu((x0,y0,z),(x1,y0,z),(x1,y0,z1),(x0,y0,z1),mat,ao); L.tu((x1,y0,z),(x1,y1,z),(x1,y1,z1),(x1,y0,z1),mat,ao*.9); L.tu((x0,y1,z),(x0,y0,z),(x0,y0,z1),(x0,y1,z1),mat,ao*.9)
        elif w>=3.2 and h<=.9:
            L.tu((x0,y0,z),(x1,y0,z),(x1,y0,z1),(x0,y0,z1),mat,ao)
            if h>.12: L.tu((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),mat,ao)
            if day or h>.3: L.tu((x0,y1,z),(x1,y1,z),(x1,y0,z),(x0,y0,z),mat,ao*.6)
        else: goc_(L,x,y,z,w,h,t,mat,rot,ao,day,aoDuoi)
    L.hop=hop; return L
def trong(P,d): q=P.buffer(-d,join_style=2); return orient(max(getattr(q,'geoms',[q]),key=lambda t:t.area))
def ngoai(P,d): return orient(P.buffer(d,join_style=2))
def mai_ky(S,M,P,z,rng,mat,mat2,n=9,cao=(1,2.4)):
    """may moc, buong thang tren mai"""
    r=P.minimum_rotated_rectangle; e=max(canh(r),key=lambda t:t[2]); x0,y0,x1,y1=P.bounds; k=d=0; q=P.buffer(-2)
    while d<n and k<400:
        k+=1; x,y=rng.uniform(x0,x1),rng.uniform(y0,y1)
        if q.contains(Point(x,y)): S.hop(x,y,z,rng.uniform(1.5,4),rng.uniform(1.2,3),rng.uniform(*cao),mat if d%3 else mat2,e[3]); d+=1
def khung_dinh(S,P,z0,z1,mat,day=.5):
    """khung tran quanh dinh: cot goc + dam vien"""
    for A,B,d,a in canh(P): S.hop(*A,z0,day,day,z1-z0,mat,a); S.hop((A[0]+B[0])/2,(A[1]+B[1])/2,z1-.5,d+day,day,.5,mat,a,day=True)
def de_kinh(M,P,ds_tang,ten,w=4.2):
    """khoi de: ds_tang la danh sach (cao do, mo-dun)"""
    for A,B,d,a in canh(P,1.2):
        n=max(1,round(d/w))
        for k in range(n):
            t=(k+.5)/n
            for z,mo in ds_tang: M.dat(mo,A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,z,a,(d/n/w,1,1))
def met_a():
    G=[g('metropole',V,HGA) for V in GA]
    de=[g('metropole',V,14) for V in([(648,222),(688,172),(760,87),(928,225),(883,317),(858,325),(741,235),(725,216),(690,245)],[(606,322),(660,352),(765,425),(765,478),(700,497),(560,410)],[(440,512),(500,535),(667,632),(622,713),(470,640),(398,598)])]
    tp=[g('metropole',V,16) for V in([(768,283),(862,347),(825,420),(712,362)],[(645,467),(765,478),(697,593),(602,527)])]
    cr=g('metropole',CR_,ZCR); mt=g('metropole',MT_,ZMT); hm=g('metropole',HM_,ZHM)
    cd=g('metropole',[(1012,315),(1060,335),(1207,480),(1203,522),(1130,602),(1090,565),(1050,520),(950,442),(985,395)],9); cp=g('metropole',[(905,440),(945,455),(915,500),(878,475)],8)
    md=g('metropole',[(918,556),(1100,628),(1030,765),(856,680)],9); hd=g('metropole',[(768,725),(992,800),(900,936),(712,834)],12)
    M,T,S,rng=moi(*G,cr,mt,hm,seed=31); vl=M.vl; LA=T['LAN']
    # --- vat lieu doc tren anh chup
    NA=vl('nauGalleria','#58423a'); TR=vl('trangKem','#e9e4da'); KG=vl('kinhGal','#3f5f66',8); KD=vl('kinhToi','#22363d',8); XK=vl('maiXanh','#5b8f78')
    KC=vl('kinhCrest','#5c7f8f',8); XC=vl('xamCrest','#4a4f54'); DO=vl('dongCrest','#6d5342'); SAT=vl('satDe','#3a4044'); TRG=vl('trangTuong','#dfe0dd')
    KM=vl('kinhMett','#2f5468',8); KM2=vl('kinhMett2','#223c4a',8); KH=vl('kinhHall','#1f4a5c',8); KH2=vl('kinhHall2','#3f7186',8); NEP=vl('nepToi','#2b3236'); AM=vl('kinhAm','#c9a36a',8)
    # --- Galleria: canh truoc la dai kinh va dai nau chay vong goc, canh sau co song trang cao suot va ban cong lom
    w=3.5; H=3.6; a=w/2
    L=mot(M,'gT'); tam_(L,w,0,H,KG); L.hop(0,-.16,-.12,w+.02,.42,.95,NA,day=True); [L.hop(x,-.04,.8,.07,.12,H-.8,NEP) for x in(-a,-a/3,a/3)]
    L=mot(M,'gD'); tam_(L,w,0,H,KG); L.hop(0,-.04,0,w,.3,.25,TR); L.tu((-a,-.25,.25),(a,-.25,.25),(a,-.25,1.2),(-a,-.25,1.2),LA); [L.hop(x,-.04,0,.07,.12,H,NEP) for x in(-a,0)]
    L=mot(M,'gS'); tam_(L,w,0,H,KG,1.1,.65); L.hop(0,.5,-.14,w,1.3,.28,TR,day=True); L.hop(-a,.25,0,.5,1.7,H,TR); L.tu((-a+.25,-.05,.14),(a*.45,-.05,.14),(a*.45,-.05,1.15),(-a+.25,-.05,1.15),LA); L.hop(a*.72,.35,.14,a*.55,1.1,H-.28,KD)
    L=mot(M,'gV'); tam_(L,w,0,H,KG,.05,.9); L.hop(-a,.1,0,.5,1.2,H,TR); L.hop(0,-.02,H-.3,w,.2,.3,XC); L.hop(.3,-.03,0,.08,.1,H,NEP)
    L=mot(M,'gW'); tam_(L,w,0,H,TR); L.hop(.6,-.02,.8,.7,.1,1.9,KD)
    w2=4.2; b=w2/2
    L=mot(M,'gP'); tam_(L,w2,0,3.55,KD); L.hop(0,-.12,3.25,w2,.3,.3,NA); [L.hop(x,-.1,0,.09,.22,3.55,NA) for x in(-b,-b/2,0,b/2)]; L.tu((-b,-.2,.1),(0,-.2,.1),(0,-.2,1.1),(-b,-.2,1.1),LA)
    L=mot(M,'gG'); tam_(L,w2,0,3.5,AM,1.4,.6); L.hop(-b,.35,0,.5,.5,3.5,SAT)
    LOT=U(G+tp)
    for q in de:
        for r in ds(q):
            de_kinh(M,r,[(0,'gG'),(3.5,'gP'),(7.05,'gP'),(10.6,'gP')],'g',w2); S.khoi(ngoai(r,-1.6),0,3.5,SAT); S.phang(r,3.5,SAT,.5); S.vach(ngoai(r,.3),3.2,4.0,NA); S.phang(ngoai(r,.3),4.0,NA); S.vach(ngoai(r,.45),13.3,15.0,NA); S.vach(trong(r,.1),14.1,15.0,NA,.8); S.phang(ngoai(r,.45).difference(trong(r,.1)),15.0,NA); S.phang(r,14.15,T['DA'])
            v=r.buffer(-.9).difference(LOT.buffer(1.2)); vv=v.difference(v.buffer(-2.2)); S.phang(vv,14.3,T['CO']); rai_cay(M,vv,34,rng,(1.2,3.6),14.2,ten=('buiCay','cay','dua','buiCay'))
    for i,P in enumerate(G):
        truoc=i%2==0; z0=14.2; n=8; Hg=(HGA-z0)/n
        chon=(lambda i_,k,nk,f,nn,gd:'gD' if f==nn-1 else 'gT') if truoc else (lambda i_,k,nk,f,nn,gd:('gS' if k%2==0 else 'gV') if nk>=4 else 'gT' if k%2 else 'gW')
        thap(M,P,z0,n,Hg,chon,w,XK,None); S.vach(trong(P,1.5),z0,HGA-.1,KD)
        cap=ngoai(P,.75 if truoc else .5); S.phang(cap,HGA-.55,TR,.6); S.vach(cap,HGA-.55,HGA+.55,TR); S.phang(cap.difference(trong(P,.7)),HGA+.55,TR); S.vach(trong(P,.7),HGA,HGA+.55,TR,.8); S.phang(trong(P,.7),HGA+.05,XK if truoc else T['MAI'])
        if truoc: [S.hop(A[0],A[1],z0,.6,.6,HGA-z0,TR,an) for A,_,_,an in canh(P)]
        else:
            mai_ky(S,M,trong(P,2),HGA,rng,TR,T['XAM'],14); c=P.centroid; e=max(canh(P.minimum_rotated_rectangle),key=lambda t:t[2]); S.hop(c.x+math.cos(e[3])*e[2]*.25,c.y+math.sin(e[3])*e[2]*.25,HGA,5.5,4.5,3.4,vl('hongMai','#c9a794'),e[3])
        # loi noi giua canh truoc va canh sau
    for A,B in((0,1),(2,3),(4,5)):
        c=LineString([G[A].centroid,G[B].centroid]).buffer(2.6,cap_style=2).difference(U([G[A],G[B]])); [S.khoi(q,14.2,HGA-3.6,KD,T['MAI']) for q in ds(c)]
    for P in tp:       # hai khoi dup lex phia dong nam
        for r in ds(P): thap(M,r,0,4,4,lambda i_,k,nk,f,nn,gd:'gT' if k%3 else 'gV',w,None); S.phang(r,16,T['DA']); S.vach(ngoai(r,.2),15.5,17.1,TR); v=r.buffer(-1); S.phang(v.difference(v.buffer(-2)),16.1,T['CO']); rai_cay(M,v.difference(v.buffer(-2)),14,rng,(1.2,2.8),16,ten=('buiCay','cay')); mai_ky(S,M,trong(r,3),16,rng,TR,T['XAM'],6)
    hbo=g('metropole',[(633,232),(655,250),(632,286),(529,436),(503,405)],8); hb2=orient(hbo.buffer(4,join_style=2).difference(U(de).buffer(.6))); hb2=max(ds(hb2),key=lambda t:t.area); S.khoi(trong(hb2,2),0,3.5,KD); thap(M,trong(hb2,.8),0,2,3.5,lambda i_,k,nk,f,nn,gd:'gP' if f else 'gG',w2,None); S.khoi(hb2,7.0,8.3,TR,T['DA']); S.phang(hb2,7.0,TR,.5); S.phang(hbo.buffer(.5),8.5,TR); S.vach(hbo.buffer(.5),8.3,8.5,TR); S.phang(hbo,8.55,T['NUOC']); rai_cay(M,hb2.difference(hbo.buffer(1)),22,rng,(1.5,5),8.3,ten=('dua','buiCay'))
    sv=U(de+tp).buffer(14).buffer(-14).difference(U(de+tp+[hb2]).buffer(.5)); S.phang(sv,.08,T['DA']); q=sv.buffer(-2.5); S.phang(q.difference(q.buffer(-3)),.16,T['CO']); rai_cay(M,q,40,rng,(2.5,7),.1,ten=('cay','buiCay','cay2','dua'))
    # --- khoi de ba thap phia dong: bon tang, khung kim loai toi, nan doc va kinh
    L=mot(M,'dK'); tam_(L,w2,0,4.1,KD); L.hop(0,-.15,3.75,w2,.4,.4,SAT); L.hop(-b,-.12,0,.22,.34,4.1,SAT); L.hop(0,-.06,0,.07,.14,3.8,SAT)
    L=mot(M,'dN'); tam_(L,w2,0,4.1,SAT,0,.8); L.hop(0,-.15,3.75,w2,.4,.4,SAT); [L.hop(-b+(k+.5)*w2/9,-.14,0,.1,.26,3.75,vl('nanDe','#6d6f6c')) for k in range(9)]
    L=mot(M,'dG'); tam_(L,w2,0,4.1,AM,1.2,.6); L.hop(-b,.2,0,.6,.6,4.1,TRG); L.hop(0,-.4,3.7,w2,1.2,.4,SAT,day=True)
    def de_(P,Th,tm,vien,nan=3):
        for A,B,d,an in canh(P,1.2):
            n=max(1,round(d/w2))
            for k in range(n):
                t=(k+.5)/n
                for f in range(4): M.dat('dG' if f==0 else 'dN' if (k+f//3)%nan==nan-1 else 'dK',A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t,f*4.1,an,(d/n/w2,1,1))
        S.khoi(trong(P,1.3),0,4.1,SAT); S.phang(P,ZDE-.05,T['DA']); R=ngoai(P,.3); S.vach(R,ZDE-.7,ZDE+1,vien); S.vach(trong(P,.1),ZDE,ZDE+1,vien,.8); S.phang(R.difference(trong(P,.1)),ZDE+1,vien)
        v=P.buffer(-.8).difference(Th.buffer(1)); m=v.difference(v.buffer(-2.6)); S.phang(m,ZDE+.12,T['CO']); rai_cay(M,m,tm,rng,(1.2,4),ZDE,ten=('buiCay','cay','buiCay','cay2')); return v
    def chia(P,z,kho=.0):     # mai che trang tren san vuon
        for r in ds(P): e=max(canh(r.minimum_rotated_rectangle),key=lambda t:t[2]); c=r.representative_point(); S.hop(c.x,c.y,z+3,9,2.6,.3,TRG,e[3],day=True); [S.hop(c.x+math.cos(e[3])*t,c.y+math.sin(e[3])*t,z,.25,1.6,3,TRG,e[3]) for t in(-3.6,3.6)]
    # --- The Crest
    v=de_(cd,cr,40,SAT,3); S.khoi(cp,0,8,KD,T['MAI']); rai_cay(M,cp.buffer(-.8),8,rng,(1.2,2.5),8,ten=('buiCay',))
    hoc=v.difference(cr.buffer(2.2)); hx=max(ds(hoc.buffer(-1.1).buffer(.6)),key=lambda t:t.area); S.phang(hx,ZDE+.35,T['NUOC']); S.vach(hx,ZDE,ZDE+.35,T['NUOC'])
    w=3.6; a=w/2; HC_=3.45; nC=20
    L=mot(M,'cB'); tam_(L,w,0,HC_,KC,.05,.8); L.hop(0,-.55,-.16,w,1.5,.34,TRG,day=True); L.tu((-a,-1.28,.18),(a,-1.28,.18),(a,-1.28,1.15),(-a,-1.28,1.15),LA); [L.hop(x,0,0,.07,.1,HC_,NEP) for x in(-a,0)]
    L=mot(M,'cK'); tam_(L,w,0,HC_,KC); L.hop(0,-.1,-.16,w,.3,.34,TRG); [L.hop(x,-.05,0,.07,.14,HC_,NEP) for x in(-a,-a/3,a/3)]
    L=mot(M,'cW'); tam_(L,w,0,HC_,TRG); L.hop(.5,-.02,.7,.75,.1,2.1,KD); L.tu((-a,-.02,0),(a,-.02,0),(a,-.02,.08),(-a,-.02,.08),XC)
    L=mot(M,'cN'); tam_(L,w,0,HC_,KD,.7,.6); L.hop(0,.3,-.14,w,1,.28,XC,day=True); L.hop(-a,.1,0,.34,1.4,HC_,XC); L.hop(a*.55,.1,0,.9,.9,HC_,XC); L.tu((-a,-.2,.14),(a*.2,-.2,.14),(a*.2,-.2,1.1),(-a,-.2,1.1),LA)
    L=mot(M,'cF'); tam_(L,w,0,HC_,KC,.1,.85); L.hop(-a,-.35,0,.24,1.1,HC_,DO); L.hop(0,-.4,-.14,w,1.1,.28,TRG,day=True); L.tu((-a,-.92,.14),(a,-.92,.14),(a,-.92,1.1),(-a,-.92,1.1),LA)
    def cc(i,k,nk,f,nn,gd):
        if nk<=3: return 'cK' if k%2 else 'cN'
        m=(k*7)//nk if nk>7 else k
        return 'cW' if m==3 else 'cN' if m in(2,5) and nk>7 else 'cF' if (k+i)%4==1 else 'cB'
    thap(M,cr,ZDE,nC,HC_,cc,w,T['MAI'],None); zt=ZDE+nC*HC_; r2=trong(cr,.5); o_kinh(M,'cT',3.6,ZCR-zt-.5,KC,XC); thap(M,r2,zt,1,ZCR-zt-.5,lambda *q:'cT',3.6,None); S.phang(cr,zt+.05,T['DA']); S.vach(cr.buffer(.1),zt-.2,zt+1,LA)
    cap=ngoai(cr,.6); S.phang(cap,ZCR-.5,XC,.5); S.vach(cap,ZCR-.5,ZCR+.35,XC); S.phang(cap,ZCR+.35,T['MAI']); mai_ky(S,M,cr,ZCR+.35,rng,T['XAM'],TRG,20,(1.2,3))
    for A,B,d,an in canh(cr,11):           # tru trang va dai dong cao suot giua mat dung
        for t,bw,mt_,dz in((.5,2.2,TRG,2.2),(.5-2.1/d,.55,DO,1),(.5+2.1/d,.55,DO,1)): S.hop(A[0]+(B[0]-A[0])*t+math.sin(an)*.55,A[1]+(B[1]-A[1])*t-math.cos(an)*.55,ZDE,bw,1.7,ZCR-ZDE+dz,mt_,an)
    # --- van phong: kinh phang, khe lom cao suot o 27% be ngang, hai dau hoi co nep doc day
    def vp(P,ten,K1,K2,z1,HF,khe):
        w=3.5; a=w/2; n=round((z1-4-ZDE)/HF); HF=(z1-4-ZDE)/n
        for t_,K in((ten+'1',K1),(ten+'2',K2)):
            L=mot(M,t_); tam_(L,w,0,HF,K); tam_(L,w,HF-.75,HF,KD,-.02,.9); [L.hop(x,-.05,0,.06,.14,HF,NEP) for x in(-a,0)]
        L=mot(M,ten+'F'); tam_(L,w,0,HF,K2,0,.75); tam_(L,w,HF-.75,HF,KD,-.02,.8); [L.hop(-a+(k+.5)*w/3,-.32,0,.13,.6,HF,NEP) for k in range(3)]
        E=sorted(canh(P),key=lambda t:-t[2]); dai_={round(e[3],3) for e in E[:2]}; kh=[]
        for A,B,d,an in canh(P,8):
            t=.27 if khe==0 else .72; x,y=A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t; kh.append(orient(Polygon([(x+math.cos(an)*u-math.sin(an)*v_,y+math.sin(an)*u+math.cos(an)*v_) for u,v_ in((-.7,-.5),(.7,-.5),(.7,1.6),(-.7,1.6))])))
        Q=orient(P.difference(U(kh))); 
        def ch(i,k,nk,f,nn,gd):
            an=round(math.radians(gd),3); dd=any(abs(math.sin(an-q))<.05 for q in dai_)
            if nk<2: return ten+'2'
            return ten+'F' if dd and nk>6 else ten+'1' if nk>4 or not dd else ten+'2'
        thap(M,Q,ZDE,n,HF,ch,w,None); zt=ZDE+n*HF; S.phang(Q,zt+.02,T['MAI']); mai_ky(S,M,Q,zt,rng,T['XAM'],TRG,16,(1.2,3.2))
        o_kinh(M,ten+'V',w,4,K1,NEP); thap(M,Q,zt,1,4,lambda *q:ten+'V',w,None); S.vach(trong(Q,.35),zt,zt+4,vl('luoiDinh','#55686f'),.7); S.phang(Q.difference(trong(Q,.35)),zt+4,NEP)
        S.khoi(trong(P,4.2),0,ZDE+.1,KD)
    de_(md,mt,34,SAT,5); vp(mt,'m',KM,KM2,ZMT,4.0,1); chia(md.buffer(-1).difference(mt.buffer(1.6)).buffer(-1.4).buffer(1),ZDE); de_(hd,hm,34,SAT,4); vp(hm,'h',KH2,KH,ZHM,4.1,0); chia(hd.buffer(-1).difference(hm.buffer(1.6)).buffer(-1.4).buffer(1),ZDE)
    tr=U(de+[cd,md,hd,hb2]+tp).buffer(2)
    for V in([(440,470),(760,70)],[(790,80),(960,220)],[(1010,290),(1220,460)],[(390,630),(630,740)],[(660,600),(900,330)],[(710,870),(880,970)],[(1215,540),(1060,790)],[(1030,800),(930,960)]): viahe(M,LineString([px((ANH['metropole'][0]-417548)*256+x,(ANH['metropole'][1]-246360)*256+y) for x,y in V]),7.5,rng,tr)
    for P in(cd,md,hd): S.phang(ngoai(P,4).difference(U([cd,md,hd,cp])),.06,T['DA'])
    return M,dict(ga=G,cr=cr,mt=mt,hm=hm,z=(HGA,ZCR,ZMT,ZHM))
# ---------------------------------------------------------------- The Opera: mat bang tang 6-22, he (u doc thap tu dau song, v ngang tu mat ngoai vao san), don vi diem anh ban ve
OB=[(0,0),(585,0),(585,60),(563,60),(563,100),(498,100),(498,128),(562,128),(562,191),(485,191),(485,180),(358,180),(358,133),(287,133),(287,166),(125,166),(125,164),(0,164)]
OL=[(196,0,1),(271,0,-1),(349,0,1),(421,0,-1),(497,0,1),(563,0,-1),(168,1,1),(250,1,-1),(402,1,1),(466,1,-1),(528,1,1)]     # can co ban cong tam giac: (giua can, phia 0 ngoai | 1 san, huong nhon)
def opera(M,T,S,rng,T1,de):
    vl=M.vl; KX=vl('kinhOpera','#3f6f95',8); KX2=vl('kinhOpera2','#6f9dbb',8); KD=vl('kinhToi','#22363d',8); TR=vl('trangOpera','#dcdad4'); XB=vl('xamBeTong','#8f8d89'); GO=vl('goOpera','#a39e96'); AM=vl('kinhDeOpera','#8f9a98',8); VG=vl('vangDe','#b79f7c'); NEP=vl('nepToi','#2b3236'); LA=T['LAN']; HF=3.4; Z0=18.8; n=18; Zn=Z0+n*HF
    w=3.4; a=w/2
    L=mot(M,'oK'); tam_(L,w,0,HF,KX); L.hop(0,-.05,-.1,w,.16,.2,NEP); [L.hop(x,-.05,0,.06,.14,HF,NEP) for x in(-a,-a/3,a/3)]; tam_(L,w,HF*.5,HF*.52,NEP,-.03)
    L=mot(M,'oB'); tam_(L,w,0,HF,KX2,.5,.75); L.hop(0,-.25,-.16,w,1.6,.32,TR,day=True); L.tu((-a,-1.02,.16),(a,-1.02,.16),(a,-1.02,1.15),(-a,-1.02,1.15),LA); L.hop(-a,-.2,0,.16,1.5,HF,GO)
    L=mot(M,'oV'); tam_(L,w,0,HF,XB,0,.85); L.hop(0,-.03,.5,1.1,.1,2.2,KD)
    TH=[]
    for s,P in enumerate(T1):
        # truc thap: dau song -> dau dong, canh ngoai (Scala: bac, Massimo: nam)
        c=[np.array(q) for q in P.exterior.coords[:-1]]; kx=(-469.5,595.5),(-406.9,561.8),(-479.2,577.9); ka=(-513.2,499.2),(-445.2,474.1),(-505.6,517.8); O,E_,V_=[np.array(q) for q in(kx if P.centroid.y>540 else ka)]
        u=(E_-O); Lu=np.hypot(*u); u=u/Lu; v=V_-O; v=v-u*(v@u); v=v/np.hypot(*v); k=Lu/585; F=lambda x,y:tuple(O+u*x*k+v*y*k); R=lambda V:orient(Polygon([F(*q) for q in V]).buffer(0))
        B=R(OB); TH.append(B); ua=math.atan2(u[1],u[0])
        def ch(i,kk,nk,f,nn,gd):
            an=math.radians(gd); d=math.cos(an)*u[0]+math.sin(an)*u[1]
            if abs(d)<.3: return 'oK' if nk>4 else 'oV' if nk<3 else 'oK'
            return 'oB' if nk>2 and (kk%6 in(1,2,3,4)) else 'oK'
        thap(M,B,Z0,n,HF,ch,w,T['DA'],None)
        # ban cong tam giac xoay chieu tung can, lam nen mat dung "nhay"
        for m,ph,hg in OL:
            y0=0 if ph==0 else (165 if m<290 else 180 if m<485 else 191); sg=-1 if ph==0 else 1; dd=15+6*((m//7)%3)
            tri=R([(m-32,y0),(m+32,y0),(m+(30 if hg>0 else -30),y0+sg*dd)])
            for f in range(n): z=Z0+f*HF; S.khoi(tri,z-.16,z+.16,TR); S.vach(tri,z+.16,z+1.15,LA)
        # canh kinh xien o hai goc dau song: tren rong, duoi hep
        def xien(p0,p1,huong,rong0,rong1,lech,mat):
            """p0, p1 diem anh: goc thap va huong chay doc canh"""
            A=np.array(F(*p0)); D=np.array(F(*p1))-A; D=D/np.hypot(*D); N=huong; zs=np.linspace(Z0+1,Zn+8.5,12); G=[]
            for i_ in range(len(zs)-1):
                r0=rong0+(rong1-rong0)*i_/11; r1=rong0+(rong1-rong0)*(i_+1)/11
                q=[(*(A+N*lech-D*.3),zs[i_]),(*(A+N*lech+D*r0),zs[i_]),(*(A+N*lech+D*r1),zs[i_+1]),(*(A+N*lech-D*.3),zs[i_+1])]; 
                if kr(D,N)>0: q=[q[1],q[0],q[3],q[2]]
                S.tu(*q,mat,.95)
            S.ong([(*(A+N*lech+D*rong0),zs[0]),(*(A+N*lech+D*rong1),zs[-1])],.14,TR,4)
        xien((0,0),(100,0),-v,2.2,8.6,1.25,KX); xien((0,164),(100,164),v,2.2,7.4,1.25,KX); xien((585,0),(480,0),-v,7.2,2.4,1.25,KX)
        # mat huong song: hai manh kinh, khe toi be khuc o giua
        N=-u; A=np.array(F(0,82)); D=v; kh=[(Z0,-1.5),(Z0+15,-1.9),(Z0+26,-.3),(Z0+43,.5),(Zn,-.4),(Zn+6,-.4)]
        for (z0,x0),(z1,x1) in zip(kh,kh[1:]):
            q=[(*(A+N*.25+D*(x0-.8)),z0),(*(A+N*.25+D*(x0+.8)),z0),(*(A+N*.25+D*(x1+.8)),z1),(*(A+N*.25+D*(x1-.8)),z1)]; S.tu(*(q if kr(D,N)<0 else [q[1],q[0],q[3],q[2]]),KD,.8)
        for f in range(n): z=Z0+f*HF; S.hop(*(A+N*.35),z,.5,1.7,.16,TR,ua); [S.khoi(R([(-9,y0),(4,y0),(4,y1),(-14,y1)] if f%2 else [(-14,y0),(4,y0),(4,y1),(-9,y1)]),z-.14,z+.14,TR) for y0,y1 in((2,26),(138,162))]
        # tang 23 loft va penthouse: kinh xanh, lui dan, duong dinh co khac
        S.vach(B.buffer(.25,join_style=2),Zn-.2,Zn+.3,TR); p1=trong(B,.9); o_kinh(M,'oT',3.4,6,KX2,NEP); thap(M,p1,Zn,1,6,lambda *q:'oT',3.4,None); S.phang(p1,Zn+6,T['DA']); S.vach(p1.buffer(.15),Zn+5.7,Zn+6.9,LA)
        o_kinh(M,'oU',3.4,5.2,KX,NEP)
        for V in([(6,8),(150,8),(150,74),(6,74)],[(6,92),(150,92),(150,156),(6,156)],[(205,10),(400,10),(400,66),(205,66)],[(455,10),(560,10),(560,58),(455,58)],[(400,105),(480,105),(480,172),(400,172)]): r=R(V); thap(M,r,Zn+6,1,5.2,lambda *q:'oU',3.4,T['MAI'],TR,vien_cao=.3)
        for V in([(160,16),(196,16),(196,34),(160,34)],[(410,16),(445,16),(445,34),(410,34)]): ho(M,R(V),Zn+6.2,TR,T['NUOC'])
        S.khoi(R([(170,85),(395,85),(395,128),(170,128)]),Zn+6,Zn+10.6,XB,T['MAI']); rai_cay(M,trong(p1,.8),16,rng,(1.2,2.8),Zn+6,tranh=R([(0,0),(150,0),(150,164),(0,164)]),ten=('buiCay','cay'))
    # khoi de bon tang: shophouse duoi, duplex tren voi ban cong gap khuc, dai go va vanh be tong noi
    w2=4.4; b=w2/2; H1=4.7
    L=mot(M,'oG'); tam_(L,w2,0,H1,AM,.5,.7); L.hop(-b,0,0,.5,1,H1,GO); L.hop(0,-.3,H1-.6,w2,1.6,.6,TR,day=True)
    L=mot(M,'oD'); tam_(L,w2,0,H1,AM,.9,.65); L.hop(0,.2,-.2,w2,1.9,.4,TR,day=True); L.hop(-b,.1,0,.3,1.7,H1,VG); o=L.dinh([(-b,-.7,.2),(0,-1.5,.2),(b,-.7,.2),(b,-.7,1.2),(0,-1.5,1.2),(-b,-.7,1.2)],LA); L.i+=[o,o+1,o+4,o,o+4,o+5,o+1,o+2,o+3,o+1,o+3,o+4]; o=L.dinh([(-b,-.7,.2),(0,-1.5,.2),(b,-.7,.2)],TR); L.i+=[o,o+1,o+2]
    CAO=U(TH)
    for r in ds(U(de)):
        de_kinh(M,r,[(0,'oG'),(H1,'oD'),(2*H1,'oD'),(3*H1,'oD')],'o',w2); S.khoi(trong(r,1.4),0,Z0-.1,KD); S.phang(r,Z0,T['DA']); R_=ngoai(r,1.5); S.phang(R_,Z0-.55,GO,.7); S.vach(R_,Z0-.55,Z0+.35,VG); S.phang(R_.difference(r.buffer(-.5)),Z0+.35,TR); S.vach(r.buffer(-.5),Z0,Z0+.35,TR); S.vach(ngoai(r,1.3),Z0+.35,Z0+1.4,LA)
    return TH,Z0,Zn+11.2
def met_b():
    b,h=bao('metropole-thu-thiem',OPE,'o'); T1=[P for P,t in b if t['den']>10]; de=[P for P,t in b if t['den']<=10]+[P for P,t in h]
    na=g('metropole',[(632,944),(824,1050),(765,1153),(571,1047)],12); nd=g('metropole',[(626,915),(645,912),(835,1003),(847,1026),(794,1168),(765,1160),(556,1041)],12); sa=g('metropole',[(544,1168),(744,1244),(703,1341),(515,1256)],12); sd=g('metropole',[(523,1112),(559,1120),(550,1165),(753,1241),(715,1341),(688,1353),(482,1276),(468,1253)],12)
    M,T,S,rng=moi(*T1,na,sa,seed=32); vl=M.vl; TH,z0,zop=opera(M,T,S,rng,T1,de); D=U(de); CAO=U(TH); LA=T['LAN']
    # ho boi tang 5 doc mat song, vuon nhiet doi
    TR=vl('trangOpera'); NUOC=T['NUOC']
    v=D.buffer(-1.2).difference(CAO.buffer(1.6)); hs=g('metropole',[(222,845),(243,850),(247,880),(205,905),(160,1010),(140,1000)],19).buffer(1.5).intersection(v); hn=ds(hs); [S.khoi(q,z0,z0+.4,TR,TR) for q in hn]; [S.phang(q.buffer(-.4),z0+.46,NUOC) for q in hn]
    vg=v.difference(U(hn).buffer(1) if hn else Point(0,0).buffer(.1)); m=vg.difference(vg.buffer(-2.4)); S.phang(m,z0+.12,T['CO']); rai_cay(M,vg,90,rng,(1.5,5.5),z0,ten=('cay','buiCay','dua','cay2')); [M.dat('du',*p,z0,0,1,int(rng.integers(0,4))) for p in [q.representative_point().coords[0] for q in hn]]
    sv=D.convex_hull.difference(D.buffer(.6)); S.phang(sv,.07,T['DA']); q=sv.buffer(-3); S.phang(q.difference(q.buffer(-4)),.15,T['CO']); rai_cay(M,q,46,rng,(3,7),.1,ten=('cay','cay2','buiCay')); S.phang(ngoai(D.convex_hull,4).difference(D.convex_hull),.05,T['DA'])
    # --- OpusK: nam 36 tang can ho (Tu xac nhan 30/12/2026), bac 28 tang van phong
    KO=vl('kinhOpus','#4a6f8c',8); KO2=vl('kinhOpus2','#86a9bf',8); KD=vl('kinhToi'); TRO=vl('trangOpus','#e3e7ea'); NEP=vl('nepToi'); AM=vl('kinhDeOpus','#7d97a6',8); w=3.6; a=w/2; ZD=15
    L=mot(M,'qG'); tam_(L,w,0,5,AM,1,.65); L.hop(-a,.1,0,.5,.6,5,TRO); L.hop(0,-.2,4.5,w,1,.5,TRO,day=True)
    L=mot(M,'qP'); tam_(L,w,0,5,AM); L.hop(0,-.2,-.2,w,.7,.45,TRO,day=True); [L.hop(x,-.1,.2,.14,.3,4.8,TRO) for x in(-a,-a/3,a/3)]
    HS=3.55; nS=32; HNn=4.1; nN=24
    L=mot(M,'qK'); tam_(L,w,0,HS,KO); L.hop(0,-.05,-.08,w,.14,.16,TRO); [L.hop(x,-.05,0,.07,.16,HS,TRO) for x in(-a,-a/3,a/3)]
    L=mot(M,'qN'); tam_(L,w,0,HS,KD,.35,.7); L.hop(0,.1,-.08,w,.6,.16,NEP)
    L=mot(M,'qB'); tam_(L,w,0,HS,KO,.6,.7); L.hop(0,-.35,-.2,w,1.9,.42,TRO,day=True); L.hop(0,-1.22,.2,w,.1,.35,TRO); L.tu((-a,-1.25,.5),(a,-1.25,.5),(a,-1.25,1.2),(-a,-1.25,1.2),LA); L.hop(a,-.2,0,.12,1.5,HS,TRO)
    L=mot(M,'qV'); tam_(L,w,0,HNn,KO); tam_(L,w,HNn-.8,HNn,KD,-.02,.9); [L.hop(-a+(k+.5)*w/3,-.3,0,.1,.55,HNn,TRO) for k in range(3)]; L.hop(0,-.1,-.1,w,.24,.22,TRO)
    def de_o(P,Th):
        P=orient(P.buffer(-2.2).buffer(2.2,quad_segs=5)); de_kinh(M,P,[(0,'qG'),(5,'qP'),(10,'qP')],'q',w); S.khoi(trong(P,1.5),0,5,KD); S.phang(P,ZD,T['DA']); R=orient(P.buffer(.6)); S.phang(R,ZD-.5,TRO,.6); S.vach(R,ZD-.5,ZD+.9,TRO); S.vach(P.buffer(.1),ZD,ZD+.9,TRO,.8); S.phang(R.difference(P.buffer(.1)),ZD+.9,TRO)
        v=P.buffer(-.8).difference(Th.buffer(1)); m=v.difference(v.buffer(-2)); S.phang(m,ZD+.1,T['CO']); rai_cay(M,m,30,rng,(1.2,3.6),ZD,ten=('buiCay','cay','buiCay'))
    sP=orient(sa.buffer(-3.5,join_style=2)); nP=orient(na.buffer(-3.5,join_style=2)); de_o(sd,sP); de_o(nd,nP)
    zs=ZD+nS*HS
    thap(M,sP,ZD,nS,HS,lambda i,k,nk,f,nn,gd:'qB' if k in(1,2,nk-2,nk-3) and 0<f else 'qN' if k in(0,nk-1,nk//2) and nk>5 else 'qK',w,None)
    for A,B,d,an in canh(sP):
        for t in range(1,nS//4): S.hop((A[0]+B[0])/2+math.sin(an)*.25,(A[1]+B[1])/2-math.cos(an)*.25,ZD+t*4*HS-.12,d+.3,.5,.3,TRO,an)          # khung ngang bon tang mot
        for t in(0,.5,1): S.hop(A[0]+(B[0]-A[0])*t+math.sin(an)*.25,A[1]+(B[1]-A[1])*t-math.cos(an)*.25,ZD,.35,.5,zs-ZD,TRO,an)
    R=ngoai(sP,1.5); S.khoi(R,zs-.25,zs+.25,TRO); S.vach(R,zs+.25,zs+1.3,LA); c2=trong(sP,.3); o_kinh(M,'qT',3.6,8.5,KO2,TRO); thap(M,c2,zs,1,8.5,lambda *q:'qT',3.6,T['MAI']); S.vach(c2.buffer(.12),zs+8.2,zs+9.3,TRO); S.vach(trong(c2,.3),zs+8.5,zs+9.3,TRO,.8); mai_ky(S,M,c2,zs+8.5,rng,T['XAM'],TRO,8,(.6,1.6))
    zn=ZD+nN*HNn; thap(M,nP,ZD,nN,HNn,lambda *q:'qV',w,T['MAI']); mai_ky(S,M,nP,zn,rng,T['XAM'],TRO,14,(1,3)); o_mat(M,'qS',w,4.5,KO2,TRO,TRO,lam=3,LAM=TRO); thap(M,nP,zn,1,4.5,lambda *q:'qS',w,None); S.vach(trong(nP,.4),zn,zn+4.5,TRO,.7); S.phang(nP.difference(trong(nP,.4)),zn+4.5,TRO); [S.hop(*A,ZD,.7,.7,zn-ZD+4.5,TRO,an) for A,_,_,an in canh(nP)]
    tr=U([D,nd,sd]).buffer(2)
    for q in(D.convex_hull,nd,sd): viahe(M,LineString(orient(q).buffer(5,join_style=2).exterior.coords),7.5,rng,tr)
    for q in(nd,sd): S.phang(ngoai(q,4).difference(U([nd,sd])),.05,T['DA'])
    return M,dict(op=TH,na=nP,sa=sP,z=(zop,zn+4.5,zs+9.3))
if __name__=='__main__': {'meta':met_a,'metb':met_b}[sys.argv[1]]()[0].xuat(sys.argv[2])
