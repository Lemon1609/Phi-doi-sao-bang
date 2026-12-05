# CHUẨN PHONG CÁCH ĐÃ CHỐT · Phi Đội Sao Băng (cập nhật 12/11/2026, V232–V233)

- 21/11 Lượt 5 (bản thử): 8 vật phẩm rơi GPT 89280 thay hộp lục giác bạc; quái tinh anh ×1,25 + quầng cam–đỏ; nổ quái chớp lõi + vòng xung kích; tia Thời Không tím–ngọc; chữ khiên cho Mộc Miên và đá khảm.

## QUY ĐỊNH HIỆN HÀNH (tóm tắt 14/11/2026 · phần dưới là nhật ký theo thời gian, nhiều mục đã bị thay thế)
- **QUY CHUẨN ẢNH + KÍCH THƯỚC + CÁNH BẠO TẨU ẢNH (chủ dự án 05/12 07:04–07:40)**: chi tiết ở mục "QUY CHUẨN ẢNH & KÍCH THƯỚC BỘ MỚI" trong CLAUDE.md (tách nền flood-fill từ viền, cắt bảng theo cột trống, trim; chiến cơ 76/82/88/94 · tàu con 36/38/41/44 · đạn chính 12–22 lighter · đạn tàu con 10–16 lighter · tên lửa 14–20; offsetX tàu con; cánh Bạo Tẩu = ảnh nền đen cắt đôi, chỉ hiện khi Bạo Tẩu, 2 lớp lệch pha, tàu con 3 hiệu ứng). Hỏa lực ×1,5 khi Bạo Tẩu cho MỌI bộ (luật lõi, 05/12 06:28).
- **CHUẨN BỘ MỚI V3.0 + BỘ #6 SIÊU NGHIỆM U LINH (chủ dự án 03/12 20:30)**: mỗi Bộ = đúng **1 chiến cơ 4 bậc ảnh + 3 món đồng bộ (giáp · tên lửa · tàu con)**; thay Bộ nào thì **xóa hẳn đồ cũ** của Bộ đó; mọi đợt thay dùng chung khung quy đổi save `src/mig30.js` (STEPS theo phiên bản, sao lưu `_bk_mig<v>_<khóa>`, giữ bậc / cấp / nấc cao nhất, trỏ lại ô đang dùng). Bộ #6 cũ Xích Diễm Long Thương (tàu 1 + tàu 4, Giáp Long Viêm / Nano, Trảm Không, Quang Thương / Chân Trời) → Siêu Nghiệm U Linh: chiến cơ ô 0 (thay tàu 1 kể cả bộ ảnh đã chốt 19/11), tàu 4 (ô 3) + nanite + orbit36 **nghỉ hưu** (save quy đổi sang ô 0 / reactive / lance36). Ảnh gốc 13 tấm `src/ship118_cho/V30_set06_*_goc.png`; 4 bậc ảnh → 6 khung: Thường t1 · Lục t2 · Lam t3 · Tím/Tím+5/SS t4 (sáng ×1 / 1,08 / 1,15), Bạo Tẩu sáng ×1,22. Màu bộ #00F0FF / #FF2AE6. Giáp trong trận: không icon trên tàu, vòng khiên mảnh gradient cyan→hồng nét 1,5 α .25–.35. Cánh Bạo Tẩu theo Bộ: registry `OVERDRIVE_WINGS[setId]` (`src/odw30.js`), Bộ chưa đăng ký giữ cánh ảnh cũ. CT6 (Chiến Thần Xích Diễm Long Thương) + 3 SSS Bộ 6 **chưa quyết** — tạm giữ, CT6 hợp thể đơn [0,0], SSS mẹ đơn reactive / lance36.
- **BẢN VẼ TỔNG V3.0 · Chặng 1 V3.0-A (chủ dự án 02/12 17:02, CHỜ DUYỆT T42)**: (1) **BỎ HẲN Graze toàn game** — sượt đạn không còn cộng điểm / nạp; mọi hiệu ứng cũ "khi Graze" (đá khảm, phi công, nội tại trang bị, nhiệm vụ, Phá Vây) nay kích bằng **nhịp "hạ địch"** (quái thường bị hạ, ≤ 6 nhịp/giây, không cộng điểm); **combo sượt đạn gỡ hẳn** (c76 mốc ×20/×50/×100, chuỗi ×1→×4 core-v407); Lâm Phương "+15 % nạp Bạo Tẩu khi hạ địch"; Bộ 1 "Bóng ảnh khi bật Khiên / Bạo Tẩu"; sao ải ô 2 "Hạ ≥ 20+4·chương quái"; chữ hiển thị không còn Graze / sượt đạn / lách sát đạn (tên biến + khóa lưu cũ giữ để không vỡ save). (2) **Hitbox** va chạm r_đạn + 3,0 px (laser nửa bề rộng + 3,0), chấm lõi vẽ đúng r 3,0 tâm trắng viền tối. (3) **Boss vào** ≤ 3,5 s: 0,6 s mũi tên VVV + 1,6 s băng (Feedback31 2,2 s) + bay vào 1,0 s rồi mở sát thương; bảng MỤC TIÊU 2,0 s. (4) **Bỏ nén sát thương v66** (mũ −0,6 khi CP > 1,5× yêu cầu); bal787 ×1,25 giữ. (5) **VFX Master Atlas 16 ô** (gốc `src/ship118_cho/V30_vfx_atlas_16o_goc.png` → `src/v30aimg/vfx_atlas.webp`, ô 256, lưu xám nhuộm theo màu Bộ / CT / chiến cơ, dựng ngoài trận). Biến hình Chiến Thần 3 pha (tụ vào lõi → lóe ngang + vòng rỗng → tia hàn 2 vai lúc khóa khớp 0,72 s), bỏ pháp trận v24e + chớp trắng hop4309 + quả cầu VisualFX.ultimate + quầng "bùng" evo21 khi là robot. Robot 3 mốc: +0..2 lõi · +3..9 LED vai + lưỡi cánh · +10 sao ngực + vệt khí. Chớp nòng ô (2,2) thay MUZ26; tia lửa trúng giáp boss (2,3)/(2,4) 0,08–0,12 s. Khiên = vòng rỗng (3,1) + lục giác (4,4) viền α ≥ .85; Lôi Cầu Bộ 8 = 3 vành vàng vẽ TRÊN khiên. (6) Đạn địch viền tối 3 px. Tàu 5: 9→7 tia, nhịp 7→5 (sát thương gom theo loạt → DPS giữ). Ngân sách thị giác đạn `window.VB30` (alpha / cỡ theo tàu, robot, chữ ký CT). Tàu 14 thân Thường/Lục/Lam/Tím phóng ×1,13–1,32 (ngang đội); tên lửa Bộ 8 ×2,1 bề ngang. (7) Nền 1 hệ PKC26: mọi chế độ dùng vùng theo chương, vùng không có vách mượn vách thép (vách băng khử màu), tông màu riêng 10 chương; sao nền không vẽ dưới nền đục. (8) Cắt ảnh chết (đo `audit_v26c/tools/cap_dung30.py`): tier69 · art86 (trừ 2 ảnh dùng) · aura307 · wing309 · rw23 · ship83 · hop309 · 30 ảnh NEN194 · 18 ảnh OFFLINE_ASSETS → ảnh 1×1 (`src/v30_dung.json`). (9) 23 lớp bọc VisualFX.draw "logic" → sổ FXHOOK26C, gỡ armor69 + dan299.
- **LUẬT NÂNG CẤP 4 LỚP (chủ dự án 30/11 20:33, V2.6-B)**: mọi chiến cơ thường, trang bị thường, 8 bộ SSS và CT1–CT8 khi lên bậc phải đổi đủ 4 lớp: (1) **hình** (thân / icon theo bậc), (2) **VFX** (quầng, lửa, LED, chữ ký), (3) **đạn** (số viên / cỡ / số mục tiêu theo bậc — tổng sát thương giữ nguyên trừ khi chủ dự án quyết khác), (4) **kỹ năng** (tầm, số mục tiêu, thời lượng). Mốc Chiến Thần / SSS: +0..+2 · +3..+9 · +10; tỉ lệ rig cánh / tay: +0 0,78 / 0,88 · +3 0,90 / 0,94 · +10 1,00. Ví dụ thang đạn: tên lửa thường 2 → 3 → 4 viên, tên lửa SSS 3 → 4 → 5, sét chuỗi 2 → 3 → 4 mục tiêu. CT8 Lôi Thần Phong Bạo: +0 sáng 3/5 trống Lôi Công + sét chuỗi đơn · +3 đủ 5 trống + tia hội tụ /\ · +10 đủ 5 trống, cung sét vàng–cyan nối 2 tháp thu lôi ở đầu cánh + chuỗi đôi. Bộ #8 Lôi Thần Phong Bạo: màu cyan #18E0FF · vàng #FFC82E · bạch kim; ảnh gốc `src/ship118_cho/V26_bo8_gpt_*.png`. **Bỏ hẳn cơ chế Graze (chủ dự án 01/12 22:22)**: Lôi Hạch Hộ Giáp KHÔNG sạc khi sượt đạn; không làm Graze sạc Bạo Tẩu ở bất kỳ món / phiên bản nào (giữ lối chơi arcade).
- **V2.4-C Xung Kích · boss · rương (chủ dự án duyệt T34, 28/11 21:53)**: ảnh gốc `src/ship118_cho/V24_v24c_gpt_{90657,90658}.png` → 6 webp `src/v24cimg/` (nón gió, cột lửa, vòng hút, huy hiệu CHIẾN THẮNG, rương đóng/mở; cắt `claude_tools/v24c_cat.py`). Thẻ Mục tiêu Vô tận lùi trái 7 px, nhãn bậc 8 px và neo đỉnh dưới đáy nút Pause 8 px (máy có tai thỏ Pause bị đẩy xuống từng đè chữ HẠNG VÀNG).
- **V2.4-E (chủ dự án duyệt 100 % phần Hợp Thể · Cut-in / Cảnh báo / Radar ⚠ / Tuyệt kỹ E · Nghi thức tiến hóa của T36, 29/11 20:12)**: 4 sprite từ ảnh gốc `src/ship118_cho/V24_v24e_gpt_93554.png` (`src/v24eimg/`, cắt `claude_tools/v24e_cat.py`). Chốt: băng cảnh báo mới thay hẳn băng V40 + `#bw306`, thời lượng 1,5 s; tắt cut-in cũ hop4309; nhãn combo khi combo ≥ 10 hoặc phá cánh boss; vòm teal bán kính 0,55 bề ngang màn. Phần chữ ký 7 Chiến Thần + cỡ nhãn mài lại ở T36b (chờ duyệt).
- **MechaRig2D V2.5 (chủ dự án DUYỆT CHỐT T38c 29/11 17:35, commit 282e448, 10/10)**: 11 tấm GPT (7 Chiến Thần 92040–92046 + 4 boss 92088–92091) cắt thành mảnh rig `src/rig25/`; ảnh gốc `src/ship118_cho/V25_rig_gpt_<số>_<tên>.png`. Giữ nguyên mọi hệ số `rig25_fit3.py` trong `mecha_rigs.json`; giữ `RIG25ZOOM` bật (4 boss mới 330–370 px, hitbox không đổi). IoU dáng CT1/5/6 thấp do ảnh r3 gốc có mảng nền trắng / CT4 do 4 drone rời — không vẽ lại. Ngưỡng kiểm `t_v25rig`: CT ≥ 0,80 · boss mới ≥ 0,92.
- **Nền parallax 2 lớp V2.4-B (chủ dự án duyệt 100 % T33, 28/11)**: Vực Dung Nham (đáy 90648 + vách 90647, vách nâng sáng ×1,35) · Hẻm Băng (đáy 90646 + vách 90649); ảnh gốc `src/ship118_cho/V24_nen_gpt_9064{6,7,8,9}.png`, ảnh dùng `src/nen24img/` (cắt `claude_tools/nen24_cat.py`). Giữ ~2,3 lệnh drawImage/lớp (màn 480×1041 cao hơn ảnh 781) — không kéo giãn, không làm ảnh cao gấp đôi.
- **Cánh Bạo Tẩu V2.4 (chủ dự án duyệt 100 % T31/T32, 28/11)**: 20 nửa cánh GPT (13 chiến cơ s0–s12 + 6 Chiến Thần ct1, ct3–ct7 nửa phải gốc ở mép trái, mã lật đối xứng; ct2 vòng tròn `ct2_O` không lật; ct7 gộp 3 bậc thành 1). Ảnh gốc `src/ship118_cho/V24_canh_gpt_{90639,90640,90641,90642,90643,90645}.png` (bỏ tấm 90644); ảnh dùng `src/wing24img/` (cắt `claude_tools/wing24_cat.py`). Tàu #2 #5 #7 #10 chuyển màu thân (gốc) → màu đạn (chóp). #10 không dạt chữ V (giữ điểm bắn); nhãn `TÍM+5 / MAX`.
- **28/11 (chủ dự án)**: repo để Public; khóa ký APK chỉ nằm ở GitHub Actions Secrets (`SIGNING_*`), workflow giải mã lúc chạy; được dựng APK khi cây tệp không chứa khóa. Thay luật cũ "repo phải giữ Private".
- **V2.3 · 28/11 (chủ dự án chuyển đặc tả Gemini 23:27)**: U4 KHÔNG còn "khoác áo 0 chỉ số": VKTT E mở từ Lam, chia chỉ số theo vai trò, 4 nội tại trợ chiến; Chip → MÔ-ĐUN 4 phẩm (Lục/Lam/Tím/Cam), 4 giao thức 2/4 + cộng hưởng, dòng phụ theo nhóm; giữ trần 12 %/18 %, kinh tế, Vô tận 0 %. Đổi save 1 lần, bản cũ giữ ở `saobang-chip72-v1-bk23`.
- **V2.3 · 27/11 tối (chủ dự án)**: (1) quà đăng nhập ngày 1–7 là RƯƠNG (không tặng thẳng trang bị); mốc lớn điểm danh (bội 15) có kim cương — duyệt. (2) Càn quét: ải thường 3★ miễn phí; Thẻ Kỳ Cựu mở ải Boss / Anh Hùng (thay quyết định khóa toàn bộ lúc 16:3x). (3) U4: MÔ-ĐUN SIÊU DUY = khoác áo Chip72, không thêm hệ chỉ số mới.
- **V2.3 U3 · 3 quyết định chủ dự án (27/11 16:3x)**: (1) DUYỆT NGOẠI LỆ luật "không thêm nguồn kim cương": Thẻ Kỳ Cựu đúng số Gemini (600 💎 / 30 ngày, hoàn 300 💎 + 10.000 ◈, quà ngày 30 💎 + 5 Đá XP II → lời ròng +600 💎 / chu kỳ) và rương mốc điểm danh có ít kim cương (20 💎, mốc chia hết 25 là 50 💎). (2) CÀN QUÉT NHANH (Campaign36.sweep, trước đây miễn phí từ L10) KHÓA SAU Thẻ Kỳ Cựu — không thẻ thì không càn quét ải chiến dịch / boss / Anh Hùng. (3) Rương mốc mỗi 5 ngày là bộ thưởng MỚI cộng thêm ngoài mốc L14 (dùng chung bộ đếm tổng ngày L14).
- **Hợp thể 1–1 + robot nữ (chủ dự án 21/11 11:2x, Lượt 4)**: 7 Chiến Thần = 1+4 · 2+5 · 3+7 · 6+9 · 8+10 · 11+12 (Thời Không Thôn Tinh, mới) · 13 tự thức tỉnh (Hư Không Đế Vương); bỏ Hắc Tinh Đột Kích, Tinh Vân Phán Quan. 21 SSS = 6 cặp 1+2…11+12 + 1 món 13 tự thức tỉnh mỗi loại. Save cũ: món bị bỏ → hoàn nguyên liệu, gỡ món. Chủ dự án CHỌN dùng tấm 89270 (3 robot nữ mặt lưng) cho dạng robot trong trận dù đã được nhắc luật "không gợi dục" — nới luật riêng cho 3 mẫu này (Tử Diệu, Hàn Phong, Thiên Vũ); tấm 89264 (giáp kín) vẫn còn trong `src/ship118_cho/` nếu đổi ý.
- **Tâm chiến cơ / robot (chủ dự án 20/11 08:38)**: tâm robot (dạng đứng) ở LƯNG; tâm chiến cơ ở giữa thân; né đạn chỉ tính đạn trúng tâm (vòng 4,5 px, đã đúng sẵn trong mã). Robot: tâm đặt theo từng tranh 29–33 % chiều cao (build74_mau.py `_fr`).
- **Lịch mở chế độ (chủ dự án 20/11 08:20)**: theo Gemini `de_xuat_cho/GEMINI_TRA_LOI_LICH_MO_CHE_DO_V307.md`, kể cả MỐC MỞ KHÓA mới áp cho MỌI người chơi (chấp nhận khóa lại chế độ người cũ đang chơi). Làm sau Robot V309.
- **Giới hạn +10 chỉ cho đồ hợp thể (chủ dự án chốt 20/11 07:30)**: chiến cơ / trang bị THÀNH PHẦN vẫn tối đa +5 (Tím+5). Đồ hợp thể (robot, chiến cơ hợp thể, trang bị hợp thể) tiến +1 → +10 bằng nguyên liệu riêng theo bảng Gemini (1/2/3/4/6/8/11/14/17/20 bộ + ◈), nhưng MỖI BẬC cần 2 thành phần đạt bậc tương ứng; 2 thành phần cùng +5 thì hợp thể mới lên được +10. Đề xuất của Claude (chờ xác nhận): hợp thể +N cần cả 2 thành phần ≥ +⌈N/2⌉ (+1–2 → +1 · +3–4 → +2 · +5–6 → +3 · +7–8 → +4 · +9–10 → +5). Đổi dữ liệu cũ: hợp thể nhận bậc cao nhất mà thành phần hiện có cho phép, không cần nguyên liệu.
- **Tiến bậc đồ hợp thể (chủ dự án chốt 19/11 22:00)**: robot hợp thể, chiến cơ hợp thể, trang bị hợp thể dùng CHUNG 1 loại nguyên liệu (1 bộ = 4 món, không chia phẩm Lục/Lam/Tím); tiến +1 → +10, số bộ tăng dần, bước +10 tốn 20 bộ, kèm ◈; nguồn: ải khó + phó bản vật liệu. Nâng cấp (lên cấp) robot bằng Đá XP.
- **Robot siêu hợp thể (chủ dự án chốt 19/11 21:30)**: làm lại thành ROBOT CƠ KHÍ giống game gốc, có cả dáng nam và dáng nữ (dáng nữ vẫn giáp kín, mức mobile phổ thông); bỏ kiểu chiến giáp nữ `src/hop131`. Robot nâng bậc càng cao càng đẹp như tàu / trang bị. Thiết kế chờ Gemini (`de_xuat_cho/GUI_GEMINI_V307_ROBOT_HOP_THE.txt`).
- **Thân 13 tàu**: giữ thiết kế đang có (13/11 14:17 "không sửa nữa"); tàu 4 = thân chủ dự án + Gemini (đỏ, 4 mắt, sừng), 10 bậc khác GPT căn theo bóng Tím.
- **Cánh bung đã chốt (V293)**: 1 phượng hoàng (Gemini), 2 quạt pha lê gai (GPT), 3 gai băng (GPT V289), 4 vuốt trăng khuyết (GPT), 5 tia bình minh (GPT V290), 6 bóng ma nhiễu số (GPT V289), 7 vệt chém kiếm khí (GPT), 8 cánh dơi lửa (Gemini), 9 quạt radar (GPT), 10 mạng lục giác (GPT V290), 11 hư không xoáy (GPT V290), 12 bánh răng mặt số (GPT V290), 13 lưỡi hái sét tím (GPT V290).
- **Luật cánh bung**: neon trong mờ / vệt sáng, mọc theo hình dáng tàu (không nhất thiết là cánh); rộng **2,5–3,5 lần bề rộng thân (tính cả sải hình bung; chốt cân đối 17/11, thay cho cả "2–2,5×" và "3–6×")**, bậc cao dùng cận trên, không vượt khung 1024; nón 60° trước mũi trống; không vòng khép kín; đáy không quá y≈760/1024; mọi chi tiết phải sáng (vẽ cộng sáng, vùng tối biến mất); 13 tàu khác dáng khi che màu.
- **Màu**: bậc Tím = màu riêng tàu; các bậc khác theo màu bậc (Thường bạc trắng, Lục, Lam, Tím+ hồng tím lõi trắng, SS vàng kim); trang bị phụ tỏa màu riêng lúc Bạo Tẩu.
- **Vũ khí**: bảng `de_xuat_cho/GEMINI_V273_BANG_VU_KHI.md` (+ chỉnh của Claude: tàu 7 kiếm khí thẳng; nổ vòng → cung đứt đoạn). Hình: bộ Gemini `src/vu_khi295/` (34). Đạn to, 3 lớp sáng, đuôi dài như video gốc; cột Bạo Tẩu hạ sáng cho mọi tàu. Cơ chế nảy / đuổi / làm chậm / hút làm thật, đo và báo số trước.
- **Thân Bạo Tẩu (chốt 17/11/2026, chủ dự án chọn phương án b)**: GPT vẽ lại thân Bạo Tẩu riêng cho từng tàu. Ba lớp tách riêng: thân thường · thân Bạo Tẩu · lớp hiệu ứng bung. Thân Bạo Tẩu ĐƯỢC biến đổi (mở bộ phận, khe sáng), rộng hơn thân thường +20…+35 %, giữ họ màu và điểm nhận diện; cấm kiểu mô-đun cơ khí / tay máy / khớp nối. Thay luật cũ "thân giữa trùng khít" ở mục 2. Prompt: `de_xuat_cho/GUI_GPT_V307_VE_LAI_THAN_BAO_TAU_TAU1.txt` (làm tàu 1 trước).
- **Tàu 1 phong cách giao diện mới (chốt 18/11/2026, chủ dự án đồng ý)**: thân thường 6 bậc = GPT "phủ phong cách lên khung cũ" bản cân bằng (giữ dáng tàu cũ, gờ bạc vát, viền neon mảnh, lõi lục giác, kính buồng lái màu tương phản: 1 cyan+cam · 2 lục+vàng chanh · 3 lam+cam · 4 tím+vàng · 5 hồng-tím+cyan nhạt · 6 vàng+lam đậm) + Claude tăng sáng ×1,22, bão hòa ×1,2 (bậc 5 ×1,65). Mục tiêu đo: sáng trung vị 0,53–0,66, bão hòa 0,6–0,78, màu nhấn 37–47 %. Ảnh gốc GPT: `src/ship118_cho/V307_tau1_phu_phong_cach_canbang_gpt.png`. Bài học: thiết kế lại từ đầu (lông vũ) mất chất máy bay; "phủ chất liệu lên khung cũ" an toàn hơn. Bạo Tẩu (thân + năng lượng) tàu 1 sẽ vẽ lại theo phong cách này.
- **Bạo Tẩu tàu 1 phong cách mới (chủ dự án chốt 18/11 12:03 "bản này đẹp")**: thân `tau1_<t>_bt` GPT + cánh năng lượng 6 ảnh GPT riêng (mỗi bậc một dáng, sải 2,3→3 lần thân, nón trước trống). Ảnh gốc `src/ship118_cho/V307_tau1_canh_bt_*`. Tàu 2–13 làm theo cùng quy trình: `docs_claude/de_xuat_cho/tau2_13_v307/` (mỗi tàu giữ chủ đề Bạo Tẩu riêng theo cốt truyện, không chép dáng phượng hoàng tàu 1).
- **Thân thường tàu 2–13 (chủ dự án duyệt 18/11 14:19)**: 10 tàu bản 1G (2, 3, 5, 6, 7, 9, 10, 11, 12, 13), tàu 8 bản 14:03 (≈1G), tàu 4 bản 1J (giữ form thân bầu + cụm mắt + sống đỏ, bỏ sừng và gai, tấm giáp vát đa giác có khe). Mỗi tàu màu chữ ký riêng + màu bậc đổi theo bậc + ngọc phẩm cấp; không vương miện. Ảnh gốc `src/ship118_cho/V307_tau<N>_than_thuong_6bac_gpt_chot.png`. Chưa ghép vào game (chờ thân Bạo Tẩu tin 2 để thân thường + Bạo Tẩu khớp nhau); lúc ghép: co cỡ theo đường tàu 1, tăng sáng tàu 6/11/13, xóa lửa xả nếu có.
- **Tàu 2–13 giữ bản trong game (chủ dự án 18/11 21:36)**: thay cho mục "Thân thường tàu 2–13 duyệt 14:19"; không ghép thiết kế GPT tàu 2–13.
- **Phân công**: Gemini và GPT vẽ (trắng/xám cho vũ khí), Claude tô màu, hiệu ứng, ghép, đo.

Dùng làm căn cứ cho mọi mẫu mới: chiến cơ, trang bị, hợp thể, tàu địch, boss.

## 1. Ảnh chuẩn đã duyệt
- `src/ship118_cho/V231_dang_tau_da_chot/tau8_bung_canh_DA_DUYET.png`: tàu 8, cánh lông lửa.
- `src/ship118_cho/V232_tau7/tau7_bung_DA_DUYET.png`: tàu 7, quạt phiến lưỡi.
- `src/ship118_cho/V233_tau6/tau6_bung_DA_DUYET.png`: tàu 6, cánh nhiễu số.
- Dáng thân 12 tàu: `src/ship118_cho/V231_dang_tau_da_chot/` (+ `V231D_mau_chot/` cho bốn mẫu hướng của tàu 2, 3, 10, 11).

## 2. Thân
- Chân thật: giáp cứng, bóng, mép sắc, viền LED mảnh; tươi sáng, bắt mắt.
- Một điểm nhận diện ở thân, đọc được ở cỡ 64 px.
- Nhìn thẳng từ trên xuống, mũi hướng lên, đối xứng.
- Khung 512, cạnh dài 456 px, lề ≥ 24 px.
- ~~Bản Bạo Tẩu = chính bản thường + phần cứng mở ra, thân giữa trùng khít.~~ (thay bằng luật 17/11/2026 ở đầu tệp: thân Bạo Tẩu GPT vẽ lại, được biến đổi)

## 3. Hiệu ứng bung (Bạo Tẩu)
- Năng lượng trong mờ, cộng sáng; sáng nhất ở gốc, tan dần ra ngọn.
- Năng lượng mọc ra từ một bộ phận cứng của thân.
- (đã thay 17/11 bởi mục "Luật cánh bung": 2,5–3,5×) Sải hình bung khoảng 3–6 lần bề rộng thân; giữ đúng cỡ ảnh mẫu trong trận.
- Mỗi tàu một chất liệu bung riêng, không trùng nhau: lông lửa (tàu 8), phiến lưỡi (tàu 7), khối nhiễu số (tàu 6), màn cực quang (tàu 2), tinh thể chữ X (tàu 3), khiên lục giác (tàu 10), xoáy hút vào lõi (tàu 11)…
- Nhịp (học từ video): dồn sáng ~0,35 s → bừng sáng ở tâm + tia ngắn → hình bung hiện ~85 % rồi xòe ra ~0,28 s, vượt nhẹ → giữ: lay, thở, tàn lửa rơi.
- Không vòng tròn khép kín quanh tàu, **trừ** sóng xung kích 0,24 s đúng lúc bật cánh (chủ dự án mở 12/11 15:02). Lúc Bạo Tẩu tàu không nhấp nháy, không vẽ bong bóng khiên.
- Thêm (V233): tàu lấy đà nhích lên 0,6 s; cột năng lượng phình trước mũi có vòng xung chạy dọc; sảnh tự bung theo chu kỳ.

## 4. Lên bậc (6 bậc: thường, lục, lam, tím, tím+, SS) — phương án C
- Bậc tím = mẫu đã duyệt.
- Mỗi bậc một màu riêng; bậc thấp mờ hơn, ít lông / phiến / khối, cỡ hình bung 62 / 74 / 87 / 100 / 100 / 108 %.
- Độ sáng tăng dần (72 % → 115 %).
- Tím+ và SS thêm lớp năng lượng thứ hai; SS sáng nhất.
- Màu thân đổi theo bậc. Mỗi tàu một bảng màu riêng, không trùng tàu khác.
- Phe ta được dùng mọi màu, kể cả đỏ, hồng, vàng.

## 5. Quy trình mỗi tàu
1. GPT vẽ ảnh bậc tím đang bung (nền tối phẳng) → chủ dự án duyệt.
2. Claude tách lớp từ ảnh duyệt: thân 512, lớp năng lượng thang xám + bản màu; ghép thử, chụp.
3. GPT vẽ 5 bậc + lớp 2 + bảng màu → Claude chuẩn hóa (thân Bạo Tẩu ghép lên thân thường), tô màu theo bậc bằng mã.
4. Chạy test, chụp 6 bậc → chủ dự án "duyệt" → phát hành.

## 6. Luật giữ
- Không chữ trong tranh.
- Không chép tranh, logo, tên game khác; video gốc chỉ để học cách làm.
- Robot V196B và icon trang bị hợp thể giữ nguyên.

## 7. Kế hoạch tiếp theo (chủ dự án 12/11 14:54)
- Sau khi xong thiết kế các mẫu chiến cơ: **thiết kế lại đạn và kỹ năng** của từng tàu theo chuẩn này.
- Đạn và hiệu ứng kỹ năng phải hợp với chất liệu bung và bảng màu từng bậc của chính tàu đó. **Chủ dự án đồng ý 12/11 14:55**, ví dụ: tàu 8 đạn lửa dạng lông vũ, tàu 7 đạn phiến lưỡi, tàu 6 đạn khối số.
- Gemini làm phần cơ chế, số liệu; GPT làm phần tranh.
- **Để dành cho đợt thiết kế lại đạn** (chủ dự án 12/11 19:14): tàu 2 Cực Quang khi Bạo Tẩu gộp 4–5 tia laser thành một tia lớn theo tư vấn Gemini (`docs_claude/de_xuat_cho/GEMINI_V234_TAU2_TRA_LOI.txt`): khép 0,35 s → phình 130 % lúc sóng xung kích → giữ → tách lại 0,35 s cuối; bề ngang trúng 75–80 %, sát thương 95–100 % (lõi 80 %, vùng màn 20 %); đạn lõi trắng ngà viền xanh băng, đặt điểm bắn ra rìa ngoài hai thanh ray.
- **Tàu 6 hình bung — chủ dự án giữ nguyên (12/11 19:25)**: GPT cho biết ảnh bung tàu 6 đã duyệt (`V233_tau6/tau6_bung_DA_DUYET.png`) được vẽ theo khung ~74 s video 86547; so bằng mắt thấy gần sát gốc ở cột thanh dựng đứng, hai thanh chữ Y, dải kính tam giác xòe ngang. Claude đã cảnh báo và đề xuất bỏ cột thanh + chữ Y; chủ dự án chọn giữ nguyên, chấp nhận rủi ro như 12 dáng thân. Claude không ghép thêm mẫu nào GPT nói là vẽ theo hình game gốc mà không báo trước.

## Học phong cách game gốc (chủ dự án 12/11 19:29)
Được học phong cách thiết kế và đồ họa của game gốc để làm mẫu mới, nhưng **không chép một tàu hay một hình bung cụ thể nào**.
- **Được học:** chất giáp (kim loại sáng, khung thép tối, bộ phận máy lộ ra); năng lượng cộng sáng (lõi trắng → màu bão hòa → mép trong mờ, không viền đen); độ chi tiết dày; hình bung rộng 4–6 lần thân, lệch về phía sau; mỗi tàu một chất liệu bung riêng; lên bậc đổi cả màu lẫn số bộ phận, bậc cao rực hơn; nhịp báo trước ≈ 0,4 s → bật ra ≤ 0,2 s → giữ có đập nhẹ và hạt.
- **Không chép:** dáng, bố cục, cách sắp xếp bộ phận và chi tiết nhận diện của một tàu hay một hình bung cụ thể (ví dụ cột thanh dựng + chữ Y của 86547).


## Để dành sau khi xong 13 chiến cơ (chủ dự án 12/11 20:45–20:49)
Màu bung theo từng thứ đang lắp: chiến cơ (đang có, theo bậc), **tàu con** thường (13 loại), **tàu hợp thể** (7 mẫu SSS), **tàu con hợp thể** (8 món SSS sidearm) — mỗi thứ một màu riêng, cả cánh lẫn đuôi, tỏa ra từ dưới chính nó. **Vũ khí và giáp: không cần.** Áp dụng mọi tàu.
- Đã dò (chưa làm gì): tàu con vẽ ở `Battle28.support()` (hai bên thân); món SSS có sẵn `color` (vd. sss_rail_disc #38BDF8, sss_solar_gravity #F59E0B, sss_monarch_rail #A855F7); tàu hợp thể có `profile.color` / `secondColor` (vd. sss:6 Tử Diệu Quang Hoàng #ffdd67 / #64eaff). Tàu con thường chưa thấy trường màu (spec không lộ ra ngoài) — cần đo từ tranh.
- Công cụ dò: claude_tools/ (chưa có), kịch bản quay tạm ở scratchpad hop/quay.py, do2.py.

## Bậc thấp không đơn sắc (chủ dự án 12/11 21:05)
"Các tàu bậc cao đẹp là hợp lí nhưng các tàu bậc thấp đừng đơn sắc, nhỏ gọn, xấu quá."
- Thân bậc thấp: ít nhất 2 màu giáp (giáp chủ + giáp phụ có màu) + màu đèn; cỡ ≥ 90 % bậc tím; chi tiết dày như bậc tím. Phân bậc bằng số bộ phận, độ lớn lõi, độ rực đèn — không bằng cách bỏ màu hay thu nhỏ.
- Cánh bung bậc thấp: hai sắc (mép một màu, thân một màu, lõi trắng), to gần bậc tím (thuong k .92, luc k .96). Bậc cao vẫn hơn nhờ lớp 2, k 1,08 và độ rực (claude_tools/bac_thap_v238.py).
- Đo độ bão hòa trung bình thân (V238): đơn sắc = tàu 2 thường 0,08 · tàu 3 thường 0,12 / lục 0,18 · tàu 6 thường 0,25 / lục 0,10 · tàu 7 thường 0,09; nhỏ = tàu 2 thường 159 × 331, tàu 7 thường 245 × 334 (bậc tím 312 × 421, 397 × 456).

## Tàu 12 Thời Không (12/11 22:43)
- Ảnh bung bậc tím GPT V239 (mảnh giáp ngưng thời gian + mặt đồng hồ hở + hai kim): hai cung trên / dưới nhìn gần thành vòng quanh tàu và kim nằm trước mũi — Claude đã nêu; **chủ dự án chọn giữ nguyên**.
- Thường / Bạo Tẩu phải khác rõ:  rộng ≥ 1,25 lần hoặc diện tích ≥ 1,2 lần, phần mở là giáp cứng nằm ngoài viền thân (V240, chủ dự án 22:39).

## Đẩy nhanh tiến độ (chủ dự án 12/11 22:47)
"Sau đợt này thì đẩy nhanh thiết kế toàn bộ tàu 1 lượt. Xong rồi review nhanh hơn." → một tin nhắn GPT cho 6 tàu còn lại (docs_claude/GUI_GPT_V241_6_TAU_CON_LAI.md), mỗi tàu một zip; Claude ghép hết rồi gửi một bảng duyệt chung (13 tàu × 6 bậc trong trận).
- Đề xuất đổi hình bung để không chép game gốc: tàu 4 móng vuốt năng lượng + ấn chú hở (tránh vây lưỡi 86541), tàu 5 lăng kính bình minh + nửa vành mặt trời (tránh quạt gai 86542), tàu 9 chòm sao + tinh vân (tránh cánh hoa 86548).

## Quy tắc bậc (chủ dự án 12/11 23:06)
"Chiến cơ bậc cao sẽ đẹp hơn, lộng lẫy hơn, hiện đại, công nghệ cao hơn bậc thấp."
- Bậc cao: nhiều tầng giáp, nhiều bộ phận công nghệ (ống dẫn sáng, cảm biến, khớp máy), lõi lớn và rực, viền kim loại quý, chi tiết dày hơn; Bạo Tẩu mở nhiều bộ phận hơn.
- Bậc thấp vẫn đẹp, nhiều màu, không nhỏ (quy tắc 21:05) nhưng ít tầng, ít bộ phận, đèn dịu hơn.

## Cánh bung bo theo thân (chủ dự án 13/11 07:55)
"Phần cánh bung Bạo Tẩu nên thiết kế lại cho phù hợp với thân tàu. Kiểu bo theo thân tàu, cánh, đuôi…"
- Năng lượng mọc từ mép cánh, đầu cánh, vây đuôi, ống xả, bệ mở của thân Bạo Tẩu và kéo dài tiếp hình dáng đó; có viền năng lượng mỏng ôm sát mép giáp nối liền các dải lớn.
- Cách làm (V246): Claude đặt sẵn đúng thân Bạo Tẩu trong game (đúng cỡ, vị trí; 1 đơn vị thân 512 = 0,8 px trên khung 1254) lên khung vẽ; GPT chỉ vẽ năng lượng lên khung đó; Claude xóa thân theo đúng tệp đặt sẵn (không cần dò) → năng lượng khớp mép thân.

## Dáng tàu (chủ dự án 13/11 08:04)
"Tham khảo cách thiết kế của game gốc… Có thể sử dụng màu khác. Mình không thích tàu chữ X."
- Không làm tàu chữ X, không dáng tỏa tròn / ngôi sao, không vòng cung lớn quanh tàu.
- ~~Thân thon dài 45–60 %~~ — **chủ dự án bác 08:22: "không duyệt thiết kế tàu quá thon"**. Khối chuẩn đo từ tàu đã duyệt: bản thường rộng/cao ~0,8–1,05, Bạo Tẩu 1,25–1,6; giáp dày nhiều lớp, vai rộng, cánh lớn xuôi sau 2–3 tầng, lõi rõ. Không chữ X, không tỏa tròn, không thân que mảnh.
- 13/11 08:12: chủ dự án chốt **giữ nguyên hình bung hiện tại** ("phần bung giữ như cũ") → hủy gói V246 (vẽ lại năng lượng bo theo thân cho tàu 1, 4, 5, 11, 12). Tàu 1 và tàu 4 chỉ thiết kế lại thân (V248), thân mới vẽ khớp vào khung năng lượng đang dùng.
- 13/11 08:38: chủ dự án duyệt dáng bậc tím V249 tàu 9 (trắng ngọc trai + lam thiên thanh, thân hình thoi, mái vòm quan sát, cánh 3 tầng lưỡi) và tàu 13 (đen gương + bạc crôm, đèn tím điện, mũi nêm, cánh rìu, lõi hư không): "Khá đẹp rồi đấy". Lưu ở src/ship118_cho/V249_tau9_tau13_DA_DUYET/.
- 13/11 08:45: GPT vẫn gửi V246 tàu 1, 4 (năng lượng dạng sợi, thân vẽ lại lệch) → chủ dự án đồng ý **không dùng**, giữ hình bung V243; chờ thân mới V248. Tư liệu: src/ship118_cho/V246_khong_dung/.

## Ảnh tham khảo phong cách (chủ dự án 13/11 09:17)
docs_claude/tham_chieu/phong_cach/gemini_mau_dep_13_11.png: ảnh Gemini chủ dự án thấy đẹp, dùng **làm tham khảo phong cách** (không làm tranh thật): thân khối dày trắng viền vàng, đèn lơ ngọc, lõi sáng ở ngực; năng lượng là mảng mềm chuyển màu mượt mọc từ khối vai, có hạt và tia điện nhỏ. Không chép dáng / màu cánh (thân gần tàu 9 mới, cánh lục–tím gần tàu 2).

## Cánh bung chốt cùng Gemini (chủ dự án 13/11 09:58)
docs_claude/tham_chieu/phong_cach/gemini_canh_bung_chot_13_11.png: "bản bung cánh mình và Gemini chốt, có thể tham khảo phong cách". Học:
- cánh bung là **chùm lưỡi tinh thể năng lượng sắc**, nhiều lớp, xòe chéo ra sau từ khối vai; mỗi lưỡi chuyển màu mượt từ gốc sáng ra ngọn;
- **tia điện nhỏ** chạy quanh lưỡi, **mảnh tinh thể vỡ** bay quanh, **rèm sáng mảnh rơi dọc** xuống phía sau;
- giáp vai, nòng súng vẫn rõ khối, năng lượng nằm sau giáp, phía trước mũi để trống.
Không chép nguyên bảng lục – lơ – tím (gần tàu 2 Cực Quang, tàu 3 băng); mỗi tàu giữ màu và chất liệu riêng.

## Chỉnh trong game theo Gemini rà soát (chủ dự án 13/11 09:58 "Có")
V253, đổi lại được (window.DIM253=false tắt độ đậm riêng; ảnh gốc ở src/ship118_cho/V253_goc/):
- tàu 1 SS và tàu 5 SS: năng lượng đậm 82 %; tàu 5: vành sáng trước mũi (cả 6 bậc) dịu đi khoảng 30 %;
- tàu 10: khiên lục giác đậm 75 % (cả 6 bậc);
- tàu 11: xoáy to ×1,35 (cả 6 bậc);
- tàu 12: kim đồng hồ phía trước mũi dịu 25 %, giữ bố cục.

## Thân tàu 4 do chủ dự án cùng Gemini thiết kế (13/11 10:38)
Bản thường + Bạo Tẩu bậc tím (src/ship118_cho/V255_tau4_chu_du_an/): đỏ sẫm + đen than + bạc, 4 cụm mắt lam / lục ngọc, sống mũi đỏ, lõi hồng, đôi sừng. Thay việc thiết kế lại thân tàu 4 của GPT (V248).
- Claude đo: bản thường rộng/cao 1,08 (đạt khối dày). Bạo Tẩu chỉ rộng 1,02 lần, diện tích 1,05 lần bản thường (chưa đạt luật ≥ 1,25 / ≥ 1,2). Năng lượng bung cách mép thân 30–45 px trên khung 1254.
- Đề xuất V255 (docs_claude/GUI_V255_TAU4_BAO_TAU_MO_RONG.md): Bạo Tẩu trượt hai cụm mắt ngoài ra hai bên, rộng 1,25–1,35 lần, chạm gốc móng vuốt và sừng năng lượng.

## Gemini thiết kế lại cánh bung toàn bộ tàu, Gemini review thiết kế (chủ dự án 13/11 10:43–10:44)
- "Phần Bạo Tẩu Gemini thiết kế đẹp hơn" (tàu 4: lưỡi tinh thể lục – lơ – tím mọc từ cụm mắt, sừng lửa, tia điện, mảnh vỡ; src/ship118_cho/V255_tau4_chu_du_an/tau4_bung_gemini.png).
- "Nhờ Gemini thiết kế lại về năng lượng, cánh bung Bạo Tẩu của toàn bộ tàu luôn nhé" → tin docs_claude/GUI_GEMINI_V256_THIET_KE_LAI_BUNG_TOAN_BO.md (bảng ý tưởng 13 tàu trước, rồi vẽ từng tàu trên khung đặt sẵn thân).
- "Từ nay thiết kế có thể nhờ Gemini review" → tranh GPT / Gemini vẽ có thể gửi Gemini rà soát trước khi ghép; Claude soạn tin rà soát kèm số đo.
- Hủy luật "phần bung giữ như cũ" (08:12) cho tàu 4 (chủ dự án chọn bung Gemini); các tàu khác chờ bảng ý tưởng Gemini.

## Làm tươi sáng toàn bộ (chủ dự án 13/11 11:46)
"Thiết kế chiến cơ, trang bị, hợp thể vẫn đang khá u tối. Phối hợp cùng Gemini thiết kế lại cho tươi sáng, bắt mắt, thu hút, hấp dẫn giống tựa game gốc. Mỗi chiến cơ sẽ có một câu chuyện riêng."
- Làm dần: **chiến cơ trước** → tàu con thường (13) → tàu hợp thể SSS (7) → tàu con hợp thể (8) → robot + icon.
- **Mở khóa** luật "Robot V196B và icon trang bị hợp thể giữ nguyên" (chủ dự án chọn "Có mở khóa").
- Chuẩn sáng: thân bậc Tím độ sáng TB ~120–150 (ảnh phong cách 1 ≈ 143), phần tối (< 60) ≤ 20 % (tàu 13 đen gương ≤ 35 %). Cách làm: Gemini "sơn lại" giữ đúng viền thân; Claude ghép giữ viền cũ (màu mới, alpha cũ) → năng lượng bung vẫn khớp. Tin: docs_claude/GUI_GEMINI_V259_LAM_TUOI_CHIEN_CO.md.
- Câu chuyện: 13 chiến cơ chính, 3–5 câu mỗi tàu, hiện ở sảnh khi chọn tàu.

## Gemini thiết kế lại cả tàu (chủ dự án 13/11 13:33)
"Ý của mình là nhờ Gemini góp ý thiết kế lại cả tàu, chứ không chỉ sơn lại."
- Tin V259 "sơn lại giữ viền" → thay bằng V260 (docs_claude/GUI_GEMINI_V260_THIET_KE_LAI_CHIEN_CO.md): Gemini góp ý và đề xuất bảng ý tưởng 13 tàu (dáng, bộ phận lấy từ câu chuyện, màu, Bạo Tẩu, tiến bậc) → chủ dự án duyệt → vẽ bậc Tím (thường 1024, Bạo Tẩu 1400, cùng tỉ lệ) → cánh bung → 10 bậc còn lại.
- Tin V248B gửi GPT thân tàu 1: hủy (Gemini làm luôn tàu 1).
- Cánh bung V256 của tàu nào đổi thân thì vẽ sau khi thân mới được duyệt.
- Giữ các luật khối dày, không X, Bạo Tẩu khác rõ, mã màu bậc, độ sáng 120–150 / tối ≤ 20 %.
- Chủ dự án 13/11 13:36: "thiết kế lại toàn bộ tàu luôn nha" → cả 13 tàu, kể cả tàu 4 (mẫu chủ dự án + Gemini), tàu 9 và 13 (V249 đã duyệt); không cần giữ dáng cũ.
- Chủ dự án 13/11 13:36: phong cách thiết kế lại "Tươi sáng, hiện đại, công nghệ cao, bắt mắt hơn. Tham khảo tựa game gốc" (học sơn bóng, khung trắng bạc, kính buồng lái rực, viền sáng, dáng gọn đọc rõ; không chép dáng / tổ hợp màu).
- Chủ dự án 13/11 13:49: thân tàu 11 Gemini vẽ "không đẹp" (dáng quả trứng, không cánh, kaki xỉn) → chọn **GPT vẽ thân, Gemini lo ý tưởng, rà soát, cánh bung**. Tin GPT: docs_claude/GUI_GPT_V261_THIET_KE_LAI_13_TAU.md (bảng ý tưởng Gemini đã chỉnh theo V260B).
- Chủ dự án 13/11 14:05: "Thiết kế lại tàu 4, không mặt quỷ, sừng quỷ..." → tàu 4 cấm mặt / mắt xếp thành mặt, răng nanh, mõm, sừng, đầu thú; ý mới: chiến cơ công nghệ dị giới, mũi giáo pha lê, 4 lò phản ứng trên cánh, cánh lưỡi liềm kép (tin V261B). Câu chuyện tàu 4 sửa theo (bỏ sừng, "bốn mắt" → bốn lò phản ứng dị giới).
- Chủ dự án 13/11 14:08: "form thân chiến cơ đang cùng 1 form… có thể sửa đa dạng thêm" (tàu 11, 6, 13 cùng khuôn tam giác + lõi tròn + 2 cụm tròn + 2 râu ăng-ten) → luật đa dạng: mỗi tàu một họ bóng dáng (bảng trong V261B), che màu chỉ nhìn bóng đen vẫn nhận ra; chỉ tàu 9 có 2 đĩa tròn trên vai; lõi mỗi tàu một hình, một chỗ; mỗi lượt kèm ảnh bóng đen đặt cạnh nhau.

## Giữ thiết kế sáng nay (chủ dự án 13/11 14:17)
"Mình nghĩ lại rồi. Giữ lại các thiết kế lúc sáng nay nhé, không sửa nữa. Tiếp tục phát triển thêm."
- **Thân 13 tàu giữ như trong game**; hủy V259, V260, V261, V261B (vẽ lại thân) và V255 (mở rộng Bạo Tẩu tàu 4). Bản GPT V261 lưu ở src/ship118_cho/V261_gpt_tim/ (không dùng).
- **Tàu 4**: dùng mẫu chủ dự án + Gemini sáng nay (thân đỏ 4 mắt + Bạo Tẩu + cánh bung Gemini), giữ nguyên thiết kế; GPT vẽ 10 bậc còn lại (V262). Bạo Tẩu tàu 4 chỉ rộng hơn thường 1,02 lần (chủ dự án giữ).
- **Cánh bung**: tiếp tục với Gemini (V256 + V258) trên thân hiện tại, thêm tàu 1.
- **Việc tiếp**: đạn và kỹ năng theo từng tàu: Gemini lên ý tưởng, GPT vẽ, Claude làm vào game (V262).
- Câu chuyện tàu 4: giữ bản gốc có sừng (thân của chủ dự án có sừng).
- Chủ dự án 13/11 14:27: cánh bung Gemini tàu 1 "không đẹp lắm, cánh bung sáng nay đẹp hơn" → giữ cánh bung tàu 1 hiện có trong game (bản Gemini lưu ở src/ship118_cho/V262_gemini_bung_tau1_khong_dung/).
- Bảng đạn + kỹ năng 13 tàu của Gemini (docs_claude/de_xuat_cho/GEMINI_V262_BANG_DAN_KY_NANG_13_TAU.txt) → tin duyệt V262B (hiệu ứng trúng không vòng kín, màu đạn bậc Tím theo bảng màu cánh bung, tàu 7 bỏ vệt chữ X, quạt SS ≤ 40 % màn hình); GPT vẽ 24 hình đạn trắng / xám (V263).

## Màu cánh bung / hiệu ứng theo bậc, màu tàu, trang bị (chủ dự án 13/11 14:32)
"Phần cánh bung nên chốt là: tùy từng bậc tàu, màu tàu, trang bị mà cánh bung, hiệu ứng sẽ có màu riêng."
- Cánh bung + hiệu ứng (đạn, kỹ năng) của chiến cơ: màu theo **tàu** (bậc Tím = màu riêng) và **bậc** (Thường trắng bạc, Lục, Lam, Tím+ hồng tím, SS vàng kim).
- **Trang bị** (tàu con, tàu hợp thể, tàu con hợp thể; không tính vũ khí và giáp, theo ý chủ dự án trước đó) tỏa màu riêng của trang bị dưới chính nó lúc Bạo Tẩu.
- GPT hết lượt vẽ đến 20:30 hôm nay (chủ dự án báo 14:32).

## Cánh bung phải có chất công nghệ tương lai (chủ dự án 13/11 14:33)
Cánh bung Gemini tàu 1 lần 2 (src/ship118_cho/V264_gemini_bung_tau1_lan2/): "khá đẹp, nhưng chưa đem lại cảm giác công nghệ tương lai, hiện đại" → mọi cánh bung dùng ngôn ngữ hình công nghệ: tấm ánh sáng cứng cắt cạnh hình học, đường mạch dẫn năng lượng có nút sáng, lưới lục giác mờ, vạch quét, hạt vuông / dải dữ liệu, khớp phát năng lượng ở gốc cánh (tin V264).
- Chủ dự án 13/11 14:34: "cánh bung sẽ là dạng LED, neon... như tựa game gốc" → cánh là tấm / dải ánh sáng neon mặt mịn, viền sáng gắt 1–2 nét, lõi trắng nóng, quầng mềm, mép sạch như vector; không vân lông, không lửa tự nhiên; điểm nhấn dải chấm LED, mạch có nút sáng, khớp phát sáng ở gốc.
- Chủ dự án 13/11 15:11 gửi cánh bung Gemini tàu 1 bản neon công nghệ (a + b) → Claude ghép vào bản thử (V265), 6 bậc; bản cũ lưu src/ship118_cho/V265_bung_cu/.
- Chủ dự án 13/11 15:28: **"duyệt hướng mới này nhé"** → duyệt cánh bung neon công nghệ (mẫu tàu 1 V265). Gemini làm tiếp các tàu theo hướng này (tin V265: thứ tự 2, 13, 9, 5, 11, 10, 3, 6, 7, 8, 12; tàu 4 giữ cánh Gemini sáng nay, xin thêm ảnh xóa thân + mở tam giác). Đây là duyệt hướng thiết kế, chưa phải duyệt xuất bản.
- Chủ dự án 13/11 15:46 (xem cánh bung neon Gemini tàu 2, 13): "khá giống nhau, và bị mềm mại quá. Nên đa dạng hơn, phù hợp từng loại tàu" → luật: neon trên khối cứng (thẳng, gãy góc, mô-đun); cấm khuôn chung (dải đuôi mềm chỉ tàu 1, lông vũ chỉ tàu 1 và 8, hạt vuông chỉ tàu 6); mỗi tàu một cấu trúc riêng theo loại tàu / vũ khí (bảng V266); không cung gần khép thành vòng (tàu 13 bản này hỏng). Ảnh (b) tàu 4 đạt (src/ship118_cho/V255_tau4_chu_du_an/tau4_bung_gemini_khong_than.png).
- Chủ dự án 13/11 17:46: cánh bung Gemini tàu 13 bản lưỡi hái neon cứng "đẹp rồi" → ghép (V267, ảnh xóa thân; tự hạ gamma ảnh độ sáng để bậc Lục / Lam không nhạt). Tàu 2 bản thanh dọc "nên thiết kế lại" → tin V267: cánh lăng kính khúc xạ laser + dư ảnh, gọn, không vệt lóa ngang.
- 13/11 18:59: Gemini gửi tàu 2 bản cánh lăng kính khúc xạ laser → Claude ghép thử (V268), chờ chủ dự án duyệt.
- Chủ dự án 13/11 19:23: **"Duyệt"** cánh bung lăng kính laser tàu 2 (V268). Đã chốt cánh bung neon: tàu 1, 2, 4 (bản sáng nay), 13. Gemini làm tiếp 9, 5, 11, 10, 3, 6, 7, 8, 12 (tin V268). (Duyệt thiết kế, chưa phải duyệt xuất bản.)
- 13/11 19:26: Gemini gửi cánh bung neon tàu 9 (quạt radar HUD), 5 (phiến lăng kính), 11 (vòng đôi + cung tím). Claude review (V269): tàu 9 đạt → ghép thử, chờ chủ dự án duyệt; tàu 5 chưa đạt (thành cánh chim / lông vũ trùng tàu 1, tô kín pastel phải hạ gamma 2,6 nên đục màu, cung hai bên mũi ghép thành vòng đứt, ảnh (b) sót giáp thân); tàu 11 chưa đạt (hai vòng vàng khép kín 360° đo được, trông như cặp kính, chưa phải xoắn ốc, khối quá đặc che tàu con). Ảnh gốc: src/ship118_cho/V269_gemini_bung_neon; bảng: src/ship118_cho/V269_ket_qua.
- 13/11 20:30: Gemini gửi lại tàu 5 (tấm pin mặt trời) và tàu 11 (lần 2). Claude review (V270): tàu 5 đạt → ghép thử, chờ chủ dự án duyệt (ảnh (b) có thêm nửa vòng trước mũi mà (a) không có → Claude tự xóa cho khớp (a)); tàu 11 vẫn chưa đạt (vòng vàng liền 351°, cao ~600 px, rộng 2,5 lần thân, vẫn như cặp kính) → tin V270 kèm sơ đồ 3 tay xoáy kiểu tua-bin mỗi bên, lấy xoáy hố đen giữa làm gốc.
- 13/11 21:06: Gemini gửi tàu 11 (lần 3, xoắn thiên hà không đối xứng, cao 730 px), tàu 10 (khiên lục giác), tàu 3 (tinh thể băng). Claude review (V271): tàu 10 đạt → ghép thử, chờ chủ dự án duyệt. Chủ dự án chọn: **tàu 11 làm bản đối xứng** (theo sơ đồ 3 tay tua-bin mỗi bên, cao ≤ 420 px, giữ chất đoạn bo góc / ống vàng / xoáy hố đen của lần 3); **tàu 3 sửa xuôi về sau** (cả 4 cụm pha lê ngắn dày chĩa chéo xuống – ra sau, không vượt đường vai; bản này bóng chữ X trùng 51% tàu 9).
- 13/11 22:49: Gemini gửi tàu 11 (đối xứng), tàu 3 (xuôi về sau), tàu 6 (nhiễu số), tàu 7 (quạt kiếm sáng). Cả 4 ảnh (b) là bản vẽ khác, không phải (a) xóa thân (tàu 11 lệch 53%) → Claude lấy năng lượng theo (a), dưới thân lấy (b). Review (V272): tàu 6, 7 đạt → ghép thử, chờ duyệt. Chủ dự án chọn: **giữ tàu 3** (dù bóng trùng 55% tàu 2); **tàu 11 giữ dáng cánh tầng, Claude thu nhỏ còn 75%** (k RAMP[10] × 0,75). PIV tàu 6, 7 chỉnh đối xứng bằng tay. Còn tàu 8, 12.
- 13/11 23:32 · **Vũ khí (chủ dự án chốt):** "Phần vũ khí của toàn bộ chiến cơ, trang bị sẽ thiết kế dạng: vũ khí công nghệ cao, tên lửa, laser, năng lượng, ánh sáng, boom, liềm ánh sáng..... đa dạng. Loại vũ khí phù hợp với hình ảnh, thiết kế của từng loại chiến cơ, trang bị. Màu sắc, số lượng thay đổi theo từng bậc nâng cấp. Phối hợp cùng Gemini và GPT để hoàn thiện". 23:33: "Tham khảo thiết kế, đường đạn, màu sắc... của game gốc" (chỉ học cách làm, không chép hình cụ thể). → Gemini lập bảng vũ khí V273 (13 tàu + 13 tên lửa + 13 vũ khí phụ), GPT vẽ sau; 24 hình đạn nháp GPT V263 (20/24 dáng giáo / kim) tạm giữ, chưa ghép. Tăng số lượng theo bậc giữ nguyên tổng sát thương.
- 13/11 23:19 · GPT gửi V262B (5 thân tàu 4 còn lại). Tàu 4 ghép đủ 12 thân (tím = bản chủ dự án, 10 bậc khác GPT căn theo bóng tím) + cánh bung Gemini đã duyệt; năng lượng vắt qua giáp vẽ thêm một lớp sau thân (V273, FRONT273).
- 14/11 00:0x · Tàu 4: cánh Gemini sáng nay vẽ trên ảnh thân chiếm ~90% khung → năng lượng chỉ rộng 1,01 lần thân, trong game nằm đè giáp. Chủ dự án chọn **nhờ Gemini vẽ lại đúng thiết kế đó trên khung chuẩn** (thân ~355 px / 1024, cánh xòe ~2 lần thân). Tạm giữ bản đè giáp trong bản thử.
- 14/11 08:04 · Gemini gửi bảng vũ khí V273 (docs_claude/de_xuat_cho/GEMINI_V273_BANG_VU_KHI.md). Chủ dự án chọn **làm cơ chế thật** (nảy, đuổi mục tiêu, làm chậm, hút năng lượng); Claude cân lại sát thương để tổng sức mạnh gần như cũ và báo số đo trước khi ghép. Claude chỉnh khi soát: tàu 7 đổi từ liềm trăng khuyết sang kiếm khí thẳng (cùng họ cánh bung, tránh trùng liềm tàu 13 / Nguyệt Nhận / Thiên Hoàn / Trảm Không), trúng đích tàu 7 là vệt chém song song (V262B), màu bậc Tím tàu 7 bạc – vàng; nổ vòng sóng xung (tàu 8, Diệt Tinh, vòng cháy tàu 1) làm thành cung đứt đoạn; Tím+ giữ lõi trắng để không lẫn đạn địch hồng #F50057. Đơn vẽ GPT V274 (28 hình).
- 14/11 08:19 · Gemini gửi tàu 12 (bánh răng đồng hồ vàng kim), tàu 8 (cánh dơi lửa răng cưa), tàu 4 (vẽ lại, nay đúng khung chuẩn: thân khớp lệch 0, cánh 2,76 lần thân). Chủ dự án: **"đẹp, mình thấy thiết kế này đẹp hơn các mẫu cũ. Mình nghĩ nên thiết kế lại theo kiểu này"** + **"phần cánh này làm thành dạng neon mờ mờ sẽ thể hiện được công nghệ tương lai hơn"** → chọn **làm lại toàn bộ 13 tàu** theo kiểu tàu 12 (khối cơ khí có nghĩa theo từng tàu) chuyển sang **neon trong mờ**, kể cả các tàu đã duyệt. Mẫu phong cách = cả 3 bản tàu 12, 8, 4 (chủ dự án 08:25: "mẫu đã thích là toàn bộ các mẫu này"); 3 tàu này giữ bố cục, chuyển neon trong mờ trước. Gói khung đủ 13 tàu: GUI_GEMINI_V275_KHUNG_13_TAU.zip.
- 14/11 08:45 · Gemini gửi tàu 12, 8, 4 bản neon trong mờ (khớp thân lệch 0; (a)/(b) khớp). V277 ghép thử cả 3, tắt lớp đè giáp tàu 4 (FRONT273={}). Tàu 4 sừng vẫn lấn 9,9% vùng trước mũi. Chờ chủ dự án duyệt mẫu để Gemini làm 10 tàu còn lại.
- 14/11 09:10 · Gemini gửi neon trong mờ tàu 4 (bản mới, sừng đã hạ: vùng trước mũi 0%), 1, 2, 13 → V279 ghép thử (khớp thân lệch 0, (a)/(b) khớp). 09:15 GPT V274C lưỡi hái tàu 13 không đối xứng: nhận. Đã có bản neon trong mờ: 1, 2, 4, 8, 12, 13; còn 3, 5, 6, 7, 9, 10, 11.
- 14/11 09:43 · Chủ dự án: "về các vũ khí có thể nhờ gemini thiết kế lại, chỉnh sửa thêm cho đẹp nhé" → gói GUI_GEMINI_V281_VU_KHI_LAM_DEP.zip (34 hình hiện tại + bảng V273 + bảng cánh neon). Hướng: cùng chất neon trong mờ với cánh bung, cùng họ dáng với cánh từng tàu, đọc rõ ở cỡ nhỏ; vẫn trắng/xám để tô màu theo bậc.
- 14/11 10:22 · GPT vẽ thử tàu 7 kiểu vệt chém kiếm khí (khung 1254, thân vẽ lại lệch: tỉ lệ 0,93, lệch 16/-61 px; cánh tràn mép ảnh). Claude căn lại lớp năng lượng theo thân game, thu 0,86 → V283 ghép thử. Bản Gemini cũ lưu ở V283_gpt_tau7 (tau7_fx_kiem*).
- 14/11 10:46 · GPT lần 2 tàu 7 (dày, sáng hơn, đủ phần sau thân; vẫn khung 1254, thân lệch 0,94/13/-52 → Claude căn lại, thu 0,908). Chủ dự án: "đẹp đấy, nhờ gpt rà lại, hoàn thiện lại toàn bộ lun" → GPT làm tiếp các tàu còn lại theo kiểu vệt sáng; Claude tự căn khung nên GPT không cần đúng 1024.
- 14/11 11:04 · GPT tàu 9 quạt radar lớn (khung 1254, thân lệch nhẹ 0,99/2/10) → V286 ghép thử bằng công cụ mới claude_tools/bung_gpt.py (tự căn thân + thu bề ngang). Chủ dự án: "làm tổng thể toàn bộ tàu 1 lượt đi rồi duyệt" → GPT làm 5 tàu còn lại (5, 10, 6, 3, 11) một lượt.
- 14/11 11:20 · GPT gửi 5 tàu (5, 10, 6, 3, 11) kiểu vệt sáng. Trong game: GPT 5, 10, 3 nhỏ và yếu hơn bản Gemini → giữ Gemini; tàu 6 (bóng ma nhiễu số) và 11 (hư không xoáy, lệch trái phải) ghép thử bản GPT. Chủ dự án: "gpt có thể tham khảo thiết kế của gemini đang làm và cải tiến thêm, vì gemini làm cũng khá đẹp rồi" → gói GUI_GPT_V288_NANG_CAP_BAN_GEMINI.zip.
- 14/11 11:52 · GPT nâng cấp 5 tàu (5, 10, 6, 3, 11) dựa bản Gemini → V289 ghép thử cả 5. Chủ dự án: "đẹp hơn hẳn, có thể căn cứ trên tùy hình dáng tàu mà thiết kế. Không nhất thiết là cánh...". Tàu 6 lấn vùng trước mũi 21%.
- 14/11 12:16 · Chủ dự án: hướng "căn cứ hình dáng tàu, không nhất thiết là cánh" áp dụng **cho toàn bộ 13 tàu**, "thấy ý tưởng nào hay, phù hợp là đề xuất & thiết kế" → GPT đề xuất + vẽ cả 13; bản hiện tại trong bản thử giữ làm dự phòng.
- 14/11 12:40 · GPT V290 13 tàu theo hình dáng thân. Chủ dự án chê 1, 2, 4, 8 → giữ bản cũ. Ghép thử V290 cho 3, 5, 10 (xóa 3 tia rủ xuống), 11, 12, 13; bản trước lưu src/ship118_cho/V290_bung_cu. Chờ chủ dự án chọn từng tàu.
- 14/11 13:05 · Chủ dự án chốt: tàu 3 giữ bản V289; tàu 5, 10, 11, 12, 13 lấy V290; tàu 1, 2, 4, 7, 8, 9 giữ bản đang dùng. Còn chưa ưng: 1, 2, 4, 8; tàu 6 cần hạ phần lấn trước mũi.
- 14/11 13:33 · GPT sửa 5 tàu (1, 2, 4, 6, 8) → V292 ghép thử cả 5 (bản trước ở V292_bung_cu). Chờ chủ dự án chọn.
- 14/11 13:56 · Chủ dự án chốt: tàu 2, 4 lấy bản GPT sửa (V292); 1, 6, 8 giữ bản trước. **Cánh bung 13 tàu đã chốt xong.**
- 14/11 15:xx · V299 ghép thử đạn tàu 1 theo tranh Gemini: tô màu theo bậc (Tím cam #ff9a3d, Tím+ hồng lõi trắng), quầng + đuôi + lõi trắng, phượng hoàng lúc Bạo Tẩu, nổ cánh hoa lửa (cung đứt đoạn) khi trúng. Chỉ đổi hình ảnh, sát thương giữ nguyên. Tắt: window.DAN299=false.
- 14/11 15:11 · Chủ dự án: phóng to đạn thường (~30%), hạ sáng cột Bạo Tẩu → V300: đạn tàu 1 L 46→60; đạn BT bớt quầng; cột BEAM233 tàu 1 ×0,35 (BEAMDIM300).
- 14/11 16:06 · Chủ dự án duyệt toàn bộ đề xuất rà soát V301: chỉ giữ ảnh bản đã chốt trong ship118_cho; xóa 12 thư mục thân cũ; gỡ 26 ảnh lớp cũ tàu 7/9/10/8 + lớp đè giáp tàu 4 (đã chụp so: tàu 7 bớt đuôi lửa tím cũ, tàu 10 bớt 3 drone cũ chồng hình, tàu 8/9 không đổi); RAMP mỗi tàu một dòng; tests cũ vào luu_tru, thêm t209_on_dinh; build mặc định 1 bản (BAN_THU=1 khi cần bản thử). Lịch sử git giữ nguyên.
- 14/11 16:38 · V302 đạn mới 12 tàu còn lại theo tranh Gemini (tô màu bậc, 3 lớp sáng, tàu 2 laser cột rộng có gợn, tàu 9 mũi tên HUD vẽ bằng mã, mỗi tàu một kiểu trúng đích); cột Bạo Tẩu hạ sáng mọi tàu. Chưa đổi cơ chế / sát thương.
- 14/11 · V303 cơ chế đạn thật (src/co303.js, tắt: window.CO303=false; hệ số Co303.HS): tàu 3 khối băng vỡ 2 mảnh (mảnh 35 %, khối ×0,76); tàu 4 vuốt lượn sóng đan chéo (×1,1); tàu 9 1/3 đạn đuổi mục tiêu; tàu 12 mục tiêu trúng khựng 0,15 s (×1,2); tàu 11 bay xoắn đã thử (−32 %) → bỏ. Đo tests/do_st.py, 3 lần × 40 s mỗi cấu hình, nhiễu ±15–30 %. Kết quả cuối: tàu 3 +2 %, tàu 9 −1 %, tàu 12 −7 %, tàu 4 khoảng −20…+10 % (nhiễu rất lớn). Đạn mới chỉ áp cho đạn của chiến cơ đang bay (đạn tàu khác/hỗ trợ giữ hình cũ). Phóng to đạn tàu 3, 4, 7; tàu 10 Bạo Tẩu bớt quầng.
- 15/11 · V304 hình đạn trang bị (src/gearvk304.js, tắt: window.GEARVK304=false): 13 tên lửa + 3 vũ khí phụ (Nguyệt Nhận, Quang Thương, Đồng Hồ Cát) dùng tranh Gemini, tô màu riêng của món; tên lửa vẽ dài 58/70 px (cũ 48/58, ngang 18/22 px), vũ khí phụ 40/52 px, có quầng màu. Chỉ đổi hình, không đổi đường bay / sát thương. Khi đang lắp SSS giữ hình SSS. 10 vũ khí phụ còn lại giữ hình cũ.
- 15/11 · V304 tàu 4 cân lại trên bài bia cố định: hệ số 1,25 → −8 % so với không cơ chế (bật 1349/1292, tắt 1417/1462); thử 1,36 không khá hơn (1369/1223) → đường lượn sóng làm hụt bia, tăng hệ số không bù được. Giữ 1,25, chờ chủ dự án chọn.

## Nhật ký quyết định 15/11/2026 (giao diện neon V306 + tính năng)
- Giao diện: hệ neon LED (viền LED mảnh trên kính tối). Bảng màu theo vai trò: cyan #38D6FF chủ đạo/được chọn; vàng #FFC83C hành động chính duy nhất mỗi màn; xanh #2D7DFF phụ; đỏ cam #FF5A2A nguy hiểm/boss; lục #4DE38A thành công; tím #B46BFF bậc cao; xám #7C8DA3 khóa. Tài sản ở `src/ui306n/`, CSS ở `src/ui306.css` (nhúng bởi `_ui306css` trong build). Gemini + GPT vẽ; ảnh nền đen → tách alpha.
- Bẫy CSS: luật cũ dùng nhiều id và chuỗi `:not(#_u79)` ×20 → ghi đè cần lặp id hoặc ≥26 lớp `:not`.
- Cảnh báo boss (dải đỏ ~2,3 s, chỉ boss): chủ dự án duyệt ngoại lệ luật "không chữ trong trận" riêng cho boss (V306l).
- Âm giao diện: Kenney "Interface Sounds" CC0, 7 âm, tôn trọng công tắc `sound` (giấy phép ở `docs_claude/giay_phep/`).
- Nhân đôi hợp kim (màn kết quả chiến dịch thắng): trả thể lực, giới hạn lượt/ngày, chỉ nhân hợp kim nhặt trong chuyến bay. Số chốt theo Gemini rà soát: 4 thể lực, 3 lượt/ngày, trần +1.500/lần, chỉ chiến dịch (không Phó bản/Vô tận), mở sau khi qua ải 5; không nhân vật liệu/kim cương. Chủ dự án đồng ý cơ chế (không quảng cáo).
- Gemini xếp việc nên làm trước: (1) độ rõ đạn trong phong cách neon + tùy chọn thị giác/trợ năng + chấm lõi hitbox; (2) nhiệm vụ ngày/tuần; (3) tiếp viện khi thua liên tiếp (khóa sao 3). Chưa làm — chờ chủ dự án chọn.
