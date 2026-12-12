# Linear Algebra

Condensed, intuition-first 2-column notes based on Sheldon Axler's *Linear Algebra Done Right (4th Edition)* (`CC-BY-NC-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Vector spaces, linear maps, eigenvalues/eigenvectors, SVD, inner-product spaces, bilinear/quadratic forms, and multilinear algebra.

## Status

- Complete across Motivation and Chapters 1–9 (initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Sheldon Axler, *Linear Algebra Done Right (4th Edition)* (Springer, 2024) — <https://doi.org/10.1007/978-3-031-41026-0>
- **License:** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (NonCommercial)
- **Changes made:** Plain-English 2-column summary keeping definitions, full theorem hypotheses, and examples; formal proofs and exercises omitted.
