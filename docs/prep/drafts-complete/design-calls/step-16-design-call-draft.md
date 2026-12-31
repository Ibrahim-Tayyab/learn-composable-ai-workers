# Step 16 Design-Call DRAFT — Workers That Work Together
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-16-workers-that-work-together/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: handoff contract between two workers; one linked trace in NOTES.md; handoff safety cases

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
What does a handoff carry, and what authority does it grant?

## Options weighed (draft)
- **Option A:** Handoff carries task/tenant/revision/allowed actions/expiry/trace link; receiver re-checks authority at door; handoff text is data
- **Option B:** Handoff message itself grants permission to act
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Contract handoff with re-authorization at receiver; linked trace proves chain.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Message-as-permission — forged/altered handoff could grant authority.

## What would change my mind (draft)
New handoff type; contract + safety cases (expired, wrong tenant, stale revision) first.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
