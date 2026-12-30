# Step 16 Design-Call DRAFT — Workers That Work Together
> **DRAFT FOR CARLO APPROVE/EDIT — NOT CARLO'S WORDS YET.** Muse-assisted draft, 30 Dec 2026. Carlo must rewrite in his own words after doing the real step, fill every `[CARLO: ...]`, and delete this banner only then. No evidence, score, hour, partner, payment or result is claimed here.

Upstream folder: `step-16-workers-that-work-together/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: handoff contract between two workers; one linked trace in NOTES.md; handoff safety cases

> Gate reminder: the real design call goes in the step `NOTES.md` Decisions table, in Carlo's words, committed BEFORE the code that builds it. Changing mind later = new dated row, never rewrite the first. This draft is for Carlo to approve/edit/reject — it is not that commit.

## Design-call question (draft)
What does a handoff carry, and what authority does it grant?

## Options weighed (draft)
- **Option A:** Handoff carries task/tenant/revision/allowed actions/expiry/trace link; receiver re-checks authority at door; handoff text is data
- **Option B:** Handoff message itself grants permission to act
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Carlo approve/edit
Contract handoff with re-authorization at receiver; linked trace proves chain.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Message-as-permission — forged/altered handoff could grant authority.

## What would change my mind (draft)
New handoff type; contract + safety cases (expired, wrong tenant, stale revision) first.

## Carlo decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
