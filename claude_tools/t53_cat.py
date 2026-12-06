# T53 · cắt 3 tấm VFX GPT → src/t53img/*.webp (gốc lưu src/ship118_cho/V30_t53_{135744,135745,135746}_goc.png)
#  khiên (nền đen giữ nguyên, vẽ 'lighter') · đạn địch 1×4 (nền đen giữ, cắt theo CỘT ĐEN TRỐNG, 'lighter') · tinh thể 1×3 (tách nền flood-fill #000 từ viền, 'source-over')
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as ndi
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sh,bu,cr=sys.argv[1:4];OUT=ROOT+'/src/t53img';os.makedirs(OUT,exist_ok=True)
def lum(a):return a[...,:3].max(axis=2)
def trim(a,th,pad=2):
    m=lum(a)>th;ys,xs=np.where(m);return a[max(0,ys.min()-pad):ys.max()+1+pad,max(0,xs.min()-pad):xs.max()+1+pad]
def segs(a,th=10,gap=6):
    col=(lum(a)>th).any(axis=0);r=[];s=None
    for x,v in enumerate(col):
        if v and s is None:s=x
        if not v and s is not None:r.append([s,x]);s=None
    if s is not None:r.append([s,len(col)])
    return r
def save(im,name,h=None,w=None,q=88):
    if h:im=im.resize((max(1,round(im.width*h/im.height)),h),Image.LANCZOS)
    if w:im=im.resize((w,max(1,round(im.height*w/im.width))),Image.LANCZOS)
    im.save('%s/%s.webp'%(OUT,name),'WEBP',quality=q);print(name,im.size,os.path.getsize('%s/%s.webp'%(OUT,name)))
# khiên
a=np.array(Image.open(sh).convert('RGB'));a=trim(a,8,4);save(Image.fromarray(a),'shield',w=256,q=90)
# đạn địch: 4 đoạn; >4 thì gộp khe hẹp nhất
a=np.array(Image.open(bu).convert('RGB'));s=segs(a)
while len(s)>4:
    g=[s[i+1][0]-s[i][1] for i in range(len(s)-1)];i=int(np.argmin(g));s[i]=[s[i][0],s[i+1][1]];del s[i+1]
assert len(s)==4,s
for n,(x0,x1) in zip(['r','d','k','w'],s):save(Image.fromarray(trim(a[:,x0:x1],10,3)),'eb_'+n,h=96 if n in 'dk' else None,w=None if n in 'dk' else 88)
# tinh thể: flood-fill nền đen từ viền
a=np.array(Image.open(cr).convert('RGB'));s=segs(a)
assert len(s)==3,s
for n,(x0,x1) in zip(['b','g','y'],s):
    c=a[:,x0:x1].copy();bg=lum(c)<=14;lab,_=ndi.label(bg);edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0};m=np.isin(lab,list(edge))
    al=np.where(m,0,255).astype(np.uint8);al=ndi.binary_erosion(al>0,iterations=1)*255  # khử viền 1 px
    rgba=np.dstack([c,al.astype(np.uint8)]);ys,xs=np.where(al>0);rgba=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
    save(Image.fromarray(rgba,'RGBA'),'gem_'+n,h=64)
