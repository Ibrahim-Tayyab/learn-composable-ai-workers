# Step 03 Design-Call DRAFT — The Observability Brick
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-03-the-observability-brick/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: traces/redaction on any runtime; safety + cross-company cases never a percentage

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
What does every run record, on any runtime, without leaking secrets?

## Options weighed (draft)
- **Option A:** One trace shape + redaction rules enforced in the brick, runtime-independent
- **Option B:** Let each runtime log its own way
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Single trace contract with redaction; safety cases pass/fail, never averaged.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Per-runtime logs — comparison and audit become impossible, secrets leak in one format.

## What would change my mind (draft)
New runtime added; it must emit the same trace shape before it runs duties.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
