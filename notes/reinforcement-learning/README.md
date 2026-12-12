# Reinforcement Learning Theory

Condensed, intuition-first 2-column notes based on Mathukumalli Vidyasagar's *A Tutorial Introduction to Reinforcement Learning* (`CC-BY-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Markov reward/decision processes, Bellman equations, dynamic programming, TD learning, Q-learning, and stochastic approximation & convergence theorems.

## Status

- Complete initial AI draft across Motivation and Sections 1–5 (covering Vidyasagar Sections 1–6; open for clarity fixes and theorem/hypothesis review).

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- [note/section/](note/section/) — per-section `.tex` files (`motivation.tex`, `ch01-markov-reward-processes.tex` through `ch05-rl-convergence-theorems.tex`)
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original work:** Mathukumalli Vidyasagar, *A Tutorial Introduction to Reinforcement Learning* (2023) — <https://arxiv.org/abs/2304.00803>
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Changes made:** Intuition-first 2-column summary in plain English keeping exact definitions, full theorem hypotheses, worked examples, and failure modes; formal proofs and exercises omitted.
