"""Read-only request provenance for the native RM admission contract.

Checks a single request on the designated main lineage, including predispatch
review. Does NOT verify scientific or checkpoint closure; use a native custody
adapter separately. No automatic dispatch, no writes, no workflow triggers.
"""
from __future__ import annotations

import argparse
import re
import sys
import json
import subprocess
from dataclasses import dataclass
from urllib.parse import quote

from collect_l4 import GitHub, Replay, MissingRead, strict, ref, file, page_all
from continuity_guard import Invalid, need, sha, result, EXIT


@dataclass(frozen=True)
class Profile:
    gate: str
    workflow: str
    closed: str


PROFILES = {
    "L1": Profile("L1", ".github/workflows/long-full-investigation.yml", "executed_inconclusive_horizon"),
    "L2": Profile("L2", ".github/workflows/long-neuro-investigation.yml", "executed_inconclusive_horizon"),
    "L3": Profile("L3", ".github/workflows/long-program-investigation.yml", "executed_inconclusive_custody_and_contract"),
    "L4": Profile("L4", ".github/workflows/long-reference-investigation.yml", "executed_closed_inconclusive_no_promotion"),
}
PENDING = "admitted_pending_single_dispatch"
PENDING_GATE = "admitted_pre_registered_pending_dispatch"


def clean_path(value):
    need(isinstance(value,str) and len(value)<=240 and
         re.fullmatch(r"[A-Za-z0-9_./-]+",value) is not None and
         all(x not in ("",".","..") for x in value.split("/")), "invalid path")
    return value


def tree(api,repo,revision):
    c=api.get(f"/repos/{repo}/git/commits/{revision}")
    need(c["sha"]==revision,"tree commit identity mismatch")
    t=sha(c["tree"]["sha"],"tree")
    body=api.get(f"/repos/{repo}/git/trees/{t}?recursive=1")
    need(body["sha"]==t and body["truncated"] is False,"tree incomplete or wrong identity")
    entries=body["tree"]
    need(isinstance(entries,list) and len(entries)<=50000,"invalid tree or exceeds bound")
    paths={}
    for e in entries:
        path=e["path"]
        need(isinstance(path,str) and path not in paths,"duplicate or invalid tree path")
        paths[path]=e
    return paths


def path_history(api,repo,head,path):
    # The REST commits array has no count. Bound and read until a short page,
    # including an empty final page if length is an exact multiple of 100.
    seen=[]
    for n in range(1,11):
        rows=api.get(f"/repos/{repo}/commits?sha={head}&path={quote(path,safe='')}&per_page=100&page={n}")
        need(isinstance(rows,list) and len(rows)<=100,"invalid commit history page")
        for c in rows:
            v=sha(c["sha"],"path history commit")
            need(v not in seen,"duplicate path history commit")
            seen.append(v)
        if len(rows)<100:
            return seen
    raise Invalid("path history page bound reached")


def admission(s,p):
    a=s[p.gate+"_admission"]
    need(a["admitted"] is True and a["preregistered"] is True and a["fixture_pass"] is True,
         "admission or fixture not confirmed")
    need(a["status"] in (PENDING,p.closed),"unknown admission state")
    need(isinstance(a["scope"],str) and bool(a["scope"]),"scope missing")
    path=clean_path(a["request_path"])
    need(path.startswith(".rm-requests/") and path.count("/")==1 and path.endswith(".json"),
         "unsupported unique request path")
    need(isinstance(a["source_blobs"],dict) and p.workflow in a["source_blobs"],
         "workflow not pinned in admission")
    for f,v in a["source_blobs"].items():
        clean_path(f);sha(v,"source blob")
    n=a["planned_positions"]
    need(type(n) is int and n>0,"invalid planned positions")
    sha(a["private_source_commit"],"private base")
    if a["status"]==PENDING:
        need(s["gate"]["id"]==p.gate and s["gate"]["status"]==PENDING_GATE and
             a.get("request_commit") is None and a.get("run_id") is None and a.get("results") is None,
             "pending state is inconsistent or not current gate")
    return a


def equal_admission(actual,original):
    keys=("private_source_commit","scope","request_path","source_blobs","planned_positions",
          "admitted","preregistered","fixture_pass")
    need(all(actual[k]==original[k] for k in keys),"canonical admission changed")


def verify_sources(entries,a):
    for f,v in a["source_blobs"].items():
        e=entries.get(f,{})
        need(e.get("type")=="blob" and e.get("mode") in ("100644","100755") and e.get("sha")==v,
             "admitted source tree does not match pinned blobs")


def campaign_steps(job):
    for name in ("Execute only admitted request","Separate objective evaluation"):
        matches=[s for s in job["steps"] if s["name"]==name]
        need(len(matches)==1 and matches[0]["conclusion"]=="success",
             "campaign step missing, duplicate or not successful")


def request_commit(api,repo,commit,base,path):
    c=api.get(f"/repos/{repo}/commits/{commit}")
    need(c["sha"]==commit and [x["sha"] for x in c["parents"]]==[base]
         and [(x["filename"],x["status"]) for x in c["files"]]==[(path,"added")],
         "request is not an isolated addition directly on admitted base")


def observe(api,public,private,p):
    """Return safe disposition and redacted provenance (not a closure verdict)."""
    canonical=ref(api,public,"main")
    state=strict(file(api,public,"STATE.json",canonical)[0])
    a=admission(state,p);base=a["private_source_commit"];path=a["request_path"]
    request_id=path.split("/")[-1][:-5]
    private_head=ref(api,private,"main")
    entries=tree(api,private,private_head)
    history=path_history(api,private,private_head,path)
    pending=a["status"]==PENDING
    # Never infer absence from a failed contents request/404.
    if path not in entries:
        need(not history,"request absent now but exists in lineage history")
        parent=entries.get(".rm-requests")
        need(parent is None or parent.get("type")=="tree","request parent is not a directory")
        need(pending and private_head==base,"absence not on admitted, pending base")
        verify_sources(entries,a)
        # Check the fixture anchor too, but not other workflows or external dispatchers.
        fixture=a["fixture_run_id"]
        need(type(fixture) is int and fixture>0,"invalid fixture run anchor")
        f=api.get(f"/repos/{private}/actions/runs/{fixture}")
        need(f["id"]==fixture and f["head_sha"]==base and f["path"]==p.workflow
             and f["status"]=="completed" and f["conclusion"]=="success"
             and f["run_attempt"]==1 and f["event"]=="push" and f["head_branch"]=="main",
             "fixture provenance not confirmed")
        fixture_jobs=page_all(api,f"/repos/{private}/actions/runs/{fixture}/attempts/1/jobs","jobs")
        verify=[j for j in fixture_jobs if j["name"]=="verify"]
        campaign=[j for j in fixture_jobs if j["name"]=="campaign"]
        need(len(verify)==len(campaign)==1,"fixture job set incomplete")
        v,c=verify[0],campaign[0]
        need(all(j["run_id"]==fixture and j["head_sha"]==base and j["status"]=="completed"
                 for j in (v,c)) and v["conclusion"]=="success" and c["conclusion"]=="skipped"
             and a.get("fixture_job_id",v["id"])==v["id"], "fixture job/campaign identity or result mismatch")
        decision=result("REVIEW_BEFORE_DISPATCH",
                        "No request in complete pinned tree or visible main lineage; human/executor recheck required")
        decision.update(provenance="ABSENT_ON_ADMITTED_LINEAGE",terminal_validation="NOT_APPLICABLE")
    else:
        entry=entries[path]
        need(entry["type"]=="blob" and entry["mode"]=="100644" and len(history)==1,
             "request path is not a unique regular file in visible lineage")
        commit=history[0]
        request_commit(api,private,commit,base,path)
        data,blob=file(api,private,path,commit)
        need(blob==entry["sha"],"request blob differs at current HEAD")
        req=strict(data)
        anchor=sha(req["canonical_revision"],"admission revision")
        need(req=={"request_id":request_id,"canonical_revision":anchor,"private_base":base,"scope":a["scope"]},
             "request identity not bound to admission")
        origin=strict(file(api,public,"STATE.json",anchor)[0])
        original=admission(origin,p)
        need(original["status"]==PENDING,"request does not anchor pending admission")
        equal_admission(a,original)
        if anchor!=canonical:
            # Status ahead/identical and exact merge base establish ancestry;
            # no reliance on the (possibly truncated) compare file list.
            comp=api.get(f"/repos/{public}/compare/{anchor}...{canonical}")
            need(comp["merge_base_commit"]["sha"]==anchor and comp["status"]=="ahead",
                 "admission is not ancestor of current canonical HEAD")
        verify_sources(tree(api,private,base),original)
        runpath=f"/repos/{private}/actions/runs?head_sha={commit}"
        runs=page_all(api,runpath,"workflow_runs")
        need(len(runs)<=1,"multiple associated runs")
        if not runs:
            need(pending,"closed state without visible run")
            decision=result("WAIT_FOR_REMOTE","Request exists; no associated run visible; investigate or await, never resend")
            decision.update(provenance="REQUEST_VERIFIED",terminal_validation="NOT_AVAILABLE")
        else:
            r=runs[0];rid=r["id"]
            need(type(rid) is int and rid>0 and r["head_sha"]==commit and r["path"]==p.workflow
                 and r["event"]=="push" and r["head_branch"]=="main" and r["run_attempt"]==1,
                 "run identity/attempt mismatch")
            if not pending:
                need(a["request_commit"]==commit and a["run_id"]==rid,"recorded request/run conflict")
            if r["status"] in ("queued","in_progress","requested","waiting","pending"):
                need(pending,"closed state has an active run")
                decision=result("WAIT_FOR_REMOTE","Verified request already has an active run; never resend")
                decision.update(provenance="REQUEST_AND_RUN_VERIFIED",terminal_validation="NOT_AVAILABLE")
            elif r["status"]=="completed" and r["conclusion"]=="success":
                jobs=page_all(api,f"/repos/{private}/actions/runs/{rid}/attempts/1/jobs","jobs")
                campaigns=[j for j in jobs if j["name"]=="campaign"]
                need(len(campaigns)==1,"campaign job missing or duplicate")
                job=campaigns[0]
                need(job["run_id"]==rid and job["head_sha"]==commit and job["status"]=="completed"
                     and job["conclusion"]=="success","campaign job identity or result conflict")
                campaign_steps(job)
                if not pending:
                    need(a["campaign_job_id"]==job["id"],"recorded campaign job conflict")
                decision=result("BLOCK","Existing campaign proven; native custody adapter required before certifying closure")
                decision.update(provenance="REQUEST_RUN_JOB_VERIFIED",terminal_validation="REQUIRED",
                                run_id=rid,campaign_job_id=job["id"])
            else:
                decision=result("BLOCK","Existing run failed or has an unrecognized state; preserve and investigate")
                decision.update(provenance="REQUEST_AND_RUN_VERIFIED",terminal_validation="REQUIRED")
        need(page_all(api,runpath,"workflow_runs")==runs,"run list changed during read")
        decision["request_commit"]=commit
    need(ref(api,private,"main")==private_head and ref(api,public,"main")==canonical,
         "main ref changed during observation")
    decision.update(canonical_head=canonical, private_head=private_head)
    return decision


def safe_observe(api,public,private,p):
    try:
        return observe(api,public,private,p)
    except (Invalid,ValueError,KeyError,TypeError,IndexError,AttributeError,OSError,EOFError,subprocess.SubprocessError) as exc:
        return result("BLOCK",str(exc) if isinstance(exc,Invalid) else "invalid or unavailable evidence: "+type(exc).__name__)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--canonical",required=True);p.add_argument("--private",required=True)
    p.add_argument("--profile",required=True,choices=PROFILES);p.add_argument("--replay",action="store_true")
    p.add_argument("--counterfactual",action="store_true",help="label reconstructed historical references; replay only")
    a=p.parse_args()
    try:
        need(all(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",v) for v in (a.canonical,a.private)),
             "invalid repo name")
        need(not a.counterfactual or a.replay,"counterfactual requires replay")
        api=Replay(strict(sys.stdin.read())) if a.replay else GitHub()
        answer=safe_observe(api,a.canonical,a.private,PROFILES[a.profile])
        if a.replay and api.index!=len(api.rows):
            answer=result("BLOCK","unconsumed replay responses")
    except MissingRead as e:
        print(json.dumps({**result("BLOCK","replay incomplete"),"next_read":str(e)}));return 90
    except (Invalid,ValueError,TypeError,KeyError) as e:
        answer=result("BLOCK",str(e) if isinstance(e,Invalid) else "invalid input")
    answer["mode"]="historical_counterfactual" if a.counterfactual else ("ordered_replay" if a.replay else "live_gh")
    print(json.dumps(answer,sort_keys=True));return EXIT[answer["decision"]]


if __name__=="__main__":
    sys.exit(main())
