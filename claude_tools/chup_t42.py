# V3.0-A · chụp ảnh bảng duyệt T42 (chạy được cả bản cũ 85444e8 để làm cột "Trước")
#  python3 claude_tools/chup_t42.py <html tuyệt đối> <thư mục ra> [ONLY=tf,tier,hit,sh,t14,hb,warn,bg]
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../audit_v26c/tools')
from boot import boot
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ONLY = set((os.environ.get('ONLY') or 'tf,tier,hit,sh,t14,hb,warn,bg').split(','))
START = "(a)=>{const [st,ship]=a;try{if(ship)Loadout.setShip(ship[0],ship[1])}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;const q=document.getElementById('q307');if(q)q.style.display='none';}"
KEEP = "()=>{try{startBoss()}catch{};const K=()=>{try{invuln=999;if(boss&&!boss.dead){if(!boss.__a){boss.__a=1;boss.max*=40;boss.hp=boss.max;if(boss.coreMax){boss.coreMax*=40;boss.coreHp=boss.coreMax;}for(const q of boss.parts||[]){q.max*=40;q.hp=q.max;}}if(boss.hp<boss.max*.6)boss.hp=boss.max;if(boss.coreMax&&boss.coreHp<boss.coreMax*.6)boss.coreHp=boss.coreMax;}}catch{}requestAnimationFrame(K)};K();}"
WAITIN = "()=>new Promise(r=>{const w0=performance.now();const F=()=>{let en=false;try{en=!!(boss&&boss.entered76)}catch{};if(en&&performance.now()-w0>400||performance.now()-w0>30000){r(en);return;}requestAnimationFrame(F)};requestAnimationFrame(F)})"
HOLD = "(dt)=>new Promise(r=>{const w0=performance.now();const F=()=>{try{if(performance.now()-w0>9000||time-window.__t0>=dt){mode='pause';r(time-window.__t0);return;}}catch{r(-1);return;}requestAnimationFrame(F);};requestAnimationFrame(F);})"
meta = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg = ctx.new_page(); pg.set_default_timeout(180000)
    boot(pg, H)
    def fresh(st, ship, boss=True):
        pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(6000); pg.evaluate("()=>{document.getElementById('tutorial392')?.remove()}")
        pg.evaluate(START, [st, ship]); pg.wait_for_timeout(2500)
        if boss: pg.evaluate(KEEP); pg.evaluate(WAITIN)
    def shot(n): pg.screenshot(path=OUT + '/' + n + '.png'); meta[n] = pg.evaluate("()=>({x:player.x,y:player.y})")
    if 'tf' in ONLY:
        for ct in (7, 5):
            fresh(40, ['ct', ct]); pg.evaluate("()=>{superCharge=1;activateSuper();window.__t0=time}")
            for t in (.15, .35, .72): pg.evaluate(HOLD, t); shot('tf_ct%d_%03d' % (ct + 1, int(t * 100))); pg.evaluate("()=>{mode='play'}")
    if 'tier' in ONLY:
        for tr in (0, 1, 2):
            fresh(40, ['ct', 7]); pg.evaluate("(t)=>{window.__tier26=t;superCharge=1;activateSuper();window.__t0=time}", tr); pg.evaluate(HOLD, 1.6); shot('tier_ct8_%d' % tr); pg.evaluate("()=>{mode='play'}")
    if 'hit' in ONLY:
        for sid in (0, 6):
            fresh(40, ['craft', sid]); pg.wait_for_timeout(1500); pg.evaluate("()=>{window.__t0=time}"); pg.evaluate(HOLD, .04); shot('hit_t%d' % (sid + 1)); pg.evaluate("()=>{mode='play'}")
    if 'sh' in ONLY:
        fresh(12, None, False)
        pg.evaluate("()=>{try{V26A.quick(7)}catch{}}")
        pg.evaluate(START, [12, ['craft', 13]]); pg.wait_for_timeout(3000)
        pg.evaluate("()=>{try{bulletShieldTime=6;shield=Math.max(shield,2)}catch{};window.__t0=time}"); pg.evaluate(HOLD, .3); shot('sh_bo8'); pg.evaluate("()=>{mode='play'}")
        meta['sh_bo8_armor'] = pg.evaluate("()=>{try{return Gear44.activeId('armor')}catch{return null}}")
    if 't14' in ONLY:
        fresh(12, None, False); pg.evaluate("()=>{try{V26A.quick(7)}catch{}}"); pg.evaluate(START, [12, ['craft', 13]]); pg.wait_for_timeout(4500)
        pg.evaluate("()=>{window.__t0=time}"); pg.evaluate(HOLD, .05); shot('t14_bo8'); pg.evaluate("()=>{mode='play'}")
    if 'hb' in ONLY:
        fresh(12, ['craft', 0], False); pg.wait_for_timeout(2000); pg.evaluate("()=>{window.__t0=time}"); pg.evaluate(HOLD, .05); shot('hb_t1')
    if 'warn' in ONLY:
        fresh(40, ['craft', 0], False); pg.evaluate("()=>{try{startBoss()}catch{};window.__t0=time}")
        for t in (.3, 1.2, 2.6): pg.evaluate(HOLD, t); shot('warn_%03d' % int(t * 100)); pg.evaluate("()=>{mode='play'}")
    if 'bg' in ONLY:
        for st in (12, 30, 45, 70, 110, 150, 190):
            fresh(st, ['craft', 0], False); pg.wait_for_timeout(1500); shot('bg_%03d' % st)
    br.close()
json.dump(meta, open(OUT + '/t42.json', 'w'), ensure_ascii=False, indent=1); print('xong', len(meta))
