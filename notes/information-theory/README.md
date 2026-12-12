# Information Theory

Condensed, intuition-first 2-column notes based on James V. Stone's *Information Theory: A Tutorial Introduction* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Shannon entropy, differential entropy, maximum entropy distributions, mutual information, KL divergence, and source & noisy channel coding.

## Status

- Complete initial AI draft across Motivation and Sections 1–5 (covering Stone Sections 1–15; open for clarity fixes and theorem/hypothesis review).

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-SA-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- [note/section/](note/section/) — per-section `.tex` files (`motivation.tex`, `ch01-bits-and-entropy.tex` through `ch05-noisy-channel-gaussian-fourier.tex`)
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original work:** James V. Stone, *Information Theory: A Tutorial Introduction* (2018) — <https://arxiv.org/abs/1802.05968>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes made:** Intuition-first 2-column summary in plain English keeping exact definitions, full theorem hypotheses, worked examples, and failure modes; formal proofs and exercises omitted.
