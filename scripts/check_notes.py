"""Automated PR and CI checker for condensed math textbooks and topic guides.

Validates:
1. License & attribution metadata in <topic>/SOURCE.toml.
2. Repository hygiene (no stray PDFs outside note/build/, no placeholder tokens).
3. Clean LaTeX compilation (latexmk + log audit + optional pdftotext check for '??').
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

APPROVED_LICENSES: frozenset[str] = frozenset(
    {
        "CC-BY-4.0",
        "CC-BY-3.0",
        "CC-BY-SA-4.0",
        "CC-BY-SA-3.0",
        "CC-BY-NC-4.0",
        "CC-BY-NC-3.0",
        "CC-BY-NC-SA-4.0",
        "CC-BY-NC-SA-3.0",
        "CC0-1.0",
        "Public-Domain",
    }
)

VALID_KINDS: frozenset[str] = frozenset({"condensed-textbook", "original-guide"})

PLACEHOLDER_RE = re.compile(r"\b(?:TODO|FIXME|REPLACE_ME|XXX)\b")
URL_RE = re.compile(r"^https?://\S+$")

LOG_FATAL_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("LaTeX error", re.compile(r"^! ", re.MULTILINE)),
    ("Undefined control sequence", re.compile(r"Undefined control sequence")),
    (
        "Undefined reference or citation",
        re.compile(r"LaTeX Warning: (?:Reference|Citation) .* undefined"),
    ),
    ("Undefined references summary", re.compile(r"There were undefined references")),
    ("Multiply-defined labels", re.compile(r"multiply-defined labels")),
    ("Float too large", re.compile(r"Float too large")),
    (
        "Hyperref PDF string warning",
        re.compile(r"Package hyperref Warning: Token not allowed in a PDF string"),
    ),
)
OVERFULL_HBOX_RE = re.compile(r"Overfull \\hbox")


def discover_books(repo_root: Path) -> list[Path]:
    """Return sorted book directories under notes/ containing note/main.tex."""
    notes_root = repo_root / "notes"
    if not notes_root.is_dir():
        return []
    books: list[Path] = []
    for entry in sorted(notes_root.iterdir()):
        if not entry.is_dir():
            continue
        if entry.name.startswith(".") or entry.name.startswith("_"):
            continue
        if (entry / "note" / "main.tex").is_file():
            books.append(entry)
    return books


def _has_placeholder(value: str) -> bool:
    return bool(PLACEHOLDER_RE.search(value))


def _require_nonempty_str(
    mapping: dict[str, object],
    key: str,
    prefix: str,
    errors: list[str],
) -> str | None:
    val = mapping.get(key)
    if not isinstance(val, str) or not val.strip():
        errors.append(f"{prefix}: '{key}' must be a non-empty string.")
        return None
    if _has_placeholder(val):
        errors.append(f"{prefix}: '{key}' contains placeholder text ({val!r}).")
    return val.strip()


def _require_nonempty_str_list(
    mapping: dict[str, object],
    key: str,
    prefix: str,
    errors: list[str],
) -> list[str] | None:
    val = mapping.get(key)
    if not isinstance(val, list) or not val or not all(isinstance(x, str) and x.strip() for x in val):
        errors.append(f"{prefix}: '{key}' must be a non-empty list of strings.")
        return None
    for item in val:
        if _has_placeholder(item):
            errors.append(f"{prefix}: '{key}' contains placeholder text ({item!r}).")
    return [x.strip() for x in val]


def validate_source_toml(book_dir: Path) -> list[str]:
    """Validate <book_dir>/SOURCE.toml schema, placeholders, and license rules."""
    source_path = book_dir / "SOURCE.toml"
    prefix = f"{book_dir.name}/SOURCE.toml"
    if not source_path.is_file():
        return [f"{prefix}: missing required SOURCE.toml metadata file."]

    try:
        data = tomllib.loads(source_path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        return [f"{prefix}: invalid TOML syntax ({exc})."]

    errors: list[str] = []

    kind = data.get("kind")
    if kind not in VALID_KINDS:
        valid = ", ".join(sorted(VALID_KINDS))
        errors.append(f"{prefix}: 'kind' must be one of {{{valid}}}, got {kind!r}.")

    _require_nonempty_str(data, "title", prefix, errors)
    _require_nonempty_str(data, "summary_changes", prefix, errors)

    output_license = _require_nonempty_str(data, "output_license", prefix, errors)
    if output_license is not None and output_license not in APPROVED_LICENSES:
        errors.append(
            f"{prefix}: 'output_license' {output_license!r} is not an approved open license."
        )

    if data.get("human_verified") is not True:
        errors.append(f"{prefix}: 'human_verified' must be true before merging.")

    if kind == "condensed-textbook":
        source_tbl = data.get("source")
        if not isinstance(source_tbl, dict):
            errors.append(f"{prefix}: condensed-textbook requires a [source] table.")
        else:
            src_prefix = f"{prefix} [source]"
            _require_nonempty_str(source_tbl, "title", src_prefix, errors)
            _require_nonempty_str_list(source_tbl, "authors", src_prefix, errors)

            year = source_tbl.get("year")
            if isinstance(year, bool) or not isinstance(year, int) or not (1900 <= year <= 2100):
                errors.append(f"{src_prefix}: 'year' must be an integer between 1900 and 2100.")

            url = _require_nonempty_str(source_tbl, "url", src_prefix, errors)
            if url is not None and not URL_RE.match(url):
                errors.append(f"{src_prefix}: 'url' must be an http(s):// URL.")

            src_license = _require_nonempty_str(source_tbl, "license", src_prefix, errors)
            if src_license is not None and src_license not in APPROVED_LICENSES:
                errors.append(
                    f"{src_prefix}: 'license' {src_license!r} is not an approved open license."
                )

            license_url = _require_nonempty_str(source_tbl, "license_url", src_prefix, errors)
            if license_url is not None and not URL_RE.match(license_url):
                errors.append(f"{src_prefix}: 'license_url' must be an http(s):// URL.")

            if src_license in APPROVED_LICENSES and output_license in APPROVED_LICENSES:
                if "-NC" in src_license and "-NC" not in output_license:
                    errors.append(
                        f"{prefix}: source license {src_license!r} requires a NonCommercial (-NC) "
                        f"output_license, got {output_license!r}."
                    )
                if "-SA" in src_license and output_license != src_license:
                    errors.append(
                        f"{prefix}: ShareAlike source license {src_license!r} requires "
                        f"output_license to match exactly, got {output_license!r}."
                    )

    elif kind == "original-guide":
        _require_nonempty_str_list(data, "authors", prefix, errors)
        _require_nonempty_str_list(data, "references", prefix, errors)

    return errors


def check_hygiene(book_dir: Path) -> list[str]:
    """Check for stray PDFs outside note/build/ and unresolved placeholder markers in .tex."""
    errors: list[str] = []
    allowed_pdf_dir = (book_dir / "note" / "build").resolve()

    for pdf_path in sorted(book_dir.rglob("*.pdf")):
        resolved_parent = pdf_path.resolve().parent
        if resolved_parent != allowed_pdf_dir and allowed_pdf_dir not in pdf_path.resolve().parents:
            rel = pdf_path.relative_to(book_dir)
            errors.append(
                f"{book_dir.name}/{rel}: stray PDF outside note/build/ "
                "(never commit source textbooks)."
            )

    note_dir = book_dir / "note"
    if note_dir.is_dir():
        for tex_path in sorted(note_dir.rglob("*.tex")):
            text = tex_path.read_text(encoding="utf-8")
            for line_no, line in enumerate(text.splitlines(), start=1):
                match = PLACEHOLDER_RE.search(line)
                if match:
                    rel = tex_path.relative_to(book_dir)
                    errors.append(
                        f"{book_dir.name}/{rel}:{line_no}: unresolved placeholder "
                        f"{match.group(0)!r}."
                    )

    return errors


def audit_latex_log(log_text: str, *, strict_overfull: bool = True) -> list[str]:
    """Return human-readable error strings for fatal LaTeX log diagnostics."""
    errors: list[str] = []
    for label, pattern in LOG_FATAL_PATTERNS:
        matches = pattern.findall(log_text)
        if matches:
            errors.append(f"{label} ({len(matches)} occurrence(s))")
    if strict_overfull:
        overfull = OVERFULL_HBOX_RE.findall(log_text)
        if overfull:
            errors.append(f"Overfull \\hbox ({len(overfull)} occurrence(s))")
    return errors


def check_latex_build(book_dir: Path, *, strict_overfull: bool = True) -> list[str]:
    """Compile <book_dir>/note/main.tex with latexmk and audit log & PDF output."""
    note_dir = book_dir / "note"
    main_tex = note_dir / "main.tex"
    if not main_tex.is_file():
        return [f"{book_dir.name}: missing note/main.tex."]

    if shutil.which("latexmk") is None:
        return [f"{book_dir.name}: 'latexmk' executable not found in PATH."]

    cmd = ["latexmk", "-pdf", "-outdir=build", "-interaction=nonstopmode", "main.tex"]
    result = subprocess.run(cmd, cwd=note_dir, capture_output=True, text=True, check=False)

    errors: list[str] = []
    if result.returncode != 0:
        errors.append(f"{book_dir.name}: latexmk failed with exit code {result.returncode}.")

    build_dir = note_dir / "build"
    pdf_path = build_dir / "main.pdf"
    log_path = build_dir / "main.log"

    if not log_path.is_file():
        errors.append(f"{book_dir.name}: expected log file missing at note/build/main.log.")
    else:
        log_text = log_path.read_text(encoding="utf-8", errors="replace")
        for item in audit_latex_log(log_text, strict_overfull=strict_overfull):
            errors.append(f"{book_dir.name}: {item} in note/build/main.log.")

    if not pdf_path.is_file():
        errors.append(f"{book_dir.name}: expected PDF missing at note/build/main.pdf.")
    elif shutil.which("pdftotext") is not None:
        txt_res = subprocess.run(
            ["pdftotext", str(pdf_path), "-"],
            capture_output=True,
            text=True,
            check=False,
        )
        if txt_res.returncode != 0:
            errors.append(f"{book_dir.name}: pdftotext failed on note/build/main.pdf.")
        elif "??" in txt_res.stdout:
            errors.append(f"{book_dir.name}: found '??' unresolved reference marker in PDF text.")

    return errors


def _resolve_targets(repo_root: Path, book_args: list[str] | None) -> list[Path]:
    """Return deduplicated book directories to validate."""
    if book_args:
        raw_dirs: list[Path] = []
        for raw in book_args:
            direct = repo_root / raw
            nested = repo_root / "notes" / raw
            raw_dirs.append(nested if not direct.exists() and nested.is_dir() else direct)
    else:
        raw_dirs = discover_books(repo_root)
    targets: list[Path] = []
    seen: set[Path] = set()
    for path in raw_dirs:
        resolved = path.resolve()
        if resolved not in seen:
            seen.add(resolved)
            targets.append(resolved)
    return targets


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate math notes metadata and LaTeX builds.")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--books",
        nargs="*",
        help="Specific book directories relative to repo-root to check (default: auto-discover).",
    )
    parser.add_argument(
        "--skip-metadata",
        action="store_true",
        help="Skip SOURCE.toml and placeholder validation.",
    )
    parser.add_argument(
        "--skip-latex",
        action="store_true",
        help="Skip latexmk build and PDF/log checks.",
    )
    parser.add_argument(
        "--allow-overfull",
        action="store_true",
        help="Do not fail on Overfull \\hbox warnings.",
    )
    args = parser.parse_args(argv)

    repo_root = args.repo_root.resolve()
    targets = _resolve_targets(repo_root, args.books)
    if not targets:
        print("No book directories with note/main.tex found to check.")
        return 0

    all_errors: list[str] = []
    for target_dir in targets:
        rel_name = target_dir.relative_to(repo_root)
        if not target_dir.is_dir():
            err = f"{rel_name}: directory does not exist."
            print(f"[FAIL] {rel_name}: {err}")
            all_errors.append(err)
            continue

        dir_errors: list[str] = []
        if not args.skip_metadata:
            dir_errors.extend(validate_source_toml(target_dir))
            dir_errors.extend(check_hygiene(target_dir))
        if not args.skip_latex:
            dir_errors.extend(
                check_latex_build(target_dir, strict_overfull=not args.allow_overfull)
            )

        if dir_errors:
            print(f"[FAIL] {rel_name}")
            for err in dir_errors:
                print(f"  - {err}")
            all_errors.extend(dir_errors)
        else:
            print(f"[PASS] {rel_name}")

    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
