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
 const st={on:false,dur:6,t0:0,left:0,wp:0,blink:1,last:0,setId:null};
 const now=()=>performance.now()/1000;
 function core(dt){let s=0;try{s=superTime;}catch{}let m='';try{m=mode;}catch{}
  if(m!=='play'&&m!=='pause'&&!window.HANGAR_DEMO){st.on=false;st.wp=0;return;}
  if(s>0&&!st.on){st.on=true;st.dur=Math.max(s,.5);st.t0=now();activate();}
  if(s<=0&&st.on){st.on=false;}
  st.left=Math.max(0,s);const el=st.on?st.dur-st.left:0;
  let wp=0;if(st.on){wp=el<.25?easeOutBack(Math.min(1,el/.25)):1;if(st.left<.25)wp*=Math.max(0,st.left/.25);}
  st.blink=st.on&&st.left<1.5?(.55+.45*(Math.sin(now()*28)>0?1:0)):1;st.wp=Math.max(0,wp);}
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
   if(g&&p&&st.wp>0&&r.R&&r.R.renderUnder&&r.id!=='default'){try{g.save();g.globalAlpha*=st.blink;r.R.renderUnder(g,p,st.wp,now());g.restore();drew=true;CNT.under++;}catch(e){try{g.restore();}catch{}}}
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
  S6.blades=[blade(104,17),blade(86,14),blade(66,12)];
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
 const LAY=[{a:-38,rx:30,ry:-4,s:1},{a:-10,rx:38,ry:8,s:1},{a:18,rx:42,ry:20,s:1}];  // 3 tầng xòe chéo lên trên, khe tách rõ
 function wingK(p){let s=46;try{s=(p&&(p.size||p.r||p.radius))||46;}catch{}return Math.max(.7,Math.min(1.25,s/46));}
 REG[6]={id:6,name:'Siêu Nghiệm U Linh',
  onActivate(p,fx){bake6();if(!p)return;const x=p.x,y=p.y;
   fx.add({d:.42,draw(g,w,u){const r=20+170*(1-Math.pow(1-u,3));const im=S6.waveC,s=r/64;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u)*.9;g.translate(x,y);g.rotate(u*.4);g.drawImage(im,-im.width/2*s,-im.height/2*s,im.width*s,im.height*s);g.restore();}});
   fx.add({d:.48,draw(g,w,u){const v=Math.max(0,(u-.12)/.88);if(v<=0)return;const r=16+150*(1-Math.pow(1-v,3));const im=S6.waveM,s=r/64;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-v)*.8;g.translate(x,y);g.rotate(-v*.5);g.drawImage(im,-im.width/2*s,-im.height/2*s,im.width*s,im.height*s);g.restore();}});
   fx.add({d:.18,draw(g,w,u){const s=(1+u*1.6)*.9;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(1-u);g.drawImage(S6.flash,x-48*s,y-48*s,96*s,96*s);g.restore();}});
   g6.next=.8+Math.random();},
  update(dt,p,st){bake6();if(!p)return;g6.t+=dt;
   // giật hologram vi mô: 60–90 ms mỗi 1,2–2,4 s, lệch 2–3 px
   if(g6.t>=g6.next){g6.until=g6.t+.06+Math.random()*.03;g6.dx=(Math.random()<.5?-1:1)*(2+Math.random());g6.next=g6.t+1.2+Math.random()*1.2;CNT.glitch++;}
   // mảnh dữ liệu trôi ngược từ mép cánh về sau (≤ 34)
   if(st.wp>.6){const k=wingK(p);const n=(Math.random()<.55?1:0)+(Math.random()<.7?1:0);for(let j=0;j<n;j++){const q=grab6();if(!q)break;const dust=j>0,side=Math.random()<.5?-1:1,li=(Math.random()*3)|0,L=LAY[li],bl=S6.blades[li],f=.35+Math.random()*.6;
      const a=(L.a*Math.PI/180),ax=L.rx+Math.cos(a)*bl.L*f,ay=L.ry+Math.sin(a)*bl.L*f;
      q.x=p.x+side*ax*k;q.y=p.y+ay*k;q.vx=side*(dust?6+Math.random()*14:18+Math.random()*26);q.vy=dust?110+Math.random()*90:70+Math.random()*80;q.max=dust?.5+Math.random()*.35:.45+Math.random()*.3;q.dust=dust;q.im=dust?S6.dust[(Math.random()*3)|0]:S6.sh[(Math.random()*4)|0];CNT.part++;}}
   p6n=0;for(const q of POOL6){if(!q.on)continue;q.life+=dt;if(q.life>=q.max){q.on=false;continue;}q.x+=q.vx*dt;q.y+=q.vy*dt;q.vx*=.96;p6n++;}},
  renderUnder(g,p,wp,t){bake6();const k=wingK(p)*wp,x=p.x,y=p.y;const gl=g6.t<g6.until;
   g.save();g.globalCompositeOperation='lighter';
   // vòng lưới lục giác sau tâm thân, xoay chậm
   const R=S6.ring,rs=.92*wingK(p)*(.6+.4*wp);g.save();g.translate(x,y+4);g.rotate(t*.35);g.globalAlpha*=.75*Math.min(1,wp);g.drawImage(R,-R.width/2*rs,-R.height/2*rs,R.width*rs,R.height*rs);g.restore();
   const vib=Math.sin(t*8)*3.2*Math.PI/180+Math.sin(t*19)*.4*Math.PI/180;   // V3.0 vá: vỗ nhẹ sin(t·8) + rung năng lượng nhỏ
   for(let side=-1;side<=1;side+=2){for(let i=LAY.length-1;i>=0;i--){const L=LAY[i],b=S6.blades[i];
     const a=(L.a*Math.PI/180+vib*(i+1)*.6),spread=.35+.65*wp;   // xòe dần khi bung
     g.save();g.translate(x+side*L.rx*k,y+L.ry*k);g.scale(side,1);g.rotate(a*spread+(1-spread)*.9);
     g.globalAlpha*=Math.min(1,wp)*(i===0?1:.9);g.drawImage(b.c,-b.ox*k,-b.oy*k,b.c.width*k,b.c.height*k);
     if(gl&&i===0){g.globalAlpha*=.35;g.drawImage(b.c,-b.ox*k+g6.dx,-b.oy*k-1,b.c.width*k,b.c.height*k);}   // bóng giật hologram mảnh
     g.restore();}}
   // mảnh dữ liệu
   for(const q of POOL6){if(!q.on)continue;const a=1-q.life/q.max;g.globalAlpha=a*(q.dust?.75:.9);const s=q.dust?.6+.5*a:1;g.drawImage(q.im,q.x-q.im.width*s/2,q.y-q.im.height*s/2,q.im.width*s,q.im.height*s);}
   g.restore();}};
 // ---------------- nút thử nhanh (quản trị / ?test) ----------------
 function admin(){try{if(/[?&]test\b/.test(location.search))return true;const a=JSON.parse(localStorage.getItem('saobang-admin-v66')||'null');return !!(a&&a.on);}catch{return false;}}
 let tb=null;function testBtn(){let m='';try{m=mode;}catch{}const show=ON()&&admin()&&m==='play';if(!tb&&show){tb=document.createElement('button');tb.type='button';tb.id='odw30t';tb.textContent='⚡ THỬ BẠO TẨU';
   tb.style.cssText='position:fixed;left:8px;top:calc(env(safe-area-inset-top,0px) + 150px);z-index:2147483000;padding:6px 9px;border:0;border-radius:6px;font:800 10px/1 sans-serif;color:#021018;background:linear-gradient(#7ff6ff,#00c8e0);box-shadow:0 0 0 1px #fff8;opacity:.8';
   tb.addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();API.test();},true);(document.fullscreenElement||document.body).appendChild(tb);}
  if(tb){if(tb.parentNode!==(document.fullscreenElement||document.body))(document.fullscreenElement||document.body).appendChild(tb);tb.hidden=!show;}}
 const API=window.ODW30API={cnt:()=>Object.assign({},CNT),st:()=>Object.assign({},st),REG,rendererFor:i=>rendererFor(i==null?shipIdx():i).id,setIdOf,
  test(){try{if(superTime>0)return 'đang Bạo Tẩu';activateSuper();return 'ok';}catch(e){return String(e);}},parts:()=>p6n,bake6,on6,dark:()=>dk,pool:()=>POOL6.length};
 function init(){try{bake6();}catch{}setInterval(()=>{hookShip();hookOld();hookFx();hookNen();hookFire();testBtn();},500);(function raf(){tick();requestAnimationFrame(raf);})();}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
