"""Independent synthetic native-contract cases; never uses private responses."""
import copy
import unittest
from urllib.parse import quote
from collect_l4 import Replay, MissingRead
from collect_request import PROFILES, safe_observe, PENDING, PENDING_GATE, path_history
from test_collect_l4 import encoded, ref_body

PUB="example/canonical"; PRIV="example/private"
P=PROFILES["L3"]
BASE="a"*40; ADMIT="b"*40; HEAD="c"*40; REQ="d"*40; LATER="e"*40
TREE="1"*40; CURRENT_TREE="2"*40; SOURCE="3"*40; FIXTURE=123; RUN=456
PATH=".rm-requests/example-unique.json"
HISTORY=lambda rev:f"/repos/{PRIV}/commits?sha={rev}&path={quote(PATH,safe='')}&per_page=100&page=1"


def fixture(mode="absent"):
    rows=[]
    def add(path,body): rows.append({"path":path,"body":copy.deepcopy(body)})
    def ref(repo,rev):add(f"/repos/{repo}/git/ref/heads/main",ref_body("main",rev))
    def file(repo,path,rev,body):add(f"/repos/{repo}/contents/{path}?ref={rev}",body)
    def tree(rev,t,entries):
        add(f"/repos/{PRIV}/git/commits/{rev}",{"sha":rev,"tree":{"sha":t}})
        add(f"/repos/{PRIV}/git/trees/{t}?recursive=1",{"sha":t,"truncated":False,"tree":entries})
    a={"status":PENDING,"private_source_commit":BASE,"scope":"synthetic_2_assignments",
       "request_path":PATH,"planned_positions":2,"admitted":True,"preregistered":True,
       "fixture_pass":True,"fixture_run_id":FIXTURE,"fixture_job_id":10,
       "source_blobs":{P.workflow:SOURCE}}
    original={"gate":{"id":"L3","status":PENDING_GATE},"L3_admission":a}
    s=copy.deepcopy(original)
    closed=mode=="closed"
    if closed:
        s["L3_admission"].update(status=P.closed,request_commit=REQ,run_id=RUN,campaign_job_id=20)
        s["gate"]={"id":"L4","status":"later"}
    canonical=HEAD if closed else ADMIT
    private=BASE if mode=="absent" else LATER
    ref(PUB,canonical);file(PUB,"STATE.json",canonical,encoded("STATE.json",s));ref(PRIV,private)
    source={"path":P.workflow,"type":"blob","mode":"100644","sha":SOURCE}
    request=encoded(PATH,{"request_id":"example-unique","canonical_revision":ADMIT,
                          "private_base":BASE,"scope":a["scope"]})
    entry={"path":PATH,"type":"blob","mode":"100644","sha":request["sha"]}
    if mode=="absent":
        tree(BASE,TREE,[source]);add(HISTORY(BASE),[])
        add(f"/repos/{PRIV}/actions/runs/{FIXTURE}",{"id":FIXTURE,"head_sha":BASE,"path":P.workflow,
            "status":"completed","conclusion":"success","run_attempt":1,"event":"push","head_branch":"main"})
        add(f"/repos/{PRIV}/actions/runs/{FIXTURE}/attempts/1/jobs?per_page=100&page=1",
            {"total_count":2,"jobs":[{"name":name,"id":i,"run_id":FIXTURE,"head_sha":BASE,
                "status":"completed","conclusion":outcome} for name,i,outcome in
                (("verify",10,"success"),("campaign",11,"skipped"))]})
    else:
        tree(LATER,CURRENT_TREE,[source,entry]);add(HISTORY(LATER),[{"sha":REQ}])
        add(f"/repos/{PRIV}/commits/{REQ}",{"sha":REQ,"parents":[{"sha":BASE}],
                                           "files":[{"filename":PATH,"status":"added"}]})
        file(PRIV,PATH,REQ,request);file(PUB,"STATE.json",ADMIT,encoded("STATE.json",original))
        if closed:
            add(f"/repos/{PUB}/compare/{ADMIT}...{HEAD}",{"merge_base_commit":{"sha":ADMIT},"status":"ahead"})
        tree(BASE,TREE,[source])
        run={"id":RUN,"head_sha":REQ,"path":P.workflow,"event":"push","head_branch":"main",
             "run_attempt":1,"status":"in_progress" if mode=="active" else "completed",
             "conclusion":"failure" if mode=="failed" else "success"}
        listing={"total_count":0 if mode=="waiting" else 1,"workflow_runs":[] if mode=="waiting" else [run]}
        endpoint=f"/repos/{PRIV}/actions/runs?head_sha={REQ}&per_page=100&page=1"
        add(endpoint,listing)
        if mode in ("closed","completed"):
            add(f"/repos/{PRIV}/actions/runs/{RUN}/attempts/1/jobs?per_page=100&page=1",
                {"total_count":1,"jobs":[{"name":"campaign","id":20,"run_id":RUN,"head_sha":REQ,
                                         "status":"completed","conclusion":"success","steps":[{"name":name,"conclusion":"success"} for name in ("Execute only admitted request","Separate objective evaluation")]}]})
        add(endpoint,listing)
    ref(PRIV,private);ref(PUB,canonical)
    return rows


def answer(rows):
    try: return safe_observe(Replay(rows),PUB,PRIV,P)
    except MissingRead: return {"decision":"BLOCK","automatic_dispatch_allowed":False}


def row(rows,fragment,n=0):
    return [r["body"] for r in rows if fragment in r["path"]][n]


class RequestTests(unittest.TestCase):
    def test_valid_predispatch_review_only(self):
        a=answer(fixture());self.assertEqual(a["decision"],"REVIEW_BEFORE_DISPATCH")
        self.assertFalse(a["automatic_dispatch_allowed"])
        self.assertEqual(a["provenance"],"ABSENT_ON_ADMITTED_LINEAGE")

    def test_existing_requests(self):
        for mode,expected,provenance in [
            ("waiting","WAIT_FOR_REMOTE","REQUEST_VERIFIED"),
            ("active","WAIT_FOR_REMOTE","REQUEST_AND_RUN_VERIFIED"),
            ("completed","BLOCK","REQUEST_RUN_JOB_VERIFIED"),
            ("closed","BLOCK","REQUEST_RUN_JOB_VERIFIED"),
            ("failed","BLOCK","REQUEST_AND_RUN_VERIFIED")]:
            with self.subTest(mode=mode):
                a=answer(fixture(mode));self.assertEqual(a["decision"],expected)
                self.assertEqual(a["provenance"],provenance);self.assertFalse(a["automatic_dispatch_allowed"])

    def test_absence_adversarial(self):
        faults={
            "truncated tree":lambda r:row(r,"?recursive=1").update(truncated=True),
            "deleted request":lambda r:row(r,"&path=").append({"sha":REQ}),
            "changed base":lambda r:r[2]["body"]["object"].update(sha=LATER),
            "unstable canonical":lambda r:r[-1]["body"]["object"].update(sha=HEAD),
            "unstable private":lambda r:r[-2]["body"]["object"].update(sha=LATER),
            "changed source":lambda r:row(r,"?recursive=1")["tree"][0].update(sha=REQ),
            "fixture failed":lambda r:row(r,"/actions/runs/123").update(conclusion="failure"),
            "fixture retried":lambda r:row(r,"/actions/runs/123").update(run_attempt=2),
            "fixture ran campaign":lambda r:row(r,"/attempts/1/jobs")["jobs"][1].update(conclusion="success"),
            "missing fixture verify":lambda r:row(r,"/attempts/1/jobs").update(jobs=[],total_count=0),
            "no permissions or incomplete read":lambda r:r.pop(3),
            "symlinked parent":lambda r:row(r,"?recursive=1")["tree"].append(
                {"path":".rm-requests","type":"blob","mode":"120000","sha":REQ}),
        }
        for name,mutate in faults.items():
            with self.subTest(name=name):
                r=fixture();mutate(r);a=answer(r)
                self.assertEqual(a["decision"],"BLOCK");self.assertFalse(a["automatic_dispatch_allowed"])
    def test_existing_request_adversarial(self):
        faults={
            "duplicate history":lambda r:row(r,"&path=").append({"sha":BASE}),
            "altered request":lambda r:row(r,"?recursive=1")["tree"][1].update(sha=BASE),
            "unexpected parent":lambda r:row(r,"/commits/"+REQ)["parents"][0].update(sha=LATER),
            "mixed change":lambda r:row(r,"/commits/"+REQ)["files"].append({"filename":"other","status":"modified"}),
            "diverged canonical":lambda r:row(r,"/compare/").update(status="diverged"),
            "wrong ancestry":lambda r:row(r,"/compare/")["merge_base_commit"].update(sha=BASE),
            "changed source":lambda r:row(r,"?recursive=1",1)["tree"][0].update(sha=REQ),
            "run retried":lambda r:row(r,"?head_sha=")["workflow_runs"][0].update(run_attempt=2),
            "multiple runs":lambda r:row(r,"?head_sha=").update(total_count=2,workflow_runs=[
                {"id":1},{"id":2}]),
            "job failed":lambda r:row(r,"/attempts/1/jobs")["jobs"][0].update(conclusion="failure"),
            "job different identity":lambda r:row(r,"/attempts/1/jobs")["jobs"][0].update(id=99),
            "run listing races":lambda r:row(r,"?head_sha=",1)["workflow_runs"][0].update(run_attempt=2),
        }
        for name,mutate in faults.items():
            with self.subTest(name=name):
                r=fixture("closed");mutate(r);a=answer(r)
                self.assertEqual(a["decision"],"BLOCK");self.assertNotIn("provenance",a)
    def test_history_pagination(self):
        head=BASE
        paths=[{"path":f"/repos/{PRIV}/commits?sha={head}&path={quote(PATH,safe='')}&per_page=100&page={i}",
                "body":[{"sha":f"{j:040x}"} for j in range(100)] if i==1 else []} for i in (1,2)]
        self.assertEqual(len(path_history(Replay(paths),PRIV,head,PATH)),100)


if __name__=="__main__":unittest.main()
