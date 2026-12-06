'use strict';
// V3.0 · SET #2 PHÁO ĐÀI THIẾT GIÁP (06/12) — phần chạy lúc chơi. Ô tàu 9 (tàu số 10) · giáp 'aegis9' · tên lửa 'swarm9' · tàu con 'gravity'.
//  Hình: 4 chiến cơ T1–T4, 4 tàu con, 2 icon kho, 3 bảng đạn (chính / tàu con / tên lửa) — ảnh GPT 06/12, lắp bằng claude_tools/set02_cai.py.
//  Cỡ: dùng nguyên bảng T51 (set01.js `SZ`): chiến cơ 86/92/99/106 · tàu con 36/38/41/44 · đạn chính 14/17/20/24 (cao ≤ 64) · đạn tàu con 11/13/15/17 (≤ 44)
//      · tên lửa 9/10/12/14 (≤ 34). Tàu con offsetX = rộng chiến cơ/2 + rộng tàu con/2 + 12 (đăng ký qua SET01API.reg).
//  T47 · xóa tàn dư bộ cũ ô 9: kỹ năng cũ của ô (đoàn chiến cơ hộ tống hồng) → kỹ năng riêng "Trận Địa Pháo Kích";
//      cơ chế đạn "tàu con hộ tống" (co309 id 9, 2 viên ngoài bắn từ tàu con hội tụ 500 px) → liên thanh thuần ×1,15 (CO309MAP −1);
//      sóng kỹ năng Evo21 cũ tắt (noSong); mô tả viết lại (set02_rep.py).
//  Bạo Tẩu: 4 pháo tháp vệ tinh quay quanh chiến cơ (odw30.js, nhóm 'phao', ảnh set02_turret) + đạn yểm trợ từ từng tháp (×0,12 đạn chính mỗi tháp).
//  Tắt: window.SET02=false (ảnh mới vẫn dùng) · về hình/kỹ năng cũ để so: window.SET02OLD=true.
(()=>{
 const SHIP=9,ON=()=>window.SET02!==false&&window.SET01!==false&&window.V30B_OFF!==true,NEW=()=>ON()&&window.SET02OLD!==true;
 const CNT={fire:0,sup:0,col:0};
 // ---- cỡ: đăng ký với set01.js (đợi SET01API) ----
 // rộng chiến cơ (px game) = cạnh lớn nhất của ảnh T1..T4 (86/92/99/106 — ảnh rộng hơn cao); rộng tàu con theo tỉ lệ ảnh đã trim (set02_cai.py)
 function reg(){try{if(window.SET01API&&SET01API.reg){SET01API.reg(SHIP,{pod:'gravity',shipW:[85.9,92,99.1,105.9],podW:[31.9,37.1,41,44]});return true;}}catch{}return false;}
 if(!reg())setTimeout(reg,0);
 if(NEW()){
  (window.CO309MAP=window.CO309MAP||{})[SHIP]=-1;
  // ---- kỹ năng S / SS "Trận Địa Pháo Kích" ----
  // các trụ pháo mở dần từ giữa ra, mỗi trụ là 1 cột đạn xuyên dọc từ chiến cơ tới đỉnh màn; sát thương theo cột (quái trong cột ăn đủ nhịp, boss ăn như mọi kỹ năng v121)
  const OFF=[[0,-68,68,-136,136],[0,-62,62,-124,124,-186,186]],WD=[54,58],CAPC=[22,34];
  const act=(c,u)=>{const L=OFF[c.ss?1:0],n=Math.min(L.length,1+Math.floor(Math.min(1,u/.42)*L.length));return [L,n];};
  const inCol=(c,u,x)=>{const [L,n]=act(c,u),w=WD[c.ss?1:0]/2+10;for(let k=0;k<n;k++)if(Math.abs(x-(player.x+L[k]))<w)return true;return false;};
  (window.SK121OV=window.SK121OV||{})[SHIP]={s:'Trận Địa Pháo Kích',ss:'Pháo Đài Tổng Hỏa Lực',col:'#f5b301',fx:'fort2',noSong:1,
   zone:(e,c,u)=>e.y<player.y&&inCol(c,u,e.x),
   update:(c,u,clear)=>{c.data.cl=c.data.cl||0;const cap=CAPC[c.ss?1:0];if(c.data.cl>=cap)return;try{c.data.cl+=clear(b=>b.y<player.y&&inCol(c,u,b.x),3);}catch{}if(c.data.cl>=cap){}CNT.col++;},
   draw:(g,c,u,t,fade,lite)=>{const [L,n]=act(c,u),w=WD[c.ss?1:0],y0=player.y-20,x0=player.x;g.globalCompositeOperation='lighter';
    for(let k=0;k<n;k++){const x=x0+L[k],born=Math.min(1,(u-k*.04)/.12),fl=.86+.14*Math.sin(t*38+k*1.7),a=fade*fl*Math.max(0,born);if(a<=0)continue;
     g.globalAlpha=a*.20;g.fillStyle='#22c55e';g.fillRect(x-w/2,0,w,y0);
     g.globalAlpha=a*.55;g.fillStyle='#f5b301';g.fillRect(x-w*.27,0,w*.54,y0);
     g.globalAlpha=a*.92;g.fillStyle='#fff3c4';g.fillRect(x-2.5,0,5,y0);
     g.globalAlpha=a*.8;g.fillStyle='#ffd27a';g.beginPath();g.arc(x,y0,11+5*fl,0,6.283);g.fill();g.globalAlpha=a;g.fillStyle='#ffffff';g.beginPath();g.arc(x,y0,5,0,6.283);g.fill();
     g.globalAlpha=a*.7;g.fillStyle='#ffd27a';g.fillRect(x-14,14,28,5);g.fillStyle='#ffffff';g.fillRect(x-7,15,14,3);
     if(!lite){g.globalAlpha=a*.9;g.fillStyle='#ffe58a';for(let i=0;i<6;i++){const yy=y0-((t*620+k*97+i*83)%Math.max(60,y0));g.fillRect(x+Math.sin(i*2.3+k)*w*.3-1.5,yy,3,6);}}}}};
 }
 // ---- đạn yểm trợ của 4 pháo tháp vệ tinh khi Bạo Tẩu ----
 // mỗi nhịp bắn chính (có cờ Bạo Tẩu): nhân bản 1 viên đạn chính tại tọa độ từng tháp (SET02SATS do odw30.js ghi mỗi khung), bắn thẳng lên, sát thương ×0,12 mỗi tháp
 function hook(){try{const A=typeof Arsenal30!=='undefined'?Arsenal30:null;if(!A||A.__s02||!A.__d307)return;/* chờ dan307 bọc trước → bọc này ở NGOÀI, thấy viên đã phát lại (d307) */const o=A.fire;A.fire=function(fusion){const n0=shots.length,r=o.apply(this,arguments);
   try{if(NEW()&&window.SET02SUP!==false&&!fusion&&(selected|0)===SHIP&&typeof superTime!=='undefined'&&superTime>0&&!(typeof activeRobot!=='undefined'&&activeRobot)){
     const S=window.SET02SATS;if(S&&performance.now()-S.t<250){const made=shots.slice(n0).filter(s=>s&&s.art28!=null&&!s.gearKind&&!s.ally);
      if(made.length){const b=made[Math.floor(made.length/2)],sp=Math.max(300,Math.abs(b.vy)||800);CNT.fire++;
       for(let k=0;k<S.p.length;k+=2){const c=Object.assign({},b,{x:S.p[k],y:S.p[k+1]-14,vx:0,vy:-sp,damage:b.damage*.12,hit:new Set(),age:0,turret02:1});delete c.p120;delete c.co309;delete c.drone309;delete c.awk121;
        try{Safety31.push(shots,140,c);CNT.sup++;}catch{}}}}}}catch{}
   return r;};A.__s02=1;}catch{}}
 setInterval(hook,800);hook();
 window.SET02API={cnt:()=>JSON.parse(JSON.stringify(CNT)),reg};
})();
// ---- T52 · vá 4 lỗi UI màn Kho (chủ dự án 06/12 10:41; tắt window.T52UI=false) ----
(function(){if(window.T52UI===false)return;
 const P='html body'+':not(#_t52)'.repeat(200),K=P+' #hub40 ';
 const css=K+'.hb-doll.d9 .ar9{top:392px!important}'+                                   // mũi tên chuyển tàu xuống dưới cột nút (hết đè ĐÁ KHẢM)
  K+'.hb-doll.d9 .c9sc small{letter-spacing:0!important}'+
  K+'.hb-slot .rk49.rk-HT{font-size:6px!important;height:11px!important;line-height:11px!important;padding:0 3px!important;width:auto!important;min-width:0!important;top:auto!important;bottom:5px!important;left:5px!important;right:auto!important;transform:none!important}'+  // huy hiệu HỢP THỂ nhỏ, xuống góc dưới trái → không che LV
  K+'.kh42 .l42{transform:translateY(-58px)!important;width:150px!important;max-width:150px!important}'+   // tên tàu sát dưới cụm chỉ số, bên trái, tránh đường đạn bắn thử
  K+'.kh42 .n42{white-space:normal!important;font-size:11px!important;line-height:1.15!important;width:auto!important;max-width:150px!important}';
 function st(){if(document.getElementById('t52css'))return;const s=document.createElement('style');s.id='t52css';s.textContent=css;(document.head||document.documentElement).appendChild(s);}
 function fix(){try{const h=document.getElementById('hub40');if(!h||!h.offsetWidth)return;st();
  for(const el of h.querySelectorAll('.c9sc, .c9sc *')){if(el.children.length===0&&el.textContent==='XƯỞNG HỢP THỂ')el.textContent='HỢP THỂ';}
  const c=h.querySelector('.c9bar .cai');if(c){if(!c.classList.contains('u1b'))c.classList.add('u1b');if(!c.classList.contains('u1g'))c.classList.add('u1g');}}catch{}}
 setInterval(fix,500);})();
