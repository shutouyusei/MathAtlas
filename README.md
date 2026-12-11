![MathAtlas: Future Study Method with AI](assets/study-workflow.png)

# MathAtlas

Compact maps of open math textbooks for applied researchers — [Read online (GitHub Pages)](https://shutouyusei.github.io/MathAtlas/).

## Idea

**Read the short map first → ask AI when you get stuck.**  
Standard textbooks are too long to scan quickly.
MathAtlas distills them into plain-English motivation, exact definitions, full theorem hypotheses, and examples—while dropping formal proofs and exercises.

**Got stuck? Make it clearer.**  
Every book starts as an AI draft and is never "finished".
When a passage is hard to follow, work out why and send a small PR that fixes it for the next reader.
Rewriting what confused you is itself the study method.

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

- **Improve a book:** When a passage is hard to follow, open a small clarity-fix PR, or a **Hard to Understand** issue if you are still stuck.
- **Start a new book:** Open a **New Book Proposal** issue to check the source license. An AI then drafts every chapter in one PR (`.agents/skills/condense-textbook/SKILL.md`).
- Run `python3 scripts/check_notes.py` before every PR.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full rules and PR checklist.
