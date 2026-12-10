# Contributing & PR Rules

Every PR is checked strictly for **license safety** and **mathematical accuracy** (especially hypotheses silently dropped by AI).

## 1. License & `SOURCE.toml`

- **Approved licenses:** `CC-BY-4.0`, `CC-BY-3.0`, `CC-BY-SA-4.0`, `CC-BY-SA-3.0`, `CC-BY-NC-4.0`, `CC-BY-NC-3.0`, `CC-BY-NC-SA-4.0`, `CC-BY-NC-SA-3.0`, `CC0-1.0`, `Public-Domain`.
- **Compatibility:** You cannot remove `-NC` from a NonCommercial source, and ShareAlike (`-SA`) derivatives must keep the exact same license.
- **No source PDFs:** Only `notes/<topic>/note/build/*.pdf` may exist in the repo.

Add `notes/<topic>/SOURCE.toml` to every book folder:

```toml
kind = "condensed-textbook"
title = "Your Notes Title"
output_license = "CC-BY-NC-4.0"
summary_changes = "Intuition-first 2-column summary; proofs and exercises omitted."
human_verified = true

[source]
title = "Original Textbook Title"
authors = ["Author Name"]
year = 2020
url = "https://example.org/book"
license = "CC-BY-NC-4.0"
license_url = "https://creativecommons.org/licenses/by-nc/4.0/"
```

For an original synthesis across multiple books, set `kind = "original-guide"` with `title`, `authors`, `output_license`, `summary_changes`, `references` (list of strings), and `human_verified = true`.

## 2. Math & Layout Rules

- **Keep all hypotheses:** Never omit conditions like $\sigma$-finite, bounded, separable, or measurable.
- **Cite the source:** Tag theorems/definitions with the original section or theorem number.
- **Examples & counterexamples:** Include at least one concrete example and one counterexample/failure mode per chapter.
- **Simple & 2-column:** Use plain English, `tex/macros.sty`, `\documentclass[10pt,twocolumn]{article}`, and no `\clearpage` between chapters. Omit formal proofs and exercises.

## 3. Strict PR Checklist

- **One chapter per PR** (keep diffs small enough to audit line by line).
- **Disclose AI use & verify personally:** State which AI tool you used and confirm you checked every theorem against the source.
- **Run before pushing:**
  ```sh
  python3 scripts/check_notes.py
  ```
  Must pass with 0 errors, 0 `??` unresolved references, and 0 `Overfull \hbox` warnings.
- **GitHub branch protection (`main`):** Require PR review (`CODEOWNERS`), dismiss stale approvals, and require the `pr-check` workflow to pass.
