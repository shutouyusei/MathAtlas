# Multivariable Calculus

Planned condensed, intuition-first 2-column notes based on Joel Feldman, Andrew Rechnitzer, and Elyse Yeager's *CLP-3 Multivariable Calculus* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** 3D vectors & geometry, partial derivatives, gradients, Jacobians, Taylor approximations, chain rule, and multiple integrals.

## Status

- Scaffolded — verified open-licensed source ready for full-book chapter drafting (see `.agents/skills/condense-textbook/SKILL.md`).

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-SA-4.0` license metadata
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration (`note/main.tex` will be added in the initial full-book draft PR)
- `note/section/` — directory for per-chapter `.tex` files

## Build

Once drafted:

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Joel Feldman, Andrew Rechnitzer, and Elyse Yeager, *CLP-3 Multivariable Calculus* (2024) — <https://personal.math.ubc.ca/~CLP/CLP3/>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
