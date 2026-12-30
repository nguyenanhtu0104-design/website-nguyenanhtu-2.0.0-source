import sys; sys.path.insert(0,'/tmp/mb')
from suro import *
def full(im,th=246,op=21):
    b=(im.min(2)<th).astype('uint8')*255; b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    b=cv2.copyMakeBorder(b,3,3,3,3,cv2.BORDER_CONSTANT); ff=b.copy(); m=np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8); cv2.floodFill(ff,m,(0,0),255)
    ins=b|cv2.bitwise_not(ff); ins=cv2.morphologyEx(ins,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(op,op)))[3:-3,3:-3]
    cs,_=cv2.findContours(ins,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); return sorted(cs,key=cv2.contourArea)[::-1][:3]
if __name__=='__main__':
    from PIL import Image
    W=[]
    for t in F:
        for k in F[t]:
            im=rd(F[t][k]); im=cv2.copyMakeBorder(im,0,0,0,0,cv2.BORDER_CONSTANT); c=full(im); print(t,k,[cv2.boundingRect(q) for q in c]); [cv2.drawContours(im,[q],-1,co,4) for q,co in zip(c,((0,0,255),(255,0,0),(0,160,0)))]
            i=Image.fromarray(im[...,::-1]); i.thumbnail((480,460)); W.append(i)
    s=Image.new('RGB',(1960,1900),'white'); [s.paste(i,((n%4)*490,(n//4)*470)) for n,i in enumerate(W)]; s.save('/tmp/mb/s.jpg')
