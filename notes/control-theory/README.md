# Control Theory

Planned condensed, intuition-first 2-column notes based on Steven A. Frank's *Control Theory Tutorial: Basic Concepts Illustrated by Software Examples* (`CC-BY-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Feedback loops, linear systems, stability, robustness, performance trade-offs, and optimal control fundamentals.

## Status

- Scaffolded — verified open-licensed source ready for full-book chapter drafting (see `.agents/skills/condense-textbook/SKILL.md`).

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-4.0` license metadata
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration (`note/main.tex` will be added in the initial full-book draft PR)
- `note/section/` — directory for per-chapter `.tex` files

## Build

Once drafted:

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Steven A. Frank, *Control Theory Tutorial: Basic Concepts Illustrated by Software Examples* (Springer Open, 2018) — <https://doi.org/10.1007/978-3-319-91707-8>
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
