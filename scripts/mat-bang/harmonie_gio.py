"""Xuat du lieu can ho The Harmonie cho trang mat bang, ban tinh, Tim nha tu tep tang cua sa ban vung."""
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/'); T=json.load(open(R+'nam-mekong/tang/the-harmonie.json')); O=R+'the-harmonie-sa-ban/'; os.makedirs(O,exist_ok=True)
NG='2026-12-30'; L={'A':'1BR','B':'2BR','C':'3BR','CS':'3BRG','MG':'MG','GH':'GH','TM':'TM'}; TEN={'1BR':'1 phòng ngủ','2BR':'2 phòng ngủ','3BR':'3 phòng ngủ','3BRG':'3 phòng ngủ sân vườn'}
can=[];mb=[]
from PIL import Image
for g in T['nhom']:
    if not g['can']: continue
    nt=lambda t:'12a' if t==13 else str(t)
    mb.append({'ten':g['ten'],'tang':[nt(t) for t in g['tang']],'anh':'/assets/tools/nam-mekong/'+g['anh'],'rong':g['rong'],'cao':g['cao'],'can':[{'toa':a,'so':n,'loai':L[r['t']],'poly':r['p']} for a,c in g['can'].items() for n,r in c.items()]})
    for t in g['tang']:
        for a,c in g['can'].items():
            for n,r in c.items(): can.append({'ma':f"TMDV-0.{n}" if a=='TMDV' else f"{a}-{nt(t).zfill(2)}{n}",'phanKhu':'h','toa':a,'tang':nt(t),'can':n,'loai':L[r['t']],'mau':r['m'],**({'khongMau':True} if r['m'] not in T['mau'] else {}),'thongThuy':r['d'],'timTuong':r['s'],'sanVuon':r.get('pes'),'huong':None,'gia':None,'pt':['tt8','nh8'] if a in('A1','A4') else ['tt9','nh9'],'tinhTrang':None})
assert len(can)==1513 and len({c['ma'] for c in can})==1513
W=lambda f,x:json.dump(x,open(O+f,'w'),ensure_ascii=False,separators=(',',':'))
W('can-ho.json',{'capNhat':NG,'nguon':'Mã căn, mẫu, diện tích và vị trí theo mặt bằng tầng của chủ đầu tư.','phamVi':'The Harmonie · 5 tháp, đủ 1.490 căn hộ và 23 shop theo thiết kế. Danh sách này không thể hiện căn còn hay đã bán.','can':can}); W('mat-bang.json',{'h':{'mb':mb}})      # chinh-sach.json: harmonie_cs.py
ly=[]
for m,v in T['mau'].items():
    f=v['anh'].split('?')[0]; w,h=Image.open(R+'nam-mekong/'+f).size; r=[c for c in can if c['mau']==m]; ly.append({'id':m.lower(),'loai':r[0]['loai'],'mau':[m],'ten':f"{TEN[r[0]['loai']]} · mẫu {m}",'timTuong':r[0]['timTuong'],'thongThuy':r[0]['thongThuy'],'anh':'/assets/tools/nam-mekong/'+v['anh'],'w':w,'h':h})
W('layout.json',{'nguon':'Bản vẽ từng mẫu căn của chủ đầu tư.','khu':{'h':ly}})
from collections import Counter; print(Counter(c['loai'] for c in can),Counter(c['toa'] for c in can))
