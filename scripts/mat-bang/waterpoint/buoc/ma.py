import cv2,glob,json,re,pytesseract,numpy as np,collections
a=cv2.imread(glob.glob('/mnt/user-data/uploads/*1411.jpg')[0]); O=json.load(open('nha.json'))
for o in O:
    P=np.array(o['P']); x0,y0=P.min(0)-6; x1,y1=P.max(0)+6; g=cv2.cvtColor(a[max(y0,0):y1,max(x0,0):x1],cv2.COLOR_BGR2GRAY); m=((g<75)*255).astype(np.uint8)
    # vung chu: thanh phan nho
    m=cv2.resize(255-m,None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC); m=cv2.copyMakeBorder(m,30,30,30,30,cv2.BORDER_CONSTANT,value=255); r=''
    for psm in(6,11,7):
        t=pytesseract.image_to_string(m,config=f'--psm {psm} -c tessedit_char_whitelist=D0123456789-'); q=re.search(r'D?(\d{1,2})-(\d{2})',t.replace(' ',''))
        if q: r=f"D{int(q[1])}-{q[2]}"; break
    o['ma']=r
cnt=collections.Counter(o['ma'] for o in O);print({k:v for k,v in cnt.items() if v>1 or k==''}); L=collections.defaultdict(list)
for o in O:
    if o['ma']: b,n=o['ma'].split('-'); L[int(b[1:])].append(int(n))
for k in sorted(L): print(k,sorted(L[k]))
print([(i,[round(v) for v in o['c']],int(o['A']),o['l']) for i,o in enumerate(O) if not o['ma'] or cnt[o['ma']]>1]); json.dump(O,open('nha2.json','w'))
