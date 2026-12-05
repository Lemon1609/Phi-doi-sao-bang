'use strict';
// V3.0 · DEV TEST MODE (chủ dự án 05/12): bảng thử ẩn trong CÀI ĐẶT — chạm dòng PHIÊN BẢN 5 lần → hiện công tắc CHẾ ĐỘ THỬ.
//  Chạy trên dữ liệu NHÁP (dev30pre.js): bật = chép dữ liệu thật sang vùng nháp; tắt = xóa vùng nháp → dữ liệu thật nguyên vẹn; không đồng bộ đám mây.
//  Bảng: chọn Set #1–#13 (chiến cơ + 3 món thường) hoặc 7 Bộ Chiến Thần #G0 · #G-A1 · #G-A2 · #G1–#G4 (+ 3 Trang bị Hợp Thể) · bậc T1–T4 · +0..+10 · Lv 1/50/100 (kẹp theo trần bậc)
//   · Bạo Tẩu ngay / vô hạn · gọi Boss · laser đỏ · Xung Kích ×2 (mưa tinh thể) · Bất tử · thanh hiệu năng (FPS thật · DPR · hạt Bạo Tẩu).
//  API thử: window.DEV30API.
(function(){
 const R=window.DEV30RAW,ON=!!window.DEV30,VER='__DUNG__';
 const T=m=>{try{toast(m);}catch{}};
 const md=()=>{try{return mode;}catch{return '';}};
 const inB=()=>{const m=md();return m==='play'||m==='pause';};
 const J=(k,d)=>{try{const v=JSON.parse(localStorage.getItem(k)||'null');return v==null?d:v;}catch{return d;}};
  const PEND={};const WS=(k,v)=>{PEND[k]=JSON.stringify(v);};
 const ss={get:k=>{try{return sessionStorage.getItem(k);}catch{return null;}},set:(k,v)=>{try{v==null?sessionStorage.removeItem(k):sessionStorage.setItem(k,v);}catch{}}};
 // ---------- bật / tắt vùng nháp ----------
 function enable(){if(!R||ON)return false;const ks=R.keys().filter(k=>!k.startsWith(R.P));for(const k of ks){const v=R.get(k);if(v!=null)R.set(R.P+k,v);}R.set(R.F,'1');ss.set('dev30-open','1');T('🧪 CHẾ ĐỘ THỬ: đã chép '+ks.length+' khóa sang vùng nháp');setTimeout(()=>location.reload(),300);return ks.length;}
 function disable(){if(!R||!ON)return false;try{R.stop&&R.stop();}catch{}const ks=R.keys().filter(k=>k.startsWith(R.P));for(const k of ks)R.rm(k);ss.set('dev30-open',null);ss.set('dev30-after',null);T('🧪 Đã tắt chế độ thử · về dữ liệu thật');setTimeout(()=>location.reload(),300);return ks.length;}
 // ---------- áp cấu hình (chỉ trong vùng nháp) ----------
 const BASE=[0,1,2,6],CAPN=[25,35,45,50,55,60,75,80,85,90,95,100],PMAX=[0,0,3,5],GR=['D','C','B','SS'];
 const Eof=n=>Math.floor(n*5/11);
 const SETS=()=>{try{return (window.V26A&&V26A.SETS)||{};}catch{return {};}};
 const setOf=n=>{const S=SETS();return Object.values(S).find(s=>s&&s.id===n)||null;};
 const pairOf=ct=>{try{return FusionBlueprints.pairs[ct].slice();}catch{return null;}};
 function tierN(t,p){t=Math.max(1,Math.min(4,t|0));return BASE[t-1]+Math.min(p|0,PMAX[t-1]);}
 const ctList=()=>Object.values(SETS()).filter(s=>s&&s.kind==='ct');/* khung 13 Set: 7 Bộ Chiến Thần #G0 · #G-A1 · #G-A2 · #G1–#G4 */
 function plan(c){/* c {set,ct,ctk,t,p,lv} → kế hoạch ghi */const ct=!!c.ct,s=ct?ctList()[Math.max(0,Math.min(ctList().length-1,c.ctk|0))]:setOf(c.set);if(!s)return null;
  const ip=ct?Math.ceil((c.p|0)/2):(c.p|0);/* Chiến Thần / SSS +n = 2 × bậc cộng nhỏ nhất của thành phần */
  const n=tierN(c.t,ip),lv=Math.min(c.lv|0||1,CAPN[n]),E=Eof(n);
  const crafts=ct?(pairOf(s.ct)||s.crafts):s.crafts.slice(0,1);
  const src=ct?(setOf((s.thanhPhan||[])[0])||s):s;/* Bộ Chiến Thần: món thường lấy theo Set thành phần đầu (để có món mẹ); mặc 3 Trang bị Hợp Thể */
  const gear={};for(const k of ['armor','missiles','sidearm']){const v=src.normal&&src.normal[k]&&src.normal[k][0];if(v)gear[k]=v;}
  return {s,ct,ctI:s.ct,crafts:[...new Set(crafts)],gear,sss:ct?s.sss:null,n,lv,E,p:c.p|0,lvAsk:c.lv|0,t:c.t|0};}
 function apply(c){if(!ON)return {ok:false,why:'chưa bật chế độ thử'};const P=plan(c);if(!P)return {ok:false,why:'không có Bộ '+c.set};
  const camp=J('saobang-campaign-v36',{}),ws=J('saobang-workshop-v1',{}),hg=J('saobang-hangar-v1',{}),t70=J('saobang-tier70-v1',{});
  t70.c=t70.c||{};t70.g=t70.g||{};camp.crafts=[...new Set([...(camp.crafts||[]),...P.crafts])];camp.models=[...new Set([...(camp.models||[]),...Object.values(P.gear)])];
  for(const k of ['crafts','craftEnhancements','craftLevels']){if(!Array.isArray(ws[k]))ws[k]=[];}
  for(const i of P.crafts){ws.crafts[i]=GR[Math.max(0,Math.min(3,P.t-1))];ws.craftEnhancements[i]=P.E;ws.craftLevels[i]=P.lv;t70.c[i]={n:P.n};}
  hg.items=Array.isArray(hg.items)?hg.items:[];hg.equipped=hg.equipped||{};const gid={};
  for(const [k,v] of Object.entries(P.gear)){let it=hg.items.find(x=>x&&x.id==='dev-'+v)||hg.items.find(x=>x&&x.variant===v);
   if(!it){it={id:'dev-'+v,kind:k,rarity:'legendary',variant:v,grade:'SS',rank:'SS'};hg.items.push(it);}
   it.level=P.lv;it.enhance=P.E;t70.g[it.id]={n:P.n};hg.equipped[k]=it.id;gid[k]=it.id;}
  WS('saobang-campaign-v36',camp);WS('saobang-workshop-v1',ws);WS('saobang-hangar-v1',hg);WS('saobang-tier70-v1',t70);
  if(P.ct){const rb=J('saobang-robots-v1',{});rb.supers=Array.isArray(rb.supers)?rb.supers:[];if(!rb.supers.some(q=>q&&q.model===P.ctI)){const pr=pairOf(P.ctI)||[P.crafts[0],P.crafts[0]];rb.supers.push({key:'sss:'+P.ctI,model:P.ctI,a:pr[0],b:pr[1],form:0});}rb.selected='sss:'+P.ctI;WS('saobang-robots-v1',rb);
   const hp=J('saobang-hop309-v1',{});hp.adv=hp.adv||{};hp.adv[P.ctI]=Math.min(10,P.p);WS('saobang-hop309-v1',hp);
   const g2=J('saobang-gear-sss-v2',{v:2,owned:{}});g2.owned=g2.owned||{};for(const id of Object.values(P.sss||{}))if(!g2.owned[id])g2.owned[id]={lv:5,at:Date.now()};WS('saobang-gear-sss-v2',g2);}
  const after={ship:P.ct?{type:'ct',i:P.ctI}:{type:'craft',i:P.crafts[0]},gear:P.ct?Object.assign({},P.sss):gid,cfg:c,lvUsed:P.lv,n:P.n};
  WS('saobang-dev30-cfg',c);ss.set('dev30-write',JSON.stringify(PEND));for(const k in PEND)delete PEND[k];ss.set('dev30-after',JSON.stringify(after));ss.set('dev30-open','1');T('🧪 Áp cấu hình · tải lại…');setTimeout(()=>location.reload(),350);return {ok:true,plan:P,after};}
 function afterLoad(){const a=(()=>{try{return JSON.parse(ss.get('dev30-after')||'null');}catch{return null;}})();if(!a||!ON)return;ss.set('dev30-after',null);
  try{if(a.ship.type==='craft'){try{selectCraft(a.ship.i);}catch{}}Loadout.setShip(a.ship.type,a.ship.i);}catch{}
  for(const [k,id] of Object.entries(a.gear||{}))try{Loadout.setGear(k,id);}catch{}
  try{Progress.render();}catch{}window.__dev30applied=a;ss.set('dev30-last',JSON.stringify(a));
  if(a.lvUsed<(a.cfg.lv|0))T('🧪 Lv kẹp còn '+a.lvUsed+' theo trần bậc');}
 // ---------- công cụ trong trận ----------
 let inf=false,god=false,perf=false;
 function super_(){try{if(!(superTime>0)){activateSuper();}else superTime=Math.max(superTime,6);return true;}catch{try{ODW30API.test();return true;}catch{return false;}}}
 setInterval(()=>{if(!ON||md()!=='play')return;try{if(inf&&superTime<2.5){if(superTime>0)superTime=4;else activateSuper();}}catch{}try{if(god&&typeof maxHp==='number'&&hp<maxHp)hp=maxHp;}catch{}},120);
 function hookDamage(){try{if(typeof damage!=='function'||damage.__dv30)return;const o=damage;const f=function(){if(ON&&god&&inB())return;return o.apply(this,arguments);};f.__dv30=1;window.damage=damage=f;}catch{}}
 function bossStage(){let l=12;try{l=level|0;}catch{}for(let x=Math.max(1,l);x<=200;x++)try{if(Campaign36.bossKind(x))return x;}catch{}return 20;}
 function boss_(){try{if(typeof boss!=='undefined'&&boss&&!boss.dead){T('🧪 Boss đang có mặt');return false;}
  let bk=false;try{bk=Dungeons.active()||!!Campaign36.bossKind(level);}catch{}
  if(inB()&&bk){startBoss();return true;}
  const st=bossStage();/* ải hiện tại không có boss (startBoss gốc sẽ KẾT THÚC ải) → vào ải boss gần nhất rồi gọi boss */
  try{mode='menu';}catch{}if(!quick(st))return false;setTimeout(()=>{try{startBoss();}catch{}},900);T('🧪 Vào ải boss '+st);return true;}catch(e){T('Không gọi được boss: '+e.message);return false;}}
 function laser_(){try{const x=Math.max(40,Math.min(W-40,(player&&player.x)||W/2));Safety31.push(beams,24,{x,y:0,width:26,age:0,warn:1.4,duration:.6,angle28:Math.PI/2,length28:H+40,color:'#ff3344',dev30:1});return true;}catch(e){return false;}}
 function rain_(){try{const px=player.x,py=player.y;PKB25S.apply('s',px,py);PKB25S.apply('2',px,py);return true;}catch{return false;}}
 function quick(st){try{Progress.canStart&&(Progress.canStart=()=>true);}catch{}try{if(inB())return false;Lobby.show();try{V75.addEn(99);}catch{}document.getElementById('gamemode').value='campaign';document.getElementById('mission-select').value=String(st||12);Lobby.hide();reset();if(mode==='pause')mode='play';close();return true;}catch(e){T('Không vào trận được: '+e.message);return false;}}
 // ---------- thanh hiệu năng ----------
 let fr=0,fT=performance.now(),fps=0,bar=null;
 (function loop(){fr++;const n=performance.now();if(n-fT>=500){fps=fr*1000/(n-fT);fr=0;fT=n;paintBar();}requestAnimationFrame(loop);})();
 function dprNow(){try{const c=document.getElementById('game')||document.querySelector('canvas');if(c&&c.clientWidth)return c.width/c.clientWidth;}catch{}return 0;}
 function poolNow(){try{const A=ODW30API;return {n:(A.parts?A.parts():0)+(A.parts1?A.parts1():0)+(A.parts2?A.parts2():0),max:64+64+48};}catch{return {n:0,max:0};}}
 function paintBar(){if(!ON||!perf){if(bar)bar.hidden=true;return;}if(!bar){bar=document.createElement('div');bar.id='dv30perf';}const host=document.fullscreenElement||document.body;if(bar.parentNode!==host)host.appendChild(bar);bar.hidden=false;
  const p=poolNow(),lv=inB()?(window.RS105||0):(window.LOBRS30||0);bar.textContent='FPS '+fps.toFixed(0)+' · DPR '+dprNow().toFixed(2)+(lv?' (mức '+(+lv).toFixed(2)+')':'')+' · hạt '+p.n+'/'+p.max;}
 // ---------- giao diện ----------
 const CSS=`#dv30p{position:fixed;inset:0;z-index:2147483600;background:rgba(2,6,14,.72);display:flex;align-items:flex-end;justify-content:center;font:13px/1.35 system-ui,sans-serif;color:#e6eefc}
#dv30p[hidden],#dv30tag[hidden],#dv30fab[hidden],#dv30perf[hidden]{display:none!important}
#dv30p .dvc{width:min(100vw,480px);max-height:88vh;overflow:auto;background:linear-gradient(#101c34,#0a1222);border:1px solid #ff5470;border-bottom:0;border-radius:14px 14px 0 0;padding:12px 12px calc(14px + env(safe-area-inset-bottom))}
#dv30p h4{margin:2px 0 8px;font-size:15px;color:#ff8da0;letter-spacing:.04em;display:flex;justify-content:space-between;align-items:center}
#dv30p .dvl{margin:10px 0 4px;font-size:11px;color:#8fb2e6;letter-spacing:.06em}
#dv30p .dvr{display:flex;flex-wrap:wrap;gap:5px}
#dv30p [data-dv]{display:inline-flex;align-items:center;justify-content:center;min-width:40px;min-height:34px;padding:0 9px;border-radius:8px;background:#1b2b4a;border:1px solid #33507f;color:#dbe8ff;font-weight:700;cursor:pointer;user-select:none;-webkit-user-select:none}
#dv30p [data-dv].on{background:#ff3b5c;border-color:#ffb3c0;color:#fff}
#dv30p [data-dv].big{flex:1 1 auto;min-height:40px;background:linear-gradient(#ffcf4a,#e6a01c);color:#2b1300;border-color:#ffe9a3}
#dv30p .dvn{font-size:11px;color:#9fb3d6;margin-top:6px;white-space:pre-line}
#dv30tag{position:fixed;left:calc(4px + env(safe-area-inset-left));top:calc(46% + 44px);z-index:2147483590;background:#ff3b5c;color:#fff;font:700 10px system-ui;padding:3px 7px;border-radius:9px;pointer-events:none;opacity:.9}
#dv30fab{position:fixed;left:calc(4px + env(safe-area-inset-left));top:46%;z-index:2147483590;width:38px;height:38px;border-radius:50%;background:#2a0f1a;border:2px solid #ff5470;color:#fff;display:flex;align-items:center;justify-content:center;font-size:18px;cursor:pointer;opacity:.85}
#dv30perf{position:fixed;right:calc(6px + env(safe-area-inset-right));top:calc(env(safe-area-inset-top) + 150px);z-index:2147483590;background:rgba(0,0,0,.66);color:#9effa6;font:700 11px ui-monospace,monospace;padding:3px 7px;border-radius:6px;pointer-events:none}
.st66 [data-dv30v]{cursor:pointer;user-select:none}`;
 function css(){if(document.getElementById('dv30-css'))return;const s=document.createElement('style');s.id='dv30-css';s.textContent=CSS;document.head.appendChild(s);}
 let cfg=Object.assign({set:1,ct:false,ctk:0,t:4,p:0,lv:50},J('saobang-dev30-cfg',{})||{});
 let el=null;
 const chip=(k,v,lab,on)=>`<span data-dv="${k}" data-v="${v}" class="${on?'on':''}">${lab}</span>`;
 function nameOf(n){const s=setOf(n);return s?String(s.ten||('Bộ '+n)):'Bộ '+n;}
 function status(){const L=[];try{const sh=Loadout.ship();L.push('Đang dùng: '+(sh.type==='ct'?'Chiến Thần mẫu '+(sh.i+1):'chiến cơ ô '+(sh.i+1)));}catch{}
  try{const st=V26A.state&&V26A.state();if(st&&st.set>=0){const x=V26A.SETS[st.set];if(x)L.push((x.kind==='ct'?'Bộ '+x.ngan:'Set #'+x.id)+' · '+(st.n||0)+'/4 món');}}catch{}
  try{L.push('Lực chiến '+Math.round(Combat.stats().cp).toLocaleString('vi-VN'));}catch{}
  let a=window.__dev30applied;if(!a)try{a=JSON.parse(ss.get('dev30-last')||'null');}catch{}if(a)L.push('Vừa áp: bậc nấc '+a.n+' · Lv '+a.lvUsed);return L.join(' · ');}
 function render(){if(!el)return;const P=plan(cfg),capLv=P?CAPN[P.n]:0;
  const sets=Object.values(SETS()).filter(s=>s&&s.kind!=='ct'&&s.id>0).map(s=>s.id).sort((a,b)=>a-b),CTL=ctList();
  el.innerHTML=`<div class="dvc"><h4><span>🧪 CHẾ ĐỘ THỬ · DỮ LIỆU NHÁP</span><span data-dv="x" data-v="1">✕</span></h4>
  <div class="dvl">CẤU HÌNH (áp xong game tải lại)</div>
  <div class="dvr" style="margin-top:2px">${chip('ct',0,'SET THƯỜNG (13)',!cfg.ct)}${chip('ct',1,'CHIẾN THẦN (7)',cfg.ct)}</div>
  ${cfg.ct?`<div class="dvr">${CTL.map((s,k)=>chip('ctk',k,'#'+s.id,(cfg.ctk|0)===k)).join('')}</div><div class="dvn" data-h31="0">${(CTL[cfg.ctk|0]||{}).ten||''} · Hạng ${(CTL[cfg.ctk|0]||{}).hang||''} · Set ${((CTL[cfg.ctk|0]||{}).thanhPhan||[]).join(' + ')}</div>`:`<div class="dvr">${sets.map(n=>chip('set',n,'#'+n,cfg.set===n)).join('')}</div><div class="dvn" data-h31="0">${nameOf(cfg.set)} · Hạng ${(setOf(cfg.set)||{}).hang||''}</div>`}
  <div class="dvl">BẬC</div><div class="dvr">${[1,2,3,4].map(t=>chip('t',t,'T'+t,cfg.t===t)).join('')}</div>
  <div class="dvl">CỘNG +N</div><div class="dvr">${Array.from({length:11},(_,i)=>chip('p',i,'+'+i,cfg.p===i)).join('')}</div>
  <div class="dvl">CẤP</div><div class="dvr">${[1,50,100].map(l=>chip('lv',l,'Lv '+l,cfg.lv===l)).join('')}</div>
  <div class="dvn">${P?('→ nấc khung '+P.n+' · trần Lv '+capLv+(cfg.lv>capLv?' (Lv sẽ kẹp '+capLv+')':'')+(cfg.ct?' · CT +'+Math.min(10,cfg.p)+' (thành phần +'+Math.ceil(cfg.p/2)+')':(cfg.p>PMAX[cfg.t-1]?' · +n kẹp '+PMAX[cfg.t-1]+' ở T'+cfg.t:''))):''}</div>
  <div class="dvr" style="margin-top:8px">${chip('apply',1,'ÁP DỤNG',false).replace('class=""','class="big"')}${chip('quick',1,'▶ VÀO TRẬN THỬ',false)}</div>
  <div class="dvl">TRONG TRẬN</div>
  <div class="dvr">${chip('super',1,'⚡ Bạo Tẩu ngay',false)}${chip('inf',1,'∞ Bạo Tẩu',inf)}${chip('god',1,'🛡 Bất tử',god)}</div>
  <div class="dvr" style="margin-top:5px">${chip('boss',1,'👹 Gọi Boss',false)}${chip('laser',1,'⚠ Laser đỏ',false)}${chip('rain',1,'💎 Xung Kích ×2',false)}</div>
  <div class="dvl">ĐO</div><div class="dvr">${chip('perf',1,'Thanh hiệu năng',perf)}${chip('off',1,'TẮT CHẾ ĐỘ THỬ',false)}</div>
  <div class="dvn">${status()}</div></div>`;}
 function open(){if(!ON)return;css();if(!el){el=document.createElement('div');el.id='dv30p';document.body.appendChild(el);el.addEventListener('click',onClick);}el.hidden=false;
  try{if(md()==='play'){mode='pause';el.__pz=1;}}catch{}render();}
 function close(){if(!el)return;el.hidden=true;try{if(el.__pz&&md()==='pause'){mode='play';}}catch{}el.__pz=0;}
 function onClick(e){const b=e.target.closest('[data-dv]');if(!b){if(e.target===el)close();return;}const k=b.dataset.dv,v=+b.dataset.v;
  if(k==='x')return close();
  if(k==='set'){cfg.set=v;}else if(k==='ctk'){cfg.ctk=v;}else if(k==='ct'){cfg.ct=!!v;}else if(k==='t'){cfg.t=v;}else if(k==='p'){cfg.p=v;}else if(k==='lv'){cfg.lv=v;}
  else if(k==='apply'){apply(cfg);return;}else if(k==='quick'){quick(12);return;}
  else if(k==='super'){close();super_();return;}else if(k==='inf'){inf=!inf;if(inf&&inB())super_();}else if(k==='god'){god=!god;}
  else if(k==='boss'){close();boss_();return;}else if(k==='laser'){close();laser_();return;}else if(k==='rain'){close();rain_();return;}
  else if(k==='perf'){perf=!perf;paintBar();}else if(k==='off'){if(confirm('Tắt chế độ thử? Toàn bộ dữ liệu nháp bị xóa, game về dữ liệu thật.'))disable();return;}
  try{localStorage.setItem('saobang-dev30-cfg',JSON.stringify(cfg));}catch{}render();}
 // ---------- chỉ báo khi đang ở chế độ thử ----------
 let tag=null,fab=null;
 function marks(){if(!ON)return;css();const host=document.fullscreenElement||document.body;
  if(!tag){tag=document.createElement('div');tag.id='dv30tag';tag.textContent='DEV · NHÁP';}if(tag.parentNode!==host)host.appendChild(tag);
  if(!fab){fab=document.createElement('div');fab.id='dv30fab';fab.textContent='🧪';fab.addEventListener('click',e=>{e.stopPropagation();open();});}if(fab.parentNode!==host)host.appendChild(fab);
  if(el&&el.parentNode!==host)host.appendChild(el);}
 // ---------- CÀI ĐẶT: dòng PHIÊN BẢN (chạm 5 lần) + công tắc ----------
 let taps=[];
 function mountSettings(){try{const card=document.querySelector('.st66 .m63-card');if(!card)return;let box=card.querySelector('[data-dv30]');const show=ON||ss.get('dev30-show')==='1';
  if(box&&box.dataset.dv30===(show?'2':'1'))return;if(!box){box=document.createElement('div');box.dataset.dv30='1';card.appendChild(box);box.addEventListener('click',onSet);}
  box.dataset.dv30=show?'2':'1';
  box.innerHTML='<div class="st66-l">PHIÊN BẢN</div><p class="st66-now" data-dv30v="1">Phi Đội Sao Băng V3.0 · dựng '+VER+'</p>'+(show?('<div class="st66-l">CHẾ ĐỘ THỬ (DEV)</div><p class="st66-now">'+(ON?'ĐANG BẬT · dữ liệu nháp, không lưu đám mây. Tắt = về nguyên dữ liệu thật.':'Tắt · bật lên sẽ chép dữ liệu hiện tại sang vùng nháp (dữ liệu thật giữ nguyên).')+'</p><div class="st66-row"><button data-dv30b="tog">'+(ON?'TẮT CHẾ ĐỘ THỬ':'BẬT CHẾ ĐỘ THỬ')+'</button>'+(ON?'<button data-dv30b="open">MỞ BẢNG THỬ</button>':'')+'</div>'):'');}catch{}}
 function onSet(e){const v=e.target.closest('[data-dv30v]');if(v){const n=Date.now();taps=taps.filter(t=>n-t<3000);taps.push(n);if(taps.length>=5&&ss.get('dev30-show')!=='1'){ss.set('dev30-show','1');T('🧪 Đã hiện CHẾ ĐỘ THỬ');mountSettings();}return;}
  const b=e.target.closest('[data-dv30b]');if(!b)return;e.stopPropagation();
  if(b.dataset.dv30b==='open'){open();return;}
  if(ON){if(confirm('Tắt chế độ thử? Toàn bộ dữ liệu nháp bị xóa, game về dữ liệu thật.'))disable();}
  else if(confirm('Bật chế độ thử? Game chép dữ liệu hiện tại sang vùng nháp; mọi thay đổi sau đó KHÔNG đụng dữ liệu thật.'))enable();}
 function boot(){mountSettings();if(ON){hookDamage();marks();if(ss.get('dev30-open')==='1'&&typeof Loadout!=='undefined'){ss.set('dev30-open',null);afterLoad();setTimeout(open,400);}}}
 setInterval(boot,600);
 window.DEV30API={on:()=>ON,bossStage,last:()=>{try{return JSON.parse(ss.get('dev30-last')||'null');}catch{return null;}},enable,disable,plan,apply,open,close,quick,super:super_,boss:boss_,laser:laser_,rain:rain_,
  setInf:v=>{inf=!!v;},setGod:v=>{god=!!v;},setPerf:v=>{perf=!!v;paintBar();},state:()=>({on:ON,inf,god,perf,fps,cfg:Object.assign({},cfg),pool:poolNow(),dpr:dprNow()}),bar:()=>bar&&!bar.hidden?bar.textContent:''};
})();
