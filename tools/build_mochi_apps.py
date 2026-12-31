#!/usr/bin/env python3
"""Build "Mochi Apps" (mochi-apps/): an app download / release page using the MinimalistBlogger static theme.

Edit APPS below, then run from the repo root:

    python3 tools/build_mochi_apps.py

To publish a new APK version:
  1. Copy the .apk into mochi-apps/apk/<Name>-<version>.apk (Cloudflare Pages serves it, max 25 MiB per file),
     or upload it to a GitHub Release (cloud sessions are not allowed to create releases).
  2. Add a line at the TOP of that app's "releases" list; url is "apk/<file>.apk" or the release link:
         {"version": "1.7.0", "date": "2026-12-01", "url": "https://github.com/.../app-release.apk",
          "size": "38 MB", "notes": ["Thêm ...", "Sửa lỗi ..."]},
  3. Run the script again, commit and push.
A release with "url": None is shown as "Chưa có file APK" (no fake link).

Pages and css/mochi-apps.css are always regenerated. Theme files (style.css, Font Awesome, JS, LICENSE,
banner) are copied from minimalistblogger-static/ only when missing. Nothing else is touched.
"""
import argparse
import re
import html
import shutil
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--out", type=Path, default=ROOT / "mochi-apps", help="output folder")
ap.add_argument("--theme-site", type=Path, default=ROOT / "minimalistblogger-static",
                help="static theme folder to copy style.css / fonts / js from")
ap.add_argument("--site-url", default="https://themochilover.pages.dev/apps/",
                help="public address of this folder; QR codes point to absolute links under it")
ap.add_argument("--blog-url", default="../minimalistblogger-static/index.html",
                help="link back to The Mochi Lover blog (default: sibling folder in this repo)")
args = ap.parse_args()
out = args.out

SITE_NAME = "Mochi Apps"
TAGLINE = "Nơi tải và theo dõi các ứng dụng nhà Mochi"
YEAR = "2026"
SAMPLE_NOTE = ("Thông tin phiên bản lấy từ mã nguồn trong repo. "
               "App nào chưa có file APK thì nút tải đang tắt.")

STATUS = {
    "apk": ("Android (APK)", "s-apk"),
    "web": ("Web, cài được như app", "s-web"),
    "pilot": ("Bản thử nghiệm", "s-pilot"),
    "dev": ("Đang phát triển", "s-dev"),
    "locked": ("Riêng tư, cần mật khẩu", "s-dev"),
}

APPS = [
    {
        "slug": "nihongo-sensei",
        "name": "Nihongo Sensei",
        "icon": "img/icons/nihongo-sensei.png",
        "short": "Học tiếng Nhật JLPT N5–N1 cùng mèo Sakura: kana, từ vựng, kanji, ngữ pháp, đọc, nghe, nói, viết.",
        "status": ["apk"],
        "facts": [
            ("Phiên bản trong code", "1.6.9 (versionCode 35)"),
            ("Android tối thiểu", "5.1 (API 22)"),
            ("Mã gói", "vn.nihongosensei.app"),
            ("Mạng", "Học offline; cần mạng để đăng nhập và đồng bộ tiến độ"),
            ("Mã nguồn", "nhánh <code>nihongo-sensei/master</code>"),
        ],
        "features": [
            "Bảng hiragana/katakana, mẹo nhớ tiếng Việt, luyện viết có chấm nét",
            "Khoảng 8.000 từ vựng N5–N1 với flashcard lặp lại ngắt quãng (SRS)",
            "2.211 kanji có thứ tự nét, 807 mẫu ngữ pháp",
            "Đọc hiểu có furigana, nghe hội thoại, shadowing và đóng vai bằng giọng nói",
            "Tiếng Nhật business: kính ngữ, email, điện thoại, phỏng vấn",
            "XP, chuỗi ngày học, lịch ôn và đồng bộ nhiều thiết bị",
        ],
        "web": None,
        "releases": [
            {"version": "1.6.9", "date": "2026-11-27", "url": "apk/NihongoSensei-1.6.9.apk", "size": "6,3 MB",
             "notes": ["Gom 14 trang thành 5 nhóm: Trang chủ · Học · BJT · Ôn tập · Tôi",
                       "Nút <strong>Tiếp tục</strong> trên trang chủ: quay lại đúng bài hoặc câu sách đang làm dở",
                       "Nhấn giữ icon app: lối tắt Tiếp tục / Sách BJT / Ôn tập hôm nay",
                       "Business: kịch bản đề xuất tăng tester với khách hàng",
                       "Cài đè lên bản cũ, không cần gỡ app: tiến độ học vẫn giữ nguyên"]},
        ],
    },
    {
        "slug": "tin-hoc-cung-mochi",
        "name": "Tin Học Cùng Mochi",
        "icon": "img/icons/tin-hoc-cung-mochi.png",
        "short": "Học tin học văn phòng cùng mèo Mochi: làm quen máy tính, gõ 10 ngón, Word, Excel, PowerPoint và dùng AI.",
        "status": ["web"],
        "facts": [
            ("Phiên bản trong code", "0.1.0"),
            ("Cách dùng", "Mở trên trình duyệt, hoặc cài vào máy (PWA)"),
            ("Mạng", "Chạy offline sau lần mở đầu; tiến độ lưu trong trình duyệt"),
            ("Mã nguồn", "nhánh <code>office-neko/master</code>"),
        ],
        "features": [
            "Sáu lộ trình: Làm quen máy tính, Gõ phím 10 ngón, Word, Excel, PowerPoint, Dùng AI",
            "Word, Excel, PowerPoint mô phỏng với ribbon giống Office thật",
            "Luyện gõ: kiểm tra tốc độ, trò chơi Mèo bắt cá, biểu đồ WPM",
            "Trợ lý AI mô phỏng, chạy ngoại tuyến, chấm prompt theo 5 tiêu chí",
            "Nhiều người học trên một máy, huy hiệu, phụ kiện cho Mochi",
        ],
        "web": "https://mochi-office.pages.dev",
        "releases": [],
    },
    {
        "slug": "di-cho-chung",
        "name": "Đi Chợ Chung",
        "icon": "img/icons/di-cho-chung.png",
        "short": "App đi chợ cho hai vợ chồng: chọn món, gửi sang máy kia, tick khi nhặt hàng ở siêu thị.",
        "status": ["apk"],
        "facts": [
            ("Phiên bản", "1.0.2 (versionCode 3)"),
            ("Nền tảng", "Android 10 trở lên"),
            ("Tiến độ", "Đã xong 12/13 việc, còn thử trên điện thoại thật"),
            ("Mã nguồn", "nhánh <code>di-cho-gia-dinh/feat/v1</code>"),
        ],
        "features": [
            "Chọn món từ danh mục có ảnh, gửi danh sách sang máy kia",
            "Tick món đã nhặt khi đang ở siêu thị",
            "Lưu siêu thị quen, nhắc khi đi ngang qua",
        ],
        "web": None,
        "releases": [
            # 34.7 MB is over the 25 MiB Cloudflare Pages limit, so the file is on GitHub Releases (repo dev).
            {"version": "1.0.2", "date": "2026-12-01",
             "url": "https://github.com/hoainam9212/dev/releases/download/di-cho-chung-v1.0.2/DiChoChung-1.0.2.apk",
             "size": "34,7 MB",
             "notes": ["Chỉ báo “Đang ở siêu thị” khi vị trí GPS mới xác nhận đang ở trong siêu thị",
                       "Cài đè lên bản cũ, không gỡ app"]},
        ],
    },
    {
        "slug": "vao-hang",
        "name": "Vào Hang",
        "icon": "img/icons/vao-hang.png",
        "short": "App cho hội fan Manchester United: MU thua thì cả hội vào hang nâng cốc an ủi nhau, MU thắng thì cùng ra khỏi hang.",
        "status": ["apk", "web", "pilot"],
        "facts": [
            ("Phiên bản", "0.2.1 (versionCode 3)"),
            ("Nền tảng", "Android 8.0 trở lên (APK); iPhone iOS 16.4 trở lên (bản web)"),
            ("Cài trên iPhone", "Mở bản web bằng Safari, bấm Chia sẻ, chọn “Thêm vào MH chính”"),
            ("Mạng", "Cần mạng để theo dõi trận và nhận thông báo"),
            ("Mã nguồn", "repo <code>mu-agent</code>"),
            ("Ghi chú", "App do fan tự làm, không phải sản phẩm của Manchester United"),
        ],
        "features": [
            "Hang tự mở sau trận MU thua, chỉ đóng khi MU thắng",
            "Lập hội anh em bằng mã mời, nâng cốc “Zô” bằng một chạm",
            "Lửa trại cháy 30 phút sau trận rồi tự tắt",
            "Nhân vật trong hang ngủ, ăn, tâng bóng theo giờ thật",
            "Thông báo chỉ gọi người đang thức",
        ],
        "web": "https://vaohang-673963989819.asia-northeast1.run.app/",
        "releases": [
            {"version": "0.2.1", "date": "2026-12-31", "url": "apk/VaoHang-0.2.1.apk", "size": "12,2 MB",
             "notes": ["Đổi sang khóa ký riêng, an toàn hơn khi cập nhật", "File tải nhẹ hơn",
                       "Cài đè lên bản cũ, không cần gỡ app"]},
            {"version": "0.2.0", "date": "2026-12-31", "url": None,
             "notes": ["Nhân vật thức và ngủ theo giờ thật, không còn lúc nào cũng ngủ",
                       "Thêm hoạt động: vươn vai, ăn, tâng bóng, xem phiến đá",
                       "Hang có thêm cảnh ban ngày"]},
        ],
    },
    {
        # Private, same rules as ccdv-30-ngay below: the owner's own prep books are inside.
        "slug": "bjt-j1",
        "name": "BJT J1",
        "icon": "img/icons/bjt-j1.png",
        "short": "Giáo trình 84 bài trong 12 tuần để thi BJT mức J1: mỗi ngày một bài, làm xong là nghỉ.",
        "status": ["apk", "locked"],
        "facts": [
            ("Phiên bản", "1.0"),
            ("Nền tảng", "Android 10 trở lên, hoặc trình duyệt trên máy tính"),
            ("Mạng", "App học được khi mất mạng; có mạng thì tự đồng bộ giữa điện thoại và máy tính"),
            ("Ghi chú", "Dự án học cá nhân, không phải sản phẩm của đơn vị tổ chức kỳ thi BJT"),
        ],
        "features": [
            "Mỗi ngày: ôn thẻ, từ mới, điểm học, luyện đề, ba câu chốt",
            "Phần bắt buộc khoảng 40 phút, phần mở rộng tùy sức",
            "Bốn lần thi thử 80 câu, 105 phút, băng phát một lần như thi thật",
            "Câu sai tự gom lại để làm lại vào Chủ nhật",
            "Điểm theo chín dạng đề, chỉ ra dạng đang yếu",
        ],
        "web": None,
        "locked": "https://bjt-j1.lehoainam-htd.workers.dev/",
        "releases": [
            {"version": "1.0", "date": "2026-12-27", "url": None,
             "notes": ["Bản đầu tiên"]},
        ],
    },
    {
        # Private, same rules as ccdv-30-ngay below: only a link to the owner's locked page, never the web file itself.
        "slug": "ccar-30-ngay",
        "name": "30 ngày CCAR-F",
        "icon": "img/icons/ccar-30-ngay.png",
        "short": "Lịch học 28 ngày để thi chứng chỉ Claude Certified Architect – Foundations: mỗi ngày một bài, làm xong mới qua ngày.",
        "status": ["apk", "locked"],
        "facts": [
            ("Phiên bản", "1.0"),
            ("Nền tảng", "Android 10 trở lên, hoặc trình duyệt trên máy tính"),
            ("Mạng", "App học được khi mất mạng; có mạng thì tự đồng bộ giữa điện thoại và máy tính"),
            ("Ghi chú", "Dự án học cá nhân, không phải sản phẩm của Anthropic"),
        ],
        "features": [
            "30 bài học theo 30 mục tiêu của đề cương",
            "Mỗi ngày: ôn, học, kiểm; câu sai tự quay lại",
            "Hai lần thi thử 60 câu, 120 phút, đúng tỷ trọng từng phần",
            "Tự đồng bộ tiến độ giữa điện thoại và máy tính",
        ],
        "web": None,
        "locked": "https://ccar-30-ngay.lehoainam-htd.workers.dev/",
        "releases": [
            {"version": "1.0", "date": "2026-12-31", "url": None,
             "notes": ["Bản đầu tiên: app Android và bản web"]},
        ],
    },
    {
        # Private: the APK and the web version must never be published here (purchased content, personal sync key).
        # "locked" is the owner's password-protected page (Cloudflare Worker, not in this repo).
        "slug": "ccdv-30-ngay",
        "name": "30 ngày CCDV-F",
        "icon": "img/icons/ccdv-30-ngay.png",
        "short": "Lịch học 28 ngày để thi chứng chỉ Claude Certified Developer – Foundations: mỗi ngày một bài, làm xong mới qua ngày.",
        "status": ["apk", "locked"],
        "facts": [
            ("Phiên bản", "1.6"),
            ("Nền tảng", "Android 10 trở lên, hoặc trình duyệt trên máy tính"),
            ("Mạng", "App học được khi mất mạng; có mạng thì tự đồng bộ giữa điện thoại và máy tính"),
            ("Ghi chú", "Dự án học cá nhân, không phải sản phẩm của Anthropic"),
        ],
        "features": [
            "24 bài học theo 24 mục tiêu của đề cương, đọc từng phần ngắn",
            "Mỗi ngày: ôn, học, kiểm; câu sai tự quay lại",
            "Lỡ ngày thì lịch tự dời và báo còn kịp ngày thi hay không",
            "Hai lần thi thử 70 câu, 120 phút, đúng tỷ trọng từng phần",
            "Tab Ôn tập: làm lại câu sai và tự nhớ lại các ý chính",
        ],
        "web": None,
        "locked": "https://ccdv-30-ngay.lehoainam-htd.workers.dev/",
        "releases": [
            {"version": "1.6", "date": "2026-12-30", "url": None,
             "notes": ["Bài Claude Code có thêm bảng năm loại hook", "Bài API key có thêm phần giữ key ngoài tầm với của agent"]},
            {"version": "1.5", "date": "2026-12-25", "url": None,
             "notes": ["Bài học viết lại cho dễ đọc, mở bài bằng tình huống thật", "Mỗi bài có thêm các dạng câu hay hỏi và tiếng Anh trong đề", "Soát lại kiến thức, bản dịch câu hỏi và bài thực hành"]},
            {"version": "1.4", "date": "2026-12-25", "url": None,
             "notes": ["Thêm tab Ôn tập: câu sai và ý cần nhớ", "Số ngày dự phòng tính theo ngày thi"]},
            {"version": "1.3", "date": "2026-12-25", "url": None,
             "notes": ["Tự đồng bộ tiến độ giữa điện thoại và máy tính"]},
            {"version": "1.2", "date": "2026-12-25", "url": None,
             "notes": ["Bài học chia thành từng phần ngắn", "Màn hình kết quả sau mỗi ngày"]},
        ],
    },
]

MENU = [
    ("Tất cả app", "index.html", "home"),
    ("Cách cài APK", "cai-apk.html", "install"),
    ("Giới thiệu", "about.html", "about"),
]

e = html.escape


def qr_html(target):
    """QR code (SVG file in img/qr/) beside the download button, for opening the link on a phone from a computer.
    Needs `pip install segno` only when the file is not there yet; existing files are reused."""
    link = urljoin(args.site_url, target)
    name = "img/qr/" + re.sub(r"[^A-Za-z0-9.-]+", "-", target.split("://")[-1]).strip("-") + ".svg"
    path = out / name
    if not path.exists():
        try:
            import segno
        except ImportError:
            raise SystemExit(f"Missing {path}: run `pip install segno` and build again")
        path.parent.mkdir(parents=True, exist_ok=True)
        segno.make(link, error="m").save(str(path), scale=4, border=2, dark="#222", light="#fff")
    return f'<figure class="dl-qr"><img src="{name}" alt="Mã QR: {e(link)}" width="132" height="132"></figure>'


def date_vi(d):
    y, m, dd = d.split("-")
    return f"{dd}/{m}/{y}"


def icon_html(app, size="lg"):
    if app["icon"]:
        return f'<img class="app-icon app-icon-{size}" src="{app["icon"]}" alt="" width="96" height="96">'
    return f'<span class="app-icon app-icon-{size} app-icon-fa" aria-hidden="true"><i class="fa fa-shopping-basket"></i></span>'


def badges(app):
    return "".join(f'<span class="app-badge {STATUS[s][1]}">{STATUS[s][0]}</span>' for s in app["status"])


def latest(app):
    return app["releases"][0] if app["releases"] else None


def nav(active):
    items = []
    for label, href, key in MENU:
        cls = "menu-item" + (" current-menu-item" if key == active else "")
        items.append(f'<li class="{cls}"><a href="{href}">{label}</a></li>')
    return "\n\t\t\t\t\t\t\t".join(items)


def header(title, body_class, active, banner=False, front=False):
    tag = "h1" if front else "p"
    banner_html = """
		<div class="content-wrap">
			<div class="bottom-header-wrapper">
				<img src="img/header-image.jpg" alt="Kệ gỗ với điện thoại hiện các biểu tượng app, laptop, cốc matcha, sổ tay và đĩa daifuku">
				<div class="header-txt-wrap">
					<span class="bottom-header-title">Mochi Apps</span>
				</div>
			</div>
		</div>
""" if banner else ""
    return f"""<!doctype html>
<html lang="vi">

<head>
	<meta charset="UTF-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>{title}</title>
	<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@300;400;500;600;700&amp;family=Merriweather:wght@300;400;700&amp;display=swap">
	<link rel="stylesheet" href="css/font-awesome.min.css">
	<link rel="stylesheet" href="style.css">
	<link rel="stylesheet" href="css/mochi-apps.css">
</head>

<body class="{body_class}">
	<a class="skip-link screen-reader-text" href="#content">Bỏ qua đến nội dung</a>
	<div id="page" class="site">

		<header id="masthead" class="sheader site-header clearfix">
			<div class="content-wrap">
				<div class="site-branding">
					<{tag} class="site-title"><a href="index.html" rel="home">{SITE_NAME}</a></{tag}>
					<p class="site-description">{TAGLINE}</p>
				</div><!-- .site-branding -->
			</div>
			<nav id="primary-site-navigation" class="primary-menu main-navigation clearfix">
				<a href="#" id="pull" class="smenu-hide toggle-mobile-menu menu-toggle" aria-controls="secondary-menu" aria-expanded="false">Menu</a>
				<div class="content-wrap text-center">
					<div class="center-main-menu">
						<div class="menu-main-container">
							<ul id="primary-menu" class="pmenu">
							{nav(active)}
							</ul>
						</div>
					</div>
				</div>
			</nav><!-- #primary-site-navigation -->

			<div class="super-menu clearfix">
				<div class="super-menu-inner">
					<a href="#" id="pull" class="toggle-mobile-menu menu-toggle" aria-controls="secondary-menu" aria-expanded="false">Menu</a>
				</div>
			</div>

			<div id="mobile-menu-overlay"></div>
		</header>
{banner_html}
		<div id="content" class="site-content clearfix">
			<div class="content-wrap">
"""


def sidebar():
    apps = "\n".join(
        f'\t\t\t\t\t\t\t<li><a href="{a["slug"]}.html">{a["name"]}</a></li>' for a in APPS)
    return f"""
				<aside id="secondary" class="featured-sidebar widget-area">
					<section id="text-1" class="fbox swidgets-wrap widget widget_text">
						<div class="swidget"><div class="sidebar-title-border"><h3 class="widget-title">Về trang này</h3></div></div>
						<div class="textwidget"><p>{SAMPLE_NOTE}</p></div>
					</section>
					<section id="apps-1" class="fbox swidgets-wrap widget widget_recent_entries">
						<div class="swidget"><div class="sidebar-title-border"><h3 class="widget-title">Ứng dụng</h3></div></div>
						<ul>
{apps}
						</ul>
					</section>
					<section id="help-1" class="fbox swidgets-wrap widget widget_categories">
						<div class="swidget"><div class="sidebar-title-border"><h3 class="widget-title">Trợ giúp</h3></div></div>
						<ul>
							<li class="cat-item"><a href="cai-apk.html">Cách cài file APK trên Android</a></li>
						</ul>
					</section>
				</aside><!-- #secondary -->
"""


def footer():
    apps = "\n".join(
        f'\t\t\t\t\t\t\t\t<li><a href="{a["slug"]}.html">{a["name"]}</a></li>' for a in APPS)
    return f"""
			</div>
		</div><!-- #content -->

		<footer id="colophon" class="site-footer clearfix">
			<div class="content-wrap">
				<div class="footer-column-wrapper">
					<div class="footer-column-three footer-column-left">
						<section class="fbox widget widget_text">
							<div class="swidget"><h3 class="widget-title">{SITE_NAME}</h3></div>
							<div class="textwidget"><p>{TAGLINE}.</p></div>
						</section>
					</div>
					<div class="footer-column-three footer-column-middle">
						<section class="fbox widget widget_nav_menu">
							<div class="swidget"><h3 class="widget-title">Liên kết</h3></div>
							<ul>
								<li><a href="index.html">Tất cả app</a></li>
								<li><a href="cai-apk.html">Cách cài APK</a></li>
								<li><a href="about.html">Giới thiệu</a></li>
								<li><a href="{args.blog_url}">The Mochi Lover</a></li>
							</ul>
						</section>
					</div>
					<div class="footer-column-three footer-column-right">
						<section class="fbox widget widget_recent_entries">
							<div class="swidget"><h3 class="widget-title">Ứng dụng</h3></div>
							<ul>
{apps}
							</ul>
						</section>
					</div>
				</div>

				<div class="site-info">
					&copy;{YEAR} {SITE_NAME}
				</div><!-- .site-info -->
			</div>
		</footer><!-- #colophon -->
	</div><!-- #page -->

	<div id="smobile-menu" class="mobile-only"></div>
	<div id="mobile-menu-overlay"></div>

	<script src="js/jquery.min.js"></script>
	<script src="js/skip-link-focus-fix.js"></script>
	<script src="js/script.js"></script>
</body>

</html>
"""


def page(title, body_class, active, main_html, banner=False, front=False):
    body = f"""
				<div id="primary" class="featured-content content-area">
					<main id="main" class="site-main">
{main_html}
					</main><!-- #main -->
				</div><!-- #primary -->
"""
    return header(title, body_class, active, banner, front) + body + sidebar() + footer()


def summary_line(app):
    r = latest(app)
    if app.get("locked"):
        return f'Phiên bản {r["version"]} · cần mật khẩu'
    if r:
        return f'Phiên bản {r["version"]}' + (" · có file APK" if r["url"] else " · chưa có file APK")
    if app["web"]:
        return "Dùng trên web, không cần cài APK"
    return "Chưa có bản cài"


def index_page():
    cards = []
    for i, a in enumerate(APPS, 1):
        cards.append(f"""
						<article id="app-{i}" class="post type-post hentry posts-entry fbox blogposts-list app-card">
							<div class="app-card-head">
								<a href="{a['slug']}.html" tabindex="-1">{icon_html(a, 'md')}</a>
								<header class="entry-header">
									<h2 class="entry-title"><a href="{a['slug']}.html" rel="bookmark">{a['name']}</a></h2>
									<div class="app-badges">{badges(a)}</div>
								</header>
							</div>
							<div class="entry-content">
								<p>{a['short']}</p>
								<p class="app-summary">{summary_line(a)}</p>
								<div class="text-center">
									<a href="{a['slug']}.html" class="blogpost-button">Xem chi tiết</a>
								</div>
							</div>
						</article>""")
    return page(SITE_NAME, "home blog", "home", "".join(cards), banner=True, front=True)


def download_box(app):
    r = latest(app)
    if app.get("locked"):
        base = app["locked"]
        if "apk" not in app["status"]:  # web only: no APK button
            return (f'<div class="dl-box"><div class="dl-main">'
                    f'<a class="dl-button dl-web" href="{e(base)}hoc" target="_blank" rel="noopener"><i class="fa fa-lock" aria-hidden="true"></i> Mở bản web</a>'
                    f'</div>{qr_html(base)}</div>')
        return (f'<div class="dl-box"><div class="dl-main">'
                f'<a class="dl-button" href="{e(base)}apk" rel="noopener"><i class="fa fa-lock" aria-hidden="true"></i> Tải APK {r["version"]}</a>'
                f'<a class="dl-button dl-web" href="{e(base)}hoc" target="_blank" rel="noopener"><i class="fa fa-lock" aria-hidden="true"></i> Mở bản web</a>'
                f'<p class="dl-hint">Lần đầu cài file APK? Xem <a href="cai-apk.html">hướng dẫn cài</a>.</p></div>{qr_html(base)}</div>')
    rows = []
    if r:
        if r["url"]:
            size = f' · {r["size"]}' if r.get("size") else ""
            rows.append(f'<a class="dl-button" href="{e(r["url"])}" download><i class="fa fa-android" aria-hidden="true"></i> Tải APK {r["version"]}{size}</a>')
        else:
            rows.append(f'<span class="dl-button is-disabled" aria-disabled="true"><i class="fa fa-android" aria-hidden="true"></i> Chưa có file APK {r["version"]}</span>')
    if app["web"]:
        rows.append(f'<a class="dl-button dl-web" href="{e(app["web"])}" target="_blank" rel="noopener"><i class="fa fa-globe" aria-hidden="true"></i> Mở bản web</a>')
    if not rows:
        rows.append('<span class="dl-button is-disabled" aria-disabled="true"><i class="fa fa-clock-o" aria-hidden="true"></i> Chưa có bản cài</span>')
    hint = ""
    if r and r["url"]:
        hint = '<p class="dl-hint">Lần đầu cài file APK? Xem <a href="cai-apk.html">hướng dẫn cài</a>.</p>'
    elif app["web"]:
        hint = '<p class="dl-hint">Trên Chrome/Edge: mở bản web, vào Cài đặt › Ứng dụng › Cài vào máy. Trên điện thoại: menu trình duyệt › Thêm vào màn hình chính.</p>'
    qr = ""
    if r and r["url"]:
        qr = qr_html(r["url"])
    elif app["web"]:
        qr = qr_html(app["web"])
    return f'<div class="dl-box"><div class="dl-main">{"".join(rows)}{hint}</div>{qr}</div>'


def releases_html(app):
    if not app["releases"]:
        return ""
    items = []
    for r in app["releases"]:
        when = f' <span class="rel-date">{date_vi(r["date"])}</span>' if r.get("date") else ""
        notes = "".join(f"<li>{n}</li>" for n in r["notes"])
        link = f' · <a href="{e(r["url"])}">Tải</a>' if r["url"] else ""
        items.append(f'<li><strong>{r["version"]}</strong>{when}{link}<ul>{notes}</ul></li>')
    return f'<h2>Lịch sử phiên bản</h2>\n<ul class="rel-list">{"".join(items)}</ul>'


def app_page(i):
    a = APPS[i]
    facts = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in a["facts"])
    feats = "".join(f"<li>{f}</li>" for f in a["features"])
    links = []
    if i + 1 < len(APPS):
        links.append(f'<div class="nav-next"><a href="{APPS[i + 1]["slug"]}.html" rel="next">{APPS[i + 1]["name"]} →</a></div>')
    if i > 0:
        links.append(f'<div class="nav-previous"><a href="{APPS[i - 1]["slug"]}.html" rel="prev">← {APPS[i - 1]["name"]}</a></div>')
    main_html = f"""
						<article class="post type-post hentry posts-entry fbox app-detail">
							<div class="app-card-head">
								{icon_html(a)}
								<header class="entry-header">
									<h1 class="entry-title">{a['name']}</h1>
									<div class="app-badges">{badges(a)}</div>
								</header>
							</div>
							<div class="entry-content">
								<p class="app-lead">{a['short']}</p>
								{download_box(a)}
								<h2>Thông tin</h2>
								<table class="app-facts">{facts}</table>
								<h2>Tính năng</h2>
								<ul>{feats}</ul>
								{releases_html(a)}
							</div>
						</article>

						<div class="mb_singlepost_nav">
							<nav class="navigation post-navigation" aria-label="Ứng dụng">
								<div class="nav-links">
									{''.join(links)}
								</div>
							</nav>
						</div>"""
    return page(f"{a['name']} – {SITE_NAME}", "post-template-default single single-post", "", main_html)


def install_page():
    main_html = """
						<article class="page type-page hentry posts-entry fbox">
							<header class="entry-header">
								<h1 class="entry-title">Cách cài file APK trên Android</h1>
							</header>
							<div class="entry-content">
								<p>App tải ở đây không qua Google Play, nên lần đầu điện thoại sẽ hỏi bạn có cho phép cài hay không. Tên mục có thể khác một chút tùy hãng máy.</p>
								<ol>
									<li>Bấm nút <strong>Tải APK</strong> ở trang của app. Chờ tải xong.</li>
									<li>Mở thông báo tải xuống (hoặc ứng dụng <strong>Tệp</strong> › <strong>Tải xuống</strong>) và chạm vào file <code>.apk</code>.</li>
									<li>Nếu máy báo chặn: chọn <strong>Cài đặt</strong> › bật <strong>Cho phép từ nguồn này</strong> cho trình duyệt bạn vừa dùng (thường là Chrome), rồi quay lại.</li>
									<li>Bấm <strong>Cài đặt</strong>. Nếu Google Play Protect hỏi, chọn cài tiếp khi bạn tin nguồn tải.</li>
									<li>Cài xong có thể tắt lại <strong>Cho phép từ nguồn này</strong> cho an toàn.</li>
								</ol>
								<h2>Cập nhật bản mới</h2>
								<p>Tải file APK mới và cài đè lên, không cần gỡ bản cũ, dữ liệu vẫn giữ nguyên. Nếu máy báo <em>xung đột gói</em> thì bản mới được ký bằng khóa khác; khi đó phải gỡ bản cũ (sẽ mất dữ liệu chưa sao lưu).</p>
								<h2>App web</h2>
								<p>App có nút <strong>Mở bản web</strong> thì không cần APK: mở trên trình duyệt, rồi chọn <strong>Thêm vào màn hình chính</strong> để có biểu tượng như app thường.</p>
							</div>
						</article>"""
    return page(f"Cách cài APK – {SITE_NAME}", "page-template-default page", "install", main_html)


def about_page():
    main_html = f"""
						<article class="page type-page hentry posts-entry fbox">
							<header class="entry-header">
								<h1 class="entry-title">Giới thiệu</h1>
							</header>
							<div class="entry-content">
								<p>Mochi Apps gom các ứng dụng nhà làm vào một chỗ: mỗi app có trang riêng với nút tải, thông tin phiên bản và lịch sử cập nhật.</p>
								<p>{SAMPLE_NOTE}</p>
								<p>Giao diện: theme MinimalistBlogger (SuperbThemes) bản HTML tĩnh. File APK được lưu trên GitHub Releases; trang này chỉ chứa đường dẫn tải.</p>
							</div>
						</article>"""
    return page(f"Giới thiệu – {SITE_NAME}", "page-template-default page", "about", main_html)


def notfound_page():
    main_html = """
						<section class="fbox error-404 not-found">
							<header class="page-header">
								<h1 class="page-title">Không tìm thấy trang này.</h1>
							</header>
							<div class="page-content">
								<p>Có vẻ trang bạn tìm không tồn tại. <a href="index.html">Xem tất cả app</a>.</p>
							</div>
						</section>"""
    return page(f"Không tìm thấy – {SITE_NAME}", "error404", "", main_html)


CSS = """/* Mochi Apps additions on top of the MinimalistBlogger theme. */
.bottom-header-wrapper img { display: block; width: 100%; }
.bottom-header-wrapper::after {
	content: ""; position: absolute; inset: 0;
	background: linear-gradient(90deg, rgba(48, 38, 30, 0), rgba(48, 38, 30, .28) 50%, rgba(48, 38, 30, 0));
}
.header-txt-wrap { z-index: 1; text-shadow: 0 1px 12px rgba(0, 0, 0, .3); }
.skip-link.screen-reader-text:focus {
	clip: auto; height: auto; width: auto; position: absolute; left: 6px; top: 7px;
	z-index: 100000; background: #fff; padding: 12px 20px; display: block;
}

.app-card-head { display: flex; align-items: center; gap: 18px; margin-bottom: 14px; }
.app-card-head .entry-header { margin: 0; text-align: left; }
.app-card-head .entry-title { margin: 0 0 6px; text-align: left; }
.app-icon { flex: none; display: block; border-radius: 22%; box-shadow: 0 2px 8px rgba(0, 0, 0, .12); }
.app-icon-md { width: 64px; height: 64px; }
.app-icon-lg { width: 88px; height: 88px; }
.app-icon-fa { display: flex; align-items: center; justify-content: center; background: #e9f3e6; color: #4d8a43; }
.app-icon-md.app-icon-fa { font-size: 30px; }
.app-icon-lg.app-icon-fa { font-size: 40px; }

.app-badges { display: flex; flex-wrap: wrap; gap: 6px; }
.app-badge { font-size: 12px; line-height: 1; padding: 5px 9px; border-radius: 999px; font-weight: 500; }
.s-apk { background: #e6f4ea; color: #1e6b34; }
.s-web { background: #e7f0fb; color: #1d5594; }
.s-pilot { background: #fdf1dc; color: #8a5a00; }
.s-dev { background: #efefef; color: #555; }

.app-summary { font-size: 14px; color: #777; }
.app-lead { font-size: 17px; }

.dl-box { background: #faf7f3; border: 1px solid #eee5da; border-radius: 6px; padding: 18px; margin: 20px 0 28px; }
.dl-button {
	display: inline-flex; align-items: center; gap: 8px; margin: 0 10px 10px 0;
	padding: 12px 20px; border-radius: 4px; background: #3d8b4f; color: #fff !important;
	font-weight: 600; text-decoration: none !important;
}
.dl-button:hover { background: #2f7240; }
.dl-button.dl-web { background: #2f6db5; }
.dl-button.dl-web:hover { background: #255a97; }
.dl-button.is-disabled { background: #d9d4ce; color: #6f6a64 !important; cursor: not-allowed; }
.dl-hint { font-size: 14px; color: #666; margin: 4px 0 0; }
.dl-box { display: flex; align-items: center; gap: 20px; }
.dl-main { flex: 1; min-width: 0; }
.dl-qr { margin: 0; text-align: center; flex: none; }
.dl-qr img { display: block; width: 132px; height: 132px; margin: 0 auto; background: #fff; border-radius: 4px; }

.app-facts { width: 100%; border-collapse: collapse; margin-bottom: 24px; }
.app-facts th, .app-facts td { text-align: left; padding: 9px 10px; border-bottom: 1px solid #eee; vertical-align: top; }
.app-facts th { width: 38%; font-weight: 600; color: #555; }
.rel-list { list-style: none; margin-left: 0; padding-left: 0; }
.rel-list > li { border-left: 3px solid #e3d6c6; padding: 2px 0 2px 14px; margin-bottom: 16px; }
.rel-date { color: #888; font-size: 14px; margin-left: 6px; }
.rel-list ul { margin-top: 6px; }

@media (max-width: 600px) {
	.app-icon-lg { width: 64px; height: 64px; }
	.app-facts th { width: 42%; }
	.dl-qr { display: none; }  /* on the phone itself a QR is useless */
}
.back-link { margin: 0 0 18px; font-size: 15px; }
.back-link a { text-decoration: none; color: #555; }
.back-link a:hover, .back-link a:focus { color: #000; text-decoration: underline; }
"""

THEME_FILES = ["style.css", "LICENSE", "css/font-awesome.min.css", "js/jquery.min.js", "js/script.js",
               "js/skip-link-focus-fix.js", "img/header-image.jpg"]


# "← Quay lại" link on inner pages: goes back in history when the visitor came from this site,
# otherwise to the home page.
BACK = ('<p class="back-link"><a href="index.html" onclick="try{{if(document.referrer&amp;&amp;'
        'document.referrer.indexOf(location.origin+\'/\')===0&amp;&amp;history.length>1)'
        '{{history.back();return false;}}}}catch(e){{}}">← Quay lại</a></p>')


def add_back(page_html):
    return re.sub(r'(<main id="main" class="[^"]*">)', lambda m: m.group(1) + "\n\t\t\t\t\t\t" + BACK.format(), page_html, count=1)


def main():
    for d in ("css", "js", "img"):
        (out / d).mkdir(parents=True, exist_ok=True)
    for f in THEME_FILES:
        if not (out / f).exists():
            shutil.copy(args.theme_site / f, out / f)
    if not (out / "fonts").exists():
        shutil.copytree(args.theme_site / "fonts", out / "fonts")
    for a in APPS:
        if a["icon"] and not (out / a["icon"]).exists():
            raise SystemExit(f"Missing icon: {out / a['icon']}")
    (out / "css/mochi-apps.css").write_text(CSS, encoding="utf-8")
    pages = {"index.html": index_page(), "cai-apk.html": install_page(),
             "about.html": about_page(), "404.html": notfound_page()}
    for i, a in enumerate(APPS):
        pages[f"{a['slug']}.html"] = app_page(i)
    for name, text in pages.items():
        if name != "index.html":
            text = add_back(text)
        (out / name).write_text(text, encoding="utf-8")
    print(f"Built {len(pages)} pages in {out}")


if __name__ == "__main__":
    main()
