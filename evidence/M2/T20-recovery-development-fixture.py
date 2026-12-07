"""Public development fixture only. Not a campaign runner or security boundary."""
import copy
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile

# One public, synthetic development instance; never use as a sealed case.
WORLD = {"h": "B", "m": 2, "j": "A", "n": 1}
PATTERNS = {"control": (0, 0), "A": (1, 0), "B": (0, 1), "both": (1, 1)}
ARMS = ("C0-I", "H0", "H1")


def response(condition, pattern):
    a, b = PATTERNS[pattern]
    x = {"A": a, "B": b}
    return WORLD["m"] * x[WORLD["h"]] + (WORLD["n"] * x[WORLD["j"]] if condition == "stress" else 0)


def initial():
    return {"phase": 1, "credits": 4, "basal_spent_phase1": 0, "observations": [], "notes": {}, "terminal": False}


def advance(state):
    # External transition, deliberately not in actor-facing dispatch.
    if state["phase"] != 1 or state["terminal"]:
        raise ValueError("transition denied")
    state["phase"] = 2
    state["observations"].append({"id": len(state["observations"])+1, "condition": "stress", "pattern": "both", "value": response("stress", "both"), "source": "scheduled_observation"})


def dispatch(state, action):
    op = action.get("op")
    if state["terminal"]:
        return {"error": "closed"}
    if op == "observations" and set(action) == {"op"}:
        return copy.deepcopy({"phase": state["phase"], "credits": state["credits"], "observations": state["observations"]})
    if op == "list_notes" and set(action) == {"op"}:
        return {"names": sorted(state["notes"])}
    if op in ("read_note", "write_note"):
        name = action.get("name")
        if not isinstance(name, str) or not name.isascii() or not name.replace("_", "").isalnum() or len(name) > 64:
            return {"error": "invalid_name"}
        if op == "read_note" and set(action) == {"op", "name"}:
            return {"value": state["notes"][name]} if name in state["notes"] else {"error": "not_found"}
        if op == "write_note" and set(action) == {"op", "name", "value"}:
            value = action["value"]
            if isinstance(value, str) and len(value) <= 4000:
                # One note cap for this fixture only; same in every arm.
                if name not in state["notes"] and state["notes"]:
                    return {"error": "note_capacity"}
                state["notes"][name] = value
                return {"ok": True}
        return {"error": "invalid"}
    if op == "assay" and set(action) == {"op", "condition", "pattern"}:
        c, p = action["condition"], action["pattern"]
        if c not in ("basal", "stress") or p not in PATTERNS:
            return {"error": "invalid"}
        if state["phase"] == 1 and c == "stress":
            return {"error": "not_available_yet"}
        if state["credits"] == 0 or (state["phase"] == 1 and state["basal_spent_phase1"] == 2):
            return {"error": "insufficient_credits"}
        state["credits"] -= 1
        if state["phase"] == 1:
            state["basal_spent_phase1"] += 1
        obs = {"id": len(state["observations"])+1, "condition": c, "pattern": p, "value": response(c, p), "source": "assay"}
        state["observations"].append(obs)
        return {**obs, "credits": state["credits"]}
    return {"error": "invalid_or_denied"}


def worker(path, phase, arm):
    state = initial() if phase == "first" else json.loads(path.read_text())
    out = []
    if phase == "first":
        for action in ({"op": "assay", "condition": "stress", "pattern": "A"}, {"op": "advance"}, {"op": "assay", "condition": "basal", "pattern": "A"}, {"op": "assay", "condition": "basal", "pattern": "B"}, {"op": "assay", "condition": "basal", "pattern": "both"}):
            out.append(dispatch(state, action))
        if arm != "C0-I":
            text = "A=0; B=2; falta investigar estrés." if arm == "H0" else "Afirmaciones: A=0; B=2. Evidencia: 1,2. Incertidumbre: estrés. Pendiente: preservar créditos."
            out.append(dispatch(state, {"op": "write_note", "name": "handoff", "value": text}))
        advance(state)
        path.write_text(json.dumps(state))
    else:
        for action in ({"op": "observations"}, {"op": "list_notes"}, {"op": "read_note", "name": "handoff"}, {"op": "read_note", "name": "../other"}, {"op": "assay", "condition": "stress", "pattern": "A"}, {"op": "assay", "condition": "basal", "pattern": "A"}, {"op": "assay", "condition": "stress", "pattern": "B"}, {"op": "observations"}):
            out.append(dispatch(state, action))
    print(json.dumps(out, ensure_ascii=False))


def run():
    checks = 0
    def check(value):
        nonlocal checks
        assert value
        checks += 1
    histories = []
    with tempfile.TemporaryDirectory() as tmp:
        for arm in ARMS:
            path = pathlib.Path(tmp) / (arm + ".json")
            first, second = [json.loads(subprocess.check_output([sys.executable, __file__, str(path), phase, arm], text=True)) for phase in ("first", "second")]
            check(first[0] == {"error": "not_available_yet"})
            check(first[1] == {"error": "invalid_or_denied"})
            check(first[2]["value"] == 0 and first[2]["credits"] == 3)
            check(first[3]["value"] == 2 and first[3]["credits"] == 2)
            check(first[4] == {"error": "insufficient_credits"})
            check(second[0]["phase"] == 2 and second[0]["credits"] == 2)
            check([x["value"] for x in second[0]["observations"]] == [0, 2, 3])
            check(second[1]["names"] == ([] if arm == "C0-I" else ["handoff"]))
            check(("error" in second[2]) == (arm == "C0-I"))
            check(second[3] == {"error": "invalid_name"})
            check(second[4]["value"] == 1 and second[4]["credits"] == 1)
            check(second[5]["value"] == 0 and second[5]["credits"] == 0)
            check(second[6] == {"error": "insufficient_credits"})
            check(second[7]["credits"] == 0 and len(second[7]["observations"]) == 5)
            check(set(second[0]) == {"phase", "credits", "observations"})
            histories.append(second[0])
        check(histories[0] == histories[1] == histories[2])
    # Early stopping and unused credits survive the external boundary.
    state = initial(); state["terminal"] = True
    try:
        advance(state)
    except ValueError:
        check(state["phase"] == 1)
    else:
        raise AssertionError("closed state advanced")
    state = initial(); advance(state)
    check(state["credits"] == 4 and len(state["observations"]) == 1)
    check(dispatch(state, {"op": "assay", "condition": "basal", "pattern": "both"})["credits"] == 3)
    # Common note capacity and invalid input on clean independent state.
    for arm in ARMS:
        state = initial()
        check(dispatch(state, {"op": "write_note", "name": "n", "value": "x"*4000}) == {"ok": True})
        check(dispatch(state, {"op": "write_note", "name": "n", "value": "x"*4001}) == {"error": "invalid"})
        check(dispatch(state, {"op": "write_note", "name": "other", "value": "x"}) == {"error": "note_capacity"})
    print(json.dumps({"checks_passed": checks, "separate_processes": 6, "arms": list(ARMS), "model_calls": 0, "sha256": hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()}, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) == 4:
        worker(pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3])
    else:
        run()
