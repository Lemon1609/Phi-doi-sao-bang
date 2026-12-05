# Chuẩn hóa bộ ảnh 1 Bộ theo QUY CHUẨN XỬ LÝ ẢNH V3.0 (chủ dự án 05/12, Bộ #1 trở đi) — làm TRƯỚC khi scale
#  python3 claude_tools/set_cat2.py <thư mục gốc> <tiền tố, vd set01> <thư mục ra>
#  Tệp vào (nền đen #000): <p>_fighter_t1..4 · <p>_wingman_t1..4 · <p>_armor_icon · <p>_missile_icon
#                          <p>_bullet_missile · <p>_bullet_main · <p>_bullet_wing   (.png; chấp nhận cả đuôi _sheet)
#  Luật:
#   · sprite source-over (chiến cơ, tàu con, icon, tên lửa): tách nền = flood-fill #000 TỪ VIỀN NGOÀI VÀO (max kênh ≤ THR, nối viền);
#     KHÔNG đục mảng tối khép kín bên trong (giữ giáp tối màu); khử viền nhẹ 1–2 px (FEA) theo độ sáng.
#   · bảng đạn 1×4: cắt theo CỘT ĐEN TRỐNG thực tế (chiếu độ sáng theo cột), KHÔNG chia cứng width/4; >4 đoạn → gộp khe hẹp nhất.
#   · đạn chính / đạn tàu con: GIỮ NỀN ĐEN #000 (RGB, không alpha) → game vẽ globalCompositeOperation='lighter'.
#   · đạn tên lửa: tách nền như sprite (source-over).
#   · mọi ảnh auto-trim sát bounding box thực tế (không đệm), giữ độ phân giải gốc — scale làm ở bước lắp (set01_cai.py).
#  Ra: <ra>/<tên>.png + cat.json (bbox gốc, cỡ sau trim, tâm buồng lái của chiến cơ tính từ mép trên/trái của ảnh đã trim).
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
G, P, O = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(O, exist_ok=True)
THR = int(os.environ.get('THR', '16'))      # nền = max kênh ≤ THR nối viền
FEA = float(os.environ.get('FEA', '1.5'))   # khử viền mềm 1–2 px
GTHR = int(os.environ.get('GTHR', '14'))    # ngưỡng sáng để trim đạn lighter
def load(n):
    for suf in ('', '_sheet'):
        f = os.path.join(G, '%s_%s%s.png' % (P, n, suf))
        if os.path.exists(f): return np.array(Image.open(f).convert('RGB'))
    return None
def flood(a):
    """RGBA: chỉ nền đen nối viền ngoài → trong suốt; viền mềm FEA px theo độ sáng"""
    mx = a.max(2); dark = mx <= THR
    lab, _ = ndi.label(dark); edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); edge = edge[edge > 0]
    fg = ~np.isin(lab, edge)
    fg = ndi.binary_opening(fg, iterations=1) | (fg & (mx > 60))   # hạt nhiễu 1 px ngoài nền
    al = fg.astype(np.float32) * 255
    d = ndi.distance_transform_edt(fg); m = fg & (d <= FEA)
    al[m] = np.clip((mx[m].astype(np.float32) - THR) / 36, .25, 1) * 255 * np.clip(d[m] / FEA, .45, 1)
    return np.dstack([a, al.astype(np.uint8)])
def trim_rgba(r, thr=8):
    ys, xs = np.where(r[..., 3] > thr); b = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
    return r[b[1]:b[3], b[0]:b[2]], b
def trim_black(a):
    ys, xs = np.where(a.max(2) > GTHR); b = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
    out = a[b[1]:b[3], b[0]:b[2]].copy(); out[out.max(2) <= 6] = 0   # nền đen tuyền #000 (khử nhiễu nén)
    return out, b
def cockpit(r):
    """tâm buồng lái: vệt kính tối dài nhất trên cột giữa, trong nửa trên thân (trả (x, y) theo ảnh đã trim)"""
    h, w = r.shape[:2]; cx = w // 2; col = r[:, cx - 3:cx + 4]
    inside = col[..., 3].min(1) > 200; dk = col[..., :3].max(2).mean(1) < 120
    run = inside & dk; best = (0, 0, 0); s = None
    for y in range(int(h * .62)):
        if run[y] and s is None: s = y
        if (not run[y] or y == int(h * .62) - 1) and s is not None:
            if y - s > best[0]: best = (y - s, s, y)
            s = None
    if best[0] < 6: return [cx, round(h * .38)]
    return [cx, round((best[1] + best[2]) / 2)]
def segs(a):
    on = (a.max(2) > 24).sum(0) > 0
    lab, n = ndi.label(on); sl = ndi.find_objects(lab)
    seg = sorted([[s[0].start, s[0].stop] for s in sl if s[0].stop - s[0].start > 2])
    while len(seg) > 4:   # gộp khe hẹp nhất (đạn đôi / ba trong cùng 1 ô)
        gi = min(range(len(seg) - 1), key=lambda i: seg[i + 1][0] - seg[i][1]); seg[gi] = [seg[gi][0], seg[gi + 1][1]]; del seg[gi + 1]
    return seg
rep = {}
def save(arr, n, mode='RGBA'):
    Image.fromarray(arr, mode).save(os.path.join(O, n + '.png')); return list(arr.shape[1::-1])
for grp in ('fighter', 'wingman'):
    for t in (1, 2, 3, 4):
        a = load('%s_t%d' % (grp, t))
        if a is None: rep['%s_t%d' % (grp, t)] = 'THIẾU'; continue
        r, b = trim_rgba(flood(a)); n = '%s_t%d' % (grp, t); rep[n] = {'bbox_goc': b, 'co': save(r, n)}
        if grp == 'fighter': rep[n]['buong_lai'] = cockpit(r)
for n in ('armor_icon', 'missile_icon'):
    a = load(n)
    if a is None: rep[n] = 'THIẾU'; continue
    r, b = trim_rgba(flood(a)); rep[n] = {'bbox_goc': b, 'co': save(r, n)}
for kind in ('missile', 'main', 'wing'):
    a = load('bullet_' + kind)
    if a is None: rep['bullet_' + kind] = 'THIẾU'; continue
    sg = segs(a); rep['bullet_%s_cot' % kind] = sg
    for t, (x0, x1) in enumerate(sg[:4], 1):
        sub = a[:, x0:x1]; n = 'bullet_%s_t%d' % (kind, t)
        if kind == 'missile': r, b = trim_rgba(flood(sub)); rep[n] = {'co': save(r, n)}
        else: r, b = trim_black(sub); rep[n] = {'co': save(r, n, 'RGB'), 'nen': '#000 (lighter)'}
        rep[n]['x_goc'] = [int(x0 + b[0]), int(x0 + b[2])]
json.dump(rep, open(os.path.join(O, 'cat.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(rep, ensure_ascii=False))
