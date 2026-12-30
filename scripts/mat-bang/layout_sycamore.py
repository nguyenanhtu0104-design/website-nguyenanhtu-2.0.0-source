"""Layout chinh thuc tung mau can Orchard Grand, Heights, Hill: cat phan ban ve tu to 'mat bang can ho' cua CapitaLand. python3 layout_sycamore.py <thu muc pdf>"""
import sys,os,json,pymupdf,numpy as np,re
from PIL import Image
S=sys.argv[1]; RA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/tang') if len(sys.argv)<3 else sys.argv[2]
OG={**{k:(f'og-{k}.pdf',0) for k in '2BR_A1 2BR_A1a 2BR_A2 2BR_B1 2BR_B2 2BR_C 3BR_A 3BR_B 3BR_C 3BR_D 2BR_A1c(M) 3BR_A(M)_PES1 3BR_A(M)_PES2 2BR_A1a_PES 2BR_B1a 2BR_B1a_PES 3BR_A1 3BR_A_PES 3BR_B_PES 3BR_D_PES 2BR_DUP'.split()},'2BR_A1_PES':('og-2BR_A1_PES(M).pdf',0),'PH_06':('og-PH_01.pdf',0),'PH_01':('og-PH_02.pdf',0),'PH_02':('og-PH_03.pdf',0),'PH_03':('og-PH_04.pdf',0),'PH_04':('og-PH_05.pdf',0),'PH_05':(('og-PH_06a.pdf',0),('og-PH_06b.pdf',0)),'2BR_A1b':('og-2BR_A1.pdf',0)}
OH={k:(f'oh-{i:02d}.pdf',0) for i,k in enumerate('2BR_1 2BR_2 2BR_3 2BR_PES1 2BR_PES2 2BR_PES3 2BR_PES4 3BR_3 3BR_1 3BR_2 3BR_PES1 3BR_PES2 3BR_4 DUP1 DUP2 DUP3'.split(),1)}; OH.update({f'PH{i+1}':('oh-ph.pdf',i) for i in range(3)})
HI={}
for f,l in(('hi-typ','1BR_A 1BR_B 1BR_C 1BR_D 2BR_A 2BR_B 2BR_C 2BR_D 2BR_E 2BR_S1 2BR_S2 3BR_A 3BR_B 3BR_C 3BR_D 3BR_E 3BR_F'),('hi-pes','1BR_PES1 1BR_PES2 1BR_PES3 2BR_PES1 2BR_PES2 2BR_PES3 2BR_PES4 2BR_PES5 2BR_PES6 2BR_PES7 2BR_PES8 3BR_PES1 3BR_PES2 3BR_PES3 3BR_PES4 3BR_PES5'),('hi-dup','DUP_1 DUP_2 DUP_3 DUP_4 DUP_5 DUP_6'),('hi-sky','1BR_C1 1BR_D1 2BR_A1 2BR_B1 2BR_D1 2BR_S1_1 2BR_S2_1 3BR_A1 3BR_C1 3BR_D1 3BR_E1 3BR_F1'),('hi-ph','PH-1 PH-2 PH-3 PH-4 PH-5 PH-6 PH-7')):
    HI.update({k:(f+'.pdf',i) for i,k in enumerate(l.split())})
def ve(src):
    f,i=src; p=pymupdf.open(os.path.join(S,f))[i]; W,H=p.rect.width,p.rect.height; y0,y1=(.243,.775) if f[:2]=='hi' else (.283,.77); m=p.get_pixmap(matrix=pymupdf.Matrix(1500/W,1500/W),clip=pymupdf.Rect(W*.03,H*y0,W*.97,H*y1)); im=Image.frombytes('RGB',(m.width,m.height),m.samples).convert('L')
    a=np.asarray(im)<200; r=np.where(a.sum(1)>1)[0]; c=np.where(a.sum(0)>1)[0]; q=18; return im.crop((max(0,c[0]-q),max(0,r[0]-q),min(im.width,c[-1]+q),min(im.height,r[-1]+q)))
def chay(da,tt,T):
    J=json.load(open(os.path.join(RA,da+'.json'))); mau=J.get('mau') or {}; dung={r['m'] for g in J['nhom'] for t in g['can'].values() for r in t.values()}; da_co={}
    for m in sorted(dung):
        g=m if m in T else m.replace('(M)',''); 
        if g not in T and '_PES' in g: g=g.replace('_PES','')+'_PES'
        if g not in T: print('  THIEU',da,m); continue
        ten=f"ld-{tt}-{re.sub('[^a-z0-9]+','-',g.lower()).strip('-')}.webp"
        if ten not in da_co:
            s=T[g]; ims=[ve(x) for x in s] if isinstance(s[0],tuple) else [ve(s)]; w=max(x.width for x in ims); im=Image.new('L',(w,sum(x.height for x in ims)+30*(len(ims)-1)),255); y=0
            for x in ims: im.paste(x,((w-x.width)//2,y)); y+=x.height+30
            k=min(1,1000/im.width,1100/im.height); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS).point(lambda v:min(255,int(v*1.02))); im.save(os.path.join(RA,ten),quality=70,method=6); da_co[ten]=im
        mau[m]={**mau.get(m,{}),'anh':f'tang/{ten}?v=2.177.0',**({'dx':1} if m!=g and '(M)' in m else {})}
    J['mau']=mau; json.dump(J,open(os.path.join(RA,da+'.json'),'w'),ensure_ascii=False,separators=(',',':')); print(da,len(mau),'mau',len(da_co),'anh'); return da_co
if __name__=='__main__':
    O=[]
    for x in(('orchard-grand','og',OG),('orchard-heights','oh',OH),('orchard-hill','hi',HI)): O+=list(chay(*x).items())
    from PIL import ImageDraw; C=14; w=140; B=Image.new('RGB',(C*w,(len(O)//C+1)*w),'grey'); D=ImageDraw.Draw(B)
    for i,(t,im) in enumerate(O): z=im.convert('RGB'); z.thumbnail((w-6,w-16)); B.paste(z,(i%C*w,i//C*w+12)); D.text((i%C*w,i//C*w),t[3:-5],fill='yellow')
    B.save('/tmp/v.png')
