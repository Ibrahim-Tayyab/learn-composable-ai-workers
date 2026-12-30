# Step 07 Design-Call DRAFT — Records Outside the Runtime
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-07-records-outside-the-runtime/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: KSoR/SSoR/DSoR door; no-other-door suite; stale-revision actions forbidden

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
Where do records live, and what is the only door to them?

## Options weighed (draft)
- **Option A:** Records behind one door (DSoR); no-other-door suite; stale revision = no action
- **Option B:** Let bricks query the database directly
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Single records door with revision checks; direct access blocked and tested.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Direct DB access — tenant wall and revision rules get bypassed brick by brick.

## What would change my mind (draft)
New record type; add it behind the door with revision semantics, never beside it.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
