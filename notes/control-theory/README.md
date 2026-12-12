# Control Theory

Condensed, intuition-first 2-column notes based on Steven A. Frank's *Control Theory Tutorial: Basic Concepts Illustrated by Software Examples* (`CC-BY-4.0`), omitting Mathematica code listings and exercises.

**Robotics AI Focus:** Feedback loops, linear systems, stability, robustness, performance trade-offs, and optimal control fundamentals.

## Status

- Complete across Motivation and Sections 1–8 (Book Chapters 1–14; initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point (includes `note/section/motivation.tex` and `ch01`–`ch08`)
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Steven A. Frank, *Control Theory Tutorial: Basic Concepts Illustrated by Software Examples* (Springer Open, 2018) — <https://doi.org/10.1007/978-3-319-91707-8>
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (Attribution)
- **Changes made:** Intuition-first 2-column summary in plain English; software code listings and exercises omitted.
