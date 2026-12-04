# V3.0-B · Chặng 2: chèn mô-đun v30b (+ ảnh V30B_IMG) và vài cặp thay chuỗi trên bản dựng (gọi sau v30a_rep trong build74_mau.py)
#  python3 claude_tools/v30b_rep.py <vào.html> <ra.html>   (vá nhanh bản đã dựng: thay luôn khối các mô-đun src đã sửa)
import sys, os, base64, glob, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [
 # sân khấu Sảnh: nền Hangar đã có vòng hologram dưới đuôi tàu → tắt 3 elip màu + dịu quầng của hangar-v41
 ("g.save();g.globalCompositeOperation='lighter';const cx=SW/2,py=shipY+40*k;for(let j=0;j<3;j++){",
  "g.save();g.globalCompositeOperation='lighter';const cx=SW/2,py=shipY+40*k;if(!window.__h30)for(let j=0;j<3;j++){", 1),
 # khung trận (nguồn chép lên sân khấu Sảnh): khi Sảnh V3.0 hiện, vẽ ở độ nét LOBRS30 (= DPR thiết bị × độ phóng sân khấu, trần 2,4) thay vì DPR NHẸ 1,0 — hết mờ chiến cơ / tàu con ở Sảnh
 ("const dpr = Number.isFinite(value) && value > 0 ? Math.min(value, window.GFX66==='light'?1.5:2, window.RS105||9) : 1;",
  "const dpr = window.LOBRS30>0 ? window.LOBRS30 : Number.isFinite(value) && value > 0 ? Math.min(value, window.GFX66==='light'?1.5:2, window.RS105||9) : 1;", 1),
 ("g.globalAlpha=.5+.5*hot;g.fillStyle=hg;g.fillRect(0,0,SW,SH);g.restore();",
  "g.globalAlpha=(.5+.5*hot)*(window.__h30?.3:1);g.fillStyle=hg;g.fillRect(0,0,SW,SH);g.restore();", 1),
]
IMGS = ['sanh_hangar', 'be_nut', 'thanh_dinh', 'ic_nhiemvu', 'ic_phucloi', 'ic_bosuutap', 'ic_thamhiem', 'ic_khobau', 'ic_cuahang']
def module():
    js = open(ROOT + '/src/v30b.js', encoding='utf-8').read()
    d = ','.join('"%s":"data:image/webp;base64,%s"' % (k, base64.b64encode(open(ROOT + '/src/v30bimg/%s.webp' % k, 'rb').read()).decode()) for k in IMGS)
    return '<script id="v30b-img-js">window.V30B_IMG={' + d + '};</script><script id="v30b-js">' + js + '</script>'
def apply_html(h):
    for a, b, n in PAIRS:
        c = h.count(a); assert c == n, ('v30b_rep', a[:80], c); h = h.replace(a, b)
    assert h.count('id="v30b-js"') == 0
    i = h.rfind('</body>'); h = h[:i] + module() + h[i:]
    print('v30b_rep:', len(PAIRS), 'cặp · mô-đun v30b'); return h
# vá nhanh: thay khối <script id="X-js"> bằng nội dung src/X.js (chỉ dùng cho mô-đun chèn nguyên văn, không có rep của build)
def swap(h, sid, path):
    i = h.index('<script id="%s">' % sid); j = h.index('</script>', i); s = open(path, encoding='utf-8').read()
    return h[:i] + '<script id="%s">' % sid + s + h[j:]
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    if 'id="v30b-js"' in h:
        i = h.index('<script id="v30b-img-js">'); j = h.index('</script>', h.index('<script id="v30b-js">')) + 9; h = h[:i] + h[j:]
    else:
        for a, b, n in PAIRS: h = h.replace(a, b)
    i = h.rfind('</body>'); h = h[:i] + module() + h[i:]
    open(sys.argv[2], 'w', encoding='utf-8').write(h); print(round(len(h) / 1e6, 2), 'MB')
