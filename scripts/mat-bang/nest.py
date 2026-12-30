"""Mat bang tang The Nest cho sa ban vung: ghep hai thap tu sa ban rieng cua du an, khop vao duong bao trong scripts/mo-hinh/nest.json. Cach dung: python3 nest.py"""
from chung import *
from shapely.geometry import Polygon
from shapely import ops
HE=os.path.dirname(os.path.abspath(__file__)); N=os.path.join(HE,'../../assets/tools/midori-the-nest-sa-ban'); MB=json.load(open(N+'/mat-bang.json')); CH={c['ma']:c for c in json.load(open(N+'/can-ho.json'))['can']}
F={f['ten']:Polygon([(x,540-y) for x,y in f['p']]) for f in json.load(open(HE+'/../mo-hinh/nest.json'))['floors']}
D=DuAn('the-nest',(-281.6,-501.6),-168.5,13); g=D.g; ng=lambda x,y:((x-D.tam[0])*math.cos(g)-(y-D.tam[1])*math.sin(g),(x-D.tam[0])*math.sin(g)+(y-D.tam[1])*math.cos(g))
def trang(m,p): k=m['khung']; u=(p[0]/m['rong']-.5)*k['rong']; v=(p[1]/m['cao']-.5)*k['cao']; r=math.radians(k['xoay']); return k['tam'][0]+u*math.cos(r)+v*math.sin(r), k['tam'][1]-u*math.sin(r)+v*math.cos(r)
Dx={}
for t,ten in(('e','Tháp East · tầng 6–24'),('w','Tháp West · tầng 6–15')):
    m=next(q for q in MB[t]['mb'] if '6' in q['tang']); U=ops.unary_union([Polygon([trang(m,p) for p in c['poly']]).buffer(.4) for c in m['can']]); a,b=U.bounds,F[ten].bounds; Dx[t]=((b[0]+b[2]-a[0]-a[2])/2,(b[1]+b[3]-a[1]-a[3])/2); print(t,Dx[t],'co', [round(a[2]-a[0],1),round(a[3]-a[1],1)],[round(b[2]-b[0],1),round(b[3]-b[1],1)])
LOAI={'ST':'Studio','1BR':'1PN','1BRP':'1PN+ 1WC','1BRQ':'1PN+ 2WC','2BR1':'2PN 1WC','2BR':'2PN 2WC','2BRP':'2PN+','3BR':'3PN','PH':'Penthouse'}
def tang(id,ten,ds,**ph):
    ng_=[]; vien={}; can={}; pt=[]
    for t,l in ph.items():
        m=next(q for q in MB[t]['mb'] if str(l) in q['tang']); ia=Image.open(os.path.join(N,m['anh'].split('?')[0])).convert('RGBA'); im=Image.new('RGB',ia.size,'white'); im.paste(ia,(0,0),ia); f=lambda p,m=m,t=t:(lambda q:ng(q[0]+Dx[t][0],q[1]+Dx[t][1]))(trang(m,p))
        o=np.array(f((0,0))); s=m['rong']/m['khung']['rong']; W,H=m['rong'],m['cao']; V=[f(p) for p in((0,0),(W,0),(W,H),(0,H))]; ng_.append((im,lambda X,Y,o=o,s=s:((X-o[0])*s,(Y-o[1])*s),V))
        a=np.array(ia)[...,3]>128
        from scipy import ndimage as nd; import cv2
        a=(nd.binary_closing(np.pad(a,40),np.ones((9,9))))[40:-40,40:-40]; a=nd.binary_opening(a,np.ones((15,15))); cs,_=cv2.findContours(a.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        for i,c in enumerate(cs):
            if cv2.contourArea(c)>4000: vien[f'{t}{i}']=[f(p) for p in cv2.approxPolyDP(c,2.5,True)[:,0].tolist()]; pt+=vien[f'{t}{i}']
        T=t.upper(); can[T]={}
        for c in m['can']:
            ma=[CH.get(f'{T}{q}{c["so"]}') for q in m['tang']]; ma=[q for q in ma if q]; x,y=[sum(q)/2 for q in((min(p[0] for p in c['poly']),max(p[0] for p in c['poly'])),(min(p[1] for p in c['poly']),max(p[1] for p in c['poly'])))]
            if len({(q['mau'],q['thongThuy']) for q in ma})>1: print('khac mau',T,c['so'],{(q['mau'],q['thongThuy']) for q in ma})
            can[T][c['so']]=(*f((x,y)),ma[0]['mau'] if ma else c['loai'],c['loai'],None,ma[0]['thongThuy'] if ma else None)
    P=np.array(pt); D.them(id,ten,ds,(*(P.min(0)-1),*(P.max(0)+1)),ng_,vien,can)
tang('4','Tháp West, tầng 4 hồ bơi',[4],w=4); tang('5','Tầng 5, sân vườn',[5],e=5,w=5); tang('6','Tầng 6–15',[*range(6,16)],e=6,w=6); tang('16','Tầng 16',[16],e=16,w=16); tang('17','Tháp East, tầng 17–23',[*range(17,24)],e=17); tang('24','Tháp East, tầng 24',[24],e=24); tang('25','Tháp East, tầng 25 hồ bơi và penthouse',[25],e=25)
D.luu(toa=['E','W'],tenToa={'E':'East','W':'West'},loai=LOAI,cao={f:round(10.8+(f-3)*3.3,2) for f in range(3,26)},nhanTang={'W':{'12':'12A','13':'12B','14':'12C'}},maMau='{toa}{tang}{so}',moCan='/assets/tools/midori-the-nest-sa-ban/index.html#can={ma}',nguon='Mã căn, mẫu căn và diện tích theo mặt bằng tầng của Becamex Tokyu. Giá, phiếu tính và layout từng căn nằm ở giỏ hàng The Nest.')
soat(D,'/tmp/nest.png')
