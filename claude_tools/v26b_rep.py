# V2.6-B · Bộ #8 Lôi Thần Phong Bạo: chiến cơ thứ 14 (tau14, chỉ số 13) + 3 món thường + 3 SSS + Chiến Thần CT8.
#  Build gọi: h = v26b_rep.apply_html(h, quick=False)   (sau v26_rep.apply_build)
#  Vá nhanh lên 1 bản đã dựng có V2.6-A: python3 claude_tools/v26b_rep.py <vào.html> <ra.html>  (quick=True: nhúng thêm ảnh tau14/Bộ #8 vì bản cũ không có)
#  Số chiến cơ lấy từ biến toàn cục NC14 (= crafts.length, khai báo ngay sau mảng crafts); vòng lặp cố định 13 tàu được đổi sang NC14.
import sys, os, re, json, glob, base64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
TAU14 = "{name:\"Lôi Ưng Phong Bạo\",img:'playerShip2_green.png',hp:5,shield:2,speed:372,weapon:1,desc:'Phong Bạo · Giáo sét xuyên tốc độ cao; cấp tối đa phóng sét chuỗi.'}"
PAIRS = [
 # mảng chiến cơ +1 · số chiến cơ toàn cục
 ("desc:'Phán Quyết Thứ Nguyên · Đạn cắt chéo; chỉ còn boss thì chụm thành 1 tia tối thượng.'}];",
  "desc:'Phán Quyết Thứ Nguyên · Đạn cắt chéo; chỉ còn boss thì chụm thành 1 tia tối thượng.'}," + TAU14 + "];", 1),
 ('{"name": "Hư Không Đế Vương", "weapon": "Phán Quyết Thứ Nguyên", "color": "#ffd36a", "rate": 0.26}];',
  '{"name": "Hư Không Đế Vương", "weapon": "Phán Quyết Thứ Nguyên", "color": "#ffd36a", "rate": 0.26}, {"name": "Lôi Ưng Phong Bạo", "weapon": "Giáo Sét", "color": "#18e0ff", "rate": 0.2}];', 1),
 # tau14: giáo sét xuyên tốc độ cao (2→5 giáo theo nấc P, bay nhanh ×1,25); hệ lôi (ELEMENT_OF mặc định 'lightning' → nấc 5 nảy sét 3 mục tiêu)
 ("else{for(let k=0;k<(l===4?9:4);k++){const x=(k-((l===4?9:4)-1)/2)*12;add(x,-x*.001,{type:'plasma',r:5+l,blast:true});}}",
  "else if(id===13){const m=Math.min(5,1+Math.ceil(n/2));for(let k=0;k<m;k++)add((k-(m-1)/2)*11,(k-(m-1)/2)*.012,{type:'needle',r:3.4+l*.9,piercing:true,vx:Math.sin((k-(m-1)/2)*.012)*spec.speed*1.25,vy:-Math.cos((k-(m-1)/2)*.012)*spec.speed*1.25});}\n else{for(let k=0;k<(l===4?9:4);k++){const x=(k-((l===4?9:4)-1)/2)*12;add(x,-x*.001,{type:'plasma',r:5+l,blast:true});}}", None),
 # 3 món thường Bộ #8 (cơ chế mượn món gốc cùng hệ lôi, hình riêng): đăng ký NGAY sau danh mục gốc để Campaign36 / Progress nạp save không lọc mất
 ("['halo36','prism','Pháo Thiên Hoàn']])GearCatalog[id]={...GearCatalog[base],name,behavior:base};",
  "['halo36','prism','Pháo Thiên Hoàn']])GearCatalog[id]={...GearCatalog[base],name,behavior:base};\nfor(const [id,base,name] of [['storm_a','reactive','Lôi Hạch Hộ Giáp'],['storm_m','thunder','Liên Hoàn Lôi Đạn'],['storm_s','rail','Tụ Lôi Vệ Tinh']])GearCatalog[id]={...GearCatalog[base],name,behavior:base,color:'#18e0ff',set8:1};/* V2.6-B Bộ #8 */", 1),
 # sở hữu chiến cơ: bộ lọc chỉ số < 13 → < NC14 (không thì tau14 bị xóa khỏi save khi nạp)
 ("filter(i=>Number.isInteger(i)&&i>0&&i<13)", "filter(i=>Number.isInteger(i)&&i>0&&i<NC14)", None),
 ("w[k]||=Array(13).fill(v);while(w[k].length<13)w[k].push(v);", "w[k]||=Array(NC14).fill(v);while(w[k].length<NC14)w[k].push(v);", None),
 ("crafts:Array(13).fill(''),craftEnhancements:Array(13).fill(0),craftFragments:Array(13).fill(0),craftLevels:Array(13).fill(1)",
  "crafts:Array(NC14).fill(''),craftEnhancements:Array(NC14).fill(0),craftFragments:Array(NC14).fill(0),craftLevels:Array(NC14).fill(1)", None),
]
SKIP_LOOP = "fillStyle='#d49b70';for(let i=0;i<13;i++)"   # vẽ thiên thạch, không phải vòng chiến cơ
def apply_html(h, quick=False):
    for a, b, n in PAIRS:
        c = h.count(a)
        assert (c == n) if n else c >= 1, (a[:90], c)
        h = h.replace(a, b)
    # số chiến cơ toàn cục, khai báo trước MỌI script (Workshop / Campaign36 dựng mảng theo nó lúc nạp)
    i = h.find('<script'); h = h[:i] + '<script id="nc14-js">var NC14=14;</script>' + h[i:]
    # vòng lặp cố định 13 chiến cơ → NC14 (trừ chỗ vẽ thiên thạch)
    h = h.replace(SKIP_LOOP, "fillStyle='#d49b70';for(let i=0;i<13;i+=1)")
    n1 = h.count('for(let i=0;i<13;i++)'); h = h.replace('for(let i=0;i<13;i++)', 'for(let i=0;i<NC14;i++)')
    n2 = h.count('[...Array(13).keys()]'); h = h.replace('[...Array(13).keys()]', '[...Array(NC14).keys()]')
    n3 = h.count('o.idx<13'); h = h.replace('o.idx<13', 'o.idx<NC14')
    for a, b in (('id<0||id>12)', 'id<0||id>=NC14)'), ('i<0||i>12', 'i<0||i>=NC14'), ('d[keys[5]]>12)', 'd[keys[5]]>=NC14)'), ('[9,10,13].includes(', '[9,10,13,NC14].includes(')):
        print('  ', a, h.count(a)); h = h.replace(a, b)
    n4 = h.count('P.slice(0,13)'); h = h.replace('P.slice(0,13)', 'P.slice(0,NC14)')
    print('v26b NC14:', n1, n2, n3, n4)
    if quick:   # ảnh tau14 / Bộ #8 phải có TRƯỚC các mô-đun dựng bộ đệm ảnh lúc nạp → chèn ngay sau khối ảnh evo21 (sau ship118-art)
        i = h.find('<script id="evo21-img-js">'); j = h.find('</script>', i) + 9; assert i > 0 and h.find('<script id="ship118-art">') < i
        h = h[:j] + quick_data() + h[j:]
    h = h.replace('</body>', modules(False) + '</body>', 1)
    return h
def b64(p, mime='image/webp'):
    return 'data:%s;base64,' % mime + base64.b64encode(open(p, 'rb').read()).decode()
def quick_data():
    """chỉ cho bản vá nhanh: ảnh tau14 / Bộ #8 (bản dựng đầy đủ tự gom từ src/ship309, src/evo21img …)."""
    from PIL import Image; import io
    S = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'src/ship309/tau14_*.png'))):
        im = Image.open(p).convert('RGBA').resize((256, 256), Image.LANCZOS); bf = io.BytesIO(); im.save(bf, 'WEBP', quality=85)
        S[os.path.basename(p)[6:-4]] = 'data:image/webp;base64,' + base64.b64encode(bf.getvalue()).decode()
    E = {os.path.basename(p)[:-5]: b64(p) for p in sorted(glob.glob(os.path.join(ROOT, 'src/evo21img/*.webp'))) if re.search(r'(tau14|storm|ct8)', os.path.basename(p))}
    return '<script id="bo8q-js">try{SHIP118["13"]=' + json.dumps(S) + ';Object.assign(window.EVO21_IMG||{},' + json.dumps(E) + ');}catch(e){console.warn("bo8q",e)}</script>'
def bo8_data():
    from PIL import Image; import io
    D = {}
    def w(p, mx, q=88):
        im = Image.open(p).convert('RGBA'); im.thumbnail((mx, mx), Image.LANCZOS); bf = io.BytesIO(); im.save(bf, 'WEBP', quality=q)
        return 'data:image/webp;base64,' + base64.b64encode(bf.getvalue()).decode()
    for k in ('storm_a', 'storm_m', 'storm_s'): D[k] = w(os.path.join(ROOT, 'src/icon309/%s.png' % k), 192)
    for k in ('sss_storm_aegis', 'sss_storm_missile', 'sss_storm_pod'): D[k] = w(os.path.join(ROOT, 'src/sss309/%s.png' % k), 256)
    D['fx_loi_cau'] = b64(os.path.join(ROOT, 'src/v26img/fx_loi_cau.webp'))
    return D
def modules(quick):
    s = ''
    if quick: s += quick_data()
    s += '<script id="bo8-img-js">window.BO8_IMG=' + json.dumps(bo8_data()) + ';</script>'
    s += '<script id="bo8-js">' + rd('src/bo8.js') + '</script>'
    return s
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    h = apply_html(h, quick=True)
    open(sys.argv[2], 'w', encoding='utf-8').write(h); print('ok', len(h))
