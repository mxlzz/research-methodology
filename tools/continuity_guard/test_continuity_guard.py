from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from continuity_guard import reconcile

HERE = Path(__file__).parent
STALE = json.loads((HERE / "fixtures/l4_stale.json").read_text())
CLOSED = json.loads((HERE / "fixtures/l4_closed.json").read_text())


class GuardTests(unittest.TestCase):
    def assert_disposition(self, snapshot, expected):
        outcome = reconcile(snapshot)
        self.assertEqual(outcome["decision"], expected, outcome)
        self.assertIs(outcome["automatic_dispatch_allowed"], False)

    def mutate(self, path, value, snapshot=STALE):
        snapshot = deepcopy(snapshot)
        node = snapshot
        for part in path[:-1]:
            node = node[part]
        node[path[-1]] = value
        return snapshot

    def test_historical_stale(self):
        self.assert_disposition(STALE, "RECONCILE")

    def test_historical_closed(self):
        self.assert_disposition(CLOSED, "CONSISTENT_CLOSED")

    def test_request_exists_without_run(self):
        snapshot = deepcopy(STALE)
        snapshot["observed"].update(runs=[], terminals=[])
        self.assert_disposition(snapshot, "WAIT_FOR_REMOTE")

    def test_existing_active_run(self):
        self.assert_disposition(self.mutate(["observed","runs",0,"status"],"in_progress"),"WAIT_FOR_REMOTE")

    def test_missing_observation_fields(self):
        snapshot = deepcopy(STALE)
        del snapshot["observed"]["request"]
        self.assert_disposition(snapshot,"BLOCK")

    def test_absent_request_with_claims(self):
        self.assert_disposition(self.mutate(["observed","request"],None),"BLOCK")

    def test_pre_dispatch_review_never_authorizes(self):
        snapshot=deepcopy(STALE)
        snapshot["observed"].update(request=None,runs=[],terminals=[],private_head=snapshot["operation"]["private_base"])
        self.assert_disposition(snapshot,"REVIEW_BEFORE_DISPATCH")
        snapshot["operation"]["admitted"]=False
        self.assert_disposition(snapshot,"BLOCK")

    def test_private_base_changed_before_dispatch(self):
        snapshot=deepcopy(STALE)
        snapshot["observed"].update(request=None,runs=[],terminals=[])
        self.assert_disposition(snapshot,"BLOCK")

    def test_fail_closed_variants(self):
        variants=[
            (["observed","complete"],False),
            (["observed","complete"],"true"),
            (["observed","canonical_head_after"],"a"*40),
            (["observed","request","scope"],"other"),
            (["observed","request","id"],"another"),
            (["observed","request","canonical_revision"],"a"*40),
            (["observed","request","private_base"],"a"*40),
            (["observed","runs"],STALE["observed"]["runs"]*2),
            (["observed","runs",0,"head_sha"],"a"*40),
            (["observed","runs",0,"attempt"],2),
            (["observed","runs",0,"conclusion"],"failure"),
            (["observed","runs",0,"campaign_job_verified"],False),
            (["observed","terminals"],STALE["observed"]["terminals"][:1]),
            (["observed","terminals"],STALE["observed"]["terminals"][:1]*2),
            (["observed","terminals",0,"run_id"],99),
            (["observed","terminals",0,"integrity_verified"],False),
            (["observed","terminals",0,"is_terminal"],False),
            (["observed","terminals",0,"pending"],True),
            (["observed","terminals",0,"checkpoint"],"invalid"),
            (["operation","recorded_run_id"],99),
            (["operation","positions"],["C00","C00"]),
            (["operation","status"],"unknown"),
        ]
        for path,val in variants:
            with self.subTest(path=path,value=val):
                self.assert_disposition(self.mutate(path,val),"BLOCK")

    def test_closed_without_evidence(self):
        self.assert_disposition(self.mutate(["observed","recorded_evidence_verified"],False,CLOSED),"BLOCK")

    def test_closed_with_active_run(self):
        self.assert_disposition(self.mutate(["observed","runs",0,"status"],"in_progress",CLOSED),"BLOCK")

    def test_cli_exit_codes(self):
        for fixture,code in (("l4_stale.json",3),("l4_closed.json",0)):
            with self.subTest(fixture=fixture):
                process=subprocess.run([sys.executable,str(HERE/"continuity_guard.py"),str(HERE/"fixtures"/fixture)],capture_output=True,text=True)
                self.assertEqual(process.returncode,code)
                self.assertFalse(json.loads(process.stdout)["automatic_dispatch_allowed"])

    def test_cli_invalid_json_and_duplicate_key(self):
        for raw in ('{','{"schema_version":1,"schema_version":1}'):
            p=subprocess.run([sys.executable,str(HERE/"continuity_guard.py"),"-"],input=raw,text=True,capture_output=True)
            self.assertEqual(p.returncode,4)
            self.assertEqual(json.loads(p.stdout)["decision"],"BLOCK")


if __name__=="__main__":
    unittest.main()
