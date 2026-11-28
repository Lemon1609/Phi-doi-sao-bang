'use strict';
// V2.4-D · GÓI P0 KIỂM TOÁN (V25): P0-4 ẩn lối vào Bảng xếp hạng ở bản offline + màn THẤT BẠI có dải 3 ô nâng lực nhanh.
//  (P0-1/2/3 trong boss82.js · P0-5 trong v24c.js / v24.js / rob309.js). Chỉ giao diện, 0 đổi kinh tế / điểm.
//  Tắt: window.P25=false · riêng LB25=false (hiện lại Bảng xếp hạng) · FAIL25=false (bỏ dải 3 ô).
(()=>{
 const on=k=>window.P25!==false&&(!k||window[k]!==false);
 const $=s=>document.querySelector(s);
 const icon=k=>{try{return (window.UI307_IMG||{})[k]||'';}catch{return '';}};
 // ---- P0-4a: Bảng xếp hạng chỉ chạy bản online (tài khoản Claude). Offline → ẩn khối TÀI KHOẢN & XẾP HẠNG trong Cài đặt ----
 function lb(){const el=document.getElementById('cl78');if(!el)return;let online=false;try{online=!!(window.Cloud78&&Cloud78.state().uid);}catch{}
  const hide=on('LB25')&&!online;const R=document.documentElement;if(R.classList.contains('p25lb')!==hide)R.classList.toggle('p25lb',hide);/* khối #cl78 được dựng lại liên tục → ẩn bằng CSS */}
 // ---- P0-4b: màn THẤT BẠI — dải NÂNG LỰC NHANH: Cường hóa · Phi công · VKTT ----
 function go(k){const b=document.getElementById('lobby-back')||document.getElementById('dock-return');if(b)b.click();
  setTimeout(()=>{try{if(k==='craft'){const c=document.querySelector('#hgr41 [data-go="craft"]');if(c)c.click();else if(window.NC307)NC307.open();}else if(k==='pilot')Pilot67.open();else if(k==='vktt')Ult72.open();}catch{}},280);}
 function fail(){const rs=$('#overlay.rs-on #rs');if(!rs||!on('FAIL25'))return;const lose=rs.classList.contains('lose')||/THẤT BẠI/.test((rs.querySelector('.rs-title,.rs-rib,h2,h3')||{}).textContent||'');
  const cur=rs.querySelector('.p25f');if(!lose){if(cur)cur.remove();return;}if(cur)return;
  const d=document.createElement('div');d.className='p25f';
  const T=[['craft','CƯỜNG HÓA','Nâng cấp & tiến bậc trang bị','icon_xp_crystal_gold'],['pilot','PHI CÔNG','Tiềm năng & đội phi công','icon_pilot_shard'],['vktt','VKTT','Vũ khí tối thượng & Mô-đun','icon_the_exp_vktt']];
  d.innerHTML='<div class="p25h">NÂNG LỰC NHANH</div><div class="p25r">'+T.map(([k,t,s,ic])=>'<button type="button" data-p25="'+k+'"><i style="background-image:url(\''+icon(ic)+'\')"></i><b>'+t+'</b><small>'+s+'</small></button>').join('')+'</div>';
  d.addEventListener('click',e=>{const b=e.target.closest('[data-p25]');if(!b)return;e.stopPropagation();go(b.dataset.p25);});
  const btns=rs.querySelector('.rs-btns,.rs-acts,.rs-act');if(btns)btns.before(d);else rs.appendChild(d);
  const fx=rs.querySelector('.fx68-b');if(fx)for(const x of fx.querySelectorAll('[data-f68="craft"],[data-f68="pilot"]'))x.hidden=true;/* tránh trùng 2 lối tắt cũ, giữ THỬ LẠI */}
 setInterval(()=>{if(!on())return;try{lb();}catch{}try{fail();}catch{}},300);
 window.P25S={lb,fail};
})();
