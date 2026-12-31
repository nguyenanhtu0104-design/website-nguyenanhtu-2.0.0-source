"""do tim va be rong cau tren lop A0"""
from vung2 import *
from shapely.geometry import Polygon,Point
z=np.load('lop4.npz'); r=z['r']; X0,Y0=z['goc']; O=[]
for a,b in (((6045,5436),(6093,5579)),((7425,4908),(7463,4992)),((4037,5017),(4163,5450)),((4417,6150),(4603,6150)),((8812,4626),(8935,4562)),((10383,3117),(10317,3250)),((8417,2683),(9117,3317))):
    a,b=np.array(a,float),np.array(b,float); a0,b0=a,b; l=np.hypot(*(b-a)); u=(b-a)/l; n=np.array([-u[1],u[0]]); C=[]
    for s in np.arange(-40,l+40,4):
        p=a+u*s; t=np.arange(-60,61); q=np.round(p+n*t[:,None]-[X0,Y0]).astype(int); v=r[q[:,1],q[:,0]]; rd=v==15
        if not rd.any(): continue
        k=t[rd][np.abs(t[rd]).argmin()]; i=j=k+60
        while i>0 and rd[i-1]: i-=1
        while j<120 and rd[j+1]: j+=1
        if (v[max(0,i-7)]==1 or v[max(0,i-9)]==1) and (v[min(120,j+7)]==1 or v[min(120,j+9)]==1) and j-i<75: C.append((s,(t[i]+t[j])/2,j-i+1))
    C=np.array(C)
    if len(C)<3: print('khong do duoc',a,len(C)); continue
    g=np.polyfit(C[:,0],C[:,1],1); s0,s1=C[0,0]-6,C[-1,0]+6; P=[a+u*s+n*np.polyval(g,s) for s in(s0,s1)]; Q=pT(np.array(P)); w=float(np.median(C[:,2]))*.97; O.append([[round(float(c),1) for c in Q[0]],[round(float(c),1) for c in Q[1]],round(w,1),round(float(np.hypot(*(Q[1]-Q[0]))))]); print(O[-1])
M=json.load(open('moc-a0.json')); M['cau']=O; json.dump(M,open('moc-a0.json','w'),separators=(',',':'),ensure_ascii=False)
J=json.load(open('mh.json')); P=np.array([j[:2] for j in J]); from scipy.spatial import cKDTree
d=cKDTree(P).query(P,2)[0][:,1]; v=Polygon(M['qt']).buffer(30).union(Polygon(M['wel']).buffer(35)); g=[j for j,e in zip(J,d) if e<34 and not v.contains(Point(j[0],j[1]))]; print(len(J),len(g)); json.dump(g,open('mh.json','w'),separators=(',',':'))
