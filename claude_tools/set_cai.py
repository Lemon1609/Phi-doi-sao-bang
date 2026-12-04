# Lắp bộ ảnh 1 Set (đã chuẩn hóa bằng `BIG=1 set_cat.py`) vào đúng khe ảnh của game — dùng lại cho các Set sau
#  python3 claude_tools/set_cai.py <thư mục BIG> <tàu N (1-based)> <id giáp> <id tên lửa> <id tàu con> [màu1 màu2]
#  vd: python3 claude_tools/set_cai.py /home/claude/set06_big 1 reactive monarch12_m lance36 '#00f0ff' '#ff2ae6'
#  4 bậc ảnh → 6 khung game: Thường=t1 · Lục=t2 · Lam=t3 · Tím=t4 · Tím+5=t4 sáng ×1,08 · SS=t4 sáng ×1,15 ; thân Bạo Tẩu = sáng ×1,22
#  Ghi: src/ship309/tauN_<khung>[_bt].png · src/evo21img/tauN_dan_<bậc>, tl_<tl>_0..3, wg_<tc>_0..3 + b0..3 · src/icon309/<giáp|tl>.png
#       ảnh phụ cũ (vệt tên lửa tr0..3, nổ ex0/1, wing/hit tàu con, cánh / sóng kỹ năng tàu) nhuộm lại theo 2 màu bộ.
#  Sao lưu mọi tệp bị ghi đè vào /home/claude/bk_set_<N>/ (lần đầu).
import sys, os, shutil, math
import numpy as np
from PIL import Image, ImageEnhance
B, N, ARM, MIS, POD = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
C1 = sys.argv[6] if len(sys.argv) > 6 else '#00f0ff'; C2 = sys.argv[7] if len(sys.argv) > 7 else '#ff2ae6'
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/src/'; BK = '/home/claude/bk_set_%d/' % N; os.makedirs(BK, exist_ok=True)
def bk(p):
    q = BK + p.replace('/', '__')
    if os.path.exists(R + p) and not os.path.exists(q): shutil.copy(R + p, q)
def ld(n): return Image.open(os.path.join(B, n + '.webp')).convert('RGBA')
def bright(im, k):
    a = im.split()[3]; rgb = ImageEnhance.Brightness(im.convert('RGB')).enhance(k); out = rgb.convert('RGBA'); out.putalpha(a); return out
def area(im):
    b = im.split()[3].point(lambda v: 255 if v > 20 else 0).getbbox(); return math.sqrt((b[2] - b[0]) * (b[3] - b[1])), b
def put(im, p, q=None):
    bk(p); os.makedirs(os.path.dirname(R + p), exist_ok=True)
    if p.endswith('.webp'): im.save(R + p, quality=q or 92, method=6)
    else: im.save(R + p)
def hx(c): c = c.lstrip('#'); return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
def tint(im):
    """nhuộm lại theo độ sáng: tối → tím than · giữa → màu 2 · sáng → màu 1 · đỉnh → trắng (giữ alpha)"""
    a = np.array(im.convert('RGBA')).astype(np.float32); L = (a[..., :3].mean(2) / 255) ** 1.8
    st = [(0, hx('#2a0a5e')), (.30, hx(C2)), (.62, hx(C1)), (.92, hx(C1) * .5 + 127), (1, np.array([255, 255, 255], np.float32))]
    out = np.zeros_like(a[..., :3])
    for (t0, c0), (t1, c1) in zip(st, st[1:]):
        m = (L >= t0) & (L <= t1); u = ((L - t0) / (t1 - t0))[..., None]; out[m] = (c0 + (c1 - c0) * u)[m]
    return Image.fromarray(np.dstack([out, a[..., 3]]).clip(0, 255).astype(np.uint8), 'RGBA')
log = []
# 1) chiến cơ 6 khung + Bạo Tẩu — chung 1 hệ số: Tím (t4) khớp cỡ Tím cũ (căn(rộng×cao) đo trên ảnh cũ)
F = [ld('fighter_t%d' % t) for t in (1, 2, 3, 4)]
old = Image.open(R + 'ship309/tau%d_tim.png' % N).convert('RGBA') if os.path.exists(BK + ('ship309/tau%d_tim.png' % N).replace('/', '__')) is False and os.path.exists(R + 'ship309/tau%d_tim.png' % N) else None
if os.path.exists(BK + ('ship309/tau%d_tim.png' % N).replace('/', '__')): old = Image.open(BK + ('ship309/tau%d_tim.png' % N).replace('/', '__')).convert('RGBA')
tgt = area(old)[0] if old else 454
k = tgt / area(F[3])[0]
_b = area(F[3])[1]; k = min(k, 500 / max(_b[2] - _b[0], _b[3] - _b[1]))  # bậc 4 không tràn khung 512
def fit512(im):
    s = round(im.width * k); im2 = im.resize((s, s), Image.LANCZOS); can = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); can.paste(im2, ((512 - s) // 2, (512 - s) // 2), im2); return can
K6 = [('thuong', F[0], 1), ('luc', F[1], 1), ('lam', F[2], 1), ('tim', F[3], 1), ('tim5', F[3], 1.08), ('ss', F[3], 1.15)]
for nm, im, br in K6:
    a = fit512(im if br == 1 else bright(im, br)); put(a, 'ship309/tau%d_%s.png' % (N, nm)); put(bright(a, 1.22), 'ship309/tau%d_%s_bt.png' % (N, nm))
    log.append('tau%d_%s %d' % (N, nm, round(area(a)[0])))
# 2) đạn chính 4 bậc (cao 256, alpha = độ sáng)
for t, nm in enumerate(('thuong', 'luc', 'lam', 'tim'), 1): put(ld('bullet_main_t%d' % t), 'evo21img/tau%d_dan_%s.webp' % (N, nm))
# 3) tên lửa 4 bậc: cao tỉ lệ căn độ dài vẽ gốc (bậc 4 = 192)
H0 = [497, 650, 715, 805]
for t in range(4):
    im = ld('bullet_missile_t%d' % (t + 1)); h = round(192 * math.sqrt(H0[t] / H0[3])); im = im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
    put(im, 'evo21img/tl_%s_%d.webp' % (MIS, t))
for x in ['tr0', 'tr1', 'tr2', 'tr3', 'ex0', 'ex1']:
    p = 'evo21img/tl_%s_%s.webp' % (MIS, x)
    if os.path.exists(R + p): src = BK + p.replace('/', '__'); bk(p); put(tint(Image.open(src if os.path.exists(src) else R + p)), p)
# 4) tàu con 4 bậc (khung 256, bậc 4 khớp cỡ cũ) + đạn tàu con 4 bậc
W = [ld('wingman_t%d' % t) for t in (1, 2, 3, 4)]
op = BK + ('evo21img/wg_%s_3.webp' % POD).replace('/', '__'); oim = Image.open(op if os.path.exists(op) else R + 'evo21img/wg_%s_3.webp' % POD).convert('RGBA')
kw = area(oim)[0] / area(W[3])[0]
_b = area(W[3])[1]; kw = min(kw, 250 / max(_b[2] - _b[0], _b[3] - _b[1]))
for t in range(4):
    s = round(256 * kw); im = W[t].resize((s, s), Image.LANCZOS); can = Image.new('RGBA', (256, 256), (0, 0, 0, 0)); can.paste(im, ((256 - s) // 2, (256 - s) // 2), im)
    put(can, 'evo21img/wg_%s_%d.webp' % (POD, t))
HB = [128, 152, 176, 192]
for t in range(4):
    im = ld('bullet_wing_t%d' % (t + 1)); im = im.resize((max(1, round(im.width * HB[t] / im.height)), HB[t]), Image.LANCZOS); put(im, 'evo21img/wg_%s_b%d.webp' % (POD, t))
for x in ['hit', 'wing']:
    p = 'evo21img/wg_%s_%s.webp' % (POD, x)
    if os.path.exists(R + p): src = BK + p.replace('/', '__'); bk(p); put(tint(Image.open(src if os.path.exists(src) else R + p)), p)
# 5) icon giáp / tên lửa dùng chung mọi bậc (khung 512 như icon309)
for nm, idv in (('armor_icon', ARM), ('missile_icon', MIS)):
    im = ld(nm).resize((464, 464), Image.LANCZOS); can = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); can.alpha_composite(im, (24, 24)); put(can, 'icon309/%s.png' % idv)
# 6) cánh Bạo Tẩu / sóng kỹ năng của tàu: nhuộm lại theo màu bộ
for x in ['canh', 'song']:
    p = 'evo21img/tau%d_%s.webp' % (N, x)
    if os.path.exists(R + p): src = BK + p.replace('/', '__'); bk(p); put(tint(Image.open(src if os.path.exists(src) else R + p)), p)
print('\n'.join(log)); print('hệ số chiến cơ', round(k, 3), '· tàu con', round(kw, 3), '· sao lưu', BK)
