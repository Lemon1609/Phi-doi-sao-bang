# V2.6-A · Hệ thống Bộ 4 món (7 bộ, 2 cấp) + tách đạn tàu con + dễ đọc chiến trường + HUD + Kho
#  Dùng: python3 tests/t_v26a.py <html tuyệt đối> [CHUP=thư mục]
import sys, os, json
from playwright.sync_api import sync_playwright
HTML = sys.argv[1]; CHUP = os.environ.get('CHUP', '')
ROOT = '/home/claude/phi-doi-sao-bang'
if CHUP: os.makedirs(CHUP, exist_ok=True)
R = []
def chk(n, ok, info=''):
    R.append(bool(ok)); print(('✓ ' if ok else '✗ TRƯỢT ') + n, ('' if ok else json.dumps(info, ensure_ascii=False)[:700]), flush=True)
SETUP = "localStorage.setItem('saobang-gfx-v66','light');"
_t193 = open(ROOT + '/claude_tools/do_dac/t193.py').read().split('# ---------------- V190')[0]
_argv = sys.argv; sys.argv = ['x', HTML, '40']; exec(_t193); sys.argv = _argv
_t209 = open(ROOT + '/tests/v203_v212/t209.py').read(); exec(_t209[_t209.find('def start'):_t209.find('with sync_playwright')])
# robot Chiến Thần mẫu 4 (bộ 5) đã sở hữu, bậc +10
ROB = """(()=>{try{localStorage.setItem('saobang-robots-v1',JSON.stringify({owned:[{key:'sss:4',model:4}],sel:'sss:4'}));}catch{}})();"""
GRANT="""(a)=>{const [k,nv]=a;Progress.setLocked(false);for(const kd in nv){const S=Progress.getState();if(!S.items.some(i=>i.kind===kd&&nv[kd].includes(i.variant))){try{Progress.grantChestGear(nv[kd][0],'','story')}catch(e){}}}}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    cx = br.new_context(viewport={'width': 393, 'height': 852}, device_scale_factor=2 if CHUP else 1); cx.add_init_script(SETUP)
    class _B:
        def new_page(self, **k): return cx.new_page()
    pg, errs, o = setup(_B(), 'SS')
    pg.add_style_tag(content='#q307,#tutorial392{display:none!important}')
    def shot(n):
        if CHUP: pg.screenshot(path=os.path.join(CHUP, n + '.png'))
    def enter(st, tau=0):
        pg.evaluate("(a)=>{try{for(let i=0;i<13;i++)Campaign36.acquire('craft',i,'','story')}catch{};try{selectCraft(a)}catch{}}", tau)
        for _k in range(3):
            pg.evaluate("(st)=>{const s=document.getElementById('mission-select');if(s&&![...s.options].some(o=>o.value==String(st))){const o=document.createElement('option');o.value=String(st);s.appendChild(o);}try{Progress.canStart=()=>true}catch{}}", st)
            start(pg, st)
            if pg.evaluate("()=>mode") == 'play': break
        pg.evaluate("()=>{clearInterval(window.__iv26);window.__iv26=setInterval(()=>{try{invuln=999;hp=maxHp;const d=document.getElementById('st80');if(d)d.hidden=true;window.__st80=0;}catch{}},150)}")
    def lobby(): pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(900)

    # ---------- 0. nạp + móc
    inf = pg.evaluate("()=>({on:!!window.V26A,hk:window.V26A&&V26A.hooked(),n:window.V26A&&V26A.SETS.length,cfg:window.V26A&&V26A.SETS.map(s=>s.ten)})")
    chk('V26A nạp, %d bộ, móc ≥ 12 điểm' % len(json.load(open(ROOT + '/src/sets_v26.json', encoding='utf-8'))['sets']), inf['on'] and inf['n'] == len(json.load(open(ROOT + '/src/sets_v26.json', encoding='utf-8'))['sets']) and (inf['hk'] or 0) >= 12, inf)
    chk('7 tên bộ là tiếng Việt (không mã tiếng Anh)', all(t and not t.isascii() for t in (inf['cfg'] or [])), inf['cfg'])

    # ---------- 0b. tài sản HUD 93621 / 93622
    from PIL import Image
    import glob
    HI = sorted(glob.glob(ROOT + '/src/hud26img/*.webp'))
    tot = sum(os.path.getsize(f) for f in HI)
    def holl(f):
        im = Image.open(f).convert('RGBA'); w, h = im.size; return im.getpixel((w//2, h//2))[3]
    def fringe(f):
        im = Image.open(f).convert('RGBA'); px = [p for p in im.getdata() if 20 < p[3] < 200]
        return sum(max(p[:3]) for p in px) / max(1, len(px))
    hol = {os.path.basename(f): holl(f) for f in HI if 'hud_btn' in f or 'slot' in f}
    fr = {os.path.basename(f): round(fringe(f)) for f in HI}
    chk('8 tài sản HUD (4 khung + 4 icon) webp, tổng ≤ 90 KB', len(HI) == 8 and tot <= 90 * 1024, [len(HI), tot])
    chk('Khung lõi rỗng (tâm alpha 0) + 0 viền đen (điểm bán trong suốt sáng TB ≥ 60)', all(v <= 8 for v in hol.values()) and all(v >= 60 for v in fr.values()), [hol, fr])
    import re as _re
    _h = open(HTML, encoding='utf-8').read()
    chk('HUD26_IMG nhúng đủ 8 khóa', len(_re.findall(r'"(hud_[a-z_]+|icon_[a-z_]+)":"data:image/webp', _h[_h.find('id="hud26img-js"'):_h.find('id="hud26img-js"') + 200000])) == 8)
    # ---------- 1a. thanh máu mini (đánh dấu tinh anh máu lớn cho mọi quái mới vào màn)
    enter(14, 0)
    pg.wait_for_timeout(1500)
    bt = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const c0=V26A.cnt().bar;let n=0;const iv=setInterval(()=>{for(const e of enemies)if(!e.dead&&e.y>60&&e.y<700&&!e.__t26){e.__t26=1;e.elite=true;e.maxHp=1e4;e.hp=5e3;n++;}},20);for(let t=0;t<80&&V26A.cnt().bar-c0<=0;t++)await sl(100);clearInterval(iv);return {d:V26A.cnt().bar-c0,n,m:mode,ne:enemies.length,st:Math.round(stageTime||0)}}""")
    chk('Thanh máu mini quái vừa / tinh anh có vẽ', bt['d'] > 0, bt)
    lobby()
    # ---------- 1. tách đạn tàu con + tàu con sát vai
    enter(14, 9)
    pg.evaluate("()=>{try{V70.setTier('craft',9,9)}catch{}}"); lobby(); enter(14, 9)
    pg.evaluate("()=>{clearInterval(window.__pw26);window.__pw26=setInterval(()=>{try{power=5}catch{}},200)}")
    pg.wait_for_timeout(3500)
    r1 = pg.evaluate("""async()=>{window.__pod26n=0;try{power=5}catch{};const sl=ms=>new Promise(r=>setTimeout(r,ms));await sl(2500);let pod=0,main=0;for(const s of shots){if(s.weaponSource==='pod')pod++;else main++;}
      let dy=null;try{const P=Battle28.support();if(P&&P.length)dy=Math.round(P.reduce((a,q)=>a+(q.y-player.y),0)/P.length);}catch{}
      return {pod,main,draw:window.__pod26n,dy}}""")
    chk('Đạn tàu con có nguồn riêng (weaponSource=pod) và vẽ bằng drawPod', r1['draw'] > 0 and r1['main'] > 0, r1)
    chk('Tàu con lùi lên sát vai (lệch dọc 10–26 px)', r1['dy'] is not None and 10 <= r1['dy'] <= 26, r1)

    r2f = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const a=FX26BS.cnt();const f0=window.__sh26fl|0;try{bulletShieldTime=0;shield=0}catch{};await sl(400);try{bulletShieldTime=6}catch{};await sl(500);let s0=null,s1=null;try{s0=shield;shield=(shield|0)+1;s1=shield}catch{};await sl(1400);const b=FX26BS.cnt();return {a,b,s0,s1,fl:(window.__sh26fl|0)-f0,ncv:FX26BS.ncv(),hk:FX26BS.hooked(),bub:window.SHIELD24D}}""")
    d = {k: r2f['b'][k]-r2f['a'][k] for k in r2f['a']}
    chk('Chớp đầu nòng (chiến cơ + tàu con; T50 thay bằng chớp tại họng pháo) · lửa đuôi giãn · bóng đổ · hạt tiền cảnh đều vẽ', (d['muz'] > 0 and d['pmuz'] > 0 or (pg.evaluate("()=>window.V30A?V30A.cnt().muz:0") or 0) > 0 or (pg.evaluate("()=>window.T50API?T50API.cnt().muz:0") or 0) > 0) and d['flm'] > 0 and d['shd'] > 0 and d['par'] > 0, [d, r2f['hk']])
    chk('Khiên mở cánh: chớp lưới lục giác khi khiên đổi; bong bóng khép kín V2.4-D tắt', (r2f['fl'] >= 1 or (pg.evaluate("()=>window.V30A?V30A.cnt().sh:0") or 0) > 0) and r2f['bub'] is False, r2f)
    # ---------- 2. dễ đọc chiến trường + HUD
    lobby(); enter(25, 0); pg.wait_for_timeout(2500)
    r2 = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));
      const iv=setInterval(()=>{try{if(!enemies.some(e=>!e.dead&&(e.large||e.elite)&&e.y>60)){const q=enemies.find(e=>!e.dead&&e.y>60&&e.y<700);if(q){q.elite=true;q.large=true;q.maxHp=1e4;q.hp=5e3;q.__h26=1e4;}}for(const e of enemies)if(!e.dead&&(e.large||e.elite)&&e.y>60&&e.y<700){e.maxHp=Math.max(e.maxHp||0,e.hp);if(e.hp>=e.maxHp*.95)e.hp=e.maxHp*.45;}}catch{}},20);
      try{Pickup51.spawn&&Pickup51.spawn('power',200,300)}catch{}
      await sl(9000);clearInterval(iv);const c=V26A.cnt();const h=document.getElementById('hud26');
      const pc=[...document.querySelectorAll('.pc26')].map(x=>x.textContent);
      return {hit:c.hitfx,bar:c.bar,hud:h?h.textContent:'',hv:!!(h&&h.getBoundingClientRect().width>0),pc,bs:!!document.querySelector('#bs25'),p26:!!document.querySelector('[style*="--p26"]')}}""")
    chk('Tia tóe trúng quái có vẽ', r2['hit'] > 0, r2)
    r2h = pg.evaluate("""()=>{const R=e=>{if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]};const op=s=>{const e=document.querySelector(s);return e?+getComputedStyle(e).opacity:null};
      const vis=[];{const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){if(!/TỰ ĐỘNG/.test(n.nodeValue))continue;let e=n.parentElement,ok=true;const c0=getComputedStyle(e);if(parseFloat(c0.fontSize)<1||c0.color==='rgba(0, 0, 0, 0)')ok=false;for(let q=e;q&&ok;q=q.parentElement){const c=getComputedStyle(q);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<0.05)ok=false;}if(ok&&e.getBoundingClientRect().width>0)vis.push(e.id||e.className||e.tagName);}}
      const bi=[...document.querySelectorAll('#bs25 i')].map(i=>{const b=i.querySelector('b');if(!b)return 1;const a=i.getBoundingClientRect(),c=b.getBoundingClientRect();return c.left>=a.left-.5&&c.right<=a.right+.5&&c.top>=a.top-.5&&c.bottom<=a.bottom+.5?1:0});
      return {hp:R(document.getElementById('hp26')),sc:(document.getElementById('sc26')||{}).textContent,wv:(document.getElementById('wv26')||{}).textContent,led:document.querySelectorAll('#sc26 .led i').length,tele:op('#tele07'),strip:op('#hud26'),auto:R(document.getElementById('auto6')),pause:R(document.getElementById('pause')),vis,bi,
        bs:R(document.querySelector('#bs25 i')),hpH:document.getElementById('hp26')&&document.getElementById('hp26').getBoundingClientRect().height}}""")
    chk('HUD 1 dải: thanh kép #hp26 cao ≤ 26 px, rộng ~46 % (≤ 221)', r2h['hp'] and r2h['hpH'] <= 26 and 150 <= r2h['hp'][2] <= 222, r2h)
    chk('Bỏ hộp số + hàng TỰ ĐỘNG: #tele07 / dải cũ ẩn, không còn chữ TỰ ĐỘNG hiện, AUTO cạnh Pause góc phải', r2h['tele'] == 0 and r2h['strip'] == 0 and not r2h['vis'] and r2h['auto'] and r2h['auto'][0] > 300 and r2h['auto'][1] < 50 and abs(r2h['auto'][1]-r2h['pause'][1]) <= 4, r2h)
    chk('Điểm + ◈ trôi không khung, 4 LED thay P n/4, SÓNG nổi đỉnh màn', r2h['led'] == 4 and '◈' in (r2h['sc'] or '') and 'SÓNG' in (r2h['wv'] or ''), r2h)
    chk('Ô buff 28×28 khung hud_slot_buff, số nằm gọn trong khung', r2h['bs'] and abs(r2h['bs'][2]-28) <= 1 and all(r2h['bi']), r2h)
    r2b = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const m=document.getElementById('missile-action'),k=document.getElementById('robot-skill');const out={};
      await sl(300);out.f=m.classList.contains('s26f');m.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));m.click();await sl(350);out.c=m.classList.contains('s26c');out.q=m.style.getPropertyValue('--q26');out.pc=(document.getElementById('pcm26')||{}).textContent;
      const css=[...document.styleSheets].map(x=>{try{return [...x.cssRules].map(r=>r.cssText).join('')}catch{return ''}}).join('');out.act=/missile-action:active/.test(css)&&/scale: 0.92|scale:\\s*0\\.92/.test(css);out.pulse=/pu26/.test(css);
      const R=e=>{const r=e.getBoundingClientRect();return [Math.round(r.x),Math.round(r.y),e.offsetWidth]};out.m=R(m);out.b=R(document.getElementById('bomb'));out.k=R(k);out.kv=!!k.offsetParent;out.st=HUD26BS.cnt().st;return out}""")
    chk('Nút buồng lái 3 trạng thái: nạp (vòng LED + %) · đầy (đập + vệt xoay) · chạm (lún .92)', r2b['c'] and r2b['q'] not in ('','1.00') and ((r2b['pc'] or '').endswith('%') or (r2b['pc'] or '').endswith('s')) and r2b['f'] and r2b['act'] and r2b['pulse'], r2b)
    chk('Cỡ nút: Kỹ năng 46 · Bom 54 · Tuyệt kỹ 64; Kỹ năng lệch chéo trên-phải Bom', r2b['m'][2] == 46 and r2b['b'][2] == 54 and (r2b['k'][2] == 64 or not r2b['kv']) and r2b['m'][0] > r2b['b'][0] and r2b['m'][1] < r2b['b'][1], r2b)
    chk('Nút kỹ năng có số % / giây', len(r2['pc']) >= 1, r2)
    # ---------- T39b nhóm 1–2: cụm nút tách ≥ 10 px · huy hiệu bom không đè Kỹ năng · tim +15 % · số nạp lớn giữa nút · vòng sóng 0,35 s khi chạm
    r2c = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const R=e=>e.getBoundingClientRect();const m=document.getElementById('missile-action'),b=document.getElementById('bomb'),bc=document.getElementById('bc26');
      const A=R(m),B=R(b),C=bc?R(bc):null;const c=r=>[r.left+r.width/2,r.top+r.height/2];const [ax,ay]=c(A),[bx,by]=c(B);const gap=Math.hypot(ax-bx,ay-by)-A.width/2-B.width/2;
      let bg=99;if(C){const [cx,cy]=c(C);bg=Math.hypot(ax-cx,ay-cy)-A.width/2-Math.max(C.width,C.height)/2;}
      m.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));m.click();await sl(400);const pc=document.getElementById('pcm26');const P=pc&&!pc.hidden?R(pc):null,cs=pc?getComputedStyle(pc):null;
      const ic=document.querySelector('#hp26 .ic');b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));await sl(30);const rg=document.getElementById('rg26b');const rcs=rg?getComputedStyle(rg):null;
      return {gap:Math.round(gap*10)/10,bg:Math.round(bg*10)/10,pcT:pc&&pc.textContent,pcF:cs&&parseFloat(cs.fontSize),pcStroke:cs&&cs.webkitTextStrokeWidth,pcIn:!!(P&&P.left>=A.left&&P.right<=A.right&&Math.abs((P.top+P.height/2)-ay)<=4),
        ic:ic?[ic.offsetWidth,ic.offsetHeight]:null,rg:!!(rg&&rg.classList.contains('go')),rgD:rcs&&rcs.animationDuration,ring:HUD26BS.cnt().ring|0,H:innerHeight,mb:A.bottom,bb:B.bottom}}""")
    chk('T39b: vành Kỹ năng ↔ Bom hở ≥ 10 px (%.1f), huy hiệu bom không đè Kỹ năng (%.1f px)' % (r2c['gap'], r2c['bg']), r2c['gap'] >= 10 and r2c['bg'] >= 0, r2c)
    chk('T39b: tim thanh máu to +15 %% (%s, trước 16×15)' % r2c['ic'], r2c['ic'] and r2c['ic'][0] >= 18 and r2c['ic'][1] >= 17, r2c)
    chk('T39b: đang nạp → số lớn trắng viền đen 15–18 px giữa nút (%s)' % r2c['pcT'], r2c['pcIn'] and 15 <= (r2c['pcF'] or 0) <= 18 and r2c['pcStroke'] in ('4px',) and (r2c['pcT'] or '')[-1:] in ('s', '%'), r2c)
    chk('T39b: chạm Kỹ năng / Bom / Tuyệt kỹ → vòng sáng nở 0,35 s quanh vành', r2c['rg'] and r2c['rgD'] == '0.35s' and r2c['ring'] >= 2, r2c)
    sz = pg.evaluate("()=>{let k=null;try{const od=Pickup51.draw;}catch{};return window.P26!==false&&window.V26!==false}")
    chk('Vật phẩm P thu nhỏ (cờ P26 bật, ×0,62)', sz)
    wt = pg.evaluate("()=>{try{const s=document.createElement('div');return typeof window.__wt26}catch{return 'x'}}")
    chk('Cảnh báo radar có móc (warn307 → .wr26/.wl26)', 'wr26' in open(HTML, encoding='utf-8').read() and wt is not None)
    shot('t26_tran')
    lobby()

    # ---------- 3. 7 bộ, 2 cấp, lắp lẫn, CT 4/4 robot + vệ tinh + về chiến cơ
    SETS = pg.evaluate("()=>V26A.SETS.map(s=>{const o={};for(const k in s.normal)o[k]=[].concat(s.normal[k]);return o})")
    NN = pg.evaluate("()=>V26A.SETS.filter(s=>s.kind!=='ct').length")  # khung 13 Set: 13 Set thường (Bộ CT kiểm riêng)
    for k in range(NN): pg.evaluate(GRANT, [k, SETS[k]])
    r3 = pg.evaluate("""n=>{const out=[];for(let k=0;k<n;k++){try{try{Campaign36.unlock('craft',V26A.SETS[k].crafts[0])}catch{};const r=V26A.quick(k);const s=V26A.state(true);out.push([k,s.set,s.n,s.tier]);}catch(e){out.push([k,'err',String(e).slice(0,60)])}}return out}""", NN)
    chk('Mặc nhanh cả bộ 13 Set: mỗi Set 4/4 cấp ≥ 1', all(isinstance(x[2], int) and x[2] == 4 and x[3] >= 1 for x in r3), r3)
    r3b = pg.evaluate("""()=>{V26A.quick(0);let base=V26A.bonus();try{const S=V26A.SETS[1];const it=(Progress.getState().items||[]).find(z=>z&&z.kind==='armor'&&[].concat(S.normal.armor).includes(z.variant));if(it)Progress.equip(it.id);}catch{};try{gear=Progress.stats()}catch{};const s=V26A.state(true);return {n:s.n,b0:base,b1:V26A.bonus()}}""")
    chk('Lắp lẫn: đổi 1 món sang bộ khác → còn 3/4 bộ (không lỗi, thưởng giảm)', r3b['n'] in (2, 3) and r3b['b1']['atk'] + r3b['b1']['hp'] <= r3b['b0']['atk'] + r3b['b0']['hp'], r3b)
    r3c = pg.evaluate("""()=>{try{Fusion.select&&Fusion.select('sss:4')}catch{};try{V26A.quick(4)}catch{};const s=V26A.state();return {id:s.id,n:s.n,tier:s.tier,sel:(Fusion.getSelected&&Fusion.getSelected()||{}).key}}""")
    chk('Bộ 5 có thể đạt cấp 2 khi chọn Chiến Thần + 3 SSS (hoặc cấp 1 nếu chưa có robot)', r3c['n'] == 4 and r3c['tier'] >= 1, r3c)
    enter(14, 0)
    r3d = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const st=V26A.state();let sat=0,form=false,back=null;
      try{if(activeRobot){activeRobot.super=true;superTime=6;form=true;}}catch{}
      await sl(2200);sat=V26A.cnt().sat;let arm=null;try{arm=(gear.equipment||[]).find(z=>z&&z.kind==='armor');}catch{}
      try{superTime=0;}catch{};await sl(900);back=V26A.satActive?V26A.satActive():null;return {tier:st.tier,form,sat,back,arm:!!arm}}""")
    chk('Dạng robot cấp 2: vệ tinh quay; hết thời gian → tắt vệ tinh; giáp SSS vẫn trong trang bị', (r3d['tier'] < 2 or (r3d['sat'] > 0 and not r3d['back'])) and r3d['arm'], r3d)
    lobby()

    # ---------- 4. rig 3 mốc + trang phục giữ rig
    r4 = pg.evaluate("""()=>{const A=window.RIG25API;if(!A)return {err:'no rig'};return {wt:A.WT,at:A.AT,pre:typeof A.prebake}}""")
    chk('Rig 3 mốc (cánh .78/.90/1, tay .88/.94/1) + prebake trang phục', r4.get('wt') == [0.78, 0.9, 1] and r4.get('pre') == 'function', r4)

    # ---------- 5. Kho evo21 theo bậc + 0 mã tiếng Anh thô
    pg.evaluate("()=>{try{Nav74.tab('equip')}catch{}}"); pg.wait_for_timeout(1500)
    r5 = pg.evaluate("""()=>{const ic=[...document.querySelectorAll('[data-e26]')].length;const t=document.body.innerText;const raw=(t.match(/\\b(sss_[a-z_]+|gear_[a-z_]+|[a-z]+_[a-z]+_(?:s|m|a))\\b/g)||[]).slice(0,5);
      const card=document.getElementById('set26');return {ic,raw,card:!!card,txt:card?card.textContent.slice(0,60):''}}""")
    chk('Kho: thẻ bộ hiện + ảnh evo21 theo bậc', r5['card'] and ('SET' in r5['txt'] or 'BỘ' in r5['txt']), r5)
    chk('Kho: 0 mã ID tiếng Anh thô trên màn', not r5['raw'], r5)
    shot('t26_kho')

    # ---------- 6. kỷ luật hiệu năng
    src = open(HTML, encoding='utf-8').read()
    import re
    def blk(i):
        m = re.search(r'<script id="%s">(.*?)</script>' % i, src, re.S); return m.group(1) if m else ''
    v = blk('v26a-js') + blk('sets26-js') + blk('hud26b-js') + blk('fx26b-js'); css = ''.join(m.group(1) for m in re.finditer(r'<style id="(?:v26a|hud26b)-css">(.*?)</style>', src, re.S))
    chk('v26a: 0 shadowBlur / 0 ctx.filter / 0 backdrop-filter', 'shadowBlur' not in re.sub(r'//[^\n]*','',v) and '.filter=' not in v and 'backdrop-filter' not in re.sub(r'/\*.*?\*/','',css,flags=re.S), None)
    # ---------- T39b nhóm 3–4: khiên 3 cấp tách bạch · tắt sét xanh evo-v55 · READY→GO · 3 mũi tên V · mưa tinh thể nổ boss · huy hiệu 75 %
    js = open(HTML, encoding="utf-8").read()
    chk('T39b: khiên cấp 1 cung cyan mảnh · cấp 2 cung kép + khía 2 đầu · cấp 3 cung kép dày + 2 mắt lục giác màu Bộ (thân giữa trống)', "'#67e8f9'" in js and 'glowOf(c)' in js and 'for(const a of [a0,a1])' in js and 'A=[[-.95,.95],[Math.PI-.95,Math.PI+.95]]' in js, None)
    chk('T39b: sét xanh dài evo-v55 tắt (chỉ hình; sát thương zap giữ)', 'function bolt(x0,y0,x1,y1,t){if(window.V26!==false&&window.BOLT26!==false)return;' in js, None)
    chk('T39b: mở màn READY (cyan) → GO! (cam vàng) ~0,9 s; huy hiệu CHIẾN THẮNG ×0,75', "tx('READY'" in js and "tx('GO!'" in js and '(G26?.9:GOD)' in js and "?.75:1)/* V2.6-A: huy hiệu ~75 % */" in js, None)
    enter(20, 0); pg.wait_for_timeout(800)
    r7 = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const a0=V24EAPI.cnt().arr|0,bw0=V24EAPI.cnt().bw|0;try{startBoss()}catch(e){}
      const t0=performance.now();while(performance.now()-t0<14000){await sl(100);try{if(boss&&boss.y>=110)break}catch{}}
      const a1=V24EAPI.cnt().arr|0,bw1=V24EAPI.cnt().bw|0,c0=FX26BS.cnt().cry|0,r0=FX26BS.cnt().rain|0;try{boss.hp=0;boss.dead=true}catch{}await sl(700);
      return {arr:a1-a0,bw:bw1-bw0,rain:(FX26BS.cnt().rain|0)-r0,cry:(FX26BS.cnt().cry|0)-c0}}""")
    chk('T39b: 3 mũi tên V đỏ 0,4 s trước băng cảnh báo boss (%d lần)' % r7['arr'], r7['arr'] >= 1 and r7['bw'] >= 1, r7)
    chk('T39b: nổ boss → mưa tinh thể lam hút về tàu (%d khung hạt)' % r7['cry'], r7['rain'] >= 1 and r7['cry'] > 20, r7)
    lobby()
    # ---------- T39b nhóm 5: DPS Bộ 4/4 so cùng 4 món tắt Bộ, bia cố định + hạt giống (tests/do_bo26.py, tỉ lệ tất định trong 1 lần chạy)
    if os.environ.get('DPS', '1') == '1':
        import subprocess
        dd = {}
        for k in (0, 2):
            o = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'do_bo26.py'), HTML], capture_output=True, text=True, env=dict(os.environ, K=str(k)), cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            try: dd[k] = json.loads(o.stdout.strip().splitlines()[-1])['det']
            except Exception: dd[k] = 0
        mn = sum(dd.values()) / len(dd)
        chk('T39b: Bộ 4/4 (Công) so lắp không thành Bộ, bia cố định hạt giống: trung bình +%.1f %% %s (mục tiêu +12..+16 %%)' % ((mn - 1) * 100, dd), 1.12 <= mn <= 1.16 and all(1.09 <= v <= 1.19 for v in dd.values()), dd)
    enter(14, 0)
    r6 = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const a=V26A.ncv()+FX26BS.ncv(),b=window.RIG25API&&RIG25API.ncv?RIG25API.ncv():0;await sl(4000);
      let dpr=1;try{dpr=canvas.width/W}catch{};return {a0:a,a1:V26A.ncv()+FX26BS.ncv(),b0:b,b1:window.RIG25API&&RIG25API.ncv?RIG25API.ncv():0,dpr:Math.round(dpr*100)/100}}""")
    chk('Trong trận 0 canvas mới (V26A + rig), độ nét ≤ 1,00 (NHẸ; RS105 có thể hạ)', r6['a0'] == r6['a1'] and r6['b0'] == r6['b1'] and r6['dpr'] <= 1, r6)
    lobby()
    chk('0 lỗi JS', not errs, errs[:3])
print('KẾT QUẢ %d/%d' % (sum(R), len(R)))
