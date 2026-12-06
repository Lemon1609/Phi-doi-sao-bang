'use strict';
// T49 · Kho đồ & Game Feel · Polish chuyển động & VFX (chủ dự án 05/12/2026 14:51).
//  Chỉ hình + bố cục: 0 đổi sát thương / kinh tế / rơi / điểm Vô tận. 0 shadowBlur / filter trong trận; mọi sprite & nền dựng 1 lần lúc tải (ngoài trận);
//  hạt dùng Object Pool cố định. Tắt toàn bộ: window.T49=false (đặt trước khi trang tải). Từng phần:
//   T49UI (màu bảng navy + viền kim loại lam, 3 tông nút) · T49RK (huy hiệu Hạng B/A/S/Hợp Thể góc trên-trái icon)
//   T49LOB (Sảnh: nền vũ trụ sâu, 2 cột sườn dồn lên thanh đầu) · T49KHO (Kho: nền vũ trụ, bắn thử đủ bộ, NÂNG CẤP / TIẾN HÓA + TÚI ĐỒ / QUAY LẠI)
//   T49PV (popup BẮN THỬ hologram cho Tàu con / Tên lửa ở Túi đồ & Bách khoa) · T49BG (Vô tận: nền vũ trụ parallax 3 lớp — chiến dịch giữ địa hình)
//   T49HIT (quái nháy sáng 2–3 khung + tóe tia lửa) · T49MIS (tên lửa chưa có quỹ đạo riêng → phóng chếch rồi uốn cong) · T49LAS (báo laser 0,9 s + dấu ! mép trên)
//   T49GEM (hạ quái → tinh thể văng + hút về tàu, nhãn X2..X5 nảy) · T49BOMB (bom = cầu năng lượng nở từ tâm màn) · T49WARN (băng WARNING sọc chạy)
//   T49WAVE (tiến độ sóng = vạch dọc mảnh mép phải).
(()=>{
 if(window.T49===false)return;
 const ON=k=>window.T49!==false&&(!k||window[k]!==false);
 const TAU=Math.PI*2,R=Math.random;
 const md=()=>{try{return mode;}catch{return '';}};
 const play=()=>md()==='play';
 const lite=()=>{try{return window.PERF94==='low'||!!(window.V66&&V66.low&&V66.low());}catch{return false;}};
 const now=()=>window.__t49now!=null?window.__t49now:performance.now()/1000;/* __t49now: giữ pha khi chụp */
 const ease=u=>1-Math.pow(1-Math.max(0,Math.min(1,u)),3);
 const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c;};
 const CNT={bgN:0,lob:0,hitF:0,spk:0,gem:0,gemIn:0,xpop:0,bomb:0,las:0,band:0,wave:0,rk:0,pv:0,pvF:0,misQ:0,kho:0};
 const H5=document.documentElement;
 // seed cố định để nền vũ trụ giống nhau mọi lần
 let sd=49;const sr=()=>{sd=(sd*16807)%2147483647;return sd/2147483647;};

 // ================= 1 · SPRITE & NỀN VŨ TRỤ (dựng 1 lần lúc tải) =================
 const SP={};
 function buildArt(){if(SP.ok)return;sd=49;
  const blobs=(g,w,h,n,cols,a0,a1,r0,r1)=>{for(let i=0;i<n;i++){const x=sr()*w,y=sr()*h,r=r0+sr()*(r1-r0),c=cols[i%cols.length],a=a0+sr()*(a1-a0);
    for(const yy of [y-h,y,y+h]){const gr=g.createRadialGradient(x,yy,0,x,yy,r);gr.addColorStop(0,c+Math.round(a*255).toString(16).padStart(2,'0'));gr.addColorStop(.55,c+Math.round(a*.35*255).toString(16).padStart(2,'0'));gr.addColorStop(1,c+'00');g.fillStyle=gr;g.fillRect(x-r,yy-r,r*2,r*2);}}};
  SP.neb=mk(480,1024,(g,w,h)=>{g.fillStyle='#040915';g.fillRect(0,0,w,h);const K53=(window.T53!==false&&window.T53LOB!==false)?1.25:1;/* T53: tinh vân nền +25 % */blobs(g,w,h,10,['#173a8c','#3a1a72','#0b5466','#24125a','#123070'],.22*K53,.42*K53,130,280);blobs(g,w,h,6,['#2b6ad8','#7a3ad0','#16a3b8'],.07*K53,.16*K53,60,140);});
  SP.far=mk(480,1024,(g,w,h)=>{for(let i=0;i<170;i++){const x=sr()*w,y=sr()*h,s=sr()<.12?1.6:sr()<.4?1.1:.7,a=.3+sr()*.65,c=sr()<.18?'#9fd8ff':sr()<.1?'#ffe2a8':'#e6f1ff';g.globalAlpha=a;g.fillStyle=c;g.fillRect(x,y,s,s);if(s>1.5){g.globalAlpha=a*.35;g.fillRect(x-2,y+.3,s+4,.6);g.fillRect(x+.3,y-2,.6,s+4);}}g.globalAlpha=1;});
  SP.near=mk(480,1024,(g,w,h)=>{for(let i=0;i<34;i++){const x=sr()*w,y=sr()*h,L=8+sr()*22,gr=g.createLinearGradient(x,y,x,y+L);gr.addColorStop(0,'rgba(200,236,255,0)');gr.addColorStop(.5,'rgba(200,236,255,'+(.28+sr()*.3).toFixed(2)+')');gr.addColorStop(1,'rgba(200,236,255,0)');g.fillStyle=gr;g.fillRect(x,y,1.3,L);}
    for(let i=0;i<22;i++){const x=sr()*w,y=sr()*h,r=1.5+sr()*2.5,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(170,220,255,.5)');gr.addColorStop(1,'rgba(170,220,255,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,r*2,r*2);}});
  SP.deep=mk(480,1024,(g,w,h)=>{g.drawImage(SP.neb,0,0);g.drawImage(SP.far,0,0);const v=g.createRadialGradient(w/2,h*.55,w*.2,w/2,h*.55,h*.75);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,2,8,.55)');g.fillStyle=v;g.fillRect(0,0,w,h);});
  try{SP.url=SP.deep.toDataURL('image/jpeg',.86);H5.style.setProperty('--sp49',`url("${SP.url}")`);}catch{}
  // tia lửa trúng (lõi trắng → cam), tinh thể 3 màu, cầu bom, vòng sóng, dấu ! laser, nhãn X2..X5, băng WARNING
  SP.spk=mk(24,24,g=>{const gr=g.createRadialGradient(12,12,0,12,12,12);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.3,'rgba(255,226,140,.9)');gr.addColorStop(.65,'rgba(255,140,40,.35)');gr.addColorStop(1,'rgba(255,90,20,0)');g.fillStyle=gr;g.fillRect(0,0,24,24);});
  SP.str=mk(8,28,g=>{const gr=g.createLinearGradient(0,0,0,28);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.6,'rgba(255,236,170,.95)');gr.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=gr;g.beginPath();g.ellipse(4,14,2.2,14,0,0,TAU);g.fill();});
  SP.gem=['#59d4ff','#5dffb0','#ffd34d'].map(c=>mk(26,30,g=>{const gr=g.createRadialGradient(13,15,0,13,15,14);gr.addColorStop(0,c+'88');gr.addColorStop(1,c+'00');g.fillStyle=gr;g.fillRect(0,0,26,30);
    g.beginPath();g.moveTo(13,4);g.lineTo(21,13);g.lineTo(13,26);g.lineTo(5,13);g.closePath();const f=g.createLinearGradient(5,4,21,26);f.addColorStop(0,'#ffffff');f.addColorStop(.35,c);f.addColorStop(1,'#10284a');g.fillStyle=f;g.fill();g.lineWidth=1;g.strokeStyle='rgba(255,255,255,.85)';g.stroke();
    g.beginPath();g.moveTo(13,4);g.lineTo(13,26);g.moveTo(5,13);g.lineTo(21,13);g.strokeStyle='rgba(255,255,255,.35)';g.stroke();}));
  SP.sph=mk(256,256,g=>{const gr=g.createRadialGradient(128,128,0,128,128,128);gr.addColorStop(0,'rgba(255,255,255,.95)');gr.addColorStop(.25,'rgba(190,240,255,.75)');gr.addColorStop(.6,'rgba(76,195,255,.35)');gr.addColorStop(.88,'rgba(46,123,230,.18)');gr.addColorStop(1,'rgba(46,123,230,0)');g.fillStyle=gr;g.fillRect(0,0,256,256);});
  SP.ring=mk(256,256,g=>{for(const [lw,a,c] of [[10,.25,'#4cc3ff'],[4,.7,'#bff1ff'],[1.5,1,'#ffffff']]){g.globalAlpha=a;g.lineWidth=lw;g.strokeStyle=c;g.beginPath();g.arc(128,128,118,0,TAU);g.stroke();}});
  SP.bang=mk(40,48,g=>{g.beginPath();g.moveTo(20,46);g.lineTo(12,36);g.lineTo(28,36);g.closePath();g.fillStyle='#ff2a2a';g.fill();g.beginPath();g.arc(20,18,16,0,TAU);g.fillStyle='#ff2a2a';g.fill();g.lineWidth=3;g.strokeStyle='#ffd6d6';g.stroke();
    g.fillStyle='#ffffff';g.fillRect(17.6,7,4.8,14);g.beginPath();g.arc(20,26.5,2.8,0,TAU);g.fill();});
  /* T53: biển tam giác cảnh báo '!' đỏ rực (dựng 1 lần): tam giác bo góc, viền trắng + viền tối, dấu ! trắng */
  SP.tri=mk(64,58,g=>{const tp=()=>{g.beginPath();g.moveTo(32,5);g.lineTo(60,53);g.lineTo(4,53);g.closePath();};g.lineJoin='round';tp();g.lineWidth=9;g.strokeStyle='#3a0008';g.stroke();tp();const f=g.createLinearGradient(0,5,0,53);f.addColorStop(0,'#ff5a4a');f.addColorStop(.5,'#ff1f2d');f.addColorStop(1,'#c40018');g.fillStyle=f;g.fill();g.lineWidth=3.6;g.strokeStyle='#fff1f1';g.stroke();
   g.fillStyle='#ffffff';g.beginPath();g.moveTo(28.6,23);g.lineTo(35.4,23);g.lineTo(34,38);g.lineTo(30,38);g.closePath();g.fill();g.beginPath();g.arc(32,44,3.3,0,TAU);g.fill();});
  SP.x={};for(let n=2;n<=5;n++)SP.x[n]=mk(96,52,g=>{g.textAlign='center';g.textBaseline='middle';g.font="900 38px 'Be Vietnam Pro',Neo,sans-serif";g.lineJoin='round';g.lineWidth=9;g.strokeStyle='#2a1000';g.strokeText('X'+n,48,27);g.lineWidth=4;g.strokeStyle='#ff7a1a';g.strokeText('X'+n,48,27);
    const f=g.createLinearGradient(0,10,0,44);f.addColorStop(0,'#fff8c4');f.addColorStop(.5,'#ffd23a');f.addColorStop(1,'#ff9a1a');g.fillStyle=f;g.fillText('X'+n,48,27);});
  SP.band=mk(612,64,g=>{g.fillStyle='rgba(196,14,28,.86)';g.fillRect(0,6,612,52);g.save();g.beginPath();g.rect(0,6,612,52);g.clip();g.fillStyle='rgba(12,0,2,.62)';for(let x=-68;x<680;x+=34){g.beginPath();g.moveTo(x,6);g.lineTo(x+15,6);g.lineTo(x-37,58);g.lineTo(x-52,58);g.closePath();g.fill();}g.restore();
    g.fillStyle='#ff4b55';g.fillRect(0,2,612,4);g.fillRect(0,58,612,4);g.fillStyle='rgba(255,226,226,.95)';g.fillRect(0,3,612,1);g.fillRect(0,59,612,1);});
  SP.ok=1;CNT.art=1;}
 // dựng ngay lúc tải (trang đang ở menu) — 0 canvas mới trong trận
 try{buildArt();}catch(e){setTimeout(()=>{try{buildArt();}catch{}},800);}

 // ================= 2 · CSS =================
 const N=':not('+'#_t49'.repeat(180)+')';/* 180 id > v30b Kho (140) · ui307 (139) · ui18 (121) */const P='html.t49 body'+N,PU='html.t49.t49ui body'+N,PL='html.t49.t49lob body'+N,PK='html.t49.t49kho body'+N;
 const css=`
/* --- bảng: nền navy đậm #0A162B + viền kim loại lam (#2E7BE6 / #4CC3FF) — đè 3 biến khung chuẩn FRAME10 --- */
html.t49.t49ui{--rb10:repeating-linear-gradient(0deg,rgba(76,195,255,.05) 0 1px,transparent 1px 22px) padding-box,repeating-linear-gradient(90deg,rgba(76,195,255,.05) 0 1px,transparent 1px 22px) padding-box,linear-gradient(180deg,#0f2244,#0A162B 60%,#081226) padding-box;
 --cr10:linear-gradient(180deg,#9fe3ff 0,#4CC3FF 16%,#2E7BE6 44%,#1a4c9e 62%,#4CC3FF 100%) border-box;
 --ch10:linear-gradient(135deg,#d8f4ff 0 12.6px,transparent 13px) border-box,linear-gradient(225deg,#9fe3ff 0 12.6px,transparent 13px) border-box,linear-gradient(315deg,#1e4f9e 0 12.6px,transparent 13px) border-box,linear-gradient(45deg,#2E7BE6 0 12.6px,transparent 13px) border-box}
${PU} .m63 > .m63-card::before{background:var(--ch10),linear-gradient(180deg,#123a7a 0,#0d2a5c 46px,#4CC3FF 46px,#4CC3FF 47px,transparent 47px) padding-box,var(--rb10),var(--cr10)!important;box-shadow:inset 0 0 0 1px rgba(76,195,255,.95),inset 0 0 0 3px rgba(4,12,30,.6),inset 0 0 16px rgba(46,123,230,.28)!important}
${P} :is(#nav74p .n74pc,#m40 .mm,.e74p .e74c,#k307 .k307-in,#cd9 .cd9c,#ch10 .ch10c,#cp9 .cp9c,#nc307 .nc307-shp,.cx7 .m63-card){--t49b:1}
/* --- 3 tông nút: vàng cam = hành động chính · đỏ cam = cày cuốc / thử thách · xanh dương đậm = điều hướng phụ --- */
${P} #nc307 .nc307-auto{background:linear-gradient(180deg,#2f6fd0 0,#184a9e 55%,#0d2c66 100%)!important;color:#eaf6ff!important;border:0!important;border-image:none!important;box-shadow:inset 0 0 0 1.5px #4CC3FF,inset 0 -2px 0 #061a40,0 2px 5px #0009!important}
/* 3 tông nút: gán tông của hệ nút u22 (g vàng cam · r đỏ cam · s xanh dương đậm) trong tickTone() */
/* --- huy hiệu Hạng góc trên-trái icon trang bị (B / A / S / Hợp Thể) --- */
${P} .rk49{position:absolute;left:2px;top:2px;z-index:6;min-width:15px;height:15px;padding:0 3px;box-sizing:border-box;display:grid;place-items:center;border-radius:3px;font:900 10px/1 'Be Vietnam Pro',sans-serif;font-style:normal;color:#fff;-webkit-text-stroke:2px #000a;paint-order:stroke fill;pointer-events:none;clip-path:polygon(0 0,100% 0,100% 70%,70% 100%,0 100%)}
${P} .rk49.rk-B{background:linear-gradient(#46d07c,#167a44);box-shadow:inset 0 0 0 1px #b8ffd2}
${P} .rk49.rk-A{background:linear-gradient(#55a8ff,#1d4fb8);box-shadow:inset 0 0 0 1px #c8e6ff}
${P} .rk49.rk-S{background:linear-gradient(#c57bff,#6a22c4);box-shadow:inset 0 0 0 1px #f0d8ff}
${P} .rk49.rk-HT{font-size:7.5px;padding:0 4px;background:linear-gradient(#ffd45a,#d2600c);box-shadow:inset 0 0 0 1px #fff2c0}
${P} .t49rk .u2gr{display:none!important}
${P} .cx7-c > span{position:relative}
/* --- Bảng Bộ 13 Set: chống tràn chữ (2 dòng, không "…") --- */
${P} #set26p :is(small,b,span,em){white-space:normal!important;text-overflow:clip!important;overflow-wrap:anywhere}
/* --- Sảnh: 2 cột sườn dồn lên hàng nút dưới thanh tài nguyên; sườn để thoáng --- */
${PL} #lob30 .c30{top:calc(var(--sat42,0px) + 66px)!important;flex-direction:row!important;gap:6px!important;align-items:flex-start!important}
${PL} #lob30 .c30L{left:6px!important}${PL} #lob30 .c30R{right:6px!important;left:auto!important}
${PL} #lob30 .dc30{width:44px!important;height:46px!important}
${PL} #lob30 .dc30 :is(i,img){width:40px!important;height:42px!important}
${PL} #lob30 .dc30 small{font-size:7.6px!important;top:calc(100% - 4px)!important}
${PL} #lob30 .ld30{position:absolute!important;right:0;top:62px;flex-direction:row!important;gap:4px!important;margin:0!important}
${PL} #lob30 .ld30b{width:38px!important;height:20px!important}
${PL} #lob30 .ld30b b{font-size:8.6px!important}
${PL} #lob30 .pl30 b{font-size:14px!important}
${PL} #lob30 .pl30 small i{font-size:11px!important}
/* --- Kho: nền vũ trụ tối sâu + thanh đáy 2 nút lớn NÂNG CẤP / TIẾN HÓA + 2 nút góc TÚI ĐỒ / QUAY LẠI --- */
${PK} #hub40 .hb-doll.d9{background:linear-gradient(rgba(3,6,14,.12),rgba(3,6,14,.30)),var(--sp49) 50% 40%/cover no-repeat,#040915!important}
${PK} #hb-body .c9bar{display:grid!important;grid-template-columns:56px 1fr 1fr 56px!important;gap:6px!important;align-items:center!important;padding:6px 8px 4px!important;transform:none!important}
${PK} #hb-body .c9bar > :is(.u1ve){display:none!important}
${PK} #hb-body .c9bar > button{height:48px!important;min-height:0!important;margin:0!important;width:auto!important;padding:0 4px!important;display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:1px!important;border-radius:8px!important;clip-path:polygon(9px 0,100% 0,100% calc(100% - 9px),calc(100% - 9px) 100%,0 100%,0 9px)}
${PK} #hb-body .c9bar > :is(.up,.cai){background:linear-gradient(180deg,#ffe58f 0,#ffbf3a 45%,#d9860f 100%)!important;color:#2b1300!important;font:900 15px/1 'Be Vietnam Pro',sans-serif!important;letter-spacing:.6px;box-shadow:inset 0 0 0 1.5px #fff3c0,inset 0 -3px 0 #8a5200,0 3px 8px #000a!important;-webkit-text-stroke:0!important;text-shadow:0 1px 0 #ffe9a8}
${PK} #hb-body .c9bar > :is(.up,.cai) small{font:800 8.5px/1 'Be Vietnam Pro',sans-serif!important;color:#5a3200!important;opacity:.9}
${PK} #hb-body .c9bar > :is(.bag,.back){background:linear-gradient(180deg,#2f6fd0 0,#184a9e 55%,#0d2c66 100%)!important;box-shadow:inset 0 0 0 1.5px #4CC3FF,inset 0 -2px 0 #061a40,0 2px 6px #0009!important;color:#eaf6ff!important}
${PK} #hb-body .c9bar > :is(.bag,.back) small{font:900 8.5px/1 'Be Vietnam Pro',sans-serif!important;color:#eaf6ff!important;-webkit-text-stroke:0!important}
${PK} #hb-body .c9bar > :is(.bag,.back) i{font-style:normal;font-size:17px;line-height:1}
${PK} #hb-body .c9bar > .bag i img{width:24px!important;height:24px!important}
${PK} #hub40 .hb-doll.d9 .u1st ul.k30 li.t49cp b{font-size:15px!important;color:#ffe27a!important}
${PK} #hub40 .hb-doll.d9 .u1st ul.k30 li small{min-width:72px}
${PK} .c9sc [data-c9g="cai49"] i{font-style:normal;font-size:17px}
/* --- popup BẮN THỬ hologram --- */
#pv49{position:fixed;inset:0;z-index:2147483400;display:grid;place-items:center;background:rgba(1,4,12,.72)}
#pv49[hidden]{display:none}
#pv49 .pv49-in{position:relative;width:min(352px,94vw);padding:10px 10px 12px;box-sizing:border-box;background:repeating-linear-gradient(0deg,rgba(76,195,255,.05) 0 1px,transparent 1px 22px),linear-gradient(180deg,#0f2244,#0A162B 60%,#081226);clip-path:polygon(14px 0,calc(100% - 14px) 0,100% 14px,100% calc(100% - 14px),calc(100% - 14px) 100%,14px 100%,0 calc(100% - 14px),0 14px);box-shadow:inset 0 0 0 2px #2E7BE6,inset 0 0 0 3px #4CC3FF88,inset 0 0 18px rgba(46,123,230,.3)}
#pv49 .pv49-h{display:flex;align-items:center;gap:8px;margin:2px 4px 8px;color:#eaf6ff;font-family:'Be Vietnam Pro',sans-serif}
#pv49 .pv49-h b{font:900 14px/1.15 inherit;letter-spacing:.3px;flex:1;min-width:0}
#pv49 .pv49-h small{display:block;font:700 10px/1.2 inherit;color:#9fd8ff;margin-top:2px}
#pv49 .pv49-h button{all:unset;cursor:pointer;width:32px;height:32px;display:grid;place-items:center;font:900 16px/1 sans-serif;color:#fff;background:linear-gradient(#2f6fd0,#0d2c66);clip-path:polygon(7px 0,100% 0,100% calc(100% - 7px),calc(100% - 7px) 100%,0 100%,0 7px);box-shadow:inset 0 0 0 1.5px #4CC3FF}
#pv49 canvas{display:block;width:100%;aspect-ratio:330/300;border-radius:4px;box-shadow:inset 0 0 0 1px #2E7BE6aa}
#pv49 .pv49-n{margin:8px 4px 0;font:600 10px/1.35 'Be Vietnam Pro',sans-serif;color:#a9c8e8;text-align:center}
${P} .pv49b{all:unset;cursor:pointer;position:absolute;z-index:7;box-sizing:border-box;display:inline-flex;align-items:center;gap:2px;height:18px;padding:0 6px;border-radius:9px;background:linear-gradient(#2f6fd0,#0d2c66);box-shadow:inset 0 0 0 1px #4CC3FF,0 1px 3px #000a;font:900 8.5px/1 'Be Vietnam Pro',sans-serif;color:#eaf6ff;letter-spacing:.3px}
${P} .k307-ic .pv49b{left:50%;bottom:-9px;translate:-50% 0;height:15px;padding:0 5px;font-size:7.5px}
${P} .cx7-dt .pv49b{position:static;margin-top:6px;height:24px;padding:0 12px;font-size:10px;border-radius:12px}
/* --- tiến độ sóng: vạch dọc mảnh mép phải --- */
html.t49w #wv26{display:none!important}
#wv49{position:fixed;right:3px;top:calc(var(--sat42,env(safe-area-inset-top,0px)) + 150px);height:min(34vh,300px);width:5px;z-index:61;pointer-events:none;border-radius:3px;background:rgba(10,22,43,.72);box-shadow:0 0 0 1px rgba(46,123,230,.75)}
#wv49[hidden]{display:none}
#wv49 i{position:absolute;left:1px;right:1px;bottom:1px;height:calc(100% - 2px);border-radius:2px;transform-origin:50% 100%;background:linear-gradient(0deg,#2E7BE6,#4CC3FF 70%,#d8f6ff);transition:transform .25s}
#wv49 b{position:absolute;right:-1px;top:calc(100% + 4px);font:900 9px/1 'Be Vietnam Pro',sans-serif;color:#cfe9ff;-webkit-text-stroke:2px #02050c;paint-order:stroke fill;white-space:nowrap;letter-spacing:.2px}
#wv49.nw i{background:linear-gradient(0deg,#ffb020,#ffe27a)}
`;
 try{const st=document.createElement('style');st.id='t49-css';st.textContent=css;(document.head||H5).appendChild(st);}catch{}
 function cls(){H5.classList.toggle('t49',true);H5.classList.toggle('t49ui',ON('T49UI'));H5.classList.toggle('t49lob',ON('T49LOB'));H5.classList.toggle('t49kho',ON('T49KHO'));H5.classList.toggle('t49rk',ON('T49RK'));}
 cls();

 // ================= 3 · HẠNG (B / A / S / Hợp Thể) =================
 function SETS(){try{return V26A.SETS||[];}catch{return [];}}
 function SOF(){try{return V26A.SOF||{};}catch{return {};}}
 function hangSet(k){const s=SETS()[k];return s?(s.kind==='ct'?'HT':s.hang||null):null;}
 function hangVar(v){if(!v)return null;if(/^sss_/.test(v))return 'HT';const k=SOF()[v];return k==null?null:hangSet(k);}
 function hangCraft(i){const k=SOF()['c'+i];return k==null?null:hangSet(k);}
 let IT=null,ITt=0;function itemOf(uid){const n=performance.now();if(!IT||n-ITt>1500){ITt=n;IT=new Map();try{for(const x of Progress.getState().items||[])IT.set(x.id,x);}catch{}}return IT.get(uid)||null;}
 function ssssOn(kind){try{const a=Gear44.activeId&&Gear44.activeId(kind);return a&&/^sss_/.test(a)?a:null;}catch{return null;}}
 function badge(el,h){if(!el)return;const cur=el.querySelector(':scope>.rk49');if(!h){if(cur)cur.remove();return;}if(cur&&cur.dataset.h===h)return;const b=cur||document.createElement('i');b.className='rk49 rk-'+h;b.dataset.h=h;b.textContent=h==='HT'?'HỢP THỂ':h;b.setAttribute('aria-hidden','true');if(!cur)el.appendChild(b);CNT.rk++;}
 function tickRank(){if(!ON('T49RK')||play())return;
  // Kho: 4 ô
  document.querySelectorAll('#hub40 .hb-slot').forEach(s=>{let h=null;if(s.classList.contains('c9ship')){try{const L=Loadout.ship();h=L&&L.type==='ct'?'HT':hangCraft(L?L.i:launchCraft);}catch{try{h=hangCraft(launchCraft);}catch{}}}
   else{const k=s.dataset.k307k,ss=k&&ssssOn(k);if(ss)h='HT';else{const it=itemOf(s.dataset.it);h=it?hangVar(it.variant):null;}}badge(s,h);});
  // Túi đồ / Cải tạo: icon hàng
  document.querySelectorAll('#k307 .k307-ic').forEach(ic=>{const lk=ic.querySelector('.u1lk');let h=null;if(lk){if(lk.dataset.k==='c')h=hangCraft(+lk.dataset.id);else if(lk.dataset.k==='g'){const it=itemOf(lk.dataset.id);h=it?hangVar(it.variant):null;}else if(/^sss_/.test(lk.dataset.id||''))h='HT';}
   if(!h){const a=ic.querySelector('[class*="g44-sss"],.sss309,[data-sss]');if(a)h='HT';}badge(ic,h);});
  // Cường hóa: thẻ giữa
  {const a=document.querySelector('#nc307.open .nc307-art');if(a){let h=null;try{const c=String(NC307.cur()||'');if(/^craft:/.test(c))h=hangCraft(+c.slice(6));else if(/^sss_/.test(c))h='HT';else{const it=itemOf(c);h=it?hangVar(it.variant):null;}}catch{}badge(a,h);}}
  // Bách khoa: lưới 4 cột
  document.querySelectorAll('.cx7 .cx7-c').forEach(c=>{const k=c.dataset.cx7||'',sp=c.querySelector(':scope>span');let h=null;if(k[0]==='s')h=hangCraft(+k.slice(1));else if(k[0]==='r'||k[0]==='x')h='HT';badge(sp,h);});}

 function tickTone(){if(!ON('T49UI'))return;
  document.querySelectorAll('button[data-u22]').forEach(b=>{const u=b.dataset.u22;if(!u||u==='0'||u==='n'||u==='x')return;const t=(b.textContent||'').trim().toUpperCase();let w=u;
   if(b.matches('#m40 button.big')||/^(🗼\s*)?LEO TỪ|VÔ TẬN|ẢI BOSS|KHIÊU CHIẾN BOSS/.test(t))w='r';/* đỏ cam: cày cuốc / thử thách */
   else if(u==='t'&&!/ĐANG|NHẬN/.test(t))w='s';/* xanh ngọc cũ → xanh dương đậm (điều hướng / thao tác phụ: Tự động chọn, Tiến bậc nhanh…) */
   if(w!==u){b.dataset.u22=w;CNT.tone=(CNT.tone||0)+1;}});}
 // ================= 4 · SẢNH: nền vũ trụ sâu (thay ảnh hangar sáng) =================
 const LB={t0:now()};
 function hookLobby(){if(typeof window.HOLO212Draw!=='function'||window.HOLO212Draw.__t49)return;const o=window.HOLO212Draw;
  const f=function(g,SW,SH,padY,k){if(ON('T49LOB')&&SP.ok&&window.__h30){try{const t=now()-LB.t0,s=Math.max(SW/480,SH/1024),dw=480*s,dh=1024*s;g.fillStyle='#040915';g.fillRect(0,0,SW,SH);g.drawImage(SP.neb,SW/2-dw/2,SH/2-dh/2,dw,dh);
     g.save();g.globalCompositeOperation='lighter';for(const [im,v,a] of [[SP.far,9,1],[SP.near,34,.55]]){let o2=((t*v*s)%dh+dh)%dh;g.globalAlpha=a;for(let y=o2-dh;y<SH;y+=dh)g.drawImage(im,SW/2-dw/2,y,dw,dh);}g.restore();
     const v=g.createRadialGradient(SW/2,padY||SH*.6,SW*.1,SW/2,padY||SH*.6,Math.max(SW,SH)*.75);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,2,8,'+((window.T53!==false&&window.T53LOB!==false)?.4:.5)+')');g.fillStyle=v;g.fillRect(0,0,SW,SH);CNT.lob++;return true;}catch{}}
   return o.apply(this,arguments);};f.__t49=1;window.HOLO212Draw=f;}
 // hàng nút đầu: 2 cột sườn đã dồn bằng CSS (thẻ gốc giữ nguyên → mọi nút vẫn chạy đúng)

 // ================= 5 · KHO =================
 if(ON('T49KHO')&&window.KHOBAN22==null)window.KHOBAN22=true;/* sân khấu Kho bắn thử đạn chính + tàu con + tên lửa theo thời gian thực (sân khấu vốn 30 FPS) */
 function khoSel(){try{return KHO307.sel();}catch{return null;}}
 function tickKho(){if(!ON('T49KHO'))return;const bar=document.querySelector('#hb-body .c9bar');if(!bar)return;
  if(!bar.__t49){bar.__t49=1;bar.addEventListener('click',e=>{if(!ON('T49KHO'))return;const b=e.target.closest('[data-c9b]');if(!b)return;const a=b.dataset.c9b;
    if(a==='up'||a==='cai'){e.stopPropagation();e.preventDefault();const id=khoSel();try{NC307.open(id||undefined,a==='cai'?'adv':'up');}catch{try{NC307.open(id||undefined);}catch{}}}},true);}
  const up=bar.querySelector('.up'),ca=bar.querySelector('.cai'),bg=bar.querySelector('.bag small'),bk=bar.querySelector('.back small');
  if(up&&up.dataset.t49!=='1'){up.dataset.t49='1';up.innerHTML='NÂNG CẤP<small>Cấp · Đá XP</small>';}
  if(ca&&ca.dataset.t49!=='1'){ca.dataset.t49='1';ca.innerHTML='TIẾN HÓA<small>Trước → Sau</small>';}
  if(bg&&bg.textContent!=='TÚI ĐỒ')bg.textContent='TÚI ĐỒ';if(bk&&bk.textContent!=='QUAY LẠI')bk.textContent='QUAY LẠI';
  // CẢI TẠO (Hợp thành ⇄ Hoàn nguyên) chuyển vào cột lối tắt bên phải Kho
  const sc=document.querySelector('#hub40 .hb-doll.d9 .c9sc');if(sc&&!sc.querySelector('[data-c9g=cai49]')){const b=document.createElement('button');b.type='button';b.dataset.c9g='cai49';b.innerHTML='<i>⚒</i><small>CẢI TẠO</small>';b.addEventListener('click',e=>{e.stopPropagation();try{KHO307.bag('cai');}catch{}});sc.appendChild(b);}
  CNT.kho++;}
 // đạn tàu con trên sân khấu Kho = sprite thật (thay elip); a10309 gọi T49API.podShot
 let PSI=null,PSIt=0;function podShotIm(){const n=performance.now();if(n-PSIt<1000)return PSI;PSIt=n;PSI=null;try{const it=(gear.equipment||[]).find(x=>x.kind==='sidearm');const v=ssssOn('sidearm')||(it&&it.variant);if(v&&window.TB309){const I=TB309.info(v,'sidearm');const im=window.Evo21&&Evo21.gearImg(false,I);if(im&&im.naturalWidth)PSI={im,I};}}catch{}return PSI;}
 function podShot(g,x,y){if(!ON('T49KHO'))return false;const p=podShotIm();if(!p)return false;const h=20,w=h*p.im.naturalWidth/p.im.naturalHeight;g.save();g.globalCompositeOperation='lighter';g.drawImage(p.im,x-w/2,y-h/2,w,h);g.restore();return true;}

 // ================= 6 · POPUP BẮN THỬ hologram (Tàu con / Tên lửa) =================
 const PV={el:null,cv:null,raf:0,kind:'',v:'',I:null,hol:null,ship:null,pods:[],ms:[],hits:[],sh:0,ms0:0,t0:0,lt:0};
 const HOLO=new WeakMap();
 function holo(im){if(HOLO.has(im))return HOLO.get(im);let c=null;try{const w=im.naturalWidth,h=im.naturalHeight;c=mk(w,h,g=>{g.drawImage(im,0,0);g.globalCompositeOperation='source-atop';g.fillStyle='rgba(60,170,255,.95)';g.fillRect(0,0,w,h);g.fillStyle='rgba(210,246,255,.55)';for(let y=0;y<h;y+=5)g.fillRect(0,y,w,1.2);});}catch{}HOLO.set(im,c);return c;}
 function shipSrc(){let i=0;try{i=launchCraft|0;}catch{}try{const L=Loadout.ship();if(L&&L.type==='craft')i=L.i;}catch{}try{const S=SHIP118[String(i)];return S.tim||S.thuong||Object.values(S)[0];}catch{return '';}}
 function nameOf(kind,v){try{if(/^sss_/.test(v)){const d=Gear44.defs().find(x=>x.id===v);return d?d.name:v;}return gearSpec({kind,variant:v,rank:2,level:1,enhance:0}).name;}catch{return v;}}
 function pvOpen(kind,v){if(!ON('T49PV'))return;if(!PV.el){const d=document.createElement('div');d.id='pv49';d.hidden=true;d.innerHTML='<div class="pv49-in"><div class="pv49-h"><div style="flex:1;min-width:0"><b></b><small></small></div><button type="button" data-pv49x aria-label="Đóng">✕</button></div><canvas width="660" height="600"></canvas><p class="pv49-n">Bóng xanh ở giữa = vị trí chiến cơ đang mặc · món đang xem bắn đạn thật</p></div>';
    d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-pv49x]')){e.stopPropagation();pvClose();}});document.body.appendChild(d);PV.el=d;PV.cv=d.querySelector('canvas');}
  PV.kind=kind;PV.v=v;PV.I=null;try{PV.I=window.TB309?TB309.info(v,kind):null;}catch{}
  const h=hangVar(v);PV.el.querySelector('b').textContent=nameOf(kind,v);PV.el.querySelector('small').textContent=(kind==='sidearm'?'Tàu con':'Tên lửa')+(h?' · Hạng '+(h==='HT'?'Hợp Thể':h):'')+' · BẮN THỬ';
  PV.ship=new Image();PV.ship.src=shipSrc();PV.hol=null;PV.pods=[];PV.ms=[];PV.hits=[];PV.sh=0;PV.ms0=.3;PV.t0=now();PV.lt=0;
  for(let i=0;i<8;i++)PV.ms.push({on:0,u:0,sx:0,sy:0,cx:0,cy:0,tr:[]});/* Object Pool tên lửa + dải đuôi */
  for(let i=0;i<14;i++)PV.pods.push({on:0,x:0,y:0});
  PV.el.hidden=false;CNT.pv++;if(!PV.raf)PV.raf=requestAnimationFrame(pvFrame);}
 function pvClose(){if(PV.el)PV.el.hidden=true;if(PV.raf)cancelAnimationFrame(PV.raf);PV.raf=0;}
 const okI=im=>im&&im.complete!==false&&(im.naturalWidth||im.width);
 function pvFrame(){PV.raf=0;if(!PV.el||PV.el.hidden)return;PV.raf=requestAnimationFrame(pvFrame);const n=performance.now();if(n-(PV.l30||0)<31)return;PV.l30=n;/* 30 FPS như sân khấu Kho */
  const c=PV.cv,g=c.getContext('2d'),W2=330,H2=300;g.setTransform(2,0,0,2,0,0);const t=now()-PV.t0,dt=Math.min(.05,PV.lt?t-PV.lt:.03);PV.lt=t;CNT.pvF++;
  // nền
  g.globalCompositeOperation='source-over';g.globalAlpha=1;g.drawImage(SP.neb,0,0,480,1024,0,-20,W2,W2*1024/480);g.save();g.globalCompositeOperation='lighter';{const dh=W2*1024/480;let o=((t*22)%dh+dh)%dh;for(let y=o-dh;y<H2;y+=dh)g.drawImage(SP.far,0,y,W2,dh);}g.restore();
  // bia thử chạy ngang trên cao
  const tx=W2/2+Math.sin(t*1.1)*W2*.3,ty=58;g.save();g.globalCompositeOperation='lighter';g.strokeStyle='#ff6b7a';g.lineWidth=2;g.globalAlpha=.85;g.beginPath();for(let k=0;k<6;k++){const a=k*TAU/6+t;const X=tx+Math.cos(a)*15,Y=ty+Math.sin(a)*15;k?g.lineTo(X,Y):g.moveTo(X,Y);}g.closePath();g.stroke();g.globalAlpha=.45;g.beginPath();g.arc(tx,ty,5,0,TAU);g.stroke();g.restore();
  // bóng hologram chiến cơ ở giữa (tâm định vị)
  const sx=W2/2,sy=H2*.7+Math.sin(t*1.8)*3,S=104;if(okI(PV.ship)){if(!PV.hol)PV.hol=holo(PV.ship);const im=PV.hol||PV.ship,iw=PV.ship.naturalWidth,ih=PV.ship.naturalHeight,sw=S*Math.min(1,iw/ih),sh=S*Math.min(1,ih/iw);
   g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.68+.1*Math.sin(t*6);g.drawImage(im,sx-sw/2,sy-sh/2,sw,sh);g.globalAlpha=.25;g.strokeStyle='#4CC3FF';g.setLineDash([4,4]);g.lineDashOffset=-t*20;g.beginPath();g.ellipse(sx,sy+sh*.46,sw*.55,sh*.1,0,0,TAU);g.stroke();g.setLineDash([]);g.restore();}
  const I=PV.I;
  if(PV.kind==='sidearm'){let pim=null,bim=null;try{pim=window.Evo21&&Evo21.podImg(PV.v,I);bim=window.Evo21&&Evo21.gearImg(false,I);}catch{}
   const off=S*.5+26,P2=[[sx-off,sy-6+Math.sin(t*2.4)*3],[sx+off,sy-6+Math.sin(t*2.4+1)*3]];
   PV.sh-=dt;if(PV.sh<=0){PV.sh=.28;for(const [px,py] of P2){const b=PV.pods.find(q=>!q.on);if(b){b.on=1;b.x=px;b.y=py-16;}}}
   g.save();g.globalCompositeOperation='lighter';for(const b of PV.pods){if(!b.on)continue;b.y-=420*dt;if(b.y<-20){b.on=0;continue;}if(okI(bim)){const h=28,w=h*bim.naturalWidth/bim.naturalHeight;g.drawImage(bim,b.x-w/2,b.y-h/2,w,h);}else{g.fillStyle='#7dd3fc';g.fillRect(b.x-2,b.y-8,4,16);}
     if(Math.abs(b.x-tx)<16&&Math.abs(b.y-ty)<16){b.on=0;PV.hits.push({x:tx,y:ty,t:0,big:0});}}g.restore();
   for(const [px,py] of P2){{let wd=false;const c0=window.CLEAN23;try{window.CLEAN23=false;wd=!!(window.Evo21&&Evo21.podWings(g,PV.v,px,py,40,t,I));}catch{}finally{window.CLEAN23=c0;}if(!wd)try{if(window.WING10&&WING10.podWing)WING10.podWing(g,px,py,30,true,null);}catch{}}/* bung cánh tàu con (chỉ trong khung bắn thử) */
     if(okI(pim)){const iw=pim.naturalWidth,ih=pim.naturalHeight,s=40/Math.max(iw,ih);g.drawImage(pim,px-iw*s/2,py-ih*s/2,iw*s,ih*s);}else{g.fillStyle='#9fd8ff';g.beginPath();g.arc(px,py,9,0,TAU);g.fill();}}}
  else{let mim=null;try{mim=window.Evo21&&Evo21.gearImg(true,I);}catch{}const col=(I&&I.pal&&I.pal[3])||'#ffb347';
   PV.ms0-=dt;if(PV.ms0<=0){PV.ms0=1.0;for(const sdd of [-1,1]){const m=PV.ms.find(q=>!q.on);if(!m)continue;m.on=1;m.u=0;m.sx=sx+sdd*20;m.sy=sy-10;m.cx=sx+sdd*(110+R()*30);m.cy=sy-150-R()*30;m.tr.length=0;}}
   for(const m of PV.ms){if(!m.on)continue;m.u+=dt/.85;const u=Math.min(1,m.u),a=1-u,x=a*a*m.sx+2*a*u*m.cx+u*u*tx,y=a*a*m.sy+2*a*u*m.cy+u*u*ty,dx=2*a*(m.cx-m.sx)+2*u*(tx-m.cx),dy=2*a*(m.cy-m.sy)+2*u*(ty-m.cy),an=Math.atan2(dy,dx)+Math.PI/2;
    m.tr.push(x,y);if(m.tr.length>20)m.tr.splice(0,2);
    // dải đuôi năng lượng (ribbon): bề dày thu dần về đuôi
    g.save();g.globalCompositeOperation='lighter';g.strokeStyle=col;g.lineCap='round';for(let k=2;k<m.tr.length;k+=2){const f=k/m.tr.length;g.globalAlpha=.55*f;g.lineWidth=1+4*f;g.beginPath();g.moveTo(m.tr[k-2],m.tr[k-1]);g.lineTo(m.tr[k],m.tr[k+1]);g.stroke();}g.restore();
    g.save();g.translate(x,y);g.rotate(an);try{if(window.FX18API)FX18API.flame(g,0,12,0,24,9,col,t,x*.01,true);}catch{}g.globalCompositeOperation='source-over';
    if(okI(mim)){const iw=mim.naturalWidth,ih=mim.naturalHeight,L=28,w=L*iw/ih;g.drawImage(mim,-w/2,-L/2,w,L);}else{g.fillStyle='#fde68a';g.fillRect(-2,-9,4,18);}g.restore();
    if(u>=1){m.on=0;PV.hits.push({x:tx,y:ty,t:0,big:1});}}}
  g.save();g.globalCompositeOperation='lighter';for(const h of PV.hits){h.t+=dt;const u=h.t/.32;if(u>1){h.dead=1;continue;}const r=(h.big?34:16)*(.35+.65*ease(u));g.globalAlpha=.9*(1-u);g.drawImage(SP.ring,h.x-r,h.y-r,r*2,r*2);if(u<.4){g.globalAlpha=1-u/.4;g.drawImage(SP.spk,h.x-r*.6,h.y-r*.6,r*1.2,r*1.2);}}g.restore();PV.hits=PV.hits.filter(h=>!h.dead).slice(-10);}
 // gắn nút ▶ BẮN THỬ: Túi đồ (hàng Tàu con / Tên lửa) + Bách khoa (chi tiết Trang bị Hợp Thể loại Tàu con / Tên lửa)
 function pvBtn(host,kind,v){if(host.querySelector(':scope>.pv49b'))return;const b=document.createElement('button');b.type='button';b.className='pv49b';b.innerHTML='▶ BẮN THỬ';b.addEventListener('click',e=>{e.stopPropagation();e.preventDefault();pvOpen(kind,v);},true);host.appendChild(b);}
 function tickPV(){if(!ON('T49PV')||play())return;
  document.querySelectorAll('#k307 .k307-ic').forEach(ic=>{const lk=ic.querySelector('.u1lk');if(!lk||lk.dataset.k!=='g')return;const it=itemOf(lk.dataset.id);if(!it||(it.kind!=='sidearm'&&it.kind!=='missiles'))return;pvBtn(ic,it.kind,it.variant);});
  const dt=document.querySelector('.cx7:not([hidden]) .cx7-dt');if(dt){const sel=document.querySelector('.cx7 .cx7-c.sel');const k=sel&&sel.dataset.cx7||'';if(k[0]==='x'){const id=k.slice(1);let d=null;try{d=Gear44.defs().find(x=>x.id===id);}catch{}if(d&&(d.kind==='sidearm'||d.kind==='missiles'))pvBtn(dt,d.kind,id);}}}

 // ================= 7 · TRẬN: nền vũ trụ Vô tận (parallax 3 lớp) =================
 const BG={y0:0,y1:0,y2:0,k:1,par:undefined,parOff:0};
 const endless=()=>{try{return ON('T49BG')&&SP.ok&&gameMode==='endless';}catch{return false;}};
 function layer(im,y,a,op){const h=Math.round(im.height*W/im.width);const o=((y%h)+h)%h;ctx.globalAlpha=a;ctx.globalCompositeOperation=op;for(let yy=o-h;yy<H;yy+=h)ctx.drawImage(im,0,yy,W,h);}
 function spaceDraw(dt,still){if(!(dt>0)||dt>.1)dt=.016;const tk=(window.__blitz24||window.__odwSp)?2.4:1;BG.k+=(tk-BG.k)*Math.min(1,dt*(tk>BG.k?6:2.5));
  if(!still){BG.y0+=dt*9*BG.k;BG.y1+=dt*40*BG.k;BG.y2+=dt*165*BG.k;}
  ctx.save();try{layer(SP.neb,BG.y0,1,'source-over');layer(SP.far,BG.y1,1,'lighter');layer(SP.near,BG.y2,lite()?.45:.8,'lighter');}catch{}ctx.restore();CNT.bgN++;}
 function hookBg(){const P=window.PKC26S;if(!P||P.__t49)return;const od=P.draw,of=P.full;
  P.draw=function(dt,still){const e=endless();if(e){if(!BG.parOff){BG.par=window.PAR26;window.PAR26=false;BG.parOff=1;}/* hạt tiền cảnh theo vùng địa hình (tàn lửa / tuyết) không hợp nền vũ trụ */spaceDraw(dt,still);return true;}
   if(BG.parOff){window.PAR26=BG.par;BG.parOff=0;}return od.apply(this,arguments);};
  P.full=function(){if(endless())return true;return of.apply(this,arguments);};P.__t49=1;}

 // ================= 8 · TRẬN: nháy sáng khi trúng + tia lửa (Object Pool) =================
 const SPK=Array.from({length:72},()=>({on:0,x:0,y:0,vx:0,vy:0,t:0,L:.2,s:1,k:0}));
 function spark(x,y,n,up){for(let i=0;i<n;i++){const p=SPK.find(q=>!q.on);if(!p)return;const a=(up?-Math.PI/2:R()*TAU)+(R()-.5)*1.9,v=90+R()*190;p.on=1;p.x=x;p.y=y;p.vx=Math.cos(a)*v;p.vy=Math.sin(a)*v;p.t=0;p.L=.16+R()*.14;p.s=.7+R()*.6;p.k=R()<.5?1:0;CNT.spk++;}}
 function hookHit(){try{if(typeof Feedback31==='undefined'||!Feedback31.damage||Feedback31.damage.__t49)return;const od=Feedback31.damage;
  const f=function(t2,d,src){const r=od.apply(this,arguments);try{if(ON('T49HIT')&&play()&&t2&&typeof t2==='object'&&t2.x!=null){const n=now();let isB=false;try{isB=t2===boss||!!t2.bossPart;}catch{}if(!isB)t2.__h49=n;
     if(n-(t2.__s49||0)>(isB?.11:.07)){t2.__s49=n;const sz=isB?60:(t2.large?40:28);/* T50: đúng điểm chạm = vị trí viên đạn (nếu có, trong vòng thân mục tiêu) */const ex=src&&typeof src==='object'&&src.x!=null&&window.T50!==false&&Math.abs(src.x-t2.x)<sz*1.6&&Math.abs(src.y-t2.y)<sz*1.6;spark(ex?src.x:t2.x+(R()-.5)*sz*.6,ex?src.y:t2.y+sz*.35,lite()?2:(isB?3:4),true);}}}catch{}return r;};
  for(const k of Object.keys(od))f[k]=od[k];f.__t49=1;Feedback31.damage=f;}catch{}}
 function hookEnemy(){try{if(typeof EnemyFleet==='undefined'||!EnemyFleet.drawEnemy||EnemyFleet.drawEnemy.__t49)return;const od=EnemyFleet.drawEnemy;
  const f=function(e){if(!ON('T49HIT')||!e||!e.__h49||now()-e.__h49>.05)return od.apply(this,arguments);
   /* 2–3 khung đầu sau khi trúng: vẽ lại chính sprite đó chế độ cộng sáng (không filter, không canvas mới) → quái nháy trắng sáng */
   const c=ctx,di=c.drawImage;let dep=0;c.drawImage=function(){di.apply(c,arguments);if(dep||arguments.length<5)return;dep=1;const op=c.globalCompositeOperation,al=c.globalAlpha;c.globalCompositeOperation='lighter';c.globalAlpha=Math.min(1,al*.95);di.apply(c,arguments);c.globalCompositeOperation=op;c.globalAlpha=al;dep=0;};
   CNT.hitF++;try{return od.apply(this,arguments);}finally{c.drawImage=di;}};
  for(const k of Object.keys(od))f[k]=od[k];f.__t49=1;EnemyFleet.drawEnemy=f;}catch{}}

 // ================= 9 · TRẬN: tinh thể văng + hút về tàu, nhãn X2..X5 =================
 const GEM=Array.from({length:84},()=>({on:0,x:0,y:0,vx:0,vy:0,t:0,c:0,s:1}));const XP=Array.from({length:4},()=>({on:0,x:0,y:0,t:0,n:2}));let lastX=-9;
 /* T53: tinh thể = 3 sprite GPT 135746 (xanh dương / lục / vàng cam, 'source-over'), màu ngẫu nhiên, văng vòng cung nhẹ rồi hút xoáy về tàu. Tắt: window.T53GEM=false */
 const GI53=[];function gim53(i){if(window.T53===false||window.T53GEM===false)return null;let m=GI53[i];if(m===undefined){const u=(window.T53_IMG||{})['gem_'+'bgy'[i]];if(!u)return null;m=GI53[i]=new Image();m.src=u;}return m&&m.complete&&m.naturalWidth?m:null;}
 function gems(e){const big=!!(e.large||e.elite||e.type===4),n=lite()?(big?3:2):(big?7:4);for(let i=0;i<n;i++){const p=GEM.find(q=>!q.on);if(!p)break;const a=-Math.PI/2+(R()-.5)*2.6,v=120+R()*170;p.on=1;p.x=e.x;p.y=e.y;p.vx=Math.cos(a)*v;p.vy=Math.sin(a)*v;p.t=0;p.c=gim53(0)?(R()*3|0):(big?(R()<.5?2:1):(R()<.8?0:1));p.s=.75+R()*.4;CNT.gem++;}
  let m=1;try{m=multiplier()|0;}catch{}const n2=now();if(m>=2&&n2-lastX>.85&&!(window.__surgeS25>0)&&XP.every(q=>!q.on)){/* Xung Kích đã có nhãn X của v24c → nhường; ≤ 1 nhãn mỗi lúc */const x=XP.find(q=>!q.on);if(x){lastX=n2;x.on=1;x.x=e.x;x.y=e.y-10;x.t=0;x.n=Math.min(5,m);CNT.xpop++;}}}
 function hookKill(){if(typeof window.kill!=='function'||window.kill.__t49)return;const ok=window.kill;const f=function(e){const was=!!(e&&e.dead);const r=ok.apply(this,arguments);try{if(ON('T49GEM')&&play()&&e&&!was&&e.dead&&!e.rescue28&&!e.meteor&&e.x!=null)gems(e);}catch{}return r;};f.__t49=1;window.kill=f;try{kill=f;}catch{}}

 // ================= 10 · TRẬN: bom = cầu năng lượng nở từ tâm màn =================
 const BM={last:null,t:-9};

 // ================= lớp vẽ chung (sau VisualFX.draw) =================
 function fxLayer(){if(!play())return;const g=ctx,n=now(),dt=Math.min(.034,Math.max(0,n-(fxLayer.t||n)));fxLayer.t=n;
  // bom
  try{if(ON('T49BOMB')){const b=bombs|0;if(BM.last!=null&&b<BM.last){BM.t=n;CNT.bomb++;}BM.last=b;}}catch{}
  g.save();g.globalCompositeOperation='lighter';
  {const u=(n-BM.t)/.6;if(u>=0&&u<1){const cx=W/2,cy=H/2,Rm=Math.hypot(W,H)*.62,r=Rm*ease(u);g.globalAlpha=Math.pow(1-u,.7)*.95;g.drawImage(SP.sph,cx-r,cy-r,r*2,r*2);g.globalAlpha=1-u;const r2=r*1.04;g.drawImage(SP.ring,cx-r2,cy-r2,r2*2,r2*2);if(u<.15){g.globalAlpha=.6*(1-u/.15);g.fillStyle='#e8fbff';g.fillRect(0,0,W,H);}}}
  // tia lửa trúng
  for(const p of SPK){if(!p.on)continue;p.t+=dt;if(p.t>=p.L){p.on=0;continue;}p.vy+=260*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;const u=p.t/p.L;g.globalAlpha=1-u;
   if(p.k){g.save();g.translate(p.x,p.y);g.rotate(Math.atan2(p.vy,p.vx)-Math.PI/2);g.drawImage(SP.str,-2*p.s,-14*p.s,4*p.s,14*p.s);g.restore();}else{const r=7*p.s*(1-u*.5);g.drawImage(SP.spk,p.x-r,p.y-r,r*2,r*2);}}
  // tinh thể: văng 0,22 s rồi hút về tàu
  let px=W/2,py=H*.8;try{px=player.x;py=player.y;}catch{}g.globalCompositeOperation='source-over';
  for(const p of GEM){if(!p.on)continue;p.t+=dt;if(p.t<.22){p.vx*=1-dt*3;p.vy=p.vy*(1-dt*3)+200*dt;if(window.T53!==false&&window.T53GEM!==false){const cv=(p.vx>0?-1:1)*90*dt;p.vy+=cv;}}else{const dx=px-p.x,dy=py-p.y,d=Math.hypot(dx,dy)||1,sp=Math.min(1100,260+p.t*1500);p.vx+=(dx/d*sp-p.vx)*Math.min(1,dt*9);p.vy+=(dy/d*sp-p.vy)*Math.min(1,dt*9);if(window.T53!==false&&window.T53GEM!==false){const sw=Math.min(520,d*3.2)*dt*9;p.vx+=(-dy/d)*sw*.35;p.vy+=(dx/d)*sw*.35;}if(d<16||p.t>2.2){p.on=0;CNT.gemIn++;continue;}}
   p.x+=p.vx*dt;p.y+=p.vy*dt;const g53=gim53(p.c|0),im=g53||SP.gem[p.c],h=(g53?19:15)*p.s,w=g53?h*g53.naturalWidth/g53.naturalHeight:13*p.s;g.globalAlpha=1;g.drawImage(im,p.x-w/2,p.y-h/2,w,h);}
  // nhãn X2..X5 nảy nhẹ
  for(const x of XP){if(!x.on)continue;x.t+=dt;const u=x.t/.7;if(u>=1){x.on=0;continue;}const sp=SP.x[x.n],s=u<.16?.55+.65*(u/.16):1.2-.2*Math.min(1,(u-.16)/.18),w=sp.width*.5*s,h=sp.height*.5*s;g.globalAlpha=u<.7?1:1-(u-.7)/.3;g.drawImage(sp,x.x-w/2,x.y-26-u*26-h/2,w,h);}
  g.restore();}

 // ================= 11 · API cho v24c (báo laser) / v24e (băng WARNING) =================
 function laser(g,b,rem,t){if(!ON('T49LAS'))return false;CNT.las++;const bl=(Math.sin(t*TAU*7)>0)?1:.4,y0=Math.max(0,b.y||0);g.save();g.globalCompositeOperation='source-over';
  g.globalAlpha=.9;g.fillStyle='#ff2a2a';g.fillRect(b.x-.8,y0,1.6,H-y0);g.globalCompositeOperation='lighter';g.globalAlpha=.28*bl;g.fillRect(b.x-3.5,y0,7,H-y0);
  const top=window.HUDT26C&&HUDT26C.on()?Math.round(HUDT26C.y(3,1))+6:118,s=.85+.15*bl;g.globalCompositeOperation='source-over';if(window.T53!==false&&window.T53LAS!==false&&SP.tri){/* T53: biển ! nhấp nháy ở mép trên, nối xuống đường chỉ đỏ */const sw=50*s,sh=sw*58/64,ty=top;if(y0>ty+sh){g.globalAlpha=.55+.3*bl;g.fillStyle='#ff2a2a';g.fillRect(b.x-1,ty+sh-2,2,y0-ty-sh+2);}g.globalAlpha=.55+.45*bl;g.drawImage(SP.tri,b.x-sw/2,ty,sw,sh);g.globalCompositeOperation='lighter';g.globalAlpha=.35*bl;g.drawImage(SP.tri,b.x-sw/2,ty,sw,sh);g.restore();return true;}
  g.globalAlpha=.65+.35*bl;g.drawImage(SP.bang,b.x-20*s,top,40*s,48*s);g.restore();return true;}
 function band(g,xin,y0,Wd,bh,u,name){if(!ON('T49WARN'))return false;CNT.band++;const s=bh/64,bw=SP.band.width*s,P2=34*s,off=(u*150)%P2;g.save();g.globalCompositeOperation='source-over';g.globalAlpha=1;g.beginPath();g.rect(xin,y0,Wd,bh);g.clip();
  g.drawImage(SP.band,xin-off,y0,bw,bh);if(xin-off+bw<xin+Wd)g.drawImage(SP.band,xin-off+bw-2,y0,bw,bh);g.restore();
  g.save();g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const fs=Math.min(26,Math.round(bh*.66));g.font="900 "+fs+"px 'Be Vietnam Pro',Neo,sans-serif";const T1='⚠ WARNING ⚠';g.lineWidth=5;g.strokeStyle='#2a0006';g.strokeText(T1,xin+Wd/2,y0+bh/2+1,999);g.fillStyle='#fff3e0';g.fillText(T1,xin+Wd/2,y0+bh/2+1,999);
  if(name){g.font="800 12px 'Be Vietnam Pro',Neo,sans-serif";g.lineWidth=4;g.strokeText(name,xin+Wd/2,y0+bh+11,999);g.fillStyle='#ffd24d';g.fillText(name,xin+Wd/2,y0+bh+11,999);}g.restore();return true;}

 // ================= 12 · HUD: tiến độ sóng = vạch dọc mảnh mép phải =================
 let wvE=null,wvL=-1,wvT=0;
 function tickWave(){const m=md(),on=ON('T49WAVE')&&(m==='play'||m==='pause')&&H5.classList.contains('hud26b');H5.classList.toggle('t49w',on);
  if(!on){if(wvE&&!wvE.hidden)wvE.hidden=true;return;}
  if(!wvE){wvE=document.createElement('div');wvE.id='wv49';wvE.setAttribute('aria-hidden','true');wvE.innerHTML='<i></i><b></b>';}
  const host=(document.getElementById('wv26')||{}).parentNode||document.fullscreenElement||document.body;if(wvE.parentNode!==host)host.appendChild(wvE);if(wvE.hidden)wvE.hidden=false;
  let w=0,wt=0,end=false;try{end=gameMode==='endless';}catch{}try{if(end)w=Waves30.state().wave|0;else{wt=Waves30.total()|0;w=Math.min(wt,(endlessWave|0)+1);}}catch{}
  const fr=wt?Math.min(1,w/wt):((w%10)||(w?10:0))/10,txt=wt?Math.min(w,wt)+'/'+wt:'S'+Math.max(1,w),n=performance.now();if(w!==wvL){wvL=w;wvT=n+1500;CNT.wave++;}
  const i=wvE.firstChild,b=wvE.lastChild,tf='scaleY('+fr.toFixed(3)+')';if(i.style.transform!==tf)i.style.transform=tf;if(b.textContent!==txt)b.textContent=txt;wvE.classList.toggle('nw',n<wvT);}

 // ================= 13 · tên lửa chưa có quỹ đạo riêng → phóng chếch nhẹ rồi uốn cong lao vào mục tiêu =================
 function misQ(){try{if(!ON('T49MIS')||!window.TB309||!TB309.QG)return false;const Q=TB309.QG;let n=0;for(const s of SETS()){for(const v of ((s.normal||{}).missiles||[]))if(!Q[v]){Q[v]='arc';n++;}const q=(s.sss||{}).missiles;if(q&&!Q[q]){Q[q]='arc';n++;}}CNT.misQ+=n;return true;}catch{return false;}}

 // ================= khởi động & nhịp =================
 if(ON('T49GEM')&&window.CMB24E==null)window.CMB24E=false;/* nhãn combo ×N,N của v24e trùng nhãn X2..X5 → nhường */
 if(ON('T49BOMB')&&window.BOMB24D==null)window.BOMB24D=false;/* bom cũ (mặt trời ở tàu) → cầu năng lượng từ tâm màn */
 try{FXHOOK26C(fxLayer,'t49');}catch{}
 let misOk=false;
 function hooks(){hookLobby();hookBg();hookHit();hookEnemy();hookKill();if(!misOk)misOk=misQ();}
 hooks();setInterval(()=>{try{cls();hooks();}catch{}},1000);
 setInterval(()=>{try{tickWave();}catch{}},250);
 setInterval(()=>{if(play()||document.hidden)return;try{tickRank();}catch{}try{tickTone();}catch{}try{tickKho();}catch{}try{tickPV();}catch{}},450);
 window.T49API={pv:PV,bm:BM,on:ON,laser,band,podShot,pvOpen,pvClose,hangVar,hangCraft,SP,cnt:()=>Object.assign({},CNT),bg:()=>Object.assign({},BG),spaceDraw};
})();
