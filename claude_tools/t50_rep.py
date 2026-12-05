# T50 · Tối ưu mượt UI + lực bắn / VFX: chèn src/t50.js cuối trang (sau t49_rep trong build74_mau.py).
#  Các mô-đun cũ gọi T50API / đã sửa thẳng trong src: ui17 (đọc trước ghi sau) · v2142 (gộp MutationObserver, hộp dừng sân khấu) · plume22 (lửa ≤ 0,6 thân)
#  · v24 (tia Bạo Tẩu nhịp ±12 % + dừng ở điểm cắt) · dan307 (Set #6 đạn thon + vệt) · pkc26 (nền ×1,2) · t49 (tia lửa đúng điểm chạm).
#  Vá nhanh bản đã dựng: python3 claude_tools/t50_va.py <vào> <ra>
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def apply_html(h):
    assert h.count('id="t50-js"') == 0
    js = open(ROOT + '/src/t50.js', encoding='utf-8').read(); assert '</script' not in js
    i = h.rfind('</body>'); h = h[:i] + '<script id="t50-js">' + js + '</script>' + h[i:]
    print('t50_rep: mô-đun t50 cuối trang'); return h
