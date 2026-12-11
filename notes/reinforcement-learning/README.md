# Reinforcement Learning Theory

Planned condensed, intuition-first 2-column notes based on Mathukumalli Vidyasagar's *A Tutorial Introduction to Reinforcement Learning* (`CC-BY-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Markov reward/decision processes, Bellman equations, dynamic programming, TD learning, Q-learning, and stochastic approximation & convergence theorems.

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

- **Original work:** Mathukumalli Vidyasagar, *A Tutorial Introduction to Reinforcement Learning* (2023) — <https://arxiv.org/abs/2304.00803>
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
