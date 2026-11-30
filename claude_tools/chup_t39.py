# V2.6-A · chụp phần trận cho bảng T39: python3 claude_tools/chup_t39.py <html> <ra>
#  ra/: hud_hit.png (tia tóe + thanh máu mini + cảnh báo !) · sh0/1/2.png (khiên 3 cấp) · crest.png (chớp CHIẾN THẮNG) · bt_thuong.png · bt_ct.png
import sys,os,json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));H=sys.argv[1];O=sys.argv[2];os.makedirs(O,exist_ok=True)
from playwright.sync_api import sync_playwright
from PIL import Image
CAP=ROOT+'/claude_tools/ui_audit/cap_ui.py';__file__=CAP;_a=sys.argv;sys.argv=['x',H,'/tmp/t39c']
exec(open(CAP).read().split("with sync_playwright() as p:")[0]);sys.argv=_a
D=json.load(open(ROOT+'/src/sets_v26.json'));K=4;S=D['sets'][K]
ROB="""(()=>{const i=%d;const PP=[[5,8],[10,11],[7,9],[12,12],[2,6],[0,3],[1,4]];localStorage.setItem('saobang-robots-v1',JSON.stringify({unlocked:[],selected:'sss:'+i,supers:[0,1,2,3,4,5,6].map(k=>({key:'sss:'+k,model:k,a:PP[k][0],b:PP[k][1],form:0})),fusionVersion:2}));localStorage.setItem('saobang-hop4309-v1','1');
 try{const k='saobang-gear-sss-v2';const o=JSON.parse(localStorage[k]||'null')||{v:2,owned:{},bind:{},wk:{w:0,n:0},pay:null,l4:1};o.v=2;o.l4=o.l4||1;for(const id of %s)o.owned[id]={lv:5,at:1};localStorage[k]=JSON.stringify(o);}catch(e){}})()"""%(K,json.dumps(list(S['sss'].values())))
GRANT="""(a)=>{const [k,nv]=a;Progress.setLocked(false);for(const kd in nv){const S=Progress.getState();if(!S.items.some(i=>i.kind===kd&&nv[kd].includes(i.variant))){try{Progress.grantChestGear(nv[kd][0],'','story')}catch(e){}}}V26A.quick(k);}"""
def crop(src,dst,cx,cy,w,h,k=None):
    im=Image.open(src);sc=im.width/390;im.crop((int((cx-w/2)*sc),int((cy-h/2)*sc),int((cx+w/2)*sc),int((cy+h/2)*sc))).save(dst)
def battle(pg,st=14):
    pg.evaluate("()=>{try{Progress.canStart=()=>true}catch{}}");start(pg,st);pg.evaluate("()=>{invuln=1e9;window.__iv39=setInterval(()=>{try{hp=maxHp;player.x=240;player.y=Math.min(player.y,700)}catch(e){}},40)}")
ONLY=os.environ.get('ONLY','hud,sh,bt,crest').split(',')
with sync_playwright() as p:
    br=p.chromium.launch()
    if 'hud' in ONLY:
      # 1) tia tóe + thanh máu mini + cảnh báo ! + HUD
     pg,errs=setup2(br,'S');pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP);battle(pg,int(os.environ.get('STH','25')));pg.wait_for_timeout(2500)
     # quái lớn / tinh anh trâu ×40 (chỉ để chụp) → kịp thấy thanh máu mini + cảnh báo !; chụp lúc có cả cảnh báo lẫn quái lớn đã trúng đạn
     pg.evaluate("()=>{setInterval(()=>{try{for(const e of enemies)if((e.large||e.elite)&&!e.__t39){e.__t39=1;e.hp*=40;e.maxHp=Math.max(e.maxHp||0,e.hp);}}catch{}},16)}")
     W1="""()=>new Promise(res=>{const t0=performance.now();const iv=setInterval(()=>{if(document.querySelector('.wt307 .wl26')||performance.now()-t0>20000){clearInterval(iv);setTimeout(()=>res(!!document.querySelector('.wt307')),120);}},30);})"""
     B1="""()=>new Promise(res=>{const t0=performance.now();const iv=setInterval(()=>{let b=0;try{for(const e of enemies)if(!e.dead&&(e.large||e.elite)&&e.y>60&&e.y<700){e.maxHp=Math.max(e.maxHp||0,e.hp);if(e.hp>=e.maxHp*.95)e.hp=e.maxHp*.45;b++;}}catch{}if(b||performance.now()-t0>20000){clearInterval(iv);res(b);}},30);})"""
     w=pg.evaluate(W1);pg.screenshot(path=O+'/hud_warn.png');b=pg.evaluate(B1);pg.screenshot(path=O+'/hud_hit.png');print('hud',w,b,pg.evaluate("()=>V26A.cnt()"));print('hud',errs[:2],flush=True);pg.context.close()
    if 'btn' in ONLY:
     # 3 trạng thái nút buồng lái + cận cảnh thanh trên / cụm đáy / ô buff
     pg,errs=setup2(br,'S');pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP);battle(pg,14);pg.wait_for_timeout(3000)
     pg.screenshot(path=O+'/btn_day.png')
     pg.evaluate("()=>{const m=document.getElementById('missile-action');m.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));m.click();}");pg.wait_for_timeout(700)
     pg.screenshot(path=O+'/btn_nap.png')
     # T39b: vòng sáng 0,35 s khi chạm Bom (chụp ở ~90 ms: vòng đang nở)
     pg.add_style_tag(content='i.rg26.go{animation-delay:-.1s!important;animation-play-state:paused!important}');pg.evaluate("()=>{const b=document.getElementById('bomb');b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}");pg.wait_for_timeout(120);pg.screenshot(path=O+'/btn_ring.png')
     r=pg.evaluate("()=>{const b=document.getElementById('bomb').getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]}")
     pg.add_style_tag(content='html.hud26b body #bomb{scale:.92!important;animation:none!important}html.hud26b body #bomb::after{background:radial-gradient(circle,rgba(255,255,255,.75),rgba(255,255,255,0) 70%)!important}')
     pg.wait_for_timeout(120);pg.screenshot(path=O+'/btn_cham.png');print('btn',pg.evaluate("()=>HUD26BS.cnt().st"),errs[:2],flush=True);pg.context.close()
    if 'cmp' in ONLY:
     # trước/sau cùng ải, cùng thời điểm (HTML trong biến CMP_HTML là bản cũ)
     for tag,hh in (('truoc',os.environ.get('CMP_HTML','')),('sau',H)):
      if not hh:continue
      pg,errs=setup2(br,'S');pg.goto('file://'+hh+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP);battle(pg,14);pg.wait_for_timeout(4200);pg.screenshot(path=O+'/cmp_'+tag+'.png');print('cmp',tag,errs[:2],flush=True);pg.context.close()
    if 'sh' in ONLY:
     # 2) khiên 3 cấp
     for lv in (0,1,2):
         pg,errs=setup2(br,'S');pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP);pg.evaluate(GRANT,[K,S['normal']])
         pg.evaluate("(l)=>{window.__sh26lv=l}",lv);battle(pg);pg.wait_for_timeout(1500);pg.evaluate("()=>{try{bulletShieldTime=60}catch(e){}}");pg.wait_for_timeout(600)
         pg.screenshot(path=O+'/sh_full.png');r=pg.evaluate("()=>({x:player.x*canvas.getBoundingClientRect().width/W,y:player.y*canvas.getBoundingClientRect().width/W})")
         crop(O+'/sh_full.png',O+'/sh%d.png'%lv,r['x'],r['y'],170,170);print('sh',lv,errs[:2],flush=True);pg.context.close()
    if 'bt' in ONLY:
     # 3) Bạo Tẩu Bộ Thường (cánh mini tàu con) · Bộ Chiến Thần (robot + 2 vệ tinh)
     for tag,rob in (('bt_thuong',False),('bt_ct',True)):
         pg,errs=setup2(br,'S')
         if rob:pg.add_init_script(ROB)
         pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP);pg.evaluate(GRANT,[K,S['normal']])
         pg.evaluate("()=>{window.__tier26=2;Hop309.enh=function(){return 10};try{Hop309.refreshAtlas()}catch(e){}}")
         battle(pg);pg.wait_for_timeout(2000)
         for _ in range(4):
             pg.evaluate("()=>{try{if(!(superTime>2))activateSuper()}catch(e){}}");pg.wait_for_timeout(900)
             if pg.evaluate("()=>{try{return superTime>2}catch(e){return false}}"):break
         pg.wait_for_timeout(1300);pg.screenshot(path=O+'/'+tag+'_full.png')
         r=pg.evaluate("()=>({x:player.x*canvas.getBoundingClientRect().width/W,y:player.y*canvas.getBoundingClientRect().width/W,st:V26A.state(true).lv,sat:V26A.satActive(),mini:V26A.cnt().mini})")
         crop(O+'/'+tag+'_full.png',O+'/'+tag+'.png',r['x'],r['y']-40,340,300);print(tag,json.dumps(r),errs[:2],flush=True);pg.context.close()
    if 'go' in ONLY:
     # T39b: READY (cyan) → GO! (cam vàng) · 3 mũi tên V trước băng cảnh báo · mưa tinh thể khi nổ boss
     pg,errs=setup2(br,'S');pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP);battle(pg,14);pg.wait_for_timeout(1500)
     for tag,u in (('go_ready',.26),('go_go',.62)):
         pg.evaluate("(u)=>{window.__go24u=u}",u);pg.wait_for_timeout(150);pg.screenshot(path=O+'/'+tag+'.png')
     pg.evaluate("()=>{window.__go24u=null}")
     pg.evaluate("()=>{window.__v24eNow=5000;V24EAPI.S.arr=5000-.29;V24EAPI.S.bw=5000+.11;V24EAPI.S.bwName='THỬ'}");pg.wait_for_timeout(200);pg.screenshot(path=O+'/arr.png')
     pg.evaluate("()=>{window.__v24eNow=5000.5}");pg.wait_for_timeout(150);pg.screenshot(path=O+'/arr_band.png');pg.evaluate("()=>{window.__v24eNow=null;V24EAPI.S.arr=-9;V24EAPI.S.bw=-9}")
     print('go',errs[:2],flush=True);pg.context.close()
    if 'rain' in ONLY:
     pg,errs=setup2(br,'S');pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP)
     pg.evaluate("()=>{try{for(let s=1;s<20;s++){if(!Progress.getState().cleared.includes(s))Progress.rewardStage(s)}}catch(e){}}")
     battle(pg,20);pg.wait_for_timeout(1500);pg.evaluate("()=>{try{startBoss()}catch{}}")
     pg.evaluate("()=>new Promise(r=>{const t0=performance.now();const iv=setInterval(()=>{if((boss&&boss.y>=110)||performance.now()-t0>14000){clearInterval(iv);setTimeout(r,900)}},100)})")
     pg.evaluate("()=>{beams.length=0;bullets.length=0;boss.hp=0;boss.dead=true}");pg.wait_for_timeout(260);pg.screenshot(path=O+'/rain.png')
     print('rain',pg.evaluate("()=>FX26BS.cnt().cry|0"),errs[:2],flush=True);pg.context.close()
    if 'crest' in ONLY:
     # 4) chớp CHIẾN THẮNG
     pg,errs=setup2(br,'S');pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP)
     pg.evaluate("()=>{try{for(let s=1;s<20;s++){if(!Progress.getState().cleared.includes(s))Progress.rewardStage(s)}}catch(e){}}")
     battle(pg,20);pg.wait_for_timeout(1500);pg.evaluate("()=>{try{startBoss()}catch{}}")
     pg.evaluate("()=>new Promise(r=>{const t0=performance.now();const iv=setInterval(()=>{if((boss&&boss.y>=110)||performance.now()-t0>14000){clearInterval(iv);setTimeout(r,900)}},100)})")
     pg.evaluate("()=>{clearInterval(window.__iv39);beams.length=0;bullets.length=0;boss.dead=true;finishStage36(true)}");pg.wait_for_timeout(1650);pg.screenshot(path=O+'/crest.png')
     print('crest',pg.evaluate("()=>window.__win26|0"),errs[:2],flush=True);pg.context.close()
