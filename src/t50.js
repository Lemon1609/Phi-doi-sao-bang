'use strict';
// T50 · Tối ưu mượt UI + lực bắn / VFX (chủ dự án 05/12/2026 19:11, sau thử APK T49 trên máy thật). 0 đổi sát thương / kinh tế.
//  Tắt toàn bộ: window.T50=false (đặt trước khi trang tải). Từng phần:
//   T50UI  — chuyển màn fade 120 ms (Web Animations, không dựng lại DOM) · bỏ backdrop-filter · nền phủ hộp #060D1A α .88 · dừng hoạt ảnh xoay viền
//            m7spin (biến CSS, vẽ lại mỗi khung) trừ thẻ Cường hóa · (sửa kèm: ui17.frames đọc trước ghi sau, v2142 gộp MutationObserver về 1 lần/khung,
//            danh sách hộp dừng sân khấu thêm #pv49 / #set26p / #p42)
//   T50DEMO — Sảnh: nhịp xả đạn bắn thử ×0,6 (−40 % đạn/hạt)
//   T50MUZ — chớp nòng 2–3 khung tại đúng họng pháo của mỗi viên đạn chính vừa bắn (nhường MUZ26 / V30MUZ cũ)
//   T50DAN — Set #6 (ô tàu 0): đạn chính thon 15 % + vệt đuôi sáng mờ + so le nòng (dan307 gọi T50API.dan)
//   T50KILL — hạ quái: vòng sóng 180 ms + chớp lõi + 6–8 mảnh tia lửa; quái lớn / tinh anh rung 3,5 px 120 ms (nhường NO309 cũ)
//   T50BEAM — tia Bạo Tẩu: bề ngang nhịp ±12 % (9 Hz, đồng hồ thật), dừng ở điểm cắt vào quái/boss + cụm tia lửa cháy liên tục ở đó (v24 gọi T50API.bw/by)
//   T50FLM — lửa đuôi chiến cơ ≤ 0,6 × chiều cao thân (plume22)   T50SPD — nền trôi ×1,2 + 8 vệt gió mảnh 2 bên
//  Mọi hạt dùng Object Pool cố định; sprite dựng 1 lần lúc tải.
(()=>{
 if(window.T50===false)return;
 const ON=k=>window.T50!==false&&(!k||window[k]!==false);
 const TAU=Math.PI*2,R=Math.random,H5=document.documentElement;
 const md=()=>{try{return mode;}catch{return '';}};const play=()=>md()==='play';
 const now=()=>window.__t50now!=null?window.__t50now:performance.now()/1000;/* __t50now: giữ pha khi chụp */
 const lite=()=>{try{return window.PERF94==='low'||!!(window.V66&&V66.low&&V66.low());}catch{return false;}};
 const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c;};
 const CNT={fade:0,demo:0,muz:0,kill:0,shake:0,beam:0,bhit:0,wind:0,dan:0};
 // cờ nhường (đặt 1 lần lúc tải, chỉ khi chủ dự án chưa tự đặt)
 if(ON('T50MUZ')){if(window.MUZ26==null)window.MUZ26=false;if(window.V30MUZ==null)window.V30MUZ=false;}
 if(ON('T50KILL')&&window.NO309==null)window.NO309=false;

 // ================= sprite (lúc tải) =================
 const SP={};
 const rad=(c,stops,S)=>mk(S,S,g=>{const gr=g.createRadialGradient(S/2,S/2,0,S/2,S/2,S/2);for(const [o,col] of stops)gr.addColorStop(o,col);g.fillStyle=gr;g.fillRect(0,0,S,S);});
 SP.muz=mk(48,48,g=>{const gr=g.createRadialGradient(24,24,0,24,24,24);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.22,'rgba(230,248,255,.9)');gr.addColorStop(.55,'rgba(120,210,255,.35)');gr.addColorStop(1,'rgba(80,170,255,0)');g.fillStyle=gr;g.fillRect(0,0,48,48);
   g.globalCompositeOperation='lighter';g.fillStyle='rgba(255,255,255,.9)';g.beginPath();g.moveTo(24,1);g.lineTo(26.2,24);g.lineTo(24,47);g.lineTo(21.8,24);g.closePath();g.fill();g.globalAlpha=.6;g.beginPath();g.moveTo(4,24);g.lineTo(24,22.6);g.lineTo(44,24);g.lineTo(24,25.4);g.closePath();g.fill();});
 SP.core=rad(0,[[0,'rgba(255,255,255,1)'],[.25,'rgba(255,236,190,.95)'],[.55,'rgba(255,140,40,.45)'],[1,'rgba(255,80,20,0)']],64);
 SP.coreC=rad(0,[[0,'rgba(255,255,255,1)'],[.25,'rgba(200,245,255,.95)'],[.55,'rgba(60,190,255,.45)'],[1,'rgba(40,140,255,0)']],64);
 SP.ring=mk(128,128,g=>{for(const [lw,a,c] of [[9,.22,'#ffb35a'],[3.5,.75,'#ffe2b0'],[1.4,1,'#ffffff']]){g.globalAlpha=a;g.lineWidth=lw;g.strokeStyle=c;g.beginPath();g.arc(64,64,58,0,TAU);g.stroke();}});
 SP.shard=mk(8,30,g=>{const gr=g.createLinearGradient(0,0,0,30);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.55,'rgba(255,214,140,.95)');gr.addColorStop(1,'rgba(255,255,255,1)');g.fillStyle=gr;g.beginPath();g.ellipse(4,15,2.4,15,0,0,TAU);g.fill();});
 SP.wind=mk(4,96,g=>{const gr=g.createLinearGradient(0,0,0,96);gr.addColorStop(0,'rgba(200,236,255,0)');gr.addColorStop(.5,'rgba(220,244,255,.9)');gr.addColorStop(1,'rgba(200,236,255,0)');g.fillStyle=gr;g.fillRect(1,0,2,96);});
 SP.flare=rad(0,[[0,'rgba(255,255,255,1)'],[.2,'rgba(255,250,230,.95)'],[.5,'rgba(255,190,90,.5)'],[1,'rgba(255,120,40,0)']],96);

 // ================= 1 · UI: CSS =================
 const N=':not('+'#_t50'.repeat(190)+')';const P='html.t50ui body'+N;
 const css=`
/* bỏ làm mờ nền (backdrop-filter rất nặng trên Android WebView) */
html.t50ui *,html.t50ui *::before,html.t50ui *::after{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
${P} .m63:not([hidden]){background-color:rgba(6,13,26,.88)!important}
/* viền xoay m7spin (hoạt ảnh biến CSS --m7a không chạy trên GPU) chỉ giữ ở thẻ lớn Cường hóa */
${P} .gear25-art::after{animation-name:none!important}
${P} #nc307 .nc307-art .gear25-art::after{animation-name:m7spin!important}
`;
 try{const st=document.createElement('style');st.id='t50-css';st.textContent=css;(document.head||H5).appendChild(st);}catch{}
 const cls=()=>{H5.classList.toggle('t50ui',ON('T50UI'));};cls();

 // ================= 1 · UI: fade 120 ms khi đổi màn (chỉ đọc thuộc tính hidden — không ép tính lại style) =================
 const SCR=['hub40','cmap','k307','hgr41'];const LAST={};
 function fadeTick(){requestAnimationFrame(fadeTick);if(!ON('T50UI')||play())return;for(const id of SCR){const e=document.getElementById(id);const v=!!e&&!e.hidden;if(v&&LAST[id]===false){try{e.animate([{opacity:0},{opacity:1}],{duration:120,easing:'ease-out'});CNT.fade++;}catch{}}LAST[id]=v;}}
 requestAnimationFrame(fadeTick);

 // ================= 2 · Sảnh: nhịp xả đạn bắn thử ×0,6 =================
 function hookShoot(){if(typeof window.shoot!=='function'||window.shoot.__t50)return;const os=window.shoot;const f=function(){const r=os.apply(this,arguments);
   try{if(window.HANGAR_DEMO&&ON('T50DEMO')&&md()!=='play'&&fire>0){fire/=.6;CNT.demo++;}}catch{}return r;};f.__t50=1;window.shoot=f;try{shoot=f;}catch{}}

 // ================= 3 · chớp nòng tại họng pháo =================
 const MZ=Array.from({length:14},()=>({on:0,x:0,y:0,t:0,s:1}));const SEEN=new WeakSet();
 function muzScan(){if(!ON('T50MUZ'))return;let n=0;const tn=now(),buck=new Set();try{for(const s of shots){if(SEEN.has(s))continue;SEEN.add(s);if(s.dead||s.gearKind||s.gearItem||s.enemy||s.weaponSource==='pod'||s.ally||s.escort40||s.type==='drone')continue;if((s.age||0)>.06)continue;
    const a=s.age||0,x=s.x-(s.vx||0)*a,y=s.y-(s.vy||0)*a,k=Math.round(x/7)+'|'+Math.round(y/10);if(buck.has(k))continue;buck.add(k);const m=MZ.find(q=>!q.on);if(!m)break;m.on=1;m.x=x;m.y=y+4;m.t=tn;m.s=.85+R()*.3;n++;if(n>=6)break;}}catch{}CNT.muz+=n;}

 // ================= 4 · Set #6: dáng đạn =================
 function shipNow(){try{return typeof launchCraft==='number'?launchCraft:selected;}catch{return -1;}}
 const D6={w:.85,tr:true,dy:0},D6b={w:.85,tr:true,dy:9};
 function dan(s){if(!ON('T50DAN')||s.weaponSource==='pod')return null;let rob=false;try{rob=!!activeRobot;}catch{}if(rob||shipNow()!==0)return null;CNT.dan++;return (s.k307&1)?D6b:D6;}

 // ================= 5 · hạ quái: vòng sóng + chớp lõi + mảnh + rung =================
 const RG=Array.from({length:16},()=>({on:0,x:0,y:0,t:0,s:1,c:0}));const SH=Array.from({length:72},()=>({on:0,x:0,y:0,vx:0,vy:0,t:0,L:.3,s:1}));
 function shards(x,y,n,sp){for(let i=0;i<n;i++){const p=SH.find(q=>!q.on);if(!p)return;const a=R()*TAU,v=(160+R()*220)*(sp||1);p.on=1;p.x=x;p.y=y;p.vx=Math.cos(a)*v;p.vy=Math.sin(a)*v;p.t=now();p.L=.22+R()*.14;p.s=.8+R()*.5;}}
 function cyanShip(){try{const c=String(window.FX18API&&FX18API.tone?FX18API.tone(shipNow()):'');if(!c)return false;const m=c.match(/#?([0-9a-f]{6})/i);if(!m)return false;const v=parseInt(m[1],16),r=v>>16,g=v>>8&255,b=v&255;return b>r+30&&b>=g-20;}catch{return false;}}
 let CY=false,CYt=0;
 function onKill(e){if(!ON('T50KILL')||!play()||!e||e.x==null)return;const big=!!(e.large||e.elite||e.big),tn=now();if(tn-CYt>2){CY=cyanShip();CYt=tn;}
  const r=RG.find(q=>!q.on);if(r){r.on=1;r.x=e.x;r.y=e.y;r.t=tn;r.s=big?1.5:1;r.c=CY?1:0;}shards(e.x,e.y,lite()?4:(big?8:6),big?1.25:1);CNT.kill++;
  if(big){try{if(typeof L6309!=='undefined'&&L6309.kick){L6309.kick(3.5,.12);CNT.shake++;}}catch{}}}
 function hookKill(){if(typeof window.kill!=='function'||window.kill.__t50)return;const ok=window.kill;const f=function(e){const was=!!(e&&e.dead);const r=ok.apply(this,arguments);try{if(e&&!was&&e.dead&&!e.rescue28&&!e.meteor)onKill(e);}catch{}return r;};f.__t50=1;window.kill=f;try{kill=f;}catch{}}

 // ================= 6 · tia Bạo Tẩu =================
 const BE={x:0,y:0,t:-9,w:58,last:0};
 function bw(){return 1+.12*Math.sin(performance.now()/1000*TAU*9);}
 function by(w){let px=240,py=900;try{px=player.x;py=player.y-40;}catch{}let best=-1;const hw=w*.5;
  try{for(const e of enemies){if(e.dead||e.y>=py||e.y<-20)continue;const rr=(e.r||e.size||18)*.8;if(Math.abs(e.x-px)<hw+rr&&e.y+rr*.5>best)best=e.y+rr*.5;}}catch{}
  try{if(boss&&!boss.dead&&boss.y<py){const bx=boss.x,br=(boss.r||boss.size||70)*.9;if(Math.abs(bx-px)<hw+br){const yy=boss.y+br*.45;if(yy>best)best=yy;}}}catch{}
  if(best<0){BE.t=-9;return 0;}BE.x=px;BE.y=best;BE.t=now();BE.w=w;CNT.beam++;return Math.max(0,best);}

 // ================= 7 · vệt gió 2 bên =================
 const WD=Array.from({length:8},(_,i)=>({x:0,y:0,v:0,a:0,L:0,side:i&1}));let WDi=0;
 function windReset(w,first){const side=w.side;w.x=side?(W-6-R()*W*.13):(6+R()*W*.13);w.y=first?R()*H:-110-R()*H*.5;w.v=950+R()*500;w.a=.08+R()*.1;w.L=60+R()*70;}

 // ================= lớp vẽ chung =================
 let lt=0,BKW=0;
 function fx(){if(!play())return;const g=ctx,tn=now(),dt=Math.min(.034,Math.max(0,tn-(lt||tn)));lt=tn;muzScan();g.save();g.globalCompositeOperation='lighter';
  // vệt gió
  if(ON('T50SPD')&&!lite()){if(!WDi){for(const w of WD)windReset(w,true);WDi=1;}let k=1;try{k=(window.__surgeS25>0||window.__blitz24)?2:(superTime>0?1.35:1);}catch{}for(const w of WD){w.y+=w.v*k*dt;if(w.y>H+20)windReset(w,false);g.globalAlpha=w.a;g.drawImage(SP.wind,w.x-1,w.y,2,w.L);}CNT.wind++;}
  // chớp nòng (≈3 khung = 50 ms)
  for(const m of MZ){if(!m.on)continue;const u=(tn-m.t)/.05;if(u>=1||u<0){m.on=0;continue;}const r=(11+7*(1-u))*m.s;g.globalAlpha=1-u*.7;g.drawImage(SP.muz,m.x-r,m.y-r*1.25,r*2,r*2.5);}
  // tia Bạo Tẩu: cụm lửa cháy liên tục tại điểm cắt
  if(ON('T50BEAM')&&tn-BE.t<.08){const fl=.85+.3*Math.random(),r=BE.w*.62*fl;g.globalAlpha=.95;g.drawImage(SP.flare,BE.x-r,BE.y-r*.8,r*2,r*1.6);g.globalAlpha=.8;const r2=BE.w*.3;g.drawImage(SP.coreC,BE.x-r2,BE.y-r2,r2*2,r2*2);
   if(tn-BKW>.035){BKW=tn;const n=lite()?1:3;for(let i=0;i<n;i++){const p=SH.find(q=>!q.on);if(!p)break;const a=-Math.PI/2+(R()-.5)*2.6,v=180+R()*240;p.on=1;p.x=BE.x+(R()-.5)*BE.w*.5;p.y=BE.y;p.vx=Math.cos(a)*v;p.vy=Math.sin(a)*v;p.t=tn;p.L=.16+R()*.12;p.s=.7+R()*.4;}CNT.bhit++;}}
  // hạ quái: vòng sóng 180 ms + chớp lõi 90 ms
  for(const r of RG){if(!r.on)continue;const u=(tn-r.t)/.18;if(u>=1||u<0){r.on=0;continue;}const e=1-Math.pow(1-u,2),R2=(12+42*e)*r.s;g.globalAlpha=.9*(1-u);g.drawImage(SP.ring,r.x-R2,r.y-R2,R2*2,R2*2);
   if(u<.5){const c=(r.c?SP.coreC:SP.core),R3=(26-10*u)*r.s;g.globalAlpha=1-u*2;g.drawImage(c,r.x-R3,r.y-R3,R3*2,R3*2);}}
  // mảnh tia lửa
  for(const p of SH){if(!p.on)continue;const u=(tn-p.t)/p.L;if(u>=1||u<0){p.on=0;continue;}p.vx*=1-dt*2.2;p.vy=p.vy*(1-dt*2.2)+120*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;g.globalAlpha=1-u;g.save();g.translate(p.x,p.y);g.rotate(Math.atan2(p.vy,p.vx)-Math.PI/2);const l=13*p.s*(1-u*.4);g.drawImage(SP.shard,-1.8*p.s,-l,3.6*p.s,l);g.restore();}
  g.restore();}

 try{FXHOOK26C(fx,'t50');}catch{}
 function hooks(){hookShoot();hookKill();}
 hooks();setInterval(()=>{try{cls();hooks();}catch{}},1000);
 window.T50API={on:ON,dan,bw,by,cnt:()=>Object.assign({},CNT),be:BE};
})();
