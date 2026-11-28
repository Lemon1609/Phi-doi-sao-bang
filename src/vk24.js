'use strict';
// V2.4 · MÀN VŨ KHÍ TỐI THƯỢNG 1 MÀN (không cuộn) — nền hangar 90663 (stage_vktt_hangar_v2.webp), tham khảo bố cục 90660.
//  Chỉ thay LỚP HIỂN THỊ của phòng trưng bày Ult72 (.u72.srm): giữ nguyên logic U4 (1 chủ chiến + 2 trợ chiến, chỉ số chia theo vai trò,
//  E mở từ Lam, 4 phẩm / 4 giao thức Mô-đun). Mọi nút bấm hộ nút gốc của ult72 / u4v23 → 0 đổi kinh tế, 0 đổi điểm Vô tận.
//  Không backdrop-filter, không shadowBlur, không canvas. Tắt: window.VK24=false (về màn U4 cũ).
(()=>{
 const on=()=>window.VK24!==false&&window.U4V23!==false;
 const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const pc=v=>(Math.round(v*1000)/10).toString().replace('.',',')+'%';const pc2=v=>(v*100).toFixed(2).replace('.',',')+'%';
 const fmt=n=>{n=Math.floor(n||0);return n>=1e6?(Math.floor(n/1e5)/10+'M').replace('.',','):n>=1e4?(Math.floor(n/100)/10+'K').replace('.',','):n.toLocaleString('vi-VN');};
 const BG=(window.VK24_IMG||{}).stage_vktt_hangar_v2||'';
 const ROLE={fortress:[.8,1.2],world:[1,1],hunter:[1.4,.6],web:[1.3,.7]};
 const HE={hunter:['TẤN CÔNG','#FF5252'],web:['TẤN CÔNG','#FF5252'],fortress:['PHÒNG THỦ','#00E676'],world:['ĐA DỤNG','#00E5FF']};
 const SPR={fortress:'vktt_phaodai',world:'vktt_thegioi',hunter:'vktt_sansao',web:'vktt_luoidien'};
 const PAS={fortress:'Mỗi 25 giây: rào chắn xóa đạn gần + chặn 1 đòn',world:'+8% tốc nạp Bạo Tẩu · +0,5 giây Bạo Tẩu',hunter:'+6% ST chí mạng · +15% bán kính hút đồ',web:'+6% ST lên Boss & quái tinh anh'};
 const spr=id=>{try{return (window.U4FX_IMG||{})[SPR[id]]||'';}catch{return '';}};
 const ic=k=>{try{return (window.UI307_IMG||{})[k]||'';}catch{return '';}};
 const MODK='saobang-vk24-mod';
 let root=null,guide=false,lastKey='';
 function data(){const st=Ult72.state(),C=Ult72.C,cur=Ult72.cur(),w=st.w[cur]||{},own=!!w.own,r=own?w.r|0:0,lv=w.lv|0,cap=C.cap[r],fi=x=>C.rf[x];
  const VK23=window.VK23!==false,R=VK23?(ROLE[cur]||[1,1]):[1,1];
  const P=x=>C.B[x.r]+x.lv*C.perLv;const P0=own?P({r,lv}):0;
  const lc=own&&lv<cap&&lv<100?{cr:C.lvCr[Math.max(0,lv-1)],th:C.lvTh[Math.max(0,lv-1)]}:null;
  const pr=own&&r<15?{s:C.promo[r][0],c:C.promo[r][1],k:C.lk(r),cr:C.promo[r][2]}:null;
  const mode=!own?'act':lc?'lv':pr?'pro':'max';
  let cr=0;try{cr=Progress.getState().credits|0;}catch{}
  let n1=null;if(mode==='lv')n1={lv:lv+1,cap,P:P({r,lv:lv+1}),r};else if(mode==='pro')n1={lv,cap:C.cap[r+1],P:P({r:r+1,lv}),r:r+1};
  const ok=mode==='lv'?(st.th>=lc.th&&cr>=lc.cr):mode==='pro'?(w.sh>=pr.s&&st.lk[pr.k]>=pr.c&&cr>=pr.cr):mode==='act'?(w.sh>=C.activate):false;
  let cleared=0;try{cleared=(Progress.v70.cleared()||[]).reduce((a,b)=>Math.max(a,b),0);}catch{}
  return {st,C,cur,w,own,r,lv,cap,fi,R,P0,lc,pr,mode,cr,n1,ok,cleared,E:own&&fi(r)>=2};}
 function rows(d){const {C,r,lv,cap,R,P0,n1,mode,own}=d;
  const arrow=(a,b)=>`<span class="v4a">${a}</span><i>➤</i><span class="v4b">${b==null?'—':b}</span>`;
  if(!own)return [['Trạng thái','CHƯA KÍCH HOẠT',null],['Công (Chủ chiến)','—','+'+pc(C.B[0]*R[0])],['Máu / Giáp (Chủ chiến)','—','+'+pc(C.B[0]*R[1])],['Nội tại','—',C.rn[0]]].map(([k,a,b])=>`<li><b>${k}</b>${arrow(a,b)}</li>`).join('');
  const L=[];
  L.push(['Cấp độ',`${lv}/${cap}`,n1?`${n1.lv}/${n1.cap}`:null]);
  L.push(['Công (Chủ chiến)','+'+pc2(P0*R[0]),n1?'+'+pc2(n1.P*R[0]):null]);
  L.push(['Máu / Giáp (Chủ chiến)','+'+pc2(P0*R[1]),n1?'+'+pc2(n1.P*R[1]):null]);
  const eNow=C.rf[r]>=2,eNext=n1&&C.rf[n1.r]>=2;
  L.push(['Nội tại / Nấc tiếp',C.rn[r]+(eNow?' · E':''),mode==='pro'?C.rn[r+1]+(!eNow&&eNext?' · mở E':''):mode==='lv'?C.rn[r]:null]);
  return L.map(([k,a,b])=>`<li><b>${k}</b>${arrow(esc(a),b==null?null:esc(b))}</li>`).join('');}
 function mats(d){const {mode,lc,pr,st,w,C,cr,cur}=d;const cell=(img,lab,need,have)=>`<div class="v4m ${have>=need?'':'lo'}"><i style="background-image:url('${img}')"></i><b>${fmt(have)}<em>/${fmt(need)}</em></b><small>${esc(lab)}</small></div>`;
  if(mode==='lv')return {cells:cell(ic('icon_the_exp_vktt'),'Thẻ EXP VKTT',lc.th,st.th),cost:lc.cr,title:'NGUYÊN LIỆU TIÊU HAO · NÂNG CẤP'};
  if(mode==='pro')return {cells:cell(spr(cur),'Mảnh '+C.nm[cur],pr.s,w.sh)+cell(ic('icon_lk_'+pr.k.toLowerCase()),'Linh kiện '+pr.k,pr.c,st.lk[pr.k]),cost:pr.cr,title:'NGUYÊN LIỆU TIÊU HAO · ĐỘT PHÁ'};
  if(mode==='act')return {cells:cell(spr(cur),'Mảnh '+C.nm[cur],C.activate,w.sh),cost:0,title:'NGUYÊN LIỆU · KÍCH HOẠT'};
  return {cells:'<p class="v4max">Đã đạt cấp và nấc tối đa</p>',cost:0,title:'NGUYÊN LIỆU TIÊU HAO'};}
 function slot(d,k){const {st,C,cleared,cur}=d;const id=k<0?st.main:st.sup&&st.sup[k];const op=k<0||cleared>=C.sup[k];
  return `<button type="button" class="v4s ${k<0?'mn':''} ${op?'':'lk'} ${id&&id===cur?'on':''}" ${id?`data-v4="sel" data-id="${id}"`:''} aria-label="${k<0?'Chủ chiến':'Trợ chiến '+(k+1)}">${id?`<i style="background-image:url('${spr(id)}')"></i>`:`<em>${op?'+':'🔒'}</em>`}<small>${k<0?'CHỦ':op?'TRỢ '+(k+1):'ẢI '+C.sup[k]}</small></button>`;}
 function guideHTML(d){let T={};try{T=Ult72.skillText(d.cur)||{};}catch{}let rt='';try{rt=Ult72.roleTxt?Ult72.roleTxt(d.cur):'';}catch{}
  return `<div class="v4g" data-v4="gx"><div class="v4gc"><div class="v4gh"><b>HƯỚNG DẪN · ${esc(d.C.nm[d.cur])}</b><button type="button" data-v4="gx" aria-label="Đóng">✕</button></div>
   <p><b>CHỦ ĐỘNG</b>${esc(T.base||'')}</p><p class="${d.E?'':'lk'}"><b>TỐI THƯỢNG E${d.E?'':' · mở từ bậc Lam'}</b>${esc(T.ult||'')}<br><small>${esc(T.ch||'')}</small></p>
   <p><b>NỘI TẠI · TRỢ CHIẾN</b>${esc(rt||'')}${rt?'<br>':''}<small>Trợ chiến (25 % chỉ số): ${esc(PAS[d.cur]||'')}</small></p>
   <p class="v4gn"><b>ĐỘI HÌNH</b>1 Chủ chiến (100 % chỉ số + kỹ năng) · 2 Trợ chiến (25 % chỉ số + nội tại). Ô trợ chiến mở ở ải ${d.C.sup.join(' / ')}.</p></div></div>`;}
 function html(d){const {C,cur,w,own,r,mode,ok}=d;const he=HE[cur]||['',''];const m=mats(d);
  let modOk=false,modLock=true,modNew=false;try{modLock=!(typeof Chip72!=='undefined'&&Chip72.unlocked());modOk=!modLock&&U4V23S.canFill(cur);modNew=!modLock&&!localStorage.getItem(MODK);}catch{}
  const btn=mode==='lv'?['NÂNG CẤP','',d.lc.th+' Thẻ EXP · '+fmt(d.lc.cr)+' ◈']:mode==='pro'?['ĐỘT PHÁ','pro','Lên '+C.rn[r+1]]:mode==='act'?['KÍCH HOẠT','pro',w.sh+'/'+C.activate+' mảnh']:['TỐI ĐA','max',''];
  return `<div class="v4col"><div class="v4bg"${BG?` style="background-image:url('${BG}')"`:''}></div><div class="v4floor"></div>
  <div class="v4top"><b class="v4t">VŨ KHÍ TỐI THƯỢNG</b></div>
  <div class="v4sq">${slot(d,0)}${slot(d,-1)}${slot(d,1)}</div>
  <div class="v4rs"><span><i style="background-image:url('${ic('icon_the_exp_vktt')}')"></i><b>${fmt(d.st.th)}</b><small>EXP VKTT</small></span><span><i style="background-image:url('${spr(cur)}')"></i><b>${fmt(w.sh)}</b><small>Mảnh VKTT</small></span><button type="button" class="v4hd" data-v4="guide">HƯỚNG DẪN</button></div>
  <div class="v4wp ${own?'':'dim'}"><i style="background-image:url('${spr(cur)}')"></i></div>
  <button type="button" class="v4nv l" data-v4="nav" data-d="-1" aria-label="Trước"></button><button type="button" class="v4nv r" data-v4="nav" data-d="1" aria-label="Sau"></button>
  <div class="v4plate"><b>${esc(C.nm[cur])}</b></div>
  <span class="v4tg rk" style="--c:${own?C.fcol[C.rf[r]]:'#8a96a8'}">${own?esc(C.rn[r]):'CHƯA KÍCH HOẠT'}</span><span class="v4tg he" style="--c:${he[1]}">${he[0]}</span>
  <div class="v4mid"><section class="v4p"><h4>BIẾN ĐỔI THUỘC TÍNH</h4><ul>${rows(d)}</ul></section>
   <section class="v4mt"><h4>${m.title}</h4><div class="v4mr">${m.cells}</div>${m.cost?`<p class="v4cost ${d.cr>=m.cost?'':'lo'}">Chi phí <b>${fmt(m.cost)} ◈</b> · có ${fmt(d.cr)} ◈</p>`:''}</section></div>
  <div class="v4bot"><button type="button" class="v4b2 mod ${modLock?'lk':''}" data-v4="mod">MÔ-ĐUN${modNew?'<em class="v4new">NEW</em>':''}${modOk?'<i class="v4dot"></i>':''}<small>${modLock?'mở ở ải '+((()=>{try{return Chip72.C.unlock}catch{return 110}})()||110):'4 giao thức'}</small></button>
   <button type="button" class="v4go ${btn[1]}" data-v4="go" ${mode==='max'?'disabled':''}>${btn[0]}${ok?'<i class="v4dot"></i>':''}<small>${esc(btn[2])}</small></button>
   <button type="button" class="v4b2 back" data-v4="back">VỀ<small>Sảnh</small></button></div>
  ${guide?guideHTML(d):''}</div>`;}
 function click(e){const b=e.target.closest('[data-v4]');if(!b||b.disabled)return;e.stopPropagation();const k=b.dataset.v4,u=document.querySelector('.u72.srm .sr');if(!u)return;
  const press=sel=>{const x=u.querySelector(sel);if(x&&!x.disabled){x.click();return true;}return false;};
  if(k==='nav')press('.sr-nav[data-v="'+b.dataset.d+'"]');
  else if(k==='sel'){if(!press('.sr-slot[data-v="'+b.dataset.id+'"]')){try{Ult72.render();}catch{}}}
  else if(k==='go'){const d=data();if(d.mode==='lv')press('[data-a="lv"]');else if(d.mode==='pro')press('[data-a="pro"]');else if(d.mode==='act')press('[data-a="act"]');}
  else if(k==='mod'){try{localStorage.setItem(MODK,'1');}catch{}try{U4V23S.open(Ult72.cur());}catch{}paint(true);}
  else if(k==='back')press('[data-a="close"]');
  else if(k==='guide'){guide=true;paint(true);}
  else if(k==='gx'){if(e.target===b||b.tagName==='BUTTON'){guide=false;paint(true);}}}
 function paint(force){const u=document.querySelector('.u72.srm');if(!on()||!u||u.hidden){if(root&&root.parentNode&&(!u||u.hidden||!on()))root.remove();if(document.documentElement.classList.contains('vk24on'))document.documentElement.classList.remove('vk24on');return;}
  let d;try{d=data();}catch(e){return;}
  const key=JSON.stringify([d.cur,d.w,d.st.th,d.st.lk,d.st.main,d.st.sup,d.cr,guide,d.cleared]);
  if(!root){root=document.createElement('div');root.className='vk24';root.addEventListener('click',click);}
  if(root.parentNode!==u){u.appendChild(root);force=true;}
  if(!document.documentElement.classList.contains('vk24on'))document.documentElement.classList.add('vk24on');if(!u.classList.contains('vk24u'))u.classList.add('vk24u');/* classList.add luôn ghi lại thuộc tính → observer tự kích vô hạn */
  if(force||key!==lastKey){root.innerHTML=html(d);lastKey=key;}}
 let mo=null;function watch(){const u=document.querySelector('.u72');if(!u||u.__vk24)return;u.__vk24=1;mo=new MutationObserver(()=>paint(false));mo.observe(u,{childList:true,attributes:true,attributeFilter:['hidden','class']});}
 setInterval(()=>{let m='menu';try{m=mode;}catch{}if(m==='play'||m==='pause')return;try{watch();paint(false);}catch{}},400);
 window.VK24S={paint,data,state:()=>({guide,on:on(),root:!!(root&&root.isConnected)}),key:()=>lastKey};
})();
