# Information Theory

Planned condensed, intuition-first 2-column notes based on James V. Stone's *Information Theory: A Tutorial Introduction* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Shannon entropy, differential entropy, maximum entropy distributions, mutual information, KL divergence, and source & noisy channel coding.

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

- **Original work:** James V. Stone, *Information Theory: A Tutorial Introduction* (2018) — <https://arxiv.org/abs/1802.05968>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
