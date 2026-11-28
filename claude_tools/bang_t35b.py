#!/usr/bin/env python3
"""V2.4-D Gói P0 · bảng T35b (trước → sau): python3 claude_tools/bang_t35b.py <thư mục CHUP t_p25> <thư mục ảnh TRƯỚC> <ra.jpg> [ghi chú ' | ']
 ảnh TRƯỚC (gói kiểm toán V25): boss_vo_tan_lv10.png · boss_ai_040.png · nen_cu_thung_lung_3_bao_tau.png · 27b.png · nen_moi_dung_nham_2_bay_thuong.png"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, B, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; NOTE = sys.argv[4] if len(sys.argv) > 4 else ''
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1, f2, f3 = ImageFont.truetype(F, 30), ImageFont.truetype(F, 19), ImageFont.truetype(F, 15)
TW, TH = 250, 541
def img(p):
    if not os.path.exists(p): return None
    t = Image.open(p).convert('RGB'); s = min(TW / t.size[0], TH / t.size[1]); return t.resize((round(t.size[0] * s), round(t.size[1] * s)), Image.LANCZOS)
ROWS = [('P0-1 · P0-2 · P0-3 · Boss: tên khớp tranh · Vô tận / ải lẻ dùng boss82 · cỡ 330–380 px', [
          (os.path.join(B, 'boss_vo_tan_lv10.png'), 'TRƯỚC · Vô tận foes-v2', 1), (os.path.join(D, 'p25_boss_vo_tan_lv10.png'), 'SAU · Vô tận boss82', 0),
          (os.path.join(B, 'boss_ai_040.png'), 'TRƯỚC · ải 40 sai tên', 1), (os.path.join(D, 'p25_boss_ai_40.png'), 'SAU · ải 40 tên khớp', 0),
          (os.path.join(D, 'p25_boss_ai_120.png'), 'SAU · ải 120 tên khớp', 0), (os.path.join(D, 'p25_boss_ai_30.png'), 'SAU · ải lẻ 30 xoay vòng', 0)]),
        ('P0-5 · P0-4 · Đọc vị trong trận · màn THẤT BẠI · Cài đặt offline', [
          (os.path.join(B, 'nen_cu_thung_lung_3_bao_tau.png'), 'TRƯỚC · cột Bạo Tẩu', 1), (os.path.join(D, 'p25_bao_tau_tau1.png'), 'SAU · cột hẹp 38 %, dịu', 0),
          (os.path.join(D, 'p25_dan_thuong_loi_trang.png'), 'SAU · đạn thường lõi trắng', 0),
          (os.path.join(B, '27b.png'), 'TRƯỚC · THẤT BẠI trống', 1), (os.path.join(D, 'p25_that_bai.png'), 'SAU · 3 ô nâng lực', 0),
          (os.path.join(D, 'p25_cai_dat.png'), 'SAU · ẩn Bảng xếp hạng', 0)])]
W = 30 + 6 * (TW + 18); H = 100 + len(ROWS) * (TH + 84) + (24 * (NOTE.count(' | ') + 1) + 10 if NOTE else 0)
im = Image.new('RGB', (W, H), (10, 16, 30)); d = ImageDraw.Draw(im)
d.text((26, 24), 'T35b · Gói P0 kiểm toán V25 · Boss · Đọc vị · Thất bại', font=f1, fill=(255, 214, 80)); y = 92
for title, cells in ROWS:
    d.text((26, y), title, font=f2, fill=(140, 220, 255)); y += 32
    for i, (p, cap, before) in enumerate(cells):
        x = 26 + i * (TW + 18); t = img(p)
        if t: im.paste(t, (x + (TW - t.size[0]) // 2, y))
        else: d.text((x + 8, y + TH // 2), 'THIẾU', font=f3, fill=(255, 110, 110))
        d.rectangle((x - 1, y - 1, x + TW, y + TH), outline=(150, 90, 90) if before else (80, 170, 120), width=2)
        d.text((x, y + TH + 8), cap, font=f3, fill=(255, 190, 190) if before else (210, 245, 220))
    y += TH + 52
if NOTE:
    for j, ln in enumerate(NOTE.split(' | ')): d.text((26, y + j * 24), ln, font=f3, fill=(200, 230, 200))
im.save(OUT, quality=88); print(OUT, im.size)
