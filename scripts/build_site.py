#!/usr/bin/env python3
"""Build the static documentation site from docs/ for GitHub Pages.

Converts every top-level ``*.md`` file in the source directory to an HTML
page and copies the diagram assets next to them. The output is uploaded as
the Pages artifact by the deploy workflow (see .github/workflows/deploy-docs.yml).

Usage:
    python3 scripts/build_site.py --src docs --dest docs/.output

Notes:
  - Mermaid diagrams are pre-rendered (SVG/PNG in the repo), so the build
    does not require Node.js.
  - The Spanish report (index_es.md) contains LaTeX math; KaTeX is loaded
    client-side (CDN) and rendered in the browser. The English report has
    no math blocks, so the script tag is harmless there.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import sys
from pathlib import Path

import markdown

KATEX_VERSION = "0.16.11"

TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root {{ color-scheme: light; }}
body {{
  max-width: 62rem;
  margin: 0 auto;
  padding: 1.5rem 1.25rem 4rem;
  font: 16px/1.65 system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  color: #1a1a1a;
}}
h1, h2, h3, h4 {{ line-height: 1.25; }}
h1 {{ border-bottom: 2px solid #2e7d32; padding-bottom: .3rem; }}
img {{ max-width: 100%; height: auto; }}
table {{
  border-collapse: collapse;
  width: 100%;
  font-size: .875rem;
  margin: 1rem 0;
}}
th, td {{
  border: 1px solid #c8c8c8;
  padding: .35rem .55rem;
  text-align: left;
  vertical-align: top;
}}
th {{ background: #f3f6f3; }}
blockquote {{
  border-left: 4px solid #c8c8c8;
  margin-left: 0;
  padding-left: 1rem;
  color: #444;
}}
code {{
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .875em;
  background: #f5f5f5;
  padding: .1em .3em;
  border-radius: 3px;
}}
pre {{
  background: #f7f7f7;
  padding: .8rem 1rem;
  overflow-x: auto;
  border-radius: 6px;
}}
hr {{ border: 0; border-top: 1px solid #ddd; margin: 2rem 0; }}
.nav {{
  font-size: .875rem;
  margin-bottom: 1.5rem;
  padding-bottom: .5rem;
  border-bottom: 1px solid #eee;
}}
.nav a {{ margin-right: 1.25rem; color: #1a56a0; text-decoration: none; }}
.nav a:hover {{ text-decoration: underline; }}
.foot {{
  margin-top: 3rem;
  font-size: .8rem;
  color: #777;
  border-top: 1px solid #eee;
  padding-top: .75rem;
}}
</style>
<script defer src="https://cdn.jsdelivr.net/npm/katex@{katex}/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@{katex}/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {{delimiters: [{{left: '$$', right: '$$', display: true}}, {{left: '$', right: '$', display: false}}], throwOnError: false}});"></script>
</head>
<body>
<nav class="nav">{nav}</nav>
{body}
<div class="foot">AgroClima AI &middot; AI Impact Assessment &middot; AIIA v2.0 &middot; v1.2 (November 2026)</div>
</body>
</html>
"""

NAV_LINKS = [
    ("English", "index.html"),
    ("Espa\u00f1ol", "index_es.html"),
]


def first_heading(text: str) -> str:
    match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else "Documentation"


def convert(src_md: Path, dest: Path) -> None:
    text = src_md.read_text(encoding="utf-8")
    title = first_heading(text)
    lang = "es" if src_md.stem == "index_es" else "en"

    body = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )

    nav = " ".join(
        f'<a href="{href}">{html.escape(label)}</a>' for label, href in NAV_LINKS
    )
    page = TEMPLATE.format(
        lang=lang,
        title=html.escape(title),
        nav=nav,
        body=body,
        katex=KATEX_VERSION,
    )
    dest.write_text(page, encoding="utf-8")
    print(f"  built {dest.name}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--src", default="docs", help="source directory (default: docs)")
    parser.add_argument("--dest", default="docs/.output", help="output directory")
    args = parser.parse_args(argv)

    src = Path(args.src)
    dest = Path(args.dest)
    if not src.is_dir():
        print(f"error: source directory not found: {src}", file=sys.stderr)
        return 1

    # Fresh output.
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    print(f"building site: {src} -> {dest}")
    md_files = sorted(src.glob("*.md"))
    if not md_files:
        print(f"error: no markdown files found in {src}", file=sys.stderr)
        return 1
    for md in md_files:
        out = dest / f"{md.stem}.html"
        convert(md, out)

    # Diagram assets (SVG/PNG/MMD and the diagrams README).
    diagrams = src / "diagrams"
    if diagrams.is_dir():
        shutil.copytree(diagrams, dest / "diagrams")
        print(f"  copied diagrams/ ({len(list((dest / 'diagrams').rglob('*')))} files)")

    print("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
