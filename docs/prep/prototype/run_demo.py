"""PREP synthetic demo — not graded evidence."""
import json, pathlib
from composable_agents import *
sample = json.loads((pathlib.Path(__file__).parent/"sample/reference-day.json").read_text())
events = [dict(e, tenant=sample["tenant"]) for e in sample["events"]]
for adapter in (MockRuntimeA(), MockRuntimeB()):
    print(adapter.name, adapter.run_reference_day(events))
intake = Intake()
a2a = json.loads((pathlib.Path(__file__).parent/"sample/a2a-invoice.json").read_text())
print("A2A mock:", PartnerA2AMock(intake).receive(sample["tenant"], a2a))
print("PREP ONLY: synthetic simulation, no partner, payment, or graded run.")
