// V2.5-Rig · MechaRig2D — khớp động cơ khí 2D cho 7 Chiến Thần (robot) + 10 boss boss82 + vi chuyển động chiến cơ / tàu con.
//  CHỈ HÌNH: không đổi sát thương, hitbox, kinh tế, tỉ lệ rơi, điểm Vô tận. 0 shadowBlur / 0 filter / 0 canvas mới trong trận
//  (sprite quầng + bản nhuộm pha boss dựng 1 lần lúc nạp). Mỗi khối ≤ 5–7 lệnh drawImage (CT4 thêm 4 drone).
//  Dữ liệu: window.RIG25_DATA (mecha_rigs.json) + window.RIG25_IMG (ảnh webp). Tắt: window.RIG25=false
//  Tắt từng phần: RIG25CT · RIG25BOSS · RIG25SHIP · RIG25POD · RIG25HT · RIG25DG
const RIG25=(()=>{
 const J=window.RIG25_DATA||{ct:{},boss:{}},SRC=window.RIG25_IMG||{},IM={};
 const ON=k=>window.RIG25!==false&&(!k||window[k]!==false);
 const T=()=>performance.now()/1000;
 const lite=()=>{try{return VisualFX.counts().quality==='light';}catch{return false;}};
 function im(n){if(!n||!SRC[n])return null;let i=IM[n];if(!i){i=new Image();i.src=SRC[n];IM[n]=i;}return i;}
 const ok=i=>i&&i.complete!==false&&(i.naturalWidth||i.width)>0;
 for(const n in SRC)im(n);
 let NCV=0,SEED=1;const rnd=()=>{SEED=(SEED*16807)%2147483647;return SEED/2147483647;};/* nhiễu riêng: không tiêu Math.random của game */const D2R=Math.PI/180,clamp=(v,a,b)=>v<a?a:v>b?b:v,ease=u=>1-Math.pow(1-clamp(u,0,1),3);
 // ---------- sprite dựng sẵn (lúc nạp, không trong trận) ----------
 function glowSpr(col,stops){NCV++;const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);
  for(const [o,a] of stops)r.addColorStop(o,col.replace('A',a));g.fillStyle=r;g.fillRect(0,0,128,128);return c;}
 const GLOW={w:glowSpr('rgba(255,255,255,A)',[[0,1],[.25,.75],[1,0]]),o:glowSpr('rgba(255,170,70,A)',[[0,1],[.35,.55],[1,0]]),c:glowSpr('rgba(120,220,255,A)',[[0,1],[.3,.6],[1,0]])};
 const CTCOL=['#c4b5fd','#a78bfa','#fbbf24','#e879f9','#7dd3fc','#f87171','#f0abfc','#18e0ff'];
 const reactor={};function reactSpr(i){if(reactor[i])return reactor[i];NCV++;const col=CTCOL[i]||'#7dd3fc',c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);
  r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.18,col);r.addColorStop(.55,col+'55');r.addColorStop(1,col+'00');g.fillStyle=r;g.fillRect(0,0,128,128);return reactor[i]=c;}
 for(let i=0;i<(window.NCT||7);i++)reactSpr(i);
 // bản nhuộm pha 2/3 cho 4 boss tấm GPT (1 lớp 'lighter' nhẹ trên lõi, không thêm ảnh gốc)
 const TINT={};function tinted(n,col){const k=n+col;if(TINT[k])return TINT[k];const s=im(n);if(!ok(s))return null;NCV++;const c=document.createElement('canvas');c.width=s.naturalWidth;c.height=s.naturalHeight;const g=c.getContext('2d');
  g.drawImage(s,0,0);g.globalCompositeOperation='source-atop';g.fillStyle=col;g.fillRect(0,0,c.width,c.height);return TINT[k]=c;}
 function preTint(){for(const b in J.boss){const R=J.boss[b];if(R.kind!=='gpt')continue;tinted(R.core.img[0],'#ff7a2e');tinted(R.core.img[0],'#ff2e6e');}}
 // ---------- hình học khối ----------
 function bbox(R){const c=R.core;let x0=0,x1=c.w,y0=0,y1=c.h;for(const P of [R.wing,R.arm]){if(!P)continue;const k=P.sc||1,ky=k*(P.sy||1),l=P.anchor[0]-P.pivot[0]*k,t=P.anchor[1]-P.pivot[1]*ky;
   x1=Math.max(x1,l+P.w*k);x0=Math.min(x0,c.w-(l+P.w*k));y0=Math.min(y0,t);y1=Math.max(y1,t+P.h*ky);}return {x0,x1,y0,y1,w:x1-x0,h:y1-y0,cx:(x0+x1)/2,cy:(y0+y1)/2};}
 for(const k in J.ct)J.ct[k].bb=bbox(J.ct[k]);for(const k in J.boss)J.boss[k].bb=bbox(J.boss[k]);
 // vẽ 1 mảnh: pivot của ảnh nằm tại (ax,ay) toạ độ lõi; side=1 phải, -1 trái (gương); ang>0 = nâng chóp ra ngoài
 //  sc = tỉ lệ mảnh (căn theo ảnh gốc) · rest (độ) cộng sẵn vào ang · opA = góc mở quanh khớp P.hinge (boss: khớp trên-trong)
function piece(g,P,img,ax,ay,side,ang,opA){const k=P.sc||1,ky=k*(P.sy||1);/* sy: tỉ lệ dọc riêng (rig25_fit3) */g.save();g.translate(ax,ay);if(side<0)g.scale(-1,1);if(ang)g.rotate(-ang);
  if(opA&&P.hinge){const hx=(P.hinge[0]-P.pivot[0])*k,hy=(P.hinge[1]-P.pivot[1])*ky;g.translate(hx,hy);g.rotate(-opA);g.translate(-hx,-hy);}
  g.drawImage(img,-P.pivot[0]*k,-P.pivot[1]*ky,P.w*k,P.h*ky);g.restore();}
 // ---------- 7 CHIẾN THẦN ----------
 const CS={},ARM={};/* ARM: toạ độ màn khớp vai / gốc tay lần vẽ cuối (chỉ khi window.__r25arm) */function cst(i){return CS[i]||(CS[i]={seen:-9,t0:-9,arm:[{x:0,v:0,ts:-9,a:0},{x:0,v:0,ts:-9,a:0}],ai:0,dr:[0,0,0,0],lx:null,vx:0});}
 /* T36c: giật tay giải tích (không lò xo Euler — dt 0,05 s làm lò xo nổ, tay bay 25–50 px): lên đỉnh 35 ms rồi tắt mũ 60 ms; luôn ≥ 0 (chỉ lùi xuống 6 giờ), kẹp cứng 0..6 px MÀN, bắn nhanh không cộng dồn */
 const RECOIL_MAX=6;function recoilPx(a,now){const u=now-a.ts;if(!(u>=0)||u>.6)return 0;const v=a.a*(u<.035?u/.035:Math.exp(-(u-.035)/.06));return clamp(v,0,RECOIL_MAX);}
 function spring(s,dt){}
 // st: {t, dt, bank(-1..1), open(0..1 mở Bạo Tẩu), react(0..1), asm(null|0..1 lắp ráp Hợp Thể)}
 // (cx,cy,H): ô vuông cạnh H (= ô atlas của ảnh gốc ct_r3); lõi đặt theo core.fit2 (căn bằng rig25_fit.py)
/* V2.6-A: st.tier 0 (+0..2) · 1 (+3..9) · 2 (+10) — cánh .78/.90/1 · tay .88/.94/1 · CT4 mốc 0 ẩn 2 drone ngoài · mốc 0 tắt quầng lõi phụ; st.o8 = trang phục đang mặc → dùng bản nhuộm đã dựng sẵn (RIG25API.prebake ngoài trận) */
 const WT=[.78,.90,1],AT=[.88,.94,1];function scP(P,f){if(f===1)return P;const k='_s'+f;return P[k]||(P[k]=Object.assign({},P,{sc:(P.sc||1)*f}));}
 function sk8(img,o8){if(!o8||!img)return img;const m=img.__k8;const b=m&&m[o8.id];return b||img;}
 function prebake(o8){if(!o8||typeof L8309==='undefined'||!L8309.bake)return 0;let n=0;for(const k in J.ct){const R=J.ct[k];const L=[R.core.img,R.wing.img,R.arm.img].concat((R.drones||[]).map(d=>d.img));for(const nm of L){const I=im(nm);if(ok(I)&&!(I.__k8&&I.__k8[o8.id]!==undefined)){try{L8309.bake(I,o8);n++;}catch{}}}}return n;}
function drawCT(g,i,cx,cy,H,st){const R=J.ct[String(i+1)];if(!R)return false;const C=R.core,o8=st.o8||null;let cI=im(C.img),wI=im(R.wing.img),aI=im(R.arm.img);if(!ok(cI)||!ok(wI)||!ok(aI))return false;cI=sk8(cI,o8);wI=sk8(wI,o8);aI=sk8(aI,o8);const tier=st.tier==null?2:st.tier;
  const F=C.fit2||{k:R.fit.h/R.bb.h,ox:R.fit.cx-R.bb.cx*R.fit.h/R.bb.h,oy:R.fit.cy-R.bb.cy*R.fit.h/R.bb.h},s=H*F.k,S=cst(i),t=st.t,px=1/s;/* px màn → toạ độ lõi */
  {const n=T(),d=Math.min(.05,Math.max(0,n-(S.ls||n)));S.ls=n;if(d>0)stepCT(i,d);}/* lò xo tay / drone theo đồng hồ thật */
  const bank=clamp(st.bank||0,-1,1),flap=st.still?0:Math.sin(t*2.6+i)*4*D2R,bob=st.still?0:Math.sin(t*2.6+i+.6)*2*px;/* still: tư thế nghỉ đúng ảnh gốc (đối chiếu) */
  const op=st.open||0,wRot=op*(R.wing&&R.wing.openDeg!=null?R.wing.openDeg:14)*D2R,/* 02/12: góc mở Bạo Tẩu riêng từng CT (CT8 −14: cánh dựng tay rest 8°, xoay + làm quặp vào) */wSl=op*7*px,asm=st.asm;
  const ccx=C.w/2;g.save();g.translate(cx-H/2+H*F.ox+ccx*s,cy-H/2+H*F.oy);g.scale(s*(1-.06*Math.abs(bank)),s);g.translate(-ccx,bob);
  let off=0,cA=1,cK=1;if(asm!=null){const u=asm;cA=ease(u/.3);cK=.6+.4*ease(u/.3);off=u>=.7?0:(1-ease(clamp((u-.3)/.4,0,1)))*140*px;}
  const sideAng=sd=>{/* sd=1 phải: nghiêng sang phải → cánh phải khép, cánh trái mở */const b=bank*sd;return flap+wRot-b*6*D2R;};
  const nowA=T(),armY=k=>{const v=recoilPx(S.arm[k],nowA);S.arm[k].x=v;return v*px;};/* px màn → lõi (trục y lõi = s px màn, không nhân sy/sc ảnh) */
  for(const z of R.z){if(st.only&&z!==st.only)continue;/* st.only: vẽ riêng 1 lớp (kiểm thử) */
   if(z==='core'){if((op>0||(st.react||0)>0)&&tier>0){const rs=(window.V24EAPI&&V24EAPI.core(i))/* V2.4-E: fx_reactor_core sau lưng */||reactSpr(i),a=Math.max(op,st.react||0),r0=C.w*(.34+.05*Math.sin(t*9));g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.42*a*(tier===1?.6:1.15);g.drawImage(rs,C.pivot[0]-r0,C.pivot[1]+C.h*.06-r0,r0*2,r0*2);g.restore();}
    if(cA<1||cK<1){g.save();g.globalAlpha*=cA;g.translate(C.pivot[0],C.pivot[1]);g.scale(cK,cK);g.drawImage(cI,-C.pivot[0],-C.pivot[1],C.w,C.h);g.restore();}else g.drawImage(cI,0,0,C.w,C.h);if(i===7&&window.BO8API&&BO8API.ct8)try{BO8API.ct8(g,C,tier,t,st);}catch(e){}/* V2.6-B CT8 chữ ký theo mốc */}
   else if(z==='wing_r'){const P=scP(R.wing,WT[tier]);for(const sd of [1,-1]){const ax=sd>0?P.anchor[0]+wSl+off:C.w-P.anchor[0]-wSl-off;piece(g,P,wI,ax,P.anchor[1],sd,sideAng(sd)+(P.rest||0)*D2R);}}
   else if(z==='arm_r'){const P=scP(R.arm,AT[tier]);for(const sd of [1,-1]){const k=sd>0?1:0,b=bank*sd,ax=sd>0?P.anchor[0]+off:C.w-P.anchor[0]-off,ay=P.anchor[1]+armY(k);piece(g,P,aI,ax,ay,sd,-b*4*D2R+(P.rest||0)*D2R);
     if(window.__r25arm){const M=g.getTransform(),q=(x,y)=>[M.a*x+M.c*y+M.e,M.b*x+M.d*y+M.f],sh=q(sd>0?P.anchor[0]:C.w-P.anchor[0],P.anchor[1]),rt=q(ax,ay);(ARM[i]||(ARM[i]=[null,null]))[k]={sx:sh[0],sy:sh[1],rx:rt[0],ry:rt[1],dy:rt[1]-sh[1],dx:rt[0]-sh[0],rec:S.arm[k].x,asm:asm,t:nowA};}}}}
  if(R.drones&&cA>.5&&!st.only){/* CT4: 4 drone lắc lệch pha, rung khi bắn */const DP=[];const far=tier===0?R.drones.map((d,k)=>[Math.abs((d.cx!=null?d.cx:C.w/2)-C.w/2),k]).sort((p,q)=>q[0]-p[0]).slice(0,2).map(p=>p[1]):[];for(let k=0;k<R.drones.length;k++){if(far.includes(k))continue;const d=R.drones[k];let dI=im(d.img);if(!ok(dI))continue;dI=sk8(dI,o8);const sh=S.dr[k]||0,dw=d.dw||d.w,dh=d.dh||d.h,x=(d.cx!=null?d.cx:C.w/2)+Math.sin(t*3.1+k*1.7)*3*px+(rnd()-.5)*sh*px,y=(d.cy!=null?d.cy:C.h/2)+Math.sin(t*2.3+k*2.4)*4*px+sh*.6*px;g.drawImage(dI,x-dw/2,y-dh/2,dw,dh);DP.push([x,y]);}
   if(DP.length&&window.V24EAPI&&V24EAPI.sig(3)){/* V2.4-E chữ ký CT4: tia sét tím hồng lõi trắng nối 4 drone với lõi lưng (2 lượt lighter: ngoài 3 px, lõi 1,2 px) */g.save();g.globalCompositeOperation='lighter';g.lineJoin='round';g.lineCap='round';const cx0=C.pivot[0],cy0=C.pivot[1]+C.h*.06;
    const BOLT=DP.map(d=>{const P=[[d[0],d[1]]];for(let k=1;k<5;k++){const u=k/5;P.push([d[0]+(cx0-d[0])*u+(rnd()-.5)*14*px,d[1]+(cy0-d[1])*u+(rnd()-.5)*14*px]);}P.push([cx0,cy0]);return P;});
    for(const [lw,cl,al] of [[3,'#d946ef',.85],[1.2,'#ffffff',1]]){g.lineWidth=lw*px;g.strokeStyle=cl;g.globalAlpha=al*(.75+.25*Math.sin(t*14));for(const P of BOLT){g.beginPath();P.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke();}}g.restore();CNT.ct4w=(CNT.ct4w||0)+1;}}
  g.restore();return true;}
 function stepCT(i,dt){const S=cst(i);for(const a of S.arm)spring(a,dt);for(let k=0;k<4;k++)S.dr[k]=(S.dr[k]||0)*Math.pow(.01,dt);}
 function shot(i){/* gọi từ rob309 fire: 2 tay giật luân phiên 4–6 px theo trục bắn */const S=cst(i);S.ai^=1;{const a=S.arm[S.ai],n=T();a.a=Math.min(RECOIL_MAX,4+rnd()*2);a.ts=n;}/* đặt lại, không cộng */for(let k=0;k<4;k++)if(((k+S.ai)&1)===0)S.dr[k]=3;S.shots=(S.shots||0)+1;}
 // móc vào SSSGame.draw: thay lệnh vẽ hàng robot (atlas) bằng khối rig cùng ô
 let hk=0;function hookCT(){try{if(typeof SSSGame==='undefined'||!SSSGame.draw||SSSGame.draw.__r25)return;const od=SSSGame.draw;
  const f=function(r,bank){if(!ON('RIG25CT')||typeof ctx==='undefined')return od.apply(this,arguments);let i=-1;try{i=SSSGame.indexFor(r);}catch{}if(i<0||i>=(window.NCT||7)||!J.ct[String(i+1)])return od.apply(this,arguments);
   const g=ctx,raw=g.drawImage;let done=false;const now=T(),S=cst(i),dt=Math.min(.05,Math.max(0,now-(S.lt||now)));S.lt=now;
   g.drawImage=function(img,sx,sy,sw,sh,dx,dy,dw,dh){try{if(arguments.length===9&&img&&(img===window.__hop309bay||img===window.__hop309atlas||(img.naturalWidth||img.width)>=1400)&&sy>=(img.naturalHeight||img.height)*.45&&dw>30){
     if(done)return;const R=J.ct[String(i+1)];if(now-S.seen>.35)S.t0=now;S.seen=now;
     let vx=0;try{if(typeof player!=='undefined'){if(S.lx!=null&&dt>0)vx=(player.x-S.lx)/dt;S.lx=player.x;}}catch{}S.vx+=(vx-S.vx)*Math.min(1,dt*10);
     const u=now-S.t0,op=u<.22?ease(u/.22):.62+.38*Math.exp(-(u-.22)*2.2);/* Bạo Tẩu: 0,22 s trượt +7 px xoay +14°, rồi dịu về ~60 % */
     let tr=2,o8=null;try{if(window.TIER26!==false){const e=Math.max(0,Math.min(10,(activeRobot&&activeRobot.enhance)|0));tr=e<=2?0:e<=9?1:2;if(window.__tier26!=null)tr=window.__tier26;}}catch{}try{if(window.SK8ROB!==false&&window.SKIN8!==false&&typeof L8309!=='undefined'){const o=L8309.wear('ship');if(o&&o.id!=='def')o8=o;}}catch{}
     const okd=drawCT(g,i,dx+dw/2,dy+dh/2,dh,{t:now,bank:clamp(S.vx/420,-1,1),open:op,react:op,asm:window.V24EAPI?V24EAPI.asm(i):null/* V2.4-E: lắp ráp 1,0 s đồng bộ Hợp Thể */,tier:tr,o8});if(okd){done=true;CNT.ct++;return;}}}catch{}return raw.apply(g,arguments);};
   try{return od.apply(this,arguments);}finally{g.drawImage=raw;}};
  f.__r25=1;for(const k in od)try{f[k]=od[k];}catch{}SSSGame.draw=f;hk++;}catch{}}
 // ---------- 10 BOSS ----------
 const BS=new WeakMap(),DEB=[],LS={};
 function bst(b){let s=BS.get(b);if(!s){s={open:0,dead:{},ph:-1,fade:1,prev:null};BS.set(b,s);}return s;}
 const charging=()=>{if(window.__ch10||window.__rig25ch)return true;try{if((beams||[]).some(b=>b&&b.age<b.warn))return true;}catch{}try{const t=window.__tele75;if(t&&(t.t||t.at)&&T()-(t.t||t.at)<.5)return true;}catch{}return false;};
 const PHC=[null,'#ff7a2e','#ff2e6e'];
 // b: boss · m: meta boss82 (m.id) · ph: pha 0..2 · (x,y,S): khung boss82 đã tính
 function drawBoss(g,b,m,ph,x,y,S){if(!ON('RIG25BOSS'))return false;const R=J.boss[m&&m.id];if(!R)return false;
  const kind=R.kind,ci=R.core.img[Math.min(2,ph)]||R.core.img[0],cI=im(ci),wI=im(R.wing.img);if(!ok(cI)||!ok(wI))return false;
  const st=bst(b),now=T(),dt=Math.min(.05,Math.max(0,now-(st.lt||now)));st.lt=now;LS[m.id]=S;/* khung S boss82 (P0-3) */
  st.open+=((charging()?1:0)-st.open)*Math.min(1,dt*7);
  if(st.ph!==ph){if(st.ph>=0){st.prev=st.ci;st.fade=0;}st.ph=ph;}st.ci=ci;st.fade=Math.min(1,st.fade+dt*3);
  // cánh: còn sống? (theo part trái / phải)
  let alive={'-1':true,'1':true},pl=null,pr=null;try{const ps=(b.parts||[]).filter(p=>p);for(const p of ps){if(p.x<b.x)pl=pl||p;else pr=pr||p;}
   if(pl)alive['-1']=!(pl.dead||pl.hp<=0);if(pr)alive['1']=!(pr.dead||pr.hp<=0);if(m.w3&&ph>=2&&!ps.some(p=>!p.dead&&p.hp>0)){alive['-1']=alive['1']=false;}}catch{}
  // tỉ lệ + vị trí
  let s,ox,oy,C=R.core;if(kind==='auto'){s=S/C.w;ox=x-S/2;oy=y-S/2;}
  else if(C.fit2){/* boss tấm GPT: dáng đúng phase1.png (fit2, căn bằng rig25_fit3.py), phóng quanh tâm khung để bề ngang thấy nằm trong dải P0 330–370 px (T38c) */
   const z=C.vis&&window.RIG25ZOOM!==false?clamp(S*.95,330,370)/(S*C.vis):1;s=S*C.fit2.k*z;ox=x+(S*C.fit2.ox-S/2)*z;oy=y+(S*C.fit2.oy-S/2)*z;}
  else{const bb=R.bb;s=S*.95/bb.w;ox=x-bb.cx*s;oy=y-bb.cy*s;}
  // gồng: boss tấm GPT mở quanh khớp trên-trong (openDeg) + trượt ra ngoài (slide); Tinh Vân chỉ trượt ngang (slideX) + xoay ≤ 3°
  const P=R.wing,idle=window.__rig25still?0:Math.sin(now*1.9)*2*D2R,rest=(P.rest||0)*D2R,hng=!!P.hinge,opA=st.open*(R.openDeg!=null?R.openDeg:11)*D2R,sl=st.open*((R.slide||0)+(R.slideX||0))/s;
  g.save();g.translate(ox,oy);g.scale(s,s);
  const wing=sd=>{if(!alive[String(sd)]){if(!st.dead[sd]){st.dead[sd]=1;detach(b,R,wI,ox,oy,s,sd,idle+rest+(hng?0:opA),sl,hng?opA:0);}return;}st.dead[sd]=0;const ax=sd>0?P.anchor[0]+sl:C.w-P.anchor[0]-sl;piece(g,P,wI,ax,P.anchor[1],sd,idle+rest+(hng?0:opA),hng?opA:0);};
  for(const z of R.z){if(z==='core'){if(st.fade<1&&st.prev&&st.prev!==ci){const pI=im(st.prev);if(ok(pI)){const a0=g.globalAlpha;g.globalAlpha=a0*(1-st.fade);g.drawImage(pI,0,0,C.w,C.h);g.globalAlpha=a0*st.fade;g.drawImage(cI,0,0,C.w,C.h);g.globalAlpha=a0;}else g.drawImage(cI,0,0,C.w,C.h);}else g.drawImage(cI,0,0,C.w,C.h);
     if(kind==='gpt'&&ph>0){const tI=tinted(ci,PHC[ph]);if(tI){g.save();g.globalCompositeOperation='lighter';g.globalAlpha*=(ph===1?.15:.22)+.04*Math.sin(now*4);g.drawImage(tI,0,0,C.w,C.h);g.restore();}}}
   else{wing(1);wing(-1);}}
  g.restore();CNT.boss++;CNT.bossOpen=Math.max(CNT.bossOpen,st.open);return true;}
 // cánh rời: mảnh cánh thật bung khỏi khớp, xoay chậm, trôi ra mép màn, mờ dần ~1,3 s + nổ dây chuyền ở khớp
 function detach(b,R,wI,ox,oy,s,sd,ang,sl,opA){const P=R.wing,C=R.core,ax=sd>0?P.anchor[0]+sl:C.w-P.anchor[0]-sl;const jx=ox+ax*s,jy=oy+P.anchor[1]*s;
  DEB.push({im:wI,P,s,sd,x:jx,y:jy,ang,opA:opA||0,va:sd*.9,vx:sd*150,vy:30,t:0,boom:[0,.08,.17,.27,.38].map((d,k)=>({d,x:jx+sd*(k*14+rnd()*10),y:jy+(rnd()-.5)*30,r:18+rnd()*16}))});CNT.det++;
  if(DEB.length>6)DEB.shift();try{if(window.L6309&&L6309.shk)L6309.shk(4);}catch{}}
 function drawDebris(g){if(!DEB.length)return;const now=T();for(let k=DEB.length-1;k>=0;k--){const d=DEB[k],dt=Math.min(.05,Math.max(0,now-(d.lt||now)));d.lt=now;d.t+=dt;if(d.t>1.3){DEB.splice(k,1);continue;}
  d.x+=d.vx*dt;d.y+=d.vy*dt;d.vx*=1+dt*.6;d.ang+=d.va*dt;const a=d.t<.8?1:1-(d.t-.8)/.5;
  g.save();g.globalAlpha=a;g.translate(d.x,d.y);g.scale(d.s,d.s);piece(g,d.P,d.im,0,0,d.sd,d.ang,d.opA);g.restore();
  g.save();g.globalCompositeOperation='lighter';for(const e of d.boom){const u=(d.t-e.d)/.32;if(u<0||u>1)continue;const r=e.r*(.5+u);g.globalAlpha=(1-u)*.9;g.drawImage(u<.35?GLOW.w:GLOW.o,e.x-r,e.y-r,r*2,r*2);}g.restore();}}
 function hookDebris(){try{if(typeof VisualFX==='undefined'||VisualFX.__r25)return;const od=VisualFX.draw;VisualFX.draw=function(){const r=od.apply(this,arguments);try{if(ON('RIG25BOSS')&&typeof ctx!=='undefined')drawDebris(ctx);}catch{}return r;};VisualFX.__r25=1;}catch{}}
 // ---------- 13 CHIẾN CƠ: giật mũi khi bắn loạt nặng + nhún hở lõi khi vào Bạo Tẩu ----------
 const SH={k:0,dip:-9,lsup:0,ln:0};
 function hookShip(){try{if(typeof SuperGame==='undefined'||!SuperGame.drawShip||SuperGame.drawShip.__r25)return;const od=SuperGame.drawShip;
  const f=function(id,rot){if(!ON('RIG25SHIP')||typeof ctx==='undefined'||typeof player==='undefined'||(typeof mode!=='undefined'&&mode!=='play'))return od.apply(this,arguments);
   const now=T(),dt=Math.min(.05,Math.max(0,now-(SH.lt||now)));SH.lt=now;let n=0;try{for(const q of shots)if(!q.gearKind&&(q.age||0)<.03)n++;}catch{}
   if(n>=4&&n>SH.ln)SH.k=Math.min(2,1.5+n*.05);SH.ln=n;SH.k*=Math.pow(.0008,dt);
   let sup=0;try{sup=superTime>0?1:0;}catch{}if(sup&&!SH.lsup)SH.dip=now;SH.lsup=sup;const u=now-SH.dip,dip=u<.3?Math.sin(u/.3*Math.PI):0;
   if(SH.k<.05&&dip<=0)return od.apply(this,arguments);
   const px=player.x,py=player.y;ctx.save();ctx.translate(px,py+SH.k);if(dip>0)ctx.scale(1+.05*dip,1-.07*dip);ctx.translate(-px,-py);let r;try{r=od.apply(this,arguments);}finally{ctx.restore();}
   if(dip>0){try{ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=.55*dip;const R0=26+18*dip;ctx.drawImage(GLOW.c,px-R0,py-R0*.6,R0*2,R0*2);ctx.restore();}catch{}}CNT.ship++;return r;};
  f.__r25=1;for(const k in od)try{f[k]=od[k];}catch{}SuperGame.drawShip=f;}catch{}}
 // ---------- TÀU CON: mũi xoay về mục tiêu ±16° (đường đạn / hitbox giữ nguyên) ----------
 const PA={L:0,R:0},PT={};
 function podAng(sdk,x,y){if(!ON('RIG25POD'))return 0;const now=T(),dt=Math.min(.05,Math.max(0,now-(PT[sdk]||now)));PT[sdk]=now;let best=null,bd=1e9;
  try{if(typeof boss!=='undefined'&&boss&&boss.hp>0&&boss.y<y){best=boss;bd=0;}}catch{}
  if(!best)try{const E=typeof enemies!=='undefined'?enemies:[];const n=Math.min(E.length,40);for(let k=0;k<n;k++){const e=E[k];if(!e||e.dead||e.y>=y-10)continue;const d=(e.x-x)*(e.x-x)+(e.y-y)*(e.y-y);if(d<bd){bd=d;best=e;}}}catch{}
  const tg=best?clamp(Math.atan2(best.x-x,y-best.y),-16*D2R,16*D2R)/* T38b: ±16° */:0;PA[sdk]+=(tg-PA[sdk])*Math.min(1,dt*8);if(Math.abs(PA[sdk])>.02)CNT.pod++;return PA[sdk];}
 // ---------- Hợp Thể: lắp ráp 1,0 s trên vòng ma trận + chờ thở ----------
 const HT={cv:null,i:-1,t0:-9,raf:0,fx:[]};
 /* V2.6-C: chỉ số Chiến Thần đọc thẳng data-ct do v197 ghi (trước suy từ background-position, kẹp 0..6 → CT8 ra hình CT7) */
 function htIdx(pic){const v=parseInt(pic&&pic.dataset?pic.dataset.ct:'',10);return isNaN(v)?-1:clamp(v,0,(window.NCT||7)-1);}
 function htFrame(){HT.raf=0;const cv=HT.cv;/* V2.6-C screenGate: màn Hợp thể ẩn / rời DOM → dừng hẳn vòng vẽ (trước vẫn chạy rAF suốt trận) */if(!cv||!cv.isConnected||document.hidden||!cv.offsetParent)return;HT.raf=requestAnimationFrame(htFrame);
  const W=cv.clientWidth,H=cv.clientHeight;if(!W||!H)return;const dpr=lite()?1:Math.min(1.5,window.devicePixelRatio||1);if(cv.width!==Math.round(W*dpr)||cv.height!==Math.round(H*dpr)){cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);}
  const g=cv.getContext('2d');g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,W,H);const now=T(),u=now-HT.t0,i=HT.i;if(i<0)return;
  const asm=u>=0&&u<1?u:null,op=u>=.7&&u<1.6?ease((u-.7)/.2)*(1-clamp((u-1.1)/.5,0,1)*.6):(u>=1.6?.4:0);
  let sx=0,sy=0;if(u>=.7&&u<.9){const a=(1-(u-.7)/.2)*5;sx=(rnd()-.5)*a;sy=(rnd()-.5)*a;}
  drawCT(g,i,W/2+sx,H*.5+sy,H*1.02,{t:now,bank:0,open:op,react:op>0?op:.25,asm});
  if(window.V24EAPI&&V24EAPI.htDraw(g,W,H,u,i)){/* V2.4-E: pháp trận / chữ thập / sóng / vòm */}
  else if(u>=.7&&u<1.15){const v=(u-.7)/.45;g.save();g.globalCompositeOperation='lighter';g.strokeStyle=CTCOL[i];g.lineWidth=4*(1-v)+1;g.globalAlpha=1-v;g.beginPath();g.ellipse(W/2,H*.5,20+W*.5*v,(20+W*.5*v)*.55,0,0,Math.PI*2);g.stroke();
   for(let k=0;k<8;k++){const a=k/8*Math.PI*2+.3,r=30+v*90;g.globalAlpha=(1-v)*.9;g.drawImage(GLOW.o,W/2+Math.cos(a)*r*1.2-6,H*.36+Math.sin(a)*r*.5-6,12,12);}g.restore();}}
 /* V2.6-C: htMount do v197 gọi ĐỒNG BỘ ngay sau khi dựng màn (bỏ quét 0,7 s → hết chớp ảnh atlas cũ rồi mới nhảy sang rig) */
 function htScan(){try{if(!ON('RIG25HT'))return false;const hero=document.querySelector('.ht197 .ht-hero');if(!hero)return false;const pic=hero.querySelector('.ht-pic');if(!pic)return false;const i=htIdx(pic);if(i<0||!J.ct[String(i+1)])return false;
  let cv=hero.querySelector('canvas.r25cv');if(!cv){NCV++;cv=document.createElement('canvas');cv.className='r25cv';hero.appendChild(cv);}
  cv.style.cssText=`position:absolute;pointer-events:none;left:${pic.offsetLeft}px;top:${pic.offsetTop}px;width:${pic.offsetWidth}px;height:${pic.offsetHeight}px;z-index:3`;pic.style.opacity='0';
  if(HT.cv!==cv||HT.i!==i){HT.cv=cv;if(HT.i!==i){HT.t0=-9;}HT.i=i;}/* V2.6-C: đổi chọn = hiện ngay dạng đã lắp, chỉ bấm HỢP THỂ mới chạy lắp ráp 1 s */
  const mx=document.getElementById('ht-x');if(mx&&!mx.__r25){mx.__r25=1;mx.addEventListener('click',()=>{if(/HỢP THỂ|CƯỜNG HÓA/i.test(mx.textContent))HT.t0=T();},true);}
  if(!HT.raf)HT.raf=requestAnimationFrame(htFrame);return true;}catch{return false;}}
 // ---------- Đồ Giám (Bách khoa): ảnh ghép sạch lõi + cánh + tay cho CT2/3/5/6 ----------
 function dg(){try{if(!ON('RIG25DG')||typeof CODEX7_IMG==='undefined')return;for(const i of [2,3,5,6]){const k='ct'+i+'_full';if(SRC[k])CODEX7_IMG['r'+(i-1)+'b']=SRC[k];}}catch{}}
 const CNT={ct:0,boss:0,bossOpen:0,det:0,ship:0,pod:0};
 function tick(){hookCT();hookDebris();hookShip();try{preTint();}catch{}}
 dg();setTimeout(preTint,800);setInterval(tick,700);setTimeout(tick,0);
 return {img:nm=>im(nm),lastS:id=>LS[id],ncv:()=>NCV,drawDebris,pa:()=>({L:PA.L,R:PA.R}),drawCT,drawBoss,shot,podAng,prebake,WT,AT,arm:()=>ARM,recoil:i=>cst(i).arm.map(a=>a.x),cnt:()=>Object.assign({},CNT,{deb:DEB.length}),J,ok:()=>Object.keys(SRC).every(n=>ok(im(n))),htReplay:()=>{HT.t0=T();},htMount:htScan,htI:()=>HT.i};
})();
window.RIG25API=RIG25;
