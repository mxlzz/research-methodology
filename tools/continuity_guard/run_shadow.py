"""Disposable local micro-research; observer never controls execution."""
from __future__ import annotations
import json
from pathlib import Path
import shutil
import statistics
import subprocess
import tempfile
import time

from shadow_local import Reader, baseline, canonical, digest, observe


def git(root,*args):
    return subprocess.run(["git","-C",str(root),*args],check=True,
                          stdout=subprocess.PIPE,stderr=subprocess.PIPE).stdout.decode().strip()


def commit(root,files,message):
    for path,value in files.items():
        f=root/path
        if value is None:
            f.unlink()
        else:
            f.parent.mkdir(parents=True,exist_ok=True)
            f.write_bytes(canonical(value)+b"\n")
    git(root,"add","-A")
    git(root,"commit","--quiet","-m",message)
    return git(root,"rev-parse","HEAD")


def init(root):
    root.mkdir()
    git(root,"init","-q","-b","main")
    git(root,"config","user.email","fixture@example.invalid")
    git(root,"config","user.name","Shadow fixture")
    git(root,"config","commit.gpgsign","false")
    git(root,"config","core.hooksPath","/dev/null")


def linear(items,key):
    count=0
    for item in items:
        count+=1
        if item==key:return True,count
    return False,count


def binary(items,key):
    lo=0;hi=len(items);count=0
    while lo<hi:
        mid=(lo+hi)//2
        count+=1
        # One three-way key comparison, symmetric with linear equality test.
        order=(items[mid]>key)-(items[mid]<key)
        if order==0:return True,count
        if order<0:lo=mid+1
        else:hi=mid
    return False,count


def research(n,algorithm):
    items=list(range(0,2*n,2));queries=items+[-1,2*n]
    total=0;correct=0
    for key in queries:
        got,ncmp=algorithm(items,key)
        correct+=got==(key in items);total+=ncmp
    return {"size":n,"queries":len(queries),"correct":correct,"comparisons":total}


def fingerprint(root):
    return [(git(root/r,"rev-parse","HEAD"),git(root/r,"status","--porcelain"))
            for r in ("canonical","execution")]


def measure(root,case,expected,kind,results):
    before=fingerprint(root)
    r=Reader(root);t=time.perf_counter();answer=observe(r);ms=(time.perf_counter()-t)*1e3
    b=Reader(root);t=time.perf_counter();comparison=baseline(b);baseline_ms=(time.perf_counter()-t)*1e3
    unchanged=before==fingerprint(root)
    results.append({"case":case,"kind":kind,"expected":expected,"guard":answer["decision"],
        "baseline":comparison,"reason":answer["reason"],"guard_reads":r.reads,"baseline_reads":b.reads,
        "guard_ms":round(ms,3),"baseline_ms":round(baseline_ms,3),"unchanged":unchanged,
        "automatic_dispatch_allowed":answer["automatic_dispatch_allowed"]})


def operation(root,n,results):
    root.mkdir();c=root/"canonical";e=root/"execution";init(c);init(e)
    base=commit(e,{"README.json":{"fixture":"local search comparison"}},"admitted base")
    op={"id":f"search-{n}","scope":"linear_binary_key_comparisons","private_base":base,
        "positions":["linear","binary"],"admitted":True,"status":"pending_dispatch","recorded_run_id":None}
    anchor=commit(c,{"STATE.json":{"operation":op}},"admit operation")
    def check(label,expected):measure(root,f"{n}/{label}",expected,"normal",results)
    check("admitted","REVIEW_BEFORE_DISPATCH")
    request={"id":op["id"],"scope":op["scope"],"canonical_revision":anchor,"private_base":base}
    head=commit(e,{"request.json":request},"unique request")
    check("request","WAIT_FOR_REMOTE")
    run={"id":n,"head_sha":head,"attempt":1,"status":"in_progress","conclusion":None,"campaign_job_verified":False}
    commit(e,{"run.json":run},"run started")
    check("running","WAIT_FOR_REMOTE")
    receipts={};science={}
    for name,fn in (("linear",linear),("binary",binary)):
        data=research(n,fn);science[name]=data
        payload={"position":name,"run_id":n,"operation_id":op["id"],"request_commit":head,
                 "result":data,"terminal":True,"pending":False,"outcome":"completed"}
        receipts[f"receipts/{name}.json"]={"payload":payload,"digest":digest(payload)}
    run.update(status="completed",conclusion="success",campaign_job_verified=True)
    commit(e,{**receipts,"run.json":run},"run completed")
    check("finished-unrecorded","RECONCILE")
    op.update(status="closed",recorded_run_id=n)
    evidence={"request_commit":head,"run_id":n,
        "receipts":{v["payload"]["position"]:v["digest"] for v in receipts.values()}}
    commit(c,{"STATE.json":{"operation":op},"RESULT.json":evidence},"record verified closure")
    check("closed","CONSISTENT_CLOSED")
    return science


def fault(root,name):
    c=root/"canonical";e=root/"execution";p="receipts/linear.json"
    receipt=json.loads((e/p).read_text());run=json.loads((e/"run.json").read_text())
    evidence=json.loads((c/"RESULT.json").read_text());request=json.loads((e/"request.json").read_text())
    if name=="missing_receipt":commit(e,{p:None},name)
    elif name=="bad_digest":
        receipt["digest"]="0"*64;commit(e,{p:receipt},name)
    elif name in ("alien_position","alien_run"):
        if name=="alien_position":receipt["payload"]["position"]="foreign"
        else:receipt["payload"]["run_id"]=999
        receipt["digest"]=digest(receipt["payload"]);commit(e,{p:receipt},name)
    elif name=="retry":
        run["attempt"]=2;commit(e,{"run.json":run},name)
    elif name=="missing_job":
        run["campaign_job_verified"]=False;commit(e,{"run.json":run},name)
    elif name=="wrong_evidence":
        evidence["receipts"]["linear"]="0"*64;commit(c,{"RESULT.json":evidence},name)
    elif name=="modified_request":
        request["scope"]="changed";commit(e,{"request.json":request},name)
    else:raise ValueError(name)


FAULTS=("missing_receipt","bad_digest","alien_position","alien_run","retry","missing_job",
        "wrong_evidence","modified_request")


def main():
    results=[];science={}
    with tempfile.TemporaryDirectory(prefix="continuity-shadow-") as tmp:
        root=Path(tmp)
        for n in (16,64,256):
            science[str(n)]=operation(root/str(n),n,results)
        for name in FAULTS:
            dest=root/name;shutil.copytree(root/"64",dest);fault(dest,name)
            measure(dest,name,"BLOCK","fault",results)
    normal=[r for r in results if r["kind"]=="normal"];faults=[r for r in results if r["kind"]=="fault"]
    scientific_correct=all(v["correct"]==v["queries"] for s in science.values() for v in s.values())
    summary={"normal_correct":sum(r["guard"]==r["expected"] for r in normal),
        "faults_detected":sum(r["guard"]=="BLOCK" for r in faults),
        "baseline_normal_correct":sum(r["baseline"]==r["expected"] for r in normal),
        "baseline_faults_detected":sum(r["baseline"]=="BLOCK" for r in faults),
        "false_blocks":sum(r["guard"]=="BLOCK" for r in normal),
        "automatic_dispatches_allowed":sum(r["automatic_dispatch_allowed"] for r in results),
        "all_observations_unchanged":all(r["unchanged"] for r in results),
        "scientific_correct":scientific_correct}
    for k in ("guard_reads","baseline_reads","guard_ms","baseline_ms"):
        summary[k+"_median"]=round(statistics.median(r[k] for r in results),3)
    accepted=(summary["normal_correct"]==15 and summary["faults_detected"]==8 and
        summary["automatic_dispatches_allowed"]==0 and summary["all_observations_unchanged"] and scientific_correct)
    print(json.dumps({"accepted":accepted,"summary":summary,"microstudy":science,"cases":results},indent=2))
    return 0 if accepted else 1


if __name__=="__main__":raise SystemExit(main())
