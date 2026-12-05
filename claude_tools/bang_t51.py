# T51 · bảng duyệt rà soát đồ họa & bố cục. python3 claude_tools/bang_t51.py <thư mục trước> <thư mục sau> <ra.jpg>
import sys
from PIL import Image, ImageDraw, ImageFont
TR,SA,OUT=sys.argv[1:4]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n,b=True):return ImageFont.truetype(F if b else FR,n)
TW,TH,CAP,PAD=240,519,44,10
def tile(dr,nm,crop=None):
    try:
        im=Image.open('%s/%s.png'%(dr,nm)).convert('RGB')
        if crop:im=im.crop(crop)
        r=min(TW/im.width,TH/im.height);im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
        c=Image.new('RGB',(TW,TH),(4,8,18));c.paste(im,((TW-im.width)//2,(TH-im.height)//2));return c
    except Exception:return Image.new('RGB',(TW,TH),(30,30,30))
WING=(90,520,690,1170)
ROWS=[('1 · SẢNH GỌN',[(TR,'lob',None,'Sảnh · TRƯỚC (T50)'),(SA,'lob',None,'Sảnh · SAU: đỉnh 3 trái / 3 phải, bệ nút bỏ 2 ổ tròn, hàng KHO ĐỒ · PHI CÔNG · CỬA HÀNG'),(SA,'lob_thuong',None,'Sảnh · SAU (bay thường): tàu con ra rìa, nút ‹ › sát mép'),(SA,'more',None,'TIỆN ÍCH: Sự kiện tuần · Thám hiểm · Xưởng Hợp Thể · Vòng quay · Thử thách · Cốt truyện'),(SA,'kho',None,'Kho đồ: hàng BỘ TRANG BỊ 1–3 / LƯU (chuyển từ Sảnh)')]),
 ('2 · CÁNH BẠO TẨU · CẬN CẢNH',[(TR,'lob',WING,'Sảnh · TRƯỚC: khung đen sau cánh, gốc cánh thấp'),(SA,'lob',WING,'Sảnh · SAU: hết khung đen, gốc cánh ngang vai, sát hông, tàu con vẽ trên cánh'),(TR,'bt',(140,1200,640,1688),'Trận · TRƯỚC'),(SA,'bt',(140,1200,640,1688),'Trận · SAU: cánh dưới thân, neo vai'),(SA,'mis',(180,1000,600,1650),'Tên lửa 9–14 px phóng 2 bên thân · đạn chính 14–24 px')]),
 ('3–4 · NỀN TRẬN + ĐẠN ĐỊCH',[(TR,'tran',None,'Trận · TRƯỚC: nền tối (lớp tối 46 %)'),(SA,'tran',None,'Trận · SAU: nền sáng hơn (lớp tối 30 %) + viền vách + khí quyển, đạn địch 3 lớp'),(TR,'tran',(100,330,560,760),'Đạn địch · TRƯỚC'),(SA,'tran',(100,330,560,760),'Đạn địch · SAU: lõi trắng 45 % · neon · quầng, +15 % hình (hitbox giữ)'),(SA,'bt',None,'Bạo Tẩu SAU (nền tối 35 % theo luật Bạo Tẩu Bộ 6 giữ nguyên)')])]
W=PAD+5*(TW+PAD);Hh=70+len(ROWS)*(36+TH+CAP+PAD)+20
c=Image.new('RGB',(W,Hh),(8,14,28));d=ImageDraw.Draw(c)
d.text((PAD,14),'T51 · RÀ SOÁT ĐỒ HỌA & BỐ CỤC',font=font(26),fill=(255,226,122))
d.text((PAD,46),'Bản dựng sạch 05/12 · 390×844 · 0 đổi sát thương / kinh tế · chụp headless (không GPU)',font=font(14,False),fill=(170,200,230))
y=70
for title,tiles in ROWS:
    d.rectangle([PAD,y+4,W-PAD,y+30],fill=(14,34,68));d.text((PAD+8,y+8),title,font=font(16),fill=(120,210,255));y+=36
    for k,(dr,nm,cr,cap) in enumerate(tiles):
        x=PAD+k*(TW+PAD);c.paste(tile(dr,nm,cr),(x,y));col=(255,140,120) if 'TRƯỚC' in cap else (46,123,230)
        d.rectangle([x-1,y-1,x+TW,y+TH],outline=col,width=2)
        words,line,lines=cap.split(' '),'',[]
        for w in words:
            t=(line+' '+w).strip()
            if d.textlength(t,font=font(11,False))>TW-4:lines.append(line);line=w
            else:line=t
        lines.append(line)
        for i,l in enumerate(lines[:3]):d.text((x+2,y+TH+4+i*13),l,font=font(11,False),fill=(230,236,245))
    y+=TH+CAP+PAD
c.save(OUT,quality=88);print(OUT,c.size)
