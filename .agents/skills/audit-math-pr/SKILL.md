---
name: audit-math-pr
description: >-
  Use this skill when reviewing a MathAtlas PR, branch, or chapter draft to verify license
  compliance, theorem hypotheses, counterexamples, notation consistency, and LaTeX build quality.
---

# Audit Math PR Workflow

Perform a strict line-by-line audit to catch dropped theorem hypotheses, notation drift, and license mistakes.

## Steps

1. **Run the automated repository gate.**
   ```sh
   python3 scripts/check_notes.py
   ```
   Record any metadata, hygiene, PDF, or `Overfull \hbox` failures.

2. **Verify `SOURCE.toml` and licensing.**
   - Confirm `SOURCE.toml` points to a real open-licensed source URL (or multiple references for `original-guide`), preserves `-NC` / `-SA` terms, and has no source PDFs committed.

3. **Audit every theorem, lemma, proposition, and corollary.**
   - Check each statement against the cited source section/theorem number for silently dropped hypotheses (e.g., completeness, $\sigma$-finiteness, compactness, separability, boundedness, measurability, $\R$ vs. $\C$).
   - Verify every chapter stays concise and omits formal proofs and exercises.

4. **Check counterexamples and notation.**
   - Confirm each counterexample actually violates the stated hypothesis and supports the claim.
   - Confirm symbols match `tex/macros.sty` (`\R`, `\F`, `\E`, `\P`, etc.) and remain consistent across chapters.

5. **Deliver a crisp verdict.**
   - Output **`APPROVE`** or **`REQUEST CHANGES`**, listing every issue by exact `file:line` and explaining the missing hypothesis or fix needed.
