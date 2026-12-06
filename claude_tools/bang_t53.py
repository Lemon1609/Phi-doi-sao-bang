# Bảng duyệt T53: python3 claude_tools/bang_t53.py <thư mục c53> <ảnh đạn địch> <ra.jpg>
import sys
from PIL import Image,ImageDraw
d,eb,out=sys.argv[1:4]
items=[(d+'/tran_5.png','Địa hình sáng + khiên cầu + tinh thể X5'),(d+'/tran_25.png','Dung nham + tinh thể xoáy hút'),(eb,'Đạn địch 3 lớp (sprite mới)'),(d+'/bt_12.png','Cánh Bạo Tẩu Set #2 dưới thân, tàu con đè'),(d+'/lob.png','Sảnh sáng hơn')]
W=300;ims=[]
for p,t in items:
    i=Image.open(p).convert('RGB');i=i.resize((W,int(i.height*W/i.width)));ims.append((i,t))
H=max(i.height for i,_ in ims)+30
c=Image.new('RGB',(W*len(ims),H),(8,12,24));g=ImageDraw.Draw(c)
for k,(i,t) in enumerate(ims):c.paste(i,(k*W,30));g.text((k*W+6,8),t,fill=(255,255,255))
c.save(out,quality=88)
