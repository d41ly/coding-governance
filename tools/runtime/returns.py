#!/usr/bin/env python3
"""returns.py — the persisted-return store, keyed per spawn site (TOOL-dWellOiledMachine-8, I25).

    python returns.py stop  < <SubagentStop payload>   the pack: persist the stopped agent's return, run by pyrun.sh
    python returns.py write <key> <site label>  < <return JSON>
                                                        one return persisted by hand: exit 0 · 1 refused · 2 unread
    python returns.py read <key>                        the `{label: return}` map of the key's `return` outcomes
    python returns.py --check-block [--root <dir>]      the `runtime returns block parity` leg
    python returns.py --fixture [--plant <case>]        AC1 to AC4 over a scratch repository

THE STORE is `<git-common-dir>/gov/returns/<key>/<site>.json`, node-local and never committed. `<key>` is
`derive_return_key(instance key, task-sha)`: the first 12 hex of the SHA-256 of the act's instance key, a newline
and its work order's `task-sha`, `derive_section_sha`'s rule in the roles kit's handoff.py. `<site>` is the first
12 hex of the SHA-256 of the spawn site's label: the `description` of the agent's sibling `agent-<id>.meta.json`,
the label a Workflow harness passed to `agent()`, or `direct · <description>` for an agent spawned with the Agent
tool. Both survive a relaunch with identical args, where an agent id does not. The file is one JSON object of
RETURN_FIELDS, `return` on a `return` outcome and `why` on a `refusal`. `write_return` writes it through a temp
file and `os.replace`, and refuses a second write for one site whose outcome, return or why differs, so a
persisted return never changes.

THE PACK (`stop`) acts only in an act session, whose launch environment carries `GOV_ACT` and `GOV_RETURN_KEY`;
anywhere else it prints nothing, writes nothing and exits 0. The return is the input of the agent's last
`StructuredOutput` call in its transcript, else `last_assistant_message`. An empty or unparseable return, or one
over RETURN_CAP_BYTES, exits 2 with one stderr line naming why and the `rule — return-held` line the pack's
`refusal` row declares, so the dispatcher obeys it and the agent keeps running (a `record` pack's exit 2 is said
and never obeyed, so the pack is a `refuse` pack failing open), and is counted in
`<site>.holds`; at `roles.retries` holds the site is written with `outcome: refusal` and the reason, exit 0. The
key is read by `policy.py get roles.retries` of the policy kit, run as a bounded process; its exit 2 counts to
the catalogue default and the stderr line names the refused read. A refused rewrite exits 1, which the
dispatcher journals as a failed `open` pack and the agent's stop goes ahead. A missing `.meta.json` writes
nothing, so the site stays re-payable.

THE BLOCK. `// >>> gov_returns_js` to `// <<< gov_returns_js` in `returns-block.js` beside this file is the
canonical copy; every tracked `*.js` carrying the opening marker carries it byte for byte, line endings folded.
`--check-block` derives that population, refuses an empty one, and prints one line per copy that differs.

WHAT IT DOES NOT CHECK: a return against its item's schema or the return contract (dBoundRoles' return check);
that SubagentStop fires for every way an agent ends, so a site with no return is re-paid, never answered wrong.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act  # noqa: E402
import launch  # noqa: E402

SAY = "returns"
RETURN_FIELDS = ("key", "instance", "task-sha", "site", "act", "agent", "agent-type", "written-utc", "bytes",
                 "outcome", "return", "why")
RETURN_CAP_BYTES = 262144      # PINNED 2026-10-26: a bound on a runaway return, not measured from a population
RETRIES_DEFAULT = 3            # roles.retries' catalogue default
POLICY_BOUND = 30              # seconds the policy kit's `get` may take
BLOCK_OPEN, BLOCK_CLOSE = "// >>> gov_returns_js", "// <<< gov_returns_js"
CANONICAL = HERE / "returns-block.js"
# The harness's folder for a Workflow run's agent transcripts under a session's `subagents/`: a transcript layout
# name, not a kit, so it is named once here and no path below spells it.
HARNESS_RUN_DIR = "workflows"
HOLD_LINE = "rule — return-held"   # the refusal row returns.fragment.json declares, closing a hold's stderr
KEY_RE = re.compile(r"[0-9a-f]{12}")
ACT_RE = re.compile(r"act-[0-9a-f]{12}")


class ReturnRefused(ValueError):
    """A second write for one site whose content differs from the persisted one."""


def derive_return_key(instance_key, task_sha) -> str:
    return hashlib.sha256(f"{instance_key}\n{task_sha}".encode("utf-8")).hexdigest()[:12]


def derive_site_name(label) -> str:
    return hashlib.sha256(str(label).encode("utf-8")).hexdigest()[:12]


def measure_return_bytes(value) -> int:
    return len(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def resolve_key_dir(key, repo=None) -> pathlib.Path:
    if not KEY_RE.fullmatch(str(key)):
        raise ValueError(f"{SAY} — refused · key {str(key)[:40]!r} is not twelve hex digits")
    return act.resolve_acts_dir(repo).parent / "returns" / key


def write_return(key, record, repo=None) -> str:
    """Persist `record` at its site -> `written` or `same`; ReturnRefused where the site holds another return."""
    folder = resolve_key_dir(key, repo)
    path = folder / f"{derive_site_name(record['site'])}.json"
    try:
        held = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        held = None
    if isinstance(held, dict):
        if all(held.get(k) == record.get(k) for k in ("outcome", "return", "why")):
            return "same"
        raise ReturnRefused(f"{SAY} — refused · site {record['site']!r} of {key} holds another {held.get('outcome')}; "
                            "a persisted return never changes")
    folder.mkdir(parents=True, exist_ok=True)
    doc = {k: record[k] for k in RETURN_FIELDS if k in record}
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_bytes((json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    os.replace(tmp, path)
    path.with_suffix(".holds").unlink(missing_ok=True)
    return "written"


def read_returns(key, repo=None) -> dict:
    """`{label: return}` of every `return` outcome stored under `key`; {} where none."""
    out = {}
    try:
        files = sorted(resolve_key_dir(key, repo).glob("*.json"))
    except (OSError, ValueError):
        return out
    for f in files:
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(doc, dict) and doc.get("outcome") == "return" and isinstance(doc.get("site"), str):
            out[doc["site"]] = doc.get("return")
    return out


def remove_returns(key, repo=None) -> bool:
    """Clear the key's directory, at the witnessed exit of its item -> whether one was there."""
    folder = resolve_key_dir(key, repo)
    if not folder.is_dir():
        return False
    shutil.rmtree(folder, ignore_errors=True)
    return True


def read_site_label(transcript) -> str | None:
    """The spawn site's label from the agent's sibling `.meta.json`, or None where it has none."""
    path = pathlib.Path(str(transcript))
    try:
        meta = json.loads(path.with_name(path.stem + ".meta.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    desc = meta.get("description") if isinstance(meta, dict) else None
    if not isinstance(desc, str) or not desc.strip():
        return None
    return desc if f"/subagents/{HARNESS_RUN_DIR}/" in path.as_posix() else f"direct · {desc}"


def read_structured_return(transcript):
    """-> (found, value): the input of the transcript's last StructuredOutput call; (True, None) where that call's
    line does not parse; (False, None) where the transcript holds none."""
    try:
        lines = pathlib.Path(str(transcript)).read_bytes().decode("utf-8", "replace").splitlines()
    except OSError:
        return False, None
    for line in reversed(lines):
        if '"StructuredOutput"' not in line:
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            return True, None
        content = ((obj.get("message") or {}).get("content") if isinstance(obj, dict) else None) or []
        for part in reversed(content if isinstance(content, list) else []):
            if isinstance(part, dict) and part.get("type") == "tool_use" and part.get("name") == "StructuredOutput":
                return True, part.get("input")
    return False, None


def read_retries(repo):
    """-> (roles.retries, the refused read's line or '') through the policy kit's `get`, a bounded process."""
    try:
        kit = launch.resolve_kit_dir("policy", "policy.py", HERE)
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", "roles.retries"], cwd=str(repo),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=POLICY_BOUND)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        return RETRIES_DEFAULT, f"policy.py get roles.retries refused: {exc}"
    value = p.stdout.strip()
    if p.returncode != 0 or not value.isdigit():
        why = (p.stderr.strip().splitlines() or [f"exit {p.returncode}"])[-1]
        return RETRIES_DEFAULT, f"policy.py get roles.retries refused: {why}"
    return int(value), ""


def run_stop(payload_text, env, repo=None):
    """The SubagentStop pack -> (exit, stderr line or '')."""
    act_id, key = env.get("GOV_ACT", ""), env.get("GOV_RETURN_KEY", "")
    if not act_id and not key:
        return 0, ""
    if not ACT_RE.fullmatch(act_id) or not KEY_RE.fullmatch(key):
        return 0, f"{SAY} — not persisted · GOV_ACT {act_id[:40]!r} or GOV_RETURN_KEY {key[:40]!r} is malformed"
    try:
        payload = json.loads(payload_text)
    except ValueError:
        payload = None
    if not isinstance(payload, dict):
        return 0, f"{SAY} — not persisted · the stop payload is not a JSON object"
    repo = repo or payload.get("cwd") or os.getcwd()
    transcript = payload.get("agent_transcript_path") or ""
    label = read_site_label(transcript) if transcript else None
    if label is None:
        return 0, f"{SAY} — not persisted · {transcript or 'no transcript'} has no .meta.json naming its site"
    rec = act.read_act(act_id, repo) or {}
    instance, _sep, task = str(rec.get("work-order") or "none·task-sha none").partition("·task-sha ")
    record = {"key": key, "instance": instance, "task-sha": task or "none", "site": label, "act": act_id,
              "agent": str(payload.get("agent_id") or "none"), "agent-type": str(payload.get("agent_type") or "none"),
              "written-utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    found, value = read_structured_return(transcript)
    if not found:
        value = payload.get("last_assistant_message")
    if found and value is None:
        why = "its last StructuredOutput call does not parse"
    elif value is None or value == "" or value == {}:
        why = "it is empty"
    elif measure_return_bytes(value) > RETURN_CAP_BYTES:
        why = f"it is {measure_return_bytes(value)} bytes, over RETURN_CAP_BYTES {RETURN_CAP_BYTES}"
    else:
        why = ""
    try:
        if why:
            folder = resolve_key_dir(key, repo)
            holds = folder / f"{derive_site_name(label)}.holds"
            try:
                held = int(holds.read_text(encoding="utf-8").strip() or 0)
            except (OSError, ValueError):
                held = 0
            retries, refused = read_retries(repo)
            if held < retries:
                folder.mkdir(parents=True, exist_ok=True)
                holds.write_text(f"{held + 1}\n", encoding="utf-8")
                tail = f" · {refused}, so {RETRIES_DEFAULT}" if refused else ""
                return 2, (f"{SAY} — held {held + 1} of {retries} · {label} · the return {why}; return it again{tail}"
                           f"\n{HOLD_LINE}")
            write_return(key, dict(record, bytes=0, outcome="refusal", why=f"the return {why}, at {retries} hold(s)"),
                         repo)
            return 0, f"{SAY} — refusal persisted · {label} · the return {why}"
        said = write_return(key, dict(record, bytes=measure_return_bytes(value), outcome="return", **{"return": value}),
                            repo)
        return 0, "" if said == "written" else f"{SAY} — {label} · the same return is persisted already"
    except ReturnRefused as exc:
        return 1, str(exc)
    except (OSError, ValueError) as exc:
        return 0, f"{SAY} — not persisted · {type(exc).__name__}: {exc}"


# ------------------------------------------------------------------------------------------ the block
def extract_block(text):
    """The block's lines, its markers included, line endings folded; None where the text holds no opening line."""
    lines = text.replace("\r\n", "\n").split("\n")
    starts = [i for i, ln in enumerate(lines) if ln.startswith(BLOCK_OPEN)]
    if not starts:
        return None
    end = next((i for i in range(starts[0], len(lines)) if lines[i].startswith(BLOCK_CLOSE)), len(lines) - 1)
    return "\n".join(lines[starts[0]:end + 1])


def check_block(root) -> int:
    root = pathlib.Path(root).resolve()
    canonical = extract_block(CANONICAL.read_text(encoding="utf-8"))
    p = subprocess.run(["git", "ls-files", "-z", "--", "*.js"], cwd=str(root), capture_output=True, timeout=60)
    if p.returncode != 0 or canonical is None:
        print(f"{SAY} — refused · no tracked file list at {root} or no block in {CANONICAL.name}", file=sys.stderr)
        return 2
    carriers, differ = [], []
    for rel in sorted(x for x in p.stdout.decode("utf-8", "replace").split("\0") if x):
        path = root / rel
        if path.resolve() == CANONICAL:
            continue
        try:
            block = extract_block(path.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            continue
        if block is None:
            continue
        carriers.append(rel)
        if block != canonical:
            differ.append(rel)
            print(f"{SAY}: {rel} · its gov_returns_js block differs from the canonical {CANONICAL.name}")
    if not carriers:
        print(f"{SAY}: 0 file(s) carry gov_returns_js · an empty population is not a pass")
        return 1
    print(f"{SAY}: {len(carriers)} file(s) carry gov_returns_js · {len(differ)} differ")
    return 1 if differ else 0


# ------------------------------------------------------------------------------------------ the fixture
FX_LABEL = "fx · find:security"
FX_RESULT = {"findings": [{"file": "a.py", "claim": "x"}], "lens": "security"}


class Fixture:
    """A scratch git repository under the host temp directory, a session directory holding one Workflow run's
    journal, agent transcripts and `.meta.json` files, and an act's pending record."""

    def __init__(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="rt-"))
        self.repo = self.top / "r"
        subprocess.run(["git", "init", "-q", "--template=", str(self.repo)], capture_output=True, timeout=60)
        self.run_dir = self.top / "s" / "subagents" / HARNESS_RUN_DIR / "wf_fx-1"
        self.run_dir.mkdir(parents=True)
        self.act = "act-0a1b2c3d4e5f"
        self.instance, self.task = "item.build.unit@TOOL-fx-1#0a1b2c3d", "0a1b2c3d4e5f"
        self.key = derive_return_key(self.instance, self.task)
        act.write_act_pending({"act": self.act, "item": "item.build.unit", "harness": "claude-code",
                               "work-order": f"{self.instance}·task-sha {self.task}", "session": "s-fx",
                               "node": "fx", "cause": self.instance, "epoch": "4", "transcript": "claude-code:s-fx",
                               "state": "running"}, self.repo)

    def add_agent(self, agent_id, label, value, structured=True, meta=True):
        """One agent's transcript, `.meta.json` and journal lines -> its transcript path."""
        t = self.run_dir / f"agent-{agent_id}.jsonl"
        part = ({"type": "tool_use", "name": "StructuredOutput", "input": value} if structured
                else {"type": "text", "text": json.dumps(value)})
        lines = [{"type": "user", "message": {"content": "brief"}},
                 {"type": "assistant", "message": {"content": [part]}}]
        t.write_text("".join(json.dumps(x) + "\n" for x in lines), encoding="utf-8")
        if meta:
            (self.run_dir / f"agent-{agent_id}.meta.json").write_text(
                json.dumps({"agentType": "gov-diff-reviewer", "description": label, "workflowPhase": "Find"}),
                encoding="utf-8")
        with open(self.run_dir / "journal.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"type": "started", "key": label, "agentId": agent_id, "label": label,
                                 "phase": "Find"}) + "\n")
            fh.write(json.dumps({"type": "result", "agentId": agent_id, "result": value}) + "\n")
        return t

    def run_pack(self, transcript, agent_id, env_over=None, last=None):
        payload = {"hook_event_name": "SubagentStop", "agent_id": agent_id, "agent_type": "gov-diff-reviewer",
                   "agent_transcript_path": str(transcript), "cwd": str(self.repo),
                   "last_assistant_message": "done" if last is None else last}
        env = {k: v for k, v in os.environ.items() if k not in ("GOV_ACT", "GOV_RETURN_KEY")}
        env.update({"GOV_ACT": self.act, "GOV_RETURN_KEY": self.key} if env_over is None else env_over)
        sh = HERE / "pyrun.sh"
        bash = shutil.which("bash") or "bash"
        if os.name == "nt":
            import hosts
            bash = hosts.resolve_bash(str(sh))
        p = subprocess.run([bash, str(sh), "returns.py", "stop"], cwd=str(self.repo), input=json.dumps(payload),
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=120)
        return p.returncode, p.stdout, p.stderr

    def read_site(self, label):
        try:
            return json.loads((resolve_key_dir(self.key, self.repo) / f"{derive_site_name(label)}.json")
                              .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    def read_journal_result(self, agent_id):
        for line in (self.run_dir / "journal.jsonl").read_text(encoding="utf-8").splitlines():
            obj = json.loads(line)
            if obj.get("type") == "result" and obj.get("agentId") == agent_id:
                return obj["result"]
        return None

    def remove(self):
        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(self.top, onexc=remove_readonly)


def run_plant_persist(fx):
    """AC1: a schema-forced agent's stop stores its StructuredOutput input under its label, not its agent id."""
    t = fx.add_agent("a50e64c0d2d6cb0a5", FX_LABEL, FX_RESULT)
    rc, out, err = fx.run_pack(t, "a50e64c0d2d6cb0a5")
    doc = fx.read_site(FX_LABEL)
    files = sorted(p.name for p in resolve_key_dir(fx.key, fx.repo).glob("*")) if doc else []
    same = doc is not None and json.dumps(doc.get("return"), sort_keys=True) == json.dumps(
        fx.read_journal_result("a50e64c0d2d6cb0a5"), sort_keys=True)
    return [("AC1 one site file, its return byte-equal to the journal's result, its site the description",
             rc == 0 and not out and same and doc.get("site") == FX_LABEL and doc.get("outcome") == "return"
             and files == [derive_site_name(FX_LABEL) + ".json"], (rc, out, err, doc, files)),
            ("AC1 the record names the act, instance and task-sha, and read_returns hands it back by label",
             doc is not None and doc.get("act") == fx.act and doc.get("instance") == fx.instance
             and doc.get("task-sha") == fx.task and read_returns(fx.key, fx.repo) == {FX_LABEL: FX_RESULT}, doc)]


def run_plant_rewrite(fx):
    """AC2: a second stop of one site with another return is refused and the file is unchanged; an equal one exits 0."""
    t = fx.add_agent("a1", FX_LABEL, FX_RESULT)
    fx.run_pack(t, "a1")
    path = resolve_key_dir(fx.key, fx.repo) / f"{derive_site_name(FX_LABEL)}.json"
    before = path.read_bytes()
    t2 = fx.add_agent("a2", FX_LABEL, {"findings": []})
    rc2, _o, err2 = fx.run_pack(t2, "a2")
    t3 = fx.add_agent("a3", FX_LABEL, FX_RESULT)
    rc3, out3, err3 = fx.run_pack(t3, "a3")
    return [("AC2 a differing second write is refused and the file is unchanged",
             rc2 == 1 and "never changes" in err2 and path.read_bytes() == before, (rc2, err2)),
            ("AC2 an equal second write exits 0", rc3 == 0 and not out3 and path.read_bytes() == before, (rc3, err3))]


def run_plant_oversized(fx):
    """AC3: a return of RETURN_CAP_BYTES plus one byte holds three times, then a refusal naming the cap persists."""
    pad = RETURN_CAP_BYTES + 1 - measure_return_bytes({"blob": ""})
    value = {"blob": "x" * pad}
    t = fx.add_agent("a1", FX_LABEL, value)
    rcs, errs = [], []
    for _ in range(4):
        rc, _out, err = fx.run_pack(t, "a1")
        rcs.append(rc)
        errs.append(err.strip())
    doc = fx.read_site(FX_LABEL)
    return [("AC3 the plant's return is exactly RETURN_CAP_BYTES plus one", measure_return_bytes(value) == RETURN_CAP_BYTES + 1,
             measure_return_bytes(value)),
            ("AC3 three holds at exit 2, then a refusal naming the cap at exit 0",
             rcs == [2, 2, 2, 0] and doc is not None and doc.get("outcome") == "refusal"
             and "RETURN_CAP_BYTES" in str(doc.get("why")) and "return" not in doc, (rcs, errs, doc))]


def run_plant_unbound(fx):
    """AC3: TOOL-dBoundRoles-40's harness-stage stop, with no GOV_ACT, prints nothing, exits 0, writes nothing."""
    t = fx.add_agent("a1", FX_LABEL, FX_RESULT)
    rc, out, err = fx.run_pack(t, "a1", env_over={})
    store = act.resolve_acts_dir(fx.repo).parent / "returns"
    return [("AC3 an unbound stop: empty stdout, exit 0, nothing written",
             rc == 0 and out == "" and not store.exists(), (rc, out, err))]


def run_plant_drift(fx):
    """AC4: one byte changed in a scratch copy of the unit harness's block exits 1 naming that file; a clean copy and
    an empty population are told apart."""
    import io
    import contextlib
    good = extract_block(CANONICAL.read_text(encoding="utf-8"))
    unit = launch.resolve_kit_dir("workflows", "unattended-unit.js", HERE) / "unattended-unit.js"
    rel = f"{unit.parent.name}/{unit.name}"   # the unit harness at its kit dir, never a spelled prefix
    dest = fx.repo / rel
    dest.parent.mkdir(parents=True)
    git = ["git", "-C", str(fx.repo)]
    results = []
    for case, text in (("empty", "// no block\n"), ("clean", "x\n" + good + "\ny\n"),
                       ("drift", "x\n" + good.replace("deferred-platform", "deferred-platforM", 1) + "\ny\n")):
        dest.write_text(text, encoding="utf-8")
        subprocess.run([*git, "add", "--", rel], capture_output=True, timeout=60)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = check_block(fx.repo)
        results.append((case, rc, buf.getvalue()))
    got = {c: (rc, out) for c, rc, out in results}
    return [("AC4 an empty population is red", got["empty"][0] == 1 and "0 file(s)" in got["empty"][1], got["empty"]),
            ("AC4 a clean copy passes", got["clean"][0] == 0 and "1 file(s) carry gov_returns_js · 0 differ" in got["clean"][1],
             got["clean"]),
            ("AC4 a drifted copy exits 1 naming that file", got["drift"][0] == 1 and rel in got["drift"][1], got["drift"])]


PLANTS = {"persist": run_plant_persist, "rewrite": run_plant_rewrite, "oversized": run_plant_oversized,
          "unbound": run_plant_unbound, "drift": run_plant_drift}


def run_fixture(plant=None) -> int:
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        fx = None
        try:
            fx = Fixture()
            results = PLANTS[name](fx)
        except Exception as exc:  # noqa: BLE001 — a fixture that raised is a failed case, named
            results = [(f"{name} ran", False, f"{type(exc).__name__}: {exc}")]
        finally:
            if fx is not None:
                fx.remove()
        for case, ok, got in results:
            bad += not ok
            print(f"returns: {'ok' if ok else 'FAIL'} · {name} · {case}{'' if ok else ' · %s' % (str(got)[:600],)}",
                  flush=True)
    print(f"returns: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv == ["stop"]:
        rc, line = run_stop(sys.stdin.buffer.read().decode("utf-8", "replace"), os.environ)
        if line:
            print(line, file=sys.stderr)
        return rc
    if argv[:1] == ["write"] and len(argv) == 3:
        try:
            value = json.loads(sys.stdin.buffer.read().decode("utf-8"))
            said = write_return(argv[1], {"key": argv[1], "instance": "none", "task-sha": "none", "site": argv[2],
                                          "act": os.environ.get("GOV_ACT") or "none", "agent": "none",
                                          "agent-type": "none", "written-utc": datetime.datetime.now(
                                              datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                          "bytes": measure_return_bytes(value), "outcome": "return", "return": value})
        except ReturnRefused as exc:
            print(str(exc), file=sys.stderr)
            return 1
        except (OSError, ValueError) as exc:
            print(f"{SAY} — refused · {exc}", file=sys.stderr)
            return 2
        print(f"{SAY} — {said} · {argv[2]}")
        return 0
    if argv[:1] == ["read"] and len(argv) == 2:
        print(json.dumps(read_returns(argv[1]), ensure_ascii=False))
        return 0
    if argv[:1] == ["--check-block"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--root")):
        return check_block(argv[2] if len(argv) == 3 else os.getcwd())
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(argv[2] if len(argv) == 3 else None)
    print("usage: python returns.py stop | write <key> <site label> | read <key> | --check-block [--root <dir>]"
          " | --fixture [--plant <case>]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
