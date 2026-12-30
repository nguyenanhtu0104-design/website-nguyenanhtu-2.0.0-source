"""Chon tung lo The Orchard (368) va Orchard Mansion (94) tren sa ban vung. Can: site plan (b-1.png 260 dpi, mansion.jpg), ban ve tung mau trong mau/.
Vi tri lo lay tu scripts/mo-hinh/sycamore-thap.json. Cach dung: python3 thap_tang.py <thu muc nguon>"""
from chung import *
import sys,cv2
S=sys.argv[1]; F=lambda f:os.path.join(S,f); T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mo-hinh/sycamore-thap.json'))); CQ=T['canh']; T=T['nha']; VS='?v=2.175.0'
def luu(im,ten,w=1100):
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(os.path.join(RA,ten),quality=72,method=6); return 'tang/'+ten+VS
def cat_trang(im,dem=24):
    a=np.array(im.convert('L')); y,x=np.where(a<200); return im.crop((max(0,x.min()-dem),max(0,y.min()-dem),x.max()+dem,y.max()+dem))
def du_an(ma,da,khop,anh,ppm,ten,gon,**k):
    M,t=json.load(open(F(khop))); s=math.hypot(M[0][0],M[1][0]); g=-math.degrees(math.atan2(M[1][0],M[0][0])); D=DuAn(ma,t,g,ppm); c,q=math.cos(D.g),math.sin(D.g)
    nguoc=lambda X,Y:((X-t[0])*c-(Y-t[1])*q,(X-t[0])*q+(Y-t[1])*c); ds=[o for o in T if o['da']==da]; P=np.array([nguoc(*p) for o in ds for p in o['lo']]); K=(*(P.min(0)-9),*(P.max(0)+9)); im=Image.open(F(anh)).convert('RGB'); im=gon(im)
    can={}
    for o in ds:
        a,so=o['ma'].split('-'); x,y=nguoc(*o['tam']); can.setdefault(a,{})[so]=(x,y,*k['tra'](o))
    from shapely.geometry import Polygon; from shapely import ops
    U=ops.unary_union([Polygon([nguoc(*p) for p in o['lo']]).buffer(9) for o in ds]+[Polygon([nguoc(*p) for p in q]).buffer(5) for q in k.get('them_vung',[])]).buffer(8).buffer(-8); U=U if U.geom_type=='Polygon' else max(U.geoms,key=lambda e:e.area)
    D.them('lo',ten,[1],K,[(im,lambda X,Y:(X/s,Y/s),None)],{'khu':list(Polygon(U.exterior).simplify(1).exterior.coords)[:-1]},can); G=D.nhom[0]; W,H=G['rong'],G['cao']
    from PIL import ImageDraw; mk=Image.new('L',(W,H),0); ImageDraw.Draw(mk).polygon([tuple(p) for p in G['vien']['khu']],fill=255); D.anh=Image.composite(D.anh,Image.new('RGB',(W,H),'white'),mk); D.anh.save(os.path.join(RA,f'{ma}-lo.webp'),quality=80,method=6)
    for o in ds:
        a,so=o['ma'].split('-'); r=G['can'][a][so]; r['p']=[[round((x-K[0])*ppm),round((y-K[1])*ppm)] for x,y in (nguoc(*p) for p in o['lo'])]; r.update(k['them'](o))
        for e in('s','d'): 
            if r.get(e) is None: r.pop(e,None)
    D.luu(toa=k['toa'],tenToa=k['tenToa'],loai=k['loai'],cao={1:.12},lo=True,mai=k['mai'],coChu=k['coChu'],maMau='{toa}-{so}',mau=k['mau'],nguon=k['nguon']); D.anh.save('/tmp/'+ma+'.png')
# ---- The Orchard
bang={'TT':('TT','',90.0,176.65),'TTM':('TT','TT',90.0,176.65),'TG':('TG','',90.0,177.23),'TGM':('TGM','',90.0,177.23),'TC':('TC2','',None,176.95),'TCM':('TCM','',None,176.95),'SD':('SD','',160.0,241.63),'SDM':('SD','SD',160.0,241.63),'SDF':('SDF','',160.0,240.83),'SDFM':('SDFM','',160.0,240.83),'SDC':('SDC','',203.9,241.63),'SDCM':('SDCM','',203.08,241.63),
'V1':('V1','',192.0,250.36),'V1M':('V1','V1',192.0,250.36),'V2':('V2','',271.9,287.03),'V2M':('V2M','',266.1,287.03),'V3.1':('V31','',255.6,245.08),'V3.1M':('V31M','',311.2,245.08),'V3.2':('V32','',304.1,254.1),'V3.2M':('V32M','',258.9,254.1)}
anh={}; mau={}
for b,(f,td,dat,san) in bang.items():
    if f not in anh: im=Image.open(F(f'mau/{f}.jpg')).convert('RGB').crop((60,1640,3440,4560)); im=im.point(lambda v:0 if v<90 else 255 if v>246 else int((v-90)/156*255*.86)); anh[f]=luu(cat_trang(im),f'lo-{f.lower()}.webp',1000)
    for m in ([b+'-'+c for c in 'ABC'] if b[0]=='T' else [b]): mau[m]={'anh':anh[f],**({'tuongDuong':td+', lật gương'} if td else {})}
datC={'T1-01':157,'T1-10':157,'T2-01':157,'T2-16':157,'T3-01':157,'T3-25':157,'T4-01':135,'T4-26':135,'T5-01':135,'T1-09':157,'T1-16':157,'T2-15':157,'T2-30':157,'T3-24':157,'T3-50':157,'T4-25':127.1,'T4-53':127.1,'T5-19':127.1}
def traO(o): b=o['mau'].split('-')[0]; return o['mau'],'T' if b[0]=='T' else 'SD' if b[:2]=='SD' else 'V',None,None
def themO(o): b=bang[o['mau'].split('-')[0]]; return {'dat':datC.get(o['ma'],b[2]),'dh':1,'xd':b[3]}
def gonO(im): 
    a=np.array(im); a[:250,:720]=255; a[250:560,2200:]=255; a[560:900,2560:]=255; a[1818:]=255; a[1500:,:330]=255; return Image.fromarray(a)
L=lambda p,n:[f'{p}{i}' for i in n]
if __name__=='__main__':
    du_an('the-orchard','o','khop.json','b-1.png',6,'Sơ đồ phân lô',gonO,tra=traO,them=themO,toa=L('T',range(1,6))+L('SD',range(1,8))+L('DV',range(1,12)),tenToa={},loai={'T':'Nhà phố liền kề','SD':'Biệt thự song lập','V':'Biệt thự đơn lập'},mai=17,coChu=1.75,mau=mau,
      nguon='Mã lô theo sơ đồ phân lô, mẫu nhà theo sơ đồ vị trí trên bản vẽ từng mẫu của CapitaLand. Diện tích đất là diện tích điển hình của mẫu; số từng lô theo hợp đồng.')
    mm={}
    for n in('V1A','V1B','V2A','V2B'):
        a,b=[Image.open(F(f'mau/{n}-{i}.png')).convert('RGB') for i in(1,2)]; b=b.crop((0,0,b.width,int(b.height*.79))); o=Image.new('RGB',(1565,a.height+b.height),a.getpixel((2,a.height-2))); o.paste(a,(0,0)); o.paste(b,(0,a.height)); mm[n]={'anh':luu(o,f'lo-m-{n.lower()}.webp',1300)}
    for n in('SD1A','SD1B','SD1C'):
        a,b,c=[np.array(Image.open(F(f'mau/{n}-{i}.png')).convert('RGB')) for i in(1,2,3)]; r=cv2.matchTemplate(b,c[20:180],cv2.TM_CCOEFF_NORMED); y=int(np.argmax(r.max(1)))-20; print(n,'noi',y,r.max().round(3)); o=np.vstack([a,b[90:y],c]); mm[n]={'anh':luu(Image.fromarray(o),f'lo-m-{n.lower()}.webp',1100)}
    def gonM(im): a=np.array(im); a[:495]=(240,244,226); a[3345:]=(240,244,226); a[1000:1360,480:720]=(240,244,226); a[2740:3010,1380:2380]=(240,244,226); return Image.fromarray(a)
    du_an('orchard-mansion','m','khopm.json','mansion.jpg',8,'Tổng mặt bằng',gonM,tra=lambda o:(o['mau'],'G' if o['mau'][:2]=='SD' else 'H' if o['mau'][:2]=='V1' else 'C',None,None),them=lambda o:{'dat':o['dat'],'xd':o['san']},toa=L('SD',range(8,13))+L('DV',range(12,21)),tenToa={},loai={'G':'Biệt thự vườn (Garden Mansion)','H':'Dinh thự đồi (Hillside Mansion)','C':'Dinh thự đồi căn góc (Corner Hillside Mansion)'},them_vung=[CQ['hoMc'],CQ['nhaMc']],mai=20,coChu=2.1,mau=mm,
      nguon='Mã lô, mẫu và diện tích từng căn theo danh sách căn và tổng mặt bằng của CapitaLand. Số liệu có thể thay đổi theo phê duyệt của cơ quan nhà nước.')
