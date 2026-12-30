# Step 02 Design-Call DRAFT — The Eval Contract
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-02-the-eval-contract/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: golden set from reference + quiet days, regression gate, holdout outside agent repo (CI only), pass rule + floors

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
What must never regress, and who holds the holdout?

## Options weighed (draft)
- **Option A:** Golden set + floors as gate; holdout outside agent repo, fetched only by CI
- **Option B:** Keep holdout in repo for convenience
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Holdout outside repo; floors never percentages for safety/cross-company cases.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
In-repo holdout — agent can tune to it and the gate becomes theatre.

## What would change my mind (draft)
A golden case is wrong; version it with reason and re-freeze before scoring.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
