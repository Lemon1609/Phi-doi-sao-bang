# T51 · bệ nút Sảnh mới từ be_nut (v30b): bỏ 2 ổ tròn góc, hàng trên 3 tấm xanh (KHO ĐỒ · PHI CÔNG · CỬA HÀNG) + giữ nửa dưới VÔ TẬN / CHIẾN DỊCH.
#  python3 claude_tools/t51_cat.py  → src/t51img/be_nut51.webp (+ in phân số ô nút)
import os
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
im=Image.open(R+'/src/v30bimg/be_nut.webp').convert('RGBA')
plate=im.crop((184,31,385,116))            # tấm xanh trái + khung kim loại
from PIL import ImageDraw
mk=Image.new('L',plate.size,0);w,h=plate.size;c=20
ImageDraw.Draw(mk).polygon([(c,1),(w-c,1),(w-2,c),(w-2,h-c),(w-c,h-2),(c,h-2),(2,h-c),(2,c)],fill=255)
plate.putalpha(Image.composite(plate.getchannel('A'),Image.new('L',plate.size,0),mk))
low=im.crop((0,116,780,286))               # nửa dưới (2 nút lớn)
TH=92;H=TH+low.height;W=780
out=Image.new('RGBA',(W,H),(0,0,0,0))
# thanh nối kim loại mảnh sau 3 tấm
bar=im.crop((300,118,480,130)).resize((640,12));out.alpha_composite(bar,(70,TH-14))
cx=[148,390,632]
for c in cx:out.alpha_composite(plate,(c-plate.width//2,2))
out.alpha_composite(low,(0,TH))
out.save(R+'/src/t51img/be_nut51.webp','WEBP',quality=90,method=6)
f=lambda v,d:round(v/d,4)
for c in cx:x0=c-plate.width//2+11;print('tam',f(x0,W),f(x0+181,W),f(2+6,H),f(2+76,H))
print('main y',f(134-116+TH,H),f(238-116+TH,H),'H',H)
# --- 2 icon mới cho hàng đỉnh: TIỆN ÍCH (lưới 4 ô) · HỆ THỐNG (bánh răng) — khung xanh lấy từ ic_thamhiem
import math
from PIL import ImageFilter
def icon(kind,out):
    base=Image.open(R+'/src/v30bimg/ic_thamhiem.webp').convert('RGBA');S=4;W0,H0=base.size
    big=base.resize((W0*S,H0*S),Image.LANCZOS);d=ImageDraw.Draw(big)
    # lòng panel mới (đè radar): gradient tròn xanh
    pan=Image.new('RGBA',big.size,(0,0,0,0));pd=ImageDraw.Draw(pan)
    x0,y0,x1,y1=15*S,15*S,(W0-15)*S,(H0-16)*S
    for k in range(60,0,-1):
        t=k/60;col=(int(10+22*(1-t)),int(40+70*(1-t)),int(120+110*(1-t)),255)
        rx=(x1-x0)/2*t*1.25;ry=(y1-y0)/2*t*1.25;cx=(x0+x1)/2;cy=(y0+y1)/2-6*S
        pd.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=col)
    mk=Image.new('L',big.size,0);ImageDraw.Draw(mk).rounded_rectangle((x0,y0,x1,y1),radius=16*S,fill=255)
    big.paste(pan,(0,0),mk)
    g=Image.new('RGBA',big.size,(0,0,0,0));gd=ImageDraw.Draw(g);cx,cy=W0*S/2,H0*S/2
    if kind=='grid':
        s=29*S;gap=8*S;cols=[(255,214,90),(120,220,255),(120,220,255),(255,214,90)]
        for i in range(4):
            xx=cx+(-s-gap/2 if i%2==0 else gap/2);yy=cy+(-s-gap/2 if i<2 else gap/2)
            gd.rounded_rectangle((xx,yy,xx+s,yy+s),radius=5*S,fill=(20,30,60,255))
            gd.rounded_rectangle((xx+2*S,yy+2*S,xx+s-2*S,yy+s-2*S),radius=4*S,fill=cols[i]+(255,))
            gd.rounded_rectangle((xx+4*S,yy+3*S,xx+s-4*S,yy+s*.45),radius=3*S,fill=(255,255,255,110))
    else:
        R1,R2,n=40*S,30*S,8;pts=[]
        for i in range(n*4):
            a=i/(n*4)*2*math.pi;r=R1 if (i%4) in (1,2) else R2;pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
        gd.polygon(pts,fill=(20,30,60,255));
        pts2=[(cx+(p[0]-cx)*.88,cy+(p[1]-cy)*.88) for p in pts];gd.polygon(pts2,fill=(214,232,248,255))
        gd.ellipse((cx-14*S,cy-14*S,cx+14*S,cy+14*S),fill=(20,30,60,255));gd.ellipse((cx-10*S,cy-10*S,cx+10*S,cy+10*S),fill=(80,210,255,255))
        gd.arc((cx-R2*.8,cy-R2*.8,cx+R2*.8,cy+R2*.8),200,320,fill=(255,255,255,200),width=3*S)
    sh=g.copy().filter(ImageFilter.GaussianBlur(3*S));sh=Image.composite(Image.new('RGBA',big.size,(0,0,0,150)),Image.new('RGBA',big.size,(0,0,0,0)),sh.getchannel('A'))
    big.alpha_composite(sh,(0,3*S));big.alpha_composite(g)
    big.resize((W0,H0),Image.LANCZOS).save(out,'WEBP',quality=90,method=6)
icon('grid',R+'/src/t51img/ic_tienich.webp');icon('gear',R+'/src/t51img/ic_hethong.webp')
