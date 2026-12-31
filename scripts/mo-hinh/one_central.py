"""One Central Saigon, dung lai 31/12/2026. Goi tu old_money.py one.
Khoi va cao do: mat cat hai thap co ghi tang (tai lieu ban hang 2026), doi chieu phoi canh ra mat 13/5/2026. Thap khach san lay 235 m lam moc ty le.
Chan thap, khoi de: do tren anh ve tinh luc dang xay (sai lech 3-6 m). Uoc tinh: be day khoi dua ra truoc mat, mat sau, vuon mai, mai don."""
from old_money import *
Z=dict(de=55.4,canh=136,hop0=176,hop1=197,tay=235,dua=181,hopd=201,dong=225)     # cao do theo mat cat (m)
def one():
    D_,W_,De=[don(sb('one-central',-1987,-261,k,0),.5) for k in('dong','tay','de')]; M,T,S,rng=moi_(D_,W_,De,seed=56); vl=M.vl
    X=vl('kinhOne','#5f88a8',8); X2=vl('kinhOne2','#486c8a',8); AM=vl('kinhAm','#c9a36a',8); KH=vl('khungOne','#b9c4cc'); TO=vl('denOne','#2b343c'); HOP=vl('hopVang','#efd090',8); LAM=vl('lamDong','#8a6a4a'); PX=vl('kinhSang','#8fb2c8',8); SA=vl('hopSang','#f0e3c2',8); NEP=vl('nepOne','#5c6468'); w=3.6
    def o(ten,H,k,kh):
        L=M.p(ten); a=w/2; L.tu((-a,0,0),(a,0,0),(a,0,H),(-a,0,H),k,.95); L.tu((-a,-.1,H-.34),(a,-.1,H-.34),(a,-.1,H),(-a,-.1,H),kh)
        for x in(-a,0): L.tu((x-.05,-.08,0),(x+.05,-.08,0),(x+.05,-.08,H),(x-.05,-.08,H),kh)
    HD=4.24; HW=3.74
    for t,k,H,kh in(('wK',X,HW,KH),('wS',PX,HW,KH),('wT',TO,HW,TO),('wH',HOP,HW,LAM),('eK',X2,HD,KH),('eS',PX,HD,KH),('eH',HOP,HD,LAM),('eT',TO,HD,TO)): o(t,H,k,kh)
    sang=lambda i,k: (i*37+k*61+(i*k)%7*13)%17==0        # vai o kinh hat den am, nhu phoi canh
    def than(P,z0,z1,H,a,mai,ky=(),r=None):
        n=max(1,round((z1-z0)/H)); h=(z1-z0)/n; f0=round(z0/H)
        thap(M,P,z0,n,h,lambda i,k,nk,f,nn,g:a+('T' if f0+f in ky else 'S' if sang(f0+f,k+i*5) else 'K'),w,mai,KH)
    # huong: u doc khoi de (tay sang dong), v ra quang truong (bac)
    q=list(W_.exterior.coords)[:-1]; A=max(q,key=lambda p:p[0]); B=(-2040.4,-247.8); d=np.array([B[0]-A[0],B[1]-A[1]]); v=d/np.linalg.norm(d); u=np.array([v[1],-v[0]]); 
    def dai(a,b,c=-90,e=90): return orient(Polygon([tuple(np.array(A)+u*s+v*t) for s,t in((a,c),(b,c),(b,e),(a,e))]))
    # ---- thap Tay: canh thap phia Calmette, than manh phia trong, khoi dinh dua ra quang truong
    lon=lambda g:orient(max(ds(g),key=lambda t:t.area)); manh=lon(W_.intersection(dai(-22.6,5))); canh_t=lon(W_.difference(dai(-22.6,5).buffer(.01)))
    than(canh_t,0,Z['canh'],HW,'w',T['CO'],(33,34)); than(manh,0,Z['tay'],HW,'w',T['LAT'],(33,34)); S.vach(canh_t.buffer(-.4),Z['canh'],Z['canh']+1.4,KH); rai_cay(M,canh_t.buffer(-1.6),34,rng,(2.4,5),Z['canh'],ten=('cay','cay2','buiCay','dua'))
    tr=manh.intersection(dai(-22.6,.0,-90,90)); vt=max((np.dot(np.array(p)-np.array(A),v) for p in manh.exterior.coords)); dinh=orient(dai(-13.5,1.9,vt-24,vt+3.4)); than(dinh,Z['hop1'],Z['tay']+.6,HW,'w',T['LAT']); S.phang(dinh,Z['hop1'],TO)
    hop=orient(dai(-10.5,6.1,vt-15,vt+2.4)); n=round((Z['hop1']-Z['hop0'])/HW); thap(M,hop,Z['hop0'],n,(Z['hop1']-Z['hop0'])/n,lambda *_:'wH',w,LAM,LAM); S.phang(hop,Z['hop0'],LAM)
    m2=orient(U([manh,dinh])); S.vach(m2.buffer(-.3),Z['tay'],Z['tay']+4.6,X); S.khoi(manh.buffer(-6),Z['tay'],Z['tay']+3.4,TO)
    # ---- thap Dong: phan tren dua vao trong 9 m, hop kinh sang o goc
    e=list(D_.exterior.coords)[:-1]; P1,P2=np.array(min(e,key=lambda p:p[1])),np.array((-1989.9,-231.3)); t=(P2-P1)/np.linalg.norm(P2-P1); nn=np.array([-t[1],t[0]]); nn=nn if nn[0]<0 else -nn; L_=np.linalg.norm(P2-P1)
    than(D_,0,Z['dong'],HD,'e',T['LAT'],(23,24)); dua=orient(Polygon([tuple(P1+t*1.5-nn*3),tuple(P1+t*1.5+nn*9),tuple(P2+nn*9),tuple(P2-nn*3)])); than(dua,Z['hopd'],Z['dong'],HD,'e',T['LAT']); S.phang(dua,Z['hopd'],TO)
    hd=orient(Polygon([tuple(P1+t*(L_-15)-nn*4),tuple(P1+t*(L_-15)+nn*10.6),tuple(P2+t*3+nn*10.6),tuple(P2+t*3-nn*4)])); n=round((Z['hopd']-Z['dua'])/HD); thap(M,hd,Z['dua'],n,(Z['hopd']-Z['dua'])/n,lambda *_:'eH',w,LAM,LAM); S.phang(hd,Z['dua'],LAM)
    du_=orient(U([D_,dua])); S.vach(du_.buffer(-.3),Z['dong'],Z['dong']+5,X2); rai_cay(M,dua.buffer(-1.5),8,rng,(2,3.6),Z['dong'],ten=('buiCay','cay')); S.khoi(D_.buffer(-5),Z['dong'],Z['dong']+3.6,TO)
    # ---- khoi de: hop kinh trang van duc phia quang truong, lam dung phia pho
    G=orient(De.difference(U([D_,W_]).buffer(-.6)).buffer(-.05)); G=orient(max(ds(G),key=lambda a:a.area)); H=Z['de']/8; o('dK',H,vl('kinhDe','#7f97a6',8),KH); o('dA',H,AM,LAM); thap(M,De.buffer(-.35,join_style=2),0,8,H,lambda i,k,nk,f,nn,g:'dA' if f<2 else 'dK',w,T['LAT'],KH)
    san_vuon(M,De.buffer(-.35),Z['de'],T,rng,U([D_,W_]).buffer(1),60); c=G.centroid; hb_=cn_(c.x+4,c.y-8,26,7,33); ho(M,orient(hb_.intersection(De.buffer(-3).difference(U([D_,W_]).buffer(2)))),Z['de']+.1,T['TRANG'],T['NUOC'])
    F0,F1=np.array((-2034.5,-242.9)),np.array((-1985.5,-220.9)); f=(F1-F0)/np.linalg.norm(F1-F0); g=np.array([-f[1],f[0]]); g=g if g[1]>0 else -g; Lf=np.linalg.norm(F1-F0); q_=lambda a,b:tuple(F0+f*a+g*b)
    kinh=orient(Polygon([q_(1.2,-6),q_(Lf-1,-6),q_(Lf-1,2.6),q_(1.2,2.6)])); S.khoi(kinh,9,50,SA,KH); S.phang(kinh,9,LAM); R=np.random.default_rng(9)
    ga=math.atan2(f[1],f[0])
    for a in np.arange(2.2,Lf-1.6,1.25):        # hoa van khung chu nhat, nhip ngau nhien
        z=10
        while z<48: hh=R.uniform(2,6.5); S.hop(*q_(a,2.72),z,.16,.14,min(hh,49-z),NEP,ga); z+=hh+R.uniform(.5,2.4)
    for z in np.arange(12,50,3.1): a=R.uniform(1.5,Lf*.5); b=R.uniform(4,Lf*.48); S.hop(*q_(a+b/2,2.72),z,b,.14,.18,NEP,ga)
    for P,n0 in((W_,26),(D_,20)):             # lam dung chan thap
        for A_,B_,l,a in canh(P,8):
            for s_ in np.arange(1,l-.5,2.1): S.hop(A_[0]+math.cos(a)*s_+math.sin(a)*.45,A_[1]+math.sin(a)*s_-math.cos(a)*.45,.2,.22,.7,n0,KH,a)
    # ---- mai don hinh song gay cua sanh khach san, truoc hop kinh
    for a in np.arange(0,Lf+.1,2.6):
        pr=[(2.2,8.6),(5.2,7.4),(7.2,8.9),(9.6,7.7),(12.4,9.4)]; K=[(*q_(a,b),z) for b,z in pr]; [S.ong([K[j],K[j+1]],.2,LAM,4) for j in range(4)]
    for b,z in((2.2,8.6),(5.2,7.4),(7.2,8.9),(9.6,7.7),(12.4,9.4)): S.ong([(*q_(-1,b),z+.12),(*q_(Lf+1,b),z+.12)],.16,LAM,4)
    for a in(1,Lf/2,Lf-1): S.hop(*q_(a,9.6),0,.5,.5,7.6,LAM,ga)
    lo_=lo((-2072,-250),(-1932,-188),(-1900,-222),(-2018,-335),(-2036,-318)); quanh(M,T,S,lo_,U([De,Polygon([q_(-2,0),q_(Lf+2,0),q_(Lf+2,14),q_(-2,14)])]),rng,40,3); bong_ng(M,lo_.difference(De.buffer(2)),26,rng); return M,dict(d=D_,w=W_,de=De,manh=m2,canh=canh_t,z=(Z['dong']+5,Z['tay']+4.6))
