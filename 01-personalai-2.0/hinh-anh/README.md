# PersonalAI 2.0 - Ảnh biểu đồ theo dõi

Thư mục chứa ảnh biểu đồ trích từ Weights & Biases sau mỗi lượt chạy thật.
Chỉ đặt ảnh thực sự có ý nghĩa cho báo cáo: mỗi ảnh ghi tên run, cấu hình,
cỡ mẫu và ngày chạy. Không tự vẽ biểu đồ từ số liệu, không tracking giả,
không đặt ảnh trùng nội dung hoặc ảnh panel hệ thống không dùng trong báo cáo.

## Ảnh dự kiến

| File | Nội dung | Nguồn |
| --- | --- | --- |
| `p1-memorize.png` | Memorize tài liệu theo thời gian, tốc độ tài liệu/phút | W&B run `6wtx9pzh`, P1 Version 9, 20 tài liệu |
| `p2-memorize.png` | Memorize 200 tài liệu, 2,907 tài liệu/phút | W&B run `36zg8fis`, P2, 200 tài liệu |
| `p2-qa-latency-em.png` | Độ trễ từng câu và EM tích lũy, 100 câu | W&B run `36zg8fis`, P2 |
| `p3-ablation-3-cau-hinh.png` | So sánh 3 cấu hình BS+NR plan bật, BS+NR plan tắt, BS+WC plan bật, khoảng tin cậy từ điểm từng câu | W&B run P2, P3a, P3b, 100 câu mỗi cấu hình |
| `p3-qa-latency.png` | Độ trễ trung bình tích lũy theo câu, ba cấu hình | W&B run P2, P3a, P3b |

## Quy tắc

- Ảnh lấy trực tiếp từ giao diện W&B của run thật, giữ nguyên trục và chú thích.
- Tên file theo mẫu trên, thêm ngày chạy vào chú thích trong báo cáo, không đổi tên file.
- Panel RAM/VRAM chỉ trích khi báo cáo dùng số hệ thống, mặc định không đặt.
- Chưa trích được ảnh khi chưa đăng nhập W&B/CoreWeave: ghi trạng thái chờ, không thay bằng biểu đồ tự vẽ.
