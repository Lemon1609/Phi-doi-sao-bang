# V3.0 · Set #2 Pháo Đài Thiết Giáp — bước dựng (build74_mau.py gọi apply_html sau set01_rep) + vá nhanh bản đã dựng
#  · mô tả chiến cơ ô 9 + tên kỹ năng S/SS cũ ("Hạm Đội Tinh Hà…") → viết lại theo Set #2; màu hồ sơ tím → vàng
#  · chèn set02.js ngay sau set01.js (cần SET01API); odw30.js (đã chèn cuối trang) tự đọc ảnh vệ tinh từ src/odw30img/set02_turret.webp
#  python3 claude_tools/set02_rep.py <vào.html> <ra.html>
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [
 ("desc:'Quân Đoàn · Chín phù du pháo hội tụ.'}", "desc:'Set #2 · trọng pháo liên thanh; kỹ năng Trận Địa Pháo Kích: các trụ pháo bắn cột đạn xuyên dọc; Bạo Tẩu triển khai 4 pháo tháp vệ tinh yểm trợ.'}", 1),
 ("{s:'Hạm Đội Tinh Hà Tập Kích',ss:'Tinh Hà Pháo Hạm Tổng Công Kích',cd:15,d:[2.8,3.2],m:[7.6,10.8],col:'#ff5aa8',fx:'fleet'}",
  "{s:'Trận Địa Pháo Kích',ss:'Pháo Đài Tổng Hỏa Lực',cd:15,d:[2.8,3.2],m:[7.6,10.8],col:'#f5b301',fx:'fleet'}", 1),
 ('"weapon": "Quân Đoàn", "color": "#bd9bff", "rate": 0.3}', '"weapon": "Trọng Pháo Thiết Giáp", "color": "#f5b301", "rate": 0.3}', 1),   # hồ sơ ô 9 (tên còn "Tinh Hà Thủ Vọng" lúc này, đổi ở bước sau)
]
def mod(n):
    return '<script id="%s-js">%s</script>' % (n, open(ROOT + '/src/%s.js' % n, encoding='utf-8').read())
def apply_html(h):
    for a, b, n in PAIRS:
        c = h.count(a); assert c == n, ('set02_rep', a[:70], c); h = h.replace(a, b)
    assert 'id="set02-js"' not in h
    i = h.index('<script id="set06-js">'); h = h[:i] + mod('set02') + h[i:]
    print('set02_rep:', len(PAIRS), 'cặp · set02 trước set06'); return h
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    if 'id="set02-js"' in h:
        i = h.index('<script id="set02-js">'); j = h.index('</script>', i) + 9; h = h[:i] + h[j:]
    for a, b, n in PAIRS: h = h.replace(a, b)
    i = h.index('<script id="set06-js">'); h = h[:i] + mod('set02') + h[i:]
    open(sys.argv[2], 'w', encoding='utf-8').write(h); print(round(len(h) / 1e6, 2), 'MB')
