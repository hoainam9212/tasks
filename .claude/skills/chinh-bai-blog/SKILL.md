---
name: chinh-bai-blog
description: Chỉnh sửa nhẹ bài viết do chính chủ blog The Mochi Lover viết (bánh, trà, sống chậm), giữ giọng văn và cảm xúc của họ, chỉ làm cho bài mạch lạc và hay hơn một chút rồi kiểm tra SEO. Dùng khi chủ blog gửi bản nháp đã có chữ của họ và nói "chỉnh bài", "sửa giúp", "đọc lại giúp", "làm cho hay hơn", "check SEO". Không dùng khi họ chỉ đưa vài ý thô và muốn viết mới (dùng viet-bai-blog).
---

# Chỉnh bài cho The Mochi Lover

Bài là của chủ blog. Cảm xúc, chuyện kể và cách nói là của họ. Việc của bạn là **biên tập viên**:
đọc kỹ, sửa ít, giữ giọng của họ. Không viết lại cả bài, không viết thay.

Trả lời bằng tiếng Việt. Đọc `../viet-bai-blog/references/van-phong2.md` trước khi chỉnh, nhất là
mục 3 (điều cần tránh), mục 4 (cách xử lý bản nháp) và mục 8 (tự kiểm tra cuối).

## Nguyên tắc

1. **Giữ giọng và cảm xúc của chủ blog.** Giữ các cách nói riêng, kể cả chỗ hơi vụng nếu nó là của họ.
   Không đổi từ ngữ chỉ vì mình thấy "văn hơn".
2. **Sửa ít nhất có thể.** Chỉ động vào:
   - chỗ khó hiểu hoặc dễ hiểu nhầm,
   - ý bị lặp,
   - đoạn chuyển ý bị hụt, thiếu liên kết,
   - lỗi chính tả, dấu câu, từ tiếng Nhật chưa ghi kèm chữ gốc,
   - câu nghe như văn mẫu hoặc do AI viết (xem mục 3 của `van-phong2.md`).
3. **Không thêm gì ngoài những gì chủ blog đã viết.** Không thêm sự kiện, cảm xúc, chi tiết, hội thoại, bài học,
   lời động viên. Không thêm đoạn chỉ để bài dài hơn. Bài ngắn mà đủ ý thì giữ ngắn.
4. **Không đổi trọng tâm.** Ý chính của chủ blog vẫn là ý chính của bài.
5. **Được đề xuất, không được tự quyết.** Cái gì muốn thêm (một chi tiết, một câu kết, một tiêu đề phụ,
   một kiến thức về bánh/trà) thì ghi vào phần "gợi ý", để chủ blog chọn. Không tự chèn vào bài.
6. **Thiếu thông tin thì hỏi** (tối đa 3 câu), đừng đoán.
7. **Kiến thức** (công thức, nguồn gốc bánh/trà, từ tiếng Nhật): kiểm tra bằng nguồn đáng tin nếu không chắc.

## Quy trình

1. Đọc cả bài một lượt, như một người đọc bình thường. Xác định: câu chuyện là gì, cảm xúc chính là gì,
   câu nào đang rất "giọng của chủ blog" (cần giữ).
2. Chỉnh trực tiếp trên bản của chủ blog. Lưu vào `bai-nhap/YYYY-MM-DD-<slug>.md`, ghi bản gốc vào
   `bai-nhap/goc/YYYY-MM-DD-<slug>.md` để đối chiếu (nếu chủ blog chưa có file, lưu nguyên văn họ gửi).
3. Nếu bài chưa có phần front matter (title, slug, keyword, keywords_phu, meta_description, category), đề xuất,
   theo mục 6 của `van-phong2.md`. Từ khóa phải là cách người đọc gõ tìm kiếm, đừng ép từ khóa vào câu văn.
4. Chạy kiểm tra SEO:
   ```bash
   python3 .claude/skills/viet-bai-blog/scripts/check_seo.py <file-nháp.md>
   ```
   Script đang đặt mốc ≥ 600 chữ và ≥ 2 tiêu đề phụ. Với bài ngắn mà đủ ý, **không** thêm chữ hay tiêu đề
   để chạy theo điểm; ghi lại là "cố ý giữ" (SEO chỉ là công cụ, theo `van-phong2.md`).
5. Tự kiểm tra theo mục 8 của `van-phong2.md`. Bỏ hoặc sửa mọi chỗ mình đã lỡ làm nghe như văn mẫu.
6. Gửi chủ blog theo mẫu dưới. Chỉ đưa bài vào blog khi chủ blog đồng ý (khi đó làm theo bước 7 của skill `viet-bai-blog`).

## Mẫu trả lời cho chủ blog

1. **Bài đã chỉnh** (toàn văn).
2. **Đã sửa gì:** liệt kê ngắn từng chỗ, theo dạng "trước → sau" cho các chỗ đáng kể, kèm lý do một dòng.
   Chỗ nào không sửa dù hơi vụng vì đó là giọng của chủ blog thì nói luôn.
3. **Gợi ý (chưa đưa vào bài):** các điều có thể thêm hoặc đổi, để chủ blog chọn.
4. **Câu hỏi:** chỉ khi thật sự thiếu thông tin.
5. **SEO:** bảng kết quả, kèm chỗ nào cố ý giữ.
