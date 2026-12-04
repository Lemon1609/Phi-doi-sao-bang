# V2.6-C · kiểm chứng ổn định toàn diện: 0 nhảy khung Hợp Thể / Sảnh↔Kho · 8/8 Chiến Thần · Kho hợp nhất · nhãn Bộ · MẶC NHANH
#  · HUD boss 3 tầng không giao nhau · ghi DOM / canvas mới / shadowBlur / filter khi boss + CT6 Bạo Tẩu · chuyển đổi save 3 trạng thái.
# Dùng: python3 tests/t_v26c.py <html tuyệt đối> [ra.json]      (CMP=1: chỉ đo phần số liệu, dùng cho bản cũ để lập cột "Trước")
import sys, json, os, time
from playwright.sync_api import sync_playwright
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None; CMP = os.environ.get('CMP') == '1'
R = {'pass': 0, 'fail': 0, 'items': [], 'num': {}}
def chk(name, ok, info=None):
    R['pass' if ok else 'fail'] += 1; R['items'].append([name, bool(ok), info])
    print(('ĐẠT ' if ok else 'TRƯỢT ') + name + ('' if ok else '  ' + json.dumps(info, ensure_ascii=False, default=str)[:400]))
ARGS = ['--allow-file-access-from-files']
SETUP = "localStorage.setItem('saobang-gfx-v66','light');"
def boot(pg, admin=True):
    pg.goto('file://' + H); pg.wait_for_timeout(6500)
    if admin:
        pg.evaluate("()=>{try{Admin66.tryCode('SAOBANG-ADMIN-2026',1);Admin66.tryCode('SAOBANG-ADMIN-2026',1);}catch(e){}}"); pg.wait_for_timeout(1500)
        pg.reload(); pg.wait_for_timeout(6500)
        pg.evaluate("()=>{try{Progress.setLocked(false);Campaign36.acquire('craft',13,'','story')}catch{}try{for(let i=0;i<14;i++){try{Workshop.grant({craft:i,fragments:999})}catch{}}}catch{}try{for(const R of SSS_RECIPES){try{Fusion.mergeSSS(...R)}catch(e){}}}catch{}}")
def start_boss(pg, ct=None, st=40):
    pg.evaluate("(a)=>{const [ct,st]=a;if(ct!=null)try{Fusion.select('sss:'+ct)}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}", [ct, st])
    pg.wait_for_timeout(2500); pg.evaluate("()=>{try{startBoss()}catch(e){}invuln=999;clearInterval(window.__keep26);const K=()=>{try{if(boss){if(!boss.__a30){boss.__a30=1;boss.max*=40;boss.hp=boss.max;if(boss.coreMax){boss.coreMax*=40;boss.coreHp=boss.coreMax;}for(const q of boss.parts||[]){q.max*=40;q.hp=q.max;}}/* V3.0-A: bỏ nén v66 → robot CT6 hạ boss ải 40 trong 1 đợt; máu ×40 để đo đủ cửa sổ */if(boss.hp<boss.max*.55)boss.hp=boss.max;if(boss.coreHp!=null&&boss.coreMax&&boss.coreHp<boss.coreMax*.55)boss.coreHp=boss.coreMax;}}catch{}requestAnimationFrame(K);};if(!window.__keep26){window.__keep26=1;requestAnimationFrame(K);}}")  # giữ boss sống để đo
PERF_INIT = r"""(()=>{window.__pf={cv:0,sb:0,fl:0,on:0};const ce=Document.prototype.createElement;Document.prototype.createElement=function(t){if(window.__pf.on&&String(t).toLowerCase()==='canvas')window.__pf.cv++;return ce.apply(this,arguments);};
 const P=CanvasRenderingContext2D.prototype;for(const [k,f] of [['shadowBlur','sb'],['filter','fl']]){const d=Object.getOwnPropertyDescriptor(P,k);if(!d||!d.set)continue;Object.defineProperty(P,k,{configurable:true,get:d.get,set(v){if(window.__pf.on&&(f==='sb'?+v>0:(v&&v!=='none')))window.__pf[f]++;d.set.call(this,v);}});}})();"""
OBS = """()=>{window.__mu={n:0,by:{}};const key=n=>{let e=n.nodeType===1?n:n.parentElement;let s='';for(let k=0;k<3&&e;k++,e=e.parentElement){if(e.id){s='#'+e.id+(s?' '+s:'');break;}s=(e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:e.tagName)+(s?' '+s:'');}return s;};
 new MutationObserver(L=>{for(const m of L){if(m.target.tagName==='CANVAS')continue;window.__mu.n++;const k=key(m.target);window.__mu.by[k]=(window.__mu.by[k]||0)+1;}}).observe(document.body,{subtree:true,childList:true,attributes:true,characterData:true});
 window.__ft=[];let l=performance.now();const f=t=>{window.__ft.push(t-l);l=t;requestAnimationFrame(f);};requestAnimationFrame(f);}"""
def perf_window(pg, sec):
    pg.evaluate("()=>{window.__mu.n=0;window.__mu.by={};window.__ft=[];window.__pf.cv=0;window.__pf.sb=0;window.__pf.fl=0;window.__pf.on=1;}")
    pg.wait_for_timeout(int(sec * 1000))
    return pg.evaluate("(s)=>{window.__pf.on=0;const ft=window.__ft.slice(2).sort((a,b)=>a-b);const p=q=>+(ft[Math.floor(ft.length*q)]||0).toFixed(1);return {ops_s:+(window.__mu.n/s).toFixed(1),top:Object.entries(window.__mu.by).sort((a,b)=>b[1]-a[1]).slice(0,6),cv:window.__pf.cv,sb:window.__pf.sb,fl:window.__pf.fl,p50:p(.5),p95:p(.95),gate:window.GATE26C_API?GATE26C_API.stat().skipped:null}}", sec)
with sync_playwright() as p:
    br = p.chromium.launch(args=ARGS)
    # ================= 4. hiệu năng: boss thường · boss + CT6 Bạo Tẩu =================
    pg = br.new_page(viewport={'width': 390, 'height': 844}); pg.add_init_script(SETUP); pg.add_init_script(PERF_INIT)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    boot(pg); start_boss(pg, ct=5); pg.wait_for_timeout(3000); pg.evaluate(OBS)
    a = perf_window(pg, 6)
    pg.evaluate("()=>{try{superCharge=1;activateSuper()}catch{}invuln=999;}"); pg.wait_for_timeout(300)
    b = perf_window(pg, 6)
    # lần biến hình THỨ 2 (bộ đệm sprite đã dựng ở lần đầu): đo lại — yêu cầu 0 canvas mới ở trạng thái ổn định
    pg.evaluate("()=>{superTime=0;}"); pg.wait_for_timeout(2500); pg.evaluate("()=>{try{superCharge=1;activateSuper()}catch{}invuln=999;}"); pg.wait_for_timeout(300)
    b2 = perf_window(pg, 6); R['num']['perf_bt2'] = b2; print('  boss+CT6 Bạo Tẩu (lần 2):', b2)
    R['num']['perf_boss'] = a; R['num']['perf_bt'] = b
    print('  boss:', a); print('  boss+CT6 Bạo Tẩu:', b)
    # độ sâu lớp bọc thực tế
    wr = pg.evaluate("""async()=>{Error.stackTraceLimit=400;const best={};const P=ctx,os=P.save;let n=0;P.save=function(){if(n++<3000){const st=new Error().stack;for(const k of ['VisualFX.draw','SSSGame.draw']){const c=st.split('\\n').filter(l=>l.includes('at '+k+' ')).length;if(c>(best[k]||0))best[k]=c;}}return os.apply(this,arguments);};await new Promise(r=>setTimeout(r,1200));P.save=os;return best;}""")
    R['num']['wrap'] = wr; print('  lớp bọc:', wr)
    R['num']['interval'] = pg.evaluate("()=>window.GATE26C_API?GATE26C_API.stat():null")
    if not CMP:
        chk('Boss + CT6 Bạo Tẩu: ghi DOM ≤ 15 lần/giây (%s/s; boss thường %s/s)' % (b['ops_s'], a['ops_s']), b['ops_s'] <= 15 and a['ops_s'] <= 15, [a['top'], b['top']])
        chk('Trong trận: 0 shadowBlur · 0 ctx.filter (boss %s/%s · Bạo Tẩu %s/%s · lần 2 %s/%s)' % (a['sb'], a['fl'], b['sb'], b['fl'], b2['sb'], b2['fl']), a['sb'] == 0 and b['sb'] == 0 and b2['sb'] == 0 and a['fl'] == 0 and b['fl'] == 0 and b2['fl'] == 0, [a, b, b2])
        chk('Trạng thái ổn định (biến hình lần 2): 0 canvas mới (lần đầu %s + %s là bộ đệm sprite dựng 1 lần)' % (a['cv'], b['cv']), b2['cv'] == 0, b2)
        chk('Biến hình lần 2: ghi DOM ≤ 15 lần/giây (%s/s)' % b2['ops_s'], b2['ops_s'] <= 15, b2['top'])
        chk('screenGate: vòng hẹn giờ giao diện bị bỏ qua khi đang trận (%s lượt)' % (R['num']['interval'] or {}).get('skipped'), (R['num']['interval'] or {}).get('skipped', 0) > 20, R['num']['interval'])
        dt = pg.evaluate("()=>{const a=accumulator393;frameDtC=.25;let s0=0;try{const t0=time;runGameFrameC();return {adv:+(time-t0).toFixed(4)};}catch(e){return {e:String(e)}}}")
        chk('Bước thời gian: 1 khung trễ 0,25 s chỉ tiến ≤ 0,034 s game (%s)' % dt, (dt.get('adv') is not None) and dt['adv'] <= 0.0345, dt)
        chk('Không lỗi JS khi đánh boss / biến hình CT6', not errs, errs[:3])
        # ================= 3. HUD boss không chồng =================
        pg.evaluate("()=>{superTime=0;}")
        start_boss(pg, ct=None, st=40); pg.wait_for_timeout(500)
        bw = pg.evaluate("()=>{const k=HUDT26C.k(),o=window.__bw26c;if(!o)return null;const r=o.r;const c=document.getElementById('game').getBoundingClientRect();return {y0:r[1]/k+c.top,y1:(r[1]+r[3])/k+c.top,t1:HUDT26C.css(3,0),t2:HUDT26C.css(3,1)}}")
        for _ in range(9):
            pg.wait_for_timeout(500); pg.evaluate("()=>{try{if(boss){boss.hp=boss.max;boss.coreHp&&(boss.coreHp=boss.coreMax||boss.coreHp);}}catch{}}")
        boxes = pg.evaluate("""()=>{const o={};const add=(k,e)=>{if(!e)return;const r=e.getBoundingClientRect();if(!r.width||!e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}))return;o[k]=[r.left,r.top,r.right,r.bottom];};
          add('hp26',document.getElementById('hp26'));add('sc26',document.getElementById('sc26'));add('auto6',document.getElementById('auto6'));add('pause',document.getElementById('pause'));add('wv26',document.getElementById('wv26'));
          const k=HUDT26C.k(),c=document.getElementById('game').getBoundingClientRect(),b=window.__bb26c;const cv=r=>[r[0]/k+c.left,r[1]/k+c.top,(r[0]+r[2])/k+c.left,(r[1]+r[3])/k+c.top];
          if(b&&performance.now()-b.t<1000){o.bossName=cv(b.name);o.bossBar=cv(b.bar);}
          add('bt26',document.getElementById('bt26'));add('pcb26',document.getElementById('pcb26'));add('obj79',document.querySelector('#obj79.open'));
          return {o,sat:HUDT26C.css(1,0)};}""")
        O = boxes['o']; sat = boxes['sat']
        def inter(a, b): return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])
        tier1 = [k for k in ('hp26', 'sc26', 'auto6', 'pause', 'wv26') if k in O]
        chk('Tầng 1 (0–42 px): máu · điểm · SÓNG · AUTO · II gọn trong tầng (%s)' % {k: [round(v) for v in O[k][1::2]] for k in tier1}, all(O[k][1] >= sat - .5 and O[k][3] <= sat + 42.5 for k in tier1), O)
        chk('Tầng 2 (48–74 px): tên + ống máu boss trong tầng', 'bossName' in O and 'bossBar' in O and O['bossName'][1] >= sat + 47.5 and O['bossBar'][3] <= sat + 74.5, {k: O.get(k) for k in ('bossName', 'bossBar')})
        pairs = [(a, b) for a in tier1 for b in ('bossName', 'bossBar') if a in O and b in O and inter(O[a], O[b])]
        chk('HUD người chơi × thanh máu boss: 0 giao cắt', not pairs, pairs)
        chk('Tầng 3 (80–112 px): băng CẢNH BÁO 1 dòng trong tầng (%s)' % bw, bw and bw['y0'] >= bw['t1'] - .5 and bw['y1'] <= bw['t2'] + .5, bw)
        ok_obj = ('obj79' not in O) or O['obj79'][1] >= sat + 112
        chk('Hộp thoại / mục tiêu nằm dưới tầng 3', ok_obj, O.get('obj79'))
        if 'bt26' in O and 'pcb26' in O:
            B, L = O['bt26'], O['pcb26']; m = (B[2] - B[0]) * .16
            chk('Nhãn nút vàng nằm trong lòng vành (cách mép ≥ 16 %)', L[0] >= B[0] + m and L[2] <= B[2] - m and L[1] >= B[1] + m and L[3] <= B[3] - m, [B, L])
        pg.evaluate("()=>{superTime=9;bulletShieldTime=9;}"); fr = []
        for i in range(10):
            pg.wait_for_timeout(300); fr.append(pg.evaluate("()=>[...document.querySelectorAll('#bs25 > i')].map(i=>!!i.querySelector(':scope>span.f26'))"))
        chk('Ô buff luôn có khung kim loại khi đếm (10 mẫu × %d ô)' % max(len(x) for x in fr), all(all(x) and x for x in fr), fr)
        pg.screenshot(path=os.path.join(os.path.dirname(OUT or '/tmp/x'), 'v26c_hud_boss.png'))
    pg.close()
    if CMP:
        if OUT: json.dump(R, open(OUT, 'w'), ensure_ascii=False, indent=1)
        br.close(); sys.exit(0)
    # ================= 1. Hợp Thể: 0 nhảy khung · 8/8 Chiến Thần =================
    pg = br.new_page(viewport={'width': 390, 'height': 844}); pg.add_init_script(SETUP); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    boot(pg)
    pg.evaluate("async()=>{try{Nav74.tab('home')}catch{};Hub40.open('fusion');await new Promise(r=>setTimeout(r,2200));}")
    res = []
    for k in [7, 0, 1, 2, 3, 4, 5, 6, 7]:
        res.append(pg.evaluate("""async(k)=>{const sel=['.ht-hero','.ht-main','.ht-advbox','.ht-strip'];const rect=()=>sel.map(s=>{const e=document.querySelector('.ht197 '+s);if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.top),Math.round(r.height)];});
          const b=document.querySelector('.ht197 .ht-s[data-k="'+k+'"]');if(!b)return {k,err:'no btn'};b.click();const r0=rect();let mx=0;
          for(let t=0;t<24;t++){await new Promise(r=>setTimeout(r,50));const r1=rect();r1.forEach((v,j)=>{if(v&&r0[j])mx=Math.max(mx,Math.abs(v[0]-r0[j][0]),Math.abs(v[1]-r0[j][1]));else if(!!v!==!!r0[j])mx=999;});}
          const pic=document.querySelector('.ht197 .ht-pic');const nm=(document.querySelector('.ht197 .ht-name b')||{}).textContent;
          return {k,shift:mx,ct:pic&&+pic.dataset.ct,rig:RIG25API.htI(),name:nm,exp:SSS_MODELS[k].name,bp:pic&&getComputedStyle(pic).backgroundPositionX,bs:pic&&getComputedStyle(pic).backgroundSize}}""", k))
    R['num']['hop'] = res
    chk('Hợp Thể: đổi 8 Chiến Thần — 0 px xê dịch sân khấu / nút / Tiến bậc / dải chọn (max %s px)' % max(r.get('shift', 999) for r in res), all(r.get('shift') == 0 for r in res), res)
    chk('Hợp Thể: 8/8 đúng ảnh Chiến Thần (data-ct = rig = chọn, tên khớp)', all(r.get('ct') == r['k'] and r.get('rig') == r['k'] and r.get('name') == r.get('exp') for r in res), res)
    c8 = [r for r in res if r['k'] == 7][0]
    chk('CT8 Lôi Thần Phong Bạo không ra ảnh CT7 (atlas %s, vị trí %s)' % (c8.get('bs'), c8.get('bp')), c8.get('bp') == '100%' and str(c8.get('bs', '')).startswith('800%') and c8.get('rig') == 7, c8)
    # Sảnh ↔ Kho: không xê dịch + ô TỔNG LỰC CHIẾN không mất
    ls = pg.evaluate("""async()=>{try{Hub40.close()}catch{};let sh=0;new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)sh+=e.value;}).observe({type:'layout-shift',buffered:false});const cp=[];
       for(let i=0;i<3;i++){Nav74.tab('home');await new Promise(r=>setTimeout(r,900));Nav74.tab('equip');await new Promise(r=>setTimeout(r,1400));const e=document.querySelector('#hub40 .u1st .u1cp b, #hub40 .u1st ul.k30 li.cp b')/* V3.0-B: Kho 4 tầng dùng dòng LỰC CHIẾN */;cp.push(e?e.textContent:'');}
       const before=sh;await new Promise(r=>setTimeout(r,1500));return {cls_after_settle:+(sh-before).toFixed(4),cp};}""")
    chk('Sảnh ↔ Kho ×3: ô TỔNG LỰC CHIẾN luôn có số (%s)' % ls['cp'], all(x and x.strip() for x in ls['cp']), ls)
    chk('Kho đứng yên sau khi chuyển: CLS = %s' % ls['cls_after_settle'], ls['cls_after_settle'] == 0, ls)
    # ================= 2. Kho hợp nhất · nhãn Bộ · MẶC NHANH =================
    k2 = pg.evaluate("""async()=>{const out={};Loadout.setShip('ct',6);await new Promise(r=>setTimeout(r,400));Nav74.tab('home');await new Promise(r=>setTimeout(r,800));
       out.lobby=(document.querySelector('#lob22 .l22plate')||document.querySelector('#hgr41 .nm9')||{}).textContent||'';Nav74.tab('equip');await new Promise(r=>setTimeout(r,1500));
       out.np=(document.querySelector('.np9')||{}).textContent;out.slot=(document.querySelector('.c9ship b')||{}).textContent;
       document.querySelector('#hub40 .hb-slot.c9ship').click();await new Promise(r=>setTimeout(r,500));const p=document.getElementById('p42');out.pickTitle=p&&!p.hidden?p.querySelector('.p42h b').textContent:'';
       out.pickCT=p?p.querySelectorAll('.p42c.ct').length:0;out.pickCraft=p?p.querySelectorAll('.p42c:not(.ct)').length:0;p.hidden=true;
       const rows={};for(const kd of ['armor','missiles','sidearm']){document.querySelector('#hub40 .hb-slot[data-k307k='+kd+']').click();await new Promise(r=>setTimeout(r,400));const L=[...p.querySelectorAll('.p42c')];
         rows[kd]={n:L.length,badge:L.filter(x=>x.querySelector('.bo26c')).length,sss:L.filter(x=>x.classList.contains('sss')).length,zero:L.filter(x=>/[+−]?(MÁU|GIÁP|CÔNG) 0\\b/.test(x.textContent)).length,cp:L.map(x=>(x.querySelector('em.u,em.d')||{}).textContent).filter(Boolean).slice(0,3),kbFirst:(()=>{const i=L.findIndex(x=>x.classList.contains('kb'));const j=L.findIndex(x=>!x.classList.contains('kb')&&!x.classList.contains('on'));return i<0||j<0||i<j;})()};p.hidden=true;}
       out.rows=rows;KHO307.bag();await new Promise(r=>setTimeout(r,700));const T=[...document.querySelectorAll('#k307 .k307-row')];out.bag={n:T.length,ct:T.filter(x=>x.dataset.k==='ct').length,sss:T.filter(x=>x.dataset.k==='sssv').length,badge:T.filter(x=>x.querySelector('.bo26c')).length,withSet:T.filter(x=>+x.dataset.set>=0).length,chips:document.querySelectorAll('#k307 .k307-sets button').length};
       const ov=[...document.querySelectorAll('#k307 .k307-row')].slice(0,12).filter(r=>{const a=r.querySelector('.u2eq'),b=r.querySelector('.u2l1 b');if(!a||!b)return false;const x=a.getBoundingClientRect(),y=b.getBoundingClientRect();return !(x.right<=y.left||y.right<=x.left||x.bottom<=y.top||y.bottom<=x.top);}).length;out.eqOverlap=ov;
       const sf=document.querySelector('#k307 .k307-sets');out.sfOverflow=sf?(sf.getBoundingClientRect().right<=391):null;
       try{KHO307.close()}catch{};Nav74.tab('equip');await new Promise(r=>setTimeout(r,900));document.querySelector('#set26')&&document.querySelector('#set26').click();await new Promise(r=>setTimeout(r,500));
       const sp=document.getElementById('set26p');out.panel=sp&&!sp.hidden?{cells:sp.querySelectorAll('.s26c').length,tabs:sp.querySelectorAll('.s26k button').length}:null;
       const kk=+(sp.querySelector('[data-s26=eq]')||{dataset:{k:-1}}).dataset.k;sp.querySelector('[data-s26=eq]').click();await new Promise(r=>setTimeout(r,500));const c=V26A.calc();out.quick={k:kk,set:c.set,n:c.n,tier:c.tier,ls:Loadout.ship()};sp.hidden=true;
       return out;}""")
    R['num']['kho'] = k2
    chk('Sảnh hiện đúng Chiến Thần đang xuất chiến chọn ở Kho (%s)' % k2['lobby'][:40], 'Tử Diệu Quang Hoàng' in (k2['lobby'] or '') or 'Tử Diệu Quang Hoàng' in (k2['np'] or ''), k2)
    chk('Kho: ô Chiến cơ + sân khấu = Chiến Thần đang xuất chiến (%s)' % k2['slot'], 'Tử Diệu Quang Hoàng' in (k2['slot'] or '') and 'Tử Diệu Quang Hoàng' in (k2['np'] or ''), k2)
    chk('Chạm ô Chiến cơ → CHỌN CHIẾN CƠ có %d Chiến Thần + %d chiến cơ thường' % (k2['pickCT'], k2['pickCraft']), k2['pickTitle'] == 'CHỌN CHIẾN CƠ' and k2['pickCT'] >= 8 and k2['pickCraft'] >= 13, k2)
    chk('CHỌN GIÁP / TÊN LỬA / TÀU CON: có SSS, mọi thẻ có nhãn Bộ, 0 dòng "+0" (%s)' % {k: (v['n'], v['sss'], v['badge']) for k, v in k2['rows'].items()}, all(v['sss'] >= 1 and v['badge'] == v['n'] and v['zero'] == 0 for v in k2['rows'].values()), k2['rows'])
    chk('Bảng chọn: chênh lệch lực chiến thật khác 0 (%s)' % {k: v['cp'] for k, v in k2['rows'].items()}, all(v['cp'] for v in k2['rows'].values()), k2['rows'])
    chk('KHỚP BỘ ghim trước món không cùng Bộ', all(v['kbFirst'] for v in k2['rows'].values()), k2['rows'])
    bg = k2['bag']
    chk('Túi đồ: Chiến Thần (%d) + SSS (%d) chung danh sách, nhãn Bộ %d/%d, lọc %d nút' % (bg['ct'], bg['sss'], bg['badge'], bg['withSet'], bg['chips']), bg['ct'] >= 8 and bg['sss'] >= 20 and bg['badge'] >= bg['withSet'] - 2 and bg['chips'] == 10, bg)
    chk('Túi đồ: ĐANG DÙNG không đè tên thẻ (%d chồng)' % k2['eqOverlap'], k2['eqOverlap'] == 0, k2)
    chk('Bảng trọn Bộ: 8 Bộ · lưới 2 tầng (%s)' % k2['panel'], k2['panel'] and k2['panel']['tabs'] == 8 and k2['panel']['cells'] >= 9, k2['panel'])
    chk('MẶC NHANH CẢ BỘ: lên 4/4 Bộ %s (tầng %s)' % (k2['quick']['k'] + 1, k2['quick']['tier']), k2['quick']['set'] == k2['quick']['k'] and k2['quick']['n'] == 4, k2['quick'])
    ttl = pg.evaluate("async()=>{Nav74.tab('home');await new Promise(r=>setTimeout(r,1200));const e=document.getElementById('tt84');if(!e||!e.offsetParent)return null;const r=e.getBoundingClientRect();return [r.left,r.right,e.scrollWidth<=e.clientWidth+1]}")
    chk('Sảnh: thẻ danh hiệu gọn trong 390 px (%s)' % ttl, ttl is None or (ttl[0] >= 0 and ttl[1] <= 390), ttl)
    chk('Không lỗi JS ở Hợp Thể / Kho / Túi', not errs, errs[:3])
    dump = pg.evaluate("()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k==='saobang-loadout-v26c'||k.startsWith('_bk_v26b_'))continue;o[k]=localStorage.getItem(k);}return o}")
    pg.close()
    # ================= 5. chuyển đổi save 3 trạng thái =================
    def mig(name, prep):
        cx = br.new_context(viewport={'width': 390, 'height': 844}); q = cx.new_page(); e2 = []; q.on('pageerror', lambda e: e2.append(str(e)))
        # đặt save cũ TRƯỚC mọi script game (lần nạp đầu); nạp lại sau đó giữ nguyên dữ liệu game tự lưu
        q.add_init_script("(()=>{if(sessionStorage.getItem('m26'))return;sessionStorage.setItem('m26','1');localStorage.clear();const D=" + json.dumps(prep) + ";for(const k in D)localStorage.setItem(k,D[k]);})()")
        q.goto('file://' + H); q.wait_for_timeout(7500)
        r = q.evaluate("()=>({mig:Loadout.mig(),ver:(JSON.parse(localStorage.getItem('saobang-loadout-v26c')||'{}').saveVer),ship:Loadout.ship(),bk:Object.keys(localStorage).filter(k=>k.startsWith('_bk_v26b_')),robEq:localStorage.getItem('_bk_v26b_saobang-robots-v1')})")
        q.reload(); q.wait_for_timeout(6000); r['again'] = q.evaluate("()=>Loadout.mig()"); r['errs'] = e2[:3]; q.close(); return r
    import copy
    d_ct = copy.deepcopy(dump); rb = json.loads(d_ct.get('saobang-robots-v1', '{}')); rb['selected'] = 'sss:6'; d_ct['saobang-robots-v1'] = json.dumps(rb)
    a1 = mig('ct', d_ct)
    chk('Save cũ đang chọn Chiến Thần → chuyển 1 lần, giữ Tử Diệu, sao lưu khóa cũ (%s)' % a1['ship'], a1['ver'] == 1 and a1['ship'] == {'type': 'ct', 'i': 6} and a1['mig'].get('ran') and '_bk_v26b_saobang-robots-v1' in a1['bk'] and a1['robEq'] and json.loads(a1['robEq']).get('selected') == 'sss:6' and a1['again'].get('ran') is False and not a1['errs'], a1)
    d_cr = copy.deepcopy(dump); rb = json.loads(d_cr.get('saobang-robots-v1', '{}')); rb['selected'] = None; d_cr['saobang-robots-v1'] = json.dumps(rb); d_cr['saobang-craft'] = '3'
    a2 = mig('craft', d_cr)
    chk('Save cũ đang mặc đồ thường / SSS → chiến cơ thường, giữ trang bị, sao lưu (%s)' % a2['ship'], a2['ver'] == 1 and a2['ship']['type'] == 'craft' and a2['mig'].get('ran') and len(a2['bk']) >= 3 and a2['again'].get('ran') is False and not a2['errs'], a2)
    a3 = mig('new', {'saobang-gfx-v66': 'light'})
    chk('Người chơi mới: saveVer 1, chiến cơ đầu, không lỗi (%s)' % a3['ship'], a3['ver'] == 1 and a3['ship']['type'] == 'craft' and not a3['errs'], a3)
    br.close()
print('KẾT QUẢ %d/%d' % (R['pass'], R['pass'] + R['fail']))
if OUT: json.dump(R, open(OUT, 'w'), ensure_ascii=False, indent=1, default=str)
sys.exit(0 if R['fail'] == 0 else 1)
