'use strict';
// V3.0-B · CHẶNG 2 — Sảnh cơ khí sống · Kho thoáng 4 tầng · Tinh gọn điều hướng · SFX 5 tiếng + rung · MASTER_CATALOG
//  Ảnh: window.V30B_IMG (claude_tools/v30b_cat.py → src/v30bimg): sanh_hangar · be_nut · thanh_dinh · 6 icon 3D.
//  Sảnh (#lob30, thay lớp mặt #lob22 của lob222 — mọi nút mới chỉ chuyển tiếp sang nút / hàm cũ):
//   thanh tài nguyên đỉnh (Thể lực · Hợp kim · Kim cương) · cột trái Nhiệm vụ · Phúc lợi · Bộ sưu tập · Thám hiểm ·
//   cột phải Kho Báu · Cửa Hàng + BỘ 1–3 / LƯU · bảng tên + #tt84 dưới tên · bệ 6 nút (HỆ THỐNG · PHI CÔNG · KHO ĐỒ ·
//   XƯỞNG HỢP THỂ · VÔ TẬN · CHIẾN DỊCH). Nền Hangar vẽ trên sân khấu hangar-v41 (HOLO212Draw) — chiến cơ / Chiến Thần
//   đang xuất chiến vẫn bắn bằng bộ máy trận thật, vòng hologram sàn nằm ngay dưới đuôi tàu.
//  Kho: nền Hangar tối 30 %, bỏ #hdr9 (dùng thanh tài nguyên đỉnh), 4 tầng.
//  Điều hướng: Phúc lợi bỏ trang trung tâm "QUÀ" (Nav74) → tab thẳng; Cửa hàng luôn mở tab đầu; băng hướng dẫn không đè thanh tab;
//   bảng "CHÚC MỪNG NHẬN ĐƯỢC" có nhãn nguồn; mọi cửa Tiến bậc cũ (Evo82 / Adv70) → 1 màn Cường hóa · TIẾN BẬC (nc307), Kho bản sao là nút trong tab.
//  Tắt toàn bộ: window.V30B_OFF=true · riêng: LOB30 · KHO30 · NAV30 · TB30 (tiến bậc) · CUR30 (nhóm tiền tệ) · SFX30 · HAP30 (rung)
(()=>{
 const OFF=()=>window.V30B_OFF===true;const ON=k=>!OFF()&&window[k]!==false;
 const $=s=>document.querySelector(s),H=document.documentElement;
 const IMG=()=>window.V30B_IMG||{};
 const md=()=>{try{return mode;}catch{return 'menu';}};
 const tap=sel=>{const b=$(sel);if(b){b.click();return true;}return false;};
 const setT=(e,t)=>{t=String(t==null?'':t);if(e&&e.textContent!==t)e.textContent=t;};
 const setH=(e,h)=>{if(e&&e.__h!==h){e.__h=h;e.innerHTML=h;}};
 const setC=(e,c,v)=>{if(e&&e.classList.contains(c)!==!!v)e.classList.toggle(c,!!v);};
 const el=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;};
 const CNT={lob:0,frame:0,bgDraw:0,nav:0,evo:0,lab:0,spark:0,lock:0,siren:0,pick:0,boom:0,vib:0,drop:0};
 // ============ 1 · SẢNH ============
 const BOLT='<svg viewBox="0 0 24 24"><defs><linearGradient id="b30g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c4"/><stop offset=".5" stop-color="#ffc93a"/><stop offset="1" stop-color="#ff8a00"/></linearGradient></defs><path d="M13.5 1.5L4 13.2h6.3L8.6 22.5 20 9.8h-6.6z" fill="url(#b30g)" stroke="#5a2a00" stroke-width="1.1" stroke-linejoin="round"/></svg>';
 const GEAR='<svg viewBox="0 0 24 24"><path d="M12 8.2a3.8 3.8 0 1 0 0 7.6 3.8 3.8 0 0 0 0-7.6zm8.6 5.2l2-1.4-2-3.5-2.3.8a8 8 0 0 0-1.8-1L16 5.9h-4l-.5 2.4a8 8 0 0 0-1.8 1l-2.3-.8-2 3.5 2 1.4a8 8 0 0 0 0 2.1l-2 1.4 2 3.5 2.3-.8a8 8 0 0 0 1.8 1l.5 2.4h4l.5-2.4a8 8 0 0 0 1.8-1l2.3.8 2-3.5-2-1.4a8 8 0 0 0 0-2.1z" fill="#e9fbff" stroke="#05343f" stroke-width=".8"/></svg>';
 const FUSE='<svg viewBox="0 0 24 24"><path d="M12 2l3 6 6 1-4.5 4.3 1 6.2L12 16.6 6.5 19.5l1-6.2L3 9l6-1z" fill="#e9fbff" stroke="#05343f" stroke-width=".8"/><circle cx="12" cy="11.5" r="2.4" fill="#22d3ee"/></svg>';
 let root=null,last=null;
 const LEFT=[['mis','NHIỆM VỤ','ic_nhiemvu'],['pl','PHÚC LỢI','ic_phucloi'],['bst','BỘ SƯU TẬP','ic_bosuutap'],['exp','THÁM HIỂM','ic_thamhiem']];
 const RIGHT=[['chest','KHO BÁU','ic_khobau'],['shop','CỬA HÀNG','ic_cuahang']];
 /* T51 (chủ dự án 05/12 21:28): Sảnh gọn — đỉnh 3 trái / 3 phải, mục phụ gom vào TIỆN ÍCH, BỘ 1–3 / LƯU chuyển vào Kho, bệ nút bỏ 2 ổ tròn, hàng phụ KHO ĐỒ · PHI CÔNG · CỬA HÀNG. Tắt: window.T51LOB=false (hoặc T51=false) */
 const T51L=()=>window.T51!==false&&window.T51LOB!==false&&!!(window.T51_IMG&&T51_IMG.be_nut51);
 const LEFT51=[['mis','NHIỆM VỤ','ic_nhiemvu'],['pl','PHÚC LỢI','ic_phucloi'],['bst','BỘ SƯU TẬP','ic_bosuutap']];
 const RIGHT51=[['chest','KHO BÁU','ic_khobau'],['more','TIỆN ÍCH','ic_tienich'],['sys','HỆ THỐNG','ic_hethong']];
 const DECK51=[['kho','KHO ĐỒ',.0756,.0305,.3077,.2977,'b'],['pilot','PHI CÔNG',.3859,.0305,.6179,.2977,'b'],['shop','CỬA HÀNG',.6962,.0305,.9282,.2977,'b'],
  ['endless','VÔ TẬN',.054,.4198,.465,.8168,'o'],['camp','CHIẾN DỊCH',.535,.4198,.946,.8168,'y']];
 const MORE51=[['event83','SỰ KIỆN TUẦN'],['exp','THÁM HIỂM'],['fuse','XƯỞNG HỢP THỂ'],['wheel','VÒNG QUAY'],['challenge','THỬ THÁCH'],['story','CỐT TRUYỆN']];
 // ô bệ nút (phân số theo ảnh be_nut 780×286 — đo bằng mặt nạ màu bão hòa trong v30b_cat.py)
 const DECK=[['sys','HỆ THỐNG',.078,.140,.160,.364,'c'],['pilot','PHI CÔNG',.249,.143,.481,.364,'b'],['kho','KHO ĐỒ',.518,.140,.751,.364,'b'],['fuse','XƯỞNG HỢP THỂ',.838,.140,.922,.364,'c'],
  ['endless','VÔ TẬN',.054,.479,.465,.832,'o'],['camp','CHIẾN DỊCH',.535,.479,.946,.832,'y']];
 function build(){
  root=el('div','');root.id='lob30';root.hidden=true;
  const I=IMG();
  root.appendChild(topBar('t30'));
  const t51=T51L();if(t51){root.classList.add('t51');window.__t51lob=1;}
  const L=el('div','c30 c30L');for(const [k,n,ic] of (t51?LEFT51:LEFT))L.appendChild(dock(k,n,ic));
  const R=el('div','c30 c30R');for(const [k,n,ic] of (t51?RIGHT51:RIGHT))R.appendChild(dock(k,n,ic));
  if(!t51){const ld=el('div','ld30');for(const k of ['0','1','2','s'])ld.appendChild(btn('ld30b','ld:'+k,k==='s'?'<b>LƯU</b>':`<b>BỘ ${+k+1}</b>`));R.appendChild(ld);}
  const plate=el('div','pl30');
  const deck=el('div','dk30'+(t51?' dk51':''));deck.style.backgroundImage=t51?`url("${T51_IMG.be_nut51}")`:(I.be_nut?`url("${I.be_nut}")`:'');
  for(const [k,n,x0,y0,x1,y1,t] of (t51?DECK51:DECK)){const b=btn('dk30b dk30-'+t,'go:'+k,t==='c'?`<i>${k==='sys'?GEAR:FUSE}</i><small>${n}</small>`:t==='o'||t==='y'?`<b>${n}</b><small></small>`:`<b>${n}</b>`);
   b.style.cssText=`left:${(x0*100).toFixed(2)}%;top:${(y0*100).toFixed(2)}%;width:${((x1-x0)*100).toFixed(2)}%;height:${((y1-y0)*100).toFixed(2)}%`;deck.appendChild(b);}
  root.append(L,R,plate,deck);document.body.appendChild(root);
  root.addEventListener('click',onTap);
 }
 function btn(c,k,h){const e=el('div',c,h);e.setAttribute('role','button');e.tabIndex=0;e.dataset.l30=k;return e;}
 function dock(k,n,ic){const I=Object.assign({},IMG(),window.T51_IMG||{});return btn('dc30','go:'+k,`<i>${I[ic]?`<img alt="" src="${I[ic]}">`:''}</i><small>${n}</small><em class="dt30"></em>`);}
 function topBar(cls){const I=IMG();const t=el('div',cls+' tb30');t.innerHTML=`${I.thanh_dinh?`<img class="tbg" alt="" src="${I.thanh_dinh}">`:''}`;
  // ô theo ảnh thanh_dinh (780×121): hổ phách .064–.340 · giữa .359–.638 (đồng xu tới .436) · phải .658–.937 (kim cương tới .744); dọc .28–.774
  const pill=(k,x0,x1,icx)=>{const b=btn('tv30 tv30-'+k,'res:'+k,(k==='en'?`<i class="bolt">${BOLT}</i>`:'')+'<b>0</b>');/* % đệm tính theo bề ngang THANH (khối chứa), không theo ô */b.style.cssText=`left:${x0*100}%;width:${(x1-x0)*100}%;padding-left:${((icx-x0)*100+(k==='en'?6.4:.8)).toFixed(2)}%`;return b;};
  t.append(pill('en',.064,.340,.064),pill('cr',.359,.638,.436),pill('dm',.658,.937,.744));return t;}
 function shopGo(){try{if(typeof L9309!=='undefined'&&L9309.go){L9309.go('shop',0);return true;}}catch{}return tap('#hdr9 [data-h9b=shop]');}
 function onTap(e){const b=e.target.closest('[data-l30]');if(!b)return;e.stopPropagation();const k=b.dataset.l30;CNT.nav++;
  try{
   if(k.startsWith('res:')){tap('#lob22 [data-l22="'+k+'"]');return;}
   if(k.startsWith('ld:')){tap('#lob22 [data-l22="'+k+'"]');return;}
   const g=k.slice(3);
   if(g==='mis'||g==='pl'||g==='bst'){tap('#lob22 [data-l22="go:'+g+'"]');return;}
   if(g==='exp'){try{U3V23S.open('exp');}catch{tap('#lob22 [data-u3r=exp]');}return;}
   if(g==='chest'){try{Nav74.F.chest.go();}catch{shopGo();}return;}
   if(g==='shop'){shopGo();return;}
   if(g==='more'){more51();return;}
   if(g==='sys'){tap('#lob22 [data-l22=gear]');return;}
   if(g==='pilot'||g==='kho'||g==='endless'||g==='camp'){tap('#lob22 [data-l22="go:'+g+'"]');return;}
   if(g==='fuse'){const f=Nav74.F.sss;if(f&&f.lk&&!f.lk()){try{toast('XƯỞNG HỢP THỂ MỞ Ở ẢI '+(f.lv||40));}catch{}return;}if(f&&f.go)f.go();return;}
  }catch(err){}}
 // T51 · bảng TIỆN ÍCH (mục phụ ít dùng)
 function more51(){let m=$('#mo51');if(!m){m=el('div','');m.id='mo51';m.innerHTML='<div class="mo51c"><div class="mo51h"><b>SỰ KIỆN · TIỆN ÍCH</b><i role="button" data-m51="x">✕</i></div><div class="mo51g"></div></div>';
   m.addEventListener('click',e=>{const b=e.target.closest('[data-m51]');if(!b){if(e.target===m)m.hidden=true;return;}e.stopPropagation();const k=b.dataset.m51;m.hidden=true;if(k==='x')return;
    try{if(k==='exp'){try{U3V23S.open('exp');}catch{tap('#lob22 [data-u3r=exp]');}return;}if(k==='fuse'){onTap({target:{closest:()=>({dataset:{l30:'go:fuse'}})},stopPropagation(){}});return;}
     const f=Nav74.F[k];if(!f)return;if(f.lk&&!f.lk()){try{toast((f.n||'')+' MỞ Ở ẢI '+(f.lv||''));}catch{}return;}f.go&&f.go();}catch{}});document.body.appendChild(m);}
  const I=Object.assign({},IMG(),window.T51_IMG||{});const g=m.querySelector('.mo51g');let h='';
  for(const [k,n] of MORE51){let lk=false;try{if(k!=='exp'&&k!=='fuse'){const f=Nav74.F[k];lk=!!(f&&f.lk&&!f.lk());}else if(k==='fuse'){const f=Nav74.F.sss;lk=!!(f&&f.lk&&!f.lk());}}catch{}
   const UK={event83:'calendar',wheel:'target',challenge:'swords',story:'badge'};let ic=k==='exp'?I.ic_thamhiem:null;if(!ic&&UK[k])try{ic=UI_ICONS.src(UK[k]);}catch{}h+=`<div role="button" class="mo51b${lk?' lk':''}" data-m51="${k}"><i class="mi51 mi51-${k}">${ic?`<img alt="" src="${ic}">`:(k==='fuse'?FUSE:'')}</i><b>${n}</b></div>`;}
  g.innerHTML=h;m.hidden=false;CNT.more=(CNT.more||0)+1;}
 function inLobby(){try{return ON('LOB30')&&window.LOB222&&LOB222.inLobby();}catch{return false;}}
 function syncTop(t){for(const k of ['en','cr','dm']){const v=$('#hdr9 [data-v='+k+']');setT(t.querySelector('.tv30-'+k+' b'),v?v.textContent:'');}}
 function sync(){
  syncTop(root.querySelector('.t30'));
  for(const [k] of (window.__t51lob?LEFT51.concat(RIGHT51):LEFT.concat(RIGHT))){if(k==='more'||k==='sys')continue;const n=root.querySelector('[data-l30="go:'+k+'"]');let on=false;
   if(k==='exp'){try{on=U3V23S.exDone()&&U3V23S.capLeft()>0;}catch{}}
   else if(k==='chest'){try{on=!!Cot307.items().find(x=>x.k==='chest'&&x.dot&&x.dot());}catch{}}
   else{const o=$('#lob22 [data-l22="go:'+k+'"]');on=!!o&&o.classList.contains('dot');}
   setC(n,'dot',on);}
  for(const k of ['0','1','2','s']){const o=$('#lob22 [data-l22="ld:'+k+'"]'),n=root.querySelector('[data-l30="ld:'+k+'"]');if(o&&n){setC(n,'on',o.classList.contains('on'));setC(n,'em',o.classList.contains('em'));}}
  const pl=$('#lob22 .l22plate');setH(root.querySelector('.pl30'),pl?pl.innerHTML:'');
  const cs=$('#lob22 .l22cta.g22c small'),es=$('#lob22 .l22cta.crim small');setT(root.querySelector('[data-l30="go:camp"] small'),cs?cs.textContent:'');setT(root.querySelector('[data-l30="go:endless"] small'),es?es.textContent:'');
  const f=window.Nav74&&Nav74.F&&Nav74.F.sss;setC(root.querySelector('[data-l30="go:fuse"]'),'lk',!!(f&&f.lk&&!f.lk()));}
 /* Độ nét Sảnh (chủ dự án 04/12: chiến cơ / tàu con ở Sảnh mờ so với nút):
    · khung trận (nguồn chép lên sân khấu) vẽ ở LOBRS30 = DPR (≤2) × (bề ngang sân khấu / 480) × 1,78 (độ phóng hangar-v41), trần 2,4 — trước đây NHẸ 1,0 → phóng ~2,9×
    · canvas sân khấu theo DPR thiết bị (≤2) kể cả NHẸ (DPRU1 cũ ép 1) · imageSmoothingQuality 'high'. Tắt: window.SHARP30=false */
 /* tự hạ theo nhịp khung Sảnh (máy yếu): trần 2,0 → 1,6 → 1,3 → 1,0 khi trung vị 60 khung > 20 ms (đo trên máy không GPU: ×2,4 làm Sảnh 60 → 20 khung/giây) */
 const LV30=[2.0,1.6,1.3,1.0];let lvi=0,ft=[],lt=0,hold30=0;
 function lobFps(){if(!window.__h30){lt=0;ft.length=0;return;}const n=performance.now();if(lt){ft.push(n-lt);if(ft.length>=60){const a=ft.slice().sort((x,y)=>x-y)[30];ft.length=0;if(hold30>0)hold30--;else if(a>20&&lvi<LV30.length-1){lvi++;hold30=2;CNT.rsDrop=(CNT.rsDrop||0)+1;}}}lt=n;}
 (function loop30(){requestAnimationFrame(loop30);try{lobFps();}catch{}})();
 function lobRs(on){let v=0;if(on&&window.SHARP30!==false){const d=Math.min(2,devicePixelRatio||1),sw=Math.min(innerWidth,480);v=Math.min(window.LOBRS30MAX||LV30[lvi],Math.max(1,d*(sw/480)*(sw<420?1.78:1.5)));v=Math.round(v*20)/20;}
  if((window.LOBRS30||0)!==v){window.LOBRS30=v||undefined;try{resize();}catch{}CNT.rs=v;}}
 function hookDpr(){if(window.__v30dpr||typeof window.DPRU1!=='function')return;window.__v30dpr=1;const o=window.DPRU1;window.DPRU1=function(){if(window.__h30&&window.SHARP30!==false)return Math.min(2,devicePixelRatio||1);return o.apply(this,arguments);};}
 function tickLobby(){if(!document.body)return;if(!root)build();const on=inLobby();if(on!==last){last=on;root.hidden=!on;setC(H,'lob30',on);window.__h30=on;if(on)CNT.lob++;}let pl=false;try{pl=mode==='play'||mode==='pause';}catch{}lobRs(on&&!pl);hookDpr();if(on)try{sync();}catch(e){}}
 // nền Hangar trên sân khấu hangar-v41: thay nền tranh cũ, căn vòng hologram (y .6276 ảnh) ngay dưới đuôi tàu (padY = chân tàu)
 let hIm=null;const RING=.6276;
 function hangarIm(){if(!hIm&&IMG().sanh_hangar){hIm=new Image();hIm.src=IMG().sanh_hangar;}return hIm&&hIm.complete&&hIm.naturalWidth?hIm:null;}
 function hookHolo(){if(window.__v30holo||typeof window.HOLO212Draw!=='function')return;const o=window.HOLO212Draw;window.__v30holo=1;
  window.HOLO212Draw=function(g,SW,SH,padY,k){if(window.__h30&&ON('LOB30')){g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';const im=hangarIm();if(im){const s=Math.max(SW/im.naturalWidth,SH/im.naturalHeight),dw=im.naturalWidth*s,dh=im.naturalHeight*s;
     const ry=padY+(window.RING30!=null?+window.RING30:22);let y0=ry-RING*dh;y0=Math.min(0,Math.max(SH-dh-SH*.2,y0));g.fillStyle='#07080c';g.fillRect(0,0,SW,SH);g.drawImage(im,SW/2-dw/2,y0,dw,dh);CNT.bgDraw++;return true;}}
   return o.apply(this,arguments);};}
 // ============ 2 · KHO ============
 let kbar=null;
 function tickKho(){const doll=$('#hub40 .hb-doll.d9');const on=ON('KHO30')&&!!doll&&md()==='menu'&&!$('#hub40').hidden&&getComputedStyle($('#hub40')).display!=='none';
  setC(H,'kho30',on);if(!kbar){kbar=topBar('k30t');kbar.id='k30bar';kbar.addEventListener('click',e=>{const b=e.target.closest('[data-l30]');if(!b)return;e.stopPropagation();tap('#hdr9 [data-h9b='+b.dataset.l30.slice(4)+']')||tap('#lob22 [data-l22="'+b.dataset.l30+'"]');});document.body.appendChild(kbar);}
  kbar.hidden=!on;if(on){syncTop(kbar);if(IMG().sanh_hangar&&doll.__bg30!==1){doll.__bg30=1;doll.style.setProperty('--hg30',`url("${IMG().sanh_hangar}")`);}}}
 // ============ 3 · ĐIỀU HƯỚNG ============
 let navDone=0;
 function hookNav(){if(!ON('NAV30'))return;
  // Phúc lợi: bỏ trang trung tâm "QUÀ" (Nav74.page gifts) — tab Quà 7 ngày + Thẻ tháng đi thẳng
  try{if(typeof L9309!=='undefined'&&L9309.H&&L9309.H.pl&&L9309.H.mis&&!L9309.H.__v30){const Hh=L9309.H;Hh.__v30=1;navDone=1;
    const gG=id=>()=>{try{Nav74.page('__g30');}catch{}const p=$('#nav74p');try{G30(id);}catch{}if(p)p.hidden=true;};
    Hh.pl.t=Hh.pl.t.filter(t=>t&&t.k!=='gifts');Hh.pl.t.push({k:'nb30',n:'QUÀ 7 NGÀY',go:gG('g_nb')},{k:'pass30',n:'THẺ THÁNG',go:gG('g_pass')});
    // Cửa hàng: Chợ Đen đầu · Bách khoa sang Bộ sưu tập
    if(Hh.shop){const t=Hh.shop.t,f=k=>t.find(x=>x&&x.k===k);const cx=f('codex');Hh.shop.t=[f('market'),f('chest'),f('wheel'),f('shop2')].filter(Boolean);if(cx&&Hh.bst&&!Hh.bst.t.find(x=>x.k==='codex'))Hh.bst.t.push(cx);}}}catch(e){}
  try{if(window.Nav74&&!Nav74.__v30){Nav74.__v30=1;const op=Nav74.page;Nav74.page=function(k){if(k==='gifts'&&ON('NAV30')){try{L9309.go('pl',0);return;}catch{}}if(k==='__g30')return op.call(this,'gifts');return op.apply(this,arguments);};}}catch{}}
 function G30(id){const p=$('#nav74p');const b=p&&p.querySelector('[data-go74="'+id+'"]');if(b)b.click();}
 // dọn phần tử ẩn chết (giữ nút gốc mà mô-đun khác bấm hộ: #lb68 .cta.*, #hdr9 [data-h9b])
 function sweepDead(){if(!ON('NAV30'))return;for(const s of ['#nav74','.c307','#cot307','.sk307 svg','#cd9']){for(const e of document.querySelectorAll(s)){if(e.dataset.d30)continue;e.dataset.d30=1;e.style.setProperty('display','none','important');CNT.drop++;}}}
 // bảng "CHÚC MỪNG NHẬN ĐƯỢC": ghi nguồn (nút vừa bấm / tab đang mở)
 let lastSrc='',lastT=0;
 document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button,[role=button],[data-h9t]');if(!b)return;const t=(b.textContent||'').replace(/\s+/g,' ').trim();if(t&&t.length<40){lastSrc=t;lastT=performance.now();}},true);
 function labelQua(){const q=$('#q307.open .q307-em');if(!q||q.querySelector('.src30')||!ON('NAV30'))return;let s='';const tab=$('#hub9 [aria-pressed="true"], #hub9 .on');
  if(performance.now()-lastT<4000&&lastSrc)s=lastSrc;else if(tab)s=tab.textContent.trim();if(!s)s='PHẦN THƯỞNG';s=s.replace(/[✕×]/g,'').trim();
  const sm=el('small','src30');sm.textContent='TỪ: '+s.toUpperCase().slice(0,34);q.appendChild(sm);CNT.lab++;}
 // ============ 4 · TIẾN BẬC 1 MÀN ============
 let evoInNc=0;
 function hookEvo(){if(!ON('TB30')||!window.Evo82||Evo82.__v30)return;Evo82.__v30=1;const o=Evo82.open;
  Evo82.open=function(kind,ref){if(ON('TB30')&&!evoInNc&&kind!=null&&ref!=null&&typeof NC307!=='undefined'){try{const id=kind==='craft'?'craft:'+(ref|0):ref;if(NC307.get(id)){CNT.evo++;NC307.open(id,'adv');return;}}catch{}}return o.apply(this,arguments);};}
 function advBtn(){if(!ON('TB30'))return;const n=$('#nc307');if(!n||n.hidden||typeof NC307==='undefined'||NC307.mode()!=='adv')return;const box=n.querySelector('.nc307-in');if(!box||box.querySelector('.kbs30'))return;
  const b=el('button','kbs30','KHO BẢN SAO · NGUYÊN LIỆU PHỤ ›');b.type='button';b.addEventListener('click',ev=>{ev.stopPropagation();evoInNc=1;try{Evo82.open();}catch{}evoInNc=0;});box.appendChild(b);}
 // ============ 5 · NHÓM MÀU TIỀN TỆ ============
 const CUR=[['kt','KINH TẾ','#ffd166',/Hợp kim|Kim cương|Thể lực|Vé/i],['cb','CƯỜNG HÓA / TIẾN BẬC','#5ee7ff',/Đá XP|VL |Nguyên liệu|Bản sao|Lục|Lam|Tím|Ép Xung|Lõi Ép|Tẩy|Đá/i],['ht','HỢP THỂ / SSS','#ff6b9a',/M[1-4]\b|Lõi Phản|Hợp Kim Siêu|Mạch Đồng|Chip Điều|Lõi Siêu Hợp/i],['vk','VKTT / PHI CÔNG','#b98cff',/Linh kiện|Thẻ EXP|Tinh thể|Tinh Thể|Mảnh|Lõi phi/i]];
 const ORD30=[0,2,3,1];/* kinh tế → hợp thể → VKTT/phi công → cường hóa (nhóm rộng nhất xét sau cùng) */const curOf=t=>{for(const i of ORD30){const c=CUR[i];if(c[3].test(t))return c;}return null;};
 function tagCur(){if(!ON('CUR30'))return;const box=$('#k307 .k307-in');if(!box||box.dataset.c30===box.innerHTML.length+'')return;let n=0;
  for(const r of box.querySelectorAll('.k307-res')){/* chỉ hàng TÀI NGUYÊN, không đụng hàng trang bị */const t=((r.querySelector('.k307-ri')||r).textContent||'').trim();const c=curOf(t);if(!c)continue;r.style.setProperty('--cg30',c[2]);r.classList.add('cg30');r.dataset.cg30=c[1];if(!r.title)r.title=c[1];n++;}
  box.dataset.c30=box.innerHTML.length+'';}
 // ============ 6 · SFX + RUNG ============
 let ac=null,bus=null;const lastP={},live=[];const SFXCAP=6,CD={spark:70,lock:400,siren:2400,pick:45,boom:85};
 const sndOn=()=>{try{return !!sound;}catch{return true;}};
 function actx(){if(ac)return ac;try{ac=(window.Audio393&&Audio393.ctx&&Audio393.ctx())||null;}catch{}if(!ac){try{ac=(typeof audio!=='undefined'&&audio)||null;}catch{}}
  if(ac&&!bus){const c=ac.createDynamicsCompressor();c.threshold.value=-16;c.ratio.value=6;const g=ac.createGain();g.gain.value=.5;g.connect(c);c.connect(ac.destination);bus=g;}return ac;}
 function voice(k,fn){if(!ON('SFX30')||!sndOn())return false;const n=performance.now();if(n-(lastP[k]||0)<CD[k])return false;const a=actx();if(!a||a.state!=='running'||!bus)return false;
  for(let i=live.length-1;i>=0;i--)if(live[i]<a.currentTime)live.splice(i,1);if(live.length>=SFXCAP){CNT.drop++;return false;}lastP[k]=n;const d=fn(a,a.currentTime);live.push(a.currentTime+d);CNT[k]=(CNT[k]||0)+1;return true;}
 function osc(a,t,type,f0,f1,d,v,dst){const o=a.createOscillator(),g=a.createGain();o.type=type;o.frequency.setValueAtTime(f0,t);if(f1)o.frequency.exponentialRampToValueAtTime(f1,t+d);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(dst||bus);o.start(t);o.stop(t+d+.02);}
 let NZ=null;function noise(a,t,d,v,type,f,q){if(!NZ){NZ=a.createBuffer(1,a.sampleRate*.5,a.sampleRate);const x=NZ.getChannelData(0);let s=77;for(let i=0;i<x.length;i++){s=(Math.imul(s,1664525)+1013904223)>>>0;x[i]=s/2147483648-1;}}
  const b=a.createBufferSource(),fl=a.createBiquadFilter(),g=a.createGain();b.buffer=NZ;fl.type=type;fl.frequency.value=f;fl.Q.value=q||1;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);b.connect(fl);fl.connect(g);g.connect(bus);b.start(t);b.stop(t+d+.02);}
 const SFX={
  spark:()=>voice('spark',(a,t)=>{noise(a,t,.05,.55,'highpass',6500,1.2);osc(a,t,'square',2600,1700,.035,.12);return .06;}),      // tia lửa chạm giáp boss: sắc, ngắn
  lock:()=>voice('lock',(a,t)=>{noise(a,t,.08,.7,'bandpass',1800,3);osc(a,t,'square',160,90,.09,.3);osc(a,t+.07,'square',240,120,.07,.22);noise(a,t+.07,.05,.5,'bandpass',3200,4);return .16;}), // khóa khớp cơ khí
  siren:()=>voice('siren',(a,t)=>{for(let k=0;k<2;k++){const s=t+k*.42;osc(a,s,'sawtooth',620,880,.36,.16);osc(a,s,'sine',310,440,.36,.2);}return .86;}),            // WARNING 2 nhịp
  pick:()=>voice('pick',(a,t)=>{osc(a,t,'sine',1760,2640,.07,.16);osc(a,t+.03,'triangle',3520,3520,.06,.07);return .1;}),          // nhặt tinh thể giòn
  boom:()=>voice('boom',(a,t)=>{osc(a,t,'sine',130,42,.16,.45);noise(a,t,.12,.35,'lowpass',900,.7);return .17;})};             // nổ quái trầm, ngắt gọn
 // ai đang kêu tiếng này rồi thì nhường (SND24 có còi / chuông / nổ riêng) → không kêu đôi
 const s24=()=>{try{return window.SND24!==false&&window.V24!==false&&typeof SND24!=='undefined';}catch{return false;}};
 let pc={hit:0,tf2:0,kill:0,pick:0,warn:false,sup:0,rob:false,ph:-1,wb:0};
 function vib(p){if(!ON('HAP30'))return;try{if(window.Audio393&&Audio393.vibrate){Audio393.vibrate(p);CNT.vib++;}}catch{}}
 function pollFx(){if(md()!=='play')return;const C=window.V30A?V30A.cnt():null;
  if(C){if(C.hit>pc.hit)SFX.spark();if(C.tf2>pc.tf2&&!pc.tfOn){SFX.lock();}pc.tfOn=C.tf2>pc.tf2;pc.hit=C.hit;pc.tf2=C.tf2;}
  let warn=false;try{warn=!!(Feedback31.state().pending);}catch{}if(warn&&!pc.warn&&!s24())SFX.siren();if(warn&&!pc.warn)CNT.warnSeen=(CNT.warnSeen||0)+1;pc.warn=warn;
  let st=0;try{st=superTime;}catch{}if(st>0&&!(pc.sup>0))vib([18,30,40]);pc.sup=st;
  let rb=false;try{rb=!!(activeRobot&&activeRobot.super);}catch{}if(rb&&!pc.rob)vib([30,40,60]);pc.rob=rb;
  let ph=-1;try{ph=boss&&!boss.dead?(boss.phase|0):-1;}catch{}if(ph>pc.ph&&pc.ph>=0)vib([40,30,40]);pc.ph=ph;}
 function hookSfx(){
  try{if(typeof Pickup51!=='undefined'&&!Pickup51.__s30&&Pickup51.collect){Pickup51.__s30=1;const o=Pickup51.collect;Pickup51.collect=function(){const r=o.apply(this,arguments);if(!s24())SFX.pick();return r;};}}catch{}
  try{if(typeof kill==='function'&&!window.__k30s){window.__k30s=1;const o=kill;window.kill=kill=function(e){const r=o.apply(this,arguments);try{if(!s24()&&e&&!e.boss)SFX.boom();}catch{}return r;};}}catch{}}
 // ============ 7 · MASTER_CATALOG ============
 function catalog(){const n14=(typeof NC14==='number'?NC14:14),nct=(typeof NCT==='number'?NCT:8);const C={v:1,ships:[],ct:[],sets:[],gear:{armor:[],missiles:[],sidearm:[]},rig:{},img:{}};
  try{for(let i=0;i<n14;i++){let nm='';try{nm=crafts[i].name;}catch{}C.ships.push({i,name:nm,body:SHIP118?Object.keys(SHIP118[String(i)]||{}):[],evo:['dan','canh','song'].map(b=>'tau'+(i+1)+'_'+b),col:(window.SHIP309COL||{})[i]||null});}}catch{}
  try{for(let i=0;i<nct;i++){let M={};try{M=SSS_MODELS[i]||{};}catch{}C.ct.push({i,name:M.name||'',color:M.color||'',f:[1,2,3].map(k=>'ct'+(i+1)+'_f'+k),r:[1,2,3].map(k=>'ct'+(i+1)+'_r'+k),dan:[1,2,3].map(k=>'ct'+(i+1)+'_dan_'+k),rig:'ct'+(i+1)});}}catch{}
  try{C.sets=(window.V26A&&V26A.SETS?V26A.SETS:[]).map((s,k)=>({k,id:s.id,ten:s.ten,ship:s.ship!=null?s.ship:s.c,ct:s.ct,col:s.col,gear:s.gear||s.items||null}));}catch{}
  try{for(const it of GearCatalog?Object.entries(GearCatalog):[]){const [id,g]=it;if(C.gear[g.kind])C.gear[g.kind].push({id,name:g.name});}}catch{}
  C.count={ships:C.ships.length,ct:C.ct.length,sets:C.sets.length};
  // ảnh: tra cứu 1 chỗ (thả sprite mới vào đúng khóa là cả game đổi theo)
  C.src=(k)=>{for(const B of [window.EVO21_IMG,window.V30B_IMG,window.V30A_IMG])if(B&&B[k])return B[k];return '';};
  C.set=(k,v)=>{if(window.EVO21_IMG)EVO21_IMG[k]=v;return true;};
  return C;}
 let MC=null;Object.defineProperty(window,'MASTER_CATALOG',{configurable:true,get(){if(!MC)MC=catalog();return MC;}});
 // ============ vòng chạy ============
 function tick(){if(OFF())return;try{tickLobby();}catch(e){}try{tickKho();}catch{}try{hookHolo();hookNav();hookEvo();advBtn();labelQua();tagCur();}catch{}
  if(md()!=='play'){try{sweepDead();}catch{}}}
 function init(){addCss();tick();setInterval(tick,300);setInterval(()=>{try{pollFx();}catch{}},50);hookSfx();setTimeout(hookSfx,3000);
  for(const k in IMG()){if(/^ic_|thanh/.test(k)){const i=new Image();i.src=IMG()[k];}}hangarIm();}
 // ============ CSS ============
 function addCss(){if($('#v30b-css'))return;const P='html.lob30 body'+':not(#_v30)'.repeat(80),K='html.kho30 body:not('+'#_v30'.repeat(140)+')'/* > u1v23 (120 id) */,A='html body'+':not(#_v30)'.repeat(80);
  const st=el('style');st.id='v30b-css';st.textContent=`
${P} #lob22{display:none!important}
${P} #hgr41 .h1-stage canvas{position:fixed!important;left:0!important;top:0!important;width:100vw!important;height:100vh!important;-webkit-mask-image:none!important;mask-image:none!important;filter:none!important;border-radius:0!important}
${P} #hgr41 .h1-stage .sk307,${P} #hgr41 .h1-stage{background:#07080c!important}
${P} #hgr41 .h1-stage::before{display:none!important}
${P} #hgr41,${P} #hgr41 .h1-col,${P} #hgr41 .h1-stage,${P} #hgr41 .sk307,${P} #hgr41 .du22{overflow:visible!important;clip-path:none!important;contain:none!important;-webkit-mask-image:none!important;mask-image:none!important}
${P} #hgr41 .h1-col{background:none!important}
${P} #hgr41 .h1-chev{top:calc(var(--sat42,0px) + 44%)!important}
${P} #hgr41 .h1-chev.l{left:68px!important}${P} #hgr41 .h1-chev.r{right:68px!important}
${P} #tt84{position:fixed!important;left:50%!important;right:auto!important;translate:-50% 0!important;transform:none!important;top:auto!important;bottom:calc(var(--sab42,0px) + 168px)!important;width:auto!important;max-width:min(232px,calc(100vw - 150px))!important;height:18px!important;padding:0 10px!important;font-size:9.5px!important;line-height:18px!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;z-index:80!important;margin:0!important}
#lob30{position:fixed;inset:0;z-index:79;pointer-events:none;color:#eaf6ff;-webkit-user-select:none;user-select:none;font-family:inherit}
#lob30[hidden],#k30bar[hidden]{display:none}
#lob30 [role=button],#k30bar [role=button]{pointer-events:auto;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:scale .08s,filter .08s}
#lob30 [role=button]:active,#k30bar [role=button]:active{scale:.94;filter:brightness(1.25)}
.tb30{position:fixed;left:50%;translate:-50% 0;top:calc(var(--sat42,0px) + 4px);width:min(380px,calc(100vw - 10px));aspect-ratio:780/121;z-index:80;pointer-events:none}
.tb30 .tbg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.tb30 .tv30{position:absolute;top:28%;height:49.4%;display:flex;align-items:center;justify-content:center;box-sizing:border-box;gap:3px}
.tb30 .tv30 b{flex:1;min-width:0;text-align:center;font:900 12px/1 inherit;color:#fff;letter-spacing:.3px;white-space:nowrap;overflow:hidden;text-shadow:0 0 4px #000,0 1px 2px #000;padding-right:4%}
.tb30 .tv30-en b{color:#fff6dc;text-shadow:0 0 4px #4a2200,0 1px 2px #000}
.tb30 .bolt{position:absolute;left:5%;top:50%;translate:0 -50%;width:20px;height:20px;filter:drop-shadow(0 0 3px #ffb300)}
.tb30 .bolt svg{width:100%;height:100%}
#k30bar{position:fixed}
#lob30 .c30{position:absolute;top:calc(var(--sat42,0px) + 70px);display:flex;flex-direction:column;align-items:center;gap:15px}
#lob30 .c30L{left:6px}#lob30 .c30R{right:6px}
#lob30 .dc30{position:relative;width:54px;height:56px;display:grid;place-items:center}
#lob30 .dc30 i,#lob30 .dc30 img{width:54px;height:56px;display:block;filter:drop-shadow(0 2px 4px #000c)}
#lob30 .dc30 small{position:absolute;top:calc(100% - 3px);left:50%;translate:-50% 0;font:900 8.6px/1 inherit;letter-spacing:.2px;white-space:nowrap;color:#eaf6ff;text-shadow:0 0 3px #000,0 1px 2px #000,0 0 6px #000}
#lob30 .c30R .dc30 small{color:#ffe9a8}
#lob30 .dt30{position:absolute;top:1px;right:1px;width:10px;height:10px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 0 1.5px #2a0606,0 0 5px #ff3b3b;display:none}
#lob30 .dc30.dot .dt30{display:block}
#lob30 .ld30{display:flex;flex-direction:column;gap:5px;margin-top:4px}
#lob30 .ld30b{width:52px;height:24px;display:grid;place-items:center;border-radius:5px;clip-path:polygon(6px 0,100% 0,100% calc(100% - 6px),calc(100% - 6px) 100%,0 100%,0 6px);background:linear-gradient(#25406d,#0f1f3c);box-shadow:inset 0 0 0 1px #8fb6e655}
#lob30 .ld30b b{font:900 9.5px/1 inherit;color:#dff1ff;text-shadow:0 1px 2px #000}
#lob30 .ld30b.on{background:linear-gradient(#2a8fd6,#13417a);box-shadow:inset 0 0 0 1px #7ff0ff}
#lob30 .ld30b.on b{color:#fff}
#lob30 .ld30b[data-l30="ld:s"] b{color:#8dffcf}
#lob30 .pl30{position:absolute;left:50%;translate:-50% 0;bottom:calc(var(--sab42,0px) + 188px);max-width:calc(100vw - 140px);text-align:center;line-height:1.15;pointer-events:none}
#lob30 .pl30 b{display:block;font:900 13px/1.15 inherit;letter-spacing:.4px;color:#fff;text-shadow:0 0 8px #3fb6ff,0 1px 2px #000;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#lob30 .pl30 small{display:block;font:700 9.5px/1.2 inherit;color:#d7ecff;text-shadow:0 1px 2px #000,0 0 4px #000;white-space:nowrap}
#lob30 .pl30 small i{font-style:normal;color:#ffd76a}
#lob30 .dk30{position:absolute;left:50%;translate:-50% 0;bottom:calc(var(--sab42,0px) + 4px);width:min(390px,100vw);aspect-ratio:780/286;background:center/100% 100% no-repeat}
#lob30 .dk30b{position:absolute;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
#lob30 .dk30b b{font:900 13px/1 inherit;letter-spacing:.6px;color:#fff;white-space:nowrap;-webkit-text-stroke:3px #031a3d;paint-order:stroke fill;text-shadow:0 1px 2px #000}
#lob30 .dk30-o b,#lob30 .dk30-y b{font-size:17px;letter-spacing:1px}
#lob30 .dk30-o b{-webkit-text-stroke-color:#5a0c00}#lob30 .dk30-y b{-webkit-text-stroke-color:#5a3900}
#lob30 .dk30b small{margin-top:3px;font:800 8.5px/1 inherit;letter-spacing:.6px;color:#fff;-webkit-text-stroke:2.4px #3a1600;paint-order:stroke fill}
#lob30 .dk30b small:empty{display:none}
#lob30 .dk30-c i{width:58%;height:58%;display:block}#lob30 .dk30-c i svg{width:100%;height:100%}
#lob30 .dk30-c small{position:absolute;top:calc(100% + 1px);font:900 7.6px/1 inherit;letter-spacing:.2px;color:#bff4ff;-webkit-text-stroke:2.2px #021018;paint-order:stroke fill;white-space:nowrap}
#lob30 .dk30b.lk{filter:saturate(.3) brightness(.75)}
${K} #hdr9{display:none!important}
${K}{--h9:calc(var(--sat42,0px) + 66px)!important}
${K} #hub40{top:calc(var(--sat42,0px) + 64px)!important}
${K} #hub40 .hb-doll.d9{background:linear-gradient(rgba(3,6,12,.30),rgba(3,6,12,.30)),var(--hg30) 50% 62%/cover no-repeat!important}
${K} #hub40 .hb-doll.d9 .stg9{background:none!important}
${K} #hub40 .hb-doll.d9 .u1st{background:none!important;border:0!important;box-shadow:none!important;padding:0!important}
${K} #hub40 .hb-doll.d9 .u1st ul.k30{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px}
${K} #hub40 .hb-doll.d9 .u1st ul.k30 li{display:flex;align-items:center;gap:4px;font:800 10.5px/1.25 inherit;color:#e9f4ff;text-shadow:0 1px 2px #000,0 0 4px #000}
${K} #hub40 .hb-doll.d9 .u1st ul.k30 li svg{width:11px;height:11px;flex:none}
${K} #hub40 .hb-doll.d9 .u1st ul.k30 li small{font:700 10px/1.25 inherit;color:#bcd8f2}
${K} #hub40 .hb-doll.d9 .u1st ul.k30 li b{color:#fff;margin-left:2px}
${K} #hub40 .hb-doll.d9 .u1st ul.k30 li.cp small{color:#ffe08a;letter-spacing:.4px}
${K} #hub40 .hb-doll.d9 .u1st ul.k30 li.cp b{font-size:16px;color:#ffd84a;text-shadow:0 0 6px #b36b00,0 1px 2px #000}
${K} header{visibility:hidden!important}
${K} #hub40 .hb-doll.d9 *:has(> em.pl22) i.c9e{display:none!important}
${K} #hub40 .hb-doll.d9 .ar9{top:322px!important;bottom:auto!important;translate:none!important;transform:none!important}
${K} #hub40 .hb-doll.d9 .u1st ul.k30 li small,${K} #hub40 .hb-doll.d9 .u1st ul.k30 li b{white-space:nowrap!important;flex:none!important}
${K} #hub40 .hb-doll.d9 .c9sc{position:absolute!important;right:4px!important;left:auto!important;bottom:auto!important;inset:auto 4px auto auto!important;grid-template:none!important;grid-row:auto!important;grid-column:auto!important;grid-area:auto!important;transform:none!important;translate:none!important;top:100px!important;width:58px!important;height:auto!important;flex-direction:column!important;display:flex!important;gap:3px!important;background:none!important;border:0!important;box-shadow:none!important}
${K} #hub40 .hb-doll.d9 .c9sc > button{width:58px!important;min-width:0!important;height:36px!important;flex:none!important}
${A} #q307 .q307-em small.src30{display:block;margin-top:6px;font:800 11px/1.2 inherit;letter-spacing:.8px;color:#ffe08a;text-shadow:0 1px 2px #000}
html.hub9on body .g75b{display:none!important}
${A} #nc307 .kbs30{display:block;margin:8px auto 0;padding:8px 14px;border:0;border-radius:6px;font:800 11px/1 inherit;letter-spacing:.5px;color:#dff1ff;background:linear-gradient(#25406d,#0f1f3c);box-shadow:inset 0 0 0 1px #8fb6e688;cursor:pointer}
${A} #k307 .cg30{box-shadow:inset 3px 0 0 var(--cg30)!important}
${A} #k307 .cg30::after{content:attr(data-cg30);position:absolute;right:4px;top:2px;font:800 7px/1 inherit;letter-spacing:.3px;color:var(--cg30);opacity:.9;pointer-events:none}
${A} #k307 .cg30{position:relative}
${A} .m63.sk69.in30{position:relative!important;inset:auto!important;background:none!important;display:block!important;z-index:auto!important;padding:0!important}
${A} .m63.sk69.in30 > .m63-card{position:relative!important;max-height:none!important;width:auto!important;transform:none!important;margin:0!important}
${A} .m63.sk69.in30 .m63-x,${A} .m63.sk69.in30 .m63-eye,${A} .m63.sk69.in30 .m63-card::before{display:none!important}
${A} .sk8 .tb8.t30 button{flex:1}
`;document.head.appendChild(st);}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
 window.V30B={cnt:()=>Object.assign({},CNT),SFX,tick,inLobby,catalog:()=>(MC=catalog()),DECK,CUR};
})();
