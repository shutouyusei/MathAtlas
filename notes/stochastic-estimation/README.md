# Stochastic Estimation

Condensed, intuition-first 2-column notes based on Roger R. Labbe Jr.'s *Kalman and Bayesian Filters in Python* (`CC-BY-4.0`), omitting Python code listings, formal derivations, and exercises.

**Robotics AI Focus:** Discrete Bayes filters, multivariate Gaussians, Kalman filters, EKF, UKF, particle filters, and smoothing. (Companion reference for Markov chains and discrete stochastic processes: MIT OCW 6.262 *Discrete Stochastic Processes*, `CC-BY-NC-SA-4.0`.)

## Status

- Complete across Motivation and Sections 1–10 (Book Chapters 1–14; initial full-book AI draft; open for theorem/hypothesis and clarity review)

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point (includes `note/section/motivation.tex` and `ch01`–`ch10`)
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original book:** Roger R. Labbe Jr., *Kalman and Bayesian Filters in Python* (2018) — <https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python>
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (book text; companion repository software is MIT licensed)
- **Changes made:** Intuition-first 2-column summary in plain English; Python code, formal proofs, and exercises omitted.
