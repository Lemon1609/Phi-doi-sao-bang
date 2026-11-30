# Bảng T39 (bản HUD kim loại) · V2.6-A. Dùng: python3 claude_tools/bang_t39hud.py <thư mục anh/v26> <thư mục ảnh mới h3> <ra.jpg>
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
 ('1 · Trước / Sau trong trận: HUD 1 dải · nút buồng lái · chớp nòng · bóng đổ · hạt tiền cảnh · khiên mở 2 bên', 700,
  [(op('cmp_truoc.png'), 'TRƯỚC (V2.5)'), (op('cmp_sau.png'), 'SAU (V2.6-A HUD kim loại)'), (op('hud_warn.png'), 'Radar ! + vệt dẫn hướng'), (op('bt_thuong_full.png'), 'Bạo Tẩu: thanh nạp rãnh dưới')]),
 ('2 · Cận cảnh: thanh trên · cụm nút đáy 3 trạng thái · ô buff không tràn số', 210,
  [(crop('btn_day.png', (0, 0, 780, 130)), 'Thanh kép máu / Bạo Tẩu · điểm · ◈ · LED P · SÓNG · AUTO · Pause'),
   (crop('btn_day.png', (0, 1380, 780, 1688)), 'ĐẦY: đập 1↔1,05 + vệt xoay'), (crop('btn_nap.png', (0, 1380, 780, 1688)), 'NẠP: α .65 + vòng LED + %'),
   (crop('btn_cham.png', (0, 1380, 780, 1688)), 'CHẠM: lún .92 + chớp'), (crop('btn_day.png', (0, 620, 120, 720), 2), 'Ô buff 28 px')]),
 ('3 · MechaRig2D +0 / +3 / +10 + trang phục trên rig', 400,
  [(op('rig/t0.png'), '+0 (cánh .78, tay .88, 2 drone)'), (op('rig/t1.png'), '+3 (cánh .90, lõi vừa)'), (op('rig/t2.png'), '+10 (đủ + cánh V2.4-A)'), (op('rig/skin.png'), '+10 · Truyền Thuyết')]),
 ('4 · Bạo Tẩu Bộ Thường / Bộ Chiến Thần 4/4 · Thẻ Bộ · Hologram Kho · khiên 3 cấp · CHIẾN THẮNG', 470,
  [(op('bt_thuong.png'), 'Bộ 5 cấp 1 · cánh mini tàu con'), (op('bt_ct.png'), 'Bộ 5 cấp 2 · robot + vệ tinh'), (op('kho/kho_panel.png'), 'Thẻ Bộ 4/4'),
   (op('kho/kho_holo_pod.png'), 'Hologram + bia'), (op('sh0.png'), 'Khiên 1'), (op('sh1.png'), 'Khiên 2'), (op('sh2.png'), 'Khiên 3'), (op('t39/crest.png'), 'CHIẾN THẮNG')]),
]
rows = []
for title, h, items in G:
    ims = []
    for im, c in items:
        if im is None: continue
        hh = int(h * .55) if im.width == im.height and im.width < 400 else h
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
d.text((24, 22), 'T39 · V2.6-A · Hệ thống Bộ 4 món · HUD siêu thoáng kim loại · độ sống động chiến trường', font=ft, fill=(255, 200, 80))
y = 84
for r in rows: S.paste(r, (24, y)); y += r.height + 24
S.save(OUT, quality=85); print(OUT, S.size)
