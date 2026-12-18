# Ghi chú tải Dataset.zip — phiên 22/11/2026 tối (~21:20+07)

Nguồn: GitHub API `repos/czy1999/MultiTQ/contents/data` (HTTP 200) — file
`data/Dataset.zip`, kích thước 40.523.681 byte, git blob SHA
`a3f6abb8447f4d20e3de3a14cba9ef78cf8c47f8` (SHA-1 của blob GitHub, không phải
SHA-256). URL tải: https://raw.githubusercontent.com/czy1999/MultiTQ/main/data/Dataset.zip
Bằng chứng API: `dataset-zip-api.json`, `dataset-zip-api.log`.

## Lần tải 1 — LỖI (thoáng qua, đã ghi lại)
- Lệnh: `curl -L --fail -o Dataset.zip <raw URL>` (không giới hạn thời gian).
- Kết quả: treo ~10 phút ở 0 byte, sau đó `curl: (52) Empty reply from server`,
  không tạo được file nào.
- Kiểm tra ngay sau đó: HEAD tới cùng URL trả HTTP 200 trong 1,37 giây → lỗi
  thoáng qua ở phía máy chủ/proxy, không phải URL sai.

## Lần tải 2 — THÀNH CÔNG
- Lệnh: `curl -L --fail --retry 2 --retry-delay 5 --max-time 600 -sS -o Dataset.zip <raw URL>`.
- Kết quả: xong trong ~2 giây. Kích thước 40.523.681 byte — khớp đúng API.
- SHA-256: `0705705ee7acae36f29fbe64775ff8519eb24095c330727831caa5f710421126`
  (ghi tại `dataset-zip-sha256.txt`).

## Các nguồn thay thế đã thăm dò (HEAD, không tải)
- `github.com/czy1999/MultiTQ/raw/main/data/Dataset.zip` → HTTP 302 (redirect,
  không dùng).
- `cdn.jsdelivr.net/gh/czy1999/MultiTQ@main/data/Dataset.zip` → HTTP 403 (không dùng).
- `codeload.github.com/czy1999/MultiTQ/zip/refs/heads/main` → HTTP 200 (không dùng;
  chỉ dự phòng vì tải cả repo).
