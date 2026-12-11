# Contributing

MathAtlas is a study method as much as a set of notes:
**when you get stuck reading, work out why, then fix the note so the next reader does not get stuck.**
No book is ever "finished" or "verified". Every book keeps getting clearer through small PRs.

## 1. How a Book Grows

1. **Start:** Open a **New Book Proposal** issue to check the source license. Then an AI drafts **every** chapter in one PR. That PR only has to pass `python3 scripts/check_notes.py`.
2. **Read and improve:** Readers study the draft. When something is unclear or wrong, they send a small PR or open an issue.
3. **Repeat:** There is no final state. Each PR makes one passage better.

## 2. Kinds of Contribution

| You found... | Do this |
|---|---|
| A passage you could not follow, and you now see how to say it better | Open a **clarity fix** PR. Say where you got stuck and why your version helps. |
| A passage you still cannot follow | Open a **"Hard to Understand"** issue. Ask an AI tutor (`.agents/skills/study-tutor/SKILL.md`) for help, then turn what you learned into a PR, or let someone else do it. |
| A wrong statement or a missing hypothesis | Open a PR with the fix, or a **Mathematical Error** issue. Cite the source theorem. |

Good clarity fixes include a better motivation sentence, a concrete example, a figure or table, a counterexample that shows why a hypothesis is needed, or removing a side fact the chapter never uses.

## 3. Rules That Every PR Keeps

- **Clearer must not mean wrong.** Never drop a hypothesis (for example $\sigma$-finite, bounded, separable, measurable) or a source citation to make a sentence shorter.
- **Cite the source:** Tag theorems and definitions with the original section or theorem number.
- **Earlier chapters only:** Chapter m may refer to chapter n only when n < m.
- **Simple and 2-column:** Use plain English, `tex/macros.sty`, `\documentclass[10pt,twocolumn]{article}`, and no `\clearpage` between chapters. Omit formal proofs and exercises.
- **Small PRs:** Keep each PR to one chapter, and ideally to one idea. The first full-book draft is the only exception.
- **Disclose AI use:** Say which AI tool you used, if any.
- **Run before pushing:**
  ```sh
  python3 scripts/check_notes.py
  ```
  It must pass with 0 errors, 0 `??` unresolved references, and 0 `Overfull \hbox` warnings.

## 4. License & `SOURCE.toml`

- **Approved licenses:** `CC-BY-4.0`, `CC-BY-3.0`, `CC-BY-SA-4.0`, `CC-BY-SA-3.0`, `CC-BY-NC-4.0`, `CC-BY-NC-3.0`, `CC-BY-NC-SA-4.0`, `CC-BY-NC-SA-3.0`, `CC0-1.0`, `Public-Domain`.
- **Compatibility:** You cannot remove `-NC` from a NonCommercial source, and ShareAlike (`-SA`) derivatives must keep the exact same license.
- **No source PDFs:** Only `notes/<topic>/note/build/*.pdf` may exist in the repo.

Add `notes/<topic>/SOURCE.toml` to every book folder:

```toml
kind = "condensed-textbook"
title = "Your Notes Title"
output_license = "CC-BY-NC-4.0"
summary_changes = "Intuition-first 2-column summary; proofs and exercises omitted."

[source]
title = "Original Textbook Title"
authors = ["Author Name"]
year = 2020
url = "https://example.org/book"
license = "CC-BY-NC-4.0"
license_url = "https://creativecommons.org/licenses/by-nc/4.0/"
```

For an original synthesis across multiple books, set `kind = "original-guide"` with `title`, `authors`, `output_license`, `summary_changes`, and `references` (list of strings).
