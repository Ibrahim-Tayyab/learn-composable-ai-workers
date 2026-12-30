# Step 10 Design-Call DRAFT — The Memory Brick
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-10-the-memory-brick/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: memory with tenant walls; leak cases are safety-floor

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
What may memory remember, for whom, and what must it never cross?

## Options weighed (draft)
- **Option A:** Per-tenant memory with walls; leak cases are safety-floor pass/fail
- **Option B:** Shared memory pool with tenant tags
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Tenant-walled memory; cross-tenant recall is a safety failure, never a percentage.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Tagged shared pool — one missed tag leaks another company's memory.

## What would change my mind (draft)
Memory needs sharing; share only via explicit owner-approved export, never pool merge.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
