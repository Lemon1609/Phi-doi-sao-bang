# V3.0-B · bảng duyệt T43: Sảnh / Kho trước → sau, 5 màn gộp / tinh gọn, cận cảnh độ nét, bảng kết quả t_v30b
#  python3 claude_tools/bang_t43.py <thư mục ảnh trước (sanh.png, kho.png)> <thư mục ảnh t_v30b> <ra.jpg> [t_v30b.json]
import sys, json
from PIL import Image, ImageDraw, ImageFont
A, B, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; JS = sys.argv[4] if len(sys.argv) > 4 else B + '/t_v30b.json'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n):
    try: return ImageFont.truetype(F, n)
    except Exception: return ImageFont.load_default()
f1, f2, f3 = font(27), font(22), font(15)
def im(p, w=390):
    x = Image.open(p).convert('RGB'); return x.resize((w, int(x.height * w / x.width)))
cols = [('SẢNH · TRƯỚC (V3.0-A)', A + '/sanh.png'), ('SẢNH · SAU', B + '/sanh.png'), ('KHO · TRƯỚC', A + '/kho.png'), ('KHO · SAU', B + '/kho.png'),
        ('TIẾN BẬC 1 MÀN', B + '/tienbac.png'), ('TRANG PHỤC GỘP SKIN', B + '/trangphuc.png'), ('NHẬT KÝ THEO TIẾN ĐỘ', B + '/nhatky.png'), ('TÀI NGUYÊN 4 NHÓM MÀU', B + '/tainguyen.png')]
W = 390; G = 14; row1 = cols[:4]; row2 = cols[4:]
H1 = 844
def crop_sharp(p, box): return Image.open(p).convert('RGB').crop(box).resize((360, 360))
sh = [('Sảnh trước', crop_sharp(A + '/sanh.png', (240, 620, 540, 920))), ('Sảnh sau', crop_sharp(B + '/sanh.png', (240, 620, 540, 920))),
      ('Kho trước', crop_sharp(A + '/kho.png', (250, 650, 530, 930))), ('Kho sau', crop_sharp(B + '/kho.png', (250, 650, 530, 930)))]
R = json.load(open(JS))
TW = 4 * W + 5 * G; TH = 90 + (H1 + 40) * 2 + 420 + 36 * ((len(R) + 1) // 2) + 60
o = Image.new('RGB', (TW, TH), (8, 12, 22)); d = ImageDraw.Draw(o)
d.text((G, 24), 'T43 · V3.0-B Chặng 2 · Sảnh cơ khí sống · Kho 4 tầng · Tinh gọn điều hướng · Sảnh nét theo DPR', font=f1, fill=(255, 216, 74))
y = 90
for row in (row1, row2):
    x = G
    for t, p in row:
        d.text((x, y), t, font=f2, fill=(160, 230, 255)); o.paste(im(p), (x, y + 34)); x += W + G
    y += H1 + 40
d.text((G, y), 'ĐỘ NÉT CHIẾN CƠ (cận cảnh, cùng tỉ lệ) — trước: Sảnh/Kho vẽ DPR 1,0 + khung trận phóng ~2,9× · sau: DPR thiết bị + khung trận ×2,0 tự hạ theo FPS + ảnh 320 px', font=f3, fill=(255, 255, 255))
x = G
for t, c in sh:
    o.paste(c, (x, y + 30)); d.text((x + 6, y + 36), t, font=f2, fill=(255, 216, 74)); x += 360 + G
y += 420
d.text((G, y), 'KẾT QUẢ tests/t_v30b.py: %d/%d' % (sum(1 for r in R if r[1]), len(R)), font=f2, fill=(120, 255, 170)); y += 34
for i, r in enumerate(R):
    xx = G + (i % 2) * (TW // 2); yy = y + (i // 2) * 36
    d.text((xx, yy), ('✔ ' if r[1] else '✘ ') + r[0][:82], font=f3, fill=(140, 255, 180) if r[1] else (255, 120, 120))
o.save(OUT, quality=82); print(OUT, o.size)
