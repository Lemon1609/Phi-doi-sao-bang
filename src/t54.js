/* T54 · 2 hiệu ứng VFX ngắn (ảnh GPT 135759 / 135760), Object Pool cố định, vẽ 'lighter', 0 shadowBlur / filter.
   (1) Chớp biến hình Bạo Tẩu: đúng 1 lần lúc activateSuper đưa superTime 0 → >0 trong trận; tâm tại chiến cơ, scale .3 → 1 (cuối ≈ 320 px), xoay 0 → 20°, α 1 → 0 trong 0,45 s.
   (2) Cầu nổ lửa cam 1×4 thay nổ quái cũ (l5309 NO309): 4 khung chạy lần lượt ~0,30 s, góc xoay ngẫu nhiên, cỡ theo bán kính quái; tinh anh / quái lớn nổ chuỗi 3 cầu, boss 5 cầu lệch tâm trong ~0,6 s.
   Tắt: window.T54=false · riêng T54FLASH / T54NO (T54NO=false trả nổ cũ NO309). Số: window.T54K = {flash:320,...}. */
(()=>{
 if(window.T54===false)return;
 const I=window.T54_IMG||{};if(!I.flash||!I.fire)return;
 const K=Object.assign({flash:320,fT:.45,spin:20*Math.PI/180,nT:.30,nK:4.2,max:40,maxLight:14},window.T54K||{});
 const T=()=>{try{return time;}catch{return performance.now()/1000;}};
 const quiet=()=>{try{return VisualFX.reduced();}catch{return false;}};
 const light=()=>{try{return VisualFX.counts().quality==='light';}catch{return false;}};
 const md=()=>{try{return mode;}catch{return '';}};
 const imgs={};for(const k of ['flash','fire']){const im=new Image();im.src=I[k];imgs[k]=im;}
 const ok=k=>imgs[k]&&imgs[k].complete&&imgs[k].naturalWidth>0;
 // ---- pool cố định ----
 const P=[];for(let i=0;i<K.max;i++)P.push({on:0,x:0,y:0,t0:0,d:0,a:0});
 let FL={on:0,x:0,y:0,t0:0},n=0,cntNo=0,cntFl=0,cntChain=0;
 function spawn(x,y,d,t0){const cap=light()?K.maxLight:K.max;let f=null;for(let i=0;i<cap;i++)if(!P[i].on){f=P[i];break;}
   if(!f){f=P[(n++)%cap];}f.on=1;f.x=x;f.y=y;f.d=d;f.t0=t0;f.a=Math.random()*6.2832;cntNo++;}
 function boom(e){if(window.T54NO===false||quiet()||!e||e.__t54||e.rescue28)return;e.__t54=1;let isB=false,isP=false;try{isB=e===boss;isP=!!e.bossPart;}catch{}
   const R=e.r||(e.w?e.w*.5:0)||(isB?70:22),t=T(),big=!!(e.elite||e.large);
   if(isB||isP||big){const N=isB?5:3,dl=isB?.075:.15,dd=Math.min(isB?200:150,Math.max(70,R*(isB?2.4:3.2)));cntChain++;
     for(let i=0;i<N;i++){const ox=i?(Math.random()*2-1)*R*(isB?.8:.55):0,oy=i?(Math.random()*2-1)*R*(isB?.5:.4):0;spawn(e.x+ox,e.y+oy,dd*(i?.85+Math.random()*.3:1.1),t+i*dl);}}
   else spawn(e.x,e.y,Math.max(46,R*K.nK),t);}
 function flash(){if(window.T54FLASH===false||quiet())return;FL.on=1;FL.t0=T();try{FL.x=player.x;FL.y=player.y;}catch{FL.x=240;FL.y=700;}cntFl++;}
 function draw(){const g=ctx,t=T();let any=FL.on||0;if(!any){for(let i=0;i<K.max;i++)if(P[i].on){any=1;break;}}if(!any)return;
   g.save();g.globalCompositeOperation='lighter';
   if(FL.on&&ok('flash')){const u=(t-FL.t0)/K.fT;if(u<0||u>=1)FL.on=0;else{const e=1-Math.pow(1-u,3),s=(.3+.7*e)*K.flash,al=1-u*u*(3-2*u);try{FL.x=player.x;FL.y=player.y;}catch{}
     g.save();g.globalAlpha=al;g.translate(FL.x,FL.y);g.rotate(K.spin*e);g.drawImage(imgs.flash,-s/2,-s/2,s,s);g.restore();}}
   if(ok('fire')){const im=imgs.fire,cw=im.naturalWidth/4,ch=im.naturalHeight;
     for(let i=0;i<K.max;i++){const f=P[i];if(!f.on)continue;const u=(t-f.t0)/K.nT;if(u<0){continue;}if(u>=1){f.on=0;continue;}
       const k=Math.min(3,(u*4)|0),d=f.d;g.save();g.translate(f.x,f.y);g.rotate(f.a);g.globalAlpha=k===3?1-(u*4-3)*.6:1;g.drawImage(im,k*cw,0,cw,ch,-d/2,-d/2,d,d);g.restore();}}
   g.restore();}
 function hook(){
   try{if(typeof kill==='function'&&!kill.__t54){const ok0=kill;const f=function(e){const was=e&&!e.dead;const r=ok0.apply(this,arguments);try{if(was&&e.dead)boom(e);}catch{}return r;};f.__t54=1;kill=f;}}catch{}
   try{if(typeof activateSuper==='function'&&!activateSuper.__t54){const oa=activateSuper;const f=function(){const b=(typeof superTime==='number')?superTime:0;const r=oa.apply(this,arguments);try{if(md()==='play'&&b<=0&&superTime>0)flash();}catch{}return r;};f.__t54=1;activateSuper=f;}}catch{}
   try{if(typeof VisualFX!=='undefined'&&!VisualFX.__t54){VisualFX.__t54=1;const vd=VisualFX.draw;VisualFX.draw=function(){const r=vd.apply(this,arguments);try{if(md()==='play'||FL.on)draw();}catch{}return r;};}}catch{}
   if(window.T54NO!==false)window.NO309=false;}
 hook();setTimeout(hook,0);setTimeout(hook,1500);
 window.T54API={flash,boom,cnt:()=>({no:cntNo,fl:cntFl,chain:cntChain,live:P.filter(p=>p.on).length,flash:FL.on}),pool:P,K};
})();
