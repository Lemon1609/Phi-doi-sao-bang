# V3.0 · Bộ #1 Đột Kích Tiên Phong — bước dựng (build74_mau.py gọi apply_html sau set06_rep) + vá nhanh bản đã dựng
#  · đổi tên hiển thị khe: chiến cơ ô 5 (tàu 6) · Giáp Tiên Phong (orbital) · Tên Lửa Tiên Phong (comet36) · Tàu Con Tiên Phong (halo36)
#    (ô 5 trước đây trùng tên "Siêu Nghiệm U Linh" với chiến cơ Bộ 6 ô 0 → hết trùng)
#  · CT1 Thiên Vũ Cơ Hoàng hợp thể đơn [5,5] (tàu 9 nghỉ hưu — MIG30 v2), cả FusionBlueprints lẫn SSS_MODELS
#  · đội hình tàu con Battle28: khi bay chiến cơ Bộ 1 → offsetX = rộng chiến cơ/2 + rộng tàu con/2 + 12 (window.SET01SP, set01.js)
#  · chèn set01.js trước set06.js
#  python3 claude_tools/set01_rep.py <vào.html> <ra.html>
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = 'Đột Kích Tiên Phong'; OLD5 = 'Siêu Nghiệm U Linh'
PAIRS = [
 ("{name:\"%s\",img:'playerShip3_orange.png',hp:4,shield:2,speed:375,weapon:1,desc:'Cơn bão sấm sét. Bắn thêm 2 tia xuyên mỗi 2,4 giây; vũ khí đạn tỏa.'}" % OLD5,
  "{name:\"%s\",img:'playerShip3_orange.png',hp:4,shield:2,speed:375,weapon:1,desc:'Chiến cơ đột kích Bộ #1 · liên thanh hỏa lực dày; kỹ năng Bom Xung Kích quét đạn quanh thân.'}" % NEW, 1),
 ('{"name": "%s", "weapon": "Laser",' % OLD5, '{"name": "%s", "weapon": "Plasma Đột Kích",' % NEW, 1),
 ('<button data-craft="5">%s</button>' % OLD5, '<button data-craft="5">%s</button>' % NEW, 1),
 ('<span class="atlas-art craft-art craft5" aria-hidden="true"></span>%s</button>' % OLD5, '<span class="atlas-art craft-art craft5" aria-hidden="true"></span>%s</button>' % NEW, 1),
 ('// 5 · %s' % OLD5, '// 5 · %s' % NEW, 1),
 ('#6 %s →' % OLD5, '#6 %s →' % NEW, 1),
 ('Giáp Quỹ Đạo', 'Giáp Tiên Phong', 3),
 ("'Tên Lửa Thiên Kiếm'", "'Tên Lửa Tiên Phong'", 1),
 ("'Pháo Thiên Hoàn'", "'Tàu Con Tiên Phong'", 1),
 ('const pairs=[[5,8],', 'const pairs=[[5,5],', 1),
 ("second:'#64eaff',pair:[5,8],", "second:'#64eaff',pair:[5,5],", 1),
 ('const upper=player.y<H/2,space=', 'const upper=player.y<H/2,space=(window.SET01SP&&SET01SP())||(', 1),
 ('*(window.__L42&&window.SCALE42!==false?1.18:1),k=1-Math.pow(.78,dt*60);', '*(window.__L42&&window.SCALE42!==false?1.18:1)),k=1-Math.pow(.78,dt*60);', 1),
]
def mod(n):
    return '<script id="%s-js">%s</script>' % (n, open(ROOT + '/src/%s.js' % n, encoding='utf-8').read())
def apply_html(h):
    for a, b, n in PAIRS:
        c = h.count(a); assert c == n, ('set01_rep', a[:70], c); h = h.replace(a, b)
    assert 'id="set01-js"' not in h
    i = h.index('<script id="set06-js">'); h = h[:i] + mod('set01') + h[i:]
    print('set01_rep:', len(PAIRS), 'cặp · set01 trước set06'); return h
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    if 'id="set01-js"' in h:
        i = h.index('<script id="set01-js">'); j = h.index('</script>', i) + 9; h = h[:i] + h[j:]
    for a, b, n in PAIRS: h = h.replace(a, b)
    i = h.index('<script id="set06-js">'); h = h[:i] + mod('set01') + h[i:]
    open(sys.argv[2], 'w', encoding='utf-8').write(h); print(round(len(h) / 1e6, 2), 'MB')
