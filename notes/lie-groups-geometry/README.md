# 3D Geometry & Lie Groups

Planned condensed, intuition-first 2-column notes based on Joan Solà, Jérémie Deray, and Dinesh Atchuthan's *A micro Lie theory for state estimation in robotics* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** $SO(3)$, $SE(3)$, Lie algebras, exponential/logarithm maps, adjoints, tangent-space derivatives, and perturbations and uncertainty on manifolds.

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

- **Original work:** Joan Solà, Jérémie Deray, and Dinesh Atchuthan, *A micro Lie theory for state estimation in robotics* (2018) — <https://arxiv.org/abs/1812.01537>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
