// V2.6-A · HUD siêu thoáng kim loại + cụm nút buồng lái (khung 93621, icon 93622 → window.HUD26_IMG)
//  Chỉ DOM/CSS, 0 canvas mới, 0 filter / backdrop-filter. Đọc trạng thái game mỗi 100 ms, chỉ ghi khi đổi.
//  Tắt: window.HUD26B=false (về HUD dải V2.6-A trước).
// V2.6-C · 3 TẦNG ĐỈNH MÀN (CSS px tính từ mép an toàn): T1 0–42 HUD người chơi (máu · điểm · AUTO/II) · T2 48–74 thanh máu boss · T3 80–112 băng CẢNH BÁO.
//  window.HUDT26C.y(tầng, phần 0..1) → toạ độ canvas trận (đổi CSS → đơn vị canvas, cộng vùng an toàn). play47 (thanh boss) + v24e (băng cảnh báo) đọc ở đây.
window.HUDT26C=(()=>{const T={1:[0,42],2:[48,74],3:[80,112]};const c={t:-1e9,sat:0,top:0,k:1};
 function upd(){const n=performance.now();if(n-c.t<500)return;c.t=n;try{const cv=document.getElementById('game');const r=cv.getBoundingClientRect();c.top=r.top;c.k=(typeof W!=='undefined'&&r.width)?W/r.width:1;}catch{}
  try{const hp=document.getElementById('hp26');c.sat=hp&&hp.offsetParent?Math.max(0,hp.getBoundingClientRect().top-4):0;}catch{}}
 return {T,css:(n,f)=>{upd();const a=T[n];return c.sat+a[0]+(a[1]-a[0])*(f||0);},y:(n,f)=>{upd();const a=T[n];return (c.sat+a[0]+(a[1]-a[0])*(f||0)-c.top)*c.k;},k:()=>{upd();return c.k;},on:()=>window.HUDT26C_OFF!==true};})();
window.HUD26BS=(()=>{
 const on=()=>window.V26!==false&&window.HUD26B!==false&&!!window.HUD26_IMG;
 const play=()=>{try{return mode==='play'||mode==='pause';}catch{return false;}};
 const host=()=>{const p=document.getElementById('pause');return (p&&p.parentNode)||document.fullscreenElement||document.body;};
 const CNT={tick:0,vk:0,wave:0,st:{}};let vars=false,hpE=null,scE=null,wvE=null,ckE=null,btE=null,lastPw=-1,vkT=0,lastW=-1,wT=0;
 function setVars(){if(vars)return;const I=window.HUD26_IMG,r=document.documentElement.style,u=k=>I[k]?'url("'+I[k]+'")':'none';
  r.setProperty('--f26',u('hud_hp_bar'));r.setProperty('--i26',u('icon_hud_hp'));r.setProperty('--st26',u('hud_btn_steel'));r.setProperty('--gd26',u('hud_btn_gold'));
  r.setProperty('--isk',u('icon_btn_skill'));r.setProperty('--ibo',u('icon_btn_bomb'));r.setProperty('--iul',u('icon_btn_ult'));r.setProperty('--sb26',u('hud_slot_buff'));vars=true;}
 const W=(el,v)=>{if(el.__w!==v){el.__w=v;el.style.setProperty('--w',v);}};
 const T=(el,v)=>{if(el.textContent!==v)el.textContent=v;};
 const cls=(el,c,b)=>{if(el.classList.contains(c)!==!!b)el.classList.toggle(c,!!b);};
 function build(){const h=host();
  if(!hpE){hpE=document.createElement('div');hpE.id='hp26';hpE.setAttribute('aria-hidden','true');hpE.innerHTML='<span class="ic"></span><span class="r1"><i></i><s></s></span><span class="r2"><i></i></span>';}
  if(!scE){scE=document.createElement('div');scE.id='sc26';scE.setAttribute('aria-hidden','true');scE.innerHTML='<b class="s" data-t="0">0</b><b class="c">◈ 0</b><span class="led"><i></i><i></i><i></i><i></i></span><b class="vk">VK +1</b>';}
  if(!wvE){wvE=document.createElement('div');wvE.id='wv26';wvE.setAttribute('aria-hidden','true');}
  if(!ckE){ckE=document.createElement('div');ckE.id='ck26';ckE.setAttribute('aria-hidden','true');}
  for(const e of [hpE,scE,wvE,ckE])if(e.parentNode!==h)h.appendChild(e);}
 function btn(el,k,state,q){if(!el)return;cls(el,'s26c',state==='c');cls(el,'s26f',state==='f');const qq=Math.max(0,Math.min(1,q)).toFixed(2);if(el.__q!==qq){el.__q=qq;el.style.setProperty('--q26',qq);}CNT.st[k]=state;}
 const cd=el=>{if(!el)return 0;const v=parseFloat(el.style.getPropertyValue('--cd07'));return isFinite(v)?v:0;};
 function tick(){const R=document.documentElement;
  if(!on()||!play()){if(R.classList.contains('hud26b'))R.classList.remove('hud26b');for(const e of [hpE,scE,wvE,ckE,btE,document.getElementById('pcb26')])if(e&&!e.hidden)e.hidden=true;return;}
  setVars();build();if(!R.classList.contains('hud26b'))R.classList.add('hud26b');for(const e of [hpE,scE,wvE,ckE])if(e.hidden)e.hidden=false;CNT.tick++;
  // thanh kép: máu (rãnh trên) · khiên (vệt mảnh trên máu) · Bạo Tẩu (rãnh dưới)
  let h=1,m=1,c=0,sup=false,sh='0%';try{h=hp;m=maxHp||1;}catch{}try{c=Combat26.state().charge||0;}catch{}if(c>1)c/=100;try{sup=superTime>0;}catch{}
  try{const e=document.querySelector('#tele07 .t7-sh em');if(e)sh=e.style.width||'0%';}catch{}
  const f=Math.max(0,Math.min(1,h/m));W(hpE.querySelector('.r1 i'),(f*100).toFixed(1)+'%');W(hpE.querySelector('.r1 s'),sh);W(hpE.querySelector('.r2 i'),(sup?100:Math.max(0,Math.min(1,c))*100).toFixed(1)+'%');
  cls(hpE,'lo',f<.3);cls(hpE,'bz',sup||c>=.999);
  // điểm · tinh thể · 4 LED P (thay P 0/4) · nháy VK +1 1,5 s khi vũ khí lên cấp
  let sc=0,cr=0,pw=1,pn=0;try{sc=score|0;}catch{}try{cr=runCredits|0;}catch{}try{pw=power|0;}catch{}
  try{const t=(document.querySelector('#tele07 .t7-pw')||{}).textContent||'';const mm=t.match(/(\d+)\s*\/\s*(\d+)/);if(mm)pn=+mm[1];}catch{}
  const s=scE.querySelector('.s'),st=sc.toLocaleString('vi-VN');{const nw=performance.now();if(s.dataset.t!==st&&nw-(s.__t26||0)>=700){s.__t26=nw;s.dataset.t=st;s.textContent=st;}}/* V2.6-C: điểm ≤ 1,4 lần/giây (chữ + viền data-t cùng nhịp; trước data-t ghi mỗi 0,1 s khi chữ đang bị hoãn) */T(scE.querySelector('.c'),'◈ '+cr.toLocaleString('vi-VN'));
  scE.querySelectorAll('.led i').forEach((e,i)=>cls(e,'on',i<pn||pw>=5));
  const now=performance.now();if(lastPw>=0&&pw>lastPw){vkT=now+1500;CNT.vk++;T(scE.querySelector('.vk'),'VK +'+(pw-lastPw));}lastPw=pw;cls(scE.querySelector('.vk'),'on',now<vkT);
  // SÓNG X/Y: rõ 1,5 s đầu mỗi sóng rồi mờ .40
  let w=0,wt=0,end=false;try{end=gameMode==='endless';}catch{}try{if(end)w=Waves30.state().wave|0;else{wt=Waves30.total()|0;w=Math.min(wt,(endlessWave|0)+1);}}catch{}
  if(w!==lastW){lastW=w;wT=now+1500;CNT.wave++;}T(wvE,'SÓNG '+(wt?Math.min(w,wt)+'/'+wt:w));cls(wvE,'nw',now<wT);
  // nút buồng lái: nạp (vòng LED + alpha .65) · đầy (đập 1↔1,05 + vệt xoay) · chạm (lún .92, CSS :active)
  const ms=document.getElementById('missile-action'),bm=document.getElementById('bomb'),rs=document.getElementById('robot-skill');
  const a=cd(ms);btn(ms,'skill',a>.01?'c':'f',1-a);
  const r=cd(rs);btn(rs,'ult',r>.01?'c':'f',1-r);
  // số nạp lớn giữa nút (giây hồi chiêu; thiếu số giây thì % nạp) · thẻ riêng ngoài nút (nút bị viết lại nội dung mỗi nhịp)
  const fmt=v=>v>=3?String(Math.ceil(v)):(Math.ceil(v*10)/10).toFixed(1);
  const big=(id,el,on2,txt)=>{let pc=document.getElementById(id);if(!pc){pc=document.createElement('i');pc.id=id;pc.className='bn26';pc.setAttribute('aria-hidden','true');}if(pc.parentNode!==host())host().appendChild(pc);if(pc.hidden===!!on2)pc.hidden=!on2;if(on2){T(pc,txt);const q=el.getBoundingClientRect();const l=Math.round(q.left+q.width/2)+'px',t=Math.round(q.top+q.height/2)+'px';if(pc.style.left!==l)pc.style.left=l;if(pc.style.top!==t)pc.style.top=t;}};
  {let sec=0;try{sec=+Equipment25.cooldown()||0;}catch{}big('pcm26',ms,ms&&a>.01,sec>.05?fmt(sec)+'s':Math.round((1-a)*100)+'%');}
  {let sec=0;try{if(typeof activeRobot!=='undefined'&&activeRobot)sec=+robotCooldown||0;else sec=+(Rank36.state().cool)||0;}catch{}big('pcu26',rs,rs&&rs.offsetParent&&r>.01,sec>.05?fmt(sec)+'s':Math.round((1-r)*100)+'%');}
  let n=0;try{n=+(document.getElementById('bombcount')||{}).textContent||0;}catch{}btn(bm,'bomb',n>0?'':'c',n>0?1:0);
  if(bm){let b=bm.querySelector('#bc26');if(!b){b=document.createElement('b');b.id='bc26';bm.appendChild(b);}T(b,String(n));}
  // đặt 3 nút theo bố cục buồng lái (bù translate như pkb25; chỉ ghi khi lệch > 1 px)
  const H=innerHeight,Wv=innerWidth;let sb=0;try{sb=parseFloat(getComputedStyle(R).getPropertyValue('--sab42'))||0;}catch{}
  const put=(el,x,y)=>{if(!el)return;const q=el.getBoundingClientRect();if(!q.width)return;const w0=el.offsetWidth||q.width,h0=el.offsetHeight||q.height;const dx=(x+w0/2)-(q.left+q.width/2),dy=(y+h0/2)-(q.top+q.height/2);/* V2.6-C: so tâm nút (bỏ ảnh hưởng hiệu ứng đập scale) */if(Math.abs(dx)<=1&&Math.abs(dy)<=1)return;const v=getComputedStyle(el).translate,p=(!v||v==='none')?[0,0]:v.split(' ').map(parseFloat);el.style.setProperty('translate',((p[0]||0)+dx)+'px '+((p[1]||0)+dy)+'px','important');CNT.put=(CNT.put|0)+1;};
  // 01/12: Kỹ năng ôm cung dọc chéo trên Bom sát mép trái (tâm lệch +14 / −62 px → hở vành 13,6 px); Tuyệt kỹ vành vàng góc dưới-phải
  const by=H-sb-24-54;put(bm,10,by);put(ms,window.CK26OLD?74:28,window.CK26OLD?by-16:by-58);put(rs,Wv-12-64,H-sb-24-64);
  // nút vàng góc phải luôn có: không có kỹ năng S/SS / robot (#robot-control ẩn) → nút Bạo Tẩu #bt26 (tự kích khi đầy; hiển thị nạp / đang Bạo Tẩu). Tắt: window.BT26=false
  {const show=window.BT26!==false&&!(rs&&rs.offsetParent);if(!btE){btE=document.createElement('button');btE.type='button';btE.id='bt26';btE.setAttribute('aria-label','Bạo Tẩu');}
   if(btE.parentNode!==host())host().appendChild(btE);if(btE.hidden===show)btE.hidden=!show;CNT.bt=show?1:0;
   if(show){const L=(Wv-12-64)+'px',Tp=(H-sb-24-64)+'px';if(btE.style.left!==L)btE.style.left=L;if(btE.style.top!==Tp)btE.style.top=Tp;
    let st=0;try{st=superTime;}catch{}const full=sup||c>=.999;btn(btE,'bt',full?'f':'c',full?1:c);
    let mx=6;try{mx=Rank36.grade()==='SS'?9:6;}catch{}big('pcb26',btE,true,sup?(st>=3?String(Math.ceil(st)):(Math.ceil(st*10)/10).toFixed(1))+'s':Math.floor(Math.max(0,Math.min(1,c))*100)+'%');}
   else{const pb=document.getElementById('pcb26');if(pb&&!pb.hidden)pb.hidden=true;}}
  // dải nền vát nối 2 nút trái
  /* V2.6-C: khung nền tính từ TOẠ ĐỘ ĐÍCH + cỡ bố cục (offsetWidth, không gồm hiệu ứng đập scale) — trước đọc getBoundingClientRect nên mỗi nhịp đập nút lại ghi style (~8 lần/giây) */
  if(ms&&bm){const mx=window.CK26OLD?74:28,my=window.CK26OLD?by-16:by-58,A={left:mx,top:my,right:mx+(ms.offsetWidth||46),bottom:my+(ms.offsetHeight||46)},B={left:10,top:by,right:10+(bm.offsetWidth||54),bottom:by+(bm.offsetHeight||54)};const x=Math.min(A.left,B.left)-4,y=Math.min(A.top,B.top)-4,ww=Math.max(A.right,B.right)-x+4,hh=Math.max(A.bottom,B.bottom)-y+4;
   const k=[x,y,ww,hh].map(v=>Math.round(v)).join(',');if(ckE.__k!==k){ckE.__k=k;Object.assign(ckE.style,{left:x+'px',top:y+'px',width:ww+'px',height:hh+'px'});}}
  // ô buff: khung hud_slot_buff
  /* V2.6-C: khung span.f26 do pkb25 dựng sẵn trong ô (bỏ vòng chèn bù 0,1 s) */}
 // chạm nút: vòng sáng nở 0,35 s quanh vành (1 thẻ / nút, chạy lại hoạt ảnh bằng đổi lớp)
 const RG={'missile-action':'k','bomb':'b','robot-skill':'u','bt26':'u'};
 document.addEventListener('pointerdown',e=>{try{if(!on())return;const el=e.target&&e.target.closest&&e.target.closest('#missile-action,#bomb,#robot-skill,#bt26');if(!el)return;const id='rg26'+RG[el.id];let g=document.getElementById(id);if(!g){g=document.createElement('i');g.id=id;g.className='rg26 '+RG[el.id];g.setAttribute('aria-hidden','true');}if(g.parentNode!==host())host().appendChild(g);
  const q=el.getBoundingClientRect();Object.assign(g.style,{left:Math.round(q.left+q.width/2)+'px',top:Math.round(q.top+q.height/2)+'px',width:Math.round(q.width)+'px',height:Math.round(q.height)+'px'});g.classList.remove('go');void g.offsetWidth;g.classList.add('go');CNT.ring=(CNT.ring|0)+1;}catch{}},true);
 setInterval(()=>{try{tick();}catch{}},100);
 return {cnt:()=>JSON.parse(JSON.stringify(CNT)),tick};
})();
