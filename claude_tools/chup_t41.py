# V2.6-C · chụp ảnh cho bảng T41 (chạy được cả bản cũ để làm cột "Trước")
#  python3 claude_tools/chup_t41.py <html tuyệt đối> <thư mục ra> [ONLY=hop,kho,pick,tui,bo,hud,ct6]
import sys, os, json
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ONLY = set((os.environ.get('ONLY') or 'hop,kho,pick,tui,bo,hud,ct6').split(','))
def boot(pg):
    pg.goto('file://' + H, timeout=120000); pg.wait_for_timeout(7000)
    pg.evaluate("()=>{try{Admin66.tryCode('SAOBANG-ADMIN-2026',1);Admin66.tryCode('SAOBANG-ADMIN-2026',1);}catch(e){}}"); pg.wait_for_timeout(1500)
    pg.reload(timeout=120000); pg.wait_for_timeout(7000)
    pg.evaluate("()=>{try{Progress.setLocked(false);Campaign36.acquire('craft',13,'','story')}catch{}try{for(let i=0;i<14;i++){try{Workshop.grant({craft:i,fragments:999})}catch{}}}catch{}try{for(const R of SSS_RECIPES){try{Fusion.mergeSSS(...R)}catch(e){}}}catch{}}")
def page(br):
    pg = br.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg.add_init_script("localStorage.setItem('saobang-gfx-v66','light');"); return pg
def battle(pg, ct=None):
    pg.evaluate("(ct)=>{if(ct!=null)try{Fusion.select('sss:'+ct)}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value='40';Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}", ct)
    pg.wait_for_timeout(2500); pg.evaluate("()=>{try{startBoss()}catch(e){}invuln=999;const K=()=>{try{if(boss&&boss.hp<boss.max*.55)boss.hp=boss.max;}catch{}requestAnimationFrame(K);};requestAnimationFrame(K);}")
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    if ONLY & {'hop', 'kho', 'pick', 'tui', 'bo'}:
        pg = page(br); boot(pg)
        if 'hop' in ONLY:
            pg.evaluate("async()=>{try{Nav74.tab('home')}catch{};Hub40.open('fusion');await new Promise(r=>setTimeout(r,2200));const b=document.querySelector('.ht197 .ht-s[data-k=\"7\"]');b&&b.click();await new Promise(r=>setTimeout(r,250));}")
            pg.screenshot(path=OUT + '/hop_ct8_250ms.png'); pg.wait_for_timeout(1500); pg.screenshot(path=OUT + '/hop_ct8.png')
            pg.evaluate("()=>{try{Hub40.close()}catch{}}")
        pg.evaluate("async()=>{try{Fusion.select('sss:6')}catch{};try{Nav74.tab('home')}catch{};await new Promise(r=>setTimeout(r,900));}")
        pg.screenshot(path=OUT + '/sanh_ct.png')
        if ONLY & {'kho', 'pick', 'tui', 'bo'}:
            pg.evaluate("async()=>{try{Nav74.tab('equip')}catch{};await new Promise(r=>setTimeout(r,3500));}")
            pg.screenshot(path=OUT + '/kho_ct.png')
        if 'pick' in ONLY:
            pg.evaluate("async()=>{const s=document.querySelector('#hub40 .hb-slot.c9ship');s&&s.click();await new Promise(r=>setTimeout(r,700));}")
            pg.screenshot(path=OUT + '/pick_ship.png')
            pg.evaluate("async()=>{const p=document.getElementById('p42');if(p)p.hidden=true;const s=document.querySelector('#hub40 .hb-slot[data-k307k=armor]');s&&s.click();await new Promise(r=>setTimeout(r,700));}")
            pg.screenshot(path=OUT + '/pick_armor.png')
            pg.evaluate("()=>{const p=document.getElementById('p42');if(p)p.hidden=true;}")
        if 'tui' in ONLY:
            pg.evaluate("async()=>{try{KHO307.bag()}catch{};await new Promise(r=>setTimeout(r,1200));}")
            pg.screenshot(path=OUT + '/tui.png'); pg.evaluate("()=>{try{KHO307.close()}catch{}}")
        if 'bo' in ONLY:
            pg.evaluate("async()=>{try{Nav74.tab('equip')}catch{};await new Promise(r=>setTimeout(r,1200));const c=document.querySelector('#set26');c&&c.click();await new Promise(r=>setTimeout(r,700));}")
            pg.screenshot(path=OUT + '/bo_panel.png')
        pg.close()
    if 'hud' in ONLY:
        pg = page(br); pg.goto('file://' + H, timeout=120000); pg.wait_for_timeout(7000); battle(pg); pg.wait_for_timeout(700)
        pg.screenshot(path=OUT + '/hud_warn.png'); pg.wait_for_timeout(4200); pg.evaluate("()=>{superTime=8;bulletShieldTime=8;invuln=999;}"); pg.wait_for_timeout(1500)
        pg.screenshot(path=OUT + '/hud_boss.png'); pg.close()
    if 'ct6' in ONLY:
        pg = page(br); boot(pg); battle(pg, 5); pg.wait_for_timeout(5000)
        pg.evaluate("()=>{try{superCharge=1;activateSuper()}catch{}}")
        for i, ms in enumerate([120, 300, 500, 900]):
            pg.wait_for_timeout(ms - ([0, 120, 300, 500][i])); pg.screenshot(path=OUT + '/ct6_%d.png' % ms)
        pg.close()
    br.close()
print('xong', sorted(os.listdir(OUT)))
