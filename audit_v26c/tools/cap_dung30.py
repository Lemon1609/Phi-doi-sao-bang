# V2.6-C · TỔNG KIỂM KÊ · Phần C: ảnh nhúng nào THỰC SỰ được dùng trong 1 phiên (menu + trận) — đo cận dưới.
#  Ghi mọi drawImage (cả lúc dựng sẵn khi tải) + <img> / background-image của phần tử đang hiện ở từng màn.
#  python3 audit_v26c/tools/cap_dung26c.py <html tuyệt đối> <ra.json>
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boot import boot
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]
INIT = r"""(()=>{const U=window.__used26=window.__used26||new Set();const fp=s=>{if(!s||typeof s!=='string'||!s.startsWith('data:image'))return null;return s.length+':'+s.slice(-40);};window.__fp26=fp;
 const P=CanvasRenderingContext2D.prototype,od=P.drawImage;P.drawImage=function(im){try{const s=im&&(im.currentSrc||im.src);const f=fp(s);if(f)U.add(f);}catch{}return od.apply(this,arguments);};
 const pp=CanvasRenderingContext2D.prototype.createPattern;P.createPattern=function(im){try{const f=fp(im&&im.src);if(f)U.add(f);}catch{}return pp.apply(this,arguments);};
 window.__scan26=()=>{let n=0;for(const e of document.querySelectorAll('*')){const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;if(e.tagName==='IMG'){const f=fp(e.currentSrc||e.src);if(f){U.add(f);n++;}}const cs=getComputedStyle(e);for(const v of [cs.backgroundImage,cs.borderImageSource,cs.maskImage||'',cs.webkitMaskImage||'',cs.listStyleImage]){if(!v||v==='none')continue;for(const m of v.matchAll(/url\("?(data:image[^")]+)"?\)/g)){const f=fp(m[1]);if(f){U.add(f);n++;}}}for(const ps of ['::before','::after']){const c2=getComputedStyle(e,ps);const v=c2.backgroundImage;if(v&&v!=='none')for(const m of v.matchAll(/url\("?(data:image[^")]+)"?\)/g)){const f=fp(m[1]);if(f)U.add(f);}}}return n;};})();"""
LOB = "mode='menu';Lobby.show();try{Nav74.tab('home')}catch{}"
STEPS = [LOB, "try{Nav74.tab('equip')}catch{}", "KHO307.bag()", "NC307.open('craft:'+launchCraft,'adv')", "L8309.open()", "Nav74.F.stones.go()", "NT16.open()", "Nav74.F.sss.go()",
         "Ult72.open()", "Pilot67.open()", "L9309.open('pl')", "L9309.open('bst')", "L9309.open('shop')", "Nav74.F.wheel.go()", "Nav74.F.market.go()", "Nav74.F.tower.go()",
         "Nav74.F.challenge.go()", "Rift307.open()", "L11309.HS.on=false;Nav74.F.map.go()", "V77.open()", "Evo82.open()", "try{Gear44.open()}catch{}", "Nav74.F.chest.go()", "Ult72.open()", "Ult72.open();setTimeout(()=>{try{__x=[...document.querySelectorAll('button')].find(b=>/MÔ-ĐUN/.test(b.textContent));__x&&__x.click()}catch{}},400)", "L9309.open('bst')", "Nav74.F.skinshop.go()", "Nav74.F.gifts.go()", "try{Story80.journal()}catch{}"]
START = "(a)=>{const [st,ship]=a;try{if(ship)Loadout.setShip(ship[0],ship[1])}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}"
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.set_default_timeout(180000)
    boot(pg, H); used = set()
    pg.goto('file://' + H + '?nopop'); pg.wait_for_timeout(6000)
    print('vktt', pg.evaluate("()=>{let r=null;for(const id of ['fortress','grid','hunter','world','phaodai','luoidien','sansao','thegioi'])if(!r)try{if(Ult72.giftPick(id))r=id;}catch{};return [r,Ult72.state().main]}"))
    def grab():
        used.update(pg.evaluate("()=>[...window.__used26]"))
    pg.goto('file://' + H + '?nopop'); pg.wait_for_timeout(6000); grab()
    for s in STEPS:
        try:
            pg.evaluate("()=>{document.querySelectorAll('.m63,.adv70,.st71').forEach(e=>e.hidden=true);" + LOB + "}"); pg.wait_for_timeout(400)
            pg.evaluate("()=>{" + s + "}"); pg.wait_for_timeout(1500); pg.evaluate("()=>__scan26()")
        except Exception as e: print('lỗi', s, str(e)[:80])
    grab(); print('menu', len(used), flush=True)
    # Xưởng SSS: mở chi tiết từng món (ảnh 3 mốc Evo21 + icon) 
    try:
        pg.evaluate("()=>{try{Gear44.open()}catch{}}"); pg.wait_for_timeout(1200)
        pg.evaluate("async()=>{for(const b of [...document.querySelectorAll('[data-g44],[data-id]')].slice(0,60)){try{b.click()}catch{};await new Promise(r=>setTimeout(r,60));__scan26();}}"); pg.wait_for_timeout(500)
    except Exception as e: print('sss', str(e)[:80])
    grab()
    JOBS = [(12, ['craft', i], 0, None) for i in range(14)] + [(40, None, 1, k) for k in range(8)] + [(95, ['craft', 9], 1, None), (160, ['craft', 5], 1, None), (200, ['craft', 12], 1, None)]
    for st, ship, bs, setk in JOBS:
        pg.goto('file://' + H + '?nopop'); pg.wait_for_timeout(5500)
        if setk is not None: pg.evaluate("(k)=>{try{V26A.quick(k)}catch{}}", setk)
        pg.evaluate(START, [st, ship]); pg.wait_for_timeout(2500)
        pg.evaluate("()=>{try{Rank36.activate()}catch{}}"); pg.wait_for_timeout(1500)
        if bs: pg.evaluate("()=>{try{startBoss()}catch{}invuln=999;const K=()=>{try{invuln=999;if(boss&&boss.hp<boss.max*.6)boss.hp=boss.max}catch{}requestAnimationFrame(K)};requestAnimationFrame(K)}"); pg.wait_for_timeout(5000)
        pg.evaluate("()=>{try{superCharge=1;activateSuper()}catch{};invuln=999}"); pg.wait_for_timeout(2500)
        pg.evaluate("()=>{try{Ult72.useUlt()}catch{};try{document.getElementById('robot-skill').click()}catch{};try{document.getElementById('missile-action').click()}catch{}}"); pg.wait_for_timeout(1500); pg.evaluate("()=>__scan26()")
        pg.evaluate("()=>{try{finishStage36(false)}catch{}}"); pg.wait_for_timeout(2500); pg.evaluate("()=>__scan26()")
        grab(); print('trận', st, ship, setk, len(used), flush=True)
    br.close()
# quy dấu vân tay về khối + khóa
src = open(H, encoding='utf-8').read()
res = {}
for m in re.finditer(r'<(script|style)([^>]*)>(.*?)</\1>', src, re.S):
    bid = (re.search(r'id="([^"]+)"', m.group(2)) or [None, '(không id)'])[1]; body = m.group(3)
    for u in re.finditer(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+', body):
        s = u.group(0); f = '%d:%s' % (len(s), s[-40:])
        k = re.findall(r'["\']?([\w\-\.À-ỹ]+)["\']?\s*:\s*["\']?$', body[max(0, u.start() - 90):u.start()])
        d = res.setdefault(bid, {'n': 0, 'used': 0, 'mb': 0, 'mb_unused': 0, 'unused_keys': [], 'used_keys': []})
        d['n'] += 1; d['mb'] += len(s) / 1e6
        if f in used:
            d['used'] += 1; d['used_keys'].append(k[-1] if k else '?')
        else:
            d['mb_unused'] += len(s) / 1e6
            d['unused_keys'].append(k[-1] if k else '?')
for d in res.values(): d['mb'] = round(d['mb'], 3); d['mb_unused'] = round(d['mb_unused'], 3)
json.dump({'used_fp': len(used), 'blocks': res}, open(OUT, 'w'), ensure_ascii=False, indent=1)
tot = sum(d['mb'] for d in res.values()); un = sum(d['mb_unused'] for d in res.values())
print('ảnh MB %.1f · không thấy dùng %.1f MB' % (tot, un))
for k, d in sorted(res.items(), key=lambda x: -x[1]['mb_unused'])[:30]: print('%-22s %4d/%4d dùng · %.2f/%.2f MB không dùng' % (k, d['used'], d['n'], d['mb_unused'], d['mb']))
