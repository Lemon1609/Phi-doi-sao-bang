#!/usr/bin/env python3
"""V2.4-E · bảng T36 / T36b: python3 claude_tools/bang_t36.py <thư mục ảnh chụp (CHUP của tests/t_v24e.py)> <ra.jpg>
 (1) chuỗi Hợp Thể + vòm teal + nhãn HỢP THỂ BẠO TẨU · (2) cut-in + băng cảnh báo boss + vòng radar ⚠ + tuyệt kỹ E
 (3) chữ ký 7 Chiến Thần + nhãn combo · (4) nghi thức tiến hóa."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1:3]
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
BG = (9, 14, 26); TX = (230, 236, 246); GOLD = (250, 204, 21); SUB = (150, 165, 190)
TW, TH = 260, 563
SEC = [
 ('(3) CHỮ KÝ BẠO TẨU 7 CHIẾN THẦN — đã mài (CT2 giữ nguyên)', [
   ('sig_ct1', 'CT1 vệt xoáy hồng\ndày + sáng hơn'), ('sig_ct2', 'CT2 giữ nguyên'), ('sig_ct3', 'CT3 cột plasma sáng rộng\n+ 6 cầu lửa lõi trắng'),
   ('sig_ct4', 'CT4 tia sét tím hồng\nnối 4 drone ↔ lõi lưng'), ('sig_ct5', 'CT5 trăng khuyết băng\ndày + lõi trắng'), ('sig_ct6', 'CT6 bỏ quạt → 3 sóng\nlửa lưỡi liềm lòng rỗng'),
   ('sig_ct7', 'CT7 bỏ elip → chớp lăng\nkính dọc viền cánh')]),
 ('NHÃN ĐỌC NHANH — combo ×1,4 viền đen/nâu 2,5 px · nhãn trên tàu +20 % viền tối', [
   ('combo', 'nhãn combo ×3.6 (31 px)'), ('f_baotau', 'nhãn BẠO TẨU trên tàu'), ('lbl_ht', 'nhãn HỢP THỂ BẠO TẨU')]),
]
COLS = 5; y = 92; parts = []
for title, items in SEC:
    rows = (len(items) + COLS - 1) // COLS; parts.append((title, items, y)); y += 46 + rows * (TH + 58)
sh = Image.new('RGB', (24 + COLS * (TW + 12), y + 10), BG); d = ImageDraw.Draw(sh)
d.text((14, 12), 'T36b · V2.4-E mài — chữ ký 7 Chiến Thần + nhãn combo / trạng thái (băng cảnh báo boss 1,5 s)', font=F(24), fill=TX)
d.text((14, 48), 'chỉ hình: 0 % đổi DPS / hitbox / kinh tế / tỉ lệ rơi / điểm Vô tận · 0 shadowBlur / filter / backdrop-filter · 0 canvas mới trong trận · DPR 1,00 NHẸ', font=F(15), fill=SUB)
for title, items, y0 in parts:
    d.text((14, y0), title, font=F(19), fill=GOLD)
    for k, (fn, cap) in enumerate(items):
        x = 12 + (k % COLS) * (TW + 12); yy = y0 + 34 + (k // COLS) * (TH + 58); p = os.path.join(D, fn + '.png')
        if os.path.exists(p): sh.paste(Image.open(p).convert('RGB').resize((TW, TH), Image.LANCZOS), (x, yy))
        else: d.rectangle([x, yy, x + TW, yy + TH], outline=(80, 90, 110)); d.text((x + 10, yy + 10), 'thiếu ảnh', font=F(14), fill=SUB)
        for j, line in enumerate(cap.split('\n')): d.text((x + 2, yy + TH + 4 + j * 19), line, font=F(14), fill=TX)
sh.save(OUT, quality=85); print(OUT, sh.size)
