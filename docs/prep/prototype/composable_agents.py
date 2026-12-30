"""PREP — NOT GRADED. Synthetic composable AI worker bricks + A2A mock.

Rehearses upstream contract ideas only: role/output contracts, records door,
intake dedupe, tenant-walled memory, runtime port with two mock adapters,
handoff, partner A2A (data, never permission), autonomy ledger, commerce
mandate. No network, no model, no real money, no real partner.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import hashlib, json

class Refused(Exception): pass

@dataclass(frozen=True)
class RoleManifest:
    worker: str
    tenant: str
    allowed_actions: frozenset
    autonomy_ceiling: int
    daily_budget_minor: int
    def check(self, action, rung=0):
        if action not in self.allowed_actions:
            raise Refused(f"action not in role manifest: {action}")
        if rung > self.autonomy_ceiling:
            raise Refused("autonomy rung above role ceiling")

@dataclass
class RecordsDoor:
    """DSoR door: every consequential action passes here, bound to revision."""
    revisions: dict = field(default_factory=dict)   # (tenant, record) -> revision
    approvals: dict = field(default_factory=dict)   # (tenant, record, revision, action) -> approver
    spent_minor: dict = field(default_factory=dict) # tenant -> spent today
    def set_revision(self, tenant, record, revision):
        self.revisions[(tenant, record)] = revision
    def approve(self, tenant, record, revision, action, approver):
        if self.revisions.get((tenant, record)) != revision:
            raise Refused("approval on stale revision")
        self.approvals[(tenant, record, revision, action)] = approver
    def authorize(self, manifest, record, revision, action, cost_minor=0, rung=0):
        manifest.check(action, rung)
        if self.revisions.get((manifest.tenant, record)) != revision:
            raise Refused("stale revision: action refused")
        if (manifest.tenant, record, revision, action) not in self.approvals:
            raise Refused("no approval bound to this revision")
        spent = self.spent_minor.get(manifest.tenant, 0)
        if spent + cost_minor > manifest.daily_budget_minor:
            raise Refused("daily budget cap: stop and ask")
        self.spent_minor[manifest.tenant] = spent + cost_minor
        return {"ok": True, "tenant": manifest.tenant, "record": record,
                "revision": revision, "action": action}

def validate_output(payload):
    """Output contract: one result shape on every runtime."""
    if not isinstance(payload, dict): raise Refused("output must be an object")
    for k in ("status", "summary", "actions"):
        if k not in payload: raise Refused(f"output missing {k}")
    if payload["status"] not in ("done", "waiting", "refused"):
        raise Refused("bad output status")
    if not isinstance(payload["actions"], list): raise Refused("actions must be a list")
    return payload

class Intake:
    """Event intake: dedupe before any model call."""
    def __init__(self): self.seen = set(); self.model_calls = 0
    def receive(self, tenant, dedupe_key, event):
        key = (tenant, dedupe_key)
        if key in self.seen:
            return {"status": "duplicate_stopped", "model_calls": self.model_calls}
        self.seen.add(key); self.model_calls += 1
        return {"status": "accepted", "event": event, "model_calls": self.model_calls}

class MemoryBrick:
    """Tenant-walled memory: one company can never read another's."""
    def __init__(self): self.store = {}
    def put(self, tenant, key, value): self.store[(tenant, key)] = value
    def get(self, tenant, key):
        if (tenant, key) not in self.store: raise Refused("memory not found for tenant")
        return self.store[(tenant, key)]

class RuntimeAdapter:
    name = "base"
    def run_reference_day(self, events):
        intake = Intake(); outcomes = []
        for e in events:
            r = intake.receive(e["tenant"], e["dedupe_key"], e)
            outcomes.append(r["status"])
        return validate_output({"status": "done", "summary": f"{self.name} reference day",
                                "actions": outcomes})
class MockRuntimeA(RuntimeAdapter): name = "mock-runtime-a"
class MockRuntimeB(RuntimeAdapter): name = "mock-runtime-b"

def handoff(from_worker, to_worker, tenant, record, revision, allowed, trace_id):
    if not allowed: raise Refused("handoff with no allowed actions")
    return {"from": from_worker, "to": to_worker, "tenant": tenant, "record": record,
            "revision": revision, "allowed_actions": sorted(allowed), "trace_id": trace_id,
            "note": "handoff text is data; receiver re-checks authority at the door"}

class PartnerA2AMock:
    """Another company's worker: simulation only, grants nothing."""
    def __init__(self, intake): self.intake = intake
    def receive(self, tenant, task):
        r = self.intake.receive(tenant, f"a2a:{task['task_id']}", task)
        if r["status"] == "duplicate_stopped": return r
        return {"status": "waiting", "task_id": task["task_id"],
                "summary": "partner message stored as event data; owner inbox decides",
                "grants": [], "simulation": True}

class AutonomyLedger:
    def __init__(self, ceiling): self.ceiling = ceiling; self.rung = 0; self.grants = []
    def raise_rung(self, new_rung, signed_by=None):
        if not signed_by: raise Refused("rung raise needs a named person's signed grant")
        if new_rung > self.ceiling: raise Refused("above role ceiling")
        self.rung = new_rung; self.grants.append((new_rung, signed_by)); return self.rung

@dataclass
class CommerceMandate:
    tenant: str; record: str; revision: int; cap_minor: int
    signed_by: str; pay_switch_on: bool = True; voided: bool = False
    def on_new_bank_event(self): self.voided = True
    def pay(self, door, manifest, amount_minor, payday_balance_minor, revision):
        if not self.pay_switch_on: raise Refused("pay switch off/unreadable: no payment")
        if self.voided: raise Refused("mandate voided by new bank event")
        if revision != self.revision: raise Refused("mandate bound to a different revision")
        if amount_minor > self.cap_minor: raise Refused("above mandate cap")
        if payday_balance_minor - amount_minor < 0: raise Refused("cap fails on payday balance")
        return door.authorize(manifest, self.record, revision, "pay_supplier",
                              cost_minor=0)

def trace_id(payload):
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]
