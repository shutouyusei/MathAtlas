# MathAtlas AI Agent Rules

Always follow these repository rules when authoring, auditing, or explaining notes.

## 1. License & Hygiene (Hard Rule)
- Never condense copyrighted, all-rights-reserved textbooks—only approved open licenses (`CC-BY-*`, `CC-BY-SA-*`, `CC-BY-NC-*`, `CC-BY-NC-SA-*`, `CC0-1.0`, `Public-Domain`) or `original-guide` syntheses.
- Every `notes/<topic>/` folder with `note/main.tex` must define `notes/<topic>/SOURCE.toml` and preserve `-NC` / `-SA` terms.
- Never commit source textbook PDFs or extracted text files into the repository (extract source PDFs to `/tmp/` only).

## 2. Mathematical Fidelity
- State **every** hypothesis on every `theorem`, `lemma`, `proposition`, and `corollary` explicitly (e.g., $\sigma$-finite, separable, bounded, measurable, complete).
- Cite the original textbook section or theorem number in theorem/definition headers.
- Include at least one concrete example and one counterexample/failure mode per chapter.
- Omit formal proofs and homework exercises.

## 3. 2-Column LaTeX Style
- Write short, plain-English sentences.
- Use `\documentclass[10pt,twocolumn]{article}` and shared macros in `tex/macros.sty`.
- Keep `\clearpage` only after `\tableofcontents`; do **not** put `\clearpage` between chapters.
- Place `\leavevmode` after `\begin{theorem}[...]` (and similar environments) whenever `\begin{enumerate}` or `\begin{itemize}` starts immediately, to prevent `Overfull \hbox`.

## 4. Verification Gate
- Run `python3 scripts/check_notes.py` before concluding any note or rule change.
- Never set `human_verified = true` in `SOURCE.toml` without explicit human review of the theorems and hypotheses.

## 5. Available Skills
- `.agents/skills/condense-textbook/SKILL.md` — condense an open-licensed textbook into 2-column LaTeX.
- `.agents/skills/audit-math-pr/SKILL.md` — audit a PR for dropped hypotheses, notation drift, and license compliance.
- `.agents/skills/study-tutor/SKILL.md` — tutor a reader who gets stuck on a theorem or definition.
