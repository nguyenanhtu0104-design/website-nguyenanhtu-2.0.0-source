# nan rieng dai lo dong bac (deg cao bi bop)
exec(open('k3.py').read().split("# khoi tao affine")[0])
w=np.load('warp35.npz'); q6=w['q']
S=(P[:,0]>3380)&(P[:,1]>2250); T=(P[:,0]>3300)&(P[:,1]>1900); print(S.sum(),T.sum())
PP=P[T]; cc=cl[T]; Y=(PP[:,1]-2600)/600
# truc dai: x cu theo y
g=np.polyfit(PP[S[T]][:,1],PP[S[T]][:,0],3); d=PP[:,0]-np.polyval(g,PP[:,1])
def m(z,P_): 
    y=(P_[:,1]-2600)/600; d=P_[:,0]-np.polyval(g,P_[:,1]); return np.c_[z[0]+z[1]*y+z[2]*y*y+z[3]*y**3+.478*d, z[4]+z[5]*y+z[6]*y*y+z[7]*y**3+0*d]
def rs(z,cap):
    xy=m(z,PP); r=np.zeros(len(PP))
    for c in DT:
        i=cc==c
        if i.any(): r[i]=map_coordinates(DT[c],[xy[i,1],xy[i,0]],order=1,mode='nearest')
    return np.minimum(r,cap)
# khoi tao tu bac 2 toan cuc: hai dau dai anh35: tren (1357,152) duoi (1370,560)
ys=PP[S[T]][:,1]; y1,y0=ys.max(),ys.min(); a=(560-152)/((y0-y1)/600); z0=np.array([1360,-8,0,0,152-a*((y1-2600)/600),a,0,0.])
b=None
for dx in range(-16,17,4):
    for dy in range(-40,41,8):
        z=z0.copy(); z[0]+=dx; z[4]+=dy; v=rs(z,40).mean()
        if b is None or v<b[0]: b=(v,z)
print(b[0]); z=b[1]
for cap in(40,15): z=least_squares(lambda t:rs(t,cap),z,x_scale=[3,3,3,3,10,10,3,3],diff_step=1e-3).x
print(rs(z,99).mean(),np.percentile(rs(z,99),[50,90]),z); np.savez('dai.npz',z=z,g=g)
