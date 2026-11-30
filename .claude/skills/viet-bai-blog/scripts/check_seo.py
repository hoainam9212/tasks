#!/usr/bin/env python3
"""SEO and tone check for a The Mochi Lover blog draft (Markdown with front matter).

    python3 check_seo.py draft.md

Exit code 1 when any ❌ check fails. Only the Python standard library is used.
"""
import re
import sys
import unicodedata

NEGATIVE = [
    "chán nản", "bế tắc", "vô nghĩa", "buông xuôi", "tuyệt vọng", "hết cách", "không lối thoát",
    "vô vọng", "thất bại hoàn toàn", "cô đơn", "mất mát", "không bao giờ nữa", "mặc kệ tất cả",
    "trốn tránh", "chán đời", "đau khổ", "u sầu", "chết",
]
HOPEFUL = [
    "hy vọng", "hi vọng", "mong chờ", "bắt đầu", "cố gắng", "bước tiếp", "biết ơn", "trân trọng",
    "niềm vui", "ấm áp", "năng lượng", "yêu", "mỉm cười", "lần sau", "ngày mai", "hẹn",
]


def norm(s):
    return unicodedata.normalize("NFC", s).lower()


def slugify(s):
    s = norm(s).replace("đ", "d")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def parse(text):
    text = unicodedata.normalize("NFC", text)
    meta, body = {}, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = m.group(2)
    return meta, body


def plain(body):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", body)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"^#+\s*", "", t, flags=re.M)
    return re.sub(r"[*_>`|-]", " ", t)


def words(t):
    return re.findall(r"\w+", t)


def main(path):
    meta, body = parse(open(path, encoding="utf-8").read())
    results = []

    def add(level, name, detail):
        results.append((level, name, detail))

    title = meta.get("title", "")
    kw = norm(meta.get("keyword", ""))
    desc = meta.get("meta_description", "")
    slug = meta.get("slug", "")
    text = plain(body)
    ntext = norm(text)
    wc = len(words(text))
    first100 = norm(" ".join(words(text)[:100]))
    h2 = re.findall(r"^##\s+(.+)$", body, re.M)
    imgs = re.findall(r"!\[([^\]]*)\]\(([^)]*)\)", body)
    links = re.findall(r"(?<!!)\[[^\]]*\]\(([^)]*)\)", body)
    internal = [l for l in links if not re.match(r"https?://", l)]
    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.lstrip().startswith(("#", "!", "-", "*", "1."))]

    # Required fields
    for f in ("title", "keyword", "meta_description", "category"):
        if not meta.get(f):
            add("❌", f"Thiếu trường `{f}`", "Thêm vào front matter.")

    if title:
        n = len(title)
        add("✅" if 40 <= n <= 65 else "⚠️", "Độ dài tiêu đề", f"{n} ký tự (nên 40–65).")
    if kw:
        add("✅" if kw in norm(title) else "❌", "Từ khóa chính trong tiêu đề", f"“{meta['keyword']}”")
        add("✅" if kw in first100 else "❌", "Từ khóa trong 100 chữ đầu", "")
        add("✅" if any(kw in norm(h) for h in h2) or any(
            norm(k.strip()) in norm(h) for k in meta.get("keywords_phu", "").split(",") if k.strip() for h in h2)
            else "⚠️", "Từ khóa (chính/phụ) trong tiêu đề phụ ##", "")
        count = ntext.count(kw)
        dens = 100 * count * len(kw.split()) / max(wc, 1)
        lvl = "✅" if 0.5 <= dens <= 2.5 else "⚠️"
        add(lvl, "Mật độ từ khóa", f"{count} lần, {dens:.1f}% (nên 0.5–2.5%).")
        if desc:
            add("✅" if kw in norm(desc) else "⚠️", "Từ khóa trong meta description", "")
    if desc:
        n = len(desc)
        add("✅" if 120 <= n <= 160 else "⚠️", "Độ dài meta description", f"{n} ký tự (nên 120–160).")

    want = slugify(slug or title)
    if not slug:
        add("⚠️", "Slug", f"Chưa có. Gợi ý: {want}")
    elif slug != slugify(slug):
        add("❌", "Slug", f"Chỉ dùng chữ thường không dấu và gạch ngang. Gợi ý: {slugify(slug)}")
    else:
        lvl = "✅" if len(slug) <= 60 and (not kw or slugify(kw) in slug) else "⚠️"
        add(lvl, "Slug", f"{slug} (ngắn, nên chứa từ khóa: {slugify(kw)})")

    add("✅" if wc >= 600 else ("⚠️" if wc >= 400 else "❌"), "Độ dài bài", f"{wc} chữ (nên ≥ 600).")
    add("✅" if len(h2) >= 2 else "❌", "Tiêu đề phụ ##", f"{len(h2)} mục (nên ≥ 2).")
    if re.search(r"^#\s", body, re.M):
        add("❌", "Thẻ H1 trong thân bài", "Tiêu đề bài đã là H1; trong bài chỉ dùng ## trở xuống.")
    add("✅" if internal else "❌", "Liên kết nội bộ", f"{len(internal)} liên kết (cần ≥ 1).")
    if imgs:
        bad = [src for alt, src in imgs if len(alt.strip()) < 5]
        add("✅" if not bad else "❌", "Alt của ảnh", "Thiếu alt: " + ", ".join(bad) if bad else f"{len(imgs)} ảnh đều có alt.")
    else:
        add("⚠️", "Ảnh", "Chưa có ảnh nào (nên có ít nhất 1 ảnh thật, có alt).")
    long_p = [p for p in paras if len(words(p)) > 90]
    add("✅" if not long_p else "⚠️", "Độ dài đoạn văn", f"{len(long_p)} đoạn dài hơn 90 chữ, nên tách." if long_p else "Các đoạn đều gọn.")

    # Tone
    neg = sorted({w for w in NEGATIVE if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", ntext)})
    hope = sorted({w for w in HOPEFUL if w in ntext})
    if neg:
        add("⚠️", "Giọng văn: từ dễ gây bi quan", ", ".join(neg) + ". Kiểm tra đoạn đó có chuyển hướng tích cực chưa.")
    last = norm(" ".join(words(text)[-80:]))
    ok = any(w in last for w in HOPEFUL)
    add("✅" if ok else "⚠️", "Giọng văn: kết bài có hy vọng",
        "" if ok else "Đoạn cuối nên có lời động viên, điều mong chờ hoặc việc nhỏ để thử.")
    add("✅" if len(hope) >= 2 else "⚠️", "Giọng văn: từ ngữ ấm áp", ", ".join(hope) or "chưa thấy")

    width = max(len(r[1]) for r in results)
    for lvl, name, detail in results:
        print(f"{lvl} {name.ljust(width)}  {detail}")
    fails = sum(r[0] == "❌" for r in results)
    warns = sum(r[0] == "⚠️" for r in results)
    print(f"\nKết quả: {len(results) - fails - warns} đạt, {warns} cần xem, {fails} chưa đạt.")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
