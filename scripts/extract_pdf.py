"""Safely extract textbook PDF metadata and text outside the git repository."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _is_inside_repo(path: Path, repo_root: Path = REPO_ROOT) -> bool:
    resolved = path.resolve()
    root_resolved = repo_root.resolve()
    return resolved == root_resolved or root_resolved in resolved.parents


def extract_pdf(
    pdf_path: Path,
    out_dir: Path,
    *,
    start_page: int | None = None,
    end_page: int | None = None,
    repo_root: Path = REPO_ROOT,
) -> tuple[Path, Path | None]:
    """Extract PDF text (and pdfinfo metadata when available) to out_dir outside repo_root."""
    if not pdf_path.is_file():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    if _is_inside_repo(out_dir, repo_root):
        raise ValueError(
            f"Refusing to write extracted text inside the repository ({out_dir}). "
            "Pass an external path such as /tmp/<slug>."
        )

    if start_page is not None and start_page < 1:
        raise ValueError("--start-page must be >= 1.")
    if end_page is not None and end_page < 1:
        raise ValueError("--end-page must be >= 1.")
    if start_page is not None and end_page is not None and end_page < start_page:
        raise ValueError("--end-page must be >= --start-page.")

    pdftotext_bin = shutil.which("pdftotext")
    if pdftotext_bin is None:
        raise RuntimeError("'pdftotext' executable not found in PATH (install poppler).")

    out_dir.mkdir(parents=True, exist_ok=True)
    text_path = out_dir / "text.txt"

    cmd = [pdftotext_bin]
    if start_page is not None:
        cmd.extend(["-f", str(start_page)])
    if end_page is not None:
        cmd.extend(["-l", str(end_page)])
    cmd.extend([str(pdf_path), str(text_path)])

    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"pdftotext failed (exit {res.returncode}): {res.stderr.strip()}")

    info_path: Path | None = None
    pdfinfo_bin = shutil.which("pdfinfo")
    if pdfinfo_bin is not None:
        info_res = subprocess.run(
            [pdfinfo_bin, str(pdf_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if info_res.returncode == 0:
            info_path = out_dir / "info.txt"
            info_path.write_text(info_res.stdout, encoding="utf-8")

    return text_path, info_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Extract PDF text/metadata to an external directory (never inside the repo)."
    )
    parser.add_argument("pdf", type=Path, help="Path to the input PDF file.")
    parser.add_argument(
        "--out",
        required=True,
        type=Path,
        help="External output directory (e.g. /tmp/book-slug).",
    )
    parser.add_argument("--start-page", type=int, default=None, help="First page to extract.")
    parser.add_argument("--end-page", type=int, default=None, help="Last page to extract.")
    args = parser.parse_args(argv)

    try:
        text_path, info_path = extract_pdf(
            args.pdf,
            args.out,
            start_page=args.start_page,
            end_page=args.end_page,
        )
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Extracted text: {text_path}")
    if info_path is not None:
        print(f"Extracted info: {info_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
