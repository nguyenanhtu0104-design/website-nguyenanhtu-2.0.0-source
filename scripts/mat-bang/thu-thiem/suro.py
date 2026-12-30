import sys,json,math,numpy as np,cv2,glob
sys.path[:0]=['/tmp/mb','/home/claude/site/scripts/mo-hinh']
from shapely.geometry import Polygon
from shapely import affinity
from scipy.optimize import minimize
B='/tmp/claude-tool-results/3137a9de-2121-5faa-b2c8-ebed86aad9fb/mcp-remote-browser-blob-'
rd=lambda k:cv2.imread(glob.glob(B+k+'*')[0])
F={'T1':{'a':'1798616314181-4838mc','b':'1798616273001-6niaqx','c':'1798616273000-31uq0z','d':'1798616273000-okre4e','e':'1798616314181-o9pbbr','f':'1798616273000-8p5wn3','g':'1798616273001-wesq3p'},
   'T2':{'a':'1798616278524-blzohc','b':'1798616278524-n7k7xq','c':'1798616278525-s8q980','d':'1798616278525-rbqg4u','e':'1798616314181-4zfc4l','f':'1798616278525-l11b63','g':'1798616278526-xlio7i'}}
def mask(im,ng=232,op=9,cl=31):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); t=((hsv[...,1]>14)|(im.mean(2)<ng)).astype('uint8')*255
    # bo nhan: khung xam phang co chu, noi bang duong dan manh
    t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); t=cv2.morphologyEx(t,cv2.MORPH_OPEN,np.ones((op,op),np.uint8))
    p=cl; t=cv2.copyMakeBorder(t,p,p,p,p,cv2.BORDER_CONSTANT); t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((cl,cl),np.uint8))[p:-p,p:-p]
    cs,_=cv2.findContours(t,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); return max(cs,key=cv2.contourArea)
if __name__=='__main__':
    from PIL import Image
    W=[]
    for t in F:
        for k in F[t]:
            im=rd(F[t][k]); c=mask(im); x,y,w,h=cv2.boundingRect(c); print(t,k,im.shape,(x,y,w,h)); cv2.drawContours(im,[c],-1,(0,0,255),4)
            i=Image.fromarray(im[...,::-1]); i.thumbnail((480,460)); W.append(i)
    s=Image.new('RGB',(1960,1900),'white'); [s.paste(i,((n%4)*490,(n//4)*470)) for n,i in enumerate(W)]; s.save('/tmp/mb/s.jpg')
