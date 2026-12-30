# Step 06 Design-Call DRAFT — Tools and Skills That Travel
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-06-tools-and-skills/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: portable tools/skills; no runtime imports outside adapters

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
What makes a tool/skill portable?

## Options weighed (draft)
- **Option A:** Tools/skills with no runtime imports; adapters own runtime specifics
- **Option B:** Use runtime SDK features inside tools for speed
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Portable core, runtime only in adapters; import check enforces it.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
SDK-in-tool — tool dies on runtime move, the exact failure Part III tests.

## What would change my mind (draft)
A tool truly needs runtime feature; isolate it behind adapter interface with fallback.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
