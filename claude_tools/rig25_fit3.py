#!/usr/bin/env python3
"""V2.5-Rig v3 · căn khớp theo ĐIỂM MỐC + bóng (thay rig25_fit.py).
 Đối chiếu: 7 CT ↔ src/evo21img/ct{i}_r3.webp (ô 512) · 4 boss GPT ↔ src/boss82/{id}/phase1.png (khung 768).
 Khác bản v2:
  · lõi KHÔNG khóa theo đầu–chân: k / ox / oy tự do, khởi đầu theo tâm lõi + bề ngang dải vai–hông (32–62 % chiều cao bóng giữa).
  · điểm = IoU bóng mịn (cạnh mềm) − sai màu − phạt lệch BBOX (rộng / cao / mép trái-phải / đỉnh-đáy) so với ảnh gốc
    → mép ngoài cánh (x_max) phải trùng ảnh gốc, không còn "óp ngang".
  · cánh / tay có thêm tỉ lệ dọc `sy` (0,85–1,2 × bề ngang) để kéo dãn phần gốc nằm dưới lõi; KHÔNG kéo lùi cánh (bỏ TUCK).
  · nhiều điểm khởi đầu + dò thu hẹp bước 7 vòng, đánh giá cuối ở cỡ thật 512 / 768.
 Ghi mecha_rigs.json: core.fit2, wing|arm .anchor .sc .sy .rest, drone CT4 (toạ độ ct4_r3), boss hinge / openDeg / slide / slideX,
 J['fit3'][tên] = {iou, w_pct, h_pct}.
 python3 claude_tools/rig25_fit3.py src/rig25 <thư mục ảnh đối chiếu> [ct1,…,u_anh,…]"""
import sys, os, json, math, copy, itertools
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
D, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else None
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = json.load(open(os.path.join(D, 'mecha_rigs.json')))
L = lambda n: Image.open(os.path.join(D, n + '.webp')).convert('RGBA')
G = 256

def affine(im, M, size):
    A = np.array([[M[0][0], M[0][1], M[0][2]], [M[1][0], M[1][1], M[1][2]], [0, 0, 1]], float); Ai = np.linalg.inv(A)
    t = im.transform((size, size), Image.AFFINE, (Ai[0][0], Ai[0][1], Ai[0][2], Ai[1][0], Ai[1][1], Ai[1][2]), resample=Image.BILINEAR)
    return np.asarray(t, np.float32) / 255.
def over(dst, src):
    a = src[..., 3:4]; dst[..., :3] = src[..., :3] * a + dst[..., :3] * (1 - a); dst[..., 3:4] = a + dst[..., 3:4] * (1 - a)
def mat(tx, ty, ang=0., sx=1., sy=1.):
    c, s = math.cos(ang), math.sin(ang); return [[c * sx, -s * sy, tx], [s * sx, c * sy, ty]]
def mul(A, B):
    A3 = np.vstack([np.array(A), [0, 0, 1]]); B3 = np.vstack([np.array(B), [0, 0, 1]]); return (A3 @ B3)[:2].tolist()
def piece_M(P, p, base, side, Wc, open_ang=0., slide=0.):
    """= rig25.js piece(): translate(ax,ay) · [gương] · rotate(-rest) · [mở quanh khớp] · drawImage(-pivot, w·sc, h·sc·sy)"""
    ax = p['ax'] + slide if side > 0 else Wc - p['ax'] - slide
    M = mul(base, mat(ax, p['ay']))
    if side < 0: M = mul(M, [[-1, 0, 0], [0, 1, 0]])
    M = mul(M, mat(0, 0, -math.radians(p['rest'])))
    kx = p['sc']; ky = p['sc'] * p.get('sy', 1.); px, py = P['pivot']
    if open_ang:
        hx, hy = P.get('hinge', P['pivot'])
        M = mul(M, mat((hx - px) * kx, (hy - py) * ky)); M = mul(M, mat(0, 0, -open_ang)); M = mul(M, mat(-(hx - px) * kx, -(hy - py) * ky))
    return mul(M, mat(-px * kx, -py * ky, 0, kx, ky))
def render(R, I, prm, size, cell, open_ang=0., slide=0.):
    f = size / cell; c = prm['core']; base = mat(c['ox'] * f, c['oy'] * f, 0, c['k'] * f, c['k'] * f)
    cv = np.zeros((size, size, 4), np.float32); Wc = R['core']['w']
    for z in R['z']:
        if z == 'core': over(cv, affine(I['core'], mul(base, mat(0, 0, 0, Wc / I['core'].width, R['core']['h'] / I['core'].height)), size))
        elif z in ('wing_r', 'arm_r'):
            key = 'wing' if z == 'wing_r' else 'arm'; P = R[key]
            for sd in (1, -1):
                M = piece_M(P, prm[key], base, sd, Wc, open_ang if key == 'wing' else 0., slide if key == 'wing' else 0.)
                over(cv, affine(I[key], mul(M, mat(0, 0, 0, P['w'] / I[key].width, P['h'] / I[key].height)), size))
    for d in prm.get('drones', []):
        im = I[d['img']]; over(cv, affine(im, mul(base, mat(d['cx'] - d['dw'] / 2, d['cy'] - d['dh'] / 2, 0, d['dw'] / im.width, d['dh'] / im.height)), size))
    return cv
def shape(m, r):
    """DÁNG: đóng khe hở r px rồi lấp lỗ (khe nối giữa các tấm giáp vẽ sẵn trong tranh gốc không tính là lệch dáng)"""
    if r: m = ndimage.binary_closing(np.pad(m, r + 1), iterations=r)[r + 1:-r - 1, r + 1:-r - 1]
    return ndimage.binary_fill_holes(m)
def bbox(a):
    ys, xs = np.where(a); return (xs.min(), xs.max() + 1, ys.min(), ys.max() + 1) if len(xs) else (0, 1, 0, 1)
class Ref:
    def __init__(s, rgba):
        s.c = rgba; s.a = shape(rgba[..., 3] > .5, 1); s.soft = ndimage.gaussian_filter(s.a.astype(np.float32), 1.2); s.bb = bbox(s.a)
        s.w = s.bb[1] - s.bb[0]; s.h = s.bb[3] - s.bb[2]
def score(cv, ref, wb=1.):
    a = shape(cv[..., 3] > .5, 1); soft = ndimage.gaussian_filter(a.astype(np.float32), 1.2)   # bóng đã lấp lỗ: so DÁNG, không phạt khe trong của tranh
    sio = np.minimum(soft, ref.soft).sum() / max(1e-6, np.maximum(soft, ref.soft).sum())   # IoU mịn (chịu được lệch 1 px)
    inter = a & ref.a; iou = inter.sum() / max(1, (a | ref.a).sum()); ci = inter & (cv[..., 3] > .5) & (ref.c[..., 3] > .5)
    cd = np.abs(cv[..., :3][ci] - ref.c[..., :3][ci]).mean() if ci.any() else 1
    b = bbox(a); W, H = ref.w, ref.h
    pen = (abs(b[0] - ref.bb[0]) + abs(b[1] - ref.bb[1])) / W + (abs(b[2] - ref.bb[2]) + abs(b[3] - ref.bb[3])) / H   # mép trái/phải/đỉnh/đáy
    return sio - .25 * cd - .9 * wb * pen, iou
STEP = {'k': .05, 'ox': 14, 'oy': 14, 'ax': 18, 'ay': 18, 'sc': .1, 'sy': .07, 'rest': 8}
LIM = {'sc': (.6, 2.2), 'sy': (float(os.environ.get('SYMIN', .85)), float(os.environ.get('SYMAX', 1.2))), 'rest': (-45, 45)}
def fit(R, I, prm, ref, cell, keys, rounds=6, wb=1.):
    best, iou = score(render(R, I, prm, G, cell), ref, wb)
    for r in range(rounds):
        for (grp, key) in keys:
            st = STEP[key] * (.6 ** r)
            for _ in range(8):
                moved = False
                for sgn in (1, -1):
                    v0 = prm[grp][key]; v = v0 + sgn * st * (v0 if key == 'k' else 1)
                    if key in LIM and not (LIM[key][0] <= v <= LIM[key][1]): continue
                    prm[grp][key] = v; s, i2 = score(render(R, I, prm, G, cell), ref, wb)
                    if s > best + 1e-5: best, iou = s, i2; moved = True; break
                    prm[grp][key] = v0
                if not moved: break
    return best, iou
def multistart(R, I, prm, ref, cell, grp, grid):
    base = copy.deepcopy(prm); cands = []
    for vals in itertools.product(*grid.values()):
        q = copy.deepcopy(base); g = dict(zip(grid.keys(), vals))
        for k, v in g.items():
            if k in ('dx', 'dy'): q[grp]['ax' if k == 'dx' else 'ay'] += v
            else: q[grp][k] = v
        cands.append((score(render(R, I, q, G, cell), ref)[0], q))
    cands.sort(key=lambda t: -t[0]); best = None
    for _, q in cands[:4]:
        s, _ = fit(R, I, q, ref, cell, [(grp, k) for k in ('ax', 'ay', 'sc', 'sy', 'rest')], 3)
        if best is None or s > best[0]: best = (s, q)
    return best[1]
def core_init(core_im, Wc, Hc, ref_rgba, cell):
    """khởi đầu lõi theo TÂM lõi + bề ngang dải vai–hông: dải 32–62 % chiều cao phần đặc cột giữa"""
    ca = np.asarray(core_im)[..., 3] > 100; ch, cw = ca.shape
    ys = np.where(ca[:, int(cw * .44):int(cw * .56) + 1].any(1))[0]; t0, b0 = ys.min(), ys.max() + 1
    rows = slice(int(t0 + (b0 - t0) * .32), int(t0 + (b0 - t0) * .62)); cols = np.where(ca[rows].any(0))[0]
    cwid = (cols.max() - cols.min() + 1) / cw * Wc; ccy = (t0 + b0) / 2 / ch * Hc
    ra = ref_rgba[..., 3] > 100; rh, rw = ra.shape; xs = np.where(ra.any(0))[0]; cx = (xs.min() + xs.max() + 1) / 2
    ys2 = np.where(ra[:, int(cx - rw * .05):int(cx + rw * .05) + 1].any(1))[0]; t1, b1 = ys2.min(), ys2.max() + 1
    # bề ngang thân ở cùng dải (chỉ lấy khối liền quanh cột giữa, bỏ cánh)
    r0, r1 = int(t1 + (b1 - t1) * .32), int(t1 + (b1 - t1) * .62); wl = []
    for y in range(r0, r1, 2):
        row = ra[y]; c = int(cx)
        if not row[c]: continue
        l = c; rr = c
        while l > 0 and row[l - 1]: l -= 1
        while rr < rw - 1 and row[rr + 1]: rr += 1
        wl.append(rr - l + 1)
    rwid = np.percentile(wl, 25) / rw * cell if wl else cwid
    k_h = (b1 - t1) / rh * cell / ((b0 - t0) / ch * Hc); k_w = rwid / cwid
    k = math.exp((math.log(k_h) + math.log(max(.5 * k_h, min(1.6 * k_h, k_w)))) / 2)   # trung bình nhân cao–ngang (vai rộng thì không lấy hào quang)
    return {'k': k, 'ox': cx / rw * cell - Wc / 2 * k, 'oy': (t1 + b1) / 2 / rh * cell - ccy * k}
def overlay(cv, ref, path):
    toimg = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), 'RGBA')
    bg = lambda im: Image.alpha_composite(Image.new('RGBA', im.size, (12, 18, 32, 255)), im).convert('RGB')
    A, B = toimg(ref), toimg(cv); a = ref[..., 3] > .5; b = cv[..., 3] > .5
    m = np.zeros(a.shape + (3,), np.uint8) + np.array([12, 18, 32], np.uint8); m[a & b] = (220, 224, 232); m[a & ~b] = (255, 50, 50); m[b & ~a] = (60, 140, 255)
    W = A.width; sh = Image.new('RGB', (W * 3, W)); sh.paste(bg(A), (0, 0)); sh.paste(bg(B), (W, 0)); sh.paste(Image.fromarray(m), (2 * W, 0)); sh.save(path, quality=88)
def measure(cv, ref):
    a0 = cv[..., 3] > .5; b0 = ref[..., 3] > .5; r = max(2, round(a0.shape[0] / 170)); a = shape(a0, r); b = shape(b0, r)   # 3 px ở ô 512 · 4–5 px ở khung 768
    iou = (a & b).sum() / max(1, (a | b).sum()); raw = (a0 & b0).sum() / max(1, (a0 | b0).sum()); ba, bb_ = bbox(a), bbox(b)
    return {'iou': round(float(iou), 3), 'iou_tho': round(float(raw), 3), 'w_pct': round(float((ba[1] - ba[0]) / (bb_[1] - bb_[0]) * 100), 1), 'h_pct': round(float((ba[3] - ba[2]) / (bb_[3] - bb_[2]) * 100), 1)}
def load_prm(R, kind):
    c = R['core']; F = c['fit2']; cell = 512 if kind == 'ct' else 768
    prm = {'core': {'k': F['k'] * cell, 'ox': F['ox'] * cell, 'oy': F['oy'] * cell}}
    for k in ('wing', 'arm'):
        if k in R: P = R[k]; prm[k] = {'ax': P['anchor'][0], 'ay': P['anchor'][1], 'sc': P.get('sc', 1.), 'sy': P.get('sy', 1.), 'rest': P.get('rest', 0.)}
    return prm
LOG = J.get('fit3', {})
for name in ['ct%d' % i for i in range(1, 8)] + ['u_anh', 'bang_gia', 'loi_duc', 'tinh_van']:
    if ONLY and name not in ONLY: continue
    kind = 'ct' if name.startswith('ct') else 'boss'; R = J['ct'][name[2:]] if kind == 'ct' else J['boss'][name]; cell = 512 if kind == 'ct' else 768
    rp = os.path.join(ROOT, 'src/evo21img/%s_r3.webp' % name) if kind == 'ct' else os.path.join(ROOT, 'src/boss82/%s/phase1.png' % name)
    refimg = Image.open(rp).convert('RGBA'); ref = Ref(np.asarray(refimg.resize((G, G), Image.LANCZOS), np.float32) / 255.)
    reff = np.asarray(refimg, np.float32) / 255.
    I = {'core': L(R['core']['img'] if kind == 'ct' else R['core']['img'][0]), 'wing': L(R['wing']['img'])}
    if kind == 'ct': I['arm'] = L(R['arm']['img'])
    prev = load_prm(R, kind); before = measure(render(R, I, prev, cell, cell), reff)
    grps = ('wing', 'arm') if kind == 'ct' else ('wing',)
    cands = []
    for init in ('prev', 'core'):
        prm = copy.deepcopy(prev)
        if init == 'core': prm['core'] = core_init(I['core'], R['core']['w'], R['core']['h'], np.asarray(refimg), cell)
        fit(R, I, prm, ref, cell, [('core', 'k'), ('core', 'ox'), ('core', 'oy')], 3)
        prm = multistart(R, I, prm, ref, cell, 'wing', dict(rest=(-30, -15, 0, 15), sc=(prm['wing']['sc'] * .9, prm['wing']['sc'] * 1.2, prm['wing']['sc'] * 1.5), dx=(-20, 0, 25)))
        if kind == 'ct': prm = multistart(R, I, prm, ref, cell, 'arm', dict(rest=(-25, 0, 20), sc=(.8, .95, 1.1), dy=(-60, -20, 20), dx=(-30, 0, 20)))
        keys = [(g, k) for g in grps for k in ('ax', 'ay', 'sc', 'sy', 'rest')] + [('core', 'k'), ('core', 'ox'), ('core', 'oy')]
        s, _ = fit(R, I, prm, ref, cell, keys, 7)
        cands.append((s, prm))
    s, prm = max(cands, key=lambda t: t[0])
    if name == 'ct4':   # drone đúng toạ độ ct4_r3
        r3 = np.asarray(refimg); lab, n = ndimage.label(r3[..., 3] > 40); sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        body = sz.max(); cand = sorted([(sz[j], j + 1) for j in range(n) if 120 < sz[j] < body * .2], reverse=True)[:4]; sl = ndimage.find_objects(lab)
        c = prm['core']; prm['drones'] = []
        for q, (_, j) in enumerate(sorted(cand, key=lambda t: ((sl[t[1] - 1][1].start + sl[t[1] - 1][1].stop), (sl[t[1] - 1][0].start))) ):
            s_ = sl[j - 1]; x, y, w, h = (s_[1].start + s_[1].stop) / 2, (s_[0].start + s_[0].stop) / 2, s_[1].stop - s_[1].start, s_[0].stop - s_[0].start
            nm = 'ct4_drone%d' % q; I[nm] = L(nm); prm['drones'].append({'img': nm, 'cx': (x - c['ox']) / c['k'], 'cy': (y - c['oy']) / c['k'], 'dw': w / c['k'], 'dh': h / c['k']})
        R['drones'] = [dict(d, w=I[d['img']].width, h=I[d['img']].height, cx=round(d['cx'], 2), cy=round(d['cy'], 2), dw=round(d['dw'], 2), dh=round(d['dh'], 2)) for d in prm['drones']]
    cv = render(R, I, prm, cell, cell); m = measure(cv, reff); overlay(cv, reff, os.path.join(OUT, name + '.jpg'))
    c = prm['core']; R['core']['fit2'] = {'k': round(c['k'] / cell, 7), 'ox': round(c['ox'] / cell, 6), 'oy': round(c['oy'] / cell, 6)}
    for g in grps:
        p = prm[g]; R[g]['anchor'] = [round(p['ax'], 2), round(p['ay'], 2)]; R[g]['sc'] = round(p['sc'], 4); R[g]['sy'] = round(p['sy'], 4); R[g]['rest'] = round(p['rest'], 2)
    LOG[name] = m; print(name, 'trước', before, '→ sau', m, {g: {k: round(v, 2) for k, v in prm[g].items()} for g in ('core',) + grps}, flush=True)
J['fit3'] = LOG
json.dump(J, open(os.path.join(D, 'mecha_rigs.json'), 'w'), ensure_ascii=False, indent=1)
print('ghi', os.path.join(D, 'mecha_rigs.json'))
