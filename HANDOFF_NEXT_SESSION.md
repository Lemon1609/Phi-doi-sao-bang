# HANDOFF_NEXT_SESSION · Phi Đội Sao Băng (bàn giao 01/12/2026 22:2x, giờ VN)

Quy ước: **[ĐÃ XÁC MINH]** = đọc trực tiếp từ git / mã / tệp lúc viết · **[ĐO]** = có số đo trong phiên · **[CHƯA KIỂM]** = chưa chạy kiểm / chưa nhìn được · **[ĐỀ XUẤT]** = chỉ là ý kiến.
Mọi mục trong yêu cầu bàn giao mà Claude không xác minh được đều ghi rõ là CHƯA KIỂM — không suy đoán.

---

## 0. CẬP NHẬT 02/12 06:33 — T40 ĐÃ DUYỆT CHỐT, APK V2.6.0-rc1.48 ĐÃ DỰNG (chủ dự án đang thử máy thật)
- Release `V2.6.0-rc1.48`: https://github.com/Lemon1609/Phi-doi-sao-bang/releases/tag/V2.6.0-rc1.48 (77.034.195 byte, nguồn 8e252be, build-apk-v198 083a42a).
- Việc đầu V2.7: Lôi Cầu 3 vành vàng sáng hơn + vẽ trên cung khiên cyan (chủ dự án 02/12). Nút vàng #bt26 giữ chỉ hiển thị; dòng Kho giữ `Phẩm chất: …`.

## 0b. CẬP NHẬT 02/12 rạng sáng (đọc trước mục 1–8)
- [ĐÃ XÁC MINH] Đã sửa 6 lỗi hiển thị Bộ #8 (tàu con sai hình/tụt đáy, đáy chiến cơ bị cắt, cụm nút + nút vàng góc phải, số ô buff, icon Kho giáp/tên lửa, chữ Kho) — chi tiết dòng "V2.6-B sửa 6 lỗi" trong CLAUDE.md. Dựng sạch đủ, bảng **`docs_claude/T40_v26b_bo8_phong_bao.jpg`** CHỜ DUYỆT. **Chưa dựng APK.**
- [ĐO] t_v26b 21/21 · t_v26a 40/40 · t156 14/14 · t209 20/20 · t_v24d/p25/u4_v23/v24a2/b/c/v22 đạt hết · audit ×3 sạch · tau14 bia TB 748 ≈ tàu 4 755 (giữ DK 1,1) · Bộ #8 4/4 +11,7..+14,5 % (5 lần) · t_v25rig 42/42 · t_v24e 27/27 (1 lần trượt mục khóa khớp 0,72 s do khung đo rơi 0,84 s trên máy chậm, chạy lại đạt).
- Mục 6.8 bên dưới (6 lỗi chủ dự án liệt kê) ĐÃ XỬ LÝ; các mục 6.2–6.7 khác (thang số viên tên lửa, cơ chế riêng Tụ Lôi / giáp xung sét, hoạt cảnh tàu con nhập cánh, Bách khoa…) vẫn CHƯA LÀM.
- Nút vàng góc phải với chiến cơ chưa có kỹ năng S/SS là nút Bạo Tẩu (hiển thị nạp, Bạo Tẩu vẫn tự kích khi đầy) — cần chủ dự án xác nhận có muốn bấm tay hay không.

## 1. Tổng quan dự án & trạng thái Git

- Dự án: game bắn máy bay dọc "Phi Đội Sao Băng" — 1 tệp HTML5 Canvas 2D chạy offline; bản Android = APK đóng gói từ thư mục `www/` (split.py + `claude_tools/ext22.py`) trên nhánh `build-apk-v198`, ký bằng 4 GitHub Actions Secrets (xem CLAUDE.md "Khóa cứng"). Chủ dự án: Bùi Doãn Bình.
- Remote [ĐÃ XÁC MINH `git remote -v`]: `origin https://github.com/Lemon1609/phi-doi-sao-bang` (push có in "repository moved" nhưng vẫn đẩy được).
- Nhánh trên origin [ĐÃ XÁC MINH `git ls-remote`]: `main` 53cabbf · `build-apk-v198` 4b6f8aa (APK V2.5.0-rc1) · `nguon-v212` 0ec531c · `v22-dang-lam` cb902c0 · `v23-ui-meta` 04eeadf · `v24-combat-feel` 5cdac70 · `v25-vfx-rig` 6a01df3 · **`v26-set-synergy` 6aa3965** · `thu-v231-tau8` ae037fc.
- Nhánh đang làm: **`v26-set-synergy`**, commit mới nhất đã push **6aa3965** (= HEAD cục bộ). `git status`: sạch, chỉ còn `opt15_bao.json` chưa theo dõi (tệp báo cáo của bước dựng, KHÔNG commit).
- CI [ĐÃ XÁC MINH `.github/workflows/kiem_tra.yml`]: workflow "Kiểm tra tự động" chỉ chạy khi push `nguon-v212` (dựng + t156 + t209). Workflow ký APK nằm trên nhánh `build-apk-v198` (không có trong nhánh này).
- Mốc (theo CLAUDE.md + git log):
  - V2.4-A/A2/B/C đã duyệt; V2.4-D, VKTT 1 màn, P0 ghi CHỜ DUYỆT trong CLAUDE.md nhưng đã nằm trong APK V2.5.0-rc1.
  - V2.5-Rig v3 (T38c) duyệt chốt; V2.4-E T36/T36b duyệt, T36c chủ dự án duyệt 30/11 kèm yêu cầu dựng APK → **APK V2.5.0-rc1.47 đã dựng** (build-apk-v198 = 4b6f8aa).
  - V2.6-A: T39b **DUYỆT CHỐT 10/10** (chủ dự án 30/11 20:33), commit 9870b3c.
  - **V2.6-B (Bộ #8 Lôi Thần Phong Bạo): ĐANG LÀM**, 3 commit fd5e398 · dfae7bd · 6aa3965. **Bảng T40 CHƯA CÓ** (`docs_claude/T40*` không tồn tại). **Chưa dựng APK** — chủ dự án: chỉ dựng 1 APK tổng hợp đủ 8 Bộ SAU khi duyệt T40.

## 2. Kỷ luật kỹ thuật & quy tắc KHÔNG ĐƯỢC PHÁ

- Hiệu năng: trong trận 0 `ctx.shadowBlur`, 0 `ctx.filter`, 0 `backdrop-filter`, 0 canvas mới (sprite dựng lúc tải / ngoài trận, trong trận chỉ `drawImage`); chế độ NHẸ DPR canvas = 1,00; hiệu ứng diện rộng lòng trong suốt (α lòng ≤ .26–.35 tùy mục). Máy đo của Claude KHÔNG có GPU → số FPS headless (~11–24) không đại diện máy thật; chưa có số ≥ 60 FPS trên điện thoại.
- Gameplay: Chiến Thần + SSS ghép ngoài sảnh (Hợp thể / Xưởng); vào trận bay dạng chiến cơ (`ct*_f`), chỉ biến hình robot MechaRig2D (`src/rig25.js`) khi vào Bạo Tẩu; khóa khớp tay rig 0..6 px màn (T36c, giật giải tích).
- Luật nâng cấp 4 lớp (chủ dự án 30/11): hình · VFX · đạn · kỹ năng theo bậc; mốc CT/SSS +0..+2 / +3..+9 / +10; rig cánh/tay +0 .78/.88 · +3 .90/.94 · +10 1,00 (đã có sẵn trong `rig25.js` WT/AT). Ghi trong CLAUDE.md + đầu `CHUAN_PHONG_CACH_DA_CHOT.md`.
  - [ĐÃ XÁC MINH trong mã] Phần đã tuân: CT8 (giáo 3/4/5, chuỗi 2/3/4, chữ ký trống/tia/tháp theo mốc).
  - [CHƯA LÀM] Thang số viên tên lửa thường 2→3→4 / SSS 3→4→5 cho các món cũ: chưa cài; hiện các món chỉ đổi hình/VFX theo bậc (evo21).
- Bộ 4/4 phải hơn lắp lẫn cùng bậc +12..+16 % (đo `tests/do_bo26.py`, tỉ lệ tất định trong 1 lần chạy, Math.random mulberry32 `SEED` 2611). Đạn tàu con nguồn riêng `weaponSource:'pod'`. HUD 1 dải kim loại (`hud26b`).
- Khóa cứng khác: không tiền thật, không nguồn kim cương mới, không đổi tên khóa `saobang-*`, tăng số đạn giữ tổng sát thương, chỉ xuất bản khi có câu "duyệt xuất bản", không commit / in khóa ký.

## 3. Bản đồ mã nguồn (src/ → nhúng vào HTML bằng `build74_mau.py`)

- Dựng: `build74_mau.py` → `Phi_Doi_Sao_Bang_V74_mau.html` (+ `_THU.html` khi `BAN_THU=1`); gọi lần lượt `v24_rep.apply_build`, `v26_rep.apply_build`, **`v26b_rep.apply_html`** (V2.6-B), rồi `opt15_assets.py`.
- Vòng trận / đạn: `dan307.js` (đạn chính theo tàu, CFG/DK), `co309.js` (cơ chế đạn 13+1 tàu), `Arsenal30` trong HTML gốc (tau14 nhánh `id===13` thêm qua v26b_rep).
- Robot: `rig25.js` (MechaRig2D, `RIG25API`, nay có `img()`), `src/rig25/mecha_rigs.json` (ct "1".."8", boss), `rob309.js` (đạn / tuyệt kỹ robot), `hop309.js` (atlas Chiến Thần theo mốc), `v24e.js` (Hợp Thể, chữ ký), `rw23.js` + `v24.js` (cánh).
- Hệ Bộ: `src/sets_v26.json` (8 bộ; APK ra `www/data/sets_v26.json` qua ext22), `v26a.js` (`V26A`: thưởng, vòng lặp đánh dấu → nổ tàu con → tên lửa săn), `bo8.js` (`BO8API`: icon Bộ #8, Lôi Cầu, cánh mini tàu con, chữ ký CT8).
- HUD kim loại: `hud26b.js/.css`, `vfx23c.js` (khiên SH26), `fx26b.js`.
- Kho / Xưởng / Hợp Thể: `l9b309.js`, `a10309.js` (Stage + `V26A.stage`), `gear45.js` (`Gear44`, SSS từ `src/hop_the_e.json`), `sss_e3.js` (cơ chế SSS; Bộ #8 dùng bí danh `ALI8`), `tb309.js` (đạn/tàu con trang bị, hệ màu `phongbao`), `ui309.js`.
- Skin: `l8309.js` (Trang phục 4 hạng, `RIG25API.prebake` nhuộm cả drone CT4), `skin69.js`.
- Điểm nhạy cảm:
  - `NC14` (14 chiến cơ) / `NCT` (8 Chiến Thần) khai báo trong `<script id="nc14-js">` TRƯỚC mọi script; v26b_rep thay các vòng lặp cố định 13 / atlas `/7` bằng biến này — mã mới phải dùng `NC14` / `(window.NCT||7)`, không viết số cứng.
  - Sét `bolt()` evo-v55 đã tắt (PAIR v26_rep; `window.BOLT26=false` bật lại). Bong bóng khiên V2.4-D `SHIELD24D` tự tắt khi `hud26b` bật.
  - DPS Bộ đo tất định 1 lần chạy (A/B 2 lần chạy dao động ±25 % trên máy không GPU).
  - Bản HTML đã dựng có nhiều khối bị `rep` → vá nhanh phải dùng so khớp chuỗi hoặc `claude_tools/vamod26.py <vào> <ra> <thư mục snapshot src lúc dựng> id=src/tệp …` (chỉ thay khối nếu khớp snapshot).

- Repo tham chiếu ngoài (KHÔNG thuộc repo game, không commit vào đây) — danh mục đầy đủ trong `docs_claude/tham_chieu/REPO_THAM_CHIEU.md`:
  - **Donchitos/Claude-Code-Game-Studios 1.3.0** (MIT) — bản sao cục bộ `/home/claude/donchitos/claude-code-game-studios` (origin `https://github.com/Donchitos/claude-code-game-studios`, commit abc0de7; phiên mới có thể không còn thư mục này → clone lại nếu cần). Chỉ đọc làm danh mục kiểm tra (`perf-profile`, `soak-test`, `balance-check`, `asset-audit`, `smoke-check`, `release-checklist`, `playtest-report`); kỹ thuật chạy lại tất định (đồng hồ ảo + mulberry32) đã áp vào `tests/so_anh.py`, cùng ý tưởng với `SEED` của `do_bo26.py` / `t_v24a2.py`. **KHÔNG** cài `.claude/settings.json`, hooks, agents của họ vào dự án; không chuyển game sang Vite/TypeScript.
  - Hai repo tham chiếu khác (agent-sprite-forge, aseprite) xem cùng tệp trên.

## 4. Tài nguyên & pipeline ảnh

- Thư mục nguồn ảnh [ĐÃ XÁC MINH số tệp / dung lượng]: `src/rig25` 65 tệp 1,5 MB (linh kiện rig CT1–CT8 + boss) · `src/evo21img` 611 tệp 22 MB (đạn / tàu con / tên lửa / CT theo bậc, gồm tau14_*, *storm*, ct8_*) · `src/wing24img` 23 tệp (cánh Bạo Tẩu, có `s13` tau14, `ct8`) · `src/hud26img` 8 webp (4 khung 93621 + 4 icon 93622) · `src/v26img` 1 (`fx_loi_cau.webp`) · `src/ship309` 169 (thân chiến cơ, gồm tau14) · `src/sss309` 24 icon SSS · `src/icon309` 29 icon · `src/ship118_cho` 292 tệp 312 MB (ảnh gốc ĐÃ CHỐT; 8 tệp V26_: 2 HUD + 6 Bộ #8 `V26_bo8_gpt_93562/93563/93564_2/93565_2/93567_2/93568_2`).
- `www/assets/{ui,rig,fx,…}` KHÔNG có trong nhánh nguồn — chỉ sinh ra lúc đóng APK bởi `ext22.py`.
- **Đính chính**: `ext22.py` KHÔNG cắt ảnh / khử nền. Nó chạy SAU `split.py`: tách mọi chuỗi `data:image…;base64` dài ≥ 2048 ký tự trong `www/index.html` + `a/*.js|css` ra `www/assets/<sha1>.<đuôi>` (gộp trùng), và đặt tên riêng cho một số nhóm (rig → `assets/rig/`, fx → `assets/fx/` gồm `src/v26img`, ui …). Lệnh: `python3 claude_tools/ext22.py <www> [--min 2048]`.
- Cắt / khử nền Bộ #8: `python3 claude_tools/bo8_cat.py` (đọc `/home/claude/goc_bo8/`; nền đen nối mép → alpha theo độ sáng). Ảnh tĩnh CT8 ghép từ rig: `python3 claude_tools/bo8_ct8_hinh.py`. Kiểm "0 viền đen bẩn": mục 1 của `tests/t_v26b.py` (CHƯA CHẠY).
- Bảng duyệt có trong repo: `docs_claude/T39_v26a_he_thong_bo_7.jpg`, `T39_v26a_he_thong_bo_hud.jpg`, `T39b_v26a_fix.jpg`. **T40 chưa có.**

## 5. Kiểm thử & build

- Bộ test [ĐÃ XÁC MINH tệp tồn tại]: `tests/t_v26b.py` (MỚI, 20 mục, **CHƯA CHẠY LẦN NÀO**), `t_v26a.py` (40; đã sửa đếm số bộ theo `sets_v26.json`), `t_v25rig.py` (mở rộng 8 CT qua `NCT=`, chưa chạy lại), `t_v24e.py`, `t_v24d.py`, `t_p25.py`, `t_u4_v23.py`, `t_v24a2.py`, `t_v24b.py`, `t_v24c.py`, `t_v22.py`, `t156.py` (đã đổi kỳ vọng 21 → 24 SSS, chưa chạy lại), `t209_on_dinh.py`; audit giao diện `claude_tools/v22_kiem/audit_ui.py`; đo `tests/do_bo26.py` (`K=` chỉ số bộ 0-based, Bộ #8 = `K=7`), `tests/do_st_codinh.py` (`SID=` 0-based, nay tự `acquire` tàu).
- Kết quả gần nhất có thật: T39b (bản `/home/claude/work/v26g|h.html`, trước V2.6-B): t_v25rig 42/42 ×3 · t_v24a2 7/7 ×4 · t_v26a 40/40 ×2 · t_v24e 27 · t_v24d 26 · t_p25 12 · t_u4_v23 32 · t_v24b 20 · t_v24c 19 · t_v22 22 · t156 14 · audit ×3 sạch. **Trên mã V2.6-B: CHƯA chạy hồi quy nào.**
- Lệnh chuẩn: `python3 tests/<t>.py <html tuyệt đối>` (t156: thêm thư mục ra; t156 và t209 chạy LẦN LƯỢT). Mẹo: cố định `SEED`, chờ robot đứng + rig đã vẽ rồi mới đo (t_v25rig đã có thử lại 3 lượt).
- Dựng: `BAN_THU=1 python3 build74_mau.py` (~25 phút). **Lúc bàn giao đang có 1 lần dựng chạy nền** (log `/tmp/build_b1.log`, chưa tới bước v26b); tệp `Phi_Doi_Sao_Bang_V74_mau.html` hiện có (30/11 22:04) là lần dựng bị cắt giữa chừng → KHÔNG dùng, dựng lại.
- APK: đẩy `www/` lên nhánh `build-apk-v198` (VERSION) → workflow ký bằng Secrets → Release; kiểm chữ ký SHA256 `B1:34:…:DC:0E`. Chỉ làm sau khi chủ dự án duyệt T40.

## 6. Lỗi tồn đọng & việc cần xử lý NGAY

Đã có trong mã V2.6-B (6aa3965) [ĐÃ XÁC MINH trong mã; nhìn bằng mắt trên bản VÁ NHANH, chưa trên bản dựng sạch]:
- tau14 Lôi Ưng Phong Bạo chơi được, bắn giáo sét; Kho hiện "BỘ 8 · BỘ THƯỜNG 4/4"; icon Giáp / Tên lửa / Tàu con Bộ #8 trong Kho đã đúng hình mới (bo8.js) — ảnh chụp `/tmp/b8g/kho.png` (thư mục tạm).
- CT8 robot vẽ bằng rig trong trận, 0 lỗi JS; chữ ký 3 mốc nhìn thấy (ảnh `/tmp/c8/abc.jpg`).
- Skin Trang phục nhuộm cả 4 drone CT4 (ảnh `/tmp/c4/ab.jpg`).

Đang dở / chưa làm [CHƯA KIỂM hoặc CHƯA LÀM]:
1. Dựng sạch + chạy `t_v26b.py` lần đầu + toàn bộ hồi quy + audit ×3.
2. DPS: tau14 bia 15 Tím đo **644** (tàu 2 941, tàu 4 785–845) → đã nâng `DK 13` từ 0,9 lên **1,1** nhưng CHƯA đo lại. DPS Bộ #8 4/4 (mục tiêu +12..+16 %) CHƯA đo.
3. Thang số viên tên lửa / tàu con theo bậc cho Bộ #8 thường + SSS (2→3→4, 3→4→5) CHƯA cài; storm_m / storm_s / 3 SSS hiện mượn cơ chế món cũ (thunder / rail / reactive, thunder_singularity / rail_disc / aegis_mirror) chỉ đổi màu.
4. "Tụ Lôi Vệ Tinh bắn giáo sét, ngang vai"; "giáp phát xung sét nhẹ" Bộ 4/4 ("giáp sạc khi sượt đạn" ĐÃ BỎ theo chủ dự án 01/12): CHƯA làm đúng đặc tả (đang dùng cơ chế chung V26A).
5. CT 4/4: khóa 0,72 s vòng cyan/vàng, 2 tàu con nhập đầu cánh thành tháp thu lôi — hiện chỉ có tháp + tia vẽ trong chữ ký rig (bo8 `ct8`), chưa có hoạt cảnh tàu con bay nhập.
6. Cánh Bạo Tẩu tau14 (`wing24 s13`) đã thêm nhưng CHƯA chụp kiểm. Tia trắng cột giữa khi Bạo Tẩu là hiệu ứng chung V24 (mọi tàu), không riêng tau14.
7. Bách khoa / truyện / dải chọn tàu cho tau14 và CT8: CHƯA kiểm. Màn Hợp Thể công thức tau14 + tau2: CHƯA kiểm bằng giao diện.
8. Các lỗi chủ dự án liệt kê trong tin bàn giao (2 tàu con vào trận sai hình / tụt đáy / quá nhỏ, chiến cơ ép sát mép dưới, cụm nút đáy lệch & mất nút Tuyệt kỹ góc phải, số ô buff đè góc khung, dòng CỘNG HƯỞNG dễ nhầm, chữ LV khó đọc): **Claude CHƯA xác minh / chưa sửa trong phiên này** — cần chụp lại trên bản dựng sạch rồi đối chiếu. Riêng "2 ô Giáp & Tên lửa Bộ #8 sai icon": đã sửa bằng bo8.js (nhìn trên bản vá nhanh).
9. Bảng `T40_v26b_bo8_phong_bao.jpg` (5 hàng) CHƯA làm.
10. Đo phụ chưa xong: `/tmp/st14.log` (DPS), các ảnh trong `/tmp` sẽ mất khi máy dọn — không dựa vào.

## 7. Lộ trình đã thống nhất (theo tin chủ dự án)

- Trước mắt: chốt sạch V2.6-B (T40 / T40b) → 1 APK tổng hợp đủ 8 Bộ để thử máy thật.
- V2.7 (`v27-skin-feel`): Skin riêng 8 Bộ (nhánh Cơ bản + nhánh Chiến Thần/SSS, phụ kiện + `skinPalette` + hiệu ứng riêng; sửa laser tím CT6) + cảm giác tay (WebAudio theo combo / khóa khớp, rung Haptics Android có công tắc, xóa đạn hóa mưa tinh thể). Bỏ Graze sạc Bạo Tẩu / phá bộ phận boss chiến thuật.
  - ĐÃ CHỐT (chủ dự án 01/12 22:22): **bỏ hẳn Graze** — Lôi Hạch Hộ Giáp KHÔNG sạc khi sượt đạn (bỏ khỏi đặc tả V2.6-B), không làm Graze ở bất kỳ phiên bản nào.
- V2.8: Vô Tận Roguelite chọn 1/3 Thẻ, Boss Rush tính giờ theo 8 Bộ, Cổng Biến Số Cực Hạn, Radio Phi Công 1 dòng, Thành tựu mở Skin Bậc 1.
- V2.9: Skin Bậc 3 Truyền Thuyết (linh kiện mới) + nền parallax 2 tầng "2 vách cao – rãnh sâu".

## 8. Khởi động nhanh (dán sang phiên mới)

```
Repo /home/claude/phi-doi-sao-bang · nhánh v26-set-synergy · HEAD = origin (xem git log; sạch, trừ opt15_bao.json không commit).
Đọc: HANDOFF_NEXT_SESSION.md → CLAUDE.md (mục V2.6-B đầu "Trạng thái").
Việc số 1: chờ phản hồi chủ dự án thử APK V2.6.0-rc1.48 trên máy thật; đầu V2.7 làm Lôi Cầu sáng hơn / trên cung khiên.
  BAN_THU=1 python3 build74_mau.py            # ~25 phút
  H=$PWD/Phi_Doi_Sao_Bang_V74_mau.html
  python3 tests/t_v26b.py $H                  # DPS=0 để bỏ đo DPS
  NCT=8 python3 tests/t_v25rig.py $H
  python3 tests/t_v26a.py $H ; python3 tests/t156.py $H /tmp/o156 ; python3 tests/t209_on_dinh.py $H
  SID=13 CO=1 python3 tests/do_st_codinh.py $H   # DPS tau14 sau DK 1,1 (mục tiêu ~800)
  K=7 python3 tests/do_bo26.py $H                # Bộ #8 4/4: det−1 phải 12..16 %
Chưa dựng APK — chỉ sau khi chủ dự án duyệt T40.
```
