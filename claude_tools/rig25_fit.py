#!/usr/bin/env python3
"""V2.5-Rig · căn khớp rig theo ảnh gốc (KHÔNG đoán bằng bbox).
 Đối chiếu: 7 CT ↔ src/evo21img/ct{i}_r3.webp (ô 512) · 4 boss GPT ↔ src/boss82/{id}/phase1.png (khung 768).
 Tối ưu từng tham số (dò lưới thu hẹp dần) cho điểm = IoU bóng (alpha > .5) − 0,35 × sai màu trung bình trên phần giao.
   CT:   core {k, ox, oy} (lõi → ô)  ·  wing / arm {ax, ay, sc, rest}
   boss: core {k, ox, oy} (lõi → khung) · wing {ax, ay, sc, rest}
 Ghi vào mecha_rigs.json: core.fit2 = {k, ox, oy} (phân số của ô / khung), wing|arm .anchor .sc .rest, drone CT4 theo toạ độ ct4_r3,
 boss: wing.hinge (khớp trên-trong để mở), openDeg / slide / slideX.
 python3 claude_tools/rig25_fit.py src/rig25 <thư mục ảnh đối chiếu ra> [ct1,...,u_anh,...]"""
import sys, os, json, math
import numpy as np
from PIL import Image
from scipy import ndimage
D, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else None
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = json.load(open(os.path.join(D, 'mecha_rigs.json')))
NEN = J.get('nen', {'kc': 1, 'kb': 1})
L = lambda n: Image.open(os.path.join(D, n + '.webp')).convert('RGBA')
G = 256   # cỡ lưới so khớp
TUCK = 6  # px màn

def affine(im, M, size):
    """M: ma trận 2×3 ảnh → canvas (toạ độ canvas = M·[x,y,1]); trả RGBA float trên canvas size×size"""
    A = np.array([[M[0][0], M[0][1], M[0][2]], [M[1][0], M[1][1], M[1][2]], [0, 0, 1]], float)
    Ai = np.linalg.inv(A)
    t = im.transform((size, size), Image.AFFINE, (Ai[0][0], Ai[0][1], Ai[0][2], Ai[1][0], Ai[1][1], Ai[1][2]), resample=Image.BILINEAR)
    return np.asarray(t, np.float32) / 255.
def over(dst, src):
    a = src[..., 3:4]; dst[..., :3] = src[..., :3] * a + dst[..., :3] * (1 - a); dst[..., 3:4] = a + dst[..., 3:4] * (1 - a)
def mat(tx, ty, ang=0., sx=1., sy=1.):
    c, s = math.cos(ang), math.sin(ang); return [[c * sx, -s * sy, tx], [s * sx, c * sy, ty]]
def mul(A, B):
    A3 = np.vstack([np.array(A), [0, 0, 1]]); B3 = np.vstack([np.array(B), [0, 0, 1]]); return (A3 @ B3)[:2].tolist()
def piece_M(P, p, base, side, Wc, open_ang=0., slide=0.):
    """giống rig25.js piece(): translate(ax,ay) · [scale(-1,1)] · rotate(-rest) · [mở quanh khớp] · drawImage(-pivot·sc)"""
    ax = p['ax'] + slide if side > 0 else Wc - p['ax'] - slide
    M = mul(base, mat(ax, p['ay']))
    if side < 0: M = mul(M, [[-1, 0, 0], [0, 1, 0]])
    M = mul(M, mat(0, 0, -math.radians(p['rest'])))
    sc = p['sc']; px, py = P['pivot']
    if open_ang:
        hx, hy = P.get('hinge', P['pivot'])
        M = mul(M, mat((hx - px) * sc, (hy - py) * sc)); M = mul(M, mat(0, 0, -open_ang)); M = mul(M, mat(-(hx - px) * sc, -(hy - py) * sc))
    M = mul(M, mat(-px * sc, -py * sc, 0, sc, sc))
    return M
def render(kind, R, I, prm, size, cell, open_ang=0., slide=0.):
    """prm: core{k,ox,oy} theo px của ô gốc cell; vẽ ra canvas size"""
    f = size / cell; c = prm['core']; base = mat(c['ox'] * f, c['oy'] * f, 0, c['k'] * f, c['k'] * f)
    cv = np.zeros((size, size, 4), np.float32); Wc = R['core']['w']
    for z in R['z']:
        if z == 'core': over(cv, affine(I['core'], mul(base, mat(0, 0, 0, Wc / I['core'].width, R['core']['h'] / I['core'].height)), size))
        elif z in ('wing_r', 'arm_r'):
            key = 'wing' if z == 'wing_r' else 'arm'; P = R[key]
            for sd in (1, -1):
                M = piece_M(P, prm[key], base, sd, Wc, open_ang if key == 'wing' else 0., slide if key == 'wing' else 0.)
                M = mul(M, mat(0, 0, 0, P['w'] / I[key].width, P['h'] / I[key].height)); over(cv, affine(I[key], M, size))
    for d in prm.get('drones', []):
        im = I[d['img']]; M = mul(base, mat(d['cx'] - d['dw'] / 2, d['cy'] - d['dh'] / 2, 0, d['dw'] / im.width, d['dh'] / im.height)); over(cv, affine(im, M, size))
    return cv
def score(cv, ref):
    a = cv[..., 3] > .5; b = ref[..., 3] > .5; inter = a & b; u = (a | b).sum()
    iou = inter.sum() / max(1, u)
    cd = np.abs(cv[..., :3][inter] - ref[..., :3][inter]).mean() if inter.any() else 1
    return iou - .35 * cd, iou
def fit(kind, R, I, prm, ref, cell, keys, rounds=5):
    best, iou = score(render(kind, R, I, prm, G, cell), ref)
    steps = {'k': .06, 'ox': 18, 'oy': 18, 'ax': 22, 'ay': 22, 'sc': .12, 'rest': 10}
    lim = {'sc': (.7, 1.45), 'rest': (-40, 40)}
    for r in range(rounds):
        for (grp, key) in keys:
            st = steps[key] * (.55 ** r)
            for _ in range(6):
                moved = False
                for sgn in (1, -1):
                    v0 = prm[grp][key]; v = v0 + sgn * st * (v0 if key == 'k' else 1)
                    if key in lim and not (lim[key][0] <= v <= lim[key][1]): continue
                    prm[grp][key] = v; s, i2 = score(render(kind, R, I, prm, G, cell), ref)
                    if s > best + 1e-4: best, iou = s, i2; moved = True; break
                    prm[grp][key] = v0
                if not moved: break
    return best, iou
import copy, itertools
def multistart(kind, R, I, prm, ref, cell):
    """nhiều điểm khởi đầu cho cánh rồi tay (tránh kẹt cực trị cục bộ): chấm nhanh, lấy 3 điểm tốt nhất, khớp ngắn, giữ tốt nhất"""
    for grp, grid in (('wing', dict(rest=(-24, -12, 0, 12, 24), sc=(.9, 1.1), dy=(-30, 0, 30))), ('arm', dict(rest=(-24, 0, 24), sc=(.8, 1.05), dy=(-90, -45, 0, 40), dx=(-40, 0, 40)))):
        if grp not in prm: continue
        base = copy.deepcopy(prm); cands = []
        for vals in itertools.product(*grid.values()):
            q = copy.deepcopy(base); g = dict(zip(grid.keys(), vals))
            q[grp]['rest'] = g['rest']; q[grp]['sc'] = g['sc']; q[grp]['ay'] = base[grp]['ay'] + g['dy']; q[grp]['ax'] = base[grp]['ax'] + g.get('dx', 0)
            cands.append((score(render(kind, R, I, q, G, cell), ref)[0], q))
        cands.sort(key=lambda t: -t[0]); best = None
        for _, q in cands[:3]:
            sc_, _ = fit(kind, R, I, q, ref, cell, [(grp, 'ax'), (grp, 'ay'), (grp, 'sc'), (grp, 'rest')], 2)
            if best is None or sc_ > best[0]: best = (sc_, q)
        prm = best[1]
    return prm
def jbbox(R):
    c = R['core']; x0, x1, y0, y1 = 0, c['w'], 0, c['h']
    for k in ('wing', 'arm'):
        P = R.get(k)
        if not P: continue
        l = P['anchor'][0] - P['pivot'][0]; t = P['anchor'][1] - P['pivot'][1]
        x1 = max(x1, l + P['w']); x0 = min(x0, c['w'] - (l + P['w'])); y0 = min(y0, t); y1 = max(y1, t + P['h'])
    return x0, x1, y0, y1
def overlay(cv, ref, path):
    """ảnh đối chiếu: gốc | rig | chồng 50 % (đỏ = gốc thừa, xanh = rig thừa)"""
    toimg = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), 'RGBA')
    bg = lambda im: Image.alpha_composite(Image.new('RGBA', im.size, (12, 18, 32, 255)), im).convert('RGB')
    A, B = toimg(ref), toimg(cv); mix = Image.blend(bg(A), bg(B), .5)
    a = ref[..., 3] > .5; b = cv[..., 3] > .5; m = np.asarray(mix).copy(); m[a & ~b] = (m[a & ~b] * .4 + np.array([255, 40, 40]) * .6); m[b & ~a] = (m[b & ~a] * .4 + np.array([40, 200, 255]) * .6)
    W = A.width; sh = Image.new('RGB', (W * 3, W)); sh.paste(bg(A), (0, 0)); sh.paste(bg(B), (W, 0)); sh.paste(Image.fromarray(m.astype(np.uint8)), (2 * W, 0)); sh.save(path, quality=88)

def core_by_column(core_im, Wc, Hc, ref_rgba, cell):
    """khớp lõi bằng cột giữa: đỉnh / đáy phần đặc ở dải giữa ±6 % (đầu–chân / mũi–đuôi) của lõi ↔ ảnh gốc → k, ox, oy"""
    ca = np.asarray(core_im)[..., 3] > 100; ch, cw = ca.shape; band = slice(int(cw * .44), int(cw * .56) + 1)
    ys = np.where(ca[:, band].any(1))[0]; t0, b0 = ys.min() / ch * Hc, (ys.max() + 1) / ch * Hc
    ra = ref_rgba[..., 3] > 100; rh, rw = ra.shape; xs_all = np.where(ra.any(0))[0]; cx = (xs_all.min() + xs_all.max() + 1) / 2
    band2 = slice(int(cx - rw * .06), int(cx + rw * .06) + 1); ys2 = np.where(ra[:, band2].any(1))[0]
    t1, b1 = ys2.min() / rh * cell, (ys2.max() + 1) / rh * cell
    k = (b1 - t1) / (b0 - t0); return {'k': k, 'ox': cx / rw * cell - Wc / 2 * k, 'oy': t1 - t0 * k}
LOG = {}
# ---------------- 7 CT ----------------
for i in range(1, 8):
    if ONLY and 'ct%d' % i not in ONLY: continue
    R = J['ct'][str(i)]; cell = 512
    ref = np.asarray(Image.open(os.path.join(ROOT, 'src/evo21img/ct%d_r3.webp' % i)).convert('RGBA').resize((G, G), Image.LANCZOS), np.float32) / 255.
    I = {'core': L(R['core']['img']), 'wing': L(R['wing']['img']), 'arm': L(R['arm']['img'])}
    x0, x1, y0, y1 = jbbox(R); H = R['fit']['h'] * cell; s = H / (y1 - y0)
    prm = {'core': {'k': s, 'ox': R['fit']['cx'] * cell - (x0 + x1) / 2 * s, 'oy': R['fit']['cy'] * cell - (y0 + y1) / 2 * s}}
    for k in ('wing', 'arm'): P = R[k]; prm[k] = {'ax': P['anchor'][0], 'ay': P['anchor'][1], 'sc': P.get('sc', 1.), 'rest': P.get('rest', 0.)}
    if i == 4:   # drone: đúng toạ độ trong ct4_r3 (tâm khối liền nhỏ), đổi sang toạ độ lõi sau khi khớp lõi
        r3 = np.asarray(Image.open(os.path.join(ROOT, 'src/evo21img/ct4_r3.webp')).convert('RGBA'))
        lab, n = ndimage.label(r3[..., 3] > 40); sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        body = sz.max(); cand = [(sz[j], j + 1) for j in range(n) if 120 < sz[j] < body * .2]; cand.sort(reverse=True)
        sl = ndimage.find_objects(lab); DR = []
        for _, j in cand[:4]:
            s_ = sl[j - 1]; DR.append(((s_[1].start + s_[1].stop) / 2, (s_[0].start + s_[0].stop) / 2, s_[1].stop - s_[1].start, s_[0].stop - s_[0].start))
        DR.sort(key=lambda t: (t[0], t[1]))
    before = score(render('ct', R, I, prm, G, cell), ref)[1]
    prm['core'] = core_by_column(I['core'], R['core']['w'], R['core']['h'], np.asarray(Image.open(os.path.join(ROOT, 'src/evo21img/ct%d_r3.webp' % i)).convert('RGBA')), cell)
    keys = [('wing', 'ax'), ('wing', 'ay'), ('wing', 'sc'), ('wing', 'rest'), ('arm', 'ax'), ('arm', 'ay'), ('arm', 'sc'), ('arm', 'rest')]
    prm = multistart('ct', R, I, prm, ref, cell)
    fit('ct', R, I, prm, ref, cell, keys, 4)
    keys += [('core', 'ox'), ('core', 'oy')]
    sc_, iou = fit('ct', R, I, prm, ref, cell, keys, 3)
    if i == 4:
        c = prm['core']; prm['drones'] = []
        for q, (x, y, w, h) in enumerate(DR):
            nm = 'ct4_drone%d' % q; I[nm] = L(nm)
            prm['drones'].append({'img': nm, 'cx': (x - c['ox']) / c['k'], 'cy': (y - c['oy']) / c['k'], 'dw': w / c['k'], 'dh': h / c['k']})
        sc_, iou = score(render('ct', R, I, prm, G, cell), ref)
    cv = render('ct', R, I, prm, 512, cell); ref5 = np.asarray(Image.open(os.path.join(ROOT, 'src/evo21img/ct%d_r3.webp' % i)).convert('RGBA'), np.float32) / 255.
    overlay(cv, ref5, os.path.join(OUT, 'ct%d.jpg' % i))
    c = prm['core']; R['core']['fit2'] = {'k': round(c['k'] / cell, 7), 'ox': round(c['ox'] / cell, 6), 'oy': round(c['oy'] / cell, 6)}
    for k in ('wing', 'arm'): p = prm[k]; R[k]['anchor'] = [round(p['ax'], 2), round(p['ay'], 2)]; R[k]['sc'] = round(p['sc'], 4); R[k]['rest'] = round(p['rest'], 2)
    if i == 4: R['drones'] = [{'img': d['img'], 'w': I[d['img']].width, 'h': I[d['img']].height, 'cx': round(d['cx'], 2), 'cy': round(d['cy'], 2), 'dw': round(d['dw'], 2), 'dh': round(d['dh'], 2)} for d in prm['drones']]
    LOG['ct%d' % i] = (round(before, 3), round(iou, 3)); print('CT%d IoU %.3f → %.3f' % (i, before, iou), {k: {kk: round(v, 2) for kk, v in prm[k].items()} for k in ('core', 'wing', 'arm')}, flush=True)
# ---------------- 4 boss tấm GPT ----------------
OPEN = {'u_anh': (10, 6, 0), 'bang_gia': (10, 6, 0), 'loi_duc': (10, 6, 0), 'tinh_van': (2.5, 0, 8)}   # (độ mở, trượt ngoài khi mở, trượt ngang thuần)
for b in ('u_anh', 'bang_gia', 'loi_duc', 'tinh_van'):
    if ONLY and b not in ONLY: continue
    R = J['boss'][b]; cell = 768
    ref = np.asarray(Image.open(os.path.join(ROOT, 'src/boss82/%s/phase1.png' % b)).convert('RGBA').resize((G, G), Image.LANCZOS), np.float32) / 255.
    I = {'core': L(R['core']['img'][0]), 'wing': L(R['wing']['img'])}
    x0, x1, y0, y1 = jbbox(R); bb = Image.open(os.path.join(ROOT, 'src/boss82/%s/phase1.png' % b)).getbbox()
    s = (bb[3] - bb[1]) / (y1 - y0)
    prm = {'core': {'k': s, 'ox': (bb[0] + bb[2]) / 2 - (x0 + x1) / 2 * s, 'oy': (bb[1] + bb[3]) / 2 - (y0 + y1) / 2 * s},
           'wing': {'ax': R['wing']['anchor'][0], 'ay': R['wing']['anchor'][1], 'sc': R['wing'].get('sc', 1.) * (1.3 if b == 'tinh_van' else 1.), 'rest': R['wing'].get('rest', 0.)}}
    before = score(render('boss', R, I, prm, G, cell), ref)[1]
    prm['core'] = core_by_column(I['core'], R['core']['w'], R['core']['h'], np.asarray(Image.open(os.path.join(ROOT, 'src/boss82/%s/phase1.png' % b)).convert('RGBA')), cell)
    prm = multistart('boss', R, I, prm, ref, cell)
    fit('boss', R, I, prm, ref, cell, [('wing', 'ax'), ('wing', 'ay'), ('wing', 'sc'), ('wing', 'rest')], 4)
    sc_, iou = fit('boss', R, I, prm, ref, cell, [('wing', 'ax'), ('wing', 'ay'), ('wing', 'sc'), ('wing', 'rest'), ('core', 'ox'), ('core', 'oy')], 3)
    # khớp mở: điểm trên-trong của cánh (cột trái 18 %, hàng đặc cao nhất)
    wa = np.asarray(I['wing'])[..., 3] > 100; cols = max(2, int(wa.shape[1] * .18)); ys = np.where(wa[:, :cols].any(1))[0]
    k0 = I['wing'].width / R['wing']['w']; hy = ys.min() + (ys.max() - ys.min()) * .08; xs = np.where(wa[int(hy)])[0]
    hinge = [round(float(xs.min()) / k0 + 3, 2), round(float(hy) / k0, 2)]
    if b != 'tinh_van': prm['wing']['ax'] -= TUCK / (prm['core']['k'] * 360 / 768)   # ép cánh sâu thêm dưới lõi (TUCK px màn ở khung S≈360) → 0 khe dọc lúc khép
    od, so, sx = OPEN[b]
    cv = render('boss', R, I, prm, 768, cell); ref7 = np.asarray(Image.open(os.path.join(ROOT, 'src/boss82/%s/phase1.png' % b)).convert('RGBA'), np.float32) / 255.
    overlay(cv, ref7, os.path.join(OUT, '%s.jpg' % b))
    c = prm['core']; R['core']['fit2'] = {'k': round(c['k'] / cell, 7), 'ox': round(c['ox'] / cell, 6), 'oy': round(c['oy'] / cell, 6)}
    p = prm['wing']; R['wing']['anchor'] = [round(p['ax'], 2), round(p['ay'], 2)]; R['wing']['sc'] = round(p['sc'], 4); R['wing']['rest'] = round(p['rest'], 2)
    R['wing']['hinge'] = hinge; R['openDeg'] = od; R['slide'] = so; R['slideX'] = sx
    LOG[b] = (round(before, 3), round(iou, 3)); print('%s IoU %.3f → %.3f' % (b, before, iou), {k: {kk: round(v, 2) for kk, v in prm[k].items()} for k in ('core', 'wing')}, 'hinge', hinge, flush=True)
J['fit'] = dict(J.get('fit', {}), **LOG)
json.dump(J, open(os.path.join(D, 'mecha_rigs.json'), 'w'), ensure_ascii=False, indent=1)
print('ghi', os.path.join(D, 'mecha_rigs.json'))
