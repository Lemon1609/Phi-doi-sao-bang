# V3.0-A · VFX Master Atlas: cắt 16 khối sáng (lưới 4×4 trên nền đen) bằng connected components, căn tâm theo trọng tâm độ sáng,
#  đóng gói atlas 1024×1024 (ô 256), lưu XÁM (RGB = độ sáng tương đối, A = độ sáng) để nhuộm theo màu Bộ lúc chạy.
#  python3 claude_tools/v30a_atlas.py <ảnh 16 ô> src/v30aimg
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
a = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
mx = a.max(2)
cols = [(9, 303), (323, 616), (634, 934), (960, 1234)]; rows = [(47, 273), (317, 610), (625, 925), (953, 1226)]
CELL, PAD = 256, 10
atlas = np.zeros((1024, 1024, 4), np.float32); meta = {}
for r, (y0, y1) in enumerate(rows):
    for c, (x0, x1) in enumerate(cols):
        y0e, y1e, x0e, x1e = max(0, y0 - 14), min(1254, y1 + 14), max(0, x0 - 14), min(1254, x1 + 14)
        sub = a[y0e:y1e, x0e:x1e]; m = mx[y0e:y1e, x0e:x1e]
        lab, n = nd.label(m > 10); keep = np.zeros_like(m, bool)
        if n:
            sz = nd.sum(np.ones_like(m), lab, range(1, n + 1))
            for i, s in enumerate(sz):
                if s >= 6: keep |= lab == i + 1
        keep = nd.binary_dilation(keep, iterations=6)
        al = np.clip((m - 4) / 251, 0, 1) * keep
        L = (.2126 * sub[..., 0] + .7152 * sub[..., 1] + .0722 * sub[..., 2])
        v = np.where(m > 0, L / np.maximum(m, 1), 0)  # độ "trắng" tương đối 0..1 (lõi trắng = 1, rìa cyan ≈ .6)
        v = np.clip((v - .45) / .55, 0, 1)
        ys, xs = np.nonzero(al > .02); by0, by1, bx0, bx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        w8 = al ** 2; cy = (w8.sum(1) * np.arange(al.shape[0])).sum() / w8.sum(); cx = (w8.sum(0) * np.arange(al.shape[1])).sum() / w8.sum()
        half = max(cy - by0, by1 - cy, cx - bx0, bx1 - cx); k = min(1.0, (CELL / 2 - PAD) / half)
        rgba = np.dstack([v * 255, v * 255, v * 255, al * 255]).astype(np.uint8)
        im = Image.fromarray(rgba, 'RGBA'); W, H = im.size
        im = im.resize((max(1, round(W * k)), max(1, round(H * k))), Image.LANCZOS)
        ox = round(CELL / 2 - cx * k); oy = round(CELL / 2 - cy * k)
        cell = Image.new('RGBA', (CELL, CELL)); cell.alpha_composite(im, (max(0, ox), max(0, oy)), (max(0, -ox), max(0, -oy)))
        atlas[r * CELL:(r + 1) * CELL, c * CELL:(c + 1) * CELL] = np.asarray(cell, np.float32)
        meta['%d,%d' % (r + 1, c + 1)] = {'k': round(k, 3), 'cx': round(float(cx * k + ox), 1), 'cy': round(float(cy * k + oy), 1)}
Image.fromarray(atlas.astype(np.uint8), 'RGBA').save(out + '/vfx_atlas.webp', 'WEBP', quality=88, method=6)
json.dump(meta, open(out + '/vfx_atlas.json', 'w'), indent=0)
print('xong', os.path.getsize(out + '/vfx_atlas.webp'), 'byte'); print(meta)
