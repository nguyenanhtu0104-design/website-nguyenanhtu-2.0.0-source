import math,urllib.request,concurrent.futures as cf,io,sys
from PIL import Image
NEO=(10.655,106.452); f=math.radians(NEO[0]); mLat=111132.92-559.82*math.cos(2*f)+1.175*math.cos(4*f); mLon=111412.84*math.cos(f)-93.5*math.cos(3*f)
def tx(la,lo,z): n=2**z; return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def ll(X,Y): return NEO[0]+(Y-270)/mLat,NEO[1]+(X-480)/mLon   # X dong, Y bac
def mos(x0,y0,x1,y1,z,out):
    a=tx(*ll(x0,y1),z);b=tx(*ll(x1,y0),z);i0,j0,i1,j1=int(a[0]),int(a[1]),int(b[0]),int(b[1])
    im=Image.new('RGB',((i1-i0+1)*256,(j1-j0+1)*256))
    def g(t):
        i,j=t
        for _ in range(3):
            try: return t,urllib.request.urlopen(f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{j}/{i}",timeout=30).read()
            except Exception as e: err=e
        return t,None
    with cf.ThreadPoolExecutor(12) as p:
        for (i,j),d in p.map(g,[(i,j) for i in range(i0,i1+1) for j in range(j0,j1+1)]):
            if d: im.paste(Image.open(io.BytesIO(d)),((i-i0)*256,(j-j0)*256))
    c=im.crop((round((a[0]-i0)*256),round((a[1]-j0)*256),round((b[0]-i0)*256),round((b[1]-j0)*256))); k=2 if z==18 else 1
    c=c.resize((round((x1-x0)*float(PPM)),round((y1-y0)*float(PPM))),Image.LANCZOS); c.save(out); print(out,c.size)
if __name__=='__main__':
    PPM=.55; mos(-900,-900,1700,1300,17,'sat_all.jpg')
    PPM=2; mos(-400,-600,900,100,18,'sat_aq.png')
