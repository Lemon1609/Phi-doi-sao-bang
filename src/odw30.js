'use strict';
// V3.0 · BẠO TẨU BUNG CÁNH THEO TỪNG SET (Overdrive Wings Registry)
//  Tầng 1 · Overdrive Core (dùng chung, BÁM lõi Bạo Tẩu có sẵn của game — activateSuper(): 6 s / SS 9 s, bất tử 0,8 s, sát thương ×1,4):
//   đọc superTime → wingProgress: bung 0→1 trong 0,25 s đầu (easeOutBack) · giữ 1 · nhấp nháy cảnh báo 1,5 s cuối · thu về 0 trong 0,25 s cuối.
//   Lúc kích hoạt bổ sung: xóa đạn địch bán kính 180 px (game gốc 120), bất tử tối thiểu 0,5 s (game đã 0,8), rung màn ~4 px 0,2 s.
//   Thời lượng giữ nguyên. Hỏa lực ×1,5 khi Bạo Tẩu cho MỌI chiến cơ / bộ (chủ dự án 05/12; Combat.factor, tắt ODWFIRE=false).
//  Tầng 2 · Registry: window.OVERDRIVE_WINGS[setId] = {onActivate(player,fx), update(dt,player,st), renderUnder(ctx,player,wp,time), renderOver?(…)}
//   setId = số Bộ (sets_v26.json) của chiến cơ đang bay. Bộ chưa đăng ký → 'default' = để nguyên cánh ảnh cũ của game (không vẽ thêm, không lỗi).
//   Bộ có renderer riêng → tắt cánh ảnh cũ (Evo21.drawWing / BtFx218.back) cho chiến cơ đó, vẽ cánh mới DƯỚI thân tàu (bọc SuperGame.drawShip ngoài cùng).
//  Hiệu năng: mọi lưỡi cánh / lưới lục giác / sóng / hạt dựng sẵn lúc tải thành sprite; trong trận chỉ drawImage + 'lighter'; 0 shadowBlur, 0 filter, 0 canvas mới.
//  Đã đăng ký: Bộ 6 (hologram cyan–hồng) · Bộ 1 (lưỡi dao lửa đỏ–cam–vàng, tầng theo bậc). Màu tia chạm Bạo Tẩu theo Bộ: REG[n].beam → ODW30API.beam().
//  Thêm Bộ mới: OVERDRIVE_WINGS[n]={...3 hàm...} (xem mẫu Bộ 6 bên dưới). Tắt: window.ODW30=false · thử nhanh: nút ⚡ (chế độ quản trị / ?test) hoặc ODW30API.test()
(()=>{
 const ON=()=>window.ODW30!==false&&window.V30B_OFF!==true;
 const TAU=Math.PI*2,mk=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.ceil(w));c.height=Math.max(1,Math.ceil(h));return c;};
 const easeOutBack=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);};
 const REG=window.OVERDRIVE_WINGS=window.OVERDRIVE_WINGS||{};
 const CNT={act:0,under:0,over:0,part:0,glitch:0,def:0,clear:0,skipOld:0};
 // ---------------- Bộ của chiến cơ đang bay ----------------
 let SETS=null;function sets(){if(SETS)return SETS;try{SETS=(window.V26A&&V26A.SETS)||null;}catch{}return SETS;}
 function shipIdx(){try{if(typeof Loadout!=='undefined'){const s=Loadout.ship();if(s&&s.type==='ct')return -1;}}catch{}try{return selected|0;}catch{return 0;}}
 function setIdOf(i){const S=sets();if(!S||i<0)return null;for(const s of S){const c=s.crafts||s.c||[];if(c.indexOf(i)>=0)return s.id;}return null;}
 function rendererFor(i){const id=setIdOf(i);return id!=null&&REG[id]?{id,R:REG[id]}:{id:'default',R:REG.default};}
 // ---------------- Overdrive Core ----------------
 const st={on:false,dur:6,t0:0,left:0,wp:0,blink:1,last:0,setId:null,sx:0,cl:1,al:0,open:9,vx:0,px:null,tilt:0,tiltG:0,p0:-9,nextP:1.2};
 const now=()=>performance.now()/1000;
 function core(dt){let s=0;try{s=superTime;}catch{}let m='';try{m=mode;}catch{}
  if(m!=='play'&&m!=='pause'&&!window.HANGAR_DEMO){st.on=false;st.wp=0;return;}
  if(s>0&&!st.on){st.on=true;st.dur=Math.max(s,.5);st.t0=now();st.nextP=.6;st.p0=-9;activate();}
  if(s<=0&&st.on){st.on=false;}
  st.left=Math.max(0,s);if(st.on&&s>st.dur)st.dur=s;/* Bạo Tẩu được kéo dài (lõi phi công / cộng hưởng) */const el=st.on?Math.max(0,now()-st.t0):0;/* thời gian từ lúc bung (đồng hồ thật — không âm khi superTime tăng thêm) */
  // V3.0 chuẩn chung (chủ dự án 05/12 07:27): CHỈ vẽ khi Bạo Tẩu · bung 0,25 s scaleX .15 → 1,1 → 1,0 · hết Bạo Tẩu: thu nhỏ + mờ dần 0,3 s rồi tắt (bỏ nhấp nháy cảnh báo)
  let sx=0,al=0,cl=1;if(st.on){const u=Math.min(1,el/.25);sx=u<.6?.15+(1.1-.15)*(1-Math.pow(1-u/.6,2)):1.1-.1*((u-.6)/.4)*(2-(u-.6)/.4);
   al=Math.min(1,el/.08);if(st.left<.3){cl=Math.max(0,st.left/.3);al*=cl;}}
  st.sx=sx;st.cl=cl;st.al=al;st.open=st.on?el:9;st.blink=1;st.wp=st.on&&al>0?Math.max(.001,sx*(.4+.6*cl)):0;
  // quán tính theo vận tốc ngang (±0,08 rad, hồi mượt về 0) + xung năng lượng mỗi 1,2 s
  let px=0;try{px=player.x;}catch{}if(st.px==null)st.px=px;const vx=dt>0?(px-st.px)/dt:0;st.px=px;st.vx+=((vx||0)-st.vx)*Math.min(1,dt*10);
  const tg=Math.max(-.08,Math.min(.08,-st.vx/320*.08));st.tilt+=(tg-st.tilt)*Math.min(1,dt*6);st.tiltG+=(st.tilt-st.tiltG)*Math.min(1,dt*6.7);
  if(st.on&&el>=st.nextP){st.p0=el;st.nextP=el+1.2;}}
 function activate(){CNT.act++;const i=shipIdx();const r=rendererFor(i);st.setId=r.id;
  // bổ sung lúc kích hoạt (chỉ trong trận thật)
  let m='';try{m=mode;}catch{}
  if(m==='play'&&!window.HANGAR_DEMO){try{const R2=180*180;const n0=bullets.length;bullets=bullets.filter(b=>{const dx=b.x-player.x,dy=b.y-player.y;return dx*dx+dy*dy>R2;});CNT.clear+=n0-bullets.length;}catch{}
   try{invuln=Math.max(invuln,.5);}catch{}try{if(window.L6309&&L6309.kick)L6309.kick(4,.2);}catch{}}
  try{const p=typeof player!=='undefined'?player:null;if(r.R&&r.R.onActivate)r.R.onActivate(p,FX);}catch(e){}}
 // hiệu ứng nền chung cho renderer: danh sách sóng / chớp sống trong toạ độ màn (vẽ trong VisualFX.draw)
 const FX={waves:[],add(o){if(this.waves.length<8)this.waves.push(Object.assign({t:0},o));}};
 // ---------------- móc vẽ ----------------
 let lastT=0;
 function hookShip(){if(typeof SuperGame==='undefined'||!SuperGame.drawShip||SuperGame.drawShip.__odw)return;const o=SuperGame.drawShip;
  const w=function(){if(!ON())return o.apply(this,arguments);const g=typeof ctx!=='undefined'?ctx:null;const p=typeof player!=='undefined'?player:null;
   const i=shipIdx();const r=rendererFor(i);let drew=false;
   if(g&&p&&st.wp>0&&r.R&&r.R.renderUnder&&r.id!=='default'){try{g.save();g.globalAlpha*=st.blink;r.R.renderUnder(g,p,st.wp,now());g.restore();drew=true;CNT.under++;}catch(e){try{g.restore();}catch{}}try{drawPC(g);}catch{}}
   const res=o.apply(this,arguments);
   if(drew&&r.R.renderOver){try{g.save();g.globalAlpha*=st.blink;r.R.renderOver(g,p,st.wp,now());g.restore();CNT.over++;}catch(e){try{g.restore();}catch{}}}
   return res;};
  for(const k in o)w[k]=o[k];w.__odw=1;SuperGame.drawShip=w;}
 function customNow(){const r=rendererFor(shipIdx());return r.id!=='default'&&!!r.R;}
 function hookOld(){try{if(window.Evo21&&Evo21.drawWing&&!Evo21.drawWing.__odw){const o=Evo21.drawWing;Evo21.drawWing=function(){if(ON()&&customNow()){CNT.skipOld++;return;}return o.apply(this,arguments);};Evo21.drawWing.__odw=1;}}catch{}
  try{if(window.BtFx218&&BtFx218.back&&!BtFx218.back.__odw){const o=BtFx218.back;BtFx218.back=function(){if(ON()&&customNow()){CNT.skipOld++;return;}return o.apply(this,arguments);};BtFx218.back.__odw=1;}}catch{}}
 function hookFx(){if(typeof VisualFX==='undefined'||!VisualFX.draw||VisualFX.draw.__odw)return;const o=VisualFX.draw;
  const w=function(){const r=o.apply(this,arguments);try{drawWaves();}catch{}return r;};for(const k in o)w[k]=o[k];w.__odw=1;VisualFX.draw=w;}
 function drawWaves(){if(!FX.waves.length)return;const g=ctx;const dt=Math.min(.05,now()-(drawWaves.t||now()));drawWaves.t=now();
  for(let k=FX.waves.length-1;k>=0;k--){const w=FX.waves[k];w.t+=dt;if(w.t>=w.d){FX.waves.splice(k,1);continue;}try{w.draw(g,w,w.t/w.d);}catch{FX.waves.splice(k,1);}}}
 // vòng cập nhật (dt theo đồng hồ thật, chặn 0,05 s)
 function tick(){const t=now(),dt=Math.min(.05,t-(lastT||t));lastT=t;if(!ON()){window.__odwSp=0;return;}try{core(dt);}catch{}try{tickDark();}catch{}
  if(st.on||st.wp>0){const r=rendererFor(shipIdx());if(r.R&&r.R.update&&r.id!=='default'){try{r.R.update(dt,typeof player!=='undefined'?player:null,st);}catch{}}}}
 // ---------------- V3.0 vá Bộ 6 (05/12): nền tối + nền trôi nhanh + hỏa lực ×1,5 ----------------
 //  on6(): Bộ có renderer riêng đang Bạo Tẩu (các mô-đun LED / tia chạm / tàu con đọc để tách lớp, đổi màu)
 //  nền: phủ rgba(0,0,0,.35) mượt 0,3 s (bọc NEN194.draw, sau lớp nền) · tốc độ nền ×2,4 (pkc26 đọc window.__odwSp)
 //  hỏa lực: Combat.factor ×1,5 trong lúc Bạo Tẩu cho MỌI bộ (luật lõi, chủ dự án 05/12). Tắt: ODWDARK / ODWFIRE = false
 function on6(){return ON()&&st.on&&customNow();}
 let dk=0,dkT=0;function tickDark(){const n=performance.now()/1000,dt=Math.min(.3,dkT?n-dkT:0);dkT=n;/* đồng hồ thật, không chặn 0,05 s → đúng 0,3 s cả khi máy chậm */const tg=window.ODWDARK!==false&&on6()?1:0;dk=tg?Math.min(1,dk+dt/.3):Math.max(0,dk-dt/.3);window.__odwSp=dk>0?1+1.4*dk:0;}
 function hookNen(){if(typeof NEN194==='undefined'||!NEN194.draw||NEN194.draw.__odw)return;const o=NEN194.draw;
  const w=function(){const r=o.apply(this,arguments);try{if(dk>.004){ctx.save();ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.fillStyle='rgba(0,0,0,'+(.35*dk).toFixed(3)+')';ctx.fillRect(0,0,W,H);ctx.restore();CNT.dark=(CNT.dark||0)+1;}}catch{}return r;};
  for(const k in o)w[k]=o[k];w.__odw=1;NEN194.draw=w;}
 function hookFire(){if(typeof Combat==='undefined'||!Combat.factor||Combat.factor.__odw)return;const o=Combat.factor;
  const w=function(){const r=o.apply(this,arguments);try{let m='';try{m=mode;}catch{}if(window.ODWFIRE!==false&&ON()&&(m==='play'||m==='pause')&&!window.HANGAR_DEMO&&superTime>0)return r*1.5;/* chủ dự án 05/12: luật lõi Bạo Tẩu cho MỌI bộ */}catch{}return r;};
  for(const k in o)w[k]=o[k];w.__odw=1;Combat.factor=w;}
 // ---------------- default: giữ nguyên cánh ảnh cũ ----------------
 REG.default=REG.default||{id:'default',onActivate(){CNT.def++;},update(){},renderUnder(){}};
 // ====================================================================================================
 // BỘ #6 · SIÊU NGHIỆM U LINH — cánh hologram 3 tầng lưỡi vát nhọn + lưới lục giác + mảnh dữ liệu
 // ====================================================================================================
 const C6={core:'#ffffff',main:'#00f0ff',edge:'#ff2ae6',tip:'#ffe082'};
 const S6={};const POOL6=[];for(let j=0;j<64;j++)POOL6.push({on:false,x:0,y:0,vx:0,vy:0,life:0,max:1,im:null,dust:false});let p6n=0,g6={t:0,until:0,next:1.2,dx:0};
 function grab6(){for(const q of POOL6)if(!q.on){q.on=true;q.life=0;return q;}return null;}
 function blade(L,Wd){// lưỡi năng lượng vát nhọn nằm ngang hướng +x, gốc ở (pad, h/2)
  const pad=10,c=mk(L+pad*2,Wd+pad*2),g=c.getContext('2d'),y=pad+Wd/2,x0=pad,x1=pad+L;
  const path=()=>{g.beginPath();g.moveTo(x0,y-Wd*.42);g.lineTo(x0+L*.62,y-Wd*.5);g.lineTo(x1-L*.08,y-Wd*.18);g.lineTo(x1,y);g.lineTo(x1-L*.22,y+Wd*.30);g.lineTo(x0+L*.48,y+Wd*.5);g.lineTo(x0+L*.18,y+Wd*.22);g.lineTo(x0,y+Wd*.32);g.closePath();};
  g.globalCompositeOperation='lighter';
  // V3.0 vá Bộ 6: quầng mềm ở rìa ngoài = hình lưỡi tô hồng–cyan, thu 1/5 rồi phóng lại (mờ tự nhiên, dựng 1 lần lúc tải)
  {const k=5,sw=Math.ceil(c.width/k),sh=Math.ceil(c.height/k),sm=mk(sw,sh),sg=sm.getContext('2d');sg.scale(1/k,1/k);sg.translate(0,0);
   const gp=()=>{sg.beginPath();sg.moveTo(x0,y-Wd*.42);sg.lineTo(x0+L*.62,y-Wd*.5);sg.lineTo(x1-L*.08,y-Wd*.18);sg.lineTo(x1,y);sg.lineTo(x1-L*.22,y+Wd*.30);sg.lineTo(x0+L*.48,y+Wd*.5);sg.lineTo(x0+L*.18,y+Wd*.22);sg.lineTo(x0,y+Wd*.32);sg.closePath();};
   gp();const q=sg.createLinearGradient(x0,0,x1,0);q.addColorStop(0,C6.main);q.addColorStop(.6,C6.main);q.addColorStop(1,C6.edge);sg.fillStyle=q;sg.lineWidth=Wd*.35;sg.strokeStyle=q;sg.stroke();sg.fill();
   g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.globalAlpha=.30;g.drawImage(sm,0,0,c.width,c.height);g.globalAlpha=.16;g.drawImage(sm,-3,-3,c.width+6,c.height+6);}
  path();const lg=g.createLinearGradient(x0,0,x1,0);lg.addColorStop(0,'rgba(0,240,255,.46)');lg.addColorStop(.7,'rgba(0,240,255,.24)');lg.addColorStop(1,'rgba(255,42,230,.36)');g.fillStyle=lg;g.globalAlpha=1;g.fill();
  path();g.strokeStyle=C6.main;g.globalAlpha=.6;g.lineWidth=1;g.stroke();/* viền mảnh mờ thay nét cứng */
  // gân mạch sáng chạy dọc lưỡi
  g.strokeStyle=C6.core;g.globalAlpha=.9;g.lineWidth=1.3;g.beginPath();g.moveTo(x0+4,y-1);g.lineTo(x0+L*.55,y-Wd*.12);g.lineTo(x1-6,y);g.stroke();
  g.globalAlpha=.55;g.lineWidth=.9;g.beginPath();g.moveTo(x0+L*.2,y+Wd*.16);g.lineTo(x0+L*.5,y+Wd*.24);g.stroke();g.beginPath();g.moveTo(x0+L*.3,y-Wd*.3);g.lineTo(x0+L*.62,y-Wd*.36);g.stroke();
  // chấm nhấn đầu mút
  for(const [r,a] of [[6,.25],[3.4,.6],[1.8,1]]){g.globalAlpha=a;g.fillStyle=a===1?'#fff':C6.tip;g.beginPath();g.arc(x1-1,y,r,0,TAU);g.fill();}
  return {c,ox:pad,oy:pad+Wd/2,L};}
 function hexPath(g,cx,cy,r,rot){g.beginPath();for(let k=0;k<6;k++){const a=rot+k*Math.PI/3;g[k?'lineTo':'moveTo'](cx+Math.cos(a)*r,cy+Math.sin(a)*r);}g.closePath();}
 function bake6(){if(S6.ok)return;S6.ok=1;
  // vòng lưới lục giác mảnh (đồng bộ lõi Giáp / Tàu con Bộ 6)
  const R=54,c=mk(R*2+12,R*2+12),g=c.getContext('2d'),cx=c.width/2,cy=c.height/2;g.globalCompositeOperation='lighter';
  g.strokeStyle=C6.main;g.globalAlpha=.55;g.lineWidth=1.1;hexPath(g,cx,cy,R,0);g.stroke();g.globalAlpha=.35;hexPath(g,cx,cy,R-9,Math.PI/6);g.stroke();
  g.strokeStyle=C6.edge;g.globalAlpha=.45;for(let k=0;k<12;k++){const a=k*TAU/12,x=cx+Math.cos(a)*(R-4.5),y=cy+Math.sin(a)*(R-4.5);hexPath(g,x,y,4.2,0);g.stroke();}
  g.strokeStyle=C6.core;g.globalAlpha=.35;g.setLineDash([3,5]);g.beginPath();g.arc(cx,cy,R-16,0,TAU);g.stroke();S6.ring=c;
  // sóng lục giác (khung trắng-viền màu, vẽ phóng theo bán kính)
  const mkWave=col=>{const r=64,c=mk(r*2+16,r*2+16),g=c.getContext('2d'),x=c.width/2;g.globalCompositeOperation='lighter';for(const [w,a] of [[9,.18],[4.5,.45],[1.6,1]]){g.strokeStyle=a===1?'#fff':col;g.globalAlpha=a;g.lineWidth=w;hexPath(g,x,x,r,Math.PI/6);g.stroke();}return c;};
  S6.waveC=mkWave(C6.main);S6.waveM=mkWave(C6.edge);
  const fl=mk(96,96),fg=fl.getContext('2d'),gr=fg.createRadialGradient(48,48,0,48,48,48);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.35,'rgba(160,250,255,.55)');gr.addColorStop(1,'rgba(0,240,255,0)');fg.fillStyle=gr;fg.fillRect(0,0,96,96);S6.flash=fl;
  // mảnh dữ liệu: thoi + vạch ngắn, 2 màu
  const shard=(col,dash)=>{const c=mk(dash?14:10,dash?4:14),g=c.getContext('2d');g.fillStyle=col;if(dash){g.fillRect(0,1,14,2);g.globalAlpha=.6;g.fillRect(0,0,6,4);}else{g.beginPath();g.moveTo(5,0);g.lineTo(10,7);g.lineTo(5,14);g.lineTo(0,7);g.closePath();g.fill();g.fillStyle='#fff';g.globalAlpha=.7;g.fillRect(4,5,2,4);}return c;};
  S6.sh=[shard(C6.main,0),shard(C6.edge,0),shard(C6.main,1),shard(C6.edge,1)];
  const dot=col=>{const c=mk(12,12),g=c.getContext('2d'),r=g.createRadialGradient(6,6,0,6,6,6);r.addColorStop(0,'#ffffff');r.addColorStop(.35,col);r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,12,12);return c;};S6.dust=[dot(C6.main),dot(C6.edge),dot('#e9fbff')];}
 // 3 tầng lưỡi: góc (độ, 0 = ngang ra ngoài, âm = chếch lên mũi), gốc lệch so với tâm tàu, chiều dài theo lưỡi
 function wingK(p){let s=46;try{s=(p&&(p.size||p.r||p.radius))||46;}catch{}return Math.max(.7,Math.min(1.25,s/46));}
 // ---- chung: bề ngang thân chiến cơ đang bay (px game) — đo phần đặc ảnh SHIP118 một lần / khung; khung vẽ cao 129,7 px game ----
 const SWC={};function shipW(){let i=0;try{i=selected|0;}catch{}try{if(window.SET01API&&window.SET01!==false){const w1=SET01API.shipWOf&&SET01API.shipWOf(i);if(w1)return w1;}}catch{}
  let t='tim';try{t=(window.Dan299&&Dan299.tierOf(i))||'tim';}catch{}const k=i+'_'+t;const v=SWC[k];if(typeof v==='number')return v*1.08;
  if(!v){SWC[k]='…';try{const u=SHIP118[String(i)]&&SHIP118[String(i)][t];if(u){const im=new Image();im.onload=()=>{try{const c=mk(im.width,im.height),g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,c.width,c.height).data;let x0=1e9,x1=-1;
     for(let y=0;y<c.height;y+=2)for(let x=0;x<c.width;x++)if(d[(y*c.width+x)*4+3]>80){if(x<x0)x0=x;if(x>x1)x1=x;}SWC[k]=x1>0?(x1-x0+1)*129.7/im.width:100;}catch{SWC[k]=100;}};im.src=u;}}catch{}}
  return 100;}
 // ---- chung: dáng cánh của Bộ (ws) → dùng cho cánh chiến cơ + cánh tàu con ----
 //  ws = {im, L:{sx,sy,sw,sh,px,py,len}, R:{…}} — px,py = khớp gốc trong vùng nguồn, len = bề dài cánh (gốc → ngọn) theo px nguồn
 function drawWing(g,ws,side,x,y,s,sxk,ang,a){const Q=side<0?ws.L:ws.R;g.save();g.translate(x,y);g.rotate(side<0?ang:-ang);g.scale(s*sxk,s);g.globalAlpha=a;
  g.drawImage(ws.im,Q.sx,Q.sy,Q.sw,Q.sh,-Q.px,-Q.py,Q.sw,Q.sh);g.restore();}
 // ====================================================================================================
 // CÁNH ẢNH THEO BỘ (chuẩn chung, chủ dự án 05/12): ảnh cánh đôi nền đen #000 (WebP q88, KHÔNG tách nền) → cắt đôi width/2 = wingLeft / wingRight,
 //  vẽ 'lighter' DƯỚI thân tàu (nền đen cộng 0 → không viền). CHỈ khi Bạo Tẩu. Bung 0,25 s scaleX .15 → 1,1 → 1,0 · thu + mờ 0,3 s cuối.
 //  2 lớp lệch pha: bóng 1,08× α .35 trễ 0,15 s + lớp chính α .88–1 · vỗ ±0,05 rad sin(t·7) quanh khớp gốc · quán tính vx ±0,08 rad
 //  chớp bung 0,2 s (lens flare ngang + vòng sóng) · xung 1,2 s: vệt sáng quét gốc → ngọn + rụng hạt dày hơn, lệch ngược vx (Object Pool 64)
 //  cfg: key ảnh trong ODW30_IMG · L/R = {px,py (khớp gốc trong NỬA ảnh 512×576), len (khớp → ngọn xa nhất)} · rx(sw) = khoảng khớp gốc ↔ tâm
 // ====================================================================================================
 const IMGC0={};function imgOf0(key){let o=IMGC0[key];if(!o){o=IMGC0[key]={im:null,ok:false};const u=window.ODW30_IMG&&ODW30_IMG[key];if(u){o.im=new Image();o.im.onload=()=>{o.ok=true;};o.im.src=u;}}return o;}
 const IMGC={};function imgOf(key){let o=IMGC[key];if(!o){o=IMGC[key]={im:null,ok:false};const u=window.ODW30_IMG&&ODW30_IMG[key];if(u){o.im=new Image();o.im.onload=()=>{o.ok=true;};o.im.src=u;}}if(!o.ok)return null;if(window.T51===false||window.T51WING===false)return o.im;return o.a||(o.a=alpha51(o.im));}
 /* T51 (chủ dự án 05/12 21:33): ảnh cánh nền đen → bản có kênh alpha (α = sáng nhất 3 kênh, màu chia lại) dựng 1 lần. Vẽ 'lighter' trên nền đục cho kết quả y hệt bản nền đen,
    nhưng trên canvas trong suốt (sân khấu Sảnh chép khung trận) không còn khối chữ nhật đen. Tắt: window.T51WING=false */
 function alpha51(im){try{const c=mk(im.naturalWidth,im.naturalHeight),g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,c.width,c.height),p=d.data;
   for(let i=0;i<p.length;i+=4){const m=Math.max(p[i],p[i+1],p[i+2]);if(m<3){p[i+3]=0;continue;}const k=255/m;p[i]=Math.min(255,p[i]*k);p[i+1]=Math.min(255,p[i+1]*k);p[i+2]=Math.min(255,p[i+2]*k);p[i+3]=m;}
   g.putImageData(d,0,0);c.naturalWidth=c.width;c.naturalHeight=c.height;return c;}catch{return im;}}
 function flareSpr(a,b){const k='lf'+a+b;if(IMGC[k])return IMGC[k];const c=mk(320,14),g=c.getContext('2d'),q=g.createLinearGradient(0,0,320,0);
  q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(.42,a);q.addColorStop(.5,'#ffffff');q.addColorStop(.58,b);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,5,320,4);g.globalAlpha=.35;g.fillRect(0,2,320,10);return IMGC[k]=c;}
 const RYf=C=>typeof C.ry==='function'?C.ry():C.ry;
 function imgWing(C){
  const ws=()=>{const im=imgOf(C.key);return im?{im,L:{sx:0,sy:0,sw:512,sh:576,px:C.L.px,py:C.L.py,len:C.L.len},R:{sx:512,sy:0,sw:512,sh:576,px:C.R.px,py:C.R.py,len:C.R.len}}:null;};
  const geo=()=>{const sw=shipW(),rx=C.rx(sw),len=sw*C.span/2-rx;return {sw,rx,len,s:len/C.L.len};};
  let gl={t:0,until:0,next:1.2,dx:0};
  return {id:C.id,name:C.name,beam:C.beam,col:C.col,wings:ws,tier:C.tier,
   onActivate(p,fx){C.bake();imgOf(C.key);if(!p)return;const x=p.x,y=p.y,S=C.spr();
    fx.add({d:.2,draw(g,w,u){const L=flareSpr(C.col.a,C.col.b),k=.5+1.4*u;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u);g.drawImage(L,x-L.width*k/2,y-7,L.width*k,14);g.restore();}});
    fx.add({d:.3,draw(g,w,u){const r=12+120*(1-Math.pow(1-u,2));const im=S.waveA,s=r/64;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u)*.9;g.translate(x,y);g.drawImage(im,-im.width/2*s,-im.height/2*s,im.width*s,im.height*s);g.restore();}});
    fx.add({d:.46,draw(g,w,u){const v=Math.max(0,(u-.12)/.88);if(v<=0)return;const r=16+150*(1-Math.pow(1-v,3));const im=S.waveB,s=r/64;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-v)*.7;g.translate(x,y);g.rotate(-v*.5);g.drawImage(im,-im.width/2*s,-im.height/2*s,im.width*s,im.height*s);g.restore();}});
    fx.add({d:.18,draw(g,w,u){const s=(1+u*1.6)*.9;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u);g.drawImage(S.flash,x-48*s,y-48*s,96*s,96*s);g.restore();}});
    gl.next=.8+Math.random();},
   update(dt,p,st){C.bake();if(!p)return;const P=C.pool,S=C.spr();gl.t+=dt;
    if(C.glitch&&gl.t>=gl.next){gl.until=gl.t+.06+Math.random()*.03;gl.dx=(Math.random()<.5?-1:1)*(2+Math.random());gl.next=gl.t+1.2+Math.random()*1.2;CNT.glitch++;}
    if(st.wp>.6){const G=geo(),pul=st.open-st.p0<.35,T=C.tier?C.tier():3,b=.45+.04*T;const n=(Math.random()<(pul?.95:b)?1:0)+(Math.random()<(pul?.95:.7)?1:0)+(pul&&Math.random()<.6?1:0);
     for(let j=0;j<n;j++){let q=null;for(const o of P)if(!o.on){q=o;break;}if(!q)break;q.on=true;q.life=0;const dust=j>0,side=Math.random()<.5?-1:1,f=.25+Math.random()*.75;
      const W51=window.T51!==false&&window.T51WING!==false;q.x=p.x+side*((W51?G.rx*(window.T51RX??.82):G.rx)+G.len*f);q.y=p.y+RYf(C)-(W51?G.sw*(window.T51RY??.12):0)-G.len*f*(.1+Math.random()*.35);q.vx=side*(dust?6+Math.random()*14:14+Math.random()*22)-st.vx*.25;q.vy=dust?110+Math.random()*90:70+Math.random()*80;
      q.max=dust?.5+Math.random()*.35:.45+Math.random()*.3;q.dust=dust;q.im=dust?S.dust[(Math.random()*S.dust.length)|0]:S.sh[(Math.random()*S.sh.length)|0];CNT.part++;}}
    let n2=0;for(const q of P){if(!q.on)continue;q.life+=dt;if(q.life>=q.max){q.on=false;continue;}q.x+=q.vx*dt;q.y+=q.vy*dt;q.vx*=.96;n2++;}C.n=n2;},
   renderUnder(g,p,wp,t){C.bake();const W=ws(),S=C.spr(),G=geo(),x=p.x,y=p.y,cl=.4+.6*st.cl,A=st.al,T=C.tier?C.tier():3,aT=C.alpT?C.alpT[T]:1;
    g.save();g.globalCompositeOperation='lighter';
    if(S.ring){const R=S.ring,rs=.92*wingK(p)*st.sx*cl;g.save();g.translate(x,y+4);g.rotate(t*.35);g.globalAlpha=.5*A;g.drawImage(R,-R.width/2*rs,-R.height/2*rs,R.width*rs,R.height*rs);g.restore();}
    if(W){const osc=.5+.5*Math.sin(t*7),fl=.05*Math.sin(t*7),flG=.05*Math.sin((t-.15)*7),gx=gl.t<gl.until?gl.dx:0;
     const W51=window.T51!==false&&window.T51WING!==false,rx51=W51?G.rx*(window.T51RX??.82):G.rx,ry51=W51?RYf(C)-G.sw*(window.T51RY??.12):RYf(C);/* T51: gốc cánh đẩy lên ngang vai (−0,12 bề ngang thân) + kéo sát hông (×0,82); scale theo bề ngang thân thật (shipW) */
     for(const side of [-1,1]){const ax=x+side*rx51,ay=y+ry51;
      drawWing(g,W,side,ax+gx,ay,G.s*1.08*cl,st.sx,flG-st.tiltG*side,.35*A*aT);
      drawWing(g,W,side,ax,ay,G.s*cl,st.sx,fl-st.tilt*side,(.88+.12*osc)*A*aT);
      const pu=(st.open-st.p0)/.35;if(pu>=0&&pu<1){const d=G.len*st.sx*cl*pu,fx=ax+side*d,fy=ay-d*C.sweep;const k=.32+.22*(1-pu);g.globalAlpha=A*(1-pu)*.9;g.drawImage(S.flash,fx-48*k,fy-48*k,96*k,96*k);}}}
    for(const q of C.pool){if(!q.on)continue;const a=1-q.life/q.max;g.globalAlpha=a*(q.dust?.75:.9)*A;const s2=q.dust?.6+.5*a:1;g.drawImage(q.im,q.x-q.im.width*s2/2,q.y-q.im.height*s2/2,q.im.width*s2,q.im.height*s2);}
    g.restore();}};}
 // ---- Bộ 6: ảnh cánh plasma hologram cyan–hồng (gốc cánh = mũi nhọn trong cùng; lùi ra 4 px để lộ khối lưới lục giác) ----
 const sprS6=()=>({waveA:S6.waveC,waveB:S6.waveM,flash:S6.flash,ring:S6.ring,dust:S6.dust,sh:S6.sh});
 const C6W={id:6,name:'Siêu Nghiệm U Linh',key:'set06_wing',beam:{outer:'#ff2ae6',inner:'#00f0ff',ring:'#00f0ff'},col:{a:'#00f0ff',b:'#ff2ae6',core:'#ffffff'},
  L:{px:418,py:270,len:418},R:{px:93,py:270,len:418},span:2.35,rx:sw=>sw*.36+2/* T47: sát sườn hơn (cũ .42·sw+4) */,ry:4,sweep:.38,glitch:true,bake:()=>bake6(),spr:sprS6,pool:POOL6,n:0};
 REG[6]=imgWing(C6W);
 // ---- Bộ 1: ảnh cánh plasma đỏ–cam–vàng (khớp gốc = lõi phản lực tròn; gắn sát sườn chiến cơ Bộ 1) ----
 const C1={core:'#fff3c4',main:'#ff8a1f',edge:'#ff2e1a',tip:'#ffd23f'};
 const S1={};const POOL1=[];for(let j=0;j<64;j++)POOL1.push({on:false,x:0,y:0,vx:0,vy:0,life:0,max:1,im:null,dust:false});
 function bake1(){if(S1.ok)return;S1.ok=1;
  const mkWave=col=>{const r=64,c=mk(r*2+16,r*2+16),g=c.getContext('2d'),x=c.width/2;g.globalCompositeOperation='lighter';for(const [w,a] of [[10,.2],[5,.45],[1.8,1]]){g.strokeStyle=a===1?'#fff6d8':col;g.globalAlpha=a;g.lineWidth=w;g.beginPath();g.arc(x,x,r,0,TAU);g.stroke();}return c;};
  S1.waveO=mkWave(C1.main);S1.waveR=mkWave(C1.edge);
  const fl=mk(96,96),fg=fl.getContext('2d'),gr=fg.createRadialGradient(48,48,0,48,48,48);gr.addColorStop(0,'rgba(255,255,240,1)');gr.addColorStop(.35,'rgba(255,190,90,.6)');gr.addColorStop(1,'rgba(255,60,20,0)');fg.fillStyle=gr;fg.fillRect(0,0,96,96);S1.flash=fl;
  const dot=col=>{const c=mk(12,12),g=c.getContext('2d'),r=g.createRadialGradient(6,6,0,6,6,6);r.addColorStop(0,'#fffbe8');r.addColorStop(.35,col);r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,12,12);return c;};
  const streak=col=>{const c=mk(4,14),g=c.getContext('2d'),q=g.createLinearGradient(0,0,0,14);q.addColorStop(0,'#fff6d8');q.addColorStop(.4,col);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(1,0,2,14);return c;};
  S1.dust=[dot(C1.main),dot(C1.tip),dot(C1.edge)];S1.sh=[streak(C1.main),streak(C1.tip)];}
 const RX1=[8.5,15.7,25.6,31.2],RY1=[15.5,16.5,17.2,13.4];/* px game, bậc T1..T4 (Tím+5/SS dùng T4) */
 function tier1(){let t='tim';try{t=(window.Dan299&&Dan299.tierOf(5))||'tim';}catch{}return t==='thuong'?0:t==='luc'?1:t==='lam'?2:3;}
 const C1W={id:1,name:'Đột Kích Tiên Phong',key:'set01_wing',beam:{outer:'#ff3b1f',inner:'#ffb020',ring:'#ff8a1f'},col:{a:'#ffb020',b:'#ff3b1f',core:'#fff3c4'},
  L:{px:426.5,py:287.4,len:407},R:{px:86.6,py:286.9,len:407},span:2.35,rx:()=>RX1[tier1()],ry:()=>RY1[tier1()]/* T47: gốc cánh ngang GIỮA sườn tàu (giữa đỉnh–đáy thân, đo trên ảnh từng bậc) và lùi vào trong 85 % nửa bề ngang thân ở hàng đó */,sweep:.22,glitch:false,tier:tier1,alpT:[.78,.86,.94,1],
  bake:()=>bake1(),spr:()=>({waveA:S1.waveO,waveB:S1.waveR,flash:S1.flash,ring:null,dust:S1.dust,sh:S1.sh}),pool:POOL1,n:0};
 REG[1]=imgWing(C1W);
 // ====================================================================================================
 // V3.0 KHUNG 13 SET (chủ dự án 05/12 12:11) · 4 NHÓM HIỆU ỨNG BẠO TẨU theo Set (sets_v26.json st.bt):
 //  'canh'    Cánh xòe              — #1 / #6 ảnh cánh riêng ở trên; #4 / #13 dùng cánh Bạo Tẩu sẵn có của tàu (chưa có tranh)
 //  'phao'    Pháo đài · Vệ tinh    — #2 / #7: 4 vệ tinh lục giác quay quỹ đạo elip (nửa sau dưới thân, nửa trước đè thân) + 2 tấm giáp vai
 //  'halo'    Vòng Halo · Trường lực — #10 / #12: vòng kép khắc vạch xoay + vòng trong ngược chiều + sóng trường lực mỗi nhịp xung 1,2 s
 //  'phanluc' Phản lực · Lưỡi đao   — #3 / #5 / #8 / #9 / #11: 2 cặp lưỡi phản lực vuốt dọc ra sau từ vai + luồng phản lực giữa
 //  Sprite dựng 1 lần theo màu Set (lúc tải trang, ngoài trận), 0 shadowBlur, vẽ 'lighter' DƯỚI thân. Tắt cả nhóm: window.BT13G=false.
 // ====================================================================================================
 const GRP={};
 function grpBake(kind,a,b){const key=kind+a+b;if(GRP[key])return GRP[key];const o={};
  const glow=(R,c0,c1)=>{const c=mk(R*2,R*2),g=c.getContext('2d'),r=g.createRadialGradient(R,R,0,R,R,R);r.addColorStop(0,c0);r.addColorStop(.4,c1);r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,R*2,R*2);return c;};
  o.flash=glow(48,'rgba(255,255,255,1)',a);
  if(kind==='phao'){const c=mk(44,44),g=c.getContext('2d');g.globalCompositeOperation='lighter';
    g.drawImage(glow(22,'rgba(255,255,255,.9)',a),0,0);for(const [w,al] of [[5,.3],[2,.95]]){g.globalAlpha=al;g.strokeStyle=al>.5?b:a;g.lineWidth=w;hexPath(g,22,22,12,Math.PI/6);g.stroke();}
    g.globalAlpha=.9;g.strokeStyle='#ffffff';g.lineWidth=1.6;g.beginPath();g.moveTo(22,10);g.lineTo(22,2);g.moveTo(17,12);g.lineTo(15,5);g.moveTo(27,12);g.lineTo(29,5);g.stroke();o.sat=c;
    const p=mk(64,28),q=p.getContext('2d'),gr=q.createLinearGradient(0,0,64,0);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(.35,a);gr.addColorStop(1,b);q.globalAlpha=.55;q.fillStyle=gr;q.beginPath();q.moveTo(4,6);q.lineTo(60,2);q.lineTo(56,24);q.lineTo(10,20);q.closePath();q.fill();
    q.globalAlpha=1;q.strokeStyle='#ffffff';q.lineWidth=1.2;q.stroke();o.plate=p;}
  if(kind==='halo'){const R=100,c=mk(R*2+8,R*2+8),g=c.getContext('2d'),C=R+4;g.globalCompositeOperation='lighter';
    for(const [w,al,col] of [[10,.16,a],[3.2,.7,a],[1.2,1,'#ffffff']]){g.globalAlpha=al;g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.arc(C,C,R-6,0,TAU);g.stroke();}
    g.globalAlpha=.55;g.strokeStyle=b;g.lineWidth=1.4;g.beginPath();g.arc(C,C,R-18,0,TAU);g.stroke();
    g.globalAlpha=.85;g.strokeStyle=b;g.lineWidth=2;for(let k=0;k<24;k++){const t=k*TAU/24,r0=R-18,r1=k%3?R-12:R-2;g.beginPath();g.moveTo(C+Math.cos(t)*r0,C+Math.sin(t)*r0);g.lineTo(C+Math.cos(t)*r1,C+Math.sin(t)*r1);g.stroke();}o.ring=c;
    const c2=mk(140,140),q=c2.getContext('2d');q.globalCompositeOperation='lighter';q.setLineDash([10,7]);q.strokeStyle=b;q.globalAlpha=.75;q.lineWidth=2.4;q.beginPath();q.arc(70,70,62,0,TAU);q.stroke();
    q.setLineDash([]);q.strokeStyle='#ffffff';q.globalAlpha=.6;q.lineWidth=1;q.beginPath();q.arc(70,70,55,0,TAU);q.stroke();o.ring2=c2;
    const w=mk(136,136),wg=w.getContext('2d');wg.globalCompositeOperation='lighter';for(const [lw,al,col] of [[9,.2,a],[3.5,.6,b],[1.3,1,'#fff']]){wg.globalAlpha=al;wg.strokeStyle=col;wg.lineWidth=lw;wg.beginPath();wg.arc(68,68,60,0,TAU);wg.stroke();}o.wave=w;}
  if(kind==='phanluc'){const W=34,H=170,c=mk(W,H),g=c.getContext('2d');g.globalCompositeOperation='lighter';
    const L=(w2,al,c0,c1)=>{const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,c0);gr.addColorStop(.25,c1);gr.addColorStop(1,'rgba(0,0,0,0)');g.globalAlpha=al;g.fillStyle=gr;g.beginPath();g.moveTo(W/2-w2,4);g.quadraticCurveTo(W/2-w2*1.15,H*.4,W/2,H);g.quadraticCurveTo(W/2+w2*1.15,H*.4,W/2+w2,4);g.closePath();g.fill();};
    L(15,.45,a,b);L(8,.8,'#ffffff',a);L(2.6,1,'#ffffff','#ffffff');o.blade=c;
    const e=mk(40,120),q=e.getContext('2d'),gr=q.createLinearGradient(0,0,0,120);gr.addColorStop(0,'#ffffff');gr.addColorStop(.2,a);gr.addColorStop(.6,b);gr.addColorStop(1,'rgba(0,0,0,0)');q.globalCompositeOperation='lighter';q.fillStyle=gr;
    q.beginPath();q.moveTo(8,0);q.lineTo(32,0);q.lineTo(22,120);q.lineTo(18,120);q.closePath();q.fill();o.exh=e;}
  return GRP[key]=o;}
 function grpWing(s0){const kind=s0.bt,col={a:s0.col[0],b:s0.col[1]||s0.col[0],core:'#ffffff'};
  const bake=()=>grpBake(kind,col.a,col.b);
  /* Set #2 (06/12): vệ tinh = pháo tháp tròn vàng vành lục (ảnh set02_turret, nền trong suốt, source-over, 34–38 px), thay lục giác chung + bỏ 2 tấm giáp vai. Về cũ: window.SET02OLD=true */
  const TUR=()=>{if(s0.id!==2||window.SET02===false||window.SET02OLD===true)return null;const o=imgOf0('set02_turret');return o&&o.ok?o.im:null;};
  const sat=(g,S,x,y,k,al)=>{const T=TUR();if(T){const d=34+(k-.5)/.24*4,a=Math.min(1,al*1.15),c=g.globalCompositeOperation;g.globalCompositeOperation='source-over';g.globalAlpha=a;g.drawImage(T,x-d/2,y-d/2,d,d);g.globalCompositeOperation=c;CNT.tur=(CNT.tur|0)+1;return;}g.globalAlpha=al;g.drawImage(S.sat,x-22*k,y-22*k,44*k,44*k);};
  const rec=(x,y,sw,sx,t)=>{const rx=sw*.86*sx,ry=sw*.36*sx,L=[];for(let k=0;k<4;k++){const an=t*1.4+k*TAU/4;L.push(x+Math.cos(an)*rx,y+4+Math.sin(an)*ry);}window.SET02SATS={p:L,t:performance.now()};};
  return {id:s0.id,name:s0.ten,grp:kind,col,beam:{outer:col.b,inner:col.a,ring:col.a},
   onActivate(p,fx){const S=bake();if(!p)return;const x=p.x,y=p.y;CNT.grp=(CNT.grp|0)+1;
    fx.add({d:.2,draw(g,w,u){const L=flareSpr(col.a,col.b),k=.5+1.4*u;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u);g.drawImage(L,x-L.width*k/2,y-7,L.width*k,14);g.restore();}});
    fx.add({d:.18,draw(g,w,u){const s=(1+u*1.6)*.9;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u);g.drawImage(S.flash,x-48*s,y-48*s,96*s,96*s);g.restore();}});
    if(S.wave)fx.add({d:.35,draw(g,w,u){const r=14+130*(1-Math.pow(1-u,2)),s=r/60;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u)*.85;g.drawImage(S.wave,x-68*s,y-68*s,136*s,136*s);g.restore();}});},
   update(){},
   renderUnder(g,p,wp,t){const S=bake(),x=p.x,y=p.y,A=st.al*(.4+.6*st.cl),sx=st.sx,sw=shipW();if(A<=0)return;CNT.grpU=(CNT.grpU|0)+1;
    g.save();g.globalCompositeOperation='lighter';
    if(kind==='phao'){const rx=sw*.86*sx,ry=sw*.36*sx;if(TUR())rec(x,y,sw,sx,t);else for(const sd of [-1,1]){g.save();g.translate(x+sd*sw*.5*sx,y+8);g.rotate(sd*.32-st.tilt*sd);g.scale(sd*sx,1);g.globalAlpha=.85*A;g.drawImage(S.plate,-6,-14,64*.9,28*.9);g.restore();}
     for(let k=0;k<4;k++){const an=t*1.4+k*TAU/4,sy=Math.sin(an);if(sy<0)sat(g,S,x+Math.cos(an)*rx,y+4+sy*ry,.62+.12*sy,.75*A);}}
    if(kind==='halo'){const D=sw*1.95*sx*(.9+.1*st.cl),D2=sw*1.32*sx;g.save();g.translate(x,y+4);g.rotate(t*.8);g.globalAlpha=.72*A;g.drawImage(S.ring,-D/2,-D/2,D,D);g.restore();
     g.save();g.translate(x,y+4);g.rotate(-t*1.3);g.globalAlpha=.7*A;g.drawImage(S.ring2,-D2/2,-D2/2,D2,D2);g.restore();
     const u=(st.open-st.p0)/.6;if(u>=0&&u<1){const r=sw*.5+sw*1.4*u,s=r/60;g.globalAlpha=(1-u)*.8*A;g.drawImage(S.wave,x-68*s,y+4-68*s,136*s,136*s);}}
    if(kind==='phanluc'){const fl=1+.07*Math.sin(t*31+x*.1),L=sw*1.45*sx*fl;
     for(const sd of [-1,1])for(const [dx,an,lk,al] of [[.28,.42,1,.9],[.42,.78,.78,.7]]){g.save();g.translate(x+sd*sw*dx,y+2);g.rotate(sd*(-an)+(-st.tilt*sd*.6));const w=34*L/170;g.globalAlpha=al*A;g.drawImage(S.blade,-w/2,0,w,L*lk);g.restore();}
     const E=sw*.95*fl;g.globalAlpha=.9*A;g.drawImage(S.exh,x-E*.17,y+sw*.18,E*.34,E);}
    g.restore();},
   renderOver(g,p,wp,t){if(kind!=='phao')return;const S=bake(),x=p.x,y=p.y,A=st.al*(.4+.6*st.cl),sx=st.sx,sw=shipW(),rx=sw*.86*sx,ry=sw*.36*sx;g.save();g.globalCompositeOperation='lighter';
    for(let k=0;k<4;k++){const an=t*1.4+k*TAU/4,sy=Math.sin(an);if(sy>=0)sat(g,S,x+Math.cos(an)*rx,y+4+sy*ry,.62+.12*sy,.9*A);}g.restore();}};}
 /* T53 (chủ dự án 06/12): CÁNH BẠO TẨU riêng Set #2 (ảnh GPT 135748, vàng hổ phách + lục ngọc; nền đen → alpha như Bộ 1/6; neo vai, sát hông, scale theo bề ngang thân thật,
    vẽ DƯỚI thân) ghép với 4 pháo tháp vệ tinh nhóm 'phao'. Tàu con khi Bạo Tẩu dùng chung luật T51b (đè lên cánh, +7 px). Về cũ: window.SET02WING=false */
 const S2={};const POOL2=[];for(let j=0;j<64;j++)POOL2.push({on:false,x:0,y:0,vx:0,vy:0,life:0,max:1,im:null,dust:false});
 function bake2(){if(S2.ok)return;S2.ok=1;const A='#ffc21a',B='#2cff6a';const P=grpBake('phao',A,B);S2.flash=P.flash;S2.wave=P.wave||(()=>{const w=mk(136,136),wg=w.getContext('2d');wg.globalCompositeOperation='lighter';for(const [lw,al,col] of [[9,.2,A],[3.5,.6,B],[1.3,1,'#fff']]){wg.globalAlpha=al;wg.strokeStyle=col;wg.lineWidth=lw;wg.beginPath();wg.arc(68,68,60,0,TAU);wg.stroke();}return w;})();
  const dot=col=>{const c=mk(12,12),g=c.getContext('2d'),r=g.createRadialGradient(6,6,0,6,6,6);r.addColorStop(0,'#fffbe8');r.addColorStop(.35,col);r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,12,12);return c;};
  const streak=col=>{const c=mk(4,14),g=c.getContext('2d'),q=g.createLinearGradient(0,0,0,14);q.addColorStop(0,'#fff6d8');q.addColorStop(.4,col);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(1,0,2,14);return c;};
  S2.dust=[dot(A),dot(B),dot('#fff3c4')];S2.sh=[streak(A),streak(B)];}
 const C2W={id:2,name:'Pháo Đài Thiết Giáp',key:'set02_wing',beam:{outer:'#2cff6a',inner:'#ffc21a',ring:'#ffc21a'},col:{a:'#ffc21a',b:'#2cff6a',core:'#fff3c4'},
  L:{px:432,py:334.4,len:420},R:{px:78.4,py:334.4,len:420},span:2.35,rx:sw=>sw*.40,ry:4,sweep:.3,glitch:false,bake:()=>bake2(),spr:()=>({waveA:S2.wave,waveB:S2.wave,flash:S2.flash,ring:null,dust:S2.dust,sh:S2.sh}),pool:POOL2,n:0};
 const W2=imgWing(C2W);
 try{const SL=(window.V26A&&V26A.SETS)||[];for(const s0 of SL){if(window.BT13G===false)break;if(!s0||s0.kind==='ct'||!s0.bt||s0.bt==='canh'||REG[s0.id])continue;REG[s0.id]=grpWing(s0);try{grpBake(s0.bt,s0.col[0],s0.col[1]||s0.col[0]);}catch{}}}catch{}
 try{if(REG[2]&&REG[2].grp==='phao'&&!REG[2].__w2){const G2=REG[2],ou=G2.renderUnder,oa=G2.onActivate;REG[2]=Object.assign({},G2,{__w2:1,
   wings:()=>(window.SET02WING===false||window.SET02OLD===true)?null:W2.wings(),
   onActivate(p,fx){if(window.SET02WING===false||window.SET02OLD===true)return oa.apply(this,arguments);W2.onActivate(p,fx);if(!p)return;const x=p.x,y=p.y;/* sóng + flash của cánh; pháo tháp giữ chớp riêng */},
   update(dt,p,sst){if(window.SET02WING!==false&&window.SET02OLD!==true)W2.update(dt,p,sst);},
   renderUnder(g,p,wp,t){if(window.SET02WING!==false&&window.SET02OLD!==true)W2.renderUnder(g,p,wp,t);return ou.apply(this,arguments);}});}}catch{}
 // ====================================================================================================
 // TÀU CON khi Bạo Tẩu (chuẩn chung mọi Bộ có renderer riêng — chủ dự án 05/12 07:27): gọi từ tb309.pod NGAY TRƯỚC khi vẽ thân tàu con
 //  (lớp dưới 'lighter', thân tàu con source-over đè lên). Trạng thái thường: không vẽ gì.
 //  · cánh phản lực vuốt dọc: dùng lại wingLeft / wingRight của Bộ (R.wings) × 0,32 cánh chính, vuốt xuôi về đuôi 40°, α .7, vỗ cùng nhịp sin(t·7)
 //  · vòng hào quang mini Ø 1,3× cỡ tàu con, xoay chậm, màu Bộ (R.col)
 //  · lửa quá tải: ngọn lửa đuôi 1,8×, lõi trắng + viền màu Bộ, hạt sáng trôi ngược (Object Pool chung 48)
 // ====================================================================================================
 const PC={};const POOLC=[];for(let j=0;j<48;j++)POOLC.push({on:false,x:0,y:0,vx:0,vy:0,life:0,max:1,im:null});let pcn=0,pcT=0;
 function podSpr(col){const k=col.a+col.b;if(PC[k])return PC[k];const o={};
  {const R=40,c=mk(R*2+8,R*2+8),g=c.getContext('2d'),m=c.width/2;g.globalCompositeOperation='lighter';
   g.strokeStyle=col.a;g.globalAlpha=.7;g.lineWidth=1.6;g.beginPath();for(let k2=0;k2<6;k2++){const a=k2*Math.PI/3;g[k2?'lineTo':'moveTo'](m+Math.cos(a)*R,m+Math.sin(a)*R);}g.closePath();g.stroke();
   g.strokeStyle=col.b;g.globalAlpha=.55;g.setLineDash([5,6]);g.lineWidth=1.2;g.beginPath();g.arc(m,m,R-6,0,TAU);g.stroke();g.setLineDash([]);
   g.fillStyle=col.core;g.globalAlpha=.9;for(let k2=0;k2<6;k2++){const a=k2*Math.PI/3;g.beginPath();g.arc(m+Math.cos(a)*R,m+Math.sin(a)*R,1.6,0,TAU);g.fill();}o.ring=c;}
  {const c=mk(32,96),g=c.getContext('2d');g.globalCompositeOperation='lighter';
   const q=g.createLinearGradient(0,0,0,96);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(.05,col.b);q.addColorStop(.55,col.a);q.addColorStop(1,'rgba(0,0,0,0)');
   g.fillStyle=q;g.globalAlpha=.75;g.beginPath();g.moveTo(4,2);g.quadraticCurveTo(16,6,28,2);g.quadraticCurveTo(22,50,16,96);g.quadraticCurveTo(10,50,4,2);g.fill();
   const w=g.createLinearGradient(0,0,0,60);w.addColorStop(0,'#ffffff');w.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=w;g.globalAlpha=1;g.beginPath();g.moveTo(10,2);g.quadraticCurveTo(16,4,22,2);g.quadraticCurveTo(18,34,16,60);g.quadraticCurveTo(14,34,10,2);g.fill();o.fl=c;}
  {const dot=cc=>{const c=mk(10,10),g=c.getContext('2d'),r=g.createRadialGradient(5,5,0,5,5,5);r.addColorStop(0,'#ffffff');r.addColorStop(.4,cc);r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,10,10);return c;};o.sp=[dot(col.a),dot(col.b)];}
  return PC[k]=o;}
 function tickPC(dt){pcn=0;for(const q of POOLC){if(!q.on)continue;q.life+=dt;if(q.life>=q.max){q.on=false;continue;}q.x+=q.vx*dt;q.y+=q.vy*dt;pcn++;}}
 function podUnder(c,x,y,w,side,sp){if(!ON()||!on6())return false;const r=rendererFor(shipIdx());if(!r.R||r.id==='default'||!c)return false;const col=r.R.col||{a:'#00f0ff',b:'#ff2ae6',core:'#fff'},S=podSpr(col),t=now(),A=st.al;if(A<=0)return false;
  const n=t;if(n-pcT>.05){const dt=Math.min(.05,n-(pcT||n));pcT=n;tickPC(dt);}
  c.save();try{c.globalCompositeOperation='lighter';
   // vòng hào quang mini
   if(window.PODRING30===true){const D=w*1.3*(.4+.6*st.cl)*Math.min(1,st.sx),R=S.ring;c.save();c.translate(x,y);c.rotate(t*.6*(side<0?1:-1));c.globalAlpha=.75*A;c.drawImage(R,-D/2,-D/2,D,D);c.restore();}/* T47 (chủ dự án 05/12): bỏ vòng hào quang tàu con — chỉ cánh vuốt + lửa 1,8×; bật lại: window.PODRING30=true */
   // lửa quá tải 1,8× (gốc lửa thường ~0,55× cỡ tàu con)
   const fl=S.fl,FL=w*.55*1.8*(1+.08*Math.sin(t*40+x)),FW=w*.34;c.globalAlpha=.95*A;c.drawImage(fl,x-FW/2,y+w*.3,FW,FL);
   if(Math.random()<.5){for(const q of POOLC)if(!q.on){q.on=true;q.life=0;q.max=.35+Math.random()*.25;q.x=x+(Math.random()-.5)*w*.2;q.y=y+w*.3+FL*.4;q.vx=(Math.random()-.5)*20-st.vx*.2;q.vy=140+Math.random()*90;q.im=S.sp[(Math.random()*2)|0];break;}}
   // cánh phản lực vuốt dọc: 0,32× cánh chính, vuốt xuôi 40° về đuôi, α .7, vỗ sin(t·7)
   const ws=r.R.wings&&r.R.wings();if(ws){const sw=shipW(),len=sw*2.35/2-sw*.42-4,sm=len/ws.L.len*.32,cl=.4+.6*st.cl,fl7=.05*Math.sin(t*7);
    for(const sd of [-1,1])drawWing(c,ws,sd,x+sd*w*.3,y+w*.05,sm*cl,st.sx,-40*Math.PI/180+fl7,.7*A);}
   CNT.pod=(CNT.pod||0)+1;}finally{c.restore();}
  return true;}
 function drawPC(g){if(!pcn)return;g.save();g.globalCompositeOperation='lighter';for(const q of POOLC){if(!q.on)continue;const a=1-q.life/q.max;g.globalAlpha=a*.9*st.al;g.drawImage(q.im,q.x-4*a-1,q.y-4*a-1,8*a+2,8*a+2);}g.restore();}
 // ---------------- nút thử nhanh (quản trị / ?test) ----------------
 function admin(){try{if(/[?&]test\b/.test(location.search))return true;const a=JSON.parse(localStorage.getItem('saobang-admin-v66')||'null');return !!(a&&a.on);}catch{return false;}}
 let tb=null;function testBtn(){let m='';try{m=mode;}catch{}const show=ON()&&admin()&&m==='play';if(!tb&&show){tb=document.createElement('button');tb.type='button';tb.id='odw30t';tb.textContent='⚡ THỬ BẠO TẨU';
   tb.style.cssText='position:fixed;left:8px;top:calc(env(safe-area-inset-top,0px) + 150px);z-index:2147483000;padding:6px 9px;border:0;border-radius:6px;font:800 10px/1 sans-serif;color:#021018;background:linear-gradient(#7ff6ff,#00c8e0);box-shadow:0 0 0 1px #fff8;opacity:.8';
   tb.addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();API.test();},true);(document.fullscreenElement||document.body).appendChild(tb);}
  if(tb){if(tb.parentNode!==(document.fullscreenElement||document.body))(document.fullscreenElement||document.body).appendChild(tb);tb.hidden=!show;}}
 const API=window.ODW30API={cnt:()=>Object.assign({},CNT),st:()=>Object.assign({},st),REG,rendererFor:i=>rendererFor(i==null?shipIdx():i).id,setIdOf,
  test(){try{if(superTime>0)return 'đang Bạo Tẩu';activateSuper();return 'ok';}catch(e){return String(e);}},parts:()=>C6W.n,bake6,on6,dark:()=>dk,pool:()=>POOL6.length,
  parts1:()=>C1W.n,bake1,pool1:()=>POOL1.length,tier1,
  podUnder,custom:()=>ON()&&customNow(),parts2:()=>pcn,shipW,
  beam(){if(!on6())return null;const r=rendererFor(shipIdx());return (r.R&&r.R.beam)||null;}};
 function init(){try{bake6();bake1();imgOf('set06_wing');imgOf('set01_wing');imgOf('set02_wing');}catch{}setInterval(()=>{hookShip();hookOld();hookFx();hookNen();hookFire();testBtn();},500);(function raf(){tick();requestAnimationFrame(raf);})();}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
