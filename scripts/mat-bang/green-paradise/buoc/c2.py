from chieu import *
_T9=np.load('T9.npy'); _AT=np.load('dv2.npz')['AT']
pT=lambda P:p9(np.array(P,float)@_T9[:,:2].T+_T9[:,2])          # A0 cat -> he sa ban
pK=lambda P:pT(np.array(P,float)@_AT[:,:2].T+_AT[:,2])          # khu A -> he sa ban
def nguoc(f):
    q=np.float32([[0,0],[1000,0],[0,1000]]); M=cv2.getAffineTransform(np.float32(f(q)),q); return lambda P:np.array(P,float)@M[:,:2].T+M[:,2]
sT,sK=nguoc(pT),nguoc(pK)
