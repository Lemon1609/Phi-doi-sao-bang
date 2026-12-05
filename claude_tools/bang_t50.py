# T50 · bảng duyệt tối ưu mượt + lực bắn. python3 claude_tools/bang_t50.py <thư mục trước> <thư mục sau> <ra.jpg>
import sys
from PIL import Image, ImageDraw, ImageFont
TR, SA, OUT = sys.argv[1:4]
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n,b=True):return ImageFont.truetype(F if b else FR,n)
TW,TH,CAP,PAD=260,563,46,10
TILES=[(TR,'tran','Trận · TRƯỚC (T49)'),(SA,'tran','Trận · SAU: chớp nòng ở họng pháo, đạn Bộ 6 thon + vệt + so le, lửa đuôi ≤ 0,6 thân, vệt gió 2 bên'),
 (TR,'baotau2','Bạo Tẩu · TRƯỚC: tia xuyên tới mép màn'),(SA,'baotau2','Bạo Tẩu · SAU: tia nhịp ±12 %, dừng ở điểm cắt + cụm lửa cháy liên tục'),
 (SA,'kill','Hạ quái: vòng sóng 180 ms + chớp lõi + 6–8 mảnh; quái lớn rung 3,5 px'),(SA,'sanh','Sảnh: đạn bắn thử −40 %')]
NUM=['ĐO HEADLESS (không GPU, chỉ để so tương đối — chưa phải máy thật)',
 'Mở Túi đồ: tác vụ dài nhất 1.595 ms → 103–143 ms',
 'Vào Kho: 687 ms → 143 ms (lần 2)   ·   Về Sảnh: 50–78 ms (không đổi)',
 'Trận ải 12 (chạy xen kẽ 2 lần): 29,0 → 30,6 FPS; khung chậm nhất 124–297 → 105–123 ms',
 'Bật/tắt riêng T50 trên cùng bản: 28,7 / 30,4 FPS (trong nhiễu) → VFX mới không tốn thêm đáng kể',
 'shadowBlur trong trận 0/s · phần tử có backdrop-filter 0 · dung lượng +14 KB']
W=PAD+len(TILES)*(TW+PAD);Hh=70+TH+CAP+PAD+len(NUM)*24+30
c=Image.new('RGB',(W,Hh),(8,14,28));d=ImageDraw.Draw(c)
d.text((PAD,14),'T50 · TỐI ƯU MƯỢT UI + LỰC BẮN / VFX',font=font(26),fill=(255,226,122))
d.text((PAD,46),'Bản dựng sạch 05/12 · 390×844 · 0 đổi sát thương / kinh tế · hạt dùng Object Pool cố định',font=font(14,False),fill=(170,200,230))
y=70
for k,(dr,nm,cap) in enumerate(TILES):
  x=PAD+k*(TW+PAD)
  try:im=Image.open('%s/%s.png'%(dr,nm)).convert('RGB').resize((TW,TH),Image.LANCZOS)
  except Exception:im=Image.new('RGB',(TW,TH),(30,30,30))
  c.paste(im,(x,y));col=(255,140,120) if 'TRƯỚC' in cap else (46,123,230)
  d.rectangle([x-1,y-1,x+TW,y+TH],outline=col,width=2)
  words,line,lines=cap.split(' '),'',[]
  for w in words:
    t=(line+' '+w).strip()
    if d.textlength(t,font=font(11,False))>TW-4:lines.append(line);line=w
    else:line=t
  lines.append(line)
  for i,l in enumerate(lines[:3]):d.text((x+2,y+TH+4+i*14),l,font=font(11,False),fill=(230,236,245))
y+=TH+CAP+PAD
for i,l in enumerate(NUM):d.text((PAD,y+i*24),l,font=font(15 if i==0 else 14,i==0),fill=(120,210,255) if i==0 else (230,236,245))
c.save(OUT,quality=88);print(OUT,c.size)
