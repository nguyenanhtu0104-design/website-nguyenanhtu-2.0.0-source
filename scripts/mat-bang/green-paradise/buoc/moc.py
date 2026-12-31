"""moc cong trinh doc tren A0 -> he sa ban"""
from vung2 import *
from shapely.geometry import Polygon
z=np.load('lop4.npz'); r=z['r']; X0,Y0=z['goc']; n,L,st,_=cv2.connectedComponentsWithStats((r==3).astype(np.uint8)); O={}
v5=lambda P:pT(np.array([(( x/.9)+vk[1]+X0,(y/.9)+vk[0]+Y0) for x,y in P])); vk=np.load('lop3.npz')['vk']
def poly(x,y,lop):
    n,L,st,_=cv2.connectedComponentsWithStats((r==lop).astype(np.uint8)); i=L[y-Y0,x-X0]
    if not i: print('trong',x,y,r[y-Y0,x-X0]); return None
    c=max(cv2.findContours((L==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0]+[X0,Y0]; P=Polygon(pT(c)).buffer(0).simplify(2.5); return [[round(float(a),1),round(float(b),1)] for a,b in P.exterior.coords[:-1]]
p1=lambda P:[[round(float(a),1),round(float(b),1)] for a,b in pT(np.array(P,float))]
t1=lambda P:p1([(200+x/.7,4000+y/.7) for x,y in P]); t4=lambda P:p1([(8600+x/.44,2600+y/.44) for x,y in P]); t3=lambda P:p1([(4200+x/.42,3900+y/.42) for x,y in P]); t2=lambda P:p1([(5300+x/.8,2700+y/.8) for x,y in P])
O['vinpearl']=t1([(1460,535),(1632,600),(1603,718),(1420,684)]); O['ks5t']=t1([(1418,686),(1602,721),(1580,853),(1407,842)])
O['mini']=[t1(P) for P in([(1535,275),(1590,245),(1655,250),(1600,322),(1530,300)],[(1665,262),(1760,300),(1745,325),(1650,297)],[(1465,358),(1530,298),(1553,312),(1500,372)],[(1312,858),(1350,858),(1345,942),(1308,942)],[(1306,957),(1343,957),(1338,1045),(1302,1045)],[(1300,1060),(1335,1060),(1330,1138),(1297,1132)],[(1215,1147),(1260,1165),(1225,1222),(1195,1205)],[(1282,1172),(1340,1196),(1315,1260),(1262,1235)])]
O['vinmec']=t4([(560,588),(650,612),(662,628),(640,655),(585,640),(530,630)]); O['luxury']=t4([(640,497),(705,527),(668,592),(612,560)]); O['qt']=t3([(1075,770),(1200,722),(1242,792),(1108,852)]); O['cleveland']=poly(7200,2690,10)
O['ks25a']=t2([(615,955-30),(680,880),(615,930)]) and p1([(6000,3862),(6057,3912),(6112,3850),(6055,3800)]); O['ks25b']=p1([(6070,3785),(6125,3840),(6190,3770),(6130,3720)]); O['ks25c']=p1([(6515,3455),(6580,3425),(6628,3540),(6565,3548)]); O['vp']=p1([(6595,3415),(6690,3380),(6720,3440),(6700,3500),(6640,3520)])
O['wel']=p1(WEL); O['welho']=p1([(5685,3110)]); O['outlet']=t1([(1060,702),(1290,745),(1262,1110),(990,985)]); O['ritz']=poly(8210,2590,3) or poly(8230,2660,3); O['ic']=poly(3118,6100,3) or poly(3170,6120,3)
O['hatnho']=p1([(6413,3467)]); O['clb']=u2([(780,745)]).tolist() and p1(u2([(780,790),(780,715)]))
V={k:[[round(float(a),1),round(float(b),1)] for a,b in v5(P)] for k,P in dict(cap=[(110,163),(1262,132),(840,500)],lau=[(712,285)],quatruc=[(610,285)],vong=[(945,253)],dinh1=[(365,235)],dinh2=[(455,215)],nui=[(300,205),(360,195),(430,180),(490,190),(515,225),(518,290),(500,340),(455,372),(410,365),(380,330),(330,290)],san=[(778,325),(893,340),(862,475),(758,462)],tl1=[(545,215)],tl2=[(365,580)],tl3=[(258,230)],tl4=[(235,90)],tl5=[(640,205)],nuoc1=[(765,690)],nuoc2=[(775,600)],song=[(840,845)],truot1=[(690,555)],truot2=[(600,730)],truot3=[(715,830)],rong=[(585,345)],safari=[(980,140)],kho=[(1170,65)]).items()}; O['vw']=V
O['golf']=p1(GOLF)
z3=np.load('lop3.npz'); G=z3['G']; gk=z3['gk']; n_,L_,st_,ce_=cv2.connectedComponentsWithStats((G==3).astype(np.uint8)); O['co']=p1([(ce_[i][0]+gk[1]+X0,ce_[i][1]+gk[0]+Y0) for i in range(1,n_) if 500<st_[i,4]<3000 and st_[i,4]/(st_[i,2]*st_[i,3])<.78]); print('co',len(O['co']))
json.dump(O,open('moc-a0.json','w'),separators=(',',':'),ensure_ascii=False); print({k:(v if len(str(v))<260 else str(v)[:200]) for k,v in O.items()})
