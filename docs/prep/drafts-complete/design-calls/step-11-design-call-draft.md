# Step 11 Design-Call DRAFT — Evaluate the Evaluator
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-11-evaluate-the-evaluator/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: judge calibration, seeded faults, red-team, evals/floors.yaml gate

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
How do I know my judge/evals catch real faults?

## Options weighed (draft)
- **Option A:** Calibrate judge on seeded faults + red-team; floors.yaml gate enforced in CI
- **Option B:** Trust judge scores because they look reasonable
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Seeded-fault calibration with known answers; gate fails when floors fail.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Uncalibrated judge — green scores can hide broken safety.

## What would change my mind (draft)
Judge misses seeded fault; recalibrate/replace judge and re-run calibration before trusting scores.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
