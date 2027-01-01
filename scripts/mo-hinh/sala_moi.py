"""Sarene va Savila (Khu do thi Sala) dung theo mat bang va sa ban that.
Savila: sa ban that cua chu dau tu (10 clip, 4 anh Tu gui 30/12/2026) + mat bang tang dien hinh, tang 1.
Sarene: mat bang tang 5 (28/09/2026), mat bang tien ich tang 4, mat cat, hai phoi canh. Goi tu thu_thiem.py (cum sarene, savila)."""
from thu_thiem import *
def bo_goc(P,r): return orient(P.buffer(-r,join_style=2).buffer(r,quad_segs=6))
def goc_ngoai(P,r): return orient(P.buffer(-r).buffer(r,quad_segs=6))
def vong_bo(w,h,r,n=48,c=(0,0)):
    """n diem deu tren chu nhat bo goc, de dan luoi"""
    P=orient(hb(-w/2,-h/2,w/2,h/2).buffer(-r).buffer(r,quad_segs=8)) if r else hb(-w/2,-h/2,w/2,h/2); L=P.exterior; o=L.project(Point(w/2,0)); return [(lambda p:(p.x+c[0],p.y+c[1]))(L.interpolate((o+k*L.length/n)%L.length)) for k in range(n)]
def day_dung(S,L,z0,z1,mat,ao=1):
    for l in(getattr(L,'geoms',None) or [L]):
        if l.geom_type in('LineString','LinearRing') and l.length>.3: C=np.array(l.coords); S.luoi([np.c_[C,np.full(len(C),z0)],np.c_[C,np.full(len(C),z1)]],mat,ao)
def dem_deu(L,buoc):
    n=max(1,round(L.length/buoc))
    for k in range(n):
        s=(k+.5)*L.length/n; p,a,b=L.interpolate(s),L.interpolate(max(0,s-.1)),L.interpolate(min(L.length,s+.1)); yield p.x,p.y,math.atan2(b.y-a.y,b.x-a.x)
# ================================================================ SAVILA
GSV=27.9; HV=3.6; Z4=13.6; Z5=Z4+HV; ZR=Z4+8*HV
def savila():
    c=ll(*NSV); T_=[((c[0]+430.48-480,c[1]-(296.22-270)),GSV+180,.54),((c[0]+525.76-480,c[1]-(245.77-270)),GSV,-.55)]      # tam thap, huong dau ngoai, lech khe giua
    KH=[]
    for (x,y),g_,l in T_: a=rad(GSV); KH.append((x+l*math.cos(a),y+l*math.sin(a),rad(g_)))
    def F(k):
        x,y,a=KH[k]; return lambda P:orient(affinity.translate(affinity.rotate(P,a,origin=(0,0),use_radians=True),x,y))
    def f1(k,u,v): x,y,a=KH[k]; return x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)
    M,T,S,rng=moi(Point(KH[0][:2]),Point(KH[1][:2]),seed=34); vl=M.vl
    CR=vl('kemSV','#d8d0c3'); CR2=vl('kemSV2','#c7beb0'); RA=vl('ranhNau','#5a3f37'); KG=vl('kinhSV','#3c6076',8); KS=vl('kinhSV2','#cfdcdd',8); TE=vl('tamTeal','#2f6b80'); LC=vl('lanCanSV','#86b4bb',1); NEP=vl('nepSV','#3a3432'); AM=vl('kinhAm','#e0b06c',8); DEN_=vl('denTrang','#fdfbff',7); DO=vl('dongSV','#8a5a38'); DA_=vl('daSV','#aaa6a1'); NAU=vl('nauSam','#3b2a26'); TRG=vl('trangSV','#e6e0d6'); LA=vl('tuongCay','#3f6b2a',6); XB=vl('nuocXanh','#2448c8',3)
    # --- mot san dien hinh, he rieng: +x la dau ngoai (dong ho), can bang qua truc giua
    doi=lambda P:U([P,affinity.scale(P,-1,1,origin=(0,0))]); lat=lambda P:U([P,affinity.scale(P,1,-1,origin=(0,0))])
    bcl=lambda a,b:goc_ngoai(hb(a,-8.7,b,8.7),.7); goc_=lat(bo_goc(hb(38.0,2.9,44.0,8.6),2.5))
    ngoai=U([bo_goc(hb(28.0,-7.6,43.2,7.6),1.5),bcl(28.0,32.9),goc_,hb(28,-7.6,30,7.6)]); giua=U([goc_ngoai(hb(-15.7,-7.6,15.7,7.6),.4),doi(bcl(10.8,15.7))]).difference(lat(hb(-.8,6.4,.8,9)))
    kinhN=hb(28.3,-7.0,42.4,7.0).difference(lat(hb(28,6.2,32.7,9))).difference(lat(Polygon([(38.6,9),(38.6,6.3),(41.2,5.6),(42.0,3.0),(46,3.0),(46,9)]))); kinhG=hb(-15.4,-7.0,15.4,7.0).difference(doi(lat(hb(11,6.2,16,9)))).difference(lat(hb(-1.2,5.4,1.2,9)))
    san=[ngoai,affinity.scale(ngoai,-1,1,origin=(0,0)),giua]; kinh=[kinhN,affinity.scale(kinhN,-1,1,origin=(0,0)),kinhG]
    L=M.p('svS')
    for q in san: q=orient(q); L.khoi(q,-.45,.14,CR,CR2); L.phang(q,-.45,CR,.55); L.vach(q.buffer(.05),-.22,-.05,RA)
    for q,k in zip(san,kinh):
        k=orient(k); L.vach(k,.14,HV-.45,KG,.9); v=q.buffer(-.1).exterior.difference(k.buffer(1.15)); day_dung(L,v,.14,1.3,LC); 
        for l in(getattr(v,'geoms',None) or [v]):
            if l.length>1: L.ong([(x,y,1.3) for x,y in l.simplify(.05).coords],.035,NEP,3)
        for A,b,d,a in canh(k,.8):     # nep kinh va o mo
            m=max(1,round(d/1.25))
            for t in range(m+1): L.hop(A[0]+(b[0]-A[0])*t/m,A[1]+(b[1]-A[1])*t/m,.14,.06,.12,HV-.6,NEP,a)
    for x,w in((34.4,1.0),(37.3,1.0),(8.6,1.0),(4.2,1.0)):          # tam teal dac trung giua cac o kinh phong ngu
        for sx in(-1,1):
            for sy in(-1,1): L.hop(sx*x,sy*7.04,.14,w,.1,HV-.6,TE); L.hop(sx*(x-1.75),sy*7.02,.14,2.0,.06,HV-.6,KS)
    for k in(0,1):
        x,y,a=KH[k]; Fk=F(k)
        for f in range(7): M.dat('svS',x,y,Z5+f*HV,a)
        dam=lambda u,v,z,w,h,t,m,**kw:S.hop(*f1(k,u,v),z,w,h,t,m,a,**kw)
        for f in range(7):         # chau cay hai dau ban cong
            for sx in(-1,1):
                for sy in(-1,1):
                    for u in(29.0,15.0,39.6): M.dat('buiCay',*f1(k,sx*u,sy*8.0),Z5+f*HV+.14,rng.uniform(0,6),rng.uniform(.9,1.5))
        # --- tang 4: lui vao, cot, vuon quanh
        for q in(hb(28.6,-5.6,40.6,5.6),hb(-41.5,-5.6,-28.6,5.6),hb(-15.2,-6.4,15.2,6.4)): S.vach(Fk(q),Z4,Z5-.45,AM if q.bounds[0]!=-15.2 else KS,.85)
        for u in(30.5,36.5,42.2,-30.5,-36.5,-42.2,13.5,6.5,-6.5,-13.5):
            for v in(-6.7,6.7): dam(u,v,Z4,.8,.8,HV-.4,CR2)
        # --- loi thang may: hai cot da chay suot, loe thanh mu mai
        for sx in(-1,1):
            u0=sx*21.75; S.vach(Fk(affinity.translate(hb(-6.3,-5.5,6.3,5.5),u0,0)),Z4,ZR+1.2,CR,.85); S.phang(Fk(affinity.translate(hb(-6.3,-5.5,6.3,5.5),u0,0)),ZR+1.2,CR2)
            for f in range(8):       # dai kinh nho hai ben cot
                for du in(-4.7,4.7):
                    for v in(-5.56,5.56): dam(u0+du,v,Z4+f*HV+.9,1.7,.1,1.9,KS); dam(u0+du,v*1.02,Z4+f*HV+.55,2.6,.25,.22,RA)
            S.vach(Fk(affinity.translate(goc_ngoai(hb(-3.3,-7.9,3.3,7.9),.35),u0,0)),Z4,49.2,CR2)
            for v in(-7.93,7.93):
                for du in(-.75,-.25,.25,.75): dam(u0+du,v,Z4+1,.07,.08,ZR+5-Z4,NAU)
                for f in range(9): dam(u0,v,Z4+1.2+f*HV,6.5,.07,.06,NAU); dam(u0+(1.9 if f%2 else -1.9),v,Z4+1.2+f*HV,.05,.07,HV,NAU)
                dam(u0+2.75,v,Z4+.4,.2,.14,ZR+5.6-Z4,DEN_); dam(u0,v*1.004,Z4,3.4,.3,3.0,LA)
            S.vach(Fk(affinity.translate(hb(-4.4,-6.2,4.4,6.2),u0,0)),ZR,49.6,CR)       # buong thang tren mai
            for su in(-1,1): dam(u0+su*4.45,0,ZR+1.2,.12,2.6,2.6,AM)
            G=[]
            for t in np.linspace(0,1,9): e=1-math.sqrt(max(0,1-t**2.2)); w_=9.0+(15.2-9.0)*e; h_=13.2+(17.0-13.2)*e; G.append([(*f1(k,u0+px_,py_),48.0+2.1*t) for px_,py_ in vong_bo(w_,h_,.5+1.1*t)])
            S.luoi(G,CR,kin=True); mu=affinity.translate(goc_ngoai(hb(-7.8,-8.7,7.8,8.7),1.5),u0,0)
            S.phang(Fk(mu),50.1,CR,.6); S.vach(Fk(mu),50.1,50.45,CR); S.vach(Fk(mu.buffer(-.35)),50.45,50.75,NAU); S.phang(Fk(mu),50.45,CR,.7); S.phang(Fk(mu),50.75,CR,.6); S.vach(Fk(mu),50.75,51.3,TRG); S.phang(Fk(mu),51.3,CR2)
            m2=affinity.translate(hb(-4.6,-4.4,4.6,4.4),u0,0); S.khoi(Fk(m2),51.3,51.6,NAU,DO); S.phang(Fk(affinity.translate(hb(-3.6,-3.4,3.6,3.4),u0,0)),51.64,vl('goDo','#a9643a',7))
            for px_,py_,qa in dem_deu(LineString(Fk(mu.buffer(-.2)).exterior.coords),1.5): S.hop(px_,py_,50.47,.35,.2,.24,DEN_,qa)
        # --- mai: be tong kem, lan can kinh, vuon
        for i,q in enumerate(san):
            R_=orient(q.buffer(.3)); R_=orient(R_.buffer(1.4).buffer(-1.4)) if i==2 else R_; Z=ZR; S.phang(Fk(R_),Z-.45,CR,.55); S.vach(Fk(R_),Z-.45,Z+1.5,CR); S.vach(Fk(R_.buffer(.05)),Z-.22,Z-.02,RA); S.phang(Fk(R_.difference(R_.buffer(-.7))),Z+1.5,CR2); S.vach(Fk(R_.buffer(-.7)),Z+1.0,Z+1.5,CR,.8); D_=R_.buffer(-.7); S.phang(Fk(D_),Z+1.0,vl('latMai','#b9ab97',4)); day_dung(S,LineString(Fk(R_.buffer(-.45)).exterior.coords),Z+1.5,Z+2.6,LC)
            if i==2:       # ho boi giua hai loi thang
                hb_=U([hb(-9.8,-5.0,9.8,5.4),hb(-7.4,-6.2,7.4,6.4)]); S.vach(Fk(hb_.buffer(.25,join_style=2)),Z+1.0,Z+1.75,vl('thanhHo','#1f86b8',3)); S.phang(Fk(hb_.buffer(.25,join_style=2).difference(hb_)),Z+1.75,TRG); S.phang(Fk(hb_),Z+1.68,vl('nuocHoSV','#1fb4cf',3))
                for sx in(-1,1):
                    S.phang(Fk(orient(hb(min(sx*10.2,sx*15),-6.4,max(sx*10.2,sx*15),6.4))),Z+1.06,T['GO']); bon=orient(affinity.translate(hb(-1.5,-1.3,1.5,1.3),sx*13,-5)); 
                    for v in(-5.2,5.2): b_=Fk(affinity.translate(hb(-1.9,-1.0,1.9,1.0),sx*12.6,v)); S.khoi(b_,Z+1,Z+1.5,TRG,T['CO']); rai_cay(M,b_,5,rng,(1.2,3.2),Z+1.5,ten=('buiCay','dua','cay'))
                    for v in(-2.4,0,2.4): dam(sx*11.6,v,Z+1.1,1.9,.7,.35,TRG)
                    M.dat('du',*f1(k,sx*13.4,-1.2),Z+1.05,0,1,int(rng.integers(0,4))); M.dat('du',*f1(k,sx*13.4,1.8),Z+1.05,0,1,2)
            else:
                sx=1 if i==0 else -1
                for V in([(29.5,-6.8),(38,-6.8),(40.5,-4.2),(37.5,-4.4),(35.5,-5.4),(29.5,-5.4)],[(29.5,6.8),(37,6.9),(41.0,4.2),(41.4,.5),(39.6,.8),(38.2,3.6),(35,5.2),(29.5,5.3)],[(33.0,-1.8),(36.4,-2.4),(37.4,-.4),(35.6,1.2),(33.2,.6)]):
                    b_=Fk(orient(Polygon([(sx*x_,y_) for x_,y_ in V]).buffer(0).buffer(-.5).buffer(.5))); S.khoi(b_,Z+1,Z+1.5,TRG,T['CO']); rai_cay(M,b_,11,rng,(1.0,1.9),Z+1.5,ten=('buiCay',)); rai_cay(M,b_.buffer(-.2),3,rng,(3.2,4.6),Z+1.4,ten=('cay','cay2'))
                for u,v in((31.4,-2.6),(31.4,2.8),(37.8,-2.2)): dam(sx*u,v,Z+1.05,2.6,.7,.5,DO); M.dat('nguoi',*f1(k,sx*(u+.6),v+.9),Z+1.05,1,1,int(rng.integers(1,9)))
                # gian go uon hinh canh, hai than cay
                go=vl('goDan','#b9793f'); mat=lambda s,t:(sx*(30.6+s*8.4),(t-.5)*(3.2+2.2*math.sin(math.pi*s))-.4,Z+5.2+1.5*math.cos(math.pi*2*s)*.55+1.4*(2*t-1)**2)
                P3=lambda q:(*f1(k,q[0],q[1]),q[2])
                for s in np.linspace(0,1,11): S.ong([P3(mat(s,t)) for t in np.linspace(0,1,7)],.06,go,4)
                for t in np.linspace(0,1,6): S.ong([P3(mat(s,t)) for s in np.linspace(0,1,13)],.06,go,4)
                for t in(.32,.68): S.ong([P3((sx*33.6,-.4,Z+1.0)),P3((sx*33.6,-.4+(t-.5)*1.2,Z+3)),P3(mat(.42,t))],.13,go,5)
        # --- dau hoi: tru da hai ben, khe kinh toi, vach den, dong ho o dau ngoai
        for sx in(-1,1):
            zt=45.4 if sx>0 else ZR+1.5
            for v in(-2.35,2.35): dam(sx*43.6,v,Z4,1.7,1.25,zt-Z4,DA_)
            dam(sx*43.4,0,Z4,1.3,3.6,zt-Z4-.1,NAU); dam(sx*43.5,0,zt-2.9 if sx>0 else zt-.6,1.75,3.6,2.9 if sx>0 else .6,DA_ if sx<0 else NAU)
            for f in range(7):
                for v in(-1.15,1.15): dam(sx*44.06,v,Z5+f*HV+.8,.08,1.0,1.9,KG)
                for v in(-2.35,2.35): [dam(sx*44.47,v,Z5+f*HV+1+t*.22,.06,.7,.08,TXs) for t in range(5) for TXs in(vl('xamChop','#7d7a76'),)]
            dam(sx*44.12,0,Z4+1.5,.16,.24,zt-Z4-(5 if sx>0 else 2.5),DEN_)
            if sx>0:
                for h in range(12): aa=h*TAU/12; r_=1.12; dam(44.42,r_*math.sin(aa),zt-1.45+r_*math.cos(aa)-.09,.08,.09 if h%3 else .16,.18 if h%3 else .26,vl('kimDongHo','#e8d7b0'))
                S.ong([(*f1(k,44.47,0),zt-1.45),(*f1(k,44.47,.5),zt-.85)],.05,vl('kimDongHo'),4); S.ong([(*f1(k,44.47,0),zt-1.45),(*f1(k,44.47,-.1),zt-.55)],.04,vl('kimDongHo'),4)
        # --- khoi de 3 tang: khung da trang bo goc, hai lop kinh am, dien nep dong
        de=orient(Polygon([(-49.3,-9.6),(42.4,-9.6),(47,-5),(47,5),(42.4,9.6),(-49.3,9.6)])); de=orient(de.buffer(-1.2).buffer(1.2,quad_segs=5)) ; dW=Fk(de)
        if 'svD' not in M.phan:
            w=7.6; a2=w/2; L=M.p('svD'); L.tu((-a2,.7,0),(a2,.7,0),(a2,.7,12.4),(-a2,.7,12.4),AM,.9); L.hop(0,.35,3.9,w,.8,.55,NAU); L.hop(0,.35,8.0,w,.8,1.1,NAU); L.hop(0,.1,7.9,w-1.2,.5,.12,DO); L.hop(0,.25,11.5,w,1.2,.9,TRG)
            for sx in(-1,1):
                L.hop(sx*(a2-.42),0,0,.84,1.3,11.6,TRG); L.hop(sx*(a2-.88),-.45,.3,.07,.12,11.0,DEN_)
                o=L.dinh([(sx*(a2-.84),-.35,11.5)]+[(sx*(a2-.84-1.0+1.0*math.sin(q)),-.35,10.5+1.0*math.cos(q)) for q in np.linspace(0,math.pi/2,6)],TRG); [L.i.extend([o,o+1+j,o+2+j]) for j in range(5)]
            for x_ in np.linspace(-a2+1.6,a2-1.6,5): L.hop(x_,.6,0,.07,.16,11.4,NAU)
            G_=M.p('svG'); G_.tu((-.09,-.95,.62),(.09,-.95,.62),(.09,-.35,0),(-.09,-.35,0),DO); G_.tu((-.09,-.95,.62),(-.09,.1,.75),(.09,.1,.75),(.09,-.95,.62),DO); G_.tu((-.09,-.95,.62),(-.09,-.35,0),(-.09,.1,.1),(-.09,.1,.75),DO,.8); G_.tu((.09,-.95,.62),(.09,.1,.75),(.09,.1,.1),(.09,-.35,0),DO,.8)
        for A,b,d,q in canh(dW,.6):
            m=max(1,round(d/7.6)); 
            for t in range(m):
                X_,Y_=A[0]+(b[0]-A[0])*(t+.5)/m,A[1]+(b[1]-A[1])*(t+.5)/m
                if d>3: M.dat('svD',X_,Y_,0,q,(d/m/7.6,1,1))
                else: S.hop(X_,Y_,0,d/m+.1,1.2,12.4,TRG,q)
        S.phang(dW.buffer(.6),12.4,CR,.6); S.vach(dW.buffer(.6),12.4,12.72,NAU); S.phang(dW.buffer(.6),12.72,NAU); S.vach(dW.buffer(.05),12.7,13.45,NAU); [M.dat('svG',px_,py_,12.7,qa) for px_,py_,qa in dem_deu(LineString(dW.buffer(.1).exterior.coords),.52)]
        S.phang(dW.buffer(.9),13.42,CR,.6); S.vach(dW.buffer(.9),13.42,13.72,CR); S.phang(dW.buffer(.9),13.72,vl('latSV','#b3a693',4)); day_dung(S,LineString(dW.buffer(-.3).exterior.coords),13.72,14.8,LC)
        # vuon tang 4 va ho uon xanh o goc
        for V in([(28,-9.1),(17,-9.1),(17,-7.9),(28,-7.9)],[(28,9.1),(17,9.1),(17,7.9),(28,7.9)],[(-28,-9.1),(-17,-9.1),(-17,-7.9),(-28,-7.9)],[(-28,9.1),(-17,9.1),(-17,7.9),(-28,7.9)],[(-15,-9.2),(15,-9.2),(15,-8.4),(-15,-8.4)],[(-15,9.2),(15,9.2),(15,8.4),(-15,8.4)],[(-48.8,-9),(-44.8,-9),(-44.8,9),(-48.8,9)],[(29,-9.1),(40,-9.1),(40,-8.3),(29,-8.3)],[(29,9.1),(40,9.1),(40,8.3),(29,8.3)]):
            b_=Fk(orient(Polygon(V))); S.khoi(b_,13.72,14.05,TRG,T['CO']); rai_cay(M,b_,max(6,int(b_.area/1.6)),rng,(.9,1.8),14.0,ten=('buiCay',)); rai_cay(M,b_,max(1,int(b_.area/9)),rng,(2.4,3.6),14.0,ten=('cay','cay2')) if b_.area>10 else None
        u_=np.linspace(0,1,24); mep=[(41.6+4.2*math.sin(math.pi*(.1+.8*t)) -1.2+.5*math.sin(9*t),-6.4+12.8*t) for t in u_]; hx=orient(LineString(mep).buffer(1.05)); hx=orient(hx.intersection(de.buffer(-.7)) if hx.intersection(de.buffer(-.7)).geom_type=='Polygon' else hx); S.khoi(Fk(hx.buffer(.2)),13.72,14.0,TRG,TRG); S.phang(Fk(hx),14.03,XB)
        # sanh vao hai loi, phia duong B8 (nam)
        nam=1 if k==0 else -1
        for sx in(-1,1):
            dam(sx*21.75,nam*9.75,.1,8.2,.5,10.6,NAU); [dam(sx*21.75+t*.9,nam*10.05,3.4,.12,.16,6.6,DO) for t in range(-4,5)]; dam(sx*21.75,nam*12.2,4.1,9.4,5.2,.4,NAU); [dam(sx*21.75+t*4.3,nam*14.4,0,.22,.22,4.1,NAU) for t in(-1,1)]; dam(sx*21.75,nam*10.1,.3,4.2,.3,3,AM)
    # --- mat dat: via he, bon cay, vuon giua hai khoi de
    cx,cy=(KH[0][0]+KH[1][0])/2,(KH[0][1]+KH[1][1])/2; a=rad(GSV); Gm=lambda P:orient(affinity.translate(affinity.rotate(P,a,origin=(0,0),use_radians=True),cx,cy)); g1=lambda u,v:(cx+u*math.cos(a)-v*math.sin(a),cy+u*math.sin(a)+v*math.cos(a))
    lo=Polygon([(-114,-9),(-107,-17),(104,-17),(117,-4),(117,11),(110,17.5),(-107,17.5),(-114,9)]).buffer(-3).buffer(3); S.phang(Gm(lo),.05,vl('latVia','#b9b0a2',4)); DE_=[F(k)(hb(-49.3,-9.6,47,9.6)) for k in(0,1)]; 
    for sy in(-1,1):
        for t in range(-10,11):
            u=t*10.2; vao=sy<0 and any(abs(u-q)<8 for q in(-75.6,-32.1,32.1,75.6)); b_=hb(u-3.7,15.0,u+3.7,16.8) if sy>0 else hb(u-3.7,-16.4,u+3.7,-14.6)
            if vao or not lo.buffer(-.4).contains(b_): continue
            S.phang(Gm(b_),.12,T['CO']); rai_cay(M,Gm(b_),9,rng,(.8,1.3),.1,ten=('buiCay',)); M.dat('cay' if t%2 else 'cay2',*g1(u,15.9*sy if sy>0 else -15.5),.1,t,rng.uniform(6.5,8.5))
    vg=hb(-4.6,-15,4.6,15); S.phang(Gm(vg),.1,vl('latSang2','#cfc6b8',4))
    for sx in(-1,1): b_=orient(Polygon([(sx*4.4,-9),(sx*2.6,-8),(sx*3.4,-4),(sx*2.4,0),(sx*3.2,4),(sx*2.4,8),(sx*4.4,9)])); S.phang(Gm(b_),.16,T['CO']); rai_cay(M,Gm(b_),12,rng,(1,2),.1,ten=('buiCay',)); rai_cay(M,Gm(b_),4,rng,(3,4.5),.1,ten=('cay','cay2'))
    e=Gm(affinity.scale(Point(0,0).buffer(1,24),2.2,3)); S.khoi(e,0,.7,TRG,T['CO']); S.ong([(*g1(0,-.6),.6),(*g1(.7,0),2.4),(*g1(-.3,.7),3.6),(*g1(.2,1.3),4.4)],[.35,.28,.2,.1],DO,6); S.phang(Gm(affinity.scale(Point(0,-10.5).buffer(1,24),2.4,1.6)),.16,vl('vangTron','#c99a35'))
    for sx in(-1,1):
        for t in range(5): M.dat('dua',*g1(sx*(105.5+2*(t%2)),-9+t*4.4),.1,t,rng.uniform(6.5,8.5))
    bong_=U(DE_).buffer(1); [M.dat('nguoi',*g1(rng.uniform(-100,100),s_*rng.uniform(11.5,14)),.1,1,1,int(rng.integers(1,9))) for s_ in(-1,1) for _ in range(26)]
    return M,dict(sv=[F(k)(hb(-43.8,-7.6,43.8,7.6)) for k in(0,1)],z=(ZR,))
# ================================================================ SARENE
GSR=27.9; ZP=12.7; HE=7.4; HS=3.5; Z5S=ZP+HE; Z25=Z5S+20*HS; ZM_=Z25+5
KHE=dict(a=((385,1082),[(302,1220,322,1306),(443,1220,460,1306),(443,1115,460,1168),(158,1067,248,1081),(150,947,248,966),(264,947,364,966)]),b=((385.5,398),[(246,176,266,262),(443,176,460,262),(443,270,460,369),(158,360,246,378),(150,505,250,525),(264,505,364,525)]),
    c=((1015.5,488),[(905,443,1000,462),(1030,443,1128,462),(905,520,1000,537),(1030,520,1128,537)]),d=((1015.5,998),[(905,947,1000,966),(1030,947,1128,966),(905,1024,1000,1040),(1030,1024,1128,1040)]))
def _guong():
    """lo canh Sarene doi xung qua duong o giua hai lo (sa ban that Tu gui 01/01/2027). Truc di qua tim duong tren anh ve tinh"""
    import sala_ben; o=sala_ben.mer(11880250+979*.5,1207450-1078*.5); a=math.radians(GSR+90); n=(-math.sin(a),math.cos(a))
    def G(x,y): d=(x-o[0])*n[0]+(y-o[1])*n[1]; return x-2*d*n[0],y-2*d*n[1]
    return G
def _bo(P,r=1.7):
    q=P.buffer(-r,join_style=2).buffer(r,quad_segs=2); q=max(q.geoms,key=lambda v:v.area) if hasattr(q,'geoms') else q; return orient(q.simplify(.05))
def _thap_cong(P):
    """thap bac cua lo doi xung: canh chu L uon thanh cung, mep ngoai day ra phia duong vong"""
    a=math.radians(GSR); ux,uy=math.cos(a),math.sin(a); uv=[(x*ux+y*uy,-x*uy+y*ux) for x,y in P.exterior.coords]; u0,u1=min(u for u,_ in uv),max(u for u,_ in uv); v0,v1=min(v for _,v in uv),max(v for _,v in uv); w=17.2; R=34; T_=v1+13
    L=[(u0+2,T_-w/2)]+[(u1-w/2-R+R*math.sin(t),T_-w/2-R+R*math.cos(t)) for t in np.linspace(0,math.pi/2,13)]+[(u1-w/2,v0)]
    return orient(LineString([(u*ux-v*uy,u*uy+v*ux) for u,v in L]).buffer(w/2,cap_style=2,join_style=1,quad_segs=8))
def sarene(doi=False):
    B=[bao('sarene',NSR,k) for k in 'abcd']; Th=[b[0][0] for b,_ in B]; hops=[(P,t) for _,h in B for P,t in h]; j=json.load(open(f'{GOC}/assets/tools/sarene-sa-ban/mat-bang.json')); c=ll(*NSR); fw=lambda x,y:(c[0]+x-480,c[1]-(y-270)); G=_guong() if doi else (lambda x,y:(x,y)); gp=lambda P:orient(Polygon([G(x,y) for x,y in P.exterior.coords]))
    import sala_cu; SD=sala_cu.sd_bao()
    f_goc=khop  # khop chay tren toa do goc, guong ap sau
    if doi: Th=[gp(P) for P in Th]; hops=[(gp(P),t_) for P,t_ in hops]; Th[1]=_thap_cong(Th[1]); SD=[]
    Th=[_bo(P) if not(doi and i_==1) else _bo(P,1.2) for i_,P in enumerate(Th)]
    M,T,S,rng=moi(*Th,*SD,seed=33); vl=M.vl; X=vl('kinhSR','#4f7690',8); X2=vl('kinhSR2','#86a9ba',8); TR=vl('kemSR','#ddd2bd'); NV=vl('xanhDenSR','#26364a'); BE=vl('beVachSR','#cdb994'); LAM=vl('lanCanLam','#5f9db5',8); AM=vl('kinhAm','#e2b46c',8); DO=vl('dongSR','#8a5f3e'); NEP=vl('nepSR','#222d3a'); LC=vl('lanCanSR','#54707e',1); XA=vl('xanhDung','#7f9a3c',6); NAU=vl('nauSR','#4a3a30'); DA_=vl('daSR','#d9d1c2'); w=3.3
    # khung ban ve tien ich tang 4 (anh 06): truc theo hai khoi de E2, E1
    hc,hd=fw(498.59,222.68),fw(529.69,283.04); f=khop((2193,712),((hc[0]+hd[0])/2,(hc[1]+hd[1])/2),.1030,GSR); f0_=f; f=lambda x,y:G(*f0_(x,y)); R=lambda *V:orient(Polygon([f(*p) for p in V]).buffer(0)); RC=lambda x0,y0,x1,y1:R((x0,y0),(x1,y0),(x1,y1),(x0,y1)); lat_=lambda V:[(x,1409-y) for x,y in V][::-1]
    # --- o mat dung
    a=w/2
    def tr_(L,x0,x1,y,z0,z1,m): L.tu((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),m)                      # mat truoc
    def ben(L,x0,x1,y,z0,z1,m): L.tu((x0,0,z0),(x0,y,z0),(x0,y,z1),(x0,0,z1),m); L.tu((x1,y,z0),(x1,0,z0),(x1,0,z1),(x1,y,z1),m)
    def dai_(L,z0=-.42,z1=.5,sau=0): tr_(L,-a,a,-.3,z0,z1,NV); L.tu((-a,-.3,z1),(a,-.3,z1),(a,sau,z1),(-a,sau,z1),NV)      # dai san xanh den lien tuc
    for ten,m_ in(('sK',X),('sk',X2),('sC',X2)):
        L=M.p(ten); L.tu((-a,0,.45),(a,0,.45),(a,0,HS-.4),(-a,0,HS-.4),m_,.95); dai_(L)
        if ten=='sK': tr_(L,-a,-a+1.1,-.28,.5,HS-.4,NV); L.tu((-a+1.1,-.28,.5),(-a+1.1,0,.5),(-a+1.1,0,HS-.4),(-a+1.1,-.28,HS-.4),NV)
        elif ten=='sk': tr_(L,-a-.05,-a+.05,-.07,.5,HS-.4,NEP); tr_(L,a-.94,a-.86,-.07,.5,HS-.4,NEP)
    L=M.p('sL'); dai_(L,sau=1.3); L.tu((-a,1.3,.45),(a,1.3,.45),(a,1.3,HS-.4),(-a,1.3,HS-.4),X2,.7); L.tu((-a,-.2,.5),(-a,1.3,.5),(-a,1.3,HS-.4),(-a,-.2,HS-.4),NV); L.tu((a,1.3,.5),(a,-.2,.5),(a,-.2,HS-.4),(a,1.3,HS-.4),NV); L.tu((-a,-.3,.5),(a,-.3,.5),(a,-.3,1.5),(-a,-.3,1.5),LAM)
    L=M.p('sG'); tr_(L,-a,a,-.1,0,HS,BE); tr_(L,-a*.66,-a*.24,-.2,.06,HS*.6,DA_); tr_(L,a*.3,a*.7,-.2,HS*.45,HS*.96,DA_)
    L=M.p('sS'); L.tu((-a,0,0),(a,0,0),(a,0,HS),(-a,0,HS),NV)
    L=M.p('sP'); L.tu((-a,0,0),(a,0,0),(a,0,5),(-a,0,5),X,.95); dai_(L); tr_(L,-a,a,-.3,4.3,5,NV); tr_(L,-a-.05,-a+.05,-.07,.5,4.3,NEP)
    HT=ZP/3; WD=6.6; a=WD/2; L=M.p('sD'); L.tu((-a,.5,0),(a,.5,0),(a,.5,HT),(-a,.5,HT),AM,.9); L.hop(0,.15,HT-.4,WD,.9,.4,DA_); L.hop(-a,.1,0,.5,1.0,HT,DA_); [L.tu((x-.05,.4,0),(x+.05,.4,0),(x+.05,.4,HT-.4),(x-.05,.4,HT-.4),NAU) for x in(-1.65,0,1.65)]; L.hop(0,.4,HT*.68,WD,.1,.07,NAU); a=w/2
    N_=M.p('sN'); N_.hop(0,0,0,.16,.6,5.2,NV)
    # --- bon thap
    for key,P in zip('abcd',Th):
        (cx,cy),ks=KHE[key]; tam=fw(*j[key]['mb'][0]['khung']['tam']); s_=.1078 if key in'ab' else .110; loc0=khop((cx,cy),tam,s_,GSR); loc=(lambda x_,y_,q_=loc0:G(*q_(x_,y_))); khe=U([orient(Polygon([loc(a_,b_),loc(c_,b_),loc(c_,d_),loc(a_,d_)])).buffer(0) for a_,b_,c_,d_ in ks])
        khe=khe.intersection(P.buffer(1).difference(P.buffer(-2.0))); Pw=P.difference(khe.buffer(.02)); Pw=orient(max(Pw.geoms,key=lambda q:q.area) if hasattr(Pw,'geoms') else Pw); loi=orient(P.buffer(-1.9,join_style=2)) if P.buffer(-1.9,join_style=2).geom_type=='Polygon' else Pw
        def mat(z,n,H,chon):
            for A,b,d,a_ in canh(Pw,.5):
                nk=max(1,round(d/w)); 
                for k in range(nk):
                    t=(k+.5)/nk; x,y=A[0]+(b[0]-A[0])*t,A[1]+(b[1]-A[1])*t; dk=khe.distance(Point(x,y))
                    for q in range(n): 
                        ten=chon(dk,d,k,nk,q)
                        if ten: M.dat(ten,x,y,z+q*H,a_,(d/nk/w,1,1))
        def ch(dk,d,k,nk,q):
            if dk<.35: return 'sG'
            if d<2.1: return 'sC'
            if dk<3.6 and d>5: return 'sL'
            if nk>=6 and k%6 in(3,4) and dk>5 and k<nk-1: return 'sL'
            return 'sK' if k%3==0 or k==nk-1 else 'sk'
        mat(Z5S,20,HS,ch); mat(Z25,1,5,lambda dk,d,k,nk,q:'sG' if dk<.35 else 'sP')
        # san vuon ra lien tuc, bo goc
        ten='sSan'+key; L=M.p(ten); o=P.centroid; Q=orient(P.buffer(.95,quad_segs=3).simplify(.04)); Q=Q.difference(khe.buffer(.05).difference(P.buffer(-1.1))); Q=[orient(affinity.translate(q,-o.x,-o.y)) for q in ds(Q)]; vao=affinity.translate(orient(P.buffer(-1.6,join_style=2)),-o.x,-o.y)
        for q in Q: v=q.difference(vao); L.vach(q,-.42,.1,TR); L.phang(v,.1,TR); L.phang(v,-.42,TR,.6)
        for z_ in(Z5S,ZM_): M.dat(ten,o.x,o.y,z_,0)
        S.phang(P.buffer(.9),Z5S-.42,TR,.6); S.phang(P,ZM_+.12,T['MAI'])
        # vuong mien nan dung, tach o khe xanh, bang ten
        cr=P.buffer(-.1).difference(khe.buffer(.6))
        for l in(lambda q:getattr(q,'geoms',None) or [q])(LineString(P.buffer(-.1).exterior.coords).difference(khe.buffer(.5) if key in'ab' else Polygon())):
            if l.length<2: continue
            for x,y,a_ in dem_deu(l,.85): M.dat('sN',x,y,ZM_+.1,a_)
            for z,h in((5.1,.55),(.1,.5)): bd=orient(l.buffer(.5,cap_style=2,join_style=2)) if l.buffer(.5,cap_style=2,join_style=2).geom_type=='Polygon' else None; (S.khoi(bd,ZM_+z,ZM_+z+h,TR),S.phang(bd,ZM_+z,TR,.6)) if bd is not None else None
        for A,b,d,a_ in canh(P,12):
            if math.cos(a_-rad(GSR))>.9 or math.cos(a_-rad(GSR+(-90 if doi else 90)))>.9 and key in'cd':
                t=.32 if d>25 else .5; S.hop(A[0]+(b[0]-A[0])*t+math.sin(a_)*.25,A[1]+(b[1]-A[1])*t-math.cos(a_)*.25,ZM_+1.1,min(9,d*.4),.5,3.4,NAU,a_)
        vm=P.buffer(-1.6).difference(P.buffer(-4.6)); S.phang(vm,ZM_+.2,T['CO']); rai_cay(M,vm,34,rng,(1.4,3.6),ZM_+.1,ten=('buiCay','cay','cay2'))
        k_=orient(P.buffer(-6.5,join_style=2)); [S.khoi(q,ZM_,ZM_+3.6,DA_,T['MAI']) for q in ds(k_)]
        # tang tien ich 4: loi kinh lui vao, cot
        [S.vach(q,ZP,Z5S-.4,AM,.8) for q in ds(P.buffer(-3.6,join_style=2))]; [S.vach(q,ZP,Z5S-.4,DA_,.7) for q in ds(P.buffer(-7,join_style=2))]
        for x,y,a_ in dem_deu(LineString(P.buffer(-1.0,join_style=2).exterior.coords),7.6): S.ong([(x,y,ZP),(x,y,Z5S-.4)],.55,DA_,8)
    # --- khoi de 3 tang; hai doan noi chi co tu tang 2
    AB=R((1317,200),(1350,160),(1460,158),(1535,150),(1880,112),(1918,135),(1918,408),(1590,408),(1590,1032),(1918,1032),(1918,1322),(1317,1322)); E2=R((2052,112),(2335,108),(2335,655),(2052,655)); E1=R((2052,787),(2335,787),(2335,1262),(2300,1300),(2052,1300))
    if doi: AB=U([AB,Th[1].buffer(7,quad_segs=6)]); AB=orient(em(AB.buffer(2).buffer(-2),2))
    AB=U([AB]+[P.buffer(.9) for P in Th[:2]]); E2=U([E2,Th[2].buffer(.9)]); E1=U([E1,Th[3].buffer(.9)]); DE=[orient(em(q,.8)) for q in(AB,E2,E1)]
    noi=U([P.buffer(.4,join_style=2) for P,t in hops if t[5]==2]); noi=noi.buffer(3,cap_style=3,join_style=2).intersection(DE[0]).intersection(U([P.buffer(1.5,join_style=2) for P,t in hops if t[5]==2]))
    for D in DE:
        tr=[orient(q) for q in ds(D.difference(noi))]
        for q in tr: thap(M,q,0,1,HT,lambda i,k,nk,ff,nn,a:'sD',WD,None)
        thap(M,D,HT,2,HT,lambda i,k,nk,ff,nn,a:'sD',WD,None)
        S.phang(D.buffer(1.5,quad_segs=4),ZP-1.15,DO,.7); S.vach(D.buffer(1.5,quad_segs=4),ZP-1.15,ZP-.1,DO); S.phang(D.buffer(1.5,quad_segs=4),ZP-.1,T['CO']); rg=LineString(orient(D.buffer(.9)).exterior.coords); [M.dat('buiCay',x,y,ZP-.1,a_,rng.uniform(.8,1.3)) for x,y,a_ in dem_deu(rg,1.7)]
        for q in tr: v=orient(q.buffer(1.5,join_style=2)); S.phang(v.difference(q),HT+.05,DO,.8); S.vach(v,HT+.05,HT+.3,DO); S.phang(v.difference(q),HT+.3,DO)
        S.phang(D,ZP+.05,vl('latDeck','#d8d2c6',4)); S.vach(D.buffer(.05),ZP,ZP+1.1,LC)
    [S.phang(q,HT,TR,.5) for q in ds(noi)]
    # --- canh quan tang 4 theo ban ve tien ich
    san_=lambda V,m_,z=.09:[S.phang(q,ZP+z,m_) for q in ds(R(*V).intersection(U(DE)))]; tron_=lambda x,y,r:orient(Point(*f(x,y)).buffer(r*.103,16)); NA=vl('goSanSR','#94513a'); mem=lambda V,n=60:orient(Polygon([f(*p) for p in cong_(V,n)]).buffer(0))
    HO_=[mem([(1428,560),(1480,536),(1522,580),(1548,640),(1558,705),(1550,765),(1522,800),(1520,870),(1492,908),(1455,908),(1430,870),(1428,770),(1395,752),(1395,684),(1425,672)]),mem([(1472,448),(1508,438),(1530,462),(1508,492),(1532,520),(1516,552),(1474,532),(1455,505)]),tron_(1403,977,38),
        mem([(1345,195),(1378,176),(1420,182),(1395,215),(1368,240),(1350,232)]),mem([(1838,190),(1870,186),(1880,230),(1866,290),(1868,345),(1850,360),(1846,300),(1836,240)]),mem([(1340,1195),(1362,1200),(1390,1232),(1440,1240),(1430,1262),(1370,1262),(1342,1240)]),mem([(1846,1185),(1862,1190),(1856,1235),(1820,1262),(1806,1255),(1838,1225)])]
    ho2=[[(2064,122),(2180,118),(2300,122),(2302,170),(2270,192),(2205,212),(2130,196),(2064,200)],[(2225,198),(2280,205),(2292,240),(2255,270),(2215,252)]]; HO_+=[mem(v) for v in ho2]+[mem(lat_(v)) for v in ho2]
    TV=[[(1385,420),(1455,412),(1450,560),(1425,560),(1378,555)],[(1378,610),(1422,600),(1422,680),(1378,680)],[(1378,765),(1424,765),(1428,880),(1500,915),(1488,1025),(1400,1025),(1378,900)],[(1800,188),(1836,188),(1838,272),(1800,272)],[(1800,1168),(1840,1168),(1836,1262),(1800,1262)]]; t2=[(2076,212),(2200,216),(2225,280),(2200,330),(2130,370),(2060,360),(2062,300)]; t3=[(2084,366),(2150,366),(2150,455),(2084,455)]; TV+=[t2,lat_(t2),t3,lat_(t3)]
    H_=U(HO_); CAO=U(Th)
    for V in TV: [S.phang(q,ZP+.1,NA) for q in ds(R(*V).intersection(U(DE)).difference(H_))]
    for q in HO_: [ho(M,v,ZP+.12,TR,T['NUOC']) for v in ds(q.intersection(U(DE).buffer(-.6)))]
    for x,y,r in((1398,348,38),(1398,1112,38),(2255,335,45),(2280,1080,34)): S.phang(tron_(x,y,r),ZP+.11,vl('xamTron','#77756f'))
    cam=U([H_.buffer(1)]+[R(*V) for V in TV]+[P.buffer(-1.5) for P in Th])
    for D in DE:
        g_=D.buffer(-.5).difference(D.buffer(-3.4)).difference(cam); [S.phang(q,ZP+.14,T['CO']) for q in ds(g_)]; rai_cay(M,g_,int(g_.area/9),rng,(2.2,4.6),ZP,ten=('cay','buiCay','cay2','cay'))
    for x,y in((1400,618),(1400,648),(1400,780),(2150,238),(2175,240),(2150,1172),(2175,1170),(1818,210),(1818,240),(1818,1190),(1818,1225)): M.dat('du',*f(x,y),ZP+.1,0,1,int(rng.integers(0,4)))
    if not doi:
        # --- Central Pavilion: ba tang giat cap, mai go quanh gieng troi
        for (a_,b_,c_,d_),z0,z1 in(((1712,560,1912,856),0,4.6),((1733,590,1893,832),4.6,9.0),((1764,625,1866,797),9.0,13.2)):
            q=RC(a_,b_,c_,d_); S.vach(q,z0,z1-.5,AM); v=orient(q.buffer(1.2 if z0<9 else 2.4,join_style=2)); S.phang(v,z1-.5,DO,.7); S.vach(v,z1-.5,z1,DO); S.phang(v,z1,T['DA'] if z0<9 else vl('goMaiSR','#8f623c',7))
            for x,y,aa in dem_deu(LineString(q.buffer(.2,join_style=2).exterior.coords),3.6): S.hop(x,y,z0,.25,.35,z1-z0-.5,NAU,aa)
            if z0<9: g_=v.difference(v.buffer(-1.3)); S.phang(g_,z1+.1,T['CO']); rai_cay(M,g_,34,rng,(1,2.4),z1,ten=('buiCay','cay'))
        S.phang(RC(1782,650,1848,772),13.3,T['DA']); S.khoi(RC(1800,675,1830,748),13.3,14,TR,X)
    # --- mat dat: via he, cay
    NG_=orient(U(DE).convex_hull.buffer(9)); pv=RC(1700,492,1923,925); S.phang(NG_.difference(U(DE).buffer(-1)),.05,vl('latVia','#b9b0a2',4))
    dg=[RC(1940,60,2030,1370),RC(1590,415,1700,500),RC(1610,940,1935,1025),RC(1600,420,1690,1030),RC(2030,668,2360,775)]; S.phang(U(dg).intersection(NG_).difference(U(DE)).difference(pv),.1,vl('latLoi','#8f8a83',4)); S.phang(pv.difference(RC(1712,560,1912,856)),.14,T['CO']); rai_cay(M,pv.difference(RC(1705,552,1920,864)),26,rng,(3,6),.1)
    viahe(M,LineString(NG_.buffer(-2.2).exterior.coords),7.5,rng,U(DE).buffer(2)); viahe(M,LineString(NG_.buffer(-6.4).exterior.coords),9,rng,U(DE).buffer(1.8))
    # --- Sadora (da co cu dan)
    if doi:
        import sala_ben; lo_=orient(Polygon([sala_ben.mer(11880250+x*.5,1207450-y*.5) for x,y in((950,948),(1010,902),(1100,864),(1168,882),(1228,938),(1252,1000),(1290,1128),(1284,1146),(1086,1237),(1070,1228))])).buffer(-3).buffer(3)
        v=lo_.difference(NG_.buffer(.1)); S.phang(v,.04,T['CO']); rai_cay(M,v,40,rng,(3,6.5),.05)
    if not doi: sala_cu.sadora(M,T,S,rng,NSD)
    return M,dict(sr=Th,sd=SD,z=(ZM_,))
