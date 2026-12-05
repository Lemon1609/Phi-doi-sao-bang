'use strict';
// V3.0 · KHUNG 13 SET (chủ dự án 05/12 12:11 — bảng ghép đã duyệt 11:21). Nạp sau odw30, trước dev30. Tắt: window.SET13=false (đặt trước khi tải).
//  Dữ liệu: src/sets_v26.json — 13 Set thường (Hạng B #1–2 · A #3–5 · S #6–13; ô tàu + giáp + tên lửa + tàu con; nhóm Bạo Tẩu st.bt)
//   + 7 Bộ Chiến Thần (kind 'ct': #G0 · #G-A1 · #G-A2 · #G1–#G4 = Chiến Thần + 3 Trang bị Hợp Thể). Tính Bộ / +2 s Bạo Tẩu: v26a.js · hiệu ứng nhóm: odw30.js.
//  Ở đây:
//   1) Công thức Chiến Thần mới (FusionBlueprints.pairs đổi lúc dựng — set13_rep.py; SSS_MODELS.pair đổi tại đây cho đồng bộ hình / chữ).
//   2) CT4 Hư Không Đế Vương nghỉ hưu: ẩn khỏi dải Hợp Thể, Bách khoa; mig30 v3 đã gỡ khỏi save + hoàn M1–M4; hợp kim (◈) hoàn tại đây 1 lần.
//   3) Lớp CHỮ HIỂN THỊ bậc mới (chủ dự án chọn "đổi tên S→A, SS→S"): thang Cơ bản · A · S — mã nội bộ giữ nguyên ('S'/'SS' trong save và
//      trong 79 phép so sánh của các mô-đun) nên mọi chỉ số, lực chiến không đổi với ai; chỉ chữ người chơi thấy được đổi.
//      "SSS" → "Hợp Thể" (Trang bị Chiến Thần · Hợp Thể, giữ ×1,35 và cơ chế riêng). Tắt riêng: window.HANG31=false.
(function(){
 if(window.SET13===false)return;
 const SETS=(window.V26A&&V26A.SETS)||[];
 const PAIRS=[[5,9],[11,13],[7,6],[12,12],[2,10],[0,1],[4,12],[13,3]],RET_CT=[3];
 const ctOk=i=>RET_CT.indexOf(+i)<0;
 // ---- 1) SSS_MODELS.pair theo công thức mới ----
 try{if(typeof SSS_MODELS!=='undefined')SSS_MODELS.forEach((m,i)=>{if(m&&PAIRS[i])m.pair=PAIRS[i].slice();});}catch{}
 // ---- 2) CT4 nghỉ hưu: ẩn + hoàn hợp kim ----
 const css=document.createElement('style');css.id='set13-css';
 css.textContent='.ht-strip .ht-s[data-k="3"]{display:none!important}#set26p .s26k{flex-wrap:wrap!important;gap:4px!important;overflow:visible!important}#set26p .s26k button{flex:0 0 auto!important;min-width:30px!important;padding:0 6px!important}#set26p .s26k.ct{margin-top:4px}#set26p .s26k.ct button{min-width:48px!important;font-size:11px!important}';
 document.head.appendChild(css);
 function htFix(){try{const pic=document.querySelector('.ht197 .ht-pic[data-ct="3"]');if(!pic)return;const b=[...document.querySelectorAll('.ht-strip .ht-s')].find(x=>x.dataset.k!=='3');if(b)b.click();}catch{}}
 function refund(){const K='saobang-set13-v1';let o=null;try{o=JSON.parse(localStorage.getItem(K)||'null');}catch{}if(!o||o.paid||!(o.cr>0))return;
  try{if(typeof Progress==='undefined'||!Progress.grantCredits)return;Progress.grantCredits(o.cr);o.paid=Date.now();localStorage.setItem(K,JSON.stringify(o));
   try{toast('Chiến Thần CT4 nghỉ hưu · hoàn '+(o.ct4&&o.ct4.sets||0)+' bộ nguyên liệu Hợp Thể + '+o.cr.toLocaleString('vi-VN')+' ◈');}catch{}}catch{}}
 // ---- 3) lớp chữ hiển thị: bậc A / S, Hợp Thể ----
 const ON31=()=>window.HANG31!==false;
 const CTX=/(BẬC|Bậc|bậc|KỸ NĂNG|Kỹ năng|kỹ năng|Kỹ Năng|nhóm|Nhóm|NHÓM|Tỷ lệ|tỷ lệ|Săn)(\s+)S(?![A-Za-z0-9+À-ỹ])/g;
 function tx(s){if(!s||s.indexOf('S')<0)return s;let o=s;
  o=o.replace('Hạng A vào nấc Trắng, S vào nấc Lam, SS (Tử Dạ) vào nấc Tím','Hạng B vào nấc Trắng, A vào nấc Lam, S (Tử Dạ) vào nấc Tím');
  o=o.replace(/XƯỞNG SSS/g,'XƯỞNG HỢP THỂ').replace(/Xưởng SSS/g,'Xưởng Hợp Thể').replace(/TRANG BỊ SSS/g,'TRANG BỊ HỢP THỂ').replace(/[Tt]rang bị SSS/g,m=>m[0]+'rang bị Hợp Thể');
  o=o.replace(/(^|[^A-Za-z0-9_])SSS(?![A-Za-z0-9_])/g,(m,a)=>a+(s.trim()==='SSS'?'HT':/[a-zà-ỹ]/.test(s.replace(/SSS/g,''))?'Hợp Thể':'HỢP THỂ'));
  o=o.replace(/(^|[^A-Za-z0-9_])S(\s*[\/–-]\s*)SS(?![A-Za-z0-9_])/g,'$1\u0001$2S');
  o=o.replace(CTX,'$1$2\u0001');
  o=o.replace(/(^|[^A-Za-z0-9_])SS(?![A-Za-z0-9_])/g,'$1S');
  return o.replace(/\u0001/g,'A');}
 const SKIP=new Set(['SCRIPT','STYLE','TEXTAREA','INPUT','CANVAS','svg']);
 const skipEl=e=>{for(let x=e;x&&x!==document.body;x=x.parentElement){if(SKIP.has(x.tagName)||(x.dataset&&x.dataset.h31==='0'))return true;}return false;};
 const GR=/rank|grade|h1-r|^gr|bac/i;
 let CNT={node:0,set:0};
 function fixNode(n){if(n.nodeType!==3)return;const v=n.nodeValue;if(!v||v.indexOf('S')<0)return;const p=n.parentElement;if(!p||skipEl(p))return;
  let w=tx(v);
  if(v.trim()==='S'&&GR.test((p.id||'')+' '+(typeof p.className==='string'?p.className:'')))w=v.replace('S','A');/* huy hiệu bậc chỉ 1 chữ */
  CNT.node++;if(w!==v){n.nodeValue=w;CNT.set++;}}
 function walk(root){if(!root)return;if(root.nodeType===3){fixNode(root);return;}if(root.nodeType!==1||skipEl(root))return;
  const it=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while((n=it.nextNode()))fixNode(n);}
 const md=()=>{try{return mode;}catch{return '';}};
 let Q=new Set(),qt=0,dirty=true;
 function flush(){qt=0;if(!ON31())return;if(md()==='play'){dirty=true;Q.clear();return;}/* trong trận không quét (giữ khung hình); quét bù khi ra khỏi trận */
  if(dirty){dirty=false;Q.clear();walk(document.body);return;}const L=[...Q];Q.clear();for(const n of L)walk(n);}
 function startObs(){if(!document.body)return setTimeout(startObs,200);try{new MutationObserver(ms=>{if(!ON31())return;for(const m of ms){if(m.type==='characterData')Q.add(m.target);else for(const a of m.addedNodes)Q.add(a);}if(!qt)qt=setTimeout(flush,60);})
   .observe(document.body,{subtree:true,childList:true,characterData:true});}catch{}flush();}
 startObs();
 setInterval(()=>{try{htFix();}catch{}try{refund();}catch{}if(md()!=='play'&&dirty&&!qt)qt=setTimeout(flush,60);},700);
 window.SET13API={PAIRS,ctOk,tx,cnt:()=>Object.assign({},CNT),sets:()=>SETS,normal:()=>SETS.filter(s=>s.kind!=='ct'),ct:()=>SETS.filter(s=>s.kind==='ct'),
  groupOf:id=>{const s=SETS.find(x=>x.id===id);return s?s.bt:null;},flush:()=>{dirty=true;flush();}};
})();
