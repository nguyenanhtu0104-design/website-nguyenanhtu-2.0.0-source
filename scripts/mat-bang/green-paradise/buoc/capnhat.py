import json,re,cv2,numpy as np,math
from chieu import *
from ranh9 import R9
from PIL import Image
from scipy import ndimage as nd
cu=json.load(open('cu.json')); h=cu['html']; i=h.index('window.SB_DA = ')+15; DA,n=json.JSONDecoder().raw_decode(h[i:]); VER='2.200.0'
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
    if k['key'] in('grand-island','paradise'): k['sub']=k['sub'].replace('xem trên nền tổng mặt bằng','chưa có mã lô')
DA['home'].update(tx=-900,ty=150,dist=16500); DA['xaNhat']=19000; DA['cao']['tang']=5.6
DA['matBang']='mat-bang.json?v='+VER; DA['congTrinh']='/assets/tools/green-paradise-sa-ban/cong-trinh.json?v='+VER
DA['phoiCanh']['ghi']='Tổng mặt bằng chủ đầu tư (11/2026) dán lên bản đồ thật. Kéo để so với cảnh quan 3D.'; DA['cumNho']=5
s=h[:i]+json.dumps(DA,ensure_ascii=False,separators=(',',':'))+h[i+n:]; open(D+'index.html','w').write(s)
ct=cu['ct']
def dich(X,Y): 
    q=moi([(X,540-Y),(X+50,540-Y),(X,540-Y+50)]); return q[0],np.hypot(*(q[1]-q[0]))/50,np.hypot(*(q[2]-q[0]))/50,math.degrees(math.atan2(*(q[1]-q[0])[::-1]))
VT={'ritz':z(1237,441),'ks-vap':z(473,743),'intercon':z(572,895),'hyatt':(-1490,-30),'ks-25':(-1040,290),'van-phong':(-945,312),'vinmec-paradise':z(1466,617),'vincom-plaza':z(1465,250),'thap-108':(4650,-1440)}
for c in ct['congTrinh']:
    c0=list(c['tam']); o=np.array(VT[c['id']],float); f=1; c['tam']=[round(o[0],1),round(540-o[1],1)]; 
    for k in c['khoi']: p=(o[0]+k[0]-c0[0],o[1]-(k[1]-c0[1])); k[0],k[1],k[2],k[3],k[4]=round(p[0],1),round(540-p[1],1),round(k[2]*f,1),round(k[3]*f,1),round(k[4],2)
    if 'Mũi' in c['phu'] and '108' in c['ten']: c.update(phu='Khối minh họa · Mũi Danh Vọng',moTa='Công trình biểu tượng ở Mũi Danh Vọng, báo chí nêu cao gần 600 m. Khối dựng theo phối cảnh chủ đầu tư: thân ba bậc, đế thương mại, cụm căn hộ bao quanh. Chưa có bản vẽ và mốc tiến độ được công bố.',tam=[4650,1980],cao=598,khoi=[],goc=[1500,.32,-.6])
ct['congTrinh']+=[dict(id='nha-hat',ten='Nhà hát Sóng Xanh',phu='Khối minh họa · khai trương dự kiến 1/11/2027',moTa='Blue Waves Theatre, 7 ha bên biển hồ, do Gensler thiết kế: nhà hát lớn 3.500 chỗ và nhà hát nhỏ 1.500 chỗ, kèm trung tâm hội nghị. Mái dựng theo phối cảnh, vị trí theo tổng mặt bằng.',tam=[-1140,515],cao=42,khoi=[],goc=[620,.38,2.7]),
 dict(id='landmark-harbour',ten='Landmark Harbour',phu='Khối minh họa · Mũi Danh Vọng',moTa='Cảng tàu và bến du thuyền ở đầu Mũi Danh Vọng, theo tổng mặt bằng và phối cảnh chủ đầu tư. Chưa có mốc tiến độ được công bố.',tam=[5030,2272],cao=16,khoi=[],goc=[700,.45,-.9])]
json.dump(ct,open(D+'cong-trinh.json','w'),ensure_ascii=False,separators=(',',':'))
gr=cu['gr']; gr.update(trangThai='dong-dang-de-bao-31-12-2026',phuongPhap='Đồng dạng 7,389 m mỗi điểm ảnh trên ảnh 09, xoay -0,87°, khớp đại lộ và đê bao thấy trên ảnh Esri: bờ biển hồ lệch dưới 90 m, Vịnh Ngọc lệch khoảng 30 m so với đê. Bản vẽ khu B (ảnh 35) 2,090 m mỗi điểm ảnh, trùng diện tích ghi trên thửa. Mép biển là chân đê thật, rộng hơn mép đất trên tổng mặt bằng 100-280 m. Bản cũ gán nhầm ghim trên đại lộ thành nút giao đi thị trấn Cần Thạnh.',luuY=gr['luuY'])
gr['mocCu']=gr.pop('moc'); json.dump(gr,open(D+'georef.json','w'),ensure_ascii=False,indent=1)
# cum
t=json.load(open('/home/claude/site/scripts/mat-bang/green-paradise/cum.json')); C=[]
def cum(id,ten,x,y,R,xa,**k): C.append(dict(id=id,ten=ten,tep=id+'.bin',tam=[round(x,2),round(540-y,2)],R=R,xa=xa,**k))
KH=json.load(open('/home/claude/site/scripts/mat-bang/green-paradise/khung.json')); a,b,c,d=KH['nen']; cum('gp-nen','Nền toàn khu',(a+c)/2,(b+d)/2,7300,40000,nhe=1,khongBong=1,keo=1); a,b,c,d=KH['vn']; cum('gp-vn','Nền Vịnh Ngọc',(a+c)/2,(b+d)/2,2200,9000,nhe=1,khongBong=1,keo=1)
cum('gp-cau','Cầu',700,-200,6500,9000,nhe=1,khongBong=1); cum('gp-hat','Nhà hát Sóng Xanh',-1130,20,440,16000,ct=['nha-hat'],nhe=1); cum('gp-108','Mũi Danh Vọng',4760,-1560,560,16000,ct=['thap-108','landmark-harbour'],nhe=1)
for k,v in t.items(): cum(k,'Vịnh Ngọc',v[0],v[1],v[2],2300,loMau='green-bay',tamLo=[v[3],round(540-v[4],1)])
json.dump(C,open('cum.json','w'),ensure_ascii=False)
