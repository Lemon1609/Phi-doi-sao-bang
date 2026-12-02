# V2.6-C · TỔNG KIỂM KÊ: (1) đo thời gian boss "đang tiến vào" (ngừng khai hỏa) có / không bấm BỎ QUA thoại;
#  (2) nhịp bắn tên lửa / tàu con thực tế; (3) chụp lại robot + laser + tia lửa SAU khi boss đã vào vị trí.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boot import boot
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
START = "(a)=>{const [st,ship]=a;try{if(ship)Loadout.setShip(ship[0],ship[1])}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;const q=document.getElementById('q307');if(q)q.style.display='none';}"
KEEP = "()=>{const K=()=>{try{invuln=999;if(boss&&!boss.dead){if(!boss.__a26){boss.__a26=1;boss.max*=40;boss.hp=boss.max;if(boss.coreMax){boss.coreMax*=40;boss.coreHp=boss.coreMax;}for(const q of boss.parts||[]){q.max*=40;q.hp=q.max;}}if(boss.hp<boss.max*.6)boss.hp=boss.max;if(boss.coreMax&&boss.coreHp<boss.coreMax*.6)boss.coreHp=boss.coreMax;for(const q of boss.parts||[])if(!q.dead&&q.hp<q.max*.6)q.hp=q.max;}}catch{}requestAnimationFrame(K);};requestAnimationFrame(K);}"
PROBE = """(skip)=>new Promise(r=>{try{startBoss()}catch{};const w0=performance.now(),g0=time;let dlg=0,first=null;const F=()=>{let vis=false;try{for(const b of document.querySelectorAll('button')){if(/BỎ QUA/i.test(b.textContent)&&b.offsetParent){vis=true;if(skip)b.click();break;}}}catch{};if(vis){dlg++;if(first==null)first=(performance.now()-w0)/1000;}
 let en=false;try{en=!!(boss&&boss.entered76)}catch{};if(en||performance.now()-w0>40000){r({wall:(performance.now()-w0)/1000,game:time-g0,age:boss&&boss.age,y:boss&&boss.y,dlgFrames:dlg,dlgFirst:first,entered:en});return;}requestAnimationFrame(F);};requestAnimationFrame(F);})"""
WAITIN = "()=>new Promise(r=>{const w0=performance.now();const F=()=>{try{for(const b of document.querySelectorAll('button')){if(/BỎ QUA/i.test(b.textContent)&&b.offsetParent){b.click();break;}}}catch{};let en=false;try{en=!!(boss&&boss.entered76)}catch{};if(en&&performance.now()-w0>500||performance.now()-w0>40000){r(en);return;}requestAnimationFrame(F)};requestAnimationFrame(F)})"
RATE = """()=>new Promise(r=>{const seen=new WeakSet(),c={};let n0=performance.now(),g0=time;const F=()=>{try{for(const s of shots){if(seen.has(s))continue;seen.add(s);const k=s.gearKind||(s.escort40?'escort':s.ally?'ally':s.type==='drone'?'drone':s.weaponSource||'chinh');c[k]=(c[k]||0)+1;}}catch{};if(time-g0>=6){const d=time-g0;const o={};for(const k in c)o[k]=+(c[k]/d).toFixed(2);r({game_s:+d.toFixed(2),per_s:o});return;}requestAnimationFrame(F)};requestAnimationFrame(F)})"""
HOLD = "(dt)=>new Promise(r=>{window.__t0=time;const w0=performance.now();const F=()=>{try{if(performance.now()-w0>9000||time-window.__t0>=dt){mode='pause';r(time-window.__t0);return;}}catch{r(-1);return;}requestAnimationFrame(F);};requestAnimationFrame(F);})"
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg = ctx.new_page(); pg.set_default_timeout(180000); boot(pg, H)
    def fresh(st, ship):
        pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(6000); pg.evaluate("()=>{document.getElementById('tutorial392')?.remove()}")
        pg.evaluate(START, [st, ship]); pg.wait_for_timeout(2500)
    for skip in (False, True):
        fresh(40, ['craft', 0]); res['vao_boss_' + ('bo_qua' if skip else 'khong_bam')] = pg.evaluate(PROBE, skip)
        print(res, flush=True)
    for ship in (['craft', 0], ['craft', 13], ['craft', 4]):
        fresh(12, ship); pg.evaluate("()=>{try{const g=Progress.stats();window.__eqs=(g.equipment||[]).length}catch{}}")
        res['nhip_ban_%s%d' % (ship[0], ship[1])] = pg.evaluate(RATE); print(res, flush=True)
    for name, ship, sup in [('bat_4_ct8_robot', ['ct', 7], 1), ('bat_4_ct3_robot', ['ct', 2], 1), ('vfx_laser_boss', ['craft', 1], 0), ('vfx_hit_boss', ['craft', 0], 0), ('vfx_hit_boss_t13', ['craft', 12], 0)]:
        fresh(40, ship); pg.evaluate(KEEP); pg.evaluate("()=>{try{startBoss()}catch{}}"); ok = pg.evaluate(WAITIN)
        if sup: pg.evaluate("()=>{try{superCharge=1;activateSuper()}catch{};invuln=999}"); pg.evaluate(HOLD, 1.8)
        else: pg.wait_for_timeout(1200); pg.evaluate(HOLD, 0.03)
        pg.screenshot(path=OUT + '/' + name + '.png'); res[name] = {'entered': ok}; pg.evaluate("()=>{mode='play'}"); print(name, ok, flush=True)
    br.close()
json.dump(res, open(OUT + '/boss.json', 'w'), ensure_ascii=False, indent=1)
