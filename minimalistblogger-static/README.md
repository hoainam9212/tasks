# MinimalistBlogger – bản HTML tĩnh

Bản chuyển đổi theme WordPress **MinimalistBlogger** (SuperbThemes, v123.3) sang HTML/CSS tĩnh.
Không cần WordPress, PHP hay database. Mở file `.html` bằng trình duyệt là chạy, hoặc upload lên
bất kỳ hosting tĩnh nào (GitHub Pages, Netlify, Cloudflare Pages…).

## Các trang

| File | Nội dung |
|---|---|
| `index.html` | Trang chủ: banner, danh sách bài viết, phân trang, sidebar |
| `post-1.html` … `post-3.html` | 3 bài viết mẫu (công thức daifuku, các loại daifuku, cách bảo quản) |
| `about.html` | Mẫu trang tĩnh (Giới thiệu) |
| `404.html` | Trang không tìm thấy |

## Thư mục

```
style.css              CSS gốc của theme, chỉ đổi font Lato thành Be Vietnam Pro
css/static.css         Vài dòng CSS bổ sung cho bản tĩnh
css/font-awesome.min.css, fonts/   Icon Font Awesome 4
js/jquery.min.js       jQuery 3.7.1 (để sẵn, chạy được khi không có mạng)
js/script.js           JS gốc của theme: menu trên điện thoại
js/skip-link-focus-fix.js
img/header-image.jpg   Ảnh banner (2000×621)
```

Nội dung bài viết, tên blog "The Mochi Lover", ngày đăng và tác giả "Admin" là nội dung mẫu để xem thử giao diện.

## Cách sửa

- **Tên blog / khẩu hiệu**: sửa `The Mochi Lover` và dòng `site-description` ở đầu mỗi file `.html`.
- **Menu**: sửa các thẻ `<li class="menu-item">` trong `<ul id="primary-menu">`.
- **Thêm bài viết mới**: copy một file `post-*.html` thành file mới (ví dụ `post-4.html`), sửa tiêu đề và nội dung,
  rồi thêm một khối `<article>` trỏ tới file đó trong `index.html`.
- **Ảnh banner**: thay `img/header-image.jpg` (tỉ lệ khoảng 3,2 : 1, ví dụ 2000×621).
- **Màu sắc**: thêm CSS vào `css/static.css` (đừng sửa `style.css` để dễ cập nhật theme sau này).

Font chữ tải từ Google Fonts: **Be Vietnam Pro** cho chữ thường và **Merriweather** cho tiêu đề, cả hai đều có đủ dấu tiếng Việt. Font Lato gốc của theme không có bộ chữ tiếng Việt nên chữ có dấu bị lệch cỡ, vì vậy đã được thay. Khi không có mạng, trình duyệt sẽ dùng font dự phòng.

## Tạo lại trang bằng script

Nội dung các trang (tên blog, khẩu hiệu, 3 bài viết, trang Giới thiệu) nằm trong `tools/build_static.py` ở thư mục gốc repo.
Sửa nội dung trong file đó rồi chạy:

```
python3 tools/build_static.py
```

Script tạo lại `index.html`, `post-*.html`, `about.html`, `404.html` và `css/static.css`, không đụng tới README hay ảnh.
Muốn thay ảnh banner: thêm `--banner duong-dan/anh.jpg`. Chân trang có link "Mochi Apps" trong mục Liên kết (mặc định trỏ `../mochi-apps/index.html`; đổi bằng `--apps-url https://...`). Thêm link Facebook/Instagram vào danh sách `SOCIAL` trong script thì hàng icon tròn tự hiện trên dòng ©. Muốn lấy lại CSS/JS từ theme gốc: giải nén file zip theme rồi thêm `--theme duong-dan/minimalistblogger`.
Lưu ý: nếu bạn đã sửa trực tiếp các file `.html`, chạy script sẽ ghi đè những thay đổi đó.

## Bản quyền

Theme phát hành theo giấy phép GPL (xem `LICENSE`). jQuery theo giấy phép MIT, Font Awesome 4 theo SIL OFL / MIT.
