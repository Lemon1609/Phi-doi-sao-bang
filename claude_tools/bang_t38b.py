#!/usr/bin/env python3
"""V2.5-Rig · bảng T38b đối chiếu 1:1: python3 claude_tools/bang_t38b.py <thư mục t38b> <ra.jpg>
 hàng: Ảnh gốc (ct_r3 / phase1) | Rig ghép khép | Rig mở / gồng (+ boss: rời cánh) · khung trận CT4 + 4 drone · tàu con 16°"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1:3]; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
J = json.load(open(os.path.join(ROOT, 'src/rig25/mecha_rigs.json'))); FIT = J.get('fit', {})
NM = ['CT1 Thiên Vũ', 'CT2 Hắc Tinh', 'CT3 Thái Dương', 'CT4 Tinh Vân PQ', 'CT5 Hàn Phong', 'CT6 Xích Diễm', 'CT7 Tử Diệu']
W = 2100; BG = (9, 14, 26); TX = (230, 236, 246); GOLD = (250, 204, 21); SUB = (170, 186, 210)
def tile(im, w, h, crop=None):
    im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (14, 21, 38, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
    if crop: im = im.crop(crop)
    k = min(w / im.width, h / im.height); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    c = Image.new('RGB', (w, h), BG); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c
def title(t, sub):
    im = Image.new('RGB', (W, 64), (16, 26, 46)); d = ImageDraw.Draw(im); d.text((18, 8), t, font=F(27), fill=GOLD); d.text((18, 40), sub, font=F(16), fill=SUB); return im
rows = []
rows.append(title('(1) 7 Chiến Thần — Ảnh gốc ct_r3 | Rig ghép KHÉP | Rig MỞ (Bạo Tẩu)', 'căn bằng rig25_fit.py: chồng bóng lên ct_r3 (ô 512) · lõi khớp đầu–chân, cánh/tay dò IoU + màu · khi mở chỉ cánh +7 px +14°, 2 tay giữ gốc vai (đo 0 điểm ảnh tay đổi)'))
tw = W // 6
for r0 in range(0, 7, 2):
    r = Image.new('RGB', (W, 370), BG); d = ImageDraw.Draw(r)
    for q, i in enumerate(range(r0 + 1, min(8, r0 + 3))):
        crop = (0, 0, 512, 512)
        for j, (im, lb) in enumerate(((Image.open(os.path.join(ROOT, 'src/evo21img/ct%d_r3.webp' % i)), 'gốc r3'), (Image.open(os.path.join(D, 'ct%d_dong.png' % i)), 'rig KHÉP'), (Image.open(os.path.join(D, 'ct%d_mo.png' % i)), 'rig MỞ'))):
            x = (q * 3 + j) * tw; r.paste(tile(im, tw - 6, 340, crop), (x + 3, 0)); d.text((x + 8, 344), NM[i - 1].split(' ')[0] + ' · ' + lb + (' · IoU %.2f' % FIT['ct%d' % i][1] if j == 1 and 'ct%d' % i in FIT else ''), font=F(15), fill=TX)
    rows.append(r)
rows.append(title('(2) 4 boss mới — Ảnh gốc phase1 | Rig KHÉP | Gồng ⚠ MỞ | Cánh RỜI', 'lõi + cánh đặt đúng khung phase1 (fit2) · cánh ép sâu 6 px dưới lõi (0 khe) · U Ảnh / Băng Giá / Lôi Đức mở 10° quanh khớp trên-trong + trượt 6 px · Tinh Vân cánh ×1,34, chỉ trượt ngang 8 px (xoay 2,5°)'))
bw = W // 4
for b, nm in (('u_anh', 'U Ảnh'), ('bang_gia', 'Băng Giá'), ('loi_duc', 'Lôi Đức'), ('tinh_van', 'Tinh Vân')):
    r = Image.new('RGB', (W, 330), BG); d = ImageDraw.Draw(r)
    crop = (60, 50, 708, 718)
    for k, (im, lb) in enumerate(((Image.open(os.path.join(ROOT, 'src/boss82/%s/phase1.png' % b)), 'gốc phase1'), (Image.open(os.path.join(D, 'b_%s_dong.png' % b)), 'rig KHÉP'), (Image.open(os.path.join(D, 'b_%s_mo.png' % b)), 'gồng ⚠ MỞ'), (Image.open(os.path.join(D, 'b_%s_roi.png' % b)), 'cánh trái RỜI'))):
        r.paste(tile(im, bw - 6, 296, crop), (k * bw + 3, 0)); d.text((k * bw + 10, 302), nm + ' · ' + lb, font=F(16), fill=TX)
    rows.append(r)
rows.append(title('(3) Thực chiến — CT4 + 4 drone (mới) | Tàu con xoay mũi 16°', 'drone đặt đúng toạ độ trong ct4_r3 (trên 2 bên găng tay) · tàu con bám boss, biên mới ±16° (đo 16,0°), quỹ đạo đạn / hitbox giữ nguyên'))
r = Image.new('RGB', (W, 520), BG); d = ImageDraw.Draw(r)
im = Image.open(os.path.join(D, 'ct3_2.png')); q = im.width / 480; r.paste(tile(im, 690, 480, (int(60 * q), int(560 * q), int(420 * q), int(900 * q))), (0, 0)); d.text((10, 488), 'trận: CT4 robot (Bạo Tẩu) + 4 drone', font=F(17), fill=TX)
for k, px in ((0, 80), (1, 400)):
    im = Image.open(os.path.join(D, 'podb_%d.png' % k)); q = im.width / 480
    r.paste(tile(im, 690, 480, (int(max(0, px - 150) * q), int(720 * q), int(min(480, px + 150) * q), int(900 * q))), (700 + k * 700, 0)); d.text((710 + k * 700, 488), 'tàu con · đứng ' + ('TRÁI' if k == 0 else 'PHẢI') + ' dưới boss', font=F(17), fill=TX)
rows.append(r)
H = sum(x.height for x in rows) + 70; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh)
d.text((18, 14), 'T38b · V2.5-Rig v2 — đối chiếu 1:1 ảnh gốc ↔ rig khép ↔ rig mở (chỉ hình, 0 % đổi DPS / hitbox / kinh tế / điểm Vô tận)', font=F(26), fill=TX)
y = 70
for x in rows: sh.paste(x, (0, y)); y += x.height
sh.save(OUT, quality=86); print(OUT, sh.size)
