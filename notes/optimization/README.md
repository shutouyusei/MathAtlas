# Optimization

Condensed, intuition-first 2-column notes based on Mohamed M. Hammad and Mohamed M. Yahia's *Mathematics for Machine Learning and Data Science: Optimization with Mathematica Applications* (`CC-BY-4.0`), omitting Chapter 1 (Mathematica notebooks), Mathematica built-in function code sections, formal proofs, and exercises.

**Robotics AI Focus:** Matrix calculus, quadratic forms, convex sets and functions, subgradients, 1D and multivariable unconstrained optimization, direct-search and quasi-Newton methods (CG, DFP, BFGS), and KKT constrained optimization.

## Status

- Complete across Motivation and Sections 1–9 (Book Chapters 2–10; initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point (includes `note/section/motivation.tex` and `ch01`–`ch09`)
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Mohamed M. Hammad and Mohamed M. Yahia, *Mathematics for Machine Learning and Data Science: Optimization with Mathematica Applications* (`arXiv:2302.05964`, 2023) — <https://arxiv.org/abs/2302.05964>
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (Attribution)
- **Changes made:** Intuition-first 2-column summary in plain English of Chapters 2–10; Mathematica tutorials/code, formal proofs, and exercises omitted.
