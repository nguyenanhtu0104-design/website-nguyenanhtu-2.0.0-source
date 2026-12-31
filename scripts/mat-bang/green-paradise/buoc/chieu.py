"""Chieu lai du lieu sa ban Green Paradise: he cu -> anh 09 / anh 35 -> he moi"""
import json,re,numpy as np,math,cv2
A='/home/claude/site/assets/'; D=A+'tools/green-paradise-sa-ban/'
z=np.load('dv.npz'); S9,c,C,sc=z['S9'],z['c'],z['C'],float(z['sc']); T35=np.load('T35.npy'); w=np.load('warp35.npz')
def basis(n,deg): return np.stack([n[:,0]**a*n[:,1]**b for a in range(deg+1) for b in range(deg+1-a)],1)
cu9=lambda X:basis((np.array(X,float)-C)/sc,7)@c
_d=np.load('dai.npz')
def cu35(X):
    X=np.array(X,float); r=basis((X-w['cen'])/float(w['sc']),int(w['deg']))@w['q']; y=(X[:,1]-2600)/600; z=_d['z']; d=X[:,0]-np.polyval(_d['g'],X[:,1])
    if X[0,0]>3380 and X[0,1]>2250: r=np.c_[z[0]+z[1]*y+z[2]*y*y+z[3]*y**3+.478*d, z[4]+z[5]*y+z[6]*y*y+z[7]*y**3]
    return r
p9=lambda P:(lambda P:np.c_[S9[0]*P[:,0]+S9[1]*P[:,1]+S9[2],S9[1]*P[:,0]-S9[0]*P[:,1]+S9[3]])(np.array(P,float))
p35=lambda P:p9(np.array(P,float)@T35[:2,:2].T+T35[:2,2])
moi=lambda X:p9(cu9(X)); moiB=lambda X:p35(cu35(X))
def ll(X,Y): return 10.3830806+(Y-270)/110613.,106.9504296+(X-480)/109504.
_a=np.load('A.npz') if __import__('os').path.exists('A.npz') else None
moiA=lambda X:p9(np.c_[np.ones(len(X)),(np.array(X,float)-_a['C'])/1500]@_a['z'].reshape(3,2))
if __name__=='__main__':
    import os
    if not os.path.exists('cu.json'): json.dump(dict(mb=json.load(open(D+'mat-bang.json')),html=open(D+'index.html').read(),ct=json.load(open(D+'cong-trinh.json')),gr=json.load(open(D+'georef.json'))),open('cu.json','w'))
    cu=json.load(open('cu.json')); mb=cu['mb']; st={}
    for k,f in(('green-bay',moiB),('haven-bay',moiA)):
        r=[]
        for h in mb[k]['hop']:
            X,Y,t=h[0],540-h[1],math.radians(h[4]); q=f([(X,Y),(X+h[2]/2*math.cos(t),Y+h[2]/2*math.sin(t)),(X-h[3]/2*math.sin(t),Y+h[3]/2*math.cos(t))]); u,v=q[1]-q[0],q[2]-q[0]
            W,H=2*np.hypot(*u),2*np.hypot(*v); a=math.atan2(u[1],u[0]); b=math.atan2(-v[0],v[1]); d=(b-a+math.pi)%(2*math.pi)-math.pi; a+=d*(H*H/(H*H+W*W))   # canh dai giu huong
            r.append([W,H,a,q[0],abs(h[7]),h]) 
        ty=np.array([x[4]/(x[0]*x[1]) for x in r if x[4]>30]); m=np.median(ty); print(k,len(r),'dt/ (w*h) trung vi',m,np.percentile(ty,[5,25,75,95]))
        for (W,H,a,o,dt,h) in r:
            g=math.degrees(a); h[0],h[1],h[2],h[3],h[4]=round(float(o[0]),1),round(float(540-o[1]),1),round(float(W),1),round(float(H),1),round(g,2)
    json.dump(mb,open('mb.json','w'),ensure_ascii=False,separators=(',',':'))
