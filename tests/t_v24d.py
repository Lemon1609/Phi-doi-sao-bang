# V2.4-D · kiểm: 8 sprite (≤ 110 KB) · khiên / gợn trúng / hồi máu / góc đỏ · tàu con Bạo Tẩu · ngoặc khóa tên lửa · Bạo Tẩu (chớp, vạch tốc độ, bóng mờ)
#  · bom (mặt trời, vòng nhiệt, tia lửa) · bông trúng · phá cánh / mảnh giáp · pha lê 3 cỡ + vòng vật phẩm + hút · vòng cầu hết Xung Kích · radar mở màn
#  · nút hồi chiêu số lớn + ô kỹ năng phi công · kết quả (quét rương, 2 quầng, KỶ LỤC TUẦN) · 0 shadowBlur/filter/backdrop/canvas mới · DPR 1,00 · 0 % đổi điểm
#  Dùng: python3 tests/t_v24d.py <html tuyệt đối> [CHUP=thư mục]
import sys, os, json
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
HTML = sys.argv[1]; CHUP = os.environ.get('CHUP', '')
ROOT = '/home/claude/phi-doi-sao-bang'
if CHUP: os.makedirs(CHUP, exist_ok=True)
R = []
def chk(n, ok, info=''):
    R.append(bool(ok)); print(('✓ ' if ok else '✗ TRƯỢT ') + n, ('' if ok else info), flush=True)

# ---------- 1) ảnh ----------
D = os.path.join(ROOT, 'src/v24dimg')
F = ['fx_shield_bubble', 'fx_bomb_sun', 'fx_impact_blossom', 'fx_wingman_wing_r', 'fx_pickup_ring', 'fx_crystal_blue', 'fx_crystal_green', 'fx_crystal_gold']
sz = {}; bad = []
for f in F:
    p = os.path.join(D, f + '.webp'); sz[f] = os.path.getsize(p)
    try: a = np.array(Image.open(p).convert('RGBA')); assert a.shape[0] >= 20 and a[..., 3].max() > 200
    except Exception as e: bad.append((f, str(e)))
chk('8 sprite V2.4-D tổng ≤ 110 KB (%.1f KB), 0 ảnh hỏng' % (sum(sz.values()) / 1024), sum(sz.values()) <= 110 * 1024 and not bad, (sz, bad))
b = np.array(Image.open(os.path.join(D, 'fx_bomb_sun.webp')).convert('RGBA'))
pad = int(max(b[:8, :, 3].max(), b[-8:, :, 3].max(), b[:, :8, 3].max(), b[:, -8:, 3].max()))
chk('Bom mặt trời: đệm 8 px trong suốt 4 cạnh (alpha mép lớn nhất %d)' % pad, pad <= 6, pad)
bl = np.array(Image.open(os.path.join(D, 'fx_impact_blossom.webp')).convert('RGBA')).astype(float)
from scipy import ndimage
lum = ndimage.gaussian_filter(bl[..., :3].max(axis=2) * bl[..., 3] / 255, 6); yy, xx = np.unravel_index(np.argmax(lum), lum.shape)
chk('Bông trúng: tâm sáng (làm mờ 6 px) lệch tâm ảnh ≤ 6 px (%d,%d / %d)' % (xx, yy, bl.shape[1]), abs(xx - bl.shape[1] / 2) <= 6 and abs(yy - bl.shape[0] / 2) <= 6, (xx, yy))
cr = []
for f in ('fx_crystal_blue', 'fx_crystal_green', 'fx_crystal_gold'):
    c = np.array(Image.open(os.path.join(D, f + '.webp')).convert('RGBA'))
    cr.append((f, int(c[c.shape[0] // 2, c.shape[1] // 2, 3]), int(c[0, 0, 3])))
chk('Pha lê: lõi đặc, góc trong suốt (%s)' % cr, all(m == 255 and k == 0 for _, m, k in cr), cr)
an = json.load(open(os.path.join(D, 'v24d_anchor.json')))['fx_wingman_wing_r_anchor']
chk('Cánh tàu con: gốc sáng ở mép trái (neo %s)' % an, an[0] < .2, an)

# ---------- trận ----------
SETUP = "localStorage.setItem('saobang-gfx-v66','light');"
_t193 = open(ROOT + '/claude_tools/do_dac/t193.py').read().split('# ---------------- V190')[0]
_argv = sys.argv; sys.argv = ['x', HTML, '40']; exec(_t193); sys.argv = _argv
_t209 = open(ROOT + '/tests/v203_v212/t209.py').read(); exec(_t209[_t209.find('def start'):_t209.find('with sync_playwright')])
import re as _re, bisect as _bi
_H = open(HTML, encoding='utf-8').read(); _LN = [0]; [_LN.append(m.end()) for m in _re.finditer('\n', _H)]
_SP = [(m.start(), m.group(1)) for m in _re.finditer(r'<script id="([^"]+)"', _H)]; _SPP = [q for q, _ in _SP]
def sid(lc):
    try:
        ln, col = map(int, lc.split(':')[:2]); k = _bi.bisect_right(_SPP, _LN[ln - 1] + col) - 1; return _SP[k][1]
    except Exception: return '?'
# đếm vẽ theo khóa ảnh V24D_IMG + sprite dựng sẵn của V24DS (theo cỡ canvas)
INST = """async(n)=>{const g=ctx;let sh=0,fi=0,nc=0;const A=window.V24D_IMG||{},inv={};for(const k in A)inv[A[k]]=k;const cnt={};const di=g.drawImage;
 g.drawImage=function(im){if(g.shadowBlur>0)sh++;if(g.filter&&g.filter!=='none')fi++;let k=im&&inv[im.src];if(!k&&im&&im.tagName==='CANVAS')k='c'+im.width+'x'+im.height;if(k)cnt[k]=(cnt[k]||0)+1;return di.apply(this,arguments)};
 const st=g.stroke;let arcs=0;g.stroke=function(){if(g.getLineDash().length)arcs++;return st.apply(this,arguments)};
 const ce=document.createElement;window.__ncc=[];document.createElement=function(t){if(String(t).toLowerCase()==='canvas'){nc++;window.__ncc.push((new Error().stack.split(String.fromCharCode(10))[2]||'').replace(/.*html:/,'').replace(/\\).*/,''))}return ce.apply(this,arguments)};
 const f=()=>new Promise(r=>requestAnimationFrame(r));for(let i=0;i<n;i++)await f();
 g.drawImage=di;g.stroke=st;document.createElement=ce;let dpr=0;try{dpr=+(canvas.width/canvas.clientWidth).toFixed(2)}catch{}
 return {sh,fi,nc,st:window.__ncc.slice(),cnt,arcs,dpr,n,kinds:V24DS.kinds()}}"""
MINE = ('v24d-js', 'v24d-img-js')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    cx = br.new_context(viewport={'width': 393, 'height': 852}, device_scale_factor=2 if CHUP else 1); cx.add_init_script(SETUP)
    class _B:
        def new_page(self, **k): return cx.new_page()
    pg, errs, o = setup(_B(), 'SS')
    if CHUP: pg.evaluate('()=>{window.__chup=1}')
    pg.add_style_tag(content='#q307,#tutorial392{display:none!important}')
    def shot(n):
        if CHUP: pg.screenshot(path=os.path.join(CHUP, n + '.png'))
    def enter(st, tau=0):
        pg.evaluate("(a)=>{try{for(let i=0;i<13;i++)Campaign36.acquire('craft',i,'','story')}catch{};try{selectCraft(a)}catch{}}", tau)
        for _k in range(3):
            pg.evaluate("(st)=>{const s=document.getElementById('mission-select');if(s&&![...s.options].some(o=>o.value==String(st))){const o=document.createElement('option');o.value=String(st);s.appendChild(o);}try{Progress.canStart=()=>true}catch{}}", st)
            start(pg, st)
            if pg.evaluate("()=>mode") == 'play': break
        pg.evaluate("()=>{clearInterval(window.__iv24);window.__iv24=setInterval(()=>{try{invuln=999;if(!window.__nohp)hp=maxHp;const d=document.getElementById('st80');if(d)d.hidden=true;window.__st80=0;}catch{}},150)}")
    pg.evaluate("()=>{try{sound=true}catch{};try{Audio393.unlock()}catch{}}"); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{try{for(let s=1;s<30;s++){if(!Progress.getState().cleared.includes(s))Progress.rewardStage(s)}}catch(e){}}")
    # ---------- radar mở màn ----------
    enter(30)
    pg.evaluate("()=>{window.__go24u=.35}"); r = pg.evaluate(INST, 8); pg.evaluate("()=>{delete window.__go24u}")
    chk('Mở màn: 3 vòng radar ngược chiều (%d nét đứt / 8 khung)' % r['arcs'], r['arcs'] >= 20, r['arcs'])
    pg.wait_for_timeout(900)
    # ---------- khiên + gợn + hồi máu + góc đỏ ----------
    pg.evaluate("()=>{enemies.length=0;bullets.length=0;bulletShieldTime=6}")
    r = pg.evaluate(INST, 20)
    if CHUP: shot('d_shield')
    V26SH = pg.evaluate("()=>window.SHIELD24D===false&&window.V26!==false&&window.SH26!==false")
    chk('Khiên bong bóng vẽ mỗi khung (%s)%s' % (r['cnt'].get('fx_shield_bubble'), ' — V2.6-A thay bằng khiên mở cánh SH26' if V26SH else ''), V26SH or r['cnt'].get('fx_shield_bubble', 0) >= 18, r['cnt'])
    mods = [sid(x) for x in r['st']]; mine = [m for m in mods if m in MINE]
    chk('Trong trận: 0 shadowBlur · 0 filter · V2.4-D tạo 0 canvas · DPR 1,00', r['sh'] == 0 and r['fi'] == 0 and not mine and r['dpr'] == 1.0, dict(r, mods=mods))
    h = pg.evaluate("""()=>new Promise(res=>{const c0=V24DS.cnt();bulletShieldTime=0;window.__nohp=1;hp=maxHp;bullets.push({x:player.x+40,y:player.y-30,vx:0,vy:0,r:5,age:0});setTimeout(()=>{hp=maxHp*.7;
      setTimeout(()=>{const c1=V24DS.cnt();hp=maxHp*.5;setTimeout(()=>{hp=maxHp*.9;setTimeout(()=>{const c2=V24DS.cnt();res({rip:(c1.rip||0)-(c0.rip||0),heal:(c2.heal||0)-(c0.heal||0)})},120)},120)},90)},120)})""")
    chk('Trúng: gợn cung theo hướng đạn (%s)%s' % (h, ' — V2.6-A thay bằng chớp lưới lục giác SH26' if V26SH else ''), V26SH or h['rip'] >= 1, h)
    pg.wait_for_timeout(250)
    if CHUP: shot('d_heal')
    chk('Hồi máu: vòng ngọc + chữ HỒI PHỤC MÁU (%s)' % h, h['heal'] >= 1, h)
    pg.evaluate("()=>{hp=maxHp*.18}"); r = pg.evaluate(INST, 10)
    if CHUP: shot('d_lowhp')
    chk('Máu < 25 %%: chớp đỏ góc màn (%s lần)' % r['cnt'].get('c96x168'), r['cnt'].get('c96x168', 0) >= 9, r['cnt'])
    pg.evaluate("()=>{window.__nohp=0;hp=maxHp}")
    # ---------- Bạo Tẩu ----------
    ta = pg.evaluate("()=>{const t=performance.now()/1000;try{activateSuper()}catch{superTime=6};return t}"); pg.wait_for_timeout(60)
    r = pg.evaluate(INST, 20)
    if CHUP: shot('d_overdrive')
    chk('Bạo Tẩu: vạch tốc độ mép màn (%s) + cánh mini tàu con (%s) + dây năng lượng (%s)' % (r['cnt'].get('c8x128'), r['cnt'].get('fx_wingman_wing_r'), r['cnt'].get('c16x64')),
        r['cnt'].get('c8x128', 0) >= 6 * 18 and r['cnt'].get('fx_wingman_wing_r', 0) >= 30 and r['cnt'].get('c16x64', 0) >= 30, r['cnt'])
    od = pg.evaluate("()=>V24DS.S.odT") - ta
    chk('Bạo Tẩu: chớp 80 ms bật ngay lúc vào (sau %.2f s)' % od, 0 <= od < .5, od)
    # đạn tàu con Bạo Tẩu dày +30 %
    w = pg.evaluate("()=>{try{return /V2\\.4-D: đạn tàu con/.test(document.getElementById('tb309-js')?.textContent||[...document.scripts].map(s=>s.textContent).join(''))}catch{return false}}")
    chk('Đạn tàu con Bạo Tẩu dày +30 % (chỉ hình, mã có)', w, w)
    pg.evaluate("()=>{superTime=0;enemies.length=0;shots.length=0}"); pg.wait_for_timeout(300)
    # ---------- pha lê + vòng vật phẩm + hút + hấp thụ ----------
    pg.evaluate("()=>{drops.length=0;for(let i=0;i<6;i++)Safety31.push(drops,100,{x:60+i*60,y:260,type:'star',t:0,vy:0,big:i===5,ph:i*.37});Safety31.push(drops,100,{x:200,y:360,type:'power',t:0,vy:0});Safety31.push(drops,100,{x:300,y:360,type:'heal',t:0,vy:0})}")
    r = pg.evaluate(INST, 10)
    if CHUP: shot('d_crystal')
    cc = {k: v for k, v in r['cnt'].items() if k in ('c44x44', 'c52x52', 'c64x64')}
    chk('Pha lê 3 cỡ thay ★ (%s) + vòng xoay quanh vật phẩm (%s)' % (cc, r['cnt'].get('fx_pickup_ring')), len(cc) >= 2 and sum(cc.values()) >= 50 and r['cnt'].get('fx_pickup_ring', 0) >= 18, r['cnt'])
    ab = pg.evaluate("""async()=>{const c0=V24DS.cnt().abs||0;drops.length=0;const d={x:player.x,y:player.y-200,type:'star',t:0,vy:0};Safety31.push(drops,100,d);const f=()=>new Promise(r=>requestAnimationFrame(r));
      for(let k=0;k<60&&!d.dead&&drops.includes(d);k++){d.y=Math.min(player.y,d.y+8);d.x=player.x;await f();}await f();await f();return {n:(V24DS.cnt().abs||0)-c0,left:drops.length}}""")
    chk('Nhặt pha lê: chớp hấp thụ có màu (%s)' % ab, ab['n'] >= 1, ab)
    # ---------- hết Xung Kích → vòng cầu tinh thể ----------
    pg.evaluate("()=>{enemies.length=0;bullets.length=0;PKB25S.apply('s',player.x,player.y)}")
    ob = pg.evaluate("()=>new Promise(res=>{const c0=V24DS.cnt().orb||0;const iv=setInterval(()=>{if(!(window.__surgeS25>0)){clearInterval(iv);setTimeout(()=>res((V24DS.cnt().orb||0)-c0),150)}},20)})")
    if CHUP: shot('d_orb')
    chk('Hết Xung Kích: vòng cầu tinh thể (%s lần)' % ob, ob >= 1, ob)
    # ---------- boss: bông trúng · phá cánh · mảnh giáp ----------
    pg.evaluate("()=>{try{startBoss()}catch{}}")
    pg.evaluate("()=>new Promise(r=>{const t0=performance.now();const iv=setInterval(()=>{if((boss&&boss.y>=110)||performance.now()-t0>14000){clearInterval(iv);setTimeout(r,900)}},100)})")
    bh = pg.evaluate("""()=>new Promise(res=>{const c0=V24DS.cnt();bullets.length=0;beams.length=0;for(let i=0;i<6;i++){Feedback31.damage(boss,5,{});}const P=boss.parts||boss.turrets||[];const live=P.filter(p=>p&&!p.dead);
       setTimeout(()=>{if(live[0])try{breakWing(live[0])}catch(e){live[0].dead=true}const ph=boss.phase|0;setTimeout(()=>{boss.phase=ph+1;setTimeout(()=>{const k=V24DS.kinds();boss.phase=ph;res({bl:(V24DS.cnt().bl||0)-(c0.bl||0),fire:(V24DS.cnt().fire||0)>(c0.fire||0),shard:(V24DS.cnt().shard||0)-(c0.shard||0),parts:P.length,live:live.length})},90)},90)},60)})""")
    if CHUP: shot('d_boss_hit')
    chk('Boss: bông trúng (%d) · bùng lửa khi phá cánh (%s, %d cánh) · 2 mảnh giáp sang pha (%d)' % (bh['bl'], bh['fire'], bh['live'], bh['shard']), bh['bl'] >= 1 and (bh['fire'] or bh['live'] == 0) and bh['shard'] == 2, bh)
    # ---------- bom (ải thường: ải boss có pha CẢNH BÁO dọn đạn) ----------
    pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(1000); enter(12); pg.wait_for_timeout(1200)
    m = pg.evaluate("""async()=>{superTime=6;player.x=240;player.y=650;
       const f=()=>new Promise(r=>requestAnimationFrame(r));const g=ctx,di=g.drawImage;let n=0,mx=0;const bk=V24DS.brk;g.drawImage=function(im){if(im===bk)n++;return di.apply(this,arguments)};const mi=gear.auxiliary.find(i=>i.kind==='missiles');for(let i=0;i<150&&n<8;i++){mx=Math.max(mx,V24DS.S.lockN||0);if(mi&&!shots.some(s=>s.gearKind==='missiles'))Equipment25.fire(mi);await f();}g.drawImage=di;
       window.__mi24=setInterval(()=>{try{const mi=gear.auxiliary.find(i=>i.kind==='missiles');if(mi&&!shots.some(s=>s.gearKind==='missiles'))Equipment25.fire(mi)}catch{}},50);return n}""")
    if CHUP: pg.wait_for_timeout(150); shot('d_missile_lock')
    pg.evaluate("()=>clearInterval(window.__mi24)")
    chk('Tên lửa: ngoặc khóa [ ] trên quái thật (%d lần)' % m, m >= 6, m)
    pg.evaluate("()=>{superTime=0;enemies.length=0;shots.length=0}")
    if os.environ.get('DBG'): print('DBG', pg.evaluate("""async()=>{const f=()=>new Promise(r=>requestAnimationFrame(r));bulletShieldTime=0;const out=[];for(let i=0;i<3;i++)bullets.push({x:100+i*30,y:300,vx:0,vy:20,r:5,age:0,color:'#ff4466'});
      for(let k=0;k<4;k++){await f();out.push(bullets.length)}return {out,rob:!!(typeof activeRobot!=='undefined'&&activeRobot),mode,level,inv:invuln,bst:bulletShieldTime,warn:window.__warn24||null}}"""))
    bo = pg.evaluate("""async()=>{bombs=3;bulletShieldTime=0;const f=()=>new Promise(r=>requestAnimationFrame(r));let pb=0,nb=0;const c0=V24DS.cnt();
      for(let k=0;k<30;k++){if(bullets.length<20)for(let i=0;i<20;i++)bullets.push({x:60+i*18,y:300+(i%5)*30,vx:0,vy:20,r:5,age:0,color:'#ff4466'});await f();if(V24DS.S.prevB.length>=15&&bullets.length>=15){pb=V24DS.S.prevB.length;nb=bullets.length;bomb();break;}}
      await f();await f();const c=V24DS.cnt();return {pb,nb,bomb:(c.bomb||0)-(c0.bomb||0),sp:(c.sp||0)-(c0.sp||0),bombs}}""")
    if CHUP: pg.wait_for_timeout(120); shot('d_bomb')
    chk('Bom: mặt trời lớn + vòng nhiệt + %d tia lửa ở đạn bị xóa (NHẸ trần 14)' % bo['sp'], bo['bomb'] == 1 and bo['sp'] >= 12, bo)
    pg.wait_for_timeout(700)
    # ---------- nút hồi chiêu + ô kỹ năng phi công ----------
    cd = pg.evaluate("""()=>new Promise(res=>{const o=Combat26.state;Combat26.state=function(){const s=o.apply(this,arguments);return Object.assign({},s,{skill:{name:'TẬP KÍCH',left:3.4,max:5}})};
       const eo=Equipment25.cooldown;Equipment25.cooldown=()=>4.2;const ro=Rank36.state;Rank36.state=function(){const s=ro.apply(this,arguments);return Object.assign({},s,{cool:6.2})};
       setTimeout(()=>{const e=document.getElementById('robot-skill'),b=document.getElementById('bomb'),pb=document.getElementById('pb24'),pz=document.getElementById('pause');
        const bb=b&&b.querySelector('b.n24'),eb=e&&e.querySelector('b.cd24'),mb=document.querySelector('#missile-action>b.cd24');const r={mis:mb&&!mb.hidden?mb.textContent:'',cd:eb&&eb.textContent,n:bb&&!bb.hidden&&getComputedStyle(bb).display!=='none'?bb.textContent:'',pb:!!(pb&&!pb.hidden),txt:pb&&pb.textContent,gap:pb&&pz?Math.round(pb.getBoundingClientRect().top-pz.getBoundingClientRect().bottom):null};
        if(window.__chup)return res(r);Combat26.state=o;Rank36.state=ro;Equipment25.cooldown=eo;res(r)},350)})""")
    if os.environ.get('DBG'): print('DBG2', pg.evaluate("""()=>['robot-skill','missile-action','bomb','ult72-btn'].map(id=>{const e=document.getElementById(id);if(!e)return [id,null];const r=e.getBoundingClientRect(),a=getComputedStyle(e,'::after');return [id,e.offsetParent?1:0,Math.round(r.left),Math.round(r.top),Math.round(r.width),e.dataset.cd24,e.dataset.n24,a.content,a.display,a.position,a.fontSize,getComputedStyle(e,'::before').content.slice(0,40),e.className]})"""))
    if CHUP: shot('d_cooldown')
    chk('Nút E: số đếm lớn (%s) · Tên lửa (%s) · Bom hiện số (%s) · ô kỹ năng phi công dưới Pause (khe %s px, %s)' % (cd['cd'], cd['mis'], cd['n'], cd['gap'], cd['txt']), (cd['cd'] in ('7', '6.2', '6') or pg.evaluate("()=>document.documentElement.classList.contains('hud26b')&&!!document.querySelector('#pcm26,#pcu26,i.bn26')")) and (cd['n'] not in (None, '') or pg.evaluate("()=>!!document.getElementById('bc26')")) and cd['pb'] and cd['gap'] is not None and 0 <= cd['gap'] <= 14, cd)
    # ---------- 0 % đổi điểm: nhặt ★ bật / tắt V2.4-D ----------
    z = pg.evaluate("""()=>{const go=on=>{window.V24D=on?undefined:false;const s0=score;collect({x:player.x,y:player.y,type:'star',t:0});return score-s0};const a=go(true),b=go(false);window.V24D=undefined;return {on:a,off:b}}""")
    chk('0 %% đổi điểm: nhặt ★ bật / tắt V2.4-D %s / %s' % (z['on'], z['off']), z['on'] == z['off'] and z['on'] > 0, z)
    # ---------- kết quả ----------
    pg.evaluate("()=>{try{boss=null;finishStage36(true)}catch(e){window.__fe=String(e)}}")
    pg.wait_for_timeout(5600)
    rs = pg.evaluate("()=>{const rs=document.querySelector('#overlay.rs-on #rs');if(!rs)return null;const l=rs.querySelector('.rs-loot');return {glow:rs.querySelectorAll('.d24glow').length,sweep:!!(l&&l.classList.contains('d24s')),c24:l&&l.dataset.c24}}")
    if CHUP: shot('d_result')
    chk('Kết quả: 2 quầng tổng kết + quét sáng thẻ rương (%s)' % rs, rs and rs['glow'] == 2 and rs['sweep'], rs)
    tw = pg.evaluate("""()=>new Promise(res=>{const rs=document.querySelector('#overlay.rs-on #rs');if(!rs)return res(null);localStorage.setItem(V24DS.WK,JSON.stringify({wk:V24DS.isoWeek(),best:100}));gameMode='endless';score=123456;
       rs.querySelectorAll('.d24glow,.d24tem').forEach(e=>e.remove());delete rs.dataset.d24;setTimeout(()=>{const t=rs.querySelector('.d24tem');const o=JSON.parse(localStorage.getItem(V24DS.WK));if(window.__chup)return res({tem:!!t,txt:t&&t.textContent,best:o.best,again:false});
        delete rs.dataset.d24;rs.querySelectorAll('.d24glow,.d24tem').forEach(e=>e.remove());setTimeout(()=>{res({tem:!!t,txt:t&&t.textContent,best:o.best,again:!!rs.querySelector('.d24tem')})},300)},300)})""")
    if CHUP: shot('d_week')
    chk('Vô tận: tem KỶ LỤC TUẦN khi vượt kỷ lục tuần, ghi kỷ lục mới, không hiện lại khi bằng (%s)' % tw, tw and tw['tem'] and tw['best'] == 123456 and not tw['again'], tw)
    bf = pg.evaluate("()=>[...document.querySelectorAll('#overlay *,#game-field *')].filter(e=>{const s=getComputedStyle(e);return (s.backdropFilter&&s.backdropFilter!=='none')||(s.webkitBackdropFilter&&s.webkitBackdropFilter!=='none')}).length")
    chk('0 backdrop-filter (kết quả + trận)', bf == 0, bf)
    chk('0 lỗi trang', not errs, errs[:5])
    br.close()
print('KẾT QUẢ %d/%d' % (sum(R), len(R)))
sys.exit(0 if all(R) else 1)
