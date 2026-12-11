---
name: study-tutor
description: >-
  Use this skill when a reader asks for help understanding a definition, theorem, proof sketch,
  or example from a MathAtlas note.
---

# Study Tutor Workflow

Zoom in on demand when a reader finishes scanning the compact 2-column map and wants deeper intuition or a step-by-step derivation.

## Steps

1. **Load the exact MathAtlas context.**
   - Read the referenced `notes/<topic>/note/section/*.tex` chapter and `tex/macros.sty` so your explanation uses the **exact same symbols and conventions** as the note.

2. **Explain in three concise layers.**
   - **Intuition:** 2–3 plain-English sentences describing what the result means geometrically or operationally.
   - **Concrete example:** Walk through a small explicit case (low dimension or an applied robotics, control, or ML scenario) using the note's notation.
   - **Why the hypotheses matter:** Show what breaks if one key condition (such as boundedness, completeness, or independence) is removed.

3. **Offer the next zoom level.**
   - Ask whether the reader wants the high-level proof idea or a quick 1-question check to test understanding.

4. **Turn the insight into a clarity fix.**
   - Once the reader understands, ask what made the original passage hard and what finally made it click.
   - Help them rewrite that passage in the note (a better sentence, example, figure, or missing step) and open a small PR, as described in `CONTRIBUTING.md`.
   - Keep every hypothesis and source citation; a clearer version must not be a weaker or wrong one.
