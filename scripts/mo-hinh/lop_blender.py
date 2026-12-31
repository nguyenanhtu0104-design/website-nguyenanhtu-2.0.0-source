"""Bo vat lieu, bo la cua Altus City nuong bang Blender (Cycles): moi lop 512 x 512, xep doc thanh mot tep webp, mo-hinh.js nap thanh texture array.
Cach dung: python3 lop_blender.py ra.webp [chi so lop,...]   Thu tu lop khai o LOP. Kieu vat lieu trong bo.VL: 11 lap theo met, 12 o kinh theo uv, 13 la cay, 14 nuoc co gach.
Do trong suot: lop 2 la lo thong cua gach bong gio, lop la la hinh la, lop cua la phan kinh (soi troi, sang den ban dem)."""
import bpy,sys,os,math,tempfile,numpy as np
from PIL import Image
N=512; TMP=tempfile.mkdtemp(); R0=np.random.default_rng
LOP=['daBe','daXam','bongGio','lam','deck','gachVia','cuaLon','cuaHang','laDam','laSang','hoaHong','hoaCam','hoaTim','hoaVang','tauDua','hangRao','gachHo','cuaNho']
def moi(troi=1.,nang=0,mau=(1,1,1)):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*mau,1); b.inputs[1].default_value=troi
    if nang: l=bpy.data.lights.new('n','SUN'); l.energy=nang; l.angle=.35; o=bpy.data.objects.new('n',l); o.rotation_euler=(-.55,.45,0); s.collection.objects.link(o)
    return s
def vl(m,phat=0,trans=0):
    q=bpy.data.materials.new('m'); q.use_nodes=True; T=q.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); b=T.nodes.new('ShaderNodeEmission' if phat else 'ShaderNodeBsdfDiffuse'); b.inputs[0].default_value=(*m,1)
    if phat: b.inputs[1].default_value=phat
    if trans:
        t=T.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(*m,1); x=T.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=trans; T.links.new(b.outputs[0],x.inputs[1]); T.links.new(t.outputs[0],x.inputs[2]); b=x
    T.links.new(b.outputs[0],o.inputs[0]); return q
def luoi(P,F,m):
    e=bpy.data.meshes.new('e'); e.from_pydata([tuple(map(float,p)) for p in P],[],[tuple(map(int,f)) for f in F]); e.update(); o=bpy.data.objects.new('e',e); e.materials.append(m); bpy.context.scene.collection.objects.link(o); return o
def hop(x,y,z,w,h,t,m):
    P=[(x+a*w/2,y+b*h/2,z+c*t) for c in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; return luoi(P,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],m)
def chup(co,mau=64,n=N,ti=1.):      # nhin thang tu tren xuong o vuong canh co tam goc toa do
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=co; c.clip_end=200; o=bpy.data.objects.new('c',c); o.location=(0,0,50); s.collection.objects.link(o); s.camera=o
    r=s.render; r.engine='CYCLES'; r.resolution_x=n; r.resolution_y=n; r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.filepath=TMP+'/r.png'; s.cycles.device='CPU'; s.cycles.samples=mau; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.view_settings.view_transform='Standard'; bpy.ops.render.render(write_still=True)
    return np.array(Image.open(TMP+'/r.png').convert('RGBA')).astype(float)/255
def hat(seed,mu,n=N):      # nhieu lap lien mach
    f=np.fft.fft2(R0(seed).normal(size=(n,n))); k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n)); k[0,0]=1; f*=k**-mu; f[0,0]=0; q=np.fft.ifft2(f).real; return q/q.std()
sr=lambda c:np.clip(c,0,1)**(1/2.2); hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]); lin=lambda h:tuple(hx(h)**2.2)
def da(mau,seed,mach,W=3.):      # da granite tam lon, mach mong, hat lam tam
    c=np.ones((N,N,3))*hx(mau); y,x=np.mgrid[0:N,0:N]/N*W; g=1+.030*hat(seed,.9)+.035*hat(seed+1,.15)+np.where(hat(seed+3,.25)>2.1,-.16,0)+np.where(hat(seed+4,.25)>2.2,.10,0); T=np.zeros((N,N)); hang=[0,1.05,1.95]; cot=[.6,2.1,1.2]
    r=R0(seed); 
    for i,h in enumerate(hang):
        h1=(hang+[W])[i+1]; tr=(y>=h)&(y<h1); T[tr&(np.abs(y-h)<.013)]=1; c0=cot[i]; T[tr&((np.abs(x-c0)<.011))]=1; g[tr&(x<c0)]*=1+r.uniform(-.025,.025); g[tr&(x>=c0)]*=1+r.uniform(-.025,.025)
    return np.dstack([np.clip(c*g[...,None]*(1-mach*T[...,None]),0,1),np.ones((N,N))])
def bonggio():      # 4 x 4 o gach tam giac, canh 1,2 m, lo thong
    moi(.75,2.0); m=vl(lin('#a5805c')); b=.3
    for i in range(-3,3):
        for j in range(-3,3):
            x,y=(i+.5)*b,(j+.5)*b; hop(x-b/2,y,0,.045,b+.045,.16,m); hop(x,y-b/2,0,b+.045,.045,.163,m); o=hop(0,0,0,b*1.36,.04,.157,m); o.location=(x,y,0); o.rotation_euler=(0,0,math.pi/4*(1 if (i+j)%2 else -1))
    # tam nen thua: chi giu lo o nua tren moi o
            s=1 if (i+j)%2 else -1; q=b/2; P=[(x-q,y-q*s,.02),(x+q,y-q*s,.02),(x+q,y+q*s if s>0 else y+q,.02)] if s>0 else [(x-q,y+q,.02),(x+q,y+q,.02),(x+q,y-q,.02)]; luoi(P,[(0,1,2)],m)
    return chup(1.2)
def lam():      # lam dong dung, canh 1,2 m
    moi(.8,2.2); m=vl(lin('#8d7053')); n=vl(lin('#3a2f27')); hop(0,0,-.2,4,4,.02,n)
    for k in range(-14,15): hop((k+.5)*.12,0,-.15,.062,4,.15,m)
    return chup(1.2)
def gach(ds,W,nen,seed,bac=.0):
    moi(1,1.0); hop(0,0,-.05,W*3,W*3,.03,vl(lin(nen))); r=R0(seed); mm={}
    for x,y,w,h,mau in ds:
        k=mau if isinstance(mau,str) else mau[r.integers(len(mau))]; d=float(r.uniform(.9,1.08)); m=vl(tuple(min(1,q*d) for q in lin(k)))
        for i in(-1,0,1):
            for j in(-1,0,1): hop(x-W/2+i*W,y-W/2+j*W,-.02,w-.022,h-.022,.02+float(0),m)
    A=chup(W); A[...,:3]*=(1+.05*hat(seed,.6))[...,None]; A[...,3]=1; return A
def deck():      # san mai sam: tam 60, xen tam go lat
    ds=[]; 
    for i in range(4):
        for j in range(4):
            x,y=(i+.5)*.6,(j+.5)*.6
            if (i*3+j)%4==1: ds+=[(x,y-.24+.12*k,.6,.12,['#5b4a3e','#66543f','#54463c']) for k in range(5)]
            else: ds.append((x,y,.6,.6,['#5f564f','#675d55','#584f49']))
    return gach(ds,2.4,'#2f2a26',3)
def gachvia():
    ds=[]
    for j in range(16):
        for i in range(6): ds.append((((i+.5*(j%2))*.4+.2)%2.4,(j+.5)*.15,.4,.15,['#a89b8b','#9a8c7d','#b3a797','#93877b']))
    return gach(ds,2.4,'#6d645a',5)
def gachho():
    ds=[((i+.5)*.15,(j+.5)*.15,.15,.15,['#4fb0d0','#5bbcd8','#44a3c8','#6ac6de','#3f98c0']) for i in range(12) for j in range(12)]; return gach(ds,1.8,'#bfe6ef',8)
def cua(kieu):      # phong co rem, sau khung nhom. kieu: 0 cua lua ba canh 2,6 x 2,4 m; 1 cua hang; 2 cua so hep
    W,H=[(2.6,2.4),(5.1,3.7),(.8,2.2)][kieu]; moi(.35,0,(.8,.9,1)); K=vl(lin('#2b2c2e')); tw=vl(lin('#d9cdbb')); dy=2.6 if kieu!=1 else 3.6
    hop(0,0,-dy,W*1.8,H*1.05,.05,tw); hop(0,-H/2-.03,-dy,W*1.8,.06,dy,vl(lin('#a58a6c'))); hop(0,H/2+.03,-dy,W*1.8,.06,dy,vl(lin('#efe9de')));
    for x in(-1,1): hop(x*W*.9,0,-dy,.05,H,dy,tw)
    den=vl((1,.78,.5),14); r=R0(4+kieu)
    if kieu==1:
        go=vl(lin('#8a6343'))
        for x in(-1.75,0,1.75):
            hop(x,-.4,-dy+.06,1.45,2.6,.35,go)
            for t in range(4):
                for k in range(7): hop(x-.6+k*.2,-1.45+t*.62+.14,-dy+.45,float(r.uniform(.1,.17)),float(r.uniform(.18,.36)),.15,vl(lin(['#c94f3d','#e2b04a','#4d7f6a','#ece4d4','#44617f','#c98a5c'][r.integers(6)])))
        for x in(-1.6,0,1.6): hop(x,1.05,-1.5,.34,.24,.34,den); hop(x,1.6,-1.35,.02,.9,.02,K)
        hop(.9,-1.35,-1.6,1.7,.9,.7,vl(lin('#c7a27c'))); hop(-1.4,-1.5,-1.3,.5,.7,.5,vl(lin('#466b4c')))
    else:
        for x in((-.7,.7) if kieu==0 else (.1,)): hop(x,H/2-.28,-1.6,.3,.16,.3,den)
        if kieu==0: hop(.3,-H/2+.35,-2.2,1.7,.55,.8,vl(lin('#e6e0d6'))); hop(.3,-H/2+.85,-2.5,1.8,.6,.12,vl(lin('#6d5544'))); hop(-1.0,-.2,-2.5,.6,.85,.04,vl(lin('#7f9aa3')))
        re=vl(lin('#eee8dc'),0,.4); 
        for x0,x1 in(((-W/2,-W/2+.62),(W/2-.5,W/2)) if kieu==0 else ((-W/2,-W/2+.3),)):
            n=60; X=np.linspace(x0,x1,n); P=[(x,y,-.35+.05*math.sin(x*42)) for x in X for y in(-H/2,H/2)]; luoi(P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],re)
    kh=[]; t=.055 if kieu!=1 else .07; np_=[3,3,1][kieu]
    for k in range(np_+1): kh.append((-W/2+W*k/np_,0,t*(1 if 0<k<np_ else 2),H))
    kh+=[(0,-H/2,W,2*t),(0,H/2,W,2*t)]
    if kieu==1: kh.append((0,H/2-.8,W,t))
    if kieu==2: kh.append((0,-H/2+.55,W,t))
    for x,y,w,h in kh: hop(x,y,-.06,w,h,.1,K)
    # may anh vuong nen keo gian canh ngan
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH': o.scale=(1/W,1/H,1)
    A=chup(1.,96); v,u=np.mgrid[0:N,0:N]/N; X=(u-.5)*W; Y=(.5-v)*H; kinh=np.ones((N,N),bool)
    for x,y,w,h in kh: kinh&=~((np.abs(X-x)<w/2)&(np.abs(Y-y)<h/2))
    A[...,3]=np.where(kinh,.55,1); return A
def cum(mau,la,n,hoa=None,seed=1,dai=.11,rong=.06,r=.365):      # cum la that: hang tram la cong, mep xoe, toi dan ve giua
    moi(.55,3.0); g=R0(seed); ds={}; 
    def them(p,d,l,w,mat):
        d=d/np.linalg.norm(d); t=np.cross(d,g.normal(size=3)); t/=np.linalg.norm(t); b=np.cross(d,t); P=ds.setdefault(mat,[]); P.append([p,p+d*l*.45+t*w/2+b*w*.12,p+d*l,p+d*l*.45-t*w/2+b*w*.12])
    for k in range(n):
        a=g.uniform(0,2*math.pi); q=r*math.sqrt(g.uniform(0,1))*(1+.16*math.sin(a*3+seed)+.09*math.sin(a*7+seed*2)); z=g.uniform(-.28,.28)*math.sqrt(max(.05,1-(q/r/1.2)**2)); p=np.array([q*math.cos(a),q*math.sin(a),z]); d=np.array([math.cos(a),math.sin(a),0])*g.uniform(.1,1)+g.normal(size=3)*.55+np.array([0,0,.25]); them(p,d,dai*g.uniform(.7,1.25),rong*g.uniform(.8,1.2),int(g.integers(len(la))) if hoa is None or g.uniform()>hoa[1] else 100+int(g.integers(len(hoa[0]))))
    for mat,P in ds.items():
        c=la[mat] if mat<100 else hoa[0][mat-100]; V=[v for q in P for v in q]; luoi(V,[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(P))],vl(lin(c),0,.35))
    return day_mep(chup(1.,64))
def day_mep(A):      # keo mau ra ngoai mep de mip khong bi vien den
    from scipy import ndimage as nd
    t=A[...,3]>.6; i=nd.distance_transform_edt(~t,return_distances=False,return_indices=True); A[...,:3]=A[...,:3][i[0],i[1]]; return A
def taudua():      # mot tau la: goc ben trai, ngon ben phai
    moi(.6,2.6); g=R0(2); m=[vl(lin(c),0,.3) for c in('#6f9440','#7fa34a','#5f8537')]; hop(-.02,0,0,.94,.016,.016,vl(lin('#8a9a4d')))
    for k in range(78):
        t=k/77; x=-.47+.93*t; l=.42*math.sin(math.pi*(.12+.84*t))**.8*float(g.uniform(.9,1.08))
        for s in(-1,1): d=np.array([.62,s*1.,float(g.uniform(-.25,.2))]); d/=np.linalg.norm(d); p=np.array([x,0,0]); w=.011; n=np.array([-d[1],d[0],0]); luoi([p,p+d*l*.4+n*w,p+d*l,p+d*l*.4-n*w],[(0,1,2,3)],m[k%3])
    return day_mep(chup(1.,48))
def hangrao():      # tuong la kin, lap 1,6 m
    moi(.55,2.6); g=R0(6); hop(0,0,-.4,5,5,.05,vl(lin('#1d2c12'))); la=['#5c8236','#6b9340','#4d7230','#7ba24a']; ds=[[] for _ in la]
    for k in range(2600):
        x,y=g.uniform(-.8,.8,2); z=g.uniform(-.25,.05); d=g.normal(size=3)*.7+np.array([0,0,.5]); d/=np.linalg.norm(d); t=np.cross(d,g.normal(size=3)); t/=np.linalg.norm(t); l=.11; w=.07; i=int(g.integers(4))
        for a in(-1.6,0,1.6):
            for b in(-1.6,0,1.6):
                if abs(x+a)<1 and abs(y+b)<1: p=np.array([x+a,y+b,z]); ds[i].append([p,p+d*l*.45+t*w/2,p+d*l,p+d*l*.45-t*w/2])
    for c,P in zip(la,ds): luoi([v for q in P for v in q],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(P))],vl(lin(c),0,.3))
    A=chup(1.6); A[...,3]=1; return A
XANH=['#5d8a35','#6c9a3e','#4c7630','#7dab48']
# ---- bo lop cua san bay Long Thanh (LOP_SB)
LOP_SB=['maiNhom','vachKinh','beTongSan','nhuaDuong','coRong','tonLanh','kinhMai','laDam','laSang','hoaHong','hoaVang','tauDua','hangRao','gachHo','pinMT','cuaLon']      # met moi o: 6,4,30,24,40,8,4,1,1,1,1,1,1.6,1.8,4,1
def phang(mau,seed,a=.03,b=.03,mu=.6): g=1+a*hat(seed,mu+.5)+b*hat(seed+1,.2); return np.clip(np.ones((N,N,3))*hx(mau)*g[...,None],0,1)
def dem_(A): return np.dstack([A,np.ones((N,N))])
def mainhom():      # tam nhom trang 3 x 1,5 m, khe mong, vai o thoi lay sang
    moi(1,1.2); m=[vl(lin(c)) for c in('#f1f3f4','#eceff1','#f5f6f6')]; k=vl(lin('#7e868b')); hop(0,0,-.2,20,20,.02,k); g=R0(1)
    for i in range(-3,3):
        for j in range(-5,5): hop(1.5+i*3,.75+j*1.5,-.05,2.965,1.465,.05,m[(i*2+j)%3])
    t=vl(lin('#5f717a'))
    for x,y in((-1.5,-.75),(1.5,2.25)): luoi([(x-.75,y,.012),(x,y-.2,.012),(x+.75,y,.012),(x,y+.2,.012)],[(0,1,2,3)],t)
    return chup(6)
def vachkinh():      # vach kinh cao, do nhom, san tang, anh den am ben trong. Do trong 0.55 la kinh
    moi(.5,0,(.85,.93,1)); W=4; K=vl(lin('#c9d0d3')); hop(0,0,-3,12,12,.05,vl(lin('#c9b79c'))); den=vl((1,.82,.58),7)
    for i in(-1,0,1):
        hop(i*W,-W/2,-3,W,.5,2.9,vl(lin('#e4e2dc')))
        for x in(-1.2,0,1.2): hop(i*W+x,1.35,-2.2,.8,.12,.2,den)
        hop(i*W-.9,-1.1,-2.4,.5,1.1,.4,vl(lin('#6f8896'))); hop(i*W+.8,-1.15,-2.6,.9,.9,.4,vl(lin('#a98f6d')))
    kh=[(x,0,.09,W) for x in(-2,-1,0,1,2)]+[(0,-1.95,W,.42),(0,.75,W,.07)]
    for x,y,w,h in kh:
        for i in(-1,0,1): hop(x+i*W,y,-.08,w,h*(1.2 if h>3 else 1),.12,K)
    A=chup(W,64); v,u=np.mgrid[0:N,0:N]/N; X=(u-.5)*W; Y=(.5-v)*W; kinh=np.ones((N,N),bool)
    for x,y,w,h in kh: kinh&=~((np.abs(X-x)<w/2)&(np.abs(Y-y)<h/2))
    A[...,3]=np.where(kinh,.55,1); return A
def betongsan():      # san do, duong lan be tong xi mang: tam 7,5 m, vet banh, vet dau
    A=phang('#a9aaa6',3,.035,.02,.9); y,x=np.mgrid[0:N,0:N]/N*30; r=R0(5)
    for i in range(4):
        for j in range(4): A[(y>=i*7.5)&(y<i*7.5+7.5)&(x>=j*7.5)&(x<j*7.5+7.5)]*=r.uniform(.955,1.03)
    T=(np.abs((y+3.75)%7.5-3.75)<.07)|(np.abs((x+3.75)%7.5-3.75)<.07); A[T]*=.80; A*=np.clip(1-.05*np.maximum(hat(9,1.6)-.8,0),.8,1)[...,None]; return dem_(np.clip(A,0,1))
def corong():
    g=hat(2,1.3); h=hat(7,.5); f=np.clip(.5+.16*g+.13*h,0,1)[...,None]; A=hx('#4c7033')*(1-f)+hx('#86a04f')*f; k=np.clip(hat(12,1.8)-1.1,0,1)[...,None]*.5; return dem_(np.clip(A*(1-k)+hx('#a39a5f')*k,0,1))
def tonlanh():
    y,x=np.mgrid[0:N,0:N]/N*8; A=phang('#d9dee1',4,.02,.015); s_=(x%.5)/.5; A*=(.90+.16*np.clip(np.sin(s_*math.pi),0,1))[...,None]; A[(y%4)<.05]*=.8; q=(np.abs((x%4)-2)<.24)&((y%4)>.6)&((y%4)<3.4); A[q]=hx('#b9d2dc')*.95; return dem_(np.clip(A,0,1))
def kinhmai():
    moi(.8,1.6,(.8,.9,1)); hop(0,0,-1.5,12,12,.05,vl(lin('#7aa0b3'))); K=vl(lin('#eef1f2'))
    for k in range(-5,6):
        for a in(1,-1): o=hop(0,0,0,12,.09,.14,K); o.location=(0,k*2*math.cos(math.radians(26.565))*1.118,a*.003); o.rotation_euler=(0,0,a*math.radians(26.565))
    A=chup(4); return dem_(A[...,:3])
def pinmt():
    y,x=np.mgrid[0:N,0:N]/N*4; A=phang('#1c2d4d',6,.03,.01); A[(x%1<.03)|(y%2<.05)]=hx('#c3ccd4'); A[((x%.2)<.012)|((y%.2)<.012)]*=1.25; return dem_(np.clip(A,0,1))
LAM_=dict(maiNhom=mainhom,vachKinh=vachkinh,beTongSan=betongsan,nhuaDuong=lambda:dem_(phang('#4b4e52',8,.05,.05,.7)),coRong=corong,tonLanh=tonlanh,kinhMai=kinhmai,pinMT=pinmt,daBe=lambda:da('#cfc4b5',1,.42),daXam=lambda:da('#4f5154',7,.45),bongGio=bonggio,lam=lam,deck=deck,gachVia=gachvia,cuaLon=lambda:cua(0),cuaHang=lambda:cua(1),cuaNho=lambda:cua(2),gachHo=gachho,tauDua=taudua,hangRao=hangrao,
 laDam=lambda:cum(0,['#4f7a30','#5c8a38','#43692b','#6a9640'],620,seed=1),laSang=lambda:cum(0,['#86ad48','#96bc55','#739c3d','#a3c463'],560,seed=4,dai=.1),
 hoaHong=lambda:cum(0,XANH,680,(['#e9b3a6','#f0c4b6','#dd9a90','#f4d3c6'],.86),7,.085,.075),hoaCam=lambda:cum(0,XANH,640,(['#cf5a2c','#dd6e35','#b94a26','#e58343'],.88),9,.1,.06),
 hoaTim=lambda:cum(0,XANH,640,(['#a8538f','#bd6ba5','#93447d','#cc86b8'],.8),11,.085,.07),hoaVang=lambda:cum(0,XANH,680,(['#e3b32c','#efc443','#d29d22','#f4d364'],.74),13,.085,.075))
if __name__=='__main__':
    ra=sys.argv[1]; LOP=LOP_SB if 'sb' in sys.argv else LOP; sys.argv=[a for a in sys.argv if a!='sb']; chi=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(LOP)); G=Image.new('RGBA',(N,N*len(LOP)))
    if os.path.exists(ra) and len(sys.argv)>2: G.paste(Image.open(ra).convert('RGBA'),(0,0))
    for k in chi: A=LAM_[LOP[k]](); G.paste(Image.fromarray((np.clip(A,0,1)*255).round().astype(np.uint8),'RGBA'),(0,k*N)); print('lop',k,LOP[k],flush=True)
    G.save(ra,quality=86,alpha_quality=90,method=6,exact=True); print(os.path.getsize(ra)//1024,'KB')
