# V2.6-A · ĐO DPS BỘ 4/4 vs LẮP LẪN cùng bậc trên bia cố định (15 bia đứng yên, Math.random hạt giống cố định).
#  A = chiến cơ Bộ K + giáp + tên lửa + tàu con cùng Bộ K (4/4, vòng lặp đánh dấu → nổ → tên lửa +K bật)
#  B = ĐÚNG cùng 4 món, cùng bậc nhưng tắt hiệu lực Bộ (SET26/LOOP26=false) ≡ lắp lẫn không thành Bộ.
#      (Lắp lẫn bằng món khác Bộ làm lệch sát thương gốc từng món → không đo được riêng phần Bộ.)  MIX=1: B lắp lẫn món khác Bộ thật.
#  Đo tổng sát thương mọi nguồn lên bia trong GIAY giây (mặc định 14). In {a,b,ratio}. Mục tiêu đặc tả: +12..+16 %.
#  Dùng: K=0 GIAY=14 SEED=2611 python3 tests/do_bo26.py <html tuyệt đối>
import sys, os, json
from playwright.sync_api import sync_playwright
H = sys.argv[1]; K = int(os.environ.get('K', '0')); T = float(os.environ.get('GIAY', '14')); SEED26 = int(os.environ.get("SEED", "2611"))
sys.argv = ['x', H]; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v203_v212/t209.py')).read().split("with sync_playwright() as p:")[0])
D = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src/sets_v26.json'), encoding='utf-8'))['sets']
RNG = "Math.random=(()=>{let a=%d>>>0;return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296;};})();" % SEED26
CLEAN = "()=>{document.getElementById('tutorial392')?.remove();window.RULE84=false;window.TITLE84=false;try{Ch9.open=()=>true}catch{};document.querySelectorAll('.m63,.adv70,.st71').forEach(e=>e.hidden=true)}"
MIX = os.environ.get('MIX') == '1'
def run(br, mix, off=False):
    s = D[K]; craft = s['crafts'][0]
    pick = {'armor': s['normal']['armor'][0], 'missiles': (D[(K+1) % len(D)] if mix else s)['normal']['missiles'][0], 'sidearm': (D[(K+2) % len(D)] if mix else s)['normal']['sidearm'][0]}
    pg, errs, _o = setup(br, 'SS'); pg.add_init_script(RNG + ('window.SET26=false;window.LOOP26=false;' if off else '')); pg.reload(); pg.wait_for_timeout(4500); pg.evaluate(CLEAN)
    eq = pg.evaluate("""(a)=>{const [c,pk]=a;Progress.setLocked(false);try{Campaign36.acquire('craft',c,'','story')}catch{};const out={};
      for(const kd in pk){let S=Progress.getState();if(!S.items.some(i=>i.kind===kd&&i.variant===pk[kd]))try{Progress.grantChestGear(pk[kd],'','story')}catch(e){}
        S=Progress.getState();const it=S.items.filter(i=>i.kind===kd&&i.variant===pk[kd]).sort((x,y)=>((y.rank|0)-(x.rank|0)))[0];if(it){Progress.equip(it.id);out[kd]=[it.variant,it.rank|0,it.enhance|0];}}
      try{for(const kd of ['armor','missiles','sidearm'])Gear44.equipSSS&&Gear44.unequipSSS&&Gear44.unequipSSS(kd)}catch{}
      selectCraft(c);launchCraft=c;try{gear=Progress.stats()}catch{};return out}""", [craft, pick])
    pg.evaluate("""()=>{document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value='40';Lobby.hide();reset();if(mode==='pause')mode='play';
      window.__bia=[];for(let r=0;r<3;r++)for(let c=0;c<5;c++)window.__bia.push({x:64+c*88,y:170+r*90,hp:1e9,maxHp:1e9,v:0,type:0,age:0,phase:0,fire:999,dead:false,bia304:true});
      window.__iv=setInterval(()=>{hp=maxHp;superTime=0;try{player.y=760;player.x=240}catch{};for(const e of enemies)if(!e.bia304)e.dead=true;try{bullets.length=0}catch{};enemies.length=0;for(const b of window.__bia){b.dead=false;enemies.push(b)}},20)}""")
    pg.wait_for_timeout(2500)
    st = pg.evaluate("()=>{try{const s=V26A.state(true);return {set:s.set,n:s.n,lv:s.lv}}catch(e){return String(e)}}")
    pg.evaluate("()=>{window.__bia0=window.__bia.reduce((t,b)=>t+(1e9-b.hp),0);window.__c0=V26A.cnt()}")
    pg.wait_for_timeout(int(T * 1000))
    fr = pg.evaluate("()=>{const f1=Combat.factor();const o=window.SET26;window.SET26=false;const f0=Combat.factor();window.SET26=o;return f0?f1/f0:1}")
    r = pg.evaluate("()=>({dm:window.__bia.reduce((t,b)=>t+(1e9-b.hp),0)-window.__bia0,c:(()=>{const a=V26A.cnt(),b=window.__c0;const o={};for(const k in a)o[k]=a[k]-(b[k]||0);return o})()})")
    pg.context.close(); return dict(eq=eq, st=st, fr=fr, **r, err=errs[:2])
# Tỉ lệ TẤT ĐỊNH (mặc định): đo trong cùng 1 lần chạy A → hệ số Công Bộ (Combat.factor bật/tắt SET26) × sát thương vòng lặp
#  (dm / (dm − phần cộng thêm của vòng lặp)). Không phụ thuộc nhịp khung của máy đo (A/B 2 lần chạy dao động ±25 % trên máy không GPU).
#  AB=1: chạy thêm B (tắt Bộ, hoặc MIX=1 lắp lẫn) để so thô.
with sync_playwright() as p:
    br = p.chromium.launch()
    A = run(br, False); ex = (A['c'].get('ex') or 0)
    det = A['fr'] * (A['dm'] / (A['dm'] - ex) if A['dm'] > ex else 1)
    out = {'k': K, 'a': A, 'det': round(det, 4), 'loop': round(ex / max(1e-9, A['dm'] - ex), 4)}
    if os.environ.get('AB') == '1':
        B = run(br, True) if MIX else run(br, False, True); out['b'] = B; out['ratio'] = round(A['dm'] / B['dm'], 4) if B['dm'] else 0
    br.close()
    print(json.dumps(out, ensure_ascii=False), flush=True)
