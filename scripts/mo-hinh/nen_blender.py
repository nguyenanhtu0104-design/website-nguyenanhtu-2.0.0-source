"""Nuong mat nen cong vien bang Blender (Cycles). Goi tu bo_song.nuong, chay bang moi truong co bpy:
python nen_blender.py vao.pkl ra.png . Chi dung anh sang troi deu, nen anh la mau vat lieu nhan bong mem quanh cay, mep.
Nang va bong do cua mat troi van tinh truc tiep tren web."""
import bpy,sys,pickle,numpy as np
D=pickle.load(open(sys.argv[1],'rb')); x0,y0,x1,y1=D['khung']; W,H=D['co']; ox,oy=(x0+x1)/2,(y0+y1)/2
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
VL={}
def vat(ten,v):
    if ten in VL: return VL[ten]
    m=bpy.data.materials.new(ten); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); b=N.new('ShaderNodeBsdfDiffuse'); L.new(b.outputs[0],o.inputs[0]); g=N.new('ShaderNodeNewGeometry').outputs['Position']; k=int(v[3]); c=np.array(v[:3])
    def ni(s,ct=4,r=.55):
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=ct; n.inputs['Roughness'].default_value=r; L.new(g,n.inputs['Vector']); return n.outputs[0]
    def dai(f,ds):
        r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
        while len(e)<len(ds): e.new(.5)
        for q,(p,x) in zip(e,ds): q.position=p; q.color=(*[float(min(1,max(0,y))) for y in x],1)
        L.new(f,r.inputs[0]); return r.outputs[0]
    def tron(a,b_,f,kieu='MULTIPLY'):
        n=N.new('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type=kieu; n.inputs[0].default_value=f if isinstance(f,(int,float)) else 0
        if not isinstance(f,(int,float)): L.new(f,n.inputs[0])
        for i,x in((6,a),(7,b_)): 
            if isinstance(x,(tuple,list)): n.inputs[i].default_value=(*x,1)
            else: L.new(x,n.inputs[i])
        return n.outputs[2]
    if ten.startswith('hoa'):   # luong hoa: cum mau tren nen la
        t=N.new('ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value=1.6; L.new(g,t.inputs['Vector']); r=tron(tuple(np.minimum(c*1.25,.95)),(.035,.075,.015),dai(t.outputs['Distance'],[(.5,(0,)*3),(.8,(1,)*3)]),'MIX'); r=tron(r,dai(ni(.35),[(.3,(.6,)*3),(.7,(1.15,)*3)]),1)
    elif k==6:                  # co: loang lon, vet kho, soi nho
        t=dai(ni(.045,5),[(.32,(.030,.068,.014)),(.47,(.052,.112,.020)),(.60,(.082,.142,.030)),(.74,(.130,.135,.050))]); r=tron(t,dai(ni(.8,6,.7),[(.3,(.62,)*3),(.7,(1,)*3)]),1); r=tron(r,dai(ni(6,3,.7),[(.3,(.6,)*3),(.72,(1,)*3)]),.8)
    elif k==4 or ten in('vien','san','beTong'):   # da, gach lat
        t=N.new('ShaderNodeTexBrick'); q=1. if ten!='gachDat' else .5; t.inputs['Scale'].default_value=1/q; t.inputs['Brick Width'].default_value=1.2; t.inputs['Row Height'].default_value=.6; t.inputs['Mortar Size'].default_value=.018; t.inputs['Bias'].default_value=0; L.new(g,t.inputs['Vector']); t.inputs['Color1'].default_value=(*c*.72,1); t.inputs['Color2'].default_value=(*c*.95,1); t.inputs['Mortar'].default_value=(*c*.42,1)
        r=t.outputs[0] if ten!='vien' else tron(tuple(c),(1,1,1),1); r=tron(r,dai(ni(.12,5),[(.3,(.74,)*3),(.7,(1,)*3)]),1); r=tron(r,dai(ni(1.6,5,.7),[(.35,(.82,)*3),(.6,(1,)*3)]),.7)
    elif k==7:                  # san go
        t=N.new('ShaderNodeTexWave'); t.bands_direction='DIAGONAL'; t.inputs['Scale'].default_value=1.3; L.new(g,t.inputs['Vector']); r=tron(tuple(c*.85),dai(t.outputs[0],[(.05,(.45,)*3),(.25,(1,)*3)]),.7); r=tron(r,dai(ni(.5),[(.3,(.7,)*3),(.7,(1.1,)*3)]),1)
    else: r=tron(tuple(c),dai(ni(.25,6,.65),[(.3,(.75,)*3),(.7,(1.05,)*3)]),1)
    L.new(r,b.inputs[0]); VL[ten]=m; return m
for P,T,ten,v,r in D['lop']:
    me=bpy.data.meshes.new(ten); z=r*.004+(.002 if ten=='vien' else 0); me.from_pydata([(a-ox,b-oy,z) for a,b in P],[],T.tolist()); me.update(); o=bpy.data.objects.new(ten,me); o.data.materials.append(vat(ten,v)); sc.collection.objects.link(o)
# Tan cay chi do bong mem, khong hien trong anh
if D['cay']:
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); q=bpy.context.object.data; bpy.data.objects.remove(bpy.context.object)
    for x,y,h in D['cay']:
        o=bpy.data.objects.new('c',q); o.location=(x-ox,y-oy,.62*h); o.scale=(.36*h,.36*h,.3*h); o.visible_camera=False; sc.collection.objects.link(o)
# Bon cay thap (duoi 0,8 m): cum la that, hien trong anh nen. Loai: 0 xanh dam, 1 xanh non, 2 hong, 3 cam, 4 tim, 5 vang, 6 co lau
if D.get('bui'):
    LA=[((.030,.075,.014),(.045,.105,.020)),((.10,.20,.035),(.16,.27,.05)),((.72,.30,.27),(.05,.10,.02)),((.62,.14,.03),(.06,.10,.02)),((.36,.09,.28),(.05,.10,.02)),((.75,.48,.05),(.07,.13,.02)),((.24,.26,.09),(.13,.18,.05))]; g=np.random.default_rng(3); mau=[]
    def mla(c):
        m=bpy.data.materials.new('la'); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); o=N.new('ShaderNodeOutputMaterial'); b=N.new('ShaderNodeBsdfDiffuse'); b.inputs[0].default_value=(*c,1); m.node_tree.links.new(b.outputs[0],o.inputs[0]); return m
    for k,(a,b) in enumerate(LA):
        ma=[mla(a),mla(b),mla(tuple(.62*x for x in a))]
        for v_ in range(3):
            V=[];F=[];I=[]
            for q in range(110):
                d=g.normal(size=3); d[2]=abs(d[2]); d/=np.linalg.norm(d); p=d*np.array([1,1,.8])*g.uniform(.55,1); e=d+g.normal(size=3)*.5; e/=np.linalg.norm(e); t=np.cross(e,g.normal(size=3)); t/=np.linalg.norm(t); l=.55 if k<6 else .9; w=.32 if k<6 else .1; V+=[p-e*l*.3,p+t*w*.5,p+e*l*.7,p-t*w*.5]; F.append((4*q,4*q+1,4*q+2,4*q+3)); u=g.uniform(); I.append(0 if u<.55 else 2 if u<.78 else 1)
            me=bpy.data.meshes.new('b'); me.from_pydata([tuple(map(float,x)) for x in V],[],F); [me.materials.append(x) for x in ma]; me.polygons.foreach_set('material_index',I); me.update(); mau.append(me)
    for i,(x,y,h,k) in enumerate(D['bui']): o=bpy.data.objects.new('u',mau[k*3+i%3]); o.location=(x-ox,y-oy,.05); o.rotation_euler=(0,0,i*2.4); o.scale=(h*.62,h*.62,h*.6); sc.collection.objects.link(o)
    print('bui',len(D['bui']),flush=True)
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(x1-x0,y1-y0); c.clip_end=500; o=bpy.data.objects.new('cam',c); o.location=(0,0,200); sc.collection.objects.link(o); sc.camera=o
R=sc.render; R.engine='CYCLES'; R.resolution_x=W; R.resolution_y=H; R.film_transparent=True; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'; R.filepath=sys.argv[2]
sc.cycles.device='CPU'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.cycles.max_bounces=2; sc.cycles.use_adaptive_sampling=True; sc.view_settings.view_transform='Standard'
bpy.ops.render.render(write_still=True)
