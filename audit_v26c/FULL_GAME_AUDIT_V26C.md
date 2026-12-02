# TỔNG KIỂM KÊ TOÀN DIỆN · V2.6-C (bản dựng 85444e8, `Phi_Doi_Sao_Bang_V74_mau.html` 95,05 MB)

Ngày 02/12/2026. Chỉ kiểm kê: **không sửa logic game, không chạy lại `build74_mau.py`, không dựng APK.**
Mọi phép đo chạy trên bản dựng đã chốt, bằng Playwright (Chromium headless, máy 2 nhân **không GPU**) với tài khoản quản trị (đủ 14 chiến cơ, 8 Chiến Thần +10, 24 SSS).

Quy ước nhãn trong báo cáo:
- **[ĐO]** = số đo được bằng script (script nằm trong `audit_v26c/tools/`).
- **[MẮT]** = nhận xét khi nhìn ảnh chụp.
- **[MÃ]** = đọc trực tiếp từ mã trong bản dựng.
- **[ĐỀ XUẤT]** = chỉ là gợi ý cho Bản vẽ Tổng, chưa làm gì.

## 0. Tệp trong thư mục này

| Tệp | Nội dung |
|---|---|
| `AUDIT_UI_1..6.jpg` | 65 màn / popup ở 390×844 (DPR 2). Mỗi ô ghi tên màn + mô-đun phụ trách (script id). |
| `AUDIT_ART_1..5.jpg` | 14 chiến cơ · 8 Chiến Thần (chiến cơ 3 mốc + robot tĩnh + MechaRig2D) · 8 Bộ trang bị (thường + SSS) · 11 boss · nền 10 chương + parallax. |
| `AUDIT_BATTLE_1.jpg` | Ảnh trận 390×844: đợt thường, Bạo Tẩu chiến cơ, boss vào (cảnh báo + thanh máu), Chiến Thần robot đánh boss. |
| `AUDIT_VFX_1.jpg` | Cận cảnh: lõi LED / động cơ / khớp cánh, biến hình MechaRig2D 0,15 / 0,35 / 0,72 s, cánh Bạo Tẩu, chớp nòng + laser + tia lửa trúng giáp boss. |
| `AUDIT_BULLETS_GAMEPLAY.jpg` | 8 Bộ × (Thường / Chiến Thần Bạo Tẩu) trên nền tối, có đạn địch, kèm số đo độ chói. |
| `tools/` | Script chụp / đo dùng cho báo cáo: `cap_ui26c` `cap_art26c` `cap_tran26c` `do_boss26c` `do_ve26c` `cap_dung26c` `dem_boc26c` `dem_hinh26c` `do_sang26c` `ghep26c`. |
| `data/` | Số liệu thô JSON: `ui.json` `ve.json` `boc.json` `hinh.json` `sang.json` `dung.json` `boss.json` `blk.json`. |


## TÓM TẮT · 10 ĐIỂM LỆCH LỚN NHẤT (xếp theo ảnh hưởng)

1. **Bọc chồng bọc** [ĐO / MÃ]: `SuperGame.drawShip` 60 · `VisualFX.draw` 43 · `kill` 19 · `Combat.factor` 16 · `Combat.stats` 12. Riêng `VisualFX.draw` có **26 / 43 lớp không vẽ gì** trong 3 cảnh đo. Lực chiến và sát thương phụ thuộc thứ tự nạp script.
2. **Kinh tế trận ngược chiều** [MÃ]: v66 nén sát thương mũ −0,6 khi CP > 1,5× yêu cầu, trong khi bal787 ×1,25 khi CP ≥ 1,15×. Mọi thưởng % (Bộ, Trang phục, Bách khoa, Ép Xung) đều bị nén.
3. **Boss vào ải: 8,2 s đồng hồ trận không gây được sát thương** [ĐO] (3 s cảnh báo + 5,2 s bay vào, luật "tạm ngừng khai hỏa").
4. **Mật độ / độ chói đạn chênh lớn giữa tàu và Bộ** [ĐO]:
   - viên đạn chính / giây: tàu 5 **107** · tàu 1 62 · tàu 14 **24**;
   - Bộ 3 Thường L ≥ 200 = 15,6 % màn, Bộ 8 Thường 3,2 %;
   - cột CT3 nuốt đạn địch đỏ.
5. **Ảnh các đời chồng nhau** [ĐO]: 70,9 / 88,6 MB ảnh không thấy dùng trong 1 phiên. 21 khối 0 dùng (14 MB). Gỡ chắc chắn được ~9–10 MB: tier69 · art86 · aura307 · wing309 · rw23 · ship83 · hop309 · OFFLINE_ASSETS V32.
6. **Điều hướng 3 tầng trùng nhau** [MẮT]: cột nút Sảnh + #hdr9 + trang "Quà" Nav74. Tiến bậc 4 cửa, Skin 3 hệ, Bách khoa / Vòng quay 2 cửa.
7. **Trang bị 2 phong cách icon + giáp không tiến hóa theo bậc** [MẮT]. Tên lửa Bộ 8 mảnh 39–45 px. CT8 chiến cơ 3 mốc gần như giống nhau. Tàu 14 nhỏ hơn 13 tàu kia.
8. **Hai hệ nền** [ĐO]: NEN194 10 chương (chỉ 9 / 39 ảnh được dùng; lớp giữa / gần gần trống) và PKC26 parallax 6 vùng.
9. **Graze chưa bỏ hết** [MÃ]: vẫn cộng điểm / nạp, còn trong mô tả phi công, nội tại Bộ 1, c76 → cần chốt phạm vi.
10. **Hitbox hiển thị (chấm 2,3 px) nhỏ hơn va chạm thật** (r_đạn + 4,5 px) [MÃ]. 13+ loại tiền, ◈ là chỗ tiêu của gần mọi hệ [MÃ].

Không có lỗi JS nào trong 65 màn đã chụp [ĐO].

---

## PHẦN A · MÀN HÌNH & TÍNH NĂNG

### A1. Bảng 65 màn đã chụp

Ký hiệu trạng thái:
- ✅ chạy đủ.
- ⚠ sơ sài, trạng thái lạ hoặc khó đọc.
- ♻ trùng chức năng với màn khác.
- ☠ chết hoặc ẩn: mã còn, người chơi không tới được.

| # | Màn | Mô-đun chính | TT | Ghi chú [MẮT]/[MÃ] |
|---|---|---|---|---|
| 1 | Sảnh chính | lob222, l9b309 (#hdr9, .ck9), lb68, b11307, hangar-v41 | ✅⚠ | Cột trái có 7 nút tròn (Nhiệm vụ · Phúc lợi · Bộ sưu tập · Bách khoa · Tuần tra · Thám hiểm · Thẻ Kỳ Cựu); cột phải có Cửa hàng + BỘ 1–3 + LƯU. Ở các trang khác thì #hdr9 lại có SẢNH · NHIỆM VỤ · PHÚC LỢI · BỘ SƯU TẬP · CỬA HÀNG → **cùng một lối vào xuất hiện ở 2 chỗ**. Dải "ĐẾ VƯƠNG HƯ KHÔNG +3% sát thương…" chạy ngang đè lên cột nút. |
| 2 | Sảnh · bấm CHIẾN ĐẤU | q10309 (QOL10) | ♻ | Mở thẳng Bản đồ. Bảng `#cd9` của l9b309 chỉ còn khi `QOL10=false` → ☠. |
| 3 | Tiếp tế Vô Tận | l11309 EP11 | ✅ | |
| 4–5 | Bản đồ Thường / Anh Hùng | fix22, map222, q10309 cs10, l11309 | ✅ | |
| 6 | Thẻ chọn ải | cs10p, l12309 | ✅ | |
| 7 | Càn quét nhanh | q10309 | ✅ | |
| 8 | Kho đồ | l9b309 stg9, kho307, v26a, v2142 | ✅⚠ | Thanh trên lặp lại 5 nút của #hdr9. Dải Bộ + dòng "PHẨM CHẤT" + 5 lối tắt + 4 ô + 4 nút đáy → 7 tầng thông tin trên 844 px. |
| 9–12 | Chọn Chiến cơ / Giáp / Tên lửa / Tàu con | v2142 Pick42 | ✅ | KHỚP BỘ ghim đầu, LỰC CHIẾN thật. Ô chiến cơ có tab TẤT CẢ · CHIẾN THẦN · THƯỜNG; 3 ô trang bị **không có tab lọc** → không nhất quán. |
| 13 | Bảng trọn Bộ | v26a.panel | ✅ | |
| 14–19 | Túi đồ: Tất cả / Chiến cơ / Giáp / Tên lửa / Tàu con / Khớp Bộ | kho307, u2v23 | ✅ | |
| 20 | Túi · Tài nguyên | kho307 | ✅ | |
| 21–22 | Cải tạo (Hợp thành / Tách) | kho307 | ✅⚠ | Hợp thành ở save quản trị báo "Không còn món Trắng" → màn trống. |
| 23–25 | Cường hóa · Nâng cấp / Tiến bậc / Ép Xung | nc307, oc17, evo82 | ✅ | |
| 26 | Kho bản sao | evo82 | ♻ | Một lối tiến bậc nữa, song song nc307 (trong mã còn adv70). |
| 27 | Trang phục | l8309 | ✅♻ | Mở được từ 3 chỗ: Kho (nút TRANG PHỤC) · Bộ sưu tập · Tủ skin cũ (skin69). |
| 28–29 | Đá khảm / Đá Nội Tại | stone71, nt16 | ✅ | |
| 30 | Xưởng Hợp Thể | v197, hop309, rig25, sss307 | ✅ | |
| 31 | Xưởng SSS | gear45 | ✅⚠ | Giáp SSS hiện ảnh `_icon1` thời V44; tên lửa / tàu con SSS đã có ảnh theo mốc (Evo21). |
| 32–33 | VKTT / Mô-đun | ult72, vk24, u4v23, chip72 | ⚠ | Save quản trị chưa chọn VKTT đầu tiên → chỉ chụp được màn "CHỌN VŨ KHÍ ĐẦU TIÊN"; Mô-đun không tới được trong lượt chụp này. |
| 34–36 | Phi công / Cây tiềm năng / Lõi | pilot67, l11309, core307 | ✅⚠ | Mô tả bị động phi công vẫn có "+15% nạp Graze" (xem B8). |
| 37–38 | Nhiệm vụ Ngày / Tuần | q77 | ✅ | |
| 39 | Chiến Lệnh | s77, l11309 | ✅ | |
| 40 | Phúc lợi · Điểm danh | l14309 | ✅ | |
| 41 | Quà (trang Nav74) | nav74 gifts | ♻ | Là **trang trung tâm thứ 3** liệt kê lại Quà 7 ngày · Đồ giám · Mùa giải · Nhiệm vụ · Điểm danh · Thành tựu · Thẻ tháng · Thể lực — đều đã có ở #hdr9 / thanh tab. Lần chụp đầu, bấm tab "1" của Phúc lợi bật popup "CHÚC MỪNG NHẬN ĐƯỢC" (nhận luôn quà) — tab không có nhãn rõ. |
| 42 | Quỹ Tiến Trình | q10309 | ✅ | |
| 43 | Thành tựu | l14309 | ✅ | |
| 44 | Bộ sưu tập · Trang phục | l9309 hub | ♻ | Giống hệt màn 27. |
| 45 | Cốt truyện | story80 | ⚠ | Quản trị đã qua ải 200 mà nhật ký cốt truyện ghi "Chưa mở" ở mọi chương → mở khóa theo lượt xem thoại, không theo tiến độ. |
| 46 | Bách khoa | l7309 CODEX7 | ✅♻ | Lối vào ở Sảnh và trong thanh tab Cửa hàng. |
| 47–49 | Cửa hàng: Mở rương / Vòng quay / Chợ Đen | l9309 hub, chest74, trade67 | ✅⚠ | Thanh tab nhớ tab cũ (bấm CỬA HÀNG có lúc vào thẳng Vòng quay). Toast "HƯỚNG DẪN · Vòng quay" đè lên đầu trang Rương. |
| 50 | Tiệm Skin | skin69 | ♻ | Song song Trang phục 4 hạng (l8309). |
| 51 | Tiệm Danh Dự | v77 | ✅ | |
| 52–58 | Tháp Boss · Thử thách · Viễn chinh · Khe Nứt · Phó bản Vật liệu · Phó bản · Thám hiểm | meta40, nav74, rift307, hop309, dungeons, u3v23 | ✅ | Trang Thử thách có 12 thẻ chế độ. |
| 59–60 | Cài đặt · HỆ THỐNG / Hình ảnh & Âm thanh | set307, gfx66, l6309, opt15 | ✅ | |
| 61 | Trong trận · đợt thường | lõi + hud26b | ✅ | |
| 62 | Tạm dừng | l12309 .pz12 | ✅ | |
| 63 | Chiến thắng | pkb25, kq307, end22 | ✅ | |
| 64 | Hồi sinh | revive393 | ✅ | |
| 65 | Thất bại | p25 FAIL25 | ✅ | |

### A2. Trùng lặp lối vào [MẮT+MÃ]

1. **Ba tầng điều hướng chồng nhau:** nút tròn cột trái Sảnh · #hdr9 trên đầu trang · trang "Quà" của Nav74. Nhiệm vụ, Phúc lợi, Bộ sưu tập và Cửa hàng mỗi cái có ≥ 2 lối vào.
2. **Tiến bậc có 4 cửa:** nc307 tab TIẾN BẬC, nút TIẾN BẬC trong Túi, Evo82 (Kho bản sao), adv70 (mã cũ, vẫn gọi được).
3. **Skin có 3 hệ:** Trang phục 4 hạng (l8309), Tủ skin màu thân (skin69), Tiệm Skin (trade67).
4. **Bách khoa** có 2 lối vào; **Vòng quay** có 2 lối vào (thanh tab Cửa hàng + `Nav74.F.wheel`).
5. **Bộ:** giao diện cũ "Cộng hưởng bộ 3 món" của meta-v407 (T3.5) vẫn còn trong mã, song song Hệ Bộ 4 món V2.6. Dòng "PHẨM CHẤT: Bộ hoàn tím" ở Kho là một loại "bộ" thứ ba (cộng hưởng phẩm chất).

### A3. Màn / phần tử chết hoặc ẩn [MÃ]

- **Phần tử bị ẩn nhưng mã vẫn chạy hoặc vẫn tải:**
  - `#nav74` (5 tab đáy, ẩn từ L9B) và skin B10 của nó;
  - `cot307` (hàng ô sảnh, ẩn bởi UX9);
  - `sanh307` (SVG sảnh, ẩn dưới b11307);
  - `.h1-res` `.c9r` `.h1-power` `.ho212` (hologram holo212) `.lb68-ship` — l9b309 ẩn bằng CSS;
  - `#cd9`: chỉ hiện khi `QOL10=false`;
  - `.n74pat` (nút Tuần tra trên bản đồ, ẩn).
- **Mã thời V40–V78 còn nạp:** core-v407, ui-v407, meta-v407, armor69, play-v63, fair76, fest78, bk78… Nhiều mô-đun trong số này vẫn gắn lớp bọc `VisualFX.draw` nhưng **0 lệnh vẽ** trong 3 cảnh đo (xem C4).
- **Cờ bật / tắt:** đếm được **500** tên cờ dạng `window.X===false`. Mỗi cờ là một nhánh mã; hầu hết là mã cũ giữ để quay lại.
- **Quy mô:**
  - 395 khối `<script>` + 99 khối `<style>`; 40 khối không có id;
  - 284 lời gọi `setInterval`, 73 `requestAnimationFrame`, 44 `MutationObserver`;
  - 123 khóa `saobang-*` trong localStorage.


### A4. Tranh & trận — nhận xét theo ảnh ART / BATTLE / VFX / BULLETS [MẮT, có số đo khi ghi rõ]

**Chiến cơ (ART_1)**
- 14 chiến cơ đủ 4 bậc + Bạo Tẩu, cùng dáng ở mọi bậc (đúng thiết kế V309 L3).
- **Tàu 14 Lôi Ưng lệch cỡ:** Thường / Lam / Tím / Tím-Bạo Tẩu nhỏ hơn rõ so với 13 tàu kia. Ô SS lại to hơn ô Tím-Bạo Tẩu.
- Tàu 2 Lam ≈ Tím (khác bậc khó thấy).

**Chiến Thần (ART_2)**
- Chiến cơ 3 mốc + robot tĩnh + MechaRig2D khớp nhau về màu.
- **CT8 chiến cơ 3 mốc gần như giống hệt nhau** (f1 / f2 / f3 chỉ khác chi tiết nhỏ), trong khi CT1–CT7 khác mốc rõ.
- Rig +0 và +10 chỉ khác ở lớp hiệu ứng.

**Trang bị (ART_3)**
- **Hai phong cách icon trong cùng một Bộ:** giáp là huy hiệu tròn / khối, nền đặc (`*_icon` thời V44), còn tên lửa / tàu con là sprite đứng, nền trong (EVO21 `tl_` / `wg_`).
- **Giáp không có ảnh theo bậc / mốc:** cả 8 giáp SSS dùng `_icon1`; EVO21 chỉ có tên lửa / tàu con.
- **Bộ 8 tên lửa rất mảnh** (45×192 / 39×192 px, các bộ khác 108–248 px bề ngang) → trong trận trông yếu.
- Bộ 6 / 7 / 8 chỉ có 1 món mẹ cho vài loại (SSS tự thức tỉnh) → hàng ô ngắn hơn, bố cục Bảng Bộ không đều.

**Boss (ART_4)**
- 10 boss × 3 pha + chân dung đủ.
- Pha 1 → 2 gần như giống hệt; pha 3 thường chỉ đổi lõi.
- Trong trận, boss do rig25 vẽ từ mảnh cắt, nên tranh pha nguyên khung chủ yếu dùng ở chân dung / Bách khoa.

**Nền (ART_5)** — **hai hệ nền song song:**
- NEN194 (10 chương × xa / giữa / gần): lớp giữa / gần chương 2–10 gần như trống, chương 9–10 lớp xa gần đen.
- PKC26 parallax (Thung Lũng · Dung Nham · Băng · Quỹ Đạo · Thành Trên Mây · mây) mới là nền nhìn thấy trong trận.
- [ĐO] Chỉ 9 / 39 ảnh NEN194 được dùng trong phiên.

**Trận (BATTLE / BULLETS)**
- Tàu 1 Tím+ bắn quạt lông vũ phủ gần kín màn (đợt thường, ảnh BATTLE ô 1). Quái và đạn địch khó thấy.
- Bộ 3 Thường (tàu 8 Phần Thiên) [ĐO]: **15,6 % điểm ảnh L ≥ 200, 4,4 % trắng cháy**, cao nhất trong 16 ảnh.
- Bộ 8 Thường (tàu 14) [ĐO]: L ≥ 200 3,2 %, đạn thưa, mảnh → **yếu nhất**.
- Bảng số đo đầy đủ ở `data/sang.json` và trên từng ô ảnh BULLETS.
- Robot CT3: cột năng lượng vàng trắng cháy, đạn địch đỏ đi qua thì biến mất. CT8: quạt cyan rộng gần nửa màn.

**Biến hình (VFX)**
- t≈0,15–0,35 s: pháp trận + chớp trắng che gần hết robot.
- t≈0,72 s: khóa khớp nhìn rõ.
- CT6: vòm lửa + 2 cung đỏ to, đọc được.

---

## PHẦN B · CHIẾN ĐẤU & KINH TẾ

### B1. Công thức Lực chiến [MÃ]

Hàm gốc `Combat.stats()` (khối không id, sau VisualFX):

```
attack = (12·factor(khung)·levelFactor·rate(khung)·(CT?1,25:1) + Σ phụ(sát thương·số viên/khoảng cách)) · 0,81
hp     = (máu tàu + máu đồ) · 0,9
armor  = (khiên tối đa + 4 + (CT?2) + (cấp−1)·k·0,015 + cường hóa·0,3)·factor(khung) − 4) · 0,9
CP     = round(attack·24 + hp·55 + armor·65)
```

- `Combat.stats` bị bọc lại **12 lần**: pilot67, adv69, stone71, ult72, chip72, ux90, v114, codex77, l7309, l8309, v22, v26a.
- `Combat.factor` (hệ số sát thương lúc chơi) bị bọc **16 lần**.

Hệ quả: CP hiện ra là kết quả nhân / cộng nối tiếp qua 12 lớp. Không có một bảng tổng nào cho biết thứ tự cộng.

### B2. Sát thương thật trong trận [MÃ]

- Đạn chính × `Combat.factor()` (16 lớp).
- **Hai hệ số chồng chéo trong Chiến dịch:**
  - `v66 comp`: khi CP / yêu cầu ải > 1,5 thì sát thương × (CP / (1,5·yêu cầu))^−0,6, tức **nén** sát thương khi quá mạnh;
  - `bal787 overpower`: khi CP ≥ 1,15·yêu cầu thì **×1,25**.

  Hai luật đẩy ngược chiều nhau trong cùng dải 1,15–1,5×. Mọi thưởng % (Bộ, Trang phục, Bách khoa, OC…) bị v66 nén theo mũ −0,6.
- Yêu cầu ải: 1–60 theo `reqOld`; 60–100 nội suy lên 3.600; 100–200 theo bảng REQ90 (5.100 / 8.200 / 9.600 / 12.800 / 14.800).
- **[ĐO]** Robot Chiến Thần +10 của tài khoản quản trị hạ boss ải 40 trong ≈ 1,6 s sau khi biến hình (4/8 Bộ CT ra màn CHIẾN THẮNG ngay ở lượt chụp đầu). Đây là tài khoản tối đa nên **không phải kết luận cân bằng**; chỉ cho thấy robot dồn sát thương theo từng đợt, rất lớn.

### B3. Thứ tự vẽ (Z-order) [MÃ]

Thứ tự trong `draw()` gốc:

1. nền → sao → trang trí chương
2. khiên → trang bị → đạn ta
3. quái → boss → `VisualFX.draw` (43 lớp bọc)
4. vật phẩm → **tàu người chơi** → vòng / chớp / Bloom
5. laser boss → **đạn địch** (`Render27.projectile` + Threat30 + PlayerFXB.hostile)
6. **chấm hitbox** (`Render27.core`) → `FX40.over` → `Combat26.drawHUD`

Kết luận:
- ✅ Đạn địch được vẽ **trên** đạn ta, VFX, tàu và hào quang.
- Chỉ chấm hitbox, FX40.over và chữ HUD nằm trên đạn địch.
- **Ngoại lệ:** các lớp vẽ bằng DOM / canvas riêng (v24e #v24evo, cut-in, nhãn HTML) nằm trên canvas trận.

**[MẮT]** Dù đạn địch vẽ sau cùng, ở cột năng lượng vàng của CT3 Thái Dương và lửa Bộ 3 thường, chấm đỏ của đạn địch **gần như chìm** trong vùng trắng cháy (ảnh BULLETS). Lý do: nền phía dưới đã bão hòa, viền tối #2B000E của đạn địch quá mảnh.

### B4. Hitbox lõi [MÃ]

- **Đạn thường:** chạm khi khoảng cách đoạn thẳng (đã tính quỹ đạo khung trước) ≤ `r_đạn + 4,5 px`, trừ `HURT77` (0,5 px khi đạt mốc) và `HURT77_78` (1,5 px với P_V1).
- **Laser:** trúng khi |Δx| < nửa bề rộng + 4,5 px.
- **Sượt (Graze):** khi 4,5 + r < d ≤ 24 px thì +50 điểm và nạp Bạo Tẩu (Combat26.graze).
- **Chấm hiển thị:** r 2,3 px trắng (`draw` gốc) + chấm xoay `Render27.core`. Hiển thị (2,3) nhỏ hơn bán kính va chạm thật (4,5 + r_đạn) → người chơi dễ thấy "đạn trượt sát vẫn trúng".

### B5. Kéo chạm [MÃ]

- **Kéo tương đối (delta), không nhảy tới ngón:** `pointerdown` lưu `pointerAnchor {x, y, px, py}`; `move` đặt đích = vị trí tàu ban đầu + (độ dời ngón / bề ngang canvas) × W × `SENS98`; kẹp trong `pilotEdge()`.
- **TOUCH6** (l6309): đặt ngón cách tàu ≤ 80 px thì tàu trượt lên **trên ngón 50 / 70 px** (Cài đặt › Độ lệch ngón tay).
- **Biên đáy:** `pilotBot26 = max(pilotEdge, 92)`.

### B6. Nhịp bắn tên lửa / tàu con

- **[MÃ]** `gearSpec`:
  - Tên lửa: khoảng cách = 2,5 s ÷ (1 + 0,1·rank + 0,0015·cấp + 0,025·cường hóa) ÷ rate(khung); số viên = 2 + rank + ⌊cường hóa / 2⌋; sát thương 3,2·…
  - Tàu con: 1,1 s; số viên = 1 + rank + ⌊e / 2⌋; sát thương 2,35·…
  - Ngoài ra các mô-đun GEAR_FX / gear45 / skill81 / sss_e3 / v26a (tên lửa Bộ săn mỗi 0,6 s ≤ 3 mục tiêu) **cộng thêm luồng riêng**.
- **[ĐO]** Số viên mới mỗi giây đồng hồ trận ở ải 12: xem bảng B6b, lấy từ `data/boss.json`.

**B6b [ĐO]** Viên đạn chính mới sinh mỗi giây đồng hồ trận (ải 12, 6 s, bậc của tài khoản quản trị):

| Chiến cơ | Viên / giây |
|---|---:|
| tàu 1 | 61,9 |
| tàu 5 | **107,1** |
| tàu 14 | **24,0** |

- Chênh lệch **4,5×** số viên. Sát thương mỗi viên đã được bù (DK / CO309), nhưng mật độ hình thì không → tàu 5 phủ kín màn, tàu 14 thưa (xem BULLETS hàng 1: Bộ 3 và Bộ 8).
- Tên lửa / tàu con **không** nằm trong mảng `shots`: GEAR_FX có bể đạn riêng. Phép đo này không đếm được chúng; nhịp của chúng lấy theo công thức ở trên.

### B7. Báo trước đòn boss (telegraph) [MÃ]

| Đòn | Báo trước | Mô-đun |
|---|---|---|
| Laser dọc / xoay | `b.warn` 1,2–1,6 s: vạch đứt cam + tam giác ⚠. 0,75 s cuối: đường ngắm đỏ 1,5 px + 2 vòng radar + bíp. | Bosses28, enemies-v2, v24c LASER24, v24e RAD24E, l6309 BOSS6 |
| 8 mẫu bắn (AIMED_BURST, FAN, RICOCHET, CROSS_NEEDLES, TIMED_BOMB, CLUSTER_SPLIT…) | Chớp tụ nòng 0,32 s | b75 TELE309 + dq309 |
| Mìn hẹn giờ | 1,2 s cuối nháy nhanh dần + vòng đếm ngược | dq309 |
| Boss xuất hiện | Băng đỏ "CẢNH BÁO" 1,2 s + tên boss; "BOSS ĐANG TIẾN VÀO · TẠM NGỪNG KHAI HỎA" tới khi boss vào vị trí (y ≥ 136/150 hoặc `age` > 6 s) | v24e, c76 |
| Lao xuống | không có (boss không có đòn lao) | — |

**[ĐO]** Thời gian "tạm ngừng khai hỏa" khi boss vào: xem B7b. Ở lượt chụp thường, tới ≥ 10 s sau `startBoss()` ảnh vẫn hiện dòng ngừng khai hỏa, vì thoại boss (story80) giữ boss lại.

**B7b [ĐO]** Từ lúc gọi `startBoss()` tới khi boss được tính đã vào vị trí (`entered76`):
- **8,2 s đồng hồ trận** (≈ 10 s thật trên máy đo), gồm ≈ 3 s băng cảnh báo + 5,2 s boss bay vào (`age` 5,2 s, y 149,4).
- Cả lượt có bấm BỎ QUA lẫn không bấm đều ra kết quả như nhau (không có thoại chặn).
- Trong suốt khoảng này đạn ta **không gây sát thương** (luật c76 "tạm ngừng khai hỏa").
- [ĐỀ XUẤT] 8 s không làm gì mỗi boss là dài so với thể loại. Cân nhắc rút còn ~3–4 s, hoặc cho phép bắn quái phụ.

### B8. Mâu thuẫn quy tắc đã chốt [MÃ]

- **Graze:** chủ dự án 01/12 "bỏ hẳn Graze" mới chỉ áp cho **Lôi Hạch Hộ Giáp**. Các chỗ sau vẫn dùng Graze:
  - `Combat26.graze` vẫn cộng điểm + nạp;
  - mô tả phi công "+15% nạp Graze";
  - nội tại Bộ 1 "Bóng ảnh Graze" (`sets_v26.json`);
  - c76 "GRAZE COMBO".

  → cần chủ dự án chốt phạm vi.
- **"Giáp = khiên":** đã sửa phần lớn chữ, nhưng hệ giáp vẫn có 2 chỉ số song song: `armor` trong CP và khiên chặn 1 đòn (Shield78).

### B9. Tiền tệ: nguồn / chỗ tiêu [MÃ, đếm điểm gọi trong mã]

| Tiền | Nguồn chính (mô-đun) | Chỗ tiêu chính | Ghi chú |
|---|---|---|---|
| ◈ Hợp kim | 105 điểm cộng: kết thúc ải, evo82 hoàn, q77, v67, stone71, l11309, u3v23, pilot67, trade67, econ74, bk78, s77… | 51 điểm trừ: stone71, chip72, adv69, ult72, gear44, pilot67, da307 (thay ⬢ ×15), oc17, nt16, hop309, core307… | Tiền chung cho gần mọi hệ → mất vai trò định hướng. ⬢ đã bỏ và quy ra ◈×15. |
| 💎 Kim cương | 22 điểm cộng: v75, u3v23, fest78, event83, codes78, s77, cloud78, oc75, q77, o78, guide74, q10309 (Quỹ, ngoại lệ đã duyệt), l14309 | 10 điểm trừ: trade67, v75, chip72, event83, oc75, s77, o78, u3v23 | Đúng luật khóa (không có nguồn mới ngoài các ngoại lệ đã duyệt). |
| Thể lực | v75 hồi; codes78, q77, s77, x2-306 | ải chiến dịch / Anh Hùng | Khe Nứt, Phó bản vật liệu, Thử thách: 0 thể lực. |
| Đá XP I–IV | xp307 (rơi), q77, s77, l11309, l14309, u3v23, kho307 (hoàn), oc17 (hoàn) | nc307 nâng cấp | |
| VL Lục / Lam / Tím (4 loại) | V70.add: gear44, l11309, oc17, stone71, ach79, event83, chest74, l14309… | Tiến bậc, Ép Xung | |
| M1–M4 Hợp thể | Phó bản Vật liệu Hợp thể, q77 | Tiến bậc robot +1…+10 | |
| Linh kiện A–D + Thẻ EXP VKTT | econ74 (phó bản), s77, rift307, v75 | ult72 | |
| Tinh thể chip, Rương HK | rift307 | chip72 | |
| Tinh Thể Nội Tại | v77 (tiệm danh dự), q77, Anh Hùng, Tháp | nt16 | |
| Lõi Ép Xung / bản sao | evo82, bản sao rơi | oc17 | |
| Mảnh phi công (23 điểm cộng) | pilot67, q77, s77, u3v23, codes78, trade67, v75, v77, fest78, story80, event83, endless81, q10309, l11309, l14309 | pilot67, core307 | |
| Danh dự · Mảnh Sao Cổ · vé quay · tiền sự kiện · mảnh skin | v77 / event83 / wheel / skin69 | tiệm tương ứng | |

**[ĐỀ XUẤT]**
- **13+ loại tiền:** người chơi mới khó biết thiếu gì. Gom thành các nhóm có màu riêng: tiến bậc · cường hóa · hợp thể · VKTT · phi công.
- **◈ đang là chỗ tiêu của gần mọi hệ** → cân nhắc tách hợp kim "cường hóa" và "kinh tế".

---

## PHẦN C · TÀI SẢN & NỢ KỸ THUẬT

### C1. Dung lượng theo nhóm [ĐO, đọc tệp HTML]

Tổng **95,05 MB** = ảnh base64 **88,62 MB** + mã / CSS / phông **6,39 MB**.

> Bản dựng kiểm tra này **chưa** chạy bước nén `opt15` (L15 đo được 73 MB sau nén).

| Nhóm | MB | Ảnh | Khối |
|---|---:|---:|---:|
| Trang bị GEAR44 (icon + đạn + hiệu ứng 3 dạng) | 19,88 | 909 | 1 |
| Thân chiến cơ các đời (ship118, evo53, tier69, ship83, art86, th17, sk121) | 15,57 | 505 | 7 |
| Tiến hóa V2.1 EVO21 (tàu / CT / tên lửa / tàu con theo bậc) | 13,72 | 611 | 4 |
| Giao diện (ui*, tranh307, trade, skin, b9–b11, hud26…) | 9,60 | 487 | 61 |
| Chiến Thần / rig (rig25, SSS_ATLAS, hop309, rw23, wing24, bo8) | 6,24 | 123 | 6 |
| VFX (fx16, fx309, aura307, wing309, tb309, dan307…) | 4,97 | 251 | 10 |
| Boss (boss82, boss78, raid83) | 4,06 | 54 | 3 |
| Nền chương (v194, pkc26) | 3,75 | 47 | 2 |
| VKTT (ult72, vktt307, u4fx) | 3,21 | 111 | 3 |
| Quái (foes-v2 atlas) | 0,89 | 1 | 1 |
| Phông chữ | 0,31 | — | 1 |
| Khác (395 khối nhỏ; gồm `OFFLINE_ASSETS` V32 2,99 MB: atlas Kenney / V25–V28 cũ; `CODEX7_IMG` 0,81 MB) | 12,80 | 365 | 395 |

### C2. Ảnh không thấy dùng trong 1 phiên đo [ĐO, cận dưới]

Phương pháp `cap_dung26c.py`:
- Móc `drawImage` / `createPattern` từ lúc trang bắt đầu tải (tính cả lúc dựng sẵn).
- Quét `<img>` và mọi `background-image` của phần tử đang hiện.
- Phiên đo gồm 23 màn + 8 trận: tàu 1 / 14 / 2 / 10 / 6 / 13, CT8, CT5, boss ải 40 / 95 / 160 / 200, Bạo Tẩu, màn kết quả.

"Không thấy dùng" **không có nghĩa là xóa được ngay**: có ảnh chỉ dùng ở bậc / boss / chế độ khác mà phiên không đi qua.

**Kết quả:** 414 / 3.437 ảnh được dùng ít nhất 1 lần. **70,9 / 88,6 MB không thấy dùng** trong phiên.

Phần lớn số "không dùng" là bình thường. Ví dụ: GEAR44 có 909 ảnh cho 48 món × 3 dạng × nhiều lớp hiệu ứng, mỗi trận chỉ mặc 3 món (39 ảnh được dùng). Tín hiệu đáng tin hơn là **21 khối có 0 / n ảnh được dùng** (14,06 MB). Trong số đó, các khối có lý do rõ ràng để coi là **đời cũ đã bị thay**:

| Khối | Ảnh | MB | Bị thay bởi (theo CLAUDE.md / mã) | Đánh giá |
|---|---:|---:|---|---|
| tier69-art | 40 | 3,01 | skin tiến hóa cũ, SKIN309 đã bỏ | chết (gần chắc) |
| art86-art | 102 | 1,43 | ảnh tiến hóa SSS V86 (evo21 / gear45 thay); 6 khóa thần hóa đã bị TH17 ghi đè | phần lớn chết |
| aura307-js | 5 | 0,94 | cánh Bạo Tẩu V307 → wing309 → v24 WING_CONFIG | chết |
| wing309-img-js | 6 | 0,74 | cánh năng lượng V309 → v24 WING_CONFIG | chết |
| rw23-js | 17 | 0,92 | cánh Chiến Thần V2.2.3 → rig25 / wing24 | không thấy dùng ở CT5 / CT8 +10 |
| ship83-art | 18 | 0,70 | neon thần hóa V83 | không thấy dùng |
| sk121-art | 15 | 0,53 | tranh kỹ năng S / SS V121 | không thấy (chưa kích hoạt kỹ năng S trong phiên) |
| hop309-img-js | 11 | 0,62 | chiến cơ CT mốc +3 / +10 → EVO21 ct*_f2 / f3 | gần chắc thừa |
| ui19-art | 49 | 0,62 | icon UI V19 | chưa rõ |
| raid83, boss78, ch9-assets | 20 | 0,97 | boss / raid sự kiện đời cũ | chỉ chế độ riêng |
| ult72-art, vktt307, vk24 | 100 | 3,01 | — | **chưa kết luận được**: save quản trị chưa chọn VKTT nên phiên không mở VKTT |
| fest103, fr93, set307, hop307, tn307 | — | — | — | màn / sự kiện không ghé trong phiên — không kết luận |

Thêm:
- `OFFLINE_ASSETS` (V32, 2,99 MB, atlas `playerShip1_blue.png`, `enemyRed1..5`, `fighters-v28`…) nằm trong "(không id)": 5 / 77 ảnh của nhóm không id được dùng.
- `boss82-art`: 1 / 40 được dùng → trong trận boss đã do **rig25** vẽ từ mảnh cắt; tranh pha nguyên khung chỉ dùng ở chân dung / Bách khoa.

**[ĐỀ XUẤT]** Trước khi xóa, chạy lại `cap_dung26c.py` với: phiên có VKTT đã chọn, đủ 21 SSS +0 / +3 / +10, kỹ năng S / SS, sự kiện. Sau đó chỉ gỡ các khối vẫn 0 dùng. Ước tính gỡ được **~9–10 MB** chắc chắn (tier69 · art86 · aura307 · wing309 · rw23 · ship83 · hop309 · OFFLINE_ASSETS).

### C3. VFX vẽ bằng hình học vs sprite

**[MÃ] đếm tĩnh toàn bản dựng:**

| Loại lệnh | Số lần |
|---|---:|
| `arc` | 391 |
| `ellipse` | 102 |
| `stroke()` | 580 |
| `fill()` | 385 |
| `createRadialGradient` / `safeGrad` | 166 |
| `createLinearGradient` | 124 |
| `drawImage` | 733 |
| `'lighter'` | 435 |
| `shadowBlur > 0` (đều ngoài trận) | 9 |
| `ctx.filter` | 14 |

Nhiều hình học nhất: tb309 (62), rob309 (55), sss-v40 (54), enemies-v2 (47), superforms-v2 (46), v24 (34), core-v407 (33), skill81 (30), tb307 (29), v121 (28), v24e (28).

**[ĐO] lệnh vẽ THẬT mỗi khung trên canvas trận**, quy về mô-đun qua ngăn xếp (`do_ve26c.py`, 2 s mỗi cảnh):

| Cảnh | drawImage | stroke | arc | fillRect | gradient mới | chữ |
|---|---:|---:|---:|---:|---:|---:|
| CT8 đang chọn · đợt thường + Bạo Tẩu | 717 | 135 | 66 | 101 | 3,0 | 1,3 |
| Chiến cơ · boss ải 40 | 239 | 95 | 17 | 123 | 1,0 | 7,3 |
| CT6 robot · boss ải 40 | 386 | 200 | 51 | 108 | 4,5 | 7,5 |

Mô-đun vẽ hình học nặng nhất mỗi khung:
- **tb309: 80–121 lệnh** (vòng tàu con / khiên / cung);
- enemies-v2: 56 (đạn địch thời V2);
- **hop4309: ≈ 50, kể cả lúc bay chiến cơ** (hào quang Chiến Thần);
- v192: 21; vfx23: 17–19; fx309: 15; l11309: 13; vfx23c: 12; v26a: 11.

Mô-đun vẽ sprite nhiều nhất:
- khối không id của lõi: 358 drawImage / khung lúc Bạo Tẩu (hạt atlas VisualFX);
- fx16: 106; rig25: 87–154; v2142: 38–55; evo-v55: 26–36.

`fillRect` ~100 / khung chủ yếu là **sao nền** của `draw()` gốc: mỗi sao 1 lệnh, vẽ dưới nền PKC26 đục.

### C4. 43 lớp bọc `VisualFX.draw` (thứ tự trong → ngoài) [ĐO]

Danh sách lấy từ ngăn xếp thật, khớp số 43 đã báo ở T41. "Lệnh / khung" là số lệnh vẽ tối đa trong 3 cảnh đo mà khung trong cùng nằm ở mô-đun đó.

| # | Mô-đun | Lệnh / khung | Phân loại |
|---:|---|---:|---|
| 1 | enemies-v2 | 126,9 | VFX trận (đạn / nổ địch) — giữ |
| 2 | enemyfx-v404 | 0 | VFX địch đời V40 (bị lớp sau thay) — **thừa** |
| 3 | core-v407 | 2,2 | slow-mo / cut-in V40.7 — gần thừa |
| 4 | ui-v407 | 0 | buồng lái V40.7 — **thừa** |
| 5 | meta-v407 | 0 | cộng hưởng bộ 3 món cũ — **thừa** |
| 6 | armor69 | 0 | màng giáp (tb309 thay) — **thừa** |
| 7 | gear44 | 0 | SSS V44 (GEAR_FX vẽ chỗ khác) — logic |
| 8 | play-v47 | 11,9 | thanh máu boss trên đầu — HUD |
| 9 | evo-v55 | 35,6 | tiến hóa ngoại hình V55 — VFX, trùng ý với evo21 |
| 10 | play-v63 | 0 | dải thông báo / gợi ý — logic |
| 11 | nc14-js | 0 | sổ FXHOOK26C (gom v66 / v24 / v67 / skin69) — hạ tầng |
| 12 | pilot67 | 0 | kỹ năng phi công — logic |
| 13–14 | trade67 ×2 | 0 | Chợ Đen — **bọc 2 lần, không vẽ** |
| 15 | hud68 | 0 | hàng đợi chữ nổi — logic |
| 16 | stone71 | 0 | đá khảm — logic |
| 17 | ult72 | 0 | VKTT — logic (vẽ chỗ khác) |
| 18 | b75-js | 0 | boss 3 pha — logic |
| 19 | fair76-js | 0 | đệm bom 180 ms — logic |
| 20 | v77-js | 12,3 | huy chương / xếp hạng — HUD |
| 21 | fest78-js | 0 | lễ hội — **thừa trong trận** |
| 22 | bk78-js | 0 | Phá Vây — chỉ chế độ riêng |
| 23 | bal86-js | 11,0 | cân bằng + vẽ phụ |
| 24 | kn147 | 0 | nội tại 12 món — logic |
| 25 | nt148 | 0 | nội tại 21 món — logic |
| 26 | c76-js | 1,0 | boss vào / graze combo — HUD nhỏ |
| 27 | codex77-js | 1,5 | danh hiệu — HUD nhỏ |
| 28 | o78-js | 0 | Boss Vượt Hạn — chỉ chế độ riêng |
| 29 | fx16 | 25,0 | VFX trận — giữ |
| 30 | dan299-js | 0 | đạn V299 (dan307 thay) — gần thừa |
| 31 | l5309-js | 4,2 | vật phẩm / tinh anh / nổ — VFX |
| 32 | l7309-js | 0 | môi trường động — chỉ khi có sự kiện |
| 33 | l8309-js | 0 | vệt trang phục — chỉ khi mặc |
| 34 | evo21-js | 0,3 | nổ trang bị theo bậc — VFX |
| 35 | vfx23-js | 1,9 | VFX đợt 1 — VFX |
| 36 | vfx23b-js | 0 | VFX đợt 2 — gần thừa |
| 37 | vfx23c-js | 0 | khiên tổ ong (vẽ ở drawShip) — gần thừa |
| 38 | v24c-js | 1,0 | Xung Kích / laser — VFX |
| 39 | v24d-js | 11,0 | trang bị & hiệu ứng — VFX |
| 40 | rig25-js | 0 | mảnh cánh boss rơi — chỉ khi phá cánh |
| 41 | v24e-js | 3,0 | hợp thể / cảnh báo — VFX |
| 42 | v26a-js | 46,1 | Bộ: vòng lặp + thanh máu mini — VFX + HUD |
| 43 | fx26b-js | 23,0 | chớp nòng / bóng / hạt tiền cảnh — VFX |

**Tổng: 17 / 43 lớp có vẽ, 26 / 43 lớp = 0 lệnh vẽ** trong 3 cảnh. Mỗi lớp vẫn tốn 1 lời gọi hàm + try / catch mỗi khung.

**[ĐỀ XUẤT]**
- Chuyển 26 lớp "logic" sang sổ `FXHOOK26C` hoặc một bus sự kiện.
- Gỡ hẳn lớp của các mô-đun thừa: enemyfx-v404, ui-v407, meta-v407, armor69, trade67 ×2, fest78, dan299.

### C5. Các hàm lõi khác bị bọc nhiều lớp [MÃ, đếm tĩnh — cận dưới]

| Hàm | Số lớp bọc |
|---|---:|
| `kill` | 19 |
| `Combat.factor` | 16 |
| `damage` (người chơi trúng đòn) | 16 |
| `Feedback31.damage` | 14 |
| `Combat.stats` | 12 |
| `Equipment25.draw` | 10 |
| `damageBoss` | 8 |
| `EnemyFleet.drawEnemy` | 7 |
| `addEnemy`, `Arsenal30.fire` | 6 mỗi hàm |
| `Fighters28.draw`, `shot` | 5 mỗi hàm |
| `SSSGame.draw` | 4 tĩnh; ngăn xếp thật đo T41: 11 |
| `NEN194.draw`, `Equipment25.hit` | 4 mỗi hàm |

`SuperGame.drawShip`: đếm tĩnh chỉ ra 1 vì phần lớn bọc theo cú pháp khác. Ngăn xếp thật đo ở T41 là 60.

### C6. Nợ kỹ thuật chính (xếp theo rủi ro) [ĐỀ XUẤT]

1. **Bọc chồng bọc:**
   - `SuperGame.drawShip` 60 · `VisualFX.draw` 43 · `kill` 19 · `Combat.factor` 16 · `Combat.stats` 12;
   - không có thứ tự tường minh; sửa một lớp dễ làm vỡ lớp khác;
   - lực chiến và sát thương phụ thuộc thứ tự nạp script.
2. **Hai hệ số kinh tế trận ngược chiều** (v66 nén mũ −0,6 vs bal787 ×1,25).
3. **Ảnh các đời chồng lên nhau** (ship118 / evo53 / tier69 / ship83 / art86 / th17 / evo21 / SSS_ATLAS / OFFLINE_ASSETS):
   - cùng một chiến cơ có tới 4–5 bộ tranh;
   - ảnh giáp chưa có bậc theo V2.1 (EVO21 chỉ có tên lửa / tàu con);
   - giáp SSS vẫn dùng ảnh `_icon1` V44.
4. **500 cờ tắt / bật** + mã V40–V78 còn nạp.
5. **284 setInterval:** đã có screenGate, nhưng vẫn là nguồn rò rỉ nếu thêm mô-đun mới.
