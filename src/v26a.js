'use strict';
// V2.6-A · HỆ THỐNG BỘ 4 MÓN (7 Bộ · 2 tầng Bộ Thường / Bộ Chiến Thần) + phản hồi trúng đạn + HUD trận + thẻ Bộ trong Kho.
//  Dữ liệu: window.SETS26 (src/sets_v26.json, APK www/data/sets_v26.json). Mỗi Bộ = 1 ô tàu (2 chiến cơ nền theo công thức ghép
//  Chiến Thần, hoặc chính Chiến Thần) + giáp + tên lửa + tàu con (món thường = món mẹ của 3 SSS cùng Bộ, hoặc chính SSS đó).
//  Mốc: 2/4 Đồng Điệu (+6 % Công hoặc Máu theo hệ) · 4/4 Bộ Thường (vòng lặp cơ bản + cánh mini tàu con khi Bạo Tẩu)
//       · 4/4 Bộ Chiến Thần (đúng Chiến Thần + đủ 3 SSS: vòng lặp nâng cao + 2 tàu con nhập vai robot thành vệ tinh, pháp trận màu Bộ).
//  Vòng lặp: đạn chính GẮN ẤN (3 s) → đạn tàu con trúng mục tiêu có ấn KÍCH NỔ (hồi 1,8 s / mục tiêu) → tên lửa trúng mục tiêu có ấn
//  TRUY SÁT (+%) → bị trúng đòn: giáp PHẢN CÔNG (sóng quanh tàu, hồi 2,5 s). Không đổi hitbox / kinh tế / điểm Vô tận.
//  Hiệu năng: mọi sprite dựng lúc tải hoặc ngoài trận; trong trận chỉ drawImage / nét đơn; 0 shadowBlur / 0 ctx.filter.
//  Tắt: window.V26=false (cả gói) · riêng SET26 · LOOP26 · HIT26 · BAR26 · HUD26 · KHO26 · SAT26 · MINI26
const V26A=(()=>{
 const D=window.SETS26||{sets:[]},SETS=D.sets||[],VL=D.vongLap||{};
 const on=k=>window.V26!==false&&(!k||window[k]!==false);
 /* V2.6-C: đồng hồ = THỜI GIAN TRẬN (biến time, đã kẹp ≤ 0,033 s/khung), đơn điệu khi sang ải mới — trước dùng performance.now nên máy rớt khung thì vòng lặp Bộ bắn theo giây thật, lệch nhịp với sát thương chính */
 let tOff=0,tPrev=0;const T=()=>{let t;try{t=typeof time==='number'?time:NaN;}catch{t=NaN;}if(!isFinite(t))return performance.now()/1000;if(t<tPrev)tOff+=tPrev-t;tPrev=t;return t+tOff;};
 const play=()=>{try{return mode==='play';}catch{return false;}};
 const KINDS=['armor','missiles','sidearm'];
 const SOF={},CTI={};SETS.forEach((st,k)=>{for(const c of (st.crafts||[]))SOF['c'+c]=k;if(st.kind==='ct'&&st.ct!=null)CTI[st.ct]=k;for(const kd of KINDS){for(const v of ((st.normal||{})[kd]||[]))SOF[v]=k;const q=(st.sss||{})[kd];if(q)SOF[q]=k;}});
 /* V3.0 khung 13 Set (05/12): 13 Set thường (Hạng B/A/S: ô tàu + giáp + tên lửa + tàu con) + 7 Bộ Chiến Thần (kind 'ct': Chiến Thần + 3 Trang bị Hợp Thể).
    4/4 → +6 % Công/Máu (như cũ) và CỘNG THÊM +2 s Bạo Tẩu (bọc activateSuper, tắt window.BT13=false). Nhóm hiệu ứng Bạo Tẩu theo Set: st.bt (odw30). */
 const BTS=((D.moc&&D.moc.boThuong&&D.moc.boThuong.btGiay)||2);
 let NCV=0;const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));NCV++;return c;};
 // ---------- trạng thái Bộ ----------
 function eqItem(kind){try{const L=(typeof gear!=='undefined'&&gear&&gear.equipment)||[];const it=L.find(i=>i&&i.kind===kind);if(it)return it;}catch{}try{const S=Progress.getState();return S.items.find(i=>i.id===S.equipped[kind])||null;}catch{return null;}}
 function act(kind){try{const a=Gear44.activeId(kind);if(a)return a;}catch{}const i=eqItem(kind);return i?i.variant:null;}
 function shipNow(){let ct=-1,c=-1;try{const r=(play()&&typeof activeRobot!=='undefined'&&activeRobot)?activeRobot:Fusion.getSelected();if(r&&r.model!=null)ct=r.model|0;}catch{}try{c=selected|0;}catch{}return {ct,c};}
 let C={set:-1,n:0,tier:0,lv:'',ct:-1,cnt:[]},Ct=-9;
 function calc(){const sh=shipNow(),cnt=SETS.map(()=>0),A={},hit=SETS.map(()=>({ship:0}));
  const sk=sh.ct>=0?CTI[sh.ct]:SOF['c'+sh.c];if(sk!=null&&cnt[sk]!=null){cnt[sk]++;hit[sk].ship=1;}
  for(const kd of KINDS){const it=eqItem(kd),a=act(kd);A[kd]=a;let s1=a!=null&&SOF[a]!=null?SOF[a]:null;if(s1==null&&it)s1=SOF[it.variant];if(s1!=null){cnt[s1]++;hit[s1][kd]=1;}}
  let best=-1,bc=0;cnt.forEach((v,i)=>{if(v>bc||(v===bc&&v>0&&hit[i].ship&&!(best>=0&&hit[best].ship))){bc=v;best=i;}});/* hòa → ưu tiên Bộ chứa ô tàu */
  let tier=0;if(bc>=4){const st=SETS[best];tier=(st.kind==='ct'&&KINDS.every(k=>A[k]===st.sss[k]))?2:1;}
  const lv=bc>=4?(tier===2?'ct':'thuong'):bc>=2?'dd':'';
  return {set:best,n:bc,tier,lv,ct:sh.ct,craft:sh.c,cnt,hit:best>=0?hit[best]:{},act:A};}
 function state(force){const n=T();if(!force&&n-Ct<.4)return C;Ct=n;try{C=calc();}catch{}const st=SETS[C.set];
  window.__v26col=(on('SET26')&&C.lv&&st)?st.col[0]:null;window.__v26fc=(on('SET26')&&C.lv==='ct'&&st)?st.col:null;return C;}
 // ---------- 2/4 Đồng Điệu: +6 % Công (hệ công) hoặc +6 % Máu (hệ thủ) ----------
 const PCT=((D.moc&&D.moc.dongDieu&&D.moc.dongDieu.pct)||6)/100;
 function bonus(){if(!on('SET26'))return {atk:0,hp:0};const s=state(),st=SETS[s.set];if(!s.lv||!st)return {atk:0,hp:0};return st.stat==='hp'?{atk:0,hp:PCT}:{atk:PCT,hp:0};}
 function hookStats(){try{if(typeof Combat==='undefined'||Combat.__v26)return false;
   const of=Combat.factor;Combat.factor=function(){const v=of.apply(this,arguments);try{return v*(1+bonus().atk);}catch{return v;}};
   const ost=Combat.stats;Combat.stats=function(){const r=ost.apply(this,arguments);try{const b=bonus();if(r&&(b.atk||b.hp)){const a0=r.attack,h0=r.hp;r.attack*=1+b.atk;r.hp*=1+b.hp;r.cp=Math.round(r.cp+(r.attack-a0)*24+(r.hp-h0)*55);}}catch{}return r;};
   const or=reset;const nr=function(){const r=or.apply(this,arguments);try{Ct=-9;const b=bonus();if(b.hp>0){maxHp=Math.round(maxHp*(1+b.hp)*10)/10;hp=maxHp;}}catch{}return r;};window.reset=nr;try{reset=nr;}catch{}
   Combat.__v26=1;return true;}catch{return false;}}
 // ---------- vòng lặp 4 món ----------
 const CNT={mark:0,burst:0,hunt:0,counter:0,sat:0,mini:0,hitfx:0,bar:0,kho:0};
 const FX=[],SP=[];let unit=1,busy=false,lastCtr=-9,mAcc=0,mdps=0,mT0=-1;
 const cat=s=>{if(!s)return '';if(typeof s==='string')return strCat(s);if(s.weaponSource==='pod'||s.drone309||s.gearKind==='sidearm'||s.gearKind==='auxiliary')return 'pod';if(s.gearKind==='missiles')return 'mis';if(s.d307||(!s.gearKind&&!s.gearItem&&!s.ally&&!s.rescued28))return 'main';return '';};
 const LF={sidearm:-9,missiles:-9};function strCat(src){if(src!=='gear'&&src!=='sss')return '';const n=T(),a=n-LF.sidearm,b=n-LF.missiles;if(a<1.2&&(a<=b||b>1.2))return 'pod';if(b<1.2)return 'mis';return '';}
 const isB=e=>{try{return e===boss||!!e.bossPart;}catch{return false;}};
 function extra(e,ex){if(!(ex>0)||busy)return;CNT.ex=(CNT.ex||0)+ex;busy=true;try{if(isB(e)){damageBoss(ex,'gear',e);}else{e.hp-=ex;if(e.hp<=0&&!e.dead)kill(e);}}catch{}busy=false;}
 function fxPush(o){if(FX.length>24)FX.shift();FX.push(Object.assign({t0:T()},o));}
 function onDmg(e,amount,s){if(!play()||!e||busy)return;const n=T();
  if(on('HIT26')&&!isB(e)&&!e.dead){if(n-(e.__hf26||0)>.06){e.__hf26=n;CNT.hitfx++;}const x=(s&&Number.isFinite(s.x))?s.x:e.x,y=(s&&Number.isFinite(s.y))?s.y:e.y+8;if(SP.length<24)SP.push({x,y,t0:n,a:Math.random()*6.283,n:3});}
  if(!on('LOOP26')||(isB(e)&&!s.__b26))return;/* boss / cánh: xử lý ở bọc damageBoss (tránh đếm 2 lần) */const st=state();if(st.n<4||!(amount>0))return;const c=cat(s),T2=st.tier===2,K=T2?(VL.boChienThan||{}):(VL.boThuong||{});
  if(c==='main'){unit+=(amount-unit)*.05;mAcc+=amount;if((e.__mk26||0)<n)CNT.mark++;e.__mk26=n+(VL.anGiay||3);return;}
  if((e.__mk26||0)<n)return;
  if(c==='pod'&&(e.__cd26||0)<n&&n>=gBurst){gBurst=n+(VL.noCdChung||1.5);/* T39b: hồi chung giữa 2 lần nổ (tàu con bắn dày không nhân đôi Bộ) */e.__mk26=0;e.__cd26=n+(VL.noCd||1.8);const ex=Math.max(amount*(K.noK||1.1),mdps*(K.noS||0));/* V2.6-A T39b: nổ tàu con = noS giây sát thương đạn chính (trước chỉ ×đạn tàu con, quá nhỏ) */extra(e,ex);CNT.burst++;fxPush({k:'burst',x:e.x,y:e.y,r:T2?70:52});
   if(T2&&K.lan){const R=K.lanR||60;try{for(const o of enemies){if(o===e||o.dead||Math.hypot(o.x-e.x,o.y-e.y)>R)continue;extra(o,ex*K.lan);}}catch{}}}
  else if(c==='mis'){if(s&&s.__h26===e)return;extra(e,amount*(K.tenLuaK||.12));if(s&&typeof s==='object')s.__h26=e;CNT.hunt++;}}
 /* tên lửa bắn qua Skill81 / Gear81 (bộ 36…) không báo trúng từng quái → mỗi lượt phóng săn ≤ 3 quái đang bị đánh dấu */
 let gBurst=0;
 /* T39b: tên lửa Bộ dẫn đường theo nhịp đều (mỗi chuKyTL s, mặc định 0,6) săn ≤ 3 quái đang bị đánh dấu — không phụ thuộc kiểu tên lửa
    (bộ 36 / 12 món gốc / đạn shots báo trúng khác nhau nên đếm theo sự kiện lệch tới ×10 giữa các Bộ) */
 let gHunt=0;setInterval(()=>{try{let tm=0;try{tm=+time||0;}catch{}/* đồng hồ trận (không chạy khi tạm dừng / máy chậm) */if(tm<gHunt-5){gHunt=tm;mT0=tm;mAcc=0;}
  if(mT0<0||tm<mT0)mT0=tm;else if(tm-mT0>=1){const v=mAcc/(tm-mT0);mdps=v;mAcc=0;mT0=tm;}/* DPS đạn chính trượt theo đồng hồ trận */
  if(tm>=gHunt){const cy=VL.chuKyTL||.6;gHunt=tm+cy;hunt(cy);}}catch{}},50);
 function hunt(cy){if(!play()||!on('LOOP26'))return;const st=state();if(st.n<4)return;const n=T(),T2=st.tier===2,K=T2?(VL.boChienThan||{}):(VL.boThuong||{}),u=mdps*(cy||.6)*(K.tenLuaF||0)/3;/* mỗi nhịp: tenLuaF × DPS đạn chính chia ≤ 3 quái đánh dấu */if(!(u>0))return;let k=0;
  try{for(const e of enemies){if(e.dead||isB(e)||!((e.__mk26||0)>=n))continue;extra(e,u);fxPush({k:'burst',x:e.x,y:e.y,r:34});CNT.hunt++;if(++k>=3)break;}if(k<3&&boss&&!boss.dead&&(boss.__mk26||0)>=n){extra(boss,u);CNT.hunt++;}}catch{}}
 function onHurt(){if(!play()||!on('LOOP26'))return;const st=state();if(st.n<4)return;const n=T();if(n-lastCtr<(VL.phanCongCd||2.5))return;lastCtr=n;const T2=st.tier===2,K=T2?(VL.boChienThan||{}):(VL.boThuong||{}),R=120,dmg=unit*(K.phanCong||3);
  try{for(const o of enemies){if(o.dead||Math.hypot(o.x-player.x,o.y-player.y)>R)continue;extra(o,dmg);}if(boss&&!boss.dead&&Math.hypot(boss.x-player.x,boss.y-player.y)<R+80)extra(boss,dmg*.5);}catch{}
  if(T2&&K.xoaDanR){try{const r=K.xoaDanR;bullets=bullets.filter(b=>Math.hypot(b.x-player.x,b.y-player.y)>r);}catch{}}
  CNT.counter++;fxPush({k:'ctr',x:player.x,y:player.y,r:R});}
 function hookLoop(){let ok=0;
  try{if(typeof Feedback31!=='undefined'&&!Feedback31.__v26){const fd=Feedback31.damage;Feedback31.damage=function(e,amount,s){const r=fd.apply(this,arguments);try{onDmg(e,amount,s);}catch{}return r;};Feedback31.__v26=1;}ok++;}catch{}
  try{if(typeof damageBoss==='function'&&!damageBoss.__v26){const db=damageBoss;const f=function(amount,source,part){const r=db.apply(this,arguments);try{if(!busy&&source){const e=part||boss;if(e){if(typeof source==='object'){source.__b26=1;onDmg(e,amount,source);source.__b26=0;}else if(strCat(source))onDmg(e,amount,{__b26:1,gearKind:strCat(source)==='pod'?'sidearm':'missiles'});}}}catch{}return r;};f.__v26=1;window.damageBoss=f;try{damageBoss=f;}catch{}}ok++;}catch{}
  /* tên lửa dạng đạn (Equipment25) không qua Feedback31 → bắt ở Equipment25.hit (đánh dấu viên để không cộng 2 lần) */
  try{if(typeof Equipment25!=='undefined'&&Equipment25.hit&&!Equipment25.hit.__v26){const oh=Equipment25.hit;const f=function(s,e){const r=oh.apply(this,arguments);try{if(s&&e&&s.gearKind==='missiles'&&!isB(e)&&s.__h26!==e){onDmg(e,s.damage||0,s);}}catch{}return r;};f.__v26=1;for(const k in oh)try{f[k]=oh[k];}catch{}Equipment25.hit=f;}ok++;}catch{}
  try{if(typeof Equipment25!=='undefined'&&!Equipment25.__v26){const od=Equipment25.onDamage;Equipment25.onDamage=function(){const r=od.apply(this,arguments);try{onHurt();}catch{}return r;};Equipment25.__v26=1;}ok++;}catch{}
  return ok>=4;}
 // ---------- 2 tàu con nhập vai robot (Bộ Chiến Thần) ----------
 let robT0=-9,wasRob=false;const robOn=()=>{try{return typeof activeRobot!=='undefined'&&activeRobot&&activeRobot.super&&superTime>0;}catch{return false;}};
 function satActive(){const st=state();return on('SAT26')&&st.lv==='ct'&&robOn()&&T()-robT0>=.72;}
 function hookPods(){try{if(typeof Battle28==='undefined'||Battle28.__v26)return false;const ou=Battle28.update;Battle28.update=function(dt){const r=ou.apply(this,arguments);try{const rb=robOn();if(rb&&!wasRob)robT0=T();wasRob=rb;
   if(satActive()){const P=Battle28.support(),tm=T(),k=1-Math.pow(.8,(dt||.016)*60);for(let i=0;i<2&&i<P.length;i++){const a=tm*2.4+i*Math.PI,tx=player.x+Math.cos(a)*58,ty=player.y-34+Math.sin(a)*20;P[i].x+=(tx-P[i].x)*k;P[i].y+=(ty-P[i].y)*k;}CNT.sat++;}}catch{}return r;};Battle28.__v26=1;return true;}catch{return false;}}
 // ---------- sprite dựng lúc tải ----------
 const SPR={};
 function build(){SPR.flash=mk(64,64,g=>{const r=g.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'rgba(255,255,255,.95)');r.addColorStop(.5,'rgba(255,255,255,.35)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,64,64);});
  SPR.ring={};SPR.mark={};for(const st of SETS){const c=st.col[0];SPR.ring[c]=mk(128,128,g=>{g.strokeStyle=c;g.lineWidth=6;g.globalAlpha=.85;g.beginPath();g.arc(64,64,56,0,6.283);g.stroke();g.strokeStyle='#fff';g.lineWidth=2;g.globalAlpha=1;g.beginPath();g.arc(64,64,56,0,6.283);g.stroke();});
   SPR.mark[c]=mk(40,40,g=>{g.strokeStyle=c;g.lineWidth=2.5;g.beginPath();g.arc(20,20,13,0,6.283);g.stroke();g.lineWidth=2;for(let k=0;k<4;k++){const a=k*1.5708;g.beginPath();g.moveTo(20+Math.cos(a)*9,20+Math.sin(a)*9);g.lineTo(20+Math.cos(a)*18,20+Math.sin(a)*18);g.stroke();}});}}
 build();
 // ---------- vẽ trong trận (sau VisualFX.draw) ----------
 let lf=-1;const WI={};const wImg=k=>{if(WI[k]!==undefined)return WI[k];const u=window.WING24_IMG&&WING24_IMG[k];if(!u)return WI[k]=null;const i=new Image();i.src=u;return WI[k]=i;};
 ['s0','s1','s2','s3','s4','s5','s6','s7','s8','s9','s10','s11','s12'].forEach(wImg);
 function draw(){if(!play()||!on())return;let tm=0;try{tm=time;}catch{}if(tm===lf)return;lf=tm;const g=ctx,n=T(),st=state(),col=(SETS[st.set]||{col:['#7dd3fc','#fff']}).col;g.save();
  // chớp trắng trúng đạn + tia tóe
  if(on('HIT26')){g.globalCompositeOperation='lighter';try{let k=0;for(const e of enemies){if(e.dead||!e.__hf26)continue;const u=(n-e.__hf26)/.07;if(u>1)continue;const R=(e.large?34:22);g.globalAlpha=.32*(1-u);g.drawImage(SPR.flash,e.x-R,e.y-R,R*2,R*2);if(++k>20)break;}}catch{}
   g.strokeStyle='#fff6d6';g.lineWidth=1.4;g.lineCap='round';for(let i=SP.length-1;i>=0;i--){const p=SP[i],u=(n-p.t0)/.16;if(u>1){SP.splice(i,1);continue;}g.globalAlpha=.9*(1-u);g.beginPath();for(let j=0;j<p.n;j++){const a=p.a+j*2.1,d0=3+12*u,d1=d0+6;g.moveTo(p.x+Math.cos(a)*d0,p.y+Math.sin(a)*d0);g.lineTo(p.x+Math.cos(a)*d1,p.y+Math.sin(a)*d1);}g.stroke();}}
  // thanh máu mini quái vừa / tinh anh
  if(on('BAR26')){g.globalCompositeOperation='source-over';g.globalAlpha=1;try{let k=0;for(const e of enemies){if(e.dead||!(e.large||e.elite)||e.y<0)continue;e.__h26=Math.max(e.__h26||0,e.maxHp||0,e.hp||0);const f=Math.max(0,Math.min(1,(e.hp||0)/(e.__h26||1)));if(f>=.999)continue;const w=e.large?40:30,x=e.x-w/2,y=e.y+(e.large?44:30);g.fillStyle='rgba(4,8,16,.75)';g.fillRect(x-1,y-1,w+2,5);g.fillStyle=e.elite?'#ffb020':'#ff4d5e';g.fillRect(x,y,w*f,3);CNT.bar++;if(++k>16)break;}}catch{}}
  if(on('LOOP26')&&st.n>=4){g.globalCompositeOperation='lighter';const M=SPR.mark[col[0]];try{let k=0;for(const e of enemies){if(e.dead||!((e.__mk26||0)>n))continue;g.globalAlpha=.7;g.save();g.translate(e.x,e.y);g.rotate(n*3);g.drawImage(M,-14,-14,28,28);g.restore();if(++k>10)break;}if(boss&&!boss.dead&&(boss.__mk26||0)>n){g.globalAlpha=.8;g.save();g.translate(boss.x,boss.y);g.rotate(n*2);g.drawImage(M,-22,-22,44,44);g.restore();}}catch{}
   for(let i=FX.length-1;i>=0;i--){const f=FX[i],u=(n-f.t0)/(f.k==='ctr'?.35:.28);if(u>1){FX.splice(i,1);continue;}const R=f.r*(.4+.6*u);g.globalAlpha=(f.k==='ctr'?.6:.85)*(1-u);g.drawImage(SPR.ring[col[0]],f.x-R,f.y-R,R*2,R*2);}}
  // Bộ Thường 4/4 + Bạo Tẩu: cánh năng lượng mini V2.4-A (×0,35) ở 2 tàu con
  let sup=false;try{sup=superTime>0;}catch{}
  if(on('MINI26')&&st.n>=4&&sup&&!satActive()){let P=[];try{P=Battle28.support()||[];}catch{}const k=(robOn()&&activeRobot)?'s'+(st.craft|0):'s'+(st.craft|0),im=wImg(k)||wImg('s0');const J=(window.WING24_J||{})[k]||{w:256,h:256,ax:20,ay:110};
   if(im&&im.complete&&im.naturalWidth){g.globalCompositeOperation='source-over';g.globalAlpha=.88;const sc=.35*.42;for(let i=0;i<2&&i<P.length;i++){const q=P[i],sd=i?1:-1;g.save();g.translate(q.x+sd*4,q.y-2);g.scale(sd*sc,sc);g.drawImage(im,-J.ax,-J.ay,J.w,J.h);g.restore();}CNT.mini++;}}
  // Bộ Chiến Thần: vệ tinh hỏa lực (quầng màu Bộ quanh 2 tàu con đã nhập vai)
  if(satActive()){let P=[];try{P=Battle28.support()||[];}catch{}g.globalCompositeOperation='lighter';for(let i=0;i<2&&i<P.length;i++){const q=P[i];g.globalAlpha=.55;g.drawImage(SPR.ring[col[0]],q.x-18,q.y-18,36,36);}}
  g.restore();}
 function hookDraw(){try{if(typeof VisualFX==='undefined'||VisualFX.__v26)return false;const o=VisualFX.draw;VisualFX.draw=function(){const r=o.apply(this,arguments);try{draw();}catch{}return r;};VisualFX.__v26=1;return true;}catch{return false;}}
 // ---------- HUD trận: dải trên (Điểm · ◈ · Sóng · VK) + % nạp trên nút ----------
 let hud=null,pcS=null,pcU=null;const host=()=>{const p=document.getElementById('pause');return (p&&p.parentNode)||document.fullscreenElement||document.body;};
 function hudTick(){if(document.documentElement.classList.contains('hud26b')&&play()){if(hud&&!hud.hidden)hud.hidden=true;document.documentElement.classList.add('hud26');return;}/* V2.6-C: HUD kim loại thay dải #hud26 → không dựng lại innerHTML dải ẩn */if(!on('HUD26')||!play()){if(hud)hud.hidden=true;document.documentElement.classList.remove('hud26');return;}document.documentElement.classList.add('hud26');
  if(!hud){hud=document.createElement('div');hud.id='hud26';hud.setAttribute('aria-hidden','true');}if(hud.parentNode!==host())host().appendChild(hud);hud.hidden=false;
  let sc=0,cr=0,w=0,wt=0,pw=1,end=false;try{sc=score|0;}catch{}try{cr=runCredits|0;}catch{}try{end=gameMode==='endless';}catch{}try{if(end)w=Waves30.state().wave|0;else{wt=Waves30.total()|0;w=Math.min(wt,(endlessWave|0)+1);}}catch{}try{pw=power|0;}catch{}
  const h='<span class="s">ĐIỂM <b>'+sc.toLocaleString('vi-VN')+'</b></span><span class="c">◈ <b>'+cr.toLocaleString('vi-VN')+'</b></span><span class="w">SÓNG <b>'+(wt?Math.min(w,wt)+'/'+wt:w)+'</b></span><span class="v">VK <b>'+pw+'</b></span>';if(hud.__h!==h){hud.__h=h;hud.innerHTML=h;}
  // % nạp Bạo Tẩu trên nút KỸ NĂNG, % tuyệt kỹ VKTT trên nút E
  const rs=document.getElementById('robot-skill');if(rs){if(!pcS||pcS.parentNode!==rs){pcS=document.createElement('i');pcS.className='pc26';rs.appendChild(pcS);}let c=0,sup=false;try{c=Combat26.state().charge||0;}catch{}try{sup=superTime>0;}catch{}if(c>1)c/=100;let cool=0;try{cool=Rank36.state().cool||0;}catch{}
   const t2=sup?'BT '+Math.ceil(superTime)+'s':cool>.05?Math.ceil(cool)+'s':'BT '+Math.round(Math.max(0,Math.min(1,c))*100)+'%';if(pcS.textContent!==t2)pcS.textContent=t2;}
  const ub=document.getElementById('ult72-btn');if(ub){if(!pcU||pcU.parentNode!==ub){pcU=document.createElement('i');pcU.className='pc26';ub.appendChild(pcU);}let ch=1;try{ch=Ult72.charge();}catch{}const t3=ch>=.99?'SẴN':Math.round(ch*100)+'%';if(pcU.textContent!==t3)pcU.textContent=t3;}}
 // ---------- Kho: thẻ Bộ + bảng vòng lặp + MẶC NHANH CẢ BỘ + soi tàu con / tên lửa (hologram + bia thử) ----------
 const H={mode:null};const HOLO=new WeakMap();
 function holoImg(K,im){if(!on('KHO26')||!H.mode||!K||!K.c||!K.c.closest||!K.c.closest('#hub40'))return null;if(HOLO.has(im))return HOLO.get(im);let c=null;try{const w=im.naturalWidth||im.width,h=im.naturalHeight||im.height;c=mk(w,h,g=>{g.drawImage(im,0,0);g.globalCompositeOperation='source-atop';g.fillStyle='rgba(56,220,255,.88)';g.fillRect(0,0,w,h);g.fillStyle='rgba(0,0,0,.28)';for(let y=0;y<h;y+=4)g.fillRect(0,y,w,1.5);});}catch{}HOLO.set(im,c);return c;}
 const TG={};
 function stage(g,K,o,x,y,S,W,t,dt){if(!on('KHO26')||!K||!K.c||!K.c.closest||!K.c.closest('#hub40'))return;const st=state(),col=(SETS[st.set]||{col:['#7dd3fc','#fff']}).col;CNT.kho++;
  if(st.n>=2&&K.pp&&K.pp.length===2){g.save();g.globalCompositeOperation='lighter';g.strokeStyle=col[0];g.lineWidth=st.n>=4?2:1.2;g.setLineDash([6,5]);g.lineDashOffset=-t*30;g.globalAlpha=st.n>=4?.75:.5;for(const q of K.pp){g.beginPath();g.moveTo(x,y);g.lineTo(q.x,q.y);g.stroke();}g.setLineDash([]);g.restore();}
  if(!H.mode)return;const tg=TG[K.n?0:0]||(TG[0]={hp:1,hits:[],sh:0,b:[]});const tx=W/2+Math.sin(t*1.1)*W*.2,ty=Math.max(120,y-S*.85);
  g.save();g.globalCompositeOperation='lighter';g.strokeStyle='#ff6b7a';g.lineWidth=2;g.globalAlpha=.85;g.beginPath();for(let k=0;k<6;k++){const a=k*1.0472+t;const X=tx+Math.cos(a)*16,Y=ty+Math.sin(a)*16;k?g.lineTo(X,Y):g.moveTo(X,Y);}g.closePath();g.stroke();g.globalAlpha=.4;g.beginPath();g.arc(tx,ty,6,0,6.283);g.stroke();g.restore();
  if(H.mode==='pod'&&K.pp){tg.sh-=dt;if(tg.sh<=0){tg.sh=.32;for(const q of K.pp)tg.b.push({x:q.x,y:q.y});}let I=null,im=null;try{const it=eqItem('sidearm');if(it&&window.TB309){I=TB309.info(it.variant,'sidearm');im=window.Evo21&&Evo21.gearImg(false,I);}}catch{}
   for(const b of tg.b){const dx=tx-b.x,dy=ty-b.y,d=Math.hypot(dx,dy)||1;b.x+=dx/d*520*dt;b.y+=dy/d*520*dt;const a=Math.atan2(dy,dx)+Math.PI/2;g.save();g.translate(b.x,b.y);g.rotate(a);if(im&&im.naturalWidth){const h=22,w=h*im.naturalWidth/im.naturalHeight;if(window.SET01API&&SET01API.gsz(I,false,im.naturalWidth,im.naturalHeight))g.globalCompositeOperation='lighter';/* V3.0 Bộ #1: ảnh nền đen */g.drawImage(im,-w/2,-h/2,w,h);}else{g.fillStyle='#7dd3fc';g.fillRect(-2,-8,4,16);}g.restore();if(d<12){b.dead=1;tg.hits.push({x:tx,y:ty,t:0,big:st.n>=4});}}tg.b=tg.b.filter(b=>!b.dead).slice(-12);}
  if(H.mode==='mis'&&K.m){for(const m of K.m){if(!m.h26&&Math.hypot(m.x-tx,m.y-ty)<40){m.h26=1;tg.hits.push({x:m.x,y:m.y,t:0,big:true});}}}
  g.save();g.globalCompositeOperation='lighter';for(const h of tg.hits){h.t+=dt;const u=h.t/.3;if(u>1){h.dead=1;continue;}const R=(h.big?40:20)*(.4+.6*u);g.globalAlpha=.9*(1-u);g.drawImage(SPR.ring[col[0]]||SPR.flash,h.x-R,h.y-R,R*2,R*2);}tg.hits=tg.hits.filter(h=>!h.dead).slice(-10);g.restore();}
 const NM=['Chiến cơ','Giáp','Tên lửa','Tàu con'];
 function nameOf(kind,id){try{if(/^sss_/.test(id)){const d=Gear44.defs().find(x=>x.id===id);return d?d.name:id;}return gearSpec({kind,variant:id,rank:2,level:1,enhance:0}).name;}catch{return id;}}
 function craftName(i){try{return Fighters28.profiles[i].name;}catch{return 'Chiến cơ '+(i+1);}}
 function panel(k0){/* V2.6-C: sơ đồ trọn Bộ — 4 ô × 2 tầng (Thường | Chiến Thần + SSS), đã có / chưa có / đang mặc; chọn Bộ 1..8; MẶC NHANH CẢ BỘ */
  const st=state(true);let K=k0!=null?k0:(st.set>=0?st.set:(()=>{try{const L=window.Loadout&&Loadout.ship();return L&&L.type==='ct'?SETS.findIndex(x=>x.ct===L.i):(SOF['c'+(L?L.i:0)]??0);}catch{return 0;}})());const s=SETS[K];
  let p=document.getElementById('set26p');if(!p){p=document.createElement('div');p.id='set26p';document.body.appendChild(p);p.addEventListener('click',ev=>{const b=ev.target.closest('[data-s26]');if(!b){if(ev.target===p)p.hidden=true;return;}const a=b.dataset.s26;if(a==='x')p.hidden=true;else if(a==='eq'){quick(+b.dataset.k);panel(+b.dataset.k);}else if(a==='k')panel(+b.dataset.k);});}
  if(!s){p.hidden=true;return;}
  const own={craft:i=>{try{return Campaign36.ownsCraft(i);}catch{return false;}},ct:i=>{try{return (Fusion.getState().supers||[]).some(q=>(q.model|0)===i);}catch{return false;}},
   item:v=>{try{return Progress.getState().items.some(x=>x.variant===v);}catch{return false;}},sss:id=>{try{return Gear44.owns(id);}catch{return false;}}};
  const L=(()=>{try{return Loadout.ship();}catch{return {type:'craft',i:selected|0};}})(),A={};for(const kd of KINDS)A[kd]=act(kd);
  const FORM=['thuong','luc','lam','lam','lam','lam','tim','tim','tim','tim','tim','tim5'];
  const shipIm=i=>{try{const n=V70.craftN(i)|0,S=SHIP118[String(i)];return S[FORM[n]]||S.tim||S.thuong||'';}catch{return '';}};
  const cell=(nm,im,o,eq)=>'<div class="s26c'+(o?' own':'')+(eq?' eq':'')+'">'+(im?'<img alt="" src="'+im+'">':'<i></i>')+'<b>'+nm+'</b><em>'+(eq?'ĐANG MẶC':o?'ĐÃ CÓ':'CHƯA CÓ')+'</em></div>';
  const N1=s.kind==='ct'?SETS.find(x=>x.id===(s.thanhPhan||[])[0])||s:s,C2=s.kind==='ct'?s:(SETS.find(x=>x.kind==='ct'&&(x.thanhPhan||[]).includes(s.id))||null);
  const ctN=C2?(()=>{try{return FusionBlueprints.names[C2.ct];}catch{return 'Chiến Thần';}})():'—',ctIm=C2?(()=>{try{return Loadout.ctSrc(C2.ct);}catch{return '';}})():'';
  const icoS=id=>{try{return (window.Evo21&&Evo21.sssIcon&&Evo21.sssIcon(id))||GEAR44_ASSETS[id+'_icon1']||'';}catch{return '';}};
  const rowS='<div class="s26r"><span>'+NM[0]+'</span>'+'<div class="s26t">'+(s.kind==='ct'?SETS.filter(x=>(s.thanhPhan||[]).includes(x.id)):[N1]).map(x=>x.crafts.map(c=>cell(craftName(c),shipIm(c),own.craft(c),L.type==='craft'&&L.i===c)).join('')).join('')+'</div><div class="s26t ct">'+(C2?cell(ctN,ctIm,own.ct(C2.ct),L.type==='ct'&&L.i===C2.ct):cell('Chưa có Chiến Thần','',false,false))+'</div></div>';
  const rowK=kd=>'<div class="s26r"><span>'+NM[1+KINDS.indexOf(kd)]+'</span><div class="s26t">'+N1.normal[kd].map(v=>cell(nameOf(kd,v),'',own.item(v),A[kd]===v)).join('')+'</div><div class="s26t ct">'+(C2?cell(nameOf(kd,C2.sss[kd]),icoS(C2.sss[kd]),own.sss(C2.sss[kd]),A[kd]===C2.sss[kd]):'<div class="s26c"><i></i><b>—</b><em></em></div>')+'</div></div>';
  const lvT=st.set===K?(st.lv==='ct'?'BỘ CHIẾN THẦN 4/4':st.lv==='thuong'?'BỘ THƯỜNG 4/4':st.n>=2?'ĐỒNG ĐIỆU '+st.n+'/4':st.n+'/4'):'Chưa mặc Bộ này';
  const tb=(x,k)=>'<button data-s26="k" data-k="'+k+'" class="'+(k===K?'on':'')+'" style="--b1:'+x.col[0]+';--b2:'+(x.col[1]||x.col[0])+'">'+(x.kind==='ct'?x.ngan:x.id)+'</button>';
  const tabs='<div class="s26k">'+SETS.map((x,k)=>x.kind==='ct'?'':tb(x,k)).join('')+'</div><div class="s26k ct">'+SETS.map((x,k)=>x.kind==='ct'?tb(x,k):'').join('')+'</div>';
  const NBT=(D.nhomBaoTau||{})[N1.bt]||'';
  p.innerHTML='<div class="c" style="--c1:'+s.col[0]+';--c2:'+s.col[1]+'"><h3>'+(s.kind==='ct'?'BỘ CHIẾN THẦN · '+s.ten.toUpperCase():'SET #'+s.id+' · '+s.ten.toUpperCase())+'</h3>'+tabs+'<p class="lv"><i data-h31="0">HẠNG '+s.hang+'</i> · '+lvT+(s.kind==='ct'?'':' · Bạo Tẩu: '+NBT)+'</p>'+
   '<div class="s26h"><span></span><b>TẦNG 1 · SET THƯỜNG</b><b class="ct">TẦNG 2 · CHIẾN THẦN + HỢP THỂ</b></div>'+rowS+KINDS.map(rowK).join('')+
   '<p class="m"><b>2/4 Đồng Điệu:</b> +6 % '+(s.stat==='hp'?'Máu tối đa':'Sát thương')+' · <b>4/4:</b> +2 s Bạo Tẩu + vòng lặp Gắn Ấn → Kích Nổ → Truy Sát → Phản Công · <b>4/4 Chiến Thần</b> ('+ctN+' + 3 Trang bị Hợp Thể): vòng lặp nâng cao.'+(s.noiTai?' '+s.noiTai+'.':'')+'</p>'+
   '<div class="b"><button class="go" data-s26="eq" data-k="'+K+'">MẶC NHANH CẢ BỘ</button><button data-s26="x">ĐÓNG</button></div></div>';p.hidden=false;}
 function quick(k){const s=SETS[k];if(!s)return false;let did=0;
  const isCt=s.kind==='ct';
  try{let ctOk=false;if(isCt)try{ctOk=(Fusion.getState().supers||[]).some(q=>(q.model|0)===s.ct);}catch{}const sssAll=isCt&&KINDS.every(kd=>{try{return Gear44.owns(s.sss[kd]);}catch{return false;}});
   const LO=window.Loadout&&Loadout.on();const setS=(t,i)=>LO?Loadout.setShip(t,i):(t==='ct'?Fusion.select('sss:'+i):(selectCraft(i),true));
   const cs=s.crafts.filter(c=>{try{return Campaign36.ownsCraft(c);}catch{return false;}}).sort((a,b)=>{try{return (V70.craftN(b)|0)-(V70.craftN(a)|0)||(Workshop.craftProgress(b).level|0)-(Workshop.craftProgress(a).level|0);}catch{return 0;}});/* V2.6-C: chiến cơ mạnh nhất của Bộ */
   if(ctOk&&(sssAll||!cs.length)){if(setS('ct',s.ct))did++;}else if(cs.length){if(setS('craft',cs[0]))did++;}}catch{}
  try{const S=Progress.getState();for(const kd of KINDS){const L=S.items.filter(i=>i.kind===kd&&(s.normal[kd]||[]).includes(i.variant)).sort((a,b)=>((b.rank|0)-(a.rank|0))||((b.enhance|0)-(a.enhance|0)));if(L[0]&&(S.equipped[kd]!==L[0].id||(!isCt&&/^sss_/.test(act(kd)||'')))){/* Set thường: mặc món thường + gỡ Trang bị Hợp Thể đang đè khe */if(window.Loadout&&Loadout.setGear)Loadout.setGear(kd,L[0].id);else Progress.equip(L[0].id);did++;}try{if(isCt&&s.sss[kd]&&Gear44.owns(s.sss[kd])){if(window.Loadout)Loadout.setGear(kd,s.sss[kd]);else Gear44.equipSSS(kd,s.sss[kd]);did++;}}catch{}}}catch{}
  try{gear=Progress.stats();}catch{}Ct=-9;state(true);window.__q26=(window.__q26|0)+1;return did>0;}
 function khoTick(){if(!on('KHO26'))return;const hub=document.getElementById('hub40');const stg=hub&&!hub.hidden&&hub.querySelector('.stg9');if(!stg){H.mode=null;return;}
  let c=document.getElementById('set26');const anchor=stg.parentNode;if(!c){c=document.createElement('div');c.id='set26';c.addEventListener('click',ev=>{const b=ev.target.closest('[data-h26]');if(b){const m=b.dataset.h26;H.mode=H.mode===m?null:m;khoTick();ev.stopPropagation();return;}panel();});}
  if(c.parentNode!==anchor)anchor.insertBefore(c,stg.nextSibling);const tp=Math.round(stg.offsetTop+stg.offsetHeight+4)+'px';/* V2.6-C: dải Bộ nằm DƯỚI sân khấu (trước chồng 32 px vào đáy sân khấu → chiến cơ cỡ lớn đè lên) */if(c.style.top!==tp)c.style.top=tp;const st=state(),s=SETS[st.set];
  const lab=!s||st.n<2?(st.n|0)+'/4':(st.lv==='ct'?'BỘ CHIẾN THẦN 4/4':st.lv==='thuong'?'BỘ THƯỜNG 4/4':'ĐỒNG ĐIỆU '+st.n+'/4');
  const h='<span class="t" style="--c1:'+(s?s.col[0]:'#7dd3fc')+'"><i></i>'+(s?(s.kind==='ct'?s.ngan:'SET #'+s.id):'SET')+'</span><b class="l'+(st.lv||'0')+'">'+lab+'</b><button data-h26="pod" class="'+(H.mode==='pod'?'on':'')+'">◎ TÀU CON</button><button data-h26="mis" class="'+(H.mode==='mis'?'on':'')+'">◎ TÊN LỬA</button>';if(c.__h!==h){c.__h=h;c.innerHTML=h;}}
 // ---------- khởi động ----------
 function prebakeSkin(){if(play())return;try{if(window.RIG25API&&RIG25API.prebake&&typeof L8309!=='undefined'){const o=L8309.wear('ship');if(o&&o.id!=='def')RIG25API.prebake(o);}}catch{}}
 let btH=0;function hookBT(){try{if(btH)return true;if(typeof activateSuper!=='function')return false;btH=1;/* bọc 1 lần (mô-đun khác bọc sau vẫn gọi qua lớp này) */const oa=activateSuper;
   const f=function(){const r=oa.apply(this,arguments);try{if(on('SET26')&&window.BT13!==false&&play()){Ct=-9;const s=state(true);if(s.lv==='thuong'||s.lv==='ct'){superTime+=BTS;CNT.bt13=(CNT.bt13|0)+1;window.__bt13=BTS;}}}catch{}return r;};
   f.__s13=1;activateSuper=f;return true;}catch{return false;}}
 const btI=setInterval(()=>{try{if(hookBT())clearInterval(btI);}catch{}},1000);
 let hooked=0;(function boot(){const a=hookStats(),b=hookLoop(),c=hookPods(),d=hookDraw();hooked=(a?1:0)+(b?2:0)+(c?4:0)+(d?8:0);if(hooked<15)setTimeout(boot,400);})();
 setInterval(()=>{try{hudTick();}catch{}},200);setInterval(()=>{try{if(!play())khoTick();}catch{}try{prebakeSkin();}catch{}},500);
 return {state,calc,bonus,quick,panel,H,holoImg,stage,SETS,setOf:k=>SOF[k],cnt:()=>Object.assign({},CNT),ncv:()=>NCV,SETS,SOF,hooked:()=>hooked,satActive,unit:()=>unit,mdps:()=>mdps};
})();
window.V26A=V26A;
