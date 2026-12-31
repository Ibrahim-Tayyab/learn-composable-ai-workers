# Step 12 Design-Call DRAFT — The Runtime and Model Ports
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-12-the-runtime-and-model-ports/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: ports + adapters; nothing outside src/runtime imports runtime, nothing outside src/models calls a model

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
Where are the two ports, and how is the boundary enforced?

## Options weighed (draft)
- **Option A:** Runtime port + model port with adapters; architecture check in CI enforces import rules
- **Option B:** Ports by convention, checked by eye
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Ports enforced by automated architecture check; adapters are the only importers/callers.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Convention-only ports — tangles return within a few steps.

## What would change my mind (draft)
New runtime/model; new adapter only, core untouched, check stays green.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
