# Kiểm KHUNG 13 SET (chủ dự án 05/12 12:11): dữ liệu 13 Set + 7 Bộ Chiến Thần · công thức CT mới · CT4 nghỉ hưu + hoàn nguyên liệu (mig30 v3)
#  · mở lại ô tàu 4 · đổi tên chiến cơ · lớp chữ bậc A/S + "Hợp Thể" · gỡ SuperForms cũ · 4 nhóm Bạo Tẩu · cộng hưởng 4/4 +2 s Bạo Tẩu
#  python3 tests/t_set13.py <html tuyệt đối> [thư mục ảnh]
import sys, json, os, copy
from playwright.sync_api import sync_playwright
SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'save_admin.json')  # save quản trị mẫu (trong repo)
H = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
if OUT: os.makedirs(OUT, exist_ok=True)
old = copy.deepcopy(json.load(open(SAVE)))
old.pop('saobang-mig-ver', None)
hp = json.loads(old['saobang-hop309-v1']); hp['adv'] = {'3': 4, '0': 2}; old['saobang-hop309-v1'] = json.dumps(hp)
rb = json.loads(old['saobang-robots-v1']); rb['selected'] = 'sss:3'; old['saobang-robots-v1'] = json.dumps(rb)
old['saobang-loadout-v26c'] = json.dumps({'saveVer': 1, 'ship': {'type': 'ct', 'i': 3}, 'at': 1})
hg = json.loads(old['saobang-hangar-v1']); c = json.loads(old['saobang-campaign-v36'])
for v, k in [('aegis9', 'armor'), ('swarm9', 'missiles'), ('devour10_a', 'armor'), ('devour10_m', 'missiles'), ('devour10_s', 'sidearm'), ('chrono11_a', 'armor'), ('chrono11_m', 'missiles'), ('chrono11_s', 'sidearm')]:
    hg['items'].append({'id': 't13-' + v, 'kind': k, 'rarity': 'legendary', 'variant': v, 'grade': 'SS', 'rank': 'SS', 'level': 60, 'enhance': 3})
    if v not in c['models']: c['models'].append(v)
old['saobang-hangar-v1'] = json.dumps(hg); old['saobang-campaign-v36'] = json.dumps(c)
R = []; ok = lambda n, c, d='': (R.append((n, bool(c), d)), print(('✓' if c else '✗'), n, d, flush=True))
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1)
    ctx.add_init_script("if(!sessionStorage.getItem('seed13')){sessionStorage.setItem('seed13','1');localStorage.clear();const D=%s;for(const k in D)localStorage.setItem(k,D[k]);localStorage.setItem('saobang-gfx-v66','light');}" % json.dumps(old))
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(10000)
    r = pg.evaluate("""()=>{const g=k=>JSON.parse(localStorage.getItem(k)||'null');const S=V26A.SETS,N=S.filter(s=>s.kind!=='ct'),C=S.filter(s=>s.kind==='ct');
     const ids=[];for(const s of N)for(const k of ['armor','missiles','sidearm'])ids.push(...s.normal[k]);
     return {ver:MIG30.ver(),ran:MIG30.report().ran.map(x=>x.v),n:N.length,c:C.length,hang:['B','A','S'].map(h=>N.filter(s=>s.hang===h).length),
      ships:N.map(s=>s.crafts[0]),uniq:new Set(ids).size===ids.length&&ids.length===39,cts:C.map(s=>[s.id,s.ct,s.thanhPhan]),
      ret3:MIG30.RET.ships.includes(3),retG:['phase','orbit36'].filter(x=>MIG30.RET.gear[x]),shipOk3:MIG30.shipOk(3),
      pairs:FusionBlueprints.pairs,f1212:FusionBlueprints.find(12,12),f59:FusionBlueprints.find(5,9),f133:FusionBlueprints.find(13,3),mp:SSS_MODELS.map(m=>m.pair),
      sup:(g('saobang-robots-v1').supers||[]).map(q=>q.model),sel:g('saobang-robots-v1').selected,hop:g('saobang-hop309-v1'),ref:g('saobang-set13-v1'),
      lo:g('saobang-loadout-v26c').ship,bk:Object.keys(localStorage).filter(k=>k.startsWith('_bk_mig3_')).length,
      names:[3,4,9,10,11,12,13,1,7].map(i=>crafts[i].name),sf:[...Array(10).keys()].map(i=>SUPER_V2_THEMES[i].rig.length+SUPER_V2_THEMES[i].rays.n).reduce((a,b)=>a+b,0),
      tx:['BẬC SS','BẬC S','S / SS','Cơ bản/S/SS','XƯỞNG SSS','Trang bị SSS · +2','SSS','★ BẬC SS ★','KỸ NĂNG S','BOSS LỚN','Hạng S'].map(SET13API.tx),
      reg:[2,3,5,7,8,9,10,11,12].map(id=>ODW30API.REG[id]&&ODW30API.REG[id].grp),reg1:!!ODW30API.REG[1],reg6:!!ODW30API.REG[6],reg4:!!ODW30API.REG[4],reg13:!!ODW30API.REG[13]}}""")
    ok('mig30 v3 chạy (khung 13 Set), sao lưu _bk_mig3_', r['ver'] == 3 and 3 in r['ran'] and r['bk'] >= 2, 'v%s ran %s bk %d' % (r['ver'], r['ran'], r['bk']))
    ok('13 Set thường + 7 Bộ Chiến Thần, Hạng B/A/S = 2/3/8', r['n'] == 13 and r['c'] == 7 and r['hang'] == [2, 3, 8], str(r['hang']))
    ok('13 ô tàu theo bảng duyệt, 39 món không trùng', r['ships'] == [5, 9, 13, 3, 11, 0, 1, 7, 6, 2, 4, 10, 12] and r['uniq'], str(r['ships']))
    ok('mở lại ô tàu 4 + giáp phase / tàu con orbit36', not r['ret3'] and r['shipOk3'] and not r['retG'], str(r['retG']))
    ok('công thức 7 CT mới; CT4 không hợp thể được', r['pairs'] == [[5, 9], [11, 13], [7, 6], [12, 12], [2, 10], [0, 1], [4, 12], [13, 3]] and r['f1212'] == -1 and r['f59'] == 0 and r['f133'] == 7 and r['mp'][0] == [5, 9] and r['mp'][7] == [13, 3], 'find(12,12)=%s' % r['f1212'])
    ok('Bộ CT: #G0 #G-A1 #G-A2 #G1–#G4 đúng thành phần', [x[0] for x in r['cts']] == ['G0', 'G-A1', 'G-A2', 'G1', 'G2', 'G3', 'G4'] and r['cts'][0][2] == [1, 2] and r['cts'][1][1] == 7, str(r['cts']))
    rf = r['ref'] or {}
    ok('CT4 gỡ khỏi save, chọn CT4 → chuyển, Loadout về chiến cơ', 3 not in r['sup'] and r['sel'] != 'sss:3' and r['lo'] == {'type': 'craft', 'i': 12}, '%s sel %s lo %s' % (r['sup'], r['sel'], r['lo']))
    ok('hoàn nguyên liệu tiến bậc CT4 (+4 → 10 bộ M1–M4 + 19.000 ◈)', r['hop']['adv'].get('3', 0) == 0 and r['hop']['m'] == [10, 10, 10, 10] and rf.get('cr') == 19000 and rf.get('paid'), '%s · ref %s' % (r['hop']['m'], rf))
    ok('đổi tên chiến cơ theo Set', r['names'] == ['Hỏa Phượng Hoàng', 'Thần Ma Dị Hình', 'Pháo Đài Thiết Giáp', 'Hố Đen Chân Không', 'Ám Ảnh Lưỡi Liềm', 'Thiên Đế Ngân Hà', 'Lôi Đình Bão Sét', 'Thiên Khung Ảo Ảnh', 'Phần Thiên Chiến Ưng'], str(r['names']))
    ok('gỡ cánh / tia SuperForms cũ 10 ô', r['sf'] == 0, str(r['sf']))
    ok('chữ bậc A / S + Hợp Thể', r['tx'] == ['BẬC S', 'BẬC A', 'A / S', 'Cơ bản/A/S', 'XƯỞNG HỢP THỂ', 'Trang bị Hợp Thể · +2', 'HT', '★ BẬC S ★', 'KỸ NĂNG A', 'BOSS LỚN', 'Hạng S'], str(r['tx']))
    ok('4 nhóm Bạo Tẩu đăng ký đúng Set', r['reg'] == ['phao', 'phanluc', 'phanluc', 'phao', 'phanluc', 'phanluc', 'halo', 'phanluc', 'halo'] and r['reg1'] and r['reg6'] and not r['reg4'] and not r['reg13'], str(r['reg']))
    # chữ hiển thị ngoài trận: không còn "SS"/"SSS" đứng riêng
    pg.wait_for_timeout(1500)
    vis = pg.evaluate("""()=>{const t=document.body.innerText||'';const m=t.match(/(^|[^A-Za-z0-9_])SSS?(?![A-Za-z0-9_])/g)||[];return {n:m.length,s:m.slice(0,5)};}""")
    ok('Sảnh: 0 chữ SS / SSS hiển thị', vis['n'] == 0, str(vis))
    pg.evaluate("()=>{try{Nav74.F.sss&&Nav74.F.sss()}catch{}try{Nav74.tab('equip')}catch{}}"); pg.wait_for_timeout(2500)
    vis2 = pg.evaluate("""()=>{const t=document.body.innerText||'';const m=t.match(/(^|[^A-Za-z0-9_])SSS?(?![A-Za-z0-9_])/g)||[];return {n:m.length,s:m.slice(0,5),cnt:SET13API.cnt()};}""")
    ok('Kho / Hợp Thể: 0 chữ SS / SSS hiển thị', vis2['n'] == 0, str(vis2))
    if OUT: pg.screenshot(path=OUT + '/0_kho.png')
    hid = pg.evaluate("()=>{const b=document.querySelector('.ht-strip .ht-s[data-k=\"3\"]');return b?getComputedStyle(b).display:'none';}")
    ok('CT4 ẩn khỏi dải Hợp Thể', hid == 'none', hid)
    # ---- trong trận: 4 nhóm Bạo Tẩu + 4/4 +2 s ----
    def start(st):
        pg.evaluate("st=>{try{document.querySelectorAll('.m63,#hub40,#cmap').forEach(x=>x.hidden=true)}catch{};try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}", st)
    def wear(k):  # k = chỉ số trong V26A.SETS
        return pg.evaluate("k=>{mode='menu';try{Fusion.select(null)}catch{};const s0=V26A.SETS[k];for(const kd of ['armor','missiles','sidearm']){const v=s0.normal[kd][0];if(!Progress.getState().items.some(i=>i.variant===v)){try{Campaign36.acquire('gear',v,'SS','endless')}catch(e){}}}const r=V26A.quick(k);try{selectCraft(V26A.SETS[k].crafts[0])}catch{};return r}", k)
    def bt(on):
        return pg.evaluate("on=>{window.BT13=on?undefined:false;superTime=0;try{V26A.state(true)}catch{};activateSuper();return {st:superTime,set:V26A.state(true)}}", on)
    for k, nm in [(1, 'phao'), (9, 'halo'), (2, 'phanluc'), (12, 'canh')]:
        pg.reload(timeout=180000); pg.wait_for_timeout(7000)  # rời trận sạch (Progress khóa đổi đồ sau khi vào trận)
        wear(k); start(12); pg.wait_for_timeout(1800)
        s0 = bt(False); pg.wait_for_timeout(300); pg.evaluate("()=>{superTime=0}"); pg.wait_for_timeout(700)
        s1 = bt(True); pg.wait_for_timeout(900)
        info = pg.evaluate("()=>({r:ODW30API.rendererFor(),c:ODW30API.cnt(),sel:selected})")
        if OUT: pg.screenshot(path=OUT + '/bt_%s.png' % nm)
        st = s1['set']
        ok('Set #%d (%s): 4/4 +2 s Bạo Tẩu' % (k + 1, nm), st['n'] == 4 and abs((s1['st'] - s0['st']) - 2) < .05, 'n %s lv %s · %.2f → %.2f · %s %s c%s' % (st['n'], st['lv'], s0['st'], s1['st'], st.get('hit'), st.get('act'), st.get('craft')))
        if nm != 'canh': ok('Set #%d nhóm %s vẽ dưới thân' % (k + 1, nm), info['r'] == k + 1 and info['c'].get('grpU', 0) > 5, '%s grpU %s' % (info['r'], info['c'].get('grpU')))
        else: ok('Set #13 (cánh) dùng cánh sẵn có của tàu (default)', info['r'] == 'default', str(info['r']))
        pg.evaluate("()=>{superTime=0;mode='menu'}"); pg.wait_for_timeout(400)
    # ---- Bộ Chiến Thần #G0 4/4 ----
    pg.reload(timeout=180000); pg.wait_for_timeout(7000)
    g0 = pg.evaluate("""()=>{mode='menu';try{Fusion.mergeSSS(5,9)}catch{};let k=(Fusion.getState().supers||[]).find(q=>q.model===0);if(k){try{Loadout.setShip('ct',0)}catch{}};const s=V26A.SETS.find(x=>x.id==='G0');
      const q=V26A.quick(V26A.SETS.indexOf(s));
      return {own:!!k,q,sssOwn:['armor','missiles','sidearm'].map(kd=>Gear44.owns(s.sss[kd])),st:V26A.state(true),ship:Loadout.ship(),act:['armor','missiles','sidearm'].map(kd=>{try{return Gear44.activeId(kd)}catch{return null}})}}""")
    ok('Bộ Chiến Thần #G0 (CT1 [5,9] + 3 Hợp Thể) tính 4/4 tầng CT', g0['st']['lv'] == 'ct' and g0['st']['n'] == 4, '%s · %s · %s · own %s %s' % (g0['st']['lv'], g0['ship'], g0['act'], g0['own'], g0['sssOwn']))
    ok('0 lỗi trang', not errs, '; '.join(errs[:3]))
    br.close()
n = sum(1 for x in R if x[1]); print('KẾT QUẢ %d/%d' % (n, len(R)))
json.dump(R, open('/tmp/t_set13.json', 'w'), ensure_ascii=False)
