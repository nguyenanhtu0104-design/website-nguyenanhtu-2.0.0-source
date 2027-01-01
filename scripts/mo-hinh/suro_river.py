"""Suro Collection Saigon va The River Thu Thiem, dung lai 01/01/2027.
Chan thap theo mat bang tung tang (bao-thu-thiem.json, tang/suro.json); cao do tung tang giu nguyen vi dung chung voi chon can.
The River: mau op nau gom, kinh toi, san trang theo anh chup cong trinh da xong. Suro: theo hai phoi canh va mat bang giat cap tang 21, 22, 25, 31."""
from metropole import *
def tang_suro():
    """duong bao T1, T2 theo nhom tang, he the gioi"""
    D=GOC+'/assets/tools/'; O=ll(*next(x['ll'] for x in json.load(open(D+'vung-trung-tam/du-an.json'))['duAn'] if x['id']=='suro-collection-saigon')); R=bao_mb('t1','t2'); out=[{},{}]
    for n in json.load(open(D+'vung-thu-thiem/tang/suro.json'))['nhom']:
        k=n['khung']; pm=n['rong']/k[2]; c,s=math.cos(k[4]),math.sin(k[4])
        for V in n['vien'].values():
            P=Polygon([(O[0]+k[0]+c*u+s*v,O[1]+k[1]+s*u-c*v) for u,v in(((x-n['rong']/2)/pm,(y-n['cao']/2)/pm) for x,y in V)]).buffer(0); i=min((0,1),key=lambda j:P.centroid.distance(R[j].centroid))
            for t in n['tang']: out[i][t]=orient(P.simplify(.22))
    return R,out
def suro():
    f=lambda V,z:g('suro',V,z,2.2,(400,350)); (T1,T2),TG=tang_suro(); H=3.35
    LT=[f(V,h) for V,h in(([(735,160),(765,150),(915,455),(885,475)],14),([(900,505),(935,485),(1015,650),(985,670)],14),([(250,735),(300,700),(450,985),(385,1020)],18),([(465,905),(610,835),(625,885),(485,970)],14))]; BL=[f(V,9) for V in([(395,265),(435,250),(450,280),(410,295)],[(500,210),(540,195),(555,225),(515,240)],[(575,195),(615,175),(635,220),(590,235)])]
    M,T,S,rng=moi(T1,T2,*LT,seed=37); vl=M.vl; LA=T['LAN']; KE=vl('kemSuro','#e4ddd0'); KE2=vl('kemSuro2','#cfc5b5'); KI=vl('kinhSuro','#4d6470',8); KD=vl('kinhToi','#22363d',8); NAU=vl('nauSuro','#9a846d'); AM=vl('kinhAm','#c9a36a',8); DEN=vl('xamMaiSuro','#4b4f53'); CAM=vl('gachCam','#b5683f')
    w=3.3; a=w/2
    L=mot(M,'sW'); tam_(L,w,0,H,KE); tam_(L,w,.95,2.75,KI,-.02,.85); L.hop(0,-.12,2.75,w,.34,.5,KE); L.hop(0,-.09,.55,w,.26,.4,KE); [L.hop(x,-.05,.95,.07,.1,1.8,DEN) for x in(-a,-a/3,a/3)]
    L=mot(M,'sB'); tam_(L,w,0,H,KI,.55,.7); L.hop(0,-.3,-.2,w,1.8,.42,KE,day=True); L.tu((-a,-1.15,.22),(a,-1.15,.22),(a,-1.15,1.2),(-a,-1.15,1.2),LA); L.hop(-a,-.15,0,.2,1.5,H,KE2)
    L=mot(M,'sN'); tam_(L,w,0,H,NAU,.25,.75); L.hop(0,.1,-.1,w,.5,.25,KE2); L.hop(.5,.2,.8,.9,.2,1.8,KD)
    L=mot(M,'sC'); tam_(L,w,0,H,KI,0); L.hop(0,-.14,2.75,w,.4,.62,KE); L.hop(0,-.1,-.02,w,.3,.3,KE); L.hop(-a,-.05,0,.07,.12,H,DEN)
    for (P0,tg,n,dinh_) in((T1,TG[0],25,24),(T2,TG[1],32,31)):
        q=lambda t:tg[min(tg,key=lambda k:(abs(k-t),k))]
        nh=[(1,20,tg[6]),(21,23,q(22)),(24,24,q(24))] if n==25 else [(1,20,tg[6]),(21,21,q(21)),(22,30,q(22))]
        truoc=None
        for t0,t1,P in nh:
            z=(t0-1)*H; m=t1-t0+1
            def ch(i,k,nk,f,nn,gd,t0=t0):
                if nk<=1: return 'sN' if (i%5==0) else 'sC'
                if nk==2: return 'sN' if k==i%2 and i%3==0 else 'sW'
                return 'sB' if (k+i)%3==1 else 'sC' if k in(0,nk-1) else 'sW'
            thap(M,P,z,m,H,ch,w,T['DA'],None,None)
            if truoc is not None:       # bac giat cap: san vuon tren mai tang duoi
                s_=truoc.difference(P.buffer(.1)).buffer(-.3).buffer(.25); S.vach(truoc.buffer(.1),z-.3,z+.95,KE); s_.area>4 and (S.phang(s_,z+.1,T['CO']),rai_cay(M,s_,16,rng,(1.5,3.4),z,ten=('cay','buiCay','dua')))
            truoc=P; zc=t1*H
        # tang penthouse lui vao, mai dua rong mep cong vat len nhu canh buom
        P=q(dinh_+1) if n==25 else q(31); lui=orient(trong(P,.5)); hP=4.6 if n==25 else 6.7; o_kinh(M,'sP'+str(n),3.3,hP,KI,DEN); thap(M,lui,zc,1,hP,lambda *v,n=n:'sP'+str(n),3.3,None); S.phang(truoc,zc+.05,T['DA']); S.vach(truoc.buffer(.1),zc-.3,zc+.25,KE); S.vach(truoc.buffer(.05),zc+.25,zc+1.3,LA)
        zt=zc+hP; vo=orient(truoc.convex_hull.buffer(-3).buffer(4.6,quad_segs=5)); tro=orient(truoc.convex_hull.buffer(-1.2)); S.phang(vo,zt,KE,.6); S.vach(vo,zt,zt+.7,KE); S.phang(vo.difference(trong(vo,.6)),zt+.7,KE2); S.phang(trong(vo,.6),zt+.5,DEN); S.vach(trong(vo,.6),zt+.5,zt+.7,KE,.8)
        r=orient(truoc.minimum_rotated_rectangle); e=max(canh(r),key=lambda v:v[2]); c=vo.centroid; lo_=orient(trong(vo,3.2)); S.vach(lo_,zt+.5,zt+4.2,KE); S.phang(lo_,zt+4.2,DEN); S.vach(ngoai(lo_,.25),zt+3.6,zt+4.5,KE); mai_ky(S,M,lo_,zt+4.2,rng,T['XAM'],KE2,8,(.6,1.6))
    # khoi thap tang: thuong mai, shophouse, san vuon tang 5
    w2=4.2; b=w2/2; HL=3.5
    L=mot(M,'sG'); tam_(L,w2,0,HL,AM,.9,.7); L.hop(-b,.2,0,.55,1,HL,KE2); L.hop(0,-.3,HL-.4,w2,1.5,.4,KE,day=True)
    L=mot(M,'sL'); tam_(L,w2,0,HL,KI,.6,.75); L.hop(0,-.2,-.15,w2,1.7,.38,KE,day=True); L.tu((-b,-1,.22),(b,-1,.22),(b,-1,1.15),(-b,-1,1.15),LA); L.hop(-b,0,0,.24,1.3,HL,KE2); L.hop(b*.5,.35,.2,b*.7,.4,HL-.4,NAU)
    CAO=U([T1,T2])
    for P,n in zip(LT,(4,4,5,4)):
        de_kinh(M,P,[(0,'sG')]+[(k*HL,'sL') for k in range(1,n)],'s',w2); z=n*HL; S.phang(P,z,T['DA']); R=ngoai(P,.7); S.phang(R,z-.35,KE,.6); S.vach(R,z-.35,z+.9,KE); S.phang(R.difference(P.buffer(-.2)),z+.9,KE); S.vach(P.buffer(-.2),z,z+.9,KE,.8); v=P.buffer(-.9); S.phang(v.difference(v.buffer(-2.2)) if n==4 else v,z+.1,T['CO']); rai_cay(M,v,26,rng,(1.2,4),z,ten=('buiCay','cay','dua','buiCay')); mai_ky(S,M,trong(P,1.6),z,rng,KE2,T['XAM'],5,(.8,2))
    c=LT[2].centroid; x,y=min(LT[2].exterior.coords,key=lambda p:p[1]); S.hop(x+1.5,y+2,0,3.2,3.2,19.5,CAM,rad(27))      # khoi gach cam o goc duong
    for P in BL: thap(M,orient(P),0,2,3.6,lambda i,k,nk,f,nn,gd:'sW' if f else 'sC',w,T['CO'],KE); rai_cay(M,P.buffer(-.8),5,rng,(1.2,2.6),7.2,ten=('buiCay','cay'))
    lo=f([(330,330),(720,150),(770,140),(1030,670),(990,705),(700,950),(480,1010),(380,1040),(130,590),(150,470)],0); D=U([T1,T2]+LT+BL); v=lo.difference(D.buffer(1)); S.phang(v,.06,T['DA']); q_=v.buffer(-3); S.phang(q_.difference(q_.buffer(-7)),.12,T['CO']); hbo=orient(f([(480,540),(500,530),(545,600),(520,720),(450,710),(465,640)],2).buffer(-2).buffer(2)); ho(M,hbo,.2,KE,T['NUOC'])
    rai_cay(M,q_,120,rng,(3,7.5),tranh=U([D,hbo]).buffer(2),ten=('cay','cay2','dua','buiCay')); viahe(M,LineString(lo.buffer(4).exterior.coords),7.5,rng,D.buffer(2)); S.phang(lo.buffer(6).difference(lo),.05,T['DA']); return M,dict(t1=T1,t2=T2,lt=LT,z=(25*H,32*H,14))
# ve tinh 01/2027, khung 11879830..11880130 x 1207220..1207500: khoi de 5 tang phia tay nam thap Hudson
def vt(x,y): mx,my=11879830+x/1134*300,1207500-y/1059*280; return 480+(mx/111319.490793-NEO[1])*MLON,270+(math.degrees(2*math.atan(math.exp(my/6378137))-math.pi/2)-NEO[0])*MLAT
def river():
    f=lambda V,z:g('river2',V,z,1.7,(450,430)); SE=bao_mb('seine'); HT=bao_mb('thames','hudson'); H=3.45
    M,T,S,rng=moi(*SE,*HT,seed=38); vl=M.vl; LA=T['LAN']; GM=vl('nauGom','#8b6259'); GM2=vl('nauGom2','#74504a'); KN=vl('kinhRiver','#2c444c',8); KN2=vl('kinhRiver2','#48656e',8); SA=vl('sanRiver','#dcd8d0'); BE=vl('beMaiRiver','#bfa994'); XD=vl('xamRiver','#3c3f42'); AM=vl('kinhAm','#c9a36a',8); GO=vl('go3','#b08a66',7)
    w=3.4; a=w/2
    L=mot(M,'rB'); tam_(L,w,0,H,KN,.6,.75); L.hop(0,-.25,-.15,w,1.75,.34,SA,day=True); L.tu((-a,-1.1,.19),(a,-1.1,.19),(a,-1.1,1.12),(-a,-1.1,1.12),LA); L.hop(0,-1.1,1.1,w,.07,.06,XD); L.hop(-a,-.2,0,.12,1.6,H,XD)
    L=mot(M,'rK'); tam_(L,w,0,H,KN2); L.hop(0,-.08,-.15,w,.24,.34,SA); [L.hop(x,-.06,0,.07,.16,H,XD) for x in(-a,-a/3,a/3)]
    L=mot(M,'rG'); tam_(L,w,0,H,GM); [L.hop(-a+(k+.5)*w/5,-.04,0,.1,.1,H,GM2) for k in range(5)]; L.tu((-a,-.02,H-.07),(a,-.02,H-.07),(a,-.02,H),(-a,-.02,H),GM2)
    L=mot(M,'rC'); tam_(L,w,0,H,GM); L.hop(0,-.03,.7,.8,.1,2.1,KN); L.hop(-.95,-.05,0,.22,.14,H,SA)
    L=mot(M,'rS'); tam_(L,w,0,H,XD,.4,.7); L.hop(.3,.3,.5,1,.15,2.2,KN); L.hop(0,.1,-.08,w,.6,.16,XD)
    def truc_(P): r=orient(P.minimum_rotated_rectangle); return max(canh(r),key=lambda t:t[2])[3]
    for P,n in((SE[0],12),(HT[0],18),(HT[1],18)):
        an0=truc_(P); hud=P is HT[1]
        def ch(i,k,nk,f,nn,gd):
            d=abs(math.cos(math.radians(gd)-an0))
            if nk==1: return 'rG' if d<.75 else 'rS'
            if d<.6 and not hud: return 'rC' if k==nk//2 and nk>3 else 'rG'          # dau hoi op gom
            if nk>=6 and k%6==5: return 'rG'
            if nk<=3 and i%3==0: return 'rG' if k==0 else 'rC'
            return 'rK' if (k+i)%5==2 or f==nn-1 else 'rB'
        thap(M,P,0,n,H,ch,w,T['DA'],None); z=n*H
        S.vach(P.buffer(.15,join_style=2),z-.35,z+1.3,GM); S.vach(trong(P,.35),z,z+1.3,GM,.8); S.phang(P.buffer(.15,join_style=2).difference(trong(P,.35)),z+1.3,GM)
        sd=trong(P,1.1); r=orient(P.minimum_rotated_rectangle); e=max(canh(r),key=lambda t:t[2]); c=r.centroid; ux,uy=math.cos(e[3]),math.sin(e[3]); wr=r.area/e[2]
        for t in np.linspace(-.38,.38,5 if n==12 else 4):       # tum, san mai penthouse, gian che be
            for sg in(-1,1):
                x,y=c.x+ux*e[2]*t-uy*sg*wr*.2,c.y+uy*e[2]*t+ux*sg*wr*.2
                if not sd.buffer(-1).contains(Point(x,y)): continue
                if (round(t*50)+sg)%2: S.hop(x,y,z,e[2]*.11,wr*.24,3,BE,e[3]); S.hop(x,y,z+3,e[2]*.15,wr*.32,.35,BE,e[3],day=True)
                else: [S.hop(x+ux*q,y+uy*q,z+2.9,.14,wr*.3,.22,BE,e[3],day=True) for q in np.arange(-2.6,2.7,.65)]; [S.hop(x+ux*q-uy*s_*wr*.13,y+uy*q+ux*s_*wr*.13,z,.2,.2,2.9,BE,e[3]) for q in(-2.5,2.5) for s_ in(-1,1)]
        mai_ky(S,M,sd,z,rng,T['XAM'],SA,10,(.8,1.8)); rai_cay(M,sd,12,rng,(1.2,2.8),z,ten=('buiCay','cay'))
    # khoi de Hudson: nam tang, hai mat kinh lam doc, mot mat tuong gom, mai la vuon BBQ va bai co
    D0=U(SE+HT); pd=orient(Polygon([(x+17*.02,y+17*.11) for x,y in(vt(*p) for p in((376,395),(462,345),(492,418),(520,484),(446,512),(420,470)))])); pd=max(ds(pd.union(HT[1].buffer(.01)).difference(HT[1].buffer(.05))),key=lambda t:t.area); w2=4.2; b=w2/2
    L=mot(M,'rP'); tam_(L,w2,0,H,KN2); L.hop(0,-.15,H-.5,w2,.4,.5,SA); [L.hop(-b+(k+.5)*w2/4,-.25,0,.1,.5,H-.5,GM2) for k in range(4)]
    L=mot(M,'rQ'); tam_(L,w2,0,H,AM,.8,.7); L.hop(-b,.2,0,.6,.7,H,GM)
    w_=max(canh(pd),key=lambda t:t[2])[3]
    thap(M,pd,0,5,H,lambda i,k,nk,f,nn,gd:('rG' if nk>=3 and k<nk//3 else 'rP' if f else 'rQ') ,w2,T['DA'],GM,che=HT[1]); z5=5*H; q=pd.buffer(-1); S.phang(q.difference(q.buffer(-5)),z5+.1,T['CO']); S.phang(q.buffer(-5),z5+.1,T['GO']); rai_cay(M,q.difference(q.buffer(-5)),30,rng,(1.8,5),z5,ten=('cay','dua','buiCay','cay2')); x,y=q.representative_point().coords[0]; [M.dat('du',x+t,y+1.5*t%3,z5+.1,0,1,2) for t in(-3,0,3)]
    # san trong: ho boi 50 m, clubhouse, nha cho phia song
    hbo=f([(585,445),(640,425),(745,660),(705,685)],1); D=U(SE+HT+[pd]); chh=D.convex_hull.buffer(3); v=chh.difference(D.buffer(.8)); S.phang(v,.06,T['DA']); q=v.buffer(-2.5).difference(hbo.buffer(4)); S.phang(q.difference(q.buffer(-6)),.12,T['CO']); S.phang(hbo.buffer(3).difference(D.buffer(.5)),.14,T['GO']); ho(M,orient(hbo),.2,SA,T['NUOC'])
    for V,h in(([(705,710),(770,680),(825,770),(750,810)],5.5),([(480,370),(570,335),(595,385),(540,440)],6.5)): P=orient(f(V,h).difference(D.buffer(.5))); S.vach(P.buffer(-1),0,h-.5,AM); S.phang(P,h-.5,GO); S.vach(P,h-.5,h,GM); S.phang(P,h,BE)
    for A,B,d,an in canh(hbo,20):
        for t in np.arange(5,d-4,8): x,y=A[0]+math.cos(an)*t+math.sin(an)*3.2,A[1]+math.sin(an)*t-math.cos(an)*3.2; S.hop(x,y,2.6,3,2.4,.16,SA,an,day=True); [S.hop(x+math.cos(an)*p*1.4-math.sin(an)*s_*1.1,y+math.sin(an)*p*1.4+math.cos(an)*s_*1.1,.1,.1,.1,2.5,SA,an) for p in(-1,1) for s_ in(-1,1)]
    rai_cay(M,q,110,rng,(3.5,8),tranh=D.buffer(2),ten=('dua','cay','cay2','buiCay')); viahe(M,LineString(chh.buffer(5).exterior.coords),7.5,rng,D.buffer(2)); return M,dict(se=SE,ht=HT,z=(12*H,18*H))
if __name__=='__main__': {'suro':suro,'river':river}[sys.argv[1]]()[0].xuat(sys.argv[2])
