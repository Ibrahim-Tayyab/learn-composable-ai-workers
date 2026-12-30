# Bootcamp 6 — Composable AI Workers: prep package

> **PREP — NOT GRADED.** Synthetic prototype and rehearsal material only. No fabricated evidence, partner, defence, score, run, or payment. Carlo's own work, decisions, second person, partner exchange, and own-voice defences are still required for graded steps.

- Official upstream: https://github.com/panaversity/learn-composable-ai-workers
- Carlo fork: https://github.com/Ibrahim-Tayyab/learn-composable-ai-workers
- Scope checked Dec 30, 2026: steps 00–22. Part III of the AI-Native Founders Academy, for graduates of Part II (Ambient AI Workers). Prepares for PCSF-P.
- Submission form upstream: link will be added before first cohort (per SUBMITTING.md at check time). No deadline invented here.
- Grading upstream summary: steps mostly /10, pass 7 plus gates; step 15 /20 pass 14; step 22 pass/fail; defences at steps 9, 14, 19 pass/fail. Verify against upstream before submitting.

## What is in this prep folder
- `CARLO-INPUTS.md` — decisions and real-world inputs only Carlo / a second person / a partner can supply.
- `PREREQ-AMBIENT-PARTII.md` — Part II step-19 prerequisite gate.
- `STEP-CHECKLISTS.md` — steps 00–22 checklists mapped to upstream folders.
- `DEFENCE-OUTLINES.md` — rehearsal outlines for defences 9 / 14 / 19 (not scripts, not recordings).
- `PARTNER-A2A-PAYMENTS-PLAN.md` — second-person assembly, A2A partner, autonomy and payments plan with safety rails.
- `prototype/` — synthetic composable-agents + A2A mock in Python with passing unit tests.
- `docs/ARCHITECTURE.md`, `assets/bricks.svg`, `prototype/sample/` — diagram and synthetic sample data.

## How to use (graded route, later)
1. Finish / verify Ambient Part II through its step 19 (`step-19-done` in Carlo's Part II fork) — step 01 here copies that worker.
2. Clone Carlo's fork, sync from upstream before each step, work in each step folder, keep `NOTES.md` / `PROMPTS.md`, tag `step-NN-done` only when real evidence is committed.
3. Use this prep only to rehearse contracts and safety rules. Do not copy synthetic sample output into graded `run.md` / eval reports as if it were a real run.

## Prototype quick run
```bash
cd prototype
python3 run_demo.py
python3 -m unittest discover -s tests -v
```
