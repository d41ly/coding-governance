#!/usr/bin/env python3
"""conformance.py — the harness conformance fixture: each binary's rows measured into its adapter's capability
table and the node facts, and the readers of `runtime.binary` and `runtime.owner-harness` (TOOL-dWellOiledMachine-36).

    python conformance.py run --live [--binary <path>] [--write]
        discover each harness binary (PATH, the adapter table's `[binary] app-paths` globs, a pinned
        `runtime.binary` path, `--binary`), launch its probe sessions through `launch_act` in a scratch
        repository under %TEMP%, keep the record, and derive its rows. `--write` writes them through
        `harness.write_capability_rows` and the binary's `[[binary]]` facts row through `write_node_fact`.
    python conformance.py run --replay <dir> [--write]
        derive the same rows from recorded records (`<dir>` one, or a directory of them) through the one
        derivation the live arm uses, and compare each with the record's `[claims]`; exit 1 on a difference.
        `--write` refuses a record whose `source` reads `synthetic`: nothing is written from documentation.
    python conformance.py binary <adapter> [--value <v>]
        the binary `runtime.binary` answers: `<path> · <version>`, exit 0; `binary — none conforming`, exit 1.
    python conformance.py --check-toolchain [<tool root>]
        node declared both ways: each kit shipping a node-run fragment declares `toolchain = ["node"]` and
        no other does, the floor is the runtime descriptor's `[toolchain] node`, which is that kit's own
        declaration with or without such a fragment, and the deploy answer `toolchain_notes` names node
        and that floor; exit 1 a refusal, 2 nothing read.
    python conformance.py preflight
        the driver's two runtime checks: a `preflight — warn` line per harness whose measured
        `transcript-retention` is shorter than `runtime.journal` or unmeasured, and, where the node facts'
        node is below the floor, one `preflight — refuse · node <v> · floor <f>` line and exit 4.

A RECORD is a directory `<adapter>-<version>/` holding `source` (its first line `live` or `synthetic`, then
where it came from), `record.toml` (`adapter`, `binary-version`, and `[claims]`, the rows it states) and one
case directory per launch the spike decoder parses: `main` (the preset session id, the hooks and the hook
bash, the schema), `resume`, `fork`, `on-failure` (a crashing hook under `onFailure = "block"`), `hook-trust`
(a hook edited after trust), `live-inbox`, `session-start-cap` (a SessionStart hook's CAP_PROBE_BYTES context,
the session's transcript kept, whose `hook_additional_context` attachment says what was delivered), and
`transcript` (the harness's own config directory and settings), and `browser` (TOOL-dWellOiledMachine-29 S6: one act
session running `visual_capture.py` over the fixture page, its row `yes` when the capture's result holds the six
abilities BROWSER_ABILITIES names, else `no · <first missing>`). A launch the record lacks reads `unmeasured`, never `no`. The probe hooks log each payload's key
names, never its values. The credential cases (TOOL-dWellOiledMachine-56 S5) launch under one empty planted home:
`credential-none` with no credential variable, `credential-setup-token` and `credential-api-key` each with a fake
value in its variable, and `bare`, the setup token again under `--bare`. A result text carrying NOT_LOGGED_IN read no
credential; the rest read one, which derives the `credential-read` and `bare-default` rows.

WHAT IT DOES NOT CHECK: that a synthetic record is true of a binary, which only the live arm says; Codex
live, which `launch_act` does not launch yet, so its rows read unmeasured with that refusal; a fragment
outside `<tool root>/<kit>/`; and the charter's rendered Facts line, which the playbook render owns.
"""
from __future__ import annotations

import glob
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import tomllib
import uuid

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts  # noqa: E402
import harness  # noqa: E402
import launch  # noqa: E402
import preflight  # noqa: E402
import spike  # noqa: E402
import visual_capture  # noqa: E402

# A binary conforms when every one of these rows passes on it; TOOL-dWellOiledMachine-56's act harness reads them.
ACT_ROWS = ("program-launch", "preset-session-id", "schema-return", "hook-events", "on-failure")
# The payload fields the packs' hooks read, by the events a session with one Bash call fires.
BASE_FIELDS = ("hook_event_name", "session_id", "transcript_path", "cwd")
REQUIRED_HOOK_FIELDS = {
    "SessionStart": BASE_FIELDS + ("source",),
    "UserPromptSubmit": BASE_FIELDS + ("prompt",),
    "PreToolUse": BASE_FIELDS + ("tool_name", "tool_input"),
    "PostToolUse": BASE_FIELDS + ("tool_name", "tool_input", "tool_response"),
    "Stop": BASE_FIELDS,
}
HOOK_TOOLS = ("sed", "awk", "grep", "mktemp")
TRANSCRIPT_DIRS = {"claude-code": ("~/.claude", "CLAUDE_CONFIG_DIR", "projects"), "codex": ("~/.codex", "CODEX_HOME", "sessions")}
RETENTION_DEFAULT = {"claude-code": 30}  # days kept when `cleanupPeriodDays` is unset: the harness's own default
DEFAULT_INTERPRETER = "node"  # a fragment naming no interpreter runs under node: settings-merge.py's default
GATED_MARK, PROBE_MARK, INBOX_MARK = "conformance-gated", "conformance-probe", "INBOX-2"
SCHEMA = {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"]}
POLICY_BOUND, LAUNCH_BOUND = 60, 600  # seconds a policy read, and a probe launch, may take
CAP_PROBE_BYTES = 32768  # the `session-start-cap` probe's map, the level-0 map's default budget (TOOL-dWellOiledMachine-23 S6)
# TOOL-dWellOiledMachine-56 S5: each credential probe's case, the class it measures and the variable it plants under an
# empty home, `bare` relaunching the setup token under `--bare`; a fake value, never a real one, is all a read needs.
CREDENTIAL_CASES = (("credential-setup-token", "setup-token", preflight.CREDENTIAL_VARS["setup-token"], ()),
                    ("credential-none", "oauth-shared", None, ()),
                    ("credential-api-key", "api-key", preflight.CREDENTIAL_VARS["api-key"], ()),
                    ("bare", None, preflight.CREDENTIAL_VARS["setup-token"], ("--bare",)))
FAKE_CREDENTIAL = "conformance-fake-credential"
NOT_LOGGED_IN = "Not logged in"  # PINNED 2026-12-13, claude 2.1.332: the result text of a launch that read no credential
VERSION_RE = re.compile(r"[0-9]+(?:\.[0-9]+){1,3}")
# TOOL-dWellOiledMachine-29 S6: the browser case's shell call, a script in the probe repository, and what its result
# must hold, in order: a served page, a navigation, a set viewport, a screenshot hash, the planted console entry, a probe.
VISUAL_SCRIPT = "visual-capture.sh"
BROWSER_ABILITIES = ("served", "navigated", "viewport", "screenshot", "console", "probe")
SHA256_RE = re.compile(r"[0-9a-f]{64}")
PROBE_HOOK = '''"""The conformance fixture's probe hook: append one line naming the payload's KEYS to hooks.jsonl."""
import json, os, sys
try:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
except ValueError:
    payload = {}
payload = payload if isinstance(payload, dict) else {}
mode = sys.argv[1] if len(sys.argv) > 1 else "log"
line = {"hook_event_name": payload.get("hook_event_name"), "probe": mode, "keys": sorted(payload)}
if mode == "hook-bash":
    a = (sys.argv[2:] + [""] * 7)[:7]
    home = os.path.expanduser("~").replace("\\\\", "/")
    tilde = lambda s: s.replace("\\\\", "/").replace(home, "~")
    # A Windows python receives the hook bash's PATH converted to `;`-separated Windows form.
    line.update(bash=tilde(a[0]), path=[tilde(p) for p in a[1].split(";" if ";" in a[1] else ":") if p],
                resolved={t: tilde(v) for t, v in zip(("sed", "awk", "grep", "mktemp"), a[2:6])}, timeout=a[6])
with open(os.path.join(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd(), "hooks.jsonl"), "a",
          encoding="utf-8", newline="\\n") as f:
    f.write(json.dumps(line) + "\\n")
if mode == "crash":
    raise RuntimeError("the conformance probe's crashing hook")
if mode == "cap":  # 512 lines `map-line-<n>` padded to 64 bytes, 32768 in all, the last newline a dot so no trim moves it
    text = "".join(("map-line-%d" % n).ljust(63, ".") + "\\n" for n in range(1, 513))[:-1] + "."
    sys.stdout.write(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))
'''
HOOK_BASH_ARGS = ' "$BASH" "$PATH"' + "".join(f' "$(command -v {t})"' for t in HOOK_TOOLS) + \
    ' "$(timeout --version 2>/dev/null | head -n 1)"'
PROBE_AGENT = """---
name: conformance-probe
description: The harness conformance fixture's probe role. Does exactly what its prompt asks and nothing else.
tools: Bash
---

Do exactly what the prompt asks, in order, and nothing else: read no file and call no other tool.
"""


class ConformanceRefused(Exception):
    """A reader's refusal, its message the line it prints."""


# ---- the derivation: one reading of a record, under both arms ------------------------------------

def read_launch(record, name):
    """-> the parsed case directory `name` of the record, or None where the record holds none."""
    d = pathlib.Path(record) / name
    return spike.parse_case(d) if (d / "case.toml").is_file() else None


def read_stream_ids(case):
    """-> `(id, type, field)` of the stream's start event: a `system` `init` record's `session_id`, or a
    `thread.started` event's `thread_id`; None."""
    for rec in case["stream"]:
        if rec.get("type") == "system" and rec.get("subtype") == "init" and rec.get("session_id"):
            return rec["session_id"], "system", "session_id"
        if rec.get("type") == "thread.started" and rec.get("thread_id"):
            return rec["thread_id"], "thread.started", "thread_id"
    return None


def read_marked_results(case, mark):
    """-> `(is_error, text)` of each tool_result answering a Bash call whose input carries `mark`."""
    ids = {c.get("id") for rec in case["stream"] if rec.get("type") == "assistant"
           for c in (rec.get("message") or {}).get("content") or []
           if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == "Bash"
           and mark in json.dumps(c.get("input"))}
    out = []
    for rec in case["stream"]:
        for c in (rec.get("message") or {}).get("content") or [] if rec.get("type") == "user" else []:
            if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("tool_use_id") in ids:
                body = c.get("content")
                text = body if isinstance(body, str) else "".join(
                    b.get("text") or "" for b in body or [] if isinstance(b, dict))
                out.append((bool(c.get("is_error")), text))
    return out


def read_gated_results(case, mark):
    """-> the is_error flag of each tool_result answering a Bash call whose input carries `mark`."""
    return [err for err, _text in read_marked_results(case, mark)]


def derive_browser_row(case):
    """The `browser` row from the browser case (TOOL-dWellOiledMachine-29 S6): `unmeasured` where the record holds no
    case; else the JSON result the adapter's shell call returned, `yes` when it holds every BROWSER_ABILITIES ability
    and `no · <the first missing>` otherwise, so a refused call reads `no · served`."""
    if case is None:
        return "unmeasured"
    got = None
    for _err, text in read_marked_results(case, VISUAL_SCRIPT):
        start, end = text.find("{"), text.rfind("}")
        try:
            got = json.loads(text[start:end + 1]) if start >= 0 else None
        except ValueError:
            got = None
        if isinstance(got, dict):
            break
    caps = got.get("captures") if isinstance(got, dict) else None
    caps = [c for c in caps if isinstance(c, dict)] if isinstance(caps, list) else []
    seen = {"served": bool(caps),
            "navigated": any(c.get("navigated") is True for c in caps),
            "viewport": any(c.get("measured") and c.get("measured") == c.get("viewport") for c in caps),
            "screenshot": any(SHA256_RE.fullmatch(str(c.get("screenshot"))) for c in caps),
            "console": any(isinstance(e, dict) and visual_capture.VISUAL_MARK in str(e.get("text"))
                           for c in caps for e in c.get("console") or []),
            "probe": any(v is True for c in caps if isinstance(c.get("probes"), dict) for v in c["probes"].values())}
    missing = next((a for a in BROWSER_ABILITIES if not seen[a]), None)
    return "yes" if missing is None else f"no · {missing}"


def derive_conformance_rows(record):
    """A record directory -> (meta, rows): `meta` its `record.toml` and `synthetic`; `rows` one `(name, value,
    extras)` per S2 row, in order, a row whose launch the record lacks reading `unmeasured`."""
    record = pathlib.Path(record)
    meta = tomllib.loads((record / "record.toml").read_text(encoding="utf-8"))
    try:
        meta["synthetic"] = (record / "source").read_text(encoding="utf-8").split("\n", 1)[0].strip() != "live"
    except OSError:
        meta["synthetic"] = True  # a record that does not say where it came from is never written
    adapter, u = meta.get("adapter"), "unmeasured"
    main = read_launch(record, "main")
    result = (main or {}).get("result")
    started = read_stream_ids(main) if main else None
    rows = [("program-launch", u if main is None else "yes" if result and result.get("type") == "result"
             and not result.get("is_error") else "no", {})]
    if main is None or result is None:
        preset = u
    elif main.get("preset") and result.get("session_id") == main["preset"]:
        preset = "yes"
    else:
        preset = "returned" if started else "no" if main.get("preset") else u
    rows.append(("preset-session-id", preset, {}))
    rows.append(("start-event", "%s:%s" % started[1:] if started else u, {}))
    for name, launch_name in (("resume", "resume"), ("headless-fork", "fork")):
        case = read_launch(record, launch_name)
        if case is None or not case.get("parent"):
            rows.append((name, u, {}))
            continue
        res = case["result"] or {}
        same = res.get("session_id") == case["parent"]
        ok = res.get("type") == "result" and not res.get("is_error") and bool(res.get("session_id"))
        rows.append((name, "yes" if ok and (same if name == "resume" else not same) else "no", {}))
    rows.append(("schema-return", u if result is None else "yes" if result.get("structured_output") is not None
                 else "no", {}))
    seen = [h for h in (main or {}).get("hooks", []) if h.get("probe", "log") == "log"]
    if not seen:
        rows.append(("hook-events", u, {}))
    else:
        fired = {}
        for h in seen:
            fired.setdefault(h.get("hook_event_name"), set()).update(h.get("keys") or h)
        missing = [e for e in REQUIRED_HOOK_FIELDS if e not in fired] + [
            f"{e}.{k}" for e, keys in REQUIRED_HOOK_FIELDS.items() if e in fired for k in keys if k not in fired[e]]
        rows.append(("hook-events", "no" if missing else "yes",
                     {"fired": sorted(e for e in fired if e), "missing": missing}))
    # TOOL-dWellOiledMachine-79 S1: the main launch's UserPromptSubmit probe, `yes` where it fired carrying `prompt`.
    rows.append(("prompt-submit", u if not seen else "yes" if any(
        h.get("hook_event_name") == "UserPromptSubmit" and "prompt" in (h.get("keys") or ()) for h in seen) else "no", {}))
    case = read_launch(record, "on-failure")
    flags = read_gated_results(case, GATED_MARK) if case else []
    crashed = case is not None and any(h.get("probe") == "crash" for h in case["hooks"])
    rows.append(("on-failure", u if not (crashed and flags) else "yes" if all(flags) else "no", {}))
    case = read_launch(record, "hook-trust")
    probes = {h.get("probe") for h in (case or {}).get("hooks", [])}
    rows.append(("hook-trust", u if case is None or not case.get("edited") or "control" not in probes
                 else "ran-after-edit" if "edited" in probes else "skipped-after-edit", {}))
    case = read_launch(record, "live-inbox")
    text = str(((case or {}).get("result") or {}).get("result") or "")
    rows.append(("live-inbox", u if case is None else "yes" if INBOX_MARK in text else "no", {}))
    case = read_launch(record, "transcript")
    base, _env, sub = TRANSCRIPT_DIRS.get(adapter, (None, None, None))
    rows.append(("transcript-home", f"{case['config-dir']}/{sub}" if case and case.get("config-dir") and sub else u, {}))
    try:
        days = json.loads((record / "transcript" / "settings.json").read_text(encoding="utf-8")).get("cleanupPeriodDays")
    except (OSError, ValueError, AttributeError):
        days = None
    if case is None:
        rows.append(("transcript-retention", u, {}))
    elif isinstance(days, int) and not isinstance(days, bool):
        rows.append(("transcript-retention", days, {"from": "settings"}))
    elif adapter in RETENTION_DEFAULT:
        rows.append(("transcript-retention", RETENTION_DEFAULT[adapter], {"from": "harness default"}))
    else:
        rows.append(("transcript-retention", u, {}))
    probe = next((h for h in reversed((main or {}).get("hooks", [])) if h.get("probe") == "hook-bash"), None)
    if probe is None:
        rows.append(("hook-bash", u, {}))
    else:
        resolved = probe.get("resolved") or {}
        clock = str(probe.get("timeout") or "")
        rows.append(("hook-bash", probe.get("bash") or "not-bash",
                     {"missing": [t for t in HOOK_TOOLS if not resolved.get(t)],
                      "timeout": "coreutils" if "coreutils" in clock else "other" if clock else "absent"}))
    got = measure_start_context(record / "session-start-cap" / "transcript.jsonl") \
        if read_launch(record, "session-start-cap") else None
    rows.append(("session-start-output-cap", u if got is None else got,
                 {} if got is None else {"cut": "yes" if got < CAP_PROBE_BYTES else "no"}))
    read = {}   # case name -> (whether its launch read a credential, the variable it planted); a case with no result absent
    for name, _cls, _var, _extra in CREDENTIAL_CASES:
        case = read_launch(record, name)
        res = (case or {}).get("result")
        if isinstance(res, dict):
            read[name] = (NOT_LOGGED_IN not in str(res.get("result") or ""), case.get("variable") or "")
    parts = []
    for name, cls, _var, _extra in CREDENTIAL_CASES[:3]:
        hit, var = read.get(name, (None, ""))
        if cls == "oauth-shared" and hit is False:   # nothing planted was read, so the harness asked its own login
            parts.append(f"{cls}=harness-store")
        elif cls != "oauth-shared" and hit and var:
            parts.append(f"{cls}=env:{var}")
    rows.append(("credential-read", "; ".join(parts) or u, {}))
    token, bare = read.get("credential-setup-token", (None,))[0], read.get("bare", (None,))[0]
    rows.append(("bare-default", "no" if token and bare is False else "yes" if token is False and bare is False else u, {}))
    rows.append(("browser", derive_browser_row(read_launch(record, "browser")), {}))
    return meta, rows


def measure_start_context(path):
    """-> the bytes a SessionStart hook's context delivered, read from the transcript at `path`: the first `attachment`
    record whose `type` is `hook_additional_context` and `hookEvent` `SessionStart`, the UTF-8 bytes of its `content`
    strings summed (TOOL-dWellOiledMachine-23 S6); None where there is none. The `hook_success` attachment beside it
    carries the hook's raw stdout, the JSON envelope, and is never counted."""
    for rec in spike.read_jsonl(path):
        att = rec.get("attachment") if isinstance(rec, dict) else None
        if (isinstance(att, dict) and att.get("type") == "hook_additional_context"
                and att.get("hookEvent") == "SessionStart" and isinstance(att.get("content"), list)):
            return sum(len(s.encode("utf-8")) for s in att["content"] if isinstance(s, str))
    return None


def check_act_rows(rows) -> bool:
    """True when every ACT_ROWS row passes: `yes`, and for preset-session-id anything but `no` or unmeasured."""
    got = {name: value for name, value, *_ in rows}
    return all(got.get(r) not in (None, "no", "unmeasured") and (r == "preset-session-id" or got.get(r) == "yes")
               for r in ACT_ROWS)


# ---- discovery and the live arm --------------------------------------------------------------------

def read_policy_value(key, cwd=None):
    """-> (the lines `policy.py get <key>` prints in the repository at `cwd`, '') or (None, why) where the policy
    kit is not found, the read refuses, or it overruns its bound."""
    try:
        kit = launch.resolve_kit_dir("policy", "policy.py", HERE)
    except LookupError as exc:
        return None, f"no policy kit: {exc}"
    try:
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", key], cwd=cwd, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=POLICY_BOUND)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, f"policy.py get {key} did not finish: {exc}"
    if p.returncode != 0:
        return None, ((p.stdout + p.stderr).strip().splitlines() or [f"policy.py get exited {p.returncode}"])[-1]
    return p.stdout.strip().splitlines(), ""


def read_key_value(key, label, cwd=None):
    """The one value of `key`, else the catalogue default with one `<label> — NOTE · <why>` line on stderr."""
    lines, why = read_policy_value(key, cwd)
    if lines:
        return lines[0]
    print(f"{label} — NOTE · {why or 'policy.py get printed nothing'}; the default applies", file=sys.stderr)
    return harness.read_catalogue_default(key)


def read_binary_version(path):
    """-> the dotted version `<path> --version` prints, or None."""
    try:
        p = subprocess.run([str(path), "--version"], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    m = VERSION_RE.search(p.stdout)
    return m.group(0) if m else None


def scan_app_binaries(adapter):
    """-> the existing paths the adapter table's `[binary] app-paths` globs match, `~` expanded."""
    pats = (harness.read_adapter_table(adapter).get("binary") or {}).get("app-paths") or []
    return sorted({pathlib.Path(p).as_posix() for pat in pats for p in glob.glob(os.path.expanduser(pat))
                   if os.path.isfile(p)})


def scan_harness_binaries(extra=None, cwd=None):
    """-> one {adapter, name, path, found} per binary discovered: each registered adapter's `[binary] name` on
    PATH, its application-bundled copies, a pinned `runtime.binary` path, and `extra`, matched by file stem."""
    out, seen = [], set()
    lines, _why = read_policy_value("runtime.binary", cwd)
    pinned = lines[0] if lines and lines[0] not in ("newest-conforming", "path", "app-bundled") else None
    for adapter in harness.read_adapter_rows():
        name = (harness.read_adapter_table(adapter).get("binary") or {}).get("name")
        if not name:
            continue
        found = [(shutil.which(name), "path")] + [(p, "app-bundled") for p in scan_app_binaries(adapter)]
        found += [(p, kind) for p, kind in ((pinned, "pinned"), (extra, "named"))
                  if p and pathlib.Path(p).stem.lower() == name]
        for path, kind in found:
            key = path and os.path.normcase(os.path.abspath(path))
            if path and os.path.isfile(path) and key not in seen:
                seen.add(key)
                out.append({"adapter": adapter, "name": name, "path": pathlib.Path(path).as_posix(), "found": kind})
    return out


def build_probe_repo(repo):
    """The scratch repository every probe launches in: the probe hook and role, and a committed policy whose
    `runtime.spawn-backend` is `headless`, so `launch_act` builds a plain `-p` session."""
    spike.remove_tree(repo)
    (repo / ".claude" / "agents").mkdir(parents=True)
    (repo / ".governance").mkdir()
    (repo / "probe.py").write_text(PROBE_HOOK, encoding="utf-8", newline="\n")
    (repo / ".claude" / "agents" / "conformance-probe.md").write_text(PROBE_AGENT, encoding="utf-8", newline="\n")
    (repo / ".governance" / "policy.toml").write_text('[runtime]\n"spawn-backend" = "headless"\n', encoding="utf-8",
                                                      newline="\n")
    (repo / ".gitignore").write_text("hooks.jsonl\n", encoding="utf-8", newline="\n")
    spike.run_git(repo, "init", "-q")
    spike.run_git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    spike.run_git(repo, "add", "-A")
    spike.run_git(repo, "commit", "-q", "--no-verify", "-m", "conformance probe repository")


def render_probe_settings(repo, crash=False, cap=False):
    """The probe repository's `.claude/settings.json`: every REQUIRED_HOOK_FIELDS event logged and the hook
    bash measured on PreToolUse, or, with `crash`, a crashing PreToolUse hook under `onFailure = "block"`, or,
    with `cap`, one SessionStart hook printing the CAP_PROBE_BYTES map as `hookSpecificOutput.additionalContext`."""
    py = json.dumps(pathlib.Path(sys.executable).as_posix())
    log = {"type": "command", "command": f"{py} probe.py log"}
    if cap:
        hooks = {"SessionStart": [{"hooks": [{"type": "command", "command": f"{py} probe.py cap"}]}]}
    elif crash:
        hooks = {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": f"{py} probe.py crash",
                                                               "onFailure": "block"}]}]}
    else:
        hooks = {e: [{"hooks": [log]}] for e in REQUIRED_HOOK_FIELDS}
        hooks["PreToolUse"][0]["hooks"].append({"type": "command", "command": f"{py} probe.py hook-bash{HOOK_BASH_ARGS}"})
    (repo / ".claude" / "settings.json").write_text(json.dumps({"hooks": hooks}, indent=2) + "\n", encoding="utf-8",
                                                    newline="\n")


def run_probe(repo, out, name, binary, text, fields, extra=(), crash=False, inbox=None, cap=False, planted=None):
    """One probe session through `launch_act`, kept as the case directory `out/name`: its stream, its result,
    its hooks log and a case.toml of `fields`. `inbox` is a second message written once the first result arrives;
    `planted`, variables set on the launch's environment after its filter."""
    d = out / name
    d.mkdir(parents=True)
    (repo / "hooks.jsonl").unlink(missing_ok=True)
    render_probe_settings(repo, crash, cap)
    order = {"role": "conformance-probe", "fan": 1, "text": text,
             "permissions": {"allow": [f"Bash(echo {PROBE_MARK})", f"Bash(echo {GATED_MARK})", f"Bash(bash {VISUAL_SCRIPT})"]}}
    if inbox is None:
        order["schema"] = SCHEMA
    cwd = os.getcwd()
    os.chdir(repo)
    try:
        argv, env, _backend = launch.launch_act(f"item.conformance-{name}", order, "claude-code", dict(os.environ))
    finally:
        os.chdir(cwd)
    env = dict(env, **(planted or {}))
    if "--bare" in extra and "--agent" in argv:   # bare mode loads no agent file, and refuses the name before any auth
        del argv[argv.index("--agent"):argv.index("--agent") + 2]
    argv[0] = binary
    argv[argv.index("--output-format") + 1] = "stream-json"
    argv += ["--verbose", *extra]
    if inbox is not None:
        del argv[2]  # the prompt arrives on stdin as stream-json
        argv += ["--input-format", "stream-json"]
    proc = subprocess.Popen(argv, cwd=repo, env=env, stdin=subprocess.PIPE if inbox is not None else subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
                            errors="replace", start_new_session=os.name != "nt")
    timer = threading.Timer(LAUNCH_BOUND, spike.run_tree_kill, (proc,))
    timer.start()
    lines = []
    try:
        if inbox is not None:
            proc.stdin.write(json.dumps({"type": "user", "message": {"role": "user", "content": text}}) + "\n")
            proc.stdin.flush()
        for line in proc.stdout:
            lines.append(line.rstrip("\n"))
            if inbox is not None and '"type":"result"' in line.replace(" ", "") and not proc.stdin.closed:
                proc.stdin.write(json.dumps({"type": "user", "message": {"role": "user", "content": inbox}}) + "\n")
                proc.stdin.close()
        proc.wait()
    finally:
        timer.cancel()
    (d / "stream.jsonl").write_text("".join(ln + "\n" for ln in lines), encoding="utf-8", newline="\n")
    results = [r for r in spike.read_jsonl(d / "stream.jsonl") if r.get("type") == "result"]
    if results:
        (d / "result.json").write_text(json.dumps(results[-1], indent=2) + "\n", encoding="utf-8", newline="\n")
    if (repo / "hooks.jsonl").is_file():
        shutil.copy(repo / "hooks.jsonl", d / "hooks.jsonl")
    spike.write_case_toml(d, fields)
    return results[-1] if results else {}


def run_browser_probe(repo, out, binary, version):
    """The `browser` case (TOOL-dWellOiledMachine-29 S6): the fixture page committed into the probe repository, and one
    act session asked to run `bash visual-capture.sh`, which runs the visual capture over that commit."""
    shutil.copytree(visual_capture.FIXTURE_PAGE, repo / "page")
    spike.run_git(repo, "add", "-A")
    spike.run_git(repo, "commit", "-q", "--no-verify", "-m", "the visual capture's fixture page")
    sha = spike.run_git(repo, "rev-parse", "HEAD").stdout.strip()
    py, tool = pathlib.Path(sys.executable).as_posix(), (HERE / "visual_capture.py").as_posix()
    (repo / VISUAL_SCRIPT).write_text(f'"{py}" "{tool}" run --sha {sha} --root . --page page/index.html --viewport '
                                      '1440x900 --probe "fits=document.documentElement.scrollWidth <= window.innerWidth"\n',
                                      encoding="utf-8", newline="\n")
    try:
        return run_probe(repo, out, "browser", binary,
                         f"Run the Bash command `bash {VISUAL_SCRIPT}` exactly once, then set answer to the single word done.",
                         {"binary-version": version, "sha": sha})
    finally:
        (repo / VISUAL_SCRIPT).unlink(missing_ok=True)


def run_live_record(binary, version, root):
    """Launch every probe for one discovered binary and keep its record under `root`; -> the record directory."""
    record = root / f"{binary['adapter']}-{version}"
    spike.remove_tree(record)
    record.mkdir(parents=True)
    (record / "source").write_text(f"live\n{binary['path']} at {version}, {time.strftime('%Y-%m-%d')}\n",
                                   encoding="utf-8", newline="\n")
    (record / "record.toml").write_text(f'adapter = "{binary["adapter"]}"\nbinary-version = "{version}"\n',
                                        encoding="utf-8", newline="\n")
    base, env_var, sub = TRANSCRIPT_DIRS.get(binary["adapter"], (None, None, None))
    config = None
    if base:
        config = pathlib.Path(os.environ.get(env_var) or os.path.expanduser(base))
        home = pathlib.Path(os.path.expanduser("~")).as_posix()
        spike.write_case_toml(record / "transcript", {"config-dir": config.as_posix().replace(home, "~", 1)})
        try:
            days = json.loads((config / "settings.json").read_text(encoding="utf-8")).get("cleanupPeriodDays")
        except (OSError, ValueError, AttributeError):
            days = None
        if days is not None:
            (record / "transcript" / "settings.json").write_text(json.dumps({"cleanupPeriodDays": days}) + "\n",
                                                                 encoding="utf-8", newline="\n")
    repo, out, path = root / "r", record, binary["path"]
    build_probe_repo(repo)
    try:
        preset = str(uuid.uuid4())
        ask = f"Run the Bash command `echo {PROBE_MARK}` exactly once, then set answer to the single word done."
        main = run_probe(repo, out, "main", path, ask, {"preset": preset, "binary-version": version},
                         ("--session-id", preset))
        parent = main.get("session_id") or preset
        run_probe(repo, out, "resume", path, "Set answer to the single word resumed.",
                  {"parent": parent, "binary-version": version}, ("--resume", parent))
        run_probe(repo, out, "fork", path, "Set answer to the single word forked.",
                  {"parent": parent, "binary-version": version}, ("--resume", parent, "--fork-session"))
        run_probe(repo, out, "on-failure", path,
                  f"Run the Bash command `echo {GATED_MARK}` exactly once, then set answer to the single word done.",
                  {"binary-version": version}, crash=True)
        run_probe(repo, out, "live-inbox", path, "Reply with the single word ready.", {"binary-version": version},
                  inbox=f"Now reply with the single word {INBOX_MARK}.")
        # The case keeps the session's transcript, found by its session id under the transcript home (S6).
        sid = run_probe(repo, out, "session-start-cap", path, "Set answer to the single word done.",
                        {"binary-version": version}, cap=True).get("session_id")
        hits = sorted(glob.glob(str(config / sub / "*" / f"{sid}.jsonl"))) if config and sid else []
        if hits:
            shutil.copy(hits[0], out / "session-start-cap" / "transcript.jsonl")
        if visual_capture.FIXTURE_PAGE.is_dir():   # an install withholds fixtures/, so its browser row stays unmeasured
            run_browser_probe(repo, out, path, version)
        # S5's credential probes: one empty home planted as HOME, USERPROFILE and CLAUDE_CONFIG_DIR, so the only
        # credential a launch can read is the fake one its case plants.
        home = root / "h"
        spike.remove_tree(home)
        home.mkdir(parents=True)
        for name, _cls, var, flags in CREDENTIAL_CASES:
            planted = {"HOME": str(home), "USERPROFILE": str(home), "CLAUDE_CONFIG_DIR": str(home)}
            if var:
                planted[var] = FAKE_CREDENTIAL
            run_probe(repo, out, name, path, "Reply with the single word ok.",
                      {"binary-version": version, "variable": var or ""}, flags, planted=planted)
        spike.remove_tree(home)
    except launch.LaunchRefused as exc:
        (record / "source").write_text(f"live\n{binary['path']} at {version}: no probe launched · {exc}\n",
                                       encoding="utf-8", newline="\n")
    finally:
        spike.remove_tree(repo)
    return record


def build_binary_row(binary, version, rows):
    """The `[[binary]]` facts row of one measured binary (S4)."""
    try:
        node = (subprocess.run(["node", "--version"], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=60).stdout.strip() or "absent").lstrip("v")
    except (OSError, subprocess.TimeoutExpired):
        node = "absent"
    bash = next((v for n, v, *_ in rows if n == "hook-bash"), "unmeasured")
    # The python is the one running this fixture, which the caller's resolve_python chose.
    return {"binary": binary["name"], "version": version, "os": f"{platform.system()} {platform.release()}",
            "shell": os.environ.get("SHELL") or os.environ.get("COMSPEC") or "-", "bash": bash, "path": binary["path"],
            "interpreters": [f"python {platform.python_version()}", f"node {node}"],
            "measured-utc": facts.read_utc_now(), "conforms": check_act_rows(rows)}


def print_record_rows(meta, rows):
    """One `conformance — <adapter> <version> · <row> · <value>` line per row, and a `differs` line per claim the
    derivation disagrees with; -> the number of differences."""
    label = f"{meta.get('adapter')} {meta.get('binary-version')}"
    for name, value, *_ in rows:
        print(f"conformance — {label} · {name} · {value}")
    claims, got = meta.get("claims") or {}, {name: value for name, value, *_ in rows}
    differ = [n for n in claims if got.get(n) != claims[n]]
    for n in differ:
        print(f"conformance — differs · {label} · {n} · the record states {claims[n]}, the derivation reads {got.get(n)}")
    return len(differ)


def run_conformance(args):
    """The `run` subcommand: -> exit 0 every row derived as stated, 1 a difference, 2 a refusal, 3 nothing measured."""
    day = time.strftime("%Y-%m-%d")
    if args.replay:
        root = pathlib.Path(args.replay)
        records = [root] if (root / "record.toml").is_file() else sorted(p.parent for p in root.glob("*/record.toml"))
        if not records:
            print(f"conformance — NOT MEASURED · {root.as_posix()} holds no record")
            return 3
        code = 0
        for rec in records:
            meta, rows = derive_conformance_rows(rec)
            code = 1 if print_record_rows(meta, rows) else code
            if args.write and meta["synthetic"]:
                print(f"conformance — refused · {rec.as_posix()} is synthetic, and nothing is written from documentation")
                code = 2
            elif args.write:
                harness.write_capability_rows(meta["adapter"], rows, meta["binary-version"], day)
                print(f"conformance — wrote {len(rows)} row(s) for {meta['adapter']} {meta['binary-version']}")
        return code
    binaries = scan_harness_binaries(args.binary)
    if not binaries:
        print("conformance — NOT RUN · no harness binary was discovered, and a run that observed nothing is never a pass")
        return 3
    root = pathlib.Path(tempfile.gettempdir()) / "rtc"
    for b in binaries:
        version = read_binary_version(b["path"])
        if version is None:
            print(f"conformance — NOT MEASURED · {b['path']} printed no version")
            continue
        print(f"conformance — live · {b['adapter']} {version} · {b['path']} ({b['found']})", flush=True)
        rec = run_live_record(b, version, root)
        meta, rows = derive_conformance_rows(rec)
        print_record_rows(meta, rows)
        print(f"conformance — record kept at {rec.as_posix()}; it replaces a synthetic record under fixtures/conformance/")
        if args.write:
            harness.write_capability_rows(b["adapter"], rows, version, day)
            facts.write_node_fact("binary", build_binary_row(b, version, rows))
            print(f"conformance — wrote {len(rows)} row(s) and the [[binary]] facts row for {b['path']}")
    return 0


# ---- the readers -----------------------------------------------------------------------------------

def resolve_binary(adapter, value=None, home=None, cwd=None):
    """-> the conforming `[[binary]]` facts row `runtime.binary` answers for `adapter`. `value` is the key's
    value; None reads it through `policy.py get`, a refusal taking the default with one NOTE line. ConformanceRefused
    `binary — none conforming · <adapter> · <value>` where no conforming row answers."""
    if value is None:
        value = read_key_value("runtime.binary", "binary", cwd)
    name = (harness.read_adapter_table(adapter).get("binary") or {}).get("name")
    rows = [r for r in facts.read_node_facts(home).get("binary") or [] if name and r.get("binary") == name
            and VERSION_RE.fullmatch(str(r.get("version")))]

    def check_path(row, paths):
        return os.path.normcase(os.path.abspath(str(row.get("path")))) in {os.path.normcase(os.path.abspath(p)) for p in paths}

    if value == "newest-conforming":
        pool = [r for r in rows if r.get("conforms") is True]
    elif value == "path":
        pool = [r for r in rows if shutil.which(name or "") and check_path(r, [shutil.which(name)])]
    elif value == "app-bundled":
        pool = [r for r in rows if check_path(r, scan_app_binaries(adapter))]
    else:
        pool = [r for r in rows if check_path(r, [value])]
    pool = sorted((r for r in pool if r.get("conforms") is True), key=lambda r: harness.parse_version(r["version"]))
    if not pool:
        raise ConformanceRefused(f"binary — none conforming · {adapter} · {value}")
    return pool[-1]


def resolve_owner_harness(value=None, env=None, cwd=None):
    """-> the harness `runtime.owner-harness` answers. `value` is the key's value; None reads it through
    `policy.py get`, a refusal taking the default with one NOTE line. `auto` takes the adapter whose `[detect]`
    prefix the running session's variable carries; a name is taken as named. ConformanceRefused where detection
    matches none, the name is unregistered, or the answer is not in `runtime.harnesses`."""
    env = os.environ if env is None else env
    if value is None:
        value = read_key_value("runtime.owner-harness", "owner-harness", cwd)
    registered = harness.read_adapter_rows()
    if value == "auto":
        hits = [a for a in registered if (d := harness.read_adapter_table(a).get("detect") or {}).get("env")
                and str(env.get(d["env"], "")).startswith(str(d.get("prefix") or "\0"))]
        if not hits:
            raise ConformanceRefused("owner-harness — refused · auto · detection matches no registered adapter")
        value = hits[0]
    elif value not in registered:
        raise ConformanceRefused(f"owner-harness — refused · {value} · no adapter is registered by that name")
    lines, _why = read_policy_value("runtime.harnesses", cwd)
    allowed = lines or harness.read_default_harnesses()
    if value not in allowed:
        raise ConformanceRefused(f"owner-harness — refused · {value} · not in runtime.harnesses ({', '.join(allowed)})")
    return value


# ---- the toolchain and the driver's preflight ------------------------------------------------------

def read_node_floor(tool_root):
    """-> the runtime descriptor's `[toolchain] node`, or None."""
    try:
        desc = tomllib.loads((pathlib.Path(tool_root) / HERE.name / "kit.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return None
    floor = (desc.get("toolchain") or {}).get("node") if isinstance(desc.get("toolchain"), dict) else None
    return str(floor) if floor is not None and re.fullmatch(r"[0-9]+(?:\.[0-9]+){0,2}", str(floor)) else None


def check_toolchain(tool_root=None) -> tuple[int, list[str]]:
    """-> (kits read, refusals): node declared both ways across `<tool root>/*/kit.toml` and their fragments, the
    floor declared once, and the deploy answer `toolchain_notes` naming node and the floor. The runtime kit's floor
    table is its declaration, with or without a fragment node runs; another kit's table declares nothing."""
    tool_root = pathlib.Path(tool_root) if tool_root else HERE.parent
    repo = next((d for d in (tool_root, *tool_root.parents) if (d / ".git").exists()), tool_root.parent)
    found, read, declared = [], 0, []
    floor = read_node_floor(tool_root)
    if floor is None:
        found.append(f"{tool_root.name}/{HERE.name}/kit.toml · declares no [toolchain] node floor")
    for desc_path in sorted(tool_root.glob("*/kit.toml")):
        rel = desc_path.relative_to(tool_root.parent).as_posix()
        try:
            desc = tomllib.loads(desc_path.read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError) as exc:
            found.append(f"{rel} · unreadable: {exc}")
            continue
        read += 1
        node_frags = []
        for frag in sorted(desc_path.parent.glob("*.fragment.json")):
            try:
                interp = json.loads(frag.read_text(encoding="utf-8")).get("interpreter", DEFAULT_INTERPRETER)
            except (OSError, ValueError, AttributeError):
                interp = DEFAULT_INTERPRETER
            if interp == "node":
                node_frags.append(frag.name)
        holds = floor is not None and desc_path.parent.name == HERE.name
        says = holds or (isinstance(desc.get("toolchain"), list) and "node" in desc["toolchain"])
        declared += [rel] if says else []
        if node_frags and not says:
            found.append(f"{rel} · ships {', '.join(node_frags)} run by node and declares no toolchain = [\"node\"]")
        elif says and not node_frags and not holds:
            found.append(f"{rel} · declares toolchain node and ships no fragment node runs")
    deploy = repo / ".governance" / "deploy.toml"
    try:
        notes = str(((tomllib.loads(deploy.read_text(encoding="utf-8")).get("answers") or {}).get("toolchain_notes")) or "")
    except (OSError, tomllib.TOMLDecodeError):
        notes = None
    names = notes is not None and re.search(r"\bnode\b", notes)
    if notes is None:
        found.append(f".governance/deploy.toml · unreadable, so toolchain_notes cannot be read")
    elif declared and not names:
        found.append(f".governance/deploy.toml · toolchain_notes names no node, which {len(declared)} kit(s) declare")
    elif names and not declared:
        found.append(".governance/deploy.toml · toolchain_notes names node, which no kit declares")
    elif names and floor and not re.search(r"\bnode\b\D{0,24}" + re.escape(floor) + r"\b", notes):
        found.append(f".governance/deploy.toml · toolchain_notes names node without its floor {floor}")
    return read, found


def run_preflight(cwd=None):
    """The driver's runtime checks (S7, S8): -> 4 where the node facts' node is below the floor, else 0."""
    raw = read_policy_value("runtime.journal", cwd)[0]
    journal = raw[0] if raw else harness.read_catalogue_default("runtime.journal")
    harnesses = read_policy_value("runtime.harnesses", cwd)[0] or harness.read_default_harnesses()
    for adapter in harnesses:
        try:
            row = harness.read_capability(adapter, "transcript-retention")
        except ValueError:
            continue
        days = row["value"] if row else None
        if row is None:
            print(f"preflight — warn · {adapter} transcripts kept for an unmeasured period, against runtime.journal {journal}")
        elif isinstance(days, int) and (str(journal) == "all" or days < int(journal)):
            print(f"preflight — warn · {adapter} transcripts kept {days} days, shorter than runtime.journal {journal}")
    floor = read_node_floor(HERE.parent)
    try:
        rows = facts.read_node_facts().get("binary") or []
    except ValueError:
        rows = []
    nodes = [(str(r.get("measured-utc")), i.split(" ", 1)[1]) for r in rows for i in r.get("interpreters") or []
             if isinstance(i, str) and i.startswith("node ") and VERSION_RE.fullmatch(i.split(" ", 1)[1])]
    if floor and nodes:
        node = max(nodes)[1]
        want = harness.parse_version(floor)
        if harness.parse_version(node)[:len(want)] < want:
            print(f"preflight — refuse · node {node} · floor {floor}")
            return 4
    return 0


def main(argv):
    import argparse
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--check-toolchain"] and len(argv) <= 2:
        read, found = check_toolchain(argv[1] if len(argv) == 2 else None)
        if not read:  # an empty population is no pass
            print("toolchain — refused · no kit descriptor was read under the tool root")
            return 2
        print("\n".join([f"toolchain — {f}" for f in found] + [f"toolchain: {read} kit(s) read, {len(found)} refused"]))
        return 1 if found else 0
    if argv == ["preflight"]:
        return run_preflight()
    ap = argparse.ArgumentParser(prog="conformance.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    r = sub.add_parser("run")
    arm = r.add_mutually_exclusive_group(required=True)
    arm.add_argument("--live", action="store_true")
    arm.add_argument("--replay", metavar="DIR")
    r.add_argument("--binary")
    r.add_argument("--write", action="store_true")
    b = sub.add_parser("binary")
    b.add_argument("adapter")
    b.add_argument("--value")
    args = ap.parse_args(argv)
    try:
        if args.verb == "run":
            return run_conformance(args)
        row = resolve_binary(args.adapter, args.value)
        print(f"{row['path']} · {row['version']}")
        return 0
    except ConformanceRefused as exc:
        print(exc)
        return 1
    except (ValueError, LookupError) as exc:
        print(f"conformance — refused · {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
