# T52 · bảng duyệt Set #2 Pháo Đài Thiết Giáp. python3 claude_tools/bang_t52.py <thư mục chụp> <ra.jpg>
import sys
from PIL import Image, ImageDraw, ImageFont
D,OUT=sys.argv[1:3];R='/home/claude/phi-doi-sao-bang/src/'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
font=lambda n,b=True:ImageFont.truetype(F if b else FR,n)
TW,TH,PAD=300,649,10
def shot(n,cap):
    im=Image.open('%s/%s.png'%(D,n)).convert('RGB');r=min(TW/im.width,TH/im.height);im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    c=Image.new('RGB',(TW,TH),(4,8,18));c.paste(im,((TW-im.width)//2,0));return c,cap
def strip(items,W,H):
    c=Image.new('RGB',(W,H),(6,10,22));n=len(items);cw=W//n
    for i,(p,cap,black) in enumerate(items):
        im=Image.open(p).convert('RGBA')
        if black:im=Image.merge('RGBA',(*im.convert('RGB').split(),im.convert('L').point(lambda v:min(255,v*3)))) if im.mode!='RGBA' else im
        r=min((cw-8)/im.width,(H-26)/im.height);im=im.resize((max(1,int(im.width*r)),max(1,int(im.height*r))),Image.LANCZOS)
        c.paste(im,(i*cw+(cw-im.width)//2,(H-26-im.height)//2+2),im)
        ImageDraw.Draw(c).text((i*cw+4,H-20),cap,font=font(10,False),fill=(200,220,240))
    return c
ROWS=[('1 · SẢNH · KHO · BÁCH KHOA (Tím+5)',[shot('lob','Sảnh: chiến cơ Set #2 + tàu con'),shot('kho','Kho: chiến cơ, tàu con, Set #2 đồng điệu 2/4'),shot('bk1','Bách khoa: chiến cơ + dòng Trọng Pháo Thiết Giáp')]),
 ('2 · TRẬN · 4 BẬC CHIẾN CƠ (T1 86 · T2 92 · T3 99 · T4 106 px)',[shot('tran_0','T1 Thường'),shot('tran_3','T2 Lục/Lam'),shot('tran_7','T3 Tím'),shot('tran_10','T4 Tím+5')]),
 ('3 · TÊN LỬA · KỸ NĂNG SS · BẠO TẨU (4 pháo tháp bắn yểm trợ)',[shot('mis','Tên lửa Bầy Đàn mới'),shot('skill_ss','Kỹ năng SS: cột pháo kích dọc'),shot('bt1','Bạo Tẩu: 4 pháo tháp vàng–lục quanh chiến cơ'),shot('bt2','Bạo Tẩu: tháp bắn đạn yểm trợ')])]
W=PAD+4*(TW+PAD);ASSET=150
Hh=70+len(ROWS)*(34+TH+30+PAD)+ASSET*2+80
c=Image.new('RGB',(W,Hh),(8,14,28));d=ImageDraw.Draw(c)
d.text((PAD,14),'T52 · SET #2 "PHÁO ĐÀI THIẾT GIÁP" · ô tàu 9',font=font(26),fill=(255,226,122))
d.text((PAD,46),'Bản dựng 06/12 · 390×844 DPR2 · cỡ khóa T51 · chụp headless (không GPU) · 0 đổi sát thương Set',font=font(14,False),fill=(170,200,230))
y=70
for title,tiles in ROWS:
    d.rectangle([PAD,y+2,W-PAD,y+28],fill=(14,34,68));d.text((PAD+8,y+6),title,font=font(15),fill=(120,210,255));y+=34
    for k,(im,cap) in enumerate(tiles):
        x=PAD+k*(TW+PAD);c.paste(im,(x,y));d.rectangle([x-1,y-1,x+TW,y+TH],outline=(46,123,230),width=2);d.text((x+2,y+TH+4),cap,font=font(11,False),fill=(230,236,245))
    y+=TH+30+PAD
d.rectangle([PAD,y+2,W-PAD,y+28],fill=(14,34,68));d.text((PAD+8,y+6),'4 · TÀI SẢN: chiến cơ 4 bậc · tàu con 4 bậc · icon Kho · đạn chính / tàu con / tên lửa 4 bậc',font=font(15),fill=(120,210,255));y+=34
S=R+'ship309/tau10_';E=R+'evo21img/'
c.paste(strip([(S+n+'.png',t,0) for n,t in (('thuong','chiến cơ T1'),('luc','T2 Lục'),('lam','T3 Lam'),('tim','T4 Tím')) ]+[(R+'icon309/aegis9.png','icon giáp',0),(R+'icon309/swarm9.png','icon tên lửa',0)],W-2*PAD,ASSET),(PAD,y));y+=ASSET+6
c.paste(strip([(E+'wg_gravity_%d.webp'%i,'tàu con B%d'%(i+1),1) for i in range(4)]+[(E+'tau10_dan_%s.webp'%n,'đạn chính '+n,1) for n in ('thuong','luc','lam','tim')]+[(E+'tl_swarm9_%d.webp'%i,'tên lửa B%d'%(i+1),0) for i in range(2)],W-2*PAD,ASSET),(PAD,y))
c.save(OUT,quality=88);print(OUT,c.size)
