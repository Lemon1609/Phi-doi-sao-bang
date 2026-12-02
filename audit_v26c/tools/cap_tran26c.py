# V2.6-C · TỔNG KIỂM KÊ · Phần 2b/3/4: ảnh trận 390×844, cận cảnh VFX, mật độ đạn 8 Bộ (không sửa logic game).
#  python3 audit_v26c/tools/cap_tran26c.py <html tuyệt đối> <thư mục ra> [ONLY=bat,vfx,dan]
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boot import boot
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ONLY = set((os.environ.get('ONLY') or 'bat,vfx,dan').split(','))
START = "(a)=>{const [st,ship]=a;try{if(ship)Loadout.setShip(ship[0],ship[1])}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;const q=document.getElementById('q307');if(q)q.style.display='none';}"
BOSS = "()=>{setInterval(()=>{try{for(const b of document.querySelectorAll('button')){if(/BỎ QUA/i.test(b.textContent)&&b.offsetParent){b.click();break;}}}catch{}},500);try{startBoss()}catch(e){}invuln=999;const K=()=>{try{invuln=999;if(boss&&!boss.dead){if(!boss.__a26){boss.__a26=1;boss.max*=40;boss.hp=boss.max;if(boss.coreMax){boss.coreMax*=40;boss.coreHp=boss.coreMax;}for(const q of boss.parts||[]){q.max*=40;q.hp=q.max;}}if(boss.hp<boss.max*.6)boss.hp=boss.max;if(boss.coreMax&&boss.coreHp<boss.coreMax*.6)boss.coreHp=boss.coreMax;for(const q of boss.parts||[])if(!q.dead&&q.hp<q.max*.6)q.hp=q.max;}}catch{}requestAnimationFrame(K);};requestAnimationFrame(K);}"
SUP = "()=>{try{superCharge=1;activateSuper()}catch{};invuln=999;window.__t0=time;}"
# đợi đúng dt giây ĐỒNG HỒ TRẬN kể từ __t0 rồi đứng hình (mode pause vẫn vẽ, không hiện bảng tạm dừng)
HOLD = "(dt)=>new Promise(r=>{const w0=performance.now();const F=()=>{try{if(performance.now()-w0>9000){mode='pause';r(-2);return;}if(time-window.__t0>=dt){mode='pause';r(time-window.__t0);return;}}catch{r(-1);return;}requestAnimationFrame(F);};requestAnimationFrame(F);})"
GO = "()=>{mode='play'}"
INFO = "()=>{let pb=0;try{pb=bullets.length}catch{};let ps=0;try{ps=shots.length}catch{};return {x:player.x,y:player.y,W,H,eb:pb,ps,sup:superTime,robot:!!activeRobot,boss:!!boss,bx:boss?boss.x:null,by:boss?boss.y:null,cw:canvas.getBoundingClientRect().width,ch:canvas.getBoundingClientRect().height,cl:canvas.getBoundingClientRect().left,ct:canvas.getBoundingClientRect().top}}"
def page(br):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg = ctx.new_page(); pg.set_default_timeout(180000)
    return pg
def fresh(pg):
    pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(6000)
    pg.evaluate("()=>{document.getElementById('tutorial392')?.remove();}")
def shot(pg, name, meta):
    pg.screenshot(path=OUT + '/' + name + '.png'); i = pg.evaluate(INFO); meta[name] = i; return i
meta = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    pg = page(br); boot(pg, H)
    if 'bat' in ONLY or 'vfx' in ONLY:
        # 1 · đợt thường + Bạo Tẩu chiến cơ (tàu 1, Tím+)
        fresh(pg); pg.evaluate(START, [12, ['craft', 0]]); pg.wait_for_timeout(4500); shot(pg, 'bat_1_thuong', meta)
        pg.evaluate(SUP); pg.evaluate(HOLD, 0.15); shot(pg, 'vfx_bt_015', meta); pg.evaluate(GO)
        pg.evaluate(HOLD, 1.2); shot(pg, 'bat_2_baotau', meta); pg.evaluate(GO)
        # 2 · boss xuất hiện (cảnh báo) + thanh máu
        fresh(pg); pg.evaluate(START, [40, ['craft', 0]]); pg.wait_for_timeout(2500); pg.evaluate(BOSS); pg.wait_for_timeout(700); shot(pg, 'bat_3a_canhbao', meta)
        pg.wait_for_timeout(5200); shot(pg, 'bat_3b_boss', meta)
        # 3 · Chiến Thần 8 biến robot đánh boss + khung biến hình 0,15 / 0,35 / 0,72 s
        for ct in (7, 5):
            fresh(pg); pg.evaluate(START, [40, ['ct', ct]]); pg.wait_for_timeout(2500); pg.evaluate(BOSS); pg.wait_for_timeout(6000)
            pg.evaluate(SUP)
            for t in (0.15, 0.35, 0.72): pg.evaluate(HOLD, t); shot(pg, 'vfx_ct%d_%03d' % (ct + 1, int(t * 100)), meta); pg.evaluate(GO)
            pg.evaluate(HOLD, 2.0); shot(pg, 'bat_4_ct%d_robot' % (ct + 1), meta); pg.evaluate(GO)
        # 4 · chớp nòng + laser (tàu 2 Cực Quang) + tia lửa trúng giáp boss
        fresh(pg); pg.evaluate(START, [40, ['craft', 1]]); pg.wait_for_timeout(2500); pg.evaluate(BOSS); pg.wait_for_timeout(6500)
        pg.evaluate("()=>{window.__t0=time}"); pg.evaluate(HOLD, 0.05); shot(pg, 'vfx_laser_boss', meta); pg.evaluate(GO)
        fresh(pg); pg.evaluate(START, [40, ['craft', 0]]); pg.wait_for_timeout(2500); pg.evaluate(BOSS); pg.wait_for_timeout(6500)
        pg.evaluate("()=>{window.__t0=time}"); pg.evaluate(HOLD, 0.05); shot(pg, 'vfx_hit_boss', meta); pg.evaluate(GO)
    if 'dan' in ONLY:
        for k in range(int(os.environ.get('K0', '0')), 8):
            for md in [m for m in ('thuong', 'ct') if not os.environ.get('MD') or m == os.environ['MD']]:
                if os.environ.get('KS') and str(k + 1) not in os.environ['KS'].split(','): continue
                fresh(pg)
                pg.evaluate("(a)=>{const [k,md]=a;try{V26A.quick(k)}catch{};const s=V26A.SETS[k];if(md==='thuong'){try{Loadout.setShip('craft',s.crafts[0])}catch{};const S=Progress.getState();for(const kd of ['armor','missiles','sidearm']){const L=S.items.filter(i=>i.kind===kd&&s.normal[kd].includes(i.variant));if(L[0])try{Loadout.setGear(kd,L[0].id)}catch{}}}}", [k, md])
                pg.evaluate(START, [40, None]); pg.wait_for_timeout(2500); pg.evaluate(BOSS); pg.evaluate("()=>new Promise(r=>{const t0=performance.now();const F=()=>{let n=0;try{n=bullets.length}catch{};try{for(const b of document.querySelectorAll('button')){if(/BỎ QUA/i.test(b.textContent)&&b.offsetParent){b.click();break;}}}catch{};if((n>=18&&performance.now()-t0>7000)||performance.now()-t0>20000)r(n);else requestAnimationFrame(F)};requestAnimationFrame(F)})")
                if md == 'ct': pg.evaluate(SUP); pg.evaluate(HOLD, 1.6)
                else: pg.evaluate("()=>{window.__t0=time}"); pg.evaluate(HOLD, 0.6)
                i = shot(pg, 'dan_b%d_%s' % (k + 1, md), meta)
                i.update(pg.evaluate("()=>{let n=null;try{n=Loadout.name(Loadout.ship())}catch{};const g={};for(const kd of ['armor','missiles','sidearm']){try{g[kd]=JSON.stringify(Loadout.gear(kd))}catch{}}return {ship:n,gear:g}}"))
                pg.evaluate(GO); print('dan', k + 1, md, i.get('ship'), i['eb'], i['ps'], flush=True)
    br.close()
json.dump(meta, open(OUT + '/tran_%s.json' % os.environ.get('K0', '0'), 'w'), ensure_ascii=False, indent=1)
print('xong', len(meta))
