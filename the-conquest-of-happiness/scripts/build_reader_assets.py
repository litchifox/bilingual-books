#!/usr/bin/env python3
"""Build iOS-ready structured book.json, precompiled responsive HTML, and EPUB 3 from bilingual Markdown chapters."""

import glob
import html
import json
import os
import re
import subprocess
import sys

BOOK_DIR = "/Users/litchi/Documents/Books/the-conquest-of-happiness"
BI_DIR = os.path.join(BOOK_DIR, "chapters_bilingual")
DIST_DIR = os.path.join(BOOK_DIR, "dist")
os.makedirs(DIST_DIR, exist_ok=True)

PARTS = [
    {"id": "frontmatter", "en": "Front Matter", "zh": "卷首"},
    {"id": "part-1", "en": "Part I: Causes of Unhappiness", "zh": "第一编：不幸福的原因"},
    {"id": "part-2", "en": "Part II: Causes of Happiness", "zh": "第二编：幸福的原因"},
]


def split_bilingual_title(raw_title: str):
    if " / " in raw_title:
        en, zh = raw_title.split(" / ", 1)
        return en.strip(), zh.strip()
    return raw_title.strip(), raw_title.strip()


def md_inline_to_html(text: str, footnotes_map: dict | None = None, is_epub: bool = False) -> str:
    """Convert inline Markdown (*italic*, **bold**, [^id]) to clean HTML."""
    escaped = html.escape(text, quote=False)
    # Bold first, then italic
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*\n]+?)\*", r"<em>\1</em>", escaped)

    # Footnote markers
    def fn_repl(m):
        fid = m.group(1)
        num = fid.split("-")[-1]
        if is_epub:
            return f'<sup><a href="#fn-{fid}" id="fnref-{fid}" epub:type="noteref">[{num}]</a></sup>'
        return f'<sup><a class="fn-ref" href="#fn-{fid}" data-fn="{fid}">[{num}]</a></sup>'

    escaped = re.sub(r"\[\^([^\]]+)\]", fn_repl, escaped)
    # Preserve explicit line breaks inside verse
    escaped = escaped.replace("\n", "<br>\n")
    return escaped


def parse_frontmatter(md_text: str):
    """Parse 00-frontmatter.md into structured blocks."""
    blocks = []
    sections = re.split(r"(?m)^##\s+", md_text.strip())
    b_idx = 0
    for sec in sections[1:]:
        lines = sec.strip().splitlines()
        en_h, zh_h = split_bilingual_title(lines[0].strip())
        b_idx += 1
        blocks.append({
            "id": f"ch00-b{b_idx:03d}",
            "type": "heading",
            "en": en_h,
            "zh": zh_h,
            "footnotes": [],
        })
        rest = "\n".join(lines[1:]).strip()
        rest = re.sub(r"(?m)^---\s*$", "", rest).strip()
        chunks = [c.strip() for c in re.split(r"\n\s*\n", rest) if c.strip()]
        i = 0
        while i < len(chunks):
            c_en = chunks[i]
            c_zh = chunks[i + 1] if i + 1 < len(chunks) else ""
            en_lines = [re.sub(r"^>\s?", "", ln).rstrip() for ln in c_en.splitlines() if ln.strip()]
            zh_lines = [ln.rstrip() for ln in c_zh.splitlines() if ln.strip()]

            attrib = None
            if len(en_lines) > 1 and re.match(r"^[—–-]+\s*", en_lines[-1]):
                en_attr = re.sub(r"^[—–-]+\s*", "", en_lines.pop()).replace("**", "").strip()
                zh_attr = ""
                if len(zh_lines) > 1 and re.match(r"^[—–-]+\s*", zh_lines[-1]):
                    zh_attr = re.sub(r"^[—–-]+\s*", "", zh_lines.pop()).replace("**", "").strip()
                attrib = {"en": en_attr, "zh": zh_attr}

            btype = "verse" if len(en_lines) > 1 else "paragraph"
            b_idx += 1
            blk = {
                "id": f"ch00-b{b_idx:03d}",
                "type": btype,
                "en": "\n".join(en_lines),
                "zh": "\n".join(zh_lines),
                "footnotes": [],
            }
            if attrib:
                blk["attribution"] = attrib
            blocks.append(blk)
            i += 2

    return {
        "id": "00-frontmatter",
        "order": 0,
        "partId": "frontmatter",
        "title": {"en": "Epigraph & Preface", "zh": "卷首题词与前言"},
        "blocks": blocks,
    }


def parse_chapter(md_text: str, stem: str, order: int, global_footnotes: dict):
    """Parse a numbered bilingual chapter .md file into structured chapter JSON."""
    prefix = stem[:2]
    part_id = "part-1" if order <= 9 else "part-2"

    parts = re.split(r"\n---\n", md_text.strip(), maxsplit=1)
    body = parts[0].strip()
    fn_sec = parts[1].strip() if len(parts) > 1 else ""

    # Parse local footnotes and register globally with chapter namespace
    local_to_global = {}
    if fn_sec:
        for m in re.finditer(r"^\[\^([^\]]+)\]:\s*(.+)$", fn_sec, flags=re.M):
            lid = m.group(1).strip()
            raw_fn = m.group(2).strip()
            gid = f"ch{prefix}-{lid}"
            local_to_global[lid] = gid
            if " / " in raw_fn:
                fn_en, fn_zh = raw_fn.split(" / ", 1)
            else:
                fn_en, fn_zh = raw_fn, raw_fn
            global_footnotes[gid] = {
                "id": gid,
                "chapterId": stem,
                "en": fn_en.strip(),
                "zh": fn_zh.strip(),
            }

    def rewrite_fn_refs(txt: str):
        found = []

        def repl(m):
            lid = m.group(1)
            gid = local_to_global[lid]
            if gid not in found:
                found.append(gid)
            return f"[^{gid}]"

        return re.sub(r"\[\^([^\]]+)\]", repl, txt), found

    lines = body.splitlines()
    raw_title = re.sub(r"^#\s+", "", lines[0]).strip()
    en_title, zh_title = split_bilingual_title(raw_title)
    rest = "\n".join(lines[1:]).strip()
    chunks = [c.strip() for c in re.split(r"\n\s*\n", rest) if c.strip()]
    assert len(chunks) % 2 == 0, f"Unpaired chunks in {stem}: {len(chunks)}"

    blocks = []
    for idx in range(0, len(chunks), 2):
        c_en = chunks[idx]
        c_zh = chunks[idx + 1]
        en_lines = [re.sub(r"^>\s?", "", ln).rstrip() for ln in c_en.splitlines() if ln.strip()]
        zh_lines = [ln.rstrip() for ln in c_zh.splitlines() if ln.strip()]
        btype = "verse" if len(en_lines) > 1 else "paragraph"

        en_raw = "\n".join(en_lines)
        zh_raw = "\n".join(zh_lines)
        en_norm, fns_en = rewrite_fn_refs(en_raw)
        zh_norm, fns_zh = rewrite_fn_refs(zh_raw)
        fns = list(dict.fromkeys(fns_en + fns_zh))

        blocks.append({
            "id": f"ch{prefix}-b{(idx // 2) + 1:03d}",
            "type": btype,
            "en": en_norm,
            "zh": zh_norm,
            "footnotes": fns,
        })

    return {
        "id": stem,
        "order": order,
        "partId": part_id,
        "title": {"en": en_title, "zh": zh_title},
        "blocks": blocks,
    }


def build_json():
    md_files = sorted(glob.glob(os.path.join(BI_DIR, "[0-9][0-9]-*.md")))
    assert len(md_files) == 18, f"Expected 18 chapter files, got {len(md_files)}"

    chapters = []
    global_footnotes = {}
    for order, path in enumerate(md_files):
        stem = os.path.splitext(os.path.basename(path))[0]
        md_text = open(path, encoding="utf-8").read()
        if order == 0:
            chapters.append(parse_frontmatter(md_text))
        else:
            chapters.append(parse_chapter(md_text, stem, order, global_footnotes))

    total_blocks = sum(len(ch["blocks"]) for ch in chapters)
    total_en_words = sum(
        len(b["en"].split())
        for ch in chapters
        for b in ch["blocks"]
        if b["type"] != "heading"
    )
    total_zh_chars = sum(
        len(re.findall(r"[\u4e00-\u9fff]", b["zh"]))
        for ch in chapters
        for b in ch["blocks"]
        if b["type"] != "heading"
    )

    book = {
        "schemaVersion": "1.0",
        "id": "the-conquest-of-happiness",
        "title": {
            "en": "The Conquest of Happiness",
            "zh": "幸福之路",
        },
        "author": {
            "en": "Bertrand Russell",
            "zh": "伯特兰·罗素",
        },
        "edition": "London: George Allen & Unwin Ltd, First Published October 1930; Fifth Impression November 1932",
        "language": {
            "source": "en-GB",
            "target": "zh-CN",
        },
        "stats": {
            "chapterCount": len(chapters),
            "blockCount": total_blocks,
            "enWords": total_en_words,
            "zhChars": total_zh_chars,
            "footnoteCount": len(global_footnotes),
        },
        "parts": PARTS,
        "chapters": chapters,
        "footnotes": global_footnotes,
    }

    json_path = os.path.join(DIST_DIR, "book.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(book, f, ensure_ascii=False, indent=2)
    return book, json_path


def build_html(book: dict):
    """Build a standalone, WKWebView-friendly responsive HTML edition with mode/theme controls."""
    parts_by_id = {p["id"]: p for p in book["parts"]}
    toc_items = []
    body_parts = []
    emitted_parts = set()

    for ch in book["chapters"]:
        pid = ch["partId"]
        if pid != "frontmatter" and pid not in emitted_parts:
            emitted_parts.add(pid)
            p = parts_by_id[pid]
            toc_items.append(
                f'<li class="toc-part"><a href="#{pid}">'
                f'<span class="en">{html.escape(p["en"])}</span>'
                f'<span class="zh">{html.escape(p["zh"])}</span></a></li>'
            )
            body_parts.append(
                f'<section class="part-divider" id="{pid}">'
                f'<div class="part-en en">{html.escape(p["en"])}</div>'
                f'<div class="part-zh zh">{html.escape(p["zh"])}</div>'
                f'</section>'
            )

        toc_items.append(
            f'<li class="toc-ch"><a href="#{ch["id"]}">'
            f'<span class="en">{html.escape(ch["title"]["en"])}</span>'
            f'<span class="zh">{html.escape(ch["title"]["zh"])}</span></a></li>'
        )

        ch_html = [f'<article class="chapter" id="{ch["id"]}">']
        if ch["id"] != "00-frontmatter":
            ch_html.append(
                f'<header class="chapter-header">'
                f'<h2 class="ch-en en">{html.escape(ch["title"]["en"])}</h2>'
                f'<h2 class="ch-zh zh">{html.escape(ch["title"]["zh"])}</h2>'
                f'</header>'
            )

        for b in ch["blocks"]:
            btype = b["type"]
            bid = b["id"]
            if btype == "heading":
                ch_html.append(
                    f'<div class="subhead" id="{bid}">'
                    f'<h3 class="en">{html.escape(b["en"])}</h3>'
                    f'<h3 class="zh">{html.escape(b["zh"])}</h3>'
                    f'</div>'
                )
            elif btype == "verse":
                en_h = md_inline_to_html(b["en"])
                zh_h = md_inline_to_html(b["zh"])
                attr_en = ""
                attr_zh = ""
                if "attribution" in b:
                    attr_en = f'<div class="attrib">— {html.escape(b["attribution"]["en"])}</div>'
                    attr_zh = f'<div class="attrib">—— {html.escape(b["attribution"]["zh"])}</div>'
                ch_html.append(
                    f'<div class="pair verse-pair" id="{bid}">'
                    f'<blockquote class="en verse">{en_h}{attr_en}</blockquote>'
                    f'<p class="zh verse">{zh_h}{attr_zh}</p>'
                    f'</div>'
                )
            else:
                en_h = md_inline_to_html(b["en"])
                zh_h = md_inline_to_html(b["zh"])
                ch_html.append(
                    f'<div class="pair" id="{bid}">'
                    f'<blockquote class="en">{en_h}</blockquote>'
                    f'<p class="zh">{zh_h}</p>'
                    f'</div>'
                )

        ch_html.append("</article>")
        body_parts.append("\n".join(ch_html))

    # Footnotes section
    fn_items = []
    for fid, fn in book["footnotes"].items():
        fn_items.append(
            f'<li id="fn-{fid}" class="fn-item">'
            f'<span class="fn-tag">[{fid}]</span> '
            f'<span class="en">{md_inline_to_html(fn["en"])}</span>'
            f'<span class="fn-sep"> / </span>'
            f'<span class="zh">{md_inline_to_html(fn["zh"])}</span>'
            f'</li>'
        )
    if fn_items:
        body_parts.append(
            '<section class="footnotes" id="footnotes">'
            '<h2><span class="en">Original Footnotes</span> <span class="zh">原书脚注</span></h2>'
            '<ol>' + "\n".join(fn_items) + '</ol></section>'
        )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN" data-mode="bilingual" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(book['title']['en'])} / {html.escape(book['title']['zh'])}</title>
<style>
:root {{
  --bg: #ffffff;
  --fg: #1c1c1e;
  --en-fg: #3a3a3c;
  --muted: #6e6e73;
  --border: #e5e5ea;
  --quote-bar: #007aff;
  --quote-bg: #f7f8fa;
  --accent: #007aff;
  --font-size: 17px;
  --line-height: 1.75;
}}
html[data-theme="sepia"] {{
  --bg: #f8f1e3;
  --fg: #2b241a;
  --en-fg: #4a3f30;
  --muted: #7a6b57;
  --border: #e4d8c3;
  --quote-bar: #9c6b30;
  --quote-bg: #f1e7d3;
  --accent: #8c5a20;
}}
html[data-theme="dark"] {{
  --bg: #121214;
  --fg: #ececef;
  --en-fg: #c2c2c8;
  --muted: #8e8e93;
  --border: #2c2c2e;
  --quote-bar: #0a84ff;
  --quote-bg: #1c1c1f;
  --accent: #0a84ff;
}}
@media (prefers-color-scheme: dark) {{
  html[data-theme="auto"] {{
    --bg: #121214; --fg: #ececef; --en-fg: #c2c2c8; --muted: #8e8e93;
    --border: #2c2c2e; --quote-bar: #0a84ff; --quote-bg: #1c1c1f; --accent: #0a84ff;
  }}
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--fg);
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Songti SC", sans-serif;
  font-size: var(--font-size);
  line-height: var(--line-height);
  -webkit-font-smoothing: antialiased;
  padding-bottom: 4rem;
}}
.toolbar {{
  position: sticky;
  top: 0;
  z-index: 50;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  justify-content: space-between;
  padding: 10px 16px;
  background: color-mix(in srgb, var(--bg) 92%, transparent);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
}}
.toolbar .group {{ display: flex; gap: 6px; align-items: center; }}
.toolbar button {{
  border: 1px solid var(--border);
  background: var(--bg);
  color: var(--fg);
  border-radius: 8px;
  padding: 5px 10px;
  font-size: 13px;
  cursor: pointer;
}}
.toolbar button.active {{
  background: var(--accent);
  color: #fff;
  border-color: var(--accent);
}}
.container {{
  max-width: 740px;
  margin: 0 auto;
  padding: 24px 20px;
}}
.book-hero {{
  text-align: center;
  padding: 28px 0 32px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 24px;
}}
.book-hero h1 {{ margin: 0 0 8px; font-size: 1.75em; line-height: 1.3; }}
.book-hero .author {{ color: var(--muted); font-size: 1em; margin: 4px 0; }}
.book-hero .edition {{ color: var(--muted); font-size: 0.82em; margin-top: 10px; }}
details.toc {{
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 12px 16px;
  margin-bottom: 28px;
  background: var(--quote-bg);
}}
details.toc summary {{ cursor: pointer; font-weight: 600; }}
details.toc ul {{ list-style: none; padding-left: 0; margin: 12px 0 4px; }}
details.toc li {{ margin: 6px 0; }}
details.toc li.toc-part {{ margin-top: 14px; font-weight: 600; }}
details.toc li.toc-ch {{ padding-left: 12px; }}
details.toc a {{ color: var(--fg); text-decoration: none; display: flex; flex-direction: column; }}
details.toc a:hover {{ color: var(--accent); }}
details.toc a .en {{ font-family: Georgia, "Times New Roman", serif; font-size: 0.9em; color: var(--muted); }}
.part-divider {{
  margin: 48px 0 24px;
  padding: 20px 16px;
  text-align: center;
  border-top: 2px solid var(--border);
  border-bottom: 1px solid var(--border);
}}
.part-en {{ font-family: Georgia, serif; font-size: 1.25em; font-weight: 700; letter-spacing: 0.02em; }}
.part-zh {{ font-size: 1.15em; color: var(--muted); margin-top: 4px; }}
.chapter {{ margin-bottom: 44px; }}
.chapter-header {{ margin: 36px 0 22px; padding-bottom: 10px; border-bottom: 1px solid var(--border); }}
.ch-en {{ font-family: Georgia, "Times New Roman", serif; font-size: 1.35em; margin: 0; line-height: 1.3; }}
.ch-zh {{ font-size: 1.18em; margin: 6px 0 0; color: var(--muted); font-weight: 600; }}
.subhead {{ margin: 28px 0 14px; }}
.subhead h3 {{ margin: 2px 0; }}
.subhead h3.en {{ font-family: Georgia, serif; font-size: 1.15em; }}
.subhead h3.zh {{ font-size: 1.05em; color: var(--muted); }}
.pair {{ margin: 0 0 22px; }}
blockquote.en {{
  margin: 0 0 10px;
  padding: 10px 14px;
  border-left: 3px solid var(--quote-bar);
  background: var(--quote-bg);
  border-radius: 0 8px 8px 0;
  color: var(--en-fg);
  font-family: Georgia, "Iowan Old Style", "Times New Roman", serif;
  font-size: 0.97em;
  line-height: 1.68;
}}
p.zh {{
  margin: 0;
  text-align: justify;
}}
.verse {{ font-style: italic; }}
p.zh.verse {{ font-style: normal; padding-left: 14px; color: var(--fg); }}
.attrib {{ margin-top: 6px; font-style: normal; font-weight: 600; color: var(--muted); }}
a.fn-ref {{ color: var(--accent); text-decoration: none; padding: 0 2px; }}
.footnotes {{
  margin-top: 48px;
  padding-top: 20px;
  border-top: 2px solid var(--border);
  font-size: 0.9em;
}}
.footnotes ol {{ padding-left: 18px; }}
.fn-item {{ margin-bottom: 12px; }}
.fn-tag {{ font-weight: 600; color: var(--accent); }}
/* Reading Mode Switches */
html[data-mode="en"] .zh, html[data-mode="en"] .fn-sep {{ display: none !important; }}
html[data-mode="zh"] .en, html[data-mode="zh"] .fn-sep {{ display: none !important; }}
html[data-mode="en"] blockquote.en {{
  border-left: none;
  background: transparent;
  padding: 0;
  color: var(--fg);
  font-size: 1em;
}}
</style>
</head>
<body>
<nav class="toolbar" aria-label="Reading Controls">
  <div class="group" id="mode-btns">
    <button data-mode="bilingual" class="active" onclick="setReadingMode('bilingual')">双语</button>
    <button data-mode="en" onclick="setReadingMode('en')">纯英</button>
    <button data-mode="zh" onclick="setReadingMode('zh')">纯中</button>
  </div>
  <div class="group" id="theme-btns">
    <button data-theme="light" class="active" onclick="setTheme('light')">白</button>
    <button data-theme="sepia" onclick="setTheme('sepia')">纸</button>
    <button data-theme="dark" onclick="setTheme('dark')">暗</button>
    <button onclick="adjustFontSize(-1)">A-</button>
    <button onclick="adjustFontSize(1)">A+</button>
  </div>
</nav>
<main class="container">
  <header class="book-hero">
    <h1 class="en">{html.escape(book['title']['en'])}</h1>
    <h1 class="zh">{html.escape(book['title']['zh'])}</h1>
    <div class="author"><span class="en">{html.escape(book['author']['en'])}</span> <span class="zh">{html.escape(book['author']['zh'])}</span></div>
    <div class="edition">{html.escape(book['edition'])}</div>
  </header>

  <details class="toc">
    <summary>Contents / 目录（17 章）</summary>
    <ul>
      {''.join(toc_items)}
    </ul>
  </details>

  {''.join(body_parts)}
</main>
<script>
let currentFontSize = 17;
window.setReadingMode = function(mode) {{
  document.documentElement.setAttribute('data-mode', mode);
  document.querySelectorAll('#mode-btns button').forEach(b => b.classList.toggle('active', b.dataset.mode === mode));
}};
window.setTheme = function(theme) {{
  document.documentElement.setAttribute('data-theme', theme);
  document.querySelectorAll('#theme-btns button[data-theme]').forEach(b => b.classList.toggle('active', b.dataset.theme === theme));
}};
window.setFontSize = function(px) {{
  currentFontSize = Math.max(13, Math.min(26, px));
  document.documentElement.style.setProperty('--font-size', currentFontSize + 'px');
}};
window.adjustFontSize = function(delta) {{ window.setFontSize(currentFontSize + delta); }};
</script>
</body>
</html>
"""
    html_path = os.path.join(DIST_DIR, "The-Conquest-of-Happiness-Bilingual.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_doc)
    return html_path


def build_epub():
    """Compile clean EPUB 3 using pandoc with dedicated bilingual typography CSS."""
    epub_css = """
body {
  font-family: -apple-system, "PingFang SC", "Songti SC", Georgia, serif;
  line-height: 1.72;
  margin: 0 5%;
}
h1, h2, h3 {
  line-height: 1.3;
  page-break-after: avoid;
}
blockquote {
  margin: 0.9em 0 0.55em 0;
  padding: 0.45em 0.85em;
  border-left: 3px solid #5b7fa6;
  color: #3a3a3c;
  font-family: Georgia, "Times New Roman", serif;
  font-size: 0.95em;
  line-height: 1.62;
}
blockquote p {
  margin: 0;
}
p {
  margin: 0 0 1.15em 0;
  text-align: justify;
}
"""
    css_path = os.path.join(DIST_DIR, "epub-style.css")
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(epub_css.strip() + "\n")

    md_source = os.path.join(BOOK_DIR, "The-Conquest-of-Happiness-Bilingual.md")
    epub_path = os.path.join(DIST_DIR, "The-Conquest-of-Happiness-Bilingual.epub")

    cmd = [
        "pandoc",
        md_source,
        "-f", "markdown+footnotes+smart",
        "-t", "epub3",
        "--toc",
        "--toc-depth=3",
        "--split-level=3",
        f"--css={css_path}",
        "--metadata", "title=The Conquest of Happiness / 幸福之路",
        "--metadata", "author=Bertrand Russell / 伯特兰·罗素",
        "--metadata", "lang=zh-CN",
        "--metadata", "date=1932",
        "--metadata", "publisher=George Allen & Unwin Ltd (1932 5th Impression; Bilingual Edition)",
        "-o", epub_path,
    ]
    subprocess.run(cmd, check=True)
    os.remove(css_path)
    return epub_path


def main():
    book, json_path = build_json()
    html_path = build_html(book)
    epub_path = build_epub()

    print("=== Generated Reader Assets ===")
    print(f"1. JSON : {json_path} ({os.path.getsize(json_path):,} bytes)")
    print(f"   Stats: {json.dumps(book['stats'], ensure_ascii=False)}")
    print(f"2. HTML : {html_path} ({os.path.getsize(html_path):,} bytes)")
    print(f"3. EPUB : {epub_path} ({os.path.getsize(epub_path):,} bytes)")


if __name__ == "__main__":
    main()
