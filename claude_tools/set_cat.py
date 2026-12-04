# Chuẩn hóa bộ ảnh 1 Set (chiến cơ / tàu con 4 bậc, icon giáp + tên lửa, 2–3 bảng đạn 1×4) — dùng lại cho các Set sau
#  python3 claude_tools/set_cat.py <thư mục gốc> <tiền tố, vd set06> <thư mục ra>
#  Tệp vào (nền đen #000): <p>_fighter_t1..4.png · <p>_wingman_t1..4.png · <p>_armor_icon.png · <p>_missile_icon.png
#                          <p>_bullet_missile_sheet.png · <p>_bullet_wing_sheet.png · <p>_bullet_main_sheet.png (thiếu thì bỏ qua)
#  Ra (webp):  fighter_t1..4 (256²) · wingman_t1..4 (128²) · armor_icon / missile_icon (128²)   → tách nền đặc (flood-fill từ viền + viền mềm)
#              bullet_missile_t1..4 (cao 128, nền trong suốt, vẽ source-over)
#              bullet_wing_t1..4 / bullet_main_t1..4 (cao 128, alpha = độ sáng, RGB bỏ nhân trước → vẽ 'lighter' hoặc thường đều sạch)
#  Mọi bậc của 1 nhóm cắt chung 1 khung (hợp các bbox) → giữ đúng tỉ lệ lớn dần + tâm thẳng hàng giữa các bậc.
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
G, P, O = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(O, exist_ok=True)
THR = int(os.environ.get('THR', '16'))   # nền = max kênh ≤ THR nối với viền
FEA = float(os.environ.get('FEA', '1.5'))  # bề rộng viền mềm (px ảnh gốc)
def load(n):
    f = os.path.join(G, n); return np.array(Image.open(f).convert('RGB')) if os.path.exists(f) else None
def solid(a):
    """RGBA: nền đen nối viền → trong suốt; giữ mọi mảng tối nằm trong (giáp xám/tím đậm); viền mềm theo độ sáng"""
    mx = a.max(2); dark = mx <= THR
    lab, _ = ndi.label(dark); edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); edge = edge[edge > 0]
    bg = np.isin(lab, edge)
    # lòng khép kín đen tuyền (max kênh ≤ 7, > 0,25 % ảnh — vd trong vòng hào quang) cũng là nền; giáp xám / tím đậm sáng hơn nên giữ
    hl, hn = ndi.label((mx <= 7) & ~bg)
    if hn:
        ar = ndi.sum(np.ones_like(hl), hl, range(1, hn + 1)); big = [i + 1 for i, v in enumerate(ar) if v > mx.size * .0025]
        if big: bg |= ndi.binary_dilation(np.isin(hl, big), iterations=1) & (mx <= 22)
    fg = ~bg; fg = ndi.binary_opening(fg, iterations=1) | (fg & (mx > 60))   # bỏ hạt nhiễu 1 px ngoài nền
    al = fg.astype(np.float32) * 255
    d = ndi.distance_transform_edt(fg)
    m = fg & (d <= FEA)
    al[m] = np.clip((mx[m].astype(np.float32) - THR) / 36, .25, 1) * 255 * np.clip(d[m] / FEA, .45, 1)
    return np.dstack([a, al.astype(np.uint8)])
def glow(a):
    """RGBA từ ảnh ánh sáng: alpha = độ sáng (max kênh), RGB = màu / alpha (bỏ nhân trước), sàn nhiễu 10"""
    mx = a.max(2).astype(np.float32); al = np.clip((mx - 10) / (255 - 10), 0, 1)
    rgb = np.where(mx[..., None] > 0, a.astype(np.float32) * (255 / np.maximum(mx[..., None], 1)), 0)
    return np.dstack([rgb.clip(0, 255), al * 255]).astype(np.uint8)
def bbox(al, thr=8):
    ys, xs = np.where(al > thr); return [xs.min(), ys.min(), xs.max() + 1, ys.max() + 1]
def sq_box(boxes, pad):
    x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes); x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; s = max(x1 - x0, y1 - y0) * (1 + pad); return [cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2]
def crop_resize(rgba, box, size):
    im = Image.fromarray(rgba, 'RGBA'); x0, y0, x1, y1 = box; W, H = im.size
    can = Image.new('RGBA', (int(round(x1 - x0)), int(round(y1 - y0))), (0, 0, 0, 0))
    can.paste(im, (int(round(-x0)), int(round(-y0))))
    return can.resize(size, Image.LANCZOS)
def save(im, n, q=90):
    im.save(os.path.join(O, n + '.webp'), quality=q, method=6); return im.size
rep = {}
# 1) chiến cơ / tàu con 4 bậc — chung khung
BIG = os.environ.get('BIG') == '1'   # BIG=1: bản lớn để lắp vào khe game (chiến cơ 512 · tàu con 256 · đạn cao 256)
for grp, size in (('fighter', 512 if BIG else 256), ('wingman', 256 if BIG else 128)):
    L = [(t, load('%s_%s_t%d.png' % (P, grp, t))) for t in (1, 2, 3, 4)]; L = [(t, a) for t, a in L if a is not None]
    if not L: continue
    R = [(t, solid(a)) for t, a in L]; boxes = [bbox(r[..., 3]) for _, r in R]; box = sq_box(boxes, .04)
    for (t, r), b in zip(R, boxes):
        save(crop_resize(r, box, (size, size)), '%s_t%d' % (grp, t))
        rep['%s_t%d' % (grp, t)] = {'bbox_goc': [int(v) for v in b], 'rong_ti_le': round((b[2] - b[0]) / (box[2] - box[0]), 3)}
# 2) icon dùng chung mọi bậc
for n in ('armor_icon', 'missile_icon'):
    a = load('%s_%s.png' % (P, n))
    if a is None: continue
    r = solid(a); box = sq_box([bbox(r[..., 3])], .06); save(crop_resize(r, box, (512, 512) if BIG else (128, 128)), n); rep[n] = {'size': 128}
# 3) bảng đạn 1×4: cắt cột theo khe trống (chiếu độ sáng theo cột), mỗi ô cao 128
def cols4(a):
    pr = (a.max(2) > 24).sum(0); on = pr > 0; on = ndi.binary_closing(on, iterations=12)
    lab, n = ndi.label(on); sl = ndi.find_objects(lab); seg = sorted([(s[0].start, s[0].stop) for s in sl if s[0].stop - s[0].start > 20])
    if len(seg) > 4: seg = sorted(sorted(seg, key=lambda s: -(s[1] - s[0]))[:4])
    return seg
for kind, mode in (('missile', 'solid'), ('wing', 'glow'), ('main', 'glow')):
    a = load('%s_bullet_%s_sheet.png' % (P, kind))
    if a is None: rep['bullet_%s' % kind] = 'THIẾU ẢNH'; continue
    seg = cols4(a); rep['bullet_%s_cot' % kind] = seg
    for t, (x0, x1) in enumerate(seg[:4], 1):
        sub = a[:, max(0, x0 - 6):x1 + 6]; r = solid(sub) if mode == 'solid' else glow(sub)
        b = bbox(r[..., 3], 10); r = r[b[1]:b[3], b[0]:b[2]]
        HB = 256 if BIG else 128
        im = Image.fromarray(r, 'RGBA'); k = HB / im.height; im = im.resize((max(1, round(im.width * k)), HB), Image.LANCZOS)
        save(im, 'bullet_%s_t%d' % (kind, t)); rep['bullet_%s_t%d' % (kind, t)] = {'size': im.size, 'cao_goc': int(b[3] - b[1])}
json.dump(rep, open(os.path.join(O, 'cat.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(rep, ensure_ascii=False, indent=1))
