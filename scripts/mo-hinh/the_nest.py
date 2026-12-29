"""Midori Park The Nest: duong bao theo mat bang tung tang (nest.json); cua so, ban cong dat theo ban ve tung mau can cua chu dau tu;
ong trang, vom dinh, khoi de, vuon theo phoi canh va tong mat bang. Cach dung: python3 the_nest.py tep.bin
Ban ve goc 4.964 px, 0,0515 m/px, phia tren ban ve la huong nam; phep dat ra vi tri that suy tu nest.json (sai duoi 0,1 m)."""
from nha import *
from banve import mo_cua
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); K=.0515; AG=rad(11.5); CA,SA=math.cos(AG),math.sin(AG); H=3.3; Z0=10.8; Z=lambda f:Z0+(f-3)*H
def Q(x,y): u,v=-K*x,K*y; return (CA*u-SA*v-119.28,SA*u+CA*v+951.87)
def huong(dx,dy): return (CA*-dx-SA*dy,SA*-dx+CA*dy)
goc=lambda n:math.atan2(n[0],-n[1])
# ---- vi tri tung can (px ban ve, chua cong goc thap) va cac mo: canh T/B/L/R, loai W cua so, s cua nho, B ban cong, doan theo chieu x hoac y tang
X=[42,254,412,569,727,884,1042,1199,1356,1514,1716]; OE,OW=(660,1560),(2880,1270); Y=[228,384,541,698,856,1013]
hop=lambda i:(X[i],38,X[i+1],192)
Y2H='T B .03 .62,T W .67 .94'; Y2B='T w .08 .23,T B .28 .62,T W .67 .94'; Y1='W .05 .34,B .38 .68,W .73 .96'
m=lambda c,s:','.join(f'{c} {q}' for q in s.split(','))
Y2O='B .03 .62,W .7 .92'; Y2Oa='W .08 .3,B .38 .97'
E={'E08':(hop(0),'T W 0 .07,T s .34 .42,T W .45 .63,T B .69 .97,L W .05 .4,L s .5 .54,L W .75 .95'),**{f'E{9+i:02d}':(hop(1+i),Y2H) for i in range(4)},'E13':(hop(5),'T W .06 .33,T B .38 .97'),'E14':(hop(6),Y2B),'E15':(hop(7),Y2H),'E16':(hop(8),Y2B),
'E17':(hop(9),'T B .03 .33,T W .37 .54,T s .6 .67,T W .8 .97,R W .05 .15,R s .5 .58,R W .75 .94'),'E07':((42,229,197,384),'L B .03 .63,L W .68 .94'),'E06':((42,384,197,541),'L B .03 .63,L W .67 .95'),'E05':((42,541,197,697),'L B .03 .63,L W .67 .95'),
'E04':((14,697,197,870),'L W .07 .25,L B .32 .63,L W .77 .97,B W .02 .1,B W .67 .93'),'E03':((232,735,408,869),'B W .07 .28,B s .36 .4,B W .9 .99,R B .08 .52,R W .7 .95'),'E23':((1022,735,1197,869),'B W .72 .93,B s .6 .64,B W .01 .1,L B .08 .52,L W .7 .95'),'E22':((1234,697,1416,870),'R W .07 .25,R B .32 .63,R W .77 .97,B W .07 .33,B W .9 .98'),
'E21':((1234,541,1388,697),'R B .03 .63,R W .67 .95'),'E20':((1234,307,1388,541),'R B .34 .72,R W .76 .96'),'E19':((1229,229,1542,383),'B W .84 .96,B B .53 .8'),'E18':((1542,229,1716,383),'B B .02 .63,B W .77 .99,R W .43 .6,R W .88 .99'),
**{k:((a,229,b,361),m('B',s)) for k,a,b,s in(('E28',568,727,'W .03 .26,B .3 .61,W .66 .93'),('E27',727,884,'W .03 .26,B .3 .61,W .66 .93'),('E26',884,1042,'W .03 .26,B .3 .61,W .66 .93'),('E29',387,509,'B .03 .43,W .56 .91'))},
'E01':((232,437,387,541),'R W .1 .34,R B .41 .95'),'E02':((232,541,387,677),'R B .04 .37,R W .45 .77,R s .83 .98'),'E25':((1042,437,1197,541),'L W .1 .34,L B .41 .95'),'E24':((1042,541,1197,677),'L B .04 .37,L W .45 .77,L s .83 .98')}
Wt={**{f'W{23-i}':((35,Y[i],190,Y[i+1]),m('L',Y2O if i%2==0 else Y2Oa)) for i in range(5)},**{f'W{7+i:02d}':((1074,Y[i],1229,Y[i+1]),m('R',Y2O if i%2==0 else Y2Oa)) for i in range(5)},
'W24':((35,23,190,228),'L W .05 .25,L W .33 .47,L B .62 .97,T W .05 .25,T s .55 .66'),'W06':((1074,23,1229,228),'R W .05 .25,R W .33 .47,R B .62 .97,T s .34 .45,T W .75 .95'),'W25':((190,23,349,190),'T W .08 .4,T s .43 .56,T W .63 .95,R B .4 .97'),'W05':((915,23,1074,190),'T W .05 .37,T s .44 .57,T W .6 .92,L B .03 .6'),
'W26':((225,226,360,384),m('R',Y1)),'W27':((225,384,360,541),m('R',Y1)),'W04':((904,226,1038,384),m('L',Y1)),'W03':((904,384,1038,541),m('L',Y1)),'W28':((225,541,381,637),'R W .1 .53,R B .62 .97'),'W02':((882,541,1038,637),'L W .1 .53,L B .62 .97'),'W29':((225,698,381,826),'R B .04 .48,R W .58 .91'),'W01':((882,698,1038,826),'L B .04 .48,L W .58 .91'),
**{k:((a,880,b,1013),m('T',Y1)) for k,a,b in(('W30',396,555),('W31',555,711),('W32',711,868))},
'W18':((35,1048,238,1204),'B W .02 .22,B W .34 .45,B B .62 .97,L W .07 .23,L s .35 .45,L W .85 .97'),'W17':((238,1048,396,1204),'B B .03 .63,B W .65 .93'),'W16':((396,1048,553,1204),'B w .08 .22,B B .28 .62,B W .66 .92'),'W15':((553,1048,711,1204),'B W .05 .32,B B .37 .97'),'W14':((711,1048,868,1204),'B B .03 .63,B W .68 .95'),'W13':((868,1048,1025,1204),'B W .05 .32,B B .37 .97'),
'W12':((1025,1048,1229,1204),'B B .03 .37,B W .4 .67,B W .78 .98,R W .05 .17,R s .36 .44,R W .85 .97')}
VEC={'T':(0,-1),'B':(0,1),'L':(-1,0),'R':(1,0)}
def dung():
    M=MoHinh((-281.6,W(-501.6))); caycoi(M); vl=M.vl; S=M.p('than'); ong=M.p('ong'); rng=np.random.default_rng(5); F={f['ten']:f for f in json.load(open(os.path.join(HERE,'nest.json')))['floors']}; PL=lambda t:orient(Polygon(F[t]['p']).buffer(0).simplify(.12)); U=ops.unary_union
    GR=vl('greige','#c6beb2'); GRD=vl('greigeDam','#a39b91'); XD=vl('xamDam','#5a5653'); TOI=vl('toi','#3a3735'); TR=vl('trang','#f6f3ec'); KINH=vl('kinh','#40566b',8); KA=vl('kinhAm','#c3ab7e',8); KHUNG=vl('khung','#d9d5cd'); LAN=vl('lanCan','#6d6a64',1); LAM=vl('lam','#8d8479'); SAN=vl('san','#d6d0c6'); MAI=vl('sanMai','#a19b93'); CAM=vl('cam','#c9602a'); LUOI=vl('luoi','#6a6e72'); KC=vl('kinhCa','#a8c2c6',1); HANG=vl('hang','#4f7a2c',6); CO=vl('co','#64903a',6); NUOC=vl('nuoc','#2b9ac0',3); DA=vl('da','#cdc7bc',4); DAX=vl('daXam','#96948f',4); SHOP=vl('shop','#ffffff',5); NHUA=vl('nhua','#67676a',4); GO=vl('go','#9a6b45',7); XANH=vl('sanXanh','#3f78c4'); VACH=vl('vach','#f4f6f8'); DUONG=vl('duongCam','#dba04e')
    mo_cua(M,'cs',.75,2.55,KINH,KHUNG); mo_cua(M,'csNho',1.35,2.35,KINH,KHUNG,False); mo_cua(M,'csTo',.3,4.3,KINH,KHUNG)
    for ten,h in(('ban',H),('banTo',5)):
        L=M.p(ten); L.tu((-.5,0,.05),(.5,0,.05),(.5,0,2.6),(-.5,0,2.6),KINH,.75); L.tu((-.5,-.005,2.6),(.5,-.005,2.6),(.5,-.005,h),(-.5,-.005,h),GRD,.6); [L.tu((x-.012,-.02,.05),(x+.012,-.02,.05),(x+.012,-.02,2.6),(x-.012,-.02,2.6),KHUNG) for x in(-.2,.15)]; L.hop(0,-.5,-.2,1,1,.22,SAN,day=True); L.hop(0,-.97,1.1,1,.05,.06,LAM); L.tu((-.5,-.96,.05),(.5,-.96,.05),(.5,-.96,1.1),(-.5,-.96,1.1),LAN)
    L=M.p('lam'); [L.hop(-.33+k*.165,-.05,.02,.06,.12,H-.24,LAM) for k in range(5)]
    L=M.p('dai',nho=0); L.hop(0,-.12,-.18,1,.5,.32,TR,day=True)
    # ---- tuong, cua so, ban cong tung tang
    def can(ds,O): 
        for ten,((x0,y0,x1,y1),s) in ds.items():
            for q in s.split(','):
                c,l,a,b=q.split(); a,b=float(a),float(b); n=huong(*VEC[c]); lo=l=='w'
                if c in'TB': yy=y0 if c=='T' else y1; p,r=Q(O[0]+x0+(x1-x0)*a,O[1]+yy),Q(O[0]+x0+(x1-x0)*b,O[1]+yy)
                else: xx=x0 if c=='L' else x1; p,r=Q(O[0]+xx,O[1]+y0+(y1-y0)*a),Q(O[0]+xx,O[1]+y0+(y1-y0)*b)
                yield ten,c,l,np.array(p),np.array(r),np.array(n)
    ONG=set('E04B E03B E23B E22B E18R E17R W24T W25T W05T W06T'.split())
    nhom={'E':(E,OE,'Tháp East',(('tầng 5',5,5),('tầng 6–24',6,24),('tầng 25',25,25))),'W':(Wt,OW,'Tháp West',(('tầng 4',4,4),('tầng 5',5,5),('tầng 6–15',6,15),('tầng 16',16,16)))}; de={}; dinh={}; chinh={}
    for t,(ds,O,th,tg) in nhom.items():
        mo=list(can(ds,O)); dem=0
        for ten,f0,f1 in tg:
            P=PL(f'{th} · {ten}'); cuoi=f0==tg[-1][1]; h=5. if cuoi else H; za=Z(f0); zb=Z(f1)+h; bo=[]; dat=[]
            if f1-f0>5: chinh[t]=P
            for un,c,l,p,r,n in mo:
                mid=(p+r)/2; vo=P.exterior; q=vo.interpolate(vo.project(Point(mid))); dq=np.array((q.x,q.y))-mid
                if np.hypot(*dq)>(2.0 if l=='w' else 1.1) or P.contains(Point(mid+dq+n*.35)) or not P.contains(Point(mid+dq-n*.6)): continue
                mid=mid+n*(dq@n); w=float(np.hypot(*(r-p))); an=goc(n); tx=np.array((math.cos(an),math.sin(an))); dem+=1
                if l=='B': s=1.3; e=lambda a,o:tuple(mid+tx*a+n*o); bo.append(Polygon([e(-w/2,.5),e(w/2,.5),e(w/2,-s),e(-w/2,-s)])); dat+=[('banTo' if cuoi else 'ban',mid-n*s,an,(w,s,1),l),('lam',mid+tx*(w/2-.42)*(1 if ord(un[-1])%2 or un in ONG else -1),an,1,l)]
                else: dat.append((('csTo' if cuoi else 'cs') if l=='W' else 'csNho',mid,an,(w,1,1),l))
            T=P.difference(U(bo)) if bo else P; T=orient(max(getattr(T,'geoms',[T]),key=lambda g:g.area))
            for A,b,d,a in canh(T,.02):
                mm=((A[0]+b[0])/2+math.sin(a)*4,(A[1]+b[1])/2-math.cos(a)*4); khe=P.contains(Point(mm)); S.tu((*A,za),(*b,za),(*b,zb),(*A,zb),XD if khe else GR,.8 if khe else 1)
            for f in range(f0,f1+1):
                for k,p,an,s3,l in dat: M.dat(k,*p,Z(f),an,s3)
                for i,(A,b,d,a) in enumerate(canh(P,3)):      # dai san trang, so le tung doan nhu phoi canh
                    if f==f0 and f0<6: continue
                    ny=(math.sin(a)*-SA-math.cos(a)*CA)      # thanh phan theo truc doc ban ve
                    if d<11.5 and abs(ny)>.9 and t=='E': continue
                    n=max(1,round(d/9)); 
                    for j in range(n):
                        if (j+f*2)%5==4 and d>20: continue
                        M.dat('dai',A[0]+(b[0]-A[0])*(j+.5)/n,A[1]+(b[1]-A[1])*(j+.5)/n,Z(f),a,(d/n+.02,1,1))
            zt=zb
            if cuoi:
                dinh[t]=(P,zt); S.phang(P,zt,MAI); S.vach(P,zt,zt+1.2,GR); S.vach(orient(Polygon(P.buffer(-.3).exterior.coords)) if P.buffer(-.3).geom_type=='Polygon' else P,zt,zt+1.2,TR,.7); S.phang(P.difference(P.buffer(-.3)),zt+1.2,TR)
                for A,b,d,a in canh(P,9):                 # gian la vien mai
                    ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; S.hop((A[0]+b[0])/2-nx*.7,(A[1]+b[1])/2-ny*.7,zt+3.0,d-.6,1.6,.35,GRD,a,day=True); [S.hop(A[0]+ux*u-nx*.5,A[1]+uy*u-ny*.5,zt+1.2,.35,.5,1.9,GRD,a) for u in np.arange(1.2,d,4.2)]
        print(th,'mo:',dem)
        de[t]=PL(f'{th} · khối đế')
    # mai loi thang
    for t,O,rs in(('E',OE,((232,229,387,437),(1042,229,1197,437),(1199,229,1229,306))),('W',OW,((225,826,390,1013),(870,826,1038,1013)))):
        for x0,y0,x1,y1 in rs: S.khoi(orient(Polygon([Q(O[0]+x,O[1]+y) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])),dinh[t][1],dinh[t][1]+4,GRD,MAI)
    # ho boi va vien cam tren khoi giua thap East
    k5=chinh['E'].difference(dinh['E'][0].buffer(.4)).buffer(-.3); k5=max(getattr(k5,'geoms',[k5]),key=lambda q:q.area); z=Z(25); S.phang(chinh['E'],z+.02,DAX); q25=lambda V:orient(Polygon([Q(OE[0]+(x-48)*(1674/1418)+42,OE[1]+(y-46)*(832/706)+38) for x,y in V]))
    hb=q25([(420,62),(835,62),(835,130),(800,172),(545,172),(420,130)]).intersection(k5); ho(M,hb,z+.05,TR,NUOC); ck=q25([(500,205),(892,205),(892,318),(500,318)]).intersection(k5); S.phang(ck,z+.06,DA); S.khoi(ck.difference(ck.buffer(-1.4)),z,z+.7,SAN,HANG); rai_cay(M,k5.difference(hb.buffer(.8)),26,rng,(2,4),z,ten=('cay','buiCay','dua'))
    for A,b,d,a in canh(k5,12):
        ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; S.hop((A[0]+b[0])/2+nx*.25,(A[1]+b[1])/2+ny*.25,z-2.4,d,.7,2.9,CAM,a,day=True); S.vach(LineString([(A[0],A[1]),(b[0],b[1])]).buffer(.04),z+.4,z+1.6,KC)
    gd=ck.buffer(-.5); S.phang(gd.intersection(q25([(500,205),(700,205),(700,318),(500,318)])),z+3.4,GO)
    # ---- ong trang va vom dinh o dau cac canh nha
    def pipe(P,r=.27): ong.ong(P,r,TR,6)
    def dau(t,un,c,f0,f1,dau_,cao,zde,n=5):
        """mat dau canh nha: can un, canh c, doan f0..f1; dau_: 0 dinh o phia f0, 1 dinh o phia f1"""
        ds,O=(E,OE) if t=='E' else (Wt,OW); (x0,y0,x1,y1),_=ds[un]; nn=np.array(huong(*VEC[c]))
        g=lambda f:np.array(Q(O[0]+x0+(x1-x0)*f,O[1]+(y0 if c=='T' else y1)) if c in'TB' else Q(O[0]+(x0 if c=='L' else x1),O[1]+y0+(y1-y0)*f)); A,B=g(f0),g(f1); 
        vo=dinh[t][0].exterior; mm=(A+B)/2; q=vo.interpolate(vo.project(Point(mm))); lech=nn*((np.array((q.x,q.y))-mm)@nn)
        if np.hypot(*lech)<1.5: A,B=A+lech,B+lech
        if dau_==0: A,B=B,A            # A phia khe, B phia dinh cao
        L_=float(np.hypot(*(B-A))); u=(B-A)/L_; zt=dinh[t][1]; an=goc(nn); at=lambda s,o,zz:(*(A+u*s+nn*o),zz); ts=np.linspace(.25,L_-.25,n)
        def cung(s0): a=L_-s0; b=cao*(a/L_)**.55; return [(L_-a*math.cos(e),zt+1+cao-b+b*math.sin(e)) for e in np.linspace(0,math.pi/2,9)]
        for j,s0 in enumerate(ts):
            zd=zde-.4; du=[at(s0,.35,zd+1.5)]; P=[at(s0,.35,zd+1.5)]
            if j<n-1: P+=[at(s,.35,zz) for s,zz in cung(s0)]
            else: P.append(at(s0,.35,zt+1+cao))
            pipe(P); d=1 if j%2 else -1                 # chan ong uon vong roi xuong khoi de
            s1=min(max(s0+d*.9,.3),L_-.3); zz=[6.2,9.4,12.6][j%3]; kt=L_+.6 if j>=n/2 else -.6; pipe([at(s0,.35,zd+1.5),at(s0+d*.2,.8,zd+.3),at((s0+s1)/2,1.4,zd-.3),at(s1,1.75,zd-1.2),at(s1,1.75,min(zz,zd-2)+.9),at(s1+(.7 if kt>0 else -.7),1.75,min(zz,zd-2)),at(kt,1.75,min(zz,zd-2))])
        for j in range(n-1):                            # thanh ngang so le
            for f in range(6 if t=='E' else 5,(25 if t=='E' else 16)+1):
                if (f+j*2)%3==0 or j in(0,) and f%2==0 and n<5: mx=(ts[j]+ts[j+1])/2; S.hop(*(A+u*mx+nn*.2),Z(f)-.2,ts[j+1]-ts[j],.42,.45,TR,an,day=True)
        G=cung(.25); day=4.2                               # man luoi cong phia sau ong
        S.luoi([[at(s,.05,zt+1) for s,_ in G],[at(s,.05,zz) for s,zz in G]],LUOI); S.luoi([[at(s,.05,zz) for s,zz in G],[at(s,.05,zt+1) for s,_ in G]],LUOI,.7)
        S.luoi([[at(s,.35,zz+.1) for s,zz in G],[at(s,-day,zz+.1) for s,zz in G]],LUOI,.95); S.luoi([[at(s,-day,zz) for s,zz in G],[at(s,.35,zz) for s,zz in G]],LUOI,.6)
        for o in(-1.4,-2.8,-day): pipe([at(s,o,zz+.1) for s,zz in G],.2)
        pipe([at(L_,.35,zt+1+cao),at(L_,-day,zt+1+cao)]); pipe([at(L_,-day,zt),at(L_,-day,zt+1+cao)])
    zE,zW=Z(5),Z(4)
    for a in((('E','E04','B',0,1,0,8,zE,5),('E','E03','B',0,1,1,9.5,zE,5),('E','E23','B',0,1,0,9.5,zE,5),('E','E22','B',0,1,1,8,zE,5),('E','E17','R',0,1,0,8,zE,5),('E','E18','R',0,1,1,9,zE,5),('W','W24','T',0,1,0,8,zW,5),('W','W25','T',0,1,1,9,zW,5),('W','W05','T',0,1,0,9,zW,5),('W','W06','T',0,1,1,8,zW,5),('W','W18','B',0,.48,0,8,zW,5),('W','W18','B',.6,1,1,9,zW,4))): dau(*a)
    # ---- khoi de
    for t,zd in(('E',zE),('W',zW)):
        D=de[t]; S.phang(D,zd-.02,DA)
        for A,b,d,a in canh(D,.3):
            ux,uy=math.cos(a),math.sin(a); nx,ny=uy,-ux; at=lambda s,o=.06:(A[0]+ux*s+nx*o,A[1]+uy*s+ny*o); S.tu((*A,0),(*b,0),(*b,zd),(*A,zd),GRD); 
            if d<2.5: continue
            n=max(1,round(d/7.6)); w=d/n
            for k in range(n):
                u0,v0,u1,v1=shop(int(rng.integers(0,8))); S.tu((*at(k*w+.6),.25),(*at((k+1)*w-.6),.25),(*at((k+1)*w-.6),4.0),(*at(k*w+.6),4.0),SHOP,1,[(u0,v1),(u1,v1),(u1,v0),(u0,v0)])
                for zz in np.arange(5.6,zd-2.6,3.6): S.tu((*at(k*w+.9),zz),(*at((k+1)*w-.9),zz),(*at((k+1)*w-.9),zz+2.1),(*at(k*w+.9),zz+2.1),TOI,.8); S.hop(*at((k+.5)*w,.1),zz,w-1.8,.08,1.0,KC,a); [S.hop(*at(k*w+1.1+j*.5,.12),zz+1.1,.12,.12,1.0,LAM,a) for j in range(int((w-2)/.5)) if (k+int(zz))%2]
            for zz in(4.5,8.4,zd-.55): S.hop(*at(d/2,.55),zz,d+1.4,1.5,.4,TR,a,day=True)
        S.vach(D.buffer(-.2),zd,zd+1.1,KC)
    # ong doc giua san khoi de East: xuong mai don
    a0,b0=np.array(Q(OE[0]+408,OE[1]+677)),np.array(Q(OE[0]+1022,OE[1]+677)); nn=np.array(huong(0,1)); vo=de['E'].exterior; mm=(a0+b0)/2; q=vo.interpolate(vo.project(Point(mm))); a0,b0=a0+nn*((np.array((q.x,q.y))-mm)@nn+.45),b0+nn*((np.array((q.x,q.y))-mm)@nn+.45); Lg=float(np.hypot(*(b0-a0))); u=(b0-a0)/Lg; at=lambda s,o,zz:(*(a0+u*s+nn*o),zz)
    for j,zz in enumerate((15.4,12.6,11.6,8.6,7.6)):
        for s,ph in((-1,0),(1,Lg)): c=Lg/2+s*(.65+j*1.25); pipe([at(ph,.2,zz),at(c+s*1.0,.2,zz),at(c+s*.3,.2,zz-.3),at(c,.2,zz-1.0),at(c,.2,5.2),at(c,.6,4.4),at(c,6.2,4.1),at(c,6.9,3.4),at(c,6.9,0)],.24)
    S.hop(*(a0+u*Lg/2+nn*3.4),4.35,15,7,.25,TR,goc(nn),day=True)
    # san vuon tren de
    c4=lambda V,O,k=1:orient(Polygon([Q(*p) for p in V]).buffer(0)); k2=4964/1900
    kk=lambda V:orient(Polygon([Q(x*k2,y*k2) for x,y in V]).buffer(0)); em=lambda P,r=.9:P.buffer(-r).buffer(2*r).buffer(-r)
    sE=de['E'].intersection(kk([(403,735),(652,735),(652,858),(403,858)])).difference(PL('Tháp East · tầng 5').buffer(.3)); S.phang(sE,zE+.03,DAX); xE=U([em(kk(V),.5) for V in([(410,755),(470,750),(500,762),(455,800),(410,790)],[(520,742),(640,742),(640,770),(560,775)],[(410,820),(520,838),(640,835),(640,856),(410,856)],[(470,800),(500,830),(490,838),(455,808)],[(545,800),(610,800),(600,812),(550,812)],[(622,775),(648,775),(648,830),(630,830)])]).intersection(sE); S.khoi(xE,zE,zE+.6,SAN,CO); rai_cay(M,xE,30,rng,(3.5,6.5),zE+.5,ten=('cay','cay2','buiCay')); rai_cay(M,xE,46,rng,(.8,1.4),zE+.5,ten=('buiCay',))
    sW=kk([(1250,634),(1438,634),(1438,820),(1250,820)]).intersection(de['W'].buffer(.5)).difference(PL('Tháp West · tầng 4').buffer(.3)); S.phang(sW,zW+.03,DA); hW=kk([(1294,645),(1410,645),(1410,805),(1294,805)]).intersection(sW); ho(M,hW,zW+.05,TR,NUOC); [S.khoi(em(kk(V),.4),zW,zW+.6,TR,CO) for V in([(1306,690),(1322,684),(1328,712),(1310,716)],[(1306,740),(1322,734),(1334,752),(1310,764)])]; xW=sW.difference(hW.buffer(1)); S.khoi(xW.difference(xW.buffer(-1.6)).difference(hW.buffer(1.6)),zW,zW+.5,SAN,CO); rai_cay(M,xW,26,rng,(2.5,5),zW,ten=('cay','buiCay','dua')); [M.dat('du',*Q(1418*k2,(655+j*22)*k2),zW,j,1,128) for j in range(7)]
    # hoc cam tang 4 thap West, mat bac
    for x in(1255,1315,1375): p=np.array(Q(x*k2,947*k2)); S.hop(*(p+nn*.1),Z(4)+.1,5.6,.25,2.9,CAM,goc(nn)); S.khoi(orient(Point(p+nn*.9).buffer(1.9)),zW,zW+.7,SAN,HANG)
    # ---- san dat theo tong mat bang
    lo=kk([(182,585),(955,585),(965,428),(1078,428),(1092,445),(1610,445),(1668,500),(1674,1160),(1636,1206),(842,1206),(800,1184),(610,1186),(600,1160),(530,1160),(520,1186),(182,1206)]); D2=U([de['E'],de['W']]); S.phang(lo.difference(D2.buffer(-1)),.07,DA)
    dx=U([em(kk(V),1) for V in([(195,720),(250,720),(250,945),(420,945),(420,880),(445,880),(445,945),(610,945),(620,870),(660,945),(800,945),(850,770),(905,770),(900,810),(860,830),(810,985),(600,990),(600,1160),(530,1160),(530,985),(230,985),(195,930)],[(1065,445),(1610,445),(1610,470),(1440,485),(1440,630),(1255,630),(1255,485),(1065,470)])]).intersection(lo).difference(D2.buffer(.5)); S.phang(dx,.11,NHUA)
    for y0,y1 in((500,628),(642,768)):
        S.phang(kk([(988,y0),(1068,y0),(1068,y1),(988,y1)]),.14,XANH); c=lambda V:S.phang(LineString([Q(x*k2,y*k2) for x,y in V]).buffer(.09,cap_style=2),.17,VACH); c([(1000,y0+8),(1056,y0+8),(1056,y1-8),(1000,y1-8),(1000,y0+8)]); c([(1000,(y0+y1)/2),(1056,(y0+y1)/2)]); S.phang(Point(Q(1028*k2,(y0+y1)/2*k2)).buffer(1.8).difference(Point(Q(1028*k2,(y0+y1)/2*k2)).buffer(1.65)),.17,VACH)
        for y in(y0+10,y1-10): p=Q(1028*k2,y*k2); S.hop(*p,0,.18,.18,3.6,TOI); S.hop(*p,2.9,1.8,.12,1.1,TR,AG)
    cx=U([em(kk(V),1) for V in([(880,830),(980,790),(1020,830),(1045,900),(1030,985),(900,960)],[(440,880),(605,880),(590,935),(450,935)],[(190,1000),(500,990),(515,1050),(500,1150),(200,1170)],[(615,1000),(800,1000),(830,1060),(620,1130)],[(820,1010),(1010,1000),(1000,1050),(840,1070)],[(1130,985),(1400,970),(1420,1040),(1180,1050)],[(1440,985),(1530,985),(1525,1130),(1090,1165),(1080,1120)],[(620,1120),(800,1110),(1060,1130),(1050,1170),(640,1180)],[(1590,480),(1655,520),(1655,940),(1600,940)],[(190,590),(950,590),(950,608),(190,608)],[(190,610),(225,610),(225,715),(190,715)])]).intersection(lo).difference(U([D2.buffer(1.6),dx.buffer(.7)])); S.khoi(cx,.07,.25,DA,CO)
    xe=LineString([Q(x*k2,y*k2) for x,y in((185,1082),(330,1075),(520,1068),(610,1068),(780,1068),(830,1108),(1040,1110),(1100,1082),(1490,1082),(1555,1130))]).buffer(1.5); S.phang(xe.intersection(lo).difference(dx),.29,DUONG); S.phang(em(kk([(845,1015),(900,1045),(985,1012),(1000,1030),(960,1075),(870,1075)]),.8),.3,vl('sanNuoc','#5b9bd8')); S.phang(em(kk([(1200,990),(1320,980),(1335,1030),(1230,1042),(1195,1020)]),.8),.3,GO)
    for j,m_ in enumerate(('#d8574a','#e8b64a','#4f93d6')): S.phang(LineString([Q(x*k2,y*k2) for x,y in((830+j*4,960),(850+j*4,900),(838+j*4,820),(858,785-j*4),(885,785-j*4),(900-j*4,810),(870+j*3,850))]).buffer(.28),.2+j*.01,vl('vong'+str(j),m_))
    p=Q(908*k2,905*k2); [S.hop(p[0]+x,p[1]+y,0,1.6,1.6,h,vl(n,c)) for x,y,h,n,c in((0,0,3.2,'choiVang','#f0c02e'),(2.4,1,2.4,'choiXanh','#2f86d8'),(-2,2,2.8,'choiDo','#d94f3d'))]; S.ong([(p[0],p[1],3),(p[0]+3,p[1]-1,2.2),(p[0]+4,p[1]-4,1.0),(p[0]+2,p[1]-6,.4)],.45,vl('choiXanh'),8)
    tranh=U([dx.buffer(1),xe.buffer(1),D2.buffer(3)]); rai_cay(M,cx.buffer(-.6),86,rng,(5,8.5),.2,tranh=tranh); rai_cay(M,cx,120,rng,(.8,1.7),.2,tranh=xe,ten=('buiCay',)); hang_cay(M,LineString([Q(x*k2,y*k2) for x,y in((190,1192),(520,1180))]),8,rng,(7,9),.1); hang_cay(M,LineString([Q(x*k2,y*k2) for x,y in((625,1178),(840,1192),(1620,1192),(1652,1150),(1652,500))]),8,rng,(7,9),.1)
    for k in range(54): M.dat('nguoi',*Q(rng.uniform(300,1550)*k2,rng.uniform(1072,1096)*k2),.3,k,1,int(rng.integers(1,9)))
    for x,y,a in((440,970,0),(560,1090,1.57),(720,968,0),(1210,460,0),(1550,460,0),(225,820,1.57)): M.dat('xe',*Q(x*k2,y*k2),.12,AG+a,1,int(rng.integers(1,9)))
    M.lo,M.de,M.chinh=lo,de,chinh; return M
if __name__=='__main__': dung().xuat(sys.argv[1])
