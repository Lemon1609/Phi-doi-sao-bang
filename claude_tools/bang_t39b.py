# Bảng T39b · V2.6-A sửa 6 nhóm. Dùng: python3 claude_tools/bang_t39b.py <thư mục anh/v26> <thư mục ảnh mới t39b> <ra.jpg>
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, N, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ft = ImageFont.truetype(F, 34); fh = ImageFont.truetype(F, 26); fs = ImageFont.truetype(F, 19)
def op(p):
    for b in (N, D):
        q = os.path.join(b, p)
        if os.path.exists(q): return Image.open(q).convert('RGB')
    return None
def crop(p, box, scale=1):
    im = op(p)
    if im is None: return None
    im = im.crop(box)
    return im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS) if scale != 1 else im
def fit(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
G = [
 ('1 · Cụm nút đáy tách vành ≥ 10 px (đo 13,2) · số nạp lớn giữa nút · vòng sáng 0,35 s khi chạm', 330,
  [(crop('btn_nap.png', (0, 1360, 340, 1688)), 'NẠP: số giây 17 px viền đen 2 px'), (crop('btn_ring.png', (0, 1360, 340, 1688)), 'CHẠM Bom: vòng nở 0,35 s'),
   (crop('btn_nap.png', (0, 1360, 780, 1688)), 'Cả hàng đáy (Tuyệt kỹ phải)')]),
 ('2 · Thanh máu kép + tim icon_hud_hp +15 % (16×15 → 18×17)', 150,
  [(crop('btn_ring.png', (0, 0, 780, 150)), 'Thanh trên HUD kim loại'), (crop('btn_ring.png', (0, 10, 150, 80), 2), 'Phóng to tim')]),
 ('3 · Khiên 3 cấp (thân giữa trống) · trang phục tương phản trên MechaRig2D', 340,
  [(crop('sh0.png', (40, 40, 300, 300), 1.3), 'Cấp 1: 1 cung cyan'), (crop('sh1.png', (40, 40, 300, 300), 1.3), 'Cấp 2: 2 cung + khía'), (crop('sh2.png', (40, 40, 300, 300), 1.3), 'Cấp 3: cung dày + mắt lục giác'),
   (op('rig/ct3_goc.png'), 'CT4 gốc (tím)'), (op('rig/ct3_class.png'), 'CT4 · Ám Chất Lưu Kim'), (op('rig/ct5_goc.png'), 'CT6 gốc (đỏ)'), (op('rig/ct5_limit.png'), 'CT6 · Kính Diện Băng Tinh')]),
 ('4 · Nhịp trận: READY → GO! · 3 mũi tên V trước băng · mưa tinh thể nổ boss · CHIẾN THẮNG 75 % trên HUD mới', 620,
  [(op('go_ready.png'), 'READY (cyan)'), (op('go_go.png'), 'GO! (cam vàng), ~0,9 s'), (crop('arr.png', (260, 120, 520, 560)), '3 mũi tên V đỏ 0,4 s'),
   (op('arr_band.png'), 'rồi băng CẢNH BÁO'), (crop('rain.png', (100, 0, 680, 860)), 'Mưa tinh thể hút về tàu'), (op('crest.png'), 'CHIẾN THẮNG ×0,75')]),
]
rows = []
for title, h, items in G:
    ims = []
    for im, c in items:
        if im is None: continue
        hh = h if im.height >= h * .5 else int(h * .55)
        ims.append((fit(im, hh), c))
    w = sum(i.width for i, _ in ims) + 16 * (len(ims) - 1)
    tw = int(ImageDraw.Draw(Image.new('RGB',(1,1))).textlength(title, font=fh)) + 10
    r = Image.new('RGB', (max(w, tw), h + 92), (10, 16, 30)); dr = ImageDraw.Draw(r)
    dr.text((0, 4), title, font=fh, fill=(120, 220, 255)); x = 0
    for im, c in ims:
        r.paste(im, (x, 44 + (h - im.height) // 2)); dr.text((x + 6, h + 56), c, font=fs, fill=(235, 240, 250)); x += im.width + 16
    rows.append(r)
W = max(r.width for r in rows) + 48
H = sum(r.height for r in rows) + 24 * len(rows) + 90
S = Image.new('RGB', (W, H), (6, 10, 20)); d = ImageDraw.Draw(S)
d.text((24, 22), 'T39b · V2.6-A sửa: cụm nút · tim · khiên 3 cấp · skin trên rig · READY→GO · cảnh báo V · mưa tinh thể · CHIẾN THẮNG 75 %', font=ft, fill=(255, 200, 80))
y = 84
for r in rows: S.paste(r, (24, y)); y += r.height + 24
S.save(OUT, quality=85); print(OUT, S.size)
