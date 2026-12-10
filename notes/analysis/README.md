# Analysis

Condensed, intuition-first 2-column notes based on Sheldon Axler's *Measure, Integration & Real Analysis* (`CC-BY-NC-4.0`), omitting formal proofs and exercises.

## Status

- Complete across Motivation and Chapters 1–12 (open for theorem/hypothesis review)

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

- **Original book:** Sheldon Axler, *Measure, Integration & Real Analysis* (Springer, 2020) — <https://doi.org/10.1007/978-3-030-33143-6>
- **License:** [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (NonCommercial)
- **Changes made:** Plain-English 2-column summary keeping definitions, full theorem hypotheses, and examples; formal proofs and exercises omitted.
