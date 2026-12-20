"""Bounded read-only GitHub collector for the *historical L4 contract*.

No dispatch, writes, model calls, or general-purpose interpretation of STATE.
Use an independently authorized gh session, or an ordered local replay of API
responses. Replay is not a fresh read. Only the redacted disposition is printed.
"""
from __future__ import annotations
import argparse
import base64
import gzip
import hashlib
import io
import json
import subprocess
import sys

from continuity_guard import EXIT, Invalid, need, result, reconcile, sha, _unique_pairs, _invalid_constant

MAX_BYTES = 16 * 1024 * 1024
WORKFLOW = ".github/workflows/long-reference-investigation.yml"
REQUEST = ".rm-requests/long-campaign-04.json"
BANK = "technical-fixtures/long-v4/bank.json"
EVIDENCE = "evidence/L4/reference-investigation-result-02.md"
SCOPE = "L4_v1_2_assignments"


def strict(raw):
    return json.loads(raw, object_pairs_hook=_unique_pairs, parse_constant=_invalid_constant)


class GitHub:
    def get(self, path):
        # No shell, no POST, no user-supplied host; gh owns authentication.
        p = subprocess.run(["gh", "api", "--hostname", "github.com", "--method",
                            "GET", path], capture_output=True, timeout=40, check=False)
        need(p.returncode == 0 and len(p.stdout) <= MAX_BYTES, "GitHub read failed or oversized")
        return strict(p.stdout)


class Replay:
    def __init__(self, rows):
        self.rows = rows
        self.index = 0

    def get(self, path):
        # Ordered, including repeated refs; do not reuse a cached HEAD.
        if self.index == len(self.rows):
            raise MissingRead(path)
        row = self.rows[self.index]
        self.index += 1
        need(row["path"] == path, "replay read order mismatch")
        return row["body"]


class MissingRead(Exception):
    pass


def ref(api, repo, branch):
    body = api.get(f"/repos/{repo}/git/ref/heads/{branch}")
    need(body["ref"] == "refs/heads/" + branch and body["object"]["type"] == "commit",
         "unexpected ref identity")
    return sha(body["object"]["sha"], "ref")


def file(api, repo, path, rev):
    body = api.get(f"/repos/{repo}/contents/{path}?ref={rev}")
    need(body["path"] == path and body["type"] == "file" and body["encoding"] == "base64",
         "unexpected content response")
    data = base64.b64decode("".join(body["content"].split()), validate=True)
    need(len(data) == body["size"] and len(data) <= MAX_BYTES, "content size mismatch")
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    need(blob == body["sha"], "Git blob digest mismatch")
    return data, blob


def page_all(api, path, key):
    items = []
    total = None
    for page in range(1, 11):
        sep = "&" if "?" in path else "?"
        j = api.get(f"{path}{sep}per_page=100&page={page}")
        n = j["total_count"]
        need(type(n) is int and 0 <= n <= 1000 and (total is None or total == n),
             "collection count invalid/changed or exceeds bound")
        total = n
        batch = j[key]
        need(isinstance(batch, list) and len(batch) == min(100, total-len(items)),
             "incomplete collection page")
        items.extend(batch)
        if len(items) == total:
            need(len({x["id"] for x in items}) == total, "duplicate collection IDs")
            return items
    raise Invalid("collection exceeds page bound")


def terminal(raw, block, arm, rid, run_id, commit):
    compressed = base64.b64decode(b"".join(raw.split()), validate=True)
    with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as stream:
        body = stream.read(MAX_BYTES+1)
    need(len(body) <= MAX_BYTES, "checkpoint expanded size exceeds bound")
    doc = strict(body)
    p = doc["payload"]
    canon = json.dumps(p, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                       allow_nan=False).encode()
    need(hashlib.sha256(canon).hexdigest() == doc["digest"], "checkpoint digest mismatch")
    need(p["case"] == rid and p["run_id"] == str(run_id) and p["attempt"] == "1"
         and p["test_only"] is False, "checkpoint owner mismatch")
    events = p["events"]; count = p["seq"]
    need(type(count) is int and count >= 2 and len(events) == count
         and all(type(e["seq"]) is int and e["seq"] == i for i,e in enumerate(events,1)),
         "checkpoint sequence mismatch")
    start, stop = events[0], events[-1]
    need(start["kind"] == "start" and start["payload"]["arm"] == arm
         and start["payload"]["block"] == block, "assignment mismatch")
    state = p["state"]
    need(p["kind"] == stop["kind"] == "stop" and state["status"] == stop["payload"]["status"]
         and state["status"] in ("typed_final", "final_opportunity_failed") and state["pending"] is None
         and stop["payload"]["pending"] is None, "nonterminal or pending checkpoint")
    need(type(state["calls"]) is int and state["calls"] == sum(e["kind"] == "model_result" for e in events),
         "confirmed call count mismatch")
    return {"position":arm,"run_id":run_id,"checkpoint":commit,"integrity_verified":True,
            "is_terminal":True,"pending":False,"outcome":state["status"]}, state["calls"]


def collect(api, public, private, historical_state=None):
    """historical_state is a replay-only counterfactual, never live authority."""
    before = ref(api, public, "main")
    state_rev = historical_state or before
    state = strict(file(api, public, "STATE.json", state_rev)[0])
    a = state["L4_admission"]
    need(state["gate"]["id"] == "L4" and a["scope"] == SCOPE and a["request_path"] == REQUEST
         and a["admitted"] is True and a["preregistered"] is True, "not the admitted L4 contract")
    status = {"admitted_pending_single_dispatch":"pending_dispatch",
              "executed_closed_inconclusive_no_promotion":"closed"}.get(a["status"])
    need(status is not None, "unsupported L4 state")
    expected_gate = {"closed":"closed_inconclusive_no_promotion",
                     "pending_dispatch":"admitted_pre_registered_pending_dispatch"}[status]
    need(state["gate"]["status"] == expected_gate, "gate and admission disagree")
    base = sha(a["private_source_commit"], "admission base")
    remote = ref(api, private, "main")
    # Narrow pilot: later private HEADs require a provenance adapter, not guessing.
    commit = api.get(f"/repos/{private}/commits/{remote}")
    need(commit["sha"] == remote and [p["sha"] for p in commit["parents"]] == [base]
         and [(f["filename"],f["status"]) for f in commit["files"]] == [(REQUEST,"added")],
         "not a unique request-only commit directly on admitted base")
    req = strict(file(api, private, REQUEST, remote)[0])
    canonical = sha(req["canonical_revision"], "request canonical revision")
    need(req == {"request_id":"long-campaign-04","scope":SCOPE,"private_base":base,
                 "canonical_revision":canonical}, "request identity mismatch")
    admission = strict(file(api, public, "STATE.json", canonical)[0])["L4_admission"]
    need(admission["status"] == "admitted_pending_single_dispatch" and admission["admitted"] is True
         and admission["private_source_commit"] == base and admission["scope"] == SCOPE
         and admission["source_blobs"] == a["source_blobs"], "admission anchor mismatch")
    bank_raw, bank_sha = file(api, private, BANK, base)
    need(bank_sha == a["source_blobs"][BANK], "assignment bank differs from admission")
    bank = strict(bank_raw)
    assignments = [(b["id"],arm) for b in bank["blocks"] for arm in b["order"]]
    need(len(assignments) == a["planned_positions"] == 2
         and {arm for _,arm in assignments} == {"C00","C01"}, "unsupported assignments")
    # Bind the workflow path to its admitted blob, not merely its job name.
    need(file(api, private, WORKFLOW, remote)[1] == a["source_blobs"][WORKFLOW],
         "workflow differs from admission")
    raw_runs = page_all(api, f"/repos/{private}/actions/runs?head_sha={remote}","workflow_runs")
    runs=[]; terminals=[]; custody=[]; calls={}
    for r in raw_runs:
        need(r["head_sha"] == remote and r["event"] == "push" and r["path"] == WORKFLOW
             and r["head_branch"] == "main", "unexpected associated workflow")
        run_id=r["id"]; attempt=r["run_attempt"]; verified=False
        if r["status"] == "completed" and r["conclusion"] == "success" and attempt == 1:
            jobs=page_all(api,f"/repos/{private}/actions/runs/{run_id}/attempts/1/jobs","jobs")
            campaigns=[j for j in jobs if j["name"]=="campaign"]
            need(len(campaigns)==1,"campaign job missing/duplicate")
            job=campaigns[0]
            need(job["run_id"] == run_id and job["head_sha"] == remote
                 and job["status"] == "completed" and job["conclusion"] == "success",
                 "campaign job identity or result mismatch")
            steps={s["name"]:s["conclusion"] for s in job["steps"]}
            need(steps.get("Execute only admitted request") == "success"
                 and steps.get("Separate objective evaluation") == "success",
                 "campaign steps not verified")
            verified=True
            if status == "closed":
                need(a["request_commit"]==remote and a["run_id"]==run_id
                     and a["campaign_job_id"]==job["id"], "recorded run/job mismatch")
            for block,arm in assignments:
                rid=hashlib.sha256(f"RM:L4:v1:{block}:{arm}".encode()).hexdigest()[:24]
                branch="rm-long-v4/"+rid
                head=ref(api,private,branch); custody.append((branch,head))
                t,n=terminal(file(api,private,"checkpoint.json.gz.b64",head)[0],block,arm,rid,run_id,head)
                terminals.append(t); calls[arm]=n
        runs.append({"id":run_id,"head_sha":r["head_sha"],"attempt":attempt,
                     "status":r["status"],"conclusion":r["conclusion"],"campaign_job_verified":verified})
    evidence_verified=False
    if status == "closed":
        need(len(runs)==1 and len(terminals)==2,"closed state without full remote evidence")
        record=a["results"]
        need(state["last_transaction"]["evidence"] == EVIDENCE
             and state["current_task"]["evidence"] == EVIDENCE, "closure transaction mismatch")
        need(record["evidence"]==EVIDENCE and record["actual_horizon_by_arm"]==calls
             and record["confirmed_calls"]==sum(calls.values()), "recorded call counts differ")
        evidence=file(api,public,EVIDENCE,state_rev)[0].decode()
        need(all(str(v) in evidence for v in [remote,a["run_id"],a["campaign_job_id"],
                 *(t["checkpoint"] for t in terminals),*(t["outcome"] for t in terminals)]),
             "recorded evidence missing matching anchors")
        evidence_verified=True
    # Recheck the run listing (including attempts) and all moving refs.
    need(page_all(api,f"/repos/{private}/actions/runs?head_sha={remote}","workflow_runs")==raw_runs,
         "workflow listing changed during observation")
    for branch,head in custody:
        need(ref(api,private,branch)==head,"custody ref changed during observation")
    need(ref(api,private,"main")==remote,"private HEAD changed during observation")
    after=ref(api,public,"main")
    need(after==before,"canonical HEAD changed during observation")
    return {"schema_version":1,"operation":{"id":req["request_id"],"status":status,"admitted":True,
            "canonical_revision":canonical,"private_base":base,"scope":SCOPE,"state_revision":state_rev,
            "positions":[arm for _,arm in assignments],"recorded_run_id":a.get("run_id")},
            "observed":{"canonical_head_before":state_rev if historical_state else before,
            "canonical_head_after":state_rev if historical_state else after,"complete":True,
            "private_head":remote,"request":{"id":req["request_id"],"scope":SCOPE,
            "canonical_revision":canonical,"private_base":base,"commit":remote},"runs":runs,
            "terminals":terminals,"recorded_evidence_verified":evidence_verified}}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canonical",required=True);p.add_argument("--private",required=True)
    p.add_argument("--replay",action="store_true",help="read ordered API responses from stdin")
    p.add_argument("--historical-state",help="counterfactual only with replay")
    args=p.parse_args()
    try:
        import re
        need(all(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",v) for v in (args.canonical,args.private)),
             "invalid repository name")
        need(not args.historical_state or args.replay,"historical state requires replay")
        if args.historical_state: sha(args.historical_state,"historical state")
        api=Replay(strict(sys.stdin.read())) if args.replay else GitHub()
        answer=reconcile(collect(api,args.canonical,args.private,args.historical_state))
        if args.replay: need(api.index==len(api.rows),"unconsumed replay responses")
    except MissingRead as e:
        print(json.dumps({**result("BLOCK","replay incomplete"),"next_read":str(e)}));return 90
    except (Invalid,ValueError,KeyError,TypeError,IndexError,AttributeError,OSError,EOFError,subprocess.SubprocessError) as e:
        # Never echo API bodies or checkpoint data.
        answer=result("BLOCK",str(e) if isinstance(e,Invalid) else "invalid or unavailable evidence: "+type(e).__name__)
    answer["mode"]="historical_counterfactual" if args.historical_state else ("ordered_replay" if args.replay else "live_gh")
    print(json.dumps(answer,sort_keys=True))
    return EXIT[answer["decision"]]


if __name__=="__main__":
    sys.exit(main())
