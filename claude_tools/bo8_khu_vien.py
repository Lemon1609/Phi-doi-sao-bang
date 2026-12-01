# V2.6-B · khử viền đen bẩn tài sản Bộ #8 (01/12).
#  bo8_cat.py tách nền đen theo độ sáng → điểm viền bán trong suốt giữ màu gốc rất tối (max kênh < 28) = quầng đen trên nền trận.
#  Cách sửa (như defringe của rig25_cat.py): điểm viền (α 1–200) tối → lấy màu điểm đặc KHÔNG tối gần nhất (α ≥ 200, max ≥ 28), α giữ nguyên.
#  4 điểm góc ảnh đặt α = 0 (vài ảnh cánh / rig chạm góc 1 px).
#  Chạy: python3 claude_tools/bo8_khu_vien.py [--bk <thư mục sao lưu>]   (ghi đè tại chỗ, giữ đúng cỡ / định dạng)
import sys, os, glob, shutil
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def files():
    F = (glob.glob(ROOT + '/src/ship309/tau14_*.png') + glob.glob(ROOT + '/src/evo21img/*storm*.webp') + glob.glob(ROOT + '/src/evo21img/tau14_*.webp') +
         glob.glob(ROOT + '/src/evo21img/ct8_*.webp') + glob.glob(ROOT + '/src/rig25/ct8_*.webp') + glob.glob(ROOT + '/src/icon309/storm_*.png') +
         glob.glob(ROOT + '/src/sss309/sss_storm_*.png') + [ROOT + '/src/v26img/fx_loi_cau.webp', ROOT + '/src/wing24img/s13.webp', ROOT + '/src/wing24img/ct8.webp'])
    return sorted(set(F))
def dirty(a):
    al = a[..., 3].astype(int); mx = a[..., :3].max(2).astype(int)
    edge = (al >= 1) & (al <= 200)
    return edge & (mx < 28)
def fix(p):
    im = Image.open(p); fmt = 'WEBP' if p.endswith('.webp') else 'PNG'
    a = np.array(im.convert('RGBA'))
    d = dirty(a); n0 = int(d.sum())
    al = a[..., 3]; mx = a[..., :3].max(2)
    src = (al >= 200) & (mx >= 28)
    if not src.any(): src = al >= 200
    if n0 and src.any():
        idx = ndimage.distance_transform_edt(~src, return_distances=False, return_indices=True)
        for c in range(3):
            ch = a[..., c]; ch[d] = ch[idx[0][d], idx[1][d]]
    nc = 0
    for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1)):
        if a[y, x, 3]: nc += 1; a[y, x, 3] = 0
    if not n0 and not nc: return 0, 0
    out = Image.fromarray(a, 'RGBA')
    if fmt == 'WEBP': out.save(p, 'WEBP', quality=92, method=6, exact=True)
    else: out.save(p, 'PNG', optimize=True)
    return n0, nc
if __name__ == '__main__':
    bk = sys.argv[sys.argv.index('--bk') + 1] if '--bk' in sys.argv else None
    for p in files():
        if bk:
            q = os.path.join(bk, os.path.relpath(p, ROOT)); os.makedirs(os.path.dirname(q), exist_ok=True)
            if not os.path.exists(q): shutil.copy2(p, q)
        n, c = fix(p)
        if n or c: print('%-36s viền tối %5d · góc %d' % (os.path.relpath(p, ROOT), n, c))
