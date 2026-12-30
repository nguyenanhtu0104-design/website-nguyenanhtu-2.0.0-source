"""Dung lop mat bang tung tang cho sa ban vung: ghep ban ve chu dau tu vao dung vi tri toa nha.
He ban ve cua tung du an: met, x phai, y xuong; (tam, goc) dat he do len sa ban, trung voi scripts/mo-hinh/<du an>.py."""
import json,math,os
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
RA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/tang'); DAN=json.load(open(os.path.join(RA,'../du-an-nen.json')))['duAn']
class DuAn:
    def __init__(s,ma,tam,goc,ppm=13):
        s.ma,s.tam,s.g,s.ppm=ma,tam,math.radians(goc),ppm; s.d=next(d for d in DAN if d['id']==ma); s.nhom=[]
    def the(s,x,y): c,k=math.cos(s.g),math.sin(s.g); return s.tam[0]+x*c+y*k, s.tam[1]-x*k+y*c
    def them(s,id,ten,tang,khung,nguon,vien,can):
        """khung: x0,y0,x1,y1 (met ban ve); nguon: ds (anh, ham met->px anh); vien {ten: ds diem met}; can {toa:{so:(x,y,mau,loai,san,su dung[,ghi])}}"""
        x0,y0,x1,y1=khung; W,H=round((x1-x0)*s.ppm),round((y1-y0)*s.ppm); anh=Image.new('RGB',(W,H),'white'); q=lambda x,y:((x-x0)*s.ppm,(y-y0)*s.ppm)
        for im,f,cat in nguon:
            o=np.array(f(x0,y0)); ux=(np.array(f(x0+1,y0))-o)/s.ppm; uy=(np.array(f(x0,y0+1))-o)/s.ppm; k=np.hypot(*ux)
            if k>1.5:                                    # thu nho truoc de net khong rang cua
                t=k/1.2; im=im.resize((round(im.width/t),round(im.height/t)),Image.LANCZOS); o,ux,uy=o/t,ux/t,uy/t
            p=im.transform((W,H),Image.AFFINE,(ux[0],uy[0],o[0],ux[1],uy[1],o[1]),Image.BICUBIC,fillcolor='white')
            if cat: from PIL import ImageDraw; m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([q(*a) for a in cat],fill=255); anh.paste(p,(0,0),m)
            else: anh=p
        ten_=f'{s.ma}-{id}.webp'; anh.save(os.path.join(RA,ten_),quality=80,method=6); c=s.the((x0+x1)/2,(y0+y1)/2); T=s.d['tam']
        r={}
        for t,ds in can.items():
            r[t]={}
            for so,v in ds.items():
                a=q(v[0],v[1]); r[t][so]={'m':v[2],'t':v[3],'s':v[4],'d':v[5],'x':round(a[0]/W*100,2),'y':round(a[1]/H*100,2)}
                if len(v)>6: r[t][so]['ghi']=v[6]
        s.nhom.append({'id':id,'ten':ten,'tang':tang,'anh':'tang/'+ten_+'?v=2.175.0','rong':W,'cao':H,'khung':[round(c[0]-T[0],2),round(T[1]-c[1],2),round(W/s.ppm,2),round(H/s.ppm,2),round(s.g,4)],'vien':{k:[[round(c,1) for c in q(*p)] for p in v] for k,v in vien.items()},'can':r}); s.anh=anh
        print(ten_,W,H,os.path.getsize(os.path.join(RA,ten_))//1024,'KB',{t:len(v) for t,v in r.items()})
    def luu(s,**k):
        if ':' not in k['maMau'] and s.ma!='the-nest': k['maMau']=s.ma+':'+k['maMau']      # tien to du an de ma khong trung giua cac du an
        n=sum(len(g['tang'])*sum(sum('ghi' not in c for c in t.values()) for t in g['can'].values()) for g in s.nhom)
        json.dump({'da':s.ma,**{'tongCan':n,**k},'nhom':s.nhom},open(os.path.join(RA,s.ma+'.json'),'w'),ensure_ascii=False,separators=(',',':')); print(s.ma,'tong',n)
def soat(D,ten='/tmp/soat.png'):
    from PIL import ImageDraw
    im=[]
    for g in D.nhom:
        a=Image.open(os.path.join(RA,'..',g['anh'].split('?')[0])).convert('RGB'); d=ImageDraw.Draw(a)
        for v in g['vien'].values(): d.line([tuple(p) for p in v+v[:1]],fill='red',width=5)
        for t,c in g['can'].items():
            for so,o in c.items(): x,y=o['x']*a.width/100,o['y']*a.height/100; d.rectangle((x-34,y-15,x+34,y+15),fill='yellow'); d.text((x-28,y-12),t+'.'+so+' '+o['m'],fill='black')
        a.thumbnail((1500,900)); im.append(a)
    H=Image.new('RGB',(max(a.width for a in im),sum(a.height+10 for a in im))); y=0
    for a in im: H.paste(a,(0,y)); y+=a.height+10
    H.save(ten)
TANG=lambda f:list(f)
