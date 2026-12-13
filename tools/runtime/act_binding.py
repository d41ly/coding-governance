#!/usr/bin/env python3
"""act_binding.py — the act's named call, the epoch the node holds, the facts each gated call is decided on, and
the reconcile of the agents an admitted script spawned (TOOL-dWellOiledMachine-7).

    python act_binding.py facts <session id> <act>    one JSON object: the facts act-binding.js decides on
    python act_binding.py reconcile <act>             one `reconcile —` line: exit 0 clean · 1 void
    python act_binding.py --fixture [--plant <case>]  every case of PLANTS over scratch repositories, or one

THE NAMED CALL (S1) is `<git-common-dir>/gov/acts/<act>.named.json`, written once by `write_named_call` before the
act session starts: `act`, `build`, `tool` (`Workflow` where the work order carries `script`, else `none`),
`target` (the script's path from the repository top, `none` without one), `workflow` (the sorted names of the
workflow entries whose harness is that script, as the roles kit's `handoff.py stage-rows <stem>` prints them,
run as a bounded process; a refusal there refuses the named call and no act is launched), `args-sha` (the first
12 hex of the SHA-256 of the harness args, `returns` left out, as sorted compact JSON), `task-sha` and `allow`,
the work order's permission-rule entries. It returns the harness args with `act` added.

THE HELD EPOCH (S2) is the second line, `epoch <n>`, of the supervisor's pid file; `read_held_epoch` answers
`none` where no pid file or no such line names one, so a call before the supervisor's own write is denied.

THE FACTS (S3) are read once per gated call: the session binding's `act`, the act's published binding with its
source, the held epoch of the named call's build, the named call, and whether `<act>.admitted` exists.

THE RECONCILE (S6, S7) reads the act session's transcript through the `session_glob_py` block `trace.py`
carries, its Workflow runs as the run directories under its `subagents/workflows/`, each run's started agents
and their `type` through `handoff.py agents --run <run-id> --session <file> --json`, and the declared count of
each role from `handoff.py stage-rows`: per workflow entry the sum of its stages' `fan` for that role, then
the largest over the entries, since an act runs one entry and its args do not say which. It answers `void`
when an agent's type is no stage's role (a null type included), when a role's agents outnumber its declared
count, when the session holds more than one run, or when a verb it runs refuses; else `clean`.

WHAT IT DOES NOT CHECK: the args the act session's prompt hands its Workflow, which `launch.py`'s
`render_session_text` renders before the act id is minted and so without `act`; until that renderer takes the
named call's args, a Workflow act's call is denied by S4's fourth rule, failing closed. A transcript this node
does not hold, which reconciles `clean` with 0 agents as a missing run directory does. A stage with no `fan`,
counted as one agent. Non-ASCII or float args, whose JSON the JavaScript side may spell otherwise.
"""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import uuid

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act as act_mod  # noqa: E402
import bindings  # noqa: E402
import returns  # noqa: E402
import session_binding  # noqa: E402

SAY = "act-binding"
NONE = "none"
WORKFLOW = "Workflow"
SLUG_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")


class NamedCallRefused(Exception):
    """`write_named_call`'s refusal, exit 3 at its caller: no act is launched."""
    code = 3


# ------------------------------------------------------------------------------------------ the named call
def derive_args_sha(args) -> str:
    """The first 12 hex of the SHA-256 of `args` without `returns`, sorted keys and compact separators."""
    body = {k: v for k, v in args.items() if k != "returns"}
    text = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def resolve_top(repo=None) -> pathlib.Path:
    p = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=repo, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=60)
    if p.returncode != 0 or not p.stdout.strip():
        raise ValueError(f"{SAY} — refused · no git work tree at {repo or os.getcwd()}")
    return pathlib.Path(p.stdout.strip())


def resolve_named_path(act, repo=None) -> pathlib.Path:
    if not act_mod.ACT_RE.fullmatch(str(act)):
        raise ValueError(f"{SAY} — refused · {str(act)[:40]!r} is not an act id")
    return act_mod.resolve_acts_dir(repo) / f"{act}.named.json"


def read_named_call(act, repo=None):
    """The named call of `act` as a dict, or None where none parses."""
    try:
        doc = json.loads(resolve_named_path(act, repo).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return doc if isinstance(doc, dict) else None


def read_stage_rows(target, repo, here=HERE) -> dict:
    """`handoff.py stage-rows <stem>` of the script `target`, run as a bounded process -> its JSON object;
    NamedCallRefused naming the refusal."""
    import supervise   # here, not at the top: supervise imports this module
    stem = pathlib.PurePosixPath(target).stem
    rc, out, err = supervise.run_kit_tool(here, "roles", "handoff.py", ["stage-rows", stem], repo)
    try:
        rows = json.loads(out) if rc == 0 else None
    except ValueError:
        rows = None
    if not isinstance(rows, dict):
        why = (err.strip().splitlines() or [f"exit {rc}"])[-1]
        raise NamedCallRefused(f"handoff.py stage-rows {stem} refused: {why}"[:300])
    return rows


def write_named_call(act, build, work_order, repo=None, here=HERE) -> dict:
    """S1: write `<act>.named.json` once -> the harness args with `act` added. NamedCallRefused where the stage
    rows' verb refuses, the script sits outside the repository or the act is named already."""
    if not SLUG_RE.fullmatch(str(build)):
        raise NamedCallRefused(f"build {str(build)[:40]!r} is not a slug")
    path = resolve_named_path(act, repo)
    script = work_order.get("script")
    if script:
        top = resolve_top(repo)
        p = pathlib.Path(str(script))
        try:
            target = (p.resolve().relative_to(top.resolve()) if p.is_absolute() else pathlib.PurePosixPath(
                str(script).replace("\\", "/"))).as_posix()
        except ValueError:
            raise NamedCallRefused(f"script {script} sits outside {top.as_posix()}") from None
        workflow = sorted(read_stage_rows(target, repo, here))
    else:
        target, workflow = NONE, []
    # ponytail: the fields render_session_text hands an in-session act's Workflow, plus `act`; one renderer
    # once launch.py takes these args (see WHAT IT DOES NOT CHECK).
    args = {"item": work_order.get("item"), "role": work_order.get("role"), "text": work_order.get("text"),
            "schema": work_order.get("schema"), "act": act}
    if work_order.get("returns") is not None:
        args["returns"] = work_order["returns"]
    allow = work_order.get("allow") or []
    if not isinstance(allow, list) or not all(isinstance(r, str) and r for r in allow):
        raise NamedCallRefused("allow is not a list of permission-rule entries")
    doc = {"act": act, "build": build, "tool": WORKFLOW if script else NONE, "target": target, "workflow": workflow,
           "args-sha": derive_args_sha(args), "task-sha": str(work_order.get("task-sha") or NONE), "allow": allow}
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(path, "x", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(doc, indent=2) + "\n")
    except FileExistsError:
        raise NamedCallRefused(f"{act} is named already: {path.as_posix()}") from None
    return args


# ------------------------------------------------------------------------------------------ the held epoch
def read_held_epoch(slug, repo=None) -> str:
    """S2: the `epoch <n>` line of the supervisor's pid file of `slug`, or `none`."""
    import supervise
    if not SLUG_RE.fullmatch(str(slug)):
        return NONE
    try:
        lines = supervise.resolve_pid_path(repo or os.getcwd(), slug).read_text(encoding="utf-8").splitlines()
    except (OSError, ValueError):
        return NONE
    for line in lines[1:]:
        key, _sep, value = line.strip().partition(" ")
        if key == "epoch" and value.isdigit():
            return value
    return NONE


# ------------------------------------------------------------------------------------------ the facts
def read_act_facts(sid, act, repo=None) -> dict:
    """S3: what act-binding.js decides one gated call on."""
    repo = repo or os.getcwd()
    top = resolve_top(repo)
    try:
        held = session_binding.read_binding(sid, repo)
    except (session_binding.Refused, ValueError, OSError):
        held = None
    session_act = held[0].get("act") if held else None
    named, admitted, binding = None, None, {"source": "malformed", "epoch": None}
    if act_mod.ACT_RE.fullmatch(str(act)):
        got = bindings.read_binding(repo, act)
        binding = {"source": got["source"], "epoch": (got["fields"] or {}).get("epoch")}
        named = read_named_call(act, repo)
        admitted = act_mod.resolve_acts_dir(repo) / f"{act}.admitted"
    build = named.get("build") if named else None
    return {"act": act, "session-act": None if session_act in (None, NONE) else session_act, "binding": binding,
            "held-epoch": read_held_epoch(build, repo) if build else NONE, "named": named,
            "admitted": bool(admitted and admitted.exists()), "admitted-path": admitted.as_posix() if admitted else None,
            "top": top.as_posix()}


# ------------------------------------------------------------------------------------------ the reconcile
def derive_declared_counts(rows) -> dict:
    """S6: `{role: count}`, per entry the sum of its stages' `fan` for the role (one where none), the largest
    over the entries."""
    counts = {}
    for entry in (rows or {}).values():
        per = {}
        for stage in ((entry or {}).get("keys") or {}).values():
            role, fan = (stage or {}).get("role"), (stage or {}).get("fan")
            if isinstance(role, str):
                per[role] = per.get(role, 0) + (fan if isinstance(fan, int) and fan > 0 else 1)
        for role, n in per.items():
            counts[role] = max(counts.get(role, 0), n)
    return counts


def check_reconcile(runs, declared):
    """S7: `(verdict, agents, reasons)` of `runs`, `{run id: [agent objects]}`, against `declared`."""
    reasons = [f"{len(runs)} runs in one act session"] if len(runs) > 1 else []
    agents = [a for run in runs.values() for a in run]
    seen = {}
    for a in agents:
        kind = a.get("type") if isinstance(a, dict) else None
        if kind in declared:
            seen[kind] = seen.get(kind, 0) + 1
        else:
            reasons.append(f"agent {a.get('id') if isinstance(a, dict) else '?'} of type {kind or 'null'} is no stage's role")
    reasons += [f"{n} {k} agent(s) past the declared {declared[k]}" for k, n in sorted(seen.items()) if n > declared[k]]
    return ("void" if reasons else "clean"), len(agents), reasons


def read_session_file(pointer):
    """The main transcript a `claude-code:<session>` pointer names on this node, or (None, why)."""
    import trace as trace_mod   # this kit's trace.py, which carries the session_glob_py block
    harness, _sep, sid = str(pointer or "").partition(":")
    if harness != "claude-code" or not sid or sid == act_mod.PENDING:
        return None, f"no transcript pointer ({pointer or 'none'})"
    try:
        hits = trace_mod.read_session_hits(sid, trace_mod.resolve_projects_root())
    except ValueError as exc:
        return None, str(exc)
    if not hits:
        return None, f"no transcript of {sid} on this node"
    return max(hits, key=lambda p: (p.stat().st_size, p.as_posix())), None


def run_reconcile(act, repo=None, here=HERE):
    """S7: `(verdict, line)` for `act`, its line `reconcile — <act> · <clean|void> · <n> agent(s) · <reason>`."""
    def build_verdict(verdict, n, reasons):
        return verdict, f"reconcile — {act} · {verdict} · {n} agent(s) · {'; '.join(reasons) or 'every agent declared'}"
    import supervise
    try:
        rec = act_mod.read_act(act, repo) or {}
        session, why = read_session_file(rec.get("transcript"))
        if session is None:
            return build_verdict("clean", 0, [why])
        runs_dir = session.with_name(session.name[:-len(".jsonl")]) / "subagents" / returns.HARNESS_RUN_DIR
        run_ids = sorted(p.name for p in runs_dir.iterdir() if p.is_dir()) if runs_dir.is_dir() else []
        if not run_ids:
            return build_verdict("clean", 0, ["no Workflow run"])
        named = read_named_call(act, repo) or {}
        declared = derive_declared_counts(read_stage_rows(named["target"], repo, here)) \
            if named.get("tool") == WORKFLOW else {}
        runs = {}
        for rid in run_ids:
            rc, out, err = supervise.run_kit_tool(here, "roles", "handoff.py",
                                                  ["agents", "--run", rid, "--session", str(session), "--json"], repo)
            if rc != 0:
                return build_verdict("void", 0, [f"handoff.py agents --run {rid} refused: "
                                        f"{(err.strip().splitlines() or [f'exit {rc}'])[-1]}"[:300]])
            runs[rid] = [json.loads(ln) for ln in out.splitlines() if ln.strip()]
        return build_verdict(*check_reconcile(runs, declared))
    except NamedCallRefused as exc:
        return build_verdict("void", 0, [str(exc)])
    except (OSError, ValueError, KeyError) as exc:
        return build_verdict("void", 0, [f"{type(exc).__name__}: {exc}"[:300]])


# ------------------------------------------------------------------------------------------ the fixture
RULE_LINE = "rule — %s"            # the line each deny ends on (S4)
REFUSAL_LINE = "refusal — act-binding · rule %s · actor %s"
FX_BUILD, FX_TASK = "fx", "0a1b2c3d4e5f"
SAW_ALLOW_EARLY = []                    # every PreToolUse run that printed an answer, which the twin never may


def write_session_plant(cfg, sid, runs):
    """A transcript of `sid` under `<cfg>/projects/p/`, and per run id its `journal.jsonl` with one `started`
    line per agent, each agent's transcript and `.meta.json`, its `agentType` the given type (None: no meta)."""
    session = pathlib.Path(cfg) / "projects" / "p" / f"{sid}.jsonl"
    session.parent.mkdir(parents=True, exist_ok=True)
    session.write_text(json.dumps({"type": "user", "sessionId": sid}) + "\n", encoding="utf-8")
    for rid, types in runs.items():
        run = session.with_name(sid) / "subagents" / returns.HARNESS_RUN_DIR / rid
        run.mkdir(parents=True, exist_ok=True)
        lines = []
        for n, kind in enumerate(types):
            aid = f"a{rid[-2:]}{n}"
            lines.append(json.dumps({"type": "started", "agentId": aid, "label": f"fx {n}"}))
            (run / f"agent-{aid}.jsonl").write_text(json.dumps({"type": "user"}) + "\n", encoding="utf-8")
            if kind is not None:
                (run / f"agent-{aid}.meta.json").write_text(json.dumps({"agentType": kind}), encoding="utf-8")
        (run / "journal.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return session


class Fixture:
    """A scratch repository under the temp dir holding a copy of this kit at `<repo>/<kit dir name>`, a session
    binding naming the act, its published binding at epoch 4, the supervisor's pid file at epoch 4 and a named
    call, and the two packs' rows in `.claude/hook-packs.json`."""

    def __init__(self, script=True, allow=("Bash(git status:*)",), early_crash=False):
        import launch
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="ab-"))
        self.repo = self.top / "r"
        self.run_git("init", "-q", "--template=", str(self.repo), cwd=self.top)
        # A landed default branch, so the dispatcher's policy read answers the catalogue default rather than refusing.
        self.run_git("symbolic-ref", "HEAD", "refs/heads/main")
        self.run_git("commit", "-q", "--allow-empty", "--no-verify", "-m", "fixture")
        self.kit = self.repo / HERE.name
        shutil.copytree(HERE, self.kit, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
        self.sid, self.act = str(uuid.uuid4()), "act-" + uuid.uuid4().hex[:12]
        wf = launch.resolve_kit_dir("workflows", "unattended-unit.js", HERE)
        self.target = f"{HERE.parent.name}/{wf.name}/unattended-unit.js"
        self.other = f"{HERE.parent.name}/{wf.name}/tier2-review.js"
        self.write_session_binding(self.act)
        self.write_binding(4)
        self.write_pid(4)
        order = {"item": "item.build.unit", "role": "gov-builder", "text": "x", "task-sha": FX_TASK,
                 "allow": list(allow)}
        if script:
            order["script"] = self.target
        self.args = write_named_call(self.act, FX_BUILD, order, self.repo)
        rows = {}
        for event, frag in (("PermissionRequest", "act-binding.fragment.json"),
                            ("PreToolUse", "act-binding-early.fragment.json")):
            doc = json.loads((HERE / frag).read_text(encoding="utf-8"))
            js = "crash.js" if early_crash and event == "PreToolUse" else "act-binding.js"
            row = {k: doc[k] for k in ("name", "matcher", "owner", "class", "failure", "budget-ms", "key", "refusal")}
            row["command"] = f'node "${{CLAUDE_PROJECT_DIR}}/{HERE.name}/{js}" {event}'
            rows[event] = [row]
        (self.kit / "crash.js").write_text("process.exit(1)\n", encoding="utf-8")
        table = self.repo / ".claude" / "hook-packs.json"
        table.parent.mkdir(parents=True, exist_ok=True)
        table.write_text(json.dumps({"events": rows}, indent=2), encoding="utf-8")

    def run_git(self, *args, cwd=None):
        return subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args],
                              cwd=str(cwd or self.repo), capture_output=True, text=True, encoding="utf-8",
                              errors="replace", stdin=subprocess.DEVNULL, timeout=60)

    def write_session_binding(self, act):
        path = session_binding.resolve_binding_path(self.sid, self.repo)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(session_binding.render_binding({"session": self.sid, "owner": act, "act": act}, []),
                        encoding="utf-8", newline="\n")

    def write_binding(self, epoch):
        """The act's binding ref, a recorded stand-in for bindings.sh's write, which publishes to a remote."""
        tree = self.run_git("mktree").stdout.strip()
        msg = f"gov-binding {self.act}\n\nact: {self.act}\nepoch: {epoch}\nnode: a\ntask-sha: {FX_TASK}\n"
        sha = self.run_git("commit-tree", tree, "-m", msg).stdout.strip()
        self.run_git("update-ref", f"refs/gov/bindings/{self.act}", sha)

    def write_pid(self, epoch):
        import supervise
        supervise.Supervisor(self.repo, FX_BUILD, epoch, here=self.kit).write_pid_file()

    def run_node(self, script, event, payload):
        env = dict(os.environ, GOV_SESSION_KIND="act", GOV_ACT=self.act, CLAUDE_PROJECT_DIR=str(self.repo),
                   GOV_DEFAULT_BRANCH="main")
        p = subprocess.run([shutil.which("node") or "node", str(script), event], input=json.dumps(payload),
                           cwd=str(self.repo), env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=120)
        if event == "PreToolUse" and p.stdout.strip():
            SAW_ALLOW_EARLY.append((script.name, payload.get("tool_name"), p.stdout.strip()[:200]))
        return p

    def run_pack(self, event, payload):
        return self.run_node(self.kit / "act-binding.js", event, payload)

    def run_dispatch(self, event, payload):
        return self.run_node(HERE / "dispatch.js", event, payload)

    def build_call(self, tool, tool_input, agent=None):
        payload = {"session_id": self.sid, "cwd": str(self.repo), "tool_name": tool, "tool_input": tool_input}
        if agent:
            payload["agent_id"] = agent
        return payload

    def build_workflow(self, script=None, args=None):
        return self.build_call(WORKFLOW, {"scriptPath": script or self.target, "args": self.args if args is None else args})

    def remove(self):
        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(self.top, onexc=remove_readonly)


def check_allowed(p):
    try:
        out = json.loads(p.stdout or "{}")
    except ValueError:
        return False
    return p.returncode == 0 and out.get("hookSpecificOutput", {}).get("decision", {}).get("behavior") == "allow"


def check_denied(p, rule, naming=""):
    lines = (p.stderr or "").strip().splitlines()
    return (p.returncode == 2 and bool(lines) and lines[0].startswith(f"BLOCKED by act-binding: {rule} · ")
            and naming in lines[0] and lines[-1] == RULE_LINE % rule)


def run_plant_named():
    """AC1: the named call of a Workflow work order, of a harness two entries name, and of one with no script."""
    import launch
    fx = Fixture(script=False)
    try:
        out = []
        none = read_named_call(fx.act, fx.repo) or {}
        out.append(("AC1 a work order with no script names tool none, no target and no workflow",
                    none.get("tool") == NONE and none.get("target") == NONE and none.get("workflow") == [], none))
        wf = launch.resolve_kit_dir("workflows", "tier2-review.js", HERE)
        base = {"item": "i", "role": "r", "text": "t", "task-sha": FX_TASK, "script": fx.target}
        acts = ["act-" + uuid.uuid4().hex[:12] for _ in range(5)]
        a0 = write_named_call(acts[0], FX_BUILD, base, fx.repo)
        n0 = read_named_call(acts[0], fx.repo) or {}
        out.append(("AC1 a Workflow work order names tool Workflow, its target, its workflow and a 12-hex args-sha",
                    n0.get("tool") == WORKFLOW and n0.get("target") == fx.target and n0.get("workflow") == ["build"]
                    and re.fullmatch(r"[0-9a-f]{12}", str(n0.get("args-sha"))) is not None and a0.get("act") == acts[0]
                    and n0.get("args-sha") == derive_args_sha(a0), (n0, a0)))
        write_named_call(acts[1], FX_BUILD, dict(base, script=f"{HERE.parent.name}/{wf.name}/tier2-review.js"), fx.repo)
        n1 = read_named_call(acts[1], fx.repo) or {}
        out.append(("AC1 a harness two entries name lists both: closing-review, spec-review",
                    n1.get("workflow") == ["closing-review", "spec-review"], n1))
        a2 = write_named_call(acts[2], FX_BUILD, dict(base, returns={"site": {"x": 1}}), fx.repo)
        a3 = write_named_call(acts[3], FX_BUILD, dict(base, text="moved"), fx.repo)
        same = derive_args_sha(dict(a2, act=acts[0])) == n0.get("args-sha")
        moved = derive_args_sha(dict(a3, act=acts[0])) != n0.get("args-sha")
        out.append(("AC1 returns leaves args-sha unchanged, and a changed text moves it", same and moved, (same, moved)))
        refused = []
        for act, order in ((acts[0], base), (acts[4], dict(base, script=f"{HERE.parent.name}/nosuch.js"))):
            try:
                write_named_call(act, FX_BUILD, order, fx.repo)
            except NamedCallRefused as exc:
                refused.append((exc.code, str(exc)))
        out.append(("AC1 a second write, and a script no workflow names, are each refused exit 3, naming why",
                    len(refused) == 2 and refused[0][0] == 3 and "named already" in refused[0][1]
                    and "stage-rows nosuch refused" in refused[1][1] and read_named_call(acts[4], fx.repo) is None,
                    refused))
        return out
    finally:
        fx.remove()


def run_plant_stale_epoch():
    """AC2, AC10: a moved and a removed held epoch deny a listed Bash call and a subagent's Edit."""
    fx = Fixture()
    try:
        bash = fx.build_call("Bash", {"command": "git status"})
        edit = fx.build_call("Edit", {"file_path": "x.txt"}, agent="sub1")
        out = [("AC2 under the held epoch the listed Bash call and the subagent's Edit are allowed",
                check_allowed(fx.run_pack("PermissionRequest", bash)) and check_allowed(fx.run_pack("PermissionRequest", edit)),
                None)]
        fx.write_pid(5)
        got = [fx.run_pack(e, c) for e in ("PermissionRequest", "PreToolUse") for c in (bash, edit)]
        out.append(("AC2 a moved epoch denies both at both events, naming stale epoch",
                    all(check_denied(p, "stale-epoch", "stale epoch") for p in got), [p.stderr for p in got]))
        d = fx.run_dispatch("PermissionRequest", bash)
        out.append(("AC10 through the dispatcher the deny ends with the stale-epoch refusal line, actor driver",
                    d.returncode == 2 and d.stderr.strip().splitlines()[-1].startswith(REFUSAL_LINE % ("stale-epoch", "driver"))
                    and "BLOCKED by dispatch" not in d.stderr, (d.returncode, d.stderr)))
        import supervise
        supervise.resolve_pid_path(fx.repo, FX_BUILD).unlink()
        got = [fx.run_pack("PermissionRequest", c) for c in (bash, edit)]
        out.append(("AC2 with the pid file removed each is denied", all(check_denied(p, "stale-epoch") for p in got),
                    [p.stderr for p in got]))
        return out
    finally:
        fx.remove()


def run_plant_no_binding():
    """AC3: no session binding, then one naming another act, denies the named Workflow call."""
    fx = Fixture()
    try:
        session_binding.resolve_binding_path(fx.sid, fx.repo).unlink()
        one = fx.run_pack("PermissionRequest", fx.build_workflow())
        fx.write_session_binding("act-" + uuid.uuid4().hex[:12])
        two = fx.run_pack("PreToolUse", fx.build_workflow())
        return [("AC3 an absent session binding denies the first Workflow call, naming no binding",
                 check_denied(one, "no-binding", "no binding"), one.stderr),
                ("AC3 a binding naming another act is denied too", check_denied(two, "no-binding"), two.stderr),
                ("AC3 nothing was admitted", not (act_mod.resolve_acts_dir(fx.repo) / f"{fx.act}.admitted").exists(), None)]
    finally:
        fx.remove()


def run_plant_named_call():
    """AC4, AC10: the named call once; another harness, a changed args.act and an extra argument are denied."""
    fx = Fixture()
    try:
        marker = act_mod.resolve_acts_dir(fx.repo) / f"{fx.act}.admitted"
        variants = (("scriptPath", fx.build_workflow(script=fx.other)),
                    ("args.act", fx.build_workflow(args=dict(fx.args, act="act-" + "0" * 12))),
                    ("args-sha", fx.build_workflow(args=dict(fx.args, extra="y"))))
        out = []
        for field, call in variants:
            p = fx.run_pack("PermissionRequest", call)
            out.append((f"AC4 a call differing in {field} is denied naming it", check_denied(p, "unnamed-call", field)
                        and not marker.exists(), p.stderr))
        first = fx.run_pack("PermissionRequest", fx.build_workflow())
        out.append(("AC4 the named call is allowed once and creates the admitted marker",
                    check_allowed(first) and marker.exists(), (first.stdout, first.stderr)))
        early = fx.run_pack("PreToolUse", fx.build_workflow())
        out.append(("AC4 the repeated call at PreToolUse exits 2 ending rule unnamed-call",
                    check_denied(early, "unnamed-call", "admitted already"), early.stderr))
        again = fx.run_pack("PermissionRequest", fx.build_workflow())
        out.append(("AC4 the repeated call at PermissionRequest is denied too", check_denied(again, "unnamed-call"),
                    again.stderr))
        d = fx.run_dispatch("PermissionRequest", fx.build_workflow())
        out.append(("AC10 through the dispatcher the repeat ends with the unnamed-call refusal line, actor self",
                    d.returncode == 2 and d.stderr.strip().splitlines()[-1].startswith(REFUSAL_LINE % ("unnamed-call", "self"))
                    and "BLOCKED by dispatch" not in d.stderr, (d.returncode, d.stderr)))
        sub = fx.run_pack("PermissionRequest", fx.build_call("Agent", {"prompt": "x"}, agent="sub1"))
        out.append(("AC4 an agent inside the admitted call is allowed", check_allowed(sub), sub.stderr))
        return out
    finally:
        fx.remove()


def run_plant_shell():
    """AC5: the allow list, a main-loop Agent and a main-loop Edit in a Workflow act; an Edit in a headless act."""
    fx = Fixture()
    try:
        ok = fx.run_pack("PermissionRequest", fx.build_call("Bash", {"command": "git status"}))
        rm = fx.run_pack("PermissionRequest", fx.build_call("Bash", {"command": "rm -rf x"}))
        chained = fx.run_pack("PermissionRequest", fx.build_call("Bash", {"command": "git status; rm -rf x"}))
        agent = fx.run_pack("PermissionRequest", fx.build_call("Agent", {"prompt": "x"}))
        edit = fx.run_pack("PreToolUse", fx.build_call("Edit", {"file_path": "x.txt"}))
    finally:
        fx.remove()
    fx = Fixture(script=False)
    try:
        headless = fx.run_pack("PermissionRequest", fx.build_call("Edit", {"file_path": "x.txt"}))
    finally:
        fx.remove()
    return [("AC5 Bash git status against Bash(git status:*) is allowed", check_allowed(ok), (ok.stdout, ok.stderr)),
            ("AC5 Bash rm -rf x is denied ending rule shell-allow", check_denied(rm, "shell-allow"), rm.stderr),
            ("AC5 a listed prefix chained to another command is denied", check_denied(chained, "shell-allow"), chained.stderr),
            ("AC5 a main-loop Agent call is denied ending rule agent-call", check_denied(agent, "agent-call"), agent.stderr),
            ("AC5 a main-loop Edit in the Workflow act is denied ending rule write-tool", check_denied(edit, "write-tool"),
             edit.stderr),
            ("AC5 a main-loop Edit in a headless act is allowed", check_allowed(headless), headless.stderr)]


def run_plant_early_crash():
    """AC6: the PreToolUse twin exits 1; the dispatcher journals it and lets the call on, and the deciding pack
    denies it with its own refusal line."""
    import journal
    fx = Fixture(early_crash=True)
    try:
        call = fx.build_workflow(script=fx.other)
        pre = fx.run_dispatch("PreToolUse", call)
        log = journal.resolve_journal_root(fx.repo) / journal.PRODUCER_FILES["runtime"]
        failed = [ln.fields for ln in journal.read_journal(log).lines
                  if ln.fields.get("class") == "hook-failure" and ln.fields.get("pack") == "act-binding-early"]
        perm = fx.run_dispatch("PermissionRequest", call)
        return [("AC6 the crashed twin is journaled a hook failure and the call goes on",
                 pre.returncode == 0 and len(failed) == 1 and "exited 1" in str(failed[0].get("why")),
                 (pre.returncode, pre.stderr, failed)),
                ("AC6 the deciding pack denies it with its own refusal line, never BLOCKED by dispatch",
                 perm.returncode == 2 and REFUSAL_LINE % ("unnamed-call", "self") in perm.stderr
                 and "BLOCKED by dispatch" not in perm.stderr, (perm.returncode, perm.stderr))]
    finally:
        fx.remove()


def run_plant_reconcile():
    """AC7: a run matching its stage rows is clean; an extra agent, an undeclared or null type, and two runs are
    void; a harness two entries name is judged against the larger entry's count."""
    import launch
    out = []
    rows = {"a": {"keys": {"x": {"role": "R", "fan": 2}, "y": {"role": "R", "fan": 1}}},
            "b": {"keys": {"z": {"role": "R", "fan": 2}, "w": {"role": "S", "fan": None}}}}
    declared = derive_declared_counts(rows)
    three = check_reconcile({"r1": [{"id": str(n), "type": "R"} for n in range(3)]}, declared)
    four = check_reconcile({"r1": [{"id": str(n), "type": "R"} for n in range(4)]}, declared)
    out.append(("AC7 two entries naming one harness are judged against the larger entry's count",
                declared == {"R": 3, "S": 1} and three[0] == "clean" and four[0] == "void", (declared, three, four)))
    fx = Fixture(script=False)
    saved = os.environ.get("CLAUDE_CONFIG_DIR")
    cfg = fx.top / "cfg"
    os.environ["CLAUDE_CONFIG_DIR"] = str(cfg)
    try:
        wf = launch.resolve_kit_dir("workflows", "tier2-review.js", HERE)
        full = ["gov-reviewer"] * 5 + ["gov-skeptic"] * 5 + ["gov-synthesizer"]
        cases = (("clean", {"wf_01": full}, "clean", "11 agent(s)"),
                 ("one extra agent of a declared role", {"wf_01": full + ["gov-reviewer"]}, "void",
                  "6 gov-reviewer agent(s) past the declared 5"),
                 ("one agent of an undeclared type", {"wf_01": full[:3] + ["gov-builder"]}, "void",
                  "of type gov-builder is no stage's role"),
                 ("one agent of a null type", {"wf_01": [None]}, "void", "of type null is no stage's role"),
                 ("two run directories", {"wf_01": full[:1], "wf_02": full[:1]}, "void", "2 runs in one act session"),
                 ("no run directory", {}, "clean", "0 agent(s)"))
        for label, runs, verdict, naming in cases:
            act, sid = "act-" + uuid.uuid4().hex[:12], str(uuid.uuid4())
            act_mod.write_act_pending({"act": act, "item": "i", "work-order": "k·task-sha x", "harness": "claude-code",
                                       "session": sid, "node": "a", "cause": "k", "epoch": "4",
                                       "transcript": f"claude-code:{sid}", "state": "ended"}, fx.repo)
            write_named_call(act, FX_BUILD, {"script": f"{HERE.parent.name}/{wf.name}/tier2-review.js", "role": "r",
                                             "text": "t", "task-sha": FX_TASK}, fx.repo)
            write_session_plant(cfg, sid, runs)
            got, line = run_reconcile(act, fx.repo)
            out.append((f"AC7 {label} reconciles {verdict}, naming it", got == verdict and naming in line
                        and line.startswith(f"reconcile — {act} · {verdict} · "), line))
        return out
    finally:
        if saved is None:
            os.environ.pop("CLAUDE_CONFIG_DIR", None)
        else:
            os.environ["CLAUDE_CONFIG_DIR"] = saved
        fx.remove()


PLANTS = {"named": run_plant_named, "stale-epoch": run_plant_stale_epoch, "no-binding": run_plant_no_binding,
          "named-call": run_plant_named_call, "shell": run_plant_shell, "early-crash": run_plant_early_crash,
          "reconcile": run_plant_reconcile}


def run_fixture(plant=None) -> int:
    """Each plant: one `act-binding: ok|FAIL · <plant> · <case>` line per check, then the twin's never-allow
    check over every PreToolUse run; exit 0 or 1."""
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        try:
            results = PLANTS[name]()
        except Exception as exc:  # noqa: BLE001 — a plant that raised is a failed case, named
            results = [(f"{name} ran", False, f"{type(exc).__name__}: {exc}")]
        for case, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {name} · {case}{'' if ok else ' · %s' % (got,)}", flush=True)
    bad += bool(SAW_ALLOW_EARLY)
    print(f"{SAY}: {'FAIL' if SAW_ALLOW_EARLY else 'ok'} · every plant · AC6 the PreToolUse twin never answered allow"
          f"{' · %s' % (SAW_ALLOW_EARLY[:3],) if SAW_ALLOW_EARLY else ''}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(argv[2] if len(argv) == 3 else None)
    try:
        if argv[:1] == ["facts"] and len(argv) == 3:
            print(json.dumps(read_act_facts(argv[1], argv[2]), separators=(",", ":")))
            return 0
        if argv[:1] == ["reconcile"] and len(argv) == 2:
            verdict, line = run_reconcile(argv[1])
            print(line)
            return 0 if verdict == "clean" else 1
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"{SAY} — refused · {exc}", file=sys.stderr)
        return 2
    print("usage: python act_binding.py facts <session id> <act> | reconcile <act> | --fixture [--plant <case>]",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
