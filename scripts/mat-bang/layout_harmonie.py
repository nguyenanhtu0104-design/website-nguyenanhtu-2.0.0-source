"""Cat ban ve tung mau can The Harmonie tu trang 'Mat bang can ho dien hinh' cua chu dau tu. python3 layout_harmonie.py <thu muc anh>"""
import sys,os,json,numpy as np,cv2
from PIL import Image
S=sys.argv[1]; RA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/tang')
U={1:'A-01 A-03',2:'A-02 A-04',3:'B-01 B-03',4:'B-02',5:'B-04 B-06',6:'B-05 B-07',7:'B-08 B-10',8:'B-09',9:'B-11 B-13',10:'B-12 B-14',11:'B-15',12:'C-01',13:'C-02'}
f=os.path.join(RA,'the-harmonie.json'); J=json.load(open(f)); mau=J.get('mau') or {}; B=[]
for u,ms in U.items():
    im=Image.open(f'{S}/u{u}.jpg').convert('RGB'); a=np.asarray(im).astype(int); W,H=im.size; ms=ms.split()
    for i,m in enumerate(ms):
        z=(.02,.09,.86,.86) if u==13 else (.34,.325,.99,.70) if u==11 else (.40,.125,.99,.50) if len(ms)==2 and i==0 else (.02,.52,.685,.94)
        x0,y0,x1,y1=int(z[0]*W),int(z[1]*H),int(z[2]*W),int(z[3]*H); q=a[y0:y1,x0:x1]; bg=np.median(q.reshape(-1,3),0); k=(np.abs(q-bg).max(-1)>26).astype('uint8'); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15),'uint8')); n,l,st,_=cv2.connectedComponentsWithStats(k); j=1+st[1:,4].argmax(); x,y,w,h=st[j][:4]
        p=22; c=im.crop((max(0,x0+x-p),max(0,y0+y-p),x0+x+w+p,y0+y+h+p)); b=np.array(bg); r=np.asarray(c).astype(float)*255/b; c=Image.fromarray(np.clip(r,0,255).astype('uint8')); s=min(2.4,760/max(c.size)); c=c.resize((round(c.width*s),round(c.height*s)),Image.LANCZOS)
        t=f'hm-{m.lower()}.webp'; c.save(os.path.join(RA,t),quality=80,method=6); mau[m]={'anh':f'tang/{t}?v=2.177.0'}; B.append((m,c))
mau['C-01A']={**mau['C-01'],'tuongDuong':'C-01'}; mau['C-02A']={**mau['C-02'],'tuongDuong':'C-02'}; J['mau']=mau
J['thieuLay']='Mẫu này chỉ có trên mặt bằng tầng, chủ đầu tư chưa phát hành bản vẽ riêng; phần tô cam là hình căn trên tầng.'
json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(mau,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'harmonie-mau.json'),'w'),ensure_ascii=False)
from PIL import ImageDraw
o=Image.new('RGB',(1750,840),'grey'); d=ImageDraw.Draw(o)
for i,(m,c) in enumerate(B): c=c.copy(); c.thumbnail((240,260)); o.paste(c,(i%7*250,i//7*280+14)); d.text((i%7*250,i//7*280),m)
o.save('/tmp/v.png')
