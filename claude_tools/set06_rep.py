# V3.0 · Bộ #6 Siêu Nghiệm U Linh — bước dựng (build74_mau.py gọi apply_html sau v30a_rep) + vá nhanh bản đã dựng
#  · chèn mig30.js ĐẦU TIÊN (trước mọi <script>) — quy đổi save cũ 1 lần theo phiên bản
#  · chèn set06.js (chuyển nguồn nhận đồ nghỉ hưu, vòng khiên Bộ 6) + odw30.js (registry cánh Bạo Tẩu theo Bộ) ở cuối
#  · đổi tên hiển thị khe giữ chỗ: chiến cơ ô 0 · Giáp Long Viêm · Tên Lửa Trảm Không · Pháo Quang Thương; CT6 hợp thể đơn [0,0] (tàu 4 nghỉ hưu)
#  python3 claude_tools/set06_rep.py <vào.html> <ra.html>
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = 'Siêu Nghiệm U Linh'
PAIRS = [
 ('profiles=[{"name": "Nộ Hỏa Phượng Hoàng", "weapon": "Thiêu Đốt", "color": "#ff9655",', 'profiles=[{"name": "%s", "weapon": "Kim Quang Hologram", "color": "#5ff3ff",' % NEW, 1),
 ("const crafts=[{name:\"Nộ Hỏa Phượng Hoàng\",img:'playerShip1_blue.png',hp:5,shield:2,speed:325,weapon:0,desc:'Cân bằng tốc độ và phòng thủ. Khởi đầu bằng liên thanh.'}",
  "const crafts=[{name:\"%s\",img:'playerShip1_blue.png',hp:5,shield:2,speed:325,weapon:0,desc:'Chiến cơ hologram Bộ #6 · cân bằng tốc độ và phòng thủ. Khởi đầu bằng liên thanh.'}" % NEW, 1),
 ('"Giáp Long Viêm"', '"Giáp U Linh"', 2),
 ("'Tên Lửa Trảm Không'", "'Tên Lửa U Linh'", 1),
 ("['lance36','rail','Pháo Quang Thương']", "['lance36','rail','Tàu Con U Linh']", 1),
 ('[2,6],[0,3],[1,4]', '[2,6],[0,0],[1,4]', 1),   # CT6 = hợp thể đơn chiến cơ ô 0 (tàu 4 nghỉ hưu) — như CT4 [12,12]
]
def img_mod():
    # ảnh cánh Bạo Tẩu theo Bộ (giữ nền đen, WebP q88) → window.ODW30_IMG
    import base64, glob
    d = {}
    for f in sorted(glob.glob(ROOT + '/src/odw30img/*.webp')):
        d[os.path.basename(f)[:-5]] = 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
    import json
    return '<script id="odw30-img-js">window.ODW30_IMG=%s;</script>' % json.dumps(d)
def mod(n):
    return '<script id="%s-js">%s</script>' % (n, open(ROOT + '/src/%s.js' % n, encoding='utf-8').read())
def apply_html(h):
    for a, b, n in PAIRS:
        c = h.count(a); assert c == n, ('set06_rep', a[:70], c); h = h.replace(a, b)
    rest = h.count('Nộ Hỏa Phượng Hoàng'); h = h.replace('Nộ Hỏa Phượng Hoàng', NEW)   # nút / nhãn HTML cũ, chú thích, cốt truyện
    assert 'id="mig30-js"' not in h and 'id="odw30-img-js"' not in h
    i = h.find('<script'); h = h[:i] + mod('mig30') + h[i:]
    j = h.rfind('</body>'); h = h[:j] + mod('set06') + img_mod() + mod('odw30') + h[j:]
    print('set06_rep:', len(PAIRS), 'cặp · tên cũ còn', rest, '→ đổi · mig30 đầu trang · set06 + odw30 cuối'); return h
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    for sid in ('mig30-js', 'set06-js', 'odw30-img-js', 'odw30-js'):
        if 'id="%s"' % sid in h:
            i = h.index('<script id="%s">' % sid); j = h.index('</script>', i) + 9; h = h[:i] + h[j:]
    for a, b, n in PAIRS: h = h.replace(a, b)
    h = h.replace('Nộ Hỏa Phượng Hoàng', NEW)
    i = h.find('<script'); h = h[:i] + mod('mig30') + h[i:]
    j = h.rfind('</body>'); h = h[:j] + mod('set06') + img_mod() + mod('odw30') + h[j:]
    open(sys.argv[2], 'w', encoding='utf-8').write(h); print(round(len(h) / 1e6, 2), 'MB')
