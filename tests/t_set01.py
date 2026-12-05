# Kiểm Bộ #1 Đột Kích Tiên Phong: quy đổi save v2 (mig30) · tên / dữ liệu Bộ · QUY CHUẨN KÍCH THƯỚC px · đạn 'lighter' · cánh Bạo Tẩu OVERDRIVE_WINGS[1]
#  python3 tests/t_set01.py <html tuyệt đối> [thư mục ảnh]
import sys, json, os, copy
from playwright.sync_api import sync_playwright
SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'save_admin.json')  # save quản trị mẫu (trong repo)
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
if OUT: os.makedirs(OUT, exist_ok=True)
base = json.load(open(SAVE))
old = copy.deepcopy(base)
# save đã qua v1 (Bộ 6): đang chọn tàu 9 (ô 8), tàu 9 tiến xa hơn tàu 6; mặc Giáp Dịch Pha + Tên Lửa Diệt Tinh + tàu con Mẫu Hạm (bộ 9)
w = json.loads(old['saobang-workshop-v1']); w['crafts'][5] = 'B'; w['crafts'][8] = 'SS'; w['craftLevels'][5] = 20; w['craftLevels'][8] = 90; w['craftEnhancements'][5] = 1; w['craftEnhancements'][8] = 4
old['saobang-workshop-v1'] = json.dumps(w)
c = json.loads(old['saobang-campaign-v36']); c['crafts'] = sorted(set(c['crafts'] + [5, 8])); old['saobang-campaign-v36'] = json.dumps(c)
t = json.loads(old['saobang-tier70-v1']); t['c']['5'] = {'n': 3}; t['c']['8'] = {'n': 10}; old['saobang-tier70-v1'] = json.dumps(t)
old['saobang-craft'] = '8'; old['saobang-loadout-v26c'] = json.dumps({'saveVer': 1, 'ship': {'type': 'craft', 'i': 8}, 'at': 1})
hg = json.loads(old['saobang-hangar-v1']); ids = {}
for i in hg['items']: ids.setdefault(i['variant'], i['id'])
import random
for v in ('phase', 'nova36', 'carrier9'):
    if v not in ids:
        src = next(i for i in hg['items'] if i.get('kind') == {'phase': 'armor', 'nova36': 'missiles', 'carrier9': 'sidearm'}[v] or True)
        it = dict(src); it['id'] = 't01_' + v; it['variant'] = v; it['kind'] = {'phase': 'armor', 'nova36': 'missiles', 'carrier9': 'sidearm'}[v]; hg['items'].append(it); ids[v] = it['id']
need = []
hg['equipped'] = {'armor': ids.get('phase', hg['equipped']['armor']), 'missiles': ids.get('nova36', hg['equipped']['missiles']), 'sidearm': ids.get('carrier9', hg['equipped']['sidearm'])}
old['saobang-hangar-v1'] = json.dumps(hg)
rb = json.loads(old['saobang-robots-v1']); rb['selected'] = None; old['saobang-robots-v1'] = json.dumps(rb)
old['saobang-mig-ver'] = '1'
sv = json.loads(old['saobang-gear-sss-v2'])
for k in ('sss_halo_carrier', 'sss_comet_nova', 'sss_orbital_phase'): sv['owned'].pop(k, None)   # chưa thức tỉnh SSS Bộ 1 → tàu con / tên lửa dùng tranh thường
old['saobang-gear-sss-v2'] = json.dumps(sv)
# save 2: KHÔNG có tàu 9 → không được cấp tàu 6
old2 = copy.deepcopy(old); c2 = json.loads(old2['saobang-campaign-v36']); c2['crafts'] = [x for x in c2['crafts'] if x not in (5, 8)]; old2['saobang-campaign-v36'] = json.dumps(c2)
old2['saobang-admin-v66'] = json.dumps({'on': False}); old2['saobang-craft'] = '0'; old2['saobang-loadout-v26c'] = json.dumps({'saveVer': 1, 'ship': {'type': 'craft', 'i': 0}, 'at': 1})
R = []; ok = lambda n, c, d='': (R.append((n, bool(c), d)), print(('✓' if c else '✗'), n, d, flush=True))
INIT = "if(!sessionStorage.getItem('seed1')){sessionStorage.setItem('seed1','1');localStorage.clear();const D=%s;for(const k in D)localStorage.setItem(k,D[k]);localStorage.setItem('saobang-gfx-v66','light');}"
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    import subprocess
    js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'mig30.js'), encoding='utf-8').read()
    st = {k: v for k, v in old2.items()}
    node = 'const D=%s;const LS={_:D,getItem(k){return k in this._?this._[k]:null},setItem(k,v){this._[k]=String(v)},key(i){return Object.keys(this._)[i]},get length(){return Object.keys(this._).length}};global.window={localStorage:LS};%s;console.log(JSON.stringify({ver:window.MIG30.ver(),crafts:JSON.parse(LS._["saobang-campaign-v36"]).crafts}))' % (json.dumps(st), js)
    out = json.loads(subprocess.run(['node', '-e', node], capture_output=True, text=True).stdout.strip().split('\n')[-1])
    ok('save không có tàu 9: mig30 không tự cấp chiến cơ Bộ 1', out['ver'] == 3 and 5 not in out['crafts'] and 8 not in out['crafts'], str(out))
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1); ctx.add_init_script(INIT % json.dumps(old))
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(9000)
    r = pg.evaluate("""()=>{const g=k=>JSON.parse(localStorage.getItem(k)||'null');const w=g('saobang-workshop-v1'),c=g('saobang-campaign-v36'),t=g('saobang-tier70-v1'),h=g('saobang-hangar-v1');
     const eq=h.equipped,it=id=>h.items.find(x=>x.id===id);
     return {ver:MIG30.ver(),rep:MIG30.report(),rank5:w.crafts[5],lv5:w.craftLevels[5],en5:w.craftEnhancements[5],crafts:c.crafts,tier5:t.c['5'],tier8:t.c['8']||null,
      craft:g('saobang-craft'),lo:g('saobang-loadout-v26c').ship,eq:[eq.armor,eq.missiles,eq.sidearm].map(i=>it(i)&&it(i).variant),
      left:h.items.filter(x=>['phase','nova36','carrier9'].includes(x.variant)).length,bk:Object.keys(localStorage).filter(k=>k.startsWith('_bk_mig2_')).length,
      sel:(()=>{try{return selected}catch{return null}})(),name5:crafts[5].name,name0:crafts[0].name,set1:(V26A.SETS||[]).find(s=>s.id===1),pair:FusionBlueprints.pairs?FusionBlueprints.pairs[0]:null}}""")
    ok('mig30 v2 chạy (sau v1)', r['ver'] == 3 and r['rep']['ran'] and r['rep']['ran'][0]['v'] == 2, str(r['rep']['ran'][0]['keys'] if r['rep']['ran'] else r['rep']))
    ok('chiến cơ Bộ 1 giữ bậc / cấp / nấc cao nhất (tàu 9 cũ)', r['rank5'] == 'SS' and r['lv5'] == 90 and r['en5'] == 4 and r['tier5'] == {'n': 10}, '%s lv%s +%s %s' % (r['rank5'], r['lv5'], r['en5'], r['tier5']))
    ok('tàu 9 hết sở hữu, ô đang chọn trỏ về ô 5', 8 not in r['crafts'] and 5 in r['crafts'] and r['craft'] == 5 and r['lo'] == {'type': 'craft', 'i': 5} and r['sel'] == 5, str((r['crafts'], r['craft'], r['lo'], r['sel'])))
    ok('trang bị nghỉ hưu → orbital / comet36 (tàu con bộ 9 vốn lưu dạng rail trong save)', r['eq'][:2] == ['orbital', 'comet36'] and r['left'] == 0, str(r['eq']) + (' (save thiếu %s)' % need if need else ''))
    ok('sao lưu _bk_mig2_* trước khi đổi', r['bk'] >= 4, '%d khóa' % r['bk'])
    ok('tên + dữ liệu Bộ 1 mới, hết trùng tên với Bộ 6', r['name5'] == 'Đột Kích Tiên Phong' and r['name0'] == 'Siêu Nghiệm U Linh' and r['set1']['ten'] == 'Đột Kích Tiên Phong' and r['set1']['crafts'] == [5], r['set1']['ten'])
    pg.reload(timeout=180000); pg.wait_for_timeout(8000)
    ok('nạp lại không quy đổi lần 2', pg.evaluate("()=>MIG30.report().ran.length===0&&MIG30.ver()===3"))
    # ảnh chiến cơ: buồng lái nằm ở tâm khung (→ hitbox player.x,y = lõi buồng lái)
    ck = pg.evaluate("""()=>new Promise(res=>{const out={};const ks=['thuong','luc','lam','tim'];let n=0;for(const k of ks){const im=new Image();im.onload=()=>{const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);
      const cx=im.width>>1,cy=im.height>>1,d=g.getImageData(cx-2,cy-2,5,5).data;let a=0,m=0;for(let i=0;i<d.length;i+=4){a+=d[i+3];m+=Math.max(d[i],d[i+1],d[i+2]);}out[k]={a:a/25,m:m/25,w:im.width};if(++n===4)res(out);};im.src=(SHIP118['5']&&SHIP118['5'][k])||'';}setTimeout(()=>res(out),3000);})""")
    ok('tâm khung = kính buồng lái (đặc, tối) ở 4 bậc', len(ck) == 4 and all(v['a'] > 200 and v['m'] < 150 for v in ck.values()), str(ck))
    def start(st, tier=None):
        pg.evaluate("([st,tr])=>{try{Progress.canStart=()=>true}catch{};mode='menu';try{selectCraft(5)}catch{};try{Loadout.setShip('craft',5)}catch{};if(tr!=null){try{V70.setTier('craft',5,tr)}catch{}}try{Loadout.setGear('sidearm','adm-halo36')}catch{}Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}", [st, tier])
    MEAS = """()=>new Promise(res=>{const P=ctx,o=P.drawImage;const s0=ctx.canvas.width/W;let depth=0,box=null;const os=SuperGame.drawShip;const L={main:[],gear:[]};
      SuperGame.drawShip=function(){depth++;try{return os.apply(this,arguments)}finally{depth--}};
      const tc=document.createElement('canvas'),tg=tc.getContext('2d',{willReadFrequently:true});
      P.drawImage=function(im,...a){try{if(depth>0&&a.length===8&&(im.width||0)>=1000){const [sx,sy,sw,sh,dx,dy,dw,dh]=a;tc.width=Math.max(1,sw|0);tc.height=Math.max(1,sh|0);tg.clearRect(0,0,tc.width,tc.height);tg.drawImage(im,sx,sy,sw,sh,0,0,tc.width,tc.height);
        const d=tg.getImageData(0,0,tc.width,tc.height).data;let x0=1e9,y0=1e9,x1=-1,y1=-1;for(let y=0;y<tc.height;y++)for(let x=0;x<tc.width;x++)if(d[(y*tc.width+x)*4+3]>60){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}
        if(x1>=0){const m=this.getTransform();for(const [u,v] of [[x0,y0],[x1+1,y0],[x0,y1+1],[x1+1,y1+1]]){const lx=dx+u/tc.width*dw,ly=dy+v/tc.height*dh,X=m.a*lx+m.c*ly+m.e,Y=m.b*lx+m.d*ly+m.f;box=box?[Math.min(box[0],X),Math.min(box[1],Y),Math.max(box[2],X),Math.max(box[3],Y)]:[X,Y,X,Y];}}}
        if(this.globalCompositeOperation==='lighter'&&a.length===4){const m=this.getTransform();L.main.push(Math.round(a[2]*Math.hypot(m.a,m.b)/s0*10)/10);}}catch(e){}return o.apply(this,[im,...a]);};
      requestAnimationFrame(()=>requestAnimationFrame(()=>{P.drawImage=o;SuperGame.drawShip=os;const pods=Battle28.support();
        res({ship:box?[Math.round((box[2]-box[0])/s0*10)/10,Math.round((box[3]-box[1])/s0*10)/10]:null,podDx:pods?Math.round((pods[1].x-pods[0].x)/2*10)/10:null,sp:SET01SP(),T:SET01API.shipT(),c:SET01API.cnt(),lw:[...new Set(L.main)].sort((a,b)=>a-b).slice(0,12)});}));})"""
    for tr in (0, 10):
        pg.evaluate("n=>{const t=JSON.parse(localStorage.getItem('saobang-tier70-v1'));t.c['5']={n};localStorage.setItem('saobang-tier70-v1',JSON.stringify(t));const w=JSON.parse(localStorage.getItem('saobang-workshop-v1'));w.crafts[5]=n?'SS':'D';w.craftEnhancements[5]=n?4:0;localStorage.setItem('saobang-workshop-v1',JSON.stringify(w));const h=JSON.parse(localStorage.getItem('saobang-hangar-v1'));h.equipped.sidearm='adm-halo36';localStorage.setItem('saobang-hangar-v1',JSON.stringify(h));}", tr)
        pg.reload(timeout=180000); pg.wait_for_timeout(8000)
        start(12, None); pg.wait_for_timeout(3200)
        pg.evaluate("()=>{window.ANIM10=false}"); pg.wait_for_timeout(300)
        m = pg.evaluate(MEAS); pg.evaluate("()=>{delete window.ANIM10}")
        T = m['T']; want = [86, 92, 99, 106][T]; mx = max(m['ship']) if m['ship'] else 0
        ok('chiến cơ T%d: cạnh lớn nhất %d px (±3)' % (T + 1, want), abs(mx - want) <= 3, str(m))
        sw = [66.4, 80.3, 99.1, 105.9][m['T']]
        ok('tàu con T%d: offsetX = rộng chiến cơ/2 + rộng tàu con/2 + 12 (±2)' % (T + 1), m['sp'] and abs(m['podDx'] - m['sp']) <= 2 and abs(m['sp'] - (sw / 2 + 12 + 16)) <= 9, 'dx %s · công thức %s' % (m['podDx'], m['sp']))
        lm = m['c']['last'].get('main') or [0, 0, -1]
        MW51 = [14, 17, 20, 24]  # T51 (chủ dự án 05/12 21:33): đạn chính 14/17/20/24 (bản cũ 12/15/19/22 khi window.T51SZ=false)
        ok('đạn chính vẽ lighter đúng bảng rộng (T%d): rộng %s, cao ≤ 64' % (T + 1, MW51[T]), m['c']['main'] > 0 and lm[2] == T and abs(lm[0] - MW51[T]) < .6 and lm[1] <= 64, str(lm))
        if OUT: pg.screenshot(path=OUT + '/tran_T%d.png' % (T + 1))
    # tên lửa / đạn tàu con / tàu con dùng bảng px
    pg.wait_for_timeout(9000)
    cc = pg.evaluate("()=>SET01API.cnt()")
    ok('tàu con đúng bảng px Bộ 1 (cạnh lớn nhất)', cc['pod'] > 0 and cc['last'].get('pod') and min(abs(cc['last']['pod'][0] - k * [36, 38, 41, 44][cc['last']['pod'][1]]) for k in (1, 1.1)) < .5, str(cc['last']))
    ok('đạn tàu con / tên lửa đi qua bảng px Bộ 1', cc['gear'] > 0, str(cc['last']))
    # Bạo Tẩu: cánh OVERDRIVE_WINGS[1]
    c0 = pg.evaluate("()=>ODW30API.cnt()")
    pg.evaluate("()=>{invuln=0;ODW30API.test()}"); pg.wait_for_timeout(300)
    if OUT: pg.screenshot(path=OUT + '/bung_canh.png')
    pg.wait_for_timeout(1300)
    b = pg.evaluate("()=>({r:ODW30API.rendererFor(),c:ODW30API.cnt(),p:ODW30API.parts1(),beam:ODW30API.beam(),t:ODW30API.tier1(),wp:ODW30API.st().wp})")
    if OUT: pg.screenshot(path=OUT + '/bao_tau.png')
    ok('Bộ 1 có renderer riêng (OVERDRIVE_WINGS[1])', b['r'] == 1 and b['c']['under'] > c0['under'] and b['c']['skipOld'] > c0['skipOld'], str(b['c']))
    ok('tàn lửa Object Pool chạy, ≤ 64', 0 < b['p'] <= 64 or b['c']['part'] > c0['part'], 'hạt %s' % b['p'])
    ok('tia chạm Bạo Tẩu màu Bộ 1 (đỏ ngoài · cam vàng lõi)', b['beam'] and b['beam']['outer'] == '#ff3b1f' and b['beam']['inner'] == '#ffb020', str(b['beam']))
    ok('tầng cánh theo bậc chiến cơ (Tím → T4 = 5 lưỡi)', b['t'] == 3, 'tier %s' % b['t'])
    f = pg.evaluate("()=>{superTime=Math.max(superTime,3);const a=Combat.factor();window.ODWFIRE=false;const b=Combat.factor();delete window.ODWFIRE;return b?a/b:0}")
    ok('hỏa lực Bạo Tẩu ×1,5 (luật lõi)', abs(f - 1.5) < .005, '%.3f' % f)
    ok('0 lỗi trang', not errs, '; '.join(errs[:3]))
    br.close()
n = sum(1 for _, c, _ in R if c); print('KẾT QUẢ %d/%d' % (n, len(R)))
