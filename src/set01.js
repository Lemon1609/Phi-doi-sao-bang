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
 const SZ={ship:[86,92,99,106],shipW:[66.4,80.3,99.1,105.9],pod:[36,38,41,44],podW:[32.1,33.2,41,44],main:[12,15,19,22],mainH:64,wing:[10,12,14,16],wingH:48,mis:[14,16,18,20]};
 const TI={thuong:0,luc:1,lam:2,tim:3,tim5:3,ss:3};
 const CNT={main:0,gear:0,pod:0,sp:0,last:{}};
 const shipT=()=>{let t='tim';try{t=(window.Dan299&&Dan299.tierOf(SHIP))||'tim';}catch{}const v=TI[t];return v==null?3:v;};
 function shipOn(){try{if(typeof Loadout!=='undefined'){const s=Loadout.ship();if(s&&s.type==='ct')return false;}}catch{}try{return (selected|0)===SHIP;}catch{return false;}}
 const gT=I=>{if(window.__ti21!=null)return window.__ti21;const v=I&&TI[I.tier];return v==null?-1:v;};
 // đạn chính (s = viên đạn có art28 = chỉ số chiến cơ bắn ra)
 function main(s,iw,ih){if(!ON()||!s||s.art28!==SHIP||!iw||!ih)return null;const t=shipT();let w=SZ.main[t],h=w*ih/iw;if(h>SZ.mainH){h=SZ.mainH;w=h*iw/ih;}CNT.main++;CNT.last.main=[Math.round(w*10)/10,Math.round(h*10)/10,t];return {w,h,t};}
 // tên lửa (mis) / đạn tàu con của khe Bộ 1 (không áp cho SSS — tranh SSS riêng)
 function gsz(I,mis,iw,ih){if(!ON()||!I||I.sss||!iw||!ih)return null;if(I.v!==(mis?MIS:POD))return null;const t=gT(I);if(t<0)return null;let w=(mis?SZ.mis:SZ.wing)[t],h=w*ih/iw;if(!mis&&h>SZ.wingH){h=SZ.wingH;w=h*iw/ih;}CNT.gear++;CNT.last[mis?'mis':'wing']=[Math.round(w*10)/10,Math.round(h*10)/10,t];return {w,h,t};}
 // tàu con: cạnh lớn nhất (ảnh đã trim → k = w / max(iw, ih))
 function pod(v,I,sp){if(!ON()||v!==POD||!I||I.sss)return 0;const t=gT(I);if(t<0)return 0;CNT.pod++;CNT.last.pod=[SZ.pod[t]*(sp?1.1:1),t];return SZ.pod[t]*(sp?1.1:1);}
 function podTier(){try{const e=gear.equipment&&gear.equipment.find(i=>i.kind==='sidearm');if(!e||e.variant!==POD)return -1;const I=window.TB309&&TB309.info(POD,'sidearm');return gT(I);}catch{return -1;}}
 // khoảng cách tàu con khi bay chiến cơ Bộ 1: rộng chiến cơ/2 + rộng tàu con/2 + 12
 function podSpace(){if(!ON()||!shipOn())return 0;let m='';try{m=mode;}catch{}if(m!=='play'&&m!=='pause')return 0;const pt=podTier(),ww=pt>=0?SZ.podW[pt]:40;CNT.sp++;return SZ.shipW[shipT()]/2+ww/2+12;}
 window.SET01SP=podSpace;
 window.SET01API={SZ,main,gsz,pod,podSpace,shipOn,shipT,cnt:()=>JSON.parse(JSON.stringify(CNT))};
})();
