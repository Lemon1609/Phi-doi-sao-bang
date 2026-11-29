#!/usr/bin/env python3
"""V2.5-Rig · bảng T38: python3 claude_tools/bang_t38.py <thư mục ảnh t38> <ảnh robot trong trận> <ra.jpg>
 (1) 7 CT đóng ↔ Bạo Tẩu mở · (2) Hợp Thể khóa khớp + giật tay · (3) 4 boss mới Pha 1 đóng → mở gồng → rời cánh → Pha 2 · (4) mũi tàu con bám mục tiêu"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, ROB, OUT = sys.argv[1:4]
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
NM = ['CT1 Thiên Vũ', 'CT2 Hắc Tinh', 'CT3 Thái Dương', 'CT4 Tinh Vân PQ', 'CT5 Hàn Phong', 'CT6 Xích Diễm', 'CT7 Tử Diệu']
W = 2100; BG = (9, 14, 26); TX = (230, 236, 246); GOLD = (250, 204, 21)
L = lambda n: Image.open(os.path.join(D, n + '.png')).convert('RGB')
def fit(im, w, h):
    k = min(w / im.width, h / im.height); im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS); c = Image.new('RGB', (w, h), BG); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c
rows = []
def title(t, sub):
    im = Image.new('RGB', (W, 64), (16, 26, 46)); d = ImageDraw.Draw(im); d.text((18, 8), t, font=F(28), fill=GOLD); d.text((18, 40), sub, font=F(16), fill=(170, 186, 210)); return im
# (1)
rows.append(title('(1) 7 Chiến Thần — khép (nghỉ) ↔ Bạo Tẩu mở khớp', 'mỗi khối: lõi + 2 cánh + 2 tay (gương) · cánh trượt +7 px xoay +14°, lộ quầng lõi phản ứng · đo bằng ảnh vẽ thật của rig25.js'))
tw = W // 7
for nm in ('dong', 'mo'):
    r = Image.new('RGB', (W, 300), BG); d = ImageDraw.Draw(r)
    for i in range(7): r.paste(fit(L('ct%d_%s' % (i, nm)), tw - 6, 270), (i * tw + 3, 0)); d.text((i * tw + 10, 274), NM[i] + (' · khép' if nm == 'dong' else ' · MỞ'), font=F(16), fill=TX)
    rows.append(r)
# (2)
rows.append(title('(2) Hợp Thể lắp ráp 1,0 s + giật tay pháo', 'trái: 0,42 s cánh/tay trượt vào · 0,72 s khóa khớp (chớp + sóng xung kích ở sân khấu) · phải: tay giật 4–6 px theo trục bắn (lò xo) · robot thật trong trận'))
r = Image.new('RGB', (W, 420), BG); d = ImageDraw.Draw(r); x = 0
for n, lb in (('ct3_asm40', 'CT4 · 0,42 s'), ('ct3_asm72', 'CT4 · 0,72 s KHÓA'), ('ct0_asm72', 'CT1 · 0,72 s KHÓA'), ('ct2_nghi', 'CT3 · tay nghỉ'), ('ct2_giat', 'CT3 · tay GIẬT')):
    r.paste(fit(L(n), 330, 380), (x, 0)); d.text((x + 10, 388), lb, font=F(17), fill=TX); x += 336
rb = Image.open(ROB).convert('RGB'); w0, h0 = rb.size; rb = rb.crop((int(w0 * .08), int(h0 * .48), int(w0 * .92), int(h0 * .9))); r.paste(fit(rb, W - x - 6, 380), (x, 0)); d.text((x + 10, 388), 'trận: robot CT4 rig + drone', font=F(17), fill=TX)
rows.append(r)
# (3)
rows.append(title('(3) 4 boss mới — Pha 1 khép → mở khớp gồng laser → cánh rời khớp → Pha 2', 'cánh thật bung khỏi khớp, xoay chậm, trôi ra mép, mờ ~1,3 s + nổ dây chuyền ở khớp · Pha 2/3 đổi màu lõi bằng 1 lớp lighter (không thêm ảnh gốc)'))
bw = W // 4
for b, nm in (('u_anh', 'U Ảnh'), ('bang_gia', 'Băng Giá'), ('loi_duc', 'Lôi Đức'), ('tinh_van', 'Tinh Vân')):
    r = Image.new('RGB', (W, 330), BG); d = ImageDraw.Draw(r)
    for k, (n, lb) in enumerate((('dong', 'Pha 1 · khép'), ('mo', 'gồng ⚠ · MỞ +11°'), ('roi', 'cánh trái RỜI'), ('p2', 'Pha 2 · lõi đổi màu'))):
        r.paste(fit(L('b_%s_%s' % (b, n)), bw - 6, 300), (k * bw + 3, 0)); d.text((k * bw + 10, 304), nm + ' · ' + lb, font=F(16), fill=TX)
    rows.append(r)
# (4)
rows.append(title('(4) Tàu con — mũi xoay về mục tiêu ±12° (đường đạn / hitbox giữ nguyên)', 'chiến cơ đứng lệch trái / phải dưới boss: 2 tàu con nghiêng mũi về boss (đo 12,0° kịch biên)'))
r = Image.new('RGB', (W, 520), BG); d = ImageDraw.Draw(r); x = 0
for k in (0, 1):
    im = Image.open(os.path.join(D, 'podb_%d.png' % k)).convert('RGB'); w0, h0 = im.size; q = w0 / 480; px = 90 if k == 0 else 390
    c = im.crop((int(max(0, px - 160) * q), int(720 * q), int(min(480, px + 160) * q), int(900 * q))); r.paste(fit(c, W // 2 - 8, 480), (x, 0)); d.text((x + 10, 488), 'đứng ' + ('TRÁI' if k == 0 else 'PHẢI') + ' · boss phía trên', font=F(17), fill=TX); x += W // 2
rows.append(r)
H = sum(r.height for r in rows) + 70; sh = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(sh)
d.text((18, 14), 'T38 · V2.5-Rig — MechaRig2D: 7 Chiến Thần · 10 boss boss82 · chiến cơ / tàu con (chỉ hình, 0 % đổi DPS / hitbox / kinh tế / điểm Vô tận)', font=F(26), fill=TX)
y = 70
for r in rows: sh.paste(r, (0, y)); y += r.height
sh.save(OUT, quality=86); print(OUT, sh.size)
