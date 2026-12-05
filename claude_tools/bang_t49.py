# T49 · ghép bảng duyệt Kho đồ & Game Feel.  python3 claude_tools/bang_t49.py <thư mục sau> <thư mục trước> <ra.jpg>
import sys
from PIL import Image, ImageDraw, ImageFont
SAU, TRUOC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(n, b=True): return ImageFont.truetype(F if b else FR, n)
TW, TH, CAP, PAD = 260, 563, 46, 10
ROWS = [
 ('1 · GIAO DIỆN CHÍNH', [(TRUOC, 'lob', 'Sảnh · TRƯỚC'), (SAU, 'lob', 'Sảnh · SAU: nền vũ trụ sâu, 2 cột sườn lên thanh đầu'), (TRUOC, 'kho', 'Kho · TRƯỚC'),
   (SAU, 'kho', 'Kho · SAU: bắn thử đủ bộ, 4 chỉ số + Lực Chiến, NÂNG CẤP / TIẾN HÓA'), (SAU, 'khopod', 'Kho · soi Tàu con: chiến cơ thành hologram'), (SAU, 'bag', 'Túi đồ: hạng B/A/S góc trái + ▶ BẮN THỬ')]),
 ('2 · NÂNG CẤP · TIẾN HÓA · BÁCH KHOA', [(SAU, 'up', 'Nâng cấp: Tự động chọn xanh dương'), (SAU, 'adv', 'Tiến hóa: Trước → Sau (mũi tên xanh lá)'), (SAU, 'ht', 'Chiến Thần Tiến bậc: Trước → Sau'),
   (SAU, 'pvpod', 'Popup BẮN THỬ Tàu con: bóng hologram + bung cánh'), (SAU, 'cxship', 'Bách khoa lưới 4 cột + hạng'), (SAU, 'cxpv', 'Bách khoa → popup Tên lửa bay cong + vệt đuôi')]),
 ('3 · TRONG TRẬN', [(TRUOC, 'endless', 'Vô tận · TRƯỚC (địa hình)'), (SAU, 'endless', 'Vô tận · SAU: vũ trụ parallax 3 lớp'), (SAU, 'hit', 'Nháy sáng + tia lửa + tinh thể hút về tàu, sóng = vạch dọc phải'),
   (SAU, 'bomb', 'Bom: cầu năng lượng nở từ tâm màn'), (SAU, 'laser', 'Báo laser 0,9 s: chỉ đỏ + dấu ! mép trên'), (SAU, 'warn', 'Boss vào: băng WARNING sọc chạy ngang')]),
]
W = PAD + len(ROWS[0][1]) * (TW + PAD); Hh = 70 + len(ROWS) * (36 + TH + CAP + PAD) + 40
c = Image.new('RGB', (W, Hh), (8, 14, 28)); d = ImageDraw.Draw(c)
d.text((PAD, 14), 'T49 · KHO ĐỒ & GAME FEEL · POLISH CHUYỂN ĐỘNG & VFX', font=font(26), fill=(255, 226, 122))
d.text((PAD, 46), 'Bản dựng sạch 05/12 · 390×844 · chỉ hình + bố cục, 0 đổi sát thương / kinh tế · chụp headless (không GPU)', font=font(14, False), fill=(170, 200, 230))
y = 70
for title, tiles in ROWS:
    d.rectangle([PAD, y + 4, W - PAD, y + 30], fill=(14, 34, 68)); d.text((PAD + 8, y + 8), title, font=font(16), fill=(120, 210, 255)); y += 36
    for k, (dr, nm, cap) in enumerate(tiles):
        x = PAD + k * (TW + PAD)
        try: im = Image.open('%s/%s.png' % (dr, nm)).convert('RGB').resize((TW, TH), Image.LANCZOS)
        except Exception: im = Image.new('RGB', (TW, TH), (30, 30, 30))
        c.paste(im, (x, y)); col = (255, 140, 120) if 'TRƯỚC' in cap else (46, 123, 230)
        d.rectangle([x - 1, y - 1, x + TW, y + TH], outline=col, width=2)
        words, line, lines = cap.split(' '), '', []
        for w in words:
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=font(12)) > TW - 4: lines.append(line); line = w
            else: line = t
        lines.append(line)
        for i, l in enumerate(lines[:3]): d.text((x + 2, y + TH + 4 + i * 14), l, font=font(12), fill=(230, 240, 255))
    y += TH + CAP + PAD
d.text((PAD, Hh - 30), 'Cờ tắt: window.T49=false · từng phần T49UI · T49RK · T49LOB · T49KHO · T49PV · T49BG · T49HIT · T49MIS · T49LAS · T49GEM · T49BOMB · T49WARN · T49WAVE', font=font(13, False), fill=(150, 180, 210))
c.save(OUT, quality=86); print(OUT, c.size)
