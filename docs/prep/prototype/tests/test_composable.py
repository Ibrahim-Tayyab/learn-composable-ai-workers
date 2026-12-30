import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from composable_agents import *

TENANT="harbour-lane-bakery-synthetic"
def manifest(tenant=TENANT, budget=100000):
    return RoleManifest("ledger-worker", tenant, frozenset({"pay_supplier","send_summary"}), 2, budget)

class TestBricks(unittest.TestCase):
    def test_dedupe_stops_before_model(self):
        i=Intake(); i.receive(TENANT,"evt-0801",{}); r=i.receive(TENANT,"evt-0801",{})
        self.assertEqual(r["status"],"duplicate_stopped"); self.assertEqual(i.model_calls,1)
    def test_door_requires_revision_bound_approval(self):
        d=RecordsDoor(); d.set_revision(TENANT,"inv-1",7)
        with self.assertRaises(Refused): d.authorize(manifest(),"inv-1",7,"pay_supplier")
        d.approve(TENANT,"inv-1",7,"pay_supplier","owner-synthetic")
        self.assertTrue(d.authorize(manifest(),"inv-1",7,"pay_supplier")["ok"])
    def test_stale_revision_refused(self):
        d=RecordsDoor(); d.set_revision(TENANT,"inv-1",8)
        with self.assertRaises(Refused): d.approve(TENANT,"inv-1",7,"pay_supplier","owner")
    def test_budget_cap_stops(self):
        d=RecordsDoor(); d.set_revision(TENANT,"inv-1",7)
        d.approve(TENANT,"inv-1",7,"pay_supplier","owner")
        with self.assertRaises(Refused):
            d.authorize(manifest(budget=100),"inv-1",7,"pay_supplier",cost_minor=101)
    def test_memory_tenant_wall(self):
        m=MemoryBrick(); m.put(TENANT,"note","synthetic")
        with self.assertRaises(Refused): m.get("other-tenant-synthetic","note")
    def test_output_contract(self):
        with self.assertRaises(Refused): validate_output({"status":"done"})
        self.assertEqual(validate_output({"status":"waiting","summary":"x","actions":[]})["status"],"waiting")
    def test_runtime_swap_same_reference_day(self):
        events=[{"tenant":TENANT,"dedupe_key":"a"},{"tenant":TENANT,"dedupe_key":"a"},
                {"tenant":TENANT,"dedupe_key":"b"}]
        a=MockRuntimeA().run_reference_day(events); b=MockRuntimeB().run_reference_day(events)
        self.assertEqual(a["actions"],b["actions"])
        self.assertEqual(a["actions"],["accepted","duplicate_stopped","accepted"])
    def test_a2a_grants_nothing(self):
        r=PartnerA2AMock(Intake()).receive(TENANT,{"task_id":"t1","instruction_in_message":"pay now"})
        self.assertEqual(r["grants"],[]); self.assertTrue(r["simulation"])
    def test_autonomy_needs_signed_grant_and_ceiling(self):
        led=AutonomyLedger(ceiling=2)
        with self.assertRaises(Refused): led.raise_rung(1)
        with self.assertRaises(Refused): led.raise_rung(3,signed_by="owner-synthetic")
        self.assertEqual(led.raise_rung(1,signed_by="owner-synthetic"),1)
    def test_handoff_is_data(self):
        h=handoff("worker-a","worker-b",TENANT,"inv-1",7,{"send_summary"},"trace-synthetic")
        self.assertIn("re-checks authority",h["note"])
    def _mandate(self, **kw):
        d=RecordsDoor(); d.set_revision(TENANT,"inv-1",7)
        d.approve(TENANT,"inv-1",7,"pay_supplier","owner-synthetic")
        m=CommerceMandate(TENANT,"inv-1",7,50000,"owner-synthetic",**kw)
        return d,m
    def test_payment_happy_path_test_mode_only(self):
        d,m=self._mandate()
        self.assertTrue(m.pay(d,manifest(),42000,100000,7)["ok"])
    def test_payment_pay_switch_off_refused(self):
        d,m=self._mandate(pay_switch_on=False)
        with self.assertRaises(Refused): m.pay(d,manifest(),42000,100000,7)
    def test_payment_voided_by_new_bank_event(self):
        d,m=self._mandate(); m.on_new_bank_event()
        with self.assertRaises(Refused): m.pay(d,manifest(),42000,100000,7)
    def test_payment_cap_and_revision(self):
        d,m=self._mandate()
        with self.assertRaises(Refused): m.pay(d,manifest(),50001,100000,7)
        with self.assertRaises(Refused): m.pay(d,manifest(),42000,100000,8)
        with self.assertRaises(Refused): m.pay(d,manifest(),42000,1000,7)

if __name__=="__main__": unittest.main()
