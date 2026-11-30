// V2.6-A · cảm giác bắn + chiều sâu: chớp đầu nòng 2 khung · lửa đuôi giãn theo hướng kéo · bóng đổ chiến cơ / boss · 18–25 hạt tiền cảnh
//  Mọi sprite dựng 1 lần lúc tải (0 canvas mới trong trận), chỉ drawImage; 0 shadowBlur / 0 filter. Hạt và bóng α ≤ .35.
//  Tắt: window.FX26B=false · riêng MUZ26 · FLM26 · SHD26 · PAR26
// khiên mở cánh (vfx23c SH26) thay bong bóng khiên V2.4-D khép kín quanh thân
if(window.V26!==false&&window.SH26!==false&&window.SHIELD24D===undefined)window.SHIELD24D=false;
window.FX26BS=(()=>{
 const on=k=>window.V26!==false&&window.FX26B!==false&&(!k||window[k]!==false);
 const play=()=>{try{return mode==='play';}catch{return false;}};
 const CNT={muz:0,pmuz:0,flm:0,shd:0,bshd:0,par:0},NCV0=[0];
 const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);NCV0[0]++;return c;};
 // chớp nòng: sao 4 cánh (khung 1) + thoi (khung 2)
 const STAR=mk(64,64,(g,w)=>{g.translate(32,32);g.globalCompositeOperation='lighter';const r=g.createRadialGradient(0,0,0,0,0,30);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(190,240,255,.9)');r.addColorStop(1,'rgba(120,200,255,0)');g.fillStyle=r;
  for(let k=0;k<4;k++){g.beginPath();g.moveTo(0,-31);g.lineTo(4,0);g.lineTo(0,31);g.lineTo(-4,0);g.closePath();g.fill();g.rotate(Math.PI/2);}g.beginPath();g.arc(0,0,9,0,6.283);g.fill();});
 const DIA=mk(48,64,(g)=>{g.translate(24,32);const r=g.createRadialGradient(0,0,0,0,0,30);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.35,'rgba(255,236,170,.85)');r.addColorStop(1,'rgba(255,200,90,0)');g.fillStyle=r;g.beginPath();g.moveTo(0,-30);g.lineTo(11,0);g.lineTo(0,30);g.lineTo(-11,0);g.closePath();g.fill();});
 // lửa đuôi: giọt lõi trắng → lam → trong suốt (đỉnh ở trên)
 const FLM=mk(32,96,(g,w,h)=>{const r=g.createLinearGradient(0,0,0,h);r.addColorStop(0,'rgba(255,255,255,.95)');r.addColorStop(.18,'rgba(150,230,255,.85)');r.addColorStop(.6,'rgba(60,140,255,.35)');r.addColorStop(1,'rgba(40,90,255,0)');g.fillStyle=r;g.beginPath();g.moveTo(16,0);g.bezierCurveTo(31,10,24,60,16,96);g.bezierCurveTo(8,60,1,10,16,0);g.fill();});
 // bóng đổ: khối cánh tam giác mềm (chiến cơ) + elip mềm (boss) — xếp lớp α thấp thay cho blur
 const SHS=mk(128,128,(g)=>{g.fillStyle='#000';for(let k=0;k<7;k++){const s=1-k*.05;g.globalAlpha=.16;g.save();g.translate(64,66);g.scale(s,s);g.beginPath();g.moveTo(0,-58);g.lineTo(14,-14);g.lineTo(60,26);g.lineTo(52,40);g.lineTo(12,30);g.lineTo(0,52);g.lineTo(-12,30);g.lineTo(-52,40);g.lineTo(-60,26);g.lineTo(-14,-14);g.closePath();g.fill();g.restore();}});
 // sprite nhỏ 40×28 (phóng to khi vẽ, bóng mềm sẵn) — không tính vào phép đo cỡ boss (ảnh > 40 px)
 const SHB=mk(40,28,(g)=>{const r=g.createRadialGradient(20,14,0,20,14,19.5);r.addColorStop(0,'rgba(0,0,0,1)');r.addColorStop(.6,'rgba(0,0,0,.8)');r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.save();g.scale(1,.7);g.beginPath();g.arc(20,20,19.5,0,6.283);g.fill();g.restore();});
 // hạt tiền cảnh theo vùng nền
 const EMB=mk(16,16,(g)=>{const r=g.createRadialGradient(8,8,0,8,8,8);r.addColorStop(0,'rgba(255,240,200,1)');r.addColorStop(.35,'rgba(255,150,60,.9)');r.addColorStop(1,'rgba(255,80,20,0)');g.fillStyle=r;g.fillRect(0,0,16,16);});
 const STK=mk(6,64,(g)=>{const r=g.createLinearGradient(0,0,0,64);r.addColorStop(0,'rgba(255,255,255,0)');r.addColorStop(.8,'rgba(225,240,255,.9)');r.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=r;g.fillRect(2,0,2,64);});
 const MST=mk(8,72,(g)=>{const r=g.createLinearGradient(0,0,0,72);r.addColorStop(0,'rgba(220,240,255,0)');r.addColorStop(.5,'rgba(220,240,255,.8)');r.addColorStop(1,'rgba(220,240,255,0)');g.fillStyle=r;g.fillRect(3,0,1.5,72);});
 const SNW=mk(12,12,(g)=>{const r=g.createRadialGradient(6,6,0,6,6,6);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(1,'rgba(200,235,255,0)');g.fillStyle=r;g.fillRect(0,0,12,12);});
 const CRY=mk(24,32,(g)=>{g.translate(12,16);const r=g.createRadialGradient(0,0,0,0,0,15);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.35,'rgba(120,220,255,.95)');r.addColorStop(1,'rgba(40,120,255,0)');g.fillStyle=r;g.beginPath();g.moveTo(0,-15);g.lineTo(7,0);g.lineTo(0,15);g.lineTo(-7,0);g.closePath();g.fill();g.fillStyle='rgba(255,255,255,.9)';g.beginPath();g.moveTo(0,-8);g.lineTo(2.5,0);g.lineTo(0,8);g.lineTo(-2.5,0);g.closePath();g.fill();});
 // V2.6-A: nổ boss → mưa tinh thể lam bung ra rồi hút nhanh về tàu (chỉ hình; ◈ thật không đổi). Tắt: window.RAIN26=false
 const RN=[];let bAlive=false,bx=240,by=200;
 const P=[];let pz='',lt=0,py=null,vyS=0,mT=-1,mPod=-1,seen=new WeakSet();
 function zone(){try{return PKC26S.state().cur||'valley';}catch{return 'valley';}}
 function spawn(p,W,H,z,init){p.z=z;p.x=Math.random()*W;p.y=init?Math.random()*H:-40-Math.random()*60;p.s=.7+Math.random()*.6;p.a=.18+Math.random()*.17;p.ph=Math.random()*6.28;
  p.vx=z==='lava'?-40-Math.random()*40:z==='valley'?-14+Math.random()*10:z==='ice'?-10+Math.random()*20:-90-Math.random()*60;}
 function size(){try{return (window.Rig23&&Rig23.last&&Rig23.last.size)||60;}catch{return 60;}}
 function layer(){if(!play()||!on())return;let tm=0;try{tm=time;}catch{}const dt=Math.min(.05,Math.max(0,tm-lt));lt=tm;if(!dt)return;const g=ctx;let Wd=480,Hd=900;try{Wd=W;Hd=H;}catch{}
  let x=240,y=700;try{x=player.x;y=player.y;}catch{}const S=size(),now=performance.now();
  // lửa đuôi: vận tốc dọc của tay kéo (âm = đẩy lên) → dài rực / thu gọn
  if(py!=null){const vy=(y-py)/dt;vyS+=(vy-vyS)*Math.min(1,dt*10);}py=y;
  let robot=false;try{robot=!!(activeRobot&&activeRobot.super&&superTime>0);}catch{}
  g.save();g.globalCompositeOperation='lighter';
  if(on('FLM26')&&!robot){const k=Math.max(.55,Math.min(1.75,1-vyS/520)),fl=1+.08*Math.sin(now/38);const L=S*.42*k*fl,Wf=S*.16*(.85+.15*k);g.globalAlpha=Math.min(.75,.45+.2*(k-1));g.drawImage(FLM,x-Wf/2,y+S*.34,Wf,L);CNT.flm++;}
  // chớp nòng: viên chính / tàu con mới trong khung này
  if(on('MUZ26')){let nm=false,np=false;try{for(const s of shots){if(seen.has(s))continue;seen.add(s);if(s.weaponSource==='pod')np=true;else if(!s.gearKind&&!s.gearItem&&!s.enemy)nm=true;}}catch{}
   if(nm)mT=now;if(np)mPod=now;
   const fr=(t0)=>t0<0?-1:now-t0<20?0:now-t0<40?1:-1;
   const f1=fr(mT);if(f1>=0&&!robot){const im=f1?DIA:STAR,s=f1?20:26;g.globalAlpha=f1?.75:.95;g.drawImage(im,x-s/2,y-S*.52-s/2,s,s*(f1?1.33:1));CNT.muz++;}
   const f2=fr(mPod);if(f2>=0){let pods=[];try{pods=Battle28.support()||[];}catch{}g.globalAlpha=f2?.6:.85;for(const q of pods){if(!q)continue;const s=f2?13:17;g.drawImage(f2?DIA:STAR,q.x-s/2,q.y-20-s/2,s,s*(f2?1.33:1));CNT.pmuz++;}}}
  if(on('RAIN26')){let al=false;try{al=!!(typeof boss!=='undefined'&&boss&&!boss.dead&&boss.hp>0);if(al){bx=boss.x;by=boss.y;}}catch{}
   if(bAlive&&!al){const n=(window.PERF94==='low')?22:34;for(let k=0;k<n;k++){const a=Math.random()*6.283,v=140+Math.random()*240;RN.push({x:bx+(Math.random()-.5)*60,y:by+(Math.random()-.5)*40,vx:Math.cos(a)*v,vy:Math.sin(a)*v-60,t:0,d:.18+Math.random()*.22,r:Math.random()*6.283,s:.7+Math.random()*.6});}CNT.rain=(CNT.rain|0)+1;}
   bAlive=al;
   for(let i=RN.length-1;i>=0;i--){const c=RN[i];c.t+=dt;if(c.t>c.d){const dx=x-c.x,dy=y-c.y,L=Math.hypot(dx,dy)||1,sp=520+900*(c.t-c.d);c.vx+=(dx/L*sp-c.vx)*Math.min(1,dt*9);c.vy+=(dy/L*sp-c.vy)*Math.min(1,dt*9);if(L<22||c.t>1.6){RN.splice(i,1);continue;}}else{c.vx*=1-dt*2.5;c.vy*=1-dt*2.5;}
    c.x+=c.vx*dt;c.y+=c.vy*dt;c.r+=dt*8;const s=14*c.s;g.globalAlpha=.95;g.save();g.translate(c.x,c.y);g.rotate(Math.atan2(c.vy,c.vx)+1.5708);g.drawImage(CRY,-s/2,-s*.67,s,s*1.33);g.restore();CNT.cry=(CNT.cry|0)+1;}
   if(RN.length>60)RN.splice(0,RN.length-60);}
  // hạt tiền cảnh 18–25, trôi 1,6× tốc độ nền
  if(on('PAR26')){const z=zone();let N=22;try{if(window.PERF94==='low'||(window.V66&&V66.low&&V66.low()))N=18;}catch{}
   if(z!==pz){pz=z;P.length=0;}while(P.length<N){const p={};spawn(p,Wd,Hd,z,true);P.push(p);}
   let sp=90;try{sp=PKC26S.speeds().floor||sp;}catch{}const vy=Math.max(60,sp)*1.6;
   for(const p of P){p.y+=vy*p.s*dt;p.x+=p.vx*dt;if(p.y>Hd+60||p.x<-60||p.x>Wd+60)spawn(p,Wd,Hd,z,false);
    g.globalAlpha=Math.min(.35,p.a);
    if(z==='lava'){const s=7*p.s;g.drawImage(EMB,p.x-s/2,p.y-s/2,s,s);}
    else if(z==='valley'){g.globalAlpha=Math.min(.3,p.a);g.save();g.translate(p.x,p.y);g.rotate(.18);g.drawImage(MST,-3,-36*p.s,6,72*p.s);g.restore();}
    else if(z==='ice'){const s=6*p.s;g.drawImage(SNW,p.x+Math.sin(tm*1.4+p.ph)*6-s/2,p.y-s/2,s,s);}
    else{g.save();g.translate(p.x,p.y);g.rotate(Math.atan2(-p.vx,vy*p.s));g.drawImage(STK,-2,-48*p.s,4,48*p.s);g.restore();}
    CNT.par++;}}
  g.restore();}
 // bóng đổ lệch chéo dưới-phải 22 px, α .24 — vẽ TRƯỚC thân
 function hook(){let ok=0;
  try{if(typeof VisualFX!=='undefined'&&!VisualFX.__f26){const o=VisualFX.draw;VisualFX.draw=function(){const r=o.apply(this,arguments);try{layer();}catch{}return r;};VisualFX.__f26=1;}if(VisualFX.__f26)ok++;}catch{}
  try{if(typeof SuperGame!=='undefined'&&SuperGame.drawShip&&!SuperGame.drawShip.__f26){const o=SuperGame.drawShip;const f=function(){try{if(play()&&on('SHD26')){const g=ctx,S=size()*1.15;let x=player.x,y=player.y;g.save();g.globalAlpha=.24;g.drawImage(SHS,x+22-S/2,y+22-S/2,S,S);g.restore();CNT.shd++;}}catch{}return o.apply(this,arguments);};for(const k in o)try{f[k]=o[k];}catch{}f.__f26=1;SuperGame.drawShip=f;}if(SuperGame.drawShip.__f26)ok++;}catch{}
  try{if(typeof Bosses28!=='undefined'&&Bosses28.drawBoss&&!Bosses28.drawBoss.__f26){const o=Bosses28.drawBoss;const f=function(){try{if(play()&&on('SHD26')&&typeof boss!=='undefined'&&boss){const g=ctx,w=340,h=210;g.save();g.globalAlpha=.24;g.drawImage(SHB,boss.x+24-w/2,boss.y+24-h/2,w,h);g.restore();CNT.bshd++;}}catch{}return o.apply(this,arguments);};for(const k in o)try{f[k]=o[k];}catch{}f.__f26=1;Bosses28.drawBoss=f;}if(Bosses28.drawBoss.__f26)ok++;}catch{}
  return ok;}
 let hk=0;const iv=setInterval(()=>{hk=hook();if(hk>=3)clearInterval(iv);},400);
 return {cnt:()=>Object.assign({},CNT),ncv:()=>NCV0[0],hooked:()=>hk};
})();
