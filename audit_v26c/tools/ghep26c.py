# Ghép ảnh kiểm kê thành tấm lưới có nhãn (tên màn + mô-đun phụ trách).
#  ui:   python3 ghep26c.py ui <thư mục có ui.json> <ra tiền tố>  (12 ô / tấm)
#  list: python3 ghep26c.py list <json [[tệp,nhãn1,nhãn2],...]> <ra.jpg> <số cột> <rộng ô> [tiêu đề] [crop x,y,w,h theo px ảnh]
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def wrap(d, t, f, w):
    out, cur = [], ''
    for word in t.split(' '):
        x = (cur + ' ' + word).strip()
        if d.textlength(x, font=f) <= w: cur = x
        else: out.append(cur); cur = word
    out.append(cur); return out
def sheet(items, cols, tw, title, out, crop=None):
    ims = []
    for fn, l1, l2 in items:
        im = Image.open(fn).convert('RGB')
        if crop and crop.get(os.path.basename(fn)): im = im.crop(crop[os.path.basename(fn)])
        k = tw / im.width; ims.append((im.resize((tw, int(im.height * k)), Image.LANCZOS), l1, l2))
    th = max(i[0].height for i in ims); lab = 74; pad = 10; tt = 60
    rows = (len(ims) + cols - 1) // cols
    S = Image.new('RGB', (cols * (tw + pad) + pad, tt + rows * (th + lab + pad) + pad), (7, 11, 22)); d = ImageDraw.Draw(S)
    d.text((pad, 16), title, font=ImageFont.truetype(FB, 26), fill=(255, 213, 106))
    f1 = ImageFont.truetype(FB, 17); f2 = ImageFont.truetype(FR, 13)
    for n, (im, l1, l2) in enumerate(ims):
        r, c = divmod(n, cols); x = pad + c * (tw + pad); y = tt + r * (th + lab + pad)
        d.rectangle([x - 2, y - 2, x + tw + 1, y + lab + th + 1], outline=(40, 64, 110))
        d.rectangle([x, y, x + tw - 1, y + lab - 2], fill=(15, 26, 51))
        d.text((x + 6, y + 4), wrap(d, l1, f1, tw - 12)[0], font=f1, fill=(255, 255, 255))
        for j, ln in enumerate(wrap(d, l2, f2, tw - 12)[:3]): d.text((x + 6, y + 27 + j * 15), ln, font=f2, fill=(127, 196, 255))
        S.paste(im, (x, y + lab))
    S.save(out, quality=86); print(out, S.size)
if sys.argv[1] == 'ui':
    D = sys.argv[2]; R = json.load(open(D + '/ui.json')); pre = sys.argv[3]
    for i in range(0, len(R), 12):
        part = R[i:i + 12]; n = i // 12 + 1
        sheet([(D + '/' + r['file'], '%02d · %s' % (R.index(r) + 1, r['name']), r['mod'] + ((' · LỖI JS: ' + r['errs'][0][:60]) if r['errs'] else '')) for r in part], 4, 300,
              'AUDIT_UI_%d · V2.6-C (85444e8) · 390×844 · ô %d–%d / %d' % (n, i + 1, i + len(part), len(R)), '%s_%d.jpg' % (pre, n))
else:
    L = json.load(open(sys.argv[2])); crop = json.loads(sys.argv[7]) if len(sys.argv) > 7 else None
    sheet(L, int(sys.argv[4]), int(sys.argv[5]), sys.argv[6] if len(sys.argv) > 6 else '', sys.argv[3], crop)
