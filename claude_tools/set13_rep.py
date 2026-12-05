# V3.0 · KHUNG 13 SET (chủ dự án 05/12 12:11). Build gọi apply_html ngay sau t47_rep.
#  1) Công thức 7 Chiến Thần mới (FusionBlueprints.pairs = SSS_RECIPES): #G0 [5,9] · #G-A2 [11,13] · #G2 [7,6] · (CT4 nghỉ hưu, chặn ở find) ·
#     #G3 [2,10] · #G1 [0,1] · #G4 [4,12] · #G-A1 [13,3]   (giữ chỉ số mẫu cũ → không phải đổi atlas / rig / save)
#  2) Đổi tên chiến cơ theo tên Set (toàn trang, trừ khối dữ liệu sets26-js): mở lại ô tàu 4 = Hỏa Phượng Hoàng …
#  3) Gỡ cấu hình cánh / tia / cột sáng cũ của SuperForms V2 cho 10 ô tàu (tàn dư bộ cũ — T47 quy tắc xóa sạch).
#  4) Chèn set13.js trước dev30.js.
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [
    ("const pairs=[[5,5],[10,11],[7,9],[12,12],[2,6],[0,0],[1,4],[13,1]];",
     "const pairs=[[5,9],[11,13],[7,6],[12,12],[2,10],[0,1],[4,12],[13,3]];/* V3.0 khung 13 Set (05/12): công thức mới · ô 3 = CT4 nghỉ hưu */", 1),
    ("const find=(a,b)=>pairs.findIndex(p=>p.includes(a)&&p.includes(b)&&(a!==b||p[0]===p[1]));",
     "const find=(a,b)=>pairs.findIndex((p,i)=>!(i===3&&window.SET13!==false)&&p.includes(a)&&p.includes(b)&&(a!==b||p[0]===p[1]));", 1),
]
# tên chiến cơ → tên Set (thứ tự: đổi 'Thần Ma Dị Hình' của ô 3 TRƯỚC khi ô 4 nhận tên đó)
NAMES = [
    ('Thần Ma Dị Hình', 'Hỏa Phượng Hoàng'),      # ô 3 (mở lại) · Set #4
    ('Trí Tuệ Thự Quang', 'Thần Ma Dị Hình'),     # ô 4 · Set #11
    ('Cực Quang Ảo Ảnh', 'Thiên Khung Ảo Ảnh'),   # ô 1 · Set #7
    ('Phần Thiên Chiến Chuẩn', 'Phần Thiên Chiến Ưng'),  # ô 7 · Set #8
    ('Tinh Hà Thủ Vọng', 'Pháo Đài Thiết Giáp'),  # ô 9 · Set #2
    ('Thôn Tinh Chiến Cơ', 'Hố Đen Chân Không'),  # ô 10 · Set #12
    ('Thời Không Lữ Khách', 'Ám Ảnh Lưỡi Liềm'),  # ô 11 · Set #5
    ('Hư Không Đế Vương', 'Thiên Đế Ngân Hà'),    # ô 12 · Set #13
    ('Lôi Ưng Phong Bạo', 'Lôi Đình Bão Sét'),    # ô 13 · Set #3
]
SF = ("const makeSuperV2=(id,cfg={})=>{",
      "/* V3.0 khung 13 Set: gỡ cánh / tia / cột / vật thể cũ của 10 ô tàu (tàn dư bộ cũ; Bạo Tẩu theo nhóm Set ở odw30). Về cũ: window.SF13=false */"
      "(()=>{if(window.SF13===false)return;try{for(let i=0;i<10;i++){const T=SUPER_V2_THEMES[i];if(!T)continue;T.rig=[];T.rays=Object.assign({},T.rays,{n:0});"
      "if(T.cols)T.cols=Object.assign({},T.cols,{list:[]});T.extras=[];T.motes=null;delete T.pods;delete T.wing;T.name='SET';}}catch(e){}})();\n"
      "const makeSuperV2=(id,cfg={})=>{")
def mod(n):
    return '<script id="%s-js">%s</script>' % (n, open(ROOT + '/src/%s.js' % n, encoding='utf-8').read())
def rename(h):
    i = h.index('<script id="sets26-js">'); j = h.index('</script>', i) + 9
    body = h[:i] + '\x02' + h[j:]; keep = h[i:j]
    for k, (a, b) in enumerate(NAMES): body = body.replace(a, '\x01%d\x01' % k)
    for k, (a, b) in enumerate(NAMES): body = body.replace('\x01%d\x01' % k, b)
    return body.replace('\x02', keep)
def apply_html(h):
    for a, b, n in PAIRS:
        c = h.count(a); assert c == n, ('set13_rep', a[:70], c); h = h.replace(a, b)
    assert h.count(SF[0]) == 1; h = h.replace(SF[0], SF[1])
    h = rename(h)
    assert 'id="set13-js"' not in h and h.count('<script id="dev30-js">') == 1
    h = h.replace('<script id="dev30-js">', mod('set13') + '<script id="dev30-js">', 1)
    print('set13_rep: công thức 7 CT · đổi tên %d chiến cơ · gỡ SuperForms cũ · chèn set13' % len(NAMES)); return h
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read(); open(sys.argv[2], 'w', encoding='utf-8').write(apply_html(h))
