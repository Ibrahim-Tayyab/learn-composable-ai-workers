# Step 05 Design-Call DRAFT — The Output Contract
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-05-the-output-contract/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: one result shape every runtime; bad-output safety cases

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
What shape must every result take, whoever produced it?

## Options weighed (draft)
- **Option A:** One output contract validated at the boundary; bad output is a safety case
- **Option B:** Accept each runtime's native output shape
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Single result shape; invalid output rejected/quarantined, never acted on.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Native shapes — downstream bricks need per-runtime branches and bad output slips through.

## What would change my mind (draft)
New result type needed; extend contract with version + bad-output cases first.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
