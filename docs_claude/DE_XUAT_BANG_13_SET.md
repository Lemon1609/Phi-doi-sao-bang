# ĐỀ XUẤT bảng ghép 13 Set ↔ ô chiến cơ + 8 Chiến Thần cũ → 7 mới (05/12, CHỜ CHỦ DỰ ÁN DUYỆT, chưa code)

Nguyên tắc: giữ nguyên số ô (id `crafts`) đang có trong save để không phải quy đổi chiến cơ của người chơi; ghép theo tên / cơ chế gần nhất.
Ô đang dùng: 0 1 2 4 5 6 7 9 10 11 12 13 (12 ô) · ô nghỉ hưu: 3 (Thần Ma → 0, Bộ 6) · 8 (Thiên Khung → 5, Bộ 1). 13 Set cần 13 ô → mở lại ô 3 (không save nào còn giữ ô 3 vì đã quy đổi ở mig30 v1).

| Set | Hạng | Tên | Ô (tàu) | Đang là | Lý do |
|---|---|---|---|---|---|
| #1 | B | Đột Kích Tiên Phong | 5 (tàu 6) | Bộ 1 (đã ghép) | giữ |
| #2 | B | Pháo Đài Thiết Giáp | 9 (tàu 10) | Tinh Hà Thủ Vọng · Bộ 3 | tàu hộ tống → pháo đài / vệ tinh |
| #3 | A | Lôi Đình Bão Sét | 13 (tàu 14) | Lôi Thần Phong Bạo · Bộ 8 | cùng hệ sét |
| #4 | A | Hỏa Phượng Hoàng | 3 (tàu 4, mở lại) | nghỉ hưu | ô trống duy nhất còn lại |
| #5 | A | Ám Ảnh Lưỡi Liềm | 11 (tàu 12) | Thời Không Lữ Khách · Bộ 2 | đĩa cưa → lưỡi liềm boomerang |
| #6 | S | Siêu Nghiệm U Linh | 0 (tàu 1) | Bộ 6 (đã ghép) | giữ |
| #7 | S | Thiên Khung Ảo Ảnh | 1 (tàu 2) | Cực Quang Ảo Ảnh · Bộ 7 | cùng "Ảo Ảnh", phân thân |
| #8 | S | Phần Thiên Chiến Ưng | 7 (tàu 8) | Phần Thiên Chiến Chuẩn · Bộ 3 | cùng tên gốc |
| #9 | S | Ma Vương Đao Phong | 6 (tàu 7) | Bộ 5 | trùng tên |
| #10 | S | X-Dực Băng Hà | 2 (tàu 3) | Bộ 5 | trùng tên |
| #11 | S | Thần Ma Dị Hình | 4 (tàu 5) | Trí Tuệ Thự Quang · Bộ 7 | tia khúc xạ → tia xuyên |
| #12 | S | Hố Đen Chân Không | 10 (tàu 11) | Thôn Tinh Chiến Cơ · Bộ 2 | hố đen hút quái |
| #13 | S | Thiên Đế Ngân Hà | 12 (tàu 13) | Hư Không Đế Vương · Bộ 4 | "Đế", 6 vệ tinh |

## Chiến Thần (công thức theo ô ở bảng trên)
| Mới | Công thức | Ô | Lấy từ CT cũ (giữ id mẫu, chung ≥ 1 ô thành phần) |
|---|---|---|---|
| #G0 | #1 + #2 | 5 + 9 | CT1 Thiên Vũ Cơ Hoàng [5,5] |
| #G-A1 | #3 + #4 | 13 + 3 | CT8 Lôi Thần [13,1] |
| #G-A2 | #5 + #3 | 11 + 13 | CT2 Thời Không Thôn Tinh [10,11] |
| #G1 | #6 + #7 | 0 + 1 | CT6 Xích Diễm Long Thương [0,…] |
| #G2 | #8 + #9 | 7 + 6 | CT3 Thái Dương Chiến Thần [7,9] |
| #G3 | #10 + #12 | 2 + 10 | CT5 Hàn Phong Kỵ Sĩ [2,6] |
| #G4 | #11 + #13 | 4 + 12 | CT7 Tử Diệu Quang Hoàng [1,4] |
| (dư) | — | — | CT4 Hư Không Đế Vương [12,12] → hoàn toàn bộ nguyên liệu tiến bậc (M1–M4 + ◈ theo Hop309) vào túi |

Trang bị: mỗi Set 1 Giáp + 1 Tên lửa + 1 Tàu con (như Bộ 1 / Bộ 6); món của bộ cũ không còn thuộc Set nào → quy đổi sang món của Set nhận ô (mig30 bước mới, sao lưu `_bk_mig<v>_*`).
Hạng S trần: SS → S (giữ cấp, nấc khung, lực chiến), 21 SSS → món thường cùng Set + hoàn chi phí thức tỉnh (chờ chốt chi tiết trước khi code).
