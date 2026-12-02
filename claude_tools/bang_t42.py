# V3.0-A · ghép bảng duyệt T42 (Trước 85444e8 → Sau V3.0-A)
#  python3 claude_tools/bang_t42.py <trước> <sau> <thư mục đạn sau (dan_b*.png)> <ra.jpg> [t_v30a.json]
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
A, B, DAN, OUT = sys.argv[1:5]; TJ = sys.argv[5] if len(sys.argv) > 5 else None
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f1, f2, f3, f4 = ImageFont.truetype(FB, 30), ImageFont.truetype(FB, 19), ImageFont.truetype(FR, 15), ImageFont.truetype(FB, 15)
MA = json.load(open(A + '/t42.json')); MB = json.load(open(B + '/t42.json'))
K = 780 / 480
def crop(d, M, n, w, h, dy=0, cx=None, cy=None):
    p = d + '/' + n + '.png'
    if not os.path.exists(p): return Image.new('RGB', (w, h), (40, 0, 0))
    im = Image.open(p).convert('RGB'); m = M.get(n, {})
    x = (cx if cx is not None else m.get('x', 240) * K); y = (cy if cy is not None else m.get('y', 900) * K + dy)
    x0 = int(max(0, min(780 - w, x - w / 2))); y0 = int(max(0, min(1688 - h, y - h / 2)))
    return im.crop((x0, y0, x0 + w, y0 + h))
rows = []
def row(title, cells, sz):
    rows.append((title, cells, sz))
S = 300
row('1 · Biến hình Chiến Thần 8 · 0,15 / 0,35 / 0,72 s', [(crop(A, MA, 'tf_ct8_%03d' % t, 520, 520, -60), 'TRƯỚC %.2f s' % (t / 100)) for t in (15, 35, 72)] + [(crop(B, MB, 'tf_ct8_%03d' % t, 520, 520, -60), 'SAU %.2f s' % (t / 100)) for t in (15, 35, 72)], S)
row('2 · Biến hình Chiến Thần 6 · 0,15 / 0,35 / 0,72 s', [(crop(A, MA, 'tf_ct6_%03d' % t, 520, 520, -60), 'TRƯỚC %.2f s' % (t / 100)) for t in (15, 35, 72)] + [(crop(B, MB, 'tf_ct6_%03d' % t, 520, 520, -60), 'SAU %.2f s' % (t / 100)) for t in (15, 35, 72)], S)
row('3 · Robot CT8 · 3 mốc +0..+2 / +3..+9 / +10', [(crop(A, MA, 'tier_ct8_%d' % t, 520, 520, -40), 'TRƯỚC ' + ['+0', '+5', '+10'][t]) for t in (0, 1, 2)] + [(crop(B, MB, 'tier_ct8_%d' % t, 520, 520, -40), 'SAU ' + ['+0', '+5', '+10'][t]) for t in (0, 1, 2)], S)
row('4 · Chớp nòng + tia lửa trúng giáp boss (tàu 1 / tàu 7)', [(crop(A, MA, 'hit_t1', 640, 520, 0, 390, 300), 'TRƯỚC tàu 1'), (crop(A, MA, 'hit_t7', 640, 520, 0, 390, 300), 'TRƯỚC tàu 7'), (crop(B, MB, 'hit_t1', 640, 520, 0, 390, 300), 'SAU tàu 1'), (crop(B, MB, 'hit_t7', 640, 520, 0, 390, 300), 'SAU tàu 7')], 360)
row('5 · Khiên lục giác + Lôi Cầu Bộ 8 · Tàu 14 + tên lửa Bộ 8 · chấm hitbox', [(crop(A, MA, 'sh_bo8', 420, 420), 'TRƯỚC khiên'), (crop(B, MB, 'sh_bo8', 420, 420), 'SAU khiên + Lôi Cầu'), (crop(A, MA, 't14_bo8', 520, 620, -180), 'TRƯỚC tàu 14'), (crop(B, MB, 't14_bo8', 520, 620, -180), 'SAU tàu 14'), (crop(A, MA, 'hb_t1', 140, 140).resize((280, 280), Image.NEAREST), 'TRƯỚC chấm 4,5'), (crop(B, MB, 'hb_t1', 140, 140).resize((280, 280), Image.NEAREST), 'SAU chấm 3,0')], 250)
row('6 · Boss vào ải: 0,3 / 1,2 / 2,6 s (Trước: 8,2 s miễn sát thương → Sau ≤ 3,5 s)', [(Image.open(A + '/warn_%03d.png' % t).convert('RGB').crop((0, 0, 780, 900)), 'TRƯỚC %.1f s' % (t / 100)) for t in (30, 120, 260)] + [(Image.open(B + '/warn_%03d.png' % t).convert('RGB').crop((0, 0, 780, 900)), 'SAU %.1f s' % (t / 100)) for t in (30, 120, 260)], S)
row('7 · Nền 1 hệ PKC26 "2 vách" (ải 12 · 30 · 45 · 70 · 110 · 150 · 190) · hàng trên Trước, hàng dưới Sau', [(Image.open(A + '/bg_%03d.png' % s).convert('RGB').crop((0, 300, 780, 1500)), 'TRƯỚC ải %d' % s) for s in (12, 30, 45, 70, 110, 150, 190)] + [(Image.open(B + '/bg_%03d.png' % s).convert('RGB').crop((0, 300, 780, 1500)), 'SAU ải %d' % s) for s in (12, 30, 45, 70, 110, 150, 190)], 256)
sang = json.load(open(DAN + '/sang.json')) if os.path.exists(DAN + '/sang.json') else {}
old = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../audit_v26c/data/sang.json'))
cells = []
for md in ('thuong', 'ct'):
    for k in range(1, 9):
        n = 'dan_b%d_%s' % (k, md); s = sang.get(n, {}); o = old.get(n, {})
        p = DAN + '/' + n + '.png'; im = Image.open(p).convert('RGB').crop((0, 120, 780, 1500)) if os.path.exists(p) else Image.new('RGB', (780, 1380))
        cells.append((im, 'Bộ %d %s · L≥200 %.1f→%.1f %% · cháy %.1f→%.1f' % (k, 'T' if md == 'thuong' else 'CT', o.get('L>=200%', 0), s.get('L>=200%', 0), o.get('clip%', 0), s.get('clip%', 0))))
row('8 · Lưới đạn 8 Bộ SAU (hàng trên Thường, hàng dưới CT Bạo Tẩu) · đích L≥200 4,0–8,5 %, trắng cháy ≤ 2,0 %', cells, 228)
# dựng
W = 1960; pad = 12; out = []; y = 0
heads = []
for title, cells, sz in rows:
    cols = max(1, min(len(cells), (W - pad) // (sz + pad)))
    rws = (len(cells) + cols - 1) // cols; hh = 0
    tiles = []
    for im, lab in cells:
        k = sz / im.width; t = im.resize((sz, int(im.height * k)), Image.LANCZOS); tiles.append((t, lab)); hh = max(hh, t.height)
    heads.append((title, tiles, cols, rws, hh, sz))
H0 = 110 + sum(44 + r * (hh + 30 + pad) for _, _, _, r, hh, _ in heads) + 260
img = Image.new('RGB', (W, H0), (7, 11, 22)); d = ImageDraw.Draw(img)
d.text((pad, 14), 'T42 · V3.0-A Chặng 1 — VFX Master Atlas · cân bằng đạn 8 Bộ · gameplay · nền 2 vách (Trước 85444e8 → Sau)', font=f1, fill=(255, 213, 106))
d.text((pad, 58), 'Ảnh 390×844 DPR 2, tài khoản quản trị, boss ải 40 (máu ×40 để chụp). Không có APK. Chi tiết số đo: tests/t_v30a.py', font=f3, fill=(150, 190, 230))
y = 100
for title, tiles, cols, rws, hh, sz in heads:
    d.text((pad, y), title, font=f2, fill=(255, 255, 255)); y += 34
    for n, (t, lab) in enumerate(tiles):
        r, c = divmod(n, cols); x = pad + c * (sz + pad); yy = y + r * (hh + 30 + pad)
        img.paste(t, (x, yy)); d.rectangle([x, yy + hh, x + sz, yy + hh + 26], fill=(15, 26, 51))
        col = (255, 170, 120) if lab.startswith('TRƯỚC') else (120, 240, 170) if lab.startswith('SAU') else (190, 220, 255)
        d.text((x + 4, yy + hh + 5), lab[:int(sz / 7.6)], font=f4 if sz > 240 else f3, fill=col)
    y += rws * (hh + 30 + pad) + 10
# bảng số
txt = []
if TJ and os.path.exists(TJ):
    J = json.load(open(TJ)); info = J.get('info', {})
    for n, okk, det in J['kq']: txt.append(('ĐẠT ' if okk else 'TRƯỢT ') + n)
    t, s = info.get('truoc', {}), info.get('sau', {})
    def g(o, k, a): return (o.get(k, {}) or {}).get(a, {})
    if t and s:
        txt.append('MB %.2f → %.2f · lớp bọc VisualFX.draw %s → %s · SuperGame.drawShip %s → %s · SSSGame.draw %s → %s' % (t.get('mb', 0), s.get('mb', 0), g(t, 'ct8_robot_boss', 'depth').get('VisualFX.draw'), g(s, 'ct8_robot_boss', 'depth').get('VisualFX.draw'), g(t, 'tau1_boss', 'depth').get('SuperGame.drawShip'), g(s, 'tau1_boss', 'depth').get('SuperGame.drawShip'), g(t, 'ct8_robot_boss', 'depth').get('SSSGame.draw'), g(s, 'ct8_robot_boss', 'depth').get('SSSGame.draw')))
        for sc in ('ct8_robot_boss', 'tau1_boss'):
            a, b = g(t, sc, 'per_frame'), g(s, sc, 'per_frame')
            txt.append('%s mỗi khung · stroke %s → %s · arc %s → %s · fillRect %s → %s · drawImage %s → %s' % (sc, a.get('stroke'), b.get('stroke'), a.get('arc'), b.get('arc'), a.get('fillRect'), b.get('fillRect'), a.get('drawImage'), b.get('drawImage')))
for i, tline in enumerate(txt[:14]): d.text((pad, y + i * 19), tline[:230], font=f3, fill=(120, 240, 170) if tline.startswith('ĐẠT') else (255, 140, 120) if tline.startswith('TRƯỢT') else (220, 230, 255))
img = img.crop((0, 0, W, min(H0, y + 19 * min(14, len(txt)) + 20)))
img.save(OUT, quality=84); print(OUT, img.size)
