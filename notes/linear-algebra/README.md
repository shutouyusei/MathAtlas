# Linear Algebra

Planned condensed, intuition-first 2-column notes based on Sheldon Axler's *Linear Algebra Done Right (4th Edition)* (`CC-BY-NC-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Vector spaces, linear maps, eigenvalues/eigenvectors, SVD, inner-product spaces, bilinear/quadratic forms, and multilinear algebra.

## Status

- Scaffolded — verified open-licensed source ready for full-book chapter drafting (see `.agents/skills/condense-textbook/SKILL.md`).

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-4.0` license metadata
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration (`note/main.tex` will be added in the initial full-book draft PR)
- `note/section/` — directory for per-chapter `.tex` files

## Build

Once drafted:

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Sheldon Axler, *Linear Algebra Done Right (4th Edition)* (Springer, 2024) — <https://doi.org/10.1007/978-3-031-41026-0>
- **License:** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (NonCommercial)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
