# Stochastic Estimation

Planned condensed, intuition-first 2-column notes based on Roger R. Labbe Jr.'s *Kalman and Bayesian Filters in Python* (`CC-BY-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Discrete Bayes filters, multivariate Gaussians, Kalman filters, EKF, UKF, particle filters, and smoothing. (Companion reference for Markov chains and discrete stochastic processes: MIT OCW 6.262 *Discrete Stochastic Processes*, `CC-BY-NC-SA-4.0`.)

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

- **Original book:** Roger R. Labbe Jr., *Kalman and Bayesian Filters in Python* (2018) — <https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python>
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (book text; companion repository software is MIT licensed)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
