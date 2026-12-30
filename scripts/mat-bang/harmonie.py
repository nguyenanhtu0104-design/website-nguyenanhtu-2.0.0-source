"""Mat bang tung tang The Harmonie (Phu My Hung): 5 thap, khoi de, mini garden, groundhouse, shop; layout tung mau can.
He ban ve: met = diem anh mat bang tang 5 (t5.jpg) x K; khop.json dua anh cac tang khac ve t5. Dat len sa ban theo mong 5 thap tren anh ve tinh.
Cach dung: python3 harmonie.py <thu muc anh nguon> [layout]"""
import sys,os,json,math,numpy as np,cv2
HERE=os.path.dirname(os.path.abspath(__file__)); KH=json.load(open(os.path.join(HERE,'harmonie-khop.json')))
K=.1188; GOC=32.93; _c,_s=math.cos(math.radians(GOC))*K,math.sin(math.radians(GOC))*K; TAM=(-3319.95-_c*500-_s*600,2969.0+_s*500-_c*600)
def the(x,y): c,s=math.cos(math.radians(GOC)),math.sin(math.radians(GOC)); return TAM[0]+x*c+y*s,TAM[1]-x*s+y*c      # met ban ve -> sa ban
def ve5(a,p): M=np.array(KH[a]); return tuple((np.array([*p,1.])@M)*K)                                               # diem anh a -> met
def nguoc(a):
    M=np.array(KH[a]).T; A=np.linalg.inv(M[:,:2]); return lambda x,y:tuple(A@(np.array([x/K,y/K])-M[:,2]))
KH['t5']=[[1,0],[0,1],[0,0]]
CAN={'A1':[(496,143),(403,153),(412,70),(495,71),(648,88),(721,145),(793,132),(765,212),(670,212),(567,212)],
 'A2':[(146,398),(134,485),(217,484),(218,399),(205,250),(146,174),(158,108),(78,138),(78,220),(78,313)],
 'A3':[(129,962),(60,981),(92,898),(133,818),(132,720),(214,718),(213,818),(275,897),(270,962),(280,1032),(198,1032)],
 'A4':[(837,1095),(849,1163),(768,1130),(684,1085),(585,1085),(588,1007),(684,1008),(768,945),(828,946),(900,946),(900,1024)],
 'A5':[(759,478),(688,466),(723,545),(767,627),(762,724),(846,723),(843,626),(907,545),(900,477),(908,411),(828,410)]}
M12='A-01 C-01 B-01 B-02 B-03 A-02 B-04 B-05 B-06 B-07'.split(); M345='A-03 B-08 B-15 B-14 C-02 B-13 B-12 B-11 A-04 B-10 B-09'.split()
MAU={t:(M12 if t in('A1','A2') else M345) for t in CAN}
DT={k:[tuple(map(float,a.split('/'))) for a in v.split('|')] for k,v in (x.split(' ',1) for x in """A-01 43.95/39.79|43.96/39.95
A-02 44.14/40.16|44.14/40.14
A-03 44.05/39.21|43.79/39.26
A-04 46.40/41.54|45.83/41.09
B-01 72.42/66.03|72.98/67.07
B-02 74.78/67.76|74.24/68.21
B-03 76.49/68.89|76.52/69.02
B-04 73.24/67.02|73.24/67.50
B-05 74.03/67.35|74.38/68.28
B-06 72.81/66.93|73.25/67.44
B-07 74.50/68.35|75.08/68.76
B-08 72.92/66.66|73.39/67.63
B-09 72.68/66.03|72.78/67.05
B-10 72.37/66.40|73.10/67.29
B-11 74.28/67.30|74.34/67.67
B-12 73.00/66.21|73.29/66.32
B-13 73.00/66.88|73.10/67.38
B-14 74.66/68.55|74.97/68.68
B-15 79.33/73.13|79.47/73.74
C-01 95.95/88.24|95.99/89.03
C-02 93.73/85.69|93.99/86.41""".split('\n'))}
MG={}   # mini garden tang 4: ma -> (px anh t4, mau, xay dung, su dung, san)
for l,p in zip("""M1 A1-04 128.62 117.17 93.44|M2 A1-03 72.82 64.57 28.45|M3 A1-02 67.45 59.44 48.34|M4 A1-01 70.24 61.89 14.56|M5 A2-04 117.60 106.58 66.05|M6 A2-03 74.57 66.31 10.58|M7 A2-02 72.92 65.87 7.20|M8 A2-01 75.70 67.36 10.25|M9 A2-05 73.24 64.30 18.49|M10 A3-03 81.48 73.73 21.21|M11 A3-02 123.27 111.90 38.08|M12 A3-01 72.73 66.15 22.85|M13 A4-06 89.81 81.15 25.93|M14 A4-05 70.44 63.50 25.21|M15 A4-04 79.54 71.91 32.24|M16 A4-03 123.39 111.21 70.28|M17 A4-02 73.02 65.58 22.45|M18 A4-01 72.11 64.92 7.73|M19 A4-07 73.08 66.21 20.21|M20 A4-08 68.17 60.86 40.82|M21 A4-09 72.05 63.96 14.14|M22 A5-05 73.23 66.11 26.66|M23 A5-04 72.09 64.23 27.86|M24 A5-03 68.23 60.91 18.42|M25 A5-02 118.80 108.36 39.97|M26 A5-01 82.59 73.57 10.19""".split('|'),
 [(786,146),(675,88),(506,86),(427,88),(165,118),(88,141),(88,222),(88,312),(216,250),(98,913),(97,988),(207,1050),(607,1098),(710,1098),(791,1159),(865,1160),(921,1038),(921,962),(606,1026),(710,1026),(836,960),(872,742),(864,632),(927,553),(931,436),(850,411)]):
    m,c,a,b,s=l.split(); MG[c]=(p,m,float(a),float(b),float(s))
GH={'14':((170,834),'G01',168.70,154.44,66.84),'15':((144,891),'G02',150.80,137.81,87.82),'16':((204,891),'G03',149.36,132.02,44.98)}
SH=list(zip([(725,218),(632,270),(563,270),(433,226),(433,165),(267,296),(266,477),(208,477),(243,540),(243,590),(243,624),(208,677),(266,677),(313,823),(464,908),(510,908),(568,908),(613,864),(686,543),(694,483),(770,424),(828,428),(829,476)],
 [tuple(map(float,x.split('/'))) for x in '537.62/506.49 190.22/174.96 160.80/146.70 242.01/224.26 193.97/175.56 185.62/170.79 214.24/193.26 191.27/175.57 210.95/194.27 229.43/219.33 185.25/170.18 219.15/199.92 193.56/179.06 156.11/143.05 194.86/183.90 215.29/207.25 248.50/230.72 135.95/126.66 247.61/229.72 237.35/217.02 146.57/134.77 166.13/151.26 136.89/125.49'.split()]))
KHU_DAT=[(98,20),(130,14),(960,55),(1002,110),(1024,120),(1024,392),(940,392),(944,690),(880,1160),(24,985)]        # ranh cat tang 1 (px t1)
VT={'A1':(330,20,860,270),'A2':(30,50,275,545),'A3':(5,655,340,1085),'A4':(520,895,955,1225),'A5':(630,360,960,795)}
def vien_thap(src,t,no=.0):
    """Duong bao thap tu ban ve tung thap: vung khac nen, met ban ve"""
    from shapely.geometry import Polygon
    a=cv2.imread(os.path.join(src,t+'.jpg')).astype(int); f=1/(KH[t][0][0]*K); bg=np.median(a[:12].reshape(-1,3),0); m=(np.abs(a-bg).max(-1)>7).astype('uint8'); o=lambda r:np.ones((max(1,round(r*f)),)*2,'uint8')
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,o(.25)); m=cv2.morphologyEx(np.pad(m,60),cv2.MORPH_CLOSE,o(1.3)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,o(.9))
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea); p=cv2.approxPolyDP(c,.28*f,True)[:,0,:]-60; p=p.astype(float)
    from da_giac import canh
    return Polygon([ve5(t,q) for q in canh(p)]).buffer(0)
def vien_t(src,anh,dk,cat=None,mo=.9,dong=1.3):
    a=cv2.imread(os.path.join(src,anh+'.jpg')).astype(int); f=1/(abs(KH[anh][0][0])*K); m=dk(a).astype('uint8'); o=lambda r:np.ones((max(1,round(r*f)),)*2,'uint8'); m=cv2.morphologyEx(np.pad(m,40),cv2.MORPH_CLOSE,o(dong)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,o(mo))
    from shapely.geometry import Polygon
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); return [Polygon([ve5(anh,q) for q in cv2.approxPolyDP(x,.3*f,True)[:,0,:]-40.]).buffer(0) for x in c if cv2.contourArea(x)>120*f*f]
# Cao do theo ban ve mat dung cua chu dau tu (57-58): tang 12a cao 3,5 m, tang 14 cao 4,5 m, con lai 3,15 m
CAO={1:.1,2:4.2,3:8.4,4:12.6,**{f:round(17.1+3.15*(f-5),2) for f in range(5,14)},14:45.8,**{f:round(50.3+3.15*(f-15),2) for f in range(15,36)}}
if __name__=='__main__':
    from chung import *; S=sys.argv[1]; A=lambda f:Image.open(os.path.join(S,f+'.jpg')).convert('RGB')
    f=lambda n:nguoc(n); V={t:vien_thap(S,t) for t in VT}; ds=lambda p:list(p.exterior.coords)[:-1]
    D=DuAn('the-harmonie',TAM,GOC,ppm=16)
    def kh(v,b=1): P=np.array([q for p in v for q in p]); return (*(P.min(0)-b),*(P.max(0)+b))
    def lop(id,ten,tang,thaps,k,rieng={}):
        vs={t:ds(V[t].buffer(.25,join_style=2)) for t in thaps}; can={t:{f'{i+1:02d}':(p[0]*K,p[1]*K,MAU[t][i],MAU[t][i][0]+'',*DT[MAU[t][i]][k]) for i,p in enumerate(CAN[t])} for t in thaps}
        for t,o in rieng.items(): can[t].update({n:(*can[t][n][:2],*v) for n,v in o.items()})
        ng=[(A(t),f(t),ds(V[t].buffer(.3))) for t in thaps]; return id,ten,tang,kh(vs.values()),ng,vs,can
    T5=list(VT)
    # tang 5: hai can ba phong ngu co san vuon tren mai khoi noi A2-A3
    L=lop('5','Tầng 5, sân vườn nối A2 và A3',[5],T5,0,{'A2':{'02':('C-01A','CS',95.95,88.24,'Có sân vườn riêng 47,10 m²')},'A3':{'05':('C-02A','CS',93.73,85.69,'Có sân vườn riêng 55,58 m²')}}); noi=[(100*K,535*K),(232*K,535*K),(232*K,690*K),(100*K,690*K)]
    can5=L[6]; ghi={('A2','02'),('A3','05')}
    D.them(*L[:4],L[4]+[(A('t5'),f('t5'),noi)],{**L[5],'noi':[(114*K,520*K),(230*K,520*K),(230*K,700*K),(114*K,700*K)]},can5)
    D.them(*lop('6','Tầng 6–12a',list(range(6,14)),T5,0)); 
    v14=[ds(p) for p in vien_t(S,'t14',lambda a:(a.min(-1)<225)|((a.max(-1)-a.min(-1))>22))]; vs={t:ds(V[t].buffer(.25,join_style=2)) for t in T5}
    D.them('14','Tầng 14, lánh nạn và vườn trên cao',[14],kh(vs.values()),[(A('t14'),f('t14'),ds(V[t].buffer(.8,join_style=2))) for t in T5],vs,{})
    D.them(*lop('15','Tầng 15–32',list(range(15,33)),T5,1)); D.them(*lop('33','Tầng 33',[33],['A1','A2'],1)); D.them(*lop('34','Tầng 34',[34],['A2'],1))
    # tang 4
    xanh=lambda a:~((a.min(-1)>200)&(a[...,1]>=a[...,2]-2))
    v4=vien_t(S,'t4',lambda a:((a.min(-1)<196)|((a.max(-1)-a.min(-1))>40)),mo=1.6,dong=2.2); v4=[p for p in v4 if p.area>300]; print('t4',[round(p.area) for p in v4])
    vs={'de'+str(i):ds(p.buffer(.4)) for i,p in enumerate(v4)}; c4={}
    for c,(p,m,a,b,s) in MG.items(): t,n=c.split('-'); q=ve5('t4',p); c4.setdefault(t,{})[n]=(q[0],q[1],m,'MG',a,b)
    D.them('4','Tầng 4, căn mini garden và tiện ích',[4],kh(vs.values()),[(A('t4'),f('t4'),None)],vs,c4)
    # tang 1, 2
    vs={'khu':[ve5('t1',p) for p in KHU_DAT]}; c1={'A3':{n:(*ve5('t1',p),m,'GH',a,b) for n,(p,m,a,b,s) in GH.items()},'TMDV':{f'{i+1:02d}':(*ve5('t1',p),'TMDV','TM',a,b) for i,(p,(a,b)) in enumerate(SH)}}
    D.ppm=13; D.them('1','Tầng 1, sân vườn, shop và groundhouse',[1],kh(vs.values(),0),[(A('t1'),f('t1'),None)],vs,c1)
    v2=vien_t(S,'t2',lambda a:((a.min(-1)<228)&~((a[...,0]>225)&(a[...,2]<225)&(a[...,1]>200)))|((a.max(-1)-a.min(-1)>16)&(a[...,2]>a[...,0])),mo=1.2,dong=2.6); v2=[p for p in v2 if p.area>150]; print('t2',[round(p.area) for p in v2]); vs={'t'+str(i):ds(p) for i,p in enumerate(v2)}
    D.ppm=14; D.them('2','Tầng 2, tầng trên của shop, groundhouse và nhà trẻ',[2],kh(vs.values()),[(A('t2'),f('t2'),None)],vs,{})
    for g in D.nhom:
        for t,c in g['can'].items():
            for n,r in c.items():
                if (g['id'],t,n) in(('5','A2','02'),('5','A3','05')): r['pes']=47.10 if t=='A2' else 55.58; r.pop('ghi',None)
                if g['id']=='4': r['pes']=MG[t+'-'+n][4]
                if g['id']=='1' and t=='A3': r['pes']=GH[n][4]
    for g in D.nhom:                                      # san giua khoi de: khoet trong de nhin xuong ho boi
        if g['id']=='4': W4=[ve5('t4',p) for p in [(292,187),(542,187),(542,247),(755,247),(755,430),(660,430),(660,582),(720,582),(720,912),(322,912),(292,878)]]; k4=kh([[tuple(q) for q in p.exterior.coords] for p in [x.buffer(.4) for x in v4]]); g['lo']=[[[round((x-k4[0])*16,1),round((y-k4[1])*16,1)] for x,y in W4]]
    D.nhom.sort(key=lambda g:g['tang'][0]); mau={}
    if os.path.exists(os.path.join(HERE,'harmonie-mau.json')): mau=json.load(open(os.path.join(HERE,'harmonie-mau.json')))
    n=sum(len(g['tang'])*sum(len(c) for t,c in g['can'].items() if t!='TMDV') for g in D.nhom); print('CAN HO',n); assert n==1490
    D.luu(toa=['A1','A2','A3','A4','A5','TMDV'],tenToa={'A1':'Tháp A1 Ivies','A2':'Tháp A2 Camellia','A3':'Tháp A3 Lavender','A4':'Tháp A4 Olive','A5':'Tháp A5 Peony','TMDV':'Shop khối đế'},
      loai={'A':'1 phòng ngủ','B':'2 phòng ngủ','C':'3 phòng ngủ','CS':'3 phòng ngủ sân vườn','MG':'Căn mini garden','GH':'Groundhouse','TM':'Shop thương mại dịch vụ'},cao=CAO,tenTang={'13':'12a'},nhanTang={**{t:{'13':'12a'} for t in T5},'TMDV':{'1':'0.'}},nhanDT=['Diện tích xây dựng','Diện tích sử dụng'],
      maMau='{toa}-{tang2}{so}',tongCan=1490,mau=mau,nguon='1.490 căn hộ và 23 shop theo mặt bằng tầng, bảng diện tích của chủ đầu tư Phú Mỹ Hưng. Tầng 12a là tầng nằm giữa tầng 12 và tầng 14.'); soat(D,'/tmp/hm.png')
