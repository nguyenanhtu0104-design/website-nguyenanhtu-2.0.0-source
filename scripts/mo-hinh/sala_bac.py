"""Cac khoi con lai cua khu do thi Sala, dung 01/01/2027 THEO PHOI CANH, CHUA XAY: bac() cac lo cao tang Bac Sala, thap doi van phong, to hop benh vien; mct() ba khoi de co thap doc dai lo Mai Chi Tho.
Nguon nhu sala_ben.py (phoi canh 01, 03 trong bai Sala). Moi lo ep bon goc vao dung lo dat tren anh ve tinh (bp: diem anh ghep 0,5 m, goc 11880250, 1207450), vi khop chung mot phep lech toi 20 m o Bac Sala.
Uoc tinh: moi chieu cao, so tang; giai tu goc may phoi canh dem roi nhan khoang 0,72 (suy tu Savila, day can ho, thap cong). Cong nang lay theo so do vi tri trong bai; lo nao khong ro thi goi la lo cao tang.
Khong dung cung thieu nhi: phoi canh Sala dat no o goc dang co nha hat tren sa ban."""
from sala_ben import *
from metropole import mai_ky
def bp(x,y): return _q0(x-1300,y-400)
def _q0(u,v): return mer(11880900+u*.5,1207250-v*.5)
class Lo:
    """lo dat: anh xa phoi canh -> that theo bon goc"""
    def __init__(s,A,B):
        M,b=[],[]
        for (x,y),(u,v) in zip(A,B): M+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; b+=[u,v]
        s.h=np.linalg.solve(np.array(M,float),np.array(b,float)); s.B=dg_([bp(*q) for q in B])
    def __call__(s,x,y): h=s.h; d=h[6]*x+h[7]*y+1; return bp((h[0]*x+h[1]*y+h[2])/d,(h[3]*x+h[4]*y+h[5])/d)
    def p(s,*V): return dg_([s(*v) for v in V])
    def r(s,x0,y0,x1,y1): return s.p((x0,y0),(x1,y0),(x1,y1),(x0,y1))
    def vat(s,x0,y0,x1,y1,c,d=None): d=d or c; return s.p((x0+c,y0),(x1-c,y0),(x1,y0+d),(x1,y1-d),(x1-c,y1),(x0+c,y1),(x0,y1-d),(x0,y0+d))
H=3.5; WM=4.2
def bo_mat(M,T):
    """mat dung chung"""
    vl=M.vl; a=WM/2; LA=T['LAN']; TR=vl('trangSB','#e6e5e0'); K=vl('kinhSB','#4f7186',8); K2=vl('kinhSBdam','#2c3c48',8); KL=vl('kinhLuc','#3e5d5c',8); AM=vl('kinhAm','#c9a36a',8); VG=vl('daiVang','#d9b04e',8); DEN=vl('xamSB','#5d6166'); KT_=vl('kinhThapSB','#57738a',8); GO_=vl('gioThapSB','#a3aab0'); BE=vl('beSB','#cdbfa8'); DO=vl('dongSB','#8d6a50'); LU=vl('lucSB','#566a5f')
    m=mot(M,'sG'); tam_(m,WM,0,4.8,AM,.9,.6); m.hop(-a,.1,0,.6,.8,4.8,TR); m.hop(0,-.15,4.1,WM,1,.7,TR,day=True)
    m=mot(M,'sP'); tam_(m,WM,0,4.8,K); m.hop(0,-.15,4,WM,.5,.8,TR,day=True); [tam_(m,WM,0,4,DEN,-.1,.95,x-.05,x+.05) for x in(-a,-a/3,a/3)]
    m=mot(M,'sK'); tam_(m,WM,0,H,K); m.hop(0,-.2,-.2,WM,.6,.4,TR,day=True); [tam_(m,WM,.2,H-.2,TR,-.06,.9,x-.05,x+.05) for x in(-a,0)]
    m=mot(M,'sK2'); tam_(m,WM,0,H,K,.9,.7); m.hop(0,-.15,-.2,WM,1.9,.4,TR,day=True); m.tu((-a,-1,.2),(a,-1,.2),(a,-1,1.2),(-a,-1,1.2),LA); tam_(m,WM,0,H,TR,-.3,.9,-a,-a+.25)
    m=mot(M,'sT'); tam_(m,WM,0,H,KT_); tam_(m,WM,H-.75,H,GO_,-.07); [tam_(m,WM,0,H,GO_,-.2,.95,x-.08,x+.08) for x in(-a,0)]
    m=mot(M,'sT2'); tam_(m,WM,0,H,K2); tam_(m,WM,H-.8,H,TR,-.12); [tam_(m,WM,0,H,GO_,-.2,.95,x-.08,x+.08) for x in(-a,0)]
    m=mot(M,'sV'); tam_(m,WM,0,H,VG); [tam_(m,WM,0,H,DEN,-.1,.95,x-.06,x+.06) for x in(-a,0)]
    m=mot(M,'sB'); tam_(m,WM,0,H,BE); tam_(m,WM,.35,2.9,K2,-.03,.9,-a*.75,a*.75); m.hop(-a,-.15,0,.55,.6,H,BE)
    m=mot(M,'sB2'); tam_(m,WM,0,H,K2,.8,.7); m.hop(0,-.15,-.15,WM,1.7,.35,BE,day=True); m.tu((-a,-.92,.2),(a,-.92,.2),(a,-.92,1.15),(-a,-.92,1.15),LA); tam_(m,WM,0,H,DO,-.2,.9,-a,-a+.4)
    m=mot(M,'sB3'); tam_(m,WM,0,H,BE); [tam_(m,WM,.6,2.8,K2,-.03,.9,x-.7,x+.7) for x in(-a*.5,a*.5)]
    m=mot(M,'sL'); tam_(m,WM,0,H,KL,.9,.7); m.hop(0,-.2,-.15,WM,1.8,.34,TR,day=True); m.tu((-a,-1.05,.2),(a,-1.05,.2),(a,-1.05,1.15),(-a,-1.05,1.15),LA); m.hop(-a,-.5,0,.3,1,H,TR)
    m=mot(M,'sL2'); tam_(m,WM,0,H,KL); tam_(m,WM,H-.5,H,LU,-.06); [tam_(m,WM,0,H,TR,-.14,.95,x-.1,x+.1) for x in(-a,a*.2)]
    NV=vl('xanhDenSB','#2a3a4e'); KN=vl('kinhSBn','#5b819b',8); KN2=vl('kinhSBn2','#8fb0c0',8); KEM=vl('kemSB','#ddd2bd'); LAM=vl('lanCanLam','#5f9db5',8)
    m=mot(M,'sN'); tam_(m,WM,0,H,KN); m.hop(0,-.16,-.42,WM,.34,.92,NV); m.hop(-a+.5,-.14,.5,1,.3,H-.9,NV)
    m=mot(M,'sN1'); tam_(m,WM,0,H,KN2); m.hop(0,-.16,-.42,WM,.34,.92,NV); [tam_(m,WM,.5,H-.4,NV,-.06,.9,x-.06,x+.06) for x in(-a,a*.4)]
    m=mot(M,'sN2'); tam_(m,WM,0,H,KN2,.9,.7); m.hop(0,-.16,-.42,WM,1.6,.5,NV); m.tu((-a,-.9,.1),(a,-.9,.1),(a,-.9,1.15),(-a,-.9,1.15),LAM); m.hop(-a,-.3,0,.3,1,H,NV)
    m=mot(M,'sY'); tam_(m,WM,0,H,KN2,.6,.8); m.hop(0,-.2,-.4,WM,2.4,.75,KEM,day=True); [tam_(m,WM,.35,H-.4,TR,.52,.9,x-.06,x+.06) for x in(-a,0)]
    m=mot(M,'sY2'); tam_(m,WM,0,H,K2,.9,.7); m.hop(0,-.2,-.4,WM,3,.75,KEM,day=True); m.tu((-a,-1.6,.35),(a,-1.6,.35),(a,-1.6,1.3),(-a,-1.6,1.3),LA)
    return dict(NV=NV,KEM=KEM,TR=TR,K=K,K2=K2,KL=KL,AM=AM,VG=VG,DEN=DEN,BE=BE,DO=DO,LU=LU,XM=vl('xanhMaiSB','#7f9f52'),GLS=vl('kinhGiengTroi','#b9cdd3',8),DL=vl('maiLucDam','#45605a'))
def nen_lo(S,T,L,tru=None,xanh=True):
    B=L.B; S.phang(B,.07,T['LAT']); c=B.buffer(-5); c=c.difference(tru.buffer(3)) if tru is not None else c
    if xanh: S.phang(c,.1,T['CO'])
    return c
def dinh(S,M,T,P,z,rng,mat,mat2,cao=3.6,n=8):
    S.vach(P.buffer(.15,join_style=2),z-.3,z+1.4,mat); S.vach(trong(P,.25),z,z+1.4,mat,.8); S.phang(P.buffer(.15,join_style=2).difference(trong(P,.25)),z+1.4,mat); q=trong(P,3.4); S.khoi(q,z,z+cao,mat2,T['MAI']); mai_ky(S,M,q,z+cao,rng,T['XAM'],mat,n,(.6,1.6))
def thanh_thap(M,S,T,C,P,z,n,kieu,rng,dai=None):
    bo={'K':('sK','sK2','sK'),'T':('sT','sT','sT2'),'B':('sB','sB2','sB3'),'L':('sL','sL2','sL'),'N':('sN','sN1','sN2'),'Y':('sY','sY','sY2')}[kieu]
    def ch(i,k,nk,f,nn,g):
        if dai and f in dai: return 'sV'
        if kieu=='T': return bo[2] if f%9==8 else bo[0]
        if kieu=='N': return bo[2] if nk>5 and k%6 in(2,3) else bo[1] if k%3 or nk<3 else bo[0]
        if kieu=='Y': return bo[2] if f>n-4 or f in(5,6) else bo[0]
        if nk<=3: return bo[2] if kieu=='B' else bo[1] if kieu=='L' else bo[0]
        return bo[1] if k%4 in(1,2) else bo[0]
    thap(M,P,z,n,H,ch,WM,T['LAT'],None); return z+n*H
def tron_goc(P,r=6): q=P.buffer(-r,join_style=2).buffer(r,quad_segs=4); return orient(q)
def vuon_mai(M,S,T,P,z,rng,n=40):
    v=P.buffer(-.9).difference(P.buffer(-4)); S.phang(v,z+.12,T['CO']); rai_cay(M,v,n,rng,(1.5,4),z+.1,ten=('buiCay','cay','cay2'))
def khoi_thap(M,S,T,C,P,nt,rng,h=4.8,mai=None,song=0):
    thap(M,P,0,1,4.8,lambda *_:'sG',WM,None); nt>1 and thap(M,P,4.8,nt-1,4.8,lambda *_:'sP',WM,None); z=nt*4.8; dai_=ngoai(P,.4); S.khoi(dai_,z,z+.7,C['TR'],C['TR']); S.phang(dai_,z,C['TR'],.6); S.phang(trong(P,.9),z+.74,mai if mai is not None else C['XM']); S.vach(P,z+.7,z+1.7,T['LAN'])
    if song:
        e=max(canh(P.minimum_rotated_rectangle),key=lambda t:t[2]); c=P.centroid; wd=P.area/e[2]
        for u in np.linspace(-.36,.36,song): S.hop(c.x+math.cos(e[3])*e[2]*u,c.y+math.sin(e[3])*e[2]*u,z+.74,e[2]/song*.5,wd*.72,1.3,C['TR'],e[3])
    return z+.7
def gieng(S,T,C,P,z,h=2.6):
    e=max(canh(P.minimum_rotated_rectangle),key=lambda t:t[2]); c=P.centroid; n=max(3,int(e[2]/4.2)); dx,dy=math.cos(e[3]),math.sin(e[3])
    for i in range(n+1): u=(i/n-.5)*e[2]; q=LineString([(c.x+dx*u-dy*60,c.y+dy*u+dx*60),(c.x+dx*u+dy*60,c.y+dy*u-dx*60)]).buffer(.22,cap_style=2).intersection(P); q.area>.3 and S.phang(q,z+h+.05,C['TR'])
    S.khoi(P,z,z+h,C['GLS'],C['GLS']); S.vach(P.buffer(.12,join_style=2),z+h-.3,z+h+.1,C['TR'])
def dao(M,S,T,L,V,rng,n,z=.1): rai_cay(M,V,n,rng,(3,7) if z<1 else (1.5,4),z,ten=('cay','cay2','buiCay','cay') if z<1 else ('cay','buiCay','cay2'))
# ================================================================ BAC SALA
def lo_bac():
    return dict(A=Lo(((775,215),(927,215),(927,322),(800,322)),((537,1570),(808,1437),(875,1600),(625,1700))),
     B=Lo(((941,215),(1075,215),(1075,322),(941,322)),((835,1393),(1055,1297),(1135,1440),(895,1540))),
     C=Lo(((1092,215),(1225,215),(1225,322),(1092,322)),((1098,1265),(1312,1165),(1405,1310),(1185,1420))),
     D=Lo(((1239,215),(1363,215),(1363,322),(1239,322)),((1355,1130),(1570,1028),(1640,1160),(1410,1285))),
     G=Lo(((1239,132),(1363,132),(1363,200),(1239,200)),((1330,925),(1500,885),(1545,990),(1318,1095))),
     V=Lo(((1378,110),(1530,110),(1648,318),(1378,318)),((1525,862),(1830,705),(2150,905),(1665,1128))))
def bac(ks):
    Q={k:v for k,v in lo_bac().items() if k in ks}; M,T,S,rng=moi(*[q.B for q in Q.values()],seed=95); bo_(M,T); C=bo_mat(M,T); TR=C['TR']; o={}
    # A, D: hai thap tam song song, de dai sat dai lo
    for k,(r1,r2,br),kieu,n1,n2,px in(('A',((790,230,910,248),(801,256,912,281),(803,290,914,304)),'N',26,25,(835,865)),('D',((1250,233,1349,251),(1254,259,1349,283),(1254,291,1349,305)),'N',25,24,(1287,1315))):
        if k not in Q: continue
        L=Q[k]; P1,P2,B=L.r(*r1),L.r(*r2),L.r(*br); D=U([P1,P2,B]); v=nen_lo(S,T,L,D); dao(M,S,T,L,v,rng,46)
        for P,n in((P1,n1),(P2,n2)): thap(M,P,0,1,5,lambda *_:'sG',WM,None); z=thanh_thap(M,S,T,C,P,5,n,kieu,rng); o.setdefault(k,[]).append((P,z))
        z1,z2=o[k][0][1],o[k][1][1]; ho(M,L.r(px[0],r1[1]+3,px[1],r1[3]-3),z1+.1,TR,T['NUOC']); m1=C['DO'] if k=='A' else C['DL']; vuon_mai(M,S,T,P1,z1,rng); vuon_mai(M,S,T,P2,z2,rng)
        for x0,x1 in((r1[0]+2,px[0]-5),(px[1]+5,r1[2]-2)): q=L.r(x0,r1[1]+3,x1,r1[3]-3); S.khoi(q,z1,z1+3.4,TR,m1); mai_ky(S,M,q,z1+3.4,rng,T['XAM'],TR,5,(.5,1.4))
        S.vach(P1.buffer(.12),z1-.3,z1+1.2,TR); S.vach(trong(P1,.25),z1,z1+1.2,TR,.8); w=(r2[2]-r2[0])*.17
        for x0,x1,h in((r2[0]+1,r2[0]+w,7),(r2[2]-w,r2[2]-1,7),(r2[0]+w+2,r2[2]-w-2,3.2)): q=L.r(x0,r2[1]+2,x1,r2[3]-2); S.khoi(q,z2,z2+h,C['NV'],m1); mai_ky(S,M,q,z2+h,rng,T['XAM'],TR,5,(.5,1.4))
        S.vach(P2.buffer(.12),z2-.3,z2+1.2,TR); S.vach(trong(P2,.25),z2,z2+1.2,TR,.8); zb=khoi_thap(M,S,T,C,B,2,rng); gieng(S,T,C,trong(B,4.5),zb,1.2)
    # B, C: thap doi van phong, de kinh doc dai lo
    for k,(x0,x1),(u0,u1),(s0,s1) in(('B',(1004,1053),(953,1066),(953,1000)),('C',(1117,1168),(1101,1218),(1172,1212))):
        if k not in Q: continue
        L=Q[k]; P=tron_goc(L.vat(x0,229,x1,281,5,5)); B=L.r(u0,287,u1,307); D=U([P,B]); v=nen_lo(S,T,L,D); dao(M,S,T,L,v,rng,40); thap(M,P,0,2,5.2,lambda i,kk,nk,f,nn,g:'sP' if f else 'sG',WM,None); z=thanh_thap(M,S,T,C,P,10.4,33,'T',rng,(18,19)); S.vach(P.buffer(.15),z-.2,z+4.6,C['K2']); S.vach(trong(P,.3),z,z+4.6,C['DEN'],.7); S.phang(P.buffer(.15).difference(trong(P,.3)),z+4.6,C['DEN']); vuon_mai(M,S,T,P.buffer(-.4),z,rng,50); q=trong(P,5.5); S.khoi(q,z,z+3.6,C['DEN'],T['MAI']); mai_ky(S,M,q,z+3.6,rng,T['XAM'],TR,14,(.8,2)); o[k]=[(P,z+4.6)]
        zb=khoi_thap(M,S,T,C,B,2,rng); gieng(S,T,C,L.r(u0+8,289.5,u1-8,296),zb,1.4)
        for i in range(6): S.khoi(L.r(s0,256+i*3.2,s1,272.5),i*.55,(i+1)*.55,T['DA'],T['DA'])
    # G: thap tam ba mau mai, vuon phia nam
    if 'G' in Q:
        L=Q['G']; P=L.r(1254,145,1348,166); v=nen_lo(S,T,L,P); dao(M,S,T,L,v,rng,46); thap(M,P,0,1,5,lambda *_:'sG',WM,None); z=thanh_thap(M,S,T,C,P,5,21,'N',rng); S.vach(P.buffer(.12),z-.3,z+1.2,TR); S.vach(trong(P,.25),z,z+1.2,TR,.8)
        for x0,x1,m_ in((1257,1273,C['XM']),(1275,1284,TR),(1313,1322,TR),(1324,1345,C['XM'])): S.khoi(L.r(x0,148,x1,163),z,z+3.6,C['NV'],m_)
        vuon_mai(M,S,T,P,z,rng,30); ho(M,L.r(1290,150,1309,161),z+.1,TR,T['NUOC']); o['G']=[(P,z+3.6)]
    # V: to hop benh vien, hai thap truc giua, canh thap mai xanh, nha phu
    if 'V' in Q:
        L=Q['V']; KS=[L.r(*b) for b in((1453,160,1549,201),(1453,212,1549,259))]; TT=[L.r(*b) for b in((1457,166,1489,195),(1513,166,1545,195),(1457,218,1489,250),(1513,218,1545,250))]; NP=[L.r(*b) for b in((1388,161,1415,200),(1388,214,1415,259),(1393,276,1438,302),(1453,276,1498,302),(1513,276,1560,302))]; D=U(KS+NP)
        S.phang(L.B,.07,vl_(M,'nhuaSB','#62625f')); XA=[L.r(*b) for b in((1384,155,1441,204),(1449,155,1555,204),(1384,210,1441,263),(1449,210,1555,263),(1388,271,1441,312),(1449,271,1500,312),(1508,271,1642,312))]+[L.p((1563,156),(1600,203),(1563,203)),L.p((1563,211),(1612,211),(1634,263),(1563,263)),L.p((1386,146),(1400,128),(1508,116),(1545,148))]
        for P in XA: P=lon_(P.intersection(L.B.buffer(-3)).buffer(-3).buffer(3)); S.phang(P,.12,T['LAT']); g=P.buffer(-1.6).difference(D.buffer(2.5)); S.phang(g,.16,T['CO']); dao(M,S,T,L,g,rng,min(34,int(g.area/90)))
        for P in KS: zb=khoi_thap(M,S,T,C,P,3,rng); v=trong(P,1.2).difference(U(TT).buffer(1.5)); S.phang(v,zb+.06,T['LAT']); g=P.buffer(-1.2).difference(P.buffer(-4)).difference(U(TT).buffer(1)); S.phang(g,zb+.12,T['CO']); rai_cay(M,g,40,rng,(2,4.5),zb,ten=('cay','buiCay','cay','cay2'))
        for i,P in enumerate(TT):
            P=tron_goc(P,1.5); z=thanh_thap(M,S,T,C,P,15.1,14-(i%2),'Y',rng); S.khoi(ngoai(P,1.1),z-.4,z+.35,C['KEM'],C['KEM']); S.phang(ngoai(P,1.1),z-.4,C['KEM'],.6); vuon_mai(M,S,T,ngoai(P,.6),z+.3,rng,36); S.khoi(trong(P,7),z,z+3.6,C['KEM'],C['DL']); o.setdefault('V',[]).append((P,z+3.6))
        for P in NP: zb=khoi_thap(M,S,T,C,P,2,rng); vuon_mai(M,S,T,P,zb,rng,26); q=trong(P,7); S.khoi(q,zb,zb+3.2,C['K'],C['TR'])
    o['lo']={k:q.B for k,q in Q.items()}; return M,o
def vl_(M,t,c): return M.vl(t,c)
# ================================================================ DOC MAI CHI THO
def mct():
    Q=(Lo(((785,402),(1075,402),(1075,505),(785,505)),((752,1885),(1220,1650),(1295,1790),(785,2055))),Lo(((1092,402),(1300,402),(1300,505),(1092,505)),((1262,1625),(1655,1425),(1710,1565),(1340,1765))),Lo(((1380,412),(1545,412),(1545,497),(1380,497)),((1790,1350),(2078,1172),(2140,1318),(1868,1482))))
    M,T,S,rng=moi(*[q.B for q in Q],seed=97); bo_(M,T); C=bo_mat(M,T); TR=C['TR']; ZP=5*4.8+.7; o=dict(de=[],t=[])
    BT=((Q[0],(792,412,1066,494),[((804,421),(866,421),(866,440),(823,440),(823,482),(804,482)),((912,421),(961,421),(961,441),(912,441))],(1012,423,1065,468),[(826,443,1006,460),(918,460,948,482)],(18,19)),
        (Q[1],(1099,412,1297,494),[((1192,422),(1296,422),(1296,462),(1278,462),(1278,441),(1192,441))],(1102,423,1155,468),[(1164,444,1270,461),(1203,461,1231,483)],(18,20)),
        (Q[2],(1385,414,1543,495),[((1391,423),(1442,423),(1442,442),(1411,442),(1411,466),(1391,466)),((1468,423),(1518,423),(1518,442),(1468,442))],None,[(1413,445,1540,462),(1478,462,1508,484)],(18,20)))
    for i,(L,pd,tt,bg,gt,dd) in enumerate(BT):
        P=L.r(*pd); S.phang(L.B,.07,T['LAT']); TH=[L.p(*q) for q in tt]; BG=tron_goc(L.vat(*bg,9,9),7) if bg else None; KH=TH+([BG] if BG else []); thap(M,P,0,1,4.8,lambda *_:'sG',WM,None); thap(M,P,4.8,4,4.8,lambda *_:'sP',WM,None); S.khoi(ngoai(P,.5),ZP-.7,ZP,TR,TR); S.phang(ngoai(P,.5),ZP-.7,TR,.6); S.vach(P,ZP,ZP+1.1,T['LAN']); o['de'].append(P)
        G=[L.r(*b) for b in gt]; bac_=L.r(pd[0]+3,pd[1]+3,pd[2]-3,pd[1]+30); nam=L.r(pd[0]+3,464,pd[2]-3,pd[3]-3); dc=U(KH+G); S.phang(trong(P,.8),ZP+.03,T['LAT']); S.phang(bac_.difference(dc.buffer(1)),ZP+.08,C['XM']); v=nam.difference(dc.buffer(1.2)); S.phang(v,ZP+.08,T['CO']); rai_cay(M,v,60,rng,(1.6,5),ZP,ten=('cay','buiCay','cay2','cay')); [gieng(S,T,C,q,ZP,3.2) for q in G]
        for j,q in enumerate(TH): n=((12,12),(13,),(16,16))[i][j]; z=thanh_thap(M,S,T,C,q,ZP,n,'K',rng); dinh(S,M,T,q,z,rng,TR,TR); vuon_mai(M,S,T,q,z,rng,30); o['t'].append((q,z+3.6))
        if BG: z=thanh_thap(M,S,T,C,BG,ZP,18,'T',rng,(8,9)); dinh(S,M,T,BG,z,rng,C['DEN'],C['DEN'],5,10); vuon_mai(M,S,T,BG,z,rng,30); o['t'].append((BG,z+5))
        for y in(404,500): viahe(M,LineString([L(x,y) for x in np.linspace(pd[0]+4,pd[2]-4,10)]),10,rng,P.buffer(2))
    # quang truong giua hai khoi de
    qt=dg_([bp(*q) for q in((1665,1422),(1762,1372),(1798,1520),(1722,1556))]); S.phang(qt,.08,T['LAT']); tron=Point(qt.centroid).buffer(7); S.phang(orient(tron),.14,T['NUOC']); S.vach(orient(tron.buffer(.5)),0,.5,TR); g=qt.buffer(-5).difference(tron.buffer(6)); S.phang(g.difference(LineString([bp(1715,1400),bp(1758,1535)]).buffer(6)),.12,T['CO']); rai_cay(M,g,40,rng,(3,7)); o['qt']=qt; return M,o
