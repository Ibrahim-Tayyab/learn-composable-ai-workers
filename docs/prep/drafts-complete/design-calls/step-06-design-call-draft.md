# Step 06 Design-Call DRAFT — Tools and Skills That Travel
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-06-tools-and-skills/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: portable tools/skills; no runtime imports outside adapters

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
What makes a tool/skill portable?

## Options weighed (draft)
- **Option A:** Tools/skills with no runtime imports; adapters own runtime specifics
- **Option B:** Use runtime SDK features inside tools for speed
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Portable core, runtime only in adapters; import check enforces it.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
SDK-in-tool — tool dies on runtime move, the exact failure Part III tests.

## What would change my mind (draft)
A tool truly needs runtime feature; isolate it behind adapter interface with fallback.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
