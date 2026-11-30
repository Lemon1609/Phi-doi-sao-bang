'use strict';
// V2.6-B · Bộ #8 Lôi Thần Phong Bạo — icon món thường / SSS + Lôi Cầu (giáp SSS) + cánh mini tàu con khi Bạo Tẩu (Bộ 4/4).
//  Ảnh: window.BO8_IMG (build: claude_tools/v26b_rep.py modules). Tắt: window.BO8=false (đặt trước khi tải); riêng BO8ICO · BO8CAU · BO8WING.
//  Chỉ hình: 0 shadowBlur / filter, sprite dựng sẵn lúc tải; trong trận chỉ drawImage.
window.BO8API=(()=>{
 const on=k=>window.BO8!==false&&window[k]!==false,I=window.BO8_IMG||{},CNT={cau:0,wing:0,ico:0};
 const T=()=>{try{return time;}catch{return performance.now()/1000;}};
 const play=()=>{try{return mode==='play'||mode==='pause';}catch{return false;}};
 // ---------- icon ----------
 const NORM=['storm_a','storm_m','storm_s'],SSS=['sss_storm_aegis','sss_storm_missile','sss_storm_pod'];
 try{if(on('BO8ICO')&&typeof GEAR44_ASSETS!=='undefined'){for(const k of NORM)if(I[k])GEAR44_ASSETS[k+'_icon']=I[k];for(const k of SSS)if(I[k])for(const n of [1,2,3])GEAR44_ASSETS[k+'_icon'+n]=I[k];}}catch(e){console.warn('bo8',e);}
 function hookArt(){if(!on('BO8ICO'))return;if(typeof Progress==='undefined'||!Progress.art)return void setTimeout(hookArt,250);if(Progress.art.__b8)return;
  const css=document.createElement('style');css.id='bo8-css';css.textContent=NORM.filter(k=>I[k]).map(k=>`.gear25-art.gear25-art.b8-${k}{background-image:url(${I[k]})!important;background-size:80% auto!important;background-position:50% 44%!important;background-repeat:no-repeat!important}`).join('');document.head.appendChild(css);
  const o=Progress.art;const f=function(i){let h=o.apply(this,arguments);try{if(i&&NORM.includes(i.variant)&&I[i.variant]){CNT.ico++;h=String(h).replace(/ (g44|a82|evo15|g81)-[a-z0-9_-]+/g,'').replace('class="gear25-art','class="gear25-art b8-'+i.variant);}}catch{}return h;};f.__b8=1;Progress.art=f;}
 setTimeout(hookArt,0);
 // ---------- Lôi Cầu: 3 vành vàng quanh tàu khi giáp SSS Thiên Lôi Thái Cực đang xuất chiến (α ≤ .32) ----------
 const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;};
 let RING=null;
 function ring(){if(RING)return RING;const c=mk(160,160),g=c.getContext('2d');g.translate(80,80);
  for(const [r,w,col] of [[74,2.2,'#ffc82e'],[71,1,'#fff4c2'],[66,1.2,'#18e0ff']]){g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.arc(0,0,r,0,Math.PI*2);g.stroke();}
  g.fillStyle='#ffc82e';for(let i=0;i<6;i++){const a=i*Math.PI/3;g.beginPath();g.arc(Math.cos(a)*74,Math.sin(a)*74,2.6,0,Math.PI*2);g.fill();}return RING=c;}
 const aegisOn=()=>{try{return Gear44.activeId('armor')==='sss_storm_aegis';}catch{return false;}};
 function drawCau(g){if(!on('BO8CAU')||!play()||!aegisOn())return;let p;try{p=player;}catch{return;}if(!p)return;const t=T(),R=ring();
  g.save();g.globalCompositeOperation='lighter';
  for(let i=0;i<3;i++){const s=(.44+i*.1)*(1+.03*Math.sin(t*3+i)),a=t*(i%2?-.9:.7)+i;g.globalAlpha=.32-i*.07;g.save();g.translate(p.x,p.y);g.rotate(a);g.scale(1,.42+i*.12);g.drawImage(R,-80*s,-80*s,160*s,160*s);g.restore();}
  const lc=window.BO8_LC||(I.fx_loi_cau&&(()=>{const m=new Image();m.src=I.fx_loi_cau;return window.BO8_LC=m;})());
  if(lc&&lc.complete&&lc.naturalWidth){g.globalAlpha=.18+.06*Math.sin(t*6);const w=70;g.drawImage(lc,p.x-w/2,p.y-w*.44,w,w*lc.naturalHeight/lc.naturalWidth);}
  g.restore();CNT.cau++;}
 // ---------- Bộ 4/4 Phong Bạo: cánh mini tàu con 0,35× khi Bạo Tẩu ----------
 let WG=null;
 function wingSpr(){if(WG)return WG;const src=(window.EVO21_IMG||{}).wg_storm_s_wing;if(!src)return null;const m=new Image();m.src=src;return WG=m;}
 function set8(){try{const s=V26A.state();return s.set===7&&s.n>=4?s:null;}catch{return null;}}
 function drawWing(g){if(!on('BO8WING')||!play())return;let sup=false;try{sup=superTime>0;}catch{}if(!sup||!set8())return;const im=wingSpr();if(!im||!im.complete||!im.naturalWidth)return;
  let pts=null;try{pts=Battle28.support();}catch{}if(!pts||!pts.length)return;const t=T();g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.7;
  for(const q of pts){if(!q)continue;const w=52*.35*2.2,h=w*im.naturalHeight/im.naturalWidth,fl=1+.08*Math.sin(t*12);g.save();g.translate(q.x,q.y+2);g.scale(fl,1);g.drawImage(im,-w/2,-h/2,w,h);g.restore();}
  g.restore();CNT.wing++;}
 function hookFX(){if(typeof VisualFX==='undefined'||!VisualFX.draw)return void setTimeout(hookFX,300);if(VisualFX.draw.__b8)return;const o=VisualFX.draw;const f=function(){const r=o.apply(this,arguments);try{if(window.BO8!==false&&typeof ctx!=='undefined'){drawCau(ctx);drawWing(ctx);}}catch{}return r;};f.__b8=1;VisualFX.draw=f;}
 setTimeout(hookFX,0);
 return {cnt:()=>Object.assign({},CNT),aegisOn,set8,ring};
})();
