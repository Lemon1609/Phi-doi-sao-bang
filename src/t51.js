'use strict';
// T51 · rà soát đồ họa & bố cục (chủ dự án 05/12 21:28 + bổ sung 21:33). 0 đổi sát thương / kinh tế.
//  Sảnh gọn (v30b: đỉnh 3+3, TIỆN ÍCH, bệ nút mới, BỘ 1–3/LƯU chuyển vào Kho — ở đây) · cánh Bạo Tẩu (odw30: neo vai + sát hông, bản alpha hết khối đen ở Sảnh)
//  · nền trận sáng (tran307 lớp tối .30, pkc26 viền vách + khí quyển) · đạn địch 3 lớp (dq309) · cỡ đạn chính > tàu con > tên lửa (set01 + dan307 + tb309), tên lửa ra 2 bên (gear_fx_v3)
//  · Sảnh: tàu con ra ngoài rìa cánh, nút ‹ › sát mép.
//  Tắt toàn bộ: window.T51=false · riêng: T51LOB · T51KHO · T51WING · T51BG · T51DQ · T51SZ · T51MIS · T51POD
(()=>{
 if(window.T51===false)return;
 const ON=k=>window.T51!==false&&(!k||window[k]!==false);
 const H5=document.documentElement,$=s=>document.querySelector(s);
 const md=()=>{try{return mode;}catch{return '';}};
 const CNT={kho:0,ld:0,pod:0,mk:0};
 // ---------- CSS ----------
 const N=':not('+'#_t51'.repeat(200)+')';const P='html.t51 body'+N;
 const css=`
${P} #lob30.t51 .c30{top:calc(var(--sat42,0px) + 66px)!important;flex-direction:row!important;gap:10px!important;align-items:flex-start!important}
${P} #lob30.t51 .c30L{left:10px!important}${P} #lob30.t51 .c30R{right:10px!important;left:auto!important}
${P} #lob30.t51 .dc30{width:46px!important;height:48px!important}${P} #lob30.t51 .dc30 :is(i,img){width:44px!important;height:46px!important}
${P} #lob30.t51 .dc30 small{font-size:7.8px!important;top:calc(100% - 3px)!important}
${P} #lob30.t51 .c30R .dc30 small{color:#eaf6ff!important}${P} #lob30.t51 .c30R .dc30[data-l30="go:chest"] small{color:#ffe9a8!important}
${P} #lob30.t51 .dk30.dk51{aspect-ratio:780/262!important}
${P} #lob30.t51 .dk51 .dk30-b b{font-size:12px!important;letter-spacing:.4px}
#mo51{position:fixed;inset:0;z-index:2147483300;background:rgba(6,13,26,.72);display:grid;place-items:center}
#mo51[hidden]{display:none}
#mo51 .mo51c{width:min(340px,88vw);padding:12px 12px 14px;border-radius:12px;background:linear-gradient(#0f2347,#0a162b);box-shadow:inset 0 0 0 1.5px #4CC3FF88,0 10px 30px #000c;clip-path:polygon(14px 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%,0 14px);animation:mo51 .14s ease-out}
@keyframes mo51{from{opacity:0;scale:.94}to{opacity:1;scale:1}}
#mo51 .mo51h{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px}
#mo51 .mo51h b{font-weight:900;font-size:14px;line-height:1;letter-spacing:1px;color:#ffe08a;text-shadow:0 1px 2px #000}
#mo51 .mo51h i{font-style:normal;width:30px;height:30px;display:grid;place-items:center;border-radius:7px;background:linear-gradient(#2f6fd0,#0d2c66);box-shadow:inset 0 0 0 1.5px #4CC3FF;color:#fff;font-weight:900;cursor:pointer}
#mo51 .mo51g{display:grid;grid-template-columns:repeat(3,1fr);gap:9px}
#mo51 .mo51b{display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 4px 9px;border-radius:9px;background:linear-gradient(#1b3c74,#102650);box-shadow:inset 0 0 0 1px #8fb6e655;cursor:pointer;transition:scale .08s}
#mo51 .mo51b:active{scale:.94}
#mo51 .mo51b i{width:40px;height:40px;display:grid;place-items:center}#mo51 .mo51b i :is(img,svg){width:100%;height:100%;object-fit:contain}
#mo51 .mo51b b{font-weight:900;font-size:10px;line-height:1.1;color:#eaf6ff;text-align:center;letter-spacing:.3px}
#mo51 .mo51b.lk{filter:saturate(.25) brightness(.7)}

${P} .h1-stage .h1-chev.l{left:0!important;translate:none!important}
${P} .h1-stage .h1-chev.r{right:0!important;left:auto!important;translate:none!important}
${P} .h1-stage .h1-chev{opacity:.92}
#ld51{position:fixed;z-index:2147482000;left:50%;translate:-50% 0;display:flex;align-items:center;gap:5px;padding:4px 7px;border-radius:8px;background:linear-gradient(#10264c,#0a162b);box-shadow:inset 0 0 0 1px #4CC3FF66,0 2px 6px #0009;pointer-events:auto}
#ld51[hidden]{display:none}
#ld51 em{font-weight:900;font-size:8.5px;line-height:1;font-style:normal;letter-spacing:.6px;color:#9fd8ff;margin-right:2px;white-space:nowrap}
#ld51 [data-l51]{width:44px;height:24px;display:grid;place-items:center;border-radius:5px;clip-path:polygon(6px 0,100% 0,100% calc(100% - 6px),calc(100% - 6px) 100%,0 100%,0 6px);background:linear-gradient(#25406d,#0f1f3c);box-shadow:inset 0 0 0 1px #8fb6e655;cursor:pointer;transition:scale .08s}
#ld51 [data-l51]:active{scale:.93}
#ld51 [data-l51] b{font-weight:900;font-size:9.5px;line-height:1;color:#dff1ff;text-shadow:0 1px 2px #000}
#ld51 [data-l51].on{background:linear-gradient(#2a8fd6,#13417a);box-shadow:inset 0 0 0 1px #7ff0ff}
#ld51 [data-l51].on b{color:#fff}
#ld51 [data-l51="s"] b{color:#8dffcf}
#ld51 [data-l51].em b{opacity:.55}
`;
 try{const st=document.createElement('style');st.id='t51-css';st.textContent=css;(document.head||H5).appendChild(st);}catch{}
 H5.classList.add('t51');
 // ---------- Kho: BỘ 1–3 / LƯU (chuyển từ Sảnh) ----------
 let ld=null;
 function mkLd(){ld=document.createElement('div');ld.id='ld51';ld.hidden=true;ld.innerHTML='<em>BỘ TRANG BỊ</em>'+['0','1','2','s'].map(k=>`<div role="button" data-l51="${k}"><b>${k==='s'?'LƯU':'BỘ '+(+k+1)}</b></div>`).join('');
  ld.addEventListener('click',e=>{const b=e.target.closest('[data-l51]');if(!b)return;e.stopPropagation();const o=$('#lob22 [data-l22="ld:'+b.dataset.l51+'"]');CNT.ld++;try{o&&o.click();}catch{}setTimeout(()=>{try{if(typeof Hub40!=='undefined'&&Hub40.render)Hub40.render();}catch{}sync();},60);});
  document.body.appendChild(ld);}
 function sync(){if(!ld)return;for(const k of ['0','1','2','s']){const o=$('#lob22 [data-l22="ld:'+k+'"]'),n=ld.querySelector('[data-l51="'+k+'"]');if(o&&n){n.classList.toggle('on',o.classList.contains('on'));n.classList.toggle('em',o.classList.contains('em'));}}}
 function khoTick(){if(!document.body)return;if(!ON('T51KHO')||!window.__t51lob){if(ld)ld.hidden=true;return;}if(!ld)mkLd();
  let show=false,top=0;const m=md();if(m!=='play'&&m!=='pause'&&H5.classList.contains('kho30')&&!window.__modal42){const hub=$('#hub40');const lk=hub&&!hub.hidden&&$('#hb-body .hb-doll .u1lk');if(lk){const r=lk.getBoundingClientRect();if(r.width&&r.top>200){show=true;top=Math.round(r.top-38);}}}
  if(ld.hidden!==!show)ld.hidden=!show;if(show){const v=top+'px';if(ld.style.top!==v)ld.style.top=v;sync();CNT.kho++;}}
 setInterval(()=>{try{khoTick();}catch{}},400);
 // ---------- Sảnh: tàu con ra ngoài rìa cánh ----------
 // khoảng cách tàu con: Sảnh +32 px (khỏi giữa cánh) · trong trận lúc Bạo Tẩu +7 px (T51b, chủ dự án 06/12 07:58)
 function fallback(){let upper=false;try{upper=player.y<H/2;}catch{}return (window.V22!==false&&window.FORM22!==false)?Math.min(window.SPMAX22||100,Math.max(upper?52:62,(window.__half22||0)*(window.__L42&&window.SCALE42!==false?1.22:1)*(window.SZ221!==false?(window.__sz221||1):1)+(window.__podh22||20)+(window.GAP22||10))):0;}
 function bt(){try{return superTime>0;}catch{return false;}}
 function inPlay(){const m=md();return m==='play'||m==='pause';}
 function hookPod(){const o=window.SET01SP;if(typeof o!=='function'||o.__t51)return;const f=function(){const v=o.apply(this,arguments);try{if(ON('T51POD')){
   if(window.HANGAR_DEMO&&!inPlay()){const b=v||fallback();if(b){CNT.pod++;return b+((window.T51PODX??6));}}
   else if(inPlay()&&bt()){const b=v||fallback();if(b){CNT.podBT=(CNT.podBT||0)+1;return b+(window.T51PODBT??7);}}}}catch{}return v;};f.__t51=1;window.SET01SP=f;}
 setInterval(()=>{try{hookPod();}catch{}},1000);hookPod();
 // Bạo Tẩu (Sảnh + trận): cánh 'lighter' vẽ trong lượt chiến cơ, sau tàu con → phủ mờ tàu con. Hoãn lượt vẽ tàu con (TB309.pod trả true = đã vẽ, đường cũ không vẽ thêm)
 // tới ngay sau thân chiến cơ → tàu con nằm TRÊN cánh, mỗi khung vẽ đúng 1 lần. Nếu khung đó không có lượt chiến cơ (robot / hợp thể) thì không hoãn; lượt còn sót được xả ở lớp hiệu ứng.
 const PQ=[];let re=false,shipT=0;
 function defer(){try{if(!ON('T51POD')||!bt())return false;if(typeof activeRobot!=='undefined'&&activeRobot)return false;if(performance.now()-shipT>120)return false;return inPlay()||(window.HANGAR_DEMO&&!inPlay());}catch{return false;}}
 function flush(op){if(!PQ.length)return;re=true;try{for(const q of PQ)op.apply(TB309,q);CNT.podTop=(CNT.podTop||0)+PQ.length;}catch{}re=false;PQ.length=0;}
 let OP=null;
 function hookPodDraw(){if(typeof TB309==='undefined'||!TB309.pod||TB309.pod.__t51)return;const op=OP=TB309.pod;const f=function(c,i,p,sp,demo){if(!re&&defer()&&PQ.length<4){PQ.push([c,i,Object.assign({},p),sp,demo]);return true;}return op.apply(this,arguments);};f.__t51=1;TB309.pod=f;
  if(typeof SuperGame!=='undefined'&&SuperGame.drawShip&&!SuperGame.drawShip.__t51p){const od=SuperGame.drawShip;const g=function(){const r=od.apply(this,arguments);shipT=performance.now();try{flush(op);}catch{}return r;};for(const k of Object.keys(od))g[k]=od[k];g.__t51p=1;SuperGame.drawShip=g;}}
 setInterval(()=>{try{hookPodDraw();}catch{}},1000);
 try{FXHOOK26C(()=>{if(PQ.length&&OP)flush(OP);},'t51pod');}catch{}
 // ---------- đạn chính: bề ngang theo bậc ----------
 const TI={thuong:0,luc:1,lam:2,tim:3,tim5:3,ss:3},MW=[14,17,20,24];
 function mainK(s,wS,h){if(!ON('T51SZ')||!s||s.bt307||!(wS>0)||!(h>0))return 1;let t=3;try{const v=TI[(window.Dan299&&Dan299.tierOf(s.art28))||'tim'];if(v!=null)t=v;}catch{}
  let k30=1;try{const k=window.V30A&&window.VB30&&VB30.sz&&VB30.sz[s.art28];if(k)k30=k;}catch{}let f=MW[t]/(wS*k30);if(h*k30*f>64)f=64/(h*k30);CNT.mk++;return f;}
 window.T51API={on:ON,mainK,cnt:()=>Object.assign({},CNT)};
})();
