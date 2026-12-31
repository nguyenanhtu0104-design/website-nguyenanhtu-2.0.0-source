import subprocess,re,json,glob
from PIL import Image
import numpy as np
W='/home/claude/src/assets/tools/waterpoint-sa-ban/'; pdf=glob.glob('/mnt/user-data/uploads/*Layout*.pdf')[0]; L=json.load(open(W+'layout.json')); D=json.load(open('/home/claude/src/scripts/mat-bang/waterpoint/waterpoint.json')); O={'aqua1':{},'aqua2':{}}
for p in range(3,81):
    if p in(35,36): continue
    t=subprocess.run(['pdftotext','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout; m=re.search(r"\bV[ABC]\d+(?:\.\d+)?[A-Za-z]?'?",t); k='aqua1' if p<35 else 'aqua2'
    if m: O[k].setdefault(m[0],[]).append((p,t))
use={k:{o['m'] for o in D['aqua'] if (int(o['ma'][1:].split('-')[0])<=15)==(k=='aqua1') and o['m']} for k in O}
for k in O: print(k,'thieu ban ve',use[k]-set(O[k]),'du',set(O[k])-use[k],{m:[q[0] for q in v] for m,v in O[k].items() if len(v)>1})
json.dump({k:{m:[q[0] for q in v] for m,v in x.items()} for k,x in O.items()},open('trang.json','w'))
i=Image.open('lay/p-19.jpg'); print(i.size); a=np.array(i.convert('L')); print([ (y,int(a[y,60:-60].mean())) for y in range(100,i.height,40)])
import re
T=json.load(open('trang.json')); RI={('aqua1',10):['D04-12'],('aqua1',16):['D15-09','D15-11','D15-12'],('aqua2',67):['D24-02','D24-03'],('aqua2',68):['D29-10','D29-11','D29-12'],('aqua2',69):['D29-13'],('aqua2',76):['D16-02','D28-01']}
VER='?v=2.193.0'
for k in T:
    L['khu'][k]=[l for l in L['khu'][k] if not l['id'].startswith('mau-')]
    for m,ps in T[k].items():
        if m not in use[k]: continue
        for p in ps:
            t=O[k][m][[q[0] for q in O[k][m]].index(p)][1]; ten=re.sub(r"[^a-z0-9]","-",m.lower().replace("'",'p')); f=f"aq{k[-1]}-{ten}"+(f'-{p}' if (k,p) in RI else '')+'.webp'
            im=Image.open(f'lay/p-{p:02d}.jpg').crop((0,146,1477,964)); im.save(W+'layout/'+f,quality=74,method=6)
            tr=[f'AQU-{x}' for x in RI.get((k,p),[])]; L['khu'][k].append(dict(id='mau-'+f[:-5],loai=next(o['l'] for o in D['aqua'] if o['m']==m),ten=f'Mẫu nhà {m} · The Aqua {k[-1]}',mau=[] if tr else [m],truc=tr,anh='layout/'+f+VER,w=im.width,h=im.height))
s=open(W+'layout.json','w',encoding='utf-8'); s.write(json.dumps(L,ensure_ascii=False,separators=(',',':'))+'\n'); s.close()
import os; print({k:len(v) for k,v in L['khu'].items()}, sum(os.path.getsize(W+'layout/'+f) for f in os.listdir(W+'layout') if f.startswith('aq'))//1024,'KB')
