# Lắp Set #2 "Pháo Đài Thiết Giáp" (bản sao set01_cai.py: ô tàu 10 (0-based 9), giáp aegis9, tên lửa swarm9, tàu con gravity; nhuộm vàng–lục; BK riêng)
# (gốc) Lắp Bộ #1 "Đột Kích Tiên Phong" (đã cắt bằng set_cat2.py) vào khe ảnh game — theo QUY CHUẨN KÍCH THƯỚC V3.0 (chủ dự án 05/12)
#  python3 claude_tools/set01_cai.py <thư mục cắt> [tàu N=6] [giáp=orbital] [tên lửa=comet36] [tàu con=halo36]
#  Chiến cơ (cạnh lớn nhất, px logic game 480): T1 86 · T2 92 · T3 99 · T4 106 (T45 05/12; bản đầu 76/82/88/94) → đặt vào khung 512 với hệ số F (px game / px khung,
#    đo trong trận: khung 512 vẽ cao 129,7 px game → F = 0,2534; đổi bằng biến môi trường F=…), TÂM BUỒNG LÁI = tâm khung
#    → hitbox người chơi (player.x,y) nằm đúng lõi buồng lái ở mọi bậc. 6 khung game: Thường T1 · Lục T2 · Lam T3 · Tím T4 ·
#    Tím+5 T4 sáng ×1,08 · SS T4 sáng ×1,15; thân Bạo Tẩu = sáng ×1,22.
#  Tàu con / đạn / tên lửa: lưu ảnh ĐÃ TRIM (không khung đệm, cạnh dài ≤ 192) — cỡ vẽ do set01.js ép theo bảng px lúc chạy.
#  Đạn chính / đạn tàu con: nền đen #000 giữ nguyên (RGB) → vẽ 'lighter'. Tên lửa: nền trong suốt, vẽ source-over.
#  Icon kho (khung 512 như icon309): 'contain' trong lòng 84 % (đệm 8 % mỗi bên).
#  Ảnh phụ cũ (vệt / nổ tên lửa, hit / wing tàu con, cánh / sóng kỹ năng tàu) nhuộm lại đỏ–cam–vàng.
#  Sao lưu mọi tệp bị ghi đè: /home/claude/bk_set02/ (lần đầu).
import sys, os, shutil, json
import numpy as np
from PIL import Image, ImageEnhance
C = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
ARM = sys.argv[3] if len(sys.argv) > 3 else 'aegis9'; MIS = sys.argv[4] if len(sys.argv) > 4 else 'swarm9'; POD = sys.argv[5] if len(sys.argv) > 5 else 'gravity'
F = float(os.environ.get('F', '0.2534'))
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/src/'; BK = '/home/claude/bk_set02/'; os.makedirs(BK, exist_ok=True)
J = json.load(open(os.path.join(C, 'cat.json')))
SHIP_PX = [int(x) for x in os.environ.get('SHIP_PX', '86,92,99,106').split(',')]  # T45 chủ dự án 05/12: 76/82/88/94 ×1,128 → cân với các bộ cũ ~110
def bk(p):
    q = BK + p.replace('/', '__')
    if os.path.exists(R + p) and not os.path.exists(q): shutil.copy(R + p, q)
def src(p):
    q = BK + p.replace('/', '__'); return q if os.path.exists(q) else R + p
def ld(n): return Image.open(os.path.join(C, n + '.png'))
def put(im, p, q=92):
    bk(p); os.makedirs(os.path.dirname(R + p), exist_ok=True)
    if p.endswith('.webp'): im.save(R + p, quality=q, method=6)
    else: im.save(R + p)
def bright(im, k):
    a = im.split()[3]; out = ImageEnhance.Brightness(im.convert('RGB')).enhance(k).convert('RGBA'); out.putalpha(a); return out
def cap(im, m=192):
    k = min(1, m / max(im.size)); return im if k == 1 else im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
def hx(c): c = c.lstrip('#'); return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
def tint(im):
    """nhuộm theo độ sáng: tối → lục thẫm · giữa → lục #16a34a · sáng → vàng #f5b301 · đỉnh → trắng (giữ alpha)"""
    a = np.array(im.convert('RGBA')).astype(np.float32); L = (a[..., :3].mean(2) / 255) ** 1.8
    st = [(0, hx('#06260f')), (.30, hx('#16a34a')), (.62, hx('#f5b301')), (.92, hx('#ffe58a')), (1, np.array([255, 255, 255], np.float32))]
    out = np.zeros_like(a[..., :3])
    for (t0, c0), (t1, c1) in zip(st, st[1:]):
        m = (L >= t0) & (L <= t1); u = ((L - t0) / (t1 - t0))[..., None]; out[m] = (c0 + (c1 - c0) * u)[m]
    return Image.fromarray(np.dstack([out, a[..., 3]]).clip(0, 255).astype(np.uint8), 'RGBA')
log = []
# 1) chiến cơ: cạnh lớn nhất theo bảng px, buồng lái ở tâm khung 512
def frame(t):
    im = ld('fighter_t%d' % t).convert('RGBA'); cx, cy = J['fighter_t%d' % t]['buong_lai']
    if os.environ.get('CK%d' % t): cx, cy = [float(v) for v in os.environ['CK%d' % t].split(',')]
    s = SHIP_PX[t - 1] / F / max(im.size); w, h = round(im.width * s), round(im.height * s)
    im2 = im.resize((w, h), Image.LANCZOS); can = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
    x0, y0 = round(256 - cx * s), round(256 - cy * s)
    # T45: cỡ lớn có thể tràn khung 512 (buồng lái ở 31 % chiều cao) → dịch ảnh ít nhất có thể, ghi độ lệch buồng lái so với hitbox
    x1, y1 = min(max(x0, 0), 512 - w), min(max(y0, 0), 512 - h); dx, dy = (x1 - x0) * F, (y1 - y0) * F; x0, y0 = x1, y1
    if dx or dy: log.append('  T%d buồng lái lệch hitbox %.1f, %.1f px game (ảnh dịch để vừa khung 512)' % (t, dx, dy))
    assert x0 >= 0 and y0 >= 0 and x0 + w <= 512 and y0 + h <= 512, ('tràn khung', t, x0, y0, w, h)
    can.paste(im2, (x0, y0), im2); log.append('T%d %dx%d px khung → %.1f×%.1f px game · buồng lái (256,256)' % (t, w, h, w * F, h * F)); return can
FR = {t: frame(t) for t in (1, 2, 3, 4)}
for nm, t, br in [('thuong', 1, 1), ('luc', 2, 1), ('lam', 3, 1), ('tim', 4, 1), ('tim5', 4, 1.08), ('ss', 4, 1.15)]:
    a = FR[t] if br == 1 else bright(FR[t], br); put(a, 'ship309/tau%d_%s.png' % (N, nm)); put(bright(a, 1.22), 'ship309/tau%d_%s_bt.png' % (N, nm))
# 2) đạn chính 4 bậc — nền đen giữ nguyên, RGB
for t, nm in enumerate(('thuong', 'luc', 'lam', 'tim'), 1): put(cap(ld('bullet_main_t%d' % t).convert('RGB')), 'evo21img/tau%d_dan_%s.webp' % (N, nm), 95)
# 3) tên lửa 4 bậc — trim, trong suốt
for t in range(4): put(cap(ld('bullet_missile_t%d' % (t + 1)).convert('RGBA')), 'evo21img/tl_%s_%d.webp' % (MIS, t))
for x in ['tr0', 'tr1', 'tr2', 'tr3', 'ex0', 'ex1']:
    p = 'evo21img/tl_%s_%s.webp' % (MIS, x)
    if os.path.exists(R + p): s0 = src(p); bk(p); put(tint(Image.open(s0)), p)
# 4) tàu con 4 bậc (trim) + đạn tàu con 4 bậc (nền đen)
for t in range(4):
    put(cap(ld('wingman_t%d' % (t + 1)).convert('RGBA')), 'evo21img/wg_%s_%d.webp' % (POD, t))
    put(cap(ld('bullet_wing_t%d' % (t + 1)).convert('RGB')), 'evo21img/wg_%s_b%d.webp' % (POD, t), 95)
for x in ['hit', 'wing']:
    p = 'evo21img/wg_%s_%s.webp' % (POD, x)
    if os.path.exists(R + p): s0 = src(p); bk(p); put(tint(Image.open(s0)), p)
# 5) icon kho: contain trong 84 % khung 512 (đệm 8 %)
for nm, idv in (('armor_icon', ARM), ('missile_icon', MIS)):
    im = ld(nm).convert('RGBA'); k = 430 / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    can = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); can.alpha_composite(im, ((512 - im.width) // 2, (512 - im.height) // 2)); put(can, 'icon309/%s.png' % idv)
# 6) cánh Bạo Tẩu ảnh cũ / sóng kỹ năng của tàu: nhuộm đỏ–cam–vàng (cánh mới do OVERDRIVE_WINGS[1] vẽ)
for x in ['canh', 'song']:
    p = 'evo21img/tau%d_%s.webp' % (N, x)
    if os.path.exists(R + p): s0 = src(p); bk(p); put(tint(Image.open(s0)), p)
print('\n'.join(log)); print('F =', F, '· sao lưu', BK)
