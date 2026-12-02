# V3.0-A · kiểm chứng Chặng 1 Bản vẽ Tổng.
#  python3 tests/t_v30a.py <html mới> [html cũ để so (85444e8)]      SANG=1: chạy thêm lưới đạn 8 Bộ (≈ 12 phút)
#  Mục: (1) 0 chữ / cơ chế Graze · (2) boss vào vị trí + nhận sát thương ≤ 3,5 s · (3) độ sáng đạn 8 Bộ (SANG=1) · (4) hitbox vẽ r = 3,0 khớp va chạm r_đạn + 3,0
#       · (5) bảng Trước → Sau: MB, số lớp bọc VisualFX.draw / SuperGame.drawShip / SSSGame.draw, lệnh stroke / arc / fillRect mỗi khung
#       · thêm: 0 lỗi JS, atlas nạp, 0 canvas mới trong trận (atlas), khiên / Lôi Cầu vẽ bằng atlas, tàu 14 cỡ mới, chữ trên màn không có Graze
import sys, os, re, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE + '/..'
sys.path.insert(0, ROOT + '/audit_v26c/tools')
from boot import boot
from playwright.sync_api import sync_playwright
H = sys.argv[1]; OLD = sys.argv[2] if len(sys.argv) > 2 else None
R = []; INFO = {}
def ok(name, cond, detail=''):
    R.append((name, bool(cond), detail)); print(('ĐẠT ' if cond else 'TRƯỢT ') + name + ('  · ' + str(detail) if detail else ''), flush=True)
WORD = re.compile(r'Graze|GRAZE|[Ss]ượt đạn|SƯỢT ĐẠN|[Ll]ách sát|LÁCH SÁT|[Ll]ướt [Đđ]ạn')
def static_graze(path):
    h = open(path, encoding='utf-8').read(); h = re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+', 'D', h)
    lits = re.findall(r"'(?:\\.|[^'\\\n])*'|\"(?:\\.|[^\"\\\n])*\"|`(?:\\.|[^`\\])*`", h)
    vis = [t for t in lits if WORD.search(t) and re.search(r'[^\x00-\x7f]', t) and not re.match(r'^[\'"`]\^?[A-Z_]+[\'"`]$', t)]
    # bỏ biểu thức chính quy kiểu /Phản Xạ|Graze|Sượt/ (không phải chữ hiển thị) và khối chú thích
    vis = [t for t in vis if not re.search(r'\|Graze\||/\^GRAZE/', t)]
    com = len(re.findall(r'//[^\n]*(?:Graze|[Ss]ượt đạn|[Ll]ách sát)', h))
    return vis, com, len(h.encode()) / 1e6
START = "(a)=>{const [st,ship]=a;try{if(ship)Loadout.setShip(ship[0],ship[1])}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;const q=document.getElementById('q307');if(q)q.style.display='none';}"
BOSS = r"""()=>new Promise(res=>{const w0=performance.now();let g0=null,tIn=null,tDmg=null;const of=Feedback31.damage;Feedback31.damage=function(e,a){try{if(tDmg==null&&g0!=null&&(e===boss||(e&&e.bossPart))&&a>0)tDmg=time-g0;}catch{}return of.apply(this,arguments);};try{startBoss()}catch(e){}g0=time;
 const K=()=>{try{invuln=999;if(boss&&!boss.dead){if(boss.entered76&&tIn==null)tIn=time-g0;if(boss.entered76&&!boss.__a30){boss.__a30=1;boss.max*=40;boss.hp=boss.max;if(boss.coreMax){boss.coreMax*=40;boss.coreHp=boss.coreMax;}for(const q of boss.parts||[]){q.max*=40;q.hp=q.max;}}}}catch{}
  if((tIn!=null&&tDmg!=null)||performance.now()-w0>30000){Feedback31.damage=of;res({tIn,tDmg,gt:time-g0,mode});return;}requestAnimationFrame(K);};requestAnimationFrame(K);})"""
DEPTH = r"""async()=>{Error.stackTraceLimit=400;const best={};const P=ctx,os=P.save;let n=0;
 P.save=function(){if(n++<3000){const st=new Error().stack;for(const k of ['VisualFX.draw','SSSGame.draw','SuperGame.drawShip']){const c=st.split('\n').filter(l=>l.includes('at '+k+' ')).length;if(c>(best[k]||0))best[k]=c;}}return os.apply(this,arguments);};
 await new Promise(r=>setTimeout(r,1800));P.save=os;return best;}"""
COUNT = r"""async()=>{const C=ctx,M=['stroke','arc','fillRect','drawImage','createRadialGradient','createLinearGradient'],own={},cnt={};for(const k of M){own[k]=Object.prototype.hasOwnProperty.call(C,k)?C[k]:undefined;const o=C[k];cnt[k]=0;C[k]=function(){cnt[k]++;return o.apply(this,arguments);};}
 const t0=performance.now();let fr=0;await new Promise(r=>{const F=()=>{fr++;if(performance.now()-t0<2500)requestAnimationFrame(F);else r();};requestAnimationFrame(F);});
 for(const k of M){if(own[k]!==undefined)C[k]=own[k];else delete C[k];}const o={fr};for(const k of M)o[k]=+(cnt[k]/fr).toFixed(1);return o;}"""
def measure(path, tag):
    out = {}
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = br.new_page(viewport={'width': 390, 'height': 844}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        boot(pg, path)
        for name, ship, bs, sup in [('ct8_robot_boss', ['ct', 7], 1, 1), ('tau1_boss', ['craft', 0], 1, 0)]:
            pg.goto('file://' + path + '?nopop'); pg.wait_for_timeout(6000)
            pg.evaluate(START, [40, ship]); pg.wait_for_timeout(2500)
            b = pg.evaluate(BOSS) if bs else None
            if sup: pg.evaluate("()=>{try{superCharge=1;activateSuper()}catch{};invuln=999}"); pg.wait_for_timeout(1500)
            out[name] = {'boss': b, 'depth': pg.evaluate(DEPTH), 'per_frame': pg.evaluate(COUNT)}
            print(tag, name, out[name], flush=True)
        out['errs'] = errs[:5]
        br.close()
    return out
def main():
    vis, com, mb = static_graze(H)
    ok('1a · không còn chữ hiển thị Graze / sượt đạn / lách sát đạn', not vis, (len(vis), [v[:60] for v in vis[:3]]))
    ok('1b · chú thích trong bản dựng không còn Graze', com == 0, com)
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = br.new_page(viewport={'width': 390, 'height': 844}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        boot(pg, H); pg.goto('file://' + H + '?nopop'); pg.wait_for_timeout(6500)
        st = pg.evaluate("()=>({v30:!!window.V30A,at:!!(window.V30A&&V30A.atlas()),cache:window.V30A?V30A.cache():0,n14:Object.keys(SHIP118['13']||{}).length})")
        ok('0a · atlas VFX nạp + dựng sẵn bản nhuộm ngoài trận', st['v30'] and st['at'] and st['cache'] >= 40, st)
        # tàu 14 cỡ: đo bbox alpha trong ảnh 256
        b14 = pg.evaluate("""async()=>{const o={};for(const t of ['thuong','luc','lam','tim','tim5','ss']){const i=new Image();i.src=SHIP118['13'][t];await i.decode().catch(()=>{});const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;const g=c.getContext('2d');g.drawImage(i,0,0);const d=g.getImageData(0,0,c.width,c.height).data;let x0=1e9,x1=-1,y0=1e9,y1=-1;for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++){if(d[(y*c.width+x)*4+3]>40){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}}o[t]=Math.round(Math.sqrt((x1-x0)*(y1-y0))/c.width*512);}return o;}""")
        seq = [b14[t] for t in ['thuong', 'luc', 'lam', 'tim', 'tim5', 'ss']]
        ok('0b · tàu 14 thân Thường/Lục/Lam/Tím ngang cỡ đội (√(rộng×cao) ≥ 330 / 330 / 400 / 440 trên khung 512) và to dần tới SS', seq[0] >= 330 and seq[1] >= 330 and seq[2] >= 400 and seq[3] >= 440 and all(seq[k] <= seq[k + 1] + 8 for k in range(5)), b14)
        # Graze runtime: hàm gốc không kích hoạt; nhịp hạ địch chạy qua chuỗi cũ
        pg.evaluate(START, [12, ['craft', 0]]); pg.wait_for_timeout(5000)
        g = pg.evaluate("()=>{const a=Combat26.state().grazes;const r=Combat26.graze({x:player.x+12,y:player.y,r:4,vx:0,vy:100},12);return {a,b:Combat26.state().grazes,r:!!r,k30:window.__k30n|0,pend:window.V30A.queue(),ncv:window.V30A.ncv()}}")
        ok('1c · sượt đạn không còn kích hoạt (hàm gốc trả false, bộ đếm đứng yên)', not g['r'] and g['a'] == g['b'], g)
        pg.wait_for_timeout(4000)
        k = pg.evaluate("()=>({k30:window.__k30n|0,ncv:window.V30A.ncv()})")
        ok('1d · nhịp "hạ địch" thay thế có chạy (đếm quái thường bị hạ)', k['k30'] > 0, k)
        ok('0c · 0 canvas nhuộm mới tạo trong trận (atlas)', k['ncv'] == g['ncv'], (g['ncv'], k['ncv']))
        # hitbox: chấm vẽ r = 3,0 tại tâm tàu; đạn cách r+3,0+0,4 không trúng, r+3,0−0,4 trúng
        hb = pg.evaluate(r"""()=>new Promise(res=>{const C=ctx,o=C.arc;let rr=[];C.arc=function(x,y,r){rr.push(+r.toFixed(2));return o.apply(this,arguments);};
          const oc=Render27.core;Render27.core=function(){rr=[];const v=oc.apply(this,arguments);Render27.core=oc;C.arc=o;
           const hit=d=>{try{enemies.length=0;bullets.length=0;beams.length=0;bulletShieldTime=0;shield=0;}catch{};invuln=0;let n=0;const od=window.damage;window.damage=damage=function(src){if(src==='bullet')n++;return od.apply(this,arguments);};const b={x:player.x+d,y:player.y,vx:0,vy:0,r:4,age:1,type:'orb'};bullets.push(b);return new Promise(r=>setTimeout(()=>{window.damage=damage=od;bullets.length=0;invuln=999;r(n>0);},90));};
           (async()=>{let a=0,b=0;for(let k=0;k<6;k++){if(await hit(4+3+.6))a++;if(await hit(4+3-.6))b++;}res({arcs:rr,out:a>0,in:b>0,nOut:a,nIn:b});})();return v;};})""")
        ok('4 · hitbox vẽ r = 3,0 và va chạm r_đạn + 3,0 (ngoài 0,6 px không trúng, trong 0,6 px trúng)', 3 in hb['arcs'] and (not hb['out']) and hb['in'], hb)
        # boss vào vị trí + nhận sát thương
        pg.goto('file://' + H + '?nopop'); pg.wait_for_timeout(6000); pg.evaluate(START, [40, ['craft', 0]]); pg.wait_for_timeout(2500)
        b = pg.evaluate(BOSS)
        ok('2 · boss vào vị trí và nhận sát thương ≤ 3,5 s (đồng hồ trận, từ lúc gọi boss)', b['tIn'] is not None and b['tDmg'] is not None and b['tIn'] <= 3.5 and b['tDmg'] <= 3.5, b)
        INFO['boss'] = b
        # khiên + Lôi Cầu vẽ bằng atlas (đếm drawImage từ ảnh nhuộm của v30a)
        sh = pg.evaluate("""()=>new Promise(res=>{try{bulletShieldTime=5;shield=Math.max(shield,1);}catch{};const C=ctx,o=C.drawImage;let n=0;const set=new Set();C.drawImage=function(im){if(im&&im.width&&(im.width===256||im.width===128)&&!im.src)n++;return o.apply(this,arguments);};setTimeout(()=>{C.drawImage=o;res({n});},700);})""")
        ok('khiên: vẽ sprite atlas (vòng rỗng + lục giác) khi có khiên', sh['n'] > 10, sh)
        # chữ trên màn: quét DOM vài màn
        txt = pg.evaluate("async()=>{const W=t=>new Promise(r=>setTimeout(r,t));let bad=[];const scan=()=>{const t=document.body.innerText||'';const m=t.match(/Graze|GRAZE|[Ss]ượt đạn|[Ll]ách sát/g);if(m)bad.push(...m);};mode='menu';try{Lobby.show()}catch{};await W(800);scan();try{Pilot67.open()}catch{};await W(900);scan();try{Nav74.F.stones.go()}catch{};await W(900);scan();try{Nav74.F.challenge.go()}catch{};await W(900);scan();return bad;}")
        ok('1e · chữ trên màn (Sảnh, Phi công, Đá khảm, Thử thách) không có Graze / sượt đạn', not txt, txt[:5])
        ok('0d · 0 lỗi JS', not errs, errs[:3])
        br.close()
    # bảng Trước → Sau
    new = measure(H, 'SAU'); INFO['sau'] = new; INFO['sau']['mb'] = round(os.path.getsize(H) / 1e6, 2)
    if OLD:
        old = measure(OLD, 'TRƯỚC'); INFO['truoc'] = old; INFO['truoc']['mb'] = round(os.path.getsize(OLD) / 1e6, 2)
        d0 = old['ct8_robot_boss']['depth'].get('VisualFX.draw', 0); d1 = new['ct8_robot_boss']['depth'].get('VisualFX.draw', 0)
        ok('5a · số lớp bọc VisualFX.draw giảm', d1 < d0, (d0, d1))
        ok('5b · dung lượng HTML giảm', INFO['sau']['mb'] < INFO['truoc']['mb'], (INFO['truoc']['mb'], INFO['sau']['mb']))
    if os.environ.get('SANG') == '1':
        out = '/tmp/t_v30a_dan'; subprocess.run(['python3', ROOT + '/audit_v26c/tools/cap_tran26c.py', os.path.abspath(H), out], env=dict(os.environ, ONLY='dan'), check=False)
        subprocess.run(['python3', ROOT + '/audit_v26c/tools/do_sang26c.py', out, out + '/sang.json'], check=False)
        S = json.load(open(out + '/sang.json')); INFO['sang'] = S
        bad = {k: v for k, v in S.items() if not (4.0 <= v['L>=200%'] <= 8.5 and v['clip%'] <= 2.0)}
        ok('3 · đạn 8 Bộ × 2: L≥200 trong 4,0–8,5 %, trắng cháy ≤ 2,0 %', not bad, bad)
    json.dump({'kq': R, 'info': INFO}, open('/tmp/t_v30a.json', 'w'), ensure_ascii=False, indent=1)
    n = sum(1 for r in R if r[1]); print('\nKẾT QUẢ t_v30a: %d/%d' % (n, len(R)))
main()
