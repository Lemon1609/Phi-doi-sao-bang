window.PKC26_IMG={"bg_clouds":"assets/47a869f0914a.webp","bg_orbit":"assets/2f33d8800554.webp","bg_skycity":"assets/43b5b3eb80ab.webp","bg_valley":"assets/3df565654708.webp","bg_ice_cliffs":"assets/bg/bg_ice_cliffs.webp","bg_ice_floor":"assets/bg/bg_ice_floor.webp","bg_lava_cliffs":"assets/bg/bg_lava_cliffs.webp","bg_lava_floor":"assets/bg/bg_lava_floor.webp"};'use strict';
// V2.2.3 · Gói C (T26): NỀN ĐỊA HÌNH PARALLAX. 3 nền (Quỹ Đạo cơ khí đỏ · Thành Phố Mây lam · Thung Lũng lục) nối mép trên–dưới,
//  trôi 75 px/s; lớp mây (độ sáng → alpha, α ≤ .28) trôi ×1,55. Bạo Tẩu ×1,85, Xung Kích S (pkb25 __surgeS25) ×3,2, đổi tốc mượt.
//  Chiến dịch: chương → nền (1,4 Thung Lũng · 3,5,8,9 Thành Phố Mây · 2,6,7,10 Quỹ Đạo). Vô tận: bắt đầu Thung Lũng, mỗi boss
//  xuất hiện chuyển nền kế tiếp (hòa 1,2 s). Vẽ qua NEN194.draw (v194 gọi PKC26.draw) nên lớp tối tran307, sét l7309, vệt tốc vfx23 vẫn chạy.
//  Chỉ drawImage ảnh nạp sẵn: không tạo canvas, không filter / shadowBlur. Tắt: window.PKC26=false
// V2.4-B: thêm 2 vùng 2 lớp — Vực Dung Nham (lava) · Hẻm Băng (ice): lớp nền bg_<n>_floor ×1,0 + lớp vách bg_<n>_cliffs ×1,65
//  (hành lang giữa trong suốt, không vẽ mây → vẫn 2 lớp toàn màn như vùng cũ). Chương 2,8 Dung Nham · 5,9 Băng.
//  Vô tận xoay 5 vùng theo boss: Thung Lũng → Dung Nham → Mây → Băng → Quỹ Đạo. Tắt riêng 2 vùng mới: window.NEN24B=false
const PKC26=(()=>{
 const A=window.PKC26_IMG||{},IM={},NAMES=['valley','skycity','orbit','lava','ice'];
 const CH0={1:0,4:0,3:1,5:1,8:1,9:1,2:2,6:2,7:2,10:2},CH1={1:0,4:0,3:1,2:3,8:3,5:4,9:4,6:2,7:2,10:2},EROT1=[0,3,1,4,2];
 const TWO={3:1,4:1},CLIFF=1.65;
 const nb=()=>window.NEN24B!==false&&!!A.bg_lava_floor&&!!A.bg_ice_floor;
 const BASE=75,CLOUD=1.55,KBT=1.85,KS=3.2,CA=.28,FADE=1.2;
 const key=k=>TWO[NAMES.indexOf(k)]?k+'_floor':k;
 const im=k=>{const s=A['bg_'+k]||A['bg_'+key(k)];if(!s)return null;let i=IM[k];if(!i){i=new Image();i.decoding='async';i.src=s;IM[k]=i;}return i.complete&&i.naturalWidth?((window.T53!==false&&window.T53BG!==false)?(lift53(k,i)||i):i):null;};
 setTimeout(()=>{for(const n of NAMES)im(n);im('clouds');if(nb()){im('lava_cliffs');im('ice_cliffs');}},1200);

 /* T53 (chủ dự án 06/12): nền địa hình + vách sáng hơn +32 % và bão hòa +30 %, đổi tông xám tối → xanh lam / xanh ngọc vũ trụ — nướng 1 lần
    thành canvas (getImageData ngoài vòng vẽ chính, lazily lúc ảnh nạp xong), trong trận vẫn 1 lệnh drawImage/lớp như cũ. Dung nham chỉ ngả lạnh 50 %.
    Tắt: window.T53=false · riêng nền T53BG=false · hệ số T53K (độ sáng) / T53SAT / T53DIMK (lớp tối) */
 const LIFT={};
 function lift53(k,img){if(LIFT[k]!==undefined)return LIFT[k];LIFT[k]=null;try{const w=img.naturalWidth,h=img.naturalHeight,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.drawImage(img,0,0);
   const d=g.getImageData(0,0,w,h),p=d.data,K=window.T53K??1.10,SA=window.T53SAT??1.3,wm=k.indexOf('lava')===0?.5:1,lr=1-.11*wm,lg=1+.035*wm,lb=1+.16*wm;
   for(let i=0;i<p.length;i+=4){if(p[i+3]<4)continue;const l=p[i]*.3+p[i+1]*.55+p[i+2]*.15;let r=l+(p[i]-l)*SA,gg=l+(p[i+1]-l)*SA,b=l+(p[i+2]-l)*SA;
    r=(r*K+7)*lr;gg=(gg*K+9)*lg;b=(b*K+14)*lb;p[i]=r>255?255:r<0?0:r;p[i+1]=gg>255?255:gg<0?0:gg;p[i+2]=b>255?255:b<0?0:b;}
   g.putImageData(d,0,0);c.naturalWidth=w;c.naturalHeight=h;LIFT[k]=c;}catch{}return LIFT[k];}
 setTimeout(function w53(){try{if(window.T53===false||window.T53BG===false)return;let left=0;for(const n of [...NAMES,'lava_cliffs','ice_cliffs']){if(n.indexOf('_')>0&&!nb())continue;if(!(im(n)&&LIFT[n]))left++;}if(left)setTimeout(w53,1500);}catch{}},1500);
 const S={y:0,yc:0,yk:0,k:1,cur:-1,prev:-1,ft:0,eIdx:0,hadBoss:false,lastLv:-1,lastMode:'',n:0};
 const off=()=>window.PKC26===false||!A.bg_valley;
 function biome(){try{
  const two=nb();
  if(gameMode==='endless')return two?EROT1[S.eIdx%5]:S.eIdx%3;
  if(gameMode==='campaign'){const c=Campaign36.chapter(level)+1,M=two?CH1:CH0;return M[c]!=null?M[c]:0;}
 if(window.V30NEN!==false){let lv=1;try{lv=Math.max(1,level|0);}catch{}const c=Campaign36.chapter(lv)+1,M=two?CH1:CH0;return M[c]!=null?M[c]:0;}/* V3.0-A: Phó bản / Tháp / Thử thách… cũng dùng nền PKC26 theo chương của ải */
 }catch{}return -1;}
 const on=()=>{if(off())return false;try{if(mode!=='play'&&mode!=='pause')return false;}catch{return false;}return biome()>=0;};
 function target(){let k=1;try{const v=window.V24C!==false&&window.V24!==false;if(window.__surgeS25>0||(v&&window.__blitz24))k=v?2.4:KS;else if(superTime>0)k=KBT;if(window.__odwSp>k)k=window.__odwSp;/* V3.0 vá Bộ 6: nền trôi nhanh khi Bạo Tẩu */}catch{}return k*((window.T50!==false&&window.T50SPD!==false)?1.2:1);}/* T50: nền ×1,2 *//* V2.4-C: Xung Kích / bứt tốc đầu Vô tận ×2,4 */
 function layer(img,y,a){const h=Math.round(W*img.naturalHeight/img.naturalWidth);if(!h)return;let o=y%h;if(o<0)o+=h;ctx.globalAlpha=a;
  for(let yy=o-h;yy<H;yy+=h)ctx.drawImage(img,0,yy,W,h);}
 function track(){let md='';try{md=mode;}catch{}
  // vào trận mới (Vô tận): về nền đầu
  try{if(md==='play'&&S.lastMode!=='play'&&S.lastMode!=='pause'&&gameMode==='endless'&&stageTime<2){S.eIdx=0;S.cur=-1;S.hadBoss=false;}}catch{}
  S.lastMode=md;
  try{if(gameMode==='endless'){const b=!!boss;if(b&&!S.hadBoss){S.eIdx++;}S.hadBoss=b;}}catch{}
  const t=biome();if(t!==S.cur){if(S.cur<0){S.cur=t;S.prev=-1;S.ft=0;}else{S.prev=S.cur;S.cur=t;S.ft=FADE;}}}
 function draw(dt,still){if(!on())return false;track();
  const b=im(NAMES[S.cur]);if(!b)return false;
  if(!(dt>0)||dt>.1)dt=.016;
  if(!still){const tk=target();S.k+=(tk-S.k)*Math.min(1,dt*(tk>S.k?6:2.5));const v=BASE*S.k;S.y+=dt*v;S.yc+=dt*v*CLOUD;S.yk+=dt*v*CLIFF;if(S.ft>0)S.ft-=dt;S.n++;}
  ctx.save();try{ctx.globalCompositeOperation='source-over';
   const top=(i,a)=>{let k=null,e=null;if(TWO[i]){k=im(NAMES[i]+'_cliffs');if(k&&B51())e=rim51(NAMES[i]+'_cliffs',k,NAMES[i]==='lava'?[255,178,110]:[190,232,255]);}else if(window.V30NEN!==false){k=steel();if(k&&B51())e=rim51('steel',k,[176,204,255]);}
    if(k)layer(e||k,S.yk,a);};/* T51: vách đã nướng sẵn viền sáng (1 lệnh vẽ như cũ) */
   if(S.ft>0&&S.prev>=0){const p=im(NAMES[S.prev]),a=1-Math.max(0,S.ft)/FADE;if(p)layer(p,S.y,1);top(S.prev,1-a);layer(b,S.y,a);top(S.cur,a);}else{layer(b,S.y,1);top(S.cur,1);}
   if(!TWO[S.cur]&&window.V30NEN===false){const c=im('clouds');if(c)layer(c,S.yc,CA);}
   if(window.V30NEN!==false){const t=tone();if(t){ctx.globalAlpha=t[1]*(B51()?((window.T53!==false&&window.T53BG!==false)?.45:.7):1);ctx.fillStyle=t[0];ctx.fillRect(0,0,W,H);}}
   /* T51: khí quyển gộp vào lớp tối của tran307 (T51API.dim) — không thêm lượt tô toàn màn */
  }catch{}ctx.restore();return true;}
 /* V3.0-A · nền 1 hệ "2 vách cao — rãnh tối": vùng không có vách (Thung Lũng / Thành Mây / Quỹ Đạo) mượn vách băng khử màu + tối thành
    vách thép (dựng 1 lần ngoài trận, khi ảnh vách băng đã tải); mỗi chương 1 lớp tông màu α ≤ .16 (1 lệnh fillRect) */
 /* T51 (chủ dự án 05/12 21:28): nền sáng + sâu hơn — viền sáng mép vách (dựng 1 lần, 'lighter') + lớp khí quyển theo chương ('screen', ảnh 96×192 dựng 1 lần / màu);
    lớp tối tran307 .46 → .30 và tông chương ×.55. Tắt: window.T51BG=false */
 const B51=()=>window.T51!==false&&window.T51BG!==false;
 const RIM={};function rim51(key,b,col){if(RIM[key]!==undefined)return RIM[key];RIM[key]=null;try{const w=b.naturalWidth||b.width,h=b.naturalHeight||b.height,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.drawImage(b,0,0);
   const d=g.getImageData(0,0,w,h),p=d.data,o=g.createImageData(w,h),q=o.data,A=(x,y)=>p[(y*w+x)*4+3],R=6;
   for(let y=0;y<h;y++){/* mép trong (phía hành lang giữa) của vách trái / phải: quét từ giữa ra 2 bên tìm điểm đặc đầu tiên */
    for(const dir of [-1,1]){let x=w>>1;while(x>0&&x<w-1&&A(x,y)<60)x+=dir;if(x<=0||x>=w-1)continue;
     for(let k=0;k<R;k++){const xx=x+dir*k;if(xx<0||xx>=w)break;const i=(y*w+xx)*4,a=A(xx,y);if(a<40)continue;const f=Math.pow(1-k/R,1.6)*(a/255);const l=(p[i]*.3+p[i+1]*.55+p[i+2]*.15)/255;const v=f*(.55+.45*l);q[i]=col[0];q[i+1]=col[1];q[i+2]=col[2];q[i+3]=Math.min(255,255*v);}}}
   const e=document.createElement('canvas');e.width=w;e.height=h;e.getContext('2d').putImageData(o,0,0);g.globalCompositeOperation='lighter';g.globalAlpha=window.T51RIM??((window.T53!==false&&window.T53BG!==false)?1:.85);g.drawImage(e,0,0);c.naturalWidth=w;c.naturalHeight=h;RIM[key]=c;}catch{}return RIM[key];}
 // lớp tối + khí quyển 1 lượt (thay fillRect tối của tran307): tối đều A, giữa trên sáng hơn 40 % (chiều sâu), phủ sắc chương nhẹ ở đỉnh / đáy
 const DIM={};function dim51(A){const at=atm51();if(!at)return null;const T=(window.T53!==false&&window.T53BG!==false);if(T)A*=window.T53DIMK??.78;const k=at.__k+'|'+Math.round(A*100);if(DIM[k])return DIM[k];const c=document.createElement('canvas');c.width=96;c.height=192;const g=c.getContext('2d');
  g.fillStyle=`rgba(4,9,18,${A})`;g.fillRect(0,0,96,192);g.globalCompositeOperation='destination-out';let gr=g.createRadialGradient(48,70,2,48,80,110);gr.addColorStop(0,'rgba(0,0,0,.2)');gr.addColorStop(.6,'rgba(0,0,0,.08)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,96,192);
  g.globalCompositeOperation='source-over';g.drawImage(at,0,0);
  if(T){/* T53: sương khí quyển sáng nhẹ ở trục giữa (hành lang chiến đấu) */let lg=g.createLinearGradient(0,0,96,0);lg.addColorStop(0,'rgba(140,220,255,0)');lg.addColorStop(.5,'rgba(150,226,255,.11)');lg.addColorStop(1,'rgba(140,220,255,0)');g.fillStyle=lg;g.fillRect(0,0,96,192);lg=g.createLinearGradient(0,0,0,192);lg.addColorStop(0,'rgba(120,200,255,.05)');lg.addColorStop(.55,'rgba(120,200,255,0)');lg.addColorStop(1,'rgba(90,230,230,.07)');g.fillStyle=lg;g.fillRect(0,0,96,192);}
  return DIM[k]=c;}
 const ATM={};function atm51(){let c='#2a5cff',c2='#5a2cff';try{const n=NAMES[S.cur];if(n==='lava'){c='#ff6a1e';c2='#ff2a4a';}else if(n==='ice'){c='#2f9bff';c2='#38e0ff';}else{let ch=1;try{ch=gameMode==='endless'?0:Campaign36.chapter(Math.max(1,level|0))+1;}catch{}if(ch===3||ch===6||ch===7||ch===10){c='#7a3cff';c2='#e040fb';}else if(ch===2||ch===8){c='#ff7a2a';c2='#7a3cff';}}}catch{}
  const k=c+c2;if(ATM[k])return ATM[k];const cv=document.createElement('canvas');cv.width=96;cv.height=192;const g=cv.getContext('2d');
  let gr=g.createRadialGradient(48,30,4,48,40,120);gr.addColorStop(0,c+(window.T53!==false&&window.T53BG!==false?'46':'2a'));gr.addColorStop(.5,c+(window.T53!==false&&window.T53BG!==false?'1c':'0c'));gr.addColorStop(1,c+'00');g.fillStyle=gr;g.fillRect(0,0,96,192);
  gr=g.createLinearGradient(0,192,0,90);gr.addColorStop(0,c2+(window.T53!==false&&window.T53BG!==false?'30':'1a'));gr.addColorStop(1,c2+'00');g.fillStyle=gr;g.fillRect(0,0,96,192);
  gr=g.createLinearGradient(0,0,96,0);gr.addColorStop(0,(window.T53!==false&&window.T53BG!==false?'#9fd8ff30':'#9fd8ff18'));gr.addColorStop(.18,'#9fd8ff00');gr.addColorStop(.82,'#9fd8ff00');gr.addColorStop(1,(window.T53!==false&&window.T53BG!==false?'#9fd8ff30':'#9fd8ff18'));g.fillStyle=gr;g.fillRect(0,0,96,192);
  cv.__k=k;return ATM[k]=cv;}
 setTimeout(function w51(){try{if(!B51())return;let left=0;for(const [n,col] of [['lava',[255,178,110]],['ice',[190,232,255]]]){const k=im(n+'_cliffs');if(k)rim51(n+'_cliffs',k,col);else left++;}const st=steel();if(st)rim51('steel',st,[176,204,255]);else left++;if(left)setTimeout(w51,1500);}catch{}},3200);
 let STEEL=null;function steel(){if(STEEL)return STEEL.width?STEEL:null;const b0=im('ice_cliffs'),b=(window.T53!==false&&window.T53BG!==false)?LIFT['ice_cliffs']:b0;if(!b)return null;try{if(mode==='play'||mode==='pause')return null;}catch{}
  const c=document.createElement('canvas');c.width=b.naturalWidth;c.height=b.naturalHeight;const g=c.getContext('2d');g.drawImage(b,0,0);
  try{const d=g.getImageData(0,0,c.width,c.height),p=d.data;for(let i=0;i<p.length;i+=4){const l=(p[i]*.3+p[i+1]*.55+p[i+2]*.15)*((window.T53!==false&&window.T53BG!==false)?.82:.62);p[i]=l*.86;p[i+1]=l*.93;p[i+2]=l*1.05;}g.putImageData(d,0,0);}catch{}
  c.naturalWidth=c.width;c.naturalHeight=c.height;STEEL=c;return c;}
 setTimeout(function w(){if(!steel())setTimeout(w,1500);},2500);
 const TONE={1:['#06281c',.10],2:['#3a0d04',.12],3:['#14062e',.14],4:['#04202a',.12],5:['#03183a',.10],6:['#2e0610',.14],7:['#1c0636',.14],8:['#2a0a02',.16],9:['#020c26',.14],10:['#12001f',.16]};
 function tone(){try{const lv=Math.max(1,level|0);if(gameMode==='endless')return null;return TONE[Campaign36.chapter(lv)+1]||null;}catch{return null;}}
 function full(){if(!on())return false;const t=biome();if(t<0||!im(NAMES[t]))return false;if(S.ft>0&&S.prev>=0&&!im(NAMES[S.prev]))return false;return true;}
 return {on,draw,full,dim51:A=>{try{return B51()?dim51(A):null;}catch{return null;}},state:()=>({on:on(),cur:S.cur>=0?NAMES[S.cur]:'',two:!!TWO[S.cur],yk:Math.round(S.yk),k:Math.round(S.k*100)/100,eIdx:S.eIdx,fade:Math.max(0,S.ft),y:Math.round(S.y),n:S.n}),NAMES,CH:CH1,CH0,CLIFF,speeds:()=>({floor:BASE*S.k,cliffs:TWO[S.cur]?BASE*S.k*CLIFF:0,k:S.k})};
})();
window.PKC26S=PKC26;
