# V2.4-D · Gói P0 kiểm toán V25: tên boss khớp tranh · 10 boss boss82 xoay vòng ở Vô tận / ải lẻ · cỡ boss 330–380 px (hitbox giữ nguyên)
#  · lõi trắng đạn địch đợt quái thường · cột Bạo Tẩu tàu 1 dịu · ẩn Bảng xếp hạng offline · màn THẤT BẠI có 3 ô nâng lực · 0 % đổi điểm Vô tận
#  Dùng: python3 tests/t_p25.py <html tuyệt đối> [CHUP=thư mục]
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
MEAS = """async()=>{const g=ctx;let x0=1e9,x1=-1e9,n=0;const od=Bosses28.drawBoss;let inB=0;Bosses28.drawBoss=function(){inB=1;const r=od.apply(this,arguments);inB=0;return r};const di=g.drawImage;
  g.drawImage=function(im){if(inB&&im&&(im.width||0)>40){const a=arguments,k=a.length,dx=k>=9?a[5]:a[1],dw=k>=9?a[7]:k>=5?a[3]:(im.width||0);const tr=g.getTransform();for(const xx of [dx,dx+dw]){const X=tr.a*xx+tr.e;x0=Math.min(x0,X);x1=Math.max(x1,X);}n++}return di.apply(this,arguments)};
  const f=()=>new Promise(r=>requestAnimationFrame(r));for(let i=0;i<6;i++)await f();g.drawImage=di;Bosses28.drawBoss=od;let dpr=1;try{dpr=canvas.width/W}catch{};
  let m=null;try{m=Boss82.artFor(boss)}catch{};
  let fr=null,gpt=false;try{if(window.RIG25API&&m){fr=RIG25API.lastS(m.id);gpt=(RIG25API.J.boss[m.id]||{}).kind==='gpt'&&window.RIG25!==false&&window.RIG25BOSS!==false;}}catch{};
  return {fr:fr&&Math.round(fr),gpt,name:(document.getElementById('bossname')||{}).textContent,w:Math.round((x1-x0)/dpr),n,id:m&&m.id,rot:!!(m&&m.rot),hitH:boss&&boss.hitH,pw:boss&&(boss.parts||[]).map(p=>Math.round(p.hitW||0)).join(','),gm:gameMode,lv:level}}"""
WAITB = "()=>new Promise(r=>{const t0=performance.now();const iv=setInterval(()=>{if((boss&&boss.y>=110)||performance.now()-t0>14000){clearInterval(iv);setTimeout(r,900)}},100)})"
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
        pg.evaluate("()=>{clearInterval(window.__iv25);window.__iv25=setInterval(()=>{try{invuln=999;hp=maxHp;const d=document.getElementById('st80');if(d)d.hidden=true;window.__st80=0;}catch{}},150)}")
    def lobby(): pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(900)
    BN = pg.evaluate("()=>{const o={};for(const k in Boss82.META)o[Boss82.META[k].id]=String(BOSSNAME80[k]).split(' · ')[0];return o}")
    # ---------- P0-1 + P0-3: chiến dịch ải 20·40·…·200 ----------
    res = {}
    for st in (20, 40, 80, 120, 160, 200):
        enter(st); pg.wait_for_timeout(400); pg.evaluate("()=>{try{startBoss()}catch{}}"); pg.evaluate(WAITB)
        m = pg.evaluate(MEAS); res[st] = m
        if CHUP and st in (40, 120): shot('p25_boss_ai_%d' % st)
        lobby()
    nm_ok = all(r['id'] and BN.get(r['id']) and BN[r['id']] in (r['name'] or '') for r in res.values())
    chk('P0-1: tên thanh máu khớp tranh boss82 ở mọi ải boss lớn (%s)' % {k: (v['id'], v['name']) for k, v in res.items()}, nm_ok, res)
    sz = {k: v['w'] for k, v in res.items()}
    SZ = lambda r: (r['fr'] if r.get('gpt') and r.get('fr') else r['w'])   # V2.5-Rig: boss tấm GPT vẽ đúng thân phase1 → đo khung S của boss82
    chk('P0-3: cỡ vẽ / khung boss chiến dịch trong 330–380 px (%s)' % {k: SZ(v) for k, v in res.items()}, all(328 <= SZ(v) <= 382 for v in res.values()), res)
    # ---------- P0-2: Vô tận + ải lẻ dùng boss82 xoay vòng, tên khớp ----------
    rot = {}
    for tag, js in (('ai_30', None), ('ai_10', None), ('vo_tan_lv10', "()=>{gameMode='endless';level=10}"), ('vo_tan_lv20', "()=>{gameMode='endless';level=20}")):
        st = 30 if tag == 'ai_30' else 10 if tag == 'ai_10' else 12
        enter(st); pg.wait_for_timeout(400)
        if js: pg.evaluate(js)
        pg.evaluate("()=>{try{startBoss()}catch{}}"); pg.evaluate(WAITB)
        m = pg.evaluate(MEAS); rot[tag] = m
        if CHUP and tag in ('vo_tan_lv10', 'ai_30'): shot('p25_boss_' + tag)
        lobby()
    rok = all(r['rot'] and r['id'] and BN.get(r['id']) in (r['name'] or '') and 328 <= SZ(r) <= 382 for r in rot.values())
    chk('P0-2: Vô tận + ải lẻ dùng tranh boss82 xoay vòng, tên khớp, cỡ / khung 330–380 (%s)' % {k: (v['id'], SZ(v)) for k, v in rot.items()}, rok, rot)
    chk('P0-2: Vô tận 2 boss liên tiếp khác tranh (%s → %s)' % (rot['vo_tan_lv10']['id'], rot['vo_tan_lv20']['id']), rot['vo_tan_lv10']['id'] != rot['vo_tan_lv20']['id'], rot)
    # hitbox giữ nguyên: cùng ải 30, bật / tắt BOSS25ALL + BOSS25SZ
    hb = []
    for flag in (False, True):
        enter(30); pg.wait_for_timeout(400)
        if flag: pg.evaluate("()=>{window.BOSS25ALL=false;window.BOSS25SZ=false;window.BOSS25NM=false}")
        pg.evaluate("()=>{try{startBoss()}catch{}}"); pg.evaluate(WAITB); m = pg.evaluate(MEAS); hb.append([m['hitH'], m['pw'], m['w'], m['id']])
        pg.evaluate("()=>{delete window.BOSS25ALL;delete window.BOSS25SZ;delete window.BOSS25NM}"); lobby()
    chk('Hitbox boss giữ nguyên khi bật / tắt gói P0 (hitH, bề ngang cánh: %s vs %s)' % (hb[0][:2], hb[1][:2]), hb[0][0] == hb[1][0] and hb[0][1] == hb[1][1] and hb[1][3] is None, hb)
    # ---------- P0-5: lõi trắng đạn địch đợt quái thường + cột Bạo Tẩu tàu 1 ----------
    enter(12, 0); pg.wait_for_timeout(1500)
    c = pg.evaluate("""async()=>{boss=null;for(let i=0;i<14;i++)bullets.push({x:60+i*26,y:260+(i%4)*40,vx:0,vy:12,r:6,age:0,color:'#ff4466'});const g=ctx;let d=0;const di=g.drawImage;
      g.drawImage=function(im){if(im&&im.width===24&&im.height===24)d++;return di.apply(this,arguments)};const f=()=>new Promise(r=>requestAnimationFrame(r));for(let i=0;i<6;i++){if(bullets.length<10)for(let k=0;k<14;k++)bullets.push({x:60+k*26,y:260,vx:0,vy:12,r:6,age:0});await f();}g.drawImage=di;
      window.CORE25=false;let d2=0;g.drawImage=function(im){if(im&&im.width===24&&im.height===24)d2++;return di.apply(this,arguments)};for(let i=0;i<4;i++)await f();g.drawImage=di;delete window.CORE25;return {d,d2}}""")
    if CHUP: shot('p25_dan_thuong_loi_trang')
    chk('P0-5: đạn địch đợt quái thường có lõi trắng (%d chấm / 6 khung; tắt CORE25 → %d)' % (c['d'], c['d2']), c['d'] >= 30 and c['d2'] == 0, c)
    bt = pg.evaluate("""async()=>{try{activateSuper()}catch{superTime=6};await new Promise(r=>setTimeout(r,500));const g=ctx;const di=g.drawImage;const f=()=>new Promise(r=>requestAnimationFrame(r));
      const run=async()=>{let mx=0,al=0;g.drawImage=function(im){const a=arguments;if(a.length===5&&a[4]>200&&a[3]<200&&g.globalCompositeOperation==='lighter'){mx=Math.max(mx,a[3]);al=Math.max(al,g.globalAlpha)}return di.apply(this,a)};for(let i=0;i<12;i++)await f();g.drawImage=di;return [Math.round(mx),+al.toFixed(2)]};
      const on=await run();window.BT25=false;const off=await run();delete window.BT25;return {on,off}}""")
    if CHUP: pg.wait_for_timeout(100); shot('p25_bao_tau_tau1')
    chk('P0-5: cột sáng Bạo Tẩu tàu 1 hẹp ≥ 35 %% và dịu hơn (rộng/độ đục %s → %s)' % (bt['off'], bt['on']), bt['off'][0] > 0 and bt['on'][0] <= bt['off'][0] * .65 and bt['on'][1] < bt['off'][1], bt)
    pg.evaluate("()=>{superTime=0}")
    # 0 % đổi điểm Vô tận: hạ quái + nhặt ★ bật / tắt gói P0
    z = pg.evaluate("""()=>{gameMode='endless';const mk=()=>({x:player.x,y:player.y-40,hp:1,maxHp:1,r:14,size:28,type:'scout',vy:0,dead:false});const go=on=>{window.P25=on?undefined:false;window.BOSS25ALL=on?undefined:false;window.CORE25=on?undefined:false;window.BT25=on?undefined:false;
      combo=0;comboTime=0;const s0=score;const e=mk();enemies.push(e);kill(e);collect({x:player.x,y:player.y,type:'star',t:0});return score-s0};const a=go(true),b=go(false);for(const k of ['P25','BOSS25ALL','CORE25','BT25'])delete window[k];return {on:a,off:b}}""")
    chk('0 %% đổi điểm Vô tận: hạ quái + nhặt ★ bật / tắt gói P0 %s / %s' % (z['on'], z['off']), z['on'] == z['off'] and z['on'] > 0, z)
    # ---------- P0-4b: màn THẤT BẠI ----------
    pg.evaluate("()=>{gameMode='campaign';try{end(false)}catch(e){window.__ee=String(e)}}"); pg.wait_for_timeout(2800)
    fl = pg.evaluate("()=>{const rs=document.querySelector('#overlay.rs-on #rs');if(!rs)return null;const f=rs.querySelector('.p25f');const b=f?[...f.querySelectorAll('button')].map(x=>x.querySelector('b').textContent):[];const r=rs.getBoundingClientRect(),fr=f&&f.getBoundingClientRect();return {b,inView:!!(fr&&fr.bottom<=innerHeight+1&&fr.top>=0),lose:rs.classList.contains('lose')}}")
    if CHUP: shot('p25_that_bai')
    chk('P0-4b: THẤT BẠI có dải NÂNG LỰC NHANH 3 ô Cường hóa · Phi công · VKTT, nằm trong màn (%s)' % fl, fl and fl['b'] == ['CƯỜNG HÓA', 'PHI CÔNG', 'VKTT'] and fl['inView'], fl)
    gv = pg.evaluate("()=>new Promise(res=>{const b=document.querySelector('#overlay #rs .p25f [data-p25=vktt]');if(!b)return res(null);b.click();setTimeout(()=>{const u=document.querySelector('.u72');res({vk:!!(u&&!u.hidden),mode})},1600)})")
    chk('Ô VKTT ở màn thua đưa về Sảnh và mở màn VKTT (%s)' % gv, gv and gv['vk'], gv)
    pg.evaluate("()=>{document.querySelectorAll('.u72').forEach(e=>e.hidden=true)}")
    # ---------- P0-4a: Bảng xếp hạng ẩn ở bản offline ----------
    lbr = pg.evaluate("()=>new Promise(res=>{try{Nav74.tab('home');Gfx66.open()}catch(e){}setTimeout(()=>{const el=document.getElementById('cl78');let on=null;try{on=!!Cloud78.state().uid}catch{}res({has:!!el,hidden:el?el.hidden:null,vis:el?!!el.offsetParent:null,online:on})},1200)})")
    if CHUP: shot('p25_cai_dat')
    chk('P0-4a: bản offline ẩn khối TÀI KHOẢN & XẾP HẠNG (%s)' % lbr, lbr and lbr['online'] is False and (not lbr['has'] or not lbr['vis']), lbr)
    chk('0 lỗi trang', not errs, errs[:5])
    br.close()
print('KẾT QUẢ %d/%d' % (sum(R), len(R)))
sys.exit(0 if all(R) else 1)
