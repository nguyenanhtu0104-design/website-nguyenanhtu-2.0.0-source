"""Cau Thu Thiem 3, theo phuong an nghien cuu (chua phe duyet). Goi tu bo_song.py tt3.
Huong tuyen: Tu chi dinh 31/12/2026, tu duong Ton Dan (Quan 4 cu) sang con duong ngan khu 2B va 2C; tim duong do tren anh ve tinh. Hinh dang: phoi canh phuong an cau day vang mot thap chu A, 6 lan.
Uoc tinh: cao do, chieu cao thap, vi tri thap tren song, cho tiep dat, nhanh len tu Nguyen Tat Thanh."""
from bo_song import *
TIM=[(-1012,-1326),(-990,-1262),(-958,-1192),(-912,-1112),(-855,-1058),(-760,-978),(-650,-885),(-538,-794),(-427,-704),(-388,-673),(-286,-584),(-189,-498),(-122,-444),(-45,-408),(66,-392)]
RONG=13
def tuyen(n=260):
    P=cong(TIM,900,s=60); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.linspace(0,d[-1],n); P=np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]
    g=lambda x:float(np.interp(x,P[:,0],s)); mx=[0,g(-912)-12,g(-905)+18,g(-720),g(-560),g(-400),g(-190),g(66)-25,d[-1]]; mz=[.2,7.8,9,14.5,14.8,12.2,8.2,.3,.15]
    from scipy.interpolate import PchipInterpolator
    return np.c_[P,PchipInterpolator(mx,mz)(s)],s,g
def hanh_lang(r=17): P,_,_=tuyen(); return LineString(P[:,:2]).buffer(r,cap_style=2)
def cau_tt3():
    P,s,g=tuyen(); Lt=s[-1]; M,T,S,rng=mo((-470,-850),.03); TR=T['TRANG']; at=lambda x:g(x)/Lt
    S.phang(hanh_lang(19).intersection(U([lo((-1100,-1400),(-880,-1400),(-770,-1010),(-960,-1010)),lo((-190,-560),(120,-560),(120,-330),(-190,-330))])),.05,T['NHUA'])      # duong hien huu mo rong hai dau cau
    dat=P[:,2]<4.5; day=np.where(dat,P[:,2]+.25,2.3)
    for a,b in((.5,RONG),(-RONG,-.5)):
        dam(S,P,a,b,day,T['NHUA'],T['BT']); [lan_can(S,P,o,T['BT'],.85) for o in(a,b)]; sg=1 if a>0 else -1; [vach_ke(S,P,sg*o,T['VACH']) for o in(4.1,7.6)]; dam(S,P+[0,0,.3],min(sg*10.9,sg*RONG),max(sg*10.9,sg*RONG),.35,T['LAT'],T['BT']); lan_can(S,P+[0,0,.3],sg*RONG,T['LAN'])
    # ---- thap chu A giua song, lech ve phia Quan 4
    qt_=at(-640); p,a,_=tai(P,qt_); nx,ny=-math.sin(a),math.cos(a); ZT=108; f=lambda o,z:(p[0]+nx*o,p[1]+ny*o,z); chan=lambda z:21-(21-1.6)*max(0,z-2)/(ZT-2)
    S.khoi(cn_(p[0],p[1],15,56,math.degrees(a)),-1.5,2.6,T['BT'])
    for sg in(-1,1): S.ong([f(sg*chan(z),z) for z in(1,14,40,70,96,ZT)],[3.1,2.8,2.4,2.1,1.9,1.6],TR,8)
    S.ong([f(-chan(12),p[2]-3.4),f(chan(12),p[2]-3.4)],1.7,TR,8); S.ong([f(0,88),f(0,ZT+5)],[2.6,1.5],TR,8); S.ong([f(-chan(72),72),f(chan(72),72)],1.1,TR,6)
    for i in range(15):          # day vang hai mat phang
        zc=78+i*2
        for dau,buoc in((1,12.4),(-1,8.3)):
            q=qt_+dau*(16+i*buoc)/Lt; c,b_,_=tai(P,q)
            for sg in(-1,1): S.ong([f(sg*max(.9,chan(zc)-1),zc),(c[0]-math.sin(b_)*sg*(RONG-.5),c[1]+math.cos(b_)*sg*(RONG-.5),c[2]+.4)],.16,TR,3)
    # ---- tru
    q=.0; x_tr=(g(-905)+18+8,)
    for m in list(np.arange(g(-905)+26,g(-748),38))+[g(-748),g(-448)]+list(np.arange(g(-448)+42,g(66)-110,40)):
        c,b_,_=tai(P,m/Lt); h=c[2]-2.3
        if any(abs(m-k)<17 for k in(g(-193),)): m+=20; c,b_,_=tai(P,m/Lt); h=c[2]-2.3
        if h<2: continue
        for o in(-7.5,7.5): S.hop(c[0]-math.sin(b_)*o,c[1]+math.cos(b_)*o,-1,2.2,3.6,h+1,T['BT'],b_)
        S.hop(c[0],c[1],h-1.2,2.6,24,1.3,T['BT'],b_)
    # ---- nhanh len tu duong Nguyen Tat Thanh, ben trai theo huong sang Thu Thiem
    i0,i1=[int(np.searchsorted(s,g(x))) for x in(-868,-742)]; Q=P[i0:i1+1].copy(); N=phap(P)[i0:i1+1]; t=np.linspace(0,1,len(Q)); Q[:,:2]+=N*(RONG+5.2-4.6*np.clip((t-.72)/.28,0,1)**1.6)[:,None]; Q[:,2]=.15+(Q[-1,2]-.15)*(t*t*(3-2*t)); dam(S,Q,-3.6,3.6,np.where(Q[:,2]<4.5,Q[:,2]+.25,1.7),T['NHUA'],T['BT']); [lan_can(S,Q,o,T['BT'],.85) for o in(-3.6,3.6)]
    for k in(.62,.82): c,b_,_=tai(Q,k); S.hop(c[0],c[1],-1,2,3,c[2]-.8,T['BT'],b_)
    xe_den(M,P,(-9.4,-5.8,-2.4,2.4,5.8,9.4),36,(-RONG+.5,RONG-.5),58,rng); return M
