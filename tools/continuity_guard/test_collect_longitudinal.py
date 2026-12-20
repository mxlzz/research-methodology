"""Synthetic composed provenance + native custody cases, including phase races."""
import copy
import base64
import hashlib
import json
import unittest
from collect_l4 import Replay, MissingRead
from continuity_guard import Invalid
from collect_longitudinal import collect
from test_collect_request import (fixture, row,PUB,PRIV,BASE,ADMIT,HEAD,REQ,LATER,
                                  PATH,P,RUN,TREE)
from test_collect_l4 import encoded, packed, ref_body, sample_payload


def read_json(blob):
    return json.loads(base64.b64decode(blob["content"]))


def native(mode="closed"):
    rows=fixture(mode)
    bankpath="technical-fixtures/long-v3/bank.json"
    block="synthetic-block"
    bank=encoded(bankpath,{"blocks":[{"id":block,"order":["C00","C01"]}]})
    state_row=rows[1];orig=next(x for x in rows[2:] if "/contents/STATE.json?" in x["path"])
    for r in (state_row,orig):
        j=read_json(r["body"]);a=j["L3_admission"]
        a["source_blobs"][bankpath]=bank["sha"]
        if r is state_row and mode=="closed":
            a["results"]={"calls":2,"evidence":"evidence/L3/example.md"}
        r["body"]=encoded("STATE.json",j)
    row(rows,"/git/trees/"+TREE)["tree"].append({"path":bankpath,"type":"blob","mode":"100644","sha":bank["sha"]})
    canonical=HEAD if mode=="closed" else ADMIT
    def add(path,body):rows.append({"path":path,"body":copy.deepcopy(body)})
    def ref(repo,b,rev):add(f"/repos/{repo}/git/ref/heads/{b}",ref_body(b,rev))
    def f(repo,path,rev,body):add(f"/repos/{repo}/contents/{path}?ref={rev}",body)
    ref(PUB,"main",canonical);ref(PRIV,"main",LATER)
    add(state_row["path"],state_row["body"])
    request=next(x for x in rows if "/contents/"+PATH in x["path"])
    add(request["path"],request["body"]);f(PRIV,bankpath,BASE,bank)
    runrow=next(x for x in rows if "?head_sha=" in x["path"])
    jobrow=next(x for x in rows if "/attempts/1/jobs" in x["path"])
    add(runrow["path"],runrow["body"]);add(jobrow["path"],jobrow["body"])
    refs=[]
    for i,arm in enumerate(("C00","C01"),1):
        rid=hashlib.sha256(f"RM:L3:v1:{block}:{arm}".encode()).hexdigest()[:24]
        b=f"rm-long-v3/{rid}";h=str(i+5)*40;refs.append((b,h))
        payload=sample_payload(arm,rid);payload["run_id"]=str(RUN)
        ref(PRIV,b,h);f(PRIV,"checkpoint.json.gz.b64",h,
                        encoded("checkpoint.json.gz.b64",packed(payload)))
    if mode=="closed":
        raw=" ".join([REQ,str(RUN),"20",*(h for _,h in refs),"final_opportunity_failed"]).encode()
        f(PUB,"evidence/L3/example.md",canonical,encoded("evidence/L3/example.md",raw))
    add(runrow["path"],runrow["body"])
    for b,h in refs:ref(PRIV,b,h)
    ref(PUB,"main",canonical);ref(PRIV,"main",LATER)
    return rows


class LongitudinalTests(unittest.TestCase):
    def test_complete_closed(self):
        a=collect(Replay(native()),PUB,PRIV,"L3")
        self.assertEqual(a["decision"],"CONSISTENT_CLOSED")
        self.assertEqual(a["confirmed_calls"],2)
        self.assertFalse(a["automatic_dispatch_allowed"])

    def test_completed_but_pending(self):
        a=collect(Replay(native("completed")),PUB,PRIV,"L3")
        self.assertEqual(a["decision"],"RECONCILE")
        self.assertFalse(a["automatic_dispatch_allowed"])

    def test_phase_race(self):
        rows=native();rows[17]["body"]["object"]["sha"]=ADMIT
        with self.assertRaises(Invalid):collect(Replay(rows),PUB,PRIV,"L3")

    def test_terminal_faults(self):
        for label,mutate in {
            "custody changed":lambda rows:rows[-3]["body"]["object"].update(sha=REQ),
            "evidence missing anchors":lambda rows:next(r for r in rows if "/contents/evidence/L3/" in r["path"]).update(body=encoded("evidence/L3/example.md",b"wrong")),
            "run retried mid read":lambda rows:row(rows,"?head_sha=",2)["workflow_runs"][0].update(run_attempt=2),
            "checkpoint missing":lambda rows:rows.pop(next(i for i,r in enumerate(rows) if "/contents/checkpoint.json" in r["path"])),
        }.items():
            with self.subTest(label=label):
                rows=native();mutate(rows)
                with self.assertRaises((Invalid,MissingRead)):collect(Replay(rows),PUB,PRIV,"L3")


if __name__=="__main__":unittest.main()
