'use strict';
// V2.4-E · HỢP THỂ · CHỮ KÝ 7 CHIẾN THẦN · CUT-IN · CẢNH BÁO CHIẾN TRƯỜNG · NGHI THỨC TIẾN HÓA
//  CHỈ HÌNH: 0 đổi DPS / hitbox / kinh tế / tỉ lệ rơi / điểm Vô tận. Chỉ bọc kill / Combat26.breakWing / Bosses28.drawBeam / SuperGame.drawShip
//  để VẼ (gọi hàm gốc trước, trả nguyên giá trị). Mọi sprite dựng lúc tải → 0 canvas mới trong trận; 0 shadowBlur / filter / backdrop-filter.
//  Luật đọc vị: hiệu ứng diện rộng (pháp trận, sóng xung kích, vòm năng lượng, tuyệt kỹ E, hào quang) sáng ở viền nét, LÒNG alpha ≤ 0,35.
//  Ảnh: window.V24E_IMG (src/v24eimg 4 webp ≈ 64 KB): fx_fusion_circle · fx_fusion_cross · fx_mecha_shockwave · fx_reactor_core (vẽ 'lighter').
//  Tắt: window.V24E=false · riêng HT24E (Hợp Thể) · LBL24E (nhãn trạng thái) · SIG24E (chữ ký Bạo Tẩu) · CUT24E (cut-in) · E24E (tuyệt kỹ E)
//   · BW24E (băng cảnh báo boss) · RAD24E (vòng radar ⚠) · CMB24E (nhãn combo) · EVO24E (nghi thức tiến hóa).
(()=>{
 const on=k=>window.V24E!==false&&window.V24!==false&&(!k||window[k]!==false);
 const T=()=>window.__v24eNow!=null?window.__v24eNow:performance.now()/1000/* __v24eNow: đóng băng đồng hồ hiệu ứng để chụp */,TAU=Math.PI*2,clamp=(v,a,b)=>v<a?a:v>b?b:v,ease=u=>1-Math.pow(1-clamp(u,0,1),3);
 const IMG={};const im=k=>{if(IMG[k])return IMG[k];const s=window.V24E_IMG&&V24E_IMG[k];if(!s)return null;const i=new Image();i.src=s;IMG[k]=i;return i;};
 const ok=i=>i&&(i.tagName==='CANVAS'||(i.complete&&i.naturalWidth>0));
 const NAMES=['fx_fusion_circle','fx_fusion_cross','fx_mecha_shockwave','fx_reactor_core'];NAMES.forEach(im);
 const lite=()=>{try{return VisualFX.reduced()||window.__L42;}catch{return false;}};
 const play=()=>{try{return mode==='play';}catch{return false;}};
 const shown=()=>{try{return mode==='play'||mode==='pause';}catch{return false;}};
 const robOn=()=>{try{return !!(activeRobot&&activeRobot.super&&superTime>0);}catch{return false;}};
 const ctIdx=()=>{try{return SSSGame.indexFor(activeRobot)|0;}catch{return 0;}};
 const TEAL='#2dd4bf',WARN='#ff5a2a',GOLD='#ffd24d';
 const CTC=['#ff6ab8','#a78bfa','#fbbf24','#e879f9','#7dd3fc','#ff6a3a','#f0abfc','#18e0ff'];/* CT1 hồng · CT2 tím hố đen · CT3 vàng plasma · CT4 tím điện · CT5 băng · CT6 lửa · CT7 lăng kính */
 const VKC={hunter:'#ff5252',web:'#ff5252',fortress:'#00e676',world:'#00e5ff'};/* màu hệ VKTT (vktt307: TẤN CÔNG / PHÒNG THỦ / ĐA DỤNG) */
 let NCV=0;const CNT={};const cnt=k=>{CNT[k]=(CNT[k]||0)+1;};
 const hex=(c,a)=>{const n=parseInt(c.slice(1),16);return 'rgba('+(n>>16&255)+','+(n>>8&255)+','+(n&255)+','+a+')';};
 const mk=(w,h,fn)=>{NCV++;const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);return c;};
 // ---------- sprite dựng lúc tải (KHÔNG BAO GIỜ dựng trong trận) ----------
 const TN={};let READY=false;
 function tintOf(k,col,side){const key=k+col+(side||'');if(TN[key])return TN[key];const i=im(k);if(!ok(i))return null;const w=side||i.naturalWidth,h=side||i.naturalHeight;
  return TN[key]=mk(w,h,(g)=>{g.drawImage(i,0,0,w,h);g.globalCompositeOperation='source-atop';g.globalAlpha=.72;g.fillStyle=col;g.fillRect(0,0,w,h);g.globalCompositeOperation='lighter';g.globalAlpha=.42;g.drawImage(i,0,0,w,h);});}
 const tint=(k,col,side)=>{const key=k+col+(side||'');if(TN[key])return TN[key];if(play())return im(k);return tintOf(k,col,side)||im(k);};/* trong trận chỉ đọc bộ đệm; thiếu → ảnh gốc (không dựng) */
 const SP={};
 /* V2.6-A: cặp màu 7 Bộ (chính / phụ) — v26a đặt window.__v26fc=[chính,phụ] khi Bộ Chiến Thần 4/4 → pháp trận / chữ thập / sóng / vòm nhuộm theo Bộ (bản nhuộm dựng sẵn lúc tải) */
 const SETC=[['#e879f9','#f5f3ff'],['#f5b942','#2dd4bf'],['#ffb020','#ff4d2e'],['#8b5cf6','#f472b6'],['#38bdf8','#fb923c'],['#ef233c','#a3e635'],['#c4b5fd','#67e8f9']];
 const FC=()=>{const v=window.V26!==false&&window.__v26fc;return v&&v[0]?v:null;};
 function buildSprites(){
  // vòm năng lượng: lòng alpha ≤ 0,30, viền sáng
  const domeOf=C0=>mk(256,256,g=>{const r=g.createRadialGradient(128,128,0,128,128,124);r.addColorStop(0,hex(C0,.04));r.addColorStop(.72,hex(C0,.12));r.addColorStop(.93,hex(C0,.26));r.addColorStop(.975,hex('#d9fffa',.95));r.addColorStop(1,hex(C0,0));g.fillStyle=r;g.fillRect(0,0,256,256);
   g.strokeStyle=hex('#e6fffb',.9);g.lineWidth=2;g.beginPath();g.arc(128,128,121,0,TAU);g.stroke();});
  SP.dome=domeOf(TEAL);SP.domes={};for(const p of SETC)SP.domes[p[0]]=domeOf(p[0]);
  SP.streak=mk(24,128,g=>{const r=g.createLinearGradient(0,0,0,128);r.addColorStop(0,hex(TEAL,0));r.addColorStop(.75,hex(TEAL,.85));r.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=r;g.beginPath();g.moveTo(12,0);g.lineTo(18,118);g.lineTo(12,128);g.lineTo(6,118);g.closePath();g.fill();});
  SP.ringO=mk(64,64,g=>{g.strokeStyle=hex(WARN,.95);g.lineWidth=3;g.beginPath();g.arc(32,32,28,0,TAU);g.stroke();g.strokeStyle='rgba(255,230,200,.8)';g.lineWidth=1;g.beginPath();g.arc(32,32,28,0,TAU);g.stroke();});
  // băng cảnh báo boss: đỏ bán trong suốt + sọc chéo đen + 2 viền sáng
  SP.band=mk(480,80,g=>{g.fillStyle='rgba(190,16,30,.52)';g.fillRect(0,8,480,64);g.save();g.beginPath();g.rect(0,8,480,64);g.clip();g.fillStyle='rgba(0,0,0,.5)';for(let x=-80;x<560;x+=34){g.beginPath();g.moveTo(x,8);g.lineTo(x+16,8);g.lineTo(x-48,72);g.lineTo(x-64,72);g.closePath();g.fill();}g.restore();
   g.fillStyle='rgba(255,70,80,.95)';g.fillRect(0,4,480,4);g.fillRect(0,72,480,4);g.fillStyle='rgba(255,220,220,.9)';g.fillRect(0,5,480,1);g.fillRect(0,73,480,1);});
  SP.edge=mk(40,256,g=>{const r=g.createLinearGradient(0,0,40,0);r.addColorStop(0,'rgba(255,40,50,.75)');r.addColorStop(1,'rgba(255,40,50,0)');g.fillStyle=r;g.fillRect(0,0,40,256);});
  SP.col=mk(32,256,g=>{const r=g.createLinearGradient(0,0,32,0);r.addColorStop(0,hex(CTC[2],0));r.addColorStop(.18,'rgba(255,214,120,1)');r.addColorStop(.3,hex('#ff9a2e',.3));r.addColorStop(.7,hex('#ff9a2e',.3));r.addColorStop(.82,'rgba(255,214,120,1)');r.addColorStop(1,hex(CTC[2],0));g.fillStyle=r;g.fillRect(0,0,32,256);
   const v=g.createLinearGradient(0,0,0,256);v.addColorStop(0,'rgba(0,0,0,1)');v.addColorStop(.3,'rgba(0,0,0,0)');g.globalCompositeOperation='destination-out';g.fillStyle=v;g.fillRect(0,0,32,256);});
  SP.fwave=mk(220,90,g=>{/* CT6: sóng lửa lưỡi liềm mảnh — lòng rỗng, viền đỏ cam + lõi vàng trắng */g.lineCap='round';for(const [w,c] of [[9,hex('#ff3d1f',.75)],[5,hex('#ff9a2e',.95)],[2,'rgba(255,246,214,1)']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.arc(110,210,190,Math.PI*1.25,Math.PI*1.75);g.stroke();}});
  SP.orb=mk(48,48,g=>{const r=g.createRadialGradient(24,24,0,24,24,24);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.28,'rgba(255,236,170,1)');r.addColorStop(.5,hex('#ff8a1e',.95));r.addColorStop(.75,hex('#ff5a1a',.45));r.addColorStop(1,hex('#ff5a1a',0));g.fillStyle=r;g.fillRect(0,0,48,48);});
  SP.cres=mk(200,90,g=>{g.lineCap='round';for(const [w,c] of [[15,hex(CTC[4],.7)],[6,'rgba(245,253,255,1)']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.arc(100,190,170,Math.PI*1.22,Math.PI*1.78);g.stroke();}});
  SP.lance=mk(16,200,g=>{const r=g.createLinearGradient(0,0,0,200);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.12,hex('#ffb07a',.95));r.addColorStop(1,hex(CTC[5],0));g.fillStyle=r;g.beginPath();g.moveTo(8,0);g.lineTo(13,30);g.lineTo(9,200);g.lineTo(7,200);g.lineTo(3,30);g.closePath();g.fill();});
  SP.mist=mk(48,48,g=>{const r=g.createRadialGradient(24,24,0,24,24,24);r.addColorStop(0,'rgba(220,245,255,.35)');r.addColorStop(1,'rgba(220,245,255,0)');g.fillStyle=r;g.fillRect(0,0,48,48);});
  SP.dot={};for(const c of CTC.concat([TEAL,GOLD,'#ffffff']))SP.dot[c]=mk(16,16,g=>{const r=g.createRadialGradient(8,8,0,8,8,8);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.35,hex(c,.9));r.addColorStop(1,hex(c,0));g.fillStyle=r;g.fillRect(0,0,16,16);});
  SP.lbl={};for(const [k,t,c1,c2] of [['bt',(window.T53!==false&&window.T53TXT!==false)?'SIÊU BẠO TẨU':'BẠO TẨU','#ffd24d','#5a1e00'],['max','VŨ KHÍ MAX','#ffe066','#4a2a00'],['ht','HỢP THỂ BẠO TẨU','#8ff7ea','#04312c'],['gt','GIẢI THỂ','#cfe8ff','#0b1f3a']])
   SP.lbl[k]=mk(300,44,g=>{g.textAlign='center';g.textBaseline='middle';g.font="900 19px 'Be Vietnam Pro',Neo,sans-serif";g.lineJoin='round';g.lineWidth=7;g.strokeStyle='#05070d';g.strokeText(t,150,22);g.lineWidth=4;g.strokeStyle=c2;g.strokeText(t,150,22);g.fillStyle=c1;g.fillText(t,150,22);});
 }
 function prebuild(){if(!NAMES.every(k=>ok(im(k))))return false;
  try{buildSprites();
   tintOf('fx_fusion_circle',TEAL);tintOf('fx_fusion_cross',TEAL);for(const p of SETC){tintOf('fx_fusion_circle',p[0]);tintOf('fx_fusion_cross',p[1]);tintOf('fx_mecha_shockwave',p[0]);}tintOf('fx_mecha_shockwave',TEAL);tintOf('fx_mecha_shockwave',CTC[1]);tintOf('fx_mecha_shockwave',CTC[4]);
   for(const c of new Set(Object.values(VKC))){tintOf('fx_fusion_cross',c);tintOf('fx_mecha_shockwave',c);}
   for(const c of CTC){tintOf('fx_reactor_core',c,96);tintOf('fx_fusion_cross',c,96);}tintOf('fx_fusion_cross','#fde68a',96);
   const SC=window.SHIP309COL||{};for(let i=0;i<NCRAFT;i++)tintOf('fx_reactor_core',SC[i]||SC[String(i)]||'#7dd3fc',96);tintOf('fx_reactor_core',TEAL,96);
   READY=true;}catch(e){window.__v24eErr=String(e);}return READY;}
 (function pre(){if(!prebuild())setTimeout(pre,300);})();
 // ---------- trạng thái / sự kiện ----------
 const S={fx:[],lbl:[],ht:{t0:-9,i:0,end:-9,was:false},sup:false,pw:0,pend:false,bw:-9,bwName:'',ch:0,chArm:false,sk:null,cut:null,lastCmb:0};
 function label(k){const n=T();S.lbl=S.lbl.filter(q=>n-q.t<.7);if(S.lbl.some(q=>q.k===k&&n-q.t<.3))return;S.lbl.push({k,t:n});cnt('lbl_'+k);}
 function fx(k,o){if(S.fx.length>40)S.fx.shift();S.fx.push(Object.assign({k,t:T()},o));cnt(k);}
 function shake(a,d){try{if(typeof L6309!=='undefined'&&L6309.kick)L6309.kick(a,d);}catch{}}
 function pilotId(){try{return (Pilot67.state().team||[])[0]|0;}catch{return 0;}}
 const PIM={};function pilotImg(id){if(PIM[id])return PIM[id];const A=typeof PILOT_ASSETS!=='undefined'?PILOT_ASSETS:{},s=A['p'+id]||A['p'+(id-1)]||A.p1;if(!s)return null;const i=new Image();i.src=s;return PIM[id]=i;}
 function pilotName(id){try{const p=PILOTS67.find(q=>q.id===id);return p?String(p.name||p.nm||'').toUpperCase():'';}catch{return '';}}
 function cutIn(txt){if(!on('CUT24E'))return;const id=pilotId();S.cut={t:T(),id,txt,nm:pilotName(id)};pilotImg(id);cnt('cut');}
 function bossName(){try{const el=document.getElementById('bossname');if(typeof boss!=='undefined'&&boss&&!boss.dead&&el&&el.textContent)return el.textContent.replace(/^BOSS (LỚN|NHỎ) · /,'');}catch{}
  try{const M=Boss82.META,NM=Boss82.NM;let camp=false,dun=false;try{camp=gameMode==='campaign';dun=Dungeons.active();}catch{}if(camp&&!dun&&M[level|0])return NM[M[level|0].id]||'';
   const O=Boss82.ORDER;let k=dun?(Dungeons.bossIndex()|0):camp?Math.round((level|0)/20):Math.floor((level|0)/10);const o=O[((k%O.length)+O.length)%O.length];return o&&NM[o.id]||'';}catch{return '';}}
 function bossLv(){try{return gameMode==='endless'?'ĐỢT '+(level|0):'ẢI '+(level|0);}catch{return '';}}
 function poll(){const n=T(),rb=robOn();
  // Hợp Thể / Giải thể
  if(rb&&!S.ht.was&&on('HT24E')){S.ht.t0=n;S.ht.i=ctIdx();S.ht.lock=false;label('ht');cutIn('HỢP THỂ');cnt('ht');}
  if(!rb&&S.ht.was){S.ht.end=n;label('gt');cnt('gt');}
  S.ht.was=rb;
  if(rb&&!S.ht.lock&&n-S.ht.t0>=.72){S.ht.lock=true;shake(3,.12);cnt('lock');}
  // Bạo Tẩu chiến cơ
  let sp=false;try{sp=superTime>0;}catch{}if(sp&&!S.sup&&!rb)label('bt');S.sup=sp;
  // cấp vũ khí trong trận
  let pw=0;try{pw=power|0;}catch{}if(S.pw&&pw>S.pw){if(!rb)fx('lvx',{});if(pw>=5)label('max');}S.pw=pw;
  // cảnh báo boss
  let pd=false;try{pd=!!Feedback31.state().pending;}catch{}if(pd&&!S.pend&&on('BW24E')){const A26=window.V26!==false&&window.ARR26!==false;S.arr=A26?n:-9;S.bw=n+(A26?(window.V30BOSS===false?.4:.6):0);/* V3.0-A: 0,6 s mũi tên VVV + 1,6 s băng = 2,2 s */S.bwName=bossName();cnt('bw');if(A26)cnt('arr');}S.pend=pd;
  try{document.documentElement.classList.toggle('v24ebw',on('BW24E')&&n-S.bw<1.7);}catch{}
  // tuyệt kỹ E VKTT (đọc mức sạc: ≥ 1 rồi rơi về thấp = vừa dùng)
  let ch=0;try{ch=Ult72.charge()||0;}catch{}if(ch>=.99)S.chArm=true;else if(S.chArm&&ch<.5){S.chArm=false;if(on('E24E')){let id='hunter';try{id=Ult72.mainW()||id;}catch{}fx('eult',{col:VKC[id]||TEAL});shake(3,.12);}}
  // kỹ năng phi công
  let sk=null;try{sk=Combat26.state().skill;}catch{}const sl=sk&&sk.left>0?sk.left:0;if(sl>0&&(!S.sk||sl>S.sk+.5))cutIn(String(sk.name||sk.label||'KỸ NĂNG PHI CÔNG').toUpperCase());S.sk=sl||null;}
 // ---------- vẽ (lớp sau VisualFX.draw) ----------
 const add=(g,a)=>{g.globalCompositeOperation='lighter';g.globalAlpha=clamp(a,0,1);};
 function spr(g,i,x,y,s,rot){if(!i)return;const w=s,h=s*(i.height||i.naturalHeight)/(i.width||i.naturalWidth);if(rot){g.save();g.translate(x,y);g.rotate(rot);g.drawImage(i,-w/2,-h/2,w,h);g.restore();}else g.drawImage(i,x-w/2,y-h/2,w,h);}
 function drawHT(g,x,y,u,Wd){/* chuỗi Hợp Thể trong trận; u = giây từ lúc biến hình */const lt=lite();
  const fc=FC(),C=tint('fx_fusion_circle',fc?fc[0]:TEAL),X=tint('fx_fusion_cross',fc?fc[1]:TEAL),SW=tint('fx_mecha_shockwave',fc?fc[0]:TEAL),DM=(fc&&SP.domes&&SP.domes[fc[0]])||SP.dome;
  if(u<.72){const v=clamp(u/.68,0,1),vv=v*v;/* 2 vệt chiến cơ hội tụ (nhanh dần) + pháp trận xoay */add(g,.95*(u<.06?u/.06:1));
   for(const sd of [-1,1]){const sx=x+sd*Wd*.5*(1-vv),sy=y+150*(1-vv);spr(g,SP.streak,sx,sy,40,Math.atan2(x-sx,-(y-sy))||sd*.6);}
   /* V2.6-C: pháp trận / chữ thập / sóng / vòm gọn + trong suốt (α ≤ 0,30), vòm 0,30 W (trước 0,55 W ≈ 60 % màn, lòng tối che robot) */add(g,.3*Math.min(1,u/.2));spr(g,C,x,y,220+30*v,u*3.2);cnt('htc');}
  else{const w=u-.72;
   if(w<.3){add(g,.3*(1-w/.3));spr(g,X,x,y,80+180*ease(w/.3),.12*w);}
   if(w<.45){const v=ease(w/.45);add(g,.3*(1-v));spr(g,SW,x,y,120+(lt?240:300)*v);}
   if(w<.7){const v=ease(w/.3),R=Wd*.30*v,a=w<.4?1:1-(w-.4)/.3;add(g,.3*a);g.drawImage(DM,x-R,y-R,R*2,R*2);cnt('dome');}}}
 function drawDis(g,x,y,u){/* giải thể 0,45 s: vòng sáng co về chiến cơ */const v=u/.45,fc=FC(),C=tint('fx_fusion_circle',fc?fc[0]:TEAL);add(g,.9*(1-v*.7));spr(g,C,x,y,170-145*ease(v),-u*6);cnt('dis');}
 function drawSig(g,i,x,y,t,u){const u30=(window.V30A&&V30A.dimOn)?V30A.dimOn(g,'sig',i):null;try{drawSig0(g,i,x,y,t,u);}finally{if(u30)u30();}}
 function drawSig0(g,i,x,y,t,u){/* chữ ký Bạo Tẩu 7 Chiến Thần (sau khi khóa khớp) */const lt=lite(),c=CTC[i],a0=Math.min(1,(u-.72)/.25);if(a0<=0)return;cnt('sig'+i);
  if(i===0){/* CT1: vệt xoáy hồng ôm ngoài sải cánh */const n=lt?2:3;g.lineCap='round';for(let k=0;k<n;k++){const a=t*4.2+k*TAU/n;add(g,.9*a0);g.strokeStyle=c;g.lineWidth=11;g.beginPath();g.ellipse(x,y-10,236,108,0,a,a+1.4);g.stroke();
    add(g,a0);g.strokeStyle='#fff0f8';g.lineWidth=3.6;g.beginPath();g.ellipse(x,y-10,236,108,0,a+.7,a+1.4);g.stroke();spr(g,SP.dot[c],x+Math.cos(a+1.4)*236,y-10+Math.sin(a+1.4)*108,30);}}
  else if(i===1){/* CT2: vòng ct2_O quay nhanh + sóng hố đen */const O=(window.WING24_IMG&&WING24_IMG.ct2)?(IMG.ct2O||(IMG.ct2O=Object.assign(new Image(),{src:WING24_IMG.ct2}))):null;
   add(g,.42*a0);if(ok(O))spr(g,O,x,y-4,150,t*5.5);else spr(g,tint('fx_fusion_circle',TEAL),x,y,150,t*5.5);
   const p=(t*.8)%1;add(g,.75*(1-p)*a0);spr(g,tint('fx_mecha_shockwave',CTC[1]),x,y,40+200*ease(p));}
  else if(i===2){/* CT3: cột plasma vàng cam sáng rộng + 4–6 cầu lửa vệ tinh lõi trắng xoay ngoài sải cánh */add(g,a0);const wd=48+8*Math.sin(t*9);g.drawImage(SP.col,x-wd/2,0,wd,Math.max(0,y-40));
   const n=lt?4:6;for(let k=0;k<n;k++){const a=t*2.2+k*TAU/n,fr=Math.sin(a)>0?1:.75;add(g,a0*fr);spr(g,SP.orb,x+Math.cos(a)*205,y+Math.sin(a)*125-40,50*fr);}}
  else if(i===3){/* CT4: dây năng lượng nối 4 drone — vẽ trong rig25 (đúng toạ độ drone); ở đây thêm nhịp lõi */}
  else if(i===4){/* CT5: trăng khuyết băng lớn lõi trắng + sương giá */const p=(t*.9)%1;add(g,Math.min(1,(p<.15?p/.15:1-(p-.15)/.85)*1.15)*a0);spr(g,SP.cres,x,y-80-90*p,250+40*p);
   const n=lt?3:6;for(let k=0;k<n;k++){const q=(t*.35+k/n)%1;add(g,.8*(1-q)*a0);spr(g,SP.mist,x+Math.sin(k*2.3+t)*160,y+40-q*130,60+50*q);}}
  else if(i===5){/* CT6: vệt thương lửa đỏ cam vàng + 2–3 sóng lửa lưỡi liềm mảnh (lòng rỗng) bay lên */add(g,.9*a0);spr(g,SP.lance,x,y-230,24);const n=lt?2:3;for(let k=0;k<n;k++){const p=(t*1.1+k/n)%1;add(g,a0*(p<.12?p/.12:1-(p-.12)/.88));spr(g,SP.fwave,x,y-70-200*p,200+90*p);}}
  else if(i===6){/* CT7: chớp lăng kính đa sắc gọn dọc viền cánh (chữ thập mini hồng · lam · vàng) + 1 viền cánh sáng mảnh đồng pha */const PC=['#f0abfc','#7dd3fc','#fde68a'],ph=.5+.5*Math.sin(t*5);
   for(const sd of [-1,1]){const P=[];for(let k=0;k<6;k++){const u=k/5;P.push([x+sd*(46+170*u),y-46+30*u*u-14*Math.sin(u*Math.PI)]);}
    add(g,(.35+.4*ph)*a0);g.lineCap='round';g.lineJoin='round';g.strokeStyle='#fdf4ff';g.lineWidth=2.2;g.beginPath();P.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();
    const n=lt?3:6;for(let k=0;k<n;k++){const q=P[(k+1)%6],tw=Math.sin(t*9+k*1.7+(sd>0?0:1.3));if(tw<.15)continue;add(g,a0*Math.min(1,tw*1.3));const cI=tint('fx_fusion_cross',PC[k%3],96),cs=72+44*tw;spr(g,cI,q[0],q[1],cs,.4);spr(g,cI,q[0],q[1],cs*.6,.4);}}}}
 function drawLbl(g,px,py){const n=T();S.lbl=S.lbl.filter(q=>n-q.t<.7);let k=0;for(const q of S.lbl){const u=n-q.t,s=u<.12?.7+.4*(u/.12):1.1-.1*Math.min(1,(u-.12)/.15),a=u<.5?1:1-(u-.5)/.2,im=SP.lbl[q.k];if(!im)continue;
   g.globalCompositeOperation='source-over';g.globalAlpha=a;const w=im.width*.94*s,h=im.height*.94*s;/* +20 % (chủ dự án 29/11) */g.drawImage(im,px-w/2,py-(robOn()?200:84)-k*22-u*14-h/2,w,h);k++;}}
 function drawCut(g,Wd){const c=S.cut;if(!c)return;const u=T()-c.t;if(u>.55){S.cut=null;return;}const inn=u<.12?ease(u/.12):u>.43?1-ease((u-.43)/.12):1,dir=u<.3?-1:1,off=(1-inn)*Wd*dir;
  const y0=Math.round((typeof H!=='undefined'?H:900)*.1),bh=96;g.save();g.globalCompositeOperation='source-over';g.globalAlpha=.92;g.translate(off,0);
  const gr=g.createLinearGradient(0,y0,0,y0+bh);gr.addColorStop(0,'rgba(8,26,46,.78)');gr.addColorStop(1,'rgba(4,12,26,.78)');g.fillStyle=gr;g.beginPath();g.moveTo(0,y0+10);g.lineTo(Wd,y0);g.lineTo(Wd,y0+bh-10);g.lineTo(0,y0+bh);g.closePath();g.fill();
  g.fillStyle=hex(TEAL,.95);g.fillRect(0,y0+8,Wd,2);g.fillRect(0,y0+bh-4,Wd,2);
  const pi=PIM[c.id];if(ok(pi)){g.save();g.beginPath();g.rect(0,y0,Wd*.46,bh);g.clip();const ph=bh*1.7,pw=ph*pi.naturalWidth/pi.naturalHeight;g.drawImage(pi,Wd*.23-pw/2,y0-bh*.12,pw,ph);g.restore();}
  g.textAlign='left';g.textBaseline='middle';g.font="900 22px 'Be Vietnam Pro',Neo,sans-serif";g.lineJoin='round';g.lineWidth=4;g.strokeStyle='#041a22';g.strokeText(c.txt,Wd*.48,y0+bh*.42);g.fillStyle='#bff9f0';g.fillText(c.txt,Wd*.48,y0+bh*.42);
  if(c.nm){g.font="700 13px 'Be Vietnam Pro',Neo,sans-serif";g.fillStyle='#ffd24d';g.fillText(c.nm,Wd*.48,y0+bh*.72);}g.restore();cnt('cutf');}
 /* V2.6-A: 3 mũi tên V đỏ chớp 0,4 s ngay trước băng cảnh báo boss. Tắt: window.ARR26=false */
 function drawArr(g,Wd){const u=T()-(S.arr==null?-9:S.arr);const A3=window.V30BOSS===false?1:1.5;if(u<0||u>.4*A3)return;const y0=Math.round((typeof H!=='undefined'?H:900)*.16)+4,cx=Wd/2;g.save();g.globalCompositeOperation='source-over';g.lineJoin='miter';g.lineCap='butt';
  for(let k=0;k<3;k++){const ph=u/A3*3-k*.28,al=Math.max(0,Math.min(1,ph*4))*(.55+.45*Math.abs(Math.sin(u*TAU*5)))*(u>.32*A3?1-(u-.32*A3)/(.08*A3):1);if(al<=0)continue;const y=y0+k*24;g.globalAlpha=al;
   g.beginPath();g.moveTo(cx-34,y);g.lineTo(cx,y+20);g.lineTo(cx+34,y);g.strokeStyle='#2a0006';g.lineWidth=12;g.stroke();g.strokeStyle='#ff2a3a';g.lineWidth=7;g.stroke();g.strokeStyle='#ffd0d4';g.lineWidth=1.6;g.stroke();}
  g.restore();}
 function drawBW(g,Wd){const u=T()-S.bw;const B3=window.V30BOSS===false?1.5:1.6;if(u<0||u>B3)return;/* 1,5 s (chủ dự án 29/11) · V3.0-A 1,6 s */const T26=window.HUDT26C&&HUDT26C.on(),y0=T26?Math.round(HUDT26C.y(3,0)):Math.round((typeof H!=='undefined'?H:900)*.16),bh=T26?Math.max(30,Math.round(HUDT26C.y(3,1)-y0)):80;/* V2.6-C: băng cảnh báo gọn 1 dòng ở tầng 3 (80–112 px) */const xin=u<.16?-Wd*(1-ease(u/.16)):u>B3-.2?Wd*ease((u-(B3-.2))/.2):0;
  if(window.T49API&&T49API.band(g,xin,y0,Wd,bh,u,S.bwName||(S.bwName=bossName())||'')){window.__bw26c={r:[0,y0,Wd,bh],t:performance.now()};cnt('bwf');return;}/* T49: băng WARNING sọc chéo chạy ngang */
  g.save();g.globalCompositeOperation='source-over';g.globalAlpha=1;g.drawImage(SP.band,xin,y0,Wd,bh);window.__bw26c={r:[0,y0,Wd,bh],t:performance.now()};
  const fl=.35+.35*Math.abs(Math.sin(u*TAU*2.2));g.globalAlpha=fl;{const ey=T26?y0-6:y0-60,eh=T26?bh+12:200;g.drawImage(SP.edge,0,ey,34,eh);g.save();g.translate(Wd,0);g.scale(-1,1);g.drawImage(SP.edge,0,ey,34,eh);g.restore();}
  g.globalAlpha=1;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
  if(T26){/* 1 dòng: ⚠ CẢNH BÁO · tên boss — tự thu chữ cho vừa bề ngang */const nm=S.bwName||(S.bwName=bossName())||'';let t1='⚠ CẢNH BÁO'+(nm?' · '+nm:'')+' ⚠',fs=Math.min(19,Math.round(bh*.56));g.font="900 "+fs+"px 'Be Vietnam Pro',Neo,sans-serif";while(fs>11&&g.measureText(t1).width>Wd-80){fs--;g.font="900 "+fs+"px 'Be Vietnam Pro',Neo,sans-serif";}if(g.measureText(t1).width>Wd-80)t1='⚠ CẢNH BÁO NGUY HIỂM ⚠';g.lineWidth=4;g.strokeStyle='#2a0006';g.strokeText(t1,xin+Wd/2,y0+bh/2+1);g.fillStyle='#fff1d6';g.fillText(t1,xin+Wd/2,y0+bh/2+1);g.restore();cnt('bwf');return;}
  g.font="900 22px 'Be Vietnam Pro',Neo,sans-serif";g.lineWidth=5;g.strokeStyle='#2a0006';g.strokeText('⚠ CẢNH BÁO NGUY HIỂM ⚠',xin+Wd/2,y0+30);g.fillStyle='#fff1d6';g.fillText('⚠ CẢNH BÁO NGUY HIỂM ⚠',xin+Wd/2,y0+30);
  const sub=[S.bwName||(S.bwName=bossName()),bossLv()].filter(Boolean).join(' · ');if(sub){g.font="800 13px 'Be Vietnam Pro',Neo,sans-serif";g.lineWidth=4;g.strokeText(sub,xin+Wd/2,y0+55);g.fillStyle='#ffd24d';g.fillText(sub,xin+Wd/2,y0+55);}g.restore();cnt('bwf');}
 function drawFx(g){/* V2.6-C: nhãn combo / BẠO TẨU… số đổi liên tục → maxWidth 999 để vẽ thẳng (không tạo canvas đệm chữ mới trong trận) */const n=T();S.fx=S.fx.filter(q=>{const u=n-q.t;
   if(q.k==='lvx'){if(u>.35)return false;let x=0,y=0;try{x=player.x;y=player.y;}catch{}add(g,1-u/.35);spr(g,im('fx_fusion_cross'),x,y-10,30+70*ease(u/.35),.2);return true;}
   if(q.k==='eult'){if(u>.6)return false;let x=0,y=0;try{x=player.x;y=player.y;}catch{}if(u<.3){add(g,1-u/.3);spr(g,tint('fx_fusion_cross',q.col),x,y-20,60+200*ease(u/.3),.1);}add(g,.9*(1-u/.6));spr(g,tint('fx_mecha_shockwave',q.col),x,y-20,80+360*ease(u/.6));return true;}
   if(q.k==='cmb'){if(u>.55)return false;const s=u<.1?.5+.85*(u/.1):1.35-.35*Math.min(1,(u-.1)/.14),a=u<.3?1:1-(u-.3)/.25;g.save();g.globalCompositeOperation='source-over';g.globalAlpha=a;g.translate(q.x,q.y-u*26);g.scale(s,s);
    const tx=window.TXT102;window.TXT102=false;/* V102 chặn chữ '×N' trong trận → tạm mở khi vẽ nhãn combo (như play47) */try{g.textAlign='center';g.textBaseline='middle';g.font="900 31px 'Be Vietnam Pro',Neo,sans-serif";g.lineJoin='round';g.lineWidth=8;g.strokeStyle='#1a0a00';g.strokeText(q.txt,0,0,999);g.lineWidth=3;g.strokeStyle='#ff7a1a';g.strokeText(q.txt,0,0,999);g.fillStyle='#ffe04a';g.fillText(q.txt,0,0,999);}finally{window.TXT102=tx;}g.restore();return true;}
   return false;});}
 function draw(){if(!on()||!shown()||typeof ctx==='undefined')return;const g=ctx;let px=0,py=0;try{px=player.x;py=player.y;}catch{}const Wd=typeof W!=='undefined'?W:480,n=T();
  if(play())poll();if(!READY)return;g.save();
  try{if(on('HT24E')){const u=n-S.ht.t0;if(S.ht.was&&u>=0&&u<1.45){if(window.V30A&&window.V30TF!==false)V30A.tf(g,px,py,u,S.ht.i);else drawHT(g,px,py,u,Wd);}const v=n-S.ht.end;if(v>=0&&v<.45)drawDis(g,px,py,v);}
   if(on('SIG24E')&&S.ht.was){const u=n-S.ht.t0;if(u>.72)drawSig(g,S.ht.i,px,py,n,u);}
   drawFx(g);
   if(on('LBL24E'))drawLbl(g,px,py);
   if(on('BW24E')){drawArr(g,Wd);drawBW(g,Wd);}
   drawCut(g,Wd);}catch(e){window.__v24eDraw=String(e);}
  g.restore();}
 // ---------- móc ----------
 function hookVFX(){try{if(typeof VisualFX==='undefined'||VisualFX.__v24e)return;const od=VisualFX.draw;VisualFX.draw=function(){const r=od.apply(this,arguments);try{draw();}catch{}return r;};VisualFX.__v24e=1;}catch{}}
 function hookKill(){try{if(typeof kill!=='function'||kill.__v24e)return;const ok0=kill;const f=function(e){const was=e&&!e.dead;const r=ok0.apply(this,arguments);try{if(was&&e.dead&&on('CMB24E'))comboAt(e.x,e.y,false);}catch{}return r;};for(const k of Object.keys(ok0))try{f[k]=ok0[k];}catch{}f.__v24e=1;kill=f;}catch{}}
 function comboAt(x,y,part){let c=0;try{c=combo|0;}catch{}const n=T();if(!part&&(c<10||n-S.lastCmb<.3))return;if(S.fx.filter(q=>q.k==='cmb').length>=5)return;S.lastCmb=n;
  const m=Math.min(5,1+Math.max(c,part?5:0)/5);fx('cmb',{x,y,txt:'×'+m.toFixed(1)});}
 function hookWing(){try{if(typeof Combat26==='undefined'||!Combat26.breakWing||Combat26.breakWing.__v24e)return;const ob=Combat26.breakWing;const f=function(p){const was=p&&!p.dead;const r=ob.apply(this,arguments);try{if(was&&on('CMB24E'))comboAt(p.x,p.y,true);}catch{}return r;};for(const k of Object.keys(ob))try{f[k]=ob[k];}catch{}f.__v24e=1;Combat26.breakWing=f;}catch{}}
 function hookBeam(){try{if(typeof Bosses28==='undefined'||!Bosses28.drawBeam||Bosses28.drawBeam.__v24e)return;const od=Bosses28.drawBeam;
  const f=function(b){const r=od.apply(this,arguments);try{if(on('RAD24E')&&b&&b.age<b.warn&&b.warn-b.age<=.75&&window.LASER24!==false&&SP.ringO){const g=ctx,t=T(),x=b.x,y=Math.max(150,(b.y||0)+8)+16;g.save();
     for(let k=0;k<2;k++){const p=(t*1.6+k*.5)%1;add(g,.95*(1-p));const R=14+30*p;g.drawImage(SP.ringO,x-R,y-R,R*2,R*2);}g.restore();cnt('rad');}}catch{}return r;};
  for(const k of Object.keys(od))try{f[k]=od[k];}catch{}f.__v24e=1;Bosses28.drawBeam=f;}catch{}}
 let shipHooked=0;function hookShip(){try{if(typeof SuperGame==='undefined'||!SuperGame.drawShip||SuperGame.drawShip.__v24e)return;if(performance.now()<9500)return;/* sau l3309 / evo21_led */const od=SuperGame.drawShip;
  const f=function(id,rot){try{if(on('SIG24E')&&Number.isInteger(id)&&superTime>0&&!robOn()&&typeof player!=='undefined'){/* lõi lò phản ứng sau thân chiến cơ khi Bạo Tẩu */const SC=window.SHIP309COL||{},c=SC[id]||SC[String(id)]||'#7dd3fc',R=tint('fx_reactor_core',c,96),t=T();
     ctx.save();add(ctx,.55+.15*Math.sin(t*7));const s=74+6*Math.sin(t*5);ctx.drawImage(R,player.x-s/2,player.y-s/2+4,s,s);ctx.restore();cnt('fcore');}}catch{}return od.apply(this,arguments);};
  for(const k of Object.keys(od))try{f[k]=od[k];}catch{}f.__v24e=1;SuperGame.drawShip=f;shipHooked++;}catch{}}
 function hookWarn(){try{if(typeof window.WARN24!=='function'||window.WARN24.__v24e)return;const ow=window.WARN24;const f=function(){if(on('BW24E'))return;return ow.apply(this,arguments);};f.__v24e=1;window.WARN24=f;}catch{}}
 function hookFX40(){try{if(typeof FX40==='undefined'||!FX40.over||FX40.over.__v24e)return;const oo=FX40.over;const f=function(){if(on('BW24E'))return;/* băng cũ V40 (sọc đỏ-đen suốt pha chờ) nhường băng mới */return oo.apply(this,arguments);};f.__v24e=1;FX40.over=f;}catch{}}
 function hooks(){hookFX40();hookVFX();hookKill();hookWing();hookBeam();hookShip();hookWarn();if(on('CUT24E'))window.CUTIN4309=false;}
 hooks();setTimeout(hooks,1200);setTimeout(hooks,4000);setTimeout(hooks,10000);setInterval(hooks,3000);
 // ---------- API cho rig25 (Hợp Thể đồng bộ MechaRig2D) ----------
 function asm(i){if(!on('HT24E')||!S.ht.was)return null;const u=T()-S.ht.t0;return u>=0&&u<1?u:null;}
 function core(i){if(!on('SIG24E'))return null;const c=CTC[i]||TEAL,k='fx_reactor_core'+c+96;return TN[k]||null;}
 function htDraw(g,Wd,Hd,u,i){/* màn Hợp Thể (ngoài trận): cùng chuỗi, vòng/vòm theo khung sân khấu */if(!on('HT24E')||u<0||u>1.45)return false;g.save();try{drawHT(g,Wd/2,Hd*.5,u,Wd*1.4);}catch{}g.restore();return true;}
 // ---------- Nghi thức Tiến hóa / Đột phá (Xưởng · Cường hóa) ----------
 const EV={cv:null,t0:-9,raf:0,col:'#a78bfa',name:'',flashed:false};
 function evoStart(){if(!on('EVO24E'))return;let it=null,col='#a78bfa',nm='';try{it=NC307.get(NC307.cur());}catch{}try{col=V70C(it)||col;}catch{}try{nm=V70T(it)||'';}catch{}
  if(!/^#[0-9a-f]{6}$/i.test(col))col='#a78bfa';
  if(!EV.cv){EV.cv=document.createElement('canvas');EV.cv.id='v24evo';EV.cv.setAttribute('aria-hidden','true');document.body.appendChild(EV.cv);EV.cv.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();evoEnd();},true);}
  EV.col=col;EV.name=nm;EV.t0=T();EV.flashed=false;EV.cv.hidden=false;cnt('evo');if(!EV.raf)EV.raf=requestAnimationFrame(evoFrame);}
 function evoEnd(){EV.t0=-9;if(EV.cv)EV.cv.hidden=true;if(!EV.flashed)evoFlash();cnt('evoEnd');}
 function evoFlash(){EV.flashed=true;try{const r=document.querySelector('#nc307 .nc307-rows')||document.querySelector('#nc307 .nc307-tb');if(r){r.classList.remove('v24ef');void r.offsetWidth;r.classList.add('v24ef');}}catch{}}
 function evoFrame(){EV.raf=0;const cv=EV.cv;if(!cv||cv.hidden)return;const u=T()-EV.t0;if(u>.85&&window.__v24eNow==null){evoEnd();return;}EV.raf=requestAnimationFrame(evoFrame);
  const Wd=innerWidth,Hd=innerHeight;if(cv.width!==Wd||cv.height!==Hd){cv.width=Wd;cv.height=Hd;}const g=cv.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,Wd,Hd);
  const x=Wd/2,y=Hd*.42,col=EV.col,S0=Math.min(Wd,520);g.globalCompositeOperation='source-over';g.globalAlpha=.35*(u<.1?u/.1:u>.7?(.85-u)/.15:1);g.fillStyle='#02060f';g.fillRect(0,0,Wd,Hd);
  const C=tintOf('fx_fusion_circle',col)||im('fx_fusion_circle'),R=tintOf('fx_reactor_core',col,96)||im('fx_reactor_core'),X=tintOf('fx_fusion_cross',col)||im('fx_fusion_cross'),SW=tintOf('fx_mecha_shockwave',col)||im('fx_mecha_shockwave');
  if(u<.45){const v=u/.45;add(g,.9*Math.min(1,u/.12));spr(g,C,x,y,S0*(.42+.12*v),u*5);add(g,.4+.5*v);spr(g,R,x,y,S0*(.12+.14*ease(v)));}
  else{const w=u-.45;if(!EV.flashed)evoFlash();if(w<.3){add(g,1-w/.3);spr(g,X,x,y,S0*(.2+.7*ease(w/.3)),.15);}add(g,.9*(1-w/.4));spr(g,SW,x,y,S0*(.2+.75*ease(w/.4)));
   if(w>.08){/* khung bậc mới */const a=Math.min(1,(w-.08)/.12),bw=S0*.56,bh=58;g.globalCompositeOperation='source-over';g.globalAlpha=a;g.fillStyle='rgba(6,14,34,.88)';g.fillRect(x-bw/2,y-bh/2,bw,bh);g.strokeStyle=col;g.lineWidth=3;g.strokeRect(x-bw/2,y-bh/2,bw,bh);g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=1;g.strokeRect(x-bw/2+4,y-bh/2+4,bw-8,bh-8);
    g.textAlign='center';g.textBaseline='middle';g.font="900 13px 'Be Vietnam Pro',Neo,sans-serif";g.fillStyle='#cfe8ff';g.fillText('TIẾN HÓA THÀNH CÔNG',x,y-12);g.font="900 20px 'Be Vietnam Pro',Neo,sans-serif";g.fillStyle=col;g.fillText(EV.name||'BẬC MỚI',x,y+12);}}}
 window.addEventListener('nc10',e=>{try{const d=e&&e.detail;if(d==='adv'||d==='oc')evoStart();}catch{}});
 window.V24EAPI={SETC,asm,core,htDraw,sig:i=>on('SIG24E')&&S.ht.was&&S.ht.i===i&&T()-S.ht.t0>.72,cnt:()=>Object.assign({},CNT),ncv:()=>NCV,S,SP,TN,ready:()=>READY,tint,label,cutIn,comboAt,evoStart,evoEnd,CTC,TEAL,bossName};
})();
