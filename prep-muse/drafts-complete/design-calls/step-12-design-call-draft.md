# Step 12 Design-Call DRAFT — The Runtime and Model Ports
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-12-the-runtime-and-model-ports/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: ports + adapters; nothing outside src/runtime imports runtime, nothing outside src/models calls a model

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
Where are the two ports, and how is the boundary enforced?

## Options weighed (draft)
- **Option A:** Runtime port + model port with adapters; architecture check in CI enforces import rules
- **Option B:** Ports by convention, checked by eye
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Ports enforced by automated architecture check; adapters are the only importers/callers.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Convention-only ports — tangles return within a few steps.

## What would change my mind (draft)
New runtime/model; new adapter only, core untouched, check stays green.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
