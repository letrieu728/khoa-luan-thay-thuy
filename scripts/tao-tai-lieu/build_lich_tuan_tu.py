#!/usr/bin/env python3
"""Build lich-thuc-hien-tuan-tu-3-tai-lieu.docx (schedule for the 3-doc plan)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUT_DIR = "/home/hatch/workspace/goals/graduation-thesis-supervisor-search/files/lich-thuc-hien-tuan-tu-3-tai-lieu"
OUT = os.path.join(OUT_DIR, "lich-thuc-hien-tuan-tu-3-tai-lieu.docx")
os.makedirs(OUT_DIR, exist_ok=True)

doc = Document()
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(12)
st.paragraph_format.space_after = Pt(6)
rpr = st.element.get_or_add_rPr()
rf = rpr.find(qn("w:rFonts"))
if rf is None:
    rf = OxmlElement("w:rFonts"); rpr.append(rf)
rf.set(qn("w:ascii"), "Times New Roman"); rf.set(qn("w:hAnsi"), "Times New Roman")
for s in doc.sections:
    s.top_margin = Cm(2); s.bottom_margin = Cm(2); s.left_margin = Cm(2); s.right_margin = Cm(2)
    ftr = s.footer.paragraphs[0]
    ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = ftr.add_run()
    fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE")
    r._r.append(fld)

def h1(t):
    p = doc.add_heading(t, level=1)
    for r in p.runs: r.font.size = Pt(15); r.font.color.rgb = RGBColor(0x0F, 0x2C, 0x59)
    return p
def h2(t):
    p = doc.add_heading(t, level=2)
    for r in p.runs: r.font.size = Pt(13); r.font.color.rgb = RGBColor(0x0F, 0x2C, 0x59)
    return p
def p(t, italic=False, bold=False):
    par = doc.add_paragraph()
    r = par.add_run(t); r.italic = italic; r.bold = bold
    return par
def bullets(items):
    for it in items:
        doc.add_paragraph(it, style="List Bullet")
def numbered(items):
    for it in items:
        if isinstance(it, tuple):
            par = doc.add_paragraph(style="List Number")
            r = par.add_run(it[0]); r.bold = True
            par.add_run(it[1])
        else:
            doc.add_paragraph(it, style="List Number")
def table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, htxt in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ""
        par = c.paragraphs[0]; r = par.add_run(htxt); r.bold = True; r.font.size = Pt(11)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            par = cells[i].paragraphs[0]; r = par.add_run(val); r.font.size = Pt(11)
    doc.add_paragraph()
    return t

title = doc.add_heading("LỊCH THỰC HIỆN TUẦN TỰ — BA TÀI LIỆU THẦY THỤY GIAO", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in title.runs: r.font.size = Pt(18); r.font.color.rgb = RGBColor(0x0F, 0x2C, 0x59)
sub = doc.add_paragraph(); sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run("PersonalAI 2.0  •  TKG-Thinker  •  Luận án Tiến sĩ về hoàn thiện đồ thị tri thức (TS. Nguyễn Thị Thùy Anh)\nLàm từng bài, từng bước, theo thứ tự — Muse tự chạy nền, Triệu chỉ quyết ở các cổng dừng")
r.italic = True; r.font.size = Pt(11)

table(["Hạng mục", "Nội dung"], [
    ["Người thực hiện", "Lê Quốc Triệu — K69, Hệ thống thông tin, VNU-UET. Muse tự chạy các bước kỹ thuật; Triệu chỉ làm 5 việc ở Mục 4."],
    ["Cơ sở", "Tóm tắt và kế hoạch 5 tuần đã lập ngày 12/11/2026 (tom-tat-va-ke-hoach-3-tai-lieu.docx). Lịch này neo kế hoạch đó theo ngày thật, không thay đổi thứ tự hay phạm vi."],
    ["Ngày lập lịch", "22/11/2026. Bắt đầu chạy nền ngay tối 22/11 (Giai đoạn 0, $0). Tuần làm việc chính đầu tiên bắt đầu thứ Bảy 28/11/2026, sau khi thi xong (thi cuối: thứ Năm 26/11/2026). Quyết định 22/11 20:22: không dùng Modal nữa, chỉ dùng công nghệ miễn phí."],
    ["Nguyên tắc", "Tuần tự tuyệt đối: không mở bài sau khi bài trước chưa xong pha của nó. Chỉ gọi là “tái hiện” khi chạy đúng phương pháp của bài trên dữ liệu của bài. Không dùng Modal nữa (quyết 22/11) — chỉ dùng công nghệ miễn phí, không tốn tiền ở bất kỳ bước nào. Báo cáo gửi thầy không bao giờ tự gửi — Triệu duyệt trước."],
])

h1("1. Chế độ tự động chạy như thế nào")
p("Muse chạy từng bước trong nền và báo cáo lại trong chính đoạn chat này sau mỗi bước xong (hoặc ngay khi bị chặn). Triệu không cần ngồi canh: việc chạy nền diễn ra cả trong tuần thi, vì Giai đoạn 0 chỉ là tải repo, đọc cấu hình và kiểm tra trạng thái, không tốn thời gian của Triệu và không tốn tiền. Mỗi bước có tiêu chí “xong khi” rõ ràng; bước nào không đạt thì dừng lại ở đó và báo cáo, không tự ý nhảy sang bước sau.")
p("Có 5 cổng dừng trong lịch (Mục 4). Tại mỗi cổng, Muse dừng hẳn và hỏi Triệu trước khi đi tiếp. Ngoài 5 cổng đó, mọi việc khác Muse tự làm: clone repo, đọc cấu hình, chuẩn bị dữ liệu, chạy thử nghiệm, đo số liệu, viết báo cáo nháp. Hai việc không bao giờ tự động: (1) tốn tiền (chạy GPU, gọi API trả phí), (2) gửi bất cứ thứ gì cho thầy hay cô Anh.")
p("Nếu một bước bị chặn vì lý do ngoài dự kiến (ví dụ repo đổi cấu trúc, link dữ liệu chết, máy chủ khởi động lại), Muse tự thử lại theo cách khác trong phạm vi $0 và ghi lại; nếu vẫn chặn thì báo cáo và chờ quyết định, không tự ý đổi phạm vi bài toán.")
p("Mọi bước đều lưu vết bằng chứng: log thô của lệnh đã chạy (kèm câu lệnh và thời gian), output, danh sách file với kích thước/hash, commit SHA, URL kèm mã trạng thái — lưu trong thư mục prep-2026-11-22/evidence/ và trích dẫn trong báo cáo sẵn sàng. Kết luận nào cũng phải có bằng chứng đi kèm để đối chiếu lại được; không viết kết luận suông.")

h1("2. Lịch tổng — tuần tự theo ngày thật")
table(["Giai đoạn", "Ngày", "Bài và bước", "Đầu ra", "Cổng dừng"], [
    ["Giai đoạn 0 — Chuẩn bị tự động", "22–27/11/2026 (CN–T5, trong tuần thi)", "Cả 2 repo: clone, đọc cấu hình, kiểm tra DVC/HF/dữ liệu, đánh giá nền tảng miễn phí thay Modal (máy cá nhân + Docker/Ollama, Colab, Kaggle), kiểm tra nguồn MULTITQ", "Báo cáo sẵn sàng phase0-readiness.md + nền tảng miễn phí đã chốt cho từng pha", "G0 — đã quyết: không dùng Modal"],
    ["Tuần 1", "28/11–4/12/2026 (T7–T6)", "PersonalAI 2.0: P0 kiểm chứng stack (ngày 1–2) + P1 khói thử 20 tài liệu / 20 câu. Luận án: Mở đầu + Chương 1", "Log P0–P1, 1 trace đầy đủ, tốc độ xây đồ thị + latency thực đo; ghi chú đọc Chương 1", "G1 — stack chạy được?"],
    ["Tuần 2", "5–11/12/2026 (T7–T6)", "PersonalAI 2.0: P2 tái hiện mini 100 câu HotpotQA + P3 ablation. Luận án: Chương 2", "Bảng điểm 100 câu + bảng ablation 3 cấu hình + phân tích 10 câu sai; BÁO CÁO GIỮA KỲ (nháp)", "G2 — duyệt báo cáo trước khi gửi"],
    ["Tuần 3", "12–18/12/2026 (T7–T6)", "TKG-Thinker: T0 sửa lỗi repo + dựng index + Tầng A đánh giá mô hình nền 200 câu MULTITQ. Luận án: Chương 3 + Chương 4", "Bảng Hits@1 Tầng A (ghi nhãn phạm vi) + 5 trace mẫu; ghi chú Chương 3–4 + bộ câu hỏi cho thầy/cô", "— (nhẹ quanh 16/12, xem Mục 5)"],
    ["Tuần 4", "19–25/12/2026 (T7–T6)", "TKG-Thinker: quyết định Tầng B (chạy mini hoặc đào sâu Tầng A). Tổng hợp 3 tài liệu + hướng khóa luận", "BÁO CÁO CUỐI (nháp): đủ 2 bài + giờ GPU miễn phí thực dùng + phần chưa làm được + hướng khóa luận đề xuất", "G3 — hạn mức miễn phí Tầng B; G2 — duyệt báo cáo"],
    ["Tuần 5 (tùy chọn)", "26/12/2026–1/1/2027 (T7–T6)", "Luận án: thử nghiệm nhỏ DE-RotatE-sinc trên subset ICEWS14, Colab/Kaggle miễn phí ($0)", "Bảng MRR/Hit@k trên subset kèm cấu hình chạy lại được, hoặc báo cáo chẩn đoán nếu mã gốc không chạy", "G4 — số liệu luận án đã hỏi lại tác giả?"],
])

h1("3. Từng bước, theo thứ tự")
h2("Giai đoạn 0 — Chuẩn bị tự động (22–27/11, $0, đã bắt đầu tối 22/11)")
numbered([
    ("Bước 0.1 — Clone và đọc cấu hình PersonalAI. ", "Clone repo Dzigen/PersonalAI tại commit 82bf3ac; đọc docker-compose.yaml (14 service, image nào cần Enterprise/image cá nhân); đọc .dvc/config và kiểm tra remote có truy cập được không. Xong khi: có danh sách service tối thiểu chạy được và biết DVC có kéo được dữ liệu không."),
    ("Bước 0.2 — Kiểm tra dữ liệu PersonalAI. ", "Liệt kê file dataset HuggingFace dzigen/PAI-2_PreprocessedBenchmarks qua API; tải một CSV nhỏ để xác minh đọc được trực tiếp. Xong khi: biết chính xác lấy tập con HotpotQA từ đâu nếu DVC lỗi."),
    ("Bước 0.3 — Clone và kiểm tra TKG-Thinker. ", "Clone repo carryTatum/TKG-Thinker tại commit dde197c; xác minh lại 5 lỗi đã biết (sai tên file retriever, lệch đường dẫn index/corpus, thiếu script build index e5, train dùng base + topk=10, placeholder rỗng ở script test). Xong khi: có danh sách lỗi kèm vị trí file/dòng."),
    ("Bước 0.4 — Kiểm tra nguồn dữ liệu MULTITQ. ", "Tìm nguồn tải MULTITQ chính thức, kiểm tra URL truy cập được, dung lượng, giấy phép. Xong khi: biết corpus_full.jsonl lấy từ đâu."),
    ("Bước 0.5 — Đánh giá nền tảng miễn phí thay Modal. ", "Triệu đã quyết 22/11: không dùng Modal nữa. Đánh giá cụ thể từng phương án miễn phí cho từng pha: (a) máy cá nhân của Triệu + Docker Desktop + Ollama (chạy stack PersonalAI 14 service và LLM Qwen2.5-7B local — cần biết RAM/GPU máy; phần này ĐỂ SAU theo quyết 22/11 20:25, ghi là CHỜ THÔNG TIN, không chặn các bước khác); (b) Google Colab miễn phí (GPU T4 16 GB, phiên ~12 giờ, không có Docker daemon) cho suy luận và huấn luyện mini TKG-Thinker; (c) Kaggle miễn phí (GPU P100 16 GB, 30 giờ GPU/tuần, phiên 9 giờ) cho Tầng A/B và tuần 5. Ghi rõ giới hạn của từng phương án (VRAM, thời lượng phiên, thiếu Docker) và nền tảng nào chạy được pha nào. Xong khi: có bảng nền tảng–pha kèm giới hạn, và danh sách thông tin còn thiếu (ví dụ cấu hình máy cá nhân). Đây là CỔNG G0 (Mục 4)."),
    ("Bước 0.6 — Báo cáo sẵn sàng + lưu vết bằng chứng. ", "Lưu toàn bộ vết bằng chứng vào prep-2026-11-22/evidence/ (log lệnh, output, danh sách file + hash, commit SHA, URL + mã trạng thái), rồi viết phase0-readiness.md: từng mục PASS/FAIL/UNKNOWN kèm đường dẫn file bằng chứng, danh sách blocker, khuyến nghị nền tảng miễn phí cụ thể cho từng pha (không nhắc Modal như một phương án). Phần máy cá nhân ghi PENDING — CHỜ THÔNG TIN. Xong khi: Triệu đọc báo cáo và chốt nền tảng ở cổng G0."),
])
h2("Tuần 1 — PersonalAI 2.0, P0 + P1 (28/11–4/12)")
numbered([
    ("Bước 1.1 — P0, spike stack (ngày 1–2, 28–29/11). ", "Dựng stack tối thiểu trên nền tảng miễn phí đã chốt ở G0 (máy cá nhân + Docker Desktop + Ollama là phương án chính cho stack PersonalAI; Colab/Kaggle không có Docker daemon nên không chạy được compose). Chạy được ít nhất một notebook/script ví dụ của repo. Xong khi: stack chạy được hoặc có ghi chép lỗi cụ thể. Đây là CỔNG G1: nếu stack không chạy được thì quyết phương án B ngay (chạy service tối thiểu dưới dạng binary thay vì compose, hoặc mô hình nhỏ hơn Qwen2.5-3B, ghi rõ độ lệch), không kéo dài quá 2 ngày."),
    ("Bước 1.2 — P1, khói thử (30/11–2/12). ", "Dựng memory graph từ ~20 tài liệu, chạy pipeline với 20 câu hỏi; lấy ít nhất một trace đầy đủ (kế hoạch tìm kiếm, clue-query, bằng chứng truy hồi). Ghi tốc độ xây đồ thị thực đo (đối chiếu 1,63–1,67 tài liệu/phút) và latency thực đo mỗi câu (đối chiếu 136 giây/câu)."),
    ("Bước 1.3 — Đọc luận án Mở đầu + Chương 1 (xen kẽ trong tuần). ", "Đọc theo hướng dẫn ở Mục 4.5 của tài liệu tóm tắt; ghi chú 1 trang + 3 câu hỏi đầu tiên về luận án."),
])
h2("Tuần 2 — PersonalAI 2.0, P2 + P3, báo cáo giữa kỳ (5–11/12)")
numbered([
    ("Bước 2.1 — P2, tái hiện mini (5–8/12). ", "Mở rộng graph đủ cho 100 câu HotpotQA đầu tiên; chạy cấu hình BS+NR có plan enhancement, không tiền xử lý câu hỏi. Chấm bằng LLM-as-a-Judge (Qwen2.5-7B local). Xong khi: có bảng điểm 100 câu đặt cạnh cột HotpotQA 0,70 của Bảng III."),
    ("Bước 2.2 — P3, ablation một biến (9–10/12). ", "Trên cùng 100 câu và cùng graph: tắt plan enhancement, rồi đổi thuật toán duyệt sang BS+WC. Xong khi: có bảng 3 cấu hình và kết luận một câu về plan enhancement, đối chiếu Bảng VI (0,67 bật so với 0,50 tắt)."),
    ("Bước 2.3 — Phân tích lỗi (10/12). ", "Phân nhóm 10 câu sai (không tìm thấy bằng chứng / kế hoạch sai / tổng hợp sai); giữ lại một trace chạy đúng và một trace chạy sai để đính kèm báo cáo."),
    ("Bước 2.4 — Viết báo cáo giữa kỳ, Triệu duyệt rồi mới gửi (11/12). ", "Theo khung Mục 10 của tài liệu tóm tắt: câu phạm vi trước, rồi cấu hình, kết quả, phân tích lỗi, phần chưa làm, giờ GPU miễn phí thực dùng, phần luận án đã đọc + câu hỏi. Đây là CỔNG G2: Triệu duyệt bản nháp; chỉ gửi cho thầy sau khi Triệu đồng ý. Hạn gửi: trước tối 11/12 để không đụng hạn slide CSCHTTT 12/12."),
])
h2("Tuần 3 — TKG-Thinker, T0 + Tầng A (12–18/12)")
numbered([
    ("Bước 3.1 — T0, sửa lỗi repo (12–13/12). ", "Sửa 4 lỗi: tên file tkg_retriever_sever.py; thống nhất đường dẫn index và corpus; tự viết script build index cho e5; thống nhất topk=15 theo bài báo. Chọn một retriever cho mỗi bảng kết quả (e5 theo bài hay BGE theo script repo) và ghi rõ. Xong khi: retriever service trả đúng top-k bộ bốn cho 5 câu thử."),
    ("Bước 3.2 — Tầng A, đánh giá mô hình nền (14–17/12). ", "Chạy Qwen2.5-7B-Instruct chưa huấn luyện, prompting theo instruction.txt của repo, trên 200 câu test MULTITQ phân tầng theo loại câu hỏi; tính Hits@1 bằng exact match. Vòng lặp suy luận tự viết, ghi nhãn rõ là harness của sinh viên. Xong khi: có bảng kết quả ghi nhãn “mô hình nền, không huấn luyện — không phải kết quả TKG-Thinker” + 5 trace mẫu."),
    ("Bước 3.3 — Đọc luận án Chương 3 + Chương 4 (xen kẽ). ", "Ghi chú theo chương + hoàn thiện bộ câu hỏi cho thầy/cô (Mục 11 của tài liệu tóm tắt). Tuần này nhẹ quanh ngày 16/12 vì Triệu thuyết trình CSCHTTT — Tầng A được phép dời 1–2 ngày (xem Mục 5)."),
])
h2("Tuần 4 — Tầng B (quyết định) + tổng hợp + báo cáo cuối (19–25/12)")
numbered([
    ("Bước 4.1 — Quyết định Tầng B (19/12). ", "Chỉ mở khi Tầng A xong và còn đủ hạn mức miễn phí trong tuần (giờ GPU Colab/Kaggle). Đây là CỔNG G3: Triệu chốt có chạy SFT+GRPO mini không, với trần giờ GPU bằng văn bản; vượt trần thì dừng và báo cáo dở dang."),
    ("Bước 4.2 — Chạy Tầng B nếu qua cổng, hoặc đào sâu Tầng A nếu không (20–22/12). ", "Tầng B: SFT nhỏ (ưu tiên LoRA) trên tập quỹ đạo tự xây + GRPO vài trăm prompt, 1 GPU. Nếu không chạy Tầng B: thêm 200 câu CronQuestions cho Tầng A. Xong khi: có đường cong reward (Tầng B) hoặc bảng CronQuestions (Tầng A mở rộng), mọi số ghi nhãn “run mini quy mô nhỏ”."),
    ("Bước 4.3 — Tổng hợp 3 tài liệu (23/12). ", "Bảng nối pipeline xây → hoàn thiện → khai thác; 5 hướng khóa luận kết hợp (Mục 5 của tài liệu tóm tắt); câu hỏi cho thầy."),
    ("Bước 4.4 — Viết báo cáo cuối, Triệu duyệt rồi mới gửi (24–25/12). ", "Cùng khung Mục 10, đủ 2 bài + giờ GPU miễn phí thực dùng + phần chưa làm được và lý do + phần luận án + hướng khóa luận đề xuất. CỔNG G2 áp dụng lại: chỉ gửi sau khi Triệu duyệt."),
])
h2("Tuần 5 — Thử nghiệm nhỏ theo luận án, tùy chọn (26/12–1/1)")
numbered([
    ("Bước 5.1 — Chạy DE-RotatE-sinc trên subset ICEWS14 (26–30/12). ", "Dùng mã nguồn của Goel và cộng sự, chạy DE-SimplE gốc làm baseline rồi DE-RotatE-sinc, trên Colab/Kaggle miễn phí ($0). Ghi rõ mọi khác biệt so với cấu hình của luận án. Chỉ trích số Bảng 4.7/4.8 sau khi đã hỏi lại tác giả (CỔNG G4) hoặc quyết định trích kèm số bảng."),
    ("Bước 5.2 — Hoàn thiện và đóng gói (31/12–1/1). ", "Gộp kết quả tuần 5 vào báo cáo cuối (phụ lục) nếu có; đóng gói toàn bộ log, bảng số, script chạy lại được."),
])

h1("4. Năm cổng dừng — việc duy nhất Triệu phải quyết")
table(["Cổng", "Khi nào", "Triệu quyết gì", "Nếu không qua thì sao"], [
    ["G0 — Nền tảng miễn phí (đã quyết 22/11)", "Cuối Giai đoạn 0 (27/11)", "Không dùng Modal nữa. Chốt nền tảng miễn phí cụ thể cho từng pha (máy cá nhân + Docker/Ollama cho stack PersonalAI; Colab/Kaggle miễn phí cho Tầng A/B và tuần 5) dựa trên báo cáo sẵn sàng.", "Nếu nền tảng miễn phí chưa đủ (ví dụ máy cá nhân thiếu RAM/GPU cho Qwen2.5-7B), dừng pha đó và báo cáo phương án thay thế — không tự ý quay lại Modal."],
    ["G1 — Stack chạy được?", "Cuối P0 (29/11)", "Stack PersonalAI chạy được trên nền tảng đã chốt chưa? Nếu không, chọn phương án B (máy cá nhân, mô hình nhỏ hơn) hay dừng bài này?", "Không kéo dài quá 2 ngày. P1 không bắt đầu khi P0 chưa có đáp án."],
    ["G2 — Duyệt báo cáo", "11/12 và 24–25/12", "Duyệt bản nháp báo cáo giữa kỳ và báo cáo cuối; sửa gì trước khi gửi thầy?", "Không gửi gì cho thầy khi chưa duyệt. Báo cáo chờ ở dạng nháp."],
    ["G3 — Hạn mức miễn phí Tầng B", "19/12", "Có chạy SFT+GRPO mini trên Colab/Kaggle miễn phí không, trần bao nhiêu giờ GPU trong tuần?", "Không chạy Tầng B; đào sâu Tầng A (thêm 200 câu CronQuestions) thay thế."],
    ["G4 — Số liệu luận án", "Trước khi trích số Chương 2 hoặc Bảng 4.7/4.8", "Đã hỏi lại tác giả chưa, hay trích kèm số bảng và cảnh báo?", "Chỉ nêu nhận định định tính + số kèm số bảng; không tự sửa số."],
])
p("Ngoài 5 cổng trên, Triệu không cần làm gì thêm trong lịch này, trừ một việc nhỏ ở Giai đoạn 0: cho Muse biết cấu hình máy cá nhân (RAM, có GPU không, hệ điều hành, đã cài Docker Desktop chưa) nếu được hỏi — vì stack PersonalAI chạy trên máy cá nhân, và câu trả lời này quyết định P0 chạy được hay phải đổi phương án.")

h1("5. Xung đột lịch đã biết — lịch này né thế nào")
bullets([
    "Tuần thi 23–26/11: Xác suất thống kê + Phương pháp số thi 18:00 thứ Hai 23/11; Tín hiệu và hệ thống thi 18:00 thứ Năm 26/11. Giai đoạn 0 chạy nền trong tuần này, không lấy thời gian ôn thi của Triệu.",
    "Hạn đăng ký thăm Foxconn: thứ Hai 30/11. Tuần 1 bắt đầu 28/11 nhưng P0 là việc của Muse; Triệu chỉ cần nhớ hạn Foxconn, không ảnh hưởng lịch làm.",
    "Hạn nộp slide CSCHTTT: tối thứ Bảy 12/12 (qua Zalo cho Đào Bá Anh Quân). Báo cáo giữa kỳ chốt gửi trước tối 11/12 để không dồn hai việc vào một tối.",
    "Thuyết trình CSCHTTT: thứ Tư 16/12. Tuần 3 được thiết kế nhẹ: Tầng A cho phép dời 1–2 ngày, phần đọc Chương 3–4 có thể đọc trước từ tuần 2 nếu Triệu rảnh.",
    "Thi cuối kỳ môn CSCHTTT (INT3201) đã chuyển sang đợt 2, chưa có ngày mới. Nếu Phòng Đào tạo công bố ngày thi mới rơi vào lịch này, lịch sẽ dời tương ứng — Triệu chỉ cần nhắn một câu, Muse dời cả lịch.",
])

h1("6. Chi phí — $0 toàn bộ, và giới hạn của các nền tảng miễn phí")
p("Quyết định 22/11/2026: không dùng Modal nữa, toàn bộ lịch này chạy bằng công nghệ miễn phí, $0 ở mọi bước. Số dư Modal còn khoảng $1,67 (kiểm tra 21/11) sẽ không được dùng. Các nền tảng miễn phí thay thế — và giới hạn thật của chúng: máy cá nhân của Triệu + Docker Desktop + Ollama chạy được stack PersonalAI (14 service) và LLM Qwen2.5-7B local, nhưng phụ thuộc RAM/GPU của máy (Qwen2.5-7B lượng tử hóa Q4 cần khoảng 5–6 GB RAM; chạy mượt hơn nếu máy có GPU); Google Colab miễn phí cho GPU T4 16 GB nhưng phiên giới hạn khoảng 12 giờ và không có Docker daemon nên không chạy được docker-compose; Kaggle miễn phí cho GPU P100 16 GB, 30 giờ GPU/tuần, phiên 9 giờ, cũng không có Docker. Vì vậy stack PersonalAI bắt buộc chạy trên máy cá nhân (hoặc VM có Docker), còn suy luận/huấn luyện mini của TKG-Thinker và tuần 5 chạy trên Colab/Kaggle, chia nhỏ run để vừa phiên.")
p("Chưa biết và phải kiểm tra lại ở Bước 0.5: hạn mức miễn phí hiện tại của Colab/Kaggle. Cấu hình máy cá nhân của Triệu (RAM, GPU, hệ điều hành, đã cài Docker Desktop chưa) ĐỂ SAU theo quyết 22/11 20:25 — ghi là CHỜ THÔNG TIN, không chặn các bước khác. Các ước tính đô la trong lộ trình cũ (phần lõi 12–20 USD, Tầng B 13–21 USD) không còn áp dụng — lịch này không có chi phí tiền, chỉ có chi phí thời gian và giờ GPU miễn phí. Quy tắc dừng trong suốt lịch: mỗi pha ghi giờ GPU miễn phí thực dùng và thời gian chạy thực tế vào cùng một bảng theo dõi; một run dài phải chia thành nhiều phiên vừa giới hạn (Colab ~12 giờ, Kaggle 9 giờ), lưu checkpoint giữa các phiên; không chạy nối hai run lớn trong cùng một ngày khi chưa xem log của run trước; Tầng B chỉ bắt đầu khi có trần giờ GPU bằng văn bản. Không dùng API trả phí (GPT-4o) ở bất kỳ bước nào; bước sinh quỹ đạo SFT dùng teacher local hoặc tự viết quỹ đạo từ dữ liệu có sẵn.")

h1("7. Nếu muốn đổi nhịp")
p("Lịch này là đề xuất neo theo ngày thật; Triệu đổi được bằng một câu. Ví dụ: muốn bắt đầu PersonalAI sớm hơn (ngay sau thi 26/11 thay vì 28/11) thì Tuần 1 dời lên 27/11; muốn bỏ Tuần 5 thì lịch kết thúc ở báo cáo cuối 25/12; muốn làm TKG-Thinker trước PersonalAI thì đổi thứ tự hai khối tuần và báo cáo giữa kỳ đổi thành báo cáo TKG-Thinker. Mỗi lần đổi, Muse cập nhật lại tài liệu lịch này và báo cáo các ngày mới — không cần làm lại từ đầu.", italic=True)

doc.save(OUT)
print("saved:", OUT)
