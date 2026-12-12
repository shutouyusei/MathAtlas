# Probability & Statistics

Condensed, intuition-first 2-column notes based on Jeremy Orloff and Jonathan Bloom's *18.05 Introduction to Probability and Statistics (Reading Notes)* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Probability axioms, discrete & continuous distributions, expectation/covariance, Bayesian inference, conjugate priors, MLE/MAP, and hypothesis testing.

## Status

- Complete across Motivation and Chapters 1–8 (initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-SA-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point (includes `note/section/motivation.tex` and `ch01`–`ch08`)
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Jeremy Orloff and Jonathan Bloom, *18.05 Introduction to Probability and Statistics (Reading Notes)* (MIT OpenCourseWare, 2022) — <https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes made:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
