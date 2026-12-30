"""Mat bang tung tang Orchard Hill, Heights, Grand. Cach dung: python3 sycamore.py thu_muc_ban_ve (h1.png, h2.png, heights-tang.jpg, L04..L24.pdf, grand-05.jpg, grand-06.jpg)"""
import sys; from chung import *
import fitz
SRC=sys.argv[1]; mo=lambda f:Image.open(os.path.join(SRC,f)).convert('RGB'); MH=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mo-hinh'); L=lambda m:'Căn hộ 1PN' if m[0]=='1' else 'Duplex' if 'DUP' in m else 'Penthouse' if m[:2]=='PH' else f'{m[0]}PN'
LOAI=lambda m:'DUP' if 'DUP' in m else 'PH' if m[:2]=='PH' else m[0]+'PN'
TEN={'1PN':'1 phòng ngủ','2PN':'2 phòng ngủ','3PN':'3 phòng ngủ','DUP':'Duplex','PH':'Penthouse'}
NG='Mã căn, diện tích và mặt bằng theo bản vẽ tầng của CapitaLand. Số căn, tầng có thể được điều chỉnh theo phê duyệt.'
def hill():
    J=json.load(open(MH+'/orchard-hill.json')); D=DuAn('orchard-hill',(-647.4,1893.2),52.9,12.5)
    h={'h1':lambda x,y:(-90.4+(x*.3-196)*.0797,21.6+(y*.3-857)*.0797),'h2':lambda x,y:(12.3+(x*.3-168)*.0704,-24.3+(y*.3-333)*.0704)}
    n={'h1':lambda X,Y:(((X+90.4)/.0797+196)/.3,((Y-21.6)/.0797+857)/.3),'h2':lambda X,Y:(((X-12.3)/.0704+168)/.3,((Y+24.3)/.0704+333)/.3)}
    A,B=mo('h1.png'),mo('h2.png'); V={k:[h[k](x+J[k]['x0'],y+J[k]['y0']) for x,y in J[k]['v']] for k in h}
    from shapely.geometry import Polygon
    C={k:list(Polygon(V[k]).buffer(.45,join_style=2).exterior.coords) for k in h}
    T1='''01 798 850 2BR_C 82.14 93.19|02 615 850 2BR_B 83.22 93.35|03 455 850 2BR_D 86.03 95.80|04 262 840 3BR_D 101.90 114.80|05 312 635 2BR_B 83.22 94.34|06 280 400 2BR_B 83.22 93.35|07 252 228 2BR_A 83.10 94.46|08 445 245 3BR_A 100.56 112.72|09 480 450 2BR_A 86.03 97.08|10 640 630 2BR_S1(M) 90.80 101.59|11 822 630 2BR_S1 90.71 101.25|12 983 630 2BR_S1(M) 90.71 101.25|13 1168 630 2BR_S1 90.80 101.59|14 1330 450 2BR_D 86.03 97.08|15 1365 245 3BR_A(M) 100.56 112.72|16 1555 265 3BR_E 110.96 125.82|17 1525 470 2BR_B 83.22 94.62|18 1485 655 1BR_A(M) 55.64 63.88|19 1550 840 3BR_D(M) 101.90 114.80|20 1355 850 2BR_D(M) 86.03 95.80|21 1192 850 2BR_B(M) 83.22 93.35|22 1010 850 2BR_C(M) 82.14 93.19'''
    T2='''01 475 560 2BR_D 86.03 97.13|02 243 560 3BR_C(M) 112.50 125.55|03 243 325 3BR_C 112.50 125.55|04 478 325 2BR_S1 90.71 101.30|05 657 325 2BR_S2 90.50 101.30|06 866 325 2BR_S1 90.71 101.30|07 1043 325 2BR_S1(M) 90.71 101.30|08 1250 325 2BR_B 83.22 93.39|09 1455 335 3BR_F 112.56 124.22|10 1490 520 1BR_C 56.25 64.77|11 1450 700 1BR_B 60.23 68.08|12 1475 815 1BR_B(M) 60.23 66.91|13 1500 985 3BR_B 101.26 113.35|14 1310 1010 2BR_E 88.60 98.46|15 1265 850 2BR_D 86.03 95.73|16 1225 670 1BR_A 55.64 63.88|17 1025 550 2BR_B(M) 83.22 94.29|18 818 560 2BR_D(M) 86.03 97.66'''
    def doc(t,k):
        r={}
        for l in t.split('|'): so,x,y,m,d,s=l.split(); X,Y=h[k](250+float(x)*2.5,550+float(y)*2.5); r[so]=(X,Y,m,LOAI(m),float(s),float(d))
        return r
    c1,c2=doc(T1,'h1'),doc(T2,'h2'); P1=np.array(V['h1']); K1=(*(P1.min(0)-1.5),*(P1.max(0)+1.5)); P=np.array(V['h1']+V['h2']); K=(*(P.min(0)-1.5),*(P.max(0)+1.5))
    D.them('6','Tầng 6, Orchard Hill I',[6],K1,[(A,n['h1'],C['h1'])],{'HI':V['h1']},{'HI':c1}); D.them('7','Tầng 7–12 và 14–23',[*range(7,13),*range(14,24)],K,[(A,n['h1'],C['h1']),(B,n['h2'],C['h2'])],{'HI':V['h1'],'HII':V['h2']},{'HI':c1,'HII':c2})
    Z=lambda f:17+3.3*(f-5)+(.9 if f>13 else 0)
    D.luu(toa=['HI','HII'],tenToa={'HI':'Orchard Hill I','HII':'Orchard Hill II'},loai=TEN,cao={f:round(Z(f),2) for f in range(5,25)},maMau='{toa}.{tang2}.{so}',nguon=NG+' Tầng 5, 13 và 24 có tiện ích, bản vẽ riêng chưa có trong bộ này.'); soat(D,'/tmp/hill.png')
def heights():
    K,X0,Y0=.05443,990,470; q=lambda x,y:((x-800-X0)*K,(y-680-Y0)*K); n=lambda X,Y:(X/K+X0+800,Y/K+Y0+680); D=DuAn('orchard-heights',(-752.7,2041.3),52.9,15); im=mo('heights-tang.jpg')
    a=np.array(im).astype(int); xanh=(a[...,2]>a[...,0]+70)&(a[...,1]>90); from scipy import ndimage as nd; xanh=nd.binary_dilation(xanh,iterations=4); a[xanh]=255
    # mui ten gio ve de len ban ve: bo, lay net tu nua doi xung
    b=a[:,::-1]; tr=2*(X0+800); B=np.roll(b,tr-a.shape[1]+1,1); xb=np.roll(xanh[:,::-1],tr-a.shape[1]+1,1); a[xanh&~xb]=B[xanh&~xb]; im=Image.fromarray(a.astype('uint8'))
    g=lambda x:2*X0-x
    tr_=[(45,196),(45,47),(112,47),(112,22),(229,22),(229,195),(352,195),(302,153),(302,25),(714,25),(714,156),(741,195),(741,25),(977,25),(977,195),(990,195)]
    du=[(990,402),(795,404),(379,404),(379,300),(337,300),(337,528),(400,528),(400,739),(409,780),(409,910),(173,910),(173,820),(100,820),(100,767),(21,767),(21,196)]
    V=tr_[:-1]+[(g(x),y) for x,y in tr_[:-1][::-1]]+[(g(x),y) for x,y in du[::-1][:-1]]+du; V=[q(x+800,y+680) for x,y in V]
    t='''A 01 500 640 2BR_1(M) 75.3 84.0|A 02 485 770 3BR_3 94.7 105.7|A 03 365 660 2BR_1(M) 75.3 84.0|A 04 365 545 2BR_1 75.3 84.0|A 05 365 400 2BR_2(M) 74.6 83.7|A 06 385 295 DUP1 130.0 150.6 tang tren|A 07 550 285 2BR_3(M) 76.1 85.0|A 08 685 285 3BR_1 97.9 107.8|A 09 855 285 3BR_2 97.8 108.7|A 10 893 420 DUP2 129.5 149.8|A 11 755 425 2BR_3(M) 76.1 85.0|A 12 605 425 2BR_1 75.3 84.0|B 01 1285 425 2BR_1(M) 75.3 84.0|B 02 1133 425 2BR_3 76.1 85.0|B 03 995 420 DUP2(M) 129.5 149.8|B 04 1033 285 3BR_2(M) 97.8 108.7|B 05 1203 285 3BR_1(M) 97.9 107.8|B 06 1338 285 2BR_3 76.1 85.0|B 07 1503 295 DUP1(M) 130.0 150.6 tang tren|B 08 1523 400 2BR_2 74.6 83.7|B 09 1523 545 2BR_1(M) 75.3 84.0|B 10 1523 660 2BR_1 75.3 84.0|B 11 1402 770 3BR_3(M) 94.7 105.7|B 12 1388 640 2BR_1 75.3 84.0'''
    c={'A':{},'B':{}}
    for l in t.split('|'): o=l.split(); X,Y=q(350+float(o[2])*2900/1900,350+float(o[3])*2900/1900); c[o[0]][o[1]]=(X,Y,o[4],LOAI(o[4]),float(o[6]),float(o[5]))
    P=np.array(V); D.them('dh','Tầng điển hình',[*range(5,23)],(*(P.min(0)-1.5),*(P.max(0)+1.5)),[(im,n,None)],{'A':V},c)
    D.luu(toa=['A','B'],tenToa={'A':'Block A','B':'Block B'},loai=TEN,cao={f:round(18.7+3.3*(f-5),2) for f in range(5,25)},maMau='{toa}.{tang2}.{so}',nguon=NG+' Mặt bằng tầng điển hình; căn duplex chiếm hai tầng, tầng trên và tầng dưới đổi chỗ giữa tầng chẵn và lẻ.',tongCan=None); soat(D,'/tmp/heights.png')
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
hill(); heights(); grand()
