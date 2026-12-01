# Bảng T40 · V2.6-B Bộ #8 Lôi Thần Phong Bạo. Dùng: python3 claude_tools/bang_t40.py <thư mục ảnh chup_t40.py> <ra.jpg>
#  5 hàng: Kho Bộ #8 · trận tau14 (6 lỗi đã sửa) · CT8 thẳng / lách · 3 mốc +0/+5/+10 · CT4 skin + Lôi Cầu. Ảnh 786×1704 (393×852 @2).
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ft = ImageFont.truetype(F, 34); fh = ImageFont.truetype(F, 26); fs = ImageFont.truetype(F, 19)
def op(p):
    q = os.path.join(D, p); return Image.open(q).convert('RGB') if os.path.exists(q) else None
def crop(p, box, scale=1):
    im = op(p)
    if im is None: return None
    im = im.crop(box)
    return im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS) if scale != 1 else im
def fit(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
ROB = (96, 560, 690, 1420)   # quanh robot (tâm x 393, y ~1047 px ảnh)
G = [
 ('1 · Kho Bộ #8 (Bộ THƯỜNG 4/4): giáp Lôi Hạch Hộ Giáp · tên lửa Liên Hoàn Lôi Đạn · tàu con Tụ Lôi Vệ Tinh đúng icon 93564 · nhãn LV nền tối · dòng cộng hưởng không lẫn với BỘ 8', 900,
  [(op('kho.png'), 'Kho tau14 + 3 món Bộ #8'), (crop('kho.png', (0, 1080, 786, 1560)), 'Thẻ BỘ 8 · dòng PHẨM CHẤT (cộng hưởng phẩm chất cũ) · 4 ô LV.x/y')]),
 ('2 · Trận tau14 Bộ #8 4/4 (tàu ở biên đáy mới 92): 2 tàu con đúng hình, ngang vai · Kỹ năng ôm cung trên Bom · nút vàng Bạo Tẩu góc phải · số buff trong khung', 900,
  [(op('tran.png'), 'Toàn màn (đang nạp 0 %)'), (crop('tran.png', (0, 1200, 786, 1704)), 'Đáy: đuôi lửa thoáng, 3 nút'), (crop('tran.png', (0, 1240, 330, 1704), 1.25), 'Cụm trái: Kỹ năng 46 / Bom 54'),
   (crop('tran_bt.png', (0, 1200, 786, 1704)), 'Bạo Tẩu: nút vàng đếm giây'), (crop('tran.png', (0, 600, 140, 760), 2), 'Ô buff ⬡: số trong lòng khung')]),
 ('3 · CT8 Lôi Thần Phong Bạo +10 dạng robot (rig): bay thẳng · lách gắt (khớp vai khóa)', 560,
  [(crop('ct8_thang.png', ROB), 'Bay thẳng'), (crop('ct8_lach.png', ROB), 'Lách gắt ~900 px/s')]),
 ('4 · 3 mốc tiến hóa CT8 + 3 SSS Phong Bạo đang xả đạn (rig cánh/tay .78/.88 → .90/.94 → 1,0)', 560,
  [(crop('moc_0.png', ROB), '+0 (SSS mốc 0)'), (crop('moc_5.png', ROB), '+5 (SSS mốc 1)'), (crop('moc_10.png', ROB), '+10 (SSS mốc 2)')]),
 ('5 · CT4 mặc Trang phục Truyền Thuyết (4 drone nhuộm cùng thân) · Lôi Cầu 3 vành vàng (giáp SSS Phong Bạo)', 560,
  [(crop('ct4.png', ROB), 'CT4 · Thâm Uyên Chân Lý'), (crop('cau.png', (213, 965, 573, 1325), 1.5), 'Lôi Cầu 3 vành vàng mờ quanh tau14 (α ≤ .32, dưới cung khiên cyan)')]),
]
rows = []
for title, h, items in G:
    ims = []
    for im, c in items:
        if im is None: continue
        ims.append((fit(im, h), c))
    w = sum(i.width for i, _ in ims) + 16 * (len(ims) - 1)
    tw = int(ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(title, font=fh)) + 10
    r = Image.new('RGB', (max(w, tw), h + 92), (10, 16, 30)); dr = ImageDraw.Draw(r)
    dr.text((0, 4), title, font=fh, fill=(120, 220, 255)); x = 0
    for im, c in ims:
        r.paste(im, (x, 44)); dr.text((x + 6, h + 56), c, font=fs, fill=(235, 240, 250)); x += im.width + 16
    rows.append(r)
W = max(r.width for r in rows) + 48
H = sum(r.height for r in rows) + 24 * len(rows) + 90
S = Image.new('RGB', (W, H), (6, 10, 20)); d = ImageDraw.Draw(S)
d.text((24, 22), 'T40 · V2.6-B Bộ #8 Lôi Thần Phong Bạo: Kho · trận tau14 (6 lỗi đã sửa) · CT8 robot · 3 mốc · skin CT4 + Lôi Cầu', font=ft, fill=(255, 200, 80))
y = 84
for r in rows: S.paste(r, (24, y)); y += r.height + 24
S.save(OUT, quality=85); print(OUT, S.size)
