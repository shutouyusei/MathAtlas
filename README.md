![MathAtlas: Future Study Method with AI](assets/study-workflow.png)

# MathAtlas

Compact maps of open math textbooks for applied researchers — [Read online (GitHub Pages)](https://shutouyusei.github.io/MathAtlas/).

## Idea

**Read the short map first → ask AI when you get stuck.**  
Standard textbooks are too long to scan quickly.
MathAtlas distills them into plain-English motivation, exact definitions, full theorem hypotheses, and examples—while dropping formal proofs and exercises.

## License Policy

- **Allowed:** Open-licensed textbooks (`CC-BY-*`, `CC-BY-SA-*`, `CC-BY-NC-*`, `CC-BY-NC-SA-*`, `CC0-1.0`, `Public-Domain`) or original multi-source guides.
- **Forbidden:** Condensing copyrighted, all-rights-reserved textbooks or committing source PDFs.

## Notes

- [Analysis](notes/analysis/README.md) — Summary of Sheldon Axler, _Measure, Integration & Real Analysis_ (`CC-BY-NC-4.0`, Chapters 1–12)

## AI Skills & Tools

- [AGENTS.md](AGENTS.md) — Repository rules for AI coding and study assistants.
- `.agents/skills/` — Reusable workflows (`condense-textbook`, `audit-math-pr`, `study-tutor`).
- `scripts/` — [check_notes.py](scripts/check_notes.py) (PR/LaTeX/license gate), [extract_pdf.py](scripts/extract_pdf.py) (safe external PDF extraction), and [build_site.py](scripts/build_site.py) (GitHub Pages PDF reader).

## Contributing

1. Open a **New Book Proposal** issue to verify the source license before starting.
2. Add `notes/<topic>/SOURCE.toml` and `notes/<topic>/note/` (2-column LaTeX using `tex/macros.sty`).
3. Run `python3 scripts/check_notes.py` and open a small PR (one chapter per PR).

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full rules and PR checklist.
