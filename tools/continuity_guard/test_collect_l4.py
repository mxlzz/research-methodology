"""Synthetic native-API contract tests; no private evidence or network."""
import base64
import copy
import gzip
import hashlib
import json
import unittest

from collect_l4 import (BANK,EVIDENCE,REQUEST,SCOPE,WORKFLOW,Replay,MissingRead,
                        collect,page_all,terminal)
from continuity_guard import Invalid,reconcile

PUB="example/canonical"; PRIV="example/private"
BASE="a"*40; ADMIT="b"*40; HEAD="c"*40; REQUEST_COMMIT="d"*40
RUN=123; JOB=456
BLOCK="synthetic-block"
ARMS=["C00","C01"]


def encoded(path,raw):
    if not isinstance(raw,bytes): raw=json.dumps(raw).encode()
    return {"path":path,"type":"file","size":len(raw),"encoding":"base64",
            "content":base64.b64encode(raw).decode(),
            "sha":hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()}


def ref_body(branch,rev):
    return {"ref":"refs/heads/"+branch,"object":{"type":"commit","sha":rev}}


def packed(p):
    digest=hashlib.sha256(json.dumps(p,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()).hexdigest()
    return base64.b64encode(gzip.compress(json.dumps({"payload":p,"digest":digest}).encode()))


def sample_payload(arm,rid):
    events=[{"seq":1,"kind":"start","payload":{"arm":arm,"block":BLOCK}},
            {"seq":2,"kind":"model_result","payload":{}},
            {"seq":3,"kind":"stop","payload":{"status":"final_opportunity_failed","pending":None}}]
    return {"case":rid,"run_id":str(RUN),"attempt":"1","test_only":False,
            "seq":3,"kind":"stop","events":events,
            "state":{"status":"final_opportunity_failed","pending":None,"calls":1}}


def fixture(closed=True):
    rows=[]
    def put(path,body):rows.append({"path":path,"body":copy.deepcopy(body)})
    def ref(repo,b,h):put(f"/repos/{repo}/git/ref/heads/{b}",ref_body(b,h))
    def file(repo,p,h,body):put(f"/repos/{repo}/contents/{p}?ref={h}",body)
    bank=encoded(BANK,{"blocks":[{"id":BLOCK,"order":ARMS}]})
    workflow=encoded(WORKFLOW,b"synthetic workflow")
    a={"status":"admitted_pending_single_dispatch","admitted":True,"preregistered":True,
       "scope":SCOPE,"request_path":REQUEST,"private_source_commit":BASE,
       "planned_positions":2,"source_blobs":{BANK:bank["sha"],WORKFLOW:workflow["sha"]}}
    admitted={"gate":{"id":"L4","status":"admitted_pre_registered_pending_dispatch"},
              "L4_admission":a}
    state=copy.deepcopy(admitted)
    if closed:
        state["gate"]["status"]="closed_inconclusive_no_promotion"
        state["current_task"]={"evidence":EVIDENCE};state["last_transaction"]={"evidence":EVIDENCE}
        state["L4_admission"].update(status="executed_closed_inconclusive_no_promotion",
            request_commit=REQUEST_COMMIT,run_id=RUN,campaign_job_id=JOB,
            results={"evidence":EVIDENCE,"actual_horizon_by_arm":{"C00":1,"C01":1},"confirmed_calls":2})
    state_head=HEAD if closed else ADMIT
    ref(PUB,"main",state_head)
    file(PUB,"STATE.json",state_head,encoded("STATE.json",state))
    ref(PRIV,"main",REQUEST_COMMIT)
    put(f"/repos/{PRIV}/commits/{REQUEST_COMMIT}",{"sha":REQUEST_COMMIT,"parents":[{"sha":BASE}],
        "files":[{"filename":REQUEST,"status":"added"}]})
    file(PRIV,REQUEST,REQUEST_COMMIT,encoded(REQUEST,{"request_id":"long-campaign-04",
        "scope":SCOPE,"private_base":BASE,"canonical_revision":ADMIT}))
    file(PUB,"STATE.json",ADMIT,encoded("STATE.json",admitted))
    file(PRIV,BANK,BASE,bank);file(PRIV,WORKFLOW,REQUEST_COMMIT,workflow)
    run_path=f"/repos/{PRIV}/actions/runs?head_sha={REQUEST_COMMIT}&per_page=100&page=1"
    run={"id":RUN,"head_sha":REQUEST_COMMIT,"event":"push","path":WORKFLOW,"head_branch":"main",
         "status":"completed","conclusion":"success","run_attempt":1}
    runs={"total_count":1,"workflow_runs":[run]};put(run_path,runs)
    put(f"/repos/{PRIV}/actions/runs/{RUN}/attempts/1/jobs?per_page=100&page=1",
        {"total_count":1,"jobs":[{"id":JOB,"name":"campaign","run_id":RUN,"head_sha":REQUEST_COMMIT,
         "status":"completed","conclusion":"success","steps":[{"name":n,"conclusion":"success"} for n in
               ("Execute only admitted request","Separate objective evaluation")]}]})
    custody=[]
    for i,arm in enumerate(ARMS):
        rid=hashlib.sha256(f"RM:L4:v1:{BLOCK}:{arm}".encode()).hexdigest()[:24]
        branch="rm-long-v4/"+rid; h=str(i+1)*40;custody.append((branch,h))
        ref(PRIV,branch,h);file(PRIV,"checkpoint.json.gz.b64",h,encoded("checkpoint.json.gz.b64",
                                       packed(sample_payload(arm,rid))))
    if closed:
        raw=" ".join([REQUEST_COMMIT,str(RUN),str(JOB),*(h for _,h in custody),"final_opportunity_failed"]).encode()
        file(PUB,EVIDENCE,HEAD,encoded(EVIDENCE,raw))
    put(run_path,runs)
    for b,h in custody:ref(PRIV,b,h)
    ref(PRIV,"main",REQUEST_COMMIT);ref(PUB,"main",state_head)
    return rows


def disposition(rows):
    try:
        return reconcile(collect(Replay(rows),PUB,PRIV))["decision"]
    except (Invalid,KeyError,ValueError,TypeError,MissingRead,IndexError):
        return "BLOCK"


# Fixed fault scenarios. Each mutates one native observation, not a guard flag.
FAULTS={
    "canonical moves": lambda r:r[-1]["body"]["object"].update(sha="e"*40),
    "private moves": lambda r:r[-2]["body"]["object"].update(sha="e"*40),
    "custody moves": lambda r:r[-3]["body"]["object"].update(sha="e"*40),
    "wrong commit parent": lambda r:r[3]["body"]["parents"][0].update(sha="e"*40),
    "request mixed with code": lambda r:r[3]["body"]["files"].append({"filename":"x","status":"modified"}),
    "blob tampering": lambda r:r[4]["body"].update(sha="e"*40),
    "bank tampering": lambda r:r[6]["body"].update(sha="e"*40),
    "wrong workflow": lambda r:r[8]["body"]["workflow_runs"][0].update(path="other"),
    "collection truncated": lambda r:r[8]["body"].update(total_count=2),
    "failed job": lambda r:r[9]["body"]["jobs"][0].update(conclusion="failure"),
    "skipped campaign": lambda r:r[9]["body"]["jobs"][0]["steps"][0].update(conclusion="skipped"),
    "job wrong run": lambda r:r[9]["body"]["jobs"][0].update(run_id=999),
    "checkpoint corrupted": lambda r:r[11]["body"].update(content="AAAA"),
    "read missing": lambda r:r.pop(),
    "evidence tampering": lambda r:r[14]["body"].update(sha="e"*40),
    "run listing changed": lambda r:r[15]["body"]["workflow_runs"][0].update(run_attempt=2),
}


class CollectorTests(unittest.TestCase):
    def test_valid_closure(self):self.assertEqual(disposition(fixture()),"CONSISTENT_CLOSED")
    def test_stale_state(self):self.assertEqual(disposition(fixture(False)),"RECONCILE")
    def test_native_faults(self):
        for label,mutate in FAULTS.items():
            with self.subTest(label=label):
                rows=fixture();mutate(rows);self.assertEqual(disposition(rows),"BLOCK")
    def test_checkpoint_semantic_faults(self):
        rid="synthetic"; p=sample_payload("C00",rid)
        for label,mutate in {
            "wrong arm":lambda x:x["events"][0]["payload"].update(arm="C01"),
            "wrong run":lambda x:x.update(run_id="999"),
            "retry":lambda x:x.update(attempt="2"),
            "fixture":lambda x:x.update(test_only=True),
            "gap":lambda x:x["events"][1].update(seq=8),
            "pending":lambda x:x["state"].update(pending={"call":2}),
            "wrong stop":lambda x:x["events"][-1]["payload"].update(status="other"),
            "wrong count":lambda x:x["state"].update(calls=2),
            "wrong block":lambda x:x["events"][0]["payload"].update(block="other"),
        }.items():
            with self.subTest(label=label):
                bad=copy.deepcopy(p);mutate(bad)
                with self.assertRaises(Invalid):terminal(packed(bad),BLOCK,"C00",rid,RUN,"1"*40)
    def test_pagination(self):
        rows=[{"path":f"/test?per_page=100&page={i}","body":{"total_count":101,"runs":
              [{"id":j} for j in range(100*(i-1),min(100*i,101))]}} for i in (1,2)]
        self.assertEqual(len(page_all(Replay(rows),"/test","runs")),101)
        rows[1]["body"]["runs"][0]["id"]=0
        with self.assertRaises(Invalid):page_all(Replay(rows),"/test","runs")
    def test_replay_missing_not_absence(self):
        with self.assertRaises(MissingRead):collect(Replay([]),PUB,PRIV)


if __name__=="__main__":unittest.main()
