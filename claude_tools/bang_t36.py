#!/usr/bin/env python3
"""V2.4-E · bảng T36: python3 claude_tools/bang_t36.py <thư mục ảnh chụp (CHUP của tests/t_v24e.py)> <ra.jpg>
 (1) chuỗi Hợp Thể + vòm teal + nhãn HỢP THỂ BẠO TẨU · (2) cut-in + băng cảnh báo boss + vòng radar ⚠ + tuyệt kỹ E
 (3) chữ ký 7 Chiến Thần + nhãn combo · (4) nghi thức tiến hóa."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1:3]
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
BG = (9, 14, 26); TX = (230, 236, 246); GOLD = (250, 204, 21); SUB = (150, 165, 190)
TW, TH = 260, 563
SEC = [
 ('(1) HỢP THỂ ~1,0 s đồng bộ MechaRig2D — vòm năng lượng teal lòng α ≤ 0,30, viền sáng', [
   ('ht_1_hoitu', '0,35 s · 2 vệt chiến cơ hội tụ\n+ pháp trận xoay, robot lắp ráp'), ('ht_2_khoa', '0,80 s · khóa khớp: chữ thập\n+ rung 3 px + sóng xung kích'),
   ('ht_3_vom', '0,98 s · vòm teal ~50 % màn\n+ lõi lò phản ứng sau lưng'), ('f_baotau', 'chiến cơ Bạo Tẩu: nhãn BẠO TẨU\n+ lõi lò phản ứng sau thân'),
   ('f_max', 'lên cấp vũ khí: chữ thập mini\n+ nhãn VŨ KHÍ MAX')]),
 ('(2) CUT-IN · CẢNH BÁO BOSS · RADAR ⚠ · TUYỆT KỸ E — không che vùng kéo, không dừng trận', [
   ('cutin_phicong', 'cut-in chân dung phi công\n0,55 s · 1/3 trên màn'), ('boss_bang', 'băng CẢNH BÁO sọc chéo 1,2 s\n+ tên boss · ải, chớp mép'),
   ('laser_radar', 'laser ⚠: vòng radar kép\nđỏ cam quanh mỗi ⚠'), ('e_vktt', 'tuyệt kỹ E VKTT: chữ thập\n+ sóng màu hệ (lòng rỗng)')]),
 ('(3) CHỮ KÝ BẠO TẨU 7 CHIẾN THẦN + NHÃN COMBO', [
   ('sig_ct1', 'CT1 vệt xoáy hồng'), ('sig_ct2', 'CT2 vòng ct2_O quay nhanh\n+ sóng hố đen'), ('sig_ct3', 'CT3 cột plasma nới rộng\n+ vòng vệ tinh lửa'),
   ('sig_ct4', 'CT4 dây năng lượng\nnối 4 drone'), ('sig_ct5', 'CT5 trăng khuyết băng\n+ sương giá'), ('sig_ct6', 'CT6 vệt thương lửa\n+ quạt lửa dày'),
   ('sig_ct7', 'CT7 chớp lăng kính\n+ 3 tầng cánh cộng hưởng'), ('combo', 'nhãn combo vàng viền cam\nnảy tại điểm nổ')]),
 ('(4) NGHI THỨC TIẾN HÓA / ĐỘT PHÁ — 0,85 s, chạm để bỏ qua', [
   ('evo_1', '0,30 s · pháp trận xoay\n+ lõi lò phản ứng'), ('evo_2', '0,56 s · bùng chữ thập\n+ sóng xung kích'), ('evo_3', '0,75 s · khung bậc mới\n+ chớp bảng chỉ số')]),
]
COLS = 5; y = 92; parts = []
for title, items in SEC:
    rows = (len(items) + COLS - 1) // COLS; parts.append((title, items, y)); y += 46 + rows * (TH + 58)
sh = Image.new('RGB', (24 + COLS * (TW + 12), y + 10), BG); d = ImageDraw.Draw(sh)
d.text((14, 12), 'T36 · V2.4-E — Hợp Thể · Chữ ký 7 Chiến Thần · Cut-in · Cảnh báo chiến trường · Nghi thức tiến hóa', font=F(24), fill=TX)
d.text((14, 48), 'chỉ hình: 0 % đổi DPS / hitbox / kinh tế / tỉ lệ rơi / điểm Vô tận · 0 shadowBlur / filter / backdrop-filter · 0 canvas mới trong trận · DPR 1,00 NHẸ', font=F(15), fill=SUB)
for title, items, y0 in parts:
    d.text((14, y0), title, font=F(19), fill=GOLD)
    for k, (fn, cap) in enumerate(items):
        x = 12 + (k % COLS) * (TW + 12); yy = y0 + 34 + (k // COLS) * (TH + 58); p = os.path.join(D, fn + '.png')
        if os.path.exists(p): sh.paste(Image.open(p).convert('RGB').resize((TW, TH), Image.LANCZOS), (x, yy))
        else: d.rectangle([x, yy, x + TW, yy + TH], outline=(80, 90, 110)); d.text((x + 10, yy + 10), 'thiếu ảnh', font=F(14), fill=SUB)
        for j, line in enumerate(cap.split('\n')): d.text((x + 2, yy + TH + 4 + j * 19), line, font=F(14), fill=TX)
sh.save(OUT, quality=85); print(OUT, sh.size)
