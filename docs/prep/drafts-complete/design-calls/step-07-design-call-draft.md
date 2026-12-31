# Step 07 Design-Call DRAFT — Records Outside the Runtime
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-07-records-outside-the-runtime/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: KSoR/SSoR/DSoR door; no-other-door suite; stale-revision actions forbidden

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
Where do records live, and what is the only door to them?

## Options weighed (draft)
- **Option A:** Records behind one door (DSoR); no-other-door suite; stale revision = no action
- **Option B:** Let bricks query the database directly
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Single records door with revision checks; direct access blocked and tested.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Direct DB access — tenant wall and revision rules get bypassed brick by brick.

## What would change my mind (draft)
New record type; add it behind the door with revision semantics, never beside it.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
