# V3.0-B · kiểm chứng Chặng 2 (Sảnh cơ khí sống · Kho 4 tầng · tinh gọn điều hướng · Tiến bậc 1 màn · Trang phục gộp
#  Skin · nhóm màu tiền tệ · Nhật ký truyện · SFX 5 tiếng + rung · MASTER_CATALOG)
#  python3 tests/t_v30b.py <html tuyệt đối> [thư mục ảnh]     (ảnh: sanh.png · kho.png · …)
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE + '/..'
sys.path.insert(0, ROOT + '/audit_v26c/tools')
from boot import boot
from playwright.sync_api import sync_playwright
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
if OUT: os.makedirs(OUT, exist_ok=True)
R = []
def ok(name, cond, detail=''):
    R.append((name, bool(cond), detail)); print(('ĐẠT ' if cond else 'TRƯỢT ') + name + ('  · ' + json.dumps(detail, ensure_ascii=False)[:300] if detail != '' else ''), flush=True)
PREP = "()=>{document.getElementById('tutorial392')?.remove();try{Ch9.open=()=>true}catch{};const q=document.getElementById('q307');if(q)q.classList.remove('open');}"
LOB = "()=>{try{document.querySelectorAll('.m63:not([hidden])').forEach(m=>m.hidden=true)}catch{};try{L9309.close&&L9309.close()}catch{};try{const h=document.getElementById('hub9');if(h)h.hidden=true}catch{};mode='menu';Lobby.show();try{Nav74.tab('home')}catch{}}"
VIS = "(s)=>{const e=document.querySelector(s);if(!e)return false;const r=e.getBoundingClientRect(),c=getComputedStyle(e);return !e.hidden&&c.display!=='none'&&c.visibility!=='hidden'&&r.width>2&&r.height>2;}"
def shot(pg, name):
    if OUT:
        pg.evaluate("()=>{const q=document.getElementById('q307');if(q&&q.classList.contains('open')){const b=q.querySelector('button');if(b)b.click();q.classList.remove('open');}}"); pg.wait_for_timeout(300)
        pg.screenshot(path=OUT + '/' + name + '.png')
def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--allow-file-access-from-files', '--autoplay-policy=no-user-gesture-required'])
        pg = br.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        boot(pg, H); pg.goto('file://' + H + '?nopop'); pg.wait_for_timeout(6500); pg.evaluate(PREP)
        st = pg.evaluate("()=>({v:!!window.V30B,img:Object.keys(window.V30B_IMG||{}).length})")
        ok('0 · mô-đun V30B + 9 ảnh V30B_IMG', st['v'] and st['img'] == 9, st)
        # ---------- 1 · Sảnh ----------
        pg.evaluate(LOB); pg.wait_for_timeout(2500)
        L = pg.evaluate("""()=>{const R=document.getElementById('lob30');const bs=[...R.querySelectorAll('[role=button]')].filter(b=>b.offsetParent!==null||getComputedStyle(b).position==='absolute');
          const out=[];for(const b of R.querySelectorAll('[data-l30]')){const r=b.getBoundingClientRect();if(r.width<2)continue;if(r.left<-1||r.right>391||r.top<-1||r.bottom>845)out.push([b.dataset.l30,Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)]);}
          const st=getComputedStyle(document.querySelector('#hgr41 .h1-stage'),'::before');const cv=document.querySelector('#hgr41 .h1-stage canvas').getBoundingClientRect();
          const top=[...R.querySelectorAll('.t30 .tv30 b')].map(b=>b.textContent),hd=['en','cr','dm'].map(k=>{const v=document.querySelector('#hdr9 [data-v='+k+']');return v?v.textContent:''});
          const tt=document.getElementById('tt84'),ttr=tt&&tt.getBoundingClientRect();
          return {on:document.documentElement.classList.contains('lob30')&&!R.hidden,deck:R.querySelectorAll('.dk30b').length,dock:R.querySelectorAll('.dc30').length,ld:R.querySelectorAll('.ld30b').length,out,before:st.display+'|'+st.content,cv:[cv.top,cv.height],top,hd,tt:ttr?[Math.round(ttr.left),Math.round(ttr.right)]:null,
            bg:window.V30B.cnt().bgDraw}}""")
        shot(pg, 'sanh')
        ok('1a · Sảnh cơ khí: #lob30 hiện, bệ 6 nút + 4 ô trái + 2 ô phải + BỘ 1–3 / LƯU', L['on'] and L['deck'] == 6 and L['dock'] == 6 and L['ld'] == 4, {k: L[k] for k in ('on', 'deck', 'dock', 'ld')})
        ok('1b · không nút nào tràn ra ngoài màn 390×844', not L['out'], L['out'])
        ok('1c · nền Hangar vẽ trên sân khấu, canvas phủ kín từ đỉnh màn, bỏ nhãn "XƯỞNG"', L['bg'] > 0 and L['cv'][0] <= 0 and L['cv'][1] >= 840 and (L['before'].startswith('none')), {'bg': L['bg'], 'cv': L['cv'], 'before': L['before']})
        ok('1d · thanh tài nguyên đỉnh khớp số Thể lực · Hợp kim · Kim cương', L['top'] == L['hd'] and all(L['top']), [L['top'], L['hd']])
        ok('1e · dòng danh hiệu #tt84 nằm trong màn', (L['tt'] is None) or (L['tt'][0] >= 0 and L['tt'][1] <= 390), L['tt'])
        D = pg.evaluate("async()=>{const sc=document.querySelector('#hgr41 .h1-stage canvas');return {stage:[sc.width,Math.round(sc.getBoundingClientRect().width)],game:canvas.width,rs:window.LOBRS30||0,drop:V30B.cnt().rsDrop||0,ship:await new Promise(r=>{const i=new Image();i.onload=()=>r(i.naturalWidth);i.onerror=()=>r(-1);i.src=SHIP118['0'].tim;})}}")
        ok('1f · Sảnh nét: canvas sân khấu theo DPR (×2), khung trận chép theo mức tự hạ 2,0 → 1,6 → 1,3 → 1,0 (FPS), ảnh chiến cơ ≥ 320 px', D['stage'][0] >= D['stage'][1] * 2 - 2 and D['game'] >= 480 * 0.99 and D['ship'] >= 320, D)
        # ---------- 2 · Điều hướng: mỗi nút Sảnh mở đúng chỗ ----------
        nav = {}
        def tapl(k, check, wait=1200):
            pg.evaluate(LOB); pg.wait_for_timeout(900)
            pg.evaluate("(k)=>document.querySelector('#lob30 [data-l30=\"'+k+'\"]').click()", k); pg.wait_for_timeout(wait)
            r = pg.evaluate(check); nav[k] = r; return r
        tapl('go:mis', "()=>{const h=document.getElementById('hub9');return !!h&&!h.hidden}")
        pl = tapl('go:pl', "()=>{const h=document.getElementById('hub9');const t=h?[...h.querySelectorAll('button,[data-h9t]')].map(b=>b.textContent.trim()):[];const np=document.getElementById('nav74p');return {open:!!h&&!h.hidden,tabs:t.slice(0,8),gifts:!!np&&!np.hidden&&np.querySelector('[data-go74=\"g_nb\"]')!==null}}")
        sh = tapl('go:shop', "()=>{const h=document.getElementById('hub9');const t=h?[...h.querySelectorAll('[data-h9t],button')].map(b=>b.textContent.trim()).filter(Boolean):[];return {open:!!h&&!h.hidden,tabs:t.slice(0,6)}}")
        tapl('go:kho', "()=>document.documentElement.classList.contains('kho30')", 1800)
        tapl('go:camp', "()=>{const c=document.getElementById('cmap');return !!c&&!c.hidden&&getComputedStyle(c).display!=='none'}", 1800)
        tapl('go:sys', "()=>!!document.querySelector('#nav74p:not([hidden]),.m63:not([hidden])')")
        ok('2a · NHIỆM VỤ / PHÚC LỢI / CỬA HÀNG mở thanh tab nổi', nav['go:mis'] and pl['open'] and sh['open'], {'pl': pl, 'shop': sh})
        ok('2b · PHÚC LỢI không còn trang trung tâm "QUÀ" (Quà 7 ngày · Thẻ tháng là tab thẳng)', (not pl['gifts']) and any('7 NGÀY' in t for t in pl['tabs']), pl['tabs'])
        ok('2c · KHO ĐỒ → Kho 4 tầng · CHIẾN DỊCH → Bản đồ · HỆ THỐNG mở', nav['go:kho'] and nav['go:camp'] and nav['go:sys'], {k: nav[k] for k in ('go:kho', 'go:camp', 'go:sys')})
        # ---------- 3 · Kho 4 tầng ----------
        pg.evaluate(LOB); pg.wait_for_timeout(800); pg.evaluate("()=>{try{Nav74.tab('equip')}catch{}}"); pg.wait_for_timeout(2500)
        K = pg.evaluate("""()=>{const q=s=>document.querySelector(s),R=e=>{if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]};
          const sc=q('#hub40 .c9sc'),ar=q('#hub40 .ar9.r'),bar=q('#k30bar');const ov=(a,b)=>a&&b&&a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3];
          const li=[...document.querySelectorAll('#hub40 .u1st ul.k30 li')].map(l=>[l.textContent.replace(/\\s+/g,' ').trim(),Math.round(l.getBoundingClientRect().height)]);
          const dupMax=[...document.querySelectorAll('#hub40 .hb-doll.d9 i.c9e')].filter(e=>getComputedStyle(e).display!=='none'&&e.closest('*:has(> em.pl22)')).length;
          const hd=q('header');return {on:document.documentElement.classList.contains('kho30'),bar:!!bar&&!bar.hidden,hdr9:q('#hdr9')?getComputedStyle(q('#hdr9')).display:'',sc:R(sc),scN:sc?sc.children.length:0,ar:R(ar),ov:ov(R(sc),R(ar)),li,dupMax,header:hd?getComputedStyle(hd).visibility:''}}""")
        shot(pg, 'kho')
        ok('3a · Kho: thanh tài nguyên đỉnh thay #hdr9, header game ẩn', K['on'] and K['bar'] and K['hdr9'] == 'none' and K['header'] == 'hidden', {k: K[k] for k in ('on', 'bar', 'hdr9', 'header')})
        ok('3b · 4 dòng chỉ số 1 hàng (Lực chiến · Tấn công · Máu · Giáp/Khiên)', len(K['li']) == 4 and all(h <= 42 for _, h in K['li']) and all(h <= 16 for _, h in K['li'][1:]), K['li'])
        ok('3c · cột lối tắt (Phi công · VKTT · Chiến Thần · Xưởng SSS · Đá khảm) bên phải, không đè mũi tên ›', K['scN'] >= 5 and K['sc'] and K['sc'][2] <= 390 and not K['ov'], {'sc': K['sc'], 'ar': K['ar']})
        ok('3d · ô trang bị không còn chữ MAX trùng 2 lớp', K['dupMax'] == 0, K['dupMax'])
        # ---------- 4 · Tiến bậc 1 màn ----------
        T = pg.evaluate("""async()=>{let r={};try{Evo82.open('craft',0);}catch(e){r.e=String(e)}await new Promise(z=>setTimeout(z,900));const n=document.getElementById('nc307');
          r.nc=!!n&&!n.hidden;try{r.mode=NC307.mode()}catch{}r.kbs=!!(n&&n.querySelector('.kbs30'));r.evo=!!document.querySelector('#ev82:not([hidden]),.ev82:not([hidden])');r.cnt=V30B.cnt().evo;return r}""")
        shot(pg, 'tienbac')
        ok('4 · mọi cửa Tiến bậc cũ (Evo82) → màn Cường hóa · TIẾN BẬC (nc307) + nút Kho bản sao', T.get('nc') and T.get('mode') == 'adv' and T.get('kbs') and T.get('cnt', 0) >= 1, T)
        pg.evaluate("()=>{try{NC307.close&&NC307.close()}catch{};const n=document.getElementById('nc307');if(n)n.hidden=true;}")
        # ---------- 5 · Trang phục gộp Skin ----------
        S = pg.evaluate("""async()=>{try{L8309.open()}catch(e){return {e:String(e)}}await new Promise(z=>setTimeout(z,900));const tabs=[...document.querySelectorAll('.sk8 .tb8 button,.sk8 [data-t8]')].map(b=>b.textContent.trim());
          const ins=!!document.querySelector('.sk8 .m63.sk69.in30');return {tabs,ins,arm:!!(L8309.wear&&L8309.wear('arm'))}}""")
        shot(pg, 'trangphuc')
        ok('5 · Trang phục 1 màn: tab Chiến cơ nhúng MÀU THÂN (Tủ skin cũ) + ô Giáp (màu khiên)', S.get('ins') and S.get('arm'), S)
        pg.evaluate("()=>{try{L8309.close()}catch{};document.querySelectorAll('.m63:not([hidden])').forEach(m=>m.hidden=true)}")
        # ---------- 6 · Nhật ký truyện mở theo tiến độ ải ----------
        J = pg.evaluate("""async()=>{try{Story80.journal()}catch(e){return {e:String(e)}}await new Promise(z=>setTimeout(z,600));const rows=[...document.querySelectorAll('.jr80r')];return {n:rows.length,lk:rows.filter(r=>r.classList.contains('lk')).length}}""")
        shot(pg, 'nhatky')
        ok('6 · Nhật ký truyện: tài khoản đã qua ải 200 → 30/30 đoạn mở', J.get('n') == 30 and J.get('lk') == 0, J)
        pg.evaluate("()=>{const j=document.getElementById('jr80');if(j)j.remove();document.querySelectorAll('.m63:not([hidden])').forEach(m=>m.hidden=true)}")
        # ---------- 7 · Nhóm màu tiền tệ (Túi · Tài nguyên) ----------
        C = pg.evaluate("""async()=>{try{KHO307.bagRes()}catch(e){return {e:String(e)}}await new Promise(z=>setTimeout(z,900));const bad=document.querySelectorAll('#k307 .k307-row.cg30:not(.k307-res)').length;const g=[...document.querySelectorAll('#k307 .cg30')].map(e=>e.dataset.cg30);const u={};for(const x of g)u[x]=(u[x]||0)+1;return {n:g.length,u,bad}}""")
        shot(pg, 'tainguyen')
        ok('7 · Tài nguyên tô theo 4 nhóm (Kinh tế · Cường hóa · Hợp thể · VKTT/Phi công)', C.get('n', 0) >= 4 and len(C.get('u', {})) >= 3 and C.get('bad', 1) == 0, C)
        pg.evaluate("()=>{const k=document.getElementById('k307');if(k)k.hidden=true}")
        # THÁM HIỂM để cuối vì hộp của nó không thuộc .m63
        EXP=tapl('go:exp', "()=>!!document.querySelector('.m63:not([hidden]),#u3ex:not([hidden]),[class*=u3]:not([hidden]) .u3x, .u3v23:not([hidden])')||document.body.innerText.includes('THÁM HIỂM')")
        ok('2d · THÁM HIỂM mở hộp Thám hiểm Tinh tế', EXP, EXP)
        # ---------- 8 · MASTER_CATALOG ----------
        M = pg.evaluate("()=>{const C=window.MASTER_CATALOG;return {c:C.count,n14:NC14,nct:NCT,src:!!C.src('tau1_dan_tim'),set6:(C.sets.find(s=>/U Linh/.test(s.ten||''))||{}).ten||''}}")
        ok('8 · MASTER_CATALOG: đủ chiến cơ / Chiến Thần / Bộ + tra ảnh 1 chỗ', M['c']['ships'] == M['n14'] and M['c']['ct'] == M['nct'] and M['c']['sets'] >= 8 and M['src'], M)
        # ---------- 9 · SFX 5 tiếng + rung trong trận ----------
        pg.mouse.click(195, 420); pg.wait_for_timeout(300)
        A = pg.evaluate("""async()=>{let vib=0;try{const o=Audio393.vibrate;Audio393.vibrate=function(p){vib++;try{return o.apply(this,arguments)}catch{}};}catch{}
          try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value='40';Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;
          await new Promise(z=>setTimeout(z,1500));let ac=null;try{ac=Audio393.ctx?Audio393.ctx():audio}catch{try{ac=audio}catch{}}try{ac&&ac.resume&&await ac.resume()}catch{}
          try{sound=true}catch{};const c0=V30B.cnt();window.SND24=false;const t=[V30B.SFX.spark(),V30B.SFX.lock(),V30B.SFX.siren(),V30B.SFX.pick(),V30B.SFX.boom()];
          try{superCharge=1;activateSuper()}catch{};await new Promise(z=>setTimeout(z,600));try{startBoss()}catch{};await new Promise(z=>setTimeout(z,2500));
          const c1=V30B.cnt();delete window.SND24;return {state:ac?ac.state:'none',t,vib,c0,c1,mode,cw:canvas.width,rs:window.LOBRS30||0}}""")
        ok('9a · 5 tiếng SFX phát được khi âm thanh chạy (tia lửa · khóa khớp · còi · nhặt · nổ)', A['state'] != 'running' or all(A['t']), {'state': A['state'], 't': A['t']})
        ok('9b · rung khi vào Bạo Tẩu (Audio393.vibrate)', A['vib'] >= 1 or A['c1'].get('vib', 0) > A['c0'].get('vib', 0), {'vib': A['vib'], 'cvib': A['c1'].get('vib')})
        ok('9c · vào trận trả độ nét khung trận về mức trận (không giữ ×2,4 của Sảnh)', A['rs'] == 0 and A['cw'] <= 480 * 1.6, {'cw': A['cw'], 'rs': A['rs']})
        shot(pg, 'tran')
        ok('10 · 0 lỗi JS', not errs, errs[:4])
        br.close()
    n = sum(1 for r in R if r[1]); print('KẾT QUẢ %d/%d' % (n, len(R)))
    if OUT: json.dump(R, open(OUT + '/t_v30b.json', 'w'), ensure_ascii=False, indent=1)
main()
