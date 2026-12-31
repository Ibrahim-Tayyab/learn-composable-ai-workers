# Step 19 Design-Call DRAFT — Get Paid and Pay Through Agents
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

Upstream folder: `step-19-get-paid-and-pay-through-agents/` · Bootcamp: B6 Composable AI Workers (Part III) · Focus: test-mode only; mandate bound to exact revision, cap on payday balance, pay switch on/readable, settled invoice + supplier payment + reconciliation. DEFENCE 3

> Gate: the real design call goes in the step `NOTES.md` Decisions table in Mohammed Ibrahim Memon's words, committed before code; this DRAFT is not that commit.

## Design-call question (draft)
What must be true before any agent payment moves?

## Options weighed (draft)
- **Option A:** Test-mode only; owner-signed mandate bound to exact revision, cap vs payday balance, pay switch on+readable, duplicate/stale/new-event voids; reconciliation recorded
- **Option B:** Pay on invoice receipt if amount looks right
- [CARLO: add Option C if you see one, or delete an option you would never take and say why.]

## Draft recommendation for Mohammed Ibrahim Memon to approve/edit
Mandate+cap+switch+revision all checked in code; settled invoice + supplier payment reconciled; no live keys/money.
- Why (draft): it keeps the safety/honesty gates provable in tests and evidence, and it does not borrow authority the worker has not been granted.
- [CARLO: agree / disagree in your own words. If you choose differently, your reason is the design call — write it.]

## Rejected option and why (draft)
Looks-right payment — duplicate/stale/forged invoice becomes real loss in live mode.

## What would change my mind (draft)
Provider/test account changes; re-prove mandate/cap/switch in test mode before any payment evidence.

## Mohammed Ibrahim Memon decision (fill before code, real step)
- [ ] I approve the draft recommendation / [ ] I edited it / [ ] I chose another option
- My decision in my own words: [CARLO: 2-4 sentences]
- Date decided: ___  Committed before code? [ ] yes, commit SHA: ___
- One thing Claude proposed that I changed/refused/fixed: [CARLO: real example from this step]
