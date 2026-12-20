"""Small diagnostic benchmark, not a study of agent or scientific efficacy."""
import json
import time
from test_collect_l4 import FAULTS, fixture, disposition, PUB, PRIV

def wait_fixture(mode):
    rows=fixture(False)
    runs=rows[8]["body"]
    if mode=="absent":
        runs["total_count"]=0; runs["workflow_runs"]=[]
    else:
        runs["workflow_runs"][0].update(status="in_progress",conclusion=None)
    # Keep initial read and second listing, then final refs, no terminal checks.
    from copy import deepcopy
    return rows[:9]+[deepcopy(rows[8])]+rows[-2:]

def cases():
    yield "closed consistent", "closed", "CONSISTENT_CLOSED", fixture()
    yield "stale after completed run", "pending", "RECONCILE", fixture(False)
    yield "request exists, no visible run", "pending", "WAIT_FOR_REMOTE", wait_fixture("absent")
    yield "request exists, active run", "pending", "WAIT_FOR_REMOTE", wait_fixture("active")
    for name,mutate in FAULTS.items():
        rows=fixture();mutate(rows)
        yield name,"closed","BLOCK",rows

def main():
    records=[];start=time.perf_counter()
    for name,declared,expected,rows in cases():
        actual=disposition(rows)
        # Deliberately minimal baseline, not a model or the actual old agent.
        baseline="CONSISTENT_CLOSED" if declared=="closed" else "REVIEW_BEFORE_DISPATCH"
        records.append(dict(case=name,expected=expected,guard=actual,state_only=baseline))
    expected_ok=sum(r["guard"]==r["expected"] for r in records)
    print(json.dumps({"n":len(records),"guard_exact":expected_ok,
        "baseline_exact":sum(r["state_only"]==r["expected"] for r in records),
        "guard_false_blocks":sum(r["guard"]=="BLOCK" and r["expected"]!="BLOCK" for r in records),
        "guard_missed_blocks":sum(r["guard"]!="BLOCK" and r["expected"]=="BLOCK" for r in records),
        "state_only_unnecessary_dispatch_reviews":sum(r["state_only"]=="REVIEW_BEFORE_DISPATCH" and r["expected"] in ("RECONCILE","WAIT_FOR_REMOTE") for r in records),
        "local_seconds":round(time.perf_counter()-start,4),"cases":records},indent=2))
    return 0 if expected_ok==len(records) else 1

if __name__=="__main__":raise SystemExit(main())
