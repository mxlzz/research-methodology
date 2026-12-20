"""Read-only reconciliation for one operation with a unique remote dispatch.

Requires a fresh, complete observation assembled by an authorized reader. This
tool never contacts GitHub, mutates a repository, schedules work or authorizes
dispatch. Checkpoint and evidence verification are explicit reader attestations.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SHA = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
EXIT = {"CONSISTENT_CLOSED": 0, "WAIT_FOR_REMOTE": 2, "RECONCILE": 3,
        "BLOCK": 4, "REVIEW_BEFORE_DISPATCH": 5}


class Invalid(ValueError):
    pass


def need(condition: bool, message: str) -> None:
    if not condition:
        raise Invalid(message)


def obj(value: Any, name: str) -> dict:
    need(isinstance(value, dict), f"{name} must be an object")
    return value


def seq(value: Any, name: str) -> list:
    need(isinstance(value, list), f"{name} must be an array")
    return value


def string(value: Any, name: str) -> str:
    need(isinstance(value, str) and bool(value.strip()), f"{name} must be nonempty")
    return value


def sha(value: Any, name: str) -> str:
    need(isinstance(value, str) and SHA.fullmatch(value) is not None, f"{name} invalid SHA")
    return value


def flag(value: Any, name: str) -> bool:
    need(type(value) is bool, f"{name} must be boolean")
    return value


def positive_int(value: Any, name: str) -> int:
    need(type(value) is int and value > 0, f"{name} must be a positive integer")
    return value


def result(decision: str, reason: str, **facts: Any) -> dict:
    return {"decision": decision, "reason": reason,
            "automatic_dispatch_allowed": False, **facts}


def reconcile(snapshot: dict) -> dict:
    """Return a fail-closed disposition; this cannot authorize a launch."""
    try:
        root = obj(snapshot, "snapshot")
        need(root.get("schema_version") == 1 and type(root.get("schema_version")) is int,
             "unsupported schema_version")
        op = obj(root.get("operation"), "operation")
        obs = obj(root.get("observed"), "observed")
        operation_id = string(op.get("id"), "operation.id")
        status = op.get("status")
        need(status in ("pending_dispatch", "dispatched", "closed"), "unknown declared status")
        admitted = flag(op.get("admitted"), "operation.admitted")
        canonical = sha(op.get("canonical_revision"), "operation.canonical_revision")
        base = sha(op.get("private_base"), "operation.private_base")
        scope = string(op.get("scope"), "operation.scope")
        state_revision = sha(op.get("state_revision"), "operation.state_revision")
        positions = seq(op.get("positions"), "operation.positions")
        for item in positions:
            string(item, "position")
        need(bool(positions) and len(positions) == len(set(positions)), "positions absent or duplicate")
        before = sha(obs.get("canonical_head_before"), "canonical_head_before")
        after = sha(obs.get("canonical_head_after"), "canonical_head_after")
        need(before == after == state_revision, "canonical HEAD changed or state is stale")
        need(flag(obs.get("complete"), "observed.complete"), "observation incomplete or unauthorized")
        private_head = sha(obs.get("private_head"), "private_head")
        runs = seq(obs.get("runs"), "observed.runs")
        terminals = seq(obs.get("terminals"), "observed.terminals")
        request = obs.get("request")
        need("request" in obs, "request observation missing")
        recorded_run = op.get("recorded_run_id")
        need("recorded_run_id" in op, "recorded_run_id missing")
        if recorded_run is not None:
            positive_int(recorded_run, "recorded_run_id")
        evidence_verified = flag(obs.get("recorded_evidence_verified"), "recorded_evidence_verified")
        if request is None:
            need(not runs and not terminals, "remote activity or claims exist without a request")
            need(status == "pending_dispatch" and recorded_run is None and not evidence_verified,
                 "no request but declared dispatch/closure/evidence exists")
            need(admitted, "gate not admitted")
            need(private_head == base and state_revision == canonical,
                 "private or canonical base no longer equals admission")
            return result("REVIEW_BEFORE_DISPATCH",
                          "No matching request, run or claim observed; recheck head, authorization and budget at dispatch.")
        req = obj(request, "request")
        need(req.get("id") == operation_id and req.get("scope") == scope
             and req.get("canonical_revision") == canonical and req.get("private_base") == base,
             "request identity, scope or revisions conflict")
        commit = sha(req.get("commit"), "request.commit")
        need(admitted, "request exists without admitted gate")
        need(len(runs) <= 1, "multiple associated runs: investigate; never repeat")
        if not runs:
            need(not terminals and status != "closed" and recorded_run is None,
                 "claims or recorded run exist without observed run")
            return result("WAIT_FOR_REMOTE", "Request already exists; await or investigate its run; do not send another.")
        run = obj(runs[0], "run")
        run_id = positive_int(run.get("id"), "run.id")
        need(run.get("head_sha") == commit, "run head does not match request commit")
        need(positive_int(run.get("attempt"), "run.attempt") == 1, "retried run requires investigation")
        need(recorded_run in (None, run_id), "recorded run ID conflicts")
        run_status = run.get("status")
        need(run_status in ("queued", "in_progress", "requested", "waiting", "pending", "completed"),
             "unknown run status")
        if run_status != "completed":
            need(status != "closed" and not evidence_verified, "remote run active but closure/evidence recorded")
            return result("WAIT_FOR_REMOTE", "Existing run not terminal; do not resend.", run_id=run_id)
        need(run.get("conclusion") == "success", "remote run failed/cancelled/uncertain: preserve and inspect")
        need(flag(run.get("campaign_job_verified"), "campaign_job_verified"),
             "campaign job not confirmed (workflow success alone insufficient)")
        found = set()
        for item in terminals:
            terminal = obj(item, "terminal")
            pos = string(terminal.get("position"), "terminal.position")
            need(pos in positions and pos not in found, "unexpected or duplicate position")
            found.add(pos)
            need(terminal.get("run_id") == run_id and type(terminal.get("run_id")) is int, "terminal belongs to wrong run")
            sha(terminal.get("checkpoint"), "terminal.checkpoint")
            need(flag(terminal.get("integrity_verified"), "terminal.integrity_verified"), "checkpoint not verified")
            need(flag(terminal.get("is_terminal"), "terminal.is_terminal"), "position not terminal")
            need(not flag(terminal.get("pending"), "terminal.pending"), "unreconciled pending operation")
            string(terminal.get("outcome"), "terminal.outcome")
        need(found == set(positions), "terminal coverage incomplete: inspect missing positions")
        if status == "closed":
            need(recorded_run == run_id and evidence_verified,
                 "closure lacks verified matching run/evidence")
            return result("CONSISTENT_CLOSED", "Recorded closure matches verified remote terminal evidence.",
                          run_id=run_id, positions=len(found))
        return result("RECONCILE", "Existing run and terminals verified; update evidence/state, never dispatch again.",
                      run_id=run_id, positions=len(found))
    except (Invalid, TypeError) as exc:
        return result("BLOCK", str(exc))


def _unique_pairs(pairs: list[tuple[str, Any]]) -> dict:
    d: dict = {}
    for k, v in pairs:
        if k in d:
            raise Invalid(f"duplicate JSON key: {k}")
        d[k] = v
    return d


def _invalid_constant(value: str) -> None:
    raise Invalid(f"non-JSON constant: {value}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", help="JSON observation file ('-' for stdin)")
    args = parser.parse_args()
    try:
        body = sys.stdin.read() if args.snapshot == "-" else Path(args.snapshot).read_text(encoding="utf-8")
        snapshot = json.loads(body, object_pairs_hook=_unique_pairs, parse_constant=_invalid_constant)
        answer = reconcile(snapshot)
    except (OSError, UnicodeError, ValueError) as exc:
        answer = result("BLOCK", f"unreadable observation: {exc}")
    print(json.dumps(answer, ensure_ascii=False, indent=2, sort_keys=True))
    return EXIT[answer["decision"]]


if __name__ == "__main__":
    sys.exit(main())
