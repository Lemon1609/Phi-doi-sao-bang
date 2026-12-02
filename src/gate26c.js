'use strict';
// V2.6-C · screenGate: vòng hẹn giờ (setInterval) của màn đang ẨN không chạy khi đang trận.
//  Chạy TRƯỚC mọi mô-đun (chèn ngay sau nc14-js): bọc window.setInterval, ghi nhãn mỗi vòng theo <script id> đăng ký nó (document.currentScript).
//  Trong trận (mode play/pause/reward), vòng thuộc mô-đun chỉ phục vụ Sảnh / Kho / Bản đồ / bảng thoại (danh sách MENU dưới, lập từ phép đo
//  ghi DOM trong trận — sc41/do_gate.py) được bỏ qua; ra khỏi trận chạy lại ngay ở nhịp kế. Vòng của mô-đun khác giữ nguyên.
//  Đếm: GATE26C.stat() → {total, menu, skipped}. Tắt: window.GATE26C=false (đặt trước khi trang tải).
(function(){
 if(window.GATE26C===false)return;
 // chỉ mô-đun thuần giao diện ngoài trận (KHÔNG gồm mô-đun có luật trong trận: lobby-v397 giữ thanh máu boss, v22 đội hình tàu con, q10309 điểm Siêu Tần Tuần,
 // hop309 phó bản vật liệu, l7309 sự kiện môi trường, l11309 Anh Hùng, oc17 Ép Xung, kq307 màn kết quả, l8309 vệt trang phục …)
 const MENU=new Set(['lobby68','lobby74','hangar-v41','hub-v405','chapmap-v398','ccht-lobby-v43','nav74-js','nav79-js','tut90-js','chest74','map78-js','holo212','v197-js','sanh307-js',
  'tranh307-js','hop307-js','set307-js','b9307-js','b10307-js','b11307-js','ui307-js','ui307b-js','ui307c-js','tut307-js','kho307-js','cot307-js','l9309-js','l9b309-js','l14309-js',
  'ui17-js','u22-js','lob222-js','map222-js','u1v23-js','u2v23-js','u3v23-js','u4v23-js','ui19-js']);
 const st={total:0,menu:0,skipped:0,by:{}};
 const busy=()=>{try{return mode==='play'||mode==='pause'||mode==='reward';}catch{return false;}};
 const si=window.setInterval.bind(window);
 window.setInterval=function(f,d,...a){
  if(typeof f!=='function')return si(f,d,...a);
  const cs=document.currentScript,id=(cs&&cs.id)||'';st.total++;
  if(!MENU.has(id))return si(f,d,...a);
  st.menu++;st.by[id]=(st.by[id]|0)+1;
  return si(function(){if(window.GATE26C!==false&&busy()){st.skipped++;return;}return f.apply(this,arguments);},d,...a);};
 window.GATE26C_API={stat:()=>JSON.parse(JSON.stringify(st)),MENU,busy};
})();
