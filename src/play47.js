'use strict';
// V47 · Thanh máu boss gọn trên đầu boss (thay bảng to ở đầu màn).
//  • Đọc boss.hp/boss.max như #bossbar cũ; số "ống máu" giữ nguyên (6, boss lớn 20) → hiện "×N".
//  • Bảng #bossbar vẫn chạy ngầm (ẩn bằng CSS) để không đụng logic cũ.
//  • Vẽ trên lớp VisualFX.draw (sau cảnh trận), chỉ khi đang có boss.
(()=>{
 const TUBE=['#ff5a6e','#ffb347','#ffe066','#7dff8a','#4fd8ff','#a98bff'];
 let lastHp=null,trail=1,owner=null,born=0;
 const rr=(g,x,y,w,h,r)=>{g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();};
 // V209 · G3 (GPT): tên 15 px trắng ngà trên nền xanh đen, thanh 10 px rãnh #132232, máu lõi lam #4DB8FF, ô cánh tím lam #A68AFF (không đỏ/hồng). Tắt: window.G3_209=false
 const G3={name:'#F2F7FF',panel:'rgba(7,23,38,.9)',track:'#132232',core:'#4DB8FF',coreDim:'#245d86',wing:'#A68AFF'};
 function bar(){const b=boss;if(!b||b.dead||!(b.max>0))return;const V=window.G3_209!==false;
  if(owner!==b){owner=b;trail=1;born=time;}
  const N=b.major36?20:6,f=Math.max(0,Math.min(1,b.hp/b.max)),left=Math.max(1,Math.ceil(f*N-1e-6)),inTube=f<=0?0:f*N-(left-1);
  // V309 L13 · BAR13: ống hiện tại cyan sáng ↔ lam đậm xen kẽ, ống kế tiếp là màu của ống kia (đủ tương phản, không lẫn nền); ống cuối cam nhắc sắp hạ. Tắt: window.BAR13=false
  const B13=V&&window.BAR13!==false,C13=['#5fe0ff','#2d7dff'],cur13=left===1?'#ffb347':C13[(left-1)%2];
  const col=B13?cur13:(V?((left-1)%2?'#7ccbff':G3.core):TUBE[(left-1)%TUBE.length]),nxt=B13?(left>1?C13[left%2]:G3.track):(left>1?(V?((left-2)%2?'#3a87bd':G3.coreDim):TUBE[(left-2)%TUBE.length]):(V?G3.track:'#0a0f1c'));
  trail+= (inTube-trail)*.08;if(inTube>trail)trail=inTube;
  const T26=window.HUDT26C&&HUDT26C.on()&&V;/* V2.6-C: thanh máu boss nằm cố định ở TẦNG 2 (48–74 px dưới mép an toàn): tên trên, ống dưới — không chạm điểm / AUTO / II */
  const w=V?150:124,h=V?(T26?8:10):7,x=Math.max(B13?124:8,Math.min(W-w-38,b.x-w/2)),y=T26?Math.round(HUDT26C.y(2,.80)-h/2):Math.max(V?96:84,b.y-(b.major36?92:58));
  const g=ctx;g.save();g.globalAlpha=1;g.globalCompositeOperation='source-over';g.shadowBlur=0;
  rr(g,x-2,y-2,w+4,h+4,4);g.fillStyle=V?G3.panel:'rgba(4,7,16,.82)';g.fill();g.strokeStyle=V?'rgba(166,205,255,.45)':'rgba(255,255,255,.35)';g.lineWidth=1;g.stroke();
  rr(g,x,y,w,h,3);g.save();g.clip();g.fillStyle=nxt;g.fillRect(x,y,w,h);
  g.fillStyle='rgba(255,255,255,.7)';g.fillRect(x,y,w*trail,h);
  const lg=g.createLinearGradient(0,y,0,y+h);lg.addColorStop(0,'#ffffffaa');lg.addColorStop(.45,col);lg.addColorStop(1,col);g.fillStyle=lg;g.fillRect(x,y,w*inTube,h);g.restore();
  g.font="800 "+(V?12:11)+"px 'Be Vietnam Pro',Neo,sans-serif";g.textAlign='left';g.textBaseline='middle';g.lineWidth=3;g.strokeStyle='#04070e';
  const cnt='×'+left,t102=window.TXT102;if(B13)window.TXT102=false;/* V102 chặn chữ «×n» trong trận → mở riêng cho số ống máu boss */try{if(B13){/* L15: chữ ×N to hơn 2 px + viền tối dày để không chìm trên giáp trắng của boss */g.font="900 14px 'Be Vietnam Pro',Neo,sans-serif";g.lineWidth=4;g.lineJoin='round';g.strokeStyle='#02050c';}g.strokeText(cnt,x+w+6,y+h/2,999);g.fillStyle='#fff';g.fillText(cnt,x+w+6,y+h/2,999);/* V2.6-C: tham số maxWidth → vẽ thẳng, không tạo canvas đệm chữ perf88 cho mỗi số ống mới */}finally{if(B13)window.TXT102=t102;}
  const parts=b.parts||[];for(let i=0;i<parts.length;i++){const px=T26?x-10-i*11:x+7+i*12,py=T26?y+h/2:y-(V?8:7),z=V?(T26?3.5:4):3;g.save();g.translate(px,py);g.rotate(Math.PI/4);g.fillStyle=parts[i].dead?'#4b5563':(V?G3.wing:'#ffd27a');g.fillRect(-z,-z,2*z,2*z);if(V){g.strokeStyle='#04070e';g.lineWidth=1;g.strokeRect(-z,-z,2*z,2*z);}g.restore();}
  // V66.6: luôn ghi CẤP + tên boss (3 giây đầu sáng rõ, sau đó mờ nhẹ)
  {const age=time-born,nm=(document.getElementById('bossname')||{}).textContent||'';let lv=level;try{if(Dungeons.active())lv=20+Dungeons.bossIndex()*20;}catch{}const tag='LV.'+lv+(nm?' · '+nm:'');
   g.globalAlpha=age<3?1:.88;g.textAlign='center';
   if(V){const F0=T26?13:15;let fs=F0,tag2=tag;const maxW=W-24,fit=(t,lo)=>{for(fs=F0;fs>lo;fs--){g.font="700 "+fs+"px 'Be Vietnam Pro',Neo,sans-serif";if(g.measureText(t).width<=maxW)return true;}g.font="700 "+fs+"px 'Be Vietnam Pro',Neo,sans-serif";return false;};
    // V211 (GPT): quá dài ở 13 px → bỏ phần khu vực sau dấu "·" cuối, giữ cấp · loại boss · tên chính; vẫn dài mới thu tới 11 px
    if(!fit(tag2,13)){const k=tag2.lastIndexOf(' · ');if(k>0&&tag2.split(' · ').length>3)tag2=tag2.slice(0,k);fit(tag2,11);}
    const tw=Math.min(maxW,g.measureText(tag2).width),cx=Math.max(12+tw/2,Math.min(W-12-tw/2,x+w/2)),ty=T26?Math.round(HUDT26C.y(2,.33)):y-(parts.length?24:18);
    rr(g,cx-tw/2-8,ty-fs/2-(T26?3:4),tw+16,fs+(T26?6:8),4);window.__bb26c={name:[cx-tw/2-8,ty-fs/2-(T26?3:4),tw+16,fs+(T26?6:8)],bar:[x-2-(parts.length?parts.length*11+6:0),y-2,w+4+(parts.length?parts.length*11+6:0)+34,h+4],t:performance.now()};/* đo hộp bao (t_v26c) */g.fillStyle=G3.panel;g.fill();g.strokeStyle='rgba(166,205,255,.3)';g.lineWidth=1;g.stroke();
    /* V2.6-C: bỏ shadowBlur (viền chữ tối thay bóng) */g.lineWidth=3;g.lineJoin='round';g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(tag2,cx,ty+.5);g.fillStyle=G3.name;g.fillText(tag2,cx,ty+.5);}
   else{g.font="800 10px 'Be Vietnam Pro',Neo,sans-serif";const cx=x+w/2;g.strokeText(tag,cx,y-16);g.fillStyle=b.major36?'#ffb3a1':'#ffe2d6';g.fillText(tag,cx,y-16);}}
  g.restore();}
 const ov=VisualFX.draw;VisualFX.draw=function(){const v=ov.apply(this,arguments);try{if(mode==='play'||mode==='pause')bar();}catch(e){}return v;};
 window.Play47={bar};
})();
