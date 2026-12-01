# V2.6-B · chụp cho bảng T40 (Bộ #8 Lôi Thần Phong Bạo): python3 claude_tools/chup_t40.py <html tuyệt đối> <ra>   [ONLY=kho,tran,bt,ct8,moc,ct4]
#  kho.png            Kho: tau14 + 3 món Bộ #8 (4 ô, thẻ BỘ 8, dòng cộng hưởng, nhãn LV)
#  tran.png           trận tau14 Bộ #8 4/4: 2 tàu con ngang vai, cụm nút trái + nút vàng phải, đáy thoáng (tàu ở biên đáy), ô buff có số
#  tran_bt.png        như trên lúc Bạo Tẩu
#  ct8_thang/lach.png CT8 dạng robot bay thẳng / lách gắt (khớp vai)
#  moc_<t>.png        mốc +0 / +5 / +10: CT8 robot + 3 SSS Phong Bạo (tàu con / tên lửa SSS theo mốc) đang xả đạn
#  cau.png            Lôi Cầu (tau14 dạng chiến cơ, giáp SSS Phong Bạo) · ct4.png CT4 robot mặc Trang phục Truyền Thuyết (4 drone nhuộm) · cau.png Lôi Cầu 3 vành vàng (giáp SSS Phong Bạo)
import sys, os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); HTML = sys.argv[1]; O = sys.argv[2]; os.makedirs(O, exist_ok=True)
sys.path.insert(0, ROOT)
from playwright.sync_api import sync_playwright
_t193 = open(ROOT + '/claude_tools/do_dac/t193.py').read().split('# ---------------- V190')[0]
_a = sys.argv; sys.argv = ['x', HTML, '40']; exec(_t193); sys.argv = _a
_t209 = open(ROOT + '/tests/v203_v212/t209.py').read(); exec(_t209[_t209.find('def start'):_t209.find('with sync_playwright')])
ONLY = os.environ.get('ONLY', 'kho,tran,bt,ct8,moc,cau,ct4').split(',')
PREP = "()=>{document.getElementById('tutorial392')?.remove();window.RULE84=false;window.TITLE84=false;try{Ch9.open=()=>true}catch{}}"
HIDE = '#q307,#tutorial392,.m63:not(.keep40){display:none!important}'
EQ8 = """(sss)=>{Progress.setLocked(false);try{Campaign36.acquire('craft',13,'','story')}catch(e){};selectCraft(13);launchCraft=13;const S0=()=>Progress.getState();
  const eq=v=>{try{Progress.grantChestGear(v,'','story')}catch(e){}const it=S0().items.find(i=>i.variant===v);if(it)Progress.equip(it.id);};eq('storm_a');eq('storm_m');eq('storm_s');
  if(sss){try{for(const id of ['sss_storm_aegis','sss_storm_missile','sss_storm_pod'])Gear44.equipSSS&&Gear44.equipSSS(id)}catch(e){}}try{gear=Progress.stats()}catch{};return (gear.equipment||[]).map(i=>i.variant)}"""
SSS_SEED = """(()=>{try{const k='saobang-gear-sss-v2';const o=JSON.parse(localStorage[k]||'null')||{v:2,owned:{},bind:{},wk:{w:0,n:0},pay:null,l4:1};o.v=2;o.l4=o.l4||1;
 for(const id of ['sss_storm_aegis','sss_storm_missile','sss_storm_pod'])o.owned[id]={lv:5,at:1};localStorage[k]=JSON.stringify(o);}catch(e){}})()"""
ROB = """(()=>{const PP=[[5,8],[10,11],[7,9],[12,12],[2,6],[0,3],[1,4],[13,1]];localStorage.setItem('saobang-robots-v1',JSON.stringify({unlocked:[],selected:'sss:%d',
 supers:PP.map((p,k)=>({key:'sss:'+k,model:k,a:p[0],b:p[1],form:0}))}));})()"""
def page(br, init=()):
    cx = br.new_context(viewport={'width': 393, 'height': 852}, device_scale_factor=2); cx.add_init_script("localStorage.setItem('saobang-gfx-v66','light');")
    for s in init: cx.add_init_script(s)
    class _B:
        def new_page(self, **k): return cx.new_page()
    pg, errs, o = setup(_B(), 'SS'); pg.add_style_tag(content=HIDE); return pg, errs
def battle(pg, st=12, robot=False):
    pg.evaluate("()=>{try{Progress.canStart=()=>true}catch{}}"); start(pg, st)
    pg.evaluate("()=>{invuln=1e9;window.__iv40=setInterval(()=>{try{hp=maxHp}catch(e){}},100)}")
def info(pg):
    return pg.evaluate("""()=>{const r=canvas.getBoundingClientRect(),k=r.width/W,q=e=>{const el=document.getElementById(e);if(!el||!el.offsetParent)return null;const b=el.getBoundingClientRect();return [Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height)];};
      let P=[];try{P=Battle28.support().map(p=>[Math.round(p.x-player.x),Math.round(p.y-player.y)])}catch{}
      return {pl:[Math.round(player.x),Math.round(player.y)],H,bot:typeof pilotBot26==='function'?pilotBot26():null,k:+k.toFixed(3),pods:P,pod8:window.POD8Y,
        bomb:q('bomb'),skill:q('missile-action'),ult:q('robot-skill'),bt:q('bt26'),vk:q('ult72-btn'),buf:[...document.querySelectorAll('#bs25 i')].map(i=>i.textContent),b8:BO8API.cnt(),hud:HUD26BS.cnt().bt}}""")
with sync_playwright() as p:
    br = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    if 'kho' in ONLY:
        pg, errs = page(br); print('kho eq', pg.evaluate(EQ8, False))  # Bộ THƯỜNG 4/4 (không SSS)
        pg.evaluate("()=>{try{Nav74.tab('home')}catch{};document.querySelector('[data-ck9=kho]')?.click()}"); pg.wait_for_timeout(2500)
        pg.screenshot(path=O + '/kho.png')
        print('kho', pg.evaluate("""()=>({slots:[...document.querySelectorAll('#hb-body .hb-slot')].filter(s=>s.offsetParent).map(s=>{const a=s.querySelector('[class*=gear25-]');return [(s.querySelector('small')||{}).textContent,a?String(a.className).slice(0,90):'',a?getComputedStyle(a).backgroundImage.slice(0,40):'']}),
          cb:(document.querySelector('.cb9')||{}).textContent,set:(document.querySelector('.st26b,.v26k,[class*=set26]')||{}).textContent})"""), errs[:3], flush=True)
        pg.context.close()
    for tag in (('tran', 'bt') if ('tran' in ONLY or 'bt' in ONLY) else ()):
        if tag not in ONLY: continue
        pg, errs = page(br); print(tag, 'eq', pg.evaluate(EQ8, False)); battle(pg); pg.wait_for_timeout(2500)
        # tàu đứng ở biên đáy (giữ chỗ bằng pointerTarget) + 1 buff đếm ngược (khiên 19 s)
        pg.evaluate("()=>{window.__pin40=setInterval(()=>{try{player.x=240;player.y=H-pilotBot26();pointerTarget=null;}catch(e){}},16);try{bulletShieldTime=19}catch(e){}}")
        if tag == 'bt': pg.evaluate("()=>{try{activateSuper()}catch(e){}}")
        pg.wait_for_timeout(2600); pg.screenshot(path=O + '/%s.png' % ('tran' if tag == 'tran' else 'tran_bt'))
        print(tag, json.dumps(info(pg), ensure_ascii=False), errs[:3], flush=True); pg.context.close()
    def robot(pg, i, adv, pre=''):
        pg.add_init_script(ROB % i + ";localStorage.setItem('saobang-hop4309-v1','1');")
        for _att in range(3):
            pg.goto('file://' + f + '?nopop'); pg.wait_for_timeout(4000); pg.evaluate(PREP); pg.add_style_tag(content=HIDE)
            pg.evaluate("(a)=>{window.__adv=a;Hop309.enh=function(){return window.__adv};try{Hop309.refreshAtlas()}catch(e){}}", adv)
            if pre: pg.evaluate(pre)
            battle(pg, 14); pg.wait_for_timeout(2000)
            for _ in range(6):
                pg.evaluate("()=>{try{if(mode==='pause')mode='play';if(!(activeRobot&&superTime>2))activateSuper()}catch(e){}}"); pg.wait_for_timeout(900)
                if pg.evaluate("()=>{try{return !!(activeRobot&&superTime>2&&RIG25API.cnt().ct>0)}catch(e){return false}}"): return True
        return False
    KEEP = "()=>{window.__keep40=setInterval(()=>{try{if(superTime<4)superTime=6;hp=maxHp}catch(e){}},100)}"
    if 'ct8' in ONLY:
        pg, errs = page(br); ok = robot(pg, 7, 10); pg.evaluate(KEEP)
        pg.evaluate("()=>{window.__mv40=setInterval(()=>{try{player.x=240;player.y=Math.min(player.y,640)}catch(e){}},16)}"); pg.wait_for_timeout(1400)
        pg.screenshot(path=O + '/ct8_thang.png')
        # lách gắt: trượt ngang ~900 px/s qua lại, chụp giữa cú lách
        pg.evaluate("()=>{clearInterval(window.__mv40);let d=1;window.__mv40=setInterval(()=>{try{player.x+=d*15;if(player.x>400)d=-1;if(player.x<80)d=1;player.y=Math.min(player.y,640)}catch(e){}},16)}")
        pg.wait_for_timeout(1250)
        pg.evaluate("()=>new Promise(r=>{let px=player.x;const t0=performance.now();const iv=setInterval(()=>{const x=player.x;if((Math.abs(x-240)<12&&Math.abs(x-px)>4)||performance.now()-t0>4000){clearInterval(iv);r();}px=x;},8);})")
        pg.screenshot(path=O + '/ct8_lach.png')
        print('ct8', ok, pg.evaluate("()=>({robot:!!activeRobot,model:activeRobot&&activeRobot.model,x:Math.round(player.x),y:Math.round(player.y),ct:RIG25API.cnt().ct,k:+(canvas.getBoundingClientRect().width/W).toFixed(3)})"), errs[:3], flush=True)
        pg.context.close()
    if 'moc' in ONLY:
        M = "()=>{const M={armor:'sss_storm_aegis',missiles:'sss_storm_missile',sidearm:'sss_storm_pod'};const o=Gear44.activeId;Gear44.activeId=k=>M[k]||o(k);}"
        for adv, ts in ((0, 0), (5, 1), (10, 2)):
            pg, errs = page(br, [SSS_SEED]); pg.evaluate(EQ8, False)
            ok = robot(pg, 7, adv, M.replace('()=>{', '()=>{window.__ts21=%d;' % ts) )
            pg.evaluate(EQ8, False); pg.evaluate(KEEP); pg.evaluate("()=>{window.__mv40=setInterval(()=>{try{player.x=240;player.y=Math.min(player.y,640)}catch(e){}},16)}")
            pg.wait_for_timeout(2300); pg.screenshot(path=O + '/moc_%d.png' % adv)
            print('moc', adv, ok, pg.evaluate("()=>({robot:!!activeRobot,ts:window.__ts21,enh:Hop309.enh(),aeg:BO8API.aegisOn(),cau:BO8API.cnt().cau,pod:BO8API.cnt().pod,eq:(gear.equipment||[]).map(i=>i.variant)})"), errs[:3], flush=True)
            pg.context.close()
    if 'cau' in ONLY:
        # Lôi Cầu 3 vành vàng: tau14 dạng chiến cơ, giáp SSS Thiên Lôi Thái Cực (sss_storm_aegis) xuất chiến
        pg, errs = page(br, [SSS_SEED]); pg.evaluate(EQ8, False)
        pg.evaluate("()=>{const o=Gear44.activeId;Gear44.activeId=k=>k==='armor'?'sss_storm_aegis':o(k);}"); battle(pg)
        pg.evaluate("()=>{window.__pin40=setInterval(()=>{try{player.x=240;player.y=700;pointerTarget=null}catch(e){}},16)}"); pg.wait_for_timeout(2600)
        pg.screenshot(path=O + '/cau.png'); print('cau', pg.evaluate("()=>({aeg:BO8API.aegisOn(),cau:BO8API.cnt().cau,k:+(canvas.getBoundingClientRect().width/W).toFixed(3)})"), errs[:3], flush=True)
        pg.context.close()
    if 'ct4' in ONLY:
        SK = """()=>{const S=L8309.S;S.unl=S.unl||{};if(Array.isArray(S.unl))S.unl.push('o:legend');else S.unl['o:legend']=1;S.o=S.o||{};S.o.ship='legend';try{L8309.save()}catch(e){}
          const o=L8309.wear('ship');let n=0;for(let k=0;k<6;k++)n+=RIG25API.prebake(o)||0;return [o.id,n];}"""
        pg, errs = page(br); ok = robot(pg, 3, 10, SK); pg.evaluate(KEEP)
        pg.evaluate("()=>{window.__mv40=setInterval(()=>{try{player.x=240;player.y=Math.min(player.y,640)}catch(e){}},16)}"); pg.wait_for_timeout(1500)
        pg.screenshot(path=O + '/ct4.png')
        print('ct4', ok, pg.evaluate("()=>{const L=(RIG25API.J.ct['4'].drones||[]).map(d=>{const m=RIG25API.img(d.img);return !!(m&&m.__k8&&m.__k8.legend)});return {wear:L8309.wear('ship').id,drones:L}}"), errs[:3], flush=True)
        pg.context.close()
    br.close()
