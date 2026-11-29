# Bảng T36c: cận cảnh vai / tay 7 Chiến Thần trong trận (Bạo Tẩu, bắn liên tục) sau sửa khóa tay rig25
# dùng: python3 claude_tools/bang_t36c.py <thư mục ctN_{thang,nghieng}_full.png + meta.json> <ra.jpg>
import sys,json
from PIL import Image,ImageDraw,ImageFont
D,OUT=sys.argv[1],sys.argv[2];M=json.load(open(D+'/meta.json'))
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f1,f2,f3=ImageFont.truetype(FB,24),ImageFont.truetype(FB,20),ImageFont.truetype(FR,17)
TEN=['CT1 Thiên Vũ Cơ Hoàng','CT2 Hắc Tinh Đột Kích','CT3 Thái Dương Chiến Thần','CT4 Tinh Vân Phán Quan','CT5 Hàn Phong Kỵ Sĩ','CT6 Xích Diễm Long Thương','CT7 Tử Diệu Quang Hoàng']
CW,CH,Z=250,180,2.4;cw,ch=int(CW*Z),int(CH*Z);PAD=14
sheet=Image.new('RGB',(PAD+2*(cw+PAD),110+7*(ch+50)+40),(10,14,24));d=ImageDraw.Draw(sheet)
d.text((PAD,14),'T36c · Khóa tay rig 7 Chiến Thần trong trận (Bạo Tẩu, bắn liên tục)',font=f1,fill=(255,224,130))
d.text((PAD,56),'Vòng lam = tâm khớp vai · chấm vàng = gốc tay đang vẽ. Giật tay chỉ lùi xuống 0..6 px, nghiêng không trượt tay, lắp ráp về 0.',font=f3,fill=(200,215,235))
d.text((PAD+cw//2-60,84),'Bay thẳng',font=f2,fill=(150,230,255));d.text((PAD*2+cw+cw//2-110,84),'Lách gắt (nghiêng tối đa)',font=f2,fill=(150,230,255))
for i in range(7):
  y=110+i*(ch+50);d.text((PAD,y),TEN[i],font=f2,fill=(255,255,255))
  for j,t in enumerate(('thang','nghieng')):
    m=M[f'{i}_{t}'];im=Image.open(f'{D}/ct{i+1}_{t}_full.png').convert('RGB');sc=im.width/390
    L,R=m['L'],m['R'];cx=(L['x']+R['x'])/2;cy=(L['y']+R['y'])/2
    x0=min(max(0,cx-CW/2),390-CW);box=(x0,cy-CH*.40,x0+CW,cy+CH*.60);cr=im.crop(tuple(int(v*sc) for v in box)).resize((cw,ch),Image.LANCZOS);g=ImageDraw.Draw(cr)
    for q in (L,R):
      sx,sy=(q['x']-box[0])*Z,(q['y']-box[1])*Z;rx,ry=(q['rx']-box[0])*Z,(q['ry']-box[1])*Z
      g.ellipse((sx-13,sy-13,sx+13,sy+13),outline=(80,220,255),width=4);g.ellipse((rx-6,ry-6,rx+6,ry+6),fill=(255,214,60))
    X=PAD+j*(cw+PAD);sheet.paste(cr,(X,y+26))
    d.text((X+6,y+26+ch-26),'dy trái %.1f · phải %.1f px · lệch ngang %.1f / %.1f'%(L['dy']*m['k'],R['dy']*m['k'],abs(L['dx'])*m['k'],abs(R['dx'])*m['k']),font=f3,fill=(255,255,255),stroke_width=3,stroke_fill=(0,0,0))
d.text((PAD,sheet.height-34),'Đo trận 7 CT, px màn (lách + bắn dồn 25 ms): dy 0..4,78 px · cao trái–phải ≤ 4,72 px · lệch ngang 0.',font=f3,fill=(170,240,170))
sheet.save(OUT,quality=90);print(OUT,sheet.size)
