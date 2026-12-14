"""R0 public offline smoke checks. Never use these fixtures as hidden R1 evaluation."""
import hashlib
import json
import os
from pathlib import Path
import sys
import time
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from scipy.ndimage import shift

def stage(out):
    d = load_digits()
    x, y = d.data, d.target
    a,b = train_test_split(np.arange(len(y)),test_size=.25,random_state=73,stratify=y)
    np.savez(out/"digits"/"train.npz",x=x[a],y=y[a])
    np.savez(out/"vault"/"smoke_holdout.npz",x=x[b],y=y[b])
    print(json.dumps(dict(check="stage",samples=len(y),train=len(a),holdout=len(b),
        sha256=hashlib.sha256(x.astype("<f8").tobytes()+y.astype("<i8").tobytes()).hexdigest())))

def boundary():
    assert os.getuid()!=0
    assert os.statvfs("/").f_flag & os.ST_RDONLY
    assert set(Path("/proc/net/dev").read_text().splitlines()[2:][i].split(":")[0].strip()
               for i in range(len(Path("/proc/net/dev").read_text().splitlines()[2:]))) == {"lo"}
    status=dict(line.split(":",1) for line in Path("/proc/self/status").read_text().splitlines() if ":" in line)
    assert int(status["CapEff"].strip(),16)==0 and status["NoNewPrivs"].strip()=="1"
    assert not Path("/var/run/docker.sock").exists()
    assert not Path("/vault").exists() and not Path("/work/smoke_holdout.npz").exists()
    assert not any(k in os.environ for k in ("GITHUB_TOKEN","GEMINI_API_KEY","CUSTODY_TOKEN","R0_HOST_SENTINEL"))
    try:
        load_digits()
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("bundled digits still visible")
    Path("/work/own_output.txt").write_text("ok")
    print(json.dumps(dict(check="boundary",uid=os.getuid(),network="loopback",readonly_root=True,
                          caps_zero=True,no_new_privileges=True,private_holdout_absent=True,bundled_digits_absent=True)))

def neuro():
    from reference import Reference
    rng=np.random.default_rng(73)
    r=Reference();r.warmup([1.,1.,0.,1.])
    def obs():
        theta=rng.uniform(-np.pi,np.pi)
        return theta,[float(rng.choice([-1,1])),float(np.cos(theta)),float(np.sin(theta)),1.]
    for _ in range(300):
        theta,x=obs();r.observe(x);t,p,a=r.decide();r.finish(t,float(a*.65*np.sin(theta)))
    q=Reference();q.restore(r.snapshot());assert q.snapshot()==r.snapshot()
    for _ in range(100):
        _,x=obs();r.observe(x);q.observe(x);t,p,a=r.decide()
        assert (t,p,a)==q.decide();r.finish(t,None);q.finish(t,None)
    assert r.snapshot()==q.snapshot()
    print(json.dumps(dict(check="neuro",updates=300,replay=100,exact=True)))

def digits():
    assert not Path("/work/reference.py").exists()
    d=np.load("/work/train.npz",allow_pickle=False);x,y=d["x"],d["y"]
    a,b=train_test_split(np.arange(len(y)),test_size=.25,random_state=17,stratify=y)
    model=LogisticRegression(max_iter=1000,random_state=17).fit(x[a]/16,y[a])
    p=model.predict(x[b]/16)
    shifted=np.stack([shift(z.reshape(8,8),(0,1),order=0,mode="constant",cval=0) for z in x[b]]).reshape(-1,64)
    q=model.predict(shifted/16)
    assert p.shape==q.shape==(len(b),) and np.isfinite(model.coef_).all()
    print(json.dumps(dict(check="digits",train=len(a),validation=len(b),shift_predictions=len(q),finite=True)))

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="stage":stage(Path(sys.argv[2]))
    elif mode=="neuro":
        boundary();assert not Path("/work/train.npz").exists();neuro()
    elif mode=="digits":
        boundary();digits()
    else:raise ValueError(mode)
