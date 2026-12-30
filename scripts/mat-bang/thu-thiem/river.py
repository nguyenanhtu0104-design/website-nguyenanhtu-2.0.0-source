import cv2,numpy as np,glob,json,math,os
B='/tmp/claude-tool-results/3137a9de-2121-5faa-b2c8-ebed86aad9fb/mcp-remote-browser-blob-'
rd=lambda k:cv2.imread(glob.glob(B+k+'*')[0])
M={'1':('641812-yk5vy7','641812-gayqy6',None,1436),'2':('641812-sgnwjq','641812-o36d7z',None,1428),'3':('641813-g14ucx','641813-fr5x1z','641813-9crd8z',1423),'4':('643640-qg4oyn','643640-gpedlf','643641-rbyd98',1428),'5':('643641-pyvde1','643641-1znlgr','643641-wclu7m',1420),'6':('645516-f0twg0','645516-6vys9o','645516-a9txjq',1407),'7':('590206-h38mod','590207-ldk87y','590207-fb5loo',1415),'8':('645516-zq9gqz','645517-x5n4ss','645517-3nfc5q',1431)}
REG={'T':(680,180,460),'S':(580,560,750),'H':(1290,180,400)}
PPM=12
def nat(m,tw):   # ma tran anh chup -> px goc cua ban ve (goc tren trai anh goc)
    f=M[m][{'T':0,'S':1,'H':2}[tw]]; im=rd('1798616'+f); H=M[m][3]; k=992/H; W=2200*k; ox=(1920-W)/2
    x0,y0,w=REG[tw]; 
    if m=='3' and tw=='H': y0=160
    s=im.shape[1]/w
    A=np.array([[1/s/k,0,(x0-ox)/k],[0,1/s/k,y0/k]],float); return im,A
def mask(im,m,tw):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); g=im.max(2).astype(int); 
    t=((hsv[...,1]>22)|(im.mean(2)<215)).astype('uint8')*255
    k=max(3,int(im.shape[1]/REG[tw][2]*2.2)); 
    t=cv2.morphologyEx(t,cv2.MORPH_OPEN,np.ones((k,k),np.uint8)); c=k*4; t=cv2.copyMakeBorder(t,c,c,c,c,cv2.BORDER_CONSTANT)
    t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((c,c),np.uint8))[c:-c,c:-c]
    cs,_=cv2.findContours(t,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cs=[q for q in cs if cv2.contourArea(q)>im.shape[0]*im.shape[1]*.03]
    return cs
if __name__=='__main__':
    for m in M:
        for tw in 'TSH':
            if M[m][{'T':0,'S':1,'H':2}[tw]] is None: continue
            im,A=nat(m,tw); cs=mask(im,m,tw); q=np.vstack(cs).reshape(-1,2).astype(float); 
            if m=='7' or tw=='H': cv2.drawContours(im,cs,-1,(0,0,255),4); cv2.imwrite(f'/tmp/mb/k-{m}{tw}.jpg',im)
            n=q@A[:,:2].T+A[:,2]; print(m,tw,len(cs),im.shape,n.min(0).round(1),n.max(0).round(1))
