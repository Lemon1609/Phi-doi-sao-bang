# T49 · Kho đồ & Game Feel: chèn mô-đun src/t49.js cuối trang (gọi sau v30b_rep trong build74_mau.py).
#  Các mô-đun cũ gọi vào T49API (v24c báo laser · v24e băng WARNING · tb309 quỹ đạo 'arc' · a10309 đạn tàu con Kho · u1v23 chỉ số Kho · hop309 Tiến bậc trước → sau) đã sửa thẳng trong src.
#  Vá nhanh bản đã dựng: python3 claude_tools/t49_va.py <vào> <ra>
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def apply_html(h):
    assert h.count('id="t49-js"') == 0
    js = open(ROOT + '/src/t49.js', encoding='utf-8').read(); assert '</script' not in js
    i = h.rfind('</body>'); h = h[:i] + '<script id="t49-js">' + js + '</script>' + h[i:]
    print('t49_rep: mô-đun t49 cuối trang'); return h
