# Generative Modeling (Diffusion & Flow Matching)

Planned condensed, intuition-first 2-column notes based on Preetum Nakkiran, Arwen Bradley, Hattie Zhou, and Madhu Advani's *Step-by-Step Diffusion: An Elementary Tutorial* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Gaussian diffusion, denoising score matching, DDPM, DDIM, and flow matching from first principles.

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

- **Original work:** Preetum Nakkiran, Arwen Bradley, Hattie Zhou, and Madhu Advani, *Step-by-Step Diffusion: An Elementary Tutorial* (2024) — <https://arxiv.org/abs/2406.08929>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
