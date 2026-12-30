"""Layout chinh thuc tung mau The Ten tu 'Unit layout_VI +EN.pdf' (Becamex Tokyu). python3 layout_the_ten.py <pdf> <thu muc 12 anh S*, X*>
Trang 15-53: hai mau moi trang. 55-62, 75-82, 84-96: mot can hai tang. 64-73: penthouse xep doc. Studio va 1 phong ngu khong co trong PDF, lay anh chup tung ban ve tren trang 360 cua chu dau tu (vr3d.com.vn/f2/final/mat-bang), bo dai tieu de."""
import sys,os,re,json,pymupdf,numpy as np,cv2
from PIL import Image,ImageDraw
RA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/tang'); d=pymupdf.open(sys.argv[1]); K=2.6
f=os.path.join(RA,'the-ten.json'); J=json.load(open(f)); M=sorted({r['m'] for g in J['nhom'] for t in g['can'].values() for r in t.values()}); ch=lambda s:s.replace('’',"'").replace('‘',"'"); T={}
def trang(i): p=d[i-1].get_pixmap(matrix=pymupdf.Matrix(K,K),alpha=False); return Image.frombytes('RGB',(p.width,p.height),p.samples)
def cat(im,z):
    W,H=im.size; b=im.crop((int(z[0]*W),int(z[1]*H),int(z[2]*W),int(z[3]*H))); a=np.asarray(b).min(-1)<225; a=cv2.morphologyEx(a.astype('uint8'),cv2.MORPH_OPEN,np.ones((2,2),'uint8')); r=np.where(a.sum(1)>2)[0]; c=np.where(a.sum(0)>2)[0]
    if not len(r): return None
    p=14; return b.crop((max(0,c[0]-p),max(0,r[0]-p),min(b.width,c[-1]+p),min(b.height,r[-1]+p)))
MA=re.compile(r"^(Y|Z|T|DL|PH|TH)\d+('|’)?(-3)?$")
def chu(i): W,H=d[i-1].rect.width,d[i-1].rect.height; return [(ch(w[4]),(w[0]+w[2])/2/W,(w[1]+w[3])/2/H) for w in d[i-1].get_text('words') if MA.match(w[4])]
def ghep(a,b):
    W=a.width+b.width+40; H=max(a.height,b.height); o=Image.new('RGB',(W,H),'white'); o.paste(a,(0,(H-a.height)//2)); o.paste(b,(a.width+40,(H-b.height)//2)); return o
def giua(im,x0,x1):      # khe trang rong nhat gan giua trang, de khong dinh chu 'Loi vao' cua ban ve ben canh
    W,H=im.size; a=(np.asarray(im.crop((0,int(.2*H),W,int(.915*H)))).min(-1)<235).sum(0)>0; m=(x0+x1)/2; best=(0,m); s0=None
    for x in range(int((m-.11)*W),int((m+.11)*W)):
        if not a[x]: s0=x if s0 is None else s0
        elif s0 is not None: best=max(best,(x-s0,(x+s0)/2/W)); s0=None
    if s0 is not None: best=max(best,(int((m+.11)*W)-s0,(int((m+.11)*W)+s0)/2/W))
    return best[1]
L=lambda i:(.0,.945) if i%2 else (.055,1.)
for i in list(range(15,32))+list(range(33,50))+list(range(51,54)):
    im=trang(i); x0,x1=L(i); w=chu(i); m0=(x0+x1)/2; m=giua(im,x0,x1); assert len(w)==2,(i,w)
    for c,x,y in w: T[c]=cat(im,(x0,.2,m,.915) if x<m0 else (m,.2,x1,.915))
for i in list(range(55,63))+list(range(75,83)):
    im=trang(i); x0,x1=L(i); w=chu(i); m=giua(im,x0,x1); assert len({c for c,_,_ in w})==1,(i,w); a,b=cat(im,(x0,.2,m,.915)),cat(im,(m,.2,x1,.915)); T[w[0][0]]=ghep(a,b)
for k in range(13): i=84+k; im=trang(i); x0,x1=L(i); T[f'SH{k+1}']=cat(im,(x0,.18,x1,.915))
for i in range(64,74):
    im=trang(i); w=sorted(chu(i),key=lambda q:q[2])
    X=(.30,.945 if i%2 else 1.); H=im.height; a=(np.asarray(im.crop((int(X[0]*im.width),0,int(X[1]*im.width),H))).min(-1)<235).sum(1)>0
    r=[]; s0=None      # khe trang giua hai ban ve, tim quanh giua trang
    for y in range(int(.38*H),int(.62*H)):
        if not a[y]: s0=y if s0 is None else s0
        elif s0 is not None: r.append((y-s0,(y+s0)/2/H)); s0=None
    g=max(r)[1] if r and len(w)==2 else .55; print(i,[q[0] for q in w],round(g,3))
    for j,(c,x,y) in enumerate(w): T[c]=cat(im,(X[0],.03 if j==0 else g,X[1],(.44 if i==69 else g) if j==0 else (.885 if i==69 else .925)))      # trang 69 ban goc in chu 'Loi vao' bi cat nua
for t in os.listdir(sys.argv[2]): im=Image.open(os.path.join(sys.argv[2],t)).convert('RGB'); T[t[:-4]]=cat(im,(0,226/im.height,1,1))
mau=J.get('mau') or {}; tl=[]; dm=0
for m in M:
    c=ch(m)
    if c not in T: tl.append(m); mau.pop(m,None); continue
    im=T[c]; k=min(1,900/max(im.size)); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); t='tt-'+c.lower().replace("'",'x')+'.webp'; im.save(os.path.join(RA,t),quality=72,method=6); T[c]=im; dm+=1; mau[m]={'anh':f'tang/{t}?v=2.178.0'}
J['mau']=mau; J.pop('thieuLay',None); assert not tl,tl
json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':')); print(len(M),'mau',dm,'anh; thieu',tl,'; thua',sorted(set(T)-{ch(m) for m in M}))
ks=sorted(T); w=150; C=13; B=Image.new('RGB',(C*w,(len(ks)//C+1)*(w+4)),'grey'); D=ImageDraw.Draw(B)
for i,c in enumerate(ks): z=T[c].copy(); z.thumbnail((w-6,w-16)); B.paste(z,(i%C*w,i//C*(w+4)+12)); D.text((i%C*w,i//C*(w+4)),c,fill='yellow')
B.save('/tmp/v.png')
