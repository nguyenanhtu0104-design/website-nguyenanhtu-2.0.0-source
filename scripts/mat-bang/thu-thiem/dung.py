import sys,os; sys.path[:0]=['/tmp/mb','/home/claude/site/scripts/mo-hinh']
import json,math,numpy as np,cv2
from shapely.geometry import Polygon
from shapely.ops import unary_union as U
from shapely import affinity
from scipy.optimize import minimize
import thu_thiem as tt, river as R, s2 as S
A3=lambda m:np.vstack([m,[0,0,1]])
def fitpoly(pl,mo,angs,s0=None):
    """pl: da giac px (y da lat len) ; mo: da giac met. tra ma tran px(y xuong)->met"""
    c0=pl.centroid;m0=mo.centroid;s0=s0 or math.sqrt(mo.area/pl.area)
    T=lambda p:affinity.translate(affinity.rotate(affinity.scale(affinity.translate(pl,-c0.x,-c0.y),p[0],p[0],origin=(0,0)),p[1],origin=(0,0)),p[2]+m0.x,p[3]+m0.y)
    def L(p): q=T(p); i=q.intersection(mo).area; return -i/(q.area+mo.area-i)
    b=min((minimize(L,[s0,a,0,0],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-6,maxiter=700,initial_simplex=[[s0,a,0,0],[s0*1.04,a,0,0],[s0,a+3,0,0],[s0,a,4,0],[s0,a,0,4]])) for a in angs),key=lambda r:r.fun)
    s,a,x,y=b.x;c,n=math.cos(math.radians(a)),math.sin(math.radians(a))
    M=np.array([[1,0,x+m0.x],[0,1,y+m0.y],[0,0,1]])@np.array([[s*c,-s*n,0],[s*n,s*c,0],[0,0,1]])@np.array([[1,0,-c0.x],[0,-1,-c0.y],[0,0,1]])
    print('IoU',round(-b.fun,3),'m/px',round(s,5),'goc',round(a,2)); return M,a
def ap(M,q): q=np.asarray(q,float).reshape(-1,2); return q@M[:2,:2].T+M[:2,2]
def poly(cs,eps=2): return [cv2.approxPolyDP(c,eps,True).reshape(-1,2) for c in cs]
OUT='/home/claude/site/assets/tools/vung-thu-thiem/tang/'; os.makedirs(OUT,exist_ok=True)
VER='2.178.0'
class Khung:
    def __init__(s,pts,goc,ppm,ll0):   # pts met the gioi; goc do
        s.a=math.radians(goc); c,n=math.cos(s.a),math.sin(s.a); q=np.array(pts)@np.array([[c,-n],[n,c]]); lo,hi=q.min(0)-1.5,q.max(0)+1.5
        s.w,s.h=[round(v*ppm) for v in hi-lo]; s.ppm=ppm; m=(lo+hi)/2; s.c=(c*m[0]-n*m[1],n*m[0]+c*m[1])
        # met -> px anh
        s.M=np.array([[ppm*c,ppm*n,0],[ppm*n,-ppm*c,0],[0,0,1]])@np.array([[1,0,-s.c[0]],[0,1,-s.c[1]],[0,0,1]]); s.M[0,2]+=s.w/2; s.M[1,2]+=s.h/2
        s.khung=[round(s.c[0]-ll0[0],2),round(s.c[1]-ll0[1],2),round(s.w/ppm,2),round(s.h/ppm,2),round(s.a,4)]
    def ve(s,ds):
        """ds: [(anh, ma tran px->met, [duong bao px])]"""
        o=np.full((s.h,s.w,3),255,np.uint8); vien={}
        for i,(im,M,cs) in enumerate(ds):
            H=s.M@M; w=cv2.warpAffine(im,H[:2],(s.w,s.h),flags=cv2.INTER_CUBIC if abs(np.linalg.det(H[:2,:2]))>.9 else cv2.INTER_AREA,borderValue=(255,255,255)); mk=np.zeros((s.h,s.w),np.uint8)
            for j,c in enumerate(cs): q=ap(H,c); vien[f'v{i}{j}']=[[round(a,1),round(b,1)] for a,b in q]; cv2.fillPoly(mk,[np.round(q).astype(int)],255)
            mk=cv2.dilate(mk,np.ones((9,9),np.uint8)); o[mk>0]=w[mk>0]
        return o,vien
    def dg(s,M,P,S,ten): q=ap(s.M@M,P); KT.append((ten,round(Polygon(q).area/s.ppm**2/S,2) if S else 0)); return [[int(round(a)),int(round(b))] for a,b in q]
    def tl(s,M,p): q=ap(s.M@M,[p])[0]; return round(q[0]/s.w*100,2),round(q[1]/s.h*100,2)
def luu(ten,im): 
    cv2.imwrite('/tmp/mb/_.png',im); from PIL import Image; Image.open('/tmp/mb/_.png').save(OUT+ten+'.webp',quality=74,method=6); return f'/assets/tools/vung-thu-thiem/tang/{ten}.webp?v={VER}'
O=lambda id_:tt.ll(*next(x['ll'] for x in json.load(open('/home/claude/site/assets/tools/vung-trung-tam/du-an.json'))['duAn'] if x['id']==id_))

# duong bao tung can, do tren ban ve (px anh goc)
def dx(P,c): return [(2*c[0]-x,2*c[1]-y) for x,y in P]
A1=dict(a03=[(110,215),(145,178),(300,178),(355,200),(440,200),(455,215),(455,355),(450,445),(398,445),(398,530),(335,530),(240,503),(110,465)],a04=[(538,203),(632,203),(690,178),(857,178),(857,420),(750,420),(750,530),(697,530),(697,440),(637,440),(637,355),(538,355)],a05=[(857,178),(1050,178),(1085,215),(1085,465),(965,500),(855,530),(750,530),(750,420),(857,420)],
 bd=[(538,215),(552,203),(632,203),(700,175),(1050,172),(1088,210),(1088,455),(860,530),(697,530),(697,440),(637,440),(637,355),(538,355)],du=[(105,215),(140,178),(300,178),(355,200),(435,200),(450,215),(450,440),(450,530),(335,530),(105,455)],
 pe=[(535,215),(555,200),(640,200),(700,172),(1050,172),(1093,215),(1093,455),(855,530),(855,590),(960,615),(1090,655),(1090,905),(1055,945),(900,945),(845,918),(755,918),(735,900),(735,680),(790,680),(790,515),(697,515),(697,440),(637,440),(637,355),(535,355)])
A2=dict(a03=[(42,240),(75,205),(243,205),(243,385),(300,385),(300,522),(235,522),(42,465)],a04=[(243,205),(290,208),(330,235),(420,235),(435,250),(435,360),(425,440),(375,440),(375,522),(300,522),(300,385),(243,385)],a05=[(495,250),(510,235),(600,235),(660,205),(795,205),(795,440),(695,440),(695,520),(645,520),(645,440),(600,440),(600,362),(495,362)],a06=[(795,205),(1065,205),(1103,245),(1103,465),(935,522),(785,522),(785,440),(795,440)],
 bd=[(495,250),(510,235),(795,232),(850,205),(1065,205),(1103,245),(1103,465),(940,520),(900,520),(900,435),(697,435),(697,520),(645,520),(645,435),(600,435),(600,362),(495,362)],du=[(203,245),(240,232),(430,232),(435,245),(435,360),(425,440),(375,440),(375,652),(245,652),(245,462),(203,455)],
 pe=[(495,255),(510,237),(770,237),(850,210),(1060,210),(1098,250),(1098,465),(935,520),(895,520),(895,635),(935,645),(938,830),(915,850),(725,850),(712,830),(712,655),(765,655),(765,435),(697,435),(697,512),(645,512),(645,435),(600,435),(600,362),(495,362)])
C1,C2=(596,557),(572.5,545)
b1={'03':A1['a03'],'04':A1['a04'],'05':A1['a05'],'06':dx(A1['a03'],C1),'01':dx(A1['a04'],C1),'02':dx(A1['a05'],C1)}
b2={'03':A2['a03'],'04':A2['a04'],'05':A2['a05'],'06':A2['a06'],'07':dx(A2['a03'],C2),'08':dx(A2['a04'],C2),'01':dx(A2['a05'],C2),'02':dx(A2['a06'],C2)}
bdu=lambda A,C:{'03':A['bd'],'01':dx(A['bd'],C),'02':A['du'],'04':dx(A['du'],C)}
PS_={'T1':{'a':{'01':b1['01'],'02':b1['02'],'03':b1['06']},'b':b1,'c':{'01':b1['01'],'02':b1['02'],'03':b1['04'],'04':b1['05']},'d':bdu(A1,C1),'e':{'01':dx(A1['bd'],C1),'02':A1['bd']},'f':{'01':dx(A1['pe'],C1),'02':A1['pe']}},'T2':{'a':b2,'b':b2,'c':bdu(A2,C2),'d':bdu(A2,C2),'e':bdu(A2,C2),'f':{'01':dx(A2['pe'],C2),'02':A2['pe']}}}
# The River: anh chup tang 7
mT=lambda P:[(x,838-y) for x,y in P]; mS=lambda P:[(x,558-y) for x,y in P]
RT={'04':[(78,126),(236,132),(236,104),(402,104),(402,335),(413,335),(413,393),(43,393),(45,300),(58,210)],'05':[(440,120),(527,108),(528,122),(618,112),(620,124),(753,103),(778,300),(515,336),(515,393),(470,393),(470,335)],'06':[(760,124),(830,115),(833,126),(920,114),(922,126),(1046,106),(1070,305),(832,338),(832,393),(787,393),(787,335)],'07':[(1050,112),(1137,102),(1138,114),(1226,102),(1228,116),(1360,100),(1385,292),(1120,325),(1120,393),(1075,393),(1075,320)],'02':[(470,446),(515,446),(515,505),(548,508),(755,530),(732,730),(608,715),(606,725),(517,712),(515,722),(440,712),(468,505)],'01':[(765,487),(950,505),(932,697),(880,700),(880,710),(810,700),(808,707),(738,705)],'09':[(957,520),(1098,533),(1078,738),(1005,728),(1003,737),(930,728)],'08':[(1107,446),(1153,446),(1153,510),(1415,538),(1395,730),(1258,717),(1256,728),(1170,718),(1168,727),(1082,712),(1105,510)]}
RT['03']=mT(RT['04'])
RS={'13':[(178,88),(283,92),(283,75),(392,75),(392,225),(400,228),(400,262),(156,262),(156,200),(163,150)],'14':[(420,88),(470,83),(470,95),(518,86),(520,95),(568,83),(580,195),(470,215),(470,224),(441,224)],'15':[(573,108),(618,97),(664,93),(683,228),(588,243)],'16':[(668,90),(715,86),(716,100),(765,90),(766,100),(813,90),(829,200),(715,218),(715,224),(686,226)],'01':[(880,116),(924,108),(924,93),(970,88),(987,222),(895,236)],'02':[(974,88),(1022,83),(1023,98),(1070,88),(1072,96),(1120,84),(1138,195),(1030,215),(992,218)],'03':[(1122,87),(1172,78),(1174,97),(1222,85),(1224,95),(1312,77),(1327,200),(1172,225),(1172,262),(1143,262),(1143,222)],'04':[(1315,82),(1378,75),(1380,88),(1428,75),(1430,88),(1520,72),(1536,195),(1358,215),(1358,262),(1330,262),(1330,208)]}
RS.update({a:mS(RS[b]) for a,b in(('12','13'),('11','14'),('10','15'),('09','16'),('08','01'),('07','02'),('06','03'),('05','04'))}); RS.update(g3=[(1120,88),(1213,92),(1230,215),(1140,230)],g4=[(1211,71),(1307,76),(1323,204),(1232,218)])
RH={'13':[(92,82),(248,82),(248,330),(66,330),(70,262),(78,262),(78,190),(92,190)],'12':[(66,335),(248,335),(248,583),(92,583),(92,475),(78,475),(78,404),(70,404)],'14':[(285,95),(346,95),(346,82),(402,82),(402,72),(463,72),(463,246),(395,246),(395,228),(285,228)],'01':[(465,95),(524,95),(524,82),(580,82),(580,72),(641,72),(641,246),(538,246),(538,228),(465,228)],'02':[(643,75),(713,75),(713,95),(892,95),(892,252),(643,252)],'03':[(748,253),(908,253),(908,310),(916,310),(916,368),(748,368)],'04':[(748,370),(916,370),(916,430),(908,430),(908,485),(748,485)],'05':[(748,487),(916,487),(916,545),(908,545),(908,602),(748,602)],'06':[(743,604),(916,604),(916,663),(908,663),(908,720),(893,720),(893,781),(764,781),(764,705),(743,705)],'07':[(764,783),(893,783),(893,842),(908,842),(908,900),(916,900),(916,959),(743,959),(743,858),(764,858)],'08':[(743,961),(916,961),(916,1020),(908,1020),(908,1077),(893,1077),(893,1140),(757,1140),(757,1080),(743,1080)],'09':[(483,751),(662,751),(662,1000),(503,1000),(503,892),(492,892),(492,822),(483,822)],'10':[(503,573),(635,573),(635,642),(655,642),(655,748),(482,748),(482,690),(490,690),(490,631),(503,631)],'11':[(285,364),(403,364),(403,377),(463,377),(463,515),(402,515),(402,527),(346,527),(346,537),(285,537)]}
KT=[]
def suro():
    rg=json.load(open('/tmp/mb/reg.json'))
    # T1 tang 19: chi tim cap thang may phia duoi
    ref=S.cv2.GaussianBlur(cv2.cvtColor(S.rd(S.F['T1']['d']),cv2.COLOR_BGR2GRAY),(0,0),1.2)[570:780,660:900]; g=cv2.GaussianBlur(cv2.cvtColor(S.rd(S.F['T1']['c']),cv2.COLOR_BGR2GRAY),(0,0),1.2); b=(-1,)
    for s in np.arange(.9,1.1,.005):
        r=cv2.matchTemplate(g[480:,300:],cv2.resize(ref,None,fx=s,fy=s),cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r)
        if v>b[0]: b=(v,s,p[0]+300-660*s,p[1]+480-570*s)
    rg['T1c']=[float(x) for x in b[1:]]; print('T1c',b)
    _,d=tt.suro(); X={}; RF={'T1':'d','T2':'e'}; IM={};goc={}
    def tr(k): s,x,y=rg[k]; return np.array([[1/s,0,-x/s],[0,1/s,-y/s],[0,0,1]])
    CS={t:{k:poly(S.full(S.rd(S.F[t][k]))[:1]) for k in S.F[t]} for t in S.F}
    for t,m in(('T1',d['t1']),('T2',d['t2'])):
        c=ap(tr(t+'b'),CS[t]['b'][0]); X[t],goc[t]=fitpoly(Polygon(c*[1,-1]).buffer(0),m,(22,26,30))
    CS['T1']['c']=[ap(np.linalg.inv(tr('T1c'))@tr('T1d'),CS['T1']['d'][0])]
    q=CS['T2']['c'][0]; q=Polygon(q).buffer(0).difference(Polygon([(765,886),(920,886),(920,1000),(765,1000)])); q=max(getattr(q,'geoms',[q]),key=lambda z:z.area); CS['T2']['c']=[np.array(q.exterior.coords)[:-1]]
    allp=np.vstack([ap(X[t]@tr(t+'d'),CS[t]['d'][0]) for t in X]+[ap(X['T2']@tr('T2c'),CS['T2']['c'][0])]); K=Khung(allp,26,17,O('suro-collection-saigon'))
    J=dict(da='suro-collection-saigon',tongCan=261,toa=['T1','T2'],tenToa={'T1':'T1','T2':'T2'},loai={'1BD':'1 phòng ngủ','2BD':'2 phòng ngủ','3BD':'3 phòng ngủ','4BD':'4 phòng ngủ','DUP':'Duplex 2 tầng','PEN':'Penthouse 2 tầng'},cao={},maMau='{toa}.{tang2}.{so}',nguon='261 căn hai tháp theo bản vẽ của chủ đầu tư. 39 căn khối đế chưa có bản vẽ tầng.',nhom=[])
    L={'T1-2BD-1':(90.55,82.07),'T1-2BD-2':(97.17,87.32),'T1-3BD':(125.8,113.49),'T1-4BD':(181.1,166.25),'T1-DUP':(215.71,194.37),'T1-PEN':(392.45,358.37),'T2-1BD':(60.62,54.53),'T2-2BD-1':(88.09,80.84),'T2-2BD-2':(97.15,86.29),'T2-3BD':(135.14,122.64),'T2-4BD':(201.28,185.13),'T2-DUP':(183.34,163.98),'T2-PEN':(373.40,337.54)}
    LO={'T1-PEN':223.67,'T1-DUP':125.8,'T2-DUP':109.15,'T2-PEN':215}
    G1={'01':(412,788),'02':(224,788)}
    V={'T1':{'a':{'01':('2BD-1',412,788),'02':('2BD-2',200,788),'03':('3BD',900,776)},'b':{'01':('2BD-1',412,788),'02':('2BD-2',200,788),'03':('3BD',250,320),'04':('2BD-1',655,306),'05':('2BD-2',960,330),'06':('3BD',900,776)},'c':{'01':('2BD-1',412,788),'02':('2BD-2',200,788),'03':('2BD-1',655,306),'04':('2BD-2',960,330)},'d':{'01':('4BD',300,790),'02':('DUP',270,320),'03':('4BD',820,330),'04':('DUP',900,776)},'e':{'01':('4BD',300,790),'02':('4BD',820,330)},'f':{'01':('PEN',300,790),'02':('PEN',820,330)},'g':{}},
       'T2':{'a':{'01':('2BD-1',452,740),'02':('3BD',190,740),'03':('2BD-2',119,320),'04':('1BD',333,320)},'b':{'01':('2BD-1',452,740),'02':('3BD',190,740),'03':('2BD-2',119,320),'04':('1BD',333,320),'05':('2BD-1',643,320),'06':('3BD',929,340),'07':('2BD-2',976,740),'08':('1BD',774,740)},'c':{'01':('4BD',310,750),'02':('DUP',331,293),'03':('4BD',786,320),'04':('DUP',812,760)},'e':{'01':('4BD',310,750),'03':('4BD',786,320)},'f':{'01':('PEN',310,750),'02':('PEN',786,320)},'g':{}}}
    V['T2']['d']=V['T2']['c']; P1={**{t:'a' for t in(3,4,5)},**{t:'b' for t in range(6,19)},19:'c',20:'d',22:'d',21:'e',23:'e',24:'f',25:'g'}; P2={**{t:'a' for t in(3,4,5)},**{t:'b' for t in range(6,20)},21:'c',**{t:'d' for t in(23,25,27,29)},**{t:'e' for t in(22,24,26,28,30)},31:'f',32:'g'}
    gr={}
    for t in range(3,33): gr.setdefault((P1.get(t),P2.get(t)),[]).append(t)
    n=0; tn=lambda ds:'Tầng '+(str(ds[0]) if len(ds)==1 else f'{ds[0]}–{ds[-1]}' if ds==list(range(ds[0],ds[-1]+1)) else ', '.join(map(str,ds)))
    for (a,b),ds in gr.items():
        if ds==[32]: continue
        can={}; ve=[]
        for t,k in(('T1',a),('T2',b)):
            if not k: continue
            ve.append((S.rd(S.F[t][k]),X[t]@tr(t+k),CS[t][k]))
            if V[t][k]: can[t]={so:dict(m=f'{t}-{m}',t=m.split('-')[0],s=L[f'{t}-{m}'][0],d=L[f'{t}-{m}'][1],p=K.dg(X[t],PS_[t][k][so],LO.get(f'{t}-{m}',L[f'{t}-{m}'][0]),t+k+so+m),**dict(zip('xy',K.tl(X[t],(x,y))))) for so,(m,x,y) in V[t][k].items()}; n+=len(V[t][k])*len(ds)
        im,vien=K.ve(ve); idn=(a or '0')+(b or '0'); J['nhom'].append(dict(id=idn,ten=tn(ds),tang=ds,anh=luu('suro-'+idn,im),rong=K.w,cao=K.h,khung=K.khung,vien=vien,can=can))
    assert n==261,n; J['cao']={str(t):round((t-1)*3.35,2) for t in range(3,33)}
    g=lambda t:[[round(a,2),round(b,2)] for a,b in np.array(Polygon(ap(X[t]@tr(t+'b'),CS[t]['b'][0])).buffer(-.6).simplify(.5).exterior.coords)[:-1]]
    return J,{'t1':g('T1'),'t2':g('T2')}

def mo_(c,k):
    q=Polygon(c).buffer(0).buffer(-k).buffer(k,join_style=2).simplify(1.5); q=max(getattr(q,'geoms',[q]),key=lambda z:z.area); return np.array(q.exterior.coords)[:-1]
def river():
    ds=[]; NT={}
    for tw in 'TSH':
        im,A=R.nat('7',tw); NT[tw]=(im,A,[mo_(c,9 if tw=='S' else 11) for c in poly(R.mask(im,'7',tw),1)])
    X,goc=fitpoly(U([Polygon(ap(A3(A),c)*[1,-1]).buffer(0) for im,A,cs in NT.values() for c in cs]),(lambda d:U(d['se']+d['ht']))(tt.river()[1]),(-62,-66))
    def lay(m,tw):   # anh cua ban m, dua ve he ban 7
        im,A=R.nat(m,tw); 
        if m=='7': return im,A3(A)
        i7,A7,_=NT[tw]; k=1.0
        w=lambda i,B:cv2.warpAffine(i,np.array([[B[0,0],0,B[0,2]],[0,B[1,1],B[1,2]]]),(2200,1436),borderValue=(255,255,255))
        bx={'T':(900,440,1290,500),'S':(1000,975,1560,1010),'H':(1690,400,1880,470)}[tw]; x0,y0,x1,y1=bx; a=w(i7,A7); b=w(im,A); r=cv2.matchTemplate(b[y0-45:y1+45,x0-12:x1+12],a[y0:y1,x0:x1],cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r); dx,dy=p[0]-12,p[1]-45; print(m,tw,round(v,3),dx,dy)
        D=np.array([[1,0,-dx],[0,1,-dy],[0,0,1]],float); return im,D@A3(A)
    allp=np.vstack([ap(X@A3(A),c) for im,A,cs in NT.values() for c in cs]); K=Khung(allp,goc,11.5,O('the-river-thu-thiem'))
    PT={1:'1',2:'2',3:'3',4:'4',5:'5',6:'6',**{t:'7' if t%2 else '8' for t in range(7,18)}}; PS={k:v for k,v in PT.items() if k<=11}; PH={2:'3',3:'4',4:'5',5:'6',**{t:'7' if t%2 else '8' for t in range(6,18)}}
    dt={'1B1':56.9,'2B1':76.53,'2B2':81.99,'2B3':83.76,'2B4':83.76,'2B5':83.83,'3B1':119.55,'3B2':125.48,'3B3':125.44,'3B4':126.14,'4B1':185.53,'4B2':185.91,'1B2':None,'1B3':None,'3B5':None}
    UT={'01':('2B1',845,600),'02':('3B1',600,640),'03':('4B',230,575),'04':('4B',230,260),'05':('3B3',610,190),'06':('3B1',915,190),'07':('3B4',1215,190),'08':('3B4',1250,640),'09':('1B1',1015,640)}
    US={'01':('1B1',930,150),'02':('2B4',1050,145),'03':('3B1',1225,130),'04':('3B4',1430,130),'05':('3B4',1430,430),'06':('3B1',1225,430),'07':('2B4',1050,410),'08':('1B1',930,400),'09':('2B4',750,410),'10':('1B1',625,395),'11':('2B4',500,410),'12':('4B',290,375),'13':('4B',290,180),'14':('2B3',500,150),'15':('1B1',625,160),'16':('2B4',745,150)}
    UH={'01':('2B2',555,165),'02':('3B5',770,165),'03':('1B1',835,310),'04':('1B1',835,430),'05':('1B1',835,545),'06':('2B2',840,690),'07':('2B2',840,870),'08':('2B5',830,1040),'09':('3B2',580,875),'10':('2B2',570,660),'11':('2B4',375,440),'12':('3B2',165,455),'13':('3B2',165,215),'14':('2B2',375,165)}
    def PO(tw,t,so):
        if tw=='T': return RT[so if t>1 else {'03':'08','04':'09'}.get(so,so)]
        if tw=='H': return RH[so if t>4 else {'01':'01','02':'12','03':'13','04':'14'}[so]]
        return RS[so if t>5 else {'03':'g3','04':'g4','05':'14','06':'15','07':'16'}.get(so,so) if t==1 else {'12':'14','13':'15','14':'16'}.get(so,so)]
    def cans(tw,t):
        if tw=='T': u=UT if t>1 else {a:(m or UT[b][0],*UT[b][1:]) for a,b,m in(('01','01',0),('02','02',0),('03','08',0),('04','09',0))}
        elif tw=='H': u=UH if t>4 else {a:UH[b] for a,b in(('01','01'),('02','12'),('03','13'),('04','14'))}
        elif t==1: u={**{a:US[b] for a,b in(('01','01'),('02','02'),('05','14'),('06','15'),('07','16'))},'03':('1B2',1170,150),'04':('1B3',1268,130)}
        elif t<6: u={**{k:v for k,v in US.items() if k<'12'},'12':US['14'],'13':US['15'],'14':US['16']}
        else: u=US
        A=X@A3(NT[tw][1]); o={}
        for so,(m,x,y) in sorted(u.items()):
            if m=='4B': m='4B1' if t%2 else '4B2'
            o[so]=dict(m=m,t=m[0]+'BR',s=None,d=dt[m],p=K.dg(A,PO(tw,t,so),dt[m],tw+str(t)+so+m),**dict(zip('xy',K.tl(A,(x,y)))))
        return o
    J=dict(da='the-river-thu-thiem',tongCan=501,toa=['T','S','H'],tenToa={'T':'Tháp Thames','S':'Tháp Seine','H':'Tháp Hudson'},loai={'1BR':'1 phòng ngủ','2BR':'2 phòng ngủ','3BR':'3 phòng ngủ','4BR':'4 phòng ngủ'},cao={},maMau='{toa}{tang2}{so}',nguon='501 căn theo bản vẽ tầng của chủ đầu tư. 12 penthouse và 12 pool villa xem trong hồ sơ dự án.',nhom=[])
    n=0;dem={}; gr={}
    for t in range(1,18): gr.setdefault((PT.get(t),PS.get(t),PH.get(t)),[]).append(t)
    tn=lambda d:'Tầng '+(str(d[0]) if len(d)==1 else ', '.join(map(str,d)))
    LAY={}
    for ks,d in gr.items():
        ve=[];can={}
        for tw,k in zip('TSH',ks):
            if not k: continue
            if (k,tw) not in LAY: LAY[k,tw]=lay(k,tw)
            im,A=LAY[k,tw]; t=d[0]; ref=NT[tw]; inv=np.linalg.inv(A)
            full=tw=='T' and t>1 or tw=='S' and t>5 or tw=='H' and t>4
            if full: cs=[ap(inv@A3(ref[1]),c) for c in ref[2]]
            elif tw=='S' and t>1:
                q=U([Polygon(ap(inv@A3(ref[1]),c)).buffer(0) for c in ref[2]]); e=402; q=q.intersection(Polygon([(e,0),(1700,0),(1700,600),(e,600)])); cs=[np.array(q.exterior.coords)[:-1]]
            else:
                cs=[]
                for c in poly(R.mask(im,k,tw),3): q=Polygon(c).buffer(0).buffer(-10).buffer(10,join_style=2).simplify(1.5); q=max(getattr(q,'geoms',[q]),key=lambda z:z.area); cs.append(np.array(q.exterior.coords)[:-1])
            ve.append((im,X@A,cs)); can[tw]=cans(tw,t); n+=len(can[tw])*len(d)
            for c in can[tw].values(): dem[c['t']]=dem.get(c['t'],0)+len(d)
        im,vien=K.ve(ve); i=f't{d[0]}'; J['nhom'].append(dict(id=i,ten=tn(d),tang=d,anh=luu('river-'+i,im),rong=K.w,cao=K.h,khung=K.khung,vien=vien,can=can))
    print(n,dem); assert n==501 and dem=={'1BR':100,'2BR':177,'3BR':180,'4BR':44}
    J['cao']={str(t):round((t-1)*3.45,2) for t in range(1,18)}
    o={}
    for tw in 'TSH': q=max((Polygon(ap(X@A3(NT[tw][1]),c)).buffer(1.4,join_style=2).buffer(-1.4,join_style=2) for c in NT[tw][2]),key=lambda z:z.area); q=Polygon(q.exterior).buffer(-1.5,join_style=2).buffer(1.5,join_style=2).buffer(1.5,join_style=2).buffer(-1.5,join_style=2).simplify(.9); q=max(getattr(q,'geoms',[q]),key=lambda z:z.area); o[tw]=[[round(a,2),round(b,2)] for a,b in np.array(q.exterior.coords)[:-1]]
    return J,o
if __name__=='__main__':
    import atexit; atexit.register(lambda:print(sorted(KT,key=lambda z:z[1])[:14],sorted(KT,key=lambda z:z[1])[-14:]))
    J,s=suro(); json.dump(J,open('/tmp/mb/suro.json','w'),ensure_ascii=False); K,r=river(); json.dump(K,open('/tmp/mb/river.json','w'),ensure_ascii=False)
    json.dump(dict(suro=s,river=r),open('/tmp/mb/bao.json','w')); print({k:len(v) for a in(s,r) for k,v in a.items()})
