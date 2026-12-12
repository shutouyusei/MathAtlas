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
- [Linear Algebra](notes/linear-algebra/README.md) — Summary of Sheldon Axler, _Linear Algebra Done Right (4th Edition)_ (`CC-BY-NC-4.0`, Chapters 1–9)
- [Multivariable Calculus](notes/multivariable-calculus/README.md) — Summary of Joel Feldman, Andrew Rechnitzer, and Elyse Yeager, _CLP-3 Multivariable Calculus_ (`CC-BY-NC-SA-4.0`, Chapters 1–3)
- [Probability & Statistics](notes/probability-statistics/README.md) — Summary of Jeremy Orloff and Jonathan Bloom, _18.05 Introduction to Probability and Statistics (Reading Notes)_ (`CC-BY-NC-SA-4.0`, Chapters 1–8)
- [Optimization](notes/optimization/README.md) — Summary of Mohamed M. Hammad and Mohamed M. Yahia, _Mathematics for Machine Learning and Data Science: Optimization with Mathematica Applications_ (`CC-BY-4.0`, Chapters 2–10)
- [3D Geometry & Lie Groups](notes/lie-groups-geometry/README.md) — Summary of Joan Solà, Jérémie Deray, and Dinesh Atchuthan, _A micro Lie theory for state estimation in robotics_ (`CC-BY-NC-SA-4.0`, Sections 1–5)
- [Classical Mechanics](notes/classical-mechanics/README.md) — Summary of Douglas Cline, _Variational Principles in Classical Mechanics_ (`CC-BY-NC-SA-4.0`, Chapters 1–19)
- [Control Theory](notes/control-theory/README.md) — Summary of Steven A. Frank, _Control Theory Tutorial: Basic Concepts Illustrated by Software Examples_ (`CC-BY-4.0`, Chapters 1–14)
- [Stochastic Estimation](notes/stochastic-estimation/README.md) — Summary of Roger R. Labbe Jr., _Kalman and Bayesian Filters in Python_ (`CC-BY-4.0`, Chapters 1–14)
- [Reinforcement Learning Theory](notes/reinforcement-learning/README.md) — Summary of Mathukumalli Vidyasagar, _A Tutorial Introduction to Reinforcement Learning_ (`CC-BY-4.0`, Sections 1–6)
- [Generative Modeling (Diffusion & Flow Matching)](notes/diffusion-flow-matching/README.md) — Summary of Preetum Nakkiran, Arwen Bradley, Hattie Zhou, and Madhu Advani, _Step-by-Step Diffusion: An Elementary Tutorial_ (`CC-BY-NC-SA-4.0`, Sections 1–5)
- [Information Theory](notes/information-theory/README.md) — Summary of James V. Stone, _Information Theory: A Tutorial Introduction_ (`CC-BY-NC-SA-4.0`, Sections 1–15)

## AI Skills & Tools

- [AGENTS.md](AGENTS.md) — Repository rules for AI coding and study assistants.
- `.agents/skills/` — Reusable workflows (`condense-textbook`, `audit-math-pr`, `study-tutor`).
- `scripts/` — [check_notes.py](scripts/check_notes.py) (PR/LaTeX/license gate), [extract_pdf.py](scripts/extract_pdf.py) (safe external PDF extraction), and [build_site.py](scripts/build_site.py) (GitHub Pages PDF reader).

## Contributing

- **Improve a book:** When a passage is hard to follow, open a small clarity-fix PR, or a **Hard to Understand** issue if you are still stuck.
- **Start a new book:** Open a **New Book Proposal** issue to check the source license. An AI then drafts every chapter in one PR (`.agents/skills/condense-textbook/SKILL.md`).
- Run `python3 scripts/check_notes.py` before every PR.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full rules and PR checklist.
