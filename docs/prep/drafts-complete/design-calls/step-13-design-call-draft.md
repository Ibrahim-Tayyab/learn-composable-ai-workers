# Step 13 Design-Call DRAFT — A Second Runtime
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-13-a-second-runtime/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: same worker, second runtime; run evidence on each runtime from here

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
What proves it is the same worker on the second runtime?

## Options weighed (draft)
- **Option A:** Same bricks/contracts/reference day; run evidence recorded per runtime
- **Option B:** Port and tweak behaviour to suit second runtime
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Identical contracts and reference day; differences recorded as runtime facts, not behaviour edits.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Behaviour tweaks per runtime — then comparison in step 14 compares two workers, not two runtimes.

## What would change my mind (draft)
Second runtime lacks a capability; record limitation honestly, do not fork behaviour silently.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
