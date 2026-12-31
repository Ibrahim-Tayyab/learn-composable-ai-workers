# Run log — B6 Composable AI Workers prep prototype verification

> **PREP / SYNTHETIC VERIFICATION ONLY — NOT Mohammed Ibrahim Memon's graded run evidence.**
> Re-run by Muse on 2026-12-31 (Asia/Karachi, early morning PKT) against fork main at `7702d51` to confirm the
> preparation prototype in `docs/prep/` actually executes. All data is invented/
> synthetic. This log claims no bootcamp step done, no score, no defence and
> no submission readiness. Graded evidence for this bootcamp remains 0% until
> Mohammed Ibrahim Memon does the real steps himself.

Result summary: 14 unit tests plus demo: same reference day on mock-runtime-a and mock-runtime-b (accepted, duplicate_stopped, accepted), payment cap/revision/stale-revision/pay-switch-off/void-on-new-bank-event rails, A2A partner message stored as event data with no grants.

## Command

```text
cd docs/prep/prototype
python3 -m unittest discover -s tests -v
```

Exit status: 0

```text
test_a2a_grants_nothing (test_composable.TestBricks.test_a2a_grants_nothing) ... ok
test_autonomy_needs_signed_grant_and_ceiling (test_composable.TestBricks.test_autonomy_needs_signed_grant_and_ceiling) ... ok
test_budget_cap_stops (test_composable.TestBricks.test_budget_cap_stops) ... ok
test_dedupe_stops_before_model (test_composable.TestBricks.test_dedupe_stops_before_model) ... ok
test_door_requires_revision_bound_approval (test_composable.TestBricks.test_door_requires_revision_bound_approval) ... ok
test_handoff_is_data (test_composable.TestBricks.test_handoff_is_data) ... ok
test_memory_tenant_wall (test_composable.TestBricks.test_memory_tenant_wall) ... ok
test_output_contract (test_composable.TestBricks.test_output_contract) ... ok
test_payment_cap_and_revision (test_composable.TestBricks.test_payment_cap_and_revision) ... ok
test_payment_happy_path_test_mode_only (test_composable.TestBricks.test_payment_happy_path_test_mode_only) ... ok
test_payment_pay_switch_off_refused (test_composable.TestBricks.test_payment_pay_switch_off_refused) ... ok
test_payment_voided_by_new_bank_event (test_composable.TestBricks.test_payment_voided_by_new_bank_event) ... ok
test_runtime_swap_same_reference_day (test_composable.TestBricks.test_runtime_swap_same_reference_day) ... ok
test_stale_revision_refused (test_composable.TestBricks.test_stale_revision_refused) ... ok

----------------------------------------------------------------------
Ran 14 tests in 0.001s

OK
```

## Command

```text
cd docs/prep/prototype
python3 run_demo.py
```

Exit status: 0

```text
mock-runtime-a {'status': 'done', 'summary': 'mock-runtime-a reference day', 'actions': ['accepted', 'duplicate_stopped', 'accepted']}
mock-runtime-b {'status': 'done', 'summary': 'mock-runtime-b reference day', 'actions': ['accepted', 'duplicate_stopped', 'accepted']}
A2A mock: {'status': 'waiting', 'task_id': 'a2a-synthetic-001', 'summary': 'partner message stored as event data; owner inbox decides', 'grants': [], 'simulation': True}
PREP ONLY: synthetic simulation, no partner, payment, or graded run.
```
