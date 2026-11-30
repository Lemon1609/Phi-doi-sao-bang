# V2.6-B · cắt 6 tấm GPT Bộ #8 Lôi Thần Phong Bạo (nền đen #000) → ảnh nguồn trong src/
#  Dùng: python3 claude_tools/bo8_cat.py <thư mục có 93562.png 93563.png 93564_2.png 93565_2.png 93567_2.png 93568_2.png> [--ra <thư mục thử>]
#  Tách nền: vùng tối (max kênh < T) nối mép = nền → alpha theo độ sáng (giữ quầng / tia sét mảnh); phần còn lại:
#    'solid' (thân kim loại: tàu, giáp, giàn tên lửa, tàu con, rig) đặc 100 % · 'glow' (giáo sét, lôi cầu, cánh, đạn) alpha = min(1, sáng/A2).
#  Gom hình theo khối liền + trọng tâm (hình tràn qua đường chia ô vẫn đi đúng nhóm), không cắt cứng theo ô.
import sys, os, json, numpy as np
from PIL import Image, ImageEnhance
from scipy import ndimage as nd
args = sys.argv[1:]; RA = None
if '--ra' in args: i = args.index('--ra'); RA = args[i + 1]; del args[i:i + 2]
D = args[0]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(sub): p = os.path.join(RA or ROOT, sub) if not RA else os.path.join(RA, os.path.basename(sub)); os.makedirs(os.path.dirname(p), exist_ok=True); return p

def alpha_of(a, mode, T=30, A=46, A2=96):
    mx = a.max(2); low = mx < T
    lab, _ = nd.label(low)
    ids = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(ids))
    al = np.ones_like(mx) if mode == 'solid' else np.clip(mx / A2, 0, 1)
    al[bg] = np.clip(mx[bg] / A, 0, 1)
    al[(a < 10).all(2)] = 0
    er = nd.binary_dilation(bg, iterations=1) & ~bg
    al[er] = np.minimum(al[er], np.maximum(.55, np.clip(mx[er] / A, 0, 1)))
    rgb = np.where(al[..., None] > 0, np.clip(a / np.maximum(al[..., None], 1e-3), 0, 255), 0)
    return np.dstack([rgb, al * 255]).astype(np.uint8)

def groups(rgba, n, axis):
    """chia các khối liền thành n nhóm theo trọng tâm (axis 'x' | 'q' 2×2)."""
    m = rgba[..., 3] > 36
    lab, k = nd.label(nd.binary_dilation(m, iterations=3))
    sz = nd.sum(m, lab, range(1, k + 1)); cen = nd.center_of_mass(m, lab, range(1, k + 1))
    h, w = m.shape; out = [[] for _ in range(n)]
    for i, (v, (cy, cx)) in enumerate(zip(sz, cen)):
        if v < 40: continue
        g = (int(cy > h / 2) * 2 + int(cx > w / 2)) if axis == 'q' else min(n - 1, int(cx / (w / n)))
        out[g].append((i + 1, v))
    res = []
    for L in out:
        big = max(v for _, v in L); keep = [i for i, v in L if v >= big * .003]
        kk = nd.binary_dilation(np.isin(lab, keep), iterations=1)
        r = rgba.copy(); r[..., 3] = np.where(kk, r[..., 3], 0)
        ys, xs = np.where(r[..., 3] > 6)
        res.append(Image.fromarray(r[ys.min():ys.max() + 1, xs.min():xs.max() + 1]))
    return res

def sheet(name, n, axis, modes):
    a = np.asarray(Image.open(os.path.join(D, name)).convert('RGB')).astype(np.float32)
    outs = []
    for mode in set(modes):
        outs.append((mode, groups(alpha_of(a, mode), n, axis)))
    d = dict(outs); return [d[modes[i]][i] for i in range(n)]

def fit(im, size): k = size / max(im.size); return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
def save(im, sub, q=86):
    p = P(sub)
    if p.endswith('.png'): im.save(p, optimize=True)
    else: im.save(p, 'WEBP', quality=q, method=6)
    return p
def sang(im, b, s=1.0):
    rgb, a = im.convert('RGB'), im.getchannel('A'); rgb = ImageEnhance.Brightness(rgb).enhance(b)
    if s != 1: rgb = ImageEnhance.Color(rgb).enhance(s)
    rgb.putalpha(a); return rgb
def G(im):
    a = np.asarray(im)[..., 3] > 128; ys, xs = np.where(a); return ((np.ptp(xs) + 1) * (np.ptp(ys) + 1)) ** .5
def place512(im, k):
    big = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    if max(big.size) > 500: f = 500 / max(big.size); big = big.resize((round(big.width * f), round(big.height * f)), Image.LANCZOS)
    out = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); out.paste(big, (round(256 - big.width / 2), round(256 - big.height / 2)), big); return out

rep = {}
# ---- 93568_2: tau14 b1 · tàu con thường b1 b2 b3 ; 93562: tau14 b2 b3 b4 ; 93564_2: giáp · tên lửa · tàu con b4 · cánh Bạo Tẩu
s68 = sheet('93568_2.png', 4, 'q', ['solid'] * 4)
s62 = sheet('93562.png', 3, 'x', ['solid'] * 3)
s64 = sheet('93564_2.png', 4, 'q', ['solid', 'solid', 'solid', 'glow'])
s67 = sheet('93567_2.png', 4, 'q', ['solid', 'solid', 'solid', 'glow'])
s65 = sheet('93565_2.png', 4, 'q', ['solid', 'glow', 'glow', 'glow'])
s63 = sheet('93563.png', 3, 'x', ['solid'] * 3)
# cặp đạn SSS (ô dưới-phải 93567): tách trái (giáo sét tàu con) / phải (tên lửa vàng-cam)
def split2(im):
    a = np.asarray(im); col = (a[..., 3] > 30).any(0); xs = np.where(col)[0]
    gaps = [x for x in range(xs.min(), xs.max()) if not col[x]]; cut = gaps[len(gaps) // 2] if gaps else a.shape[1] // 2
    L = Image.fromarray(a[:, :cut]); R = Image.fromarray(a[:, cut:]); return L.crop(L.getchannel('A').getbbox()), R.crop(R.getchannel('A').getbbox())
lance, smis = split2(s67[3])
# --- tau14 6 bậc + _bt (khung 512, cùng 1 hệ số co: Tím cao/rộng ~ như chiến cơ Tím khác)
t1, t2, t3, t4 = s68[0], s62[0], s62[1], s62[2]
k = 470 / max(t3.width, t3.height * .95); k = min(k, 500 / max(t4.size))
T = {'thuong': t1, 'luc': sang(t1, 1.04, 1.06), 'lam': t2, 'tim': t3, 'tim5': t4, 'ss': sang(t4, 1.1, 1.08)}
for t, im in T.items():
    a = place512(im, k); save(a, 'src/ship309/tau14_%s.png' % t); save(sang(a, 1.22), 'src/ship309/tau14_%s_bt.png' % t)
rep['tau14'] = {t: list(im.size) for t, im in T.items()}
# --- đạn chính tau14 (giáo sét 93565 TR) cao 256, 4 bậc dùng chung hình (bậc do mã) · cánh Bạo Tẩu cả đôi (lật phải → trái)
for t in ('thuong', 'luc', 'lam', 'tim'): save(fit(s65[1], 256), 'src/evo21img/tau14_dan_%s.webp' % t)
wr = s64[3]; gap = 40; W2 = Image.new('RGBA', (wr.width * 2 + gap, wr.height), (0, 0, 0, 0))
W2.paste(wr.transpose(Image.FLIP_LEFT_RIGHT), (0, 0)); W2.paste(wr, (wr.width + gap, 0)); save(fit(W2, 768), 'src/evo21img/tau14_canh.webp')
save(fit(s65[2], 256), 'src/evo21img/tau14_song.webp')
# --- 3 món thường Bộ #8: storm_a (giáp) · storm_m (tên lửa 3 ống) · storm_s (tàu con 4 bậc)
save(fit(s64[0], 256), 'src/icon309/storm_a.png'); save(fit(s64[1], 256), 'src/icon309/storm_m.png'); save(fit(s68[1], 256), 'src/icon309/storm_s.png')
for i, im in enumerate([s68[1], s68[2], s68[3], s64[2]]): save(fit(im, 256), 'src/evo21img/wg_storm_s_%d.webp' % i)
for i in range(4): save(fit(lance, 256), 'src/evo21img/wg_storm_s_b%d.webp' % i)
save(fit(s64[3], 256), 'src/evo21img/wg_storm_s_wing.webp')
for i in range(4): save(fit(s65[3], 210), 'src/evo21img/tl_storm_m_%d.webp' % i)
# --- 3 món SSS: sss_storm_aegis (giáp) · sss_storm_missile (5 ống) · sss_storm_pod (tàu con)
save(fit(s67[0], 256), 'src/sss309/sss_storm_aegis.png'); save(fit(s67[1], 256), 'src/sss309/sss_storm_missile.png'); save(fit(s67[2], 256), 'src/sss309/sss_storm_pod.png')
for i in range(3): save(fit(s67[2], 256), 'src/evo21img/sw_sss_storm_pod_%d.webp' % i); save(fit(lance, 256), 'src/evo21img/sw_sss_storm_pod_b%d.webp' % i)
save(fit(s64[3], 256), 'src/evo21img/sw_sss_storm_pod_wing.webp')
for i in range(3): save(fit(smis, 210), 'src/evo21img/st_sss_storm_missile_%d.webp' % i)
save(fit(s67[2], 384), 'src/evo21img/sw_sss_storm_pod_i0.webp'); save(fit(s67[1], 384), 'src/evo21img/st_sss_storm_missile_i0.webp')
# --- CT8: dạng chiến cơ (3 mốc dùng chung, mốc do mã) · đạn chính giáo sét · Khiên Lôi Cầu · rig MechaRig2D
for i in (1, 2, 3): save(place512(s65[0], 470 / max(s65[0].size)), 'src/evo21img/ct8_f%d.webp' % i, 90); save(fit(s65[1], 256), 'src/evo21img/ct8_dan_%d.webp' % i)
save(fit(s64[3], 768), 'src/evo21img/ct8_canh.webp'); save(fit(s65[2], 384), 'src/evo21img/ct8_ult.webp')
save(fit(s65[2], 256), 'src/v26img/fx_loi_cau.webp')
kr = 399 / s63[0].height   # cùng 1 hệ số cho 3 phần rig (lõi cao 399 như CT1–CT7)
for im, nm in ((s63[0], 'core'), (s63[1], 'wing_r'), (s63[2], 'arm_r')): save(im.resize((round(im.width * kr), round(im.height * kr)), Image.LANCZOS), 'src/rig25/ct8_%s.webp' % nm, 86)
rep['kr'] = kr
rep['rig'] = {'core': list(s63[0].size), 'wing': list(s63[1].size), 'arm': list(s63[2].size)}
rep['lance'] = list(lance.size); rep['smis'] = list(smis.size)
print(json.dumps(rep))
