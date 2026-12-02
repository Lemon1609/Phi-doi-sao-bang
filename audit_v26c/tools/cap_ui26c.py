# V2.6-C · TỔNG KIỂM KÊ · Phần 1: chụp mọi màn / popup 390×844 DPR2 trên bản dựng sẵn (không sửa logic game).
#  python3 audit_v26c/tools/cap_ui26c.py <html tuyệt đối> <thư mục ra> [lọc]
import sys, os, json
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]; FILT = sys.argv[3] if len(sys.argv) > 3 else ''
os.makedirs(OUT, exist_ok=True)
PREP = """()=>{document.getElementById('tutorial392')?.remove();window.RULE84=false;window.TITLE84=false;try{Ch9.open=()=>true}catch{};
 const q=document.getElementById('q307');if(q)q.style.display='none';
 window.__ct=(t,sel)=>{const L=[...document.querySelectorAll(sel||'button,[data-ck9],[data-h9b],[data-tab],[role=button],a,li,.tab,[data-t]')].filter(e=>{const r=e.getBoundingClientRect();if(!r.width||!r.height||r.bottom<0||r.top>innerHeight)return false;const cs=getComputedStyle(e);if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0)return false;return (e.textContent||'').replace(/\\s+/g,' ').toUpperCase().includes(t.toUpperCase());});L.sort((a,b)=>a.textContent.length-b.textContent.length);if(!L.length)return false;L[0].click();return L[0].textContent.trim().slice(0,30);};
 window.__q=s=>{const e=document.querySelector(s);if(e){e.click();return true}return false};}"""
LOB = "mode='menu';Lobby.show();try{Nav74.tab('home')}catch{}"
KHO = "try{Nav74.tab('equip')}catch{}"
BAT = "(st)=>{try{Progress.canStart=()=>true}catch{};mode='menu';Lobby.show();try{V75.addEn(99)}catch{};document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st);Lobby.hide();reset();if(mode==='pause')mode='play';invuln=999;}"
DIE = "(async()=>{for(let i=0;i<8;i++){invuln=0;try{bulletShieldTime=0;shield=0}catch{};hp=Math.min(hp,.3);damage('bullet');await new Promise(r=>setTimeout(r,250));}})()"
# (nhóm, tên màn, mô-đun phụ trách, bước). Bước: ('js',mã) · ('ct',chữ) · ('q',css bấm) · ('w',ms) · ('bat',ải) · ('mc',(x,y))
SC = [
 ('A','Sảnh chính','lob222 · l9b309 (#hdr9, .ck9) · lb68 · sanh307/b11307 · hangar-v41',[('js',LOB),('w',1500)]),
 ('A','Sảnh · bảng CHIẾN ĐẤU','l9b309 #cd9 / q10309 (mở Bản đồ)',[('js',LOB),('w',600),('js',"window.QOL10x=1;"),('q','#lb68 .cta.c'),('w',1500)]),
 ('A','Tiếp tế Vô Tận (VÔ TẬN)','l11309 EP11',[('js',LOB),('w',600),('q','[data-lb68=endless]'),('w',1200)]),
 ('A','Chọn Chương / Ải · Thường','fix22 · map222 · q10309 cs10 (chòm sao)',[('js',"L11309.HS.on=false;Nav74.F.map.go()"),('w',1600)]),
 ('A','Chọn Ải · Anh Hùng','l11309 HERO11',[('js',"L11309.HS.on=true;Nav74.F.map.go()"),('w',1600)]),
 ('A','Thẻ chọn ải','cs10p · l12309 .cm-sheet',[('js',"L11309.HS.on=false;Nav74.F.map.go()"),('w',1200),('js',"const L=[...document.querySelectorAll('#cmap .cm-node')].filter(e=>{const r=e.getBoundingClientRect();return r.top>150&&r.bottom<700});(L[1]||L[0]).click()"),('w',1200)]),
 ('A','Càn quét nhanh','q10309 .qs10',[('js',"Q10309.qsOpen()"),('w',1000)]),
 ('B','Kho đồ','l9b309 stg9 · l9309 · kho307 · v26a dải Bộ · v2142',[('js',KHO),('w',3500)]),
 ('B','Chọn Chiến cơ (ô tàu)','v2142 Pick42 #p42 (CT + thường)',[('js',KHO),('w',3000),('q','#hub40 .hb-slot.c9ship'),('w',900)]),
 ('B','Chọn Giáp','v2142 Pick42 (SSS + thường, KHỚP BỘ)',[('js',KHO),('w',3000),('q','#hub40 .hb-slot[data-k307k=armor]'),('w',900)]),
 ('B','Chọn Tên lửa','v2142 Pick42',[('js',KHO),('w',3000),('q','#hub40 .hb-slot[data-k307k=missiles]'),('w',900)]),
 ('B','Chọn Tàu con','v2142 Pick42',[('js',KHO),('w',3000),('q','#hub40 .hb-slot[data-k307k=sidearm]'),('w',900)]),
 ('B','Bảng trọn Bộ (MẶC NHANH)','v26a V26A.panel #set26',[('js',KHO),('w',3000),('q','#set26'),('w',900)]),
 ('B','Túi đồ · Trang bị · Tất cả','kho307 bag · u2v23',[('js',KHO),('w',2500),('js',"KHO307.bag()"),('w',1300)]),
 ('B','Túi đồ · Chiến cơ (CT + thường)','kho307 kf=craft · ctRows',[('js',KHO),('w',2500),('js',"KHO307.bag()"),('w',1000),('q','#k307 [data-k=kf][data-id=craft]'),('w',900)]),
 ('B','Túi đồ · Giáp','kho307 kf=armor · sssRows',[('js',KHO),('w',2500),('js',"KHO307.bag()"),('w',1000),('q','#k307 [data-k=kf][data-id=armor]'),('w',900)]),
 ('B','Túi đồ · Tên lửa','kho307 kf=missiles',[('js',KHO),('w',2500),('js',"KHO307.bag()"),('w',1000),('q','#k307 [data-k=kf][data-id=missiles]'),('w',900)]),
 ('B','Túi đồ · Tàu con','kho307 kf=sidearm',[('js',KHO),('w',2500),('js',"KHO307.bag()"),('w',1000),('q','#k307 [data-k=kf][data-id=sidearm]'),('w',900)]),
 ('B','Túi đồ · lọc Khớp Bộ','kho307 sf · v26a.setOf',[('js',KHO),('w',2500),('js',"KHO307.bag()"),('w',1000),('q','#k307 [data-k=sf]:not([data-id=all])'),('w',900)]),
 ('B','Túi đồ · Tài nguyên','kho307 tab=res',[('js',KHO),('w',2500),('js',"KHO307.bag()"),('w',1000),('q','#k307 [data-k=tab][data-id=res]'),('w',900)]),
 ('B','Cải tạo (Hợp thành)','kho307 bag("cai")',[('js',KHO),('w',2500),('js',"KHO307.bag('cai')"),('w',1300)]),
 ('B','Cải tạo · Tách / Hoàn nguyên','kho307 tab=mel',[('js',KHO),('w',2500),('js',"KHO307.bag('cai')"),('w',1000),('q','#k307 [data-k=tab][data-id=mel]'),('w',900)]),
 ('B','Cường hóa · Nâng cấp','nc307 (mode up)',[('js',"NC307.open('craft:'+launchCraft,'up')"),('w',1200)]),
 ('B','Cường hóa · Tiến bậc','nc307 (mode adv) · evo82',[('js',"NC307.open('craft:'+launchCraft,'adv')"),('w',1200)]),
 ('B','Cường hóa · Ép Xung','oc17 tab ÉP XUNG',[('js',"NC307.open('craft:'+launchCraft,'up')"),('w',1000),('ct','ÉP XUNG'),('w',900)]),
 ('B','Kho bản sao (Evo82)','evo82',[('js',"Evo82.open()"),('w',900),('ct','KHO BẢN SAO'),('w',1200)]),
 ('B','Trang phục (Skin)','l8309 SKIN8',[('js',"L8309.open()"),('w',1500)]),
 ('C','Đá khảm','stone71 · nt16 tab',[('js',"Nav74.F.stones.go()"),('w',1500)]),
 ('C','Đá Nội Tại','nt16',[('js',"NT16.open()"),('w',1200)]),
 ('C','Xưởng Hợp Thể (Chiến Thần)','v197 HT197 · hop309 · rig25 htFrame · sss307',[('js',"Nav74.F.sss.go()"),('w',2600)]),
 ('C','Xưởng SSS (trang bị)','gear45 Gear44.open · evo21 sssIcon',[('js',"try{Gear44.open()}catch(e){Nav74.F.forge&&Nav74.F.forge.go()}"),('w',1500)]),
 ('C','Vũ Khí Tối Thượng (VKTT)','ult72 · vk24 · u4v23 · vktt307',[('js',"Ult72.open()"),('w',1500)]),
 ('C','VKTT · Mô-đun','chip72 · u4v23',[('js',"Ult72.open()"),('w',1200),('ct','MÔ-ĐUN'),('w',1000)]),
 ('C','Phi công (đội)','pilot67 · l11309 PL11 (.pl11)',[('js',"Pilot67.open()"),('w',1400)]),
 ('C','Phi công · Cây tiềm năng','pilot67 .pl67',[('js',"Pilot67.open()"),('w',900),('ct','TIỀM NĂNG'),('w',1000)]),
 ('C','Lõi phi công','core307',[('js',"Pilot67.open()"),('w',900),('ct','TIỀM NĂNG'),('w',800),('ct','LÕI PHI CÔNG'),('w',1000)]),
 ('D','Nhiệm vụ · Ngày','q77 · l9309 hub9 (mis)',[('js',LOB),('w',600),('q','[data-h9b=mis]'),('w',1300)]),
 ('D','Nhiệm vụ · Tuần','q77 tab tuần',[('js',LOB),('w',600),('q','[data-h9b=mis]'),('w',900),('q','[data-q77=tab][data-t=w]'),('w',900)]),
 ('D','Chiến Lệnh mùa giải','s77 · l11309 .sl11',[('js',LOB),('w',600),('q','[data-h9b=mis]'),('w',900),('q','[data-h9="1"]'),('w',1100)]),
 ('D','Phúc lợi · Điểm danh','l14309 Login14 · tranh307',[('js',LOB),('w',600),('q','[data-h9b=pl]'),('w',1300)]),
 ('D','Phúc lợi · Quà','nav74 page gifts / meta40',[('js',LOB),('w',600),('js',"Nav74.F.gifts.go()"),('w',1300)]),
 ('D','Phúc lợi · Quỹ Tiến Trình','q10309 quy10',[('js',LOB),('w',600),('q','[data-h9b=pl]'),('w',900),('q','[data-h9="2"]'),('w',1100)]),
 ('D','Thành tựu','l14309 ACH14',[('js',LOB),('w',600),('q','[data-h9b=bst]'),('w',900),('ct','THÀNH TỰU'),('w',1100)]),
 ('D','Bộ sưu tập · Trang phục','l9309 hub9 (bst)',[('js',LOB),('w',600),('q','[data-h9b=bst]'),('w',1300)]),
 ('D','Bộ sưu tập · Cốt truyện','story80 journal',[('js',LOB),('w',600),('q','[data-h9b=bst]'),('w',900),('ct','CỐT TRUYỆN'),('w',1300)]),
 ('D','Bách khoa (Đồ Giám)','l7309 CODEX7 · v24 DG24',[('js',LOB),('w',600),('q','[data-ck9=codex]'),('w',1500)]),
 ('D','Cửa hàng · Mở rương','l9309 hub9 shop · chest74 · l14309',[('js',LOB),('w',600),('q','[data-h9b=shop]'),('w',900),('ct','MỞ RƯƠNG'),('w',1400)]),
 ('D','Cửa hàng · Vòng quay','wheel (nav74) · b11307',[('js',LOB),('w',600),('q','[data-h9b=shop]'),('w',900),('ct','VÒNG QUAY'),('w',1300)]),
 ('D','Cửa hàng · Chợ Đen','trade67 · b2307',[('js',LOB),('w',600),('q','[data-h9b=shop]'),('w',900),('ct','CHỢ ĐEN'),('w',1300)]),
 ('D','Tiệm Skin','skin69 / nav74 skinshop',[('js',"Nav74.F.skinshop.go()"),('w',1300)]),
 ('D','Tiệm Danh Dự','v77',[('js',"V77.open()"),('w',1300)]),
 ('D','Tháp Boss','meta40 #m40',[('js',"Nav74.F.tower.go()"),('w',1500)]),
 ('D','Thử thách (trang)','nav74 page challenge',[('js',"Nav74.F.challenge.go()"),('w',1500)]),
 ('D','Viễn chinh','expedition (nav74)',[('js',"Nav74.F.expedition.go()"),('w',1500)]),
 ('D','Khe Nứt Hư Không','rift307',[('js',"Rift307.open()"),('w',1300)]),
 ('D','Phó bản Vật liệu Hợp Thể','hop309 F.hopmat',[('js',"try{Nav74.F.hopmat.go()}catch{}"),('w',1400)]),
 ('D','Phó bản (Tiếp tế / Vàng)','dungeons · ui307b',[('js',"try{Nav74.F.dungeon.go()}catch{}"),('w',1400)]),
 ('D','Thám hiểm Tinh tế / Thẻ Kỳ Cựu','u3v23',[('js',"try{U3V23S.open('exp')}catch{}"),('w',1300)]),
 ('E','Cài đặt','set307 / gfx66 st66 · l6309 ĐIỀU KHIỂN · opt15',[('js',LOB),('w',600),('q','[data-ck9=gear]'),('w',1300)]),
 ('E','Cài đặt · Hình ảnh / Âm thanh','gfx66 .st66',[('js',LOB),('w',600),('q','[data-ck9=gear]'),('w',900),('ct','HÌNH ẢNH'),('w',1000)]),
 ('E','Trong trận · đợt thường','core loop · hud26b · vfx/pkc26',[('bat',12),('w',3500)]),
 ('E','Tạm dừng','pause · l12309 .pz12',[('bat',12),('w',1500),('q','#pause'),('w',1000)]),
 ('E','Kết quả · Chiến thắng','pkb25 · kq307 · end22',[('bat',12),('w',1200),('js',"finishStage36(false)"),('w',3000)]),
 ('E','Hồi sinh','revive393 · kq307',[('bat',12),('w',1200),('js',DIE),('w',3200)]),
 ('E','Kết quả · Thất bại','p25 FAIL25 · fx68',[('bat',12),('w',1200),('js',DIE),('w',3200),('q','#revive-end393'),('w',2600)]),
]
def boot(pg):
    pg.goto('file://' + H, timeout=180000); pg.wait_for_timeout(7000)
    pg.evaluate("()=>{try{Admin66.tryCode('SAOBANG-ADMIN-2026',1);Admin66.tryCode('SAOBANG-ADMIN-2026',1);}catch(e){}}"); pg.wait_for_timeout(1500)
    pg.reload(timeout=180000); pg.wait_for_timeout(7000)
    pg.evaluate("()=>{try{Progress.setLocked(false);Campaign36.acquire('craft',13,'','story')}catch{}try{for(let i=0;i<14;i++){try{Workshop.grant({craft:i,fragments:999})}catch{}}}catch{}try{for(const R of SSS_RECIPES){try{Fusion.mergeSSS(...R)}catch(e){}}}catch{}}")
    pg.wait_for_timeout(1500)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    ctx.add_init_script("localStorage.setItem('saobang-gfx-v66','light');")
    pg = ctx.new_page(); pg.set_default_timeout(180000); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    boot(pg); res = []
    for i, (g, name, mod, steps) in enumerate(SC):
        if FILT and not any(x in name for x in FILT.split(',')): continue
        pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(5500); pg.evaluate(PREP); e0 = len(errs); log = []
        for s in steps:
            try:
                if s[0] == 'js': pg.evaluate("()=>{" + s[1] + "}")
                elif s[0] == 'ct': log.append(pg.evaluate("t=>__ct(t)", s[1]))
                elif s[0] == 'q': log.append(pg.evaluate("s=>__q(s)", s[1]))
                elif s[0] == 'w': pg.wait_for_timeout(s[1])
                elif s[0] == 'mc': pg.mouse.click(*s[1])
                elif s[0] == 'bat': pg.evaluate(BAT, s[1]); pg.evaluate("()=>{const q=document.getElementById('q307');if(q)q.style.display='none'}")
            except Exception as ex: log.append('LỖI ' + str(ex).split('\n')[0][:120])
        fn = '%s_%02d.png' % (g, i)
        res_i = i; pg.screenshot(path=OUT + '/' + fn)
        r = {'g': g, 'name': name, 'mod': mod, 'file': fn, 'log': log, 'errs': errs[e0:][:3]}; res.append(r)
        print(g, i, name, log, r['errs'][:1], flush=True)
    json.dump(res, open(OUT + ('/ui_fix.json' if FILT else '/ui.json'), 'w'), ensure_ascii=False, indent=1)
    br.close()
