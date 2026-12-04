# V3.0-B · tiền xử lý 4 ảnh chủ dự án gửi 02/12 (Chặng 2)
#  python3 claude_tools/v30b_cat.py <thư mục gốc: hangar_94037.png be_nut_94036.png ui_set_94033.png ct8_f3_94034.png> [SHIFT=0.15]
#  → src/v30bimg/{sanh_hangar,be_nut,thanh_dinh,ic_nhiemvu,ic_phucloi,ic_bosuutap,ic_thamhiem,ic_khobau,ic_cuahang}.webp + src/evo21img/ct8_f3.webp
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
G = sys.argv[1]; R = '/home/claude/phi-doi-sao-bang/src/'; O = R + 'v30bimg/'; os.makedirs(O, exist_ok=True)
SHIFT = float(os.environ.get('SHIFT', '0.15'))
def outer_mask(a, thr):
    """nền = vùng tối (max kênh ≤ thr) nối với mép ngoài (flood-fill từ biên vào)"""
    dark = a[..., :3].max(2) <= thr
    lab, n = ndi.label(dark)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    return np.isin(lab, list(edge))
def cutout(a, thr=18, soft=2):
    bg = outer_mask(a, thr)
    al = np.where(bg, 0, 255).astype(np.float32)
    # viền mềm: điểm tiền cảnh sát nền giảm alpha theo độ tối
    d = ndi.distance_transform_edt(~bg)
    m = (d <= soft) & ~bg
    lum = a[..., :3].max(2).astype(np.float32)
    al[m] = np.clip((lum[m] - thr) / 40 * 255, 0, 255)
    out = np.dstack([a[..., :3], al.astype(np.uint8)])
    return out, ~bg
def save(arr, name, q=90, size=None):
    im = Image.fromarray(arr, 'RGBA' if arr.shape[2] == 4 else 'RGB')
    if size: im = im.resize(size, Image.LANCZOS)
    im.save(O + name + '.webp', quality=q, method=6); return im.size
info = {}
# 1) hangar: phủ 390×844 DPR2 (780×1688), dịch nền lên SHIFT để vòng hologram nằm dưới đuôi tàu giữa Sảnh
h = Image.open(G + '/hangar_94037.png').convert('RGB'); W, H = 780, 1688
k = H / h.height; nw = int(round(h.width * k)); hb = h.resize((nw, H), Image.LANCZOS); x0 = (nw - W) // 2
hb = np.array(hb.crop((x0, 0, x0 + W, H))).astype(np.float32)
sh = int(round(H * SHIFT))  # dịch cả nền lên SHIFT·H; dải đáy lộ ra lấp bằng sàn lặp ngược tối dần (bị bệ nút đáy che)
out = np.zeros_like(hb); out[:H - sh] = hb[sh:]
fill = hb[H - sh:][::-1] * np.linspace(.85, .35, sh)[:, None, None]; out[H - sh:] = fill
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(O + 'sanh_hangar.webp', quality=82, method=6)
info['hangar'] = {'k': k, 'shift': SHIFT, 'ring_y_frac': (1300 * k - sh) / H}
# 2) bệ nút: tách nền đen từ mép
b = np.array(Image.open(G + '/be_nut_94036.png').convert('RGB'))
bo, fg = cutout(b, 12)
ys, xs = np.where(fg); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
bc = bo[y0:y1, x0:x1]; s = save(bc, 'be_nut', 88, (780, int(round(780 * (y1 - y0) / (x1 - x0)))))
info['be_nut'] = {'crop': [int(x0), int(y0), int(x1), int(y1)], 'size': s}
# 3) bộ UI: 7 khối liền (1 thanh + 6 icon), giữ lòng xanh đậm bên trong
u = np.array(Image.open(G + '/ui_set_94033.png').convert('RGB'))
uo, ufg = cutout(u, 14)
lab, n = ndi.label(ufg); sl = ndi.find_objects(lab)
comps = sorted([(int((lab[s_] == i + 1).sum()), i, s_) for i, s_ in enumerate(sl)], reverse=True)[:7]
comps = sorted(comps, key=lambda c: (c[2][0].start > 500, c[2][1].start))
names = ['thanh_dinh', 'ic_nhiemvu', 'ic_phucloi', 'ic_bosuutap', 'ic_thamhiem', 'ic_khobau', 'ic_cuahang']
for nm, (area, i, s_) in zip(names, comps):
    piece = uo[s_].copy(); piece[..., 3] = np.where(lab[s_] == i + 1, piece[..., 3], 0)
    if nm == 'thanh_dinh': sz = save(piece, nm, 90, (780, int(round(780 * piece.shape[0] / piece.shape[1]))))
    else: sz = save(piece, nm, 90, (128, int(round(128 * piece.shape[0] / piece.shape[1]))))
    info[nm] = {'box': [s_[1].start, s_[0].start, s_[1].stop, s_[0].stop], 'size': sz}
# 4) CT8 +10 (dạng chiến cơ mốc 3): tách nền, khung 512 (đệm 6 như ct1..7_f3; bản dựng nén ≤384)
c = np.array(Image.open(G + '/ct8_f3_94034.png').convert('RGB'))
co, cfg = cutout(c, 16)
# lòng vòng hào quang (đen tuyền, khép kín, > 1.500 px) cũng là nền; mảng giáp xám đậm (> 16) giữ nguyên
_d = (c.max(2) <= 10) & cfg; _l, _n = ndi.label(_d)
if _n:
    _a = ndi.sum(np.ones_like(_l), _l, range(1, _n + 1)); _big = [i + 1 for i, v in enumerate(_a) if v > 1500]
    _h = np.isin(_l, _big); _h = ndi.binary_dilation(_h, iterations=1) & (c.max(2) <= 26); co[_h, 3] = 0; cfg = cfg & ~_h
ys, xs = np.where(cfg); cc = co[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
im = Image.fromarray(cc, 'RGBA'); kk = 500 / max(im.size); im = im.resize((round(im.width * kk), round(im.height * kk)), Image.LANCZOS)
can = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); can.paste(im, ((512 - im.width) // 2, (512 - im.height) // 2), im)
can.save(R + 'evo21img/ct8_f3.webp', quality=92, method=6); info['ct8_f3'] = {'bbox': can.getbbox()}
json.dump(info, open(O + 'cat.json', 'w'), indent=1); print(json.dumps(info, indent=1))
