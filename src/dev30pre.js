// V3.0 · DEV TEST MODE — lớp cát (sandbox) dữ liệu. Chạy ĐẦU TIÊN (trước mig30 và mọi mô-đun đọc localStorage).
//  Khi cờ 'dev30:__on' = '1': mọi đọc/ghi localStorage đi vào vùng nháp tiền tố 'dev30:' → dữ liệu thật KHÔNG bị đụng.
//  Bật: dev30.js chép toàn bộ khóa thật sang vùng nháp rồi đặt cờ + tải lại. Tắt: xóa vùng nháp + cờ rồi tải lại → về đúng dữ liệu thật.
//  Bản thử THU (thu100: chạy trước) vẫn đúng: tiền tố chồng thành 'thu100:dev30:'.
(()=>{try{
 const P='dev30:',F=P+'__on',LS=window.localStorage,SP=Storage.prototype;
 const g0=SP.getItem,s0=SP.setItem,r0=SP.removeItem,k0=SP.key,c0=SP.clear,lenD=Object.getOwnPropertyDescriptor(SP,'length');
 const TP=window.THU100?'thu100:':'';/* khóa thô trong trình duyệt có thể mang tiền tố của bản thử */
 const rawKeys=()=>{const n=lenD.get.call(LS),a=[];for(let i=0;i<n;i++){const k=k0.call(LS,i);if(k!=null&&k.startsWith(TP))a.push(k.slice(TP.length));}return a;};
 window.DEV30RAW={get:k=>g0.call(LS,k),set:(k,v)=>s0.call(LS,k,v),rm:k=>r0.call(LS,k),keys:rawKeys,P,F};
 const on=g0.call(LS,F)==='1';window.DEV30=on;if(!on)return;
 const isL=t=>t===LS;let stop=false;window.DEV30RAW.stop=()=>{stop=true;};/* tắt chế độ thử: chặn ghi vào vùng nháp lúc rời trang (game lưu khi pagehide) */
 const dk=()=>rawKeys().filter(k=>k.startsWith(P)&&k!==F).map(k=>k.slice(P.length));
 SP.getItem=function(k){return isL(this)?g0.call(this,P+k):g0.call(this,k);};
 SP.setItem=function(k,v){if(isL(this)){if(stop)return;return s0.call(this,P+k,v);}return s0.call(this,k,v);};
 SP.removeItem=function(k){if(isL(this)){if(stop)return;return r0.call(this,P+k);}return r0.call(this,k);};
 SP.key=function(i){return isL(this)?(dk()[i]??null):k0.call(this,i);};
 SP.clear=function(){if(!isL(this))return c0.call(this);for(const k of dk())r0.call(this,P+k);};
 try{const w=sessionStorage.getItem('dev30-write');if(w){sessionStorage.removeItem('dev30-write');const o=JSON.parse(w);for(const k in o)s0.call(LS,P+k,o[k]);window.__dev30wrote=Object.keys(o).length;}}catch(e){console.warn('dev30 write',e);}/* cấu hình bảng thử: ghi TRƯỚC khi game đọc (tránh game lưu đè lúc rời trang) */
 if(lenD&&lenD.configurable)Object.defineProperty(SP,'length',{configurable:true,enumerable:true,get(){return isL(this)?dk().length:lenD.get.call(this);}});
}catch(e){console.warn('dev30pre',e);}})();
