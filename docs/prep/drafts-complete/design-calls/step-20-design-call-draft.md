# Step 20 Design-Call DRAFT — Hand It Over
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-20-hand-it-over/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: handover/ evidence pack + drills; stop suite; safety-invariant drills

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
Can someone else operate and stop this worker safely?

## Options weighed (draft)
- **Option A:** Handover pack + drills including stop suite and safety-invariant drills, run by receiver
- **Option B:** Docs-only handover, drills assumed
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Evidence pack plus practised drills; stop actually stops; invariants drilled, not just listed.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Docs-only — first real incident becomes the drill.

## What would change my mind (draft)
Drill fails; fix pack/worker and re-drill before handover sign-off.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
