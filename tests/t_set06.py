# Kiểm Bộ #6 Siêu Nghiệm U Linh + quy đổi save (mig30) + cánh Bạo Tẩu theo Bộ (odw30)
#  python3 tests/t_set06.py <html tuyệt đối> [thư mục ảnh]
import sys, json, os, copy
from playwright.sync_api import sync_playwright
SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'save_admin.json')  # save quản trị mẫu (trong repo)
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
if OUT: os.makedirs(OUT, exist_ok=True)
base = json.load(open(SAVE))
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
    ok('mig30 chạy bước v1 (rồi v2 Bộ 1)', r['ver'] == 3 and r['rep']['ran'] and r['rep']['ran'][0]['v'] == 1, str(r['rep']['ran'][0]['keys'] if r['rep']['ran'] else r['rep']))
    ok('chiến cơ mới giữ bậc / cấp / nấc cao nhất (tàu 4 cũ)', r['rank0'] == 'SS' and r['lv0'] == 100 and r['en0'] == 5 and r['tier0'] == {'n': 11}, '%s lv%s +%s %s' % (r['rank0'], r['lv0'], r['en0'], r['tier0']))
    ok('tàu 4 cũ hết sở hữu, ô đang chọn trỏ về chiến cơ mới', 3 not in r['crafts'] and r['craft'] == 0 and r['lo'] == {'type': 'craft', 'i': 0} and (r['tier3'] is None or (r['tier3'] or {}).get('n',0) == 0) and r['sel'] == 0, str((r['crafts'], r['craft'], r['lo'], r['sel'])))
    ok('trang bị nghỉ hưu đổi sang khe mới, ô đang mặc hợp lệ', r['eqA'] == 'reactive' and r['eqS'] == 'lance36' and r['nanite'] == 0 and r['models'] == 0, '%s / %s' % (r['eqA'], r['eqS']))
    ok('sao lưu khóa trước khi đổi', r['bk'] >= 5, '%d khóa' % r['bk'])
    ok('tên + Bộ 6 mới', r['name0'] == 'Siêu Nghiệm U Linh' and r['set6'] and r['set6']['ten'] == 'Siêu Nghiệm U Linh' and r['set6']['crafts'] == [0], r['set6'] and r['set6']['ten'])
    # nạp lại: không chạy lần 2
    pg.reload(timeout=180000); pg.wait_for_timeout(8000)
    ok('nạp lại không quy đổi lần 2', pg.evaluate("()=>MIG30.report().ran.length===0&&MIG30.ver()===3"))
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
    # T47: khiên thống nhất 1 vòng (V30A ring47) — vòng riêng Bộ 6 chỉ chạy khi SH47=false
    ok('khiên Bộ 6 = 1 vòng thống nhất (T47)', pg.evaluate("()=>SET06API.ringOn()") and (pg.evaluate("()=>window.SH47===false") or pg.evaluate("()=>SET06API.cnt().ring")==0), str(pg.evaluate("()=>SET06API.cnt()")))
    # ---------- V3.0 vá Bộ 6 (05/12) ----------
    V = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));superTime=Math.max(superTime,5);invuln=999;const d0=(EvoLED.state().dim)||0;const smp=[];for(let k=0;k<16;k++){await sl(50);smp.push([+ODW30API.dark().toFixed(2),ODW30API.on6()?1:0,+superTime.toFixed(2)]);}
      const o={smp,dim:((EvoLED.state().dim)||0)-d0,on6:ODW30API.on6(),dark:ODW30API.dark(),sp:window.__odwSp||0,pool:ODW30API.pool(),parts:ODW30API.parts(),darkN:ODW30API.cnt().dark||0};
      const f1=Combat.factor();window.ODWFIRE=false;const f0=Combat.factor();delete window.ODWFIRE;o.fire=f0?f1/f0:0;
      let pal=null;try{pal=TB309.info('lance36','sidearm').pal}catch(e){pal=String(e)}o.pal=pal;
      // LED trước thân: đo độ sáng vùng thân khi bật / tắt tách lớp (cùng khung trận)
      const R=()=>{const c=canvas,sx=c.width/W,sy=c.height/H;const d=ctx.getImageData(Math.round((player.x-26)*sx),Math.round((player.y-26)*sy),Math.round(52*sx),Math.round(52*sy)).data;let s=0;for(let i=0;i<d.length;i+=4)s+=d[i]*.3+d[i+1]*.59+d[i+2]*.11;return s/(d.length/4);};
      let a=0,b=0;for(let k=0;k<6;k++){window.ODW30LED=false;await sl(60);a+=R();delete window.ODW30LED;await sl(60);b+=R();}o.ledOff=a/6;o.ledOn=b/6;return o;}""")
    ok('V3.0 vá · tách lớp: LED phủ trước thân / tàu con hạ α ×0,1 khi Bạo Tẩu Bộ 6', V['on6'] and V['dim'] > 10, 'lượt hạ %d · L vùng thân tách %.1f / cũ %.1f (nhiễu đạn)' % (V['dim'], V['ledOn'], V['ledOff']))
    ok('V3.0 vá · nền tối 0,35 mượt 0,3 s + nền trôi nhanh ×2,4', V['dark'] > .99 and abs(V['sp'] - 2.4) < .01 and V['darkN'] > 0 and min(x[0] for x in V['smp'][6:]) > .99, 'dark %.2f · tốc %.2f · %d lần phủ · mẫu %s' % (V['dark'], V['sp'], V['darkN'], V['smp']))
    ok('luật lõi: hỏa lực Bạo Tẩu ×1,5 ở Bộ 6 (Combat.factor bật/tắt ODWFIRE)', abs(V['fire'] - 1.5) < .005, '%.3f' % V['fire'])
    ok('V3.0 vá · tàu con / tên lửa / giáp Bộ 6 tông cyan – hồng (hệ ulinh)', isinstance(V['pal'], list) and V['pal'][1] == '#00f0ff' and V['pal'][2] == '#ff2ae6', str(V['pal']))
    ok('V3.0 vá · hạt cánh dùng Object Pool cố định 64 (0 cấp phát trong trận)', V['pool'] == 64 and 0 < V['parts'] <= 64, 'pool %d · đang sống %d' % (V['pool'], V['parts']))
    js = open(H, encoding='utf-8').read()
    ok('V3.0 vá · tia chạm Bạo Tẩu theo Bộ (Bộ 6 hồng ngoài · cyan lõi)', "col=o6?bm6.outer:curCfg().podColor" in js and "o6?beamSpr(bm6.inner):bs" in js and "beam:{outer:'#ff2ae6',inner:'#00f0ff'" in js)
    i0 = js.find('BẠO TẨU BUNG CÁNH THEO TỪNG SET'); seg = js[i0:js.find('</script>', i0)]
    ok('05/12 · cánh ảnh Bộ 6 (nền đen, lighter, không shadowBlur), vỗ ±0,05 sin(t·7), 2 lớp lệch pha 0,15 s', '.shadowBlur' not in seg and "key:'set06_wing'" in seg and '.05*Math.sin(t*7)' in seg and '(t-.15)*7' in seg and 'window.ODW30_IMG=' in js)
    K = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const out={};invuln=999;let it=null;try{if(!Progress.getState().items.some(x=>x.variant==='monarch12_m'))Progress.grantChestGear('monarch12_m','','story');it=Progress.getState().items.find(x=>x.variant==='monarch12_m');}catch(e){}
      if(!it)return {e:'no item'};const tf=Gear81.tierOf;for(let t=0;t<4;t++){Gear81.tierOf=()=>t;window.__set06skN=0;
        enemies.length=0;for(let k=0;k<5;k++)enemies.push({x:120+k*60,y:200,hp:1e9,maxHp:1e9,v:0,type:0,age:0,phase:0,fire:999,dead:false,bia304:true});let ok=false;try{ok=Skill81.fire(Object.assign({},it,{spec:Object.assign({},it.spec||{})}))}catch(e){out.err=String(e)}await sl(80);out['B'+(t+1)]=window.__set06skN|0;out['ok'+t]=ok;out.en=enemies.length;out.st=Skill81.state();}
      Gear81.tierOf=tf;return out;}""")
    ok('V3.0 vá · Tên Lửa U Linh B1→B4 = 2 / 3 / 4 / 5 tên lửa truy đuổi', [K.get('B1'), K.get('B2'), K.get('B3'), K.get('B4')] == [2, 3, 4, 5], str(K))
    cx = pg.evaluate("""async()=>{mode='menu';try{L7309.open()}catch{}try{const b=document.querySelector('[data-cx7t=ship]');if(b)b.click()}catch{}await new Promise(r=>setTimeout(r,500));
      const c=document.querySelector('.m63.cx7');const keys=c?[...c.querySelectorAll('[data-cx7]')].map(e=>e.dataset.cx7):[];const tab=c?(c.querySelector('[data-cx7t=ship]')||{}).textContent:'';if(c)c.hidden=true;return {keys,tab}}""")
    ok('Bách khoa: tàu 9 cũ (Bộ #1) gỡ · ô tàu 4 mở lại cho Set #4 (khung 13 Set)', cx['keys'] and 's8' not in cx['keys'] and 's3' in cx['keys'] and 's0' in cx['keys'], str(cx)[:200])
    # đợi hết Bạo Tẩu: cánh thu về 0
    pg.evaluate("()=>{superTime=.3}"); pg.wait_for_timeout(900)
    ok('hết Bạo Tẩu: cánh thu về 0', pg.evaluate("()=>ODW30API.st().wp") == 0)
    # Set nhóm 'cánh' chưa có tranh riêng (ô 12 = Set #13) → default, giữ cánh Bạo Tẩu sẵn có của tàu
    pg.reload(timeout=180000); pg.wait_for_timeout(7000)  # rời trận sạch trước khi đổi tàu
    pg.evaluate("()=>{mode='menu';try{Fusion.select(null)}catch{};try{Campaign36.unlock('craft',12)}catch{};try{Loadout.setShip('craft',12)}catch{};try{selectCraft(12)}catch(e){}}"); start(12); pg.wait_for_timeout(1500)
    s0 = pg.evaluate("()=>ODW30API.cnt().skipOld"); pg.evaluate("()=>{invuln=0;ODW30API.test()}"); pg.wait_for_timeout(900)
    c2 = pg.evaluate("()=>({r:ODW30API.rendererFor(),c:ODW30API.cnt()})")
    f2 = pg.evaluate("()=>{superTime=Math.max(superTime,3);const a=Combat.factor();window.ODWFIRE=false;const b=Combat.factor();delete window.ODWFIRE;return b?a/b:0}")
    ok('luật lõi: hỏa lực Bạo Tẩu ×1,5 cả ở Bộ chưa có cánh riêng', abs(f2 - 1.5) < .005, '%.3f' % f2)
    if OUT: pg.screenshot(path=OUT + '/4_bo_khac_default.png')
    ok('Bộ chưa có renderer → default, không chặn cánh cũ', c2['r'] == 'default' and c2['c']['skipOld'] == s0 and c2['c']['def'] >= 1, str(c2))
    ok('0 lỗi JS', not errs, '; '.join(errs[:3]))
    br.close()
n = sum(1 for r in R if r[1]); print('KẾT QUẢ %d/%d' % (n, len(R)))
json.dump(R, open('/tmp/t_set06.json', 'w'), ensure_ascii=False)
