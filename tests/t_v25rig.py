# V2.5-Rig · MechaRig2D: 7 Chiến Thần (21 mảnh + 4 drone CT4) · 10 boss boss82 · vi chuyển động chiến cơ / tàu con
#  Kiểm: tài sản (đủ bộ, nhẹ, 0 viền đen, 0 lỗ thủng lõi sáng) · 5 trạng thái CT · boss mở khớp khi gồng + rời cánh vật lý ·
#  tàu con xoay mũi · luật FPS (0 shadowBlur / filter / backdrop, 0 canvas mới trong trận, DPR NHẸ 1,00, ≤ 7 lệnh vẽ / khối) ·
#  0 % đổi hitbox / sát thương / điểm Vô tận (rig25 không bọc hàm tính toán nào; hitbox đo bật/tắt bằng nhau).
#  Dùng: python3 tests/t_v25rig.py <html tuyệt đối>
import sys, os, json, re
import numpy as np
from PIL import Image
from scipy import ndimage
ROOT = '/home/claude/phi-doi-sao-bang'; HTML = sys.argv[1]
R = []
def chk(n, ok, info=''):
    R.append(bool(ok)); print(('✓ ' if ok else '✗ TRƯỢT ') + n, ('' if ok else json.dumps(info, ensure_ascii=False, default=str)[:700]), flush=True)
# ---------- 1. tài sản ----------
D = ROOT + '/src/rig25'; J = json.load(open(D + '/mecha_rigs.json'))
ct_pieces = [J['ct'][str(i)][p]['img'] for i in range(1, 8) for p in ('core', 'wing', 'arm')]
drones = [d['img'] for d in J['ct']['4'].get('drones', [])]
chk('7 bộ Chiến Thần đủ core / wing_r / arm_r (%d mảnh) + %d drone CT4' % (len(set(ct_pieces)), len(drones)), len(set(ct_pieces)) == 21 and len(drones) == 4 and all(os.path.exists(D + '/' + n + '.webp') for n in ct_pieces + drones))
bs = J['boss']; need = ['tinh_van', 'bang_gia', 'loi_duc', 'u_anh', 'thietgiap', 'dung_nham', 'san_moi', 'omega', 'hoangde', 'thaico']
chk('10 bộ boss core + wing_r (4 tấm GPT · 6 tự cắt boss82)', all(b in bs and os.path.exists(D + '/' + bs[b]['wing']['img'] + '.webp') and all(os.path.exists(D + '/' + c + '.webp') for c in bs[b]['core']['img']) for b in need), list(bs))
chk('thứ tự lớp đúng đặc tả (CT1/2/5/6/7: arm→wing→core · CT3/4: arm→core→wing · boss GPT: wing dưới core)',
    all(J['ct'][str(i)]['z'] == ['wing24', 'arm_r', 'wing_r', 'core'] for i in (1, 2, 5, 6, 7)) and all(J['ct'][str(i)]['z'] == ['wing24', 'arm_r', 'core', 'wing_r'] for i in (3, 4)) and all(bs[b]['z'] == ['wing_r', 'core'] for b in need[:4]))
chk('pivot / anchor / z lưu trong mecha_rigs.json', all('pivot' in J['ct'][str(i)][p] and 'anchor' in J['ct'][str(i)][p] for i in range(1, 8) for p in ('wing', 'arm')) and all('pivot' in bs[b]['wing'] for b in need))
tot = sum(os.path.getsize(D + '/' + f) for f in os.listdir(D))
chk('tổng dung lượng nhẹ: %.0f KB (≤ 1.400 KB)' % (tot / 1024), tot <= 1400 * 1024)
bad = {}
def dark_ring(a):   # tỉ lệ điểm gần đen (max kênh < 16) ở vành mép ngoài (alpha 20–140)
    al = a[..., 3]; mx = a[..., :3].max(2); e = (al > 20) & (al < 140); return ((e & (mx < 16)).sum()) / max(1, e.sum())
ref = {b: dark_ring(np.array(Image.open(ROOT + '/src/boss82/%s/phase1.png' % b).convert('RGBA')).astype(int)) for b in need[4:]}
for f in sorted(os.listdir(D)):
    if not f.endswith('.webp'): continue
    a = np.array(Image.open(D + '/' + f).convert('RGBA')).astype(int); al = a[..., 3]; solid = al > 200
    dk = dark_ring(a); bo = next((b for b in need if f.startswith('b_' + b + '_')), None)
    lim = .01 if not bo else (ref[bo] + .005 if bo in ref else .08)   # CT ≤ 1 % · boss tự cắt ≤ mức tranh boss82 gốc · boss GPT ≤ 8 % (khớp nối tối vẽ sẵn)
    lab, n = ndimage.label(al < 10); border = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
    holes = sum((lab == k).sum() for k in range(1, n + 1) if k not in border and (lab == k).sum() > 40) / max(1, solid.sum())
    if dk > lim or (holes > .06 and bo not in ref and not f.endswith('_core.webp') and 'drone' not in f and '_full' not in f): bad[f] = (round(dk, 3), round(lim, 3), round(holes, 3))
chk('0 viền đen / 0 thủng lõi sáng trên %d ảnh (lòng vòng hào quang lõi CT để rỗng như ct_r3)' % len([f for f in os.listdir(D) if f.endswith('.webp')]), not bad, bad)
chk('căn khớp theo ảnh gốc: fit2 / sc / rest cho 7 CT + 4 boss GPT, khớp mở boss (hinge)', all('fit2' in J['ct'][str(i)]['core'] and 'sc' in J['ct'][str(i)]['wing'] and 'sc' in J['ct'][str(i)]['arm'] for i in range(1, 8)) and all('fit2' in bs[b]['core'] and 'hinge' in bs[b]['wing'] for b in need[:4]))
chk('Tinh Vân: gồng chỉ trượt ngang %s px, xoay %s° (≤ 3°)' % (bs['tinh_van'].get('slideX'), bs['tinh_van'].get('openDeg')), bs['tinh_van'].get('slideX') == 8 and bs['tinh_van'].get('openDeg', 99) <= 3)
src = re.sub(r'/\*.*?\*/', '', re.sub(r'^\s*//.*$', '', open(ROOT + '/src/rig25.js', encoding='utf-8').read(), flags=re.M), flags=re.S)
chk('rig25.js: 0 shadowBlur · 0 ctx.filter · 0 backdrop-filter', not re.search(r'shadowBlur|\.filter\s*=|backdrop', src))
chk('rig25.js không bọc / ghi hàm tính toán (sát thương, hitbox, điểm, kinh tế)', not re.search(r'damageBoss\s*=|Combat\.|score\s*[+\-]?=|hitW\s*=|hitH\s*=|Progress\.|Econ74|rewardStage|\.hp\s*=', src))
# ---------- 2. trong trình duyệt ----------
from playwright.sync_api import sync_playwright
CAP = ROOT + '/claude_tools/ui_audit/cap_ui.py'; __file__ = CAP; _a = sys.argv; sys.argv = ['x', HTML, '/tmp/t25rig']
os.makedirs('/tmp/t25rig', exist_ok=True)
exec(open(CAP).read().split("with sync_playwright() as p:")[0]); sys.argv = _a
PURE = r"""async()=>{const A=RIG25API;for(let k=0;k<80&&!A.ok();k++)await new Promise(r=>setTimeout(r,100));
 /* 02/12: đo cơ cấu rig (cánh / tay / lắp ráp / số lệnh vẽ) không kèm lớp chữ ký CT8 (BO8API.ct8 — trống, tháp, tia /\ có kiểm riêng trong t_v26b) */const b8ct=window.BO8CT;window.BO8CT=false;
 const mk=()=>{const c=document.createElement('canvas');c.width=360;c.height=380;return [c,c.getContext('2d')];};
 const bb=(c)=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let x0=1e9,x1=-1,y0=1e9,y1=-1,n=0;for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++)if(d[(y*c.width+x)*4+3]>40){n++;if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}return {w:x1-x0,h:y1-y0,y0,x0,n};};
 const diff=(a,b)=>{const p=a.getContext('2d').getImageData(0,0,360,380).data,q=b.getContext('2d').getImageData(0,0,360,380).data;let s=0;for(let k=3;k<p.length;k+=4)if(Math.abs(p[k]-q[k])>60)s++;return s;};
 const out={};let di=0;
 for(let i=0;i<(window.NCT||7);i++){const r=(st)=>{const [c,g]=mk();const od=g.drawImage;let n=0;g.drawImage=function(){n++;return od.apply(this,arguments)};A.drawCT(g,i,180,190,300,st);g.drawImage=od;c.__n=n;return c;};
  const c0=r({t:0}),c1=r({t:.6}),cb=r({t:0,bank:1}),co=r({t:0,open:1}),ca=r({t:0,asm:.12});
  A.shot(i);await new Promise(rr=>setTimeout(rr,30));const S0=performance.now();let cr=null;{const [c,g]=mk();A.drawCT(g,i,180,190,300,{t:0});cr=c;}
  const ta=r({t:0,only:'arm_r'}),tb=r({t:0,open:1,only:'arm_r'});
  out[i]={armLock:diff(ta,tb),idle:diff(c0,c1),bankW:bb(cb).w/bb(c0).w,openTop:bb(c0).y0-bb(co).y0,openW:bb(co).w-bb(c0).w,openDiff:diff(c0,co),asmN:bb(ca).n/bb(c0).n,n:c0.__n,nO:co.__n};}
 window.BO8CT=b8ct;return out;}"""
SNAP = r"""async()=>{const A=RIG25API;const sl=ms=>new Promise(r=>setTimeout(r,ms));const mk=w=>{const c=document.createElement('canvas');c.width=c.height=w;return [c,c.getContext('2d')];};const o={};
 for(let i=0;i<(window.NCT||7);i++){const [c,g]=mk(512);A.drawCT(g,i,256,256,512,{t:0,still:1});o['ct'+(i+1)]=c.toDataURL();}
 window.__rig25still=true;window.RIG25ZOOM=false;for(const id of ['u_anh','bang_gia','loi_duc','tinh_van']){const b={x:384,y:384,hp:1,max:1,phase:0,parts:[{x:200,y:384,hp:1},{x:568,y:384,hp:1}]},m={id};let [c,g]=mk(768);
  window.__rig25ch=false;for(let f=0;f<30;f++){await sl(8);g.clearRect(0,0,768,768);A.drawBoss(g,b,m,0,384,384,768);}o[id+'_k']=c.toDataURL();
  window.__rig25ch=true;for(let f=0;f<45;f++){await sl(8);g.clearRect(0,0,768,768);A.drawBoss(g,b,m,0,384,384,768);}o[id+'_m']=c.toDataURL();window.__rig25ch=false;}
 window.__rig25still=false;window.RIG25ZOOM=true;return o;}"""
import base64, io
def pimg(u): return np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')).astype(int)
def shp(m, r):   # DÁNG: đóng khe r px + lấp lỗ (khe nối tấm giáp vẽ sẵn không tính là lệch dáng) — giống rig25_fit3
    m = ndimage.binary_closing(np.pad(m, r + 1), iterations=r)[r + 1:-r - 1, r + 1:-r - 1]; return ndimage.binary_fill_holes(m)
def iou(a, b, r=3):
    a = shp(a[..., 3] > 128, r); b = shp(b[..., 3] > 128, r); return (a & b).sum() / max(1, (a | b).sum())
def wh(a, b, r=3):
    a = shp(a[..., 3] > 128, r); b = shp(b[..., 3] > 128, r); ya, xa = np.where(a); yb, xb = np.where(b)
    return round((np.ptp(xa) + 1) / (np.ptp(xb) + 1) * 100, 1), round((np.ptp(ya) + 1) / (np.ptp(yb) + 1) * 100, 1)
with sync_playwright() as p:
    br = p.chromium.launch(); pg, errs = setup2(br, 'S')
    pg.goto('file://' + f + '?nopop'); pg.wait_for_timeout(4000)
    o = pg.evaluate(PURE)
    sn = pg.evaluate(SNAP)
    ious = {i: round(iou(pimg(sn['ct%d' % i]), np.asarray(Image.open(ROOT + '/src/evo21img/ct%d_r3.webp' % i).convert('RGBA')).astype(int)), 3) for i in range(1, 8)}
    rf = lambda i: np.asarray(Image.open(ROOT + '/src/evo21img/ct%d_r3.webp' % i).convert('RGBA')).astype(int)
    whc = {i: wh(pimg(sn['ct%d' % i]), rf(i)) for i in range(1, 8)}
    chk('CT khép: bề ngang / cao so với ct_r3 lệch ≤ 4 %% (%s)' % whc, all(abs(w - 100) <= 4 and abs(h - 100) <= 4 for w, h in whc.values()), whc)
    chk('CT khép: IoU dáng ≥ 0,80 (%s)' % ious, all(v >= .80 for v in ious.values()), ious)
    rb = lambda b: np.asarray(Image.open(ROOT + '/src/boss82/%s/phase1.png' % b).convert('RGBA')).astype(int)
    bi = {b: round(iou(pimg(sn[b + '_k']), rb(b), 5), 3) for b in need[:4]}; whb = {b: wh(pimg(sn[b + '_k']), rb(b), 5) for b in need[:4]}
    chk('boss GPT khép: IoU dáng ≥ 0,92 (%s)' % bi, all(v >= .92 for v in bi.values()), bi)
    chk('boss GPT khép: bề ngang / cao so với phase1 lệch ≤ 4 %% (%s) — hết óp ngang' % whb, all(abs(w - 100) <= 4 and abs(h - 100) <= 4 for w, h in whb.values()), whb)
    def quad(a, top):   # tâm x phần đặc ở nửa phải (ngoài lõi), nửa trên / dưới
        al = a[..., 3] > 128; h = al.shape[0]; ys = slice(0, h // 2) if top else slice(h // 2, h); sub = al[ys, int(al.shape[1] * .62):]
        xs = np.where(sub)[1]; return xs.mean() if len(xs) else 0
    dirs = {}
    for b in need[:4]:
        k_, m_ = pimg(sn[b + '_k']), pimg(sn[b + '_m']); dirs[b] = (round(quad(m_, False) - quad(k_, False), 1), round(quad(m_, True) - quad(k_, True), 1))
    chk('boss gồng: phần cánh / nòng dưới xòe RA NGOÀI, đỉnh cánh không cụp vào thân (Δx dưới, trên %s)' % dirs, all((d[0] >= 2 and d[1] >= -1) if b != 'tinh_van' else (d[0] + d[1]) / 2 >= 2 for b, d in dirs.items()), dirs)
    chk('CT Bạo Tẩu: 2 tay khóa vai, không dạt theo cánh (điểm ảnh tay đổi khi mở: %s)' % [o[k]['armLock'] for k in o], all(o[k]['armLock'] == 0 for k in o), o)
    chk('CT nghỉ: cánh vỗ ±4° + thân nhún ±2 px (ảnh khác nhau giữa 2 thời điểm)', all(o[k]['idle'] > 150 for k in o), {k: o[k]['idle'] for k in o})
    chk('CT nghiêng: thân hẹp ~6 %% (tỉ lệ bề ngang %s)' % [round(o[k]['bankW'], 3) for k in o], all(.86 <= o[k]['bankW'] <= .99 for k in o), o)
    chk('CT Bạo Tẩu mở: cánh trượt +7 px xoay +14° (rộng thêm %s px · đổi %s điểm ảnh)' % ([o[k]['openW'] for k in o], [o[k]['openDiff'] for k in o]), all(o[k]['openDiff'] > 400 and (o[k]['openW'] >= 4 or o[k]['openTop'] >= 2) for k in o), o)
    chk('CT Hợp Thể lắp ráp: đầu 0,12 s chỉ còn lõi (%s phần điểm ảnh)' % [round(o[k]['asmN'], 2) for k in o], all(o[k]['asmN'] < .6 for k in o), o)
    chk('≤ 7 lệnh drawImage / khối CT (CT4 có 4 drone: ≤ 10) — %s' % [o[k]['n'] for k in o] + ' · mở %s' % [o[k]['nO'] for k in o], all(o[k]['nO'] <= (10 if k == '3' else 7) for k in o), o)
    # giật tay: lò xo
    rc = pg.evaluate("""async()=>{const A=RIG25API;const c=document.createElement('canvas');c.width=360;c.height=380;const g=c.getContext('2d');
      const snap=()=>{g.clearRect(0,0,360,380);A.drawCT(g,0,180,190,300,{t:0});return g.getImageData(0,0,360,380).data.slice();};
      // ổn định lò xo trước
      for(let k=0;k<5;k++){await new Promise(r=>setTimeout(r,120));}
      const a=snap();A.shot(0);const xs=[];for(let k=0;k<8;k++){await new Promise(r=>setTimeout(r,20));const b=snap();let s=0;for(let j=3;j<a.length;j+=4)if(Math.abs(a[j]-b[j])>60)s++;xs.push(s);}
      return xs;}""")
    chk('CT giật tay khi bắn (giật lùi rồi tắt dần) %s' % rc, max(rc) > 60, rc)
    # ---------- trận: chiến cơ (nhún hở lõi khi vào Bạo Tẩu + giật mũi loạt nặng) ----------
    pg.goto('file://' + f + '?nopop'); pg.wait_for_timeout(4000); pg.evaluate(PREP)
    start(pg, 14); pg.evaluate("()=>{invuln=1e9}"); pg.wait_for_timeout(2000); s0 = pg.evaluate("()=>RIG25API.cnt().ship")
    # V2.6-A: chờ Bạo Tẩu thật sự bật (activateSuper có thể bị nuốt khi trận chưa ổn định) rồi mới đếm
    for _ in range(5):
        pg.evaluate("()=>{try{if(!(superTime>0))activateSuper()}catch(e){}}"); pg.wait_for_timeout(500)
        if pg.evaluate("()=>{try{return superTime>0}catch(e){return false}}"): break
    pg.wait_for_timeout(1000); s1 = pg.evaluate("()=>({...RIG25API.cnt(),sup:superTime,rb:!!(typeof activeRobot!=='undefined'&&activeRobot)})")
    chk('chiến cơ: giật mũi / nhún hở lõi khi vào Bạo Tẩu (%d khung)' % (s1['ship'] - s0), s1['ship'] - s0 > 2, s1)
    pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(800)
    # ---------- trận: robot ----------
    for i, adv in ((3, 10),):
        pg.add_init_script("""(()=>{const i=%d,adv=%d;const PP=[[5,8],[10,11],[7,9],[12,12],[2,6],[0,0],[1,4],[13,1]];localStorage.setItem('saobang-robots-v1',JSON.stringify({unlocked:[],selected:'sss:'+i,supers:[0,1,2,3,4,5,6,7].map(k=>({key:'sss:'+k,model:k,a:PP[k][0],b:PP[k][1],form:0})),fusionVersion:2}));localStorage.setItem('saobang-hop4309-v1','1');})()""" % (i, adv))
        pg.goto('file://' + f + '?nopop'); pg.wait_for_timeout(4000); pg.evaluate(PREP)
        pg.evaluate("(a)=>{window.__adv=a;Hop309.enh=function(){return window.__adv};try{Hop309.refreshAtlas()}catch(e){}}", adv)
        start(pg, 14); pg.evaluate("()=>{invuln=1e9;setInterval(()=>{try{hp=maxHp}catch(e){}},300)}"); pg.wait_for_timeout(2500)
        c00 = pg.evaluate("()=>({...RIG25API.cnt(),ncv:RIG25API.ncv(),dpr:canvas.width/W,q:VisualFX.counts().quality})")
        # V2.6-A (sửa chập chờn 40/42): thử lại tới khi robot đứng ổn định + rig đã vẽ, rồi mới đo 1,6 s
        for _ in range(6):
            pg.evaluate("()=>{try{if(!(activeRobot&&superTime>2))activateSuper()}catch(e){}}"); pg.wait_for_timeout(900)
            if pg.evaluate("()=>{try{return !!(activeRobot&&superTime>2&&RIG25API.cnt().ct>0)}catch(e){return false}}"): break
        c0 = pg.evaluate("()=>({...RIG25API.cnt(),ncv:RIG25API.ncv(),dpr:canvas.width/W,q:VisualFX.counts().quality})"); pg.wait_for_timeout(1600)
        c1 = pg.evaluate("()=>({...RIG25API.cnt(),ncv:RIG25API.ncv(),dpr:canvas.width/W,sup:superTime,robot:!!activeRobot})")
        chk('trận: khối robot CT4 vẽ bằng rig (%d khung) + tay giật theo nhịp bắn RobGun309' % (c1['ct'] - c0['ct']), c1['ct'] - c0['ct'] > 10 and c1['robot'], c1)
        chk('trận: tàu con xoay mũi về mục tiêu (%d khung lệch)' % c1['pod'], c1['pod'] > 5, c1)
        chk('trận: 0 canvas mới do rig25 (trước %d · sau %d)' % (c00['ncv'], c1['ncv']), c1['ncv'] == c00['ncv'], [c00, c1])
        chk('NHẸ: DPR khung trận = %.2f ≤ 1,00 (mức %s; RS105 hạ thêm khi máy chậm)' % (c0['dpr'], c0['q']), c0['q'] != 'light' or c0['dpr'] <= 1.001, c0)
        pg.evaluate("()=>{window.RIG25=false}"); n0 = pg.evaluate("()=>RIG25API.cnt().ct"); pg.wait_for_timeout(800); n1 = pg.evaluate("()=>RIG25API.cnt().ct"); pg.evaluate("()=>{window.RIG25=true}")
        chk('tắt window.RIG25=false → robot về tranh atlas cũ (0 khung rig)', n1 == n0, [n0, n1])
        pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(800)
    # ---------- T36c: tay 7 CT trong trận, Bạo Tẩu + bắn liên tục + nghiêng (sau 0,72 s) ----------
    ARMR = {}
    for i in range(int(os.environ.get('NCT','8'))):  # V2.6-B: 8 CT (CT8 Lôi Thần Phong Bạo)
        pg.add_init_script("""(()=>{const i=%d;const PP=[[5,8],[10,11],[7,9],[12,12],[2,6],[0,0],[1,4],[13,1]];localStorage.setItem('saobang-robots-v1',JSON.stringify({unlocked:[],selected:'sss:'+i,supers:[0,1,2,3,4,5,6,7].map(k=>({key:'sss:'+k,model:k,a:PP[k][0],b:PP[k][1],form:0})),fusionVersion:2}));localStorage.setItem('saobang-hop4309-v1','1');})()""" % i)
        for _att in range(3):  # V2.6-A: trận có lúc không vào / Bạo Tẩu bị nuốt → nạp lại trang, tối đa 3 lượt, tới khi robot đứng + rig đã vẽ
            pg.goto('file://' + f + '?nopop'); pg.wait_for_timeout(4000); pg.evaluate(PREP)
            pg.evaluate("()=>{Hop309.enh=function(){return 10};try{Hop309.refreshAtlas()}catch(e){}}")
            start(pg, 14); pg.evaluate("()=>{invuln=1e9;setInterval(()=>{try{hp=maxHp}catch(e){}},300)}"); pg.wait_for_timeout(2000)
            okr = False
            for _ in range(6):
                pg.evaluate("()=>{try{if(mode==='pause')mode='play';if(!(activeRobot&&superTime>2))activateSuper()}catch(e){}}"); pg.wait_for_timeout(900)
                if pg.evaluate("()=>{try{return !!(activeRobot&&superTime>2&&RIG25API.cnt().ct>0)}catch(e){return false}}"): okr = True; break
            if okr: break
        ARMR[i] = pg.evaluate("""async(i)=>{window.__r25arm=true;const A=RIG25API,sl=ms=>new Promise(r=>setTimeout(r,ms));const t0=performance.now();
          // lách trái/phải gắt để có nghiêng; nửa sau bắn dồn (ép RIG25API.shot mỗi 25 ms) để thử cộng dồn
          const mv=setInterval(()=>{try{const u=(performance.now()-t0)/1000;player.x=240+170*Math.sign(Math.sin(u*5));}catch{}},40);let fast=null;
          const R={n:0,dyMin:1e9,dyMax:-1e9,lr:0,dev:0,dx:0,asm:[],bank:0,shots0:A.cnt().ct,rec:0,robot:0};
          for(let k=0;k<70;k++){if(k===35)fast=setInterval(()=>A.shot(i),25);await sl(45);const a=A.arm()[i];if(!a||!a[0]||!a[1])continue;
            const kc=canvas.getBoundingClientRect().width/canvas.width;/* bộ đệm canvas → px màn CSS (RS105 đổi độ nét) */const cv=q=>({dy:q.dy*kc,dx:q.dx*kc,ry:q.ry*kc,rec:q.rec,t:q.t,asm:q.asm});const L=cv(a[0]),Rr=cv(a[1]);if(performance.now()/1000-L.t>.1)continue;R.n++;R.robot+=(typeof activeRobot!=='undefined'&&activeRobot&&superTime>0)?1:0;
            for(const q of [L,Rr]){R.dyMin=Math.min(R.dyMin,q.dy);R.dyMax=Math.max(R.dyMax,q.dy);R.dev=Math.max(R.dev,Math.hypot(q.dx,q.dy));R.dx=Math.max(R.dx,Math.abs(q.dx));R.rec=Math.max(R.rec,q.rec);}
            R.lr=Math.max(R.lr,Math.abs((L.ry)-(Rr.ry)));if(L.asm!=null)R.asm.push(+L.asm.toFixed(2));}
          clearInterval(mv);clearInterval(fast);R.asm=[...new Set(R.asm)].slice(0,4);window.__r25arm=false;
          for(const k of ['dyMin','dyMax','lr','dev','dx','rec'])R[k]=+R[k].toFixed(2);return R;}""", i)
        pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(600)
    print('ARM T36c', json.dumps(ARMR))
    chk('T36c trận Bạo Tẩu: đo đủ khung tay %d CT' % len(ARMR) + ' (%s)' % {k: v['n'] for k, v in ARMR.items()}, all(v['n'] >= 25 and v['robot'] >= 25 for v in ARMR.values()), ARMR)
    chk('T36c: dy màn 2 tay ∈ [0, +6 px] — chỉ giật lùi xuống (%s)' % {k: (v['dyMin'], v['dyMax']) for k, v in ARMR.items()}, all(v['dyMin'] >= -0.01 and v['dyMax'] <= 6.01 for v in ARMR.values()), ARMR)
    chk('T36c: lệch cao tay trái – phải ≤ 6 px (%s)' % {k: v['lr'] for k, v in ARMR.items()}, all(v['lr'] <= 6.01 for v in ARMR.values()), ARMR)
    chk('T36c: gốc tay lệch tâm khớp vai ≤ 6 px khi nghiêng + bắn dồn, lệch ngang %s' % {k: (v['dev'], v['dx']) for k, v in ARMR.items()}, all(v['dev'] <= 6.01 and v['dx'] <= .01 for v in ARMR.values()), ARMR)
    chk('T36c: sau 0,72 s lắp ráp về đúng 0 (mốc asm thấy %s)' % {k: v['asm'] for k, v in ARMR.items()}, all(all(a >= .7 for a in v['asm']) for v in ARMR.values()), ARMR)
    # ---------- trận: boss ----------
    def boss_at(st, js=None):
        pg.evaluate("()=>{try{Progress.canStart=()=>true}catch{}}"); start(pg, st)
        pg.evaluate("()=>{clearInterval(window.__iv25);window.__iv25=setInterval(()=>{try{invuln=999;hp=maxHp;const d=document.getElementById('st80');if(d)d.hidden=true;}catch{}},150)}")
        if js: pg.evaluate(js)
        pg.wait_for_timeout(400); pg.evaluate("()=>{try{startBoss()}catch{}}")
        pg.evaluate("()=>new Promise(r=>{const t0=performance.now();const iv=setInterval(()=>{if((boss&&boss.y>=110)||performance.now()-t0>14000){clearInterval(iv);setTimeout(r,900)}},100)})")
    HB = "()=>JSON.stringify({h:boss&&[boss.hitW,boss.hitH,boss.r],p:boss&&(boss.parts||[]).map(p=>[p.hitW,p.hitH,p.r,Math.round(p.x-boss.x)]),pr:[player.r,player.hitR]})"
    MEAS = """async()=>{const g=ctx;let x0=1e9,x1=-1e9;const od=Bosses28.drawBoss;let inB=0;Bosses28.drawBoss=function(){inB=1;const r=od.apply(this,arguments);inB=0;return r};const di=g.drawImage;
      g.drawImage=function(im){if(inB&&im&&(im.width||0)>40){const a=arguments,k=a.length,dx=k>=9?a[5]:a[1],dw=k>=9?a[7]:k>=5?a[3]:(im.width||0);const tr=g.getTransform();for(const xx of [dx,dx+dw]){const X=tr.a*xx+tr.e;x0=Math.min(x0,X);x1=Math.max(x1,X);}}return di.apply(this,arguments)};
      const f=()=>new Promise(r=>requestAnimationFrame(r));for(let i=0;i<6;i++)await f();g.drawImage=di;Bosses28.drawBoss=od;let dpr=1;try{dpr=canvas.width/W}catch{};let m=null;try{m=Boss82.artFor(boss)}catch{};return {w:Math.round((x1-x0)/dpr),id:m&&m.id}}"""
    seen = {}
    for st, js in ((20, None), (60, None), (12, "()=>{gameMode='endless';level=10}"), (12, "()=>{gameMode='endless';level=30}")):
        boss_at(st, js); b0 = pg.evaluate("()=>RIG25API.cnt().boss"); m = pg.evaluate(MEAS); pg.wait_for_timeout(300)
        h1 = pg.evaluate(HB); pg.evaluate("()=>{window.RIG25=false}"); pg.wait_for_timeout(300); h0 = pg.evaluate(HB); m0 = pg.evaluate(MEAS); pg.evaluate("()=>{window.RIG25=true}")
        pg.evaluate("()=>{window.__rig25ch=true}"); pg.wait_for_timeout(700); op = pg.evaluate("()=>RIG25API.cnt().bossOpen"); pg.evaluate("()=>{window.__rig25ch=false}")
        d0 = pg.evaluate("()=>RIG25API.cnt().det")
        pg.evaluate("()=>{try{const p=(boss.parts||[]).find(p=>!p.dead&&p.hp>0);if(p){p.hp=0;p.dead=true;}}catch{}}"); pg.wait_for_timeout(500)
        d1 = pg.evaluate("()=>({...RIG25API.cnt()})")
        pa = 0
        if st == 20:
            pg.evaluate("()=>{clearInterval(window.__px);window.__px=setInterval(()=>{player.x=80;player.y=820},16)}"); pg.wait_for_timeout(1300)
            pa = pg.evaluate("()=>Math.max(Math.abs(RIG25API.pa().L),Math.abs(RIG25API.pa().R))*180/Math.PI"); pg.evaluate("()=>clearInterval(window.__px)")
            PA16 = pa
        seen[m['id']] = dict(boss=pg.evaluate("()=>RIG25API.cnt().boss") - b0, w=m['w'], w0=m0['w'], open=round(op, 2), det=d1['det'] - d0, deb=d1['deb'], hb=h1 == h0)
        pg.evaluate("()=>{try{End78.goLobby()}catch{}}"); pg.wait_for_timeout(800)
    chk('boss82 vẽ bằng rig ở chiến dịch + Vô tận (%s)' % list(seen), all(v['boss'] > 10 for v in seen.values()) and len(seen) >= 3, seen)
    from PIL import Image as _I
    def okw(k, v):   # boss tự cắt: lõi vẽ cả khung S (dải P0 330–380) · boss GPT: bề ngang thấy = đúng phần thân phase1 trong khung S (±10 %)
        if k in need[4:]: return 328 <= v['w'] <= 384
        return 328 <= v['w'] <= 384   # T38c: tấm GPT phóng quanh tâm khung để bề ngang thấy nằm trong dải P0
    chk('boss: cỡ vẽ — tự cắt giữ dải 330–380 px, tấm GPT bề ngang thấy trong dải (%s)' % {k: v['w'] for k, v in seen.items() if okw(k, v) or True}, all(okw(k, v) for k, v in seen.items()), seen)
    chk('tàu con: mũi bám mục tiêu tới %.1f° (biên mới ±16°, vượt biên cũ 12°)' % PA16, 12.0 < PA16 <= 16.05, PA16)
    chk('boss gồng laser / loạt lớn: cánh mở khớp (mức mở %s)' % {k: v['open'] for k, v in seen.items()}, all(v['open'] > .9 for v in seen.values()), seen)
    chk('boss phá cánh: mảnh cánh thật rời khớp, trôi + nổ dây chuyền (%s)' % {k: (v['det'], v['deb']) for k, v in seen.items()}, all(v['det'] >= 1 and v['deb'] >= 1 for v in seen.values()), seen)
    chk('hitbox boss / cánh / người chơi bật rig = tắt rig', all(v['hb'] for v in seen.values()), seen)
    # ---------- Hợp Thể + Đồ Giám ----------
    dg = pg.evaluate("()=>[1,2,4,5].every(i=>CODEX7_IMG['r'+i+'b']===RIG25_IMG['ct'+(i+1)+'_full'])")
    chk('Đồ Giám: ảnh lưng CT2/3/5/6 = ảnh ghép sạch lõi + cánh + tay', dg)
    ht = pg.evaluate("""async()=>{try{Nav74.tab('home')}catch{};try{(window.HT197||window.Hub40||{}).open&&0}catch{};
      const b=[...document.querySelectorAll('[data-go],button')].find(x=>/HỢP THỂ/i.test(x.textContent||''));if(b)b.click();await new Promise(r=>setTimeout(r,1800));
      const cv=document.querySelector('.ht197 canvas.r25cv');if(!cv)return {cv:false};RIG25API.htReplay();await new Promise(r=>setTimeout(r,120));const a=cv.toDataURL();await new Promise(r=>setTimeout(r,800));const b2=cv.toDataURL();return {cv:true,diff:a!==b2,w:cv.width}}""")
    chk('Hợp Thể: sân khấu rig + lắp ráp 1,0 s (%s)' % ht, ht.get('cv') and ht.get('diff'), ht)
    chk('0 lỗi trang', not errs, errs[:5])
print('KẾT QUẢ %d/%d' % (sum(R), len(R)))
