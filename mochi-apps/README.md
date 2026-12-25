# Mochi Apps – trang tải app

Trang tĩnh (theme MinimalistBlogger) liệt kê các app: Nihongo Sensei, Tin Học Cùng Mochi, Đi Chợ Chung, 30 ngày CCDV-F
(riêng tư: chỉ link tới trang có khóa, không bỏ APK/web vào đây).
Mỗi app có trang riêng: nút tải, thông tin, tính năng, lịch sử phiên bản. Có trang hướng dẫn cài APK (`cai-apk.html`).
Chân trang có link quay về blog The Mochi Lover (mục Liên kết); mặc định trỏ `../minimalistblogger-static/index.html`,
đổi bằng `--blog-url https://...` khi đưa lên tên miền thật.

Nội dung nằm trong `tools/build_mochi_apps.py` (danh sách `APPS`). Sửa xong chạy từ thư mục gốc repo:

```
python3 tools/build_mochi_apps.py
```

## Đưa bản APK mới lên

1. Tạo GitHub Release và tải file `.apk` lên (không bỏ APK vào thư mục này: GitHub Pages giới hạn 100 MB/file và làm repo nặng).
2. Thêm một dòng vào đầu danh sách `releases` của app trong script:
   `{"version": "1.7.0", "date": "2026-12-01", "url": "<link tải .apk>", "size": "38 MB", "notes": ["..."]}`
3. Chạy lại script, commit và push.

Phiên bản có `"url": None` hiện nút xám "Chưa có file APK" (không để link giả).
Mỗi bản mới phải ký cùng keystore với bản cũ thì người dùng mới cài đè được.
