# Dữ liệu lớn - nguồn tải và mã băm

Các file dưới đây không đưa vào repo vì dung lượng lớn. Tải lại từ nguồn gốc rồi đối
chiếu mã băm SHA-256 để chắc chắn đúng bản đã kiểm chứng ngày 22/11/2026.

## MULTITQ (TKG-Thinker)

Nguồn: HuggingFace `chenziyang/MultiTQ`. Giấy phép không khai báo ở nguồn, ghi rõ
nguồn khi công bố kết quả. Script tải: `../chuan-bi/bang-chung/download-multitq.sh`.

| File | Kích thước (byte) | SHA-256 |
| --- | ---: | --- |
| train.json | 136.586.564 | 89ce10b4a1ca9b53b75a1a8d6935e70d8381457cfa36dfe92a51f483ebd3a044 |
| dev.json | 20.317.458 | ad0dfe7c94dfdd7c00b4df22896d8cb3df3b860f1e5e10cd1ae110ab9791bbb7 |
| test.json | 19.266.816 | d9bf3bf23b489ecc76c7940510c718260a42350d934a6edc1c1c7efcd5238fee |

Corpus truy hồi `corpus_full.jsonl` dựng từ dữ liệu trên bằng
`../02-tkg-thinker/chuan-bi-du-lieu-va-danh-gia/build_corpus.py`: 461.329 dòng,
56.297.740 byte. Thống kê và bằng chứng dựng corpus nằm cùng thư mục với script.

## Mô hình e5-base-v2 (bộ truy hồi của TKG-Thinker)

Nguồn: HuggingFace `intfloat/e5-base-v2`, 9 file, khoảng 439 MB, file trọng số
`model.safetensors` 437.955.512 byte. Mã băm từng file:
`../02-tkg-thinker/chuan-bi-du-lieu-va-danh-gia/bang-chung/e5-hashes.txt`.

## HotpotQA (PersonalAI 2.0)

Nguồn: HuggingFace `dzigen/PAI-2_PreprocessedBenchmarks`. File câu hỏi và ngữ cảnh đã
tải và kiểm chứng ngày 22/11/2026, mã băm ở `../chuan-bi/bang-chung/hotpotqa-full-hashes.txt`,
thống kê ở `../01-personalai-2.0/hotpotqa-stats.json`, ghi chú dùng cho pha P2 ở
`../01-personalai-2.0/du-lieu-hotpotqa-p2.md`.

## Repo gốc của hai bài báo

- PersonalAI 2.0: `Dzigen/PersonalAI`. Commit đã kiểm chứng 82bf3ac, HEAD ngày
  21/11/2026 là fb65119. Chốt một commit trước khi chạy P0 và ghi vào log lần chạy.
- TKG-Thinker: `carryTatum/TKG-Thinker`, commit đã kiểm chứng dde197c.
