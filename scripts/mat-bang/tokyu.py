"""Mat bang tung tang The Glory, SORA gardens I, II (ban ve Becamex Tokyu, ban dang lai cong khai). Khop: tokyu-khop.json (dong dang anh -> sa ban, do voi chan thap tren anh ve tinh).
Cach dung: python3 tokyu.py <thu muc anh nguon>. Kem duong bao thap (vien_map) cho scripts/mo-hinh/{midori,sora}.py."""
import sys,math,json,os
import numpy as np
from shapely.geometry import Polygon
from shapely import ops
HERE=os.path.dirname(os.path.abspath(__file__)); KH=json.load(open(os.path.join(HERE,'tokyu-khop.json')))
def khac(p,q,d,t=18):            # khe lui giua hai khoi loi: di tu p theo d, sang ngang, ve q
    d=np.array(d,float); e=np.array([d[1],-d[0]]); p,q=np.array(p,float),np.array(q,float); a=np.dot(q-p,d)/2; s1,s2=t+max(a,0),t+max(-a,0); return [tuple(p),tuple(p+d*s1),tuple(q+d*s2),tuple(q)]
N=[(291,274),(598,274),(598,410),(455,410),(455,403),(418,403),(393,392),(325,690),(301,783),(62,783),(62,645),(183,645),(187,657),(200,657),(254,428)]
VIEN={'gl':{'N':N,'S':[(1304-x,y) for x,y in N][::-1]},
 's2':{'A':[(128,673),(70,730),(70,780),(100,815),(182,815),(200,783),(220,815),(277,815),(312,775),(368,712),(405,700),(440,730),(520,815),(607,815),(616,795),(643,770),(643,712),(600,668),(485,558),(460,527),(415,527),(378,552),(345,543),(312,545),(228,628),(163,708)],
       'B':[(95,158),(122,185),(148,158),(210,158),(244,195),(348,312),(382,280),(396,262),(452,200),(497,158),(580,158),(592,182),(617,158),(643,185),(643,238),(595,287),(462,410),(388,410),(372,398),(350,425),(285,427),(235,392),(70,227),(70,187)]},
 's1':{'B':[(68,37),(185,37),(185,55),(220,55),(220,37),(282,37),(282,55),(299,55),(299,37),(375,37),(375,55),(408,55),(408,37),(475,37),(475,55),(490,55),(490,37),(560,37),(560,55),(598,55),(598,33),(712,33),(712,130),(690,130),(690,143),(727,143),(727,233),(690,233),(690,248),(710,248),(710,341),(598,341),(598,322),(578,322),(578,341),(472,341),(472,322),(437,322),(437,341),(337,341),(337,322),(302,322),(302,342),(200,342),(200,325),(180,325),(180,342),(67,342),(67,250),(88,250),(88,234),(51,234),(51,144),(88,144),(88,126),(68,126)],
       'A':[(755,542),*khac((827,612),(866,634),(-1,1)),*khac((922,690),(941,727),(-1,1)),(1016,800),*khac((944,874),(924,908),(-1,-1)),*khac((868,967),(832,986),(-1,-1)),(760,1058),*khac((688,986),(650,965),(1,-1)),*khac((594,908),(574,868),(1,-1)),(500,796),*khac((572,725),(590,690),(1,1)),*khac((648,633),(684,612),(1,1))]}}
CAU={'s2':[(285,425),(310,446),(336,440),(336,520),(345,547),(376,555),(413,527),(413,440),(462,408),(380,395),(345,400)],'gl':[(597,330),(707,330),(707,410),(597,410)]}
# canh quan tren de The Glory, do tren mat bang tang 4 (px anh tang 4)
CQ4={'ho':[(566,640),(570,600),(590,566),(622,548),(662,541),(712,545),(756,563),(786,583),(812,630),(828,680),(832,730),(826,780),(798,828),(505,828),(444,802),(437,772),(450,752),(520,776),(582,780),(628,748),(655,706),(612,694),(574,668)],
 'be':[(460,705),(480,668),(520,655),(552,665),(562,710),(545,736),(490,742)],'nuoc1':[(432,490),(602,490),(596,512),(560,522),(520,505),(480,516),(440,508)],'nuoc2':[(710,490),(880,490),(872,508),(830,516),(790,505),(750,522),(715,512)],
 'tennis':[(87,340),(212,340),(212,580),(87,596)],'san':[(112,387),(186,387),(186,547),(112,547)],'co1':[(1060,345),(1215,345),(1222,440),(1165,482),(1085,476),(1040,430),(1030,370)],'co2':[(1062,500),(1130,500),(1190,560),(1195,640),(1110,660),(1090,610)],
 'co3':[(400,570),(470,530),(515,555),(500,600),(470,640),(425,665),(395,640)],'co4':[(780,520),(870,520),(905,600),(930,720),(920,810),(870,800),(862,690),(830,600)],'co5':[(90,605),(215,610),(205,675),(90,680)],'co6':[(335,760),(430,740),(430,820),(320,828)],'dao':[(618,672),(632,640),(660,622),(695,618),(718,636),(720,662),(700,690),(668,702),(635,700)]}
def canh4(ten): T=KH['gl']; q=[(62+(x-85)*1180/1138,274+(y-338)*509/495) for x,y in CQ4[ten]]; return [(T[0]*x+T[1]*y+T[4],T[2]*x+T[3]*y+T[5]) for x,y in q]
def vien_map(k,ten): T=KH[k]; return [(T[0]*x+T[1]*y+T[4],T[2]*x+T[3]*y+T[5]) for x,y in (CAU[k] if ten=='cau' else VIEN[k][ten])]
if __name__=='__main__':
    from chung import *; from PIL import ImageDraw
    SRC=sys.argv[1]
    def bo(ma,k):
        T=np.array(KH[k]); s=math.hypot(T[0],T[2]); g=math.degrees(math.atan2(T[2],T[0])); D=DuAn(ma,(T[4],T[5]),-g); m=lambda ps:[(x*s,y*s) for x,y in ps]
        return D,s,m
    def anh(f): return Image.open(os.path.join(SRC,f)).convert('RGB')
    def aff(ab): # px map -> px anh, binh phuong toi thieu
        A=np.array([[*a,1] for a,_ in ab],float); B=np.array([b for _,b in ab],float); M=np.linalg.lstsq(A,B,rcond=None)[0]; print('  lech',np.abs(A@M-B).max().round(1),'px'); return lambda x,y:tuple(np.array([x,y,1])@M)
    def khung(v,b=1): P=np.array([p for q in v.values() for p in q]); return (*(P.min(0)-b),*(P.max(0)+b))
    Z={1:.1,2:4.2,3:7.8,**{f:round(11.2+3.35*(f-4),2) for f in range(4,25)},4:11.62}   # tang 4 cat cao hon san mot chut de con ho boi, vuon
    def lop(D,s,m,id,ten,tang,vien,ng,can):
        v={k:m(p) for k,p in vien.items()}; D.them(id,ten,tang,khung(v),[(im,(lambda f:lambda X,Y:f(X/s,Y/s))(f),list(Polygon(v[k]).buffer(b,join_style=2).exterior.coords)) for im,f,k,b in ng],v,{t:{so:(x*s,y*s,*r) for so,(x,y,*r) in ds.items()} for t,ds in can.items()})
    # ---- The Glory
    D,s,m=bo('the-glory','gl'); D.ppm=11
    PN='92 677,152 677,231 635,245 575,259 515,272 458,288 408,302 348,316 302,382 304,434 304,493 304,560 304,548 380,462 378,362 425,348 480,333 540,319 600,304 655,290 735,226 752,166 752,98 752'
    PN=[tuple(map(float,p.split())) for p in PN.split(',')]
    MN="Y9 68.89|Y8' 68.07|Y2 61.95|Y1' 61.26|Y1 61.26|Y1' 61.26|X2' 48.03|X3 48.99|Y3' 61.63|X1 48.63|Y4 69.57|Y4' 69.57|Z2' 85.72|Z1 107.72|Y10' 82.03|Y5 62.83|Y6' 69.49|Y6 69.49|Y6' 69.49|Y7' 68.97|Z3 92.93|Y4 69.57|Y4' 69.57|Z2' 85.72".split('|')
    L={'X':'1PN','Y':'2PN','Z':'3PN'}; doi=lambda c:c[:-1] if c.endswith("'") else c+"'"
    n={str(i+1):(*PN[i],a.split()[0],L[a[0]],float(a.split()[1]),None) for i,a in enumerate(MN)}; sS={k:(1304-v[0],v[1],doi(v[2]),*v[3:]) for k,v in n.items()}
    V=VIEN['gl']; C={**V,'cau':CAU['gl']}; I=lambda x,y:(x,y)
    lop(D,s,m,'5','Tầng 5–21, 23, 24',[*range(5,22),23,24],V,[(anh('gl5.png'),I,k,.6) for k in V],{'N':n,'S':sS}); lop(D,s,m,'22','Tầng 22, vườn nối hai tháp',[22],C,[(anh('gl22.png'),lambda x,y:(x-1,y-3),k,.6) for k in C],{'N':n,'S':sS})
    f4=aff([((62,783),(85,833)),((598,274),(601,338)),((706,274),(706,338)),((1242,783),(1223,833)),((62,645),(85,685)),((1242,645),(1223,685))]); t4=lambda v,o={}:(*v[:2],*o.get('v',(v[2]+'-4' if v[2][:2]!='Y4' and v[2][:2]!='Z2' else v[2],v[3],v[4])),None)
    x1=lambda c:{'v':(c,'1PN',48.63)}; n4={k:t4(n[k],x1("X1'-4") if k=='13' else {}) for k in '1 2 8 9 10 11 12 13 21 22 23 24'.split()}; s4={k:t4(sS[k],x1('X1-4') if k=='13' else {'v':('Z1-4','3PN',98.57)} if k=='14' else {}) for k in '1 2 4 5 6 8 9 10 11 12 13 14 15 17 18 19 21 22 23 24'.split()}
    lop(D,s,m,'4','Tầng 4, tiện ích và căn hộ',[4],C,[(anh('gl4.png'),f4,k,.6) for k in C],{'N':n4,'S':s4})
    LO={'1PN':'1 phòng ngủ','2PN':'2 phòng ngủ','3PN':'3 phòng ngủ'}
    D.luu(toa=['N','S'],tenToa={'N':'Tháp N','S':'Tháp S'},loai=LO,cao=Z,maMau='{toa}.{tang2}.{so}',nguon='992 căn từ tầng 4 đến tầng 24, đúng tổng số chủ đầu tư công bố. Số căn, mẫu và diện tích tim tường theo mặt bằng tầng của Becamex Tokyu.'); soat(D,'/tmp/gl.png')
    # ---- SORA II
    D,s,m=bo('sora-2','s2'); V=VIEN['s2']; C={**V,'cau':CAU['s2']}
    PA='312 712,245 765,140 775,125 712,212 690,268 632,325 580,437 565,498 628,550 680,605 730,545 775,490 722,440 690'; PB='425 280,470 232,530 182,607 215,550 278,497 325,430 378,290 385,225 330,172 277,110 215,185 185,240 232,295 285'
    P={'A':PA,'B':PB}; P={k:[tuple(map(float,p.split())) for p in v.split(',')] for k,v in P.items()}; G={'A':'23233223223221','B':'12232223223222'}
    ma={'A':"Y1 Z1 Y3 Z3 Z5 Y5 Y7 Z7 Y9 Y11 Z9 Y13 Y15 X1",'B':"X2 Y2 Y4 Z2 Y6 Y6 Y8 Z4 Y10' Y10 Z6 Y12 Y14 Y14'"}
    dt={7:{'A':'79.44 99.20 81.19 101.73 98.26 80.38 86.31 96.69 79.74 79.49 97.38 81.08 84.48 53.35','B':'55.35 79.85 74.53 95.71 86.13 86.13 73.04 94.29 86.23 86.06 97.22 79.20 79.64 79.74'},
        6:{'A':'79.44 99.20 81.19 101.73 98.26 80.38 86.31 96.50 79.43 79.49 97.34 81.08 84.44 53.35','B':'55.35 79.85 74.53 95.71 86.01 86.13 73.04 94.29 86.02 85.85 97.22 79.20 79.64 79.74'},
        5:{'A':'79.44 99.20 81.19 101.73 98.26 80.38 86.29 108.96 79.43 79.49 97.34 81.08 84.44 53.35','B':'55.35 79.85 74.53 95.71 86.01 86.13 85.95 100.44 86.02 85.85 97.22 79.20 79.64 79.74'},
        4:{'A':'88.32 116.55 81.19 101.73 106.83 88.21 0 108.81 88.07 87.91 97.34 82.33 88.13 57.85','B':'59.85 88.34 75.36 95.71 88.20 88.32 95.29 88.63 88.23 88.06 99.25 78.90 87.51 88.52'}}
    rieng={5:{'A7':'Y7_5','A8':'Z7_5','A9':'Y9_5-6','A11':'Z9_6','A13':'Y15_5-6','B5':'Y6_5-6','B7':'Y8_5','B8':'Z4_5','B9':"Y10_5-6'",'B10':'Y10_5-6'},6:{'A8':'Z7_6','A9':'Y9_5-6','A11':'Z9_6','A13':'Y15_5-6','B5':'Y6_5-6','B9':"Y10_5-6'",'B10':'Y10_5-6'},7:{},
        4:{**{f'{t}{i+1}':(c[:-1]+"_4'" if c[-1]=="'" else c+'_4') for t in 'AB' for i,c in enumerate(ma[t].split())},'A3':'Y3','A4':'Z3','B4':'Z2','A11':'Z9_6','B6':"Y6_4'",'B8':'Y16_4'}}
    for id,ten,ds,k,(dx,dy),ve in(('7','Tầng 7–22',range(7,23),7,(0,0),V),('6','Tầng 6',[6],6,(14,3.5),V),('5','Tầng 5, phòng tập nối hai tháp',[5],5,(12,9),C),('4','Tầng 4, tiện ích và căn hộ',[4],4,(29,-32),C)):
        can={t:{str(i+1):(*P[t][i],rieng[k].get(f'{t}{i+1}',ma[t].split()[i]),('2PN' if (k,t,i)==(4,'B',7) else G[t][i]+'PN'),None,float(a),*(['Mặt bằng tầng 4 bố trí nhà khách ở vị trí này; bảng diện tích của chủ đầu tư vẫn ghi căn A6'] if (k,t,i)==(4,'A',5) else [])) for i,a in enumerate(dt[k][t].split()) if float(a)} for t in 'AB'}
        lop(D,s,m,id,ten,list(ds),ve,[(anh(f's2-{k}.png'),(lambda dx,dy:lambda x,y:(x+dx,y+dy))(dx,dy),t,.4) for t in (['cau'] if 'cau' in ve else [])+['A','B']],can)
    D.luu(toa=['A','B'],tenToa={'A':'Tháp A','B':'Tháp B'},loai=LO,cao=Z,maMau='{toa}.{tang2}.{so}',nguon='Tầng 4 đến 22: số căn, mẫu và diện tích thông thủy theo mặt bằng tầng của Becamex Tokyu. Chưa có mặt bằng tầng 23, 24.'); soat(D,'/tmp/s2.png')
    # ---- SORA I: ve bang net cua chu dau tu; tang 4 phu mau phan tien ich
    D,s,m=bo('sora-1','s1'); V=VIEN['s1']
    KA=[(500,796),(755,542),(1016,800),(760,1058)]; KB=[(68,37),(712,33),(710,341),(67,342)]
    fA=aff(list(zip(KA,[(136,50),(676,55),(671,605),(132,600)]))); fB=aff(list(zip(KB,[(87,172),(1141,168),(1141,669),(88,673)])))
    A={'a':(655,700,75.4),'b':(850,905,82.2),'c':(853,705,73.5),'d':(675,890,83),'e':(930,805,99.2),'f':(753,625,93.8),'g':(765,990,98.1),'h':(590,797,105)}
    B={'a':(251,90,67.5),'b':(395,292,79.2),'c':(527,90,75.8),'d':(685,190,72.1),'e':(112,190,76.8),'f':(338,90,77.7),'g':(258,292,84.1),'h':(530,292,72.7),'i':(660,292,83.8),'j':(130,292,92.3),'k':(130,88,99.9),'l':(645,85,103.7),'m':(440,90,72.4)}
    c=lambda d,bo_='':{k:(x,y,k,'CH',None,None) for k,(x,y,_) in d.items() if k not in bo_}; ia,ib=anh('s1a5.png'),anh('s1b5.png')
    lop(D,s,m,'5','Tầng 5–22',list(range(5,23)),V,[(ia,fA,'A',.5),(ib,fB,'B',.5)],{'A':c(A),'B':c(B)})
    def phu(im,ds,f):
        im=im.copy(); d=ImageDraw.Draw(im); [d.polygon([f(*p) for p in q],fill='#f0b48c') for q in ds]; return im
    lop(D,s,m,'4','Tầng 4, tiện ích và căn hộ',[4],V,[(phu(ia,[[(500,796),(572,725),(590,690),(648,633),(735,712),(690,755),(700,778),(608,865),(574,868)]],fA),fA,'A',.5),(phu(ib,[[(202,209),(247,209),(247,250),(578,250),(578,342),(202,342)]],fB),fB,'B',.5)],{'A':c(A,'ah'),'B':c(B,'gbh')})
    PA_={'Ph1':(610,755),'Ph2':(815,665),'Ph3':(865,900),'Ph4':(705,945)}; PB_={'Ph1':(118,135),'Ph2':(265,95),'Ph3':(400,95),'Ph4':(610,90),'Ph5':(672,250),'Ph6':(485,295),'Ph7':(190,290)}
    for t,ka,kb in((23,[(125,274),(525,279),(521,686),(121,681)],[(41,367),(566,365),(566,616),(41,617)]),(24,[(642,263),(1052,266),(1046,706),(638,702)],[(656,364),(1183,363),(1183,614),(656,615)])):
        if t==24: ka=[(660,282),(1036,285),(1031,688),(656,684)]; ka=[(ka[i][0]*1.0+[-20,20,20,-20][i],ka[i][1]+[-20,-20,20,20][i]) for i in range(4)]
        gh=[] if t==23 else ['Tầng trên của căn thông tầng, vào từ tầng 23']; q=lambda d:{k:(*p,k,'PH',None,None,*gh) for k,p in d.items()}
        lop(D,s,m,str(t),f'Tầng {t}, penthouse thông tầng'+(' (tầng dưới)' if t==23 else ' (tầng trên)'),[t],V,[(anh('s1a23.png'),aff(list(zip(KA,ka))),'A',.5),(anh('s1b23.png'),aff(list(zip(KB,kb))),'B',.5)],{'A':q(PA_),'B':q(PB_)})
    for g in D.nhom:
        for t,d in(('A',A),('B',B)):
            for k,r in g['can'][t].items():
                if k in d: r['dt']=d[k][2]
    D.luu(toa=['A','B'],tenToa={'A':'Tháp A','B':'Tháp B'},loai={'CH':'Căn hộ','PH':'Penthouse thông tầng'},cao=Z,maMau='{toa}.{tang2}.{so}',nguon='Bản vẽ của Becamex Tokyu ghi mỗi căn bằng chữ cái của mẫu, không phải số căn trên hợp đồng. Tổng 405 đếm theo bản vẽ; các nguồn công bố ghi từ 404 đến 413 căn. Diện tích theo sơ đồ mẫu căn. Tầng 23, 24 là penthouse thông tầng.'); soat(D,'/tmp/s1.png')
