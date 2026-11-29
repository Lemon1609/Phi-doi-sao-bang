#!/usr/bin/env python3
"""V2.4-E · cắt 4 sprite từ tấm GPT 2×2 nền đen (93554.png):  python3 claude_tools/v24e_cat.py <93554.png> <ra>
- Mỗi ô 1/4 tấm; alpha = độ sáng (max kênh, sàn 12), RGB bỏ nhân trước → vẽ 'lighter' không viền đen.
- Tâm: pháp trận / sóng xung kích = tâm vòng (trọng tâm alpha); chữ thập / lõi lò phản ứng = điểm sáng nhất sau làm mờ (lõi trắng).
- Cắt vuông đối xứng quanh tâm, thu nhỏ, đệm 10 px trong suốt 4 cạnh; ghi v24e_meta.json (cỡ, byte, tâm %).
"""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage

SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
A = np.array(Image.open(SRC).convert('RGB')); H, W = A.shape[:2]
CELLS = {'fx_fusion_circle': (0, 0, 'ring', 224), 'fx_fusion_cross': (1, 0, 'core', 176),
         'fx_mecha_shockwave': (0, 1, 'ring', 224), 'fx_reactor_core': (1, 1, 'core', 176)}
PAD = 10


def lum_alpha(rgb, floor=12):
    m = rgb.max(axis=2).astype(np.float32)
    a = np.clip((m - floor) * 255.0 / (255 - floor), 0, 255)
    k = np.where(a > 0, 255.0 / np.maximum(a, 1), 0)[..., None]
    return np.dstack([np.clip(rgb.astype(np.float32) * k, 0, 255), a]).astype(np.uint8)


meta = {}
for name, (cx_, cy_, mode, side) in CELLS.items():
    x0, y0 = cx_ * W // 2, cy_ * H // 2
    r = lum_alpha(A[y0:y0 + H // 2, x0:x0 + W // 2])
    al = r[..., 3].astype(np.float32)
    if mode == 'ring':
        cy, cx = ndimage.center_of_mass(al * (al > 30))
    else:
        sm = ndimage.gaussian_filter(al, 5); hot = sm >= sm.max() - 4  # vùng trắng bão hòa → lấy trọng tâm (argmax rơi mép)
        cy, cx = ndimage.center_of_mass(hot)
    ys, xs = np.where(al > 6)
    rad = int(np.ceil(max(cx - xs.min(), xs.max() - cx, cy - ys.min(), ys.max() - cy))) + 2
    out = np.zeros((2 * rad, 2 * rad, 4), np.uint8); h, w = al.shape
    sx, sy = int(round(cx)) - rad, int(round(cy)) - rad
    xa, ya, xb, yb = max(0, sx), max(0, sy), min(w, sx + 2 * rad), min(h, sy + 2 * rad)
    out[ya - sy:yb - sy, xa - sx:xb - sx] = r[ya:yb, xa:xb]
    im = Image.fromarray(out, 'RGBA').resize((side - 2 * PAD, side - 2 * PAD), Image.LANCZOS)
    c = Image.new('RGBA', (side, side), (0, 0, 0, 0)); c.paste(im, (PAD, PAD))
    p = os.path.join(OUT, name + '.webp'); c.save(p, 'WEBP', quality=82, method=6)
    meta[name] = {'size': side, 'bytes': os.path.getsize(p), 'center_src': [round(x0 + cx), round(y0 + cy)], 'rad_src': rad}
    print(name, side, os.path.getsize(p), meta[name]['center_src'])
json.dump(meta, open(os.path.join(OUT, 'v24e_meta.json'), 'w'), ensure_ascii=False, indent=1)
print('tong', sum(m['bytes'] for m in meta.values()))
