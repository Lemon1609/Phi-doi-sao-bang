# V3.0 · Dev Test Mode: chèn dev30pre.js NGAY TRƯỚC mig30 (đầu trang — lớp cát dữ liệu phải chạy trước mọi mô-đun đọc localStorage)
#  và dev30.js cuối trang. Build gọi apply_html sau set01_rep. Ngày dựng ghi vào dòng PHIÊN BẢN trong Cài đặt.
import os, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/src/'
def mod(n): return '<script id="%s-js">' % n + open(R + n + '.js', encoding='utf-8').read() + '</script>'
def apply_html(h):
    assert 'id="dev30pre-js"' not in h and h.count('<script id="mig30-js">') == 1
    h = h.replace('<script id="mig30-js">', mod('dev30pre') + '<script id="mig30-js">', 1)
    d = mod('dev30').replace('__DUNG__', time.strftime('%d/%m/%Y %H:%M', time.localtime(time.time() + 7 * 3600)))
    i = h.rfind('</body>'); h = h[:i] + d + h[i:]
    assert h.count('id="dev30pre-js"') == 1 and h.count('id="dev30-js"') == 1
    print('dev30_rep: dev30pre trước mig30 · dev30 cuối trang'); return h
if __name__ == '__main__':
    import sys; h = open(sys.argv[1], encoding='utf-8').read(); open(sys.argv[2], 'w', encoding='utf-8').write(apply_html(h))
