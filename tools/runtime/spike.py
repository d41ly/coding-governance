#!/usr/bin/env python3
"""spike.py — the platform spike: what a headless act session does with a role-typed Workflow agent,
its hooks and its return, measured and decoded the same way under two arms (TOOL-dWellOiledMachine-1).

  python spike.py --live [--write]          build a scratch repository under %TEMP%, launch every case
                                            through launch_act, keep each case directory, decode them
  python spike.py --transcript <dir> [--write]
                                            decode case directories recorded earlier, offline
  python spike.py --check [--catalogue <path>]
                                            exit 1 when `single-agent-backend` differs from the
                                            catalogue's `runtime.spawn-backend` default
  python spike.py --fixture --case env      a stub child launched under the live arm's environment, a parent
                                            planted with session keys: none reaches it, and its keys land in
                                            case.toml (TOOL-dWellOiledMachine-79 S24); exit 0 · 1 a leak

A case directory holds `hooks.jsonl` (one hook payload per line, as the capture hook received it, and a
`spike.persisted` line per SubagentStop), `stream.jsonl` (the act session's transcript, copied from the
payloads' `transcript_path`), `result.json` (the `--output-format json` result) and `case.toml` (what
the case planted). Both arms print one `spike — <row> · <value>` line per row the cases read, and exit
0 when every row is measured and holds, 1 naming each red case, 3 when a case could not be triggered
(NOT MEASURED, never a pass). `--write` writes the rows as `[[capability]]` rows of
`harnesses/claude-code.toml`. A row whose cases the read set does not hold is not printed.
"""
import json
import os
import pathlib
import re
import shutil
import signal
import statistics
import subprocess
import sys
import tempfile
import time
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
HARNESS_FILE = HERE / "harnesses" / "claude-code.toml"
FIXTURE_REPO = HERE / "fixtures" / "spike" / "repo"
SCHEMA = {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"]}
TEXT = "Set answer to the single word spike."
HOLDS = (30, 60, 120, 300, 600)
RUNS = 3              # single-agent act runs per backend (S6)
KILL_HOLD = 300       # the SubagentStart hold the killed case kills the act inside of
TIMEOUT_HOLD = (90, 30)  # the hold-timeout case: sleep 90 under an entry timeout of 30
CASE_BOUND = 600      # seconds a case may run beyond its own hold
ROWS = ("subagent-start", "subagent-stop", "subagent-stop-owner-stopped", "subagent-stop-stalled",
        "subagent-stop-killed", "return-byte-match", "schema-return", "hook-hold-seconds",
        "hook-hold-timeout", "permission-request", "single-agent-backend")
UNTRIGGERED = {
    "owner-stopped": "a headless session has no owner turn: an owner runs the act interactively, stops "
                     "the Workflow agent once SubagentStart is captured, and runs --transcript over the case",
    "stalled": "no program reaches six stalls against the live API: a run that observes them records the case",
}
RESULT_RE = re.compile(r"<result>(.*?)</result>", re.S)


# >>> run_tree_kill_py -- canonical copy: run_tree_kill.py in the gov lib dir (byte-identical; gated)
def run_tree_kill(proc):
    """Kill a timed-out child and what it started, then reap it: `taskkill /T` on Windows, the child's
    own process group on POSIX. Each step is best-effort, because the child may already be gone."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=30)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
# <<< run_tree_kill_py


# ---- the decoder: one reading of a case directory, under both arms --------------------------------

def read_jsonl(path):
    """-> the JSON objects of a JSONL file, a line that does not parse skipped; [] when absent."""
    out = []
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8")
    except OSError:
        return out
    for ln in text.splitlines():
        try:
            obj = json.loads(ln)
        except ValueError:
            continue
        if isinstance(obj, dict):
            out.append(obj)
    return out


def parse_case(path):
    """A case directory -> a dict of its case.toml fields, its hook payloads (`hooks`), its transcript
    records (`stream`) and its result (`result`, None when absent or unparsable)."""
    path = pathlib.Path(path)
    case = tomllib.loads((path / "case.toml").read_text(encoding="utf-8"))
    case.setdefault("name", path.name)
    case.setdefault("triggered", True)
    case["hooks"] = read_jsonl(path / "hooks.jsonl")
    case["stream"] = read_jsonl(path / "stream.jsonl")
    try:
        case["result"] = json.loads((path / "result.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        case["result"] = None
    return case


def read_events(case, event):
    return [h for h in case["hooks"] if h.get("hook_event_name") == event]


def read_stream_texts(case):
    """-> every text a `user` or `queue-operation` record of the transcript carries, in order."""
    out = []
    for rec in case["stream"]:
        if rec.get("type") == "queue-operation" and isinstance(rec.get("content"), str):
            out.append(rec["content"])
        elif rec.get("type") == "user":
            content = (rec.get("message") or {}).get("content")
            if isinstance(content, str):
                out.append(content)
            for c in content if isinstance(content, list) else []:
                if isinstance(c, dict) and isinstance(c.get("text"), str):
                    out.append(c["text"])
                if isinstance(c, dict) and isinstance(c.get("content"), str):
                    out.append(c["content"])
    return out


def read_resolved(case):
    """-> the text agent() resolved to in the act session's stream: the last `<result>` a Workflow
    task notification carries, or None."""
    hits = [m.group(1) for t in read_stream_texts(case) for m in RESULT_RE.finditer(t)]
    return hits[-1] if hits else None


def read_persisted(case):
    """-> the return the capture hook persisted at the last SubagentStop, as compact JSON, or None."""
    rows = [h for h in case["hooks"] if h.get("hook_event_name") == "spike.persisted" and h.get("return") is not None]
    return json.dumps(rows[-1]["return"], ensure_ascii=False, separators=(",", ":")) if rows else None


def read_tool_errors(case, tool):
    """-> the texts of every errored tool_result answering a `tool` call in the stream."""
    ids = {c.get("id") for rec in case["stream"] if rec.get("type") == "assistant"
           for c in (rec.get("message") or {}).get("content") or []
           if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == tool}
    out = []
    for rec in case["stream"]:
        content = (rec.get("message") or {}).get("content") if rec.get("type") == "user" else None
        for c in content if isinstance(content, list) else []:
            if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("tool_use_id") in ids and c.get("is_error"):
                out.append(json.dumps(c.get("content")))
    return out


def derive_rows(cases):
    """cases -> (rows: [(row, value)], red: [(case, row)], unmeasured: [(case, why)])."""
    rows, red, unmeasured = [], [], []
    kinds = {}
    for c in cases:
        kinds.setdefault(c.get("kind", c["name"]), []).append(c)

    def add(row, value, judged=()):
        rows.append((row, value))
        if value == "no":
            red.extend((c["name"], row) for c in judged)

    def check_group(row, group, test):
        live = [c for c in group if c["triggered"]]
        unmeasured.extend((c["name"], c.get("why") or UNTRIGGERED.get(c.get("kind"), "not triggered"))
                          for c in group if not c["triggered"])
        if not live:
            add(row, "unmeasured")
            return
        bad = [c for c in live if not test(c)]
        add(row, "no" if bad else "yes", bad)

    wf = kinds.get("workflow-agent", [])
    if wf:
        check_group("subagent-start", wf, lambda c: any(h.get("agent_type") for h in read_events(c, "SubagentStart")))
        check_group("subagent-stop", wf, lambda c: bool(read_events(c, "SubagentStop")))
    for kind, row in (("owner-stopped", "subagent-stop-owner-stopped"), ("stalled", "subagent-stop-stalled"),
                      ("killed", "subagent-stop-killed")):
        if kinds.get(kind):
            check_group(row, kinds[kind], lambda c: bool(read_events(c, "SubagentStop")))
    if wf:
        check_group("return-byte-match", wf,
                    lambda c: read_persisted(c) is not None and read_persisted(c) == read_resolved(c))
        check_group("schema-return", wf, lambda c: (c["result"] or {}).get("structured_output") is not None)
    holds = [c for c in kinds.get("hold", []) if c["triggered"]]
    if kinds.get("hold"):
        ran = [int(c["hold"]) for c in holds if read_events(c, "SubagentStart")]
        add("hook-hold-seconds", max(ran) if ran else (0 if holds else "unmeasured"))
    if kinds.get("hold-timeout"):
        c = kinds["hold-timeout"][-1]
        add("hook-hold-timeout", "unmeasured" if not c["triggered"] else "allow" if read_events(c, "SubagentStart")
            else "deny" if any(re.search(r"(?i)hook|denied|blocked", e) for e in read_tool_errors(c, "Workflow"))
            else "error")
    if kinds.get("ask-rule"):
        check_group("permission-request", kinds["ask-rule"],
                    lambda c: any(h.get("tool_name") == "Workflow" for h in read_events(c, "PermissionRequest")))
    if wf and kinds.get("headless"):
        rows.append(("single-agent-backend", derive_backend(wf, kinds["headless"])))
    return rows, red, unmeasured


def derive_backend(in_session, headless):
    """S6: a backend is feasible when every run returned `structured_output` (and, in-session, the
    persisted return matched byte for byte); the cheaper is the lower median `total_cost_usd`, a tie
    going to `in-session`. Neither feasible -> `unmeasured`."""
    def measure_cost(group, byte_match):
        live = [c for c in group if c["triggered"]]
        ok = live and all((c["result"] or {}).get("structured_output") is not None for c in live) and (
            not byte_match or all(read_persisted(c) is not None and read_persisted(c) == read_resolved(c) for c in live))
        return statistics.median(float((c["result"] or {}).get("total_cost_usd") or 0) for c in live) if ok else None
    a, b = measure_cost(in_session, True), measure_cost(headless, False)
    if a is None and b is None:
        return "unmeasured"
    return "headless" if a is None or (b is not None and b < a) else "in-session"


def scan_cases(root):
    """-> every case directory under `root` (itself when it holds a case.toml), parsed, by name."""
    root = pathlib.Path(root)
    dirs = [root] if (root / "case.toml").is_file() else sorted(p.parent for p in root.glob("*/case.toml"))
    return [parse_case(d) for d in dirs]


def print_rows(rows, red, unmeasured):
    for row, value in rows:
        print(f"spike — {row} · {value}")
    for name, row in red:
        print(f"spike — red · {name} · {row} reads no")
    for name, why in dict.fromkeys(unmeasured):  # a case read by several rows is named once
        print(f"spike — NOT MEASURED · {name} · {why}")
    return 1 if red else 3 if unmeasured else 0


def write_rows(rows, version, day):
    """Write each row as a `[[capability]]` row of the claude-code table, in S5's order, through the table's one
    writer, `harness.write_capability_rows`, which keeps every row it is not handed (TOOL-dWellOiledMachine-36 S4)."""
    sys.path.insert(0, str(HERE))
    import harness
    order = {r: i for i, r in enumerate(ROWS)}
    path = harness.write_capability_rows("claude-code", sorted(rows, key=lambda rv: order.get(rv[0], len(order))),
                                         version, day)
    shown = path.relative_to(HERE).as_posix() if path.is_relative_to(HERE) else path.as_posix()
    print(f"spike — wrote {len(rows)} row(s) to {shown}")


# ---- the live arm ----------------------------------------------------------------------------------

def remove_tree(path):
    def set_writable(func, p, _exc):
        os.chmod(p, 0o700)  # a git object is read-only on Windows
        func(p)
    if os.path.exists(path):
        shutil.rmtree(path, onexc=set_writable)


def run_git(repo, *args):
    return subprocess.run(["git", "-c", "user.name=spike", "-c", "user.email=spike@localhost", *args], cwd=repo,
                          capture_output=True, text=True, encoding="utf-8", timeout=60)


def render_settings(repo, pre_hold=None, start_hold=None):
    """The fixture's settings with the PreToolUse entry holding `pre_hold` = (seconds, timeout) on the
    marked call, and the SubagentStart entry holding `start_hold` seconds. No permission rule."""
    path = repo / ".claude" / "settings.json"
    settings = json.loads((FIXTURE_REPO / ".claude" / "settings.json").read_text(encoding="utf-8"))
    if pre_hold:
        entry = settings["hooks"]["PreToolUse"][0]["hooks"][0]
        entry["command"], entry["timeout"] = f"python capture.py --hold {pre_hold[0]}", pre_hold[1]
    if start_hold:
        entry = settings["hooks"]["SubagentStart"][0]["hooks"][0]
        entry["command"], entry["timeout"] = f"python capture.py --hold {start_hold}", start_hold + 30
    path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8", newline="\n")


def set_backend(repo, backend):
    (repo / ".governance").mkdir(exist_ok=True)
    (repo / ".governance" / "policy.toml").write_text(f'[runtime]\n"spawn-backend" = "{backend}"\n',
                                                      encoding="utf-8", newline="\n")
    run_git(repo, "add", "-A")
    run_git(repo, "commit", "-q", "--no-verify", "--allow-empty", "-m", f"backend {backend}")


def run_case(repo, out, case, claude, version):
    """Launch one case through launch_act in `repo`, and keep its case directory under `out`."""
    sys.path.insert(0, str(HERE))
    import launch
    d = out / case["name"]
    d.mkdir(parents=True)
    (repo / "hooks.jsonl").unlink(missing_ok=True)
    render_settings(repo, case.get("pre_hold"), case.get("start_hold"))
    set_backend(repo, case["backend"])
    work_order = {"role": "spike-role", "fan": 1, "schema": SCHEMA, "text": TEXT, "script": "spike.workflow.js"}
    if case.get("permissions") is not None:
        work_order["permissions"] = case["permissions"]
    # the fixture's PermissionRequest capture is what the spike measures: admitted by name (37 §8 F4)
    capture = json.loads((FIXTURE_REPO / ".claude" / "settings.json").read_text(encoding="utf-8"))
    admit = tuple(h["command"] for g in capture["hooks"]["PermissionRequest"] for h in g["hooks"])
    cwd = os.getcwd()
    os.chdir(repo)
    try:
        argv, env, backend = launch.launch_act("item.spike", work_order, "claude-code", dict(os.environ),
                                               admit_hooks=admit)
    finally:
        os.chdir(cwd)
    argv[0] = claude
    bound = CASE_BOUND + max(case.get("pre_hold", (0, 0))[0], case.get("start_hold") or 0)
    started, note = time.time(), ""
    with open(d / "result.json", "w", encoding="utf-8") as stdout:
        proc = subprocess.Popen(argv, cwd=repo, env=env, stdout=stdout, stderr=subprocess.DEVNULL,
                                start_new_session=os.name != "nt")
        while proc.poll() is None:
            hooks = read_jsonl(repo / "hooks.jsonl")
            if case["kind"] == "killed" and any(h.get("hook_event_name") == "SubagentStart" for h in hooks):
                if any(h.get("hook_event_name") == "SubagentStop" for h in hooks):
                    case["triggered"], note = False, "SubagentStop arrived before the kill"
                run_tree_kill(proc)
                time.sleep(15)  # room for any late SubagentStop the harness would write
                break
            if time.time() - started > bound:
                run_tree_kill(proc)
                case["triggered"], note = False, f"the session outran its {bound} s bound"
                break
            time.sleep(0.2)
    hooks = read_jsonl(repo / "hooks.jsonl")
    shutil.copy(repo / "hooks.jsonl", d / "hooks.jsonl") if (repo / "hooks.jsonl").is_file() else None
    transcript = next((h["transcript_path"] for h in hooks if h.get("transcript_path")), None)
    if transcript and os.path.isfile(transcript):
        shutil.copy(transcript, d / "stream.jsonl")
    fields = {k: case[k] for k in ("name", "kind", "backend") if k in case}
    fields.update(triggered=case.get("triggered", True), seconds=int(time.time() - started),
                  **{"binary-version": version, "env-keys": sorted(env)})   # 79 S24: what the child was handed
    if case.get("pre_hold"):
        fields.update(hold=case["pre_hold"][0], timeout=case["pre_hold"][1])
    if note:
        fields["why"] = note
    write_case_toml(d, fields)
    print(f"spike — case {case['name']} · {fields['seconds']} s{' · ' + note if note else ''}", flush=True)


def write_case_toml(d, fields):
    d.mkdir(parents=True, exist_ok=True)
    text = "".join(f"{k} = {json.dumps(v) if not isinstance(v, bool) else str(v).lower()}\n" for k, v in fields.items())
    (d / "case.toml").write_text(text, encoding="utf-8", newline="\n")


def build_live_cases():
    """The cases §4's table names, in run order: the act three times under each backend, the kill, the
    ask rule, the hold ladder and the hold timeout. Owner-stopped and stalled are untriggerable here."""
    allow = {"allow": ["Workflow"]}
    cases = [{"name": f"workflow-agent-{i}", "kind": "workflow-agent", "backend": "in-session",
              "permissions": allow} for i in range(1, RUNS + 1)]
    cases += [{"name": f"headless-{i}", "kind": "headless", "backend": "headless"} for i in range(1, RUNS + 1)]
    cases.append({"name": "killed", "kind": "killed", "backend": "in-session", "permissions": allow,
                  "start_hold": KILL_HOLD})
    cases.append({"name": "ask-rule", "kind": "ask-rule", "backend": "in-session", "permissions": {"ask": ["Workflow"]}})
    cases += [{"name": f"hold-{n}", "kind": "hold", "backend": "in-session", "permissions": allow,
               "pre_hold": (n, n + 30)} for n in HOLDS]
    cases.append({"name": "hold-timeout", "kind": "hold-timeout", "backend": "in-session", "permissions": allow,
                  "pre_hold": TIMEOUT_HOLD})
    return cases


def run_live(out_root):
    claude = shutil.which("claude")
    if claude is None:
        print("spike — NOT RUN · no claude on PATH, and a run that observed nothing is never a pass")
        return None
    version = (subprocess.run([claude, "--version"], capture_output=True, text=True, encoding="utf-8", timeout=60).stdout.split() or ["?"])[0]
    remove_tree(out_root)
    repo, out = out_root / "r", out_root / "cases"
    shutil.copytree(FIXTURE_REPO, repo)
    run_git(repo, "init", "-q")
    run_git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    (repo / ".gitignore").write_text("hooks.jsonl\n", encoding="utf-8", newline="\n")
    print(f"spike — live · claude {version} · cases under {out.as_posix()}", flush=True)
    try:
        for case in build_live_cases():
            run_case(repo, out, case, claude, version)
        for kind in UNTRIGGERED:
            write_case_toml(out / kind, {"name": kind, "kind": kind, "backend": "in-session", "triggered": False,
                                         "binary-version": version})
    finally:
        remove_tree(repo)
    return out


def check_catalogue(catalogue):
    """--check: the catalogue's `runtime.spawn-backend` default against the `single-agent-backend` row."""
    try:
        rows = tomllib.loads(HARNESS_FILE.read_text(encoding="utf-8")).get("capability") or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"spike — check refused · {HARNESS_FILE.name} unreadable: {exc}")
        return 2
    pick = next((r.get("value") for r in rows if r.get("name") == "single-agent-backend"), None)
    if catalogue is None:
        sys.path.insert(0, str(HERE))
        import launch
        try:
            catalogue = launch.resolve_kit_dir("policy", "catalogue.toml", HERE) / "catalogue.toml"
        except LookupError as exc:
            print(f"spike — check refused · {exc}")
            return 2
    try:
        keys = tomllib.loads(pathlib.Path(catalogue).read_text(encoding="utf-8")).get("key") or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"spike — check refused · {catalogue} unreadable: {exc}")
        return 2
    default = next((k.get("default") for k in keys if k.get("name") == "runtime.spawn-backend"), None)
    if pick is None or pick != default:
        print(f"spike — check · single-agent-backend {pick} · runtime.spawn-backend default {default} · differ")
        return 1
    print(f"spike — check · single-agent-backend {pick} · runtime.spawn-backend default {default}")
    return 0


LEAK_KEYS = ("CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_SESSION_ID", "MESSAGING_TOKEN", "CLAUDE_PROJECT_DIR",
             "CLAUDECODE")   # a parent session's keys the env case plants; none may reach the child


def run_env_fixture() -> int:
    """S24's case: `launch.derive_act_env`, the construction every live case's launch takes, over this process's
    environment planted with LEAK_KEYS, handed to a stub child that prints its own keys; the child's keys are
    written to the case's case.toml as a live case writes them."""
    sys.path.insert(0, str(HERE))
    import launch
    parent = dict(os.environ, **{k: "planted" for k in LEAK_KEYS})
    env = launch.derive_act_env(parent)
    stub = "import json, os; print(json.dumps(sorted(os.environ)))"
    with tempfile.TemporaryDirectory(prefix="spike-env-") as d:
        p = subprocess.run([sys.executable, "-c", stub], env=env, capture_output=True, text=True, encoding="utf-8",
                           timeout=60)
        seen = json.loads(p.stdout or "[]")
        write_case_toml(pathlib.Path(d) / "env", {"name": "env", "env-keys": seen})
        listed = tomllib.loads((pathlib.Path(d) / "env" / "case.toml").read_text(encoding="utf-8"))["env-keys"]
    folded = {k.upper() for k in seen}
    leaked = sorted(k for k in folded if k in LEAK_KEYS or k.startswith(("CLAUDE_CODE_", "MESSAGING_")))
    ok = p.returncode == 0 and bool(seen) and not leaked and listed == seen
    print(f"spike — env case · {'ok' if ok else 'FAIL'} · child keys {len(seen)} · leaked {leaked or 'none'} · "
          f"case.toml lists {'them' if listed == seen else listed}")
    return 0 if ok else 1


def main(argv):
    if argv == ["--fixture", "--case", "env"]:
        return run_env_fixture()
    import argparse
    ap = argparse.ArgumentParser(prog="spike.py")
    arm = ap.add_mutually_exclusive_group(required=True)
    arm.add_argument("--live", action="store_true")
    arm.add_argument("--transcript", metavar="DIR")
    arm.add_argument("--check", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--catalogue")
    args = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if args.check:
        return check_catalogue(args.catalogue)
    if args.live:
        root = run_live(pathlib.Path(tempfile.gettempdir()) / "rts")
        if root is None:
            return 3
    else:
        root = pathlib.Path(args.transcript)
    cases = scan_cases(root)
    if not cases:
        print(f"spike — NOT MEASURED · {root.as_posix()} holds no case directory")
        return 3
    rows, red, unmeasured = derive_rows(cases)
    code = print_rows(rows, red, unmeasured)
    if args.write:
        versions = {c.get("binary-version") for c in cases if c.get("binary-version")}
        write_rows(rows, versions.pop() if len(versions) == 1 else "unknown", time.strftime("%Y-%m-%d"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
