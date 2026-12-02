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
CT8_MODEL = "{name:'Lôi Thần Phong Bạo',skills:'Phong Lôi + Song Kích',color:'#18e0ff',second:'#ffc82e',pair:[13,1],ult:'LÔI THẦN PHONG BẠO',\n  normal:'Chiến cơ Phong Bạo bạch kim–vàng, lõi sét cyan; giáo sét xuyên tốc độ cao.',\n  max:'Cơ khí giáp bạch kim–vàng, vòng 5 trống Lôi Công sau lưng, cánh pha lê sét; giáo sét + Song Kích sét chuỗi.'}"
CT8_THEME = "{name:'PHONG BẠO',shapes:{a:['shard',['#ffffff','#18e0ff','#0a6fb8']],b:['shard',['#fffbe8','#ffc82e','#b07a10']]},\n  rig:[...sym([[1.1,196],[1.4,214],[1.7,204],[2.0,176],[2.3,140]],'a',0,.38,{ox:34,oy:-40}),...sym([[.5,146],[.82,126]],'b',1,.42,{ox:24,oy:-48})],\n  rays:{n:12,c:['#18e0ff','#ffc82e'],len:[280,190]},aura:['#f0fdff','#18e0ffaa','#ffc82e44'],stars:['#ffffff','#9ff4ff','#ffe08a'],ring:'#ffc82e',streak:'#c8f8ff',\n  cols:{list:[[0,56,270,1.1],[-40,20,190,.6],[40,20,190,.6]],tex:'streak',colors:['#18e0ff','#ffc82e','#ffffff']},motes:{dir:-1,speed:60,rate:36},extras:['halos','arcs'],arcs:{c:'#ffc82e',n:5,r:196}}"
CT8_PAIRS = [
 ("const pairs=[[5,8],[10,11],[7,9],[12,12],[2,6],[0,3],[1,4]];", "const pairs=[[5,8],[10,11],[7,9],[12,12],[2,6],[0,3],[1,4],[13,1]];", 1),
 ("'Xích Diễm Long Thương','Tử Diệu Quang Hoàng'];", "'Xích Diễm Long Thương','Tử Diệu Quang Hoàng','Lôi Thần Phong Bạo'];", None),
 ("'Xuyên Phá + Tán Xạ','Tán Xạ + Trảm Kích'];", "'Xuyên Phá + Tán Xạ','Tán Xạ + Trảm Kích','Phong Lôi + Song Kích'];", None),
 ("const colors=['#ff79e7','#a78bfa','#ffb34c','#c084fc','#83eaff','#ff9655','#ffdd67'];", "const colors=['#ff79e7','#a78bfa','#ffb34c','#c084fc','#83eaff','#ff9655','#ffdd67','#18e0ff'];", 1),
 ("/^sss:[0-6]$/", "/^sss:[0-7]$/", None),
 ("chín tia tán xạ + hai lưỡi liềm ánh sáng.'}];", "chín tia tán xạ + hai lưỡi liềm ánh sáng.'}," + CT8_MODEL + "];", 1),
 ("pods:{n:6,y:-120,span:1.1,r:90,color:'#d995ff',jet:'#ffdd67'}}];\n})();", "pods:{n:6,y:-120,span:1.1,r:90,color:'#d995ff',jet:'#ffdd67'}},\n " + CT8_THEME + "];\n})();", 1),
 # atlas Chiến Thần 7 → NCT cột
 ("naturalWidth/7,", "naturalWidth/NCT,", None),
 ("(r.artIndex||0)%7", "(r.artIndex||0)%NCT", None),
 ("cw=im.width/7,", "cw=im.width/NCT,", None),
 ("const cw=im.naturalWidth/NCT,ch=im.naturalHeight/2;for(let i=0;i<7;i++)", "const cw=im.naturalWidth/NCT,ch=im.naturalHeight/2;for(let i=0;i<NCT;i++)", None),
 # V2.6-C · ô ảnh Chiến Thần (.hb-sss) trong bản gốc cố định 7 cột → NCT cột (CT8 từng hiện hình CT7)
 ("background-image:var(--sss-atlas);background-size:700% 200%", "background-image:var(--sss-atlas);background-size:calc(var(--nct,8)*100%) 200%", None),
 ('<span class="hb-sss" style="background-position:${i*100/6}% 0">', '<span class="hb-sss" style="background-position:${i*100/(NCT-1)}% 0">', None),
]
SKIP_LOOP = "fillStyle='#d49b70';for(let i=0;i<13;i++)"   # vẽ thiên thạch, không phải vòng chiến cơ
def apply_html(h, quick=False):
    for a, b, n in PAIRS + CT8_PAIRS:
        c = h.count(a)
        assert (c == n) if n else c >= 1, (a[:90], c)
        h = h.replace(a, b)
    # số chiến cơ toàn cục, khai báo trước MỌI script (Workshop / Campaign36 dựng mảng theo nó lúc nạp)
    # 01/12 · tàu con Bộ #8 lên ngang vai (bo8.js đặt window.POD8Y khi mặc Tụ Lôi Vệ Tinh)
    a = "pods[i].y+=(player.y+((window.V22!==false&&window.FORM22!==false)?(window.POD26===false?40:18):window.FORM122!==false?26:12)+"
    if a in h:
        h = h.replace(a, a[:-1] + "-(window.POD8Y||0)+", 1)
    else:
        print('  CANH BAO: khong thay cho dat tau con (POD8Y)')
    # 01/12 · biên đáy riêng: EDGE110 ép mọi mép 26 → đuôi lửa / cung khiên tau14 bị cắt. Đáy = max(pilotEdge, 92). Tắt: window.EDGEB26=false, số: window.EDGEB26N
    nb = h.count('H-pilotEdge()'); assert nb >= 5, nb
    h = h.replace('H-pilotEdge()', 'H-pilotBot26()')
    print('   H-pilotEdge() ->', nb)
    i = h.find('<script'); h = h[:i] + '<script id="nc14-js">var NC14=14,NCRAFT=NC14,NCT=8;function DT26C(x){x=+x||0;return x<0?0:Math.min(window.DTMAX26C||.0334,x);}function FXHOOK26C(fn,tag){const L=window.__FXL26C||(window.__FXL26C=[]);L.push({fn:fn,tag:tag});if(window.__FXW26C)return;const inst=function(){if(typeof VisualFX===\'undefined\'){setTimeout(inst,30);return;}if(window.__FXW26C)return;window.__FXW26C=1;const od=VisualFX.draw;VisualFX.draw=function(){const r=od.apply(this,arguments);for(let i=0;i<L.length;i++){try{L[i].fn();}catch(e){}}return r;};};inst();}try{document.documentElement.style.setProperty(\'--nct\',NCT);}catch(e){}function pilotBot26(){const e=pilotEdge();return window.EDGEB26===false?e:Math.max(e,window.EDGEB26N||92);}</script><script id="gate26c-js">' + rd('src/gate26c.js') + '</script>' + h[i:]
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
    s += '<script id="loadout26c-js">' + rd('src/loadout26c.js') + '</script>'   # V2.6-C: 1 nguồn chiến cơ / trang bị đang mặc
    s += '<script id="bo8-img-js">window.BO8_IMG=' + json.dumps(bo8_data()) + ';</script>'
    s += '<script id="bo8-js">' + rd('src/bo8.js') + '</script>'
    return s
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    h = apply_html(h, quick=True)
    open(sys.argv[2], 'w', encoding='utf-8').write(h); print('ok', len(h))
