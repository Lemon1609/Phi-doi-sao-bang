#!/usr/bin/env python3
"""V2.5-Rig · tách khớp rời MechaRig2D.
python3 claude_tools/rig25_cat.py <thư mục 11 tấm GPT (92040..92091_*.png)> <ra: src/rig25>
 - 7 Chiến Thần (tấm 3 mảnh trái→phải: core · wing_r · arm_r) + 4 boss (2 mảnh: core · wing_r): tô loang NỀN NGOÀI từ mép
   (giữ 100 % độ đặc kim loại, không làm rỗng lõi tối), viền mềm 1 px, gom mảnh theo cột, cùng hệ số co trong 1 tấm.
 - 6 boss boss82 có toạ độ cánh: cắt dọc phase1..3 tại đường giữa lõi ↔ tâm cánh → core_p1..3 + wing_r (từ phase1, lật cánh trái).
 - CT4: 4 drone tách từ src/evo21img/ct4_r3.webp (khối liền nhỏ hai bên tay).
 - Ghi mecha_rigs.json: pivot (toạ độ ảnh), neo trên core, zOrder, scale, hướng."""
import sys, os, json
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CT = {1: '92043_ct1', 2: '92046_ct2', 3: '92040_ct3', 4: '92042_ct4', 5: '92044_ct5', 6: '92041_ct6', 7: '92045_ct7'}
BO = {'tinh_van': '92088_tinh_van', 'bang_gia': '92089_bang_gia', 'loi_duc': '92090_loi_duc', 'u_anh': '92091_u_anh'}
AUTO = ['thietgiap', 'dung_nham', 'san_moi', 'omega', 'hoangde', 'thaico']
Z_A = ['wing24', 'arm_r', 'wing_r', 'core']          # CT1 CT2 CT5 CT6 CT7: vai giáp + tóc che khớp
Z_B = ['wing24', 'arm_r', 'core', 'wing_r']          # CT3 CT4: cầu sáng gốc cánh đè khớp vai
def exterior_alpha(rgb, thr=20):
    mx = rgb.max(2)
    bgc = mx <= thr
    lab, n = ndimage.label(bgc)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    fg = ~bg
    fg = ndimage.binary_opening(fg, iterations=1)                 # bỏ hạt bụi 1 px ở mép
    a = (fg * 255).astype(np.uint8)
    # viền mềm 1 px: chỉ làm mềm vành ngoài, lõi giữ 255
    soft = np.array(Image.fromarray(a).filter(ImageFilter.GaussianBlur(.7)))
    inner = ndimage.binary_erosion(fg, iterations=1)
    a = np.where(inner, 255, np.minimum(a, soft)).astype(np.uint8)
    return a
def defringe(rgb, a):
    """viền: lấy màu điểm đặc gần nhất để khỏi quầng đen"""
    solid = a >= 250
    if solid.sum() == 0: return rgb
    idx = ndimage.distance_transform_edt(~solid, return_distances=False, return_indices=True)
    out = rgb.copy(); e = (a > 0) & (a < 250)
    out[e] = rgb[idx[0][e], idx[1][e]]
    return out
def pieces(a, n_expect, gap=36):
    lab, n = ndimage.label(a > 0, structure=np.ones((3, 3)))
    objs = ndimage.find_objects(lab); comps = []
    for k, sl in enumerate(objs):
        area = int((lab[sl] == k + 1).sum())
        if area < 300: continue
        comps.append([sl[1].start, sl[1].stop, sl[0].start, sl[0].stop, [k + 1]])
    comps.sort()
    cl = []
    for c in comps:
        if cl and c[0] <= cl[-1][1] + gap:
            p = cl[-1]; p[1] = max(p[1], c[1]); p[2] = min(p[2], c[2]); p[3] = max(p[3], c[3]); p[4] += c[4]
        else: cl.append(list(c))
    if len(cl) != n_expect:
        cl.sort(key=lambda c: -(c[1] - c[0]) * (c[3] - c[2])); cl = sorted(cl[:n_expect])
    return lab, cl
def crop(rgb, a, lab, c, pad=3):
    x0, x1, y0, y1, ids = c
    m = np.isin(lab[y0:y1, x0:x1], ids)
    aa = np.where(m, a[y0:y1, x0:x1], 0).astype(np.uint8)
    im = np.dstack([rgb[y0:y1, x0:x1], aa])
    im = np.pad(im, ((pad, pad), (pad, pad), (0, 0)))
    return im
def save(im, path, k, q=88):
    I = Image.fromarray(im, 'RGBA')
    if k != 1: I = I.resize((max(1, round(I.width * k)), max(1, round(I.height * k))), Image.LANCZOS)
    I.save(path, 'WEBP', quality=q, method=6); return I
def centroid(a, x0f=0, x1f=1, y0f=0, y1f=1):
    h, w = a.shape; sub = a[int(h * y0f):max(int(h * y0f) + 1, int(h * y1f)), int(w * x0f):max(int(w * x0f) + 1, int(w * x1f))].astype(float)
    if sub.sum() < 1: return [w / 2, h / 2]
    ys, xs = np.indices(sub.shape)
    return [float((xs * sub).sum() / sub.sum() + int(w * x0f)), float((ys * sub).sum() / sub.sum() + int(h * y0f))]
def arm_joint(a):
    h, w = a.shape; ys, xs = np.nonzero(a > 128); minx = xs.min()
    m = (xs < minx + .25 * w) & (ys > .5 * h)
    return [float(xs[m].mean()), float(ys[m].mean())] if m.any() else [float(minx), h * .85]
def shoulder(a):
    h, w = a.shape; cx = w / 2; best = (0, 0)
    for y in range(int(h * .22), int(h * .42)):
        xs = np.nonzero(a[y] > 128)[0]
        if len(xs) and xs.max() - cx > best[0]: best = (xs.max() - cx, y)
    return cx, best[1], cx + best[0]
RIGS = {'ct': {}, 'boss': {}}; TOT = 0
def put(name, I):
    global TOT; p = os.path.join(OUT, name + '.webp'); TOT += os.path.getsize(p); return name
# ---------- 7 Chiến Thần ----------
for i, f in CT.items():
    rgb = np.array(Image.open(os.path.join(SRC, f + '.png')).convert('RGB'))
    a = exterior_alpha(rgb); rgb = defringe(rgb, a)
    lab, cl = pieces(a, 3)
    core, wing, arm = [crop(rgb, a, lab, c) for c in cl]
    k = min(1.0, 512 / core.shape[0])
    names = {}
    for nm, im in (('core', core), ('wing_r', wing), ('arm_r', arm)):
        I = save(im, os.path.join(OUT, 'ct%d_%s.webp' % (i, nm)), k); names[nm] = (put('ct%d_%s' % (i, nm), I), I)
    A = {nm: np.array(I)[..., 3] for nm, (_, I) in names.items()}
    cx, ysh, xr = shoulder(A['core'])
    wj = centroid(A['wing_r'], 0, .26 if i == 2 else .16)
    aj = arm_joint(A['arm_r'])
    hC, wC = A['core'].shape
    RIGS['ct'][str(i)] = dict(z=Z_B if i in (3, 4) else Z_A,
        core=dict(img='ct%d_core' % i, w=wC, h=hC, pivot=[wC / 2, ysh]),
        wing=dict(img='ct%d_wing_r' % i, w=A['wing_r'].shape[1], h=A['wing_r'].shape[0], pivot=wj, anchor=[cx + (xr - cx) * .5, ysh - hC * .015], rest=0),
        arm=dict(img='ct%d_arm_r' % i, w=A['arm_r'].shape[1], h=A['arm_r'].shape[0], pivot=aj, anchor=[cx + (xr - cx) * .86, ysh + hC * .02], rest=0),
        src=f + '.png', k=round(k, 4))
# CT4 drone: khối liền nhỏ hai bên trong ct4_r3
r3 = np.array(Image.open(os.path.join(ROOT, 'src/evo21img/ct4_r3.webp')).convert('RGBA'))
lab, n = ndimage.label(r3[..., 3] > 40); objs = ndimage.find_objects(lab); sizes = [(int((lab[s] == j + 1).sum()), j, s) for j, s in enumerate(objs)]
sizes.sort(reverse=True); body = sizes[0][1]; drones = [x for x in sizes[1:] if 120 < x[0] < sizes[0][0] * .2][:4]
dr = []
for q, (ar, j, s) in enumerate(sorted(drones, key=lambda x: (x[2][1].start, x[2][0].start))):
    sub = r3[s].copy(); sub[..., 3] = np.where(lab[s] == j + 1, sub[..., 3], 0)
    sub = np.pad(sub, ((2, 2), (2, 2), (0, 0))); I = Image.fromarray(sub, 'RGBA'); I.save(os.path.join(OUT, 'ct4_drone%d.webp' % q), 'WEBP', quality=88)
    put('ct4_drone%d' % q, I); cyx = ((s[1].start + s[1].stop) / 2 - r3.shape[1] / 2, (s[0].start + s[0].stop) / 2 - r3.shape[0] / 2)
    dr.append(dict(img='ct4_drone%d' % q, w=I.width, h=I.height, off=[cyx[0] / r3.shape[1], cyx[1] / r3.shape[0]]))
RIGS['ct']['4']['drones'] = dr
# tỉ lệ khung robot cũ (ct_r3) để đặt rig khít ô cũ
for i in range(1, 8):
    r = np.array(Image.open(os.path.join(ROOT, 'src/evo21img/ct%d_r3.webp' % i)).convert('RGBA'))[..., 3]
    ys, xs = np.nonzero(r > 40); H, Wd = r.shape
    RIGS['ct'][str(i)]['fit'] = dict(h=round((ys.max() - ys.min()) / H, 4), cy=round(((ys.max() + ys.min()) / 2) / H, 4), cx=round(((xs.max() + xs.min()) / 2) / Wd, 4))
# ---------- 4 boss tấm GPT ----------
for b, f in BO.items():
    rgb = np.array(Image.open(os.path.join(SRC, f + '.png')).convert('RGB'))
    a = exterior_alpha(rgb); rgb = defringe(rgb, a)
    lab, cl = pieces(a, 2)
    core, wing = [crop(rgb, a, lab, c) for c in cl]
    k = min(1.0, 560 / max(core.shape[:2]))
    Ic = save(core, os.path.join(OUT, 'b_%s_core.webp' % b), k); put('b_%s_core' % b, Ic)
    Iw = save(wing, os.path.join(OUT, 'b_%s_wing_r.webp' % b), k); put('b_%s_wing_r' % b, Iw)
    ac = np.array(Ic)[..., 3]; aw = np.array(Iw)[..., 3]; hC, wC = ac.shape
    rows = [(np.nonzero(ac[y] > 128)[0].max() if (ac[y] > 128).any() else 0, y) for y in range(int(hC * .35), int(hC * .65))]
    xr, yr = max(rows)
    RIGS['boss'][b] = dict(z=['wing_r', 'core'], src=f + '.png', k=round(k, 4), kind='gpt',
        core=dict(img=['b_%s_core' % b] * 3, w=wC, h=hC), wing=dict(img='b_%s_wing_r' % b, w=aw.shape[1], h=aw.shape[0], pivot=centroid(aw, 0, .16), anchor=[xr - wC * .05, yr]),
        slide=6 if b == 'tinh_van' else 0)
# ---------- 6 boss boss82 tự cắt ----------
for b in AUTO:
    R = json.load(open(os.path.join(ROOT, 'src/boss82', b, 'registration.json'))); R = R['phases'] if isinstance(R, dict) else R
    reg = {r['file']: r for r in R}
    r1 = reg['phase1.png']; cx = r1['core_center'][0]; rx, ry = r1['right_wing_center']; lx = r1['left_wing_center'][0]
    split = cx + .45 * (rx - cx); splitL = cx - .45 * (cx - lx)
    cores = []
    for p in (1, 2, 3):
        im = np.array(Image.open(os.path.join(ROOT, 'src/boss82', b, 'phase%d.png' % p)).convert('RGBA'))
        rr = reg.get('phase%d.png' % p, r1); c2 = rr['core_center'][0]
        sR = c2 + .45 * (rr['right_wing_center'][0] - c2); sL = c2 - .45 * (c2 - rr['left_wing_center'][0])
        core = im.copy(); xs = np.arange(im.shape[1])[None, :]
        fade = np.clip(np.minimum(xs - sL, sR - xs) / 6 + .5, 0, 1)        # mép cắt mềm 6 px
        core[..., 3] = (core[..., 3] * fade).astype(np.uint8)
        I = Image.fromarray(core, 'RGBA').resize((560, 560), Image.LANCZOS); I.save(os.path.join(OUT, 'b_%s_core_p%d.webp' % (b, p)), 'WEBP', quality=86, method=6); put('b_%s_core_p%d' % (b, p), I); cores.append('b_%s_core_p%d' % (b, p))
    im = np.array(Image.open(os.path.join(ROOT, 'src/boss82', b, 'phase1.png')).convert('RGBA'))
    xs = np.arange(im.shape[1])[None, :]; wfade = np.clip((xs - split) / 6 + .5, 0, 1)
    w = im.copy(); w[..., 3] = (w[..., 3] * wfade).astype(np.uint8)
    ys, xx = np.nonzero(w[..., 3] > 8); x0, x1, y0, y1 = max(0, int(split) - 4), xx.max() + 3, ys.min() - 3, ys.max() + 3
    wc = w[y0:y1, x0:x1]; s = 560 / 768
    I = Image.fromarray(wc, 'RGBA').resize((max(1, round(wc.shape[1] * s)), max(1, round(wc.shape[0] * s))), Image.LANCZOS); I.save(os.path.join(OUT, 'b_%s_wing_r.webp' % b), 'WEBP', quality=86, method=6); put('b_%s_wing_r' % b, I)
    RIGS['boss'][b] = dict(z=['core', 'wing_r'], src='src/boss82/%s/phase1-3.png' % b, k=round(s, 4), kind='auto',
        core=dict(img=cores, w=560, h=560), wing=dict(img='b_%s_wing_r' % b, w=I.width, h=I.height, pivot=[(split - x0) * s, (ry - y0) * s], anchor=[split * s, ry * s]), slide=0)
json.dump(dict(version='v25-rig-1', ct=RIGS['ct'], boss=RIGS['boss']), open(os.path.join(OUT, 'mecha_rigs.json'), 'w'), ensure_ascii=False, indent=1)
print('xong · tổng %.1f KB · %d CT · %d boss' % (TOT / 1024, len(RIGS['ct']), len(RIGS['boss'])))
