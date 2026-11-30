# Bảng T39 · V2.6-A Hệ thống Bộ 7. Dùng: python3 claude_tools/bang_t39.py <thư mục anh/v26> <ra.jpg>
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ft = ImageFont.truetype(F, 34); fh = ImageFont.truetype(F, 26); fs = ImageFont.truetype(F, 19)
def ld(p, h):
    im = Image.open(os.path.join(D, p)).convert('RGB'); return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
G = [
 ('1 · Trước / sau trong trận (tàu con có đạn riêng, P nhỏ, HUD dải trên, cột buff 26 px)',
  [('truoc_tran.png', 'TRƯỚC (V2.5)'), ('sau_tran.png', 'SAU (V2.6-A)'), ('t39/hud_warn.png', 'Radar cảnh báo + đường dẫn'), ('t39/hud_hit.png', 'Tia tóe trúng · % trên nút')], 700),
 ('2 · Rig Chiến Thần 3 mốc +0 / +3 / +10 + trang phục trên rig',
  [('rig/t0.png', '+0 (cánh .78, 2 drone)'), ('rig/t1.png', '+3 (cánh .90, lõi sáng)'), ('rig/t2.png', '+10 (đủ, cánh năng lượng)'), ('rig/skin.png', '+10 · Truyền Thuyết')], 420),
 ('3 · Bạo Tẩu: Bộ Thường (cánh mini tàu con) · Bộ Chiến Thần (robot + vệ tinh)',
  [('t39/bt_thuong.png', 'Bộ 5 cấp 1 · cánh mini'), ('t39/bt_ct.png', 'Bộ 5 cấp 2 · robot + vệ tinh'), ('pod0/rail.png', 'Đạn tàu con Thường'), ('pod1/rail.png', 'Đạn tàu con bậc cao')], 420),
 ('4 · Thẻ Bộ 4/4 · Kho hologram · khiên 3 cấp · chớp CHIẾN THẮNG',
  [('kho/kho_set.png', 'Thẻ BỘ trong Kho'), ('kho/kho_panel.png', '4 món + MẶC NHANH'), ('kho/kho_holo_pod.png', 'Hologram + mục tiêu'), ('t39/sh0.png', 'Khiên cấp 1'), ('t39/sh1.png', 'cấp 2'), ('t39/sh2.png', 'cấp 3'), ('t39/crest.png', 'CHIẾN THẮNG quét')], 520),
]
rows = []
for title, items, h in G:
    ims = []
    for p, c in items:
        if not os.path.exists(os.path.join(D, p)): continue
        q = Image.open(os.path.join(D, p)); hh = int(h * .5) if p.startswith('t39/sh') else h
        ims.append((ld(p, hh), c))
    w = sum(i.width for i, _ in ims) + 16 * (len(ims) - 1)
    r = Image.new('RGB', (w, h + 92), (10, 16, 30)); dr = ImageDraw.Draw(r)
    dr.text((0, 4), title, font=fh, fill=(120, 220, 255)); x = 0
    for im, c in ims:
        r.paste(im, (x, 44 + (h - im.height) // 2)); dr.text((x + 6, h + 56), c, font=fs, fill=(235, 240, 250)); x += im.width + 16
    rows.append(r)
W = max(r.width for r in rows) + 48
H = sum(r.height for r in rows) + 24 * len(rows) + 90
S = Image.new('RGB', (W, H), (6, 10, 20)); d = ImageDraw.Draw(S)
d.text((24, 22), 'T39 · V2.6-A · Hệ thống Bộ 4 món (7 bộ, 2 cấp) · tách đạn tàu con · dễ đọc chiến trường', font=ft, fill=(255, 200, 80))
y = 84
for r in rows: S.paste(r, (24, y)); y += r.height + 24
S.save(OUT, quality=86); print(OUT, S.size)
