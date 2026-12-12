# Multivariable Calculus

Condensed, intuition-first 2-column notes based on Joel Feldman, Andrew Rechnitzer, and Elyse Yeager's *CLP-3 Multivariable Calculus* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** 3D vectors & geometry, partial derivatives, gradients, Jacobians, Taylor approximations, chain rule, and multiple integrals.

## Status

- Complete across Motivation and Chapters 1–3 (initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-SA-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Joel Feldman, Andrew Rechnitzer, and Elyse Yeager, *CLP-3 Multivariable Calculus* (2024) — <https://personal.math.ubc.ca/~CLP/CLP3/>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes made:** Plain-English 2-column summary keeping definitions, full theorem hypotheses, and examples; formal proofs and exercises omitted.
