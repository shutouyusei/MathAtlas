# 3D Geometry & Lie Groups

Condensed, intuition-first 2-column notes based on Joan Solà, Jérémie Deray, and Dinesh Atchuthan's *A micro Lie theory for state estimation in robotics* (`CC-BY-NC-SA-4.0`), omitting formal derivations and library code.

**Robotics AI Focus:** $SO(3)$, $SE(3)$, Lie algebras, exponential/logarithm maps, adjoints, tangent-space derivatives, and perturbations and uncertainty on manifolds.

## Status

- Complete across Motivation and Sections 1–5 (initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-SA-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point (includes `note/section/motivation.tex` and `ch01`–`ch05`)
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original work:** Joan Solà, Jérémie Deray, and Dinesh Atchuthan, *A micro Lie theory for state estimation in robotics* (`arXiv:1812.01537`, 2018 / v9 2021) — <https://arxiv.org/abs/1812.01537>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes made:** Intuition-first 2-column summary in plain English; formal derivations and library boilerplate omitted.
