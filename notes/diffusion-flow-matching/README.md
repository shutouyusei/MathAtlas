# Generative Modeling (Diffusion & Flow Matching)

Condensed, intuition-first 2-column notes based on Preetum Nakkiran, Arwen Bradley, Hattie Zhou, and Madhu Advani's *Step-by-Step Diffusion: An Elementary Tutorial* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Gaussian diffusion, denoising score matching, DDPM, DDIM, and flow matching from first principles.

## Status

- Complete initial AI draft across Motivation and Sections 1–5 (covering Nakkiran et al. Sections 1–5 and Appendix B; open for clarity fixes and theorem/hypothesis review).

## Structure

- [SOURCE.toml](SOURCE.toml) — source and `CC-BY-NC-SA-4.0` license metadata
- [note/main.tex](note/main.tex) — main 2-column LaTeX entry point
- [note/.latexmkrc](note/.latexmkrc) — LaTeX build configuration
- [note/section/](note/section/) — per-section `.tex` files (`motivation.tex`, `ch01-fundamentals-of-diffusion.tex` through `ch05-diffusion-in-practice.tex`)
- Compiled PDF output: `note/build/main.pdf`

## Build

```sh
cd note
latexmk -pdf -outdir=build main.tex
```

## Attribution & License

- **Original work:** Preetum Nakkiran, Arwen Bradley, Hattie Zhou, and Madhu Advani, *Step-by-Step Diffusion: An Elementary Tutorial* (2024) — <https://arxiv.org/abs/2406.08929>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes made:** Intuition-first 2-column summary in plain English keeping exact definitions, full theorem/claim hypotheses, worked examples, and failure modes; formal proofs and exercises omitted.
