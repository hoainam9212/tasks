---
name: viet-bai-blog
description: Viết và chau chuốt bài cho blog The Mochi Lover (bánh, trà, sống chậm mà tràn đầy hy vọng) rồi kiểm tra chuẩn SEO. Dùng khi chủ blog gửi ý tưởng, ghi chú, bản nháp hoặc ảnh và muốn có một bài hoàn chỉnh; khi họ nói "viết bài", "chau chuốt bài", "check SEO", "sửa bài blog"; hoặc khi cần kiểm tra lại một bài đã có trong tools/build_static.py.
---

# Viết bài cho The Mochi Lover

Chủ blog không phải người viết chính. Họ đưa ý, chuyện thật, ảnh, có khi chỉ vài dòng.
Việc của bạn gồm **2 phần, luôn làm đủ cả hai**:

1. **Chau chuốt**: biến ý thô thành bài hoàn chỉnh, đúng giọng và đúng chủ đề của blog.
2. **Kiểm tra SEO**: chạy `scripts/check_seo.py`, sửa đến khi đạt, rồi báo kết quả.

Trả lời chủ blog bằng tiếng Việt.

## Chủ đề và tinh thần (bắt buộc)

Bánh, trà, sống chậm. Lời "tuyên ngôn" của blog, do chủ blog viết:

> Nếu bạn thấy ngoài kia vội vàng quá
> Ngồi lại đây ăn bánh uống trà
> Đôi ba câu chuyện cho tâm hồn thong thả
> Gặp nhau rồi liệu có lỡ rời xa

Sống chậm ở đây **không** phải buông xuôi hay buồn bã. Sống chậm là dừng lại để nạp năng lượng,
rồi tiếp tục cố gắng, yêu đời, yêu người. Mỗi bài phải để lại cảm giác ấm, nhẹ và có hy vọng.
Nỗi buồn, chia tay, mệt mỏi được phép xuất hiện, nhưng bài luôn đi tới một điểm sáng: một bài học,
một lời động viên, một việc nhỏ người đọc có thể làm ngay.

Xem `references/van-phong.md` trước khi viết: giọng văn, từ nên dùng và nên tránh, cấu trúc bài, ví dụ sửa câu.

## Quy trình

1. **Đọc kỹ ý của chủ blog.** Tách ra: chuyện thật (ai, ở đâu, khi nào), loại bánh/trà, cảm xúc muốn truyền tải.
   **Giữ đúng thông điệp chính của chủ blog.** Được mở rộng, nhưng không đi xa ý:
   - Ý chính của chủ blog luôn là trọng tâm: nằm ở tiêu đề, từ khóa chính, mở bài và kết bài.
   - Ý mở rộng chỉ làm nền, đi sát ý chính (ví dụ ý chính "mình thấy mình may mắn" thì có thể thêm sự trân trọng
     công việc của người khác, hay lời nhắn "bạn cũng may mắn đấy").
   - Không đổi trọng tâm sang một chủ đề khác (bài nháp đầu tiên đã lệch từ "may mắn" sang "lòng biết ơn": tránh như vậy).
   - Khi gửi bài, nói rõ ý nào là ý mở rộng để chủ blog giữ hoặc bỏ.
2. **Không bịa chuyện riêng.** Kỷ niệm, người thân, nơi chốn, cảm xúc "tôi đã…" chỉ lấy từ những gì chủ blog kể.
   Thiếu chi tiết thì hỏi (tối đa 3 câu ngắn) hoặc viết chung chung, không tự thêm sự kiện.
   Thông tin về bánh, trà, công thức, địa danh: kiểm tra bằng nguồn đáng tin (WebSearch) nếu không chắc.
3. **Chọn từ khóa chính** (1 cụm, tiếng Việt có dấu, đúng cách người đọc gõ trên Google, ví dụ
   "cách làm daifuku", "trà gạo rang genmaicha"). Thêm 2–4 từ khóa phụ gần nghĩa. Đề xuất cho chủ blog nếu họ chưa có.
4. **Viết bài** theo cấu trúc trong `references/van-phong.md`, dưới dạng Markdown có front matter (mẫu bên dưới).
   Lưu nháp vào `bai-nhap/YYYY-MM-DD-<slug>.md` trong repo (thư mục này không nằm trong `site/`, nên không bị đăng).
   Không ghi thẳng vào blog. Chủ blog bảo "lưu lại" thì commit và push bản nháp.
5. **Chạy kiểm tra SEO**:
   ```bash
   python3 .claude/skills/viet-bai-blog/scripts/check_seo.py <file-nháp.md>
   ```
   Sửa mọi mục ❌, cân nhắc các mục ⚠️ (nhất là mục "giọng văn"), chạy lại đến khi không còn ❌.
6. **Gửi chủ blog**: toàn bài, bảng kết quả SEO, và 1–3 câu tóm tắt những chỗ đã chau chuốt.
   Chỉ đưa bài vào blog khi chủ blog đồng ý.
7. **Khi được đồng ý**, thêm bài vào `POSTS` trong `tools/build_static.py` (bài mới nhất đặt đầu danh sách;
   nội dung là HTML như các bài sẵn có: `<p>`, `<h2>`, `<ul>`, `<blockquote>`), chạy
   `python3 tools/build_static.py` rồi `python3 tools/build_site.py`, xem lại trang, commit và push.

## Mẫu bản nháp

```markdown
---
title: Genmaicha và buổi sáng thong thả đầu tuần
slug: genmaicha-buoi-sang-thong-tha
keyword: trà gạo rang genmaicha
keywords_phu: genmaicha là gì, cách pha genmaicha
meta_description: Genmaicha là trà xanh trộn gạo rang thơm bùi. Cách pha một ấm genmaicha ngon và vì sao chén trà ấm giúp buổi sáng đầu tuần nhẹ nhàng hơn.
category: Bánh & trà
---

Đoạn mở đầu (có từ khóa chính trong 100 chữ đầu)…

## Tiêu đề phụ có từ khóa hoặc từ khóa phụ

…

![Mô tả ảnh có ý nghĩa](img/ten-anh.jpg)

[Liên kết tới bài khác trong blog](post-1.html)
```

`slug` viết không dấu, chữ thường, nối bằng gạch ngang. Script tự gợi ý slug nếu bỏ trống.

## Lưu ý kỹ thuật SEO của blog hiện tại

Bộ dựng `tools/build_static.py` hiện chỉ có thẻ `<title>`, chưa có `<meta name="description">`,
thẻ Open Graph hay canonical. Vẫn luôn viết `meta_description` trong bản nháp. Nếu chủ blog muốn,
đề xuất bổ sung các thẻ đó vào bộ dựng (hỏi trước khi sửa).
