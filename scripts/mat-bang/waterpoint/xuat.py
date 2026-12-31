"""Waterpoint: nhap Solaria Rise vao sa ban chung, dua du 274 lo The Aqua len sa ban.
Ghi mat-bang.json, can-ho.json, layout.json, chan-thap.json, chinh-sach.json cua assets/tools/waterpoint-sa-ban. Chay lai nhieu lan khong nhan doi du lieu.
Cach dung: python3 xuat.py   (sau khi co waterpoint.json)"""
import json,math,os,re,numpy as np
from shapely.geometry import Polygon
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,'../../../assets/tools/waterpoint-sa-ban/'); S=os.path.join(H,'../../../assets/tools/solaria-rise-sa-ban/')
D=json.load(open(H+'/waterpoint.json')); doc=lambda p:json.load(open(p,encoding='utf-8'))
def ghi(p,d): open(p,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n')
f=math.radians(10.655); mLat=111132.92-559.82*math.cos(2*f)+1.175*math.cos(4*f); mLon=111412.84*math.cos(f)-93.5*math.cos(3*f)
DX,DY=(106.4481247-106.452)*mLon,-(10.6538186-10.655)*mLat          # sa ban Solaria -> Waterpoint, y huong xuong
MB=doc(W+'mat-bang.json'); CAN=doc(W+'can-ho.json'); LAY=doc(W+'layout.json'); CH=doc(W+'chan-thap.json')
# ---- The Aqua: hop chon lo va da giac tung lo
can={c['ma']:c for c in CAN['can']}
def lo_aqua(k,dk):
    N=[o for o in D['aqua'] if dk(int(o['ma'][1:].split('-')[0]))]; P=[Polygon(o['P']) for o in N]; X=np.array([p for q in P for p in q.exterior.coords]); x0,y0=X.min(0)-12; x1,y1=X.max(0)+12; r=3.; hop=[];cs=[]
    for o,q in zip(N,P):
        b_,n_=o['ma'][1:].split('-'); ma=f'AQU-D{int(b_):02d}.{n_}'; g=math.radians(o['g']); c=q.centroid; e=np.array(q.exterior.coords)-[c.x,c.y]; u=e@[math.cos(g),math.sin(g)]; v=e@[-math.sin(g),math.cos(g)]; cu,cv=(u.max()+u.min())/2,(v.max()+v.min())/2; x=c.x+cu*math.cos(g)-cv*math.sin(g); y=c.y+cu*math.sin(g)+cv*math.cos(g)
        t=can[ma]['soTang'] if ma in can else tang(o); hop.append([round(x,2),round(540-y,2),round(float(v.max()-v.min()),2),round(float(u.max()-u.min()),2),round(o['g']-90,2),1,t,f'{ma} · {t} tầng',ma]); toa,so=ma.rsplit('.',1)
        cs.append(dict(toa=toa,so=so,loai=can[ma]['loai'] if ma in can else o['l'],mau=o['m'],poly=[[round((a-x0)*r),round((y1-b)*r)] for a,b in q.exterior.coords[:-1]]))
    old=MB[k]['mb'][0]; w,h=round((x1-x0)*r),round((y1-y0)*r); MB[k]=dict(rong=w,cao=h,hop=hop,mb=[dict(ten=old['ten'],tang=['1'],anh=old['anh'],rong=w,cao=h,khung=dict(tam=[round((x0+x1)/2,2),round(540-(y0+y1)/2,2)],rong=round(x1-x0,2),cao=round(y1-y0,2),xoay=0),can=cs)],**{q:v for q,v in MB[k].items() if q not in('rong','cao','hop','mb')}); CH['khoi'][k]=MB[k]['mb'][0]['khung']
import sys; sys.path.insert(0,H+'/../../mo-hinh')
MAI_DOC=set("VB1.2 VB3.2 VB2.2 VB2.2A VC1.1 VC1.1A VC1.1B VC2.2 VC2.2A VC2.2a' VC8.1 VA1 VA1A VA4 VA5 VA5A VA6 VB7.2 VB8.1 VB9.2 VC9.1 VC5.1A VC6.2A VC1.2 VC1.2B VC4.2 VC5.1 VC6.1 VC8.2 VA4A VB8.2 VB7.1 VB9.1".split())
def tang(o): return 3 if o['ma']=='D4-01' else 2 if (o['m'] in MAI_DOC or not o['m']) else 3
lo_aqua('aqua1',lambda b:b<=15); lo_aqua('aqua2',lambda b:b>15)
# ---- Solaria Rise: doi khoa a, b, c, d thanh sra..srd, doi toa do, duong dan anh tuyet doi
K=dict(a='sra',b='srb',c='src',d='srd'); m=doc(S+'mat-bang.json'); R='/assets/tools/solaria-rise-sa-ban/'; dd=lambda x,y:[round(x+DX,2),round(y+DY,2)]
for k,n in K.items():
    v=json.loads(json.dumps(m[k])); 
    for h in v['hop']: h[0],h[1]=dd(h[0],h[1])
    for b in v['bao']: b['dinh']=[dd(*p) for p in b['dinh']]
    for q in v['mb']:
        q['anh']=R+q['anh'] if not q['anh'].startswith('/') else q['anh']
        if q.get('khung'): q['khung']['tam']=dd(*q['khung']['tam'])
    MB[n]=v; c=json.loads(json.dumps(doc(S+'chan-thap.json')['khoi'][k])); c['tam']=dd(*c['tam']); CH['khoi'][n]=c
cs=doc(S+'can-ho.json')['can']; CAN['can']=[c for c in CAN['can'] if not c['phanKhu'].startswith('sr')]+[dict(c,phanKhu=K[c['phanKhu']]) for c in cs]
for k,n in K.items(): LAY['khu'][n]=[dict(l,anh=l['anh'] if l['anh'].startswith('/') else R+l['anh']) for l in doc(S+'layout.json')['khu'][k]]
CH['nguon']='The Aqua: đường bao từng nhà đọc từ mặt bằng của chủ đầu tư (bản 14/11, 274 lô), khớp ảnh vệ tinh theo 7 mốc cố định và mái nhà đã xây; sai số giữa đường bao và mái thật khoảng 1 m ở phần lớn lô, tối đa khoảng 3 m. Park Village, Rivera Nagomi: tâm lô theo nhãn trên mặt bằng của chủ đầu tư, sai số 3–6 m. Solaria Rise: khối tháp theo mặt bằng tầng, lệch 1–10 m.'
for p,d in(('mat-bang.json',MB),('can-ho.json',CAN),('layout.json',LAY),('chan-thap.json',CH)): ghi(W+p,d)
print({k:(len(v['hop']),len(v['mb'])) for k,v in MB.items()},len(CAN['can']),{k:len(v) for k,v in LAY['khu'].items()}); print({k:v['tam'] for k,v in CH['khoi'].items()})
# so voi cac hop cu
