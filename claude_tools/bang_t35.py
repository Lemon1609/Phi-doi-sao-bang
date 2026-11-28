#!/usr/bin/env python3
"""V2.4 · bảng T35 (VKTT 1 màn): python3 claude_tools/bang_t35.py <thư mục chup_vk24> <ra.jpg> [ghi chú ' | ']"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]; NOTE = sys.argv[3] if len(sys.argv) > 3 else ''
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1, f2, f3 = ImageFont.truetype(F, 30), ImageFont.truetype(F, 19), ImageFont.truetype(F, 15)
TW, TH = 300, 649
ROWS = [('Màn VKTT 1 màn (9:16, 390×844) · nền hangar 90663 · bố cục theo mẫu 90660', [('t35_1_nang_cap', 'NÂNG CẤP (Thẻ EXP)'), ('t35_3_dot_pha', 'Đủ cấp → ĐỘT PHÁ'), ('t35_4_chua_kich_hoat', 'Chưa kích hoạt'), ('t35_2_huong_dan', 'HƯỚNG DẪN (3 mục + đội hình)')]),
        ('Mô-đun · tỉ lệ màn khác · so màn cũ', [('t35_5_mo_dun', 'MÔ-ĐUN (bảng U4 giữ nguyên)'), ('t35_6_20x9', '20:9 (393×873)'), ('t35_7_16x9', '16:9 (360×640)'), ('t35_8_man_cu_u4', 'Màn cũ U4 (VK24=false)')])]
W = 30 + 4 * (TW + 18); H = 100 + len(ROWS) * (TH + 84) + (24 * (NOTE.count(' | ') + 1) + 10 if NOTE else 0)
im = Image.new('RGB', (W, H), (10, 16, 30)); d = ImageDraw.Draw(im)
d.text((26, 24), 'T35 · VKTT nâng cấp 1 màn (không cuộn)', font=f1, fill=(255, 214, 80)); y = 92
for title, cells in ROWS:
    d.text((26, y), title, font=f2, fill=(140, 220, 255)); y += 32
    for i, (k, cap) in enumerate(cells):
        x = 26 + i * (TW + 18); p = os.path.join(D, k + '.png')
        if os.path.exists(p):
            t = Image.open(p).convert('RGB'); s = min(TW / t.size[0], TH / t.size[1]); t = t.resize((round(t.size[0] * s), round(t.size[1] * s)), Image.LANCZOS)
            im.paste(t, (x + (TW - t.size[0]) // 2, y))
        else: d.text((x + 8, y + TH // 2), 'THIẾU ' + k, font=f3, fill=(255, 110, 110))
        d.rectangle((x - 1, y - 1, x + TW, y + TH), outline=(70, 110, 160)); d.text((x, y + TH + 8), cap, font=f3, fill=(230, 236, 245))
    y += TH + 52
if NOTE:
    for j, ln in enumerate(NOTE.split(' | ')): d.text((26, y + j * 24), ln, font=f3, fill=(200, 230, 200))
im.save(OUT, quality=88); print(OUT, im.size)
