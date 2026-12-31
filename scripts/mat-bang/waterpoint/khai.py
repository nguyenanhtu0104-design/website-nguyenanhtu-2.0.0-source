import json,re,sys,math
sys.path.insert(0,'/home/claude/src/scripts/mo-hinh')
R='/home/claude/src/'; p=R+'assets/tools/waterpoint-sa-ban/index.html'; s=open(p,encoding='utf-8').read(); m=re.search(r'window\.SB_DA = (\{.*?\});</script>',s); d=json.loads(m[1]); V='2.194.0'
sr=json.loads(re.search(r'window\.SB_DA = (\{.*?\});</script>',open(R+'assets/tools/solaria-rise-sa-ban/index.html',encoding='utf-8').read())[1])
mb=json.load(open(R+'assets/tools/waterpoint-sa-ban/mat-bang.json')); ch=json.load(open(R+'assets/tools/waterpoint-sa-ban/chan-thap.json'))['khoi']
K={k['key']:k for k in d['khu'] if not k['key'].startswith('sr')}; tam=lambda k,z:[*ch[k]['tam'],z]
K['aqua1'].update(so=145,sub='145 biệt thự · 12 căn ERA đang mở bán',nha=True,nhan=tam('aqua1',20)); K['aqua2'].update(so=129,sub='129 biệt thự · 26 căn ERA đang mở bán',nha=True,nhan=tam('aqua2',20)); K['pv'].update(nha=True,sub='96 biệt thự · 21 căn có giá đợt 04/12/2026'); K['rn'].update(nha=True,sub='143 sản phẩm · 13 căn có giá đợt 04/12/2026')
nt=dict(vitri='căn {so}',dt1='Thông thủy',dt2='Tim tường',vitriTren='Vị trí trên tầng',gia='Giá bán',chuaGia='Liên hệ',chuaMo='chưa có giá công bố',dsCan='Căn hộ trên tầng này')
S=[]
for k in sr['khu']: n='sr'+k['key']; S.append(dict(k,key=n,ten='Solaria '+k['ten'].replace('Tháp ',''),nhan=[*ch[n]['tam'],k['nhan'][2]+8],tangMacDinh='7',nhanThe=nt,banTinh='/assets/tools/solaria-rise-bang-tinh/'))
d['khu']=[K['aqua1'],K['aqua2'],K['pv'],K['rn'],*S]
d.update(nhaMau=True,tranNho=8.5e5,cumNho=9,cao=sr['cao'],tang=sr['tang'],tangCao=sr['tangCao'],locTang=True,floors=[17,14,10,7,3],maMauToa={t:sr['maMau'] for t in 'ABCD'},congTrinh=f'cong-trinh.json?v={V}',home=dict(tx=330,ty=200,tz=0,dist=2500,yaw=.3,pitch=.86),phuong=0); d['loaiTen'].update(sr['loaiTen'],HV='Harborfront Grand Villa',CV='Canal Villa'); d['mauLoai'].update(HV=[.95,.62,.35],CV=[.78,.6,.78])
d['gocSolaria']=dict(tx=52,ty=540-422,tz=18,dist=430,yaw=.35,pitch=.62)
d['dc']='Khu đô thị Waterpoint · xã Bến Lức, Tây Ninh (Long An cũ)'
s=s[:m.start(1)]+json.dumps(d,ensure_ascii=False)+s[m.end(1):]
s=s.replace('Waterpoint · Sa bàn 3D, giỏ hàng biệt thự The Aqua và Park Village','Waterpoint · Sa bàn 3D toàn khu, giỏ hàng và căn hộ Solaria Rise').replace('<span>The Aqua · Park Village · Bến Lức, Tây Ninh</span>','<span>The Aqua · Park Village · Nagomi · Solaria Rise</span>')
mo='Sa bàn 3D Waterpoint trên ảnh vệ tinh thật: 274 biệt thự The Aqua, Park Village, Rivera Nagomi và bốn tháp Solaria Rise. Chạm vào nhà để xem mẫu nhà, giá và phiếu tính.'
s=re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*',lambda q:q[1]+mo,s); s=re.sub(r'aria-label="Sa bàn 3D Waterpoint"','aria-label="Sa bàn 3D Waterpoint"',s)
open(p,'w',encoding='utf-8').write(s)
# cum mo hinh
import gzip,struct
def dau(t): b=gzip.open(R+'assets/tools/shared/mo-hinh/'+t+'.bin').read(); n=struct.unpack('<I',b[4:8])[0]; return json.loads(b[8:8+n])
def cum(id,ten,r,**k): h=dau(id); x,y=h['tam']; return dict(id=id,ten=ten,tep=id+'.bin',tam=[round(x,2),round(540-y,2)],R=r,xa=9000,**k)
q=R+'data/mo-hinh-vung.json'; M=json.load(open(q,encoding='utf-8'))
M['waterpoint-sa-ban']=dict(cum=[cum('wp-aqua1','The Aqua 1',250,zone=['aqua1'],lo=1),cum('wp-aqua2','The Aqua 2',315,zone=['aqua2'],lo=1),cum('wp-pv','Park Village',235,zone=['pv'],lo=1),cum('wp-rn','Rivera Nagomi',240,zone=['rn'],lo=1),cum('wp-sr','Solaria Rise',210,zone=['sra','srb','src','srd'],lo=1),cum('wp-aquaria','Aquaria',420,ct=['aquaria']),cum('wp-rivera','Rivera',360,ct=['rivera']),cum('wp-pearl','The Pearl',430,ct=['the-pearl']),cum('wp-ehome','EHome Southgate',190,ct=['ehome'])])
T=open(q,encoding='utf-8').read(); K='"waterpoint-sa-ban": '; J=lambda o:json.dumps(o,ensure_ascii=False)      # chi thay khoa cua minh, giu nguyen dinh dang phan con lai
KH=K+'{\n    "cum": [\n'+',\n'.join('      '+J(c) for c in M['waterpoint-sa-ban']['cum'])+'\n    ]\n  }'
if K in T: i=T.index(K); n=json.JSONDecoder().raw_decode(T[i+len(K):])[1]; T=T[:i]+KH+T[i+len(K)+n:]
else: T=T.rstrip()[:-1].rstrip()+',\n  '+KH+'\n}\n'
open(q,'w',encoding='utf-8').write(T)
G=(.86,.84,.78)
def ct(id,ten,phu,mo,x,y,cao,goc,anh=None): return dict(id=id,ten=ten,phu=phu,moTa=mo,tam=[x,540-y],cao=cao,goc=goc,khoi=[[x,540-y,14,14,0,0,cao*.6,list(G),1]])
mh=' Mô hình minh hoạ: vị trí theo ảnh vệ tinh, mặt đứng dựng đơn giản, chưa chọn được từng căn.'
CT=[ct('aquaria','Aquaria','41,8 ha · khoảng 1.207 sản phẩm, đã bàn giao phần lớn','Phân khu thấp tầng phía bắc The Aqua, có trục nhà phố thương mại dẫn ra bến tàu.'+mh,190,40,14,[900,.72,.3]),
 ct('rivera','Rivera','18,78 ha · 493 sản phẩm, đã bàn giao','Phân khu thấp tầng dọc bờ sông phía bắc, nối liền Rivera Nagomi.'+mh,190,890,13,[860,.72,.3]),
 ct('the-pearl','The Pearl','Khoảng 27 ha · 320 sản phẩm, đang triển khai','Compound biệt thự giữa sông Vàm Cỏ Đông và kênh đào. Mô hình minh hoạ: bố trí theo đường nội khu đã làm trên ảnh vệ tinh, số nhà và mặt đứng chưa theo bản vẽ.',-330,380,14,[950,.72,.3]),
 ct('ehome','EHome Southgate','7 block căn hộ, đã bàn giao','Cụm căn hộ ở cửa ngõ khu đô thị. Mô hình minh hoạ: vị trí block theo ảnh vệ tinh, số tầng là ước tính.',1500,430,36,[620,.62,.3]),
 ct('clb-aqua','Clubhouse The Aqua','Hồ bơi, sân thể thao trong compound','Mỗi compound The Aqua 1 và The Aqua 2 có clubhouse, hồ bơi và sân thể thao riêng.',88,-300,8,[260,.6,.3]),
 ct('ben-tau','Bến tàu The Aqua','Cuối trục phố thương mại, bờ sông Vàm Cỏ Đông','Cầu tàu ở bờ sông phía nam, cạnh công viên ven sông.',330,-432,6,[260,.55,.2]),
 ct('truong-lien-cap','Trường học cạnh Nagomi','Có sân vận động và đường chạy','Trường nằm ngay ngoài cổng đông của Rivera Nagomi. Khối dựng theo ảnh vệ tinh.',800,1130,18,[420,.62,.3])]
VUNGC=dict(aquaria=[(262,-25,780,205,4)],rivera=[(200,845,530,270,43)],**{'the-pearl':[(-560,330,380,170,12),(-240,480,400,200,42)]},ehome=[(1500,430,330,170,27)])      # tam mong de nhan luot cham khi mo hinh dang hien
for c in CT:
    if c['id'] in VUNGC: c['khoi']=[[x,540-y,w,h,g,0,.3,list(G),1] for x,y,w,h,g in VUNGC[c['id']]]
json.dump(dict(nguon='Vị trí theo ảnh vệ tinh. Khối và mặt đứng minh hoạ.',congTrinh=CT),open(R+'assets/tools/waterpoint-sa-ban/cong-trinh.json','w'),ensure_ascii=False,separators=(',',':'))
