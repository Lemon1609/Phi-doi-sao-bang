# Kiểm Bộ #6 Siêu Nghiệm U Linh + quy đổi save (mig30) + cánh Bạo Tẩu theo Bộ (odw30)
#  python3 tests/t_set06.py <html tuyệt đối> [thư mục ảnh]
import sys, json, os, copy
from playwright.sync_api import sync_playwright
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
if OUT: os.makedirs(OUT, exist_ok=True)
base = json.load(open('/home/claude/sc30b/save_admin.json'))
old = copy.deepcopy(base)
# save cũ: đang chọn tàu 4 (ô 3), tàu 4 tiến xa hơn tàu 1; đang mặc Giáp Nano + tàu con Chân Trời
w = json.loads(old['saobang-workshop-v1']); w['crafts'][0] = 'B'; w['crafts'][3] = 'SS'; w['craftLevels'][0] = 30; w['craftLevels'][3] = 100; w['craftEnhancements'][0] = 1; w['craftEnhancements'][3] = 5
old['saobang-workshop-v1'] = json.dumps(w)
c = json.loads(old['saobang-campaign-v36']); c['crafts'] = [0, 1, 3]; old['saobang-campaign-v36'] = json.dumps(c)
t = json.loads(old['saobang-tier70-v1']); t['c']['0'] = {'n': 2}; t['c']['3'] = {'n': 11}; old['saobang-tier70-v1'] = json.dumps(t)
old['saobang-craft'] = '3'; old['saobang-loadout-v26c'] = json.dumps({'saveVer': 1, 'ship': {'type': 'craft', 'i': 3}, 'at': 1})
hg = json.loads(old['saobang-hangar-v1']); ids = {i['variant']: i['id'] for i in hg['items']}
hg['equipped'] = {'armor': ids['nanite'], 'missiles': hg['equipped']['missiles'], 'sidearm': ids['orbit36']}; old['saobang-hangar-v1'] = json.dumps(hg)
rb = json.loads(old['saobang-robots-v1']); rb['selected'] = None; old['saobang-robots-v1'] = json.dumps(rb)   # không bay Chiến Thần
old.pop('saobang-mig-ver', None)
R = []; ok = lambda n, c, d='': (R.append((n, bool(c), d)), print(('✓' if c else '✗'), n, d, flush=True))
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1)
    ctx.add_init_script("if(!sessionStorage.getItem('seed6')){sessionStorage.setItem('seed6','1');localStorage.clear();const D=%s;for(const k in D)localStorage.setItem(k,D[k]);localStorage.setItem('saobang-gfx-v66','light');}" % json.dumps(old))
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(9000)
    r = pg.evaluate("""()=>{const g=k=>JSON.parse(localStorage.getItem(k)||'null');const w=g('saobang-workshop-v1'),c=g('saobang-campaign-v36'),t=g('saobang-tier70-v1'),h=g('saobang-hangar-v1');
     const eq=h.equipped,it=id=>h.items.find(x=>x.id===id);
     return {ver:MIG30.ver(),rep:MIG30.report(),rank0:w.crafts[0],rank3:w.crafts[3],lv0:w.craftLevels[0],en0:w.craftEnhancements[0],crafts:c.crafts,tier0:t.c['0'],tier3:t.c['3']||null,
      craft:g('saobang-craft'),lo:g('saobang-loadout-v26c').ship,eqA:it(eq.armor)&&it(eq.armor).variant,eqS:it(eq.sidearm)&&it(eq.sidearm).variant,
      nanite:h.items.filter(x=>x.variant==='nanite'||x.variant==='orbit36').length,models:c.models.filter(x=>x==='nanite'||x==='orbit36').length,
      bk:Object.keys(localStorage).filter(k=>k.startsWith('_bk_mig1_')).length,sel:(()=>{try{return selected}catch{return null}})(),
      name0:crafts[0].name,set6:(V26A.SETS||[]).find(s=>s.id===6),hull:!!(SHIP118&&SHIP118['0']),ui:(document.querySelector('#active-craft')||{}).textContent}}""")
    ok('mig30 chạy đúng 1 phiên bản', r['ver'] == 1 and r['rep']['ran'] and r['rep']['ran'][0]['v'] == 1, str(r['rep']['ran'][0]['keys'] if r['rep']['ran'] else r['rep']))
    ok('chiến cơ mới giữ bậc / cấp / nấc cao nhất (tàu 4 cũ)', r['rank0'] == 'SS' and r['lv0'] == 100 and r['en0'] == 5 and r['tier0'] == {'n': 11}, '%s lv%s +%s %s' % (r['rank0'], r['lv0'], r['en0'], r['tier0']))
    ok('tàu 4 cũ hết sở hữu, ô đang chọn trỏ về chiến cơ mới', 3 not in r['crafts'] and r['craft'] == 0 and r['lo'] == {'type': 'craft', 'i': 0} and (r['tier3'] is None or (r['tier3'] or {}).get('n',0) == 0) and r['sel'] == 0, str((r['crafts'], r['craft'], r['lo'], r['sel'])))
    ok('trang bị nghỉ hưu đổi sang khe mới, ô đang mặc hợp lệ', r['eqA'] == 'reactive' and r['eqS'] == 'lance36' and r['nanite'] == 0 and r['models'] == 0, '%s / %s' % (r['eqA'], r['eqS']))
    ok('sao lưu khóa trước khi đổi', r['bk'] >= 5, '%d khóa' % r['bk'])
    ok('tên + Bộ 6 mới', r['name0'] == 'Siêu Nghiệm U Linh' and r['set6'] and r['set6']['ten'] == 'Siêu Nghiệm U Linh' and r['set6']['crafts'] == [0], r['set6'] and r['set6']['ten'])
    # nạp lại: không chạy lần 2
    pg.reload(timeout=180000); pg.wait_for_timeout(8000)
    ok('nạp lại không quy đổi lần 2', pg.evaluate("()=>MIG30.report().ran.length===0&&MIG30.ver()===1"))
    # vào trận với chiến cơ ô 0, mặc giáp U Linh
    def start(st):
        pg.evaluate("st=>{try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}", st)
    start(12); pg.wait_for_timeout(2500)
    c0 = pg.evaluate("()=>ODW30API.cnt()")
    if OUT: pg.screenshot(path=OUT + '/1_tran_thuong.png')
    pg.evaluate("()=>{invuln=0;ODW30API.test()}"); pg.wait_for_timeout(260)
    if OUT: pg.screenshot(path=OUT + '/2_bung_canh.png')
    pg.wait_for_timeout(1400)
    if OUT: pg.screenshot(path=OUT + '/3_bao_tau.png')
    c1 = pg.evaluate("()=>({c:ODW30API.cnt(),st:ODW30API.st(),parts:ODW30API.parts(),r:ODW30API.rendererFor(),inv:invuln,cv:document.querySelectorAll('canvas').length})")
    ok('Bộ 6 dùng renderer riêng, bỏ cánh ảnh cũ', c1['r'] == 6 and c1['c']['under'] > c0['under'] + 20 and c1['c']['skipOld'] > 0, str(c1['c']))
    ok('wingProgress bung tới 1, có hạt dữ liệu', c1['st']['wp'] > .95 and c1['st']['wp'] < 1.2 and c1['parts'] > 0, 'wp %.2f · hạt %d' % (c1['st']['wp'], c1['parts']))
    ok('lúc kích hoạt: sóng + bất tử ≥ 0,5 s', c1['c']['act'] >= 1, 'act %d' % c1['c']['act'])
    ok('vòng khiên Bộ 6 (giáp U Linh)', pg.evaluate("()=>SET06API.ringOn()") and pg.evaluate("()=>SET06API.cnt().ring") > 0, str(pg.evaluate("()=>SET06API.cnt()")))
    # đợi hết Bạo Tẩu: cánh thu về 0
    pg.evaluate("()=>{superTime=.3}"); pg.wait_for_timeout(900)
    ok('hết Bạo Tẩu: cánh thu về 0', pg.evaluate("()=>ODW30API.st().wp") == 0)
    # Bộ khác (tàu 2 = Bộ 7) → default, giữ cánh ảnh cũ
    pg.evaluate("()=>{mode='menu';try{selectCraft(1)}catch(e){}try{Loadout.setShip('craft',1)}catch{}}"); start(12); pg.wait_for_timeout(1500)
    s0 = pg.evaluate("()=>ODW30API.cnt().skipOld"); pg.evaluate("()=>{invuln=0;ODW30API.test()}"); pg.wait_for_timeout(900)
    c2 = pg.evaluate("()=>({r:ODW30API.rendererFor(),c:ODW30API.cnt()})")
    if OUT: pg.screenshot(path=OUT + '/4_bo_khac_default.png')
    ok('Bộ chưa có renderer → default, không chặn cánh cũ', c2['r'] == 'default' and c2['c']['skipOld'] == s0 and c2['c']['def'] >= 1, str(c2))
    ok('0 lỗi JS', not errs, '; '.join(errs[:3]))
    br.close()
n = sum(1 for r in R if r[1]); print('KẾT QUẢ %d/%d' % (n, len(R)))
json.dump(R, open('/tmp/t_set06.json', 'w'), ensure_ascii=False)
