'use strict';
// V2.4-D · TRANG BỊ & HIỆU ỨNG (chỉ hình + tiếng, 0 đổi sát thương / hitbox / kinh tế / tỉ lệ rơi / điểm Vô tận)
//  Ảnh: window.V24D_IMG (src/v24dimg, 8 webp ≈ 64 KB). Mọi sprite dựng lúc tải → 0 canvas mới trong trận; 0 shadowBlur / filter.
//  Đọc trạng thái mỗi khung (hp, shield, bombs, superTime, drops, bullets, boss) → phát hiệu ứng; KHÔNG bọc hàm chiến đấu (trừ Feedback31.damage chỉ để vẽ bông trúng).
//  Đã có sẵn từ trước (giữ nguyên, không làm lại): nghiêng tàu co bề ngang ≤ 8 % (v118 VFX23) · lửa đuôi ±18 % theo vận tốc dọc (vfx23/plume22)
//   · tàu con bám trễ lò xo (tb309 SPRING309) · rung 2,5–3 px khi vào Bạo Tẩu (l6309) · chớp trúng boss (l6309 hf) · vòng tụ nòng 0,32 s (b75 TELE309).
//  Tắt: window.V24D=false · riêng SHIELD24D · HEAL24D · LOWHP24D · POD24D · MIS24D · OD24D · BOMB24D · CD24D · HIT24D · GEM24D · OPEN24D · CHEST24D · SUM24D.
(()=>{
 const on=k=>window.V24D!==false&&window.V24!==false&&(!k||window[k]!==false);
 const nowS=()=>performance.now()/1000,TAU=Math.PI*2;
 const IMG={};const im=k=>{if(IMG[k])return IMG[k];const s=window.V24D_IMG&&V24D_IMG[k];if(!s)return null;const i=new Image();i.src=s;IMG[k]=i;return i;};
 const ok=i=>i&&i.complete&&i.naturalWidth>0;
 const NAMES=['fx_shield_bubble','fx_bomb_sun','fx_impact_blossom','fx_wingman_wing_r','fx_pickup_ring','fx_crystal_blue','fx_crystal_green','fx_crystal_gold'];NAMES.forEach(im);
 window.V24DI=im;
 const lite=()=>{try{return VisualFX.reduced()||window.__L42;}catch{return false;}};
 const play=()=>{try{return mode==='play';}catch{return false;}};
 const shown=()=>{try{return mode==='play'||mode==='pause';}catch{return false;}};
 const endless=()=>{try{return gameMode==='endless';}catch{return false;}};
 // ---------- sprite dựng lúc tải ----------
 const SP={};function spr(k,w,h,fn){if(SP[k])return SP[k];const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);SP[k]=c;return c;}
 const hex=(c,a)=>{const n=parseInt(c.slice(1),16);return 'rgba('+(n>>16&255)+','+(n>>8&255)+','+(n&255)+','+a+')';};
 const spark=c=>spr('sk'+c,16,16,g=>{const r=g.createRadialGradient(8,8,0,8,8,8);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.35,hex(c,.9));r.addColorStop(1,hex(c,0));g.fillStyle=r;g.fillRect(0,0,16,16);});
 const ringS=c=>spr('rg'+c,128,128,g=>{g.lineWidth=5;g.strokeStyle=hex(c,.9);g.beginPath();g.arc(64,64,58,0,TAU);g.stroke();g.lineWidth=2;g.strokeStyle='rgba(255,255,255,.85)';g.beginPath();g.arc(64,64,58,0,TAU);g.stroke();});
 const arcS=()=>spr('arc',96,48,g=>{const r=g.createRadialGradient(48,48,26,48,48,46);r.addColorStop(0,'rgba(140,240,255,0)');r.addColorStop(.6,'rgba(170,245,255,.95)');r.addColorStop(1,'rgba(140,240,255,0)');g.fillStyle=r;g.beginPath();g.moveTo(48,48);g.arc(48,48,46,Math.PI*1.15,Math.PI*1.85);g.closePath();g.fill();});
 const vign=()=>spr('vg',96,168,g=>{for(const [x,y] of [[0,0],[96,0],[0,168],[96,168]]){const r=g.createRadialGradient(x,y,0,x,y,70);r.addColorStop(0,'rgba(255,30,40,.85)');r.addColorStop(1,'rgba(255,30,40,0)');g.fillStyle=r;g.fillRect(0,0,96,168);}});
 const line=()=>spr('ln',8,128,g=>{const r=g.createLinearGradient(0,0,0,128);r.addColorStop(0,'rgba(255,255,255,0)');r.addColorStop(.5,'rgba(220,250,255,.9)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(3,0,2,128);});
 const beam=()=>spr('bm',16,64,g=>{const r=g.createLinearGradient(0,0,16,0);r.addColorStop(0,'rgba(120,230,255,0)');r.addColorStop(.5,'rgba(220,250,255,.95)');r.addColorStop(1,'rgba(120,230,255,0)');g.fillStyle=r;g.fillRect(0,0,16,64);});
 const brk=c=>spr('br'+c,48,48,g=>{g.strokeStyle=c;g.lineWidth=3;g.lineCap='square';const L=12;for(const [x,y,sx,sy] of [[3,3,1,1],[45,3,-1,1],[3,45,1,-1],[45,45,-1,-1]]){g.beginPath();g.moveTo(x+sx*L,y);g.lineTo(x,y);g.lineTo(x,y+sy*L);g.stroke();}});
 const shard=()=>spr('sh',20,20,g=>{g.fillStyle='#9aa7bd';g.beginPath();g.moveTo(2,4);g.lineTo(18,2);g.lineTo(12,18);g.closePath();g.fill();g.strokeStyle='#e6eefc';g.lineWidth=1;g.stroke();});
 const txtS=()=>spr('heal',200,40,g=>{g.textAlign='center';g.textBaseline='middle';g.font="900 20px 'Be Vietnam Pro',Neo,sans-serif";g.lineJoin='round';g.lineWidth=5;g.strokeStyle='#04312c';g.strokeText((window.T53!==false&&window.T53TXT!==false)?'HỒI PHỤC':'HỒI PHỤC MÁU',100,20);g.fillStyle='#5effd6';g.fillText((window.T53!==false&&window.T53TXT!==false)?'HỒI PHỤC':'HỒI PHỤC MÁU',100,20);});
 const txt53=(k,t,c1,c2)=>spr(k,200,40,g=>{g.textAlign='center';g.textBaseline='middle';g.font="900 20px 'Be Vietnam Pro',Neo,sans-serif";g.lineJoin='round';g.lineWidth=5;g.strokeStyle=c2;g.strokeText(t,100,20);g.fillStyle=c1;g.fillText(t,100,20);});/* T53: chữ trạng thái nổi 0,8 s (HỒI PHỤC · KHIÊN NĂNG LƯỢNG; SIÊU BẠO TẨU ở v24e) */
 // pha lê dựng sẵn (cỡ hiện có 22 / 26 / 32 → canvas ×2)
 const CRY={};function crystal(k,s){const key=k+s;if(CRY[key])return CRY[key];const i=im(k);if(!ok(i))return null;const w=Math.round(s),c=document.createElement('canvas');c.width=c.height=w*2;const g=c.getContext('2d');
  const r=g.createRadialGradient(w,w,0,w,w,w);const col=k==='fx_crystal_gold'?'255,205,80':k==='fx_crystal_green'?'90,255,150':'110,210,255';r.addColorStop(0,'rgba('+col+',.55)');r.addColorStop(1,'rgba('+col+',0)');g.fillStyle=r;g.fillRect(0,0,w*2,w*2);
  const h=w*1.5,ww=h*i.naturalWidth/i.naturalHeight;g.drawImage(i,w-ww/2,w-h/2,ww,h);c.w=w;CRY[key]=c;return c;}
 const COL={fx_crystal_blue:'#6fd2ff',fx_crystal_green:'#5cff98',fx_crystal_gold:'#ffd24d'};
 function gemKey(d){return d.big?'fx_crystal_gold':((d.ph||0)*7.3%2>1?'fx_crystal_green':'fx_crystal_blue');}
 // gọi từ chỗ vẽ ★ trong vòng lặp (rep ở build): trả canvas có .w hoặc null để giữ ★ cũ
 window.V24DC=function(d,s){if(!on('GEM24D'))return null;const k=gemKey(d);return crystal(k,d.big?32:k==='fx_crystal_green'?26:22);};
 setTimeout(function pre(){try{if(!NAMES.every(k=>ok(im(k)))){setTimeout(pre,400);return;}['fx_crystal_blue','fx_crystal_green','fx_crystal_gold'].forEach(k=>{crystal(k,22);crystal(k,26);crystal(k,32);});
  for(const c of ['#ffffff','#7fe8ff','#ffb347','#ff6aa8','#5cff98','#ffd24d','#6fd2ff'])spark(c),ringS(c);arcS();vign();line();beam();brk('#ff3b4e');shard();txtS();}catch{}},300);
 // ---------- trạng thái ----------
 const S={hp:null,sh:null,bombs:null,sup:0,surgeW:false,mode:'',t0:0,fx:[],hist:[],near:null,prevB:[],prevD:new Map(),phase:0,parts:new Map(),heal:-9,low:0,odT:-9,lines:[],lk:new Map()};
 const CNT={};function push(o){if(S.fx.length>=48)S.fx.shift();o.t=nowS();S.fx.push(o);CNT[o.k]=(CNT[o.k]||0)+1;}
 window.V24DFX=push;
 // bông trúng boss / tinh anh / quái lớn (≤ 1 bông / 70 ms / mục tiêu, bể 16)
 const lastHit=new WeakMap();
 function hookHit(){try{if(typeof Feedback31==='undefined'||!Feedback31.damage||Feedback31.damage.__v24d)return;const od=Feedback31.damage;
  const f=function(e,amount){const r=od.apply(this,arguments);try{if(on('HIT24D')&&e&&(e===boss||e.bossPart||e.large||e.elite)&&amount>0){const t=nowS();if(t-(lastHit.get(e)||0)>.07){lastHit.set(e,t);let n=0;for(const q of S.fx)if(q.k==='bl')n++;if(n<16)push({k:'bl',x:e.x+(Math.random()-.5)*26,y:e.y+(Math.random()-.5)*20+(e===boss?24:0),r:e===boss?30:22});}}}catch{}return r;};
  for(const k of Object.keys(od))f[k]=od[k];f.__v24d=1;Feedback31.damage=f;}catch{}}
 // ---------- đọc trạng thái mỗi khung ----------
 function sense(){let m='';try{m=mode;}catch{}const t=nowS();
  if(m!=='play'){if(m!=='pause'){S.hp=null;S.sh=null;S.bombs=null;S.sup=0;S.prevD.clear();S.parts.clear();S.phase=0;S.hist.length=0;}S.mode=m;return;}
  if(S.mode!=='play'&&S.mode!=='pause')S.t0=t;S.mode=m;
  let px=240,py=700;try{px=player.x;py=player.y;}catch{}
  // đạn địch gần nhất khung trước → hướng trúng
  const warm=t-S.t0>.6;
  try{const h=hp,sv=shield;if(window.T53!==false&&window.T53TXT!==false){let bs=false;try{bs=bulletShieldTime>0;}catch{}if(warm&&S.sh!=null&&((bs&&S.bs===false)||sv>S.sh+.01)&&t-(S.shd||-9)>.8){S.shd=t;push({k:'shd',x:px,y:py});}S.bs=bs;}if(S.hp!=null&&warm){if(h>S.hp+.25&&on('HEAL24D')){S.heal=t;push({k:'heal',x:px,y:py});try{window.SND24S&&SND24S.play('upg');}catch{}}
    if((h<S.hp-.01||sv<S.sh-.01)&&on('SHIELD24D')){const a=S.near?Math.atan2(S.near.y-py,S.near.x-px):-Math.PI/2;push({k:'rip',a,sh:sv<S.sh-.01});}}
   S.hp=h;S.sh=sv;}catch{}
  // bom
  try{if(S.bombs!=null&&bombs<S.bombs&&warm&&on('BOMB24D')){push({k:'bomb',x:px,y:py});const n=lite()?14:28;for(let i=0;i<S.prevB.length&&i<n;i++){const b=S.prevB[i];push({k:'sp',x:b.x,y:b.y,c:'#ffb347'});}}S.bombs=bombs;}catch{}
  // Bạo Tẩu
  try{const s=superTime>0;if(s&&!S.sup&&warm&&on('OD24D')){S.odT=t;}S.sup=s?1:0;}catch{}
  // hết Xung Kích → vòng cầu tinh thể (chỉ hình)
  try{const sw=window.__surgeS25>0;if(S.surgeW&&!sw&&on('GEM24D'))push({k:'orb',x:px,y:py});S.surgeW=sw;}catch{}
  // nhặt đồ: viên biến mất sát tàu
  try{const cur=new Map();for(const d of drops){if(!d||d.dead)continue;cur.set(d,1);}
   for(const [d,v] of S.prevD){if(!cur.has(d)&&Math.hypot(v.x-px,v.y-py)<90&&on('GEM24D')){push({k:'abs',x:px,y:py,c:v.type==='star'?COL[gemKey(d)]:v.type==='heal'?'#5effd6':v.type==='shield'?'#7fe8ff':'#ffd24d'});}}
   S.prevD.clear();for(const d of drops){if(d&&!d.dead)S.prevD.set(d,{x:d.x,y:d.y,type:d.type});}}catch{}
  // đạn địch (để làm tia lửa khi bom xóa + hướng trúng)
  try{S.prevB.length=0;let best=1e9;S.near=null;for(const b of bullets){if(!b||b.dead)continue;if(S.prevB.length<40)S.prevB.push({x:b.x,y:b.y});const d=(b.x-px)**2+(b.y-py)**2;if(d<best){best=d;S.near={x:b.x,y:b.y};}}if(best>110*110)S.near=null;}catch{}
  // boss: phá cánh / tháp → bùng lửa cục bộ; sang pha 2 → 2 mảnh giáp
  try{const bo=boss;if(bo&&!bo.dead){const P=bo.parts||bo.turrets||[];for(const p of P){if(!p)continue;const was=S.parts.get(p);if(was===false&&p.dead&&on('HIT24D'))push({k:'fire',x:p.x,y:p.y});S.parts.set(p,!!p.dead);}
    const ph=bo.phase|0;if(S.pb===bo&&ph>S.phase&&on('HIT24D')){for(const s of [-1,1])push({k:'shard',x:bo.x+s*30,y:bo.y+10,vx:s*(120+Math.random()*60),vy:-140});}S.pb=bo;S.phase=ph;}else{S.parts.clear();S.phase=0;S.pb=null;}}catch{}
  // lịch sử vị trí cho bóng mờ Bạo Tẩu
  S.hist.push({x:px,y:py,t});while(S.hist.length&&t-S.hist[0].t>.16)S.hist.shift();}
 // ---------- vẽ ----------
 let shipIm=null,shipId=-1;function shipImg(){try{const i=selected;if(i===shipId&&shipIm)return shipIm;const s=window.SHIP118&&SHIP118[String(i)];const k=s&&(s.tim||s.tim5||Object.values(s)[0]);if(!k)return null;shipIm=new Image();shipIm.src=k;shipId=i;return shipIm;}catch{return null;}}
 function draw(){if(!on()||!shown())return;try{sense();}catch{}const g=ctx,t=nowS(),L=lite();let px=240,py=700;try{px=player.x;py=player.y;}catch{}
  let sup=false;try{sup=superTime>0;}catch{}
  g.save();
  // --- Bạo Tẩu: bóng mờ (≤ 2) + vạch tốc độ mép màn + chớp 80 ms ---
  if(sup&&on('OD24D')){const si=shipImg();if(ok(si)&&!L&&S.hist.length>2){const w=96,h=w*si.naturalHeight/si.naturalWidth;const pts=[S.hist[0],S.hist[Math.floor(S.hist.length/2)]];const al=[.10,.22];
    for(let i=0;i<2;i++){const q=pts[i];if(Math.hypot(q.x-px,q.y-py)<6)continue;g.globalAlpha=al[i];g.drawImage(si,q.x-w/2,q.y-h/2,w,h);}g.globalAlpha=1;}
   g.globalCompositeOperation='lighter';const ln=line(),N=L?6:8;while(S.lines.length<N)S.lines.push({x:0,y:-200,v:0});
   for(const q of S.lines){if(q.y>H+140){const side=Math.random()<.5;q.x=side?6+Math.random()*44:W-50+Math.random()*44;q.y=-140-Math.random()*200;q.v=900+Math.random()*700;q.h=70+Math.random()*90;}q.y+=q.v/60;g.globalAlpha=.55;g.drawImage(ln,q.x-4,q.y,8,q.h);}
  }else{for(const q of S.lines)q.y=H+999;}
  g.globalCompositeOperation='lighter';
  { const u=(t-S.odT)/.08;if(u>=0&&u<1&&on('OD24D')){g.globalAlpha=.32*(1-u);g.fillStyle='#ffffff';g.fillRect(0,0,W,H);} }
  // --- khiên bong bóng ---
  if(on('SHIELD24D')){let sh=false;try{sh=bulletShieldTime>0||Equipment25.blocksBullet()||(typeof Shield78!=='undefined'&&Shield78.state&&Shield78.state().bub);}catch{}
   const bb=im('fx_shield_bubble');if(sh&&ok(bb)){const R=50*(1+.03*Math.sin(t*4.2));g.globalAlpha=.55+.12*Math.sin(t*3.1);g.drawImage(bb,px-R,py-R,R*2,R*2);}}
  // --- tàu con: Bạo Tẩu → cánh mini + dây năng lượng ---
  if(sup&&on('POD24D')&&!(()=>{try{return window.ODW30API&&ODW30API.custom&&ODW30API.custom();}catch{return false;}})()){/* V3.0: Bộ có cánh Bạo Tẩu riêng → tàu con do ODW30API.podUnder vẽ */let P=null;try{P=Battle28.support();}catch{}const wi=im('fx_wingman_wing_r');if(P&&P.length){const bm=beam();
    for(const p of P){if(!p)continue;const dx=p.x-px,dy=p.y-py,Ls=Math.hypot(dx,dy);if(Ls>8){g.save();g.translate(px,py);g.rotate(Math.atan2(dy,dx)-Math.PI/2);g.globalAlpha=.45+.25*Math.sin(t*14+p.x);g.drawImage(bm,-4,0,8,Ls);g.restore();}
     if(ok(wi)){const s=p.x<px?-1:1,w=34,h=w*wi.naturalHeight/wi.naturalWidth,fl=.06*Math.sin(t*9);g.save();g.translate(p.x+s*4,p.y);g.scale(s,1);g.rotate(-(.30+fl));g.globalAlpha=.85;g.drawImage(wi,-w*.06,-h*.48,w,h);g.restore();}}}}
  // --- tên lửa: ngoặc khóa [ ] trên mục tiêu ---
  if(on('MIS24D')){try{let tg=null;const tgs=[];for(const s of shots){if(!s||s.dead)continue;if(s.gearKind!=='missiles')continue;/* tên lửa trang bị (emitGear) */
     let best=1e9;tg=null;for(const e of enemies){if(!e||e.dead||e.y<0)continue;const d=(e.x-s.x)**2+(e.y-s.y)**2;if(d<best){best=d;tg=e;}}if(boss&&!boss.dead){const d=(boss.x-s.x)**2+(boss.y-s.y)**2;if(d<best)tg=boss;}if(tg&&tgs.indexOf(tg)<0&&tgs.length<6)tgs.push(tg);}
    for(const e of tgs)S.lk.set(e,t);for(const [e,t0] of S.lk){if(t-t0>.4||!e||e.dead){S.lk.delete(e);}}S.lockN=S.lk.size;const bk=brk('#ff3b4e');g.globalCompositeOperation='source-over';let nb=0;for(const [e] of S.lk){if(nb++>=6)break;const R=(e===boss?44:Math.max(16,((e.r||e.size/2||16)|0)*1.2))*(1+.08*Math.sin(t*12));g.globalAlpha=.85;g.drawImage(bk,e.x-R,e.y-R,R*2,R*2);}}catch{}}
  // --- màn tối đỏ góc khi máu < 25 % ---
  if(on('LOWHP24D')){try{const f=hp/Math.max(.1,maxHp);if(f<.25&&f>0){g.globalCompositeOperation='source-over';g.globalAlpha=.38+.22*Math.sin(t*6.5);g.drawImage(vign(),0,0,W,H);}}catch{}}
  // --- hiệu ứng ngắn ---
  for(let i=S.fx.length-1;i>=0;i--){const q=S.fx[i],a=t-q.t;let D=.5,done=false;g.globalCompositeOperation='lighter';
   switch(q.k){
    case 'shd':{D=.8;const u=a/D;if(u>=1){done=true;break;}g.globalCompositeOperation='source-over';const tx=txt53('t53shd','KHIÊN NĂNG LƯỢNG','#8ff0ff','#062a44'),s=u<.15?.6+.4*u/.15:1;g.globalAlpha=u<.6?1:(1-u)/.4;g.drawImage(tx,px-100*s*.7,py-80-u*26-20*s*.7,200*s*.7,40*s*.7);break;}
    case 'heal':{D=(window.T53!==false&&window.T53TXT!==false)?.8:.9;const u=a/D;if(u>=1){done=true;break;}const R=26+70*u,rg=ringS('#5effd6');g.globalAlpha=(1-u)*.9;g.drawImage(rg,px-R,py-R,R*2,R*2);g.globalCompositeOperation='source-over';const tx=txtS(),s=u<.15?.6+.4*u/.15:1;g.globalAlpha=u<.7?1:(1-u)/.3;g.drawImage(tx,px-100*s*.7,py-80-u*26-20*s*.7,200*s*.7,40*s*.7);break;}
    case 'rip':{D=.2;const u=a/D;if(u>=1){done=true;break;}const ar=arcS();g.save();g.translate(px,py);g.rotate(q.a+Math.PI/2);const s=1+.35*u;g.globalAlpha=(1-u)*.95;g.drawImage(ar,-48*s,-48*s,96*s,48*s);g.restore();break;}
    case 'bomb':{D=.7;const u=a/D;if(u>=1){done=true;break;}const bs=im('fx_bomb_sun');if(ok(bs)){const R=40+200*Math.sin(Math.min(1,u*1.3)*Math.PI/2);g.globalAlpha=Math.min(1,(1-u)*1.6);g.drawImage(bs,q.x-R,q.y-R,R*2,R*2);}
      const R2=60+Math.hypot(W,H)*u,rg=ringS('#ffb347');g.globalAlpha=(1-u)*.7;g.drawImage(rg,q.x-R2,q.y-R2,R2*2,R2*2);break;}
    case 'sp':{D=.35;const u=a/D;if(u>=1){done=true;break;}const s=spark(q.c),R=10*(1-u*.5);g.globalAlpha=1-u;g.drawImage(s,q.x-R,q.y-R,R*2,R*2);break;}
    case 'bl':{D=.22;const u=a/D;if(u>=1){done=true;break;}const b=im('fx_impact_blossom');if(ok(b)){const R=q.r*(.6+.6*u);g.globalAlpha=(1-u);g.save();g.translate(q.x,q.y);g.rotate(q.t*7%TAU);g.drawImage(b,-R,-R,R*2,R*2);g.restore();}break;}
    case 'fire':{D=.55;const u=a/D;if(u>=1){done=true;break;}const bs=im('fx_bomb_sun');if(ok(bs)){const R=22+46*Math.sin(Math.min(1,u*1.5)*Math.PI/2);g.globalAlpha=(1-u);g.drawImage(bs,q.x-R,q.y-R,R*2,R*2);}break;}
    case 'shard':{D=.9;const u=a/D;if(u>=1){done=true;break;}g.globalCompositeOperation='source-over';const x=q.x+q.vx*a,y=q.y+q.vy*a+340*a*a;g.save();g.translate(x,y);g.rotate(a*9*(q.vx<0?-1:1));g.globalAlpha=1-u*u;g.drawImage(shard(),-9,-9,18,18);g.restore();break;}
    case 'abs':{D=.25;const u=a/D;if(u>=1){done=true;break;}const s=spark(q.c),R=12+22*u;g.globalAlpha=(1-u)*.9;g.drawImage(s,px-R,py-R,R*2,R*2);break;}
    case 'orb':{D=.6;const u=a/D;if(u>=1){done=true;break;}const N=L?6:10;for(let k=0;k<N;k++){const an=k/N*TAU+u*3,R=30+90*u,c=crystal(['fx_crystal_blue','fx_crystal_green','fx_crystal_gold'][k%3],22);if(!c)continue;g.globalAlpha=(1-u);const w=c.w*1.3;g.drawImage(c,px+Math.cos(an)*R-w/2,py+Math.sin(an)*R-w/2,w,w);}break;}
   }
   if(done)S.fx.splice(i,1);}
  // --- vòng xoay quanh vật phẩm (không phải ★) + vệt hút ★ ---
  if(on('GEM24D')){try{const rg=im('fx_pickup_ring');g.globalCompositeOperation='lighter';let n=0;for(const d of drops){if(!d||d.dead)continue;
     if(d.type!=='star'&&d.type!=='craft'&&ok(rg)&&n++<10){const R=24;g.save();g.translate(d.x,d.y);g.rotate(t*2.4);g.globalAlpha=.75;g.drawImage(rg,-R,-R,R*2,R*2);g.restore();}
     else if(d.type==='star'){const dx=px-d.x,dy=py-d.y,Ls=Math.hypot(dx,dy);if(Ls<70&&Ls>12){const c=spark(COL[gemKey(d)]);for(let k=1;k<=3;k++){const f=k*.16;g.globalAlpha=.5-k*.12;const R=7-k;g.drawImage(c,d.x-dx/Ls*f*30-R,d.y-dy/Ls*f*30-R,R*2,R*2);}}}}}catch{}}
  // --- vòng radar mở màn (3 vòng ngược chiều, 0,65 s đầu) ---
  if(on('OPEN24D')){let st=9;try{st=stageTime;}catch{}const u=window.__go24u!=null?window.__go24u:st/.65;if(u>=0&&u<1){g.globalCompositeOperation='lighter';g.lineWidth=2;
    for(let k=0;k<3;k++){const R=70+k*42,sp=(k%2?-1:1)*(2.2+k*.6);g.globalAlpha=(1-u)*.65;g.strokeStyle=k===1?'rgba(120,240,255,1)':'rgba(90,200,255,1)';g.setLineDash([18+k*6,10]);g.lineDashOffset=-u*60*sp;g.beginPath();g.arc(px,py,R,u*sp,u*sp+TAU*.82);g.stroke();}g.setLineDash([]);}}
  g.restore();}
 function hookVFX(){try{if(typeof VisualFX==='undefined'||VisualFX.__v24dd)return;const od=VisualFX.draw;VisualFX.draw=function(){const r=od.apply(this,arguments);try{draw();}catch{}return r;};VisualFX.__v24dd=1;}catch{}}
 function hooks(){hookVFX();hookHit();}
 hooks();setTimeout(hooks,1200);setTimeout(hooks,4000);setInterval(hooks,3000);
 // ---------- nút hồi chiêu: số đếm lớn + quét sáng khi sẵn sàng · ô kỹ năng phi công dưới nút Pause ----------
 const $=id=>document.getElementById(id);
 function badge(el,cls){let b=el.querySelector(':scope>b.'+cls);if(!b){b=document.createElement('b');b.className=cls;b.setAttribute('aria-hidden','true');el.appendChild(b);}return b;}
 function cdTick(){const hb=document.documentElement.classList.contains('hud26b');const st0=shown()&&on('CD24D'),st=st0&&!hb;/* V2.6-C: số hồi chiêu lớn trên 2 nút: HUD kim loại (hud26b) có số riêng, số V2.4-D bị CSS ẩn → không ghi nữa. Số Bom + ô kỹ năng phi công vẫn chạy (st0). */
  const fmt=v=>v>=3?String(Math.ceil(v)):(Math.ceil(v*10)/10).toFixed(1);
  /* V2.6-C: so sánh với '' khi không hồi chiêu (trước: dataset bị xóa → undefined !== '' → MỖI 0,1 s gỡ/gắn lớp 'go' + ép reflow offsetWidth ≈ 20 ms/lần trên 2 nút). Quét sáng chỉ chạy khi vừa hết hồi chiêu. */
  const set=(el,v)=>{if(!el)return;const s=st&&v>0.05?fmt(v):'';const was=el.dataset.cd24||'';if(was===s)return;if(s)el.dataset.cd24=s;else delete el.dataset.cd24;const b=badge(el,'cd24');b.textContent=s;b.hidden=!s;
   if(!s&&was&&st){const w=badge(el,'sw24');w.classList.remove('go');requestAnimationFrame(()=>w.classList.add('go'));}};
  try{let v=0;if(typeof activeRobot!=='undefined'&&activeRobot)v=robotCooldown;else{v=(Rank36.state().cool)||0;}set($('robot-skill'),v);}catch{}
  try{set($('missile-action'),Equipment25.cooldown());}catch{}
  try{const bm=$('bomb');if(bm){const s=st0?String(bombs):'';if(bm.dataset.n24!==s){bm.dataset.n24=s;const b=badge(bm,'n24');b.textContent=s;b.hidden=!s;b.classList.toggle('z',st0&&bombs<=0);}}}catch{}
  // ô kỹ năng phi công
  try{let sk=null;if(st0)sk=Combat26.state().skill;let el=$('pb24');const f=$('game-field');
   if(sk&&sk.left>0&&f){if(!el){el=document.createElement('div');el.id='pb24';el.innerHTML='<b></b><i><em></em></i><small></small>';f.appendChild(el);}
    const nm=sk.name||sk.label||'KỸ NĂNG PHI CÔNG',sx=sk.left.toFixed(1)+'s';if(el.firstChild.textContent!==nm)el.firstChild.textContent=nm;if(el.lastChild.textContent!==sx)el.lastChild.textContent=sx;
    const mx=Math.max(sk.left,sk.max||sk.dur||sk.total||sk.left);el.__mx=Math.max(el.__mx||0,mx);const w=(sk.left/Math.max(.1,el.__mx)*100).toFixed(1)+'%';const em=el.querySelector('em');if(em.style.width!==w)em.style.width=w;
    const p=$('pause');if(p&&p.offsetParent){const fr=f.getBoundingClientRect(),pr=p.getBoundingClientRect();const tp=Math.round(pr.bottom-fr.top+6)+'px',lf=Math.max(4,Math.round(pr.right-fr.left-el.offsetWidth))+'px';if(el.style.top!==tp)el.style.top=tp;if(el.style.left!==lf)el.style.left=lf;}
    el.hidden=false;}else if(el){el.hidden=true;el.__mx=0;}}catch{}}
 setInterval(()=>{try{cdTick();}catch{}},100);
 // ---------- màn kết quả: quét sáng thẻ rương · 2 quầng tổng kết · tem KỶ LỤC TUẦN (Vô tận) ----------
 const WK='saobang-v24d-wk';
 function isoWeek(){const d=new Date();const t=new Date(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()));const day=t.getUTCDay()||7;t.setUTCDate(t.getUTCDate()+4-day);const y0=new Date(Date.UTC(t.getUTCFullYear(),0,1));return t.getUTCFullYear()+'-'+Math.ceil(((t-y0)/864e5+1)/7);}
 function resTick(){const rs=document.querySelector('#overlay.rs-on #rs');if(!rs||!on())return;
  if(on('CHEST24D')){const loot=rs.querySelector('.rs-loot');if(loot&&!loot.classList.contains('d24s')&&(loot.dataset.c24==='done'||window.CHEST24===false||!loot.dataset.c24))loot.classList.add('d24s');}
  if(on('SUM24D')&&!rs.dataset.d24){rs.dataset.d24='1';const gl=document.createElement('i');gl.className='d24glow';rs.prepend(gl);const gl2=document.createElement('i');gl2.className='d24glow d24g2';rs.prepend(gl2);
   if(endless()){let sc=0;try{sc=score|0;}catch{}if(!sc){const e=rs.querySelector('#rs-score');sc=e?(+(e.dataset.f||String(e.textContent).replace(/\D/g,''))||0):0;}
    try{const wk=isoWeek();let o={};try{o=JSON.parse(localStorage.getItem(WK)||'{}')||{};}catch{}if(o.wk!==wk)o={wk,best:0};
     if(sc>0&&sc>o.best){if(o.best>0||window.__d24first){const d=document.createElement('div');d.className='d24tem';d.innerHTML='<b>KỶ LỤC TUẦN</b>';rs.appendChild(d);}o.best=sc;localStorage.setItem(WK,JSON.stringify(o));}}catch{}}}}
 setInterval(()=>{try{resTick();}catch{}},150);
 window.V24DS={get brk(){return brk('#ff3b4e')},S,cnt:()=>Object.assign({},CNT),fx:()=>S.fx.length,kinds:()=>S.fx.map(q=>q.k),crystal,gemKey,isoWeek,WK};
})();
