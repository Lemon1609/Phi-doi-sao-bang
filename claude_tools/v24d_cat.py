#!/usr/bin/env python3
"""V2.4-D · cắt 8 ảnh từ tấm GPT 3×2 (90664.png):  python3 claude_tools/v24d_cat.py <90664.png> <ra>
- Khiên, Bom Mặt Trời, bông va chạm, nửa cánh tàu con, vòng cung: alpha = độ sáng (max kênh, sàn 10), RGB bỏ nhân trước
  → vẽ 'lighter' không viền đen.
- Bom Mặt Trời: mép trên sát cạnh tấm → pad 8 px trong suốt 4 cạnh.
- Bông va chạm: căn tâm theo giao điểm trục gai (điểm sáng nhất sau làm mờ), cắt vuông đối xứng quanh tâm đó.
- Nửa cánh phải: giữ nguyên hướng tranh (gốc sáng mép trái); toạ độ gốc ghi trong v24d_anchor.json.
- Vòng cung: cắt vuông đồng tâm (tâm = trọng tâm alpha).
- 3 tinh thể: tô loang nền đen từ mép ngoài → lõi pha lê đặc, viền mềm 1 px.
"""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
A = np.array(Image.open(SRC).convert('RGB'))
BOX = {  # x0,y0,x1,y1 trên tấm gốc 1672×941
    'fx_shield_bubble': (50, 12, 500, 455), 'fx_bomb_sun': (578, 0, 1086, 470), 'fx_impact_blossom': (1195, 22, 1610, 432),
    'fx_wingman_wing_r': (8, 460, 506, 922), 'fx_pickup_ring': (608, 468, 1064, 906),
    'fx_crystal_blue': (1168, 572, 1286, 780), 'fx_crystal_green': (1314, 590, 1464, 766), 'fx_crystal_gold': (1476, 583, 1637, 768)}
SIZE = {'fx_shield_bubble': 176, 'fx_bomb_sun': 176, 'fx_impact_blossom': 128, 'fx_wingman_wing_r': 128, 'fx_pickup_ring': 128,
        'fx_crystal_blue': 40, 'fx_crystal_green': 40, 'fx_crystal_gold': 40}


def lum_alpha(rgb, floor=10):
    m = rgb.max(axis=2).astype(np.float32)
    a = np.clip((m - floor) * 255.0 / (255 - floor), 0, 255)
    k = np.where(a > 0, 255.0 / np.maximum(a, 1), 0)[..., None]
    return np.dstack([np.clip(rgb.astype(np.float32) * k, 0, 255), a]).astype(np.uint8)


def solid_crystal(rgb, thr=20):
    dark = rgb.max(axis=2) <= thr
    lab, _ = ndimage.label(dark)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    solid = ~np.isin(lab, list(edge))
    lab2, n = ndimage.label(solid)
    if n > 1:  # giữ khối lớn nhất (bỏ hạt bụi)
        sz = ndimage.sum(solid, lab2, range(1, n + 1)); solid = lab2 == (1 + int(np.argmax(sz)))
    solid = ndimage.binary_fill_holes(solid)
    a = (solid * 255).astype(np.uint8)
    a = np.array(Image.fromarray(a).filter(ImageFilter.BoxBlur(1)))
    a = np.where(solid, np.maximum(a, 0), np.where(a > 0, a // 2, 0)).astype(np.uint8)
    return np.dstack([rgb, a]).astype(np.uint8)


def tight(rgba, thr=6):
    ys, xs = np.where(rgba[..., 3] > thr); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def sq_about(rgba, cx, cy):
    h, w = rgba.shape[:2]; x0, y0, x1, y1 = tight(rgba)
    r = int(np.ceil(max(cx - x0, x1 - cx, cy - y0, y1 - cy))) + 2
    out = np.zeros((2 * r, 2 * r, 4), np.uint8)
    sx0, sy0 = int(round(cx)) - r, int(round(cy)) - r
    for yy in range(2 * r):
        pass
    xa, ya = max(0, sx0), max(0, sy0); xb, yb = min(w, sx0 + 2 * r), min(h, sy0 + 2 * r)
    out[ya - sy0:yb - sy0, xa - sx0:xb - sx0] = rgba[ya:yb, xa:xb]
    return out


def save(rgba, name, side, pad=0):
    im = Image.fromarray(rgba, 'RGBA')
    k = side / max(im.size); im = im.resize((max(1, round(im.size[0] * k)), max(1, round(im.size[1] * k))), Image.LANCZOS)
    if pad:
        c = Image.new('RGBA', (im.size[0] + 2 * pad, im.size[1] + 2 * pad), (0, 0, 0, 0)); c.paste(im, (pad, pad)); im = c
    p = os.path.join(OUT, name + '.webp'); im.save(p, 'WEBP', quality=84, method=6)
    return im.size, os.path.getsize(p), k


meta = {}
for name, (x0, y0, x1, y1) in BOX.items():
    rgb = A[y0:y1, x0:x1]
    if name.startswith('fx_crystal'):
        r = solid_crystal(rgb); a, b, c, d = tight(r, 40); r = r[b:d, a:c]
        sz = save(r, name, SIZE[name]); meta[name] = {'size': sz[0], 'bytes': sz[1]}; continue
    r = lum_alpha(rgb)
    if name == 'fx_impact_blossom':  # tâm = điểm sáng nhất sau làm mờ (giao điểm gai)
        sm = ndimage.gaussian_filter(r[..., 3].astype(np.float32), 6); cy, cx = np.unravel_index(np.argmax(sm), sm.shape)
        r = sq_about(r, cx, cy)
    elif name == 'fx_pickup_ring':
        al = r[..., 3].astype(np.float32); ys, xs = np.mgrid[:al.shape[0], :al.shape[1]]
        cx, cy = (al * xs).sum() / al.sum(), (al * ys).sum() / al.sum(); r = sq_about(r, cx, cy)
    elif name in ('fx_shield_bubble', 'fx_bomb_sun'):
        al = r[..., 3].astype(np.float32); ys, xs = np.mgrid[:al.shape[0], :al.shape[1]]
        w8 = al > 60; cx, cy = xs[w8].mean(), ys[w8].mean(); r = sq_about(r, cx, cy)
    else:  # cánh: cắt sát, ghi gốc (điểm sáng nhất vùng 25 % trái)
        a, b, c, d = tight(r); r = r[b:d, a:c]
        q = r[..., 3].astype(np.float32); q[:, int(q.shape[1] * .25):] = 0; q = ndimage.gaussian_filter(q, 5)
        ay, ax = np.unravel_index(np.argmax(q), q.shape); meta[name + '_anchor'] = [round(ax / r.shape[1], 4), round(ay / r.shape[0], 4)]
    sz = save(r, name, SIZE[name], pad=8 if name == 'fx_bomb_sun' else 0)
    meta[name] = {'size': sz[0], 'bytes': sz[1]}
json.dump(meta, open(os.path.join(OUT, 'v24d_anchor.json'), 'w'), indent=1)
tot = sum(v['bytes'] for k, v in meta.items() if isinstance(v, dict))
print(json.dumps(meta, ensure_ascii=False)); print('TONG', tot, 'byte')
