# V2.6-C · TỔNG KIỂM KÊ · Phần C: lệnh vẽ canvas trong trận quy về MÔ-ĐUN (script id) qua ngăn xếp,
#  + danh sách lớp bọc VisualFX.draw thực tế (thứ tự ngoài → trong). Không sửa logic game.
#  python3 audit_v26c/tools/do_ve26c.py <html tuyệt đối> <ra.json>
import sys, json, re, bisect, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boot import boot
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]
src = open(H, encoding='utf-8').read()
ls = [0]
for m in re.finditer('\n', src): ls.append(m.end())
blocks = [(m.start(3), m.end(3), (re.search(r'id="([^"]+)"', m.group(2)) or [None, '(không id)'])[1]) for m in re.finditer(r'<(script|style)([^>]*)>(.*?)</\1>', src, re.S)]
starts = [b[0] for b in blocks]
def blk(line, col):
    off = ls[line - 1] + col - 1; i = bisect.bisect_right(starts, off) - 1
    return blocks[i][2] if i >= 0 and off <= blocks[i][1] else '?'
JS = r"""async(ms)=>{Error.stackTraceLimit=200;const C=ctx,M=['drawImage','fill','stroke','arc','fillRect','fillText','strokeText','createRadialGradient','createLinearGradient','ellipse','lineTo','quadraticCurveTo','bezierCurveTo','putImageData','getImageData'];const keep={};const own={};for(const k of M)if(Object.prototype.hasOwnProperty.call(C,k))own[k]=C[k];const ownS=Object.prototype.hasOwnProperty.call(C,'save');const recs={};let vfx=null;
 const re=/:(\d+):(\d+)\)?$/;
 for(const k of M){const o=C[k];keep[k]=o;C[k]=function(){try{{const st=new Error().stack.split('\n');const fs=[];for(let i=2;i<st.length&&fs.length<4;i++){const m=st[i].match(re);if(m&&!st[i].includes('<anonymous>')&&!/at (safe\w+|S\.\w+|perf\w*) /.test(st[i]))fs.push(m[1]+':'+m[2]);}const f=fs.join(',');const inV=st.some(l=>l.includes('VisualFX.draw'));const key=k+'|'+f+'|'+(inV?1:0);recs[key]=(recs[key]||0)+1;}}catch{}return o.apply(this,arguments);};}
 const vd=VisualFX.draw;const os=C.save;C.save=function(){if(!vfx){const st=new Error().stack.split('\n');if(st.filter(l=>l.includes('VisualFX.draw')).length>5){vfx=st.filter(l=>l.includes('VisualFX.draw')).map(l=>{const m=l.match(re);return m?m[1]+':'+m[2]:'?'});}}return os.apply(this,arguments);};
 const t0=performance.now();let fr=0;await new Promise(r=>{const F=()=>{fr++;if(performance.now()-t0<ms)requestAnimationFrame(F);else r();};requestAnimationFrame(F);});
 for(const k of M){if(Object.prototype.hasOwnProperty.call(own,k))C[k]=own[k];else delete C[k];}if(ownS)C.save=os;else delete C.save;return {recs,vfx,fr};}"""
SCN = [
 ('dot_thuong_bt', None, 12, False, True),
 ('boss', None, 40, True, False),
 ('ct_robot_boss', 5, 40, True, True),
]
out = {}
WRAP = set(os.environ.get('WRAP', 'perf88,perf24-js,perf94,safe-canvas').split(','))
with sync_playwright() as p:
    for name, ct, st, bs, sup in SCN:
        br = p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = br.new_page(viewport={'width': 390, 'height': 844}); boot(pg, H)
        pg.evaluate("(a)=>{const [ct,st]=a;if(ct!=null)try{Fusion.select('sss:'+ct)}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}", [ct, st])
        pg.wait_for_timeout(2500)
        if bs: pg.evaluate("()=>{try{startBoss()}catch(e){}invuln=999;const K=()=>{try{if(boss&&boss.hp<boss.max*.55)boss.hp=boss.max;}catch{}requestAnimationFrame(K);};requestAnimationFrame(K);}"); pg.wait_for_timeout(6000)
        if sup: pg.evaluate("()=>{try{superCharge=1;activateSuper()}catch{};invuln=999}"); pg.wait_for_timeout(1500)
        r = pg.evaluate(JS, 2000)
        agg = {}
        for k, v in r['recs'].items():
            meth, f, inv = k.split('|'); mod = '?'
            for fr in (f.split(',') if f else []):
                a, b = fr.split(':'); mod = blk(int(a), int(b))
                if mod not in WRAP: break
            d = agg.setdefault(mod, {}); d[meth] = d.get(meth, 0) + v; d['_inVFX'] = d.get('_inVFX', 0) + (v if inv == '1' else 0)
        vf = []
        for f in (r['vfx'] or []):
            if f == '?': vf.append('?'); continue
            a, b = f.split(':'); vf.append(blk(int(a), int(b)))
        out[name] = {'frames': r['fr'], 'mods': agg, 'vfx_chain': vf}
        print(name, r['fr'], 'khung; lớp VisualFX.draw', len(vf), flush=True)
        br.close()
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
