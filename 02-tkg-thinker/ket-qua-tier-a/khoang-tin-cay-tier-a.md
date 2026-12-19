# Khoảng tin cậy Wilson 95% - TKG-Thinker tầng A

Mô hình nền Qwen2.5-7B-Instruct chưa huấn luyện, 4-bit NF4, 200 câu MULTITQ.

| Chỉ số | Số đúng | Ước lượng | Wilson 95% |
|---|---:|---:|---:|
| Hits@1 | 54/200 | 0,2700 | [0,2132; 0,3354] |
| EM-style | 44/200 | 0,2200 | [0,1682; 0,2824] |

Khoảng tính từ số đếm thật trong `tier-a-results/summary.json`. Đây là đánh
giá mô hình nền, không phải kết quả SFT+GRPO của bài báo.
