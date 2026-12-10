"""Build the static GitHub Pages library and web PDF reader for MathAtlas."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_notes  # noqa: E402

DEFAULT_REPO_URL = "https://github.com/shutouyusei/MathAtlas"

COMMON_CSS = """
:root {
  --bg: #f8fafc;
  --surface: #ffffff;
  --text: #0f172a;
  --muted: #475569;
  --border: #e2e8f0;
  --accent: #0284c7;
  --accent-soft: #e0f2fe;
  --amber: #b45309;
  --amber-soft: #fef3c7;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.55;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.badge {
  display: inline-block;
  padding: 0.2rem 0.55rem;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 600;
  background: var(--accent-soft);
  color: #0369a1;
  border: 1px solid #bae6fd;
}
.badge-neutral {
  background: #f1f5f9;
  color: var(--muted);
  border-color: var(--border);
}
.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.45rem 0.85rem;
  border-radius: 8px;
  font-size: 0.88rem;
  font-weight: 600;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  cursor: pointer;
}
.btn:hover { background: #f1f5f9; text-decoration: none; }
.btn-primary {
  background: var(--text);
  border-color: var(--text);
  color: #ffffff;
}
.btn-primary:hover { background: #1e293b; }
""".strip()


@dataclass(frozen=True)
class BookMetadata:
    slug: str
    rel_path: str
    title: str
    kind: str
    output_license: str
    summary_changes: str
    source_title: str | None
    source_authors: list[str]
    source_year: int | None
    source_url: str | None
    license_url: str | None
    references: list[str]
    pages: int | None


def _get_pdf_pages(pdf_path: Path) -> int | None:
    pdfinfo_bin = shutil.which("pdfinfo")
    if pdfinfo_bin is None:
        return None
    res = subprocess.run([pdfinfo_bin, str(pdf_path)], capture_output=True, text=True, check=False)
    if res.returncode != 0:
        return None
    match = re.search(r"^Pages:\s+(\d+)$", res.stdout, re.MULTILINE)
    return int(match.group(1)) if match else None


def _load_book_metadata(repo_root: Path, book_dir: Path, pdf_path: Path) -> BookMetadata:
    source_toml = book_dir / "SOURCE.toml"
    data = tomllib.loads(source_toml.read_text(encoding="utf-8")) if source_toml.is_file() else {}
    kind = str(data.get("kind", "condensed-textbook"))
    src = data.get("source") if isinstance(data.get("source"), dict) else {}

    authors = src.get("authors") if kind == "condensed-textbook" else data.get("authors")
    if not isinstance(authors, list):
        authors = []

    refs = data.get("references") if isinstance(data.get("references"), list) else []
    year_raw = src.get("year")
    year = year_raw if isinstance(year_raw, int) and not isinstance(year_raw, bool) else None
    rel_path = book_dir.resolve().relative_to(repo_root.resolve()).as_posix()

    return BookMetadata(
        slug=book_dir.name,
        rel_path=rel_path,
        title=str(data.get("title") or book_dir.name.replace("-", " ").title()),
        kind=kind,
        output_license=str(data.get("output_license") or "Open License"),
        summary_changes=str(data.get("summary_changes") or ""),
        source_title=str(src["title"]) if isinstance(src.get("title"), str) else None,
        source_authors=[str(a) for a in authors],
        source_year=year,
        source_url=str(src["url"]) if isinstance(src.get("url"), str) else None,
        license_url=str(src["license_url"]) if isinstance(src.get("license_url"), str) else None,
        references=[str(r) for r in refs],
        pages=_get_pdf_pages(pdf_path),
    )


def _render_attribution_html(book: BookMetadata) -> str:
    if book.kind == "condensed-textbook" and book.source_title:
        authors = ", ".join(html.escape(a) for a in book.source_authors)
        title_esc = html.escape(book.source_title)
        title_html = (
            f'<a href="{html.escape(book.source_url)}" target="_blank" rel="noopener">'
            f"<em>{title_esc}</em></a>"
            if book.source_url
            else f"<em>{title_esc}</em>"
        )
        year_part = f" ({book.source_year})" if book.source_year else ""
        by_part = f"{authors}, " if authors else ""
        return f"Based on {by_part}{title_html}{year_part}."
    if book.source_authors:
        authors = ", ".join(html.escape(a) for a in book.source_authors)
        return f"Original guide by {authors} ({len(book.references)} reference(s))."
    return "Original open-licensed mathematics guide."


def _render_book_reader(book: BookMetadata, repo_url: str) -> str:
    title_esc = html.escape(book.title)
    lic_esc = html.escape(book.output_license)
    lic_badge = (
        f'<a class="badge" href="{html.escape(book.license_url)}" target="_blank" '
        f'rel="noopener">{lic_esc}</a>'
        if book.license_url
        else f'<span class="badge">{lic_esc}</span>'
    )
    pages_badge = (
        f'<span class="badge badge-neutral">{book.pages} pp.</span>' if book.pages else ""
    )
    rel_esc = html.escape(book.rel_path)
    source_tex_url = f"{repo_url.rstrip('/')}/tree/main/{rel_esc}/note"
    ai_prompt = (
        f"I am reading '{book.title}' from MathAtlas. Using the exact notation from "
        f"{book.rel_path}/note/section/, explain [Theorem/Definition] intuitively with a "
        "concrete example, and show what breaks if one hypothesis is dropped:\n\n[Paste text here]"
    )
    ai_prompt_js = json.dumps(ai_prompt)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_esc} — MathAtlas</title>
  <style>
{COMMON_CSS}
html, body {{ height: 100%; }}
body {{ display: flex; flex-direction: column; overflow: hidden; }}
.topbar {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.65rem 1rem;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
}}
.topbar-left, .topbar-actions {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem;
}}
.book-title {{ font-weight: 700; font-size: 1rem; }}
.viewer {{ flex: 1; min-height: 0; background: #1e293b; }}
.viewer object {{ width: 100%; height: 100%; border: 0; display: block; }}
.fallback {{
  padding: 2.5rem 1.5rem;
  max-width: 540px;
  margin: 2rem auto;
  background: var(--surface);
  border-radius: 12px;
  text-align: center;
}}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-left">
      <a class="btn" href="../../">&larr; MathAtlas</a>
      <span class="book-title">{title_esc}</span>
      {lic_badge}
      {pages_badge}
    </div>
    <div class="topbar-actions">
      <button type="button" class="btn" id="copy-ai-btn">Copy AI Study Prompt</button>
      <a class="btn" href="{source_tex_url}" target="_blank" rel="noopener">LaTeX Source</a>
      <a class="btn" href="main.pdf" target="_blank" rel="noopener">Open Raw PDF</a>
      <a class="btn btn-primary" href="main.pdf" download="{html.escape(book.slug)}.pdf">Download PDF</a>
    </div>
  </header>
  <main class="viewer">
    <object data="main.pdf" type="application/pdf">
      <div class="fallback">
        <p>Inline PDF preview is unavailable in this browser.</p>
        <p><a class="btn btn-primary" href="main.pdf">Open {title_esc} (PDF)</a></p>
      </div>
    </object>
  </main>
  <script>
    const btn = document.getElementById("copy-ai-btn");
    const promptText = {ai_prompt_js};
    btn.addEventListener("click", async () => {{
      try {{
        await navigator.clipboard.writeText(promptText);
        const orig = btn.textContent;
        btn.textContent = "Copied!";
        setTimeout(() => {{ btn.textContent = orig; }}, 1500);
      }} catch {{
        window.prompt("Copy this AI study prompt:", promptText);
      }}
    }});
  </script>
</body>
</html>
"""


def _render_index(books: list[BookMetadata], repo_url: str, *, has_hero: bool) -> str:
    hero_html = (
        '<figure class="hero-figure">'
        '<img src="assets/study-workflow.png" alt="MathAtlas: Read the Map First, Ask AI When Stuck">'
        "</figure>"
        if has_hero
        else ""
    )

    cards: list[str] = []
    for book in books:
        slug_esc = html.escape(book.slug)
        title_esc = html.escape(book.title)
        lic_esc = html.escape(book.output_license)
        lic_badge = (
            f'<a class="badge" href="{html.escape(book.license_url)}" target="_blank" '
            f'rel="noopener">{lic_esc}</a>'
            if book.license_url
            else f'<span class="badge">{lic_esc}</span>'
        )
        pages_badge = (
            f'<span class="badge badge-neutral">{book.pages} pp.</span>' if book.pages else ""
        )
        summary_esc = html.escape(book.summary_changes)
        summary_p = f'<p class="card-summary">{summary_esc}</p>' if summary_esc else ""
        rel_esc = html.escape(book.rel_path)
        source_tex_url = f"{repo_url.rstrip('/')}/tree/main/{rel_esc}/note"

        cards.append(
            f"""<article class="card">
  <div class="card-top">
    <h2><a href="books/{slug_esc}/">{title_esc}</a></h2>
    <div class="card-badges">{lic_badge} {pages_badge}</div>
  </div>
  <p class="card-attrib">{_render_attribution_html(book)}</p>
  {summary_p}
  <div class="card-actions">
    <a class="btn btn-primary" href="books/{slug_esc}/">Read Online</a>
    <a class="btn" href="books/{slug_esc}/main.pdf" download="{slug_esc}.pdf">Download PDF</a>
    <a class="btn" href="{source_tex_url}" target="_blank" rel="noopener">LaTeX Source</a>
  </div>
</article>"""
        )

    cards_html = "\n".join(cards) if cards else "<p>No compiled books found yet.</p>"
    repo_esc = html.escape(repo_url.rstrip("/"))

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>MathAtlas — Compact Maps of Open Math Textbooks</title>
  <style>
{COMMON_CSS}
.container {{ max-width: 980px; margin: 0 auto; padding: 2rem 1.25rem 3.5rem; }}
.header {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  margin-bottom: 1.5rem;
}}
.brand h1 {{ margin: 0; font-size: 2rem; letter-spacing: -0.02em; }}
.brand p {{ margin: 0.35rem 0 0; color: var(--muted); max-width: 62ch; }}
.hero-figure {{
  margin: 0 0 2rem;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 6px 24px rgba(15, 23, 42, 0.05);
}}
.hero-figure img {{ display: block; width: 100%; height: auto; }}
.section-title {{ font-size: 1.25rem; margin: 0 0 1rem; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; }}
.card {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1.25rem;
  display: flex;
  flex-direction: column;
  gap: 0.65rem;
}}
.card-top {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0.5rem; }}
.card-top h2 {{ margin: 0; font-size: 1.15rem; }}
.card-top h2 a {{ color: var(--text); }}
.card-badges {{ display: flex; flex-wrap: wrap; gap: 0.35rem; align-items: center; }}
.card-attrib, .card-summary {{ margin: 0; color: var(--muted); font-size: 0.93rem; }}
.card-actions {{ display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: auto; padding-top: 0.5rem; }}
.footer {{
  margin-top: 2.5rem;
  padding-top: 1.25rem;
  border-top: 1px solid var(--border);
  color: var(--muted);
  font-size: 0.88rem;
}}
  </style>
</head>
<body>
  <div class="container">
    <header class="header">
      <div class="brand">
        <h1>MathAtlas</h1>
        <p>Compact 2-column LaTeX maps of open-licensed math textbooks. Read the map first, then ask AI when you get stuck.</p>
      </div>
      <a class="btn" href="{repo_esc}" target="_blank" rel="noopener">GitHub Repository</a>
    </header>
    {hero_html}
    <h2 class="section-title">Library</h2>
    <section class="grid">
      {cards_html}
    </section>
    <footer class="footer">
      All condensed textbooks preserve upstream open licenses (such as <code>CC-BY-NC-4.0</code> and <code>CC-BY-SA</code>).
      Contributions are welcome via <a href="{repo_esc}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">CONTRIBUTING.md</a>.
    </footer>
  </div>
</body>
</html>
"""


def build_site(repo_root: Path, out_dir: Path, *, repo_url: str = DEFAULT_REPO_URL) -> list[BookMetadata]:
    """Generate static library and PDF reader files inside out_dir."""
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    hero_src = repo_root / "assets" / "study-workflow.png"
    has_hero = hero_src.is_file()
    if has_hero:
        assets_out = out_dir / "assets"
        assets_out.mkdir(parents=True, exist_ok=True)
        shutil.copy2(hero_src, assets_out / "study-workflow.png")

    books: list[BookMetadata] = []
    for book_dir in check_notes.discover_books(repo_root):
        pdf_src = book_dir / "note" / "build" / "main.pdf"
        if not pdf_src.is_file():
            raise FileNotFoundError(
                f"Missing compiled PDF for '{book_dir.name}': {pdf_src}. "
                "Run python3 scripts/check_notes.py first."
            )

        meta = _load_book_metadata(repo_root, book_dir, pdf_src)
        books.append(meta)

        book_out = out_dir / "books" / meta.slug
        book_out.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pdf_src, book_out / "main.pdf")
        (book_out / "index.html").write_text(
            _render_book_reader(meta, repo_url),
            encoding="utf-8",
        )

    (out_dir / "index.html").write_text(
        _render_index(books, repo_url, has_hero=has_hero),
        encoding="utf-8",
    )
    return books


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build static GitHub Pages library for MathAtlas.")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=SCRIPTS_DIR.parent,
        help="Repository root directory.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=SCRIPTS_DIR.parent / "_site",
        help="Output directory for generated static site.",
    )
    parser.add_argument(
        "--repo-url",
        default=DEFAULT_REPO_URL,
        help="GitHub repository URL used for source links.",
    )
    args = parser.parse_args(argv)

    try:
        books = build_site(args.repo_root.resolve(), args.out.resolve(), repo_url=args.repo_url)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Built GitHub Pages site at {args.out} with {len(books)} book(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
