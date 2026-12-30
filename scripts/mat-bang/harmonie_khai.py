"""Khai du an The Harmonie vao du-an-nen.json: khoi don gian (kienTruc) rut tu duong bao thap va khoi de. python3 harmonie_khai.py <thu muc anh>"""
import sys,os,json,numpy as np,harmonie as H
from shapely.geometry import Polygon
from PIL import Image,ImageDraw
S=sys.argv[1]; O=[]; N={'A1':33,'A2':34,'A3':32,'A4':32,'A5':32}
def rects(p,z0,z1,n,mn):
    x0,y0,x1,y1=p.bounds; W,Hh=int(x1-x0)+2,int(y1-y0)+2; im=Image.new('L',(W,Hh),0); d=ImageDraw.Draw(im); d.polygon([(x-x0,y-y0) for x,y in p.exterior.coords],fill=1)
    for r in p.interiors: d.polygon([(x-x0,y-y0) for x,y in r.coords],fill=0)
    m=np.asarray(im).copy()
    for _ in range(n):
        h=np.zeros(W,int); b=(0,)
        for y in range(Hh):
            h=(h+1)*m[y]; st=[]
            for x in range(W+1):
                c=h[x] if x<W else 0; s=x
                while st and st[-1][1]>=c:
                    s,hh=st.pop(); A=hh*(x-s)
                    if A>b[0]: b=(A,s,y-hh+1,x,y+1)
                st.append((s,c))
        if b[0]<mn: break
        _,a,c,e,f=map(int,b); m[c:f,a:e]=0; q=H.the(x0+(a+e)/2,y0+(c+f)/2); O.append([round(float(q[0]),2),round(float(q[1]),2),e-a,f-c,H.GOC,z0,z1])
for t in H.VT: rects(H.vien_thap(S,t),12.6,round(float(H.CAO[N[t]])+3.9,1),4,60)
de=H.vien_t(S,'t4',lambda a:((a.min(-1)<196)|((a.max(-1)-a.min(-1))>40)),mo=1.6,dong=2.2)[0]
sg=Polygon([H.ve5('t4',p) for p in [(289,184),(545,184),(545,245),(790,247),(757,432),(662,432),(662,580),(722,580),(722,915),(320,915),(289,880)]])
de=de.difference(sg); de=max(de.geoms,key=lambda g:g.area) if hasattr(de,'geoms') else de; rects(de,0,12.6,6,200)
p=os.path.join(H.HERE,'../../assets/tools/nam-mekong/du-an-nen.json'); s=open(p).read(); J=json.loads(s); x,y=-3319.95,2969.0
e={"id":"the-harmonie","canBoc":"tang/the-harmonie.json?v=2.183.0","ten":"The Harmonie","bai":"the-harmonie","cdt":"Phú Mỹ Hưng","loai":"thap","thap":5,"tang":[33,34,32,32,32],"tt":"Đang xây dựng, dự kiến bàn giao 10/2028","quyMo":"5 tháp cao 32–34 tầng, 1.490 căn hộ, 23 shop, đất 19.990 m²","tam":[x,y],"xoay":32.9,"ll":[11.0623736-(y-270)/110620,106.6883557+(x-480)/109260],"kienTruc":O,"goc":[360,.5,.6],"ghiKhoi":"Đường bao từng tháp, khối đế, sân vườn dựng theo mặt bằng tầng của chủ đầu tư, đặt khớp móng 5 tháp trên ảnh vệ tinh; mặt đứng theo phối cảnh. Cao độ từng tầng theo bản vẽ mặt đứng. Mô hình tham khảo.","nguon":"https://phumyhung.vn/"}
d=lambda x:json.dumps(x,ensure_ascii=False); L=[x for x in J['duAn'] if x['id']!=e['id']]+[e]; o='{\n  "nguon": '+d(J['nguon'])+',\n  "duAn": [\n    '+',\n    '.join(d(x) for x in L)+'\n  ]\n}\n'; json.loads(o); open(p,'w').write(o); print(len(O),'khoi')
