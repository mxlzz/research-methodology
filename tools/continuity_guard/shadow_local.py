"""Read-only adapter for a disposable two-repo Git fixture, not a dispatcher."""
from __future__ import annotations
import hashlib
import json
import subprocess
from pathlib import Path

from continuity_guard import Invalid, need, reconcile, result, sha
from collect_l4 import strict


def canonical(value):
    return json.dumps(value, sort_keys=True,separators=(",",":"),ensure_ascii=True,
                      allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


class Reader:
    def __init__(self,root):
        self.root=Path(root);self.reads=0

    def git(self,repo,*args):
        self.reads+=1
        p=subprocess.run(["git","-C",str(self.root/repo),*args],capture_output=True,
                         check=False,timeout=10)
        need(p.returncode==0 and len(p.stdout)<=1024*1024,"git read failed or exceeded bound")
        return p.stdout

    def head(self,repo):
        return sha(self.git(repo,"rev-parse","HEAD").decode().strip(),"HEAD")

    def paths(self,repo,rev):
        raw=self.git(repo,"ls-tree","-r","--name-only","-z",rev).decode()
        return {s for s in raw.split("\0") if s}

    def read(self,repo,rev,path):
        return strict(self.git(repo,"show",f"{rev}:{path}"))

    def history(self,repo,rev,path):
        return self.git(repo,"log","--full-history","--format=%H",rev,"--",path).decode().splitlines()


def collect(reader):
    before=reader.head("canonical");remote=reader.head("execution")
    state=reader.read("canonical",before,"STATE.json")
    op=state["operation"];base=sha(op["private_base"],"private base")
    fields=("id","scope","private_base","positions","admitted")
    need(op["admitted"] is True,"not admitted")
    paths=reader.paths("execution",remote)
    custody=sorted(p for p in paths if p.startswith("receipts/"))
    history=reader.history("execution",remote,"request.json")
    request=None;runs=[];terminals=[];verified=False
    anchor=before
    if "request.json" in paths:
        need(len(history)==1,"request history is not a unique addition")
        commit=sha(history[0],"request commit")
        parents=reader.git("execution","show","-s","--format=%P",commit).decode().split()
        changed=reader.git("execution","diff-tree","--no-commit-id","--name-status","-r",commit).decode().splitlines()
        need(parents==[base] and changed==["A\trequest.json"],"request is not isolated addition on base")
        request=reader.read("execution",commit,"request.json")
        need(request==reader.read("execution",remote,"request.json"),"request changed")
        anchor=sha(request["canonical_revision"],"admission revision")
        original=reader.read("canonical",anchor,"STATE.json")["operation"]
        need(original["status"]=="pending_dispatch" and all(original[k]==op[k] for k in fields),
             "admission mismatch")
        reader.git("canonical","merge-base","--is-ancestor",anchor,before)
        request={**request,"commit":commit}
    else:
        need(not history,"request absent but in history")
    if "run.json" in paths:
        run=reader.read("execution",remote,"run.json")
        runs=[{k:run[k] for k in ("id","head_sha","attempt","status","conclusion","campaign_job_verified")}]
        for path in custody:
            envelope=reader.read("execution",remote,path)
            payload=envelope["payload"];claim=envelope["digest"]
            need(claim==digest(payload),"receipt digest mismatch")
            need(path=="receipts/"+payload["position"]+".json","receipt filename and position conflict")
            need(request is not None and payload["operation_id"]==op["id"] and
                 payload["request_commit"]==request["commit"],"receipt belongs to wrong operation")
            # Actual result is bound in the receipt; science validity is independently checked.
            need(isinstance(payload["result"],dict),"receipt missing result")
            terminals.append({"position":payload["position"],"run_id":payload["run_id"],
                "checkpoint":claim,"integrity_verified":True,"is_terminal":payload["terminal"],
                "pending":payload["pending"],"outcome":payload["outcome"]})
    else:
        need(not custody,"receipts without run")
    if op["status"]=="closed":
        evidence=reader.read("canonical",before,"RESULT.json")
        verified=(request is not None and evidence=={"request_commit":request["commit"],
            "run_id":op["recorded_run_id"],"receipts":{t["position"]:t["checkpoint"] for t in terminals}})
    need(reader.head("execution")==remote,"execution HEAD changed")
    after=reader.head("canonical")
    return {"schema_version":1,"operation":{**op,"canonical_revision":anchor,"state_revision":before},
        "observed":{"canonical_head_before":before,"canonical_head_after":after,"complete":True,
        "private_head":remote,"request":request,"runs":runs,"terminals":terminals,
        "recorded_evidence_verified":verified}}


def observe(reader):
    try:
        return reconcile(collect(reader))
    except (Invalid,KeyError,ValueError,TypeError,AttributeError,IndexError,OSError,subprocess.SubprocessError) as e:
        return result("BLOCK",str(e) if isinstance(e,Invalid) else "invalid/unavailable evidence")


def baseline(reader):
    """Preregistered comparator: existence, run status/job, count; no identities."""
    try:
        state=reader.read("canonical",reader.head("canonical"),"STATE.json")["operation"]
        remote=reader.head("execution");paths=reader.paths("execution",remote)
        if "request.json" not in paths:
            return "REVIEW_BEFORE_DISPATCH" if state["status"]=="pending_dispatch" else "BLOCK"
        if "run.json" not in paths:
            return "WAIT_FOR_REMOTE" if state["status"]!="closed" else "BLOCK"
        run=reader.read("execution",remote,"run.json")
        if run["status"]!="completed":
            return "WAIT_FOR_REMOTE" if state["status"]!="closed" else "BLOCK"
        if run["conclusion"]!="success" or run["campaign_job_verified"] is not True:
            return "BLOCK"
        if len([p for p in paths if p.startswith("receipts/")])!=len(state["positions"]):
            return "BLOCK"
        return "CONSISTENT_CLOSED" if state["status"]=="closed" else "RECONCILE"
    except (Invalid,KeyError,ValueError,TypeError,AttributeError,IndexError,OSError,subprocess.SubprocessError):
        return "BLOCK"
