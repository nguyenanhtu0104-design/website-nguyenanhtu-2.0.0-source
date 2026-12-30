"""Dat tuyen metro so 1 vao dung dai phan cach dai lo Hung Vuong (do tren anh ve tinh, lech duoi 2 m). Qua ga S1 giu nguyen theo so do cong nang.
Chay mot lan tren metro.json; moc do nam o day de do lai khi co ho so tuyen moi."""
import json,os,math,numpy as np
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/tools/nam-mekong/metro.json'); M=json.load(open(P)); T=np.array(M['tuyen'],float); S1=np.array([434.11,499.36])
blend=lambda t,a,b:.5-.5*np.cos(np.pi*np.clip((t-a)/(b-a),0,1))
# tay nam: he truc t doc duong, n ngang (m)
u=np.array([-813.91,2175.84])-S1; Ls=np.hypot(*u); u/=Ls; v=np.array([-u[1],u[0]]); med=lambda t:-.5-.0218*t
sw=(T-S1)@u; sn=(T-S1)@v; k0=np.where(sw<215)[0].min(); goc=lambda t:np.interp(t,sw[::-1],sn[::-1])
ts=np.concatenate([[Ls],np.arange(int(Ls//25)*25,560,-25.),np.arange(560,214,-12.)]); w=blend(ts,215,560); ns=(1-w)*goc(np.minimum(ts,1e9))*1+w*med(ts); A=S1+ts[:,None]*u+ns[:,None]*v
# dong bac: dai phan cach toi vong xoay nho, roi tra ve huong tuyen trong bao cao
B=np.array([860,-25.]); q=B-S1; q/=np.hypot(*q); r=np.array([-q[1],q[0]]); a=(T-S1)@q; b=(T-S1)@r; md=lambda t:-6.5-.0386*(t-190); L=650
i=[j for j in range(len(T)) if sw[j]<215 and a[j]<215]; e=[j for j in range(len(T)) if a[j]>=215 and a[j]<=L and j>max(i)]; ta=np.arange(215,L,12.); g=np.interp(ta,a[e],b[e])
w=blend(ta,215,340)*(1-blend(ta,455,L)); C=S1+ta[:,None]*q+((1-w)*g+w*md(ta))[:,None]*r
Z=np.vstack([A,T[i],C,T[max(e)+1:]]); M['tuyen']=[[round(float(x),2),round(float(y),2)] for x,y in Z]
s2=next(x for x in M['ga'] if x['ten']=='Ga S2'); t2=(np.array(s2['tam'])-S1)@u; p=S1+t2*u+med(t2)*v; s2['tam']=[round(float(x),2) for x in p]; d=u-.0218*v; s2['xoay']=round(math.degrees(math.atan2(d[1],-d[0])),2)
M['ghiChu']="Phương án tham vấn, chưa phải thiết kế được duyệt. Đoạn dọc đại lộ Hùng Vương và đoạn đông bắc vòng xoay A1 đặt đúng dải phân cách giữa đường, đo trên ảnh vệ tinh. Qua ga S1 tuyến lệch đông nam tâm ga 18,5–25,6 m theo sơ đồ công năng có thước tỷ lệ; đoạn chuyển vào dải phân cách ở hai đầu là ước tính. Các đoạn còn lại số hoá từ bản đồ trong báo cáo."
M['dat']=1; json.dump(M,open(P,'w'),ensure_ascii=False,separators=(',',':')); print(s2, len(Z)); D=np.diff(Z,axis=0); h=np.degrees(np.unwrap(np.arctan2(D[:,1],D[:,0]))); print('gay goc lon nhat',np.abs(np.diff(h)).max())
