import numpy as np,cv2,json,re
from PIL import Image,ImageDraw
im=np.array(Image.open('mansion.jpg').convert('RGB')).astype(int); f=2485/1900
C={}
m1='''SD8-1 752 1216|SD8-2 829 1233|SD8-3 924 1255|SD8-4 988 1266|SD8-5 1062 1278|SD8-6 1114 1282|SD8-7 1189 1291|SD8-8 1242 1293|DV15-1 1334 1293|SD8-20 721 1303|SD8-19 772 1314|SD8-18 840 1331|SD8-17 890 1343|SD8-16 960 1353|SD8-15 1009 1362|SD8-14 1081 1368|SD8-13 1130 1374|SD8-12 1201 1380|SD8-11 1252 1381|SD8-10 1323 1383|SD8-9 1380 1383|DV12-7 1140 572|DV12-6 1096 658|DV12-5 1053 738|DV12-4 1012 816|DV12-3 969 895|DV12-2 919 972|DV12-1 864 1054|DV13-1 1266 753|DV13-2 1322 844|DV13-3 1373 932|DV13-4 1421 1024|DV13-5 1466 1119|DV13-6 1506 1216|DV13-7 1542 1311|DV13-8 1580 1428|DV14-1 1064 1084|DV14-2 1159 1092|DV14-3 1256 1103'''
m2='''SD9-1 717 218|SD9-2 767 228|SD9-3 838 238|SD9-4 890 244|SD9-5 961 252|SD9-6 1010 255|SD9-7 1083 262|SD9-8 1132 266|DV16-1 1239 266|SD9-18 399 357|SD9-17 451 357|SD9-16 521 357|SD9-15 571 357|SD9-14 641 357|SD9-13 690 357|SD9-12 761 357|SD9-11 809 357|SD9-10 880 356|SD9-9 929 356|DV17-1 1032 354|SD10-1 396 532|SD10-2 452 532|SD10-3 521 532|SD10-4 571 532|SD10-5 641 532|SD10-6 690 532|DV18-1 786 531|SD10-10 399 622|SD10-9 450 622|SD10-8 521 622|SD10-7 570 622|DV19-1 667 621|SD11-1 411 797|SD11-2 412 853|SD11-3 415 927|SD11-4 415 985|SD11-5 423 1065|SD11-6 429 1129|DV20-1 605 964|SD12-1 666 889|SD12-2 715 842|SD12-3 773 780|SD12-4 819 739|SD12-5 886 682|SD12-6 937 644|SD12-7 1008 591|SD12-8 1062 556|SD12-9 1137 512|SD12-10 1194 484|SD12-11 1270 442|SD12-12 1329 418|SD12-13 1410 383|SD12-14 1473 363|SD12-15 1564 336|SD12-16 1633 317'''
for t,o in((m1,0),(m2,1700)):
    for l in t.split('|'): a,x,y=l.split(); C[a]=(float(x)*f,float(y)*f+o)
print(len(C))
L={}
import subprocess,glob
t=subprocess.run(['pdftotext','-layout',glob.glob('/tmp/claude-tool-results/*/mcp-Google_Drive-blob-1798590750529*.pdf')[0],'-'],capture_output=True,text=True).stdout
for l in t.split('\n'):
    g=re.search(r'((?:SD|DV)\d+-\d+)\s+(SD1[ABC]|V[12][AB])\s+([\d.]+)\s+([\d.]+)',l)
    if g: L[g[1]]=(g[2],float(g[3]),float(g[4]))
print(len(L),set(C)^set(L))
def near(c,t): return (np.abs(im-np.array(c)).max(2)<t)
mk={'SD':near((227,213,185),20),'V1':near((180,142,99),24),'V2':near((57,25,17),18)}
U={}
for a,(x,y) in C.items():
    k='SD' if a[:2]=='SD' else L[a][0][:2]; m=mk[k].astype(np.uint8); R=150; X0,Y0=int(x-R),int(y-R); w=m[Y0:Y0+2*R,X0:X0+2*R].copy()
    w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    # lap chu ben trong
    n,lb,st,ct=cv2.connectedComponentsWithStats(w,connectivity=4); c=[i for i in range(1,n) if st[i,4]>1500 and st[i,0]-6<R<st[i,0]+st[i,2]+6 and st[i,1]-6<R<st[i,1]+st[i,3]+6]
    if not c: print('khong thay',a); continue
    i=min(c,key=lambda i:np.hypot(*(ct[i]-R))); cs,_=cv2.findContours((lb==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); h=cv2.convexHull(max(cs,key=cv2.contourArea)); p=cv2.approxPolyDP(h,3,True)[:,0]+[X0,Y0]; U[a]=p.tolist()
S={a:cv2.contourArea(np.array(p,np.float32)) for a,p in U.items()}
for q in('SD','V1','V2'): v=[S[a] for a in U if (a[:2]=='SD' if q=='SD' else L[a][0][:2]==q)]; print(q,len(v),np.percentile(v,[0,10,50,90,100]))
json.dump({'nha':U,'ds':L},open('man.json','w'))
v=Image.open('mansion.jpg').convert('RGB'); d=ImageDraw.Draw(v)
for a,p in U.items(): d.line([tuple(q) for q in p+p[:1]],fill='red',width=4)
v.crop((400,550,2300,3300)).resize((1312,1900)).save('/tmp/v.png')
