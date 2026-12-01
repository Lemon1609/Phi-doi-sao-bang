# V2.6-B · Bộ #8 Lôi Thần Phong Bạo (tau14 + 3 món thường + 3 SSS + CT8) · luật nâng cấp 4 lớp
#  Dùng: python3 tests/t_v26b.py <html tuyệt đối> [CHUP=thư mục] [DPS=0 bỏ đo DPS]
import sys, os, json, glob, subprocess
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
HTML = sys.argv[1]; CHUP = os.environ.get('CHUP', '')
ROOT = '/home/claude/phi-doi-sao-bang'
if CHUP: os.makedirs(CHUP, exist_ok=True)
R = []
def chk(n, ok, info=''):
    R.append(bool(ok)); print(('✓ ' if ok else '✗ TRƯỢT ') + n, ('' if ok else json.dumps(info, ensure_ascii=False)[:700]), flush=True)

# ---------- 1. tài sản sạch (không viền đen bẩn): điểm bán trong suốt (α 12–200) mà tối (max kênh < 28) ≤ 3 % viền
def dirty(p):
    a = np.asarray(Image.open(p).convert('RGBA')).astype(int); al = a[..., 3]; mx = a[..., :3].max(2)
    edge = (al >= 12) & (al <= 200); n = edge.sum()
    corner = int(al[0, 0]) + int(al[0, -1]) + int(al[-1, 0]) + int(al[-1, -1])
    return (float(((mx < 28) & edge).sum()) / max(1, n)), corner
F = sorted(glob.glob(ROOT + '/src/ship309/tau14_*.png') + glob.glob(ROOT + '/src/evo21img/*storm*.webp') + glob.glob(ROOT + '/src/evo21img/tau14_*.webp') +
           glob.glob(ROOT + '/src/evo21img/ct8_*.webp') + glob.glob(ROOT + '/src/rig25/ct8_*.webp') + glob.glob(ROOT + '/src/icon309/storm_*.png') +
           glob.glob(ROOT + '/src/sss309/sss_storm_*.png') + [ROOT + '/src/v26img/fx_loi_cau.webp', ROOT + '/src/wing24img/s13.webp', ROOT + '/src/wing24img/ct8.webp'])
bad = [(os.path.basename(p), round(d, 3), c) for p in F for d, c in [dirty(p)] if d > .03 or c > 0]
chk('Tài sản Bộ #8: %d tệp, 0 viền đen bẩn, 4 góc trong suốt' % len(F), len(F) >= 60 and not bad, bad[:8])
chk('6 ảnh gốc lưu src/ship118_cho/V26_bo8_gpt_*.png', len(glob.glob(ROOT + '/src/ship118_cho/V26_bo8_gpt_*.png')) == 6)
EXT = open(ROOT + '/claude_tools/ext22.py', encoding='utf-8').read()
chk('ext22 xuất Lôi Cầu (src/v26img → www/assets/fx/)', "'src','v26img'" in EXT)
SRC8 = open(ROOT + '/src/bo8.js', encoding='utf-8').read()
chk('bo8.js: 0 shadowBlur / filter / backdrop-filter', not any(k in SRC8 for k in ('shadowBlur', '.filter=', 'backdrop-filter', "filter:")))
DOC = open(ROOT + '/docs_claude/CHUAN_PHONG_CACH_DA_CHOT.md', encoding='utf-8').read() + open(ROOT + '/CLAUDE.md', encoding='utf-8').read()
chk('Luật nâng cấp 4 lớp ghi vào CLAUDE.md + CHUAN_PHONG_CACH', DOC.count('NÂNG CẤP 4 LỚP') >= 2)

SETUP = "localStorage.setItem('saobang-gfx-v66','light');"
_t193 = open(ROOT + '/claude_tools/do_dac/t193.py').read().split('# ---------------- V190')[0]
_argv = sys.argv; sys.argv = ['x', HTML, '40']; exec(_t193); sys.argv = _argv
_t209 = open(ROOT + '/tests/v203_v212/t209.py').read(); exec(_t209[_t209.find('def start'):_t209.find('with sync_playwright')])
with sync_playwright() as p:
    br = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    cx = br.new_context(viewport={'width': 393, 'height': 852}, device_scale_factor=2 if CHUP else 1); cx.add_init_script(SETUP)
    class _B:
        def new_page(self, **k): return cx.new_page()
    pg, errs, o = setup(_B(), 'SS')
    pg.add_style_tag(content='#q307,#tutorial392{display:none!important}')
    # ---------- 2. dữ liệu Bộ #8
    d = pg.evaluate("""()=>({nc:window.NC14,nct:window.NCT,crafts:crafts.length,prof:(Fighters28.profiles[13]||{}).name,
      sets:V26A.SETS.length,s8:V26A.SETS[7]&&V26A.SETS[7].ten,gear:['storm_a','storm_m','storm_s'].map(k=>GearCatalog[k]&&GearCatalog[k].name),
      sss:Gear44.defs().filter(x=>/^sss_storm/.test(x.id)).map(x=>[x.id,x.solo,x.parents.join('+')]),
      ico:['storm_a','storm_m','storm_s'].every(k=>!!GEAR44_ASSETS[k+'_icon'])&&['sss_storm_aegis','sss_storm_missile','sss_storm_pod'].every(k=>!!GEAR44_ASSETS[k+'_icon1']),
      pair:FusionBlueprints.pairs[7],name:FusionBlueprints.names[7],models:SSS_MODELS.length,themes:SSS_THEMES.length,rig:!!(RIG25API.J.ct&&RIG25API.J.ct['8']),
      wt:RIG25API.WT,at:RIG25API.AT})""")
    chk('tau14 Lôi Ưng Phong Bạo là chiến cơ thứ 14 (NC14 = 14)', d['nc'] == 14 and d['crafts'] == 14 and d['prof'] == 'Lôi Ưng Phong Bạo', d)
    chk('8 Bộ, Bộ #8 = Lôi Thần Phong Bạo', d['sets'] == 8 and 'Phong Bạo' in (d['s8'] or ''), d)
    chk('3 món thường Bộ #8 có tên + icon riêng', all(d['gear']) and d['ico'], d)
    chk('3 SSS Phong Bạo tự thức tỉnh (món mẹ ×2)', len(d['sss']) == 3 and all(s[1] for s in d['sss']), d['sss'])
    chk('CT8 = tau14 + tau2, 8 mẫu / 8 chủ đề / rig "8"', d['pair'] == [13, 1] and d['name'] == 'Lôi Thần Phong Bạo' and d['models'] == 8 and d['themes'] == 8 and d['rig'] and d['nct'] == 8, d)
    chk('Tỉ lệ rig theo mốc: cánh .78/.90/1 · tay .88/.94/1', d['wt'] == [.78, .9, 1] and d['at'] == [.88, .94, 1], d)
    atl = pg.evaluate("()=>new Promise(r=>{const m=new Image();m.onload=()=>r([m.naturalWidth,m.naturalHeight]);m.src=SSS_ATLAS;})")
    chk('Atlas Chiến Thần 8 cột × 2 hàng (ô 512)', atl == [4096, 1024], atl)
    # ---------- 3. chữ ký CT8 theo mốc (vẽ thẳng rig lên canvas ngoài trận)
    sig = pg.evaluate("""async()=>{const c=document.createElement('canvas');c.width=c.height=400;const g=c.getContext('2d');const out=[];for(let i=0;i<40&&!RIG25API.ok();i++)await new Promise(r=>setTimeout(r,100));
      for(const t of [0,1,2]){const ok=RIG25API.drawCT(g,7,200,200,360,{t:1,tier:t,still:1});const k=BO8API.cnt();out.push([ok,k.ct8t,k.ct8b,k.ct8p]);}return out;}""")
    chk('CT8 chữ ký: +0 không tia/tháp · +3 tia /\\ · +10 tia + 2 tháp thu lôi', sig == [[True, 0, 0, 0], [True, 1, 1, 0], [True, 2, 1, 1]], sig)
    # ---------- 4. kích hoạt Bộ: 2/4 · 4/4 thường · 4/4 Chiến Thần
    act = pg.evaluate("""()=>{Progress.setLocked(false);try{Campaign36.acquire('craft',13,'','story')}catch(e){};selectCraft(13);const S0=()=>Progress.getState();
      const eq=v=>{try{Progress.grantChestGear(v,'','story')}catch(e){}const it=S0().items.find(i=>i.variant===v);if(it)Progress.equip(it.id);};
      eq('storm_a');try{gear=Progress.stats()}catch{};const a=V26A.calc();eq('storm_m');eq('storm_s');try{gear=Progress.stats()}catch{};const b=V26A.calc();
      const oa=Gear44.activeId,of=Fusion.getSelected;const M={armor:'sss_storm_aegis',missiles:'sss_storm_missile',sidearm:'sss_storm_pod'};Gear44.activeId=k=>M[k];Fusion.getSelected=()=>({super:1,model:7,key:'sss:7'});
      const c=V26A.calc(),aeg=BO8API.aegisOn();Gear44.activeId=oa;Fusion.getSelected=of;return {a:[a.set,a.n,a.lv],b:[b.set,b.n,b.lv],c:[c.set,c.n,c.lv,c.tier],aeg};}""")
    chk('Bộ #8 2/4 (tàu + giáp) → Đồng Điệu', act['a'] == [7, 2, 'dd'], act)
    chk('Bộ #8 4/4 thường (tau14 + 3 món)', act['b'] == [7, 4, 'thuong'], act)
    chk('Bộ #8 4/4 Chiến Thần (CT8 + 3 SSS) + Lôi Cầu bật', act['c'] == [7, 4, 'ct', 2] and act['aeg'], act)
    # ---------- 5. skin nhuộm cả 4 drone CT4
    dr = pg.evaluate("""async()=>{const o=(L8309.O||[]).find(x=>x.id==='legend');/* 01/12: trang phục thật (có bảng màu lut) — {id} trơn làm bake trả null */let n=0;for(let i=0;i<20;i++){n+=RIG25API.prebake(o)||0;await new Promise(r=>setTimeout(r,150));}
      const R=RIG25API.J.ct['4'],L=(R.drones||[]).map(d=>d.img);const ims=[...document.images];return {n,drones:L.length,names:L};}""")
    tint = pg.evaluate("""(L)=>{const out=[];for(const nm of L){let ok=false;try{const m=RIG25API.img?RIG25API.img(nm):null;ok=!!(m&&m.__k8&&m.__k8.legend);}catch{}out.push(ok);}return out;}""", dr['names'])
    chk('Skin nhuộm 4 drone CT4 (prebake gồm drone)', dr['drones'] == 4 and all(tint), {'dr': dr, 'tint': tint})
    # ---------- 6. trong trận: 0 canvas mới, DPR 1 khi NHẸ
    pg.evaluate("()=>{window.__ncv8=0;const o=document.createElement.bind(document);document.createElement=function(t){if(String(t).toLowerCase()==='canvas'&&typeof mode!=='undefined'&&mode==='play')window.__ncv8++;return o.apply(document,arguments);}}")
    pg.evaluate("()=>{try{Campaign36.acquire('craft',13,'','story')}catch{};selectCraft(13);launchCraft=13;try{Progress.canStart=()=>true}catch{}}")
    start(pg, 12); pg.evaluate("()=>{invuln=1e9;setInterval(()=>{try{hp=maxHp}catch(e){}},200)}"); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{try{activateSuper()}catch(e){}}"); pg.wait_for_timeout(3500)
    # 01/12: canvas dựng 1 lần lúc vào ải (nền chương parallax-v399, core-v407, bộ đệm v2142/evo21) là của hệ cũ → chỉ ghi số; kiểm 0 canvas mới ở trạng thái ổn định (lượt Bạo Tẩu thứ 2)
    n0 = pg.evaluate("()=>window.__ncv8"); pg.evaluate("()=>{window.__ncv8=0;try{superTime=0}catch(e){}}"); pg.wait_for_timeout(1200)
    pg.evaluate("()=>{try{activateSuper()}catch(e){}}"); pg.wait_for_timeout(4000)
    nd = pg.evaluate("()=>({ncv:window.__ncv8,mode,dpr:canvas.width/canvas.getBoundingClientRect().width,shots:shots.length})"); nd['khoi_dong'] = n0
    print('   canvas dựng lúc vào ải (1 lần):', n0)
    if CHUP: pg.screenshot(path=os.path.join(CHUP, 'tau14_bt.png'))
    chk('Trận tau14 + Bạo Tẩu (ổn định, lượt 2): 0 canvas mới', nd['ncv'] == 0 and nd['mode'] == 'play' and nd['shots'] > 0, nd)
    chk('Chế độ NHẸ: DPR canvas ≤ 1,01', nd['dpr'] <= 1.01, nd)
    chk('0 lỗi JS', not errs, errs[:4])
    br.close()
# ---------- 7. DPS Bộ #8 4/4 so với lắp lẫn (do_bo26.py, tất định 1 lần chạy) — mục tiêu +12..+16 %
if os.environ.get('DPS', '1') != '0':
    out = subprocess.run(['python3', ROOT + '/tests/do_bo26.py', HTML], env=dict(os.environ, K='7'), capture_output=True, text=True, timeout=900).stdout
    v = None
    for ln in out.splitlines():
        if ln.startswith('{'):
            try: v = round((json.loads(ln).get('det') - 1) * 100, 1)
            except Exception: pass
    chk('DPS Bộ #8 4/4 vs lắp lẫn trong +12..+16 %%: %s' % v, v is not None and 12 <= v <= 16, out[-600:])
print('\nKẾT QUẢ t_v26b: %d/%d' % (sum(R), len(R)))
