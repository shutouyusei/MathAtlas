---
name: condense-textbook
description: >-
  Use this skill when the user wants to condense an open-licensed textbook or lecture notes
  into a compact 2-column LaTeX book for MathAtlas. Drafts every chapter in one pass.
---

# Condense Textbook Workflow

Produce a plain-English, 2-column LaTeX map of the **whole book** that preserves every mathematical hypothesis while omitting formal proofs and exercises.
This draft is a starting point: readers improve it afterwards through small clarity-fix PRs (see `CONTRIBUTING.md`).

## Steps

1. **Verify the license first (stop if copyrighted).**
   - Confirm the source uses an approved open license listed in `scripts/check_notes.py` (`APPROVED_LICENSES`).
   - If the source is all-rights-reserved, stop and propose writing a multi-source `original-guide` instead.

2. **Extract the source text outside the repository.**
   ```sh
   python3 scripts/extract_pdf.py /path/to/source.pdf --out /tmp/<slug> --start-page 1 --end-page 30
   ```
   Never write source PDFs or extracted `.txt` files inside the git repository.

3. **Initialize `notes/<topic>/SOURCE.toml` and notation.**
   - Create `notes/<topic>/SOURCE.toml` following `CONTRIBUTING.md`.
   - Read `tex/macros.sty` and reuse its number sets, probability operators, and theorem environments (`theorem`, `lemma`, `proposition`, `corollary`, `definition`, `example`, `remark`).

4. **Draft every chapter, in order (`notes/<topic>/note/section/chNN-slug.tex`).**
   - Fix notation once in Chapter 1 and reuse it in every later chapter.
   - Chapter m may refer to chapter n only when n < m. Never point forward.
   - Start with 2–4 sentences of plain-English motivation.
   - Write exact definitions and theorems with **all hypotheses** and source citations (e.g., `\begin{theorem}[Name; Source Thm.~1.2]`).
   - Add `\leavevmode` if an `enumerate` or `itemize` immediately follows a theorem header.
   - Include at least one concrete example and one counterexample/failure mode showing why a hypothesis matters.
   - Omit formal proofs and homework exercises; do not add `\clearpage` between chapters in `note/main.tex`.

5. **Compile, check, and open one draft PR.**
   - Run `python3 scripts/check_notes.py` to verify valid metadata, zero LaTeX errors, zero `??`, and zero `Overfull \hbox` warnings.
   - Open a single PR with the whole draft. List the chapters and any passages you were unsure about, so readers know where to start improving.
