"""Native longitudinal custody extension for archived L2/L3/L4 contracts.

Provenance is verified first; only then inspect custody. No science judgement,
no writes. L1 (multiple blocks) and other custody schemas remain unsupported.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import subprocess
import sys
from collect_l4 import GitHub, Replay, MissingRead, strict, ref, file, page_all, terminal
from collect_request import PROFILES, observe, admission, PENDING, clean_path, campaign_steps
from continuity_guard import Invalid, need, result, reconcile, EXIT


def collect(api,public,private,profile):
    p=PROFILES[profile]
    d=observe(api,public,private,p)
    if d.get("provenance")!="REQUEST_RUN_JOB_VERIFIED":
        return d
    canonical=d["canonical_head"]; remote=d["private_head"]; commit=d["request_commit"]
    need(ref(api,public,"main")==canonical and ref(api,private,"main")==remote,
         "HEAD changed between provenance and custody stages")
    state=strict(file(api,public,"STATE.json",canonical)[0]);a=admission(state,p)
    # Profile L2/3/4 have one paired block. No inference for other schemas.
    need(profile in ("L2","L3","L4"),"unsupported custody profile")
    base=a["private_source_commit"]
    req=strict(file(api,private,a["request_path"],commit)[0])
    bank=f"technical-fixtures/long-v{profile[1:]}/bank.json"
    raw,digest=file(api,private,bank,base)
    need(digest==a["source_blobs"][bank],"assignment bank differs from admission")
    pairs=[(b["id"],arm) for b in strict(raw)["blocks"] for arm in b["order"]]
    need(len(pairs)==a["planned_positions"]==2 and {arm for _,arm in pairs}=={"C00","C01"},
         "unsupported positions")
    runpath=f"/repos/{private}/actions/runs?head_sha={commit}"
    runs=page_all(api,runpath,"workflow_runs")
    need(len(runs)==1,"run missing or duplicate during custody")
    r=runs[0];run=r["id"]
    need(run==d["run_id"] and r["head_sha"]==commit and r["path"]==p.workflow and r["event"]=="push"
         and r["head_branch"]=="main" and r["run_attempt"]==1 and
         r["status"]=="completed" and r["conclusion"]=="success","run changed during custody")
    # Verify campaign job again, not just success of workflow.
    jobs=page_all(api,f"/repos/{private}/actions/runs/{run}/attempts/1/jobs","jobs")
    campaign=[j for j in jobs if j["name"]=="campaign"]
    need(len(campaign)==1,"missing/duplicate campaign")
    job=campaign[0]
    need(job["id"]==d["campaign_job_id"] and job["run_id"]==run and job["head_sha"]==commit and job["status"]=="completed"
         and job["conclusion"]=="success","campaign changed during custody")
    campaign_steps(job)
    terminals=[];calls={};refs=[]
    for block,arm in pairs:
        rid=hashlib.sha256(f"RM:{profile}:v1:{block}:{arm}".encode()).hexdigest()[:24]
        branch=f"rm-long-v{profile[1:]}/"+rid
        head=ref(api,private,branch);refs.append((branch,head))
        try:
            t,n=terminal(file(api,private,"checkpoint.json.gz.b64",head)[0],block,arm,rid,run,head)
        except Invalid as exc:
            raise Invalid(f"custody position {arm}: {exc}") from None
        terminals.append(t);calls[arm]=n
    pending=a["status"]==PENDING
    if not pending:
        need(a["run_id"]==run and a["request_commit"]==commit and a["campaign_job_id"]==job["id"],
             "recorded run/job mismatch")
        record=a["results"];count=record.get("confirmed_calls",record.get("calls"))
        need(type(count) is int and count==sum(calls.values()),"recorded calls differ")
        if "actual_horizon_by_arm" in record:
            need(record["actual_horizon_by_arm"]==calls,"recorded per-arm calls differ")
        path=clean_path(record["evidence"])
        need(path.startswith(f"evidence/{profile}/"),"evidence path outside profile")
        evidence=file(api,public,path,canonical)[0].decode()
        anchors=[commit,run,job["id"],*(t["checkpoint"] for t in terminals),*(t["outcome"] for t in terminals)]
        need(all(re.search(r"(?<![A-Za-z0-9_])"+re.escape(str(x))+r"(?![A-Za-z0-9_])",evidence)
                 for x in anchors),"recorded evidence missing matching anchors")
    need(page_all(api,runpath,"workflow_runs")==runs,"run changed during custody reads")
    for branch,head in refs:
        need(ref(api,private,branch)==head,"custody ref changed")
    need(ref(api,public,"main")==canonical and ref(api,private,"main")==remote,
         "HEAD changed during custody reads")
    snap={"schema_version":1,"operation":{"id":req["request_id"],"status":"pending_dispatch" if pending else "closed",
          "admitted":True,"canonical_revision":req["canonical_revision"],"private_base":base,"scope":a["scope"],
          "state_revision":canonical,"positions":[arm for _,arm in pairs],"recorded_run_id":a.get("run_id")},
          "observed":{"canonical_head_before":canonical,"canonical_head_after":canonical,"complete":True,
          "private_head":remote,"request":{"id":req["request_id"],"scope":a["scope"],
          "canonical_revision":req["canonical_revision"],"private_base":base,"commit":commit},
          "runs":[{"id":run,"head_sha":commit,"attempt":1,"status":"completed","conclusion":"success",
                   "campaign_job_verified":True}],"terminals":terminals,"recorded_evidence_verified":not pending}}
    answer=reconcile(snap)
    return {**answer,"provenance":"REQUEST_RUN_JOB_VERIFIED","terminal_validation":"COMPLETE",
            "confirmed_calls":sum(calls.values())}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canonical",required=True);p.add_argument("--private",required=True)
    p.add_argument("--profile",required=True,choices=("L2","L3","L4"));p.add_argument("--replay",action="store_true")
    a=p.parse_args()
    try:
        need(all(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",v) for v in (a.canonical,a.private)),
             "invalid repo name")
        api=Replay(strict(sys.stdin.read())) if a.replay else GitHub()
        answer=collect(api,a.canonical,a.private,a.profile)
        if a.replay:need(api.index==len(api.rows),"unconsumed replay responses")
    except MissingRead as e:
        print(json.dumps({**result("BLOCK","replay incomplete"),"next_read":str(e)}));return 90
    except (Invalid,KeyError,TypeError,ValueError,IndexError,AttributeError,OSError,EOFError,subprocess.SubprocessError) as exc:
        answer=result("BLOCK",str(exc) if isinstance(exc,Invalid) else "invalid or unavailable evidence: "+type(exc).__name__)
    answer["mode"]="ordered_replay" if a.replay else "live_gh"
    print(json.dumps(answer,sort_keys=True));return EXIT[answer["decision"]]


if __name__=="__main__":sys.exit(main())
