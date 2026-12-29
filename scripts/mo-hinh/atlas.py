"""Bang hinh chung: tan la, tau dua, chu ga, 16 o kinh cua hang (tu ve, khong dung nhan hieu)"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,math,sys,glob
S=4;A=Image.new('RGBA',(1024,1024),(0,0,0,0)); g=np.random.default_rng(3)
def la(w,h):
    im=Image.new('RGBA',(w*2,h*2),(96,122,52,0)); d=ImageDraw.Draw(im)
    for k in range(5200):
        a0=g.uniform(0,6.283); r=w*.93*g.uniform(0,1)**.62*(.86+.07*math.sin(3*a0)+.07*math.sin(5*a0+1)); a=a0; x,y=w+r*math.cos(a),h+r*math.sin(a)*.93; b=g.uniform(0,6.283); L=g.uniform(16,34); q=L*.42
        t=.62+.5*(1-(y/(2*h)))+g.uniform(-.16,.16); c=tuple(int(min(255,v*t)) for v in((126,150,66) if g.random()<.8 else (158,168,74)))+(255,)
        u=(math.cos(b),math.sin(b)); n=(-u[1],u[0]); d.polygon([(x-u[0]*L/2,y-u[1]*L/2),(x+n[0]*q/2,y+n[1]*q/2),(x+u[0]*L/2,y+u[1]*L/2),(x-n[0]*q/2,y-n[1]*q/2)],fill=c)
    return im.resize((w,h),Image.LANCZOS)
A.paste(la(500,500),(6,6))
im=Image.new('RGBA',(1024,512),(96,120,50,0)); d=ImageDraw.Draw(im); d.line([(0,256),(1010,256)],fill=(150,150,86,255),width=12)
for k in range(64):
    x=20+k*15.4; L=235*math.sin(min(1,(k+6)/22)*1.57)*(1-.72*(k/64)**2.2)
    for s in(-1,1): t=g.uniform(.8,1.15); d.polygon([(x-5,256),(x+9,256),(x+L*.55,256+s*L)],fill=(int(120*t),int(146*t),int(62*t),255))
A.paste(im.resize((506,250),Image.LANCZOS),(515,3))
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Sans-Bold' in f or 'SansDisplay-Bold' in f or 'Arial_Bold' in f]; f=ImageFont.truetype(sorted(F)[0],58)
im=Image.new('RGBA',(512,128),(110,235,255,0)); d=ImageDraw.Draw(im); b=d.textbbox((0,0),'CENTRAL STATION',font=f); w=b[2]-b[0]; im=Image.new('RGBA',(w+30,128),(110,235,255,0)); ImageDraw.Draw(im).text((15-b[0],64-(b[3]+b[1])/2),'CENTRAL STATION',font=f,fill=(110,235,255,255)); A.paste(im.resize((508,124),Image.LANCZOS),(514,258))
P=[(28,120,140),(190,70,60),(224,168,70),(60,90,130),(150,90,150),(88,130,84),(210,120,80),(50,60,74)]
for k in range(16):
    im=Image.new('RGB',(256,256),(58,48,40)); d=ImageDraw.Draw(im)
    for y in range(256): t=y/255; d.line([(0,y),(256,y)],fill=(int(250-70*t),int(214-78*t),int(160-72*t)))
    for j in range(16): x,y=g.uniform(0,250),g.uniform(120,230); d.rectangle([x,y,x+g.uniform(8,30),256],fill=tuple(int(v*g.uniform(.35,.8)) for v in(150,110,80)))
    for j in range(5): x=20+j*52; d.ellipse([x,22,x+14,32],fill=(255,248,225))
    c=P[k%8]
    if k%2==0 or k>7:
        x0,x1=(26,230) if k>7 else (40,140); y0,y1=(36,220) if k>7 else(50,210); d.rectangle([x0,y0,x1,y1],fill=c); e=P[(k+3)%8]; m=(y0+y1)//2
        if k%3==0: d.ellipse([(x0+x1)//2-44,m-44,(x0+x1)//2+44,m+44],fill=e); d.ellipse([(x0+x1)//2-22,m-22,(x0+x1)//2+22,m+22],fill=(240,232,215))
        elif k%3==1: d.polygon([(x0,y1),(x1,y0),(x1,y1)],fill=e)
        else: d.rectangle([x0+16,m-12,x1-16,m+12],fill=(240,232,215)); d.rectangle([x0+16,m+22,x1-50,m+32],fill=e)
    for x in(0,85,170,255): d.line([(x,0),(x,256)],fill=(38,32,28),width=7)
    d.line([(0,2),(256,2)],fill=(38,32,28),width=8); A.paste(im.resize((128,128),Image.LANCZOS).convert('RGBA'),(k%8*128,512+k//8*128))
# nen mau cho vung trong suot de khong vien den
A=A.crop((0,0,1024,768))
A.save(sys.argv[1],quality=86,method=6,exact=True); import os; print(os.path.getsize(sys.argv[1])//1024,'KB')
