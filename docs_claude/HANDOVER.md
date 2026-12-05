# HANDOVER · Phi Đội Sao Băng (bàn giao sang phiên / mô hình Claude mới) · 05/12/2026 14:xx

Đọc theo thứ tự: **tệp này** → `CLAUDE.md` (luật + nhật ký trạng thái, rất dài — phần "QUY CHUẨN ẢNH & KÍCH THƯỚC BỘ MỚI" và các mục V3.0 ở đầu "Trạng thái" là hiện hành) → `docs_claude/CHUAN_PHONG_CACH_DA_CHOT.md` (mục "QUY ĐỊNH HIỆN HÀNH") → `docs_claude/DE_XUAT_BANG_13_SET.md` (bảng ghép 13 Set đã duyệt).
Chủ dự án: **Bùi Doãn Bình** — luôn trả lời **tiếng Việt**, ngắn, trung thực; nói rõ cái gì **đo được** / **nhìn bằng mắt** / **chỉ đề xuất**.

---
## 1. Repo, quyền truy cập, hạ tầng

| Mục | Giá trị |
|---|---|
| Repo chính (duy nhất) | https://github.com/Lemon1609/Phi-doi-sao-bang (remote `origin`; GitHub báo đã đổi chữ hoa — URL cũ `…/phi-doi-sao-bang` vẫn chuyển hướng). Repo **Public** (chủ dự án quyết 28/11). |
| Submodule / repo phụ | **Không có** submodule, không có repo phụ. Mọi công cụ nằm trong repo (`claude_tools/`, `tests/`). |
| Nhánh đang làm | **`v26-set-synergy`** · commit mới nhất xem `git log -1` (lúc viết: T48 `7135e5e` + commit bàn giao này). |
| `git status` | sạch (chỉ còn `opt15_bao.json` — tệp báo cáo sinh ra lúc dựng, **không commit**). Không có `git stash`. |
| Nhánh khác trên origin | `build-apk-v198` (dựng APK, a8079a7) · `main` · `nguon-v212` · `v22-dang-lam` · `v23-ui-meta` · `v24-combat-feel` · `v25-vfx-rig` · `thu-v231-tau8` (lịch sử). |
| Thư viện ngoài | Không nhúng thư viện JS ngoài (game là 1 tệp HTML tự chứa). Công cụ dựng: Python + Pillow + numpy (+ scipy ở vài script cắt ảnh); kiểm: Playwright Chromium. APK: Capacitor (npm) + Android Gradle trên GitHub Actions. |

### Môi trường phiên Claude (đã dùng)
- Clone vào **`/home/claude/phi-doi-sao-bang`** (nhiều test / script ghi cứng đường dẫn này — giữ nguyên đường dẫn để khỏi sửa).
- Python 3.13 · Pillow 13 · numpy 2.5 · Playwright 1.63 (`playwright install chromium` nếu thiếu) · Node 22 (chỉ để `node -e` kiểm cú pháp JS) · không cần biến môi trường nào để dựng.
- Biến môi trường TÙY CHỌN của build (`build74_mau.py`): `BAN_THU=1` (dựng thêm bản thử có thu100 — bắt buộc khi xuất bản) · `SHIP309=0`, `ICON4=0`, `DROP5=0`, `OPT15_ANH=0`, `OPT15_VFX=0`, `E21NEN=0`, `RENAME9=0` … (tắt từng bước; mặc định đều bật).
- Thư mục `/home/claude/sc*`, `/home/claude/bk_*`, `/home/claude/goc_*` là nháp của phiên cũ, **không có** ở máy mới — đừng dựa vào. Save quản trị mẫu cho test đã chép vào repo: `tests/data/save_admin.json`.

### Dựng bản HTML
```
cd /home/claude/phi-doi-sao-bang
python3 build74_mau.py            # ~14–15 phút → Phi_Doi_Sao_Bang_V74_mau.html (~100 MB, .gitignore)
BAN_THU=1 python3 build74_mau.py  # thêm Phi_Doi_Sao_Bang_THU.html (khi xuất bản)
```
Chuỗi bước cuối của build (thứ tự quan trọng): … v26_rep → v26b_rep → v26c_rep → v30a_rep → set06_rep → set01_rep → dev30_rep → t47_rep → **set13_rep** → v30b_rep → ghi tệp → opt15 (nén ảnh).
Mô-đun chèn bằng `rep(a,b)` (khẳng định đúng số lần xuất hiện). Mô-đun mới chèn qua `claude_tools/*_rep.py` (xem mẫu `set13_rep.py`).

### Dựng APK (chỉ khi chủ dự án nói **"duyệt xuất bản"** hoặc yêu cầu bản thử APK)
1. Dựng sạch HTML trên nhánh nguồn → `python3 claude_tools/split.py` rồi `python3 claude_tools/ext22.py` để ra thư mục `www/` (ảnh tách ra `www/assets/`).
2. Chép `www/` sang nhánh **`build-apk-v198`**, sửa tệp `VERSION` (hiện `V3.0.0-rc1`), commit + push → workflow `.github/workflows/apk.yml` tự chạy (kích hoạt khi đổi `www/**`, `VERSION`, `android_patch/**`… hoặc chạy tay `workflow_dispatch`). Java 17 · Node 20 · Capacitor (`npx cap add android` / `cap sync`) · Gradle 8.2.1 · `assembleDebug`; APK đăng lên **GitHub Releases** (`gh release create`, tag `V<VERSION>.<run>`).
3. **Khóa ký** (chứng chỉ `CN=Phi Doi Sao Bang, O=Lemon1609`, SHA-256 bắt đầu `B1:34:…:DC:0E` — phải TRÙNG để cài đè giữ dữ liệu): nằm trong **GitHub Actions Secrets** `SIGNING_KEYSTORE_B64` · `SIGNING_STORE_PASS` · `SIGNING_KEY_ALIAS` · `SIGNING_KEY_PASS`; workflow giải mã ra `$RUNNER_TEMP` (commit 4892909). **Không bao giờ** commit / in log / gửi lại khóa hay mật khẩu; `.gitignore` chặn `signing/`, `*.keystore`, `*.jks`. Keystore cũ VẪN còn trong lịch sử git (tag V2.2.x trở về trước) — chỉ đổi khóa mới hết rủi ro nhưng đổi thì bản cũ không cài đè được (chờ chủ dự án quyết). Không tự đổi phần ký.
4. Kiểm sau dựng: chữ ký APK trùng SHA-256 trên; số tệp `assets/public` khớp `www/`; 0 keystore trong APK; chạy `www` qua http không lỗi JS.
5. Bàn giao khi xuất bản: HTML offline + APK + ảnh chụp + báo cáo ngắn. Phiên Claude cũ **không sửa được** cờ pre-release / "Latest" và **không đẩy được tag** → chủ dự án tự làm trên GitHub.
- **T49 xong + duyệt (05/12 18:19)** → APK thử **V3.0.0-rc2.50** (run 47514448300, 70.946.609 byte, sha256 `bfb96222…6919f8`, chữ ký `CN=Phi Doi Sao Bang, O=Lemon1609` SHA-256 `B1:34:…:DC:0E` trùng rc1 → cài đè giữ dữ liệu; nguồn d9c701b, `build-apk-v198` = dac9352, www 3.100 tệp, 0 thiếu, 0 keystore; chạy www qua http 0 lỗi JS). Gồm Bộ #1, T46–T48, T49. Chi tiết T49 ở đầu mục Trạng thái trong CLAUDE.md.
- Bản APK gần nhất: **V3.0.0-rc1.49** (05/12 00:38, nguồn aa66267 = V3.0-A + Bộ #6 + Chặng 2). Từ đó tới nay CHƯA dựng APK (Bộ #1, T46–T48 chưa có trong APK).

---
## 2. Luật khóa cứng & quy tắc bắt buộc (tóm tắt — bản đầy đủ trong CLAUDE.md)
- **Chỉ xuất bản khi chủ dự án nói "duyệt xuất bản"** ("duyệt" một thiết kế ≠ xuất bản). Hỏi trước khi đụng luật đã khóa / việc không đảo ngược.
- Không tự tạo tài khoản / nhập mật khẩu trang thứ ba; email chủ dự án riêng tư. Không tiền thật, **không thêm nguồn kim cương mới**. Không đổi tên khóa save `saobang-*`. Game gốc chỉ học phong cách, **không chép** tàu / cánh / đạn cụ thể. Nhân vật nữ chiến giáp mức game mobile phổ thông.
- Tăng số đạn theo bậc **giữ nguyên tổng sát thương**. LUẬT NÂNG CẤP 4 LỚP: lên bậc đổi đủ hình · VFX · đạn · kỹ năng (mốc CT/Hợp Thể +0..+2 · +3..+9 · +10).
- **Hiệu năng**: KHÔNG `ctx.shadowBlur` / `filter` / `backdrop-filter` trong trận; sprite dựng sẵn ngoài trận (0 canvas mới trong trận); giữ 60 FPS; đạn chính / đạn tàu con vẽ `lighter` trên nền đen, thân tàu `source-over`.
- **Khung 13 Set** (T48, đã duyệt): Hạng **B** #1–2 · **A** #3–5 · **S** #6–13; mỗi Set = 1 chiến cơ + giáp + tên lửa + tàu con; 4/4 → +6 % Công/Máu **cộng thêm +2 s Bạo Tẩu**.
- **Bậc hiển thị A / S** (chủ dự án chọn "đổi tên S→A, SS→S"): mã nội bộ vẫn 'S'/'SS' (lực chiến không đổi); chỉ chữ hiển thị đổi (`src/set13.js` `SET13API.tx`). **"SSS" → "Trang bị Hợp Thể"** (Trang bị Chiến Thần), giữ hệ số ×1,35 + cơ chế riêng; Bộ Chiến Thần = Chiến Thần + 3 Trang bị Hợp Thể cùng bộ.
- **7 Chiến Thần**: #G0 [ô 5,9] · #G-A1 [13,3] · #G-A2 [11,13] · #G1 [0,1] · #G2 [7,6] · #G3 [2,10] · #G4 [4,12] (giữ chỉ số mẫu cũ 0,7,1,5,2,4,6); CT4 Hư Không Đế Vương **nghỉ hưu** (hoàn nguyên liệu tiến bậc).
- **4 nhóm Bạo Tẩu**: Cánh xòe #1 #4 #6 #13 · Pháo đài/Vệ tinh #2 #7 · Halo/Trường lực #10 #12 · Phản lực/Lưỡi đao #3 #5 #8 #9 #11. Luật lõi Bạo Tẩu: hỏa lực ×1,5 mọi bộ; cánh CHỈ hiện khi Bạo Tẩu.
- **Xóa sạch tàn dư bộ cũ** khi ghép Set mới vào ô cũ: gỡ hình, sprite, đạn, kỹ năng, hiệu ứng, chữ mô tả, ảnh không dùng (cách làm: `SK121OV[ô]`, `CO309MAP[ô]`, `skill81`, `src/t47_bo_cu.json` → `t47_rep.py`).
- **Khiên**: 1 vòng sáng mờ mỏng duy nhất, α .22–.28, màu Bộ, Bạo Tẩu ×.25. **Tàu con khi Bạo Tẩu: không vòng hào quang** (chỉ cánh vuốt + lửa ×1,8).
- **Quy chuẩn ảnh Bộ mới**: chủ dự án gửi ảnh **đính kèm trực tiếp trong chat** (không cần `raw_assets/`); cắt bằng `claude_tools/set_cat2.py` (flood-fill nền đen từ viền ngoài, đạn giữ nền đen, cắt bảng đạn theo cột trống) → lắp bằng `claude_tools/set01_cai.py` (mẫu Bộ #1); cỡ chiến cơ T1 86 · T2 92 · T3 99 · T4 106 px, tàu con 36–44, đạn chính 12–22, đạn tàu con 10–16, tên lửa 14–20; WebP. Chỉ lưu ảnh gốc bản ĐÃ CHỐT vào `src/ship118_cho/V<số>_*`.
- Quy trình mỗi lượt: làm → dựng sạch → chạy hồi quy → ghép **bảng ảnh duyệt** `docs_claude/T<n>_*.jpg` gửi chủ dự án → chờ duyệt → commit + push (không commit `opt15_bao.json` hay HTML dựng).

---
## 3. Bản đồ mã nguồn & dữ liệu (phần V3.0 đang hoạt động)
| Tệp | Vai trò |
|---|---|
| `build74_mau.py` | Dựng 1 tệp HTML từ `src/` (+ chuỗi `claude_tools/*_rep.py`). |
| `src/sets_v26.json` | **Dữ liệu 13 Set + 7 Bộ Chiến Thần** (`id`, `hang`, `bt`, `crafts`, `normal`, `kind:'ct'`, `ct`, `thanhPhan`, `sss`, `col`, `stat`; `moc.*.btGiay`=2; `ct4` ghi chú). Nhúng `window.SETS26`, APK `www/data/sets_v26.json`. |
| `src/v26a.js` | Tính Bộ (`V26A.state/calc`), thưởng 2/4–4/4, **+2 s Bạo Tẩu** (bọc activateSuper 1 lần, `BT13`), bảng Bộ `V26A.panel`, MẶC NHANH `V26A.quick`, vòng lặp Gắn Ấn… |
| `src/set13.js` + `claude_tools/set13_rep.py` | Khung 13 Set: công thức CT mới (pairs, `find` chặn CT4), SSS_MODELS.pair, ẩn CT4, trả hợp kim hoàn CT4, **lớp chữ bậc A/S + Hợp Thể** (`HANG31`), đổi tên 9 chiến cơ theo Set, gỡ SuperForms cũ (`SF13`). API `window.SET13API`. |
| `src/mig30.js` | Quy đổi save theo bước (chạy ĐẦU trang, sao lưu `_bk_mig<v>_<khóa>`, khóa `saobang-mig-ver`): v1 Bộ #6 · v2 Bộ #1 · **v3 khung 13 Set** (đổi cặp a/b mọi Chiến Thần — Fusion.sanitize xóa bản ghi lệch công thức!, gỡ CT4, hoàn M1–M4, `reopen` ô 3 + giáp `phase` + tàu con `orbit36`). `window.MIG30` (`RET`, `shipOk`, `gearTo`). |
| `src/odw30.js` | Bạo Tẩu theo Bộ: lõi (bung/thu, nền tối, hỏa lực ×1,5), cánh ảnh Bộ #6 / #1 (`imgWing`), **4 nhóm** (`grpWing`: phao/halo/phanluc; `BT13G`), tàu con Bạo Tẩu (`podUnder`). |
| `src/set01.js`, `src/set06.js` | Bộ #1 Đột Kích Tiên Phong (ô 5) / Bộ #6 Siêu Nghiệm U Linh (ô 0): cỡ ảnh, kỹ năng S/SS ghi đè (`SK121OV`), cơ chế đạn (`CO309MAP`). |
| `src/v30a.js` | VFX Master Atlas + khiên 1 vòng `ring47` (`SH47`). |
| `src/dev30pre.js` + `src/dev30.js` (`claude_tools/dev30_rep.py`) | **Dev Test Mode**: Cài đặt → chạm PHIÊN BẢN 5 lần → CHẾ ĐỘ THỬ (vùng nháp `dev30:`, chặn đám mây, tắt = về dữ liệu thật). Chọn Set #1–#13 / 7 Bộ CT, T1–T4, +0..+10, Lv; Bạo Tẩu ∞, bất tử, gọi Boss, laser, Xung Kích. `window.DEV30API`. |
| `src/skill81.js`, `src/v121.js`, `src/evo21.js`, `src/co309.js`, `src/vfx23b.js`, `src/gear81.js`, `src/ky_nang_1b.js` | Kỹ năng món / kỹ năng S-SS ô tàu / ảnh tiến hóa / cơ chế đạn / chữ chèn / tia chuyền / chữ kỹ năng (đã chỉnh cho Bộ #1, #6). |
| `src/v30b.js` | Chặng 2: Sảnh `#lob30`, Kho 4 tầng, điều hướng (đang chờ chủ dự án nâng cấp Kho — xem mục 4). |
| `src/l9b309.js`, `src/a10309.js` | Kho: sân khấu `.stg9` (`WING10.Stage`; bắn thử tắt bằng `window.KHOBAN22` ≠ true), 4 ô đang mặc, thanh đáy. |
| `src/t47_bo_cu.json` + `claude_tools/t47_rep.py` | Danh sách ảnh bộ cũ thay 1 px lúc dựng. |
| `claude_tools/set_cat2.py`, `set01_cai.py`, `evo21_nen.py`, `opt15_assets.py` | Pipeline cắt / lắp / nén ảnh WebP. |
| `tests/data/save_admin.json` | Save quản trị mẫu dùng cho test (đủ tàu / đồ / Chiến Thần). |

### Test hồi quy (chạy **lần lượt**, không song song — t156/t209 nhạy thời gian)
```
H=/home/claude/phi-doi-sao-bang/Phi_Doi_Sao_Bang_V74_mau.html
python3 tests/t_set13.py $H [thư_mục_ảnh]     # khung 13 Set — 25/25
python3 tests/t_set01.py $H                   # Bộ #1 — 23/23
python3 tests/t_set06.py $H                   # Bộ #6 + mig30 + odw30 — 24/24
python3 tests/t_dev30.py $H                   # Dev Test Mode, dữ liệu thật nguyên vẹn khi tắt — 18/18
python3 tests/t156.py $H /tmp/t156o           # hồi quy lõi — 14/14
python3 tests/t209_on_dinh.py $H              # hồi quy trận (≤3 lần) — 20/20
python3 tests/t_v26a.py $H                    # hệ Bộ / HUD — 39/40 (mục DPS dao động, xem mục 4)
```
Kết quả trên bản dựng sạch 05/12 13:2x (commit T48). Bài khác còn trong `tests/` (t_v26b/c, t_v25rig, t_v24*, t_p25, t_u4_v23, audit_ui…) — chạy khi đụng phần liên quan.

---
## 4. Trạng thái công việc
**Đã xong (chủ dự án đã duyệt):** Chặng 1–2 V3.0 · Bộ #6 Siêu Nghiệm U Linh · Bộ #1 Đột Kích Tiên Phong (T45) · T46 khiên mảnh + Dev Test Mode · T47 xóa tàn dư + cánh khớp sườn + khiên 1 vòng + tàu con bỏ hào quang · **T48 khung 13 Set + 7 Chiến Thần + 4 nhóm Bạo Tẩu + 4/4 +2 s** (duyệt 05/12 13:52).

**Tồn đọng / lưu ý:**
- `t_v26a` mục "Bộ 4/4 so lắp lẫn" đo +19–22 % (mục tiêu 12–16 %): dao động đo đã biết trên máy không GPU, không do T48; chưa cân lại.
- 3 Trang bị Hợp Thể của CT4 cũ (`sss_aurora_void`, `sss_thunder_singularity`, `sss_rail_disc`) vẫn dùng được nhưng không thuộc Bộ nào — chờ chủ dự án quyết (giữ / gán Bộ / hoàn).
- Cỡ chiến cơ Bộ #1 bậc T1 chưa đo được trong test (T4 đo 105,9 px).
- Đạn Bộ #1 = liên thanh thuần bù ×1,15 — chưa đo DPS.
- Set #2–#5, #7–#13 đang dùng TẠM hình / đạn / kỹ năng của ô cũ (đã đổi tên theo Set, giữ mô tả cũ) — khi có tranh phải áp quy tắc xóa tàn dư từng Set. Set #4 (ô 3) dùng tạm giáp `phase`, tàu con `orbit36`.
- Bảng Bộ (`#set26p`): đã cho nút chọn Set xuống dòng; tên món dài bị cắt "…" (nhìn bằng mắt).
- Nhóm Bạo Tẩu vẽ bằng mã (pháo đài: vệ tinh còn là chấm sáng) — sẽ thay bằng tranh từng Set.
- Kho hiện KHÔNG tự bắn (V2.2.1 tắt cho đỡ nóng máy: `window.KHOBAN22`); nền Kho là ảnh hangar sáng.

**Việc đang làm khi bàn giao (chưa sửa tệp nào):** lượt **T49 · Kho đồ & Game Feel** (yêu cầu chủ dự án 05/12 13:52):
1. Kho / Sảnh: bắn thử trực tiếp tại Kho (đạn chính + đạn tàu con thật + tên lửa, đổi đồ / Set / bậc thấy ngay — gợi ý: bật `shoot/misOn` của `WING10.Stage` trong `l9b309.js`, thay đạn tàu con hình elip bằng sprite thật `Evo21.gearImg(false,TB309.info(v,'sidearm'))`, cân lại nhịp 30→60 FPS sân khấu); nền vũ trụ tối sâu tương phản thấp (phần tử `#hub40 .hb-doll.d9` đang mang ảnh hangar); góc trên trái 4 chỉ số (Công Chiến cơ · Máu Giáp · Công Tên lửa · Công Tàu con — công thức có sẵn ở `l9309.js` `.c9st`) + Tổng Lực Chiến; ngay dưới chân tàu 4 ô ngang (khung phẩm chất, `+0..+10`, `Lv.xx/xx`) + 2 nút lớn NÂNG CẤP / TIẾN HÓA (`NC307.open(id,'up'|'adv')`).
2. Game Feel: cảnh báo laser đường đỏ + `!` mép trên 0,8–1,0 s (hiện có 0,75 s ở `v24c.js` + vòng radar `v24e.js`); tinh thể văng dày + hút về tàu + `X2` nảy khi hạ quái/Boss (hiện chỉ trong Xung Kích, `v24c.js`); Bom = cầu năng lượng nở từ tâm màn xóa đạn (`v24d.js` có hiệu ứng bom); Boss vào = băng đỏ `WARNING` sọc chéo chạy ngang + thanh máu rõ mép trên (hiện có băng `v24e.js` 1,2 s); thanh tiến độ đợt → vạch dọc mảnh mép phải (hiện `#wv26` trong `hud26b.js`).
3. Chạy hồi quy → bảng T49 → chủ dự án chốt → **dựng APK test thực tế**.

**Lộ trình sau đó:** ghép lần lượt Set #2 (chủ dự án đang chuẩn bị tranh) → #3 #4 #5 → #7…#13, mỗi Set một lượt duyệt như Bộ #1 / #6 (ảnh → cắt/lắp → kỹ năng S/SS + đạn + tàu con + tên lửa riêng → xóa tàn dư → nhóm Bạo Tẩu bằng tranh → test → bảng duyệt).
