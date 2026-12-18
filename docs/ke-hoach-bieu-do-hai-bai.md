# Kế hoạch biểu đồ cho hai bài báo

Nguyên tắc: biểu đồ kết quả chỉ sinh từ số log trong lúc chạy thật trên Weights & Biases, ghi rõ tên run, ngày chạy, cấu hình và cỡ mẫu. Số của bài báo gốc chỉ dùng làm mốc so sánh và ghi rõ bảng/hình nguồn. Sơ đồ minh họa ghi rõ là sơ đồ, không trình bày như số đo.

## Bài 1 - PersonalAI 2.0

Tham chiếu bài báo gốc (arXiv:2605.13481 v5): bảng kết quả chính trên 5 benchmark, bảng ablation plan enhancement bật/tắt và BS+NR so với BS+WC trên HotpotQA 100 câu, ablation số clue-query, chi phí dựng đồ thị và độ trễ mỗi câu.

Biểu đồ nhóm tự chạy được, sinh trên W&B:
1. Đường cong Memorize: số tài liệu đã xử lý và tài liệu/phút theo thời gian, kèm RAM/VRAM. Trả lời câu hỏi dựng đồ thị nhanh tới đâu trên phần cứng miễn phí.
2. Độ trễ từng câu hỏi (giây/câu) theo thứ tự câu, kèm trung bình tích lũy. So với mốc 115 giây/câu của bài báo.
3. Điểm từng câu (EM, chứa đáp án đúng) theo thứ tự câu và tỉ lệ đúng tích lũy.
4. Cột so sánh 3 cấu hình ở P2/P3: BS+NR plan bật, BS+NR plan tắt, BS+WC plan bật, có khoảng tin cậy từ điểm từng câu và ghi cỡ mẫu. Đây là biểu đồ ablation trung tâm, tương ứng bảng ablation của bài báo.
5. Đánh đổi chất lượng - chi phí: trục ngang độ trễ trung bình hoặc số lượt gọi LLM mỗi câu, trục dọc điểm, mỗi điểm một cấu hình. Kiểu biểu đồ Pareto phổ biến trong các bài GraphRAG gần đây.
6. Phân rã lỗi: cột tỉ lệ lỗi theo loại (không tìm thấy bằng chứng, tìm thấy nhưng suy luận sai, trả lời lệch định dạng) từ phân tích 10 câu sai, ghi rõ mẫu nhỏ.
7. Nhiệt đồ câu hỏi x cấu hình: đúng/sai từng câu ở 3 cấu hình, thấy câu nào plan enhancement cứu được, câu nào làm hỏng.

## Bài 2 - TKG-Thinker (khóa tới khi xong Bài 1)

Tham chiếu bài báo gốc (EMNLP 2026): bảng Hits@1 tổng thể và theo loại câu hỏi trên MULTITQ/CronQuestions, bảng ablation bỏ SFT, bỏ Plan, bỏ temporal retriever, GRPO so với PPO, độ sâu truy hồi k.

Biểu đồ nhóm tự chạy được, sinh trên W&B khi tới lượt:
1. Cột Hits@1 theo loại câu hỏi (equal, before/after, first/last, after_first, before_last; đáp án thực thể so với đáp án thời gian) đặt cạnh mốc bài báo, ghi rõ đây là baseline chưa huấn luyện hay cấu hình nào.
2. Đường cong huấn luyện nếu chạy Tier B: loss SFT theo bước, reward GRPO theo bước, Hits@1 trên tập kiểm tra theo checkpoint.
3. Số lượt gọi công cụ tìm kiếm mỗi câu: phân phối và quan hệ với đúng/sai.
4. Độ sâu truy hồi k so với Hits@1, kiểm chứng nhận xét của bài báo là k quá 15 thì giảm.
5. Nhiệt đồ loại câu hỏi x cấu hình ablation.
6. Phân rã lỗi theo loại câu hỏi thời gian, nhất là câu thứ tự trước/sau vốn yếu nhất ở baseline.

## Nguồn tham khảo ngoài

- E2GraphRAG: biểu đồ Pareto hiệu quả - chi phí và bảng thời gian lập chỉ mục/thời gian truy vấn.
- TECQA (ACL 2026): đường cong recall theo ngân sách truy hồi, ablation từng thành phần.
- ChronoRAG-G: khoảng tin cậy Wilson cho tỉ lệ đúng, phân rã lỗi theo giai đoạn pipeline.
