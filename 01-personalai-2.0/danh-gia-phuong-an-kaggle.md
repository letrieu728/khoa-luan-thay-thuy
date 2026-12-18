# PersonalAI P1 — đánh giá phương án dự phòng Kaggle (soạn Sat 28/11/2026 ~14:45 +07)

## Vì sao soạn lúc này
- PersonalAI P1 vẫn chưa có số Memorize/QA. Lần kiểm tra quota Colab thật gần nhất: **21:07 Fri 27/11/2026 — vẫn bị chặn** ("usage limits", tài khoản 24022750@vnu.edu.vn).
- Lịch tự thử lại `personalai-p1-colab-retry` (2h/lần): lượt **13:57 Sat 28/11** thất bại theo kiểu mới — browser task không vào được IdP trường (idp.vnu.edu.vn, ERR_CONNECTION_RESET) khi đăng nhập, notebook không mở được, quota không xác định được, không cell nào chạy. Các lượt trước đó đều dừng vì không thấy Chrome trên máy Windows. Lượt tiếp theo: **15:57 Sat 28/11**.
- Quy tắc đã chốt: báo một lần sau **29/11** nếu quota vẫn chưa reset, rồi lịch tự gỡ. Tuần 1 khóa luận là 28/11–04/12, nên nếu 29/11 vẫn kẹt thì cần phương án thay thế sẵn sàng thay vì chờ tiếp.
- Triệu đã quyết 27/11: chờ quota Colab, không chuyển máy local. Kaggle là nền tảng miễn phí khác (không phải máy local), đã dùng thành công cho TKG Tier A (Version #7, 24.651s, xong 26/11).

## So sánh tài nguyên (số Kaggle kiểm chứng qua web 28/11/2026)
| | Colab free (notebook hiện tại) | Kaggle free |
|---|---|---|
| GPU | 1× T4 16GB | 2× T4 16GB (code 1 GPU dùng 1 card) |
| RAM | ~12,7 GB (stack cần ~8,5–9,5 GB — điểm nghẽn chính) | **29 GB** — dư hẳn cho stack ~9 GB |
| Phiên tối đa | 12h, idle ~90 phút | 12h; **Save & Run All chạy server-side, đóng tab vẫn chạy** (đúng kiểu TKG V7) |
| Đĩa lưu | không (VM tạm) | 20 GB `/kaggle/working` + scratch bị xóa cuối phiên |
| Quota | không công bố; đang hết | ~30h GPU/tuần, reset hàng tuần |
| Cần Chrome/IdP mỗi lượt? | Có (điểm đang kẹt) | Không cho lượt commit-mode; chỉ cần đăng nhập 1 lần để launch |

Nguồn Kaggle: https://fastero.com/blog/kaggle-notebooks và https://fastero.com/blog/kaggle-vs-colab (đọc 28/11/2026; số gốc từ docs Kaggle). Stack PersonalAI: `hidden_files/prep-2026-11-22/week1-prep/personalai-minimal-stack/colab-personalai-README.md` (tổng tải ~13–15 GB, chạy ~2,5–4h, RAM ~8,5–9,5/12,7 GB).

## Việc phải sửa khi port notebook Colab → Kaggle (chưa làm, chờ duyệt)
1. Đường dẫn `/content/pai` → scratch cho binary/model (~13–15 GB tải, không nhét hết vào 20 GB `/kaggle/working`), chỉ ghi kết quả cuối vào `/kaggle/working`.
2. `apt install redis` và cài binary bằng root: Kaggle chạy root, cần kiểm chứng apt chạy được trong kernel; sửa OpenSearch-không-chạy-root (fix 2 trong README) áp dụng nguyên.
3. Ollama install.sh cần internet trong kernel (tài khoản đã phone-verified, TKG đã tải model qua Kaggle được).
4. Chạy bằng Save & Run All (commit mode) thay vì chạy từng cell tương tác — notebook đã có checkpoint/resume từng cell nên hợp.
5. Giữ nguyên các vá (1)–(17) trong README, gồm ghim `qdrant-client==1.20.0` (chưa kiểm chứng đầu-cuối ở đâu cả).

## Chưa rõ / phải kiểm tra lúc launch
- Quota GPU Kaggle còn lại tuần này (TKG V7 đã dùng ~6,8h ngày 25–26/11 + các lượt lỗi V1–V6; quota reset hàng tuần, số chính xác ở account settings).
- Dung lượng scratch thật trên Kaggle (docs chỉ công bố 20 GB saved disk).
- Đăng nhập Kaggle: 24/11 cả login lưu sẵn lẫn Google SSO qua VNU IdP đều bị từ chối; TKG V7 launch được qua tab Chrome Triệu chia sẻ. Launch Kaggle vẫn cần một lần đăng nhập thành công.

## Đề xuất
Chưa port, chưa launch gì. Nếu sau 29/11 Colab vẫn kẹt (điểm báo cáo đã chốt), duyệt một câu là port notebook theo 5 mục trên rồi launch commit-mode; nếu Colab reset trước thì bỏ phương án này, không tốn gì. Không gửi gì cho thầy Thụy.

## Cập nhật Sun 29/11/2026 ~07:48 +07 — ĐÃ PORT (chưa launch)
Notebook Kaggle đã soạn xong: `kaggle-personalai-p1.ipynb` (cùng thư mục này, 17 cell).
Đã đổi: `/content/pai` → `/tmp/pai` (scratch), bỏ `sudo` (Kaggle chạy root), CELL 13 viết lại
đóng gói kết quả sang `/kaggle/working` (bỏ cơ chế tải file/Drive của Colab), thêm cell checklist
launch ở đầu (GPU T4 x2 + Internet ON + Save & Run All). Mọi vá (1)–(17) giữ nguyên.
Đã kiểm chứng: JSON hợp lệ, mọi cell code parse được, không còn `/content`/API Colab/`sudo`;
notebook Colab gốc không bị đụng. Chưa launch — chờ Triệu duyệt + một lần đăng nhập Kaggle thành công.
