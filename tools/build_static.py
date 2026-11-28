#!/usr/bin/env python3
"""Build the static HTML version of the MinimalistBlogger theme (minimalistblogger-static/).

Edit the site text (SITE_NAME, TAGLINE, POSTS, ...) below, then run from the repo root:

    python3 tools/build_static.py [--theme DIR] [--jquery FILE] [--banner FILE]

Pages (index, posts, about, 404) and css/static.css are always regenerated.
Theme assets (style.css, Font Awesome, theme JS, LICENSE) are refreshed only when --theme points to
the unzipped original theme folder (the paid theme zip is not stored in this repo).
--jquery / --banner replace js/jquery.min.js / img/header-image.jpg; without them the existing files are kept.
Nothing else in the output folder (README.md, images you added) is touched.
"""
import argparse
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--out", type=Path, default=ROOT / "minimalistblogger-static", help="output folder")
ap.add_argument("--theme", type=Path, help="unzipped original theme folder (minimalistblogger/)")
ap.add_argument("--jquery", type=Path, help="jquery.min.js to bundle")
ap.add_argument("--banner", type=Path, help="banner image (jpg), about 3.2:1")
ap.add_argument("--apps-url", default="../mochi-apps/index.html",
                help="link for \"Mochi Apps\" in the footer Liên kết list (default: sibling folder in this repo)")
args = ap.parse_args()
out = args.out

SITE_NAME = "The Mochi Lover"
TAGLINE = "Chuyện mochi, bánh ngọt và những điều nhỏ xinh"
YEAR = "2026"
SAMPLE_NOTE = "Đây là trang mẫu để xem thử giao diện theme MinimalistBlogger. Bài viết chỉ mang tính minh họa."

POSTS = [
    {
        "file": "post-1.html",
        "title": "Cách làm daifuku nhân đậu đỏ bằng lò vi sóng",
        "date": "2026-11-20", "date_text": "20/11/2026",
        "category": "Công thức",
        "excerpt": "Daifuku là mochi bọc nhân, thường là nhân đậu đỏ (anko). Chỉ cần bột shiratamako, đường, nước và lò vi sóng là bạn có thể tự làm tại nhà…",
        "content": """
								<p>Daifuku là loại bánh mochi bọc nhân, phổ biến nhất là nhân đậu đỏ (anko). Dùng bột <strong>shiratamako</strong> (白玉粉, bột nếp Nhật) và lò vi sóng, bạn không cần hấp hay giã bột.</p>

								<h2>Nguyên liệu (6 cái)</h2>
								<ul>
									<li>100g bột shiratamako</li>
									<li>30g đường</li>
									<li>120–140ml nước</li>
									<li>Khoảng 150–180g nhân đậu đỏ (anko), chia 6 viên</li>
									<li>Bột khoai tây katakuriko (片栗粉) để áo bánh</li>
								</ul>

								<h2>Cách làm</h2>
								<ol>
									<li>Cho bột shiratamako và đường vào bát chịu nhiệt. Thêm nước từ từ, khuấy đến khi không còn vón cục.</li>
									<li>Đậy màng bọc, quay lò vi sóng 600W khoảng 2 phút. Lấy ra khuấy đều.</li>
									<li>Quay thêm khoảng 1 phút đến khi bột trong và dẻo, rồi khuấy lại cho mịn.</li>
									<li>Rắc katakuriko lên mặt khay, đổ bột ra và chia làm 6 phần.</li>
									<li>Dàn dẹt từng phần, đặt nhân vào giữa, kéo mép bột bọc kín rồi vo tròn.</li>
								</ol>

								<blockquote><p>Mẹo: bột vừa quay xong rất nóng, hãy cẩn thận khi chạm tay. Lượng nước quyết định độ mềm của vỏ, bạn có thể tăng giảm một chút cho vừa ý.</p></blockquote>

								<p>Daifuku ngon nhất khi ăn trong ngày. Cách giữ bánh lâu hơn có trong bài <a href="post-3.html">bảo quản daifuku</a>.</p>
""",
    },
    {
        "file": "post-2.html",
        "title": "5 loại daifuku nên thử khi đến Nhật",
        "date": "2026-11-12", "date_text": "12/11/2026",
        "category": "Du lịch ẩm thực",
        "excerpt": "Từ ichigo daifuku có cả quả dâu tây bên trong đến mame daifuku trộn đậu Hà Lan đỏ vào vỏ bánh, đây là những loại daifuku dễ tìm ở Nhật…",
        "content": """
								<p>Daifuku có rất nhiều biến thể. Dưới đây là 5 loại dễ tìm ở các tiệm bánh Nhật (wagashi) và cả trong siêu thị, cửa hàng tiện lợi.</p>

								<h2>1. Ichigo daifuku (いちご大福)</h2>
								<p>Bên trong có nguyên một quả dâu tây cùng lớp nhân đậu đỏ. Vị chua nhẹ của dâu cân bằng với vị ngọt của nhân.</p>

								<h2>2. Mame daifuku (豆大福)</h2>
								<p>Vỏ bánh được trộn đậu Hà Lan đỏ (赤えんどう豆) có vị hơi mặn, bên trong là nhân đậu đỏ. Một số tiệm làm biến thể với đậu đen (黒豆), gọi là kuromame daifuku.</p>

								<h2>3. Yomogi daifuku (よもぎ大福)</h2>
								<p>Vỏ bánh trộn lá ngải cứu Nhật (yomogi) nên có màu xanh và mùi thơm thảo mộc. Còn được gọi là kusa daifuku (草大福).</p>

								<h2>4. Shio daifuku (塩大福)</h2>
								<p>Vỏ hoặc nhân được nêm một chút muối, làm vị ngọt của đậu đỏ đậm và rõ hơn.</p>

								<h2>5. Daifuku nhân kem tươi (生クリーム大福)</h2>
								<p>Nhân kem tươi, thường kết hợp với đậu đỏ hoặc trái cây. Loại này nên giữ lạnh và ăn sớm.</p>
""",
    },
    {
        "file": "post-3.html",
        "title": "Bảo quản daifuku sao cho không bị cứng",
        "date": "2026-11-03", "date_text": "03/11/2026",
        "category": "Mẹo vặt",
        "excerpt": "Daifuku để trong tủ lạnh rất nhanh bị cứng. Ăn trong ngày thì để nhiệt độ phòng, muốn giữ lâu thì nên cấp đông đúng cách…",
        "content": """
								<p>Vỏ daifuku làm từ bột nếp. Khi để lâu, nhất là ở nhiệt độ thấp như trong ngăn mát tủ lạnh, tinh bột bị thoái hóa (老化) khiến vỏ bánh cứng lại.</p>

								<h2>Ăn trong ngày</h2>
								<p>Daifuku nhân đậu đỏ thông thường nên để ở nhiệt độ phòng, bọc kín để vỏ không bị khô. Đây là cách giữ vỏ mềm nhất.</p>

								<h2>Muốn giữ lâu hơn: cấp đông</h2>
								<ol>
									<li>Bọc từng cái bằng màng bọc thực phẩm.</li>
									<li>Cho vào túi zip, ép bớt không khí rồi để ngăn đá.</li>
									<li>Khi ăn, rã đông tự nhiên ở nhiệt độ phòng khoảng 1–2 tiếng.</li>
								</ol>

								<blockquote><p>Không nên rã đông bằng lò vi sóng: hơi nước bốc ra khiến vỏ bánh dễ cứng lại.</p></blockquote>

								<h2>Lưu ý với loại có trái cây hoặc kem</h2>
								<p>Ichigo daifuku hay daifuku nhân kem tươi dễ hỏng hơn. Hãy bảo quản lạnh theo hướng dẫn trên bao bì và ăn càng sớm càng tốt.</p>
""",
    },
]

# Icons in the footer row. Add the real Facebook / Instagram links when you have them;
# an entry whose url is None is not shown.
SOCIAL = [
    ("Facebook", "fa-facebook", None),
    ("Instagram", "fa-instagram", None),
]


def social_row():
    links = []
    for label, icon, url in SOCIAL:
        if url:
            links.append(f'<a href="{url}" title="{label}" aria-label="{label}"><i class="fa {icon}" aria-hidden="true"></i></a>')
    if not links:
        return ""
    return '<div class="footer-social">\n\t\t\t\t\t' + "\n\t\t\t\t\t".join(links) + '\n\t\t\t\t</div>\n\n\t\t\t\t'


MENU = [
    ("Trang chủ", "index.html", "home"),
    ("Công thức", "post-1.html", "post-1.html"),
    ("Giới thiệu", "about.html", "about"),
]


def nav(active):
    items = []
    for label, href, key in MENU:
        cls = "menu-item"
        if key == active:
            cls += " current-menu-item"
        items.append(f'<li class="{cls}"><a href="{href}">{label}</a></li>')
    return "\n\t\t\t\t\t\t\t".join(items)


def header(title, body_class, active, banner=False, front=False):
    site_title_tag = "h1" if front else "p"
    banner_html = ""
    if banner:
        banner_html = """
		<div class="content-wrap">
			<div class="bottom-header-wrapper">
				<img src="img/header-image.jpg" alt="Đĩa daifuku, chén matcha và ấm trà sắt trên kệ gỗ">
				<div class="header-txt-wrap">
					<span class="bottom-header-title">The Mochi Lover</span>
				</div>
			</div>
		</div>
"""
    return f"""<!doctype html>
<html lang="vi">

<head>
	<meta charset="UTF-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>{title}</title>
	<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@300;400;500;600;700&amp;family=Merriweather:wght@300;400;700&amp;display=swap">
	<link rel="stylesheet" href="css/font-awesome.min.css">
	<link rel="stylesheet" href="style.css">
	<link rel="stylesheet" href="css/static.css">
</head>

<body class="{body_class}">
	<a class="skip-link screen-reader-text" href="#content">Bỏ qua đến nội dung</a>
	<div id="page" class="site">

		<header id="masthead" class="sheader site-header clearfix">
			<div class="content-wrap">
				<div class="site-branding">
					<{site_title_tag} class="site-title"><a href="index.html" rel="home">{SITE_NAME}</a></{site_title_tag}>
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
    recent = "\n".join(
        f'\t\t\t\t\t\t\t<li><a href="{p["file"]}">{p["title"]}</a></li>' for p in POSTS)
    cats = "\n".join(
        f'\t\t\t\t\t\t\t<li class="cat-item"><a href="{p["file"]}">{p["category"]}</a></li>' for p in POSTS)
    return f"""
				<aside id="secondary" class="featured-sidebar widget-area">
					<section id="text-1" class="fbox swidgets-wrap widget widget_text">
						<div class="swidget"><div class="sidebar-title-border"><h3 class="widget-title">Về blog</h3></div></div>
						<div class="textwidget"><p>{SAMPLE_NOTE}</p></div>
					</section>
					<section id="recent-posts-1" class="fbox swidgets-wrap widget widget_recent_entries">
						<div class="swidget"><div class="sidebar-title-border"><h3 class="widget-title">Bài viết mới</h3></div></div>
						<ul>
{recent}
						</ul>
					</section>
					<section id="categories-1" class="fbox swidgets-wrap widget widget_categories">
						<div class="swidget"><div class="sidebar-title-border"><h3 class="widget-title">Chuyên mục</h3></div></div>
						<ul>
{cats}
						</ul>
					</section>
				</aside><!-- #secondary -->
"""


def footer():
    recent = "\n".join(
        f'\t\t\t\t\t\t\t\t<li><a href="{p["file"]}">{p["title"]}</a></li>' for p in POSTS[:2])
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
								<li><a href="index.html">Trang chủ</a></li>
								<li><a href="about.html">Giới thiệu</a></li>
								<li><a href="{args.apps_url}">Mochi Apps</a></li>
							</ul>
						</section>
					</div>
					<div class="footer-column-three footer-column-right">
						<section class="fbox widget widget_recent_entries">
							<div class="swidget"><h3 class="widget-title">Bài mới</h3></div>
							<ul>
{recent}
							</ul>
						</section>
					</div>
				</div>

				{social_row()}<div class="site-info">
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


def meta(p):
    return f"""<div class="entry-meta">
							<div class="blog-data-wrapper">
								<div class="post-data-divider"></div>
								<div class="post-data-positioning">
									<div class="post-data-text">
										<span class="posted-on">Đăng ngày <a href="{p['file']}" rel="bookmark"><time class="entry-date published updated" datetime="{p['date']}">{p['date_text']}</time></a></span><span class="byline"> bởi <span class="author vcard"><a class="url fn n" href="about.html">Admin</a></span></span>
									</div>
								</div>
							</div>
						</div><!-- .entry-meta -->"""


def index_page():
    articles = []
    for i, p in enumerate(POSTS, 1):
        articles.append(f"""
					<article id="post-{i}" class="post-{i} post type-post status-publish format-standard hentry posts-entry fbox blogposts-list">
						<header class="entry-header">
							<h2 class="entry-title"><a href="{p['file']}" rel="bookmark">{p['title']}</a></h2>
						{meta(p)}
						</header><!-- .entry-header -->

						<div class="entry-content">
							<p>{p['excerpt']}</p>
							<div class="text-center">
								<a href="{p['file']}" class="blogpost-button">Đọc tiếp</a>
							</div>
						</div><!-- .entry-content -->
					</article><!-- #post-{i} -->""")
    body = f"""
				<div id="primary" class="featured-content content-area">
					<main id="main" class="site-main">
{''.join(articles)}
					</main><!-- #main -->
				</div><!-- #primary -->
"""
    return header(SITE_NAME, "home blog", "home", banner=True, front=True) + body + sidebar() + footer()


def post_page(i):
    p = POSTS[i]
    links = []
    if i + 1 < len(POSTS):  # older post
        o = POSTS[i + 1]
        links.append(f'<div class="nav-previous"><a href="{o["file"]}" rel="prev">← {o["title"]}</a></div>')
    if i > 0:  # newer post
        n = POSTS[i - 1]
        links.append(f'<div class="nav-next"><a href="{n["file"]}" rel="next">{n["title"]} →</a></div>')
    body = f"""
				<div id="primary" class="featured-content content-area">
					<main id="main" class="site-main">
						<article id="post-{i + 1}" class="post-{i + 1} post type-post status-publish format-standard hentry posts-entry fbox">
							<header class="entry-header">
								<h1 class="entry-title">{p['title']}</h1>
							{meta(p)}
							</header><!-- .entry-header -->

							<div class="entry-content">{p['content']}							</div><!-- .entry-content -->

							<div class="tag-cat-container">
								<span class="tag-cat-container-strings"> Chuyên mục:</span> <span class="tag-cont">{p['category']}</span>
							</div>
						</article><!-- #post-{i + 1} -->

						<div class="mb_singlepost_nav">
							<nav class="navigation post-navigation" aria-label="Bài viết">
								<div class="nav-links">
									{''.join(links)}
								</div>
							</nav>
						</div>
					</main><!-- #main -->
				</div><!-- #primary -->
"""
    active = p["file"] if p["file"] == "post-1.html" else ""
    return header(f"{p['title']} – {SITE_NAME}", "post-template-default single single-post", active) + body + sidebar() + footer()


def about_page():
    body = f"""
				<div id="primary" class="featured-content content-area">
					<main id="main" class="site-main">
						<article id="page-1" class="page type-page status-publish hentry posts-entry fbox">
							<header class="entry-header">
								<h1 class="entry-title">Giới thiệu</h1>
							</header><!-- .entry-header -->

							<div class="entry-content">
								<p>{SAMPLE_NOTE}</p>
								<p>Tên blog, ngày đăng và tên tác giả "Admin" đều là nội dung đặt tạm. Bạn có thể thay bằng nội dung của mình trong các file <code>.html</code>.</p>
								<p>Theme: MinimalistBlogger (SuperbThemes), chuyển sang HTML tĩnh, giữ nguyên CSS và bố cục gốc.</p>
							</div><!-- .entry-content -->
						</article>
					</main><!-- #main -->
				</div><!-- #primary -->
"""
    return header(f"Giới thiệu – {SITE_NAME}", "page-template-default page", "about") + body + sidebar() + footer()


def notfound_page():
    body = """
				<div id="primary" class="featured-content content-area">
					<main id="main" class="fbox site-main">
						<section class="error-404 not-found">
							<header class="page-header">
								<h1 class="page-title">Không tìm thấy trang này.</h1>
							</header><!-- .page-header -->
							<div class="page-content">
								<p>Có vẻ trang bạn tìm không tồn tại. <a href="index.html">Quay về trang chủ</a>.</p>
							</div><!-- .page-content -->
						</section><!-- .error-404 -->
					</main><!-- #main -->
				</div><!-- #primary -->
"""
    return header(f"Không tìm thấy – {SITE_NAME}", "error404", "") + body + sidebar() + footer()


STATIC_CSS = """/* Small additions for the static version (not part of the original theme). */
.bottom-header-wrapper img { display: block; width: 100%; }
/* Light overlay in the middle of the bright banner photo so the white title stays readable. */
.bottom-header-wrapper::after {
	content: ""; position: absolute; inset: 0;
	background: linear-gradient(90deg, rgba(48, 38, 30, 0), rgba(48, 38, 30, .28) 50%, rgba(48, 38, 30, 0));
}
.header-txt-wrap { z-index: 1; text-shadow: 0 1px 12px rgba(0, 0, 0, .3); }
/* Icon row in the footer (social links + Mochi Apps). */
.site-footer .footer-social { clear: both; float: none; width: 100%; display: flex; justify-content: center; gap: 12px; padding: 28px 0 4px; }
.footer-social a {
	flex: 0 0 38px; box-sizing: border-box; padding: 0; width: 38px; height: 38px; border: 1px solid rgba(255, 255, 255, .45); border-radius: 50%;
	display: flex; align-items: center; justify-content: center;
	color: #fff; font-size: 16px; text-decoration: none; transition: background .2s, color .2s;
}
.footer-social a:hover, .footer-social a:focus { background: #fff; color: #000; }
.skip-link.screen-reader-text:focus {
	clip: auto; height: auto; width: auto; position: absolute; left: 6px; top: 7px;
	z-index: 100000; background: #fff; padding: 12px 20px; display: block;
}
.back-link { margin: 0 0 18px; font-size: 15px; }
.back-link a { text-decoration: none; color: #555; }
.back-link a:hover, .back-link a:focus { color: #000; text-decoration: underline; }
"""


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
    if args.theme:
        theme = args.theme
        # Lato has no Vietnamese glyphs, so accented letters fell back to another font.
        # Swap it for Be Vietnam Pro; Merriweather already covers Vietnamese.
        css = (theme / "style.css").read_text(encoding="utf-8")
        css = re.sub(r"\blato\b", "'Be Vietnam Pro'", css, flags=re.I)
        (out / "style.css").write_text(css, encoding="utf-8")
        shutil.copy(theme / "css/font-awesome.min.css", out / "css/font-awesome.min.css")
        shutil.copytree(theme / "fonts", out / "fonts", dirs_exist_ok=True)
        for js in ("script.js", "skip-link-focus-fix.js"):
            shutil.copy(theme / "js" / js, out / "js" / js)
        shutil.copy(theme / "LICENSE", out / "LICENSE")
    if args.jquery:
        shutil.copy(args.jquery, out / "js/jquery.min.js")
    if args.banner:
        shutil.copy(args.banner, out / "img/header-image.jpg")
    missing = [f for f in ("style.css", "js/jquery.min.js", "img/header-image.jpg") if not (out / f).exists()]
    if missing:
        raise SystemExit(f"Missing in {out}: {', '.join(missing)}. Pass --theme / --jquery / --banner.")
    (out / "css/static.css").write_text(STATIC_CSS, encoding="utf-8")

    pages = {
        "index.html": index_page(),
        "about.html": about_page(),
        "404.html": notfound_page(),
    }
    for i, p in enumerate(POSTS):
        pages[p["file"]] = post_page(i)
    for name, html in pages.items():
        if name != "index.html":
            html = add_back(html)
        (out / name).write_text(html, encoding="utf-8")
    print(f"Built {len(pages)} pages in {out}")


if __name__ == "__main__":
    main()
