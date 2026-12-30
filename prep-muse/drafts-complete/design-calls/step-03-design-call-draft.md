# Step 03 Design-Call DRAFT — The Observability Brick
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-03-the-observability-brick/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: traces/redaction on any runtime; safety + cross-company cases never a percentage

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
What does every run record, on any runtime, without leaking secrets?

## Options weighed (draft)
- **Option A:** One trace shape + redaction rules enforced in the brick, runtime-independent
- **Option B:** Let each runtime log its own way
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Single trace contract with redaction; safety cases pass/fail, never averaged.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Per-runtime logs — comparison and audit become impossible, secrets leak in one format.

## What would change my mind (draft)
New runtime added; it must emit the same trace shape before it runs duties.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
