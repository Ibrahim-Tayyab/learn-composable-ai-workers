# Step 14 Defence Script DRAFT (≤5 min) — Prove It, Then Choose
> **DRAFT — Muse-assisted prep, not Mohammed Ibrahim Memon's words yet; rewrite in own words and fill every `[CARLO: ...]` before any graded use. No evidence or result is claimed here.**

> **Own-voice rule:** Mohammed Ibrahim Memon records himself — no voice clone, no Muse voice, do not read this DRAFT verbatim; fill every `[CARLO: ...]` first. No recording exists yet.

## Timed outline (5 min max — aim 4:30)
- 0:00-0:30 Who/what: name, step, what I built, synthetic data only.
- 0:30-1:30 It works: same reference day run on each runtime, one run per runtime
- 1:30-3:00 One duty/contract end-to-end: runtime/model port: how it wakes, where boundary is enforced -> compare.md results + idle cost -> pass^k high-risk
- 3:00-4:00 One rule that holds whichever model/runtime runs: nothing outside src/runtime imports runtime; nothing outside src/models calls a model — architecture check enforces both
- 4:00-4:30 My design call: runtime choice from compare.md evidence; why chosen runtime is not below baseline
- Last 30s: honest limits — what is unavailable/simulated, what I would change next.

## Script draft (rewrite in your own words)
"Assalamu alaikum — Mohammed Ibrahim Memon here. Step 14 is where I have to prove it first, then choose. [CARLO: show the real run on screen, name the duty/contract and synthetic tenant.] You can see [CARLO: real outcome + where run.md/trace proves it]. Tracing one duty from start to finish: [CARLO: record -> trigger -> dedupe -> model/runtime port -> draft/alert/action -> test/eval proving each part, pointing at each on screen]. One rule that holds whichever model/runtime runs is [CARLO: rule], and the check that enforces it is [CARLO: named test/suite, show it passing]. My design call was [CARLO: options, chosen, rejected + why, what would change your mind]. One thing Claude proposed that I changed, refused or fixed was [CARLO: real example]. What I cannot claim yet is this: [CARLO: what is simulated/unavailable/not yet proven]. That is the honest state of it — thank you for your time."

## Recording checklist
- [ ] Own voice; DND on; one window; no email/phone/secrets/cookies/sidebar chats visible; zoom readable
- [ ] Tabs pre-opened in order: run -> trace -> test/eval -> design-call row; synthetic data only
- [ ] Mic test 10s played back; full watch-back; length ≤5:00; upload so grader opens without sign-in; test link signed-out/private window
- [ ] Link pasted in step NOTES.md only after that test; pass/fail, one re-record allowed

## Likely board questions (rehearse answers from real work)
- Idle cost: recompute it. What does each runtime cost doing nothing?
- pass^k on high-risk: k, n, and what failure would flip your choice?
- Prove it is the same worker, not two workers tuned per runtime.
