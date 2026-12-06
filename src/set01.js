'use strict';
// V3.0 · BỘ #1 ĐỘT KÍCH TIÊN PHONG (thay Bộ #1 Thiên Vũ Quang Dực) — phần chạy lúc chơi
//  Khe: chiến cơ ô 5 (tàu 6) · giáp 'orbital' = Giáp Tiên Phong · tên lửa 'comet36' = Tên Lửa Tiên Phong · tàu con 'halo36' = Tàu Con Tiên Phong
//   (cơ chế cũ của từng khe giữ nguyên, chỉ đổi hình / tên / màu). Nghỉ hưu (MIG30 v2): tàu 9 (ô 8) → ô 5, phase → orbital, nova36 → comet36, carrier9 → halo36.
//  QUY CHUẨN KÍCH THƯỚC (chủ dự án 05/12, px logic game 480, giữ tỉ lệ ảnh):
//   chiến cơ cạnh lớn nhất 76 / 82 / 88 / 94 (đặt sẵn trong ảnh khung 512, buồng lái = tâm khung → hitbox ở lõi buồng lái)
//   tàu con cạnh lớn nhất 36 / 38 / 41 / 44 · khoảng cách tàu con offsetX = rộng chiến cơ/2 + rộng tàu con/2 + 12
//   đạn chính rộng 12 / 15 / 19 / 22 (cao ≤ 64, 'lighter', nền đen) · đạn tàu con rộng 10 / 12 / 14 / 16 (cao ≤ 48, 'lighter')
//   đạn tên lửa rộng 14 / 16 / 18 / 20 (source-over). Bạo Tẩu giữ hệ số phóng chung của lõi (chiến cơ ×1,08 · tàu con ×1,1).
//  Móc: dan307 (SET01API.main) · tb309.put (gsz) · tb309.pod (pod) · Battle28 đội hình tàu con (SET01SP, rep trong set01_rep.py).
//  Tắt: window.SET01=false (ảnh mới vẫn dùng, cỡ về luật chung).
(()=>{
 const ON=()=>window.SET01!==false&&window.V30B_OFF!==true;
 const SHIP=5,MIS='comet36',POD='halo36';
 /* Set #2 (06/12): đăng ký thêm ô tàu dùng cùng bảng cỡ — REGS[ô tàu]={pod:'tên khe tàu con',shipW:[4 bậc],podW:[4 bậc]}. set02.js gọi SET01API.reg(9,…). */
 const REGS={5:{pod:POD}};
 const curShip=()=>{try{if(typeof Loadout!=='undefined'){const s=Loadout.ship();if(s&&s.type==='ct')return -1;}}catch{}try{const v=selected|0;return REGS[v]?v:-1;}catch{return -1;}};
 const PODS=()=>Object.values(REGS).map(r=>r.pod);
 const SZ={ship:[86,92,99,106],shipW:[66.4,80.3,99.1,105.9],pod:[36,38,41,44],podW:[32.1,33.2,41,44],main:[12,15,19,22],mainH:64,wing:[10,12,14,16],wingH:48,mis:[14,16,18,20],misH:99};
 /* T51 (chủ dự án 05/12 21:33): khóa thứ tự cỡ Đạn chính > Đạn tàu con > Tên lửa — áp cho MỌI món (cả SSS = T4), Sảnh + trận. Tắt: window.T51SZ=false */
 const T51S=()=>window.T51!==false&&window.T51SZ!==false;
 if(T51S()){SZ.main=[14,17,20,24];SZ.mainH=64;SZ.wing=[11,13,15,17];SZ.wingH=44;SZ.mis=[9,10,12,14];SZ.misH=34;}
 const TI={thuong:0,luc:1,lam:2,tim:3,tim5:3,ss:3};
 const CNT={main:0,gear:0,pod:0,sp:0,last:{}};
 const shipT=(i=SHIP)=>{let t='tim';try{t=(window.Dan299&&Dan299.tierOf(i))||'tim';}catch{}const v=TI[t];return v==null?3:v;};
 function shipOn(){return curShip()>=0;}
 const gT=I=>{if(window.__ti21!=null)return window.__ti21;const v=I&&TI[I.tier];return v==null?-1:v;};
 // đạn chính (s = viên đạn có art28 = chỉ số chiến cơ bắn ra)
 function main(s,iw,ih){if(!ON()||!s||!REGS[s.art28]||!iw||!ih)return null;const t=shipT(s.art28);let w=SZ.main[t],h=w*ih/iw;if(h>SZ.mainH){h=SZ.mainH;w=h*iw/ih;}CNT.main++;CNT.last.main=[Math.round(w*10)/10,Math.round(h*10)/10,t];return {w,h,t};}
 // tên lửa (mis) / đạn tàu con của khe Bộ 1 (không áp cho SSS — tranh SSS riêng)
 function gsz(I,mis,iw,ih){const all=T51S();if(!all){if(!ON()||!I||I.sss||!iw||!ih)return null;if(mis?I.v!==MIS:!PODS().includes(I.v))return null;}else if(!I||!iw||!ih)return null;let t=I.sss?3:gT(I);if(t<0){if(!all)return null;t=3;}let w=(mis?SZ.mis:SZ.wing)[t],h=w*ih/iw;const HM=mis?SZ.misH:SZ.wingH;if(h>HM){h=HM;w=h*iw/ih;}CNT.gear++;CNT.last[mis?'mis':'wing']=[Math.round(w*10)/10,Math.round(h*10)/10,t];return {w,h,t};}
 // tàu con: cạnh lớn nhất (ảnh đã trim → k = w / max(iw, ih))
 function pod(v,I,sp){if(!ON()||!PODS().includes(v)||!I||I.sss)return 0;const t=gT(I);if(t<0)return 0;CNT.pod++;CNT.last.pod=[SZ.pod[t]*(sp?1.1:1),t];return SZ.pod[t]*(sp?1.1:1);}
 function podTier(){try{const c=curShip(),P=REGS[c]&&REGS[c].pod;const e=gear.equipment&&gear.equipment.find(i=>i.kind==='sidearm');if(!e||!P||e.variant!==P)return -1;const I=window.TB309&&TB309.info(P,'sidearm');return gT(I);}catch{return -1;}}
 // khoảng cách tàu con khi bay chiến cơ Bộ 1: rộng chiến cơ/2 + rộng tàu con/2 + 12
 function podSpace(){const c=curShip();if(!ON()||c<0)return 0;let m='';try{m=mode;}catch{}if(m!=='play'&&m!=='pause')return 0;const R0=REGS[c],pt=podTier(),ww=pt>=0?(R0.podW||SZ.podW)[pt]:40;CNT.sp++;return (R0.shipW||SZ.shipW)[shipT(c)]/2+ww/2+12;}
 function shipWOf(i){const R0=REGS[i];if(!ON()||!R0)return null;return (R0.shipW||SZ.shipW)[shipT(i)]*1.08;}

 // ---- T47 (chủ dự án 05/12): xóa tàn dư bộ cũ ở ô tàu 6 — kỹ năng S/SS riêng "Bom Xung Kích", đạn chính liên thanh thuần (bỏ cơ chế khóa mục tiêu của tàu cũ) ----
 if(window.SET01!==false&&window.SET01OLD!==true){
  (window.CO309MAP=window.CO309MAP||{})[SHIP]=-1;
  const R1=[190,240],NP=[3,4];
  const front=(c,k)=>{const n=NP[c.ss?1:0],u0=k/n;return u0;};
  (window.SK121OV=window.SK121OV||{})[SHIP]={s:'Bom Xung Kích',ss:'Bom Xung Kích Liên Hoàn',col:'#ff6a1f',fx:'pulse1',noSong:1,
   zone:(e,c,u)=>{const R=R1[c.ss?1:0];return Math.hypot(e.x-player.x,e.y-player.y)<R+(e===(typeof boss!=='undefined'?boss:null)?60:12);},
   update:(c,u,clear)=>{const n=NP[c.ss?1:0],R=R1[c.ss?1:0];c.data.pk=c.data.pk||0;while(c.data.pk<n&&u>=front(c,c.data.pk)){c.data.pk++;try{clear(b=>Math.hypot(b.x-player.x,b.y-player.y)<R,c.ss?24:16);}catch{}try{L6309.kick(2.5,.1);}catch{}}},
   draw:(g,c,u,t,fade,lite)=>{const n=NP[c.ss?1:0],R=R1[c.ss?1:0],x=player.x,y=player.y;g.globalCompositeOperation='lighter';
    for(let k=0;k<n;k++){const u0=front(c,k),v=(u-u0)/.42;if(v<0||v>1)continue;const e=1-Math.pow(1-v,3),r=18+R*e,a=(1-v)*fade;
     g.globalAlpha=a*.22;g.strokeStyle='#ff3b1f';g.lineWidth=16*(1-v)+4;g.beginPath();g.arc(x,y,r,0,6.283);g.stroke();
     g.globalAlpha=a*.75;g.strokeStyle='#ffb020';g.lineWidth=4;g.stroke();
     g.globalAlpha=a*.95;g.strokeStyle='#fff3c4';g.lineWidth=1.4;g.stroke();
     if(v<.25){const f=1-v/.25;g.globalAlpha=f*.8*fade;g.fillStyle='#ffd27a';g.beginPath();g.arc(x,y,16+22*v,0,6.283);g.fill();g.globalAlpha=f*fade;g.fillStyle='#ffffff';g.beginPath();g.arc(x,y,7,0,6.283);g.fill();}
     if(!lite){g.globalAlpha=a*.85;g.fillStyle='#ffcf6a';for(let j=0;j<10;j++){const an=j/10*6.283+k*.7,rr=r*(.92+.08*Math.sin(j*3+t*9));g.fillRect(x+Math.cos(an)*rr-1.5,y+Math.sin(an)*rr-1.5,3,3);}}}}};
 }
 window.SET01SP=podSpace;
 window.SET01API={SZ,main,gsz,pod,podSpace,shipOn,shipT,shipWOf,reg:(i,c)=>{REGS[i]=Object.assign({},c);},regs:()=>Object.keys(REGS).map(Number),cnt:()=>JSON.parse(JSON.stringify(CNT))};
})();
