# V3.0 · Dev Test Mode: kiểm bảng thử + lớp cát dữ liệu nháp (dữ liệu thật không đổi 1 byte khi bật / dùng / tắt)
#  python3 tests/t_dev30.py <html tuyệt đối> [thư mục ảnh]
import sys, json, os
from playwright.sync_api import sync_playwright
SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'save_admin.json')  # save quản trị mẫu (trong repo)
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
if OUT: os.makedirs(OUT, exist_ok=True)
base = json.load(open(SAVE))
R = []
def ok(n, c, d=''):
    R.append((n, bool(c))); print(('ĐẠT ' if c else 'TRƯỢT') + ' · ' + n + ('' if c else ' · ' + str(d)[:400]))
RAW = "()=>{const o={};for(const k of DEV30RAW.keys())if(!k.startsWith('dev30:'))o[k]=DEV30RAW.get(k);return o;}"
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1)
    ctx.add_init_script("if(!sessionStorage.getItem('s')){sessionStorage.setItem('s','1');localStorage.clear();const D=%s;for(const k in D)localStorage.setItem(k,D[k]);localStorage.setItem('saobang-gfx-v66','light');}" % json.dumps(base))
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda d: d.accept())
    pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(9000)
    ok('tắt mặc định: DEV30=false, không chỉ báo, không bọc damage', pg.evaluate("()=>!window.DEV30&&!document.getElementById('dv30tag')&&!damage.__dv30&&!!window.DEV30API"))
    pg.evaluate("()=>{try{Gfx66.open()}catch(e){}}"); pg.wait_for_timeout(1300)
    ok('Cài đặt có dòng PHIÊN BẢN, công tắc còn ẩn', pg.evaluate("()=>!!document.querySelector('.st66 [data-dv30v]')&&!document.querySelector('.st66 [data-dv30b]')"))
    for _ in range(5): pg.click('.st66 [data-dv30v]'); pg.wait_for_timeout(120)
    pg.wait_for_timeout(800)
    ok('chạm PHIÊN BẢN 5 lần → hiện công tắc BẬT CHẾ ĐỘ THỬ', pg.evaluate("()=>{const b=document.querySelector('.st66 [data-dv30b=\"tog\"]');return !!b&&/BẬT/.test(b.textContent)}"))
    if OUT: pg.screenshot(path=OUT + '/1_caidat.png')
    sh0 = pg.evaluate("()=>Loadout.ship()")
    pg.click('.st66 [data-dv30b="tog"]'); pg.wait_for_timeout(1500); pg.wait_for_load_state(); pg.wait_for_timeout(9000)
    st = pg.evaluate("()=>({on:window.DEV30,tag:!!document.getElementById('dv30tag'),p:!!document.getElementById('dv30p')&&!document.getElementById('dv30p').hidden,n:DEV30RAW.keys().filter(k=>k.startsWith('dev30:')).length})")
    real0 = pg.evaluate(RAW)  # mốc: ngay sau khi vào vùng nháp (lúc rời trang ở chế độ thật game còn lưu bình thường)
    ok('bật → tải lại vào vùng nháp, có chỉ báo DEV + bảng thử tự mở', st['on'] and st['tag'] and st['p'] and st['n'] > 20, st)
    if OUT: pg.screenshot(path=OUT + '/2_bang.png')
    # cấu hình 1: Bộ 1 chiến cơ thường T1 +0 Lv 1
    pg.evaluate("()=>DEV30API.apply({set:1,ct:false,t:1,p:0,lv:1})"); pg.wait_for_timeout(1500); pg.wait_for_load_state(); pg.wait_for_timeout(9500)
    a = pg.evaluate("()=>({sh:Loadout.ship(),ap:DEV30API.last(),n:V70.craftN(5),eq:Progress.v70.equipped(),lv:(Progress.v70.get(Progress.v70.equipped().armor)||{}).level})")
    ok('áp Bộ 1 · T1 · +0 · Lv1: chiến cơ ô 6, nấc khung 0, giáp Lv1', a['sh'] == {'type': 'craft', 'i': 5} and a['n'] == 0 and a['lv'] == 1 and a['ap'] and a['ap']['n'] == 0, a)
    # cấu hình 2: Bộ 8 Chiến Thần T4 +10 Lv 100
    pg.evaluate("()=>DEV30API.apply({set:3,ct:true,ctk:1,t:4,p:10,lv:100})"); pg.wait_for_timeout(1500); pg.wait_for_load_state(); pg.wait_for_timeout(9500)
    b = pg.evaluate("()=>{const s=Object.values(V26A.SETS).find(x=>x.id==='G-A1');return {sh:Loadout.ship(),ct:s.ct,adv:Hop309.adv?Hop309.adv(s.ct):null,enh:Hop309.enh?Hop309.enh(s.ct):null,ap:DEV30API.last(),sss:['armor','missiles','sidearm'].map(k=>{try{return Gear44.activeId(k)}catch{return null}}),want:s.sss}}")
    ok('áp Bộ CT #G-A1 · T4 · +10 · Lv100: xuất kích CT (mẫu 7), bậc +10, 3 Trang bị Hợp Thể', b['sh'] == {'type': 'ct', 'i': b['ct']} and b['ap'] and b['ap']['lvUsed'] == 100 and (b['enh'] == 10 or b['adv'] == 10) and b['sss'] == [b['want'][k] for k in ('armor', 'missiles', 'sidearm')], b)
    # trong trận
    pg.evaluate("()=>{DEV30API.close();DEV30API.quick()}"); pg.wait_for_timeout(2500)
    ok('VÀO TRẬN THỬ', pg.evaluate("()=>mode==='play'"))
    pg.evaluate("()=>{DEV30API.setGod(true);DEV30API.setPerf(true)}"); pg.wait_for_timeout(1300)
    g = pg.evaluate("()=>{const h=hp,sh=shield;for(let i=0;i<5;i++){invuln=0;damage('collision');}return {h0:h,h1:hp,s0:sh,s1:shield}}")
    ok('Bất tử: 5 lần damage không mất máu', g['h1'] >= g['h0'] and g['s1'] >= g['s0'], g)
    ok('thanh hiệu năng: FPS · DPR · hạt', pg.evaluate("()=>/FPS \\d+ · DPR \\d\\.\\d\\d.* · hạt \\d+\\/\\d+/.test(DEV30API.bar())"), pg.evaluate("()=>DEV30API.bar()"))
    pg.evaluate("()=>DEV30API.setInf(true)"); pg.wait_for_timeout(300)
    s1 = pg.evaluate("()=>superTime"); pg.wait_for_timeout(9000); s2 = pg.evaluate("()=>superTime")
    ok('∞ Bạo Tẩu: còn Bạo Tẩu sau 9 s', s1 > 0 and s2 > 0, (s1, s2))
    if OUT: pg.screenshot(path=OUT + '/3_tran_bt.png')
    pg.evaluate("()=>DEV30API.setInf(false)")
    ok('Laser đỏ: thêm 1 tia báo trước', pg.evaluate("()=>{const n=beams.length;DEV30API.laser();return beams.length===n+1&&beams[beams.length-1].warn>0}"))
    ok('Xung Kích ×2: bật ×2 điểm + Xung Kích S', pg.evaluate("()=>{DEV30API.rain();return PKB25S.x2On()&&PKB25S.sOn()}"))
    bb = pg.evaluate("()=>{enemies.length=0;return DEV30API.boss()}"); pg.wait_for_timeout(7000)
    ok('Gọi Boss', bb and pg.evaluate("()=>{try{return (!!boss&&!boss.dead)||!!(Feedback31.state&&Feedback31.state().pending)}catch(e){return String(e)}}"), bb)
    if OUT: pg.screenshot(path=OUT + '/4_boss.png')
    real1 = pg.evaluate(RAW)
    ok('dữ liệu thật KHÔNG đổi trong suốt phiên thử (so từng khóa)', real1 == real0, [k for k in set(real0) | set(real1) if real0.get(k) != real1.get(k)][:8])
    ok('khóa cờ chỉ ở vùng nháp: dữ liệu thật không có saobang-dev30-cfg', 'saobang-dev30-cfg' not in real1)
    ok('đám mây bị chặn khi ở chế độ thử (push/pull/pushBoard có chốt DEV30)', pg.evaluate("()=>{const s=document.getElementById('cloud78-js').textContent;return (s.match(/window\\.DEV30/g)||[]).length>=3}"))
    # tắt
    pg.evaluate("()=>{mode='menu';DEV30API.disable()}"); pg.wait_for_timeout(1500); pg.wait_for_load_state(); pg.wait_for_timeout(9000)
    e = pg.evaluate("()=>({on:window.DEV30,n:DEV30RAW.keys().filter(k=>k.startsWith('dev30:')).length,tag:!!document.getElementById('dv30tag'),sh:Loadout.ship()})")
    ok('tắt → về dữ liệu thật: 0 khóa nháp, không chỉ báo, chiến cơ/CT như trước khi thử', not e['on'] and e['n'] == 0 and not e['tag'] and e['sh'] == sh0, (e, sh0))
    ok('0 lỗi JS', not errs, errs[:5])
    ctx.close(); br.close()
n = sum(1 for _, c in R if c); print('t_dev30: %d/%d' % (n, len(R)))
