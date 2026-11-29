#!/usr/bin/env python3
"""V2.5-Rig · ghép tĩnh từ mecha_rigs.json (kiểm khớp bằng mắt + xuất ảnh ghép đủ mảnh cho Xưởng / Đồ Giám).
python3 claude_tools/rig25_xem.py <src/rig25> <ra.jpg> [--full <thư mục ảnh ghép ct{i}_rig_full.webp>] [--open 14]"""
import sys, os, json, math
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
FULL = sys.argv[sys.argv.index('--full') + 1] if '--full' in sys.argv else None
OPEN = float(sys.argv[sys.argv.index('--open') + 1]) if '--open' in sys.argv else 0.0
J = json.load(open(os.path.join(D, 'mecha_rigs.json')))
L = lambda n: Image.open(os.path.join(D, n + '.webp')).convert('RGBA')
def place(canvas, im, pivot, at, ang=0, mirror=False):
    """dán im sao cho điểm pivot (toạ độ ảnh) nằm tại at (toạ độ canvas), xoay ang độ (dương = mở ra ngoài), lật gương"""
    px, py = pivot
    if mirror: im = im.transpose(Image.FLIP_LEFT_RIGHT); px = im.width - px; ang = -ang
    big = Image.new('RGBA', (im.width * 3, im.height * 3)); big.alpha_composite(im, (im.width, im.height))
    c = (im.width + px, im.height + py)
    r = big.rotate(ang, center=c, resample=Image.BICUBIC)
    canvas.alpha_composite(r, (int(round(at[0] - c[0])), int(round(at[1] - c[1]))))
def ct_comp(i, open_deg=0.0, pad=1.0):
    R = J['ct'][str(i)]; core = L(R['core']['img']); wing = L(R['wing']['img']); arm = L(R['arm']['img'])
    Wc = int(core.width + 2 * (wing.width + arm.width) * pad); Hc = int(core.height * 1.35)
    cv = Image.new('RGBA', (Wc, Hc)); ox = (Wc - core.width) / 2; oy = core.height * .12
    an = lambda p, mir: (ox + (core.width - p[0] if mir else p[0]), oy + p[1])
    for z in R['z']:
        if z == 'core': cv.alpha_composite(core, (int(ox), int(oy)))
        elif z == 'wing_r':
            for mir in (False, True): place(cv, wing, R['wing']['pivot'], an(R['wing']['anchor'], mir), -open_deg, mir)
        elif z == 'arm_r':
            for mir in (False, True): place(cv, arm, R['arm']['pivot'], an(R['arm']['anchor'], mir), 0, mir)
    if i == 4:
        for d in R.get('drones', []):
            im = L(d['img']); x = ox + core.width / 2 + d['off'][0] * core.height * 1.3; y = oy + core.height / 2 + d['off'][1] * core.height * 1.3
            cv.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    return cv.crop(cv.getbbox())
def boss_comp(b, open_deg=0.0):
    R = J['boss'][b]; core = L(R['core']['img'][0]); wing = L(R['wing']['img'])
    Wc = core.width + 2 * wing.width + 40; Hc = core.height + 40
    cv = Image.new('RGBA', (Wc, Hc)); ox = (Wc - core.width) / 2; oy = 20
    an = lambda p, mir: (ox + (core.width - p[0] if mir else p[0]), oy + p[1])
    for z in R['z']:
        if z == 'core': cv.alpha_composite(core, (int(ox), int(oy)))
        else:
            for mir in (False, True): place(cv, wing, R['wing']['pivot'], an(R['wing']['anchor'], mir), -open_deg, mir)
    return cv.crop(cv.getbbox())
if FULL:
    os.makedirs(FULL, exist_ok=True)
    for i in range(1, 8):
        im = ct_comp(i); im.thumbnail((512, 512), Image.LANCZOS); im.save(os.path.join(FULL, 'ct%d_rig_full.webp' % i), 'WEBP', quality=88)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
tiles = [('CT%d' % i, ct_comp(i, OPEN)) for i in range(1, 8)] + [(b, boss_comp(b, OPEN)) for b in J['boss']]
TW, TH = 300, 380; cols = 6; rows = (len(tiles) + cols - 1) // cols
sh = Image.new('RGB', (cols * TW, rows * (TH + 30)), (14, 20, 34)); d = ImageDraw.Draw(sh)
for k, (n, im) in enumerate(tiles):
    x, y = (k % cols) * TW, (k // cols) * (TH + 30); t = im.copy(); t.thumbnail((TW - 10, TH - 10), Image.LANCZOS)
    sh.paste(t, (x + (TW - t.width) // 2, y + (TH - t.height) // 2), t); d.text((x + 8, y + TH + 4), n, font=F, fill=(230, 236, 245))
sh.save(OUT, quality=88); print(OUT, sh.size)
