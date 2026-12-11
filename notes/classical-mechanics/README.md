# Classical Mechanics

Planned condensed, intuition-first 2-column notes based on Douglas Cline's *Variational Principles in Classical Mechanics* (`CC-BY-NC-SA-4.0`), omitting formal proofs and exercises.

**Robotics AI Focus:** Calculus of variations, Euler-Lagrange equations, Hamiltonian mechanics, rigid-body dynamics, constraints, and stability & dynamical systems.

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

- **Original book:** Douglas Cline, *Variational Principles in Classical Mechanics* (2019) — <https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Variational_Principles_in_Classical_Mechanics_(Cline)>
- **License:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (NonCommercial, ShareAlike)
- **Changes planned:** Intuition-first 2-column summary in plain English; formal proofs and exercises omitted.
