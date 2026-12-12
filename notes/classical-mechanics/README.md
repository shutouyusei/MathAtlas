# Classical Mechanics

Condensed, intuition-first 2-column notes based on Douglas Cline's *Variational Principles in Classical Mechanics* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Calculus of variations, Euler-Lagrange equations, Hamiltonian mechanics, rigid-body dynamics, constraints, and stability & dynamical systems.

## Status

- Complete across Motivation and Sections 1–10 (Book Chapters 1–19; initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-SA-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point (includes `note/section/motivation.tex` and `ch01`–`ch10`)
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Douglas Cline, *Variational Principles in Classical Mechanics* (University of Rochester / Physics LibreTexts, 2019) — <https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Variational_Principles_in_Classical_Mechanics_(Cline)>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes made:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
