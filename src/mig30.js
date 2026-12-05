'use strict';
// V3.0 · KHUNG QUY ĐỔI SAVE KHI THAY BỘ (Migration Map theo phiên bản save) — chạy ĐẦU TIÊN, trước mọi mô-đun đọc localStorage.
//  Mỗi đợt thay bộ = 1 bước {v, id, ships:{cũ:mới}, gear:{id cũ:id mới}}; đã chạy thì ghi số phiên bản vào 'saobang-mig-ver' → không chạy lại.
//  Trước khi sửa, mọi khóa bị đụng được sao lưu nguyên văn vào '_bk_mig<v>_<khóa>' (khôi phục tay được).
//  Chiến cơ (chỉ số trong mảng / khóa số): gộp tiến độ về chiến cơ mới (giữ bậc / cấp / nấc / mảnh CAO NHẤT), bỏ quyền sở hữu chiến cơ cũ,
//  ô đang chọn trỏ về chiến cơ mới. Trang bị (id chữ): đổi mọi giá trị chuỗi đúng bằng id cũ → id mới; khóa đối tượng trùng id cũ → gộp vào id mới.
//  Thêm đợt mới: đẩy 1 phần tử vào STEPS (v tăng dần). Xem: window.MIG30.report()
(()=>{
 const VER='saobang-mig-ver';
 const STEPS=[
  {v:1,id:'set06_sieu_nghiem_u_linh',ten:'Bộ #6 Xích Diễm Long Thương → Siêu Nghiệm U Linh',ships:{3:0},gear:{nanite:'reactive',orbit36:'lance36'}},
  {v:2,id:'set01_dot_kich_tien_phong',ten:'Bộ #1 Thiên Vũ Quang Dực → Đột Kích Tiên Phong',ships:{8:5},gear:{phase:'orbital',nova36:'comet36',carrier9:'halo36'}},
  // v3 (chủ dự án 05/12 12:11): khung 13 Set — mở lại ô tàu 4 (Set #4 Hỏa Phượng Hoàng, giáp 'phase' · tàu con 'orbit36' dùng lại tạm),
  //  Chiến Thần CT4 Hư Không Đế Vương nghỉ hưu: gỡ khỏi save + hoàn nguyên liệu tiến bậc (M1–M4) · hợp kim hoàn ở set13.js (cần Progress).
  {v:3,id:'set13_khung',ten:'Khung 13 Set · mở lại ô tàu 4 · CT4 nghỉ hưu (hoàn nguyên liệu)',ships:{},gear:{},reopen:{ships:[3],gear:['phase','orbit36']},fn:step13},
 ];
 function step13(store,touch){const C=[1,2,3,4,6,8,11,14,17,20],R=[2000,3500,5500,8000,11000,15000,20000,26000,33000,42000];let lost=0,n=0,cr=0,a=0;
  const NP=[[5,9],[11,13],[7,6],[12,12],[2,10],[0,1],[4,12],[13,3]];/* công thức 7 Chiến Thần mới — Fusion bỏ bản ghi có cặp a/b khác công thức nên phải đổi a/b theo (giữ mẫu, cấp, tiến bậc) */
  const rb=store['saobang-robots-v1'];if(rb&&Array.isArray(rb.supers)){const keep=rb.supers.filter(q=>!(q&&(q.model===3||q.key==='sss:3')));lost=rb.supers.length-keep.length;if(lost){rb.supers=keep;touch('saobang-robots-v1');}
   for(const q of keep){if(q&&Number.isInteger(q.model)&&NP[q.model]&&(q.a!==NP[q.model][0]||q.b!==NP[q.model][1])){q.a=NP[q.model][0];q.b=NP[q.model][1];touch('saobang-robots-v1');}}
   if(rb.selected==='sss:3'){rb.selected=keep[0]?keep[0].key:null;touch('saobang-robots-v1');}}
  const H=store['saobang-hop309-v1'];if(H&&H.adv&&(H.adv[3]|0)>0){a=H.adv[3]|0;for(let k=0;k<a&&k<10;k++){n+=C[k];cr+=R[k];}H.m=(Array.isArray(H.m)?H.m:[0,0,0,0]).map(v=>(v|0)+n);H.adv[3]=0;touch('saobang-hop309-v1');}
  const lo=store['saobang-loadout-v26c'];if(lo&&lo.ship&&lo.ship.type==='ct'&&lo.ship.i===3){lo.ship={type:'craft',i:12};touch('saobang-loadout-v26c');}
  if(lost||a){store['saobang-set13-v1']={v:1,ct4:{lost,adv:a,sets:n},cr,paid:0};touch('saobang-set13-v1');}}
 const RANK=['','D','C','B','A','S','SS','SSS'];const rk=v=>Math.max(0,RANK.indexOf(String(v||'')));
 const LS=window.localStorage;const rep={ran:[],keys:{},err:[]};
 const get=k=>{try{const s=LS.getItem(k);return s==null?null:s;}catch{return null;}};
 const J=s=>{try{return JSON.parse(s);}catch{return undefined;}};
 const best=(a,b)=>{if(typeof a==='number'&&typeof b==='number')return Math.max(a,b);if(typeof a==='string'||typeof b==='string'){if(RANK.includes(String(a||''))&&RANK.includes(String(b||'')))return rk(a)>=rk(b)?a:b;return a!=null&&a!==''?a:b;}
  if(a&&b&&typeof a==='object'&&typeof b==='object'&&!Array.isArray(a)){const o={...b};for(const k in a)o[k]=k in b?best(a[k],b[k]):a[k];return o;}return a!=null?a:b;};
 // --- chiến cơ: các khóa biết cấu trúc ---
 function shipStep(S,store,touch){const M=S.ships||{};for(const fs in M){const f=+fs,t=+M[fs];
   const w=store['saobang-workshop-v1'];if(w&&typeof w==='object'){for(const k of Object.keys(w)){const a=w[k];if(!Array.isArray(a)||a.length<=f)continue;if(!/^craft/.test(k))continue;
     a[t]=best(a[t],a[f]);a[f]=typeof a[f]==='number'?(k==='craftLevels'?1:0):'';}touch('saobang-workshop-v1');}
   const c=store['saobang-campaign-v36'];if(c&&Array.isArray(c.crafts)&&c.crafts.includes(f)){/* chỉ cấp chiến cơ mới khi CÓ chiến cơ nghỉ hưu (v2: tàu 6 không phải tàu khởi đầu) */c.crafts=[...new Set(c.crafts.filter(x=>x!==f).concat([t]))].sort((a,b)=>a-b);touch('saobang-campaign-v36');}
   const tr=store['saobang-tier70-v1'];if(tr&&tr.c&&tr.c[f]!=null){tr.c[t]=best(tr.c[t],tr.c[f]);delete tr.c[f];touch('saobang-tier70-v1');}
   if(store['saobang-craft']===f){store['saobang-craft']=t;touch('saobang-craft');}
   const lo=store['saobang-loadout-v26c'];if(lo&&lo.ship&&lo.ship.type==='craft'&&lo.ship.i===f){lo.ship.i=t;touch('saobang-loadout-v26c');}
   const l7=store['saobang-load7-v1'];if(l7&&typeof l7==='object'){const walk=o=>{if(!o||typeof o!=='object')return;for(const k in o){if((k==='craft'||k==='c'||k==='ship')&&o[k]===f){o[k]=t;touch('saobang-load7-v1');}else walk(o[k]);}};walk(l7);}
   // Chiến Thần đã hợp thể: cặp chiến cơ a/b trỏ chiến cơ nghỉ hưu → chiến cơ mới (công thức hợp thể đổi theo)
   const rb=store['saobang-robots-v1'];if(rb&&Array.isArray(rb.supers)){for(const x of rb.supers){if(x&&x.a===f){x.a=t;touch('saobang-robots-v1');}if(x&&x.b===f){x.b=t;touch('saobang-robots-v1');}}}
   // khóa dạng 'craft:<i>' ở mọi save (Cường hóa / Ép Xung / khóa đồ …)
   for(const k in store){const o=store[k];if(!o||typeof o!=='object')continue;const walk=x=>{if(!x||typeof x!=='object'||Array.isArray(x))return;const a='craft:'+f,b='craft:'+t;
     if(a in x){x[b]=best(x[b],x[a]);delete x[a];touch(k);}for(const kk in x)walk(x[kk]);};walk(o);}
 }}
 // --- trang bị: đổi id chữ ở mọi save ---
 function gearStep(S,store,touch){const G=S.gear||{};const ids=Object.keys(G);if(!ids.length)return;
  const fix=(x,k)=>{if(Array.isArray(x)){let ch=false;for(let i=0;i<x.length;i++){const v=x[i];if(typeof v==='string'&&G[v]){x[i]=G[v];ch=true;}else if(v&&typeof v==='object')ch=fix(v,k)||ch;}
     if(ch&&x.every(v=>typeof v==='string')){const u=[...new Set(x)];x.length=0;x.push(...u);}return ch;}
   if(!x||typeof x!=='object')return false;let ch=false;
   for(const kk of Object.keys(x)){const v=x[kk];if(typeof v==='string'&&G[v]){x[kk]=G[v];ch=true;}else if(v&&typeof v==='object')ch=fix(v,k)||ch;
    if(G[kk]){const nk=G[kk];x[nk]=nk in x?best(x[nk],x[kk]):x[kk];delete x[kk];ch=true;}}return ch;};
  for(const k in store){const o=store[k];if(o&&typeof o==='object'&&fix(o,k))touch(k);}}
 function run(){let cur=+(get(VER)||0);const todo=STEPS.filter(s=>s.v>cur).sort((a,b)=>a.v-b.v);if(!todo.length)return;
  const store={},raw={};for(let i=0;i<LS.length;i++){const k=LS.key(i);if(!k||!/^saobang-/.test(k)||k===VER)continue;const s=get(k);raw[k]=s;const o=J(s);store[k]=o===undefined?s:o;}
  if(!Object.keys(raw).length){try{LS.setItem(VER,String(todo[todo.length-1].v));}catch{}return;}   // máy mới: không có gì để đổi
  for(const S of todo){const touched=new Set();const touch=k=>touched.add(k);
   try{shipStep(S,store,touch);gearStep(S,store,touch);if(S.fn)S.fn(store,touch);
    for(const k of touched){try{if(raw[k]!=null)LS.setItem('_bk_mig'+S.v+'_'+k,raw[k]);}catch{}const o=store[k];try{LS.setItem(k,typeof o==='string'?o:JSON.stringify(o));}catch(e){rep.err.push(k+': '+e);}rep.keys[k]=(rep.keys[k]||0)+1;}
    LS.setItem(VER,String(S.v));rep.ran.push({v:S.v,id:S.id,keys:[...touched]});}catch(e){rep.err.push(S.id+': '+e);break;}}
 }
 try{run();}catch(e){rep.err.push(String(e));}
 // danh sách nghỉ hưu dùng lúc chạy (ẩn khỏi danh sách / chuyển nguồn rơi) — gom từ mọi bước
 const RET={ships:[],gear:{}};for(const S of STEPS){for(const f in S.ships||{})RET.ships.push(+f);Object.assign(RET.gear,S.gear||{});
  if(S.reopen){for(const f of S.reopen.ships||[]){const i=RET.ships.indexOf(+f);if(i>=0)RET.ships.splice(i,1);}for(const g of S.reopen.gear||[])delete RET.gear[g];}}/* v3: ô / món mở lại cho Set mới */
 window.MIG30={STEPS,RET,report:()=>JSON.parse(JSON.stringify(rep)),ver:()=>+(get(VER)||0),
  shipOk:i=>!RET.ships.includes(+i),shipTo:i=>{if(!RET.ships.includes(+i))return +i;for(const S of STEPS)if(S.ships&&S.ships[i]!=null)return +S.ships[i];return +i;},gearTo:id=>RET.gear[id]||id};
})();
