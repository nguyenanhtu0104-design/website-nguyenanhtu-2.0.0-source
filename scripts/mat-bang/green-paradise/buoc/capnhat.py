import json,re,cv2,numpy as np,math
from chieu import *
from ranh9 import R9
from PIL import Image
from scipy import ndimage as nd
cu=json.load(open('cu.json')); h=cu['html']; i=h.index('window.SB_DA = ')+15; DA,n=json.JSONDecoder().raw_decode(h[i:]); VER='2.202.0'
RN=p9(R9); DA['ranh']['diem']=[[round(a,6),round(b,6)] for a,b in(ll(*p) for p in RN)]
# nen tong mat bang chieu lai
x0,y0=RN.min(0)-20; x1,y1=RN.max(0)+20; mp=3.5; W,H=int((x1-x0)/mp),int((y1-y0)/mp); q=np.float32([[0,0],[1000,0],[0,1000]])
im=cv2.imread(A+'images/articles/vinhome-green-paradise/09-2048.webp'); M=cv2.getAffineTransform(q,np.float32([((x-x0)/mp,(y1-y)/mp) for x,y in p9(q)])); a=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC); mk=np.zeros((H,W),np.uint8); cv2.fillPoly(mk,[np.int32(np.c_[(RN[:,0]-x0)/mp,(y1-RN[:,1])/mp])],255); mk=cv2.GaussianBlur(cv2.dilate(mk,np.ones((5,5))),(0,0),1.2)
Image.fromarray(np.dstack([a[...,::-1],mk])).save(D+'phoi-canh.webp',quality=80,method=6)
DA['phoiCanh'].update(anh='/assets/tools/green-paradise-sa-ban/phoi-canh.webp?v='+VER,tam=[round((x0+x0+W*mp)/2,1),round((y1+y1-H*mp)/2,1)],rong=round(W*mp,1),cao=round(H*mp,1))
z=lambda x,y:p9([(x,y)])[0]
K={'haven-bay':((560,680),5200,.62,.15),'green-bay':((1470,370),3300,.62,-.35),'grand-island':((1040,790),4200,.6,.2),'paradise':((1725,715),4300,.6,0)}
for k in DA['khu']:
    (c,d,p,y)=K[k['key']]; X,Y=z(*c); k['nhan']=[round(X,1),round(540-Y,1),40]; DA['khuView'][k['key']]=dict(tx=round(X,1),ty=round(Y,1),tz=0,dist=d,pitch=p,yaw=y)
    if k['key'] in('grand-island','paradise'): k['sub']=k['sub'].replace('xem trên nền tổng mặt bằng','nhà là khối minh họa theo dãy lô, chưa có mã')
    if k['key']=='haven-bay': k['sub']='771,1 ha · khu A · 3.161 lô, 2.866 lô có mã, tô màu theo mẫu thiết kế; dải biển và phía nam là khối minh họa'
DA['home'].update(tx=-900,ty=150,dist=16500); DA['xaNhat']=19000; DA['cao']['tang']=5.6
DA['matBang']='mat-bang.json?v='+VER; DA['congTrinh']='/assets/tools/green-paradise-sa-ban/cong-trinh.json?v='+VER
DA['phoiCanh']['ghi']='Tổng mặt bằng chủ đầu tư (11/2026) dán lên bản đồ thật. Kéo để so với cảnh quan 3D.'; DA['cumNho']=5
s=h[:i]+json.dumps(DA,ensure_ascii=False,separators=(',',':'))+h[i+n:]; open(D+'index.html','w').write(s)
ct=cu['ct']
def dich(X,Y): 
    q=moi([(X,540-Y),(X+50,540-Y),(X,540-Y+50)]); return q[0],np.hypot(*(q[1]-q[0]))/50,np.hypot(*(q[2]-q[0]))/50,math.degrees(math.atan2(*(q[1]-q[0])[::-1]))
MO=json.load(open('moc-a0.json')); tb=lambda k:np.array(MO[k]).mean(0)
VT={'ritz':((595,1078),36,[520,.42,-2.6]),'ks-vap':((-5140,-1110),62,[620,.42,-.9]),'intercon':(None,42,[480,.42,2.6]),'hyatt':((-1500,-30),98,[620,.32,.6]),'ks-25':(tuple(tb('ks25c')),98,[520,.32,.5]),'van-phong':((-935,330),64,[420,.36,.5]),'vinmec-paradise':((2245,-262),32,[460,.42,-.25]),'vincom-plaza':(None,None,None),'thap-108':(None,None,None)}
from shapely.geometry import Polygon as _P
TT={k:_P(MO[k]).centroid.coords[0] for k in('ritz','ic','qt','luxury')}
for c in ct['congTrinh']:
    c0=list(c['tam']); p,cao_,g=VT[c['id']]
    if c['id']=='intercon': p=TT['ic']
    if c['id']=='ritz': p=TT['ritz']
    if c['id']=='thap-108': c.update(phu='Khối minh họa · Mũi Danh Vọng',moTa='Công trình biểu tượng ở Mũi Danh Vọng, báo chí nêu cao gần 600 m. Khối dựng theo phối cảnh chủ đầu tư: thân ba bậc, đế thương mại, cụm căn hộ bao quanh. Chưa có bản vẽ và mốc tiến độ được công bố.',tam=[4650,1980],cao=598,khoi=[],goc=[1500,.32,-.6]); continue
    if p is None:      # Vincom Plaza Vinh Ngoc: giu khoi cu, chuyen vi tri
        o=np.array(z(1465,250),float); c['tam']=[round(o[0],1),round(540-o[1],1)]
        for k in c['khoi']: q=(o[0]+k[0]-c0[0],o[1]-(k[1]-c0[1])); k[0],k[1]=round(q[0],1),round(540-q[1],1)
        continue
    c.update(tam=[round(float(p[0]),1),round(540-float(p[1]),1)],cao=cao_,khoi=[],goc=g); c['moTa']=c['moTa'].replace('khối minh hoạ theo khu đất, số tầng theo công bố','khối minh hoạ dựng theo phối cảnh, vị trí theo khu đất').replace('khối minh hoạ theo khu đất','khối minh hoạ dựng theo phối cảnh, vị trí theo khu đất').replace('khối minh hoạ.','khối minh hoạ dựng theo phối cảnh, vị trí theo khu đất.')
n_=lambda id,ten,phu,mo,x,y,cao,g:dict(id=id,ten=ten,phu=phu,moTa=mo,tam=[round(float(x),1),round(540-float(y),1)],cao=cao,khoi=[],goc=g)
ct['congTrinh']+=[n_('nha-hat','Nhà hát Sóng Xanh','Khối minh họa · khai trương dự kiến 1/11/2027','Blue Waves Theatre, 7 ha bên biển hồ, do Gensler thiết kế: nhà hát lớn 3.500 chỗ và nhà hát nhỏ 1.500 chỗ, kèm trung tâm hội nghị. Mái dựng theo phối cảnh, vị trí theo tổng mặt bằng.',-1140,25,42,[620,.38,2.7]),
 n_('landmark-harbour','Landmark Harbour','Khối minh họa · Mũi Danh Vọng','Cảng tàu và bến du thuyền ở đầu Mũi Danh Vọng, theo tổng mặt bằng và phối cảnh chủ đầu tư. Chưa có mốc tiến độ được công bố.',5030,-1732,16,[700,.45,-.9]),
 n_('vinwonders','Quần thể vui chơi giải trí','Khối minh họa · 122 ha','Công viên chủ đề, công viên nước, vườn thú safari ven đại đô thị và khu Winter Wonderland theo ghi chú trên tổng mặt bằng 10/2025. Núi đá, nhà trò chơi, hồ, lối đi đặt theo hình trên tổng mặt bằng; lâu đài, đu quay, tàu lượn và máng trượt là hình minh họa.',-6040,-800,70,[1150,.55,-.5]),
 n_('san-golf','Bộ đôi sân golf 18 lỗ','155 ha','Hai sân golf 18 lỗ giữa Vịnh Tiên và khu trung tâm. Đường bóng, green, hố cát, hồ và hàng cây vẽ theo tổng mặt bằng 10/2025; nhà câu lạc bộ là khối minh họa.',-2700,120,14,[1700,.6,.2]),
 n_('welcome-park','Quảng trường chào đón Welcome Park','Khối minh họa · 13,4 ha','Hồ cảnh quan, nhà giữa hồ và biểu tượng hai cánh trắng ở cửa ngõ dự án, dựng theo phối cảnh chủ đầu tư.',-1860,655,44,[560,.45,-2.3]),
 n_('quang-truong-bien','Quảng trường lễ hội biển','Khối minh họa','Quảng trường lễ hội ven biển phía nam với sân khấu mái vòm, dựng theo phối cảnh chủ đầu tư, vị trí theo tổng mặt bằng.',*TT['qt'],24,[560,.45,2.7]),
 n_('vincom-luxury','Vincom Center Luxury','Khối minh họa · 2 ha','Trung tâm thương mại trên khu đất 2 ha cạnh Vinmec ở The Paradise. Khối dựng theo phối cảnh, vị trí theo tổng mặt bằng.',*TT['luxury'],28,[420,.42,.5])]
json.dump(ct,open(D+'cong-trinh.json','w'),ensure_ascii=False,separators=(',',':'))
gr=cu['gr']; gr.update(trangThai='dong-dang-de-bao-31-12-2026',phuongPhap='Đồng dạng 7,389 m mỗi điểm ảnh trên ảnh 09, xoay -0,87°, khớp đại lộ và đê bao thấy trên ảnh Esri: bờ biển hồ lệch dưới 90 m, Vịnh Ngọc lệch khoảng 30 m so với đê. Bản vẽ khu B (ảnh 35) 2,090 m mỗi điểm ảnh, trùng diện tích ghi trên thửa. Mép biển là chân đê thật, rộng hơn mép đất trên tổng mặt bằng 100-280 m. Bản cũ gán nhầm ghim trên đại lộ thành nút giao đi thị trấn Cần Thạnh.',luuY=gr['luuY'])
gr['mocCu']=gr.pop('moc'); json.dump(gr,open(D+'georef.json','w'),ensure_ascii=False,indent=1)
# cum
t=json.load(open('/home/claude/site/scripts/mat-bang/green-paradise/cum.json')); C=[]
def cum(id,ten,x,y,R,xa,**k): C.append(dict(id=id,ten=ten,tep=id+'.bin',tam=[round(x,2),round(540-y,2)],R=R,xa=xa,**k))
KH=json.load(open('/home/claude/site/scripts/mat-bang/green-paradise/khung.json')); a,b,c,d=KH['nen']; cum('gp-nen','Nền toàn khu',(a+c)/2,(b+d)/2,7300,40000,nhe=1,khongBong=1,keo=1); a,b,c,d=KH['vn']; cum('gp-vn','Nền Vịnh Ngọc',(a+c)/2,(b+d)/2,2200,9000,nhe=1,khongBong=1,keo=1)
for o_,ten,xa in(('vw','Nền VinWonders',6200),('vt','Nền Vịnh Tiên, sân golf',6800),('tt','Nền trung tâm',6200),('dao','Nền Đảo Mặt Trời',7500),('mui','Nền Mũi Danh Vọng',6800)): a,b,c,d=[float(q) for q in np.load(f'/home/claude/site/scripts/mat-bang/green-paradise/lop-{o_}.npz')['khung'][:4]]; cum('gp-'+o_,ten,(a+c)/2,(b+d)/2,round(math.hypot(c-a,d-b)/2),xa,nhe=1,khongBong=1,keo=1)
cum('gp-cau','Cầu',700,-200,6500,9000,nhe=1,khongBong=1); cum('gp-hat','Nhà hát Sóng Xanh',-1130,20,440,16000,ct=['nha-hat'],nhe=1); cum('gp-108','Mũi Danh Vọng',4760,-1560,560,16000,ct=['thap-108','landmark-harbour'],nhe=1)
for i,ten,x,y,R,xa,ct_ in(('gp-vui','VinWonders',-6060,-830,1080,5200,['vinwonders']),('gp-golf','Sân golf',-2720,180,1280,3600,['san-golf']),('gp-kst','Khách sạn cạnh VinWonders',-5150,-1080,780,5200,['ks-vap']),('gp-ttam','Khách sạn, văn phòng, Welcome Park',-1430,250,760,5200,['hyatt','ks-25','van-phong','welcome-park']),('gp-vmec','Vinmec, Vincom Center Luxury',2320,-180,300,5200,['vinmec-paradise','vincom-luxury']),('gp-qtl','Quảng trường lễ hội biển',*map(round,TT['qt']),230,4200,['quang-truong-bien']),('gp-ritz','Khách sạn',*map(round,TT['ritz']),200,5200,['ritz']),('gp-ic','Khách sạn',*map(round,TT['ic']),200,5200,['intercon'])): cum(i,ten,x,y,R,xa,ct=ct_)
for k,v in t.items():
    if k[3]=='n': cum(k,'Vịnh Ngọc',v[0],v[1],v[2],2300,loMau='green-bay',tamLo=[v[3],round(540-v[4],1)])
    elif k[3]=='t': cum(k,'Vịnh Tiên',v[0],v[1],v[2],2300,loMau='haven-bay',tamLo=[v[3],round(540-v[4],1)])
    else: cum(k,'Khối minh họa',v[0],v[1],v[2],3000)
json.dump(C,open('cum.json','w'),ensure_ascii=False)
