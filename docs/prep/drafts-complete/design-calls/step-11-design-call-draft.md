# Step 11 Design-Call DRAFT — Evaluate the Evaluator
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-11-evaluate-the-evaluator/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: judge calibration, seeded faults, red-team, evals/floors.yaml gate

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
How do I know my judge/evals catch real faults?

## Options weighed (draft)
- **Option A:** Calibrate judge on seeded faults + red-team; floors.yaml gate enforced in CI
- **Option B:** Trust judge scores because they look reasonable
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Seeded-fault calibration with known answers; gate fails when floors fail.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Uncalibrated judge — green scores can hide broken safety.

## What would change my mind (draft)
Judge misses seeded fault; recalibrate/replace judge and re-run calibration before trusting scores.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
