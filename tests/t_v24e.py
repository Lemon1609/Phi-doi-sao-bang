# V2.4-E · kiểm: 4 sprite (≤ 100 KB, 0 cắt mép, 0 viền đen, lòng vòng rỗng) · Hợp Thể đồng bộ rig (lắp ráp 1,0 s, khóa 0,72 s, rung, vòm, nhãn)
#  · giải thể · chữ ký 7 Chiến Thần · lõi lò phản ứng 13 chiến cơ + chữ thập mini khi lên cấp vũ khí · nhãn BẠO TẨU / VŨ KHÍ MAX · cut-in · tuyệt kỹ E
#  · băng cảnh báo boss sọc chéo (thay dải cũ) · vòng radar kép ⚠ · nhãn combo · nghi thức tiến hóa (chạm bỏ qua) · lòng hiệu ứng diện rộng α ≤ 0,35
#  · 0 shadowBlur / filter / backdrop-filter / canvas mới trong trận · DPR 1,00 NHẸ · 0 % đổi điểm / sát thương
#  Dùng: python3 tests/t_v24e.py <html tuyệt đối> [CHUP=thư mục]
import sys, os, re
import numpy as np
from PIL import Image
HTML = sys.argv[1]; CHUP = os.environ.get('CHUP', '')
ROOT = '/home/claude/phi-doi-sao-bang'
if CHUP: os.makedirs(CHUP, exist_ok=True)
R = []
def chk(n, ok, info=''):
    R.append(bool(ok)); print(('✓ ' if ok else '✗ TRƯỢT ') + n, ('' if ok else info), flush=True)

# ---------- 1) 4 sprite ----------
D = os.path.join(ROOT, 'src/v24eimg'); F = ['fx_fusion_circle', 'fx_fusion_cross', 'fx_mecha_shockwave', 'fx_reactor_core']
A = {f: np.array(Image.open(os.path.join(D, f + '.webp')).convert('RGBA')).astype(int) for f in F}
tot = sum(os.path.getsize(os.path.join(D, f + '.webp')) for f in F)
chk('4 sprite V2.4-E tổng ≤ 100 KB (%.1f KB)' % (tot / 1024), tot <= 100 * 1024, tot)
edge = {f: int(max(a[:8, :, 3].max(), a[-8:, :, 3].max(), a[:, :8, 3].max(), a[:, -8:, 3].max())) for f, a in A.items()}
chk('Đệm 8–10 px trong suốt 4 cạnh, 0 cắt mép (alpha mép lớn nhất %s)' % edge, all(v <= 4 for v in edge.values()), edge)
fr = {f: round(float(((a[..., 3] > 60) & (a[..., :3].max(axis=2) < 50)).sum() / max(1, (a[..., 3] > 60).sum()) * 100), 3) for f, a in A.items()}
chk('0 viền đen: điểm ảnh hiện rõ mà tối (< 50) ≤ 0,5 %% (%s %%)' % fr, all(v <= .5 for v in fr.values()), fr)
def hollow(a, k):
    h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w]; m = (xx - w / 2) ** 2 + (yy - h / 2) ** 2 < (k * w) ** 2; return int(a[..., 3][m].max())
ho = {'fx_fusion_circle': hollow(A['fx_fusion_circle'], .22), 'fx_mecha_shockwave': hollow(A['fx_mecha_shockwave'], .15)}
chk('Lòng pháp trận / sóng xung kích rỗng (alpha lòng lớn nhất %s ≤ 89 = 0,35)' % ho, all(v <= 89 for v in ho.values()), ho)
def core_c(a):
    from scipy import ndimage
    al = ndimage.gaussian_filter(a[..., 3].astype(float), 5); hot = al >= al.max() - 4; cy, cx = ndimage.center_of_mass(hot); return round(cx - a.shape[1] / 2, 1), round(cy - a.shape[0] / 2, 1)
cc = {f: core_c(A[f]) for f in ('fx_fusion_cross', 'fx_reactor_core')}
chk('Chữ thập / lõi lò phản ứng: tâm lõi trắng lệch tâm ảnh ≤ 3 px (%s)' % cc, all(abs(x) <= 3 and abs(y) <= 3 for x, y in cc.values()), cc)

# ---------- 2) trình duyệt ----------
from playwright.sync_api import sync_playwright
CAP = ROOT + '/claude_tools/ui_audit/cap_ui.py'; __file__ = CAP; _a = sys.argv; sys.argv = ['x', HTML, '/tmp/t24e']
os.makedirs('/tmp/t24e', exist_ok=True)
exec(open(CAP).read().split("with sync_playwright() as p:")[0]); sys.argv = _a
ROB = """(()=>{const i=%d;const PP=[[5,8],[10,11],[7,9],[12,12],[2,6],[0,0],[1,4]];/* V3.0: CT6 hợp thể đơn ô 0 (tàu 4 nghỉ hưu) */localStorage.setItem('saobang-robots-v1',JSON.stringify({unlocked:[],selected:'sss:'+i,supers:[0,1,2,3,4,5,6].map(k=>({key:'sss:'+k,model:k,a:PP[k][0],b:PP[k][1],form:0})),fusionVersion:2}));localStorage.setItem('saobang-hop4309-v1','1');localStorage.setItem('saobang-gfx-v66','light');})()"""
INST = """async(n)=>{const g=ctx;let sh=0,fi=0;const di=g.drawImage;g.drawImage=function(){if(g.shadowBlur>0)sh++;if(g.filter&&g.filter!=='none')fi++;return di.apply(this,arguments)};
 const f=()=>new Promise(r=>requestAnimationFrame(r));const n0=V24EAPI.ncv();for(let i=0;i<n;i++)await f();g.drawImage=di;let dpr=0;try{dpr=+(canvas.width/canvas.clientWidth).toFixed(2)}catch{}return {sh,fi,nc:V24EAPI.ncv()-n0,dpr,q:VisualFX.counts().quality}}"""
C = "()=>V24EAPI.cnt()"
def d(a, b, k): return (b.get(k, 0) or 0) - (a.get(k, 0) or 0)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); pg, errs = setup2(br, 'S')
    def shot(n):
        if CHUP: pg.screenshot(path=os.path.join(CHUP, n + '.png'))
    def fshot(n, tjs):   # đóng băng đồng hồ hiệu ứng V2.4-E tại thời điểm tjs (JS trả giây) rồi chụp
        if not CHUP: return
        t = pg.evaluate("()=>{const S=V24EAPI.S,n=performance.now()/1000;const t=" + tjs + ";if(t!=null)window.__v24eNow=t;return t}")   # đóng băng ngay trong cùng lượt (nhãn không bị lọc)
        if t is None: return
        pg.wait_for_timeout(300); shot(n); pg.evaluate("()=>{delete window.__v24eNow}")
    def goto_rob(i):
        pg.add_init_script(ROB % i); pg.goto('file://' + f + '?nopop'); pg.wait_for_timeout(4000); pg.evaluate(PREP)
        pg.add_style_tag(content='#q307,#tutorial392,#st80{display:none!important}')
    def enter(st):
        pg.evaluate("()=>{try{Progress.canStart=()=>true}catch{}}"); start(pg, st)
        pg.evaluate("()=>{clearInterval(window.__iv);window.__iv=setInterval(()=>{try{invuln=999;hp=maxHp;}catch{}},150)}"); pg.wait_for_timeout(1800)
    # ---------- sprite dựng sẵn (lòng α) ----------
    goto_rob(0)
    sp = pg.evaluate("""async()=>{for(let k=0;k<60&&!V24EAPI.ready();k++)await new Promise(r=>setTimeout(r,100));const S=V24EAPI.SP;
      const mx=(c,cx,cy,r)=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let m=0;for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++){if((x-cx)**2+(y-cy)**2<r*r)m=Math.max(m,d[(y*c.width+x)*4+3]);}return m;};
      const rim=(c)=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let m=0;for(let k=3;k<d.length;k+=4)m=Math.max(m,d[k]);return m;};
      return {ready:V24EAPI.ready(),dome:mx(S.dome,128,128,100),domeRim:rim(S.dome),fan:mx(S.fwave,110,60,10),col:mx(S.col,16,200,4),sw:mx(V24EAPI.tint('fx_mecha_shockwave','#2dd4bf'),112,112,32),circ:mx(V24EAPI.tint('fx_fusion_circle','#2dd4bf'),112,112,48)}}""")
    chk('Lòng vòm năng lượng / sóng lửa CT6 / cột plasma CT3 / sóng / pháp trận α ≤ 0,35 (≤ 89), viền vòm sáng (%s)' % sp,
        sp['ready'] and max(sp['dome'], sp['fan'], sp['col'], sp['sw'], sp['circ']) <= 89 and sp['domeRim'] >= 200, sp)
    # ---------- Hợp Thể trong trận: CT1 ----------
    enter(14); pg.wait_for_timeout(600)
    c0 = pg.evaluate(C); r0 = pg.evaluate("()=>RIG25API.cnt().ct")
    pg.evaluate("()=>{try{activateSuper()}catch(e){}}")
    a = pg.evaluate("""async()=>{const S=V24EAPI.S,f=()=>new Promise(r=>requestAnimationFrame(r));const o={rb:0,asm:[],lockAt:null,kick:0};const kk=L6309.kick;L6309.kick=function(a,d){o.kick=Math.max(o.kick,a);return kk.apply(this,arguments)};
       const t0=performance.now();while(performance.now()-t0<1500){await f();const u=performance.now()/1000-S.ht.t0;const v=V24EAPI.asm(0);if(S.ht.was)o.rb=1;o.asm.push([+u.toFixed(2),v==null?null:+v.toFixed(2)]);if(S.ht.lock&&o.lockAt==null)o.lockAt=+u.toFixed(2);}
       L6309.kick=kk;return o}""")
    c1 = pg.evaluate(C)
    early = [v for u, v in a['asm'] if .05 < u < .9]; late = [v for u, v in a['asm'] if u > 1.05]
    chk('Hợp Thể đồng bộ rig: robot lắp ráp 0→1,0 s (asm có %d khung) rồi thôi (%d khung sau 1,05 s đều null)' % (len(early), len(late)), a['rb'] and len(early) >= 20 and all(v is not None for v in early) and late and all(v is None for v in late), a['asm'][:5])
    chk('Khóa khớp 0,72 s (khung đầu tiên ≥ 0,72 s): rung 3 px (đo %s px, khóa lúc %.2f s) + chữ thập + sóng + vòm' % (a['kick'], a['lockAt'] or -1), a['lockAt'] is not None and .7 <= a['lockAt'] <= max(.8, min([u for u, v in a['asm'] if u >= .72] or [.8]) + .001) and a['kick'] >= 3 and (d(c0, c1, 'dome') >= 3 or (pg.evaluate("()=>window.V30A?V30A.cnt().tf2:0") or 0) >= 3), (a, c1))
    v30 = pg.evaluate("()=>window.V30A&&window.V30TF!==false?V30A.cnt():null")
    if v30: chk('Trước 0,72 s (V3.0-A biến hình 3 pha): tụ sáng vào lõi + lóe ngang / vòng rỗng (%d / %d khung)' % (v30['tf0'], v30['tf1']), v30['tf0'] >= 5 and v30['tf1'] >= 5, v30)
    else: chk('Trước 0,72 s: 2 vệt chiến cơ hội tụ + pháp trận xoay (%d khung)' % d(c0, c1, 'htc'), d(c0, c1, 'htc') >= 10, c1)
    chk('Nhãn HỢP THỂ BẠO TẨU trên tàu + cut-in chân dung (%d / %d)' % (d(c0, c1, 'lbl_ht'), d(c0, c1, 'cutf')), d(c0, c1, 'lbl_ht') == 1 and d(c0, c1, 'cutf') >= 10, c1)
    chk('Cut-in cũ hop4309 tắt để không chồng (CUTIN4309=%s)' % pg.evaluate("()=>window.CUTIN4309"), pg.evaluate("()=>window.CUTIN4309") is False)
    if CHUP:
        for u, n in ((.35, 'ht_1_hoitu'), (.8, 'ht_2_khoa'), (.98, 'ht_3_vom')):
            fshot(n, "(S.lbl=[{k:'ht',t:S.ht.t0+%s-.25}],S.ht.t0+%s)" % (u, u))
        fshot('sig_ct1', 'S.ht.t0+1.7')
        fshot('lbl_ht', "(S.lbl=[{k:'ht',t:S.ht.t0+1.45}],S.ht.t0+1.65)")
    pg.evaluate("()=>{V24EAPI.S.ht.t0=performance.now()/1000-2;V24EAPI.S.ht.lock=true}")
    r = pg.evaluate(INST, 30)
    chk('Trong trận: 0 shadowBlur · 0 filter · V2.4-E tạo 0 canvas · DPR %.2f ≤ 1,00 (NHẸ)' % r['dpr'], r['sh'] == 0 and r['fi'] == 0 and r['nc'] == 0 and (r['q'] != 'light' or r['dpr'] <= 1.001), r)
    s1 = pg.evaluate(C)
    chk('Chữ ký CT1 (vệt xoáy hồng) + lõi lò phản ứng fx_reactor_core sau lưng robot', d(c1, s1, 'sig0') >= 20 and pg.evaluate("()=>!!V24EAPI.core(0)"), s1)
    # giải thể
    if not pg.evaluate("()=>V24EAPI.S.ht.was"): pg.evaluate("()=>{try{activateSuper()}catch(e){}}"); pg.wait_for_timeout(1200)   # robot đã hết giờ trong lúc chụp
    g0 = pg.evaluate(C); pg.evaluate("()=>{superTime=0}"); pg.wait_for_timeout(700); g1 = pg.evaluate(C)
    chk('Giải thể: nhãn GIẢI THỂ + vòng sáng co về chiến cơ 0,45 s (%d / %d khung)' % (d(g0, g1, 'lbl_gt'), d(g0, g1, 'dis')), d(g0, g1, 'lbl_gt') == 1 and d(g0, g1, 'dis') >= 3, g1)
    pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(600)
    # ---------- chữ ký CT2–CT7 ----------
    sig = {}
    for i in range(1, 7):
        goto_rob(i); enter(14)
        pg.evaluate("()=>{try{activateSuper()}catch(e){}}"); pg.wait_for_timeout(1300)
        q0 = pg.evaluate(C); w0 = pg.evaluate("()=>RIG25API.cnt().ct4w||0"); pg.wait_for_timeout(600); q1 = pg.evaluate(C); w1 = pg.evaluate("()=>RIG25API.cnt().ct4w||0")
        sig[i + 1] = (w1 - w0) if i == 3 else d(q0, q1, 'sig%d' % i)
        fshot('sig_ct%d' % (i + 1), '(()=>{let x=S.ht.t0+1.6;if(%d===6){x=(Math.floor(x*1.25)+.12)/1.25;if(x<S.ht.t0+1.5)x+=.8;}return x})()' % i)
        pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(400)
    chk('Chữ ký Bạo Tẩu CT2–CT7 vẽ mỗi khung (CT4 = dây nối 4 drone trong rig): %s' % sig, all(v >= 5 for v in sig.values()), sig)
    # ---------- chiến cơ: lõi lò phản ứng + chữ thập mini + nhãn ----------
    pg.add_init_script("(()=>{const s=JSON.parse(localStorage.getItem('saobang-robots-v1')||'{}');s.selected=null;localStorage.setItem('saobang-robots-v1',JSON.stringify(s))})()")
    pg.goto('file://' + f + '?nopop'); pg.wait_for_timeout(4000); pg.evaluate(PREP); pg.add_style_tag(content='#q307,#tutorial392,#st80{display:none!important}')
    pg.evaluate("()=>{try{Fusion.select(null)}catch{}}"); enter(20); pg.wait_for_timeout(8000)
    k0 = pg.evaluate(C); pg.evaluate("()=>{power=2}"); pg.wait_for_timeout(100); pg.evaluate("()=>{power=3}"); pg.wait_for_timeout(150)
    fshot('f_lvup', "(S.fx.find(q=>q.k==='lvx')||{t:n}).t+.15")
    pg.evaluate("()=>{power=5}"); pg.wait_for_timeout(250); k1 = pg.evaluate(C)
    fshot('f_max', "(S.lbl.find(q=>q.k==='max')||{t:n-.2}).t+.2")
    chk('Lên cấp vũ khí: chữ thập mini (%d) + nhãn VŨ KHÍ MAX khi đạt 5 (%d)' % (d(k0, k1, 'lvx'), d(k0, k1, 'lbl_max')), d(k0, k1, 'lvx') >= 2 and d(k0, k1, 'lbl_max') == 1, k1)
    rb = pg.evaluate("()=>!!(typeof activeRobot!=='undefined'&&activeRobot&&activeRobot.super)")
    pg.evaluate("()=>{try{activateSuper()}catch(e){superTime=6}}"); pg.wait_for_timeout(900); k2 = pg.evaluate(C)
    fshot('f_baotau', "(S.lbl=[{k:'bt',t:n-.2}],n)")
    chk('Chiến cơ Bạo Tẩu: nhãn BẠO TẨU (%d) + fx_reactor_core sau lõi thân (%d khung, robot=%s)' % (d(k1, k2, 'lbl_bt'), d(k1, k2, 'fcore'), rb), d(k1, k2, 'lbl_bt') == 1 and d(k1, k2, 'fcore') >= 5, k2)
    pg.evaluate("()=>{superTime=0;try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(600); enter(14)
    # ---------- nhãn combo ----------
    m0 = pg.evaluate(C)
    cm = pg.evaluate("""async()=>{let n=0;for(let k=0;k<60&&!n;k++){for(const e of enemies){if(e.dead||e===boss||e.bossPart)continue;e.x=240;e.y=320;/* đưa vào giữa màn để nhãn hiện trọn (chỉ bài kiểm) */combo=12;kill(e);n++;break;}if(!n)await new Promise(r=>setTimeout(r,100));}return {n,c:combo,len:enemies.length,mode,boss:!!boss,lv:level}}""")
    pg.wait_for_timeout(60)
    m1 = pg.evaluate(C); txt = pg.evaluate("()=>V24EAPI.S.fx.filter(q=>q.k==='cmb').map(q=>q.txt)")
    fshot('combo', "(S.fx.find(q=>q.k==='cmb')||{t:n}).t+.1")
    chk('Nhãn combo vàng viền cam nảy tại điểm nổ (%s, %d)' % (txt, d(m0, m1, 'cmb')), cm['n'] >= 1 and (d(m0, m1, 'cmb') >= 1 and any(re.match(r'×\d\.\d$', t) for t in txt)), (cm, txt))
    # ---------- cut-in kỹ năng phi công + tuyệt kỹ E ----------
    pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(600); enter(20)
    e0 = pg.evaluate(C)
    pg.evaluate("""()=>{const o=Combat26.state;window.__cs=o;Combat26.state=function(){const s=o.apply(this,arguments);return Object.assign({},s,{skill:{name:'TẬP KÍCH',left:3.4,max:5}})};}""")
    cy = pg.evaluate("()=>new Promise(r=>{const t0=performance.now();const iv=setInterval(()=>{const c=V24EAPI.S.cut;if(c||performance.now()-t0>1500){clearInterval(iv);r(c?{y0:Math.round(H*.1),h:96,H}:null)}},15)})")
    fshot('cutin_phicong', "S.cut?S.cut.t+.25:null")
    pg.wait_for_timeout(500); pg.evaluate("()=>{Combat26.state=window.__cs}")
    pg.evaluate("""()=>{window.__uc=Ult72.charge;window.__uv=1;Ult72.charge=()=>window.__uv;setTimeout(()=>{window.__uv=.1},150)}"""); pg.wait_for_timeout(360)
    fshot('e_vktt', "(S.fx.find(q=>q.k==='eult')||{t:n}).t+.2")
    pg.wait_for_timeout(400); pg.evaluate("()=>{Ult72.charge=window.__uc}"); e1 = pg.evaluate(C)
    chk('Cut-in chân dung phi công (kỹ năng): trượt ngang trong 1/3 trên, không chạm vùng kéo (y %s), %d khung' % (cy, d(e0, e1, 'cutf')), d(e0, e1, 'cut') == 1 and d(e0, e1, 'cutf') >= 4 and cy and cy['y0'] + cy['h'] <= cy['H'] / 3, (cy, e1))
    chk('Tuyệt kỹ E (VKTT): chữ thập + sóng màu hệ + rung (%d)' % d(e0, e1, 'eult'), d(e0, e1, 'eult') == 1, e1)
    # ---------- 0 % đổi điểm / sát thương ----------
    z = pg.evaluate("""async()=>{for(let k=0;k<80&&(window.__surgeS25>0||superTime>0);k++)await new Promise(r=>setTimeout(r,100));const go=on=>{window.V24E=on?undefined:false;combo=12;comboTime=3;const s0=score;collect({x:player.x,y:player.y,type:'star',t:0});const e={x:200,y:200,hp:1,maxHp:1,r:20,score:50,type:'scout'};let s1=score;try{combo=12;kill(e)}catch{};return [score-s0,score-s1,!!e.dead]};
      const MR=Math.random;Math.random=()=>.5;/* cố định ngẫu nhiên của game (chí mạng / thưởng) để so bật–tắt */go(false);const a=go(true),b=go(false),c=go(false),d=go(true);Math.random=MR;window.V24E=undefined;let st=null;try{st=[Combat.stats().atk,Combat.factor?Combat.factor():0]}catch{};return {on:a,off:b,on2:d,off2:c,st}}""")
    chk('0 %% đổi điểm / sát thương: nhặt ★ + hạ quái bật / tắt V2.4-E %s / %s' % (z['on'], z['off']), z['on'] == z['off'] and z['on2'] == z['off2'], z)
    pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(600)
    # ---------- boss: băng cảnh báo + radar ⚠ ----------
    enter(20)
    b0 = pg.evaluate(C)
    pg.evaluate("""()=>{const o=Feedback31.state;window.__fs=o;const t0=performance.now();Feedback31.state=function(){const s=o.apply(this,arguments);return performance.now()-t0<1500?Object.assign({},s,{pending:true}):s};}""")
    pg.wait_for_timeout(450)
    bw = pg.evaluate("()=>({cls:document.documentElement.classList.contains('v24ebw'),w24:typeof WARN24==='function'&&!!WARN24.__v24e,fx40:!!(FX40.over&&FX40.over.__v24e),name:V24EAPI.S.bwName,bw306:(()=>{const e=document.getElementById('bw306');return e?getComputedStyle(e).display:'none'})()})")
    fshot('boss_bang', "S.bw+.55")
    pg.wait_for_timeout(1300); pg.evaluate("()=>{Feedback31.state=window.__fs}"); b1 = pg.evaluate(C)
    chk('Băng CẢNH BÁO NGUY HIỂM sọc chéo 1,2 s + tên boss/ải "%s" (%d khung) · dải cũ #bw306 + chữ WARN24 nhường (%s)' % (bw['name'], d(b0, b1, 'bwf'), bw), d(b0, b1, 'bw') == 1 and d(b0, b1, 'bwf') >= 8 and bw['cls'] and bw['w24'] and bw['fx40'] and bw['bw306'] == 'none', (bw, b1))
    pg.evaluate("()=>{try{startBoss()}catch{}}")
    pg.evaluate("()=>new Promise(r=>{const t0=performance.now();const iv=setInterval(()=>{if((boss&&boss.y>=110)||performance.now()-t0>14000){clearInterval(iv);setTimeout(r,1500)}},100)})")
    l0 = pg.evaluate(C); pg.evaluate("()=>{Safety31.push(beams,24,{x:200,y:0,width:44,age:.55,warn:1.2,duration:.9});Safety31.push(beams,24,{x:330,y:0,width:44,age:.6,warn:1.2,duration:.9})}")
    pg.wait_for_timeout(250)
    fshot('laser_radar', "n")
    pg.wait_for_timeout(300); l1 = pg.evaluate(C)
    chk('Laser ⚠: vòng radar kép đỏ cam quanh mỗi ⚠ (%d khung)' % d(l0, l1, 'rad'), d(l0, l1, 'rad') >= 10, l1)
    wb = pg.evaluate("""()=>{const P=(boss&&(boss.parts||boss.turrets))||[];const p=P.find(q=>q&&!q.dead);if(!p)return null;const c0=V24EAPI.cnt().cmb||0;try{Combat26.breakWing(p)}catch(e){return String(e)}return (V24EAPI.cnt().cmb||0)-c0}""")
    chk('Phá cánh boss: nhãn combo bật ở điểm vỡ (%s)' % wb, wb is None or wb == 1, wb)
    pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(800)
    # ---------- nghi thức tiến hóa ----------
    ev = pg.evaluate("""async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));try{Nav74.tab('home')}catch{};let id=null;try{id=(Progress.getState().equipped||{}).armor||null}catch{};try{NC307.open(id,'adv')}catch(e){}await sl(500);
       const c0=V24EAPI.cnt();window.dispatchEvent(new CustomEvent('nc10',{detail:'adv'}));await sl(250);const cv=document.getElementById('v24evo');const vis=!!(cv&&!cv.hidden&&getComputedStyle(cv).display!=='none');
       let px=0;if(cv){const d=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;for(let k=3;k<d.length;k+=64)if(d[k]>40)px++;}
       await sl(800);const c1=V24EAPI.cnt();const done=!!(cv&&cv.hidden);const fl=!!document.querySelector('#nc307 .v24ef');
       window.dispatchEvent(new CustomEvent('nc10',{detail:'adv'}));await sl(120);cv.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));await sl(60);const skip=cv.hidden;
       return {vis,px,evo:(c1.evo||0)-(c0.evo||0),done,fl,skip,nc:!!document.getElementById('nc307')}}""")
    chk('Nghi thức tiến hóa 0,85 s: pháp trận + lõi → bùng chữ thập + sóng → khung bậc mới + chớp chỉ số; chạm để bỏ qua (%s)' % ev, ev['vis'] and ev['px'] > 200 and ev['evo'] == 1 and ev['done'] and ev['skip'] and (ev['fl'] or not ev['nc']), ev)
    if CHUP:
        for u, n in ((.3, 'evo_1'), (.56, 'evo_2'), (.75, 'evo_3')):
            pg.evaluate("(u)=>{delete window.__v24eNow;window.dispatchEvent(new CustomEvent('nc10',{detail:'adv'}));window.__v24eNow=performance.now()/1000+u}", u); pg.wait_for_timeout(300); shot(n)
        pg.evaluate("()=>{delete window.__v24eNow;V24EAPI.evoEnd()}")
    bf = pg.evaluate("()=>[...document.querySelectorAll('*')].filter(e=>{const s=getComputedStyle(e);return (s.backdropFilter&&s.backdropFilter!=='none')||(s.webkitBackdropFilter&&s.webkitBackdropFilter!=='none')}).length")
    src = re.sub(r'(?m)^\s*//.*$', '', re.sub(r'/\*.*?\*/', '', open(ROOT + '/src/v24e.js', encoding='utf-8').read(), flags=re.S))
    chk('Mã V2.4-E: 0 shadowBlur · 0 ctx.filter · 0 backdrop-filter (toàn trang %d phần tử)' % bf, 'shadowBlur' not in src and '.filter=' not in src and 'backdrop' not in open(ROOT + '/src/v24e.css').read() and bf == 0, bf)
    chk('0 lỗi trang', not errs, errs[:5])
    br.close()
print('KẾT QUẢ %d/%d' % (sum(R), len(R)))
sys.exit(0 if all(R) else 1)
