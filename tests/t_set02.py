# Kiểm Set #2 Pháo Đài Thiết Giáp (ô tàu 9): tên / dữ liệu · QUY CHUẨN KÍCH THƯỚC px (T51) · đạn 'lighter' · tàu con offsetX · cơ chế cũ đã gỡ ·
#  kỹ năng Trận Địa Pháo Kích · vệ tinh pháo Bạo Tẩu + đạn yểm trợ · không lỗi trang
#  python3 tests/t_set02.py <html tuyệt đối> [thư mục ảnh]
import sys, json, os, copy
from playwright.sync_api import sync_playwright
SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'save_admin.json')
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
if OUT: os.makedirs(OUT, exist_ok=True)
S = json.load(open(SAVE))
KIND = {'aegis9': 'armor', 'swarm9': 'missiles', 'gravity': 'sidearm'}
hg = json.loads(S['saobang-hangar-v1']); ids = {}
for i in hg['items']: ids.setdefault(i['variant'], i['id'])
for v, k in KIND.items():
    src = next(i for i in hg['items'] if i.get('kind') == k); it = dict(src); it['id'] = 't02_' + v; it['variant'] = v; it['kind'] = k
    hg['items'].append(it); ids[v] = it['id']
hg['equipped'] = {KIND[v]: ids[v] for v in KIND}
S['saobang-hangar-v1'] = json.dumps(hg)
sv = json.loads(S['saobang-gear-sss-v2'])
for k in ('sss_seraph_aegis9', 'sss_judgement_swarm', 'sss_solar_gravity'): sv['owned'].pop(k, None)   # chưa thức tỉnh SSS Set #2 → dùng đồ thường
S['saobang-gear-sss-v2'] = json.dumps(sv)
cp = json.loads(S['saobang-campaign-v36'])
for v in KIND:
    if v not in cp['models']: cp['models'].append(v)
S['saobang-campaign-v36'] = json.dumps(cp)
S['saobang-admin-v66'] = json.dumps({'on': False})   # admin tự cấp mọi SSS → tàu con bị coi là SSS; tắt để dùng đồ thường
S['saobang-craft'] = '9'; S['saobang-loadout-v26c'] = json.dumps({'saveVer': 1, 'ship': {'type': 'craft', 'i': 9}, 'at': 1})
S['saobang-mig-ver'] = '2'
R = []; ok = lambda n, c, d='': (R.append((n, bool(c), d)), print(('✓' if c else '✗'), n, d, flush=True))
INIT = "if(!sessionStorage.getItem('seed1')){sessionStorage.setItem('seed1','1');localStorage.clear();const D=%s;for(const k in D)localStorage.setItem(k,D[k]);localStorage.setItem('saobang-gfx-v66','light');}"
SET_TIER = "n=>{const t=JSON.parse(localStorage.getItem('saobang-tier70-v1'));t.c['9']={n};localStorage.setItem('saobang-tier70-v1',JSON.stringify(t));const w=JSON.parse(localStorage.getItem('saobang-workshop-v1'));w.crafts[9]=n?'SS':'D';w.craftEnhancements[9]=n?4:0;localStorage.setItem('saobang-workshop-v1',JSON.stringify(w));}"
MEAS = """()=>new Promise(res=>{const P=ctx,o=P.drawImage;const s0=ctx.canvas.width/W;let depth=0,box=null;const os=SuperGame.drawShip;const L={main:[]};
  SuperGame.drawShip=function(){depth++;try{return os.apply(this,arguments)}finally{depth--}};
  const tc=document.createElement('canvas'),tg=tc.getContext('2d',{willReadFrequently:true});
  P.drawImage=function(im,...a){try{if(depth>0&&a.length===8&&(im.width||0)>=1000){const [sx,sy,sw,sh,dx,dy,dw,dh]=a;tc.width=Math.max(1,sw|0);tc.height=Math.max(1,sh|0);tg.clearRect(0,0,tc.width,tc.height);tg.drawImage(im,sx,sy,sw,sh,0,0,tc.width,tc.height);
    const d=tg.getImageData(0,0,tc.width,tc.height).data;let x0=1e9,y0=1e9,x1=-1,y1=-1;for(let y=0;y<tc.height;y++)for(let x=0;x<tc.width;x++)if(d[(y*tc.width+x)*4+3]>60){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}
    if(x1>=0){const m=this.getTransform();for(const [u,v] of [[x0,y0],[x1+1,y0],[x0,y1+1],[x1+1,y1+1]]){const lx=dx+u/tc.width*dw,ly=dy+v/tc.height*dh,X=m.a*lx+m.c*ly+m.e,Y=m.b*lx+m.d*ly+m.f;box=box?[Math.min(box[0],X),Math.min(box[1],Y),Math.max(box[2],X),Math.max(box[3],Y)]:[X,Y,X,Y];}}}
    if(this.globalCompositeOperation==='lighter'&&a.length===4){const m=this.getTransform();L.main.push(Math.round(a[2]*Math.hypot(m.a,m.b)/s0*10)/10);}}catch(e){}return o.apply(this,[im,...a]);};
  requestAnimationFrame(()=>requestAnimationFrame(()=>{P.drawImage=o;SuperGame.drawShip=os;const pods=Battle28.support();
    res({ship:box?[Math.round((box[2]-box[0])/s0*10)/10,Math.round((box[3]-box[1])/s0*10)/10]:null,podDx:pods?Math.round((pods[1].x-pods[0].x)/2*10)/10:null,sp:SET01SP(),T:SET01API.shipT(9),c:SET01API.cnt(),lw:[...new Set(L.main)].sort((a,b)=>a-b).slice(0,12)});}));})"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1); ctx.add_init_script(INIT % json.dumps(S))
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(9000)
    r = pg.evaluate("""()=>({n:crafts[9].name,desc:crafts[9].desc,set2:(V26A.SETS||[]).find(s=>s.id===2),map:window.CO309MAP&&CO309MAP[9],ov:!!(window.SK121OV&&SK121OV[9]),ovn:SK121OV[9]&&SK121OV[9].s,
      reg:SET01API.regs(),api:!!window.SET02API,tur:!!(window.ODW30_IMG&&ODW30_IMG.set02_turret),rend:ODW30API.rendererFor?1:0,html:document.documentElement.outerHTML})""")
    html = r.pop('html')
    ok('tên + dữ liệu Set #2 (ô 9, vàng–lục)', r['n'] == 'Pháo Đài Thiết Giáp' and r['set2']['crafts'] == [9] and r['set2']['col'] == ['#f5b301', '#22c55e'], str(r['set2']['col']))
    ok('mô tả bộ cũ ("Chín phù du", "Hạm Đội Tinh Hà", "Quân Đoàn") đã gỡ khỏi chữ hiển thị', 'Chín phù du' not in html and 'Hạm Đội Tinh Hà' not in html and 'weapon": "Quân Đoàn"' not in html and 'Trọng Pháo Thiết Giáp' in r['desc'], r['desc'])
    ok('đăng ký ô 9 với cỡ T51 + cơ chế đạn tàu con hộ tống gỡ (CO309MAP −1) + kỹ năng riêng', 9 in r['reg'] and r['map'] == -1 and r['ov'] and r['ovn'] == 'Trận Địa Pháo Kích', str(r))
    ok('ảnh vệ tinh pháo nhúng ODW30_IMG', r['tur'])
    def start(st):
        pg.evaluate("st=>{try{Progress.canStart=()=>true}catch{};try{for(const [k,i] of [['armor','adm-aegis9'],['missiles','adm-swarm9'],['sidearm','adm-gravity']]){Progress.equip(i);Loadout.setGear(k,{type:'item',id:i});}}catch{};mode='menu';try{selectCraft(9)}catch{};try{Loadout.setShip('craft',9)}catch{};Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(!window.__eqf){window.__eqf=setInterval(()=>{try{for(const e of gear.equipment){const w={armor:'aegis9',missiles:'swarm9',sidearm:'gravity'}[e.kind];if(w&&e.variant!==w){e.variant=w;delete e.sss;}}}catch{}},60);}if(mode==='pause')mode='play';invuln=999;}", st)
    for tr in (0, 10):
        pg.evaluate(SET_TIER, tr); pg.reload(timeout=180000); pg.wait_for_timeout(8000)
        start(12); pg.wait_for_timeout(3200)
        pg.evaluate("()=>{window.ANIM10=false}"); pg.wait_for_timeout(300)
        m = pg.evaluate(MEAS); pg.evaluate("()=>{delete window.ANIM10}")
        T = m['T']; want = [86, 92, 99, 106][T]; mx = max(m['ship']) if m['ship'] else 0
        ok('chiến cơ T%d: cạnh lớn nhất %d px (±3)' % (T + 1, want), abs(mx - want) <= 3, str(m))
        sw = [85.9, 92, 99.1, 105.9][T]; pw = [31.9, 37.1, 41, 44][T]
        ok('tàu con T%d: offsetX = rộng chiến cơ/2 + rộng tàu con/2 + 12 (±3)' % (T + 1), m['sp'] and abs(m['podDx'] - m['sp']) <= 3 and abs(m['sp'] - (sw / 2 + pw / 2 + 12)) <= 2, 'dx %s · công thức %s' % (m['podDx'], m['sp']))
        lm = m['c']['last'].get('main') or [0, 0, -1]; MW = [14, 17, 20, 24]
        ok('đạn chính vẽ lighter đúng bảng rộng (T%d): %s, cao ≤ 64' % (T + 1, MW[T]), m['c']['main'] > 0 and lm[2] == T and abs(lm[0] - MW[T]) < .6 and lm[1] <= 64, str(lm))
        if OUT: pg.screenshot(path=OUT + '/tran_T%d.png' % (T + 1))
    pg.wait_for_timeout(8000)
    cc = pg.evaluate("()=>SET01API.cnt()")
    lp, lw = cc['last'].get('pod'), cc['last'].get('wing'); lmi = cc['last'].get('mis')
    ok('tàu con cạnh lớn nhất 36/38/41/44', cc['pod'] > 0 and lp and min(abs(lp[0] - k * [36, 38, 41, 44][lp[1]]) for k in (1, 1.1)) < .5, str(lp))
    ok('đạn tàu con 11/13/15/17 (cao ≤ 44) · tên lửa 9/10/12/14 (cao ≤ 34)', lw and lmi and abs(lw[0] - [11, 13, 15, 17][lw[2]]) < .6 and abs(lmi[0] - [9, 10, 12, 14][lmi[2]]) < .6 and lw[1] <= 44 and lmi[1] <= 34, str(cc['last']))
    # kỹ năng S/SS riêng
    sk = pg.evaluate("""()=>{try{Rank36.setGrade&&Rank36.setGrade('SS')}catch{};const o=window.SK121OV[9];const c={ss:true,data:{},i:9};const col=[];let hit=0,out=0;const e={x:player.x,y:player.y-100},f={x:player.x+300,y:player.y-100};
      return {zin:o.zone(e,c,.9),zout:o.zone(f,c,.9),zbehind:o.zone({x:player.x,y:player.y+30},c,.9)}}""")
    ok('vùng kỹ năng = cột dọc quanh chiến cơ (trong cột ăn, ngoài cột / phía sau không ăn)', sk['zin'] and not sk['zout'] and not sk['zbehind'], str(sk))
    # Bạo Tẩu: vệ tinh pháo
    c0 = pg.evaluate("()=>ODW30API.cnt()")
    pg.evaluate("()=>{invuln=0;ODW30API.test()}"); pg.wait_for_timeout(1800)
    if OUT: pg.screenshot(path=OUT + '/bao_tau.png')
    b = pg.evaluate("()=>({r:ODW30API.rendererFor(),c:ODW30API.cnt(),sats:window.SET02SATS&&window.SET02SATS.p.length,sup:SET02API.cnt()})")
    ok('Set #2 dùng renderer nhóm "phao" (OVERDRIVE_WINGS[2]) với 4 pháo tháp', b['r'] == 2 and b['sats'] == 8 and (b['c'].get('tur', 0) or 0) > 0, str(b))
    pg.wait_for_timeout(2500)
    sup = pg.evaluate("()=>({u:SET02API.cnt(),n:shots.filter(s=>s.turret02).length})")
    ok('4 pháo tháp bắn yểm trợ khi Bạo Tẩu (đạn gắn cờ turret02)', sup['u']['sup'] > 0 and sup['u']['sup'] % 4 == 0, str(sup))
    ok('0 lỗi trang', not errs, '; '.join(errs[:3]))
    br.close()
n = sum(1 for _, c, _ in R if c); print('KẾT QUẢ %d/%d' % (n, len(R)))
