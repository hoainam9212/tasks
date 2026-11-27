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
img/header-image.jpg   Ảnh banner (tĩnh vật daifuku, matcha, ấm trà)
img/header-image.svg   File gốc dạng vector của ảnh banner, sửa được bằng Figma/Illustrator/Inkscape
```

Nội dung bài viết, tên blog "The Mochi Lover", ngày đăng và tác giả "Admin" là nội dung mẫu để xem thử giao diện.

## Cách sửa

- **Tên blog / khẩu hiệu**: sửa `The Mochi Lover` và dòng `site-description` ở đầu mỗi file `.html`.
- **Menu**: sửa các thẻ `<li class="menu-item">` trong `<ul id="primary-menu">`.
- **Thêm bài viết mới**: copy một file `post-*.html` thành file mới (ví dụ `post-4.html`), sửa tiêu đề và nội dung,
  rồi thêm một khối `<article>` trỏ tới file đó trong `index.html`.
- **Ảnh banner**: thay `img/header-image.jpg` (khuyên dùng ảnh 1400×436 hoặc 2800×872).
- **Màu sắc**: thêm CSS vào `css/static.css` (đừng sửa `style.css` để dễ cập nhật theme sau này).

Font chữ tải từ Google Fonts: **Be Vietnam Pro** cho chữ thường và **Merriweather** cho tiêu đề, cả hai đều có đủ dấu tiếng Việt. Font Lato gốc của theme không có bộ chữ tiếng Việt nên chữ có dấu bị lệch cỡ, vì vậy đã được thay. Khi không có mạng, trình duyệt sẽ dùng font dự phòng.

## Bản quyền

Theme phát hành theo giấy phép GPL (xem `LICENSE`). jQuery theo giấy phép MIT, Font Awesome 4 theo SIL OFL / MIT.
