# -*- coding: utf-8 -*-
"""Build: Tom tat va ke hoach 3 tai lieu thay Thuy giao (.docx).
Sources: verification notes 12/11/2026 in hidden_files/ (personalai, tkg-thinker, thesis).
All numbers copied from those notes; nothing invented here."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUT_DIR = os.path.expanduser("~/workspace/goals/graduation-thesis-supervisor-search/files/tom-tat-va-ke-hoach-3-tai-lieu")
OUT = os.path.join(OUT_DIR, "tom-tat-va-ke-hoach-3-tai-lieu.docx")
os.makedirs(OUT_DIR, exist_ok=True)

doc = Document()
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(12)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.15
for s in doc.sections:
    s.top_margin = Cm(2.0); s.bottom_margin = Cm(2.0)
    s.left_margin = Cm(2.5); s.right_margin = Cm(2.0)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def h1(text):
    p = doc.add_heading(text, level=1)
    for r in p.runs: r.font.size = Pt(14)
    return p

def h2(text):
    p = doc.add_heading(text, level=2)
    for r in p.runs: r.font.size = Pt(13)
    return p

def h3(text):
    p = doc.add_heading(text, level=3)
    for r in p.runs: r.font.size = Pt(12)
    return p

def p(text, bold_prefix=None, italic=False):
    par = doc.add_paragraph()
    if bold_prefix:
        r = par.add_run(bold_prefix); r.bold = True
    r = par.add_run(text); r.italic = italic
    return par

def bullets(items):
    for it in items:
        par = doc.add_paragraph(style="List Bullet")
        if isinstance(it, tuple):
            r = par.add_run(it[0]); r.bold = True
            par.add_run(it[1])
        else:
            par.add_run(it)

def numbered(items):
    for it in items:
        par = doc.add_paragraph(style="List Number")
        if isinstance(it, tuple):
            r = par.add_run(it[0]); r.bold = True
            par.add_run(it[1])
        else:
            par.add_run(it)

def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, htxt in enumerate(headers):
        hdr[i].text = ""
        par = hdr[i].paragraphs[0]
        r = par.add_run(htxt); r.bold = True; r.font.size = Pt(11)
        shade(hdr[i], "D9E2F3")
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            par = cells[i].paragraphs[0]
            r = par.add_run(str(val)); r.font.size = Pt(11)
    doc.add_paragraph()
    return t

def note(text):
    par = doc.add_paragraph()
    r = par.add_run("Lưu ý: "); r.bold = True; r.italic = True
    r2 = par.add_run(text); r2.italic = True
    return par

# ---------- Footer with page number ----------
def add_footer():
    for s in doc.sections:
        ftr = s.footer
        par = ftr.paragraphs[0]
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = par.add_run("Tóm tắt và kế hoạch 3 tài liệu thầy giao  •  Lê Quốc Triệu  •  Trang ")
        r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
        fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
        fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
        par._p.append(fld1); par._p.append(instr); par._p.append(fld2)
add_footer()

# ---------- Title ----------
title = doc.add_paragraph(); title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("TÓM TẮT VÀ KẾ HOẠCH LÀM VIỆC"); r.bold = True; r.font.size = Pt(16)
sub = doc.add_paragraph(); sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run("Ba tài liệu PGS.TS Hà Quang Thụy giao trong quá trình xin hướng dẫn khóa luận tốt nghiệp"); r.italic = True; r.font.size = Pt(12)
sub2 = doc.add_paragraph(); sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run("PersonalAI 2.0  •  TKG-Thinker  •  Luận án Tiến sĩ về hoàn thiện đồ thị tri thức (TS. Nguyễn Thị Thùy Anh)")
r.bold = True; r.font.size = Pt(12)

table(["Hạng mục", "Nội dung"], [
    ["Người thực hiện", "Lê Quốc Triệu — K69, Hệ thống thông tin, VNU-UET"],
    ["Bối cảnh", "Thầy Thụy giao thử nghiệm PersonalAI 2.0 + luận án Tiến sĩ (mail 13:59, 10/11/2026) và TKG-Thinker (mail 14:16, 10/11/2026, CC TS. Nguyễn Thị Thùy Anh). Thầy nói sẽ trực tiếp hướng dẫn; việc nhận chính thức vẫn gắn với thử nghiệm 2 bài + báo cáo lại."],
    ["Ngày lập tài liệu", "12/11/2026. Toàn bộ số liệu kiểm chứng lại từ nguồn gốc ngày 12/11/2026 (arXiv/ACL, repo GitHub, file luận án gốc)."],
    ["Quan hệ với tài liệu cũ", "Tài liệu này thay thế phần tóm tắt số liệu của Lộ trình thử nghiệm 2 bài ngày 10/11/2026 ở những điểm nêu tại Mục 6. Lộ trình cũ vẫn giữ nguyên thứ tự làm việc và khung báo cáo; các điểm cũ sai hoặc thiếu được sửa tại đây."],
    ["Nguyên tắc xuyên suốt", "Chỉ gọi là “tái hiện” khi chạy lại đúng phương pháp của bài trên dữ liệu của bài. Chạy mô hình nền không huấn luyện thì gọi là “đánh giá suy luận”. Không bịa số, không trích số ngoài bảng đã kiểm chứng, không trích số luận án đã ghi cảnh báo khi chưa hỏi lại tác giả."],
])

h1("1. Bức tranh chung: ba tài liệu là ba khâu của một pipeline tri thức")
p("Ba tài liệu cùng xoay quanh một đối tượng là đồ thị tri thức (knowledge graph, KG), nhưng ở ba khâu khác nhau: xây dựng đồ thị từ văn bản, hoàn thiện đồ thị cho đầy và đúng hơn, và khai thác đồ thị để trả lời câu hỏi. Hiểu theo pipeline “xây dựng → hoàn thiện → khai thác” thì: PersonalAI 2.0 xây KG từ tài liệu rồi truy hồi trên đó để trả lời; luận án của cô Anh nghiên cứu cách điền các tri thức còn thiếu vào KG (hoàn thiện đồ thị tri thức, KGC); TKG-Thinker huấn luyện một agent suy luận nhiều bước trên KG có thêm yếu tố thời gian. Một KG xây từ tài liệu tất yếu thiếu và nhiễu, nên khâu hoàn thiện của luận án có thể đứng trước khâu truy hồi của PersonalAI 2.0; và một agent như TKG-Thinker chỉ suy luận tốt khi đồ thị nó duyệt đủ đầy và đúng khoảng thời gian. Mối nối này là cơ sở cho các hướng khóa luận kết hợp ở Mục 5.")
table(["Tiêu chí", "PersonalAI 2.0", "TKG-Thinker", "Luận án cô Anh"], [
    ["Bài toán", "Hỏi–đáp trên KG: GraphRAG có lập kế hoạch tìm kiếm và duyệt graph lặp", "Hỏi–đáp trên KG thời gian (TKGQA): sự kiện dạng bộ bốn (chủ thể, quan hệ, đối tượng, thời gian)", "Hoàn thiện đồ thị tri thức: dự đoán liên kết còn thiếu (tĩnh, đa phương thức, thời gian)"],
    ["Trạng thái công bố", "Preprint arXiv:2605.13481; v1 13/05/2026, v5 06/11/2026; chưa qua phản biện", "EMNLP 2026 Main, tr. 3512–3533; arXiv:2602.05818 v2 07/02/2026; đã qua phản biện", "Luận án Tiến sĩ, ĐHQGHN–UET, 2025; 4 công trình KSE 2022, ACIIDS 2023, IJCRS 2023, KSE 2024"],
    ["Phương pháp lõi", "Trích entity → khớp đỉnh → sinh clue-query → duyệt graph (BeamSearch, WaterCircles) → cải tiến kế hoạch. Không huấn luyện", "Vòng think–action–observation với 5 công cụ thời gian; SFT cold-start bằng quỹ đạo GPT-4o, rồi RL (GRPO/PPO) với reward 3 thành phần", "3 cải tiến thay thành phần: BERT/FastText-GRU-KGC; ViT/T5-ViT-AdaMF-MAT; DE-RotatE/DE-RotatE-sinc"],
    ["Mô hình / dữ liệu chính", "Qwen2.5-7B + multilingual-e5-large; 5 benchmark: NQ, TriviaQA, HotpotQA, 2WikiMultihopQA, MuSiQue", "Qwen2.5-7B, Llama3-8B, Qwen3-4B-Instruct; MULTITQ, CronQuestions (+ TimelineKGQA ở phụ lục)", "OlpBench/ReVerb/FB15K-237/WN18RR; DB15K/MKG-W/MKG-Y; ICEWS14/ICEWS05-15/GDELT"],
    ["Phần cứng gốc", "1 máy: TITAN RTX 24 GB, 80 lõi CPU, 504 GB RAM; LLM chạy local qua Ollama", "8× NVIDIA A800 80 GB", "Google Colab (K80/T4) và Kaggle (P100) — quy mô sinh viên làm được"],
    ["Repo / mã nguồn", "github.com/Dzigen/PersonalAI — 1.580 commit, 2 sao, Apache-2.0; Quick Start còn TODO", "github.com/carryTatum/TKG-Thinker — 6 commit, 4 sao; thiếu data, SFT, checkpoint", "Không kèm link mã nguồn; Ch.3 xây trên mã AdaMF-MAT, Ch.4 dựa trên mã của Goel và cộng sự"],
    ["Việc thử khả thi", "Tái hiện suy luận ở quy mô nhỏ (đồ thị nhỏ + 20–100 câu) + ablation plan enhancement", "Tầng A: đánh giá mô hình nền không huấn luyện. Tầng B (tùy chọn): SFT+GRPO mini. Tái hiện đầy đủ: không khả thi", "Đọc hiểu + đặt câu hỏi xác minh; tùy chọn: thử nghiệm nhỏ Ch.4 trên ICEWS14 (miễn phí, Colab/Kaggle)"],
])
p("Thứ tự làm việc giữ như lộ trình ngày 10/11/2026: PersonalAI 2.0 trước (tuần 1–2), TKG-Thinker sau (tuần 3–4), luận án đọc xen kẽ suốt quá trình và có thêm một tuần 5 tùy chọn cho thử nghiệm nhỏ theo hướng của luận án. Lý do giữ thứ tự này: PersonalAI 2.0 không đòi hỏi nền học tăng cường và cho kết quả báo cáo sớm nhất; TKG-Thinker cần nền RL và dữ liệu SFT mà repo không có, nên phải đi sau; luận án là tài liệu đọc, càng đọc sớm càng hiểu nền chung, nhưng phần thử nghiệm theo luận án chỉ nên quyết định sau khi đã đọc kỹ và hỏi rõ các điểm số liệu còn mâu thuẫn (Mục 4.5). Thầy chưa cho hạn chót; lịch trong tài liệu này là nhịp tự đặt, với hai điểm báo cáo: giữa kỳ cuối tuần 2 và báo cáo cuối sau tuần 4 (hoặc tuần 5 nếu làm thêm phần luận án).")

h1("2. PersonalAI 2.0 — GraphRAG có lập kế hoạch tìm kiếm")
h2("2.1. Thông tin đã kiểm chứng")
bullets([
    ("Tiêu đề: ", "“PersonalAI 2.0: Enhancing knowledge graph traversal/retrieval with planning mechanism for Personalized LLM Agents”. 11 tác giả (Mikhail Menschikov và cộng sự), thuộc Skoltech, SberAI, Huawei, Sber, MISIS, Sberbank, AIRI (Moscow)."),
    ("Phiên bản: ", "arXiv:2605.13481, v1 ngày 13/05/2026, bản mới nhất v5 ngày 06/11/2026. Preprint, chưa qua phản biện; trang arXiv không ghi venue. Bài tiền nhiệm PAI-1 mới là bản đã đăng (IEEE Access 2026)."),
    ("Dị thường: ", "header của bản HTML v5 ghi DOI 10.48550/arXiv.2506.17001 — một arXiv ID khác, có vẻ là lỗi leftover của template. Không trích DOI này."),
    ("Code: ", "https://github.com/Dzigen/PersonalAI (ghi trong Abstract và §IV-C của bài báo)."),
])
h2("2.2. Bài toán, nói đơn giản")
p("LLM giỏi viết văn nhưng hay bịa fact khi cần kiến thức chuyên sâu. GraphRAG khắc phục bằng cách tra cứu một đồ thị tri thức trước khi trả lời. Nhưng các hệ GraphRAG hiện có thường tra cứu tĩnh, một lượt: lấy entity trong câu hỏi, đi vài bước trên đồ thị, xong. Với câu hỏi multi-hop (cần nối nhiều mảnh kiến thức, ví dụ hai bộ phim có đạo diễn cùng quốc tịch không), tra cứu một lượt thường thiếu thông tin ở các bước sau, vì bước sau phụ thuộc đáp án của bước trước. PAI-2 đề xuất lập kế hoạch tìm kiếm rồi vừa tìm vừa sửa kế hoạch: mỗi bước trích entity, khớp đỉnh trong đồ thị, sinh “clue-query”, duyệt đồ thị, tóm tắt kiến thức, rồi quyết định đã đủ trả lời chưa; nếu chưa thì sửa các bước còn lại. Không có huấn luyện nào cả: LLM được giữ frozen, toàn bộ phương pháp là prompting + retrieval + duyệt đồ thị.")
h2("2.3. Phương pháp từng bước (§III và Phụ lục A, bản v5)")
h3("Xây đồ thị bộ nhớ (Memorize pipeline) — bài báo không trình bày chi tiết")
p("Bản v5 không trình bày chi tiết pipeline trích xuất trong thân bài mà dùng lại thuật toán xây dựng của PAI-1. Những gì bài báo cho biết: từ mỗi văn bản thô, LLM trích xuất triple, tạo 3 loại đỉnh là object (thực thể), thesis (mệnh đề/khẳng định) và episodic (ký ức theo từng tài liệu/sự kiện); đồ thị là heterogeneous + attributed, có cả hyperedge kế thừa từ PAI-1. Chống trùng lặp bằng exact string match trên thuộc tính text của triple — hệ quả là cùng một kiến thức diễn đạt khác nhau sẽ tạo ra các subgraph rời nhau, không chung đỉnh. Đây là một hạn chế quan trọng, vì nó giải thích vì sao cần nhiều clue-query (Mục 2.5, RQ3).")
h3("QA pipeline (Algorithm 1, Phụ lục A)")
numbered([
    ("Bước 0 — Tiền xử lý câu hỏi (§III-A): ", "Q = Decompose(Enhance(Denoise(q))). Denoise sửa lỗi cú pháp và bỏ stop words; Enhance sửa ngữ pháp, dùng thuật ngữ chính xác, mở rộng nghĩa; Decompose tách câu hỏi composite thành các sub-question độc lập. Lưu ý: ablation cho thấy tắt hết tiền xử lý lại tốt nhất (Mục 2.5)."),
    ("Bước 1 — Khởi tạo kế hoạch (§III-B): ", "với mỗi sub-question, LLM sinh kế hoạch ban đầu là một dãy các bước tìm kiếm dạng câu hỏi ngôn ngữ tự nhiên. Số bước tối đa S_m = 8 trong thí nghiệm chính."),
    ("Bước 2 — Trích entity và khớp đỉnh (Entity Grounding): ", "LLM trích named entity cho mỗi bước, mỗi entity khớp với tối đa V_m đỉnh object bằng dense embedding similarity + sparse BM25. Giá trị số của V_m không tìm thấy trong bản văn v5 đã đọc — có thể nằm trong code/config của repo, phải kiểm tra khi chạy."),
    ("Bước 3 — Sinh clue-query: ", "tổ hợp tuyến tính các nhóm đỉnh đã khớp, chọn top C_m nhóm; LLM sinh C_m clue-query, mỗi clue-query là cách diễn đạt lại bước tìm kiếm theo một nhóm đỉnh cụ thể. C_m được khảo sát từ 1 đến 8."),
    ("Bước 4 — Duyệt đồ thị và lọc triple: ", "mỗi clue-query dẫn một lượt duyệt độc lập qua hàm KGraphTraverse. Bài báo nói rõ KGraphTraverse dùng lại các thuật toán có sẵn của PAI-1 — BeamSearch, WaterCircles, NaiveRetriever — và cơ chế planning chỉ quyết định clue-query và đỉnh bắt đầu đưa vào chúng, chứ không sửa bản thân các thuật toán duyệt. Hai tổ hợp được dùng là “BS + WC” và “BS + NR”. Ở bước lọc triple thì loại bỏ triple kiểu episodic; các triple còn lại xếp hạng theo embedding similarity với clue-query, giữ top F_m (giá trị số của F_m cũng không tìm thấy trong bản văn v5)."),
    ("Bước 5 — Tổng hợp kiến thức 2 tầng: ", "LLM sinh một “clue-answer” cho mỗi clue-query từ các triple đã lọc, rồi tóm tắt các clue-answer theo bước thành kiến thức của bước đó."),
    ("Bước 6 — Lặp và cải tiến kế hoạch (plan enhancement): ", "LLM phân loại xem kiến thức tích lũy đã đủ sinh đáp án chưa. Nếu đủ thì sinh đáp án; nếu chưa thì quyết định kế hoạch có cần sửa không, và sửa các bước chưa làm hoặc thêm bước mới dựa trên kiến thức vừa thu được. Vượt quá số bước tối đa mà vẫn chưa đủ thì trả về “No Answer”."),
    ("Bước 7 — Gộp đáp án: ", "LLM gộp đáp án của các sub-question thành đáp án cuối cho câu hỏi gốc."),
])
p("Siêu tham số duyệt đồ thị (Phụ lục D): BeamSearch max_depth=3, max_paths=18, mean_alpha=0,75, threshold=0,5, fetch_n=50; WaterCircles hyper_num=15, episodic_num=15, chain_triplets_num=25, other_triplets_num=6; NaiveRetriever max_k=50. Cách hoạt động bên trong của BeamSearch/WaterCircles không được mô tả trong bài này — phải đọc PAI-1, không bịa mô tả. Cài đặt suy luận: num_predict=2048, seed=42, top_k=1, temperature=0,0 cho cả xây đồ thị và QA, cho cả PAI-2 lẫn baseline; cache bật trong thí nghiệm.")
h2("2.4. Kết quả chính (bản v5, Qwen2.5 7B + multilingual-e5-large)")
p("Metric chính là LLM-as-a-Judge: judge là Qwen2.5 7B (cùng họ model với generator — tức tự chấm, cần nêu rõ khi báo cáo), prompt chứa câu hỏi + đáp án chuẩn + đáp án sinh ra, chấm 1/0, lấy accuracy. Judge được kiểm chứng với người trên 1.500 đáp án, 3 annotator: Krippendorff’s alpha trung bình 0,93, raw agreement 0,95, Pearson r 0,88, Cohen’s kappa 0,88 (Phụ lục G); judge hơi khắt khe hơn người (thấp hơn 0,02–0,03). Quy mô đánh giá: RQ1 dùng 1.000 cặp QA cho NQ, HotpotQA, 2WikiMultihopQA, MuSiQue và 500 cho TriviaQA; RQ2–RQ5 dùng 100 cặp đầu tiên mỗi benchmark. Các Bảng IV–VII là trên tập 100 câu, không được trộn với Bảng III.")
table(["Phương pháp (Bảng III, RQ1)", "Embedder", "NQ", "TriviaQA", "HotpotQA", "2Wiki", "MuSiQue", "Trung bình"], [
    ["LightRAG", "bge-m3", "0,77", "0,67", "0,63", "0,37", "0,32", "0,55"],
    ["LightRAG", "m-e5-large", "0,83", "0,75", "0,69", "0,34", "0,33", "0,59"],
    ["RAPTOR", "multi-qa-mpnet", "0,70", "0,72", "0,49", "0,20", "0,21", "0,46"],
    ["RAPTOR", "m-e5-large", "0,69", "0,73", "0,55", "0,26", "0,23", "0,49"],
    ["HippoRAG 2", "contriever", "0,79", "0,80", "0,70", "0,56", "0,33", "0,63"],
    ["HippoRAG 2", "m-e5-large", "0,79", "0,79", "0,72", "0,50", "0,32", "0,62"],
    ["PAI-1", "m-e5-large", "0,55", "0,70", "0,53", "0,31", "0,21", "0,46"],
    ["PAI-2 không tiền xử lý câu hỏi", "m-e5-large", "0,72", "0,77", "0,70", "0,61", "0,42", "0,64"],
    ["PAI-2 có tiền xử lý câu hỏi", "m-e5-large", "0,70", "0,75", "0,62", "0,65", "0,39", "0,62"],
])
note("Con số “+9 điểm phần trăm” cần nói đúng: 9 điểm là trung bình của (0,65 − 0,56) trên 2WikiMultihopQA và (0,42 − 0,33) trên MuSiQue so với HippoRAG 2 (contriever), lấy cấu hình tốt nhất từng benchmark — 2Wiki lấy hàng “có tiền xử lý”, MuSiQue lấy hàng “không tiền xử lý”. Nếu dùng một cấu hình duy nhất (không tiền xử lý) thì mức hơn là +5 điểm và +9 điểm, trung bình +7 điểm. Bài báo khẳng định khác biệt có ý nghĩa thống kê (McNemar paired test, p < 0,05). Ngược lại, PAI-2 thua HippoRAG 2 trên NQ 7 điểm (0,72 so với 0,79, p < 0,05), TriviaQA 3 điểm và HotpotQA 2 điểm (không có ý nghĩa thống kê). PAI-2 hơn PAI-1 trung bình 18 điểm (0,64 so với 0,46).")
p("Bảng VIII (precision/recall của retrieval triple, 3 benchmark): PAI-2 đạt recall trung bình 0,35 so với PAI-1 là 0,21 (+14 điểm), nhưng precision 0,13 so với 0,26 (giảm một nửa) — PAI-2 đánh đổi precision lấy recall. Quy mô subset dữ liệu (Bảng II): NQ 2.000 QA/3.970 tài liệu; TriviaQA 500/4.925; HotpotQA 2.000/3.933; 2Wiki 2.000/4.596; MuSiQue 1.931/4.185.")
h2("2.5. Ablation và hạn chế nêu trong bài báo")
bullets([
    ("RQ2 — Số bước tìm kiếm tối đa (Bảng IV, 100 câu): ", "trung bình 2 bước 0,63 → 4 bước 0,66 → 8 bước 0,67 → 12 và 16 bước vẫn 0,67. Khuyến nghị tối đa 8 bước; câu single-hop (TriviaQA) chỉ cần 2–4 bước."),
    ("RQ3 — Số clue-query mỗi bước (Bảng V, 100 câu): ", "tăng từ 1 lên 8 clue-query cho gain trung bình 3 điểm (0,64 → 0,67). Giải thích: cùng kiến thức nằm ở nhiều subgraph rời nhau do chống trùng lặp bằng exact match."),
    ("RQ4 — Plan enhancement (Bảng VI, 100 câu): ", "BS+NR: bật 0,67 so với tắt 0,50. NR-only: bật 0,66 so với tắt 0,47. BS+WC: bật 0,67 so với tắt 0,48. Tắt cơ chế này làm giảm trung bình 18 điểm. Đây là đóng góp chính của bài và là ablation rẻ nhất, có giá trị nhất cho việc thử nghiệm."),
    ("RQ5 — Tiền xử lý câu hỏi (Bảng VII, 100 câu): ", "tắt cả 3 thao tác đạt trung bình cao nhất 0,66; bật cả 3 chỉ 0,59. Denoising đơn lẻ tốt nhất cho NQ (0,67); Decomposition đơn lẻ tốt nhất cho 2Wiki (0,71). Khuyến nghị của tác giả: dùng chung thì không tiền xử lý hoặc chỉ denoising; multi-hop thì bật decomposition; tránh bật cả 3 cùng lúc. Kết quả này đi ngược trực giác “tiền xử lý giúp ích” nên đáng báo cáo thẳng với thầy."),
    ("MINE-1 (Phụ lục I): ", "PAI-2 đạt 89% information-retention với Qwen2.5 7B + multilingual-e5-large (chỉ nhận đỉnh object + thesis, theo setup MINE), cao nhất trong Bảng XXI; Wikontic tốt nhất 86%, KGGen tốt nhất 73%. Caption của Hình 4 ghi Wikontic 28% và KGGen 39% — đó là khi so cùng tầng model nhỏ, không phải mức tốt nhất của chúng; đừng trích “89% so với 28%” như một so sánh công bằng tuyệt đối. Nhận cả 3 loại đỉnh thì Qwen2.5 7B đạt 96%; chỉ episodic đã 93% — tức 89% là con số theo protocol hạn chế, không phải cực đại."),
    ("Hạn chế tự nêu (§VIII): ", "phụ thuộc LLM backbone; ontology đơn giản, đỉnh object thiếu định nghĩa form, thông tin thời gian phải chuyển thành text, exact match gây nhân bản triple đồng nghĩa; lợi ích của planning hạn chế ở câu single-hop, lỗi khớp entity lan truyền, BeamSearch/WaterCircles có thể bỏ sót đỉnh ở vùng đồ thị thưa; và chi phí tính toán rất cao (xem dưới)."),
    ("Chi phí (Phụ lục J): ", "latency trung bình 136 giây/câu so với PAI-1 là 24 giây (5,7 lần), trung bình 42 LLM call/câu (so với 2), token prompt trung bình 37.833/câu (Bảng XXIX). Latency theo benchmark từ 85 giây (NQ) đến 200 giây (2Wiki); số call từ 28 đến 57/câu, tối đa 168. Giảm S_m từ 8 xuống 4 giảm token khoảng 2 lần. Mâu thuẫn nội bộ: §VIII ghi token prompt 39.180 so với 2.535 (15,4 lần), Bảng XXIX ghi 37.833 so với 2.415 (15,7 lần) — khi trích nên dùng Bảng XXIX và ghi chú mâu thuẫn."),
])
h2("2.6. Repo Dzigen/PersonalAI — thực trạng kiểm chứng ngày 12/11/2026")
bullets([
    ("Số liệu: ", "1.580 commit, 2 sao, 0 fork, 0 open issue, tạo 27/07/2026, cập nhật cuối 12/10/2026 (commit HEAD 82bf3ac chỉ sửa README; 5 commit gần nhất đều sửa README, không có thay đổi code gần đây). Branch mặc định master. 1 release, 33 tag. License Apache-2.0."),
    ("Release: ", "tag v2.3.7 (commit fe1e69b, 12/10) tồn tại trên repo PersonalAI. Bẫy: footnote §IV-C trong bài báo link tới github.com/Dzigen/Personal-AI/releases/tag/v2.3.7 (có gạch nối) — link này 404. Phải dùng tên repo không gạch nối. File pyproject.toml ở HEAD ghi version 2.2.1 (lạc hậu) và các URL trỏ tới tên cũ zer0o0ne/Personal-AI."),
    ("README: ", "các mục About, Quick Start, Benchmarks, Documentation, Community đều là TODO. Phần cấu trúc thư mục viết bằng tiếng Nga. README tự thừa nhận documentation và comment chưa đủ. Thư mục notebooks ví dụ ở docs/source/notebooks tồn tại thật (init_personalai.ipynb và các thư mục con knowledge_graph, mem_pipeline, qa_pipeline)."),
    ("Cấu trúc: ", "configs/, data/ (chỉ có .gitignore và qa_datasets/), debug/, deployment/, docs/, experiments/, notebooks/, scripts/deploy_kg_containers/, src/, tests/, .dvc/, pyproject.toml. Không có requirements.txt ở root (dependencies nằm ở deployment/raw_requirements.txt, requires-python >= 3.10), không có setup.py, không có thư mục models/ dù README nhắc tới, không có docker-compose.yml ở root."),
    ("Docker Compose thực tế — nặng hơn mô tả trong bài: ", "deployment/docker-compose.yaml (360 dòng) có 14 service: neo4j 5.21.0-enterprise (cần chấp nhận license agreement), blazegraph, falkordb, opensearch 2.11.0, elasticsearch 8.11.1, weaviate, qdrant, mysql, postgresql, mongo 7.0.9, redis, workspace (image cá nhân m.menschikov/workspace:v13), empty_workspace (m.menschikov/empty_workspace:v1), ollama_agent (ollama 0.24.0). Bài báo chỉ nói mỗi database chạy trong Docker container riêng cộng Ollama; compose là thực tế của repo và nặng hơn nhiều so với 6 thành phần nêu trong bài. Khả năng pull public image cá nhân chưa kiểm chứng."),
    ("DVC và dữ liệu: ", "có thư mục .dvc/; remote DVC chưa kiểm chứng (chưa mở .dvc/config), nên dữ liệu hoặc dump đồ thị dựng sẵn có lấy được qua DVC hay không là chưa rõ — đừng giả định. Subset đã tiền xử lý công bố tại HuggingFace dzigen/PAI-2_PreprocessedBenchmarks (Phụ lục C), nhưng dataset viewer bị lỗi (DatasetGenerationCastError do các file CSV khác schema) nên không load được bằng datasets mặc định; phải đọc trực tiếp từng file CSV (qa_pairs.csv, relevant_contexts.csv). Notebook tiền xử lý đầy đủ nằm ở notebooks/download_datasets/ trong repo."),
])
h2("2.7. Phạm vi tái hiện trung thực và điều chưa kiểm chứng")
p("Bản chất công việc là inference-only, không training: dựng stack, chạy Memorize pipeline xây đồ thị từ subset dữ liệu, chạy QA pipeline, chấm bằng LLM-as-a-Judge local (Qwen2.5 7B). Phần khó nhất không phải lý thuyết mà là kỹ thuật hệ thống: Docker, nhiều database, Ollama, debug code ít tài liệu, tiếng Nga. Driver theo GPU-giờ tính từ số liệu của bài báo (1 máy TITAN RTX 24 GB): xây đồ thị 35–86 giờ cho một benchmark (trung bình khoảng 47 giờ; tốc độ 1,63 tài liệu/phút ở §IV-C và 1,67 ở Bảng XII — hai số trong bài, trích phải ghi rõ nguồn), cộng khoảng 38 giờ chạy QA cho 1.000 câu (136 giây/câu) — tức 73–124 giờ cho một benchmark đầy đủ, và hơn 400 giờ cho cả 5 benchmark, không khả thi cho bài tập thử nghiệm. Mini-run 50 tài liệu + 20 câu khoảng 1–1,5 giờ; smoke test 20 tài liệu + 5 câu khoảng 0,5 giờ. Không nên nhận: tái hiện đầy đủ 5 benchmark, chạy các baseline LightRAG/RAPTOR/HippoRAG 2 để so sánh, MINE-1 đầy đủ, hay bất kỳ claim nào dạng “đạt 0,64 như bài báo” từ mini-run.")
p("Chưa kiểm chứng được: ngày của v2–v4; nội dung prompt của LLM-as-a-Judge (Phụ lục F, Bảng XIV — các ô hiển thị trống trong bản HTML v5, có thể bản PDF có nhưng chưa mở PDF, đừng trích prompt judge); giá trị số của V_m và F_m; cách hoạt động bên trong của BeamSearch/WaterCircles (xem PAI-1); remote DVC; khả năng pull image Docker cá nhân; ngôn ngữ của toàn bộ docs và comment trong code (chỉ kiểm chứng README). Không có công thức reward hay hàm loss nào trong bài này — đúng bản chất inference-only, không bịa thêm.")

h1("3. TKG-Thinker — Agent suy luận trên đồ thị tri thức thời gian bằng học tăng cường")
h2("3.1. Thông tin đã kiểm chứng")
bullets([
    ("Tiêu đề: ", "“TKG-Thinker: Towards Dynamic Reasoning over Temporal Knowledge Graphs via Agentic Reinforcement Learning”. Tác giả: Zihao Jiang, Miao Peng, Zhenyan Shan, Wenjie Xu, Ben Liu, Gong Chen, Ziqi Gao, Min Peng (Tsinghua Shenzhen, Wuhan University, HKUST Guangzhou)."),
    ("Venue: ", "EMNLP 2026, main track, đã qua phản biện; Budapest, 24–29/10/2026. Anthology ID 2026.emnlp-main.152, DOI 10.18653/2026.emnlp-main.152. Proceedings tr. 3512–3533, 22 trang."),
    ("arXiv: ", "arXiv:2602.05818, v1 nộp 05/02/2026, v2 sửa 07/02/2026. Nội dung trong tài liệu này trích từ bản ACL PDF (bản camera-ready); toàn văn PDF arXiv v2 không đọc riêng, khác biệt v1–v2 (nếu có) không kiểm tra."),
    ("Code: ", "https://github.com/carryTatum/TKG-Thinker (ghi trong Abstract của bản ACL)."),
])
h2("3.2. Bài toán, nói đơn giản")
p("TKGQA (Temporal Knowledge Graph Question Answering) là trả lời câu hỏi nhạy cảm với thời gian bằng cách tra cứu một đồ thị tri thức có thời gian (TKG). MULTITQ lưu tri thức dạng bộ bốn (subject, relation, object, timestamp), ví dụ (Luka Dončić, play for, Los Angeles Lakers, 2025-02-03). CronQuestions lưu dạng bộ năm với khoảng thời gian (start–end). Câu hỏi chứa ràng buộc thời gian phức tạp: Equal (đúng lúc t), Before/After (trước/sau t), First/Last (đầu tiên/cuối cùng), và dạng Multiple kết hợp nhiều ràng buộc (Equal Multi, After First, Before Last). Độ hạt thời gian là năm/tháng/ngày; đáp án là thực thể (Entity) hoặc thời gian (Time). Vấn đề của phương pháp cũ: LLM hay “ảo giác suy luận” — phân rã sai câu hỏi con, bỏ qua ràng buộc như before/last dù bằng chứng đã có sẵn; workflow tĩnh với prompt viết tay khiến retriever trả về bộ bốn vi phạm ràng buộc thời gian mà model không tự phát hiện và sửa được, vì không có tối ưu hóa qua tương tác động với môi trường TKG. Câu hỏi nghiên cứu của bài báo: có thể huấn luyện LLM tự động suy luận động và truy xuất trên TKGQA phức tạp bằng tối ưu hóa RL hay không?")
h2("3.3. Phương pháp từng bước (§4, Hình 2)")
p("Khung tổng thể gồm hai giai đoạn: SFT cold-start (§4.1), rồi online RL với temporal tool calls (§4.2). Vòng lặp tương tác là think–action–observation kiểu ReAct, dừng khi gọi answer hoặc đạt ngân sách lượt tương tác B_max = 8.")
h3("Không gian hành động (§4.2.1): 5 công cụ thời gian cộng think/plan/answer")
table(["Hành động", "Định nghĩa trong bài báo"], [
    ["search_time(query)", "Trả về timestamp/khoảng thời gian gắn với các bộ bốn liên quan"],
    ["search_specific(query, t)", "Trả về bộ bốn liên quan tại đúng thời điểm t"],
    ["search_before(query, t)", "Trả về bộ bốn liên quan xảy ra nghiêm ngặt trước t"],
    ["search_after(query, t)", "Trả về bộ bốn liên quan xảy ra nghiêm ngặt sau t"],
    ["search_between(query, t1, t2)", "Trả về bộ bốn liên quan trong khoảng [t1, t2]"],
])
p("Ngoài ra: think (suy nghĩ trước mỗi bước), plan (phân rã câu hỏi thành các câu hỏi con chi tiết), answer (đáp án cuối, ngắn gọn), observation (phản hồi của môi trường, model không được bịa). Prompt đầy đủ 9 hàm nằm ở Phụ lục A.1, Hình 5 — và khớp từng chữ với file instruction.txt trong repo (đã đối chiếu trực tiếp). Quỹ đạo tương tác tại bước n: H_n = (τ_0, p, τ_1, a_1, o_1, …, τ_{n−1}, a_{n−1}, o_{n−1}) (Eq. 2), với τ là thought, p là plan đầu tiên, a là action, o là observation.")
h3("Giai đoạn 1 — SFT cold-start (§4.1, Phụ lục A.1/A.3)")
p("Vì sao cần: model nền chưa biết lập kế hoạch và gọi tool đúng format nên rollout RL chất lượng thấp (cold-start). Teacher là GPT-4o đóng vai agent có tool, sinh quỹ đạo chain-of-thought bằng few-shot prompting. Lọc hai tầng (rejection sampling): format validity filtering (loại quỹ đạo vi phạm ràng buộc cấu trúc) và answer correctness filtering (loại quỹ đạo có đáp án cuối khác ground truth). Dữ liệu SFT sau lọc (Bảng 5, Phụ lục A.3): 10.271 quỹ đạo MULTITQ + 9.712 quỹ đạo CronQuestions. Mục tiêu SFT (Eq. 1): L_SFT = −Σ log π_θ(y_t | Q, y_<t), chỉ tính loss trên token do model sinh, loại observation của môi trường (loss masking). Siêu tham số (Bảng 6): framework LLaMA-Factory, full fine-tuning, 4 epoch, batch size 4, gradient accumulation 4, LR 1e-5, cosine decay, warmup 0,03, cutoff length 8192, BF16.")
h3("Giai đoạn 2 — Online RL (§4.2.2–4.2.3)")
p("Khung RLVR (RL with Verifiable Rewards, §3), cài đặt được bằng PPO hoặc GRPO qua framework veRL. Siêu tham số RL (Bảng 6 và Phụ lục A.5): 80 training step, train batch size 256, mini-batch 32, 5 rollout, B_max = 8 lượt, sampling temperature 0,7, top-15 evidence/query, max response 512 token/lượt, max observation 1024 token/lượt. Inference: temperature 0,01, top-p 0,95, max new token 512, tối đa 8 bước. Dữ liệu RL là các cặp QA không dùng trong SFT: 5.001 cặp MULTITQ + 5.230 cặp CronQuestions. Phần cứng gốc: 8 GPU NVIDIA A800 (80 GB), PyTorch. Mục tiêu RL Eq. (9) gồm clipping, importance ratio, advantage và phạt KL; PPO thì G=1 với value function học được, GRPO thì G>1 với advantage tương đối theo nhóm. Bản trích xuất PDF của Eq. (9) bị vỡ cột nên tài liệu này chỉ mô tả các thành phần theo lời văn §4.2.3, không chép lại công thức nguyên dạng.")
h3("Reward — đúng định nghĩa của bài báo (§4.2.2, Eqs. 5–8, hệ số ở Bảng 6)")
bullets([
    ("Format reward: ", "R_fmt = α · I_fmt (Eq. 5), I_fmt ∈ {0,1} là chỉ báo nhị phân rollout có tuân thủ đúng interaction protocol không; α = 0,2."),
    ("Retrieval reward: ", "R_ret = γ · I_ret (Eq. 6), I_ret ∈ {0,1} là chỉ báo nhị phân retriever có lấy được bằng chứng chứa đáp án đúng không; γ = 0,1. Sửa cách diễn đạt lỏng lẻo trước đây: đây là chỉ báo nhị phân, không phải tỉ lệ “coverage” liên tục — phần mở đầu gọi là “retrieval reward for information coverage” nhưng định nghĩa chính thức là binary."),
    ("Outcome reward: ", "R_out = EM(a_pred, a_gold) (Eq. 7), exact match nhị phân ∈ {0,1}."),
    ("Reward tổng (Eq. 8): ", "R_all = R_out·(1 − (1−I_fmt)·λ) + (1−R_out)·(R_fmt + R_ret) + (1−R_out)·δ·(1−I_fmt), với λ = 0,4 là penalty khi đáp án đúng nhưng format sai, δ = 0,1 là fallback reward khi cả đáp án và format đều sai. Hình 2 minh họa 3 rollout mẫu với reward 1,0 (thành công hoàn toàn), 0,7 (thành công một phần, invalid tool call), 0,1 (thất bại)."),
])
h2("3.4. Kết quả chính — Bảng 1, §5.2 (metric Hits@1)")
p("Thiết lập (§5.1): retriever e5-base-v2, top-15 bộ bốn/query; backbone Qwen2.5-7B-Instruct, Llama3-8B-Instruct, Qwen3-4B-Instruct-2507. Ký hiệu: ♣ = SFT+GRPO, ♠ = SFT+PPO. Baseline không được tác giả chạy lại — Phụ lục A.4 ghi rõ lấy kết quả đã báo cáo trong Qian et al. (2025), Chen et al. (2024b) và QianyiHu et al. (2025).")
table(["Model / Setting", "MULTITQ Overall", "CronQuestions Overall"], [
    ["PoK (baseline mạnh nhất, MULTITQ)", "0,779", "—"],
    ["TempAgent (baseline mạnh nhất, CronQuestions)", "0,702", "0,842"],
    ["RTQA", "0,765", "—"],
    ["TimeR4", "0,728", "—"],
    ["ReAct RAG", "0,398", "0,809"],
    ["ARI", "0,380", "0,707"],
    ["CronKGQA (embedding)", "0,279", "0,647"],
    ["TKG-Thinker ♣ Qwen2.5-7B-Instruct, SFT+GRPO", "0,855", "0,893"],
    ["TKG-Thinker ♣ Llama3-8B-Instruct, SFT+GRPO", "0,810", "0,915"],
    ["TKG-Thinker ♣ Qwen3-4B-Instruct, SFT+GRPO", "0,804", "0,889"],
    ["TKG-Thinker ♠ Qwen2.5-7B-Instruct, SFT+PPO", "0,824", "0,868"],
    ["TKG-Thinker ♠ Llama3-8B-Instruct, SFT+PPO", "0,799", "0,873"],
    ["TKG-Thinker ♠ Qwen3-4B-Instruct, SFT+PPO", "0,780", "0,877"],
])
p("Mức cải thiện tuyệt đối so với baseline mạnh nhất: +7,60 điểm phần trăm (MULTITQ) và +7,30 điểm phần trăm (CronQuestions) — số học kiểm tra khớp (0,855 − 0,779; 0,915 − 0,842). Phân rã headline: Qwen2.5-7B SFT+GRPO trên MULTITQ đạt Single 0,910, Multiple 0,721, Entity 0,814, Time 0,955; trên CronQuestions đạt Simple 0,958, Complex 0,844, Entity 0,863, Time 0,949. Llama3-8B SFT+GRPO trên CronQuestions đạt Simple 0,968, Complex 0,875, Entity 0,893, Time 0,955. Ở câu hỏi phức tạp, bài báo vượt baseline tốt nhất +29,70 điểm ở MULTITQ (Multiple) và +23,50 điểm ở CronQuestions (Complex). Điểm yếu tác giả tự thừa nhận: ở câu hỏi Single-type của MULTITQ, TKG-Thinker hơi thua PoK (0,910 so với 0,929), do retriever của PoK tối ưu riêng cho single-step temporal retrieval. Quy mô dữ liệu (Bảng 3–4, Phụ lục A.2): MULTITQ train 386.787 / valid 57.979 / test 54.584; CronQuestions train 350.000 / valid 30.000 / test 30.000.")
p("Tổng quát hóa cross-domain (Phụ lục B, Bảng 8–9): model huấn luyện trên MULTITQ (SFT+GRPO) đem đánh giá trên TimelineKGQA đạt 0,460 (Qwen2.5-7B) và 0,491 (Llama3-8B) trên Timeline-CronQuestion, 0,508 và 0,462 trên Timeline-ICEWS, vượt các baseline RAG/LLM trong cùng bảng. Caption của Bảng 8–9 không ghi lại metric trong đoạn đã đọc, nên tài liệu này không khẳng định các số đó là Hits@1.")
h2("3.5. Ablation và hạn chế")
table(["Biến thể (MULTITQ, Bảng 2)", "Overall", "Entity", "Time", "Equal", "Before/After", "First/Last", "Equal Multi", "After First", "Before Last"], [
    ["TKG-Thinker đầy đủ", "0,855", "0,814", "0,955", "0,939", "0,851", "0,920", "0,792", "0,678", "0,729"],
    ["Bỏ giai đoạn SFT (chỉ RL)", "0,591 (−26,40)", "0,465", "0,897", "0,869", "0,609", "0,836", "0,213", "0,078", "0,084"],
    ["Bỏ Plan Action", "0,796 (−5,90)", "0,766", "0,871", "0,933", "0,822", "0,838", "0,704", "0,538", "0,609"],
    ["Bỏ Temporal Retriever", "0,458 (−39,70)", "0,252", "0,959", "0,466", "0,456", "0,909", "0,205", "0,133", "0,139"],
])
bullets([
    ("Bỏ SFT: −26,40 điểm. ", "SFT là scaffold bắt buộc; bỏ SFT thì câu hỏi Multiple sụp đổ (After First 0,078, Before Last 0,084)."),
    ("Bỏ Temporal Retriever: −39,70 điểm. ", "Định nghĩa chính xác (§5.3): thay temporal retriever bằng purely semantic retriever bỏ qua ràng buộc thời gian. Thiệt hại tập trung ở đáp án Entity (0,814 → 0,252); đáp án Time gần như không đổi (0,959)."),
    ("Bỏ Plan Action: −5,90 điểm. ", "Multiple-type giảm 8,80 / 14,00 / 12,00 điểm ở Equal Multi / After First / Before Last."),
    ("Không đối xứng giữa hai dataset (Bảng 10, Phụ lục C, CronQuestions): ", "đầy đủ 0,893; bỏ SFT 0,638 (−25,50); bỏ Plan 0,860 (−3,30); bỏ Temporal Retriever 0,821 (−7,2). Temporal retriever quan trọng áp đảo trên MULTITQ (−39,7) nhưng chỉ −7,2 trên CronQuestions. Đừng trích một con số ablation mà không kèm tên dataset."),
    ("Backbone của Bảng 2 và Bảng 10: ", "caption không ghi lại backbone; số baseline trùng đúng hàng Qwen2.5-7B SFT+GRPO ở Bảng 1 nên nhiều khả năng là Qwen, nhưng đây là suy luận, không phải khẳng định đã kiểm chứng."),
    ("Retriever (§5.4, Hình 3): ", "4 retriever (e5-base-v2, bge-m3, contriever, qwen3-embedding-4B) đều vượt baseline mạnh nhất; retriever huấn luyện contrastive (e5-base-v2, bge-m3) tốt hơn, rõ nhất ở câu hỏi Multiple; k = 15 là điểm cân bằng tốt nhất giữa độ phủ bằng chứng và nhiễu distractor. Số liệu từng retriever không trích được vì trích xuất text của Hình 3 bị vỡ."),
    ("Động lực huấn luyện (§5.5, Hình 4, Phụ lục D): ", "PPO và GRPO đều tăng reward ổn định; số bước action/retrieval theo mẫu giảm rồi tăng; PPO đạt reward ceiling cao hơn; entropy giảm dần; độ dài response hình chữ V. Trục x của Hình 4/6 dừng ở 60 step trong khi Bảng 6 ghi 80 training step — chỉ ghi nhận như đã đọc, không kết luận đây là lỗi."),
    ("Hạn chế tác giả nêu: ", "reward dựa nặng vào chỉ báo nhị phân và tiêu chí rule-based, thiếu đánh giá tinh tế quá trình suy luận trung gian (hướng tương lai: LLM Judge với rubric chi tiết); dataset hiện tại tương đối đơn giản, số hop suy luận hạn chế (hướng tương lai: task multi-hop tổng hợp phức tạp hơn và open-world settings). Hạn chế do người đọc nhận thấy thêm: baseline không chạy lại; repo thiếu nhiều thành phần (Mục 3.6)."),
])
h2("3.6. Repo carryTatum/TKG-Thinker — thực trạng kiểm chứng ngày 12/11/2026")
bullets([
    ("Số liệu: ", "public, branch main, HEAD dde197c, 6 commit, 4 sao, 0 fork, 0 release, 0 tag. Tạo 21/08/2026; commit cuối 08/09/2026 (“Update README.md”). 5/6 commit sau commit khởi tạo chỉ sửa README/citation — code không thay đổi kể từ commit khởi tạo 21/08/2026."),
    ("Có: ", "code retriever (FAISS + FastAPI), code RL/GRPO trên veRL đã chỉnh sửa cho TKG (verl/trainer/main_ppo_tkg.py, ray_trainer_tkg, llm_agent/generation_tkg.py, reward verl/utils/reward_score/qa_em_format_tkg), prompt agent (instruction.txt), 4 script shell, ảnh minh họa."),
    ("Không có: ", "thư mục data/; file train.parquet/test.parquet/corpus_full.jsonl; dữ liệu SFT (10.271 + 9.712 quỹ đạo); code sinh quỹ đạo SFT chuyên biệt cho TKG và script chạy SFT (chỉ có fsdp_sft_trainer.py generic của veRL, không có pipeline TKG-SFT); checkpoint; requirements.txt (README Step 1 chỉ có một dòng pip install không ghim version); thư mục model/; file LICENSE; hướng dẫn tải dữ liệu."),
    ("Lỗi (a) — ĐÃ XÁC NHẬN: ", "scripts/retrieval_launch.sh gọi retriever/tkg_retriever.py trong khi file thật là retriever/tkg_retriever_sever.py (chữ “sever” sai chính tả). Chạy đúng như viết sẽ lỗi không tìm thấy file. File server thật là FastAPI, cổng 8000, endpoint /health và /retrieve_time_batch, nhận đúng các tham số script truyền — chỉ sai tên file."),
    ("Lỗi (b) — ĐÃ XÁC NHẬN, và tệ hơn ghi nhận cũ: ", "build_index_bge.sh ghi index vào data/multitq/index_full/bge bằng model bge-m3, đọc corpus ở data/multitq/corpus_full.jsonl. retrieval_launch.sh đọc index ở data/multitq/index_full/e5/e5_Flat.index bằng e5-base-v2, đọc corpus ở data/multitq/index_full/corpus_full.jsonl (khác cả vị trí corpus). Không hề có script build index cho e5 dù e5-base-v2 mới là retriever chính của bài báo (§5.1). Sửa tên file thôi chưa đủ — phải tự thống nhất cả 3 đường dẫn."),
    ("Lỗi (c) — ĐÃ XÁC NHẬN: ", "scripts/train_grpo_tkg.sh đặt BASE_MODEL='Qwen/Qwen2.5-7B' (bản base) trong khi bài báo dùng bản Instruct. Mới: script train còn đặt retriever.topk=10, khác con số 15 của bài báo (trong khi script test đặt topk=15). Script train/test đều hardcode trainer.n_gpus_per_node=8, total_training_steps=80, logger wandb, Ray; PROJECT_ROOT=/path/to/tkg-thinker là placeholder phải tự sửa."),
    ("Lỗi (d) — ĐÃ XÁC NHẬN: ", "README Step 4 về SFT chỉ trỏ sang repo ngoài OPPO-PersonalAI/Agent_Foundation_Models. Repo ngoài này không mở trong lần kiểm chứng này, nên không xác nhận được nội dung của nó."),
    ("Lỗi (e) — MỚI: ", "scripts/test_grpo_multitq_qwen.sh không chạy được ngay: BASE_MODEL trỏ tới thư mục verl_checkpoints/ trống (không checkpoint) và EXPERIMENT_NAME rỗng. Đây là template, phải tự điền checkpoint."),
    ("Điểm cộng hiếm hoi: ", "code reward tồn tại và hệ số mặc định khớp bài báo — RewardManager trong main_ppo_tkg.py có structure_format_score=0,2, final_format_score=0,1, retrieval_score=0,1, trùng các giá trị 0,2/0,1/0,1 trong script train và Bảng 6. Tuy nhiên repo tách format thành 2 hệ số trong khi Eq. (8) dùng một R_fmt cộng fallback δ; hàm qa_em_format_tkg.compute_score_em chưa đọc, nên không xác nhận code reward có tương đương chính xác Eqs. (5)–(8) hay không."),
])
h2("3.7. Phạm vi trung thực và điều chưa kiểm chứng")
p("Tầng A — đánh giá suy luận, không huấn luyện (khả thi nhất, làm trước): dùng model nền chưa huấn luyện (Qwen2.5-7B-Instruct như bài báo, hoặc Qwen3-4B-Instruct nhẹ hơn) cộng retriever của repo và prompt instruction.txt, đánh giá trên một lát cắt nhỏ test MULTITQ (100–200 câu, phân tầng theo loại câu hỏi), metric Hits@1 bằng exact match. Việc bắt buộc trước khi chạy: tự lấy dữ liệu MULTITQ và dựng corpus_full.jsonl (nguồn tải và giấy phép chưa kiểm chứng); build FAISS index (sửa lỗi a và b ở Mục 3.6); viết vòng lặp suy luận riêng (repo không có script eval đơn giản cho model nền — script test là veRL val_only đòi 8 GPU + Ray; vòng lặp tự viết là harness mới của sinh viên, phải ghi rõ). Chỉ được tuyên bố “đánh giá model nền chưa huấn luyện bằng code retriever và prompt của bài báo trên N câu MULTITQ, Hits@1 = X”, không tuyên bố tái hiện số 0,855, không tuyên bố đo được tác dụng của SFT/GRPO.")
p("Tầng B — mini SFT + GRPO (chỉ làm sau khi Tầng A chạy được; rủi ro kỹ thuật cao): thu nhỏ toàn bộ pipeline — sinh một lượng nhỏ quỹ đạo teacher, lọc rejection sampling, SFT mini, GRPO mini vài chục step, batch nhỏ, 1 GPU. Mọi chênh lệch so với bài báo phải liệt kê hết khi báo cáo: teacher GPT-4o tốn phí API (dùng teacher local rẻ hơn thì đổi phương pháp, phải ghi rõ); code sinh quỹ đạo SFT không có sẵn, phải tự viết theo Phụ lục A.1; SFT gốc là full fine-tuning 4 epoch qua LLaMA-Factory; RL gốc là 8×A800, batch 256, 80 step, 5 rollout — chạy 1 GPU buộc phải đổi batch/step/rollout, kết quả không so sánh trực tiếp được với Bảng 1; veRL vendored + Ray + vLLM không ghim version nên rủi ro dependency hell lớn. Tầng C — tái hiện đầy đủ — không khả thi với 1 GPU: cần đồng thời 8×A800, 10.271 + 9.712 quỹ đạo SFT qua GPT-4o, RL trên 5.001 + 5.230 cặp QA, và dữ liệu/checkpoint/code SFT mà repo không phát hành. Không nên hứa với thầy mốc thời gian cho tầng này.")
p("Chưa kiểm chứng được: toàn văn PDF arXiv v2; repo ngoài OPPO-PersonalAI/Agent_Foundation_Models; hàm reward compute_score_em; cây file đầy đủ dưới verl/; nguồn tải, giấy phép và định dạng corpus_full.jsonl của MULTITQ/CronQuestions; checkpoint có tồn tại ở nơi khác (Hugging Face…) hay không (trong repo thì không có, README không có link, 0 release); số liệu từng retriever trong Hình 3; dạng chính xác của Eq. (9); metric của Bảng 8–9; mọi ước tính chi phí bằng đô la và số dư Modal credit (phải kiểm tra lại trước mọi lần chạy).")

h1("4. Luận án Tiến sĩ của TS. Nguyễn Thị Thùy Anh — Hoàn thiện đồ thị tri thức")
p("Tài liệu này đọc toàn văn file luận án gốc thầy gửi kèm mail 13:59 ngày 10/11/2026 (AnhNTT_Luan-an_27-11-2025.pdf, 3.249.856 byte, 153 trang PDF, có lớp văn bản đầy đủ). Quy ước trích dẫn trong mục này: “tr. in” là số trang in trong luận án; với phần chính văn, tr. in = số trang PDF − 15 (Mở đầu tr. in 1 = PDF tr. 16; Kết luận tr. in 126 = PDF tr. 141). Mọi con số chép đúng như in; những chỗ con số mâu thuẫn nhau được ghi chú rõ, không tự sửa. Phạm vi kiểm chứng: chỉ đọc file PDF này, không đối chiếu với 4 bài báo đã công bố của tác giả hay với các mô hình gốc; các nhận định về mô hình gốc là theo cách luận án trình bày chúng. Hình vẽ chỉ hiểu qua chú thích và văn bản mô tả (không xem trực quan); một số công thức trích xuất bị vỡ ký hiệu nên chỉ trích các công thức đã đọc rõ.")
h2("4.1. Thông tin thư mục")
bullets([
    ("Tên luận án (nguyên văn trang bìa): ", "“NGHIÊN CỨU PHÁT TRIỂN CÁC KỸ THUẬT HỌC MÁY HOÀN THIỆN ĐỒ THỊ TRI THỨC”."),
    ("Tác giả: ", "Nguyễn Thị Thùy Anh (Nghiên cứu sinh). Đơn vị đào tạo: Đại học Quốc gia Hà Nội, Trường Đại học Công nghệ; học tại Bộ môn Các Hệ thống thông tin, Khoa Công nghệ thông tin. Tác giả công tác tại Học viện Ngân hàng (Ban Giám đốc Học viện Ngân hàng và Khoa Công nghệ thông tin và Kinh tế số được cảm ơn vì tạo điều kiện nghiên cứu)."),
    ("Ngành đào tạo: ", "Hệ thống thông tin; mã số 9480104. Người hướng dẫn khoa học: 1. PGS.TS. Hà Quang Thụy; 2. PGS.TS. Phan Xuân Hiếu. Hà Nội – 2025. Metadata của file ghi ngày tạo 27/11/2025; trường “Author” trong metadata là “Ngan Pham Thi” (có thể là người đánh máy/chế bản, không phải tác giả luận án)."),
    ("Độ dài và cấu trúc: ", "153 trang PDF: phần đầu (Lời cam đoan, Lời cảm ơn, Mục lục, Danh mục thuật ngữ, Bảng ký hiệu, Danh mục bảng, Danh mục hình vẽ), Mở đầu (tr. in 1–7), 4 chương nội dung (tr. in 8–125), Kết luận (tr. in 126–128), Danh mục công trình của tác giả (tr. in 129), Tài liệu tham khảo (tr. in 130–138, 95 tài liệu). Không có trong file: trang thông tin hội đồng/bảo vệ, ngày bảo vệ, tóm tắt tiếng Anh."),
    ("Mục lục: ", "Chương 1. Đồ thị tri thức và hoàn thiện đồ thị tri thức (tr. 8) — khái niệm, hoàn thiện ĐTTT, hoàn thiện đa phương thức, hoàn thiện thời gian, độ đo, xu hướng nghiên cứu, các vấn đề luận án giải quyết. Chương 2. Hoàn thiện ĐTTT dựa trên học chuyển giao (tr. 49). Chương 3. Hoàn thiện ĐTTT đa phương thức (tr. 74). Chương 4. Hoàn thiện ĐTTT thời gian dựa trên nhúng lịch đại (tr. 101)."),
    ("Công trình liên quan (tr. in 129): ", "[AnhNTT1] Knowledge Base Completion with Transfer Learning Using BERT and fastText, KSE 2022. [AnhNTT2] An Improvement of Diachronic Embedding for Temporal Knowledge Graph Completion, ACIIDS 2023. [AnhNTT3] Time Factor in Diachronic Embedding for Temporal Knowledge Graph Completion, IJCRS 2023. [AnhNTT4] The Impact of Embeddings on the Performance of Multi-modal Knowledge Graph Completion, KSE 2024."),
])
h2("4.2. Bài toán, nói đơn giản")
p("Một đồ thị tri thức (ĐTTT/KG) là tập hợp các “dữ kiện” dạng bộ ba (thực thể đầu, quan hệ, thực thể đuôi), ví dụ (Hà Nội, là thủ đô của, Việt Nam). Về hình thức, KG = (E, R, F): E là tập thực thể (nút), R là tập quan hệ (nhãn cung), F là tập các bộ ba. ĐTTT thời gian thêm yếu tố thời gian thành bộ bốn (h, r, t, τ). “Hoàn thiện đồ thị tri thức” (KGC, còn gọi là dự đoán liên kết) là tự động suy ra các dữ kiện còn thiếu từ các dữ kiện đã có — điền thành phần “?” trong các dạng (?, r, t), (h, r, ?) hoặc (h, ?, t) — vì các ĐTTT thực tế thường xây dựng thủ công hoặc bán tự động nên không đầy đủ. Luận án dẫn ví dụ: trong Wikidata chỉ khoảng 30% số người có thuộc tính “ngày sinh” được xác định (tr. in 17). Ba tác vụ con: dự đoán bộ ba (bộ ba này đúng hay sai), dự đoán liên kết (tìm thực thể thiếu), dự đoán quan hệ. Với ĐTTT thời gian, bài toán tương tự trên bộ bốn, gồm dự đoán thực thể, quan hệ và thời gian.")
p("Luận án đặt 2 câu hỏi nghiên cứu (tr. in 4–5): (i) phương pháp và nguồn tài nguyên nào cho phép dùng thông tin bổ sung cho KGC (học chuyển giao); (ii) kỹ thuật và mô hình KGC cho miền cụ thể có dùng mô hình ngôn ngữ huấn luyện trước (KGC thời gian và KGC đa phương thức). Ba khoảng trống cụ thể được nhắm tới: mô hình chuyển giao GloVe-GRU-KGC (2021) dùng nhúng từ tĩnh, không nắm bắt ngữ cảnh động, kém với từ mới; mô hình đa phương thức AdaMF-MAT (2024) bị mất cân bằng thông tin giữa các phương thức và nhúng ảnh/văn bản chưa mạnh; mô hình thời gian DE-SimplE (2020) dùng phép tịnh tiến và hàm sin tuần hoàn vô hạn, không mô hình tốt các dữ kiện chỉ đúng trong một khoảng thời gian hữu hạn. Luận án có 3 đóng góp chính, mỗi đóng góp là cải tiến một mô hình gốc có sẵn bằng cách thay thành phần, rồi thực nghiệm đối sánh với mô hình gốc.")
h2("4.3. Ba đóng góp theo từng chương")
h3("Chương 2 — BERT/FastText-GRU-KGC: hoàn thiện ĐTTT dựa trên học chuyển giao (tr. in 49–73)")
p("Mô hình gốc: GloVe-GRU-KGC của Kocijan và Lukasiewicz (2021). Ý tưởng gốc: huấn luyện trước bộ mã hóa GRU trên một ĐTTT mở lớn (OlpBench) để mã hóa tên văn bản của thực thể/quan hệ thành vector nhúng, rồi chuyển giao (khởi tạo tham số) sang ĐTTT đích nhỏ hơn và tinh chỉnh — không cần đối sánh thực thể giữa hai đồ thị vì cầu nối là văn bản. KGC nền có thể là TuckER, ConvE hoặc 5*E. Đề xuất của luận án gồm 2 thay đổi: (1) nhúng từ dùng BERT-large hoặc FastText thay cho GloVe — GloVe cho vector cố định, không phản ánh ngữ cảnh, không xử lý từ đa nghĩa; BERT học biểu diễn động theo ngữ cảnh hai chiều; FastText dùng n-gram ký tự nên tạo được vector cho từ mới, từ hiếm, tên riêng chưa gặp; (2) bộ mã hóa kết hợp hai lớp GRU cộng lớp kết nối đầy đủ (FC) thay vì chỉ GRU, để học nhúng bộ ba và tăng khả năng mô hình hóa quan hệ phi tuyến. Kiến trúc gồm 3 thành phần độc lập: nhúng từ, bộ mã hóa, mô hình KGC với hàm tính điểm.")
p("Thực nghiệm: Google Colab, GPU Nvidia K80/T4, 16 GB GPU, 12 GB RAM. Huấn luyện trước trên OlpBench (2,4 triệu thực thể, 961 nghìn quan hệ, 30 triệu bộ ba huấn luyện) nhưng chỉ dùng 1/10 OlpBench lấy ngẫu nhiên; tinh chỉnh và đánh giá trên ReVerb20K, ReVerb45K, FB15K-237, WN18RR. Hai kịch bản: có và không có học chuyển giao. Độ đo: MR (càng nhỏ càng tốt), MRR và Hit@10 (càng lớn càng tốt). Tác giả tự nêu: huấn luyện trước chỉ trên 1/10 OlpBench nhưng đánh giá trên toàn bộ tập kiểm thử gốc, và chưa thử nhiều bộ siêu tham số do hạn chế tài nguyên.")
note("CẢNH BÁO — không trích số liệu Chương 2 khi chưa hỏi lại tác giả. Đoạn văn dưới Bảng 2.5 (tr. in 68) viết MRR đạt 0,1 rồi nói “kết quả của mô hình BERT-GRU-TuckER là 0,997” — nhưng 0,997 là giá trị Hit@10 trong bảng, còn MRR trong bảng là 0,100; văn bản đã lẫn cột. Nhiều hàng trong Bảng 2.6 và 2.7 có MR và MRR mâu thuẫn về mặt toán học: ví dụ Bảng 2.6, BERT-TuckER không chuyển giao trên ReVerb20K: MR 46 nhưng MRR 0,996 và Hit@10 0,996; Bảng 2.7, BERT-TuckER không chuyển giao trên WN18RR: MR 615 nhưng MRR 0,985. MRR ≈ 0,99 nghĩa là gần như mọi đáp án đúng đều xếp hạng 1, không tương thích với MR = 46 hay 615. Các con số này được chép đúng như in trong bản tóm tắt chi tiết lưu kèm, nhưng không nên trích dẫn trong bất kỳ văn bản nào gửi thầy khi chưa xác minh. Nhận định định tính của tác giả vẫn dùng được: với FastText, học chuyển giao cải thiện cả 3 độ đo so với huấn luyện từ đầu; với BERT, huấn luyện từ đầu lại tốt hơn có chuyển giao khi dùng TuckER và 5*E trên tập ReVerb (tác giả giải thích do 99,9% mẫu kiểm thử ReVerb20K và 99,3% ReVerb45K chứa thực thể/quan hệ không xuất hiện trong OlpBench); trên FB15K-237, mô hình đề xuất không tốt hơn mô hình gốc ở MR/MRR, chỉ tốt nhất ở Hit@10; trên WN18RR, BERT-GRU-TuckER tốt nhất cả 3 độ đo.")
h3("Chương 3 — ViT-AdaMF-MAT và T5-ViT-AdaMF-MAT: hoàn thiện ĐTTT đa phương thức (tr. in 74–100)")
p("Trong ĐTTT đa phương thức, mỗi thực thể ngoài bộ ba cấu trúc còn có ảnh và mô tả văn bản. Vấn đề trung tâm là mất cân bằng thông tin giữa các phương thức: phân phối thông tin không đồng đều giữa các thực thể, có thực thể thiếu ảnh hoặc thiếu văn bản. Mô hình gốc AdaMF-MAT (Zhang và cộng sự, 2024) gồm 2 mô-đun: AdaMF (hợp nhất đa phương thức thích ứng) học trọng số cho từng phương thức (cấu trúc, ảnh, văn bản) rồi cộng có trọng số thành nhúng chung, chấm điểm bằng hàm RotatE; MAT (huấn luyện đối kháng theo phương thức) dùng bộ sinh tạo nhúng ảnh/văn bản nhân tạo từ nhúng cấu trúc và bộ phân biệt chính là hàm tính điểm, để tạo mẫu đối kháng khi phương thức thiếu hoặc yếu. Mô hình gốc dùng bộ mã hóa ảnh BEiT/PVE và mã hóa văn bản PTE/BERT-CLS. Đề xuất của luận án giữ nguyên cấu trúc AdaMF + MAT, chỉ thay bộ mã hóa: ViT-AdaMF-MAT thay nhúng ảnh bằng Vision Transformer (ViT học quan hệ toàn cục nhờ self-attention, nhẹ hơn, cùng họ Transformer nên tương thích với mô hình văn bản); T5-ViT-AdaMF-MAT thay nhúng ảnh bằng ViT và nhúng văn bản bằng T5-small (T5 tạo nhúng ngữ nghĩa sâu, ngữ cảnh rộng, tổng quát hóa tốt hơn).")
p("Thực nghiệm: Kaggle, GPU Nvidia P100 16 GB, RAM 12 GB; PyTorch, HuggingFace Transformers, xây dựng trên mã nguồn AdaMF-MAT. Dữ liệu chia 8:1:1: DB15K (12.842 thực thể, 279 quan hệ, 79.222 train), MKG-W (15.000 thực thể, 169 quan hệ, 34.196 train; mô tả văn bản ngắn, đa lĩnh vực, từ Wikidata), MKG-Y (15.000 thực thể, 28 quan hệ, 21.310 train; từ YAGO, miền hẹp hơn). Độ đo: MRR, Hit@1/3/10, trình bày theo thang phần trăm.")
table(["Mô hình (Bảng 3.4, MRR / Hit@1 / Hit@3 / Hit@10, %)", "DB15K", "MKG-W", "MKG-Y"], [
    ["AdaMF-MAT [18] (gốc)", "35,14 / 25,30 / 41,11 / 52,92", "35,85 / 29,04 / 39,01 / 48,42", "38,57 / 34,34 / 40,59 / 45,76"],
    ["ViT-AdaMF-MAT", "36,04 / 26,39 / 41,88 / 53,53", "36,01 / 29,75 / 38,69 / 47,59", "38,63 / 34,83 / 40,63 / 45,29"],
    ["T5-ViT-AdaMF-MAT", "35,85 / 26,25 / 41,63 / 53,03", "35,33 / 28,88 / 38,08 / 47,00", "39,34 / 35,09 / 41,07 / 46,56"],
])
p("Bàn luận của tác giả: trên DB15K cả hai mô hình đề xuất đều tốt hơn gốc ở cả 4 chỉ số; trên MKG-Y cả hai đều tốt hơn gốc, T5-ViT tốt nhất; trên MKG-W thì T5-ViT kém gốc ở cả 4 chỉ số, ViT chỉ hơn gốc ở MRR và Hit@1 nhưng kém ở Hit@3/Hit@10 — tác giả giải thích do mô tả thực thể ở MKG-W quá ngắn nên T5 không phát huy, và tỷ lệ thiếu ảnh cao. Kết luận thực hành của tác giả: văn bản dài và giàu ngữ nghĩa cộng tỷ lệ có ảnh cao (DB15K, MKG-Y) thì dùng T5-ViT-AdaMF-MAT; văn bản ngắn nhưng ảnh đầy đủ thì dùng ViT-AdaMF-MAT; nhiều thực thể thiếu ảnh cộng văn bản ngắn (MKG-W) thì dùng mô hình gốc — “không có mô hình nào có thể tốt trên tất cả các tập dữ liệu”. Lưu ý nhỏ: có hai bảng cùng mang số “Bảng 3.3”, và con số “800 thực thể thiếu ảnh ở DB15K, 6.000 ở MKG-W” trong đoạn bàn luận không suy ra trực tiếp được từ Bảng 3.2 — nên hỏi lại nếu muốn trích.")
h3("Chương 4 — DE-RotatE và DE-RotatE-sinc: hoàn thiện ĐTTT thời gian dựa trên nhúng lịch đại (tr. in 101–125)")
p("Nhúng lịch đại (Diachronic Embedding, DE): thay vì một vector cố định cho mỗi thực thể, DE cho mỗi thực thể một vector phụ thuộc thời gian z(τ): một phần chiều là đặc trưng tĩnh, phần còn lại (tỷ lệ γ) là đặc trưng động theo a[e]·σ(w[e]·τ + b[e]) (Công thức 4-1). Ví dụ minh họa của tác giả: nhúng của “Apple” năm 2000 thiên về “computer, hardware”, năm 2010 về “mobile, smartphone”, năm 2020 về “services, AI, chips”. DE có thể ghép với bất kỳ mô hình KGC tĩnh nào để thành mô hình thời gian. Mô hình gốc DE-SimplE (Goel và cộng sự, 2020) ghép DE với SimplE, dùng hàm kích hoạt sin tuần hoàn vô hạn. Ý tưởng cải tiến: (a) không phải mô hình tĩnh nào ghép với DE cũng tốt — DE-BoxE (MRR 0,476) kém DE-SimplE (MRR 0,526) trên ICEWS14, vì nhúng biến thiên theo sin khó nằm gọn trong “hộp” của BoxE; (b) RotatE mô hình hóa được cả 4 tính chất quan hệ (đối xứng, phản xứng, nghịch đảo, kết hợp) trong khi SimplE không mô hình được tính kết hợp, lại gọn hơn khoảng 2 lần tham số; (c) hàm sin lặp vô hạn với biên độ không đổi nên “nhầm lẫn” thời điểm xa–gần; hàm sinc(x) = sin(x)/x đạt cực đại tại tâm và giảm dần khi xa, nên nhấn mạnh tín hiệu thời gian gần và “quên dần” sự kiện xa — hợp với dữ kiện chỉ đúng trong một khoảng hữu hạn như “Steve Jobs là chủ tịch Apple 1997–2011”.")
p("Hai mô hình đề xuất: DE-RotatE thay SimplE bằng RotatE (quan hệ là phép quay element-wise trong không gian phức), giữ hàm sin của DE. DE-RotatE-sinc như DE-RotatE nhưng thay sin bằng sinc, cộng thêm vector nhúng riêng cho từng ngày c_τ (Công thức 4-6) để phá tính đối xứng qua trục tung của sinc — nếu không, hai thời điểm khác nhau có thể cho cùng một giá trị nhúng; thời gian được chuẩn hóa về (−1, 1). Thực nghiệm dựa trên mã nguồn của Goel và cộng sự, Python + PyTorch, Google Colab Pro+ (K80/T4). Dữ liệu: ICEWS14 (7.128 thực thể, 230 quan hệ, 365 mốc thời gian, 72.826 train), ICEWS05-15 (10.488 thực thể, 251 quan hệ, 4.017 mốc, 386.962 train), GDELT (500 thực thể, 20 quan hệ, 366 mốc, 2.735.685 train; tập con 01/04/2015–31/03/2016). Tỷ lệ nhúng động 0,32 trên 100 chiều, LR 0,001, dropout 0,2, batch 512; epoch: ICEWS14 = 500 (như gốc), ICEWS05-15 = 100, GDELT = 80–90 (giảm do hạn chế phần cứng, gốc dùng 500).")
table(["Kết quả ICEWS14 (Bảng 4.6)", "MR", "MRR", "Hit@1", "Hit@3", "Hit@10"], [
    ["DE-SimplE [19]", "—", "0,526", "41,8", "59,2", "72,5"],
    ["DE-SimplE huấn luyện lại", "225", "0,523", "41,3", "59,0", "72,9"],
    ["DE-RotatE", "184", "0,538", "42,7", "60,5", "74,3"],
    ["DE-RotatE-sinc", "181", "0,555", "44,8", "62,5", "75,5"],
])
p("Trên ICEWS05-15 (Bảng 4.8), DE-RotatE-sinc đạt MR 92, MRR 0,528, Hit@1/3/10 là 40,5/59,9/76,6 — tốt hơn DE-SimplE (MRR 0,513) và tốt hơn DE-RotatE (MRR 0,495, kém cả bản gốc), tức bản chỉ thay RotatE mà không đổi sinc thì kém cả bản gốc, cho thấy đóng góp chính nằm ở sinc cộng nhúng ngày. Trên GDELT, kết quả kém hơn gốc và được báo cáo thẳng thắn: DE-RotatE-sinc 80–90 epoch đạt MRR 0,221–0,222 so với DE-SimplE là 0,230; tác giả giải thích do GDELT lớn, nhiễu cao, biến động phi chu kỳ, tần suất sự kiện dày đặc, cộng với chỉ chạy 80–90 epoch nên chưa hội tụ. Bảng 4.7 cho thấy trên ICEWS05-15, DE-RotatE-sinc 100 epoch đạt MRR 0,523 trong 24.488,9 giây, so với DE-SimplE-sinc (MRR 0,499, 16.794,4 giây) — chậm hơn khoảng 45% nhưng chính xác hơn; hiệu năng tăng từ 60 lên 100 epoch rồi ổn định ở 100–120 epoch.")
note("Bảng 4.7 và Bảng 4.8 ghi hai bộ số khác nhau cho cùng “DE-RotatE-sinc 100 epoch trên ICEWS05-15” (MRR 0,523 so với 0,528; Hit@1 40,1 so với 40,5) mà luận án không giải thích sự khác biệt (có thể là hai lần chạy trên hai nền tảng Kaggle/Colab khác nhau). Đoạn văn phân tích Bảng 4.7 bị lặp nguyên văn sau Bảng 4.8, và Bảng 4.7 ghi “MMR” thay vì “MRR”. Trích số phải kèm số bảng, và hỏi lại tác giả nếu cần một con số duy nhất.")
h2("4.4. Hạn chế và hướng nghiên cứu tiếp theo (theo tác giả, tr. in 127–128)")
bullets([
    ("Hạn chế: ", "mỗi chương mới chỉ cải tiến thành phần (Chương 2: chuyển giao và mã hóa; Chương 3: nhúng ảnh và văn bản; Chương 4: mô hình tĩnh và hàm kích hoạt); một số kết quả thực nghiệm “còn chưa đạt được hiệu năng và mức độ cao như kỳ vọng”; “việc phân tích lỗi thử nghiệm chưa được tiến hành kỹ”."),
    ("Hướng tiếp theo: ", "(1) nghiên cứu học chuyển giao trên tập dữ liệu chuyên biệt, dùng bộ dữ liệu DOGE để chẩn đoán mô hình tiền huấn luyện; (2) phân tích khung KGC đa phương thức CMR (contrastive learning, memorization, retrieval); (3) kết nối DE-RotatE/DE-RotatE-sinc với giải pháp tích chập 1D–2D trên nhúng lịch đại; (4) khảo sát phân tích lỗi; (5) tích hợp thành phần hoàn thiện ĐTTT vào các hệ thống chatbot — hướng này trùng với hướng ứng dụng của PersonalAI 2.0; (6) có kết quả được chấp nhận công bố trên một tạp chí uy tín trong năm 2026."),
    ("Không có mã nguồn: ", "luận án không kèm link GitHub hay mã nguồn của tác giả; chỉ nói Chương 3 xây dựng trên mã nguồn AdaMF-MAT và Chương 4 dựa trên mã nguồn của Goel và cộng sự. Không xác minh được mã nguồn từ file này."),
])
h2("4.5. Hướng dẫn đọc cho sinh viên năm 3 (biết Python, chưa có lý thuyết KG)")
p("Đọc kỹ: Mở đầu (tr. in 1–7); §1.1–1.2 (tr. in 8–26, khái niệm ĐTTT và KGC); §1.5 (tr. in 37–39, Hit@k, MR, MRR — phải hiểu rõ trước khi đọc bất kỳ bảng kết quả nào; nên tự tính MRR cho một ví dụ xếp hạng nhỏ); §1.7 (tr. in 43–47); §2.1.4 + §2.2 (tr. in 53–60); §3.1.5 + §3.2 (tr. in 84–87); §4.1.2 + §4.2.2 + §4.3 (tr. in 103–118, ví dụ Apple và Steve Jobs giúp hiểu trực giác); Kết luận (tr. in 126–128). Đọc lướt: §1.3–1.4 (khảo sát mô hình), §1.6.2 (các luận án liên quan), các phần trình bày lại BERT/FastText/ViT/T5/nhúng từ lịch đại, cấu hình thực nghiệm chi tiết (chỉ đọc kỹ khi muốn tái hiện), các chứng minh và tính chất. Kiến thức tiên quyết: Chương 1 chỉ cần tư duy đồ thị cơ bản; Chương 2 cần nhúng từ, GRU, tiền huấn luyện/tinh chỉnh, BERT ở mức khái niệm; Chương 3 cần ViT/Transformer/GAN ở mức khái niệm; Chương 4 cần số phức cơ bản (RotatE), hàm sin/sinc — chương nặng toán nhất, nên đọc sau Chương 1 và sau khi đã hiểu RotatE/TransE ở §1.2.4.")

h1("5. Ba tài liệu nối với nhau thế nào — và các hướng khóa luận kết hợp")
p("Phần này là phân tích của người đọc, không phải phát biểu của các tác giả. Khái niệm chung của cả ba: nhúng đồ thị tri thức và dự đoán liên kết (TransE, RotatE, TuckER, ConvE, SimplE) cùng độ đo MRR, Hit@k, MR. Điểm giao trực tiếp giữa Chương 4 của luận án và TKG-Thinker là ĐTTT thời gian: cùng bài toán bộ bốn (h, r, t, τ), cùng họ dữ liệu sự kiện kiểu ICEWS/GDELT — nhưng luận án làm nội suy (điền chỗ thiếu trong đồ thị đã biết bằng nhúng lịch đại) còn TKG-Thinker làm suy luận dạng agent (duyệt đồ thị theo thời gian bằng SFT + RL để trả lời câu hỏi). Thông tin bổ sung bên ngoài KG là sợi chỉ xuyên suốt luận án (học chuyển giao từ mô hình ngôn ngữ, ảnh và văn bản trong KGC đa phương thức) và cũng là bản chất của GraphRAG trong PersonalAI 2.0 (KG xây từ tài liệu văn bản, rồi dùng để tăng cường sinh câu trả lời). Luận án kết thúc bằng hướng “tích hợp thành phần hoàn thiện ĐTTT vào các hệ thống chatbot” — chính là hướng đi của PersonalAI 2.0. TKG-Thinker cho thấy giới hạn của cách làm thuần nhúng: agent cần lập luận đa bước có giải thích được (đường đi suy luận), trong khi KGC dạng nhúng cho điểm số nhưng khó giải thích.")
p("Năm hướng khóa luận kết hợp “hoàn thiện + hỏi đáp/suy luận trên KG”, xếp theo độ vừa sức tăng dần:")
numbered([
    ("Hoàn thiện trước, hỏi đáp sau, đo cải thiện. ", "Lấy một KG (ví dụ từ PersonalAI 2.0 hoặc một TKG chuẩn), chạy KGC (DE-RotatE-sinc cho dữ liệu thời gian, hoặc BERT-GRU-KGC cho dữ liệu mở) để bổ sung bộ ba, rồi đo chất lượng hỏi đáp/truy hồi trước và sau khi hoàn thiện. Thí nghiệm nối trực tiếp cả 3 công trình và kiểm chứng được giả thuyết “KG đầy hơn thì QA tốt hơn”."),
    ("Phân tích lỗi chung. ", "Đúng điểm tác giả luận án tự nhận là chưa làm kỹ: phân tích các trường hợp KGC dự đoán sai và các trường hợp agent trả lời sai trên cùng dữ liệu, để xem lỗi đến từ KG thiếu hay từ suy luận. Đây là đóng góp phân tích vừa sức sinh viên và có giá trị thật."),
    ("Học chuyển giao cho KG miền hẹp. ", "Chương 2 cho thấy có thể tiền huấn luyện trên KG lớn rồi tinh chỉnh sang KG miền nhỏ, ít dữ liệu — phù hợp nếu khóa luận xây KG cho một miền cụ thể (ví dụ tài chính–ngân hàng, đúng miền của cô Anh ở Học viện Ngân hàng) rồi làm QA trên đó."),
    ("Nhúng lịch đại làm biểu diễn thời gian cho agent. ", "Dùng DE (Chương 4) để tạo biểu diễn thực thể phụ thuộc thời gian, đưa vào agent suy luận thời gian kiểu TKG-Thinker thay vì nhúng tĩnh — kiểm tra xem biểu diễn “đúng khoảng thời gian” (sinc) có giúp agent tránh dùng tri thức hết hạn không."),
    ("Đa phương thức cho GraphRAG. ", "Chương 3 gợi ý KG không chỉ có văn bản: thực thể có ảnh và mô tả giàu hơn thì truy hồi tốt hơn; có thể mở rộng PersonalAI 2.0 theo hướng đa phương thức ở quy mô nhỏ."),
])
p("Hướng nào cũng phải chốt với thầy sau báo cáo giữa kỳ, vì thầy là người quyết định hướng khóa luận. Tài liệu này không chọn thay thầy; nó chỉ chuẩn bị sẵn các phương án có cơ sở để Triệu trình bày và hỏi ý kiến.")

h1("6. Những điểm đã sửa so với ghi nhận và lộ trình ngày 10/11/2026")
p("Lần đọc lại ngày 12/11/2026 xác nhận phần lớn ghi nhận cũ là đúng. Những điểm dưới đây là khác biệt cần sửa; lộ trình 2 bài ngày 10/11/2026 vẫn mang cách viết cũ ở các điểm này, và tài liệu này là bản thay thế cho các điểm đó. Các tài liệu anh em khác (lộ trình tự học 16 trang, mẫu báo cáo thử nghiệm TKG-Thinker) không được sửa trong lần này; nếu Triệu muốn, các bản đó sẽ được đồng bộ sau.")
table(["Điểm", "Ghi nhận cũ (10/11)", "Đã kiểm chứng lại (12/11)"], [
    ["PersonalAI 2.0: “+9 điểm”", "Mức tăng 9 điểm phần trăm trên 2WikiMultihopQA và MuSiQue", "9 điểm là trung bình của hai mức hơn lấy cấu hình tốt nhất từng benchmark (2Wiki có tiền xử lý, MuSiQue không tiền xử lý). Một cấu hình duy nhất cho trung bình +7 điểm. PAI-2 thua HippoRAG 2 trên NQ 7 điểm."],
    ["PersonalAI 2.0: stack", "Stack 5 cơ sở dữ liệu + Ollama", "Docker Compose của repo có 14 service, gồm Neo4j 5.21.0-enterprise và image workspace cá nhân. Bài báo không nêu compose; thực tế repo nặng hơn nhiều."],
    ["PersonalAI 2.0: link release", "Link release trong bài báo", "Footnote §IV-C link tới repo Personal-AI (có gạch nối) — 404. Link đúng: github.com/Dzigen/PersonalAI, tag v2.3.7 tồn tại."],
    ["PersonalAI 2.0: tốc độ xây đồ thị", "Khoảng 1,63 tài liệu/phút", "Bài báo có hai số: 1,63 ở §IV-C và 1,67 ở Bảng XII. Trích phải ghi rõ nguồn."],
    ["PersonalAI 2.0: dữ liệu", "Subset công bố trên HuggingFace", "Đúng, nhưng dataset viewer bị lỗi; phải đọc trực tiếp từng file CSV. Remote DVC chưa kiểm chứng."],
    ["TKG-Thinker: retrieval reward", "Reward gồm kết quả, định dạng, độ bao phủ truy hồi", "Retrieval reward là chỉ báo nhị phân (γ = 0,1): retriever có lấy được bằng chứng chứa đáp án đúng không. Không phải tỉ lệ coverage liên tục."],
    ["TKG-Thinker: lỗi repo", "3 lỗi: sai tên file retriever, lệch đường dẫn index bge/e5, train dùng bản base", "Cả 3 đã xác nhận, cộng thêm: lệch cả đường dẫn corpus; không có script build index cho e5; train đặt topk=10 (bài báo 15); script test có placeholder rỗng."],
    ["TKG-Thinker: ablation", "Bỏ SFT −26,4; bỏ temporal retriever −39,7", "Đúng cho MULTITQ. Bổ sung: bỏ Plan −5,9; trên CronQuestions, bỏ temporal retriever chỉ −7,2 — phải trích kèm tên dataset."],
    ["Chi phí", "Phần lõi 12–20 USD, Tầng B 13–21 USD", "Các con số này là ước tính chưa kiểm chứng lại; không dùng làm căn cứ ngân sách. Số dư Modal credit và giá GPU phải kiểm tra lại ngay trước mỗi lần chạy (Mục 8)."],
    ["Luận án", "Chỉ ghi nhận là tài liệu đọc kèm", "Đã đọc toàn văn: 3 đóng góp, 4 công trình, hướng chatbot. Có cảnh báo số liệu Chương 2 và Bảng 4.7/4.8 (Mục 4) — không trích khi chưa hỏi lại tác giả."],
])

h1("7. Kế hoạch làm việc 5 tuần")
p("Lịch này tự đặt nhịp (thầy chưa cho hạn chót), ưu tiên có thứ gửi được cho thầy sớm thay vì im lặng rồi gửi một cục lớn. Phần lõi bắt buộc là PersonalAI 2.0 trọn gói, TKG-Thinker Tầng A, và đọc hiểu luận án. Tuần 5 và TKG-Thinker Tầng B là tùy chọn, có cổng chốt riêng. Mỗi pha đều có đầu ra nghiệm thu: không chấp nhận “đã chạy” mà thiếu log, bảng số hoặc phân tích lỗi.")
table(["Tuần", "Việc chính", "Đầu ra cuối tuần"], [
    ["Tuần 1", "PersonalAI P0: kiểm chứng stack (cổng quyết định — Mục 7.1) và P1: khói thử 20 tài liệu / 20 câu. Xen kẽ: đọc luận án Mở đầu + Chương 1 (§1.1, §1.2, §1.5, §1.7). Kiểm tra số dư Modal credit và giá GPU trước mọi lần chạy.", "Log P0–P1, một trace đầy đủ, danh sách lỗi và cách xử lý; ghi chú đọc Chương 1 + 3 câu hỏi đầu tiên về luận án."],
    ["Tuần 2", "PersonalAI P2: 100 câu HotpotQA đầu tiên (cấu hình BS+NR có plan enhancement) và P3: ablation tắt plan enhancement + đổi thuật toán duyệt. Đọc luận án Chương 2 (phần ý tưởng và kiến trúc).", "BÁO CÁO GIỮA KỲ gửi thầy: bảng điểm đối chiếu Bảng III/VI (ghi rõ tập 100 câu), phân tích lỗi, trạng thái TKG-Thinker sắp làm, phần đã đọc của luận án và câu hỏi xác minh số liệu."],
    ["Tuần 3", "TKG-Thinker T0: sửa lỗi repo (tên file, đường dẫn index/corpus, chọn retriever), dựng index, chạy retriever service. Tầng A: đánh giá mô hình nền trên 200 câu MULTITQ. Đọc luận án Chương 3 và Chương 4.", "Bảng Hits@1 Tầng A có ghi nhãn phạm vi, 5 trace mẫu, đề xuất có/không chạy Tầng B kèm dự toán; ghi chú đọc Chương 3–4 + bộ câu hỏi đầy đủ cho thầy/cô."],
    ["Tuần 4", "Chốt Tầng B (chạy run mini nếu qua cổng ngân sách) hoặc đào sâu Tầng A (thêm 200 câu CronQuestions) nếu không chạy Tầng B. Tổng hợp 3 tài liệu: bảng nối pipeline, 5 hướng khóa luận (Mục 5), câu hỏi cho thầy.", "BÁO CÁO CUỐI gửi thầy: đủ hai bài, chi phí thực tế, phần chưa làm được và lý do, phần luận án đã đọc và câu hỏi, hướng đề xuất cho khóa luận."],
    ["Tuần 5 (tùy chọn)", "Thử nghiệm nhỏ theo hướng luận án: chạy DE-RotatE-sinc (hoặc DE-SimplE gốc làm baseline) trên một subset ICEWS14 bằng mã nguồn của Goel và cộng sự, trên Colab/Kaggle miễn phí ($0). Chỉ làm sau khi đã hỏi rõ điểm số Bảng 4.7/4.8 hoặc quyết định trích số kèm số bảng.", "Bảng MRR/Hit@k trên subset kèm cấu hình chạy lại được, so với Bảng 4.6 có ghi rõ khác biệt quy mô; hoặc báo cáo chẩn đoán nếu mã nguồn gốc không chạy được."],
])
h2("7.1. PersonalAI 2.0 — các pha (giữ khung cũ, bổ sung bẫy mới phát hiện)")
table(["Pha", "Việc làm và đầu ra nghiệm thu"], [
    ["P0 — Dựng môi trường (ngày 1–2)", "Clone repo tại commit hiện tại, ghi lại vào nhật ký. Thử kéo dữ liệu qua DVC; nếu remote DVC lỗi, chuyển sang tự chuẩn bị tập con HotpotQA từ file CSV của HuggingFace dzigen/PAI-2_PreprocessedBenchmarks (đọc trực tiếp CSV, dataset viewer đang hỏng) hoặc từ notebook tiền xử lý trong repo, và ghi rõ thay đổi này. Kiểm chứng riêng: chạy được compose tối thiểu (Neo4j + Qdrant + OpenSearch + MongoDB + Redis + Ollama) trên môi trường sẽ dùng — lưu ý compose đầy đủ có 14 service gồm Neo4j Enterprise và image cá nhân, nên pha này phải xác định subset service tối thiểu chạy được và image nào pull được. Nghiệm thu: repo chạy được ít nhất một notebook/script ví dụ đi kèm, hoặc có ghi chép lỗi cụ thể. Đây là CỔNG QUYẾT ĐỊNH: nếu stack không chạy được trên Modal, quyết định ngay phương án B (chạy stack trên máy cá nhân với mô hình nhỏ hơn cho P1–P2 và ghi rõ độ lệch mô hình), không kéo dài quá 2 ngày."],
    ["P1 — Khói thử (ngày 3–4)", "Dựng memory graph từ khoảng 20 tài liệu, chạy pipeline với 20 câu hỏi. Nghiệm thu: log chạy end-to-end, ít nhất một trace đầy đủ gồm kế hoạch tìm kiếm, các clue-query và bằng chứng truy hồi cho một câu hỏi. Ghi lại thời gian xây đồ thị thực đo (đối chiếu 1,63–1,67 tài liệu/phút) và latency thực đo mỗi câu (đối chiếu 136 giây/câu)."],
    ["P2 — Tái hiện mini (tuần 2)", "Mở rộng graph tới đủ tài liệu cho 100 câu HotpotQA đầu tiên, chạy cấu hình BS+NR có plan enhancement, KHÔNG tiền xử lý câu hỏi (cấu hình tốt nhất ở Bảng III và Bảng VII). Nghiệm thu: bảng điểm LLM-as-a-Judge của 100 câu đặt cạnh cột HotpotQA 0,70 của Bảng III, kèm phân tích 10 câu sai theo nhóm lỗi (không tìm thấy bằng chứng, kế hoạch sai, tổng hợp sai). Chênh lệch so với bài là chấp nhận được; không chấp nhận được là thiếu log hoặc thiếu phân tích lỗi. Ghi rõ judge là Qwen2.5 7B local như bài, và prompt judge trong bản HTML v5 hiển thị trống nên prompt dùng thực tế phải tự ghi lại đầy đủ."],
    ["P3 — Ablation một biến (tuần 2)", "Trên cùng 100 câu và cùng graph: tắt plan enhancement, và đổi thuật toán duyệt sang BS+WC. Nghiệm thu: bảng ba cấu hình, kết luận một câu về việc plan enhancement có giúp ích trên tập con này không, đối chiếu mức chênh trong Bảng VI (0,67 khi bật so với 0,50 khi tắt ở cấu hình BS+NR, tập 100 câu). Xong P3 là gửi báo cáo giữa kỳ."],
])
h2("7.2. TKG-Thinker — các tầng (giữ khung cũ, bổ sung lỗi repo mới)")
table(["Tầng", "Việc làm và đầu ra nghiệm thu"], [
    ["T0 — Chuẩn bị (tuần 3, 1–2 ngày)", "Sửa 4 lỗi repo đã xác nhận: tên file tkg_retriever_sever.py; thống nhất đường dẫn index và corpus giữa script build và script launch; tự viết script build index cho e5 (repo không có); thống nhất topk=15 theo bài báo (script train đang đặt 10). Quyết định và ghi lại việc dùng retriever họ BGE theo script repo hay e5-base-v2 theo bài báo — chọn một retriever cho mỗi bảng kết quả. Tự lấy dữ liệu MULTITQ và dựng corpus_full.jsonl (ghi rõ nguồn và giấy phép). Nghiệm thu: retriever service trả về đúng top-k bộ bốn cho 5 câu truy vấn thử, có log."],
    ["Tầng A — Đánh giá suy luận (tuần 3)", "Chạy mô hình nền Qwen2.5-7B-Instruct chưa huấn luyện, theo vòng think–action–observation bằng prompting với instruction.txt của repo, trên 200 câu test MULTITQ phân tầng theo loại câu hỏi; tính Hits@1 bằng exact match và đối chiếu với các dòng baseline dạng prompting trong Bảng 1 (ví dụ ReAct RAG 0,398 overall). Vòng lặp suy luận phải tự viết (repo không có script eval đơn giản) — ghi rõ đây là harness của sinh viên. Nghiệm thu: bảng kết quả ghi nhãn rõ “mô hình nền, không huấn luyện — không phải kết quả TKG-Thinker”, kèm 5 trace mẫu cho thấy mô hình gọi đúng hoặc không đúng công cụ thời gian."],
    ["Tầng B — Huấn luyện mini (tuần 4, tùy chọn, có cổng chốt)", "Chỉ mở khi Tầng A xong, tín dụng còn đủ và đã tính trước chi phí. Nội dung: SFT nhỏ (ưu tiên LoRA) trên một tập quỹ đạo tự xây từ tập train MULTITQ theo đúng định dạng quỹ đạo mà repo ngoài của OPPO-PersonalAI mô tả (tự viết code sinh quỹ đạo; teacher GPT-4o tốn phí API — nếu dùng teacher local thì ghi rõ đã đổi phương pháp), sau đó GRPO với số step hạn chế trên tập con vài trăm prompt, 1 GPU, trần chi phí chốt trước khi chạy; vượt trần thì dừng và báo cáo ở trạng thái dở dang. Nghiệm thu: đường cong reward trong log huấn luyện, Hits@1 trên cùng 200 câu của Tầng A trước và sau huấn luyện. Mọi con số ở tầng này ghi nhãn “run mini quy mô nhỏ”, tuyệt đối không đặt cạnh 0,855 của Bảng 1 như một tái hiện ngang hàng."],
])
h2("7.3. Luận án — trục đọc và thử nghiệm tùy chọn")
table(["Việc", "Nội dung và đầu ra"], [
    ["Đọc theo Mục 4.5", "Tuần 1: Mở đầu + Chương 1. Tuần 2: Chương 2 (ý tưởng, kiến trúc; đọc bảng số kèm cảnh báo). Tuần 3: Chương 3 + Chương 4. Tuần 4: Kết luận + tổng hợp. Đầu ra: ghi chú đọc theo chương (mỗi chương 1 trang: bài toán, ý tưởng, kết quả, điểm chưa hiểu), và bộ câu hỏi cho thầy/cô (Mục 11)."],
    ["Xác minh số liệu", "Trước khi trích bất kỳ số nào của Chương 2 hoặc số ICEWS05-15 của Chương 4 trong văn bản gửi thầy, hỏi lại tác giả theo các câu hỏi ở Mục 11 (hỏi khéo, dưới dạng xin xác minh để trích dẫn đúng). Trong báo cáo giữa kỳ, chỉ nêu nhận định định tính của Chương 2 và số Bảng 3.4/Bảng 4.6 kèm số bảng."],
    ["Thử nghiệm nhỏ tuần 5 (tùy chọn)", "Chạy DE-SimplE gốc và DE-RotatE-sinc trên subset ICEWS14 bằng mã nguồn của Goel và cộng sự, trên Colab/Kaggle miễn phí. Ghi rõ mọi khác biệt so với cấu hình của luận án (epoch, tỷ lệ nhúng động, phần cứng). Nếu mã nguồn gốc không chạy được, đầu ra là báo cáo chẩn đoán đầy đủ, không ép số."],
])
h2("7.4. Rủi ro đã thấy trước và phương án B")
table(["Rủi ro", "Ảnh hưởng", "Phương án B"], [
    ["Remote DVC của repo PersonalAI không kéo được dữ liệu", "Không có graph dựng sẵn và tập con của bài", "Tự dựng tập con HotpotQA từ file CSV HuggingFace hoặc notebook tiền xử lý trong repo; ghi rõ trong báo cáo đây là tập con tự chuẩn bị"],
    ["Stack 14 service (Neo4j Enterprise, image cá nhân) không chạy gọn trên Modal", "P1 tắc, mất thời gian dựng môi trường", "Chạy subset service tối thiểu; nếu vẫn không được, chạy stack trên máy cá nhân (mô hình 3B cho khói thử) và ghi rõ độ lệch; quyết định ngay ở P0, không kéo dài quá 2 ngày"],
    ["Tốc độ dựng graph chậm hơn dự kiến", "P2 vượt thời gian và ngân sách", "Chỉ nạp tài liệu liên quan tới 100 câu đã chọn; ghi lại tốc độ thực đo"],
    ["Repo TKG-Thinker thiếu data/SFT/checkpoint và có 5 lỗi", "Không thể “đánh giá TKG-Thinker” theo nghĩa đầy đủ", "Giữ đúng hai tầng A/B; sửa lỗi repo có ghi chép; harness tự viết ghi nhãn rõ"],
    ["Lệch retriever giữa bài (e5) và repo (script BGE)", "Số đo không đối chiếu được", "Một retriever cho mỗi bảng, ghi cấu hình ở đầu bảng; nếu có thời gian, chạy Tầng A với cả hai như một ablation retriever"],
    ["Số liệu luận án Chương 2 và Bảng 4.7/4.8 mâu thuẫn", "Trích sai số trong báo cáo gửi thầy", "Chỉ nêu định tính + số kèm số bảng; hỏi lại tác giả trước khi trích; không tự sửa số"],
    ["Tín dụng Modal cạn giữa chừng", "Dở dang cả hai bài", "Thứ tự ưu tiên PersonalAI trước; Tầng B tách riêng và lùi được sang kỳ tín dụng sau; trục luận án chạy $0 trên Colab/Kaggle"],
])

h1("8. Ngân sách: không dùng số cũ làm căn cứ — kiểm tra lại trước mỗi lần chạy")
p("Lộ trình ngày 10/11/2026 ước tính phần lõi 12–20 USD và Tầng B 13–21 USD. Các con số này là ước tính theo giờ GPU tại thời điểm lập, chưa kiểm chứng lại, và từ đó đến nay tài khoản Modal đã dùng thêm cho các việc khác (các lần chạy HELIX). Tài liệu này KHÔNG khẳng định số dư còn lại. Trước pha chạy đầu tiên, Triệu phải kiểm tra số dư tín dụng Modal hiện tại và giá GPU hiện tại, ghi lại vào bảng theo dõi chi phí, rồi mới chốt quy mô từng pha. Mọi run vượt trần của pha phải dừng và báo lại trước khi chạy tiếp. Quy tắc dừng: mỗi pha ghi chi phí thực tế vào cùng một bảng; lệch quá 30% so với ước tính thì dừng và xem lại quy mô; không chạy nối hai run lớn trong cùng một ngày khi chưa xem log và chi phí của run trước; Tầng B chỉ bắt đầu khi có dự toán bằng văn bản và còn đủ tín dụng sau khi trừ phần lõi. Trục đọc luận án và thử nghiệm nhỏ tuần 5 chạy trên Colab/Kaggle miễn phí, $0, không động vào tín dụng Modal. Không dùng API trả phí (GPT-4o) cho bất kỳ bước nào khi chưa chốt ngân sách riêng — đặc biệt là bước sinh quỹ đạo SFT của Tầng B.")

h1("9. Kiến thức nền: học đúng phần sắp dùng, theo từng pha")
p("Nền lý thuyết hiện tại được ghi nhận trung thực là chưa có ở cả bốn mảng đồ thị tri thức, RAG, học tăng cường và hệ đa tác tử; điểm mạnh là Python, tự dùng được GitHub/Modal/Kaggle, và phân tích kết quả. Lộ trình vì thế không bắt đầu bằng một khóa học dài, mà gắn mỗi chủ đề với pha cần nó, lấy chính bài báo, luận án và repo làm tài liệu chính. Tài liệu tự học 16 trang đã giao ngày 10/11/2026 (7 khối kiến thức, học just-in-time) vẫn dùng được cho trục PersonalAI/TKG-Thinker; bảng dưới đây bổ sung phần luận án và cập nhật thứ tự.")
table(["Chủ đề", "Dùng ở pha", "Nguồn học tối thiểu"], [
    ["Đồ thị tri thức, bộ ba/bộ bốn, KGC, độ đo Hit@k/MR/MRR", "Mọi pha; đọc luận án tuần 1", "Luận án §1.1, §1.2, §1.5; TKG-Thinker §1"],
    ["GraphRAG, memory graph, embedding, BM25", "P0–P2", "PAI-2 §II, §III; mã nguồn thư mục src/ của repo PersonalAI"],
    ["Duyệt graph: BeamSearch, WaterCircles, Naive Retriever", "P2–P3", "PAI-2 §IV-A, Bảng VI; phần mô tả kế thừa từ PAI-1 trong §II (đọc PAI-1 nếu cần chi tiết)"],
    ["Lập kế hoạch tìm kiếm và clue-query", "P1–P3", "PAI-2 §III-B–III-C, Phụ lục A–B"],
    ["Nhúng từ, GRU, học chuyển giao, BERT/FastText", "Đọc Chương 2", "Luận án §2.1–2.2; bài báo gốc GloVe-GRU-KGC nếu cần"],
    ["ViT, T5, hợp nhất đa phương thức, huấn luyện đối kháng", "Đọc Chương 3", "Luận án §3.1–3.2"],
    ["Số phức, RotatE, nhúng lịch đại, hàm sinc", "Đọc Chương 4; tuần 5 tùy chọn", "Luận án §4.1–4.3; bài báo DE-SimplE của Goel và cộng sự"],
    ["Đồ thị tri thức thời gian, ràng buộc before/after/first/last", "T0–Tầng A", "TKG-Thinker §1, Phụ lục A.2"],
    ["Vòng ReAct: think–action–observation và gọi công cụ", "Tầng A", "TKG-Thinker §4.2.1, Hình 2, instruction.txt trong repo"],
    ["SFT cold-start, rejection sampling, RLVR, GRPO/PPO, reward", "Quyết định Tầng B", "TKG-Thinker §3, §4.1, §4.2.2–4.2.3, Phụ lục A.3/A.5; cấu hình trong thư mục verl/ của repo"],
])

h1("10. Báo cáo cho thầy: mở đầu bằng câu phạm vi, rồi mới đến số")
p("Cả hai báo cáo (giữa kỳ cuối tuần 2 và báo cáo cuối) dùng cùng một khung. Khung này đặt câu phạm vi lên đầu: thầy đọc câu đầu là biết ngay phần nào là tái hiện, phần nào là đánh giá, phần nào chưa làm — không phải đọc đến cuối mới phát hiện.")
numbered([
    "Câu phạm vi: một đến hai câu, nêu đúng loại việc, quy mô, mô hình, phần cứng — cho cả ba tài liệu (phần luận án ghi rõ là đọc hiểu, không phải thử nghiệm, trừ khi tuần 5 đã chạy).",
    "Cấu hình và dữ liệu: phiên bản repo/commit, mô hình, embedding/retriever, số câu hỏi, số tài liệu, các lỗi repo đã sửa — đủ để người khác chạy lại.",
    "Kết quả và đối chiếu: bảng số đo của mình đặt cạnh số tương ứng trong bài, ghi rõ số của bài thuộc bảng nào, phiên bản nào, tập bao nhiêu câu.",
    "Phân tích lỗi và trace mẫu: ít nhất 5–10 trường hợp sai, phân nhóm nguyên nhân; kèm một trace chạy đúng và một trace chạy sai.",
    "Phần chưa làm được: phần của bài chưa chạy được và lý do cụ thể (dữ liệu, checkpoint, chi phí, phần cứng), không nói chung chung.",
    "Chi phí thực tế: số tiền Modal thực tế đã tiêu, đối chiếu dự toán; phần $0 ghi rõ $0.",
    "Phần luận án: chương đã đọc, hiểu được gì, câu hỏi xác minh số liệu, và hướng khóa luận đề xuất (Mục 5) cần thầy cho ý kiến.",
])
p("Câu phạm vi mẫu cho PersonalAI 2.0: “Em tái hiện suy luận pipeline hỏi–đáp của PersonalAI 2.0 ở quy mô nhỏ: xây dựng memory graph từ [X] tài liệu HotpotQA, đánh giá trên 100 câu hỏi đầu tiên bằng LLM-as-a-Judge (Qwen2.5-7B), cấu hình BS+NR có plan enhancement, không tiền xử lý câu hỏi, trên 1 GPU Modal. Bài báo không huấn luyện mô hình nên phần thử nghiệm này không có giai đoạn huấn luyện; số đối chiếu là cột HotpotQA trong Bảng III và Bảng VI của bản v5.” Câu phạm vi mẫu cho TKG-Thinker, Tầng A: “Em đánh giá suy luận không huấn luyện của mô hình nền Qwen2.5-7B-Instruct với retriever và các công cụ thời gian của repo TKG-Thinker trên 200 câu MULTITQ. Đây không phải kết quả của TKG-Thinker đã qua SFT+RL (bản gốc huấn luyện trên 8 GPU A800 và repo không phát hành checkpoint), mà là mức nền để đối chiếu trước khi quyết định có chạy huấn luyện mini hay không.”")
p("Những câu KHÔNG được nói trong bất kỳ báo cáo nào: “đạt 0,64 như bài báo” từ mini-run PersonalAI; “tái hiện TKG-Thinker” từ Tầng A; “89% so với 28%” cho MINE-1; bất kỳ số MR/MRR nào của Bảng 2.6/2.7 trong luận án khi chưa hỏi lại tác giả; “+9 điểm” mà không nói rõ đó là mức hơn lấy cấu hình tốt nhất từng benchmark; bất kỳ con số chi phí nào như thể đó là báo giá đã kiểm chứng.")

h1("11. Câu hỏi để hỏi thầy và cô Anh")
p("Năm câu đầu về luận án, hỏi khéo dưới dạng xin xác minh để trích dẫn đúng. Hai câu cuối về hướng đi, hỏi sau báo cáo giữa kỳ khi đã có kết quả thử nghiệm trong tay.")
numbered([
    "Ở Bảng 2.6–2.7 của luận án, một số hàng có MR và MRR không tương thích nhau về mặt toán học (ví dụ MR 615 nhưng MRR 0,985) — có phải do lỗi trình bày bảng không, và con số đúng cần hiểu thế nào?",
    "Vì sao ở Chương 2 chỉ huấn luyện trước trên 1/10 OlpBench, và nếu huấn luyện trên toàn bộ OlpBench thì kết quả chuyển giao sang ReVerb có thay đổi không? Có mã nguồn hoặc tham số huấn luyện để em tái hiện không?",
    "Ở Chương 4, Bảng 4.7 và Bảng 4.8 cho hai bộ số khác nhau cho DE-RotatE-sinc 100 epoch trên ICEWS05-15 — đâu là kết quả chính thức, và sự khác biệt đến từ nền tảng chạy hay từ lần chạy khác nhau?",
    "Thầy/cô đánh giá thế nào về việc kết hợp hoàn thiện đồ thị tri thức với hệ thống hỏi đáp (hướng “tích hợp vào chatbot” ở tr. in 128): nên hoàn thiện KG trước rồi mới truy hồi, hay nên để mô hình hỏi đáp tự học cách chịu đựng KG thiếu? Với sinh viên năm 3 thì nên bắt đầu từ thí nghiệm nhỏ nào?",
    "Nhóm nghiên cứu của cô Anh hiện đang làm tiếp hướng nào trong các hướng ở tr. in 127–128 (DOGE, CMR, tích chập trên nhúng lịch đại, chatbot)? Em có thể tham gia hoặc thử nghiệm phần nào ở quy mô nhỏ trong khuôn khổ khóa luận?",
    "Sau khi thầy xem báo cáo giữa kỳ: trong 5 hướng kết hợp ở Mục 5, hướng nào thầy thấy phù hợp nhất làm hướng khóa luận, và thầy muốn em đào sâu thêm phần nào trước báo cáo cuối?",
    "Về cơ chế làm việc: khi em có câu hỏi chuyên môn về luận án và hướng hoàn thiện đồ thị tri thức, em nên hỏi trực tiếp thầy, hay trao đổi thêm với nhóm của cô Anh rồi tổng hợp lại báo cáo thầy?",
])

h1("12. Nguồn đã kiểm chứng")
p("Tất cả các nguồn dưới đây được mở và đọc trực tiếp ngày 12/11/2026, trừ những mục ghi rõ là chưa mở.")
bullets([
    "PersonalAI 2.0, arXiv:2605.13481 — https://arxiv.org/abs/2605.13481 (bản mới nhất v5: https://arxiv.org/html/2605.13481v5). Chưa mở: bản PDF của bài báo (prompt judge trong HTML hiển thị trống).",
    "Repo PersonalAI — https://github.com/Dzigen/PersonalAI (HEAD 82bf3ac, 12/10/2026). Chưa kiểm chứng: remote DVC, khả năng pull image Docker cá nhân.",
    "Dataset PAI-2 — HuggingFace dzigen/PAI-2_PreprocessedBenchmarks (dataset viewer bị lỗi; đọc trực tiếp file CSV).",
    "TKG-Thinker, bản EMNLP 2026 trên ACL Anthology — https://aclanthology.org/2026.emnlp-main.152/ và https://aclanthology.org/2026.emnlp-main.152.pdf.",
    "TKG-Thinker, arXiv:2602.05818 — https://arxiv.org/abs/2602.05818 (chỉ mở trang abstract; toàn văn PDF arXiv v2 chưa đọc riêng).",
    "Repo TKG-Thinker — https://github.com/carryTatum/TKG-Thinker (HEAD dde197c, 08/09/2026). Chưa mở: repo ngoài OPPO-PersonalAI/Agent_Foundation_Models; hàm reward compute_score_em.",
    "Luận án Tiến sĩ Nguyễn Thị Thùy Anh — file AnhNTT_Luan-an_27-11-2025.pdf, đính kèm mail thầy Thụy 13:59 ngày 10/11/2026 (3.249.856 byte, 153 trang PDF). Bản sao lưu tại thư mục làm việc của mục tiêu tìm giảng viên hướng dẫn; bản tóm tắt chi tiết từng chương lưu cùng thư mục.",
    "Lộ trình thử nghiệm 2 bài ngày 10/11/2026 và lộ trình tự học 16 trang — tài liệu đã giao trước đó; các điểm đã sửa so với lộ trình cũ liệt kê tại Mục 6.",
])
p("Ghi chú về những gì tài liệu này chưa khẳng định: hạn chót của thầy (chưa có — lịch 5 tuần là đề xuất tự đặt); số dư tín dụng Modal và giá GPU tại thời điểm chạy thực tế (phải kiểm tra lại); khả năng chạy stack PersonalAI trên Modal (chỉ kết luận được sau pha P0); các số liệu luận án đã ghi cảnh báo (chỉ kết luận được sau khi hỏi lại tác giả). Bốn điểm này được nêu trong báo cáo giữa kỳ nếu vẫn chưa rõ.", italic=True)

doc.save(OUT)
print("saved:", OUT)
