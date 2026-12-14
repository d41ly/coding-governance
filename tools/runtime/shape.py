#!/usr/bin/env python3
"""shape.py — the role harnesses' rows held to their stage rows, and each non-review act's shape-run row
(TOOL-dWellOiledMachine-19 S3, S6).

    python shape.py --check-rows [--points <path>]   one line per finding, then `<n> row(s) · <m> finding(s)`
    python shape.py row <act>                        one `shape-run <written|skipped|refused> · ...` line
    python shape.py --fixture [--plant <case>]       every case of PLANTS over scratch repositories, or one

THE ROWS (S3) are the `[[adapter]]` rows at `point.role-harnesses` in this kit's `points.toml`: `script`, spelled as
a `harness` token of the roles kit's `workflows.toml`, and `fan`, the most agents the script spawns at each stage
key. A DECLARED HARNESS is the `/`-bearing token of each `workflows.toml` entry whose `driver` is `workflow`.
`check_role_harness_rows` names a declared harness with no row, a row whose script is no declared harness, and each
stage key whose row `fan` differs from the `fan` `handoff.py stage-rows <stem>` prints for it, the kind default
applied; that verb runs as a bounded process through `supervise.run_kit_tool`, since a kit imports no sibling kit.
Exit 0 no finding · 1 a finding · 2 the registry or the table unread. `read_harness_fan` gives act_binding.py's
facts the row of a call's target (S4).

THE ROW (S6) is written once per non-review act whose named call carries `shape`: an act whose `shape-workflow`'s
`kind` in `workflows.toml` is not `panel`, the kind whose harness writes its own `review-shape` line. It runs the
record door, `gov_record.py new shape-run --act <act> --build <build> --unit <anchor>` with `Workflow`, `Shape`,
`Shape-match` (`yes`, or the parts the reconcile and `<act>.shape-mismatch.json` name), `Agents`, `Efforts` (each
level and its agents' count), `Out-tokens` (their `tokens` summed, `unknown` where one holds none), the door
writing `Kind`, `Act` and `Caused-by`, the anchor `act.resolve_act_anchor` answers. A door exit 0 writes
`<act>.shape-run` beside the named call, so a second run makes no call; the door's own idempotence covers a run on
another node. A transcript this node does not hold writes no row.

WHAT IT DOES NOT CHECK: that a script spawns no more than its row's `fan`, which the reconcile reads after the
run; a declared harness whose entries have no stage rows, whose row `fan` is compared with nothing; a workflow
entry of the overlay, since the table read is the kit's own file; a row's `grant`, `grants.py`'s.
"""
from __future__ import annotations

import json
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib
import uuid

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act as act_mod  # noqa: E402
import act_binding  # noqa: E402
import points  # noqa: E402

SAY = "shape"
POINT = "point.role-harnesses"
REVIEW_KIND = "panel"


# ------------------------------------------------------------------------------------------ the rows
def read_declared_workflows(here=HERE) -> dict:
    """`{workflow name: {"kind", "script"}}` of the roles kit's `workflows.toml` entries whose `driver` is
    `workflow`, `script` the `/`-bearing token of the entry's `harness`; LookupError or OSError where unread."""
    import launch
    table = launch.resolve_kit_dir("roles", "workflows.toml", here) / "workflows.toml"
    out = {}
    for w in tomllib.loads(table.read_text(encoding="utf-8")).get("workflow") or []:
        token = next((t for t in str(w.get("harness", "")).split() if "/" in t), None)
        if isinstance(w, dict) and w.get("driver") == "workflow" and token:
            out[w.get("name")] = {"kind": w.get("kind"), "script": token}
    return out


def read_harness_rows(path=None) -> list:
    """The `[[adapter]]` rows at `point.role-harnesses` of the registry, this kit's `points.toml` by default."""
    return [a for a in points.read_points(path)[1] if a.get("point") == POINT]


def read_harness_fan(target, path=None):
    """The `fan` map of the row whose script's file stem is `target`'s, or None: no such row, or an unread file."""
    stem = pathlib.PurePosixPath(str(target or "")).stem
    try:
        rows = read_harness_rows(path)
    except (OSError, tomllib.TOMLDecodeError):
        return None
    row = next((r for r in rows if pathlib.PurePosixPath(str(r.get("script", ""))).stem == stem), None)
    return row["fan"] if row and isinstance(row.get("fan"), dict) else None


def check_role_harness_rows(repo, path=None, here=HERE):
    """S3: `(row count, findings)` of the role-harness rows against the declared harnesses and their stage rows."""
    rows = read_harness_rows(path)
    declared = {w["script"] for w in read_declared_workflows(here).values()}
    found = [f"harness {s} is declared and has no {POINT} row" for s in sorted(declared - {r.get("script") for r in rows})]
    for r in rows:
        name, script, fan = r.get("name"), r.get("script"), r.get("fan")
        if script not in declared:
            found.append(f"row {name} names {script}, which no workflow's harness is")
            continue
        if not (isinstance(fan, dict) and all(isinstance(v, int) and v > 0 for v in fan.values())):
            found.append(f"row {name} fan is not a map of stage key to a positive integer")
            continue
        try:
            entries = act_binding.read_stage_rows(script, repo, here)
        except act_binding.NamedCallRefused as exc:
            found.append(f"row {name} · {exc}")
            continue
        for wf, entry in sorted(entries.items()):
            for key, stage in sorted(((entry or {}).get("keys") or {}).items()):
                if fan.get(key) != (stage or {}).get("fan"):
                    found.append(f"row {name} fan {key} is {fan.get(key)}, and {wf}'s stage row says {stage.get('fan')}")
    return len(rows), found


# ------------------------------------------------------------------------------------------ the row
def render_efforts(agents) -> str:
    """`<level>=<n>, ...` of the agents' efforts, sorted, `none` for an agent recording none."""
    seen = {}
    for a in agents:
        seen[str(a.get("effort") or "none")] = seen.get(str(a.get("effort") or "none"), 0) + 1
    return ", ".join(f"{k}={n}" for k, n in sorted(seen.items())) or "none"


def write_shape_row(act, repo=None, here=HERE, anchor=None, runs=None, differs=None) -> str:
    """S6: the act's shape-run row through the record door, once -> `shape-run written|skipped|refused · <why>`.
    `runs` and `differs` are the reconcile's, read here where not handed; `anchor` the act's build's anchor
    unit, `act.resolve_act_anchor` where not handed."""
    import supervise
    named = act_binding.read_named_call(act, repo) or {}
    if not named.get("shape"):
        return "shape-run skipped · the named call carries no shape"
    try:
        kind = (read_declared_workflows(here).get(named.get("shape-workflow")) or {}).get("kind")
    except (LookupError, OSError, tomllib.TOMLDecodeError) as exc:
        return f"shape-run refused · workflows.toml unread: {exc}"[:300]
    if kind == REVIEW_KIND:
        return f"shape-run skipped · {named.get('shape-workflow')} is a {REVIEW_KIND}, whose harness writes its row"
    acts = act_mod.resolve_acts_dir(repo)
    marker = acts / f"{act}.shape-run"
    if marker.exists():
        return f"shape-run skipped · written already: {marker.as_posix()}"
    try:
        if runs is None:
            runs, why = act_binding.read_act_runs(act, repo, here)
            if not runs and why != act_binding.NO_RUN:
                return f"shape-run skipped · {why}"
        if differs is None:
            differs = act_binding.check_shape_agents(runs, named.get("shape-parts"))
        anchor = anchor or act_mod.resolve_act_anchor(named.get("build"), repo)
    except (act_binding.NamedCallRefused, ValueError, OSError) as exc:
        return f"shape-run refused · {exc}"[:300]
    try:
        held = json.loads((acts / f"{act}.shape-mismatch.json").read_text(encoding="utf-8")).get("parts") or []
    except (OSError, ValueError, AttributeError):
        held = []
    parts = [p for p in ("roles", "efforts", "fan", "shape") if p in set(differs) | set(held)]
    agents = [a for run in runs.values() for a in run if isinstance(a, dict)]
    tokens = [a.get("tokens") for a in agents]
    fields = (("Workflow", named["shape-workflow"]), ("Shape", named["shape"]),
              ("Shape-match", " ".join(parts) or "yes"), ("Agents", str(len(agents))),
              ("Efforts", render_efforts(agents)),
              ("Out-tokens", str(sum(tokens)) if all(isinstance(t, int) for t in tokens) else "unknown"))
    rc, out, err = supervise.run_kit_tool(here, "memory-tree", "gov_record.py", [
        "new", "shape-run", "--act", act, "--build", named.get("build"), "--unit", anchor,
        *(x for k, v in fields for x in ("--field", f"{k}={v}"))], repo or ".")
    said = ((out + err).strip().splitlines() or [f"exit {rc}"])[-1]
    if rc != 0:
        return f"shape-run refused · the record door exited {rc}: {said}"[:300]
    marker.write_text(said + "\n", encoding="utf-8", newline="\n")
    return f"shape-run written · {said}"[:300]


# ------------------------------------------------------------------------------------------ the fixture
STUB_DOOR = '''import json, pathlib, sys
with open(pathlib.Path(__file__).with_name("door-calls.jsonl"), "a", encoding="utf-8") as fh:
    fh.write(json.dumps(sys.argv[1:]) + "\\n")
print("written memory/builds/fx/build/stub.md key stub")
'''
ROLE_KITS = (("roles", "handoff.py"), ("memory-tree", "id_grammar.py"), ("loop", "loop_lib.py"), ("policy", "policy.py"))


def resolve_target(name) -> str:
    """The harness script `name` as the repository-relative path a work order's `script` names."""
    import launch
    wf = launch.resolve_kit_dir("workflows", name, HERE)
    return f"{HERE.parent.name}/{wf.name}/{name}"


def run_shape_verb(fx, *args):
    """The copied roles kit's `handoff.py <args>` in the fixture repository -> (exit, stdout stripped)."""
    import launch
    kit = fx.repo / launch.resolve_kit_dir("roles", "handoff.py", HERE).name
    p = subprocess.run([sys.executable, str(kit / "handoff.py"), *args], cwd=str(fx.repo), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=300)
    return p.returncode, p.stdout.strip()


def run_plant_digest():
    """AC1: the digest twice the same, the named call carrying it, and a changed stage fan moving it."""
    import launch
    fx = act_binding.Fixture(script=False, kits=ROLE_KITS)
    try:
        a = run_shape_verb(fx, "shape-digest", "tier2-review", "closing-review")
        b = run_shape_verb(fx, "shape-digest", "tier2-review", "closing-review")
        act = "act-" + uuid.uuid4().hex[:12]
        act_binding.write_named_call(act, act_binding.FX_BUILD, {"script": resolve_target("tier2-review.js"),
                                     "workflow": "closing-review", "task-sha": act_binding.FX_TASK}, fx.repo, fx.kit)
        named = act_binding.read_named_call(act, fx.repo) or {}
        table = fx.repo / launch.resolve_kit_dir("roles", "workflows.toml", HERE).name / "workflows.toml"
        text = table.read_text(encoding="utf-8")
        at = text.index('name = "closing-review"')
        cut = text.index("fan = ", at)
        end = text.index("\n", cut)
        table.write_text(text[:cut] + f"fan = {int(text[cut + 6:end]) + 1}" + text[end:], encoding="utf-8")
        c = run_shape_verb(fx, "shape-digest", "tier2-review", "closing-review")
        return [("AC1 shape-digest prints the same 12 hex twice", a[0] == 0 and a == b
                 and re.fullmatch(r"[0-9a-f]{12}", a[1]) is not None, (a, b)),
                ("AC1 the named call written for that workflow carries it", named.get("shape") == a[1], named),
                ("AC1 one stage's fan changed in the scratch copy prints another", c[0] == 0 and c[1] != a[1]
                 and re.fullmatch(r"[0-9a-f]{12}", c[1]) is not None, (a, c))]
    finally:
        fx.remove()


def run_plant_check_rows():
    """AC2: the tree's rows clean; a removed row, an unknown script and a differing fan each named, exit 1."""
    def run(*args):
        p = subprocess.run([sys.executable, str(HERE / "shape.py"), "--check-rows", *args], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=300)
        return p.returncode, p.stdout
    rc, out = run()
    cases = [("AC2 over the tree it prints 3 row(s) · 0 finding(s), exit 0",
              rc == 0 and out.strip().endswith("3 row(s) · 0 finding(s)"), (rc, out))]
    text = (HERE / "points.toml").read_text(encoding="utf-8")
    unit = text.index('name = "unattended-unit"')
    start, end = text.rindex("[[adapter]]", 0, unit), text.find("[[", unit)
    planted = (text[:start] + (text[end:] if end != -1 else "")).replace("fan = { builder = 1, disposal = 1,",
                                                                         "fan = { builder = 2, disposal = 1,")
    planted += ('\n[[adapter]]\npoint = "point.role-harnesses"\nname = "nosuch"\nscript = "{prefix}/workflows/nosuch.js"\n'
                'fan = { x = 1 }\ntenancy = "local"\nretention = "none"\nregion = "local"\n'
                'grant = { service = "local", scopes = [], secret = "anonymous" }\n')
    fx = act_binding.Fixture(script=False)
    try:
        doctored = fx.top / "points.toml"
        doctored.write_text(planted, encoding="utf-8")
        rc, out = run("--points", str(doctored))
    finally:
        fx.remove()
    cases.append(("AC2 a row removed, an unknown script and a differing fan exit 1, naming each",
                  rc == 1 and "unattended-unit.js is declared and has no" in out and "row nosuch names" in out
                  and "row unattended-build fan builder is 2" in out and "3 finding(s)" in out, (rc, out)))
    return cases


def run_plant_builder_as_reviewer():
    """AC3, AC4: the named closing-review call with diffFinder as gov-builder at low is denied naming roles and
    efforts; under `record` it is allowed and the mismatch file names both."""
    target = resolve_target("tier2-review.js")
    probe = act_binding.Fixture(script=False)
    try:
        parts = act_binding.read_shape(target, "closing-review", probe.repo)["shape-parts"]
    finally:
        probe.remove()
    roles = dict(parts["roles"], diffFinder="gov-builder")
    efforts = {k: "low" for k in parts["efforts"]}
    fx = act_binding.Fixture(kits=(("policy", "policy-mirror.js"),),
                             extra={"script": target, "workflow": "closing-review", "roles": roles, "efforts": efforts})
    try:
        call = fx.build_workflow(script=target)
        refused = fx.run_pack("PermissionRequest", call)
        first = (refused.stderr or "").splitlines()[:1] or [""]
        unadmitted = not (act_mod.resolve_acts_dir(fx.repo) / f"{fx.act}.admitted").exists()
        fx.write_policy("record")
        allowed = fx.run_pack("PermissionRequest", call)
        held = act_mod.resolve_acts_dir(fx.repo) / f"{fx.act}.shape-mismatch.json"
        try:
            mismatch = json.loads(held.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            mismatch = None
        return [("AC3 under refuse the call is denied by the shape rule naming roles and efforts, and not fan",
                 act_binding.check_denied(refused, "shape", "roles") and "efforts" in first[0] and "fan" not in first[0]
                 and unadmitted, refused.stderr),
                ("AC4 under record the call is allowed and the mismatch file names roles and efforts",
                 act_binding.check_allowed(allowed) and isinstance(mismatch, dict)
                 and mismatch.get("parts") == ["roles", "efforts"], (allowed.stdout, allowed.stderr, mismatch))]
    finally:
        fx.remove()


def run_plant_reconcile_shape():
    """AC5: a run matching E and F reconciles clean; one agent at another effort is void under refuse, naming
    `shape efforts differs`, and stands under record."""
    import os
    fx = act_binding.Fixture(script=False)
    saved = os.environ.get("CLAUDE_CONFIG_DIR")
    cfg = fx.top / "cfg"
    os.environ["CLAUDE_CONFIG_DIR"] = str(cfg)
    target = resolve_target("tier2-review.js")
    try:
        parts = act_binding.read_shape(target, "closing-review", fx.repo)["shape-parts"]
        level = {r: parts["efforts"][k] for k, r in parts["roles"].items() if k in parts["efforts"]}
        agents = [(r, level[r], 10) for k, r in sorted(parts["roles"].items()) if k in parts["fan"]
                  for _ in range(parts["fan"][k])]
        other = "low" if agents[0][1] != "low" else "high"

        def run(label, runs):
            act, sid = "act-" + uuid.uuid4().hex[:12], str(uuid.uuid4())
            act_mod.write_act_pending({"act": act, "item": "i", "work-order": "k·task-sha x", "harness": "claude-code",
                                       "session": sid, "node": "a", "cause": "k", "epoch": "4",
                                       "transcript": f"claude-code:{sid}", "state": "ended"}, fx.repo)
            act_binding.write_named_call(act, act_binding.FX_BUILD, {"script": target, "workflow": "closing-review",
                                                                     "task-sha": act_binding.FX_TASK}, fx.repo)
            act_binding.write_session_plant(cfg, sid, {"wf_01": runs})
            return act_binding.run_reconcile(act, fx.repo)
        wrong = [(agents[0][0], other, 10)] + agents[1:]
        clean = run("clean", agents)
        refuse = run("refuse", wrong)
        fx.write_policy("record")
        record = run("record", wrong)
        return [("AC5 agents matching E and F reconcile clean", clean[0] == "clean" and "shape" not in
                 clean[1].split(" · shape-run")[0], clean),
                ("AC5 one agent at another effort is void under refuse, naming shape efforts differs",
                 refuse[0] == "void" and "shape efforts differs" in refuse[1], refuse),
                ("AC5 ...and stands under record, naming it", record[0] == "clean" and "shape efforts differs" in record[1],
                 record)]
    finally:
        if saved is None:
            os.environ.pop("CLAUDE_CONFIG_DIR", None)
        else:
            os.environ["CLAUDE_CONFIG_DIR"] = saved
        fx.remove()


def run_plant_row():
    """AC6: a per-unit act's row reaches the stubbed door once with every field; a second run and a panel act
    make no call."""
    import launch
    import os
    fx = act_binding.Fixture(script=False, kits=ROLE_KITS)
    saved = os.environ.get("CLAUDE_CONFIG_DIR")
    cfg = fx.top / "cfg"
    os.environ["CLAUDE_CONFIG_DIR"] = str(cfg)
    door = fx.repo / launch.resolve_kit_dir("memory-tree", "gov_record.py", HERE).name / "gov_record.py"
    door.write_text(STUB_DOOR, encoding="utf-8")
    log = door.with_name("door-calls.jsonl")
    try:
        def write_plant(script, workflow, agents):
            act, sid = "act-" + uuid.uuid4().hex[:12], str(uuid.uuid4())
            act_mod.write_act_pending({"act": act, "item": "i", "work-order": "k·task-sha x", "harness": "claude-code",
                                       "session": sid, "node": "a", "cause": "k", "epoch": "4",
                                       "transcript": f"claude-code:{sid}", "state": "ended"}, fx.repo)
            act_binding.write_named_call(act, act_binding.FX_BUILD, {"script": resolve_target(script),
                                         "workflow": workflow, "task-sha": act_binding.FX_TASK}, fx.repo, fx.kit)
            act_binding.write_session_plant(cfg, sid, {"wf_01": agents})
            return act, act_binding.read_named_call(act, fx.repo) or {}

        def read_door_calls():
            try:
                return [json.loads(ln) for ln in log.read_text(encoding="utf-8").splitlines() if ln.strip()]
            except OSError:
                return []
        act, named = write_plant("unattended-unit.js", "build", [])
        level = named["shape-parts"]["efforts"]["builder"]
        act, named = write_plant("unattended-unit.js", "build", [("gov-builder", level, 512)])
        one = write_shape_row(act, fx.repo, fx.kit, anchor="TOOL-fx-1")
        got = read_door_calls()
        two = write_shape_row(act, fx.repo, fx.kit, anchor="TOOL-fx-1")
        pact, _pn = write_plant("tier2-review.js", "closing-review", [])
        panel = write_shape_row(pact, fx.repo, fx.kit, anchor="TOOL-fx-1")
        want = ["new", "shape-run", "--act", act, "--build", act_binding.FX_BUILD, "--unit", "TOOL-fx-1",
                "--field", "Workflow=build", "--field", f"Shape={named['shape']}", "--field", "Shape-match=yes",
                "--field", "Agents=1", "--field", f"Efforts={level}=1", "--field", "Out-tokens=512"]
        return [("AC6 a per-unit act's row reaches the door once, act form, every field", one.startswith(
                 "shape-run written") and got == [want], (one, got)),
                ("AC6 a second run makes no call", two.startswith("shape-run skipped") and read_door_calls() == got, (two, read_door_calls())),
                ("AC6 a panel act makes none", panel.startswith("shape-run skipped") and read_door_calls() == got, panel)]
    finally:
        if saved is None:
            os.environ.pop("CLAUDE_CONFIG_DIR", None)
        else:
            os.environ["CLAUDE_CONFIG_DIR"] = saved
        fx.remove()


PLANTS = {"digest": run_plant_digest, "check-rows": run_plant_check_rows,
          "builder-as-reviewer": run_plant_builder_as_reviewer, "reconcile-shape": run_plant_reconcile_shape,
          "row": run_plant_row}


def run_fixture(plant=None) -> int:
    """Each plant: one `shape: ok|FAIL · <plant> · <case>` line per check; exit 0 or 1."""
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        try:
            results = PLANTS[name]()
        except Exception as exc:  # noqa: BLE001 — a plant that raised is a failed case, named
            results = [(f"{name} ran", False, f"{type(exc).__name__}: {exc}")]
        for case, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {name} · {case}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(argv[2] if len(argv) == 3 else None)
    if argv[:1] == ["--check-rows"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--points")):
        try:
            n, found = check_role_harness_rows(".", pathlib.Path(argv[2]) if len(argv) == 3 else None)
        except (OSError, LookupError, tomllib.TOMLDecodeError) as exc:
            print(f"{SAY} — refused · {exc}", file=sys.stderr)
            return 2
        for f in found:
            print(f"{SAY}: {f}")
        print(f"{SAY}: {n} row(s) · {len(found)} finding(s)")
        return 1 if found else 0
    if argv[:1] == ["row"] and len(argv) == 2:
        try:
            line = write_shape_row(argv[1])
        except (ValueError, OSError) as exc:
            print(f"{SAY} — refused · {exc}", file=sys.stderr)
            return 2
        print(line)
        return 1 if line.startswith("shape-run refused") else 0
    print("usage: python shape.py --check-rows [--points <path>] | row <act> | --fixture [--plant <case>]",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
