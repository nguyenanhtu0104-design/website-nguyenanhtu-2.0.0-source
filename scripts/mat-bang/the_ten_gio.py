"""Xuat du lieu can The Ten cho trang mat bang, ban tinh, Tim nha tu tep tang cua sa ban vung."""
import json,os
from collections import Counter
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/'); T=json.load(open(R+'nam-mekong/tang/the-ten.json')); O=R+'the-ten-sa-ban/'; os.makedirs(O,exist_ok=True)
NG='2026-12-30'; L={'ST':'ST','1PN':'1BR','2PN':'2BR','3PN':'3BR','4PN':'4BR','DUP':'DL','PH':'PH','SH':'SH','TH':'TH'}; TEN={L[k]:v for k,v in T['loai'].items()}; ch=lambda m:m.replace('’',"'"); idm=lambda m:ch(m).lower().replace("'",'x')
can=[];mb=[]
for g in T['nhom']:
    mb.append({'ten':g['ten'],'tang':[str(t) for t in g['tang']],'anh':'/assets/tools/nam-mekong/'+g['anh'],'rong':g['rong'],'cao':g['cao'],'can':[{'toa':a,'so':n,'loai':L[r['t']],'poly':r['p']} for a,c in g['can'].items() for n,r in c.items()]})
    for t in g['tang']:
        for a,c in g['can'].items():
            for n,r in c.items():
                if r.get('ghi'): continue      # tang tren cua can hai tang
                can.append({'ma':f"{a}.{t:02d}.{n}",'phanKhu':'h','toa':a,'tang':str(t),'can':n,'loai':L[r['t']],'mau':ch(r['m']),**({'khongMau':True} if r['m'] not in T['mau'] else {}),'thongThuy':r['d'],'timTuong':None,'huong':None,'gia':None,'tinhTrang':None})
assert len(can)==300 and len({c['ma'] for c in can})==300
W=lambda f,x:json.dump(x,open(O+f,'w'),ensure_ascii=False,separators=(',',':'))
W('can-ho.json',{'capNhat':NG,'nguon':'Mã căn, mẫu, diện tích và vị trí theo mặt bằng tầng của chủ đầu tư.','phamVi':'The Ten · 2 tháp, đủ 300 căn theo thiết kế. Danh sách này không thể hiện căn còn hay đã bán.','can':can}); W('mat-bang.json',{'h':{'mb':mb}}); W('chinh-sach.json',{'capNhat':NG,'khu':{}})
ly=[]
for m,v in T['mau'].items():
    w,h=Image.open(R+'nam-mekong/'+v['anh'].split('?')[0]).size; r=[c for c in can if c['mau']==ch(m)]; ly.append({'id':idm(m),'loai':r[0]['loai'],'mau':[ch(m)],'ten':f"{TEN[r[0]['loai']]} · mẫu {ch(m)}",'timTuong':None,'thongThuy':r[0]['thongThuy'],'anh':'/assets/tools/nam-mekong/'+v['anh'],'w':w,'h':h})
W('layout.json',{'nguon':'Bản vẽ từng mẫu căn của chủ đầu tư.','khu':{'h':ly}})
print(Counter(c['loai'] for c in can),Counter(c['toa'] for c in can),len(ly))
