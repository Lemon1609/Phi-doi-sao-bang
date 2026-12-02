'use strict';
// V2.6-C · LOADOUT: 1 nguồn sự thật cho "chiến cơ đang xuất chiến" (chủ dự án 02/12).
//  Trước: 3 biến song song — selected (chiến cơ thường) · launchCraft (tàu của TRẬN TRƯỚC) · Fusion.selected (Chiến Thần).
//  Sảnh đọc Fusion, Kho đọc launchCraft → Sảnh hiện Tử Diệu Quang Hoàng nhưng Kho lại đang mặc Nộ Hỏa Phượng Hoàng.
//  Nay mọi màn đọc Loadout.ship() = {type:'ct'|'craft', i}; đổi bằng Loadout.setShip(type,i) (ghi xuống đúng 2 kho gốc: Fusion / selectCraft).
//  Trang bị: SSS là dạng thức tỉnh của món mẹ đang mặc (gear45 bind) → Loadout.gear(kind) trả {type:'sss'|'item', id}; Loadout.setGear(kind,id).
//  Chuyển đổi save 1 lần (saveVer): sao lưu nguyên vẹn khóa cũ sang _bk_v26b_<khóa>, chuẩn hóa lựa chọn hỏng (Chiến Thần không còn sở hữu,
//  chiến cơ chưa có), ghi saobang-loadout-v26c. Tắt: window.LOADOUT26C=false (các màn quay về đọc launchCraft như cũ).
window.Loadout=(()=>{
 const KEY='saobang-loadout-v26c',VER=1;
 const BK=['saobang-robots-v1','saobang-craft','saobang-gear-sss-v2','saobang-gear-sss-v1','saobang-campaign-v36','saobang-workshop-v1','saobang-load7-v1'];
 const ON=()=>window.LOADOUT26C!==false;
 const tr=(f,d)=>{try{return f();}catch{return d;}};
 const ownsCraft=i=>tr(()=>Campaign36.ownsCraft(i),false);
 const fstate=()=>tr(()=>Fusion.getState(),null)||{supers:[]};
 const ctKey=i=>{const q=(fstate().supers||[]).find(x=>(x.model|0)===(i|0));return q?q.key:null;};
 const ownsCT=i=>!!ctKey(i);
 function ship(){
  const sel=tr(()=>Fusion.getSelected(),null);
  if(sel&&sel.super!==false&&sel.model!=null)return {type:'ct',i:sel.model|0};
  let i=tr(()=>selected|0,0);if(!ownsCraft(i))i=tr(()=>launchCraft|0,0);
  return {type:'craft',i};}
 const craftOf=()=>{const s=ship();if(s.type==='craft')return s.i;return tr(()=>selected|0,0);};
 function name(s){s=s||ship();return s.type==='ct'?tr(()=>SSS_MODELS[s.i].name,'Chiến Thần'):tr(()=>Fighters28.profiles[s.i].name,'Chiến cơ');}
 function color(s){s=s||ship();return s.type==='ct'?tr(()=>SSS_MODELS[s.i].color,'#ffd56a'):tr(()=>Fighters28.profiles[s.i].color,'#7dd3fc');}
 // ảnh đứng (dạng chiến cơ) của Chiến Thần theo mốc tiến bậc: tranh V2.1 ct<i>_f<m>
 function ctSrc(i){const m=tr(()=>Hop309.mark(Hop309.adv(i)),1)||1;return tr(()=>EVO21_IMG['ct'+(i+1)+'_f'+m]||EVO21_IMG['ct'+(i+1)+'_f1'],'')||'';}
 function owned(){const L=[];const n=window.NCT||7;for(let i=0;i<n;i++)if(ownsCT(i))L.push({type:'ct',i});const m=window.NCRAFT||13;for(let i=0;i<m;i++)if(ownsCraft(i))L.push({type:'craft',i});return L;}
 const same=(a,b)=>a&&b&&a.type===b.type&&(a.i|0)===(b.i|0);
 function busy(){return tr(()=>['play','pause','reward'].includes(mode),false);}
 function setShip(type,i){if(busy())return false;i|=0;
  if(type==='ct'){const k=ctKey(i);if(!k)return false;const ok=tr(()=>Fusion.select(k),false);if(!ok)return false;}
  else{if(!ownsCraft(i))return false;tr(()=>selectCraft(i));tr(()=>{launchCraft=i;});}
  write();changed();return true;}
 function gear(kind){const id=tr(()=>Gear44.activeId(kind),null);if(id&&/^sss_/.test(id))return {type:'sss',id};const it=tr(()=>Progress.v70.equipped()[kind],null);return it?{type:'item',id:it}:null;}
 function setGear(kind,id){if(busy())return false;let ok=false;
  if(/^sss_/.test(id))ok=tr(()=>Gear44.equipSSS(kind,id),false);
  else{tr(()=>Progress.equip(id));ok=true;tr(()=>{const g=Gear44.activeId(kind);if(g&&/^sss_/.test(g))Gear44.equipSSS(kind,null);});}
  if(ok)changed();return ok;}
 let pend=0;
 function changed(){try{window.dispatchEvent(new CustomEvent('loadout26c',{detail:ship()}));}catch{}
  if(pend)return;pend=1;setTimeout(()=>{pend=0;tr(()=>KHO307.patch());tr(()=>L9B309.kho());tr(()=>SSSLab.paint());tr(()=>Hub40.render());},0);}
 function write(){tr(()=>localStorage.setItem(KEY,JSON.stringify({saveVer:VER,ship:ship(),at:Date.now()})));}
 // ---------- chuyển đổi save đúng 1 lần ----------
 function migrate(){let cur=null;try{cur=JSON.parse(localStorage.getItem(KEY)||'null');}catch{}
  if(cur&&(cur.saveVer|0)>=VER)return {ran:false,ver:cur.saveVer};
  const backed=[];for(const k of BK){try{const v=localStorage.getItem(k);const b='_bk_v26b_'+k;if(v!==null&&localStorage.getItem(b)===null){localStorage.setItem(b,v);backed.push(k);}}catch{}}
  const fix=[];
  // Chiến Thần đang chọn nhưng không còn sở hữu (vd. mẫu bị bỏ ở Lượt 4) → về chiến cơ thường
  try{const st=fstate();if(st.selected&&!(st.supers||[]).some(q=>q.key===st.selected)){Fusion.select(null,false);fix.push('ct-mat');}}catch{}
  // chiến cơ thường đang chọn chưa sở hữu → chiến cơ sở hữu đầu tiên
  try{const s=ship();if(s.type==='craft'&&!ownsCraft(s.i)){const L=owned().filter(x=>x.type==='craft');if(L.length){selectCraft(L[0].i);fix.push('craft-mat');}}}catch{}
  // launchCraft (đọc ở trận / lưu 'saobang-craft') khớp chiến cơ đang chọn
  try{const s=ship();if(s.type==='craft'){launchCraft=s.i;localStorage.setItem('saobang-craft',String(s.i));}}catch{}
  write();return {ran:true,backed,fix,ship:ship()};}
 let MIG=null;function boot(){if(!ON())return;try{MIG=migrate();}catch(e){MIG={err:String(e)};}}
 if(document.readyState==='complete')setTimeout(boot,0);else window.addEventListener('load',()=>setTimeout(boot,0));
 return {on:ON,ship,setShip,craftOf,name,color,ctSrc,owned,same,ownsCT,gear,setGear,migrate,mig:()=>MIG,KEY,VER};
})();
