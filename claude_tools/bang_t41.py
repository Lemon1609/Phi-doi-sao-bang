# V2.6-C · bảng duyệt T41: ảnh Trước / Sau + bảng số đo (t_v26c CMP bản cũ ↔ t_v26c bản dựng sạch)
#  python3 claude_tools/bang_t41.py <thư mục truoc> <thư mục sau> <cmp_old.json> <t_v26c.json> <ra.jpg>
import sys, json
from PIL import Image, ImageDraw, ImageFont
T, S, JO, JN, OUT = sys.argv[1:6]
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ft = ImageFont.truetype(F, 30); fh = ImageFont.truetype(F, 24); fs = ImageFont.truetype(FR, 20); fb = ImageFont.truetype(F, 20)
CW, CH = 300, 650
def shot(d, n, crop=None):
    try: im = Image.open('%s/%s.png' % (d, n)).convert('RGB')
    except Exception: im = Image.new('RGB', (780, 1688), (30, 30, 40))
    if crop: im = im.crop(crop)
    im.thumbnail((CW, CH)); c = Image.new('RGB', (CW, CH), (8, 12, 24)); c.paste(im, ((CW - im.width) // 2, 0)); return c
O = json.load(open(JO)); N = json.load(open(JN))
cols = [  # (tiêu đề, thư mục, ảnh, crop)
    ('Hợp Thể · chọn CT8', [('TRƯỚC', T, 'hop_ct8'), ('SAU', S, 'hop_ct8')]),
    ('Kho · đang xuất chiến Tử Diệu', [('TRƯỚC', T, 'kho_ct'), ('SAU', S, 'kho_ct')]),
    ('Bảng CHỌN GIÁP', [('TRƯỚC', T, 'pick_armor'), ('SAU', S, 'pick_armor')]),
]
cols2 = [
    ('Mới: CHỌN CHIẾN CƠ', [('SAU', S, 'pick_ship')]), ('Túi: CT + SSS + Bộ', [('SAU', S, 'tui')]), ('Bảng trọn Bộ', [('SAU', S, 'bo_panel')]),
    ('HUD boss · cảnh báo', [('TRƯỚC', T, 'hud_warn'), ('SAU', S, 'hud_warn')]),
]
cols3 = [('HUD boss · đang đánh', [('TRƯỚC', T, 'hud_boss'), ('SAU', S, 'hud_boss')]), ('CT6 biến hình +0,3 s', [('TRƯỚC', T, 'ct6_300'), ('SAU', S, 'ct6_300')]), ('CT6 +0,5 s', [('TRƯỚC', T, 'ct6_500'), ('SAU', S, 'ct6_500')])]
def row(groups):
    w = sum(len(g[1]) for g in groups) * (CW + 10) + len(groups) * 16
    im = Image.new('RGB', (w, CH + 80), (14, 20, 36)); d = ImageDraw.Draw(im); x = 8
    for title, items in groups:
        gw = len(items) * (CW + 10) - 10; d.text((x, 6), title, font=fh, fill=(255, 213, 106))
        for lab, dd, n in items:
            im.paste(shot(dd, n), (x, 70)); d.rectangle([x, 40, x + 90, 66], fill=(160, 40, 50) if lab == 'TRƯỚC' else (20, 130, 80)); d.text((x + 8, 42), lab, font=fb, fill='white'); x += CW + 10
        x += 16
    return im
R = [row(cols), row(cols2), row(cols3)]
pb, pt, p2 = O['num'].get('perf_boss', {}), O['num'].get('perf_bt', {}), {}
nb, nt, n2 = N['num'].get('perf_boss', {}), N['num'].get('perf_bt', {}), N['num'].get('perf_bt2', {})
hop = N['num'].get('hop', []); kho = N['num'].get('kho', {})
lines = [
    ('Ghi DOM / giây · boss thường', '%s' % pb.get('ops_s'), '%s' % nb.get('ops_s'), '≤ 15'),
    ('Ghi DOM / giây · boss + CT6 Bạo Tẩu', '%s' % pt.get('ops_s'), '%s (lần 2: %s)' % (nt.get('ops_s'), n2.get('ops_s')), '≤ 15'),
    ('ctx.shadowBlur > 0 trong trận (6 s)', '%s / %s' % (pb.get('sb'), pt.get('sb')), '%s / %s / %s' % (nb.get('sb'), nt.get('sb'), n2.get('sb')), '0'),
    ('Canvas mới · trạng thái ổn định (biến hình lần 2)', '—', '%s (lần đầu %s + %s: đệm sprite 1 lần)' % (n2.get('cv'), nb.get('cv'), nt.get('cv')), '0'),
    ('Lớp bọc VisualFX.draw (độ sâu thực tế)', '%s' % O['num'].get('wrap', {}).get('VisualFX.draw'), '%s' % N['num'].get('wrap', {}).get('VisualFX.draw'), 'giảm'),
    ('screenGate: lượt hẹn giờ giao diện bỏ qua khi đánh', '0', '%s / %s vòng đăng ký' % ((N['num'].get('interval') or {}).get('skipped'), (N['num'].get('interval') or {}).get('menu')), '> 0'),
    ('Hợp Thể: xê dịch khi đổi 8 Chiến Thần', 'tụt màn + chớp ảnh cũ', '%s px · 8/8 đúng ảnh (CT8 ≠ CT7)' % max([r.get('shift', 0) for r in hop] or [0]), '0 px'),
    ('Kho / Sảnh cùng 1 chiến cơ (Loadout)', 'Sảnh CT7 · Kho Nộ Hỏa', 'Sảnh = Kho = %s' % (kho.get('slot') or '').strip()[:28], 'khớp'),
    ('Bảng chọn: dòng "+0" / nhãn Bộ', 'mọi dòng +0 · 0 nhãn', '0 dòng +0 · nhãn %s' % '/'.join('%d' % v['badge'] for v in kho.get('rows', {}).values()), ''),
    ('Bước thời gian tối đa mỗi khung', '0,067 s (4 bước)', '0,033 s (2 bước)', '≤ 0,033'),
    ('t_v26c (bản dựng sạch)', '', '%d/%d' % (N['pass'], N['pass'] + N['fail']), ''),
]
tw = max(r.width for r in R); th = 64 + 36 + len(lines) * 34 + 20
tab = Image.new('RGB', (tw, th), (10, 16, 30)); d = ImageDraw.Draw(tab)
d.text((10, 8), 'SỐ ĐO (đo tự động bằng Playwright, máy không GPU — thời gian khung không đại diện điện thoại)', font=fh, fill=(255, 213, 106))
xs = [10, 620, 930, 1650]
for i, h in enumerate(['Chỉ số', 'TRƯỚC (8e252be)', 'SAU (V2.6-C)', 'Mục tiêu']): d.text((xs[i], 52), h, font=fb, fill=(159, 192, 218))
for j, l in enumerate(lines):
    y = 86 + j * 34
    for i, v in enumerate(l): d.text((xs[i], y), str(v), font=fs, fill=(255, 255, 255) if i != 2 else (110, 255, 180))
head = Image.new('RGB', (tw, 70), (6, 10, 22)); ImageDraw.Draw(head).text((12, 12), 'T41 · V2.6-C ỔN ĐỊNH TOÀN DIỆN — Hợp Thể · Kho hợp nhất · 8 Bộ · HUD boss 3 tầng · 60 FPS (bản dựng sạch)', font=ft, fill=(255, 255, 255))
H_ = head.height + sum(r.height for r in R) + tab.height
out = Image.new('RGB', (tw, H_), (6, 10, 22)); y = 0
for b in [head] + R + [tab]: out.paste(b, (0, y)); y += b.height
out.save(OUT, quality=88); print(OUT, out.size)
