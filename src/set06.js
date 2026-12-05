'use strict';
// V3.0 · BỘ #6 SIÊU NGHIỆM U LINH (thay trọn Bộ #6 Xích Diễm Long Thương) — phần chạy lúc chơi
//  Khe giữ chỗ: chiến cơ ô 0 (tàu 1 cũ) = "Siêu Nghiệm U Linh" 4 bậc ảnh (Thường t1 · Lục t2 · Lam t3 · Tím/Tím+5/SS t4) · giáp 'reactive' = Giáp U Linh ·
//   tên lửa 'monarch12_m' = Tên Lửa U Linh · tàu con 'lance36' = Tàu Con U Linh (cơ chế cũ của từng khe giữ nguyên, chỉ đổi hình / tên / màu).
//  Nghỉ hưu (MIG30.RET): tàu 4 cũ (ô 3), giáp 'nanite', tàu con 'orbit36' → mọi nguồn nhận (Campaign36.acquire / Workshop.grantCraft / Progress.grantChestGear)
//   chuyển sang khe mới; save cũ đã quy đổi một lần ở mig30.js (chạy đầu trang).
//  Giáp trong trận (Bộ 6): KHÔNG vẽ icon giáp lên tàu — 1 vòng khiên năng lượng mảnh (gradient #00F0FF → #FF2AE6, nét 1,5, α .25–.35), chớp nhẹ khi dính đòn.
//  Tắt: window.SET06=false (ảnh + tên vẫn là bản mới vì nằm trong khe ảnh; cờ này chỉ tắt chuyển nguồn + vòng khiên riêng)
(()=>{
 const ON=()=>window.SET06!==false;
 const RET=()=>window.MIG30?MIG30.RET:{ships:[3],gear:{nanite:'reactive',orbit36:'lance36'}};
 const shipTo=i=>window.MIG30?MIG30.shipTo(i):(i===3?0:i);const gearTo=id=>(RET().gear[id]||id);
 const CNT={redir:0,ring:0,flash:0};
 function hookSrc(){
  try{if(typeof Campaign36!=='undefined'&&Campaign36.acquire&&!Campaign36.acquire.__s6){const o=Campaign36.acquire;Campaign36.acquire=function(type,id,...a){if(ON()){if(type==='craft'&&RET().ships.includes(+id)){CNT.redir++;id=shipTo(+id);}else if(type!=='craft'&&RET().gear[id]){CNT.redir++;id=gearTo(id);}}return o.call(this,type,id,...a);};Campaign36.acquire.__s6=1;}}catch{}
  try{if(typeof Workshop!=='undefined'&&Workshop.grantCraft&&!Workshop.grantCraft.__s6){const o=Workshop.grantCraft;Workshop.grantCraft=function(id,...a){if(ON()&&RET().ships.includes(+id)){CNT.redir++;id=shipTo(+id);}return o.call(this,id,...a);};Workshop.grantCraft.__s6=1;}}catch{}
  try{if(typeof Progress!=='undefined'&&Progress.grantChestGear&&!Progress.grantChestGear.__s6){const o=Progress.grantChestGear;Progress.grantChestGear=function(id,...a){if(ON()&&RET().gear[id]){CNT.redir++;id=gearTo(id);}return o.call(this,id,...a);};Progress.grantChestGear.__s6=1;}}catch{}}
 // giáp đang mặc
 function armorVar(){try{const s=Progress.getState();const id=s.equipped&&s.equipped.armor;const it=(s.items||[]).find(x=>x.id===id);return it?it.variant:'';}catch{return '';}}
 let av='',avT=0,inv0=0,flashT=0;
 function ringOn(){const n=performance.now();if(n-avT>700){avT=n;av=armorVar();}return ON()&&av==='reactive';}
 let k6=1,k6T=0;let grad=null;function ring(g,x,y,R,t){
  let iv=0;try{iv=invuln;}catch{}if(iv>inv0+.05){flashT=t;CNT.flash++;}inv0=iv;
  const f=Math.max(0,1-(t-flashT)/.22);let st=0;try{st=superTime;}catch{}const dt=Math.min(.1,Math.max(0,t-k6T));k6T=t;k6+=((st>0?.3:1)-k6)*Math.min(1,dt*10);/* T45: Bạo Tẩu mờ vòng khiên còn ×.3 */const a=(.25+.05*Math.sin(t*3.2)+.05+.35*f)*k6;
  if(!grad||grad.x!==x||grad.y!==y){grad=g.createLinearGradient(x-R,y-R,x+R,y+R);grad.addColorStop(0,'#00f0ff');grad.addColorStop(1,'#ff2ae6');grad.x=x;grad.y=y;}
  g.save();g.globalCompositeOperation='lighter';g.strokeStyle=grad;g.lineWidth=1.5;g.globalAlpha=Math.min(.7,a);g.beginPath();g.arc(x,y,R,0,Math.PI*2);g.stroke();
  if(f>0){g.globalAlpha=f*.35;g.lineWidth=4;g.stroke();}g.restore();CNT.ring++;}
 function hookShield(){if(!window.V30A||!V30A.shield||V30A.shield.__s6)return;const o=V30A.shield;
  V30A.shield=function(g,R,t){if(ringOn()&&window.SH47===false){/* T47: khiên thống nhất 1 vòng mảnh của V30A (màu Bộ qua armCol) */try{ring(g,0,0,Math.max(40,R||44),(typeof t==='number'?t:performance.now())/1000);return true;}catch{}}return o.apply(this,arguments);};/* sh26 gọi ở gốc toạ độ đã dời về tàu, t tính ms */V30A.shield.__s6=1;}
 function init(){setInterval(()=>{hookSrc();hookShield();},600);}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();

 // ---- T47 (chủ dự án 05/12): xóa tàn dư bộ cũ ở ô tàu 1 — kỹ năng S/SS "Laser Giải Tích" (bỏ phượng hoàng cũ), đạn chính dùng cơ chế khóa mục tiêu ----
 if(window.SET06!==false&&window.SET06OLD!==true){
  (window.CO309MAP=window.CO309MAP||{})[0]=5;
  const pick=(c)=>{let a=[];try{a=enemies.filter(e=>!e.dead&&e.hp>0&&e.y<player.y);}catch{}try{if(boss&&!boss.dead)a.unshift(boss);}catch{}a=[...new Set(a)];a.sort((p,q)=>(q===boss?1e12:q.hp||0)-(p===boss?1e12:p.hp||0));return a.slice(0,c.ss?6:4);};
  (window.SK121OV=window.SK121OV||{})[0]={s:'Laser Giải Tích',ss:'U Linh Lôi Ngục',col:'#00f0ff',fx:'ul6',noSong:1,
   zone:(e,c)=>{const L=c.data.tg||[];if(!L.length)return e.y<player.y+40;if(L.includes(e))return true;try{return !!(e.bossPart&&L.includes(boss));}catch{return false;}},
   update:(c,u,clear)=>{if(!c.data.tg||Math.floor(u*6)!==c.data.rp){c.data.rp=Math.floor(u*6);c.data.tg=pick(c);}if(c.ss&&!c.data.cl){c.data.cl=1;try{clear(b=>b.y<player.y,20);}catch{}}},
   draw:(g,c,u,t,fade,lite)=>{const L=(c.data.tg||[]).filter(e=>e&&!e.dead),x=player.x,y=player.y-34;g.globalCompositeOperation='lighter';const fk=.8+.2*Math.sin(t*55);
    for(const e of L){const ex=e.x,ey=e.y;g.globalAlpha=.4*fade*fk;g.strokeStyle='#ff2ae6';g.lineWidth=7;g.beginPath();g.moveTo(x,y);g.lineTo(ex,ey);g.stroke();
     g.globalAlpha=.85*fade;g.strokeStyle='#00f0ff';g.lineWidth=3;g.stroke();g.globalAlpha=fade;g.strokeStyle='#e8ffff';g.lineWidth=1.2;g.stroke();
     const r=12+3*Math.sin(t*9);g.globalAlpha=.9*fade;g.strokeStyle='#00f0ff';g.lineWidth=1.5;g.beginPath();g.moveTo(ex,ey-r);g.lineTo(ex+r,ey);g.lineTo(ex,ey+r);g.lineTo(ex-r,ey);g.closePath();g.stroke();
     g.globalAlpha=.7*fade*fk;g.fillStyle='#ff9cf5';g.beginPath();g.arc(ex,ey,4,0,6.283);g.fill();}
    g.globalAlpha=.8*fade;g.fillStyle='#bffbff';g.beginPath();g.arc(x,y,6+2*fk,0,6.283);g.fill();}};
 }
 window.SET06API={cnt:()=>Object.assign({},CNT),armorVar,ringOn};
})();
