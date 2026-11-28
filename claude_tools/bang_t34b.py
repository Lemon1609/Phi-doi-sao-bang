#!/usr/bin/env python3
"""V2.4-D · ghép bảng T34b: python3 claude_tools/bang_t34b.py <thư mục CHUP của t_v24d> <ra.jpg> [ghi chú, ' | ' xuống dòng]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]; NOTE = sys.argv[3] if len(sys.argv) > 3 else ''
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1, f2, f3 = ImageFont.truetype(F, 30), ImageFont.truetype(F, 19), ImageFont.truetype(F, 15)
TW, TH = 260, 563
ROWS = [
 ('Giáp · Tàu con · Tên lửa · Bạo Tẩu · Bom', [('d_shield', 'Khiên bong bóng'), ('d_heal', 'Vòng HỒI PHỤC MÁU'), ('d_lowhp', 'Máu < 25 %: góc đỏ'), ('d_overdrive', 'Bạo Tẩu: cánh mini + dây'), ('d_missile_lock', 'Tên lửa (ngoặc khóa: đo)'), ('d_bomb', 'Bom: mặt trời + vòng nhiệt')]),
 ('Pha lê · Boss · Hồi chiêu · Kết trận', [('d_crystal', 'Pha lê 3 cỡ + vòng vật phẩm'), ('d_boss_hit', 'Bông trúng + phá cánh'), ('d_orb', 'Hết Xung Kích (vòng cầu: đo)'), ('d_cooldown', 'Số hồi chiêu · ô phi công'), ('d_result', 'Quét rương · 2 quầng'), ('d_week', 'Tem KỶ LỤC TUẦN (Vô tận)')]),
]
W = 30 + 6 * (TW + 18); H = 100 + len(ROWS) * (TH + 84) + (24 * (NOTE.count(' | ') + 1) + 10 if NOTE else 0)
im = Image.new('RGB', (W, H), (10, 16, 30)); d = ImageDraw.Draw(im)
d.text((26, 24), 'T34b · V2.4-D · Trang bị & hiệu ứng (chỉ hình, 0 đổi sát thương / hitbox / kinh tế / điểm)', font=f1, fill=(255, 214, 80))
y = 92
for title, cells in ROWS:
    d.text((26, y), title, font=f2, fill=(140, 220, 255)); y += 32
    for i, (k, cap) in enumerate(cells):
        x = 26 + i * (TW + 18); p = os.path.join(D, k + '.png')
        if os.path.exists(p): im.paste(Image.open(p).convert('RGB').resize((TW, TH), Image.LANCZOS), (x, y))
        else: d.text((x + 8, y + TH // 2), 'THIẾU ' + k, font=f3, fill=(255, 110, 110))
        d.rectangle((x - 1, y - 1, x + TW, y + TH), outline=(70, 110, 160)); d.text((x, y + TH + 8), cap, font=f3, fill=(230, 236, 245))
    y += TH + 52
if NOTE:
    for j, ln in enumerate(NOTE.split(' | ')): d.text((26, y + j * 24), ln, font=f3, fill=(200, 230, 200))
im.save(OUT, quality=88); print(OUT, im.size)
