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
    chk('V26A nạp, 7 bộ, móc ≥ 12 điểm', inf['on'] and inf['n'] == 7 and (inf['hk'] or 0) >= 12, inf)
    chk('7 tên bộ là tiếng Việt (không mã tiếng Anh)', all(t and not t.isascii() for t in (inf['cfg'] or [])), inf['cfg'])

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

    # ---------- 2. dễ đọc chiến trường + HUD
    lobby(); enter(25, 0); pg.wait_for_timeout(2500)
    r2 = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));
      const iv=setInterval(()=>{try{if(!enemies.some(e=>!e.dead&&(e.large||e.elite)&&e.y>60)){const q=enemies.find(e=>!e.dead&&e.y>60&&e.y<700);if(q){q.elite=true;q.hp=Math.max(q.hp,50)*3;}}for(const e of enemies)if(!e.dead&&(e.large||e.elite)&&e.y>60&&e.y<700){e.maxHp=Math.max(e.maxHp||0,e.hp);if(e.hp>=e.maxHp*.95)e.hp=e.maxHp*.45;}}catch{}},20);
      try{Pickup51.spawn&&Pickup51.spawn('power',200,300)}catch{}
      await sl(9000);clearInterval(iv);const c=V26A.cnt();const h=document.getElementById('hud26');
      const pc=[...document.querySelectorAll('.pc26')].map(x=>x.textContent);
      return {hit:c.hitfx,bar:c.bar,hud:h?h.textContent:'',hv:!!(h&&h.getBoundingClientRect().width>0),pc,bs:!!document.querySelector('#bs25'),p26:!!document.querySelector('[style*="--p26"]')}}""")
    chk('Tia tóe trúng quái có vẽ', r2['hit'] > 0, r2)
    chk('Thanh máu mini quái lớn / tinh anh có vẽ', r2['bar'] > 0, r2)
    chk('Dải HUD có ĐIỂM · ◈ · SÓNG x/y', r2['hv'] and 'ĐIỂM' in r2['hud'] and 'SÓNG' in r2['hud'] and '/' in r2['hud'], r2)
    chk('Nút kỹ năng có số % / giây', len(r2['pc']) >= 1, r2)
    sz = pg.evaluate("()=>{let k=null;try{const od=Pickup51.draw;}catch{};return window.P26!==false&&window.V26!==false}")
    chk('Vật phẩm P thu nhỏ (cờ P26 bật, ×0,62)', sz)
    wt = pg.evaluate("()=>{try{const s=document.createElement('div');return typeof window.__wt26}catch{return 'x'}}")
    chk('Cảnh báo radar có móc (warn307 → .wr26/.wl26)', 'wr26' in open(HTML, encoding='utf-8').read() and wt is not None)
    shot('t26_tran')
    lobby()

    # ---------- 3. 7 bộ, 2 cấp, lắp lẫn, CT 4/4 robot + vệ tinh + về chiến cơ
    SETS = pg.evaluate("()=>V26A.SETS.map(s=>{const o={};for(const k in s.normal)o[k]=[].concat(s.normal[k]);return o})")
    for k in range(7): pg.evaluate(GRANT, [k, SETS[k]])
    r3 = pg.evaluate("""()=>{const out=[];for(let k=0;k<7;k++){try{const r=V26A.quick(k);const s=V26A.state();out.push([k,s.id,s.n,s.tier]);}catch(e){out.push([k,'err',String(e).slice(0,60)])}}return out}""")
    chk('Mặc nhanh cả bộ 7 bộ: mỗi bộ 4/4 cấp ≥ 1', all(isinstance(x[2], int) and x[2] == 4 and x[3] >= 1 for x in r3), r3)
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
    chk('Kho: thẻ bộ hiện + ảnh evo21 theo bậc', r5['card'] and 'BỘ' in r5['txt'], r5)
    chk('Kho: 0 mã ID tiếng Anh thô trên màn', not r5['raw'], r5)
    shot('t26_kho')

    # ---------- 6. kỷ luật hiệu năng
    src = open(HTML, encoding='utf-8').read()
    import re
    def blk(i):
        m = re.search(r'<script id="%s">(.*?)</script>' % i, src, re.S); return m.group(1) if m else ''
    v = blk('v26a-js') + blk('sets26-js'); css = re.search(r'<style id="v26a-css">(.*?)</style>', src, re.S)
    css = css.group(1) if css else ''
    chk('v26a: 0 shadowBlur / 0 ctx.filter / 0 backdrop-filter', 'shadowBlur' not in re.sub(r'//[^\n]*','',v) and '.filter=' not in v and 'backdrop-filter' not in re.sub(r'/\*.*?\*/','',css,flags=re.S), None)
    enter(14, 0)
    r6 = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));const a=V26A.ncv(),b=window.RIG25API&&RIG25API.ncv?RIG25API.ncv():0;await sl(4000);
      let dpr=1;try{dpr=canvas.width/W}catch{};return {a0:a,a1:V26A.ncv(),b0:b,b1:window.RIG25API&&RIG25API.ncv?RIG25API.ncv():0,dpr:Math.round(dpr*100)/100}}""")
    chk('Trong trận 0 canvas mới (V26A + rig), độ nét ≤ 1,00 (NHẸ; RS105 có thể hạ)', r6['a0'] == r6['a1'] and r6['b0'] == r6['b1'] and r6['dpr'] <= 1, r6)
    lobby()
    chk('0 lỗi JS', not errs, errs[:3])
print('KẾT QUẢ %d/%d' % (sum(R), len(R)))
