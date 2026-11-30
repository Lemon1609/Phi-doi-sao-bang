# V2.6-A · cắt 4 khung HUD (93621) + 4 icon (93622) → src/hud26img/*.webp
#  nền đen nối với điểm hạt (mép ngoài + lòng rỗng) → alpha theo độ sáng (giữ quầng cyan / tia lửa), còn lại đặc 100 %
#  Dùng: python3 claude_tools/hud26_cat.py <thư mục có 93621.png 93622.png> <ra>
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage as nd
D, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
def cut(im, box, seeds, name, size, T=34, A=44):
    a = np.asarray(im.convert('RGB').crop(box)).astype(np.float32)
    mx = a.max(2); low = mx < T
    lab, _ = nd.label(low)
    bg = np.zeros_like(low)
    ids = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    for (x, y) in seeds: ids.add(lab[y - box[1], x - box[0]])
    ids.discard(0)
    for i in ids: bg |= lab == i
    al = np.ones_like(mx)
    al[bg] = np.clip(mx[bg] / A, 0, 1)
    # viền mềm 1 px giữa nền và kim loại
    er = nd.binary_dilation(bg, iterations=1) & ~bg
    al[er] = np.maximum(al[er] * .85, np.clip(mx[er] / A, 0, 1))
    rgb = np.where(al[..., None] > 0, np.clip(a / np.maximum(al[..., None], 1e-3), 0, 255), 0)
    rgba = np.dstack([rgb, al * 255]).astype(np.uint8)
    o = Image.fromarray(rgba, 'RGBA'); bb = o.getchannel('A').point(lambda v: 255 if v > 6 else 0).getbbox(); o = o.crop(bb)
    k = size / max(o.size); o = o.resize((max(1, round(o.width * k)), max(1, round(o.height * k))), Image.LANCZOS)
    p = os.path.join(OUT, name + '.webp'); o.save(p, 'WEBP', quality=int(os.environ.get('Q','76')), method=6); return p, o.size, os.path.getsize(p)
F = Image.open(os.path.join(D, '93621.png')); I = Image.open(os.path.join(D, '93622.png'))
R = [
 cut(F, (10, 200, 1245, 480), [(165, 340), (700, 318), (700, 418)], 'hud_hp_bar', 400),
 cut(F, (30, 650, 430, 1040), [(225, 845)], 'hud_btn_gold', 160),
 cut(F, (470, 655, 855, 1035), [(662, 845)], 'hud_btn_steel', 140),
 cut(F, (895, 685, 1225, 1000), [(1060, 845)], 'hud_slot_buff', 72),
 cut(I, (0, 0, 627, 627), [], 'icon_btn_skill', 112),
 cut(I, (627, 0, 1254, 627), [], 'icon_btn_bomb', 112),
 cut(I, (0, 627, 627, 1254), [], 'icon_btn_ult', 120),
 cut(I, (627, 627, 1254, 1254), [], 'icon_hud_hp', 64),
]
for r in R: print(*r)
print('tổng', sum(r[2] for r in R), 'byte')
