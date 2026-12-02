# Đo độ chói vùng đạn trên ảnh chụp 390×844 DPR2 (đọc pixel, không chạy game)
#  python3 do_sang26c.py <thư mục dan_b*.png> <ra.json>
import sys, glob, os, json
import numpy as np
from PIL import Image
out = {}
for f in sorted(glob.glob(sys.argv[1] + '/dan_b*_*.png')):
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.int16); h, w, _ = a.shape
    z = a[int(h * .12):int(h * .86), :, :]  # bỏ HUD trên + nút đáy
    L = .2126 * z[..., 0] + .7152 * z[..., 1] + .0722 * z[..., 2]
    clip = (z.min(axis=2) >= 245).mean() * 100          # trắng cháy (cộng sáng chồng)
    hot = (L >= 200).mean() * 100
    dim = ((L >= 60) & (L < 120)).mean() * 100
    # đỏ đậm điển hình đạn địch (viền #2B000E + lõi đỏ/hồng)
    red = ((z[..., 0] > 180) & (z[..., 1] < 90) & (z[..., 2] < 120)).mean() * 100
    out[os.path.basename(f)[:-4]] = {'clip%': round(clip, 2), 'L>=200%': round(hot, 2), 'L_tb': round(float(L.mean()), 1), 'do_dam%': round(red, 2)}
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, v)
