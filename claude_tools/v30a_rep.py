# V3.0-A · Chặng 1 Bản vẽ Tổng — sửa trong bản dựng (sau v26c_rep) + chèn src/v30a.js (nạp CUỐI) + atlas VFX.
#  Build gọi: h = v30a_rep.apply_html(h)
#  Vá nhanh bản đã dựng (thử): python3 claude_tools/v30a_rep.py <vào.html> <ra.html>
#  Mỗi sửa có cờ tắt (đặt trước khi tải): GRAZE30=true (bật lại Graze) · HB30=false (hitbox cũ 4,5) · V30BOSS=false · V66COMP30=true (bật lại nén v66)
#   · V30RIM=false (viền đạn địch cũ) · V30NEN=false (nền / sao cũ) · V30SH=false · V30CAU=false
import sys, os, re, base64
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/..'
PAIRS = [
 # 1) Graze bỏ hẳn: hàm gốc không còn kích hoạt khi sượt đạn; chuỗi 16 lớp bọc cũ chỉ còn nhận NHỊP "HẠ ĐỊCH" (v30a gọi khi quái thường bị hạ, ≤ 6/giây),
 #    không cộng điểm / thanh nạp gốc
 ("function graze(b,d){if(b.dead||b.grazed||d>24",
  "function graze(b,d){if(b&&b.__k30)return true;if(window.GRAZE30!==true)return false;if(b.dead||b.grazed||d>24", 1),
 # sao ải ô 2: "Lách sát đạn ≥ n lần" → "Hạ ≥ n quái"
 ("if(idx===2){const n=ST79.graze[0]+ch*ST79.graze[1];return {id:'graze',n,txt:'Lách sát đạn ≥ '+n+' lần'};}",
  "if(idx===2){const n=20+ch*4;return {id:'kill30',n,txt:'Hạ ≥ '+n+' quái'};}", 1),
 ("else if(o.id==='graze')m3=g>=o.n;", "else if(o.id==='graze')m3=g>=o.n;else if(o.id==='kill30')m3=(window.__k30n|0)>=o.n;", 1),
 # combo sượt đạn cũ GỠ HẲN (chủ dự án: "gỡ c76 GRAZE COMBO"): nhịp hạ địch không nuôi combo c76 (mốc ×20/×50/×100) và chuỗi ×1→×4 của core-v407
 ("try{const og=Combat26.graze;Combat26.graze=function(b,d){const r=og.apply(this,arguments);try{if(r)onGraze(b);}catch{}return r;};}catch{}",
  "try{const og=Combat26.graze;Combat26.graze=function(b,d){const r=og.apply(this,arguments);try{if(r&&!(b&&b.__k30))onGraze(b);}catch{}return r;};}catch{}", 1),
 ("Combat26.graze=function(b,d){const r=g.apply(this,arguments);if(r){GZ.chain=", "Combat26.graze=function(b,d){const r=g.apply(this,arguments);if(r&&!(b&&b.__k30)){GZ.chain=", 1),
 # gợi ý "LÁCH SÁT ĐẠN!" lần đầu sượt đạn → bỏ
 ("if(!hint.graze){", "if(false&&!hint.graze){", 1),
 # 2) Hitbox: va chạm r_đạn + 3,0 px (trước 4,5), laser nửa bề rộng + 3,0; chấm lõi hiện đúng r = 3,0 (tâm trắng + viền tối sắc)
 ("Combat26.near(b,oldX,oldY,oldPlayer)<=b.r+4.5-(window.HURT77||0)", "Combat26.near(b,oldX,oldY,oldPlayer)<=b.r+(window.HB30===false?4.5:3)-(window.HURT77||0)", 1),
 ("across<=b.width/2+4.5;}", "across<=b.width/2+(window.HB30===false?4.5:3);}", 1),
 ("Math.abs(player.x-b.x)<b.width/2+4.5)", "Math.abs(player.x-b.x)<b.width/2+(window.HB30===false?4.5:3))", 1),
 ("ctx.beginPath();safeArc(ctx,0,0,4.5,0,TAU);ctx.fill();ctx.stroke();ctx.fillStyle='#153445';ctx.fillRect(-1,-1,2,2);ctx.restore();}",
  "ctx.beginPath();if(window.HB30===false){safeArc(ctx,0,0,4.5,0,TAU);ctx.fill();ctx.stroke();ctx.fillStyle='#153445';ctx.fillRect(-1,-1,2,2);}else{ctx.fillStyle='#ffffff';ctx.strokeStyle='#04101a';ctx.lineWidth=1.4;safeArc(ctx,0,0,3,0,TAU);ctx.fill();ctx.stroke();}ctx.restore();}", 1),
 # chấm trắng r 2,3 vẽ cùng thân tàu → bỏ (chấm hitbox duy nhất là Render27.core r 3,0)
 ("ctx.fillStyle='#fff';ctx.beginPath();safeArc(ctx,player.x,player.y,2.3,0,TAU);ctx.fill();",
  "if(window.HB30===false){ctx.fillStyle='#fff';ctx.beginPath();safeArc(ctx,player.x,player.y,2.3,0,TAU);ctx.fill();}", 1),
 # 3) Boss vào ải: băng cảnh báo 3,0 → 2,2 s (0,6 s mũi tên + 1,6 s băng); bay vào 1,0 s (v30a) rồi mở sát thương ngay (trước: chờ tới y đích hoặc 6 s tuổi)
 ("pending=true;warning=3.0;", "pending=true;warning=(window.V30BOSS===false?3.0:2.2);", 1),
 ("if(b.y>=tg-.5||(b.age||0)>6){b.entered76=1;", "if(b.y>=tg-.5||(b.age||0)>(window.V30BOSS===false?6:1.05)){b.entered76=1;", 1),
 # bảng MỤC TIÊU ★ · ẢI đầu trận: 3,6 → 2,0 s
 ("3.6,'#ffd54a');},700);}", "(window.V30BOSS===false?3.6:2.0),'#ffd54a');},700);}", 1),
 # 4) v66: bỏ nén sát thương mũ −0,6 khi CP > 1,5× yêu cầu (bật lại: window.V66COMP30=true)
 ("function comp(){if(!camp())return 1;", "function comp(){if(window.V66COMP30!==true)return 1;if(!camp())return 1;", 1),
 # 5) đạn địch: viền tối đen-đỏ dày 3 px (trước 1,5 px α .8)
 ("const r=Math.max(2.5,Math.min(14,(b.r||b.radius||4)))+1.5;ctx.save();ctx.globalCompositeOperation='source-over';ctx.globalAlpha=.8;ctx.fillStyle='#2B000E';",
  "const r=Math.max(2.5,Math.min(14,(b.r||b.radius||4)))+(window.V30RIM===false?1.5:3);ctx.save();ctx.globalCompositeOperation='source-over';ctx.globalAlpha=(window.V30RIM===false?.8:.97);ctx.fillStyle=(window.V30RIM===false?'#2B000E':'#160006');", 1),
 # 6) khiên: v30a vẽ vòng xung kích rỗng + lục giác (viền α ≥ .85, lòng trong suốt) thay cung SH26 / tổ ong
 ("function sh26(g,R,t){if(window.SH26===false)return false;",
  "function sh26(g,R,t){if(window.V30A&&window.V30SH!==false&&V30A.shield(g,R,t))return true;if(window.SH26===false)return false;", 1),
 # Lôi Cầu cũ (α ≤ .32, dưới cung khiên) → v30a vẽ 3 vành vàng trên khiên
 ("function drawCau(g){if(!on('BO8CAU')", "function drawCau(g){if(window.V30A&&window.V30CAU!==false)return;if(!on('BO8CAU')", 1),
 # hop4309: chớp trắng toả 140 px (.8) + 2 vòng xung kích lúc biến hình, hào quang 20 cung sau lưng robot → thay bằng biến hình 3 pha / 3 mốc của v30a
 ("if(sp&&ta>=.15&&ta<.5){const q=(ta-.15)/.35;", "if(sp&&ta>=.15&&ta<.5&&!(window.V30A&&window.V30TF!==false)){const q=(ta-.15)/.35;", 1),
 ("if(sp&&ta>.15){const R=78,a0=t*.8;", "if(sp&&ta>.15&&!(window.V30A&&window.V30ROB!==false)){const R=78,a0=t*.8;", 1),
 # evo21: quầng "bùng" lớn (R > 40) phủ trắng thân lúc Chiến Thần vào Bạo Tẩu → bỏ khi đang biến hình robot (chiến cơ thường giữ nguyên)
 ("flash=flash.filter(f=>{f.t+=dt;", "flash=flash.filter(f=>{f.t+=dt;try{if(window.V30A&&window.V30TF!==false&&f.R>40&&activeRobot&&superTime>0)return false;}catch{}", 1),
 # sổ FXHOOK26C truyền tham số (dt) cho hàm đăng ký — để chuyển các lớp bọc VisualFX.draw kiểu "logic" vào sổ
 ("for(let i=0;i<L.length;i++){try{L[i].fn();}catch(e){}}", "for(let i=0;i<L.length;i++){try{L[i].fn.apply(this,arguments);}catch(e){}}", 1),
 # 7) sao nền (~100 fillRect/khung) chỉ vẽ khi KHÔNG có nền đục PKC26
 ("Report392.background();for(const s of stars){", "Report392.background();if(!(window.V30NEN!==false&&n24))for(const s of stars){", 1),
]
# ---- chữ hiển thị: bỏ Graze / sượt đạn / lách sát đạn (chỉ trong chuỗi có dấu cách hoặc chữ có dấu — không đụng tên biến / khóa lưu) ----
TXT = [
 (r'Lướt sát rìa đạn để nạp Graze/Bạo Tẩu', 'Hạ địch để nạp Bạo Tẩu'),
 (r'Sượt đạn \(Graze\)', 'hạ địch'), (r'Lướt sát đạn \(Graze\)', 'Hạ địch'),
 (r'nạp Graze nhanh gấp', 'nạp Bạo Tẩu khi hạ địch nhanh gấp'), (r'lách đạn nạp Graze', 'hạ địch nạp Bạo Tẩu'),
 (r'nạp Graze', 'nạp Bạo Tẩu khi hạ địch'), (r'Graze nạp Nộ', 'Hạ địch nạp Nộ'), (r'Graze nạp', 'Hạ địch nạp'),
 (r'thanh Graze', 'thanh Bạo Tẩu'), (r'thanh GRAZE', 'thanh Bạo Tẩu'), (r'THANH GRAZE', 'THANH BẠO TẨU'),
 (r'Graze combo', 'Combo hạ địch'), (r'GRAZE COMBO', 'COMBO HẠ ĐỊCH'), (r'Graze & Bạo Tẩu', 'Hạ địch & Bạo Tẩu'),
 (r'GRAZE & BOSS', 'HẠ ĐỊCH & BOSS'), (r'Vòng Graze', 'Vòng Săn Địch'), (r'Tia Chớp Graze', 'Tia Chớp Săn Địch'),
 (r'GRAZE HỒI GIÁP', 'HẠ ĐỊCH HỒI KHIÊN'), (r'Graze/Bạo Tẩu', 'Hạ địch/Bạo Tẩu'), (r'Graze/bom', 'hạ địch/bom'),
 (r'Lướt đạn trong 24px quanh tâm, ngoài lõi 4,5px', 'Hạ quái thường'),
 (r'LÁCH SÁT ĐẠN!', 'HẠ ĐỊCH NẠP BẠO TẨU!'), (r'Lách sát đạn', 'Hạ địch'), (r'lách sát đạn', 'hạ địch'),
 (r'Lách Đạn Phản', 'Săn Địch Phản'), (r'lách đạn', 'hạ địch'), (r'Lướt Đạn', 'Săn Địch'), (r'Lướt đạn', 'Săn địch'), (r'lướt đạn', 'săn địch'),
 (r'điểm sượt đạn', 'điểm hạ địch'), (r'lần sượt đạn', 'lần hạ địch'), (r'vùng sượt đạn', 'vùng hút vật phẩm'),
 (r'sượt đạn', 'hạ địch'), (r'Sượt đạn', 'Hạ địch'), (r'SƯỢT ĐẠN', 'HẠ ĐỊCH'), (r'sượt qua để ăn Graze', 'hạ địch để nạp'), (r'sượt qua', 'hạ địch'),
 (r'Điểm sượt', 'Điểm hạ địch'), (r'/ sượt /', '/ hạ địch /'), (r'Sượt', 'Hạ địch'),
 (r'(?<![\w.$])Graze(?![\w(])', 'hạ địch'), (r'(?<![\w.$])GRAZE(?=[ ×+!&:,·)])', 'HẠ ĐỊCH'), (r'(?<![\w.$])GRAZE$', 'HẠ ĐỊCH'),
]
LIT = re.compile(r"'(?:\\.|[^'\\\n])*'|\"(?:\\.|[^\"\\\n])*\"|`(?:\\.|[^`\\])*`")
WORD = re.compile(r'Graze|GRAZE|[Ss]ượt|SƯỢT|[Ll]ách sát|LÁCH SÁT|[Ll]ướt [Đđ]ạn|[Ll]ách [Đđ]ạn|lách đạn')
def scrub_text_c(s):
    for a, b in TXT:
        if 'GRAZE' in a and ':' in a: continue
        s = re.sub(a.replace('×+!&:,·)', '×+!&,·)'), b, s)
    return s
def scrub_text(s):
    for a, b in TXT: s = re.sub(a, b, s)
    return s
def scrub(h):
    out = []; pos = 0; n = 0
    for m in re.finditer(r'<(script|style)([^>]*)>(.*?)</\1>', h, re.S):
        out.append(h[pos:m.start(3)])
        body = m.group(3)
        if len(body) < 1_500_000 and WORD.search(body):
            def lit(mm):
                nonlocal n
                t = mm.group(0)
                if WORD.search(t) and (' ' in t or re.search(r'[^\x00-\x7f]', t)):
                    t2 = scrub_text(t)
                    if t2 != t: n += 1
                    return t2
                return t
            body = LIT.sub(lit, body)
            # chú thích // … và /* … */ có chữ Graze (không chạy, nhưng giữ đúng yêu cầu "không còn chữ Graze")
            def cm(mm):
                nonlocal n
                t = mm.group(0); t2 = re.sub(r'(?<![\w.$])GRAZE(?=[ ×+!&,·)])', 'HẠ ĐỊCH', scrub_text_c(t))
                if t2 != t: n += 1
                return t2
            body = re.sub(r'(?<![:\'"\\])//[^\n]*', lambda mm: cm(mm) if WORD.search(mm.group(0)) else mm.group(0), body)
            body = re.sub(r'/\*.*?\*/', lambda mm: cm(mm) if WORD.search(mm.group(0)) else mm.group(0), body, flags=re.S)
        out.append(body); pos = m.end(3)
    out.append(h[pos:]); h2 = ''.join(out)
    # chữ HTML ngoài script/style (trang hướng dẫn gốc)
    def html_txt(mm):
        t = mm.group(0); return scrub_text(t) if WORD.search(t) else t
    parts = re.split(r'(<script.*?</script>|<style.*?</style>)', h2, flags=re.S)
    for i in range(0, len(parts), 2): parts[i] = re.sub(r'>[^<]+<', html_txt, parts[i])
    return ''.join(parts), n
# ---- gọn ngăn xếp VisualFX.draw: lớp bọc không vẽ (đo audit_v26c) → sổ FXHOOK26C; 2 lớp thừa gỡ hẳn ----
FXH = ['enemyfx-v404','ui-v407','meta-v407','gear44','play-v63','pilot67','trade67','hud68','stone71','ult72','b75-js','fair76-js','fest78-js','bk78-js','kn147','nt148','o78-js','l7309-js','l8309-js','vfx23b-js','vfx23c-js','rig25-js']
DEL = ['armor69','dan299-js']
WRAP = re.compile(r'(?:const|let) (\w+)=VisualFX\.draw;((?:let \w+=-?\d+;)?)VisualFX\.draw=function\((\w*)\)\{const (\w+)=\1\.apply\(this,arguments\);(.*?)return \4;\};', re.S)
def fxhook(h):
    out = []; pos = 0; nc = nd = 0
    for m in re.finditer(r'<script([^>]*)>(.*?)</script>', h, re.S):
        i = (re.search(r'id="([^"]+)"', m.group(1)) or [None, ''])[1]
        if i not in FXH and i not in DEL: continue
        body = m.group(2)
        def rp(mm):
            nonlocal nc, nd
            if i in DEL: nd += 1; return 'void 0;/* V3.0-A: gỡ lớp bọc VisualFX.draw thừa */'
            nc += 1; b = re.sub(r'return ' + mm.group(4) + r';', 'return;', mm.group(5))
            return mm.group(2) + 'FXHOOK26C(function(' + mm.group(3) + '){' + b + "},'" + i + "');"
        b2 = WRAP.sub(rp, body)
        out.append(h[pos:m.start(2)]); out.append(b2); pos = m.end(2)
    out.append(h[pos:]); return ''.join(out), nc, nd
# ---- cắt ảnh chết: khóa KHÔNG dùng (đo audit_v26c/tools/cap_dung30.py: VKTT đã chọn, 14 chiến cơ + kỹ năng S/SS, 8 Bộ SSS + robot + Tuyệt kỹ,
#  Xưởng SSS, Bách khoa, Trang phục, cốt truyện…) trong các khối đời cũ → thay bằng ảnh 1×1 trong suốt (mã cũ vẫn chạy, không lỗi tải ảnh) ----
PX = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII='
def strip_dead(h, path=None):
    try: D = __import__('json').load(open(path or (ROOT + '/src/v30_dung.json'), encoding='utf-8'))
    except FileNotFoundError: print('v30a_rep: chưa có src/v30_dung.json → bỏ qua cắt ảnh'); return h, 0, 0
    out = []; pos = 0; n = 0; mb = 0
    for m in re.finditer(r'<(script|style)([^>]*)>(.*?)</\1>', h, re.S):
        bid = (re.search(r'id="([^"]+)"', m.group(2)) or [None, ''])[1]; body = m.group(3)
        if not bid and 'const OFFLINE_ASSETS=' in body[:200]: bid = 'OFFLINE_ASSETS'
        keys = set(D.get(bid, []))
        if not keys: continue
        if bid == 'OFFLINE_ASSETS':  # giữ mọi tệp còn được gọi tên ở chỗ khác (mã hoặc CSS var(--offline-…))
            rest = h[:m.start()] + h[m.end():]
            keys = {k for k in keys if rest.count(k) == 0 and rest.count('--offline-' + k.replace('.', '-')) == 0}
        def rp(mm):
            nonlocal n, mb
            k = mm.group(1)
            if k in keys: n += 1; mb += len(mm.group(3)) / 1e6; return mm.group(0)[:mm.start(3) - mm.start(0)] + PX
            return mm.group(0)
        b2 = re.sub(r'["\']([\w\-.]+)["\']\s*:\s*(\[?\s*)["\'](data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+)', rp, body)
        out.append(h[pos:m.start(3)]); out.append(b2); pos = m.end(3)
    out.append(h[pos:]); return ''.join(out), n, mb
def module():
    js = open(ROOT + '/src/v30a.js', encoding='utf-8').read()
    at = base64.b64encode(open(ROOT + '/src/v30aimg/vfx_atlas.webp', 'rb').read()).decode()
    return '<script id="v30a-img-js">window.V30A_IMG={"atlas":"data:image/webp;base64,' + at + '"};</script><script id="v30a-js">' + js + '</script>'
def apply_html(h):
    for a, b, n in PAIRS:
        c = h.count(a)
        assert (c == n) if n else c >= 1, ('v30a_rep', a[:90], c)
        h = h.replace(a, b)
    h, n = scrub(h)
    if os.environ.get('V30FXH', '1') != '0':
        h, nc, nd = fxhook(h); print('v30a_rep: FXHOOK', nc, 'lớp chuyển vào sổ ·', nd, 'lớp gỡ'); assert nc >= 18, nc
    assert h.count('id="v30a-js"') == 0
    if os.environ.get('V30CAT', '1') != '0':
        h, nk, mb = strip_dead(h); print('v30a_rep: cắt', nk, 'ảnh chết ·', round(mb, 2), 'MB')
    i = h.rfind('</body>'); h = h[:i] + module() + h[i:]
    print('v30a_rep:', len(PAIRS), 'cặp ·', n, 'chuỗi chữ bỏ Graze')
    return h
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read(); h = apply_html(h); open(sys.argv[2], 'w', encoding='utf-8').write(h); print(round(len(h) / 1e6, 2), 'MB')
