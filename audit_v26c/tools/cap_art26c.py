# V2.6-C · TỔNG KIỂM KÊ · Phần 2a: bảng tranh lấy ĐÚNG dữ liệu game đang chạy (không sửa logic).
#  python3 audit_v26c/tools/cap_art26c.py <html tuyệt đối> <thư mục ra>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from boot import boot
from playwright.sync_api import sync_playwright
H, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
JS = r"""async(which)=>{
 const W=t=>new Promise(r=>setTimeout(r,t));
 const ld=src=>new Promise(r=>{if(!src){r(null);return;}const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=src;});
 const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const cell=async(name,key,src,h=150)=>{const i=await ld(src);return `<div class="c"><div class="im" style="height:${h}px">${i?`<img src="${src}">`:'<i>THIẾU</i>'}</div><b>${esc(name)}</b><small>${esc(key)}</small><em>${i?i.naturalWidth+'×'+i.naturalHeight:'—'}</em></div>`;};
 const cv2=(c,name,key,h=150)=>`<div class="c"><div class="im" style="height:${h}px"><img src="${c.toDataURL()}"></div><b>${esc(name)}</b><small>${esc(key)}</small><em>vẽ lúc chạy</em></div>`;
 const row=(lab,cs)=>`<div class="r"><div class="rl">${lab}</div>${cs.join('')}</div>`;
 const S=[];let title='';const pn=i=>{try{return Fighters28.profiles[i].name}catch{return '#'+(i+1)}};
 const NC=window.NC14||14,NT=window.NCT||8;
 if(which==='ship'){title='14 CHIẾN CƠ — SHIP118[i][bậc] (thân dùng trong trận) · Thường / Lam / Tím / SS / Tím Bạo Tẩu';
  for(let i=0;i<NC;i++){const D=SHIP118[String(i)]||{};const cs=[];for(const [f,l] of [['thuong','Thường'],['lam','Lam'],['tim','Tím'],['ss','SS'],['tim_bt','Tím · Bạo Tẩu']])cs.push(await cell(l,'SHIP118['+i+'].'+f,D[f],130));S.push(row('#'+(i+1)+'<br>'+esc(pn(i)),cs));}}
 if(which==='ct'){title='8 CHIẾN THẦN — chiến cơ 3 mốc (EVO21_IMG ct*_f1..3) · robot ảnh tĩnh ct*_r3 · robot MechaRig2D (RIG25API.drawCT, tư thế nghỉ)';
  for(let i=0;i<NT;i++){let n='CT'+(i+1);try{n=SSSGame.name(i)||n}catch{};const cs=[];for(const m of [1,2,3])cs.push(await cell(['','+0..+2','+3..+9','+10'][m],'ct'+(i+1)+'_f'+m,EVO21_IMG['ct'+(i+1)+'_f'+m],150));
   cs.push(await cell('robot tĩnh','ct'+(i+1)+'_r3',EVO21_IMG['ct'+(i+1)+'_r3'],170));
   for(const tier of [0,2]){const c=document.createElement('canvas');c.width=240;c.height=240;const g=c.getContext('2d');let ok=false;try{ok=RIG25API.drawCT(g,i,120,120,236,{t:1.3,bank:0,open:.3,react:.25,asm:null,tier});}catch(e){}cs.push(ok?cv2(c,'rig mốc '+(tier?'+10':'+0'),'RIG25API.drawCT('+i+')',170):await cell('rig','RIG25API.drawCT('+i+') → false',null,170));}
   S.push(row('CT'+(i+1)+'<br>'+esc(n),cs));}}
 if(which==='gear'){title='8 BỘ TRANG BỊ — món thường (món mẹ) + SSS +10 (Evo21.sssIcon) · nguồn ảnh ghi dưới ô';
  const sets=(window.V26A&&V26A.SETS)||[];const nm=id=>{try{return GearCatalog[id].name}catch{return id}};
  const ico=(k,id)=>{const g=(typeof GEAR44_ASSETS!=='undefined'?GEAR44_ASSETS:{}),E=(typeof EVO21_IMG!=='undefined'?EVO21_IMG:{});if(k==='armor'){const kk=g[id+'_icon']?id+'_icon':g[id+'_icon1']?id+'_icon1':null;return [kk?g[kk]:null,kk||'—'];}if(k==='missiles')return [E['tl_'+id+'_i3']||E['tl_'+id+'_3']||g[id+'_icon1'],E['tl_'+id+'_i3']?'tl_'+id+'_i3':E['tl_'+id+'_3']?'tl_'+id+'_3':id+'_icon1'];return [E['wg_'+id+'_3']||g[id+'_icon1'],E['wg_'+id+'_3']?'wg_'+id+'_3':id+'_icon1'];};
  for(const s of sets){const cs=[];for(const k of ['armor','missiles','sidearm']){for(const id of (s.normal||{})[k]||[]){const [u,key]=ico(k,id);cs.push(await cell(nm(id),key,u,96));}const sid=(s.sss||{})[k];let u=null,uk=sid+' +10 (Evo21.sssIcon)';try{u=Evo21.sssIcon(sid,2)}catch{};if(!u){const g=(typeof GEAR44_ASSETS!=='undefined'?GEAR44_ASSETS:{});u=g[sid+'_icon1']||g[sid+'_icon']||null;uk=sid+'_icon1 (không có ảnh theo mốc)';}let n=sid;try{n=Gear44.defs().find(d=>d.id===sid).name}catch{};cs.push(await cell('SSS · '+n,uk,u,96));}
   S.push(row('BỘ '+s.id+'<br>'+esc(s.ten)+'<br><span style="color:'+((s.col||[])[0]||'#fff')+'">■</span> '+esc(s.mau||''),cs));}}
 if(which==='boss'){title='BOSS — BOSS82_ART (3 pha + chân dung) theo ORDER đang dùng';
  const A=(typeof BOSS82_ART!=='undefined'?BOSS82_ART:{});const meta=A.meta||{};const ids=[...new Set(Object.keys(A).filter(k=>k!=='meta').map(k=>k.replace(/_(p\d|portrait)$/,'')))];for(const id of ids){const cs=[];for(const k of ['p1','p2','p3','portrait'])cs.push(await cell(k,id+'_'+k,A[id+'_'+k],170));const st=Object.keys(meta).filter(n=>meta[n].id===id);let nm='';try{nm=(window.BOSSNAME80||{})[st[0]]||''}catch{};S.push(row(id+'<br><small>'+esc(nm)+'<br>ải '+(st.join(', ')||'— (xoay vòng)')+'</small>',cs));}}
 if(which==='nen'){title='NỀN CHƯƠNG — NEN194_ART (xa / giữa / gần) + PKC26_IMG (Dung Nham / Băng)';
  const A=(typeof NEN194_ART!=='undefined'?NEN194_ART:window.NEN194_ART)||{};for(let c=1;c<=10;c++){const cs=[];for(const l of ['xa','giua','gan'])cs.push(await cell(l,'ch'+c+'_'+l,A['ch'+c+'_'+l],200));S.push(row('Chương '+c,cs));}
  const P=(typeof PKC26_IMG!=='undefined'?PKC26_IMG:window.PKC26_IMG)||{};const cs=[];for(const k of Object.keys(P))cs.push(await cell(k,'PKC26_IMG.'+k,P[k],200));if(cs.length)S.push(row('PKC26 nền<br>parallax',cs));}
 document.body.innerHTML=`<style>body{margin:0;background:#070b16;color:#cfe6ff;font:12px sans-serif}h1{margin:0;padding:12px 16px;font-size:20px;background:#0f1a33;color:#ffd56a}.r{display:flex;gap:6px;padding:6px 10px;border-bottom:1px solid #1d2b4a;align-items:flex-start}.rl{width:120px;flex:none;font-weight:700;color:#9fd7ff;padding-top:8px}.c{width:170px;flex:none;background:#0b1328;border:1px solid #1f2f52;border-radius:6px;padding:4px;text-align:center}.im{display:flex;align-items:center;justify-content:center;background:repeating-conic-gradient(#0d1730 0 25%,#101c38 0 50%) 0 0/16px 16px}.im img{max-width:100%;max-height:100%;object-fit:contain}.im i{color:#ff6b6b;font-weight:700}.c b{display:block;margin-top:3px;color:#fff}.c small{display:block;color:#7f9cc4;font-size:10px;word-break:break-all}.c em{display:block;color:#5fd4a0;font-size:10px;font-style:normal}</style><h1>${title}</h1>${S.join('')}`;
 window.scrollTo(0,0);return S.length;}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--allow-file-access-from-files'])
    pg = br.new_page(viewport={'width': 1300, 'height': 900}); boot(pg, H)
    for w in (os.environ.get('W') or 'ship,ct,gear,boss,nen').split(','):
        pg.goto('file://' + H + '?nopop', timeout=180000); pg.wait_for_timeout(6500)
        pg.evaluate("()=>{mode='menu';try{Lobby.hide()}catch{};for(const id of ['game'])void 0;}")
        n = pg.evaluate(JS, w); pg.wait_for_timeout(800)
        pg.screenshot(path=OUT + '/art_' + w + '.png', full_page=True); print(w, n, flush=True)
    br.close()
