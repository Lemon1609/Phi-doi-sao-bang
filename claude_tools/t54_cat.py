# T54 · cắt 2 tấm VFX GPT → src/t54img/{flash,fire}.webp (gốc src/ship118_cho/V30_t54_{135759,135760}_goc.png)
#  flash = chớp biến hình (nền đen giữ, 'lighter', 256²) · fire = bảng cầu nổ 1×4: cắt theo CỘT ĐEN TRỐNG (không chia cứng width/4), mỗi khung đặt vào ô vuông 256 giữ tỉ lệ tương đối (khung lớn nhất vừa ô), nền đen giữ → 1024×256
import sys,os,numpy as np
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fl,fi=sys.argv[1:3];OUT=ROOT+'/src/t54img';os.makedirs(OUT,exist_ok=True)
lum=lambda a:a[...,:3].max(axis=2)
a=np.array(Image.open(fl).convert('RGB'));m=lum(a)>8;ys,xs=np.where(m);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
s=max(a.shape[:2]);c=np.zeros((s,s,3),np.uint8);c[(s-a.shape[0])//2:(s-a.shape[0])//2+a.shape[0],(s-a.shape[1])//2:(s-a.shape[1])//2+a.shape[1]]=a
Image.fromarray(c).resize((256,256),Image.LANCZOS).save(OUT+'/flash.webp','WEBP',quality=90);print('flash',os.path.getsize(OUT+'/flash.webp'))
a=np.array(Image.open(fi).convert('RGB'));col=(lum(a)>10).any(axis=0);sg=[];st=None
for x,v in enumerate(col):
    if v and st is None:st=x
    if not v and st is not None:sg.append([st,x]);st=None
if st is not None:sg.append([st,len(col)])
while len(sg)>4:
    g=[sg[i+1][0]-sg[i][1] for i in range(len(sg)-1)];i=int(np.argmin(g));sg[i]=[sg[i][0],sg[i+1][1]];del sg[i+1]
assert len(sg)==4,sg
fr=[]
for x0,x1 in sg:
    f=a[:,x0:x1];m=lum(f)>10;ys,xs=np.where(m);fr.append(f[ys.min():ys.max()+1,xs.min():xs.max()+1])
big=max(max(f.shape[:2]) for f in fr);K=250/big;out=Image.new('RGB',(1024,256))
for i,f in enumerate(fr):
    im=Image.fromarray(f).resize((max(1,round(f.shape[1]*K)),max(1,round(f.shape[0]*K))),Image.LANCZOS)
    out.paste(im,(i*256+(256-im.width)//2,(256-im.height)//2));print('khung',i,f.shape[1],f.shape[0],'->',im.size)
out.save(OUT+'/fire.webp','WEBP',quality=88);print('fire',os.path.getsize(OUT+'/fire.webp'))
