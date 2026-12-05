'use strict';
// V3.0-A · Chặng 1 Bản vẽ Tổng (chủ dự án 02/12): VFX Master Atlas 16 ô (src/v30aimg/vfx_atlas.webp, ô 256, lưu xám → nhuộm theo màu),
//  ngân sách thị giác đạn 8 Bộ, biến hình Chiến Thần 3 pha, 3 mốc robot, chớp nòng + tia lửa trúng giáp boss, khiên / Lôi Cầu lòng rỗng viền sắc,
//  nhịp đánh dấu "hạ địch" thay cơ chế né sát cũ, boss vào nhanh. Nạp CUỐI CÙNG (lớp bọc VisualFX.draw ngoài cùng → vẽ trên mọi lớp VFX cũ, dưới đạn địch).
//  Không shadowBlur / ctx.filter; mọi canvas nhuộm dựng NGOÀI trận (vào trận dùng bản đã có hoặc bản trắng dựng sẵn).
//  Tắt toàn bộ: window.V30A_OFF=true. Riêng: V30TF (biến hình) · V30ROB (3 mốc robot) · V30MUZ (chớp nòng) · V30HIT (tia lửa boss)
//   · V30SH (khiên) · V30CAU (Lôi Cầu) · V30VB (ngân sách đạn) · V30KILL (nhịp hạ địch) · V30BOSS (boss vào nhanh)
(function(){
 if(window.V30A_OFF===true)return;
 const ON=k=>window[k]!==false;
 const I=window.V30A_IMG||{};
 const T=()=>performance.now()/1000;
 const inB=()=>{try{return mode==='play'||mode==='pause';}catch{return false;}};
 const play=()=>{try{return mode==='play';}catch{return false;}};
 // ---------------- atlas + nhuộm ----------------
 // ô (hàng,cột) 1..4 theo ảnh gốc: 11 LED · 12 sao 4 cánh · 13 lóe ngang · 14 lõi phản ứng · 21 sao hàn · 22 lửa nòng · 23 sao va chạm · 24 sét nổ
 //  31 vòng xung kích rỗng · 32 lưỡi cánh · 33 vệt dọc · 34 tia sét · 41 vệt gió (ngang; xoay 90° làm luồng dọc) · 42 hạt · 43 tinh thể · 44 lục giác rỗng
 const CNT={tf0:0,tf1:0,tf2:0,rob0:0,rob1:0,rob2:0,muz:0,hit:0,sh:0,cau:0};
 const CELL=256;let AT=null,ATok=false;
 function atlas(){if(ATok)return AT;if(!AT&&I.atlas){AT=new Image();AT.onload=()=>{ATok=true;warm(BASE);setTimeout(()=>{if(!inB()){bakeT(31,'#5ee7ff',256);bakeT(44,'#5ee7ff',256);ring47('#5ee7ff');}},60);};AT.src=I.atlas;}return null;}
 const BK=new Map();let NCV=0;const Q=new Set();
 const rgb=c=>{const m=/^#?([0-9a-f]{6})/i.exec(String(c||''));return m?[parseInt(m[1].slice(0,2),16),parseInt(m[1].slice(2,4),16),parseInt(m[1].slice(4,6),16)]:[90,220,255];};
 function bake(cell,col,sz){const k=cell+'|'+col+'|'+sz;let c=BK.get(k);if(c)return c;const A=atlas();if(!A)return null;if(inB()){Q.add(k);return null;}
  const r=Math.floor(cell/10)-1,q=cell%10-1;c=document.createElement('canvas');NCV++;c.width=c.height=sz;const g=c.getContext('2d');g.drawImage(A,q*CELL,r*CELL,CELL,CELL,0,0,sz,sz);
  try{const d=g.getImageData(0,0,sz,sz),p=d.data,[R,G,B]=rgb(col);for(let i=0;i<p.length;i+=4){const v=p[i]/255;p[i]=R+(255-R)*v;p[i+1]=G+(255-G)*v;p[i+2]=B+(255-B)*v;}g.putImageData(d,0,0);}catch{}
  BK.set(k,c);return c;}
 const SZ=cell=>[31,44].includes(cell)?256:128;
 function spr(cell,col){const sz=SZ(cell);return bake(cell,col,sz)||BK.get(cell+'|#ffffff|'+sz)||BK.get(cell+'|#5ee7ff|'+sz)||null;}
 const CELLS=[11,12,13,14,21,22,23,24,31,32,34,41,44];/* 33 vệt dọc · 42 hạt · 43 tinh thể: chưa dùng ở Chặng 1 → không dựng sẵn */
 const BASE=['#ffffff','#5ee7ff','#7fe9ff','#ffd34d','#fff3b0'];
 function warm(cols){if(!ATok)return;let i=0;const L=[];for(const c of cols)for(const e of CELLS)L.push([e,c]);(function step(){if(inB()){setTimeout(step,1500);return;}const n=Math.min(L.length,i+24);for(;i<n;i++)bake(L[i][0],L[i][1],SZ(L[i][0]));if(i<L.length)setTimeout(step,30);})();}
 function flushQ(){if(inB()||!Q.size)return;for(const k of [...Q]){if(k[0]==='R'){Q.delete(k);ring47(k.slice(1));continue;}if(k[0]==='T'){const [c,col,sz]=k.slice(1).split('|');bakeT(+c,col,+sz);}else{const [c,col,sz]=k.split('|');bake(+c,col,+sz);}Q.delete(k);}}
 setInterval(flushQ,2000);
 // màu theo bối cảnh: Bộ (sets_v26) · Chiến Thần (V24EAPI.CTC) · chiến cơ (SHIP309COL)
 function setCol(){try{const st=window.V26A&&V26A.state?V26A.state():null;const s=st&&V26A.SETS[st.set];if(s&&s.col)return s.col[0];}catch{}return null;}
 function ctCol(i){try{return (window.V24EAPI&&V24EAPI.CTC&&V24EAPI.CTC[i])||'#5ee7ff';}catch{return '#5ee7ff';}}
 function shipCol(){try{const c=window.SHIP309COL&&SHIP309COL[selected];if(c)return c;}catch{}return '#5ee7ff';}
 function ctxCols(){const L=new Set(BASE);try{const s=setCol();if(s)L.add(s);L.add(shipCol());const sel=window.Loadout&&Loadout.ship&&Loadout.ship();if(sel&&sel.type==='ct')L.add(ctCol(sel.i|0));}catch{}return [...L];}
 // dựng trước khi vào trận (bọc reset: gọi trước bản gốc, lúc mode còn là menu)
 function hookReset(){try{if(typeof reset!=='function'||reset.__v30)return false;const o=reset;window.reset=reset=function(){try{if(ATok){for(const c of ctxCols())for(const e of CELLS)bake(e,c,SZ(e));const ac=armCol()||'#5ee7ff';bakeT(31,ac,256);bakeT(44,ac,256);ring47(ac);ring47('#ffb020');ring47('#00f0ff');}}catch{}return o.apply(this,arguments);};reset.__v30=1;return true;}catch{return false;}}
 function put(g,cell,col,x,y,w,h,rot,a){const s=spr(cell,col);if(!s||a<=0.003)return;g.globalAlpha=Math.min(1,a);if(rot){g.save();g.translate(x,y);g.rotate(rot);g.drawImage(s,-w/2,-h/2,w,h);g.restore();}else g.drawImage(s,x-w/2,y-h/2,w,h);}
 const ease=u=>1-Math.pow(1-Math.max(0,Math.min(1,u)),3);
 // ---------------- ngân sách thị giác (alpha) cho đạn chính / đạn robot / chữ ký CT ----------------
 // dimOn(g,loại,id) đặt bộ truy cập globalAlpha tạm thời trên ctx: mọi giá trị gán vào bị nhân hệ số K (đo bằng tests/t_v30a.py: L≥200 4–8,5 %, trắng cháy ≤ 2 %)
 const VB=window.VB30||(window.VB30={dan:{7:.42,1:.6,12:.68,4:.82,2:.9,5:1.6,10:2},sz:{7:.78,5:1.2,10:1.6},rob:{0:2,2:.5,3:.68,4:.62,6:.5,7:.8},sig:{0:1.8,2:.45,4:.7,6:.45,7:.8}});/* hệ số > 1 = tăng các lớp quầng mờ (kẹp ≤ 1) cho Bộ quá tối */
 const AD=Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'globalAlpha');
 function curCT(){try{if(window.V24EAPI&&V24EAPI.S&&V24EAPI.S.ht)return V24EAPI.S.ht.i|0;}catch{}return -1;}
 function dimOn(g,kind,id){if(!ON('V30VB')||!AD)return null;let K=1;try{const t=VB[kind]||{};if(kind==='rob')id=curCT();K=t[id]!=null?t[id]:1;}catch{}if(Math.abs(K-1)<.001)return null;
  Object.defineProperty(g,'globalAlpha',{configurable:true,get(){return AD.get.call(this)/K;},set(v){AD.set.call(this,Math.max(0,Math.min(1,v*K)));}});
  try{AD.set.call(g,Math.min(1,AD.get.call(g)*K));}catch{}
  return ()=>{try{const v=AD.get.call(g)/K;delete g.globalAlpha;AD.set.call(g,Math.min(1,v));}catch{delete g.globalAlpha;}};}
 // ---------------- biến hình 3 pha (thay pháp trận + vòm của v24e; giữ lắp ráp asm của rig25) ----------------
 function arm2(g,i){try{const A=window.RIG25API&&RIG25API.arm()[i];if(!A||!A[0]||!A[1])return null;const M=g.getTransform().inverse();return A.map(a=>M.transformPoint({x:a.sx,y:a.sy}));}catch{return null;}}
 function tf(g,px,py,u,i){if(!atlas())return;const col=ctCol(i),cy=py-6;g.save();g.globalCompositeOperation='lighter';
  if(u<.35){CNT.tf0++;const e=ease(u/.35);for(let k=0;k<10;k++){const a=k*.628+u*3,r=110*(1-e)+6;put(g,11,col,px+Math.cos(a)*r,cy+Math.sin(a)*r*.7,14,14,0,.85*(1-e*.3));}
   put(g,14,col,px,cy,26+44*e,26+44*e,u*4,.35+.4*e);}
  else if(u<.72){CNT.tf1++;const v=(u-.35)/.37,e=ease(v);put(g,13,col,px,cy,60+300*e,30+16*(1-v),0,.95*(1-v*.85));put(g,31,col,px,cy,40+260*e,40+260*e,0,.92*(1-v));put(g,14,col,px,cy,64*(1-v*.6),64*(1-v*.6),u*4,.5*(1-v));}
  else if(u<.98){CNT.tf2++;const v=(u-.72)/.26;const sh=arm2(g,i)||[{x:px-30,y:cy-20},{x:px+30,y:cy-20}];for(const p of sh){put(g,21,'#ffffff',p.x,p.y,52*(1-v*.55),52*(1-v*.55),v*2,1-v);put(g,21,col,p.x,p.y,34,34,-v*3,.8*(1-v));}}
  g.restore();}
 // ---------------- 3 mốc robot (+0..2 lõi · +3..9 LED vai + lưỡi cánh · +10 sao ngực + vệt khí + chữ ký) ----------------
 function tierOf(){try{if(window.__tier26!=null)return window.__tier26;const e=Math.max(0,Math.min(10,(activeRobot&&activeRobot.enhance)|0));return e<=2?0:e<=9?1:2;}catch{return 0;}}
 function robo(g){if(!ON('V30ROB')||!atlas())return;let rb=false;try{rb=!!(activeRobot&&superTime>0&&(mode==='play'||mode==='pause'));}catch{}if(!rb)return;
  const i=curCT();if(i<0)return;let u=9;try{u=T()-V24EAPI.S.ht.t0;}catch{}if(u<.72)return;
  const t=T(),tr=tierOf(),col=ctCol(i),px=player.x,py=player.y,cy=py-6;const sh=arm2(g,i)||[{x:px-30,y:cy-22},{x:px+30,y:cy-22}];
  CNT['rob'+tr]++;g.save();g.globalCompositeOperation='lighter';const pl=.5+.5*Math.sin(t*5);
  put(g,11,col,px,cy,24+6*pl,24+6*pl,0,.55+.25*pl);
  if(tr>=1){for(let k=0;k<2;k++){const p=sh[k],sd=k?1:-1;put(g,11,'#ffffff',p.x,p.y,12,12,0,.95);put(g,32,col,p.x+sd*36,p.y+6,78,62,0,0);g.save();g.translate(p.x+sd*30,p.y+4);g.scale(sd<0?-1:1,1);g.rotate(-.35+.06*Math.sin(t*3));put(g,32,col,18,-6,74,58,0,.58);g.restore();}}
  if(tr>=2){put(g,12,'#ffffff',px,cy-4,46+6*pl,46+6*pl,t*.6,.9);for(let k=0;k<2;k++){const p=sh[k],sd=k?1:-1,o=(t*2.4+k*.5)%1;put(g,41,col,p.x+sd*22,p.y+40+o*36,96,36,Math.PI/2,.55*(1-o*.6));}}
  g.restore();}
 // ---------------- chớp nòng (thay MUZ26 của fx26b) ----------------
 const seen=new WeakSet();let lastMuz=-9;const MZ=[];
 function muzScan(){if(!ON('V30MUZ'))return;const t=T();let nm=false;try{for(const s of shots){if(seen.has(s))continue;seen.add(s);if(!s.gearKind&&!s.gearItem&&!s.enemy&&s.weaponSource!=='pod')nm=true;}}catch{}
  if(nm&&t-lastMuz>.07){lastMuz=t;MZ.push({t0:t,col:activeRobot?ctCol(curCT()):shipCol()});if(MZ.length>3)MZ.shift();}}
 function muzDraw(g){if(!MZ.length)return;const t=T();let px=0,py=0;try{px=player.x;py=player.y;}catch{return;}g.save();g.globalCompositeOperation='lighter';
  for(let k=MZ.length-1;k>=0;k--){const m=MZ[k],u=(t-m.t0)/.09;if(u>=1){MZ.splice(k,1);continue;}CNT.muz++;const y=py-(activeRobot?46:38);put(g,22,m.col,px,y-14,30*(1-u*.3),46*(1-u*.4),Math.PI,.9*(1-u));put(g,11,'#ffffff',px,y,16,16,0,.9*(1-u));}g.restore();}
 // ---------------- tia lửa trúng giáp boss 0,08–0,12 s ----------------
 const HS=[];let hsAt=-9;
 function hookHit(){try{if(typeof Feedback31==='undefined'||Feedback31.__v30)return false;const o=Feedback31.damage;Feedback31.damage=function(e,amount,s){const r=o.apply(this,arguments);try{if(ON('V30HIT')&&play()&&e&&(e===boss||e.bossPart)){const t=T();if(t-hsAt>.065&&HS.length<10){hsAt=t;const bx=(s&&Number.isFinite(s.x))?s.x:e.x+(Math.random()-.5)*(e.bossPart?24:70),by=(s&&Number.isFinite(s.y))?s.y:e.y+(e.bossPart?0:18)+(Math.random()-.5)*26;HS.push({x:bx,y:by,t0:t,l:.08+Math.random()*.04,c:Math.random()<.6?23:24,r:Math.random()*6.28,col:activeRobot?ctCol(curCT()):shipCol()});}}}catch{}return r;};Feedback31.__v30=1;return true;}catch{return false;}}
 function hitDraw(g){if(!HS.length)return;const t=T();g.save();g.globalCompositeOperation='lighter';for(let k=HS.length-1;k>=0;k--){const h=HS[k],u=(t-h.t0)/h.l;if(u>=1){HS.splice(k,1);continue;}CNT.hit++;const s=(h.c===23?54:46)*(.6+.6*ease(u));put(g,h.c,h.col,h.x,h.y,s,s,h.r,1-u*u);put(g,11,'#ffffff',h.x,h.y,18*(1-u),18*(1-u),0,1-u);}g.restore();}
 // ---------------- khiên "lòng rỗng — viền sắc" (vfx23c sh26 gọi: g đã dời về tàu + xoay + lighter) ----------------
 function armCol(){try{if(window.SKIN30===false||typeof L8309==='undefined')return null;const o=L8309.wear('arm');return o&&o.id!=='def'&&o.sw?o.sw[1]:null;}catch{return null;}}/* V3.0-B: Trang phục ô GIÁP = màu khiên */
 // V3.0 T45 (chủ dự án 05/12): khiên = viền năng lượng MẢNH — nhuộm giữ màu (không trộn trắng), bỏ quầng mềm, α .25–.35; Bạo Tẩu mờ dần còn ×.25 (0,3 s) để lộ thân + gốc cánh. Bản cũ: window.SH45=false
 function bakeT(cell,col,sz){const k='t|'+cell+'|'+col+'|'+sz;let c=BK.get(k);if(c)return c;const A=atlas();if(!A)return null;if(inB()){Q.add('T'+cell+'|'+col+'|'+sz);return null;}
  const r=Math.floor(cell/10)-1,q=cell%10-1;c=document.createElement('canvas');NCV++;c.width=c.height=sz;const g=c.getContext('2d');g.drawImage(A,q*CELL,r*CELL,CELL,CELL,0,0,sz,sz);
  try{const d=g.getImageData(0,0,sz,sz),p=d.data,[R,G,B]=rgb(col);for(let i=0;i<p.length;i+=4){const v=p[i]/255,m=.45+.55*v;p[i]=R*m;p[i+1]=G*m;p[i+2]=B*m;p[i+3]=p[i+3]*Math.pow(v,1.6);}g.putImageData(d,0,0);}catch{}
  BK.set(k,c);return c;}
 let shK=1,shT=0;
 function shield(g,R,t){if(!ON('V30SH')||!atlas())return false;const ac=armCol();
  if(window.SH45===false){const s=spr(31,ac||'#5ee7ff'),h=spr(44,ac||'#7fe9ff');if(!s||!h)return false;const ts=t/1000,p=.5+.5*Math.sin(ts*3);
   CNT.sh++;g.save();g.globalCompositeOperation='lighter';const d=R*2.25;put(g,31,'#5ee7ff',0,0,d,d,0,.88+.08*p);g.rotate(-ts*.7);put(g,44,'#7fe9ff',0,0,R*1.9,R*1.9,0,.86);g.restore();return true;}
  const col=ac||'#5ee7ff',ts=t/1000;let st=0;try{st=superTime;}catch{}const dt=Math.min(.1,Math.max(0,ts-shT));shT=ts;const tg=st>0?.25:1;shK+=(tg-shK)*Math.min(1,dt/.3*3);
  window.__sh45=shK;CNT.sh++;
  if(window.SH47!==false){/* T47 (chủ dự án 05/12): 1 vòng sáng mờ mỏng DUY NHẤT quanh chiến cơ (kiểu game gốc) α .22–.28, không viền dày, không lưới; bản T46: window.SH47=false */
   const sc=ac?null:(()=>{try{const A=window.ODW30API,id=A.rendererFor();return id&&id!=='default'&&A.REG[id]&&A.REG[id].col?A.REG[id].col.a:null;}catch{return null;}})();const r1=ring47(sc||col);if(!r1)return true;const a=(.25+.03*Math.sin(ts*2.4))*shK,d=R*2.2;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=a;g.drawImage(r1,-d/2,-d/2,d,d);g.restore();CNT.r47=(CNT.r47||0)+1;return true;}
  const s=bakeT(31,col,256),h=bakeT(44,col,256);if(!s)return true;
  const a=(.30+.05*Math.sin(ts*3))*shK,d=R*2.25;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=a;g.drawImage(s,-d/2,-d/2,d,d);
  if(h){g.rotate(-ts*.5);g.globalAlpha=a*.4;const e=R*1.9;g.drawImage(h,-e/2,-e/2,e,e);}g.restore();return true;}
 const R47=new Map();
 function ring47(col){let c=R47.get(col);if(c)return c;if(inB()&&R47.size){/* trong trận: dùng bản đã dựng gần nhất, dựng màu mới ngoài trận */Q.add('R'+col);return R47.values().next().value;}
  c=document.createElement('canvas');NCV++;c.width=c.height=192;const g=c.getContext('2d'),[r,gg,b]=rgb(col),q=g.createRadialGradient(96,96,0,96,96,96);
  q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(.80,'rgba(0,0,0,0)');q.addColorStop(.875,`rgba(${r},${gg},${b},.55)`);q.addColorStop(.905,`rgba(${Math.min(255,r+70)},${Math.min(255,gg+70)},${Math.min(255,b+70)},1)`);q.addColorStop(.935,`rgba(${r},${gg},${b},.5)`);q.addColorStop(1,'rgba(0,0,0,0)');
  g.fillStyle=q;g.fillRect(0,0,192,192);R47.set(col,c);return c;}
 // ---------------- Lôi Cầu Bộ #8: 3 vành vàng sáng, vẽ TRÊN cung khiên ----------------
 const aegis8=()=>{try{return Gear44.activeId('armor')==='sss_storm_aegis';}catch{return false;}};
 function cau(g){if(!ON('V30CAU')||!play()||!aegis8()||!atlas())return;let p;try{p=player;}catch{return;}CNT.cau++;const t=T();g.save();g.globalCompositeOperation='lighter';
  for(let k=0;k<3;k++){const s=(118+k*24)*(1+.03*Math.sin(t*3+k)),a=t*(k%2?-.9:.7)+k;g.save();g.translate(p.x,p.y);g.rotate(a);g.scale(1,.46+k*.12);put(g,31,'#ffd34d',0,0,s,s,0,.92-k*.12);g.restore();}
  put(g,34,'#fff3b0',p.x+Math.sin(t*7)*20,p.y-30,26,44,Math.sin(t*5)*.4,.55+.35*Math.sin(t*11));g.restore();}
 // ---------------- nhịp "hạ địch" thay cơ chế né sát cũ: mỗi quái thường bị hạ → 1 nhịp (≤ 6/giây) qua chuỗi bọc Combat26.graze cũ ----------------
 let kAt=-9;window.__k30n=0;
 function hookKill(){try{if(typeof kill!=='function'||kill.__v30)return false;const o=kill;window.kill=kill=function(e){const was=e&&!e.dead;const r=o.apply(this,arguments);try{if(was&&e.dead&&e!==boss&&!e.bossPart&&play()&&ON('V30KILL')){window.__k30n++;const t=T();if(t-kAt>=1/6){kAt=t;let s0=null;try{s0=score;}catch{}Combat26.graze({__k30:1,x:e.x,y:e.y,r:4},0);if(s0!=null){try{score=s0;}catch{}}/* nhịp hạ địch KHÔNG cộng điểm (giữ điểm Vô tận như cũ) */}}}catch{}return r;};kill.__v30=1;return true;}catch{return false;}}
 // reset bộ đếm hạ địch mỗi trận
 let lastMode='';setInterval(()=>{let m='';try{m=mode;}catch{}if(m==='play'&&lastMode!=='play'&&lastMode!=='pause'){try{if(stageTime<1.5)window.__k30n=0;}catch{}}lastMode=m;},250);
 // ---------------- boss vào nhanh: băng cảnh báo 2,2 s (rep Feedback31) + bay vào 1,0 s, mở sát thương khi vào vị trí ----------------
 function bossIn(){if(!ON('V30BOSS'))return;let b=null;try{b=boss;}catch{}if(!b||b.dead||b.entered76)return;const tg=b.major36?150:136,a=b.age||0;if(b.__y30==null)b.__y30=b.y;
  if(a<1.05){const e=ease(a/1.0),y=b.__y30+(tg-b.__y30)*e;if(y>b.y)b.y=y;}}
 // ---------------- móc vẽ ----------------
 // tên boss đúng tranh boss82 ngay khi boss xuất hiện (boss82 chỉ ghi tên khi ảnh pha đã tải xong — boss vào nhanh 1 s nên tên foes-v2 cũ kịp hiện)
 /* ghi thẳng nút chữ: bộ gộp ghi chữ HUD (perf24 GOV26C) giữ tên cũ của foes-v2 trong hàng chờ tới 2 s */
function setNm(el,t){if(!el)return;const f=el.firstChild;if(f&&f===el.lastChild&&f.nodeType===3){if(f.data!==t)f.data=t;}else el.replaceChildren(document.createTextNode(t));}
function bossName(){let b=null;try{b=boss;}catch{}if(!b||b.dead)return;if(b.__nm30){const el=document.getElementById('bossname');setNm(el,b.__nm30);return;}try{const m=Boss82.artFor(b);if(!m)return;try{Boss82.ok(m.id+'_p1');}catch{}if(Boss82.NM&&!Boss82.NM[m.id]){try{for(const o of Boss82.ORDER){const q=(typeof BOSSNAME80!=='undefined'&&BOSSNAME80[o.st]);if(q&&!Boss82.NM[o.id])Boss82.NM[o.id]=String(q).split(' · ')[0];}}catch{}}const n=Boss82.NM&&Boss82.NM[m.id];if(!n)return;const el=document.getElementById('bossname');const t=(b.major36===false?'BOSS NHỎ · ':'BOSS LỚN · ')+n;b.__nm30=t;setNm(el,t);}catch{}}
 function frame(){try{muzScan();bossIn();bossName();}catch{}}
 function draw(){if(!inB())return;const g=ctx;try{robo(g);}catch{}try{cau(g);}catch{}try{muzDraw(g);}catch{}try{hitDraw(g);}catch{}}
 function hookDraw(){try{if(typeof VisualFX==='undefined'||VisualFX.__v30)return false;const o=VisualFX.draw;VisualFX.draw=function(){const r=o.apply(this,arguments);try{frame();draw();}catch{}return r;};VisualFX.__v30=1;return true;}catch{return false;}}
 // VisualFX.ultimate (quả cầu trắng 64 px lúc kích Bạo Tẩu) che robot lúc biến hình → bỏ khi đang là Chiến Thần
 function hookUlt(){try{if(typeof VisualFX==='undefined'||VisualFX.__v30u)return false;const o=VisualFX.ultimate;VisualFX.ultimate=function(){try{if(ON('V30TF')&&activeRobot&&inB())return;}catch{}return o.apply(this,arguments);};VisualFX.__v30u=1;return true;}catch{return false;}}
 window.__r25arm=true;window.MUZ26=false;
 let tries=0;(function inst(){atlas();const ok=[hookDraw(),hookHit(),hookKill(),hookReset(),hookUlt()];if(ok.some(x=>x===false)&&++tries<80)setTimeout(inst,250);})();
 setTimeout(()=>warm(ctxCols()),6000);
 window.V30A={cnt:()=>Object.assign({},CNT),atlas,spr,put,bake,warm,tf,shield,cau,dimOn,VB,ctCol,ncv:()=>NCV,cache:()=>BK.size,queue:()=>Q.size,HS,MZ};
})();
