---
name: condense-textbook
description: >-
  Use this skill when the user wants to condense an open-licensed textbook or lecture notes
  into a compact 2-column LaTeX chapter or book for MathAtlas.
---

# Condense Textbook Workflow

Produce a plain-English, 2-column LaTeX map that preserves every mathematical hypothesis while omitting formal proofs and exercises.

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
   - Create `notes/<topic>/SOURCE.toml` following `CONTRIBUTING.md`, keeping `human_verified = false` until the user reviews the output.
   - Read `tex/macros.sty` and reuse its number sets, probability operators, and theorem environments (`theorem`, `lemma`, `proposition`, `corollary`, `definition`, `example`, `remark`).

4. **Draft one chapter at a time (`notes/<topic>/note/section/chNN-slug.tex`).**
   - Start with 2–4 sentences of plain-English motivation.
   - Write exact definitions and theorems with **all hypotheses** and source citations (e.g., `\begin{theorem}[Name; Source Thm.~1.2]`).
   - Add `\leavevmode` if an `enumerate` or `itemize` immediately follows a theorem header.
   - Include at least one concrete example and one counterexample/failure mode showing why a hypothesis matters.
   - Omit formal proofs and homework exercises; do not add `\clearpage` between chapters in `note/main.tex`.

5. **Compile, check, and hand off for human review.**
   - Run `python3 scripts/check_notes.py --books <topic> --skip-metadata` to verify zero LaTeX errors, zero `??`, and zero `Overfull \hbox` warnings.
   - Present a short table of all theorems/definitions added and their stated hypotheses so the human can verify against the source and flip `human_verified = true`, then run full `python3 scripts/check_notes.py`.
