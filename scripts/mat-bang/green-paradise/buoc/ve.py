# ve.py X0 Y0 X1 Y1 z out [lo] : anh Esri theo he sa ban Green Paradise (X dong, Y bac)
import sys,math,io,urllib.request,numpy as np,json,cv2,os
from concurrent.futures import ThreadPoolExecutor
NEO=(10.3830806,106.9504296); MLAT=110574+0; MLON=111320*math.cos(math.radians(NEO[0]))
def ll(X,Y): return NEO[0]+(Y-270)/MLAT, NEO[1]+(X-480)/MLON
def tay(z,la,lo):
    n=2**z*256; return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def lay(t):
    z,x,y=t; f=f'/tmp/gp/t/{z}_{x}_{y}.jpg'
    if not os.path.exists(f):
        try: open(f,'wb').write(urllib.request.urlopen(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',timeout=30).read())
        except Exception as e: print(e); return None
    return cv2.imread(f)
def anh(X0,Y0,X1,Y1,z,mpp):
    os.makedirs('/tmp/gp/t',exist_ok=True)
    a=tay(z,*ll(X0,Y1)); b=tay(z,*ll(X1,Y0)); x0,y0,x1,y1=int(a[0]//256),int(a[1]//256),int(b[0]//256),int(b[1]//256)
    T=[(z,x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)]; I=list(ThreadPoolExecutor(16).map(lay,T)); M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256,3),np.uint8)
    for (q,x,y),i in zip(T,I):
        if i is not None: M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=i
    W,H=int((X1-X0)/mpp),int((Y1-Y0)/mpp); s=np.float32([[a[0]-x0*256,a[1]-y0*256],[b[0]-x0*256,a[1]-y0*256],[a[0]-x0*256,b[1]-y0*256]]); d=np.float32([[0,0],[W,0],[0,H]])
    return cv2.warpAffine(M,cv2.getAffineTransform(s,d),(W,H),flags=cv2.INTER_AREA)
if __name__=='__main__':
    X0,Y0,X1,Y1=map(float,sys.argv[1:5]); z=int(sys.argv[5]); mpp=(X1-X0)/1900; o=anh(X0,Y0,X1,Y1,z,mpp)
    o=np.clip(255*(o/255.)**.7,0,255).astype(np.uint8)
    if len(sys.argv)>7:
        for k in('green-bay','haven-bay'):
            for h in json.load(open('/home/claude/site/assets/tools/green-paradise-sa-ban/mat-bang.json'))[k]['hop']:
                x,y=(h[0]-X0)/mpp,(Y1-(540-h[1]))/mpp
                if 0<x<o.shape[1] and 0<y<o.shape[0]: cv2.circle(o,(int(x),int(y)),1,(0,255,255),-1)
    cv2.imwrite(sys.argv[6],o)
