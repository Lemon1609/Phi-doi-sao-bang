#!/usr/bin/env python3
"""V2.5-Rig v3 · bảng T38c: python3 claude_tools/bang_t38c.py <thư mục ảnh rig khép (ctN_dong.png, b_<id>_dong.png)> <ra.jpg>
 mỗi con 3 cột: (1) Ảnh gốc | (2) Rig KHÉP (vẽ bằng rig25.js trong trình duyệt) | (3) Chồng sai lệch (đỏ = chỉ gốc, lam = chỉ rig, trắng = trùng)
 dưới mỗi con: IoU dáng (đóng khe + lấp lỗ) · IoU thô · % rộng / % cao so với gốc."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
D, OUT = sys.argv[1:3]; ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
BG = (9, 14, 26); TX = (230, 236, 246); GOLD = (250, 204, 21); OK = (110, 231, 160); NG = (255, 120, 120)
def shp(m, r): m = ndimage.binary_closing(np.pad(m, r + 1), iterations=r)[r + 1:-r - 1, r + 1:-r - 1]; return ndimage.binary_fill_holes(m)
def stats(rig, ref, r):
    a0 = rig[..., 3] > 128; b0 = ref[..., 3] > 128; a = shp(a0, r); b = shp(b0, r); ya, xa = np.where(a); yb, xb = np.where(b)
    return dict(iou=(a & b).sum() / (a | b).sum(), raw=(a0 & b0).sum() / (a0 | b0).sum(), w=(np.ptp(xa) + 1) / (np.ptp(xb) + 1) * 100, h=(np.ptp(ya) + 1) / (np.ptp(yb) + 1) * 100), a, b
def tile(im, s):
    bg = Image.new('RGBA', im.size, (14, 21, 38, 255)); bg.alpha_composite(im); return bg.convert('RGB').resize((s, s), Image.LANCZOS)
ITEMS = [('CT%d' % i, os.path.join(ROOT, 'src/evo21img/ct%d_r3.webp' % i), os.path.join(D, 'ct%d_dong.png' % i), 3) for i in range(1, 8)] + \
        [(nm, os.path.join(ROOT, 'src/boss82/%s/phase1.png' % b), os.path.join(D, 'b_%s_dong.png' % b), 5) for b, nm in (('u_anh', 'U Ảnh'), ('bang_gia', 'Băng Giá'), ('loi_duc', 'Lôi Đức'), ('tinh_van', 'Tinh Vân'))]
T = 300; CW = T * 3 + 16; COLS = 2; RH = T + 58
rows = (len(ITEMS) + COLS - 1) // COLS; W = CW * COLS + 24
sh = Image.new('RGB', (W, 120 + rows * RH), BG); d = ImageDraw.Draw(sh)
d.text((14, 12), 'T38c · V2.5-Rig v3 — Ảnh gốc | Rig KHÉP | Chồng sai lệch (đỏ = chỉ gốc · lam = chỉ rig · trắng = trùng khít)', font=F(25), fill=TX)
d.text((14, 48), 'căn bằng rig25_fit3.py: lõi tự do (khởi đầu theo tâm + bề ngang vai–hông) · mép trái/phải/đỉnh/đáy khớp gốc · cánh/tay sc + sy + góc nghỉ · không kéo lùi cánh', font=F(16), fill=(170, 186, 210))
d.text((14, 74), 'IoU dáng = bóng đã đóng khe 3 px (CT) / 5 px (boss) + lấp lỗ; IoU thô = bóng alpha nguyên. Mục tiêu IoU dáng ≥ 0,88 · lệch rộng/cao ≤ 4 %.', font=F(16), fill=(170, 186, 210))
for k, (nm, rp, gp, r) in enumerate(ITEMS):
    ref = Image.open(rp).convert('RGBA'); rig = Image.open(gp).convert('RGBA').resize(ref.size, Image.LANCZOS)
    A = np.asarray(rig).astype(int); B = np.asarray(ref).astype(int); st, a, b = stats(A, B, r)
    m = np.zeros(a.shape + (3,), np.uint8) + np.array(BG, np.uint8); m[a & b] = (222, 226, 234); m[b & ~a] = (255, 50, 50); m[a & ~b] = (60, 140, 255)
    x = 12 + (k % COLS) * CW; y = 112 + (k // COLS) * RH
    for j, im in enumerate((tile(ref, T), tile(rig, T), Image.fromarray(m).resize((T, T), Image.NEAREST))): sh.paste(im, (x + j * (T + 4), y))
    good = st['iou'] >= .88 and abs(st['w'] - 100) <= 4 and abs(st['h'] - 100) <= 4
    d.text((x + 4, y + T + 4), '%s · IoU dáng %.3f · thô %.3f · rộng %.1f %% · cao %.1f %%' % (nm, st['iou'], st['raw'], st['w'], st['h']), font=F(17), fill=OK if good else NG)
    d.text((x + 4, y + T + 28), '(1) gốc        (2) rig khép        (3) chồng lệch', font=F(14), fill=(150, 165, 190))
sh.save(OUT, quality=86); print(OUT, sh.size)
