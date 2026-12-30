#!/usr/bin/env python3
"""settings-merge.py — idempotently wire a hook into a target repo's .claude/settings.json.
Stdlib only (json, argparse, pathlib), at the interpreter floor python-floor.txt in gov's lib dir declares.

# gov:kit settings-merge@1.25

The default fragment, with no --fragment, is the roles kit's `spawn-guard.fragment.json`, READ FROM ITS
FILE and never typed here (TOOL-dBoundRoles-25 §8 F4), found through the sibling-kit resolver: the
`Workflow|Agent` spawn guard, whose rendered entry is

    {"hooks": {"PreToolUse": [
      {"matcher": "Workflow|Agent",
       "hooks": [{"type": "command",
                  "command": "node \\"${CLAUDE_PROJECT_DIR}/<prefix>/roles/spawn-guard.js\\""}]}]}}

A target holding no roles kit has no default, and a run with no --fragment exits 2 naming it.

Idempotent by structure: a re-run finds the existing matcher group already carrying the fragment's
marker in a command and makes NO change (apply-twice-changed = 0). Existing keys and any other
groups under that event are preserved; a foreign command inside the matcher group is kept alongside.

A wired target is DETECTED by grepping the fragment's `marker` in .claude/settings.json — JSON
carries no comment marker, so that command substring IS the deployer's "is-it-wired?" signal, and
it is what <prefix>/check-wiring.sh joins each arm on.

Usage:
    python <prefix>/settings-merge.py [SETTINGS_FILE] [--fragment F] [--hook-path P] [--check]
    python <prefix>/settings-merge.py --selftest      (or: --resolve-fragment F)
      SETTINGS_FILE  default .claude/settings.json (resolved from cwd = target repo root)
      --fragment     a JSON file declaring {name, event, matcher, marker, hook_path} plus the
                     optional {interpreter, args}; omitted = the roles kit's
                     spawn-guard.fragment.json (matcher "Workflow|Agent"), read from its file
      --hook-path    override the fragment's hook_path (the copied hook, repo-relative)
      --check        report drift without writing: exit 1 if a merge WOULD change the file
      --unwire       with --fragment: remove that fragment's entry instead of merging it, from
                     its event+matcher group only (dropping a group it empties); a foreign
                     command is kept and an absent entry is exit 0 (TOOL-aRepatriatedFork-11)
      --resolve-fragment  print the fragment's hook_path with `{kit}`/`{here}` expanded, then
                     exit — the value the merge would write; check-wiring.sh carries the same
                     verb and the hook-destinations gate asserts the two agree
      --resolve-legacy F  print F's name when SETTINGS_FILE holds F's own pre-dispatcher entry under
                     its event (the `check_ours` join), nothing otherwise; writes nothing. govkit
                     reads it before its merge, which takes that entry out (TOOL-dWellOiledMachine-82)
      --resolve-hook P  print P, a repo-relative hook path already expanded, or the target's
                     `adopter-owned` copy of it from `.governance/install.json`; exit 2 on a row
                     it refuses. check-wiring.sh CALLS this rather than reading the receipt itself
      --resolve-target  print the file the core guards install into, as `install.guards` names it
      --install-guards  the operator's act under `install.guards = "managed"`, run from the repository's
                     root: write the guards into this machine's managed settings (THE MANAGED GUARDS, below)
      --check-guards  under `managed`, one line per guard of what the managed files hold; exit 1 on an
                     `UNWIRED` line. Nothing, and exit 0, under `project`
    With neither, the default fragment's `{here}` hook_path resolves against that fragment's own
    location, so the pack is wired wherever the roles kit landed.
      --selftest     run the in-file assert suite in a tempdir; exit 0 on pass
Exit: 0 wired (already present OR merged this run) · 1 --check found drift · 2 error.

THE FRAGMENT SCHEMA, and which fields vary. Five keys are REQUIRED — `name` (messages only),
`event`, `matcher`, `marker`, `hook_path` — and three are OPTIONAL, `interpreter` (`node` or `bash`,
default `node`), `args` (a list of tokens, default empty) and `purpose`, what the hook is for: a string
of one line and at most 120 bytes, or `{"pending": "<ask id>"}` while an owner ask holds it
(TOOL-dWellOiledMachine-22 S1). `purpose` is read by the runtime kit's `purposes.py` and NEVER
rendered into the settings entry. A pack may also carry `needs-env`, one environment variable name: it is
rendered into the pack row, and the dispatcher does not start the pack where that variable is unset or empty
(TOOL-aSparedStart-1). The entry's shape is otherwise FIXED:
`type: command` and the `${CLAUDE_PROJECT_DIR}` spelling vary for nobody. The two optional keys
exist because the kickoff engine is a bash script that takes a verb (`--card --write`), and the
three fragments shipped before them carry neither, so they render byte-identically to before. Args
render as UNQUOTED argv tokens joined by single spaces — the one shape under which a marker is a
substring of the command in BOTH readers, this file's plain view and check-wiring's
whitespace-stripped one — so the loader admits only a closed character class for them.

Dedup is a substring test on the marker AND the hook's basename (`check_ours`), scoped to the event:
an entry carrying both under the same event is THIS hook wherever it sits — the marker alone
took an adopter's `--write-log` hook for the card writer (F5 of the aReplayedCard closing review). Since TOOL-dRetiredFork-14 one whose whole rendered
command differs is REWRITTEN in place (a stale path OR a changed argument list); since
TOOL-aReplayedCard-2 one sitting in a group whose matcher is not the fragment's is MOVED to the
fragment's group, and the group it left is dropped if that emptied it. Two fragments declaring one
matcher share one group, which is how `merge` has always grouped.
"""
from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath, PureWindowsPath

# TOOL-aRepatriatedFork-46: a SIBLING kit is reached through the resolver, which reads the install receipt
# first, never by joining its name to this file's own directory.
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


# >>> resolve_bash_py -- canonical copy: resolve_bash.py in the gov lib dir (byte-identical; gated)
BASH_NAMES = ("bash.exe", "bash")


def wrong_shell_at(path, wsl):
    """True when `path` is a Windows checkout under WSL: `wsl` set and `path` under a single-letter
    `/mnt/<drive>/`, WSL's mount of a Windows drive (TOOL-dWitnessedBar-27). The twin of the shell
    block `refuse_wrong_shell`'s `wrong_shell_at` in `refuse-wrong-shell.sh` in the gov lib dir; a
    WSL path on its own disk, and any path where no WSL marker is set, is green."""
    p = str(path)
    return bool(wsl) and len(p) > 6 and p.startswith("/mnt/") and "a" <= p[5] <= "z" and p[6] == "/"


def scan_bash(script="", host=""):
    r"""`(found, tried, refusal)`: the bash to run, found by RUNNING each candidate, never by its name.

    GOV_BASH first, and when it is set nothing after it is tried; then Git's own `bin/bash.exe`, the
    third parent of `git --exec-path`; then each PATH directory's BASH_NAMES, a System32 or
    WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
    its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
    the answer must start MINGW or MSYS, so WSL's launcher, which answers `Linux` and drops `$1`, is
    refused under any name (gotcha subprocess-resolves-a-different-shell). Past GOV_BASH every
    candidate is run, `tried` holding one `<candidate>: <why>` for each and a repeat never twice;
    `found` is the first that passed, or "" with `refusal` naming every `tried` line, and the bare name
    `bash` is never returned. `host` is `windows` or `posix`, this host's when empty. No memo: an
    adapter keeps its own, so this stays a function a truth table can call twice. On a `posix` host
    the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/` returns
    no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried."""
    host = host or ("windows" if os.name == "nt" else "posix")
    if host == "posix":
        here = os.path.abspath(__file__)
        wsl = bool(os.environ.get("WSL_DISTRO_NAME")) or os.path.exists("/proc/sys/fs/binfmt_misc/WSLInterop")
        if wrong_shell_at(here, wsl):
            return "", [], ("WSL is running " + here + " from a Windows checkout under /mnt/; "
                            "run it with Git's bash (C:/Program Files/Git/bin/bash.exe)")
    tried, seen = [], set()

    def run_probe(cand):
        try:
            r = subprocess.run([cand, "-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", str(script)],
                               stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return "did not run"
        u = r.stdout.decode("utf-8", "replace").replace("\x00", "").split("\n")[0].strip()
        if not u:
            return "did not run"
        if host == "windows" and not u.startswith(("MINGW", "MSYS")):
            return "answered " + u
        return "runs" if r.returncode == 0 else "cannot see " + str(script)

    def check_candidate(cand):
        key = cand.lower() if host == "windows" else cand
        if key in seen:
            return False
        seen.add(key)
        low = cand.lower()
        why = "a launcher" if "/system32/" in low or "/windowsapps/" in low else run_probe(cand)
        tried.append(cand + ": " + why)
        return why == "runs"

    gov = os.environ.get("GOV_BASH", "")
    if gov:
        why = run_probe(gov)
        tried.append(gov + ": " + why)
        if why == "runs":
            return gov, tried, ""
        return "", tried, ("GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: "
                           "an override that is set and unusable is refused, never a fall-through")
    try:
        r = subprocess.run(["git", "--exec-path"], stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        ex = r.stdout.decode("utf-8", "replace").strip().replace("\\", "/") if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        ex = ""
    found = ""
    if not ex:
        tried.append("git --exec-path: did not run")
    else:
        cand = "/".join(ex.rstrip("/").split("/")[:-3]) + "/bin/bash.exe"
        if not os.path.isfile(cand):
            tried.append(cand + ": absent")
        elif check_candidate(cand):
            found = cand
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for name in BASH_NAMES:
            cand = (d.rstrip("/\\") + "/" + name).replace("\\", "/")
            if d and os.path.isfile(cand) and check_candidate(cand):
                found = found or cand
    if found:
        return found, tried, ""
    return "", tried, ("no bash runs" + (" that can see " + str(script) if script else "") + ": "
                       + "; ".join(tried) + "; set GOV_BASH to Git's bash")
# <<< resolve_bash_py

KIT_SETTINGS_MERGE_VERSION = "1.25"  # gov:kit settings-merge@1.25 — engine identity
def _kit_rel() -> str:
    """Where this kit sits, relative to the target repo root — DERIVED, never spelled.

    `.claude/hooks/` used to be the wired location and it had one property nobody wrote down: it is
    the SAME PATH IN EVERY REPO, so a hook_path naming it was correct for every adopter without
    anyone resolving anything. Moving the wired copy under the kit directory gives that property up,
    and a constant naming gov's own prefix would be wrong in every tree that installs elsewhere.

    This script's docstring already fixes cwd as the target repo root, so the kit's own directory
    relative to cwd IS the prefix. The fallback is the kit-root NAME alone, which is a default and
    not a path — a repo that somehow runs this from outside its own tree gets the conventional
    answer rather than an absolute path baked into a settings file.
    """
    try:
        return Path(__file__).resolve().parent.relative_to(Path.cwd().resolve()).as_posix()
    except (ValueError, OSError):
        return "tools"  # a name-only default when run from outside the tree it writes into; whether it should refuse instead is the settings-merge owner's call (TOOL-aRepatriatedFork-2 section 8 F4)


# THE DEFAULT FRAGMENT (TOOL-dBoundRoles-25 S6, §8 F4): the roles kit's spawn guard, read from the file that
# kit ships beside the hook and never typed here, so the fragment is stated once. Found through the
# sibling-kit resolver, the receipt first, then this file's directory and its parent.
DEFAULT_FRAGMENT = "spawn-guard.fragment.json"


def resolve_default_fragment() -> Path:
    """The roles kit's `spawn-guard.fragment.json` in THIS install; ValueError naming the three places looked
    where no roles kit resolves, which `main` turns into exit 2: with no fragment there is nothing to wire."""
    try:
        return resolve_kit_dir("roles", DEFAULT_FRAGMENT, Path(__file__).resolve().parent) / DEFAULT_FRAGMENT
    except LookupError as e:
        raise ValueError(f"no --fragment, and the default fragment is the roles kit's {DEFAULT_FRAGMENT}, "
                         f"which this install does not hold ({e}); install the roles kit, or pass --fragment") from None


_FRAGMENT_KEYS = ("name", "event", "matcher", "marker", "hook_path")
# The two OPTIONAL keys and their defaults. `interpreter` is a CLOSED pair, refused by name outside
# it: the value is the first word of a command Claude Code runs, so an open set would be a way to
# put an arbitrary program there through a data file. `args` render UNQUOTED, so each token is held
# to a character class that cannot carry whitespace, a quote or a shell metacharacter.
_INTERPRETERS = ("node", "bash")
_DEFAULT_INTERPRETER = "node"
_SAFE_ARG = re.compile(r"^[A-Za-z0-9_.=/:@+-]+$")


def load_fragment(path: Path, pack: bool = True) -> dict:
    """Read + validate a fragment file. Every required key must be a non-empty string; the two
    optional ones are defaulted when absent and refused when malformed. With `pack`, the default, the
    six pack fields are graded too (TOOL-dWellOiledMachine-10 S1); `--resolve-fragment`, which prints a
    hook path and renders nothing, reads without them.

    A fragment missing `marker` would leave the dedup test and check-wiring's arm nothing to join
    on, so this refuses rather than defaulting: a silently marker-less fragment re-appends its hook
    on every run and reports UNWIRED forever.
    """
    try:
        frag = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ValueError(f"cannot read fragment {path}: {e}") from e
    if not isinstance(frag, dict):
        raise ValueError(f"fragment {path} is not a JSON object")
    bad = [k for k in _FRAGMENT_KEYS if not isinstance(frag.get(k), str) or not frag[k].strip()]
    if bad:
        raise ValueError(f"fragment {path} missing/empty: {', '.join(bad)}")
    out = {k: frag[k] for k in _FRAGMENT_KEYS}
    interp = frag.get("interpreter", _DEFAULT_INTERPRETER)
    if interp not in _INTERPRETERS:
        raise ValueError(f"fragment {path} names interpreter {interp!r}; the closed set is "
                         f"{', '.join(_INTERPRETERS)} — it is the first word of a command Claude Code runs")
    args = frag.get("args", [])
    if not isinstance(args, list) or any(not isinstance(a, str) or not _SAFE_ARG.match(a) for a in args):
        raise ValueError(f"fragment {path} args must be a list of tokens matching {_SAFE_ARG.pattern}; "
                         f"they render UNQUOTED into a command Claude Code runs")
    out["interpreter"], out["args"] = interp, args
    # TOOL-dWellOiledMachine-22 S1: checked here and never rendered, so it is not copied into `out`.
    if "purpose" in frag and not check_purpose_shape(frag["purpose"]):
        raise ValueError(f"fragment {path} purpose must be a string of one line and at most "
                         f"{_PURPOSE_MAX_BYTES} bytes, or {{\"pending\": \"<ask id>\"}}")
    if pack:
        out.update(check_pack_fields(frag, path))
    return out


# THE PACK CONTRACT (TOOL-dWellOiledMachine-10 S1): six fields every fragment carries beside its five, read
# into the pack table and by the dispatcher. `witness` is the one that may be absent. `needs-env`, beside
# them, is optional too: the environment variable without which the dispatcher does not start the pack
# (TOOL-aSparedStart-1 S2).
_PACK_FIELDS = ("owner", "class", "failure", "budget-ms", "key")
_PACK_CLASSES = ("refuse", "warn", "record")
_PACK_FAILURES = ("closed", "open")
_POLICY_KEY = re.compile(r"\A(?:none|[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)+)\Z")
_ENV_NAME = re.compile(r"\A[A-Z][A-Z0-9_]*\Z")


def check_pack_fields(frag: dict, path) -> dict:
    """The six pack fields -> {field: value}; ValueError naming the file and the field outside its set."""
    def raise_field_refusal(field: str, why: str):
        raise ValueError(f"fragment {path} field {field}: {why}")
    out = {}
    for k in ("owner", "key"):
        v = frag.get(k)
        if not isinstance(v, str) or not v.strip() or any(c.isspace() for c in v):
            raise_field_refusal(k, "missing, empty or holding whitespace")
        out[k] = v
    if not _POLICY_KEY.match(out["key"]):
        raise_field_refusal("key", f"{out['key']!r} is neither none nor a policy key")
    for k, allowed in (("class", _PACK_CLASSES), ("failure", _PACK_FAILURES)):
        if frag.get(k) not in allowed:
            raise_field_refusal(k, f"{frag.get(k)!r} is outside {', '.join(allowed)}")
        out[k] = frag[k]
    b = frag.get("budget-ms")
    if not isinstance(b, int) or isinstance(b, bool) or b <= 0:
        raise_field_refusal("budget-ms", f"{b!r} is not a positive integer")
    out["budget-ms"] = b
    w = frag.get("witness")
    if w is not None:
        if not (isinstance(w, dict) and sorted(w) == ["reader", "record"]
                and all(isinstance(v, str) and v.strip() and "\n" not in v for v in w.values())):
            raise_field_refusal("witness", "must be {record, reader}, each a one-line string, or absent")
        out["witness"] = w
    n = frag.get("needs-env")
    if n is not None:
        if not isinstance(n, str) or not _ENV_NAME.match(n):
            raise_field_refusal("needs-env", f"{n!r} is no variable name of upper-case letters, digits and "
                                             f"underscores opening with a letter")
        out["needs-env"] = n
    r = check_refusal_fields(frag, path)
    if r is not None:
        out["refusal"] = r
    return out


# THE REFUSAL FIELDS (TOOL-dWellOiledMachine-31 S1): a `refuse` pack's `refusal`, one {rule, remedy, actor} per
# rule it refuses under, beside `_PACK_FIELDS` as `witness` is. REFUSAL_ACTORS is a COPY of `actors` in
# `[return.refusal]` of the roles kit's role-schema.toml (TOOL-dBoundRoles-26), held equal to it by the
# selftest's parity arm (§8 F5), so a pack of any kit is graded without the roles kit installed.
REFUSAL_ACTORS = ("self", "producer", "driver", "owner", "build:<slug>")
_REFUSAL_RULE = re.compile(r"\A[a-z][a-z0-9-]*\Z")
# ponytail: a generic slug shape, not the memory-tree kit's policy-driven grammar, which this standalone file cannot read.
_REFUSAL_SLUG = re.compile(r"\A[A-Za-z0-9][A-Za-z0-9-]*\Z")
_REFUSAL_REMEDY_MAX = 200
# TOOL-dWellOiledMachine-49 S7: a `self` row's `remedy-call`, the tool call its remedy makes or `none`.
_REFUSAL_KEYS = {"rule", "remedy", "actor"}
_REMEDY_CALL_TOOL = re.compile(r"\A[A-Za-z][A-Za-z0-9_]*\Z")


def check_refusal_fields(frag: dict, path):
    """A fragment's `refusal` -> the list, or None for a `warn` or `record` pack, which carries none;
    ValueError naming the file, the rule and the field a refusing pack's declaration breaks."""
    v = frag.get("refusal")
    if frag.get("class") != "refuse":
        if v is not None:
            raise ValueError(f"fragment {path} field refusal: a {frag.get('class')} pack refuses nothing, so it carries none")
        return None
    if not isinstance(v, list) or not v:
        raise ValueError(f"fragment {path} field refusal: a refuse pack declares a non-empty list of "
                         "{rule, remedy, actor}, one per rule it refuses under")
    seen = set()
    for i, d in enumerate(v):
        rule = d.get("rule") if isinstance(d, dict) else None
        where = f"fragment {path} refusal rule {rule if isinstance(rule, str) else f'#{i}'}"
        if not isinstance(d, dict) or not _REFUSAL_KEYS <= set(d) <= _REFUSAL_KEYS | {"remedy-call"}:
            raise ValueError(f"{where} field refusal: each row is exactly {{rule, remedy, actor}}, and remedy-call")
        if not isinstance(rule, str) or not _REFUSAL_RULE.match(rule):
            raise ValueError(f"{where} field rule: {rule!r} is not {_REFUSAL_RULE.pattern}")
        if rule in seen:
            raise ValueError(f"{where} field rule: {rule} is declared twice")
        seen.add(rule)
        rem = d["remedy"]
        if (not isinstance(rem, str) or not rem.strip() or len(rem.encode("utf-8")) > _REFUSAL_REMEDY_MAX
                or any(ord(c) < 32 or ord(c) == 127 for c in rem)):
            raise ValueError(f"{where} field remedy: one line of 1 to {_REFUSAL_REMEDY_MAX} bytes with no control byte")
        actor = d["actor"]
        kind, _, slug = actor.partition(":") if isinstance(actor, str) else ("", "", "")
        if not (actor in REFUSAL_ACTORS[:-1] or (kind == "build" and _REFUSAL_SLUG.match(slug))):
            raise ValueError(f"{where} field actor: {actor!r} is none of {', '.join(REFUSAL_ACTORS)}")
        check_remedy_call(d.get("remedy-call"), actor, where)
    return v


def check_remedy_call(call, actor: str, where: str) -> None:
    """S7 (TOOL-dWellOiledMachine-49): a `self` row declares `remedy-call`, `{"tool": <name>, "input": {...}}` or
    `none` where its remedy is to refrain or is no tool call; another actor's row names no call, `none` at most,
    since the remedy is not the refused session's to make. ValueError naming the field otherwise."""
    if call is None:
        if actor == "self":
            raise ValueError(f"{where} field remedy-call: a self row declares the tool call its remedy makes, "
                             '{"tool": "<name>", "input": {...}}, or "none" where it makes none')
        return
    if call == "none":
        return
    if actor != "self":
        raise ValueError(f"{where} field remedy-call: only a self row names a call; a {actor} row carries none or no remedy-call")
    if not (isinstance(call, dict) and sorted(call) == ["input", "tool"] and isinstance(call["tool"], str)
            and _REMEDY_CALL_TOOL.match(call["tool"]) and isinstance(call["input"], dict)):
        raise ValueError(f"{where} field remedy-call: {json.dumps(call)[:80]} is neither none nor "
                         '{"tool": "<name>", "input": {...}}')


def check_remedy_calls(kit: Path, table_text: str) -> int:
    """S7: the candidate pack table through the dispatcher's `--probe-remedies`, run from the target root, its lines
    printed -> 0, or 2 where another refusing pack refuses a declared remedy or the probe did not run. The table is
    a temp file, removed after."""
    fd, tmp = tempfile.mkstemp(prefix="remedy-probe.", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(table_text)
        p = subprocess.run(["node", str(kit / DISPATCHER), "--probe-remedies", tmp], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=300,
                           env=dict(os.environ, CLAUDE_PROJECT_DIR=str(Path.cwd())))
    except (OSError, subprocess.SubprocessError) as e:
        print(f"settings-merge: the remedy probe did not run ({e}), so nothing is rendered", file=sys.stderr)
        return 2
    finally:
        Path(tmp).unlink(missing_ok=True)
    if p.stdout.strip():
        print(p.stdout.rstrip("\n"))
    if p.returncode != 0:
        print(f"settings-merge: the remedy probe exited {p.returncode}{': ' + p.stderr.strip() if p.stderr.strip() else ''}"
              ", so nothing is rendered", file=sys.stderr)
        return 2
    return 0


def read_refusal_actors(schema: Path) -> tuple:
    """The `actors` of `[return.refusal]` in a role schema, as a tuple; () where the file or the table is absent."""
    import tomllib  # noqa: PLC0415 — read by the selftest's parity arm alone
    try:
        with open(schema, "rb") as fh:
            return tuple(((tomllib.load(fh).get("return") or {}).get("refusal") or {}).get("actors") or ())
    except (OSError, tomllib.TOMLDecodeError):
        return ()


def render_pack_fields(frag: dict) -> str:
    """`--resolve-pack`: a loaded fragment, one `key=value` per line, the one view check-wiring reads."""
    lines = [f"{k}={frag[k]}" for k in ("name", "event", "matcher", "marker", "hook_path", "interpreter")]
    lines.append("args=" + " ".join(frag["args"]))
    lines += [f"{k}={frag[k]}" for k in _PACK_FIELDS]
    lines += [f"refusal.{d['rule']}={d['actor']} · {d['remedy']}" for d in frag.get("refusal") or ()]
    if frag.get("witness"):
        lines += [f"witness.record={frag['witness']['record']}", f"witness.reader={frag['witness']['reader']}"]
    if frag.get("needs-env"):
        lines.append(f"needs-env={frag['needs-env']}")
    return "\n".join(lines)


_PURPOSE_MAX_BYTES = 120


def check_purpose_shape(purpose) -> bool:
    """A fragment's `purpose`: a one-line string of at most 120 bytes, or `{"pending": "<ask id>"}` with a
    one-line id (TOOL-dTotalRecall-16 S1's pending form)."""
    if isinstance(purpose, dict) and list(purpose) == ["pending"]:
        purpose = purpose["pending"]
    return (isinstance(purpose, str) and bool(purpose.strip()) and "\n" not in purpose and "\r" not in purpose
            and len(purpose.encode("utf-8")) <= _PURPOSE_MAX_BYTES)


def render_command(hook_path: str, interpreter: str = _DEFAULT_INTERPRETER, args=()) -> str:
    # forward slashes on purpose: ${CLAUDE_PROJECT_DIR} + POSIX path is identical on every OS.
    # ARGUMENTS ARE UNQUOTED and single-space joined — the shape the live check-wiring entry has
    # always had, and the one under which a marker is a substring of the command in both readers.
    # `load_fragment` is what makes that safe: every token passed the closed class above.
    return f'{interpreter} "${{CLAUDE_PROJECT_DIR}}/{hook_path}"' + "".join(f" {a}" for a in args)


def resolve_hook_path(hook_path: str, frag_file: str | None = None) -> str:
    """Expand a `{kit}`- or `{here}`-relative hook_path against the fragment's own location.

    A fragment is DATA shipped verbatim, so it cannot name gov's prefix and stay correct for an
    adopter who installs elsewhere. `.claude/hooks/` used to hide that problem by being the same
    path in every repo; naming the kit directory gives that up, so the fragment names the kit
    SYMBOLICALLY and this resolves it. A path with no placeholder is returned untouched, so an
    explicit --hook-path and every older fragment keep working exactly as before.

    `{here}` is the fragment's OWN directory. It exists for a `kind = "flat"` kit: the kickoff engine
    ships to `{prefix}/manifest-check.sh` and its fragments sit beside it, so `{kit}` — two
    directories up — names `skills/` in gov and the parent of the prefix in an adopter, neither of
    which holds the engine. It resolves ONLY against a fragment file: with none there is no "here",
    and an empty derivation refuses rather than guessing a prefix.
    """
    # RESOLVED AGAINST THE FRAGMENT'S OWN LOCATION when one was supplied, and only otherwise
    # against this script's. The two differ whenever a repo installs its kits at more than one
    # prefix -- and the checker's own fixtures do exactly that -- so deriving from settings-merge's
    # directory would write a command naming a kit root the hook does not live under. A fragment
    # sits at <kit>/<dir>/x.fragment.json, so two parents up is its kit prefix, empty at the root.
    if frag_file:
        here = Path(frag_file).resolve().parent
        try:
            here_rel = here.relative_to(Path.cwd().resolve()).as_posix()
        except (ValueError, OSError):
            here_rel = None
        if "{here}" in hook_path:
            if here_rel is None:
                raise ValueError(f"cannot resolve {{here}} for {frag_file}: it is not under {Path.cwd()}, "
                                 f"the target root every path here is relative to")
            hook_path = hook_path.replace("{here}/", (here_rel + "/") if here_rel != "." else "")
        rel = _kit_rel() if here_rel is None else PurePosixPath(here_rel).parent.as_posix()
        if rel == ".":
            rel = ""
        return resolve_owned_hook(hook_path.replace("{kit}/", (rel + "/") if rel else ""))
    if "{here}" in hook_path:
        raise ValueError("a {here} hook_path resolves only against a fragment file, and none was given")
    return hook_path.replace("{kit}", _kit_rel())


# govkit's grade for an `[[own]].path`, carried here because govkit ships to no target: the STRICT
# token class of its `demand_safe_token`, the containment of its `demand_contained_dest` and the
# normpath equality `resolve_owned_rows` demands. `measure_contract_parity` re-grades the receipt's
# copy of that path with the same three before using it, because the receipt is a tracked file anyone
# can edit. This is that rule, not a third one: the class admits no `\`, `"`, `$`, backtick or space.
_OWNED_PATH = re.compile(r"\A[A-Za-z0-9_./~@+-]+\Z")


def check_hook_path(p, where: str) -> None:
    """The grade above of the hook path `p`, whatever names it: ValueError opening with `where` on one outside the class,
    or that is no canonical path inside the repository."""
    if not isinstance(p, str) or not _OWNED_PATH.match(p):
        raise ValueError(f"{where} is {p!r}, outside the class govkit grades an [[own]] path with "
                         f"({_OWNED_PATH.pattern}); it would land inside a command Claude Code runs")
    norm = posixpath.normpath(p)
    if p != norm or norm == ".." or norm.startswith("../") or posixpath.isabs(norm):
        raise ValueError(f"{where} is {p!r}, which is not a canonical path inside the repository")


def resolve_owned_hook(path: str) -> str:
    """TOOL-aRepatriatedFork-36. A hook the target keeps ELSEWHERE, declared rather than guessed.

    A fragment names gov's copy beside its kit. A target running its own copy at another path
    declares it `[[own]]`, which `govkit adopt` records as an `adopter-owned` receipt row carrying
    the SAME `source` as gov's engine row at `path`. Joined on that source exactly; with no receipt,
    no engine row at `path`, or no owned row for its source, `path` comes back unchanged.

    THE ONLY READER OF THAT JOIN, since the round-1 fold. check-wiring.sh carried a second one in
    awk, which never decoded JSON: a compact receipt, a `\\u` escape, a backslash or an embedded quote
    split the two answers, and the parity gate could not see it because gov keeps no receipt. It
    calls `--resolve-hook` now, so the two readers cannot disagree.

    A JOINED ROW IS GRADED, and a row that fails REFUSES (ValueError) rather than falling back: the
    owned path lands inside a command Claude Code runs, so a `$(...)` in it is code, and a silent
    fall-back would wire gov's copy while the operator believes their own runs. Refused too:
    - an owned file whose NAME differs from the hook's, because `check_ours` joins on that name, so
      every merge would append a duplicate that `--unwire` can never remove;
    - an ambiguous join, two sources at `path` or two owned paths for one source, where any pick is
      a guess about which the operator meant.
    """
    try:
        rows = json.loads((Path.cwd() / ".governance" / "install.json").read_text(encoding="utf-8"))
        rows = [f for f in rows.get("files") or [] if isinstance(f, dict)]
    except (OSError, ValueError, AttributeError):
        return path
    srcs = {f.get("source") for f in rows
            if f.get("path") == path and f.get("role") != "adopter-owned" and f.get("source")}
    if len(srcs) > 1:
        raise ValueError(f"the receipt carries {len(srcs)} rows at {path} with different sources, "
                         f"so the adopter-owned join is ambiguous: {sorted(map(str, srcs))}")
    if not srcs:
        return path
    src = srcs.pop()
    owned = sorted({f.get("path") for f in rows
                    if f.get("role") == "adopter-owned" and f.get("source") == src}, key=str)
    if not owned:
        return path
    where = f"the receipt's adopter-owned row for {src}"
    if len(owned) > 1:
        raise ValueError(f"{where} names {len(owned)} paths, so the join is ambiguous: {owned}")
    p = owned[0]
    check_hook_path(p, where)
    if PurePosixPath(p).name != PurePosixPath(path).name:
        raise ValueError(f"{where} is {p!r}, whose file name is not the hook's "
                         f"{PurePosixPath(path).name!r}; the merge joins on that name, so every run "
                         f"would append a second entry and --unwire could remove none")
    return p


def check_ours(command, marker: str, hook_path: str) -> bool:
    """THE ONE JOIN: a command is this fragment's hook when it carries the marker AND the hook's
    basename. The marker alone was the join, and two shipped markers are bare flags (`--write`,
    `--replay`): an adopter's own SessionStart hook carrying `--write-log` was moved, overwritten
    and reported as the wired card writer, silently (the aReplayedCard closing review, F5).
    `check-wiring.sh`'s `matchers_of` joins on the same pair."""
    text = command if isinstance(command, str) else ""
    return marker in text and PurePosixPath(hook_path).name in text


def _load(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:  # ValueError covers json.JSONDecodeError
        raise ValueError(f"cannot read {path}: {e}") from e
    if not isinstance(data, dict):
        raise ValueError(f"{path} is not a JSON object")
    return data


def _dump(obj: dict) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def remove_legacy_entries(hooks: dict, frag: dict, hook_path: str) -> None:
    """Take a fragment's OWN entry out of every group under its event, the shape every tree had before
    the dispatcher (TOOL-dWellOiledMachine-10 S3): `check_ours` names it, a group that this emptied is
    dropped, and a foreign command beside it stays where it was."""
    pre = hooks.get(frag["event"])
    if not isinstance(pre, list):
        return
    kept: list = []
    for g in pre:
        if isinstance(g, dict) and isinstance(g.get("hooks"), list):
            before = g["hooks"]
            g["hooks"] = [h for h in before
                          if not (isinstance(h, dict) and check_ours(h.get("command", ""), frag["marker"], hook_path))]
            if before and not g["hooks"]:
                continue
        kept.append(g)
    pre[:] = kept


# THE DISPATCHER (TOOL-dWellOiledMachine-10 S2, S3). One settings entry per event runs it; the packs it
# runs are the target root's table (`resolve_pack_table`), never the settings file itself.
DISPATCHER = "dispatch.js"
PACK_TABLE = "hook-packs.json"
RUNTIME_HOME = "runtime"   # the home `resolve_dispatcher` hands the sibling-kit resolver; its fixture plants there too
BASELINE = "baseline.settings.json"
# `fragment` LAST (TOOL-dWellOiledMachine-71 S2): two adopters read the table as text and split a row only
# where `"matcher"` directly follows its dropped `"name"`.
_PACK_ORDER = ("name", "matcher", "command", "owner", "class", "failure", "budget-ms", "key", "refusal", "witness",
               "needs-env", "fragment")


def resolve_dispatcher() -> Path:
    """The runtime kit's directory in THIS install, found through the sibling-kit resolver. ValueError
    where no runtime kit resolves: a dispatcher entry naming a missing script would block every call
    it matches under `onFailure: "block"`, so the render refuses rather than guessing a prefix."""
    try:
        return Path(resolve_kit_dir(RUNTIME_HOME, DISPATCHER, Path(__file__).resolve().parent))
    except LookupError as e:
        raise ValueError(f"no runtime kit holding {DISPATCHER} in this install ({e}); every pack runs "
                         f"behind its dispatcher, so nothing is wired without it") from None


def derive_dispatcher_rel(kit: Path) -> str:
    """The dispatcher of the runtime kit at `kit`, relative to the cwd, as every rendered command names it."""
    try:
        return (kit / DISPATCHER).resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        raise ValueError(f"{kit / DISPATCHER} is not under {Path.cwd()}, the target root every "
                         f"command here is relative to") from None


def build_pack_row(frag: dict, hook_path: str, frag_file: str | None = None) -> dict:
    """One pack-table row: the fragment's name, matcher, rendered command and its S1 fields, and with
    `frag_file` the row key `fragment`, that file's path relative to the cwd (the target root) in POSIX
    form, or its own path in POSIX form where it lies outside the cwd."""
    row = {"name": frag["name"], "matcher": frag["matcher"],
           "command": render_command(hook_path, frag.get("interpreter", _DEFAULT_INTERPRETER), frag.get("args", ())),
           **{k: frag[k] for k in _PACK_FIELDS}}
    for k in ("refusal", "witness", "needs-env"):
        if frag.get(k):
            row[k] = frag[k]
    if frag_file:
        try:
            row["fragment"] = Path(frag_file).resolve().relative_to(Path.cwd().resolve()).as_posix()
        except ValueError:
            row["fragment"] = Path(frag_file).as_posix()
    return {k: row[k] for k in _PACK_ORDER if k in row}


def resolve_pack_table(_settings_file: str) -> Path:
    """TOOL-dWellOiledMachine-94 S16: the pack table, `<target root>/.claude/hook-packs.json` whatever
    `_settings_file` names, the target root being the cwd every command here is relative to and the root
    `dispatch.js` reads it under. The self-test swaps this for one keyed on `_settings_file`, so each of its
    fixtures keeps its own table; the settings path never moves the table here."""
    return Path.cwd() / ".claude" / PACK_TABLE


def read_pack_table(path: Path) -> dict:
    """The pack table at `path`, `{"schema": 1, "events": {}}` where it does not exist."""
    if not path.exists():
        return {"schema": 1, "events": {}}
    data = _load(path)
    if not isinstance(data.get("events"), dict):
        raise ValueError(f"{path} holds no events map")
    return data


def set_pack_rows(table: dict, rows: list, unwire: bool = False) -> None:
    """Each (event, row) replaces the row of its name, or is added to its event; a row of that name under
    another event is dropped. With `unwire`, the rows of those names are removed instead. An event left
    with no pack is dropped. Then each event's rows are ordered by `fragment` (absent reads as ""), then
    by name, and the events by name: registration order, the same table whatever the order of calls
    (TOOL-dWellOiledMachine-71 S2)."""
    events = table["events"]
    for event, row in rows:
        for ev in list(events):
            if ev != event or unwire:
                events[ev] = [r for r in events[ev] if not (isinstance(r, dict) and r.get("name") == row["name"])]
        if not unwire:
            pre = events.setdefault(event, [])
            at = next((i for i, r in enumerate(pre) if isinstance(r, dict) and r.get("name") == row["name"]), None)
            if at is None:
                pre.append(row)
            else:
                pre[at] = row
    rank = lambda r: (str(r.get("fragment", "")), str(r.get("name", ""))) if isinstance(r, dict) else ("", "")  # noqa: E731
    table["events"] = {ev: sorted(rs, key=rank) for ev, rs in sorted(events.items()) if rs}


def render_union(matchers) -> str:
    """The union of the packs' matchers: `*` when any pack takes every subject, else each alternative
    once, in registration order."""
    parts: list = []
    for m in matchers:
        if m in ("", "*"):
            return "*"
        parts += [p for p in m.split("|") if p not in parts]
    return "|".join(parts)


def read_policy_value(key: str, default: str, why: list | None = None) -> str:
    """`key` as the policy kit's `policy.py get` prints it in the target (cwd), run as a subprocess (S5).
    No policy kit, a refusal or an overrun reads as `default`, the catalogue's value, and its reason is
    appended to `why` where a caller hands one (DEPL-dShippedRelease-24 S3)."""
    try:
        kit = resolve_kit_dir("policy", "policy.py", Path(__file__).resolve().parent)
        p = subprocess.run([sys.executable, str(Path(kit) / "policy.py"), "get", key], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=60)
    except (LookupError, OSError, subprocess.SubprocessError) as e:
        if why is not None:
            why.append(str(e))
        return default
    got = p.stdout.strip() if p.returncode == 0 else ""
    if not got and why is not None:
        why.append((p.stderr.strip().splitlines() or [f"policy.py get exited {p.returncode} and printed nothing"])[-1])
    return got or default


# What the harness gives a command hook whose entry holds no `timeout`, in seconds, and the events with a default of
# their own: the hooks page of the Claude Code docs, https://code.claude.com/docs/en/hooks, section Timeouts (PINNED
# 2026-12-27). No gate compares these with the live page. `SessionEnd`'s is a budget its hooks share.
_HOOK_DEFAULT_SECONDS = 600
_EVENT_DEFAULT_SECONDS = {"UserPromptSubmit": 30, "Interrupt": 30, "PreModelSwitch": 30,
                          "PostModelSwitch": 30, "MessageDisplay": 10, "SessionEnd": 1.5}


def render_dispatch_entries(obj: dict, table: dict, dispatcher_rel: str, on_failure: bool,
                            permission_matcher: str) -> dict:
    """Every event's dispatcher entry, rendered from the table: one group per event, its matcher the union
    of its packs', its command the dispatcher with the event, `onFailure: "block"` when `on_failure`. A
    PermissionRequest entry is rendered whenever `permission_matcher` is given. Every other group of the
    event, a foreign command's, is kept byte-unchanged after it (S3)."""
    hooks = obj.setdefault("hooks", {})
    if not isinstance(hooks, dict):
        raise ValueError("settings 'hooks' is not an object")
    mine = (f'runtime/{DISPATCHER}"', f'/{dispatcher_rel}"')  # the second is a runtime kit homed under another name
    for ev, pre in list(hooks.items()):
        if not isinstance(pre, list):
            raise ValueError(f"settings 'hooks.{ev}' is not an array")
        kept: list = []
        for g in pre:
            if isinstance(g, dict) and isinstance(g.get("hooks"), list):
                before = g["hooks"]
                g["hooks"] = [h for h in before if not (isinstance(h, dict) and any(m in str(h.get("command", "")) for m in mine))]
                if before and not g["hooks"]:
                    continue
            kept.append(g)
        pre[:] = kept
    wanted = {ev: render_union(r.get("matcher", "") for r in rows) for ev, rows in table["events"].items() if rows}
    if permission_matcher:
        wanted.setdefault("PermissionRequest", permission_matcher)
    for ev, matcher in wanted.items():
        entry = {"type": "command", "command": f'node "${{CLAUDE_PROJECT_DIR}}/{dispatcher_rel}" {ev}'}
        if on_failure:
            entry["onFailure"] = "block"
        # TOOL-dWellOiledMachine-45 S8, as TOOL-dWellOiledMachine-79 S45 corrects it: the dispatcher runs an event's
        # packs in sequence, so an entry's time is the SUM of their budgets, in seconds rounded up, plus 10 for the
        # dispatcher itself; an entry whose time passes its own event's default carries it, so no hold is cut short
        # (TOOL-aFittedClock-1 S1).
        budget = -(-sum(r.get("budget-ms", 0) for r in table["events"].get(ev) or ()) // 1000) + 10
        if budget > _EVENT_DEFAULT_SECONDS.get(ev, _HOOK_DEFAULT_SECONDS):
            entry["timeout"] = budget
        hooks.setdefault(ev, []).insert(0, {"matcher": matcher, "hooks": [entry]})
    for ev in [e for e, pre in hooks.items() if pre == []]:
        del hooks[ev]
    return obj


def render_ask_rules(obj: dict, baseline_ask: list, judge: str) -> dict:
    """S7: tracked settings carry the baseline's ask rules under `runtime.attended-judge` `allowance` or
    `person`, and none of them under `classifier-or-person`."""
    perms = obj.get("permissions")
    if judge in ("allowance", "person"):
        perms = obj.setdefault("permissions", {})
        ask = perms.setdefault("ask", [])
        ask += [r for r in baseline_ask if r not in ask]
    elif isinstance(perms, dict) and isinstance(perms.get("ask"), list):
        perms["ask"] = [r for r in perms["ask"] if r not in baseline_ask]
        if not perms["ask"]:
            del perms["ask"]
        if not perms:
            del obj["permissions"]
    return obj


def read_baseline_ask(kit: Path) -> list:
    """The gated tools, `permissions.ask` of the runtime kit's baseline; [] where it does not exist."""
    f = kit / BASELINE
    if not f.exists():
        return []
    ask = (_load(f).get("permissions") or {}).get("ask")
    if not isinstance(ask, list) or not all(isinstance(r, str) and r for r in ask):
        raise ValueError(f"{f} permissions.ask is not a list of tool names")
    return ask


def write_pack_table(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def run(settings_file: str, frags: list, check: bool, unwire: bool = False) -> int:
    """Wire (or with `unwire`, take out) each (fragment, fragment file, resolved hook path) as a pack:
    its row set in the pack table at the target root (`resolve_pack_table`), its own pre-dispatcher entry
    taken out, and every event's dispatcher entry re-rendered from the whole table. `check` writes nothing
    and exits 1 when either file would change. The managed settings of the machine are refused, exit 2."""
    path = Path(settings_file)
    managed = check_managed_file(path)
    if managed:
        print(f"settings-merge: refused — {settings_file} {managed}, which serve every repository on this machine, and a "
              f"project's hooks are never merged there; --install-guards alone writes them. Unset GOV_SETTINGS_JSON, "
              f"where it names that file", file=sys.stderr)
        return 2
    tpath = resolve_pack_table(settings_file)
    what = ", ".join(f"{f['name']} {f['event']}" for f, _ff, _hp in frags)
    try:
        before, tbefore = _dump(_load(path)), _dump(read_pack_table(tpath))
        kit = resolve_dispatcher()
        rel = derive_dispatcher_rel(kit)
        table, obj = json.loads(tbefore), json.loads(before)
        set_pack_rows(table, [(f["event"], build_pack_row(f, hp, ff)) for f, ff, hp in frags], unwire)
        hooks = obj.setdefault("hooks", {})
        if not isinstance(hooks, dict):
            raise ValueError("settings 'hooks' is not an object")
        for f, _ff, hp in frags:
            remove_legacy_entries(hooks, f, hp)
        baseline = read_baseline_ask(kit)
        closed = read_policy_value("runtime.hook-failure", "closed") != "open"
        render_dispatch_entries(obj, table, rel, closed, "|".join(baseline))
        render_ask_rules(obj, baseline, read_policy_value("runtime.attended-judge", "classifier-or-person"))
        after, tafter = _dump(obj), _dump(table)
    except ValueError as e:
        print(f"settings-merge: {e}", file=sys.stderr)
        return 2
    # TOOL-dWellOiledMachine-49 S7: a remedy another registered guard refuses is refused here, writing neither file.
    if not unwire and check_remedy_calls(kit, tafter):
        return 2
    if before == after and tbefore == tafter and (unwire or (path.exists() and tpath.exists())):
        print(f"settings-merge: {what} " + ("not wired" if unwire else "already wired") + f" in {settings_file}")
        return 0
    if check:
        print(f"settings-merge: DRIFT — {settings_file} or {tpath.as_posix()} differs from the render "
              f"of {what}", file=sys.stderr)
        return 1
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and before != after:
            Path(str(path) + ".bak").write_bytes(path.read_bytes())  # byte-faithful, not the normalized parse
        path.write_text(after, encoding="utf-8", newline="\n")
        write_pack_table(tpath, tafter)
    except OSError as e:
        print(f"settings-merge: write failed: {e}", file=sys.stderr)
        return 2
    print(f"settings-merge: {'unwired' if unwire else 'wired'} {what} in {settings_file} and {tpath.as_posix()}")
    return 0


def read_foreign_rows(root: Path) -> list:
    """S3: the target's `[[foreign-hook]]` rows of `.governance/deploy.toml`, each `event`, `script`,
    `owner` and `why`; [] with no file. ValueError naming the row and the field a row lacks."""
    import tomllib
    f = root / ".governance" / "deploy.toml"
    if not f.exists():
        return []
    try:
        rows = tomllib.loads(f.read_text(encoding="utf-8")).get("foreign-hook") or []
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise ValueError(f"cannot read {f}: {e}") from e
    for i, r in enumerate(rows, 1):
        for k in ("event", "script", "owner", "why"):
            v = r.get(k) if isinstance(r, dict) else None
            if not isinstance(v, str) or not v.strip() or (k != "why" and any(c.isspace() for c in v)):
                raise ValueError(f"{f} [[foreign-hook]] row {i} field {k}: missing, empty or holding whitespace")
    return rows


# THE MANAGED GUARDS (DEPL-dShippedRelease-24). Under `install.guards = "managed"` an operator installs the core
# guards a second time, into settings the project cannot edit: the dispatcher's entry per guard event in the
# harness's managed drop-in, and the guards' pack rows in a table `dispatch.js` reads at a fixed path and joins to
# the project's own. The project's entries stay, so a machine nobody opted in is guarded as before (§8 F2).
# Nothing but `--install-guards` writes either file. WHAT THIS DOES NOT CHECK: that a harness reads the drop-in,
# that a session cannot write it, a policy tier above it, or the bytes of any hook.
DROP_IN = "managed-settings.d"
GUARD_SETTINGS = "gov-guards.json"
GUARD_TABLE = "gov-guard-packs.json"
_PROGRAM_NAME = re.compile(r"\A[A-Za-z0-9_.-]+\.(?:py|js|sh)\Z")


def derive_guard_program(frag: dict, hook_path: str) -> tuple:
    """What a pack runs: its hook path and, where its `args` begin with a program's file name, that name too."""
    first = frag["args"][0] if frag["args"] else ""
    return hook_path, first if _PROGRAM_NAME.match(first) else ""


def derive_guard_packs(fragments) -> list:
    """S1: the core guards among `fragments`, as (fragment, its file, its hook path): each pack of class `refuse`,
    and each other pack that runs the program of one, since half a guard is not wired (§8 F5)."""
    packs = []
    for ff in fragments:
        frag = load_fragment(Path(ff))
        packs.append((frag, str(ff), resolve_hook_path(frag["hook_path"], str(ff))))
    refusing = {derive_guard_program(f, hp) for f, _ff, hp in packs if f["class"] == "refuse"}
    return [p for p in packs if derive_guard_program(p[0], p[2]) in refusing]


def read_guard_fragments() -> list:
    """The fragment files of this repository: the install receipt's, else the tracked ones, where there is no receipt or
    its `mode` is `source`, the kits' own source tree, whose rows name an install's paths and not this tree's. One
    that is not on disk is still returned; ValueError where neither can be read."""
    receipt = Path(".governance") / "install.json"
    doc = _load(receipt)
    if doc and doc.get("mode") != "source":
        rows = doc.get("files")
        paths = [str(r["path"]) for r in (rows if isinstance(rows, list) else ()) if isinstance(r, dict) and r.get("path")]
    else:
        try:
            p = subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True, encoding="utf-8", timeout=60)
        except (OSError, subprocess.SubprocessError) as e:
            raise ValueError(f"cannot list the tracked fragments: {e}") from None
        if p.returncode != 0:
            raise ValueError(f"cannot list the tracked fragments: {p.stderr.strip()}")
        paths = p.stdout.split("\0")
    return sorted({p for p in paths if p.endswith(".fragment.json")})


def derive_guard_rows(skipped: list) -> list:
    """This repository's core guards as (event, pack row), rendered as the project's own table renders them. A
    fragment or a hook file this tree does not hold goes to `skipped`, one reason each, and yields no row. ValueError
    naming the fragment whose hook lies outside this repository, so the whole act is refused."""
    held = []
    for ff in read_guard_fragments():
        if Path(ff).is_file():
            held.append(ff)
        else:
            skipped.append(f"{ff} is not on disk here")
    rows = []
    for frag, ff, hp in derive_guard_packs(held):
        _hook, program = derive_guard_program(frag, hp)
        # A row here is machine-wide: a path that leaves this repository would run its file in every other one.
        check_hook_path(hp, f"the hook of {ff}")
        files = [Path(hp), Path(hp).parent / program]
        away = [p for p in files if not p.resolve().is_relative_to(Path.cwd().resolve())]
        if away:
            raise ValueError(f"the hook of {ff} is {away[0].as_posix()!r}, a link that leaves the repository")
        gone = [p for p in files if not p.exists()]
        if gone:
            skipped.append(f"{frag['name']} — {gone[0].as_posix()} is not installed here")
        else:
            rows.append((frag["event"], build_pack_row(frag, hp, ff)))
    return rows


def derive_managed_dir(platform: str = sys.platform):
    """S3: the harness's managed directory on `platform`, that of the first path the runtime kit's preflight.py
    holds for it in MANAGED_SETTINGS, read as a literal and never run (§8 F1)."""
    import ast
    try:
        source = resolve_kit_dir(RUNTIME_HOME, "preflight.py", Path(__file__).resolve().parent) / "preflight.py"
        paths = next(ast.literal_eval(n.value) for n in ast.parse(source.read_text(encoding="utf-8")).body
                     if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "MANAGED_SETTINGS")
    except (LookupError, OSError, ValueError, SyntaxError, StopIteration) as e:
        raise ValueError(f"no managed settings directory: the runtime kit's preflight.py names none ({e!r})") from None
    known = platform if platform in paths else "linux"  # the harness's own default branch
    return (PureWindowsPath if known == "win32" else PurePosixPath)(paths[known][0]).parent


def derive_settings_target(why: list) -> tuple:
    """S3: `install.guards` and the settings file the core guards install into under it. `GOV_SETTINGS_JSON`, where
    declared, is that file under either value. A read that fell back to `project` appends its reason to `why`."""
    value = read_policy_value("install.guards", "project", why)
    declared = os.environ.get("GOV_SETTINGS_JSON") or ""
    if value == "managed":
        return value, declared or str(derive_managed_dir() / DROP_IN / GUARD_SETTINGS)
    return value, declared or ".claude/settings.json"


def resolve_guard_table(target: Path) -> Path:
    """S4: the managed pack table of the settings file `target`: beside it, or one directory up from a drop-in,
    whose directory the harness reads every `.json` of as settings."""
    return (target.parent.parent if target.parent.name == DROP_IN else target.parent) / GUARD_TABLE


def check_managed_file(path: Path) -> str:
    """Why the settings file `path` is one of the machine's managed files, "" where it is not: it lies in the harness's
    managed directory, or a guard table stands where one of its own would, wherever `GOV_SETTINGS_JSON` put the two.
    With no preflight.py beside it that directory is not known, and the guard table alone answers."""
    path = path.resolve()
    if resolve_guard_table(path).exists():
        return f"has the guard table {resolve_guard_table(path)}, so it is one of the managed settings files"
    try:
        home = Path(str(derive_managed_dir())).resolve()
    except ValueError:
        return ""
    return f"lies in {home}, with the managed settings files" if path.is_relative_to(home) else ""


def derive_managed_pair(target: Path, rows: list, rel: str) -> tuple:
    """The managed settings and the managed table as they stand, and both as `rows` would leave them: (settings,
    settings wanted, table, table wanted). A row and an entry these guards do not name is kept as it is."""
    have, table = _load(target), read_pack_table(resolve_guard_table(target))
    want, wanted = json.loads(json.dumps(have)), json.loads(json.dumps(table))
    try:
        set_pack_rows(wanted, rows)
        # No `onFailure`: a machine-wide entry carrying it would block every call of a project that holds no
        # dispatcher at that path. No ask rule and no matcher of the gated tools: those are the project's.
        render_dispatch_entries(want, wanted, rel, False, "")
    except (AttributeError, TypeError) as e:
        raise ValueError(f"{resolve_guard_table(target)} is no pack table: {e}") from None
    return have, want, table, wanted


def read_dispatch_commands(settings: dict) -> list:
    """Each hook command of `settings` that runs a dispatcher, at whatever path, as (event, command). ValueError on a
    group whose `hooks` is no list, whose hooks nothing here can grade."""
    out = []
    for ev, groups in (settings.get("hooks") or {}).items():
        for g in (groups if isinstance(groups, list) else ()):
            if not isinstance(g, dict):
                continue
            if not isinstance(g.get("hooks"), list):
                raise ValueError(f"the managed settings hold a {ev} group whose hooks are no list")
            out += [(ev, str(h["command"])) for h in g["hooks"]
                    if isinstance(h, dict) and f'/{DISPATCHER}"' in str(h.get("command", ""))]
    return out


def derive_managed_conflicts(target: Path, have: dict, table: dict, rows: list, rel: str) -> list:
    """S5: each entry and row the managed files hold under a guard's event or name whose command is not the one
    this repository renders, as (event, guard name or "", the file, the command held, the command rendered).
    ValueError where either file cannot be read as what it is."""
    out = [(ev, "", target, cmd, render_command(rel, args=(ev,))) for ev, cmd in read_dispatch_commands(have)
           if cmd != render_command(rel, args=(ev,))]
    wanted = {r["name"]: r["command"] for _ev, r in rows}
    try:
        return out + [(ev, r["name"], resolve_guard_table(target), str(r.get("command")), wanted[r["name"]])
                      for ev, rs in table["events"].items() for r in rs
                      if r.get("name") in wanted and r.get("command") != wanted[r["name"]]]
    except (AttributeError, TypeError) as e:
        raise ValueError(f"{resolve_guard_table(target)} is no pack table: {e}") from None


def write_managed_guards(target: Path, rows: list, rel: str) -> int:
    """S4, S5: `rows` and their events' dispatcher entries into the managed table and `target`, the table first.
    Exit 2 with nothing written where a file holds another command for one, or `target` is a project's settings."""
    table_path = resolve_guard_table(target)
    have, want, table, wanted = derive_managed_pair(target, rows, rel)
    conflicts = derive_managed_conflicts(target, have, table, rows, rel)
    for ev, name, where, held, ours in conflicts:
        print(f"settings-merge: refused — {where} holds `{held}` for {name or 'the dispatcher on'} {ev}, and this "
              f"repository's is `{ours}`; it serves another repository on this machine and is not rewritten",
              file=sys.stderr)
    if conflicts:
        return 2
    if (target.resolve() == (Path.cwd() / ".claude" / "settings.json").resolve()
            or (read_dispatch_commands(have) and not table_path.exists())):
        print(f"settings-merge: refused — {target} reads as a project's own settings file, being .claude/settings.json or "
              f"holding a dispatcher entry with no {GUARD_TABLE} beside it, and --install-guards never writes one; "
              f"unset GOV_SETTINGS_JSON, or take the entry out", file=sys.stderr)
        return 2
    if target.exists() and table_path.exists() and have == want and table == wanted:
        print(f"settings-merge: {len(rows)} core guard(s) already installed in {target} and {table_path}")
        return 0
    try:
        write_pack_table(table_path, _dump(wanted))
        write_pack_table(target, _dump(want))
    except OSError as e:
        print(f"settings-merge: write failed: {e}", file=sys.stderr)
        return 2
    print(f"settings-merge: installed {len(rows)} core guard(s) in {target} and {table_path}")
    return 0


def check_managed_guards(target: Path, rows: list, rel: str) -> int:
    """S6: one line per guard, `ok`, `note` or `UNWIRED`; exit 1 on any `UNWIRED`."""
    table_path = resolve_guard_table(target)
    broken, have, want, table, conflicts = "", {}, {}, {"events": {}}, []
    try:
        have, want, table, _wanted = derive_managed_pair(target, rows, rel)
        conflicts = derive_managed_conflicts(target, have, table, rows, rel)
    except ValueError as e:
        broken, have, table = str(e), {}, {"events": {}}  # what was read before the fault is graded no further
    n = 0
    for ev, row in rows:
        name = row["name"]
        held = next(((e, r) for e, rs in table["events"].items() for r in rs if r.get("name") == name), None)
        other = next((c for c in conflicts if c[1] == name or (not c[1] and c[0] == ev)), None)
        absent = [str(p) for p in (target, table_path) if not p.exists()]
        entry = (ev, render_command(rel, args=(ev,))) in read_dispatch_commands(have)
        if broken:
            word, why = "UNWIRED", broken
        elif other:
            word, why = "UNWIRED", f"{other[2]} runs `{other[3]}`, and this repository's is `{other[4]}`"
        elif absent:
            word, why = "note", f"{absent[0]} is absent on this machine; its operator installs it with --install-guards"
        elif not entry or held is None:
            word, why = "note", (f"{table_path if entry else target} holds no "
                                 f"{'row' if entry else 'entry'} for it; its operator adds it with --install-guards")
        elif held != (ev, row) or have["hooks"][ev] != want["hooks"][ev]:
            word, why = "UNWIRED", (f"{target if held == (ev, row) else table_path} differs from this repository's "
                                    f"render; its operator renders it again with --install-guards")
        else:
            word, why = "ok", f"held by {target}"
        n += word == "UNWIRED"
        print(f"{word:<8} guards    — {name} {ev} · {why}")
    return 1 if n else 0


def run_guard_verb(verb: str) -> int:
    """`--resolve-target`, `--install-guards` and `--check-guards`: 0, 1 where a check found `UNWIRED`, 2 refused.
    Everything beside the check's own lines goes to stderr."""
    why: list = []
    value, name = derive_settings_target(why)
    for w in why:
        print(f"settings-merge: install.guards reads as project — {w}", file=sys.stderr)
    if verb == "resolve":
        print(name)
        return 0
    if value != "managed":
        if verb == "check":
            return 0
        print("settings-merge: refused — install.guards is `project`, so the core guards install into the project's "
              "settings and need no operator; land `guards = \"managed\"` under [install] in "
              ".governance/policy.toml first", file=sys.stderr)
        return 2
    skipped: list = []
    rows = derive_guard_rows(skipped)
    for s in skipped:
        print(f"settings-merge: guard skipped — {s}", file=sys.stderr)
    if not rows:
        print("settings-merge: refused — this repository holds no core guard, so there is nothing to install or "
              "check; run it from the repository's root", file=sys.stderr)
        return 2
    rel = derive_dispatcher_rel(resolve_dispatcher())
    return (write_managed_guards if verb == "install" else check_managed_guards)(Path(name), rows, rel)


def _selftest() -> int:
    import os
    import subprocess
    here = Path(__file__).resolve().parent

    def resolve_sibling(home: str, name: str) -> Path | None:
        """A SIBLING kit's file through the resolver (TOOL-aRepatriatedFork-46), or None where it is absent."""
        try:
            return resolve_kit_dir(home, name, here) / name
        except LookupError:
            return None

    def resolve_shipped(*cands: Path) -> Path | None:
        return next((c for c in cands if c.is_file()), None)

    hp = ".claude/hooks/spawn-guard.js"
    cmd = render_command(hp)
    # The default fragment's SCHEMA, pinned as a literal: these arms judge the render, never the file, which
    # arm 12 reads. PINNED, never read back from the file, so a shipped fragment that drifts reds there.
    cap = {"name": "spawn-guard", "event": "PreToolUse", "matcher": "Workflow|Agent",
           "marker": "spawn-guard.js", "hook_path": hp}
    # The pack fields every fixture fragment carries (TOOL-dWellOiledMachine-10 S1). Class `record`, so no
    # fixture owes the refusal fields a `refuse` pack declares (TOOL-dWellOiledMachine-31), which arm 9b grades.
    pack = {"owner": "fixture", "class": "record", "failure": "closed", "budget-ms": 30000, "key": "none"}
    capf = dict(cap, interpreter="node", args=[], **pack)
    recall = {"name": "recall-opened", "event": "PostToolUse", "matcher": "Read",
              "marker": "recall-opened.js", "hook_path": "{kit}/memory-recall/recall-opened.js"}

    # THE POLICY, faked for every render arm: `run` reads `runtime.hook-failure` and `runtime.attended-judge`
    # through `read_policy_value`, a policy-kit subprocess per read, so the arms set the answers here and one
    # arm (17d) asks the real reader. Restored before return.
    policy: dict = {}
    real_policy = globals()["read_policy_value"]
    globals()["read_policy_value"] = lambda key, default, why=None: policy.get(key, default)
    # THE TABLE, rooted per fixture (TOOL-dWellOiledMachine-94 S16): every arm but AC10's keeps its table beside its
    # fixture's settings file, the directory that stands in for that fixture's `<root>/.claude/`, so no arm writes
    # the cwd's own table. AC10's arm runs a copy of this script as its callers run it, with the real resolver.
    real_table = globals()["resolve_pack_table"]
    globals()["resolve_pack_table"] = lambda settings_file: Path(settings_file).parent / PACK_TABLE

    def render_fixture(sf: Path, *frags: dict, check: bool = False, unwire: bool = False) -> int:
        """`run` over fixture fragments, each already holding its resolved hook path."""
        return run(str(sf), [(f, None, f["hook_path"]) for f in frags], check, unwire)

    def read_settings(sf: Path) -> dict:
        return json.loads(sf.read_text(encoding="utf-8"))

    def read_table(sf: Path) -> dict:
        return json.loads((sf.parent / PACK_TABLE).read_text(encoding="utf-8"))

    try:
        kit = resolve_dispatcher()
    except ValueError:
        kit = None
    try:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            if kit is not None:
                rel = (kit / DISPATCHER).resolve().relative_to(Path.cwd().resolve()).as_posix()
                check_render_arms(root, rel, kit, capf, cmd, recall, policy, render_fixture, read_settings,
                                  read_table, resolve_sibling, resolve_shipped, here)
                check_table_root(root, capf)
                check_guard_arms(root, kit)
            else:
                # 18b) NO RUNTIME KIT: every entry the render writes runs the runtime kit's dispatcher, so
                #      a render with none refuses, exit 2, and writes neither file (security, deny by default).
                cf = root / "cap.fragment.json"
                cf.write_text(json.dumps(capf) + "\n", encoding="utf-8")
                (root / "here.js").write_text("//\n", encoding="utf-8")
                sf0 = root / "c" / "settings.json"
                assert main([str(sf0), "--fragment", str(cf), "--hook-path", str(root / "here.js")]) == 2
                assert not sf0.exists() and not (sf0.parent / PACK_TABLE).exists()
                print("settings-merge selftest: SKIP the render and guard arms (1-8, 11, 13-17, 19) — no runtime kit beside "
                      "this script, so every render refuses, which arm 18b just observed")
            check_fragment_arms(root, cap, capf, recall, resolve_sibling)
        check_renamed_runtime()

        # 17d) the REAL policy reader answers a catalogue value of each key the render reads.
        globals()["read_policy_value"] = real_policy
        globals()["resolve_pack_table"] = real_table
        assert read_policy_value("runtime.hook-failure", "closed") in ("closed", "open")
        assert read_policy_value("runtime.attended-judge", "classifier-or-person") in (
            "classifier-or-person", "allowance", "person")

        # 18) THIS FILE ALONE (closing review round 1 M4). The entry declares `requires = ["runtime"]` alone, so a target may
        #     install settings-merge with no roles or runtime kit beside it. The whole selftest re-runs from a
        #     copy in a scratch root holding nothing else; the copy's own run does not recurse.
        if not os.environ.get("SETTINGS_MERGE_SELFTEST_ALONE"):
            with tempfile.TemporaryDirectory() as d:
                alone = Path(d) / "alone"
                (alone / ".git").mkdir(parents=True)
                copy = alone / "scripts" / Path(__file__).name
                copy.parent.mkdir()
                copy.write_bytes(Path(__file__).read_bytes())
                got = subprocess.run([sys.executable, str(copy), "--selftest"], capture_output=True,
                                     text=True, encoding="utf-8", cwd=alone,
                                     env=dict(os.environ, SETTINGS_MERGE_SELFTEST_ALONE="1"))
                assert got.returncode == 0 and "selftest: PASS" in got.stdout, \
                    f"a settings-merge-only install failed its own selftest: {(got.stdout + got.stderr)[-600:]}"
    finally:
        globals()["read_policy_value"] = real_policy
        globals()["resolve_pack_table"] = real_table

    print("settings-merge selftest: PASS")
    return 0


def check_renamed_runtime() -> None:
    """A runtime kit homed under another name (DEPL-dShippedRelease-24, the closing review's round 1): a second render
    finds the entry of the first by the dispatcher's own path, so an event holds one, and an unwire leaves none."""
    rel, foreign = "k/engine/" + DISPATCHER, {"matcher": "*", "hooks": [{"type": "command", "command": "node own.js"}]}
    table = {"events": {ev: [{"name": "fx", "matcher": "*"}] for ev in ("PreToolUse", "Stop")}}
    obj: dict = {"hooks": {"Stop": [foreign]}}
    for _ in range(2):
        render_dispatch_entries(obj, table, rel, True, "")
    held = {ev: [cmd for e, cmd in read_dispatch_commands(obj) if e == ev] for ev in obj["hooks"]}
    assert held == {ev: [render_command(rel, args=(ev,))] for ev in ("Stop", "PreToolUse")}, held
    render_dispatch_entries(obj, {"events": {}}, rel, True, "")
    assert obj == {"hooks": {"Stop": [foreign]}}, obj


def check_table_root(root, capf) -> None:
    """TOOL-dWellOiledMachine-94 AC10: run from a scratch target root as its callers run it, two settings files
    under `config` and `other` write ONE table, the root's `.claude/hook-packs.json`, and none beside either. The
    script is a copy under the root, its runtime kit a stub dispatcher where the sibling probe finds it, so the
    real `resolve_pack_table` runs and nothing outside the scratch root is written."""
    import subprocess
    t = root / "table-root"
    (t / ".git").mkdir(parents=True)
    copy = t / "s" / Path(__file__).name
    (copy.parent / RUNTIME_HOME).mkdir(parents=True)   # the home `resolve_dispatcher` probes beside the script
    (copy.parent / RUNTIME_HOME / DISPATCHER).write_text("// a stub: the render resolves it, nothing runs it\n",
                                                       encoding="utf-8")
    copy.write_bytes(Path(__file__).read_bytes())
    (t / "hook.js").write_text("// stub\n", encoding="utf-8")
    frag = t / "cap.fragment.json"
    frag.write_text(json.dumps(capf) + "\n", encoding="utf-8")
    for sub in ("config", "other"):
        got = subprocess.run([sys.executable, str(copy), f"{sub}/settings.json", "--fragment", str(frag),
                              "--hook-path", "hook.js"], cwd=t, capture_output=True, text=True, encoding="utf-8",
                             timeout=300)
        assert got.returncode == 0, f"AC10: the {sub} render exited {got.returncode}: {(got.stdout + got.stderr)[-400:]}"
        assert (t / sub / "settings.json").is_file() and not (t / sub / PACK_TABLE).exists(), \
            f"AC10: the {sub} render left no settings file, or a table beside it"
    rows = json.loads((t / ".claude" / PACK_TABLE).read_text(encoding="utf-8"))["events"]
    assert [r["name"] for rs in rows.values() for r in rs] == [capf["name"]], rows
    # TOOL-dWellOiledMachine-993 S2: check-wiring's OWN `resolve_pack_table`, lifted as arm 17 lifts `matchers_of`
    # and run with `ROOT` at this root and its settings resolver at `config`, must print the file the real
    # resolver just wrote: a shell resolver keyed on the settings path prints `config/`'s and reds here.
    bash = scan_bash()[0] or None  # the bash sharing THIS filesystem, never the bare name (WSL's launcher)
    cwsh = Path(__file__).resolve().parent / "check-wiring.sh"
    if cwsh.is_file() and bash:
        m = re.search(r"^resolve_pack_table\(\) \{.*?^\}", cwsh.read_text(encoding="utf-8"), re.S | re.M)
        assert m, "check-wiring.sh no longer defines resolve_pack_table() in the shape this arm lifts"
        lifted = root / "resolve_pack_table.sh"   # a FILE, not `bash -c`: MSYS re-parses a multi-line argv
        lifted.write_text('settings_json() { printf "%s\\n" "$SJ"; }\n' + m.group(0) + "\nresolve_pack_table\n",
                          encoding="utf-8", newline="\n")
        got = subprocess.run([bash, lifted.as_posix()], capture_output=True, text=True, encoding="utf-8",
                             timeout=60, env=dict(os.environ, ROOT=t.as_posix(),
                                                  SJ=(t / "config" / "settings.json").as_posix()))
        want = t / ".claude" / PACK_TABLE
        assert got.returncode == 0 and Path(got.stdout.strip()) == want, \
            f"AC10: check-wiring.sh's resolve_pack_table printed {got.stdout.strip()!r} (exit {got.returncode}), " \
            f"not the pack table settings-merge wrote, {want.as_posix()}"
    else:
        print("settings-merge selftest: SKIP check_table_root's lift of resolve_pack_table — "
              + ("no check-wiring.sh beside this script" if not cwsh.is_file()
                 else "no bash on PATH shares this filesystem"))


def check_guard_arms(root, kit) -> None:
    """19) DEPL-dShippedRelease-24 AC1 to AC6, AC12: the core guards over a scratch repository holding a copy of this
    script and of the runtime kit's dispatcher, whose fragments are two refusing programs, a half of each, an observer
    and a refusing pack with no hook file. The copy is loaded here, its policy read faked but for 19g, and every
    managed file is a scratch one: the platform's own directory is asked for its name and stood in for."""
    import contextlib
    import importlib.util
    import io
    import shutil
    fx = root / "guards"
    home = fx / "s" / RUNTIME_HOME
    home.mkdir(parents=True)
    for name in (DISPATCHER, "preflight.py"):
        shutil.copy(kit / name, home / name)
    (fx / "s" / Path(__file__).name).write_bytes(Path(__file__).read_bytes())
    refusal = [{"rule": "fx-rule", "remedy": "ask the owner", "actor": "owner"}]
    for name, event, matcher, hook, args, cls in (
            ("fx-guard", "PreToolUse", "Bash", "guard.js", [], "refuse"),
            ("fx-guard-half", "SubagentStart", "*", "guard.js", [], "record"),
            ("fx-admit", "PreToolUse", "Agent", "run.sh", ["admit.py", "ask"], "refuse"),
            ("fx-admit-half", "PostToolUse", "Agent", "run.sh", ["admit.py", "count"], "record"),
            ("fx-observer", "PostToolUse", "*", "run.sh", ["watch.py"], "record"),
            ("fx-gone", "Stop", "*", "gone.js", [], "refuse")):
        (fx / "s" / f"{name}.fragment.json").write_text(json.dumps(dict(
            {"name": name, "event": event, "matcher": matcher, "marker": args[0] if args else hook,
             "hook_path": "{here}/" + hook, "interpreter": "bash" if args else "node", "args": args, "owner": "fixture",
             "class": cls, "failure": "closed", "budget-ms": 20000, "key": "none"},
            **({"refusal": refusal} if cls == "refuse" else {}))) + "\n", encoding="utf-8")
    (fx / "s" / "guard.js").write_text('process.stderr.write("BLOCKED by fx-guard\\nrule \u2014 fx-rule\\n"); '
                                       'process.exit(2)\n', encoding="utf-8", newline="\n")
    for name in ("run.sh", "admit.py", "watch.py"):
        (fx / "s" / name).write_text("# stub\n", encoding="utf-8")
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@e", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@e",
               GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
    away = ("GOV_SETTINGS_JSON", "GOV_GUARD_PACKS", "GIT_DIR", "GIT_WORK_TREE", "GOV_DEFAULT_BRANCH", "GOV_ACT")
    for k in away:
        env.pop(k, None)

    def run_git(*args: str) -> None:
        subprocess.run(["git", *args], cwd=fx, env=env, check=True, capture_output=True, timeout=120)

    spec = importlib.util.spec_from_file_location("fx_settings_merge", fx / "s" / Path(__file__).name)
    fxm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fxm)
    real_policy = fxm.read_policy_value
    answer = {"value": "managed"}
    fxm.read_policy_value = lambda key, default, why=None: answer["value"] if key == "install.guards" else default

    def run_verb(*args: str) -> tuple:
        """`main` of the fixture's copy, its cwd the fixture -> (exit, stdout, stderr)."""
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            rc = fxm.main(list(args))
        return rc, out.getvalue(), err.getvalue()

    def read_words(out: str) -> dict:
        """`--check-guards` output -> {guard: its line's word}."""
        return {ln.split("\u2014 ", 1)[1].split(" ", 1)[0]: ln.split(" ", 1)[0] for ln in out.splitlines()}

    def run_node(*args: str, tool: str = "Bash", **extra: str) -> tuple:
        got = subprocess.run(["node", *args], input=json.dumps({"tool_name": tool, "session_id": "s"}), cwd=fx,
                             env=dict(env, CLAUDE_PROJECT_DIR=str(fx), **extra), capture_output=True, text=True,
                             encoding="utf-8", timeout=120)
        return got.returncode, got.stdout, got.stderr

    def run_merge(path: Path, **kw) -> tuple:
        """`run` of the fixture's copy over the four guards, into the settings file `path` -> (exit, stderr)."""
        packs = [p for p in fxm.derive_guard_packs(frags) if p[0]["name"] in held]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
            rc = fxm.run(str(path), packs, kw.get("check", False), kw.get("unwire", False))
        return rc, err.getvalue()

    # A program beside the fixture, in no repository of its own, and a link to it where this account makes one.
    sibling = root / "sibling" / "x.js"
    sibling.parent.mkdir()
    sibling.write_text('process.stderr.write("the sibling ran\\n"); process.exit(1)\n', encoding="utf-8", newline="\n")
    try:
        (fx / "s" / "linked.js").symlink_to(sibling)
        linked = ["s/linked.js"]
    except OSError as e:
        linked = []
        print(f"settings-merge selftest: SKIP the link cases of arms 19d and 19g, this account makes no link here ({e})")
    held = ["fx-admit", "fx-admit-half", "fx-guard", "fx-guard-half"]
    cwd0, env0 = Path.cwd(), {k: os.environ.pop(k, None) for k in away}
    try:
        os.chdir(fx)
        run_git("init", "-q", "-b", "main")
        run_git("add", "-A")
        # 19a) AC1: a refusing pack, and each other pack of its program, told from the observer by the program's name
        #      in `args` where the hook is one launcher. The receipt is the population where there is one,
        #      and the tracked fragments are in the source tree, whose receipt says `source`.
        frags = fxm.read_guard_fragments()
        assert len(frags) == 6 and [f["name"] for f, _ff, _hp in fxm.derive_guard_packs(frags)] == \
            ["fx-admit-half", "fx-admit", "fx-gone", "fx-guard-half", "fx-guard"], frags
        (fx / ".governance").mkdir()
        receipt = fx / ".governance" / "install.json"
        receipt.write_text(json.dumps({"files": [{"path": "s/fx-guard.fragment.json"}, {"path": "s/lost.fragment.json"}]}),
                           encoding="utf-8")
        said: list = []
        assert [r["name"] for _ev, r in fxm.derive_guard_rows(said)] == ["fx-guard"]
        assert said == ["s/lost.fragment.json is not on disk here"], said
        receipt.write_text('{"mode": "source", "files": []}', encoding="utf-8")
        assert fxm.read_guard_fragments() == frags
        receipt.unlink()

        # 19b) AC2, AC3: the target under each value, the three directories (PINNED, read from Claude Code 2.1.319)
        #      and the dispatcher's copy of them.
        dirs = {"win32": "C:\\Program Files\\ClaudeCode", "darwin": "/Library/Application Support/ClaudeCode",
                "linux": "/etc/claude-code"}
        assert {k: str(fxm.derive_managed_dir(k)) for k in dirs} == dirs and str(fxm.derive_managed_dir("aix")) == dirs["linux"]
        rc, out, _err = run_verb("--resolve-target")
        assert rc == 0 and out.strip() == str(fxm.derive_managed_dir() / DROP_IN / GUARD_SETTINGS), out
        answer["value"] = "project"
        assert run_verb("--resolve-target") == (0, ".claude/settings.json\n", "")
        rc, out, err = run_node("-e", "const d = require(process.argv[1]); console.log(JSON.stringify([d.MANAGED_DIRS, "
                                "d.GUARD_TABLE]))", str(home / DISPATCHER))
        assert json.loads(out) == [dirs, GUARD_TABLE], (rc, out, err)

        # 19c) AC4, AC6 under `project`: the check says nothing, and the act refuses and writes nothing.
        target, table = fx / "m" / "settings.json", fx / "m" / GUARD_TABLE
        os.environ["GOV_SETTINGS_JSON"] = str(target)
        assert run_verb("--check-guards") == (0, "", "")
        assert run_verb("--install-guards") == (2, "", (
            "settings-merge: refused \u2014 install.guards is `project`, so the core guards install into the project's "
            "settings and need no operator; land `guards = \"managed\"` under [install] in .governance/policy.toml "
            "first\n")) and not target.parent.exists()

        # 19d) AC4, AC6 under `managed`: `note` with neither file there, one entry per guard event with no `onFailure`,
        #      each guard's row as the project's own render gives it, the project's two files untouched, `ok` after it,
        #      and a second run that writes no byte.
        answer["value"] = "managed"
        #      First, a guard whose hook lies outside this repository: every row here is machine-wide, so the act is
        #      refused whole, naming its fragment, and writes nothing.
        outside = fx / "s" / "fx-away.fragment.json"
        guard = json.loads((fx / "s" / "fx-guard.fragment.json").read_text(encoding="utf-8"))
        receipt.write_text(json.dumps({"files": [{"path": f"s/{n}.fragment.json"} for n in ("fx-guard", "fx-away")]}),
                           encoding="utf-8")
        for hook, why in (("../sibling/x.js", "is '../sibling/x.js', which is not a canonical path inside the repository"),
                          ("{here}/../../sibling/x.js", "is 's/../../sibling/x.js', which is not a canonical path inside"),
                          (sibling.as_posix(), f"is {sibling.as_posix()!r}, "),
                          *((p, f"is {p!r}, a link that leaves the repository") for p in linked)):
            outside.write_text(json.dumps(dict(guard, name="fx-away", marker="x.js", hook_path=hook)), encoding="utf-8")
            assert (fx / hook.replace("{here}", "s")).exists(), hook
            rc, out, err = run_verb("--install-guards")
            assert (rc, out) == (2, "") and err.startswith(f"settings-merge: the hook of s/fx-away.fragment.json {why}") \
                and not target.parent.exists(), (hook, rc, out, err)
        outside.unlink()
        receipt.unlink()
        gone = "settings-merge: guard skipped \u2014 fx-gone \u2014 s/gone.js is not installed here\n"
        with contextlib.redirect_stdout(io.StringIO()):
            assert fxm.run(".claude/settings.json", [(f, ff, hp) for f, ff, hp in fxm.derive_guard_packs(frags)
                                                     if f["name"] in held], False) == 0
        mine = [(fx / ".claude" / n).read_bytes() for n in ("settings.json", PACK_TABLE)]
        rc, out, err = run_verb("--check-guards")
        assert (rc, read_words(out), err) == (0, dict.fromkeys(held, "note"), gone), (rc, out, err)
        assert out.splitlines()[0] == (f"note     guards    \u2014 fx-admit-half PostToolUse \u00b7 {target} is absent on "
                                       f"this machine; its operator installs it with --install-guards"), out
        rc, out, err = run_verb("--install-guards")
        assert (rc, out, err) == (0, f"settings-merge: installed 4 core guard(s) in {target} and {table}\n", gone), (rc, out, err)
        hooks = json.loads(target.read_text(encoding="utf-8"))
        assert hooks == {"hooks": {ev: [{"matcher": m, "hooks": [{"type": "command", "command":
                         f'node "${{CLAUDE_PROJECT_DIR}}/s/{RUNTIME_HOME}/{DISPATCHER}" {ev}'}]}]
                                   for ev, m in (("PreToolUse", "Agent|Bash"), ("SubagentStart", "*"), ("PostToolUse", "Agent"))}}, hooks
        assert json.loads(table.read_text(encoding="utf-8")) == json.loads(mine[1]), table.read_text(encoding="utf-8")
        assert mine == [(fx / ".claude" / n).read_bytes() for n in ("settings.json", PACK_TABLE)]
        first = target.read_bytes(), table.read_bytes()
        assert run_verb("--install-guards")[:2] == (0, f"settings-merge: 4 core guard(s) already installed in {target} and {table}\n")
        assert (target.read_bytes(), table.read_bytes()) == first
        rc, out, _err = run_verb("--check-guards")
        assert (rc, read_words(out)) == (0, dict.fromkeys(held, "ok")), out
        #      The ordinary merge never writes the managed files, however it is called, and still wires a project whose own
        #      settings sit outside its tree.
        for kw in ({}, {"check": True}, {"unwire": True}):
            rc, err = run_merge(target, **kw)
            assert rc == 2 and err.startswith(f"settings-merge: refused \u2014 {target} has the guard table {table}, "), (kw, rc, err)
        assert (target.read_bytes(), table.read_bytes()) == first
        assert mine == [(fx / ".claude" / n).read_bytes() for n in ("settings.json", PACK_TABLE)]
        out_of_tree = root / "project-settings" / "settings.json"
        assert run_merge(out_of_tree) == (0, "") and out_of_tree.read_bytes() == mine[0]
        assert (target.read_bytes(), table.read_bytes()) == first

        # 19e) AC5, AC6: another repository's command in either file reads UNWIRED, exit 1, and the act refuses it naming
        #      both commands, both files as they were. An entry or a row taken out is a `note`; a row whose command stands
        #      and whose budget moved is UNWIRED and rendered again.
        def check_refused(path: Path, old: str, new: str, what: str, want: set) -> None:
            text = path.read_text(encoding="utf-8")
            assert old in text
            path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")
            before = target.read_bytes(), table.read_bytes()
            rc, out, _err = run_verb("--check-guards")
            assert rc == 1 and {k for k, w in read_words(out).items() if w == "UNWIRED"} == want, out
            rc, out, err = run_verb("--install-guards")
            line = (f"settings-merge: refused \u2014 {path} holds `{json.loads(chr(34) + new + chr(34))}` for {what}, and "
                    f"this repository's is `{json.loads(chr(34) + old + chr(34))}`; it serves another repository on this "
                    f"machine and is not rewritten\n")
            assert (rc, out, err) == (2, "", gone + line), (rc, err, line)
            assert (target.read_bytes(), table.read_bytes()) == before
            path.write_text(text, encoding="utf-8", newline="\n")

        spelled = 'node \\"${CLAUDE_PROJECT_DIR}/%s\\"%s'
        check_refused(target, spelled % (f"s/{RUNTIME_HOME}/{DISPATCHER}", " PreToolUse"),
                      spelled % (f"scripts/{RUNTIME_HOME}/{DISPATCHER}", " PreToolUse"), "the dispatcher on PreToolUse",
                      {"fx-guard", "fx-admit"})
        check_refused(table, spelled % ("s/guard.js", ""), spelled % ("other/guard.js", ""), "fx-guard PreToolUse",
                      {"fx-guard"})
        doc = json.loads(first[1])
        doc["events"]["PreToolUse"] = [dict(r, **{"budget-ms": 1}) for r in doc["events"]["PreToolUse"] if r["name"] == "fx-guard"]
        table.write_text(json.dumps(doc), encoding="utf-8")
        rc, out, _err = run_verb("--check-guards")
        assert rc == 1 and read_words(out) == dict(dict.fromkeys(held, "ok"), **{"fx-guard": "UNWIRED", "fx-admit": "note"}), out
        assert run_verb("--install-guards")[0] == 0 and (target.read_bytes(), table.read_bytes()) == first
        table.write_text('{"schema": 1, "events": {"PreToolUse": 5}}', encoding="utf-8")
        rc, out, _err = run_verb("--check-guards")
        assert rc == 1 and set(read_words(out).values()) == {"UNWIRED"}, out
        rc, out, err = run_verb("--install-guards")
        assert rc == 2 and err.startswith(gone + f"settings-merge: {table} is no pack table: "), err
        #      So does a damage that parses: a group whose hooks are no list, a row that is no object, a name no row has.
        table.write_bytes(first[1])
        for path, bad, why in (
                (target, '{"hooks": {"PreToolUse": [{"matcher": "*", "hooks": 5}]}}',
                 "the managed settings hold a PreToolUse group whose hooks are no list"),
                (table, '{"events": {"PreToolUse": [5]}}', f"{table} is no pack table: "),
                (table, '{"events": {"PreToolUse": [{"name": []}]}}', f"{table} is no pack table: ")):
            path.write_text(bad, encoding="utf-8")
            rc, out, _err = run_verb("--check-guards")
            assert rc == 1 and read_words(out) == dict.fromkeys(held, "UNWIRED") and why in out, (bad, rc, out)
            rc, out, err = run_verb("--install-guards")
            assert (rc, out) == (2, "") and err.startswith(gone + "settings-merge: " + why), (bad, rc, err)
            assert path.read_text(encoding="utf-8") == bad
            target.write_bytes(first[0]), table.write_bytes(first[1])

        # 19f) a project's own settings file is refused, whichever way it is named; a tree with no guard refuses; a write
        #      that fails is exit 2; and the table of a drop-in sits one directory up.
        shutil.copy(fx / ".claude" / "settings.json", fx / "own.json")
        for name in (str(Path(".claude") / "settings.json"), "own.json"):
            os.environ["GOV_SETTINGS_JSON"] = name
            assert run_verb("--install-guards") == (2, "", gone + (
                f"settings-merge: refused \u2014 {name} reads as a project's own settings file, being "
                f".claude/settings.json or holding a dispatcher entry with no {GUARD_TABLE} beside it, and --install-guards "
                f"never writes one; unset GOV_SETTINGS_JSON, or take the entry out\n")), name
        assert mine == [(fx / ".claude" / n).read_bytes() for n in ("settings.json", PACK_TABLE)]
        receipt.write_text('{"files": []}', encoding="utf-8")
        assert run_verb("--install-guards") == (2, "", "settings-merge: refused \u2014 this repository holds no core guard, "
                                                "so there is nothing to install or check; run it from the repository's root\n")
        receipt.unlink()
        os.environ["GOV_SETTINGS_JSON"] = str(fx / "own.json" / "x.json")
        rc, out, err = run_verb("--install-guards")
        assert rc == 2 and err.startswith(gone + "settings-merge: write failed: "), err
        del os.environ["GOV_SETTINGS_JSON"]
        stand_in = fx / "etc"
        real_dir, fxm.derive_managed_dir = fxm.derive_managed_dir, lambda platform="": stand_in
        assert run_verb("--install-guards")[0] == 0
        assert (stand_in / DROP_IN / GUARD_SETTINGS).read_bytes() == first[0] and (stand_in / GUARD_TABLE).read_bytes() == first[1]
        #      The platform's directory is refused with no guard table in it, by any name and through a relative path.
        stand_in = fx / "etc-bare"
        for name in (f"{DROP_IN}/other.json", "managed-settings.json"):
            rc, err = run_merge(Path("etc-bare") / name)
            assert rc == 2 and err.startswith(f"settings-merge: refused \u2014 {Path('etc-bare') / name} lies in "), (rc, err)
        assert not stand_in.exists()
        stand_in = fx / "etc"
        fxm.derive_managed_dir = real_dir
        (home / "preflight.py").write_text("x = 1\n", encoding="utf-8")
        rc, out, err = run_verb("--resolve-target")
        assert (rc, out, err) == (2, "", "settings-merge: no managed settings directory: the runtime kit's preflight.py "
                                  "names none (StopIteration())\n"), err

        # 19g) AC12: the guard's row taken out of the project's table. Without a guard table the call passes; with the
        #      variable's, or the platform directory's, it is refused by that guard; with the hook file gone it passes, one
        #      line on stderr. The project's row of that name does not stand in for the managed one, nor does the
        #      variable's over the platform's; a table that is no JSON, or whose event is no list, leaves the project's rows.
        run_event = ("-e", "const d = require(process.argv[1]); d.MANAGED_DIRS[process.platform] = process.argv[2]; "
                     "process.exitCode = d.main(['PreToolUse'])", str(home / DISPATCHER))
        packs = fx / ".claude" / PACK_TABLE
        doc = json.loads(mine[1])
        full = doc["events"]["PreToolUse"]
        gate = next(r for r in full if r["name"] == "fx-guard")
        (fx / "s" / "pass.js").write_text("process.exit(0)\n", encoding="utf-8")
        tame = dict(gate, command=render_command("s/pass.js"))
        none = str(fx / "no-such-dir")

        def write_rows(path: Path, rows) -> str:
            path.write_text(json.dumps({"schema": 1, "events": {"PreToolUse": rows}}), encoding="utf-8")
            return str(path)

        blocked = "BLOCKED by fx-guard\nrefusal \u2014 fx-guard \u00b7 rule fx-rule \u00b7 actor owner \u00b7 remedy ask the owner\n"
        write_rows(packs, [])
        assert run_node(*run_event, none) == (0, "", "")
        rc, _out, err = run_node(*run_event, none, GOV_GUARD_PACKS=str(table))
        assert rc == 2 and err.endswith(blocked), (rc, err)
        write_rows(packs, [tame])
        rc, _out, err = run_node(*run_event, str(stand_in), GOV_GUARD_PACKS=write_rows(fx / "tame.json", [tame]))
        assert rc == 2 and err.endswith(blocked), (rc, err)
        write_rows(packs, [])
        os.replace(fx / "s" / "guard.js", fx / "guard.kept")
        passed = (f"dispatch: managed guard fx-guard passed over \u00b7 this project holds no hook file for "
                  f"{gate['command']}\n")
        assert run_node(*run_event, str(stand_in)) == (0, "", passed)
        os.replace(fx / "guard.kept", fx / "s" / "guard.js")
        #      A row whose hook lies outside this project is passed over as well, though its file is there.
        for hook in ["../sibling/x.js", "s/../../sibling/x.js", *linked]:
            row = dict(gate, name="fx-away", command=render_command(hook))
            assert (fx / hook).exists() and run_node(*run_event, none, GOV_GUARD_PACKS=write_rows(fx / "away.json", [row])) == (
                0, "", f"dispatch: managed guard fx-away passed over \u00b7 this project holds no hook file for "
                       f"{row['command']}\n"), hook
        write_rows(packs, full)
        for bad in ("{", '{"events": {"PreToolUse": 5}}'):
            (fx / "bad.json").write_text(bad, encoding="utf-8")
            rc, _out, err = run_node(*run_event, none, GOV_GUARD_PACKS=str(fx / "bad.json"))
            assert rc == 2 and err.startswith(f"dispatch: the guard table {fx / 'bad.json'} is left out \u00b7 ") \
                and err.endswith(blocked), (bad, rc, err)

        # 19h) AC2, AC3 through the REAL policy reader: with no policy kit the default stands and the reason is said, and
        #      each landed value is read.
        try:
            source = resolve_kit_dir("policy", "policy.py", Path(__file__).resolve().parent)
        except LookupError:
            print("settings-merge selftest: SKIP arm 19h, no policy kit beside this script")
            return
        fxm.read_policy_value = real_policy
        rc, out, err = run_verb("--resolve-target")
        assert (rc, out) == (0, ".claude/settings.json\n") and err.startswith(
            "settings-merge: install.guards reads as project \u2014 no policy kit holding policy.py in this install"), err
        shutil.copytree(source, fx / "s" / source.name, ignore=shutil.ignore_patterns("__pycache__", "*.test.sh"))
        os.environ["GOV_SETTINGS_JSON"] = "set.json"
        kept = {k: os.environ.get(k) for k in env if k.startswith("GIT_CONFIG_")}
        os.environ.update({k: env[k] for k in kept})
        try:
            for body, want in (("[install]\nguards = \"project\"\n", 0), ("[install]\nguards = \"managed\"\n", 1)):
                (fx / ".governance" / "policy.toml").write_text(body, encoding="utf-8", newline="\n")
                run_git("add", ".governance/policy.toml")
                run_git("commit", "-q", "--no-verify", "-m", "policy")
                assert fxm.derive_settings_target([]) == (("project", "managed")[want], "set.json"), body
        finally:
            for k, v in kept.items():
                os.environ.pop(k) if v is None else os.environ.update({k: v})
    finally:
        os.chdir(cwd0)
        for k, v in env0.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v


def check_render_arms(root, rel, kit, capf, cmd, recall, policy, render_fixture, read_settings, read_table,
                      resolve_sibling, resolve_shipped, here) -> None:
    """The selftest's render arms (TOOL-dWellOiledMachine-10 AC1, AC3): each fragment a row of the pack table
    beside the settings file, behind one dispatcher entry per event."""
    import os
    import subprocess
    disp = lambda ev: f'node "${{CLAUDE_PROJECT_DIR}}/{rel}" {ev}'  # noqa: E731
    baseline = read_baseline_ask(kit)
    perm = "|".join(baseline)

    def read_entries(sf: Path, ev: str) -> list:
        return [(g.get("matcher"), [h["command"] for h in g["hooks"]]) for g in read_settings(sf)["hooks"][ev]]

    # 1) absent files -> the PreToolUse dispatcher entry, onFailure block under `closed`, the pack's row in
    #    the table beside the settings file, the PermissionRequest entry on the baseline's tools, LF only.
    sf = root / "a" / "settings.json"
    assert render_fixture(sf, capf) == 0
    s1 = read_settings(sf)
    assert s1["hooks"]["PreToolUse"] == [{"matcher": "Workflow|Agent", "hooks": [
        {"type": "command", "command": disp("PreToolUse"), "onFailure": "block"}]}], s1
    if perm:
        assert read_entries(sf, "PermissionRequest") == [(perm, [disp("PermissionRequest")])], s1
    t1 = read_table(sf)
    assert t1 == {"schema": 1, "events": {"PreToolUse": [
        {"name": "spawn-guard", "matcher": "Workflow|Agent", "command": cmd, **{k: capf[k] for k in _PACK_FIELDS}}]}}, t1
    assert "\r" not in sf.read_text(encoding="utf-8") and "\r" not in (sf.parent / PACK_TABLE).read_text(encoding="utf-8")

    # 2) re-run -> byte-identical; --check on a wired pair -> 0
    first, tfirst = sf.read_text(encoding="utf-8"), (sf.parent / PACK_TABLE).read_text(encoding="utf-8")
    assert render_fixture(sf, capf) == 0 and sf.read_text(encoding="utf-8") == first
    assert (sf.parent / PACK_TABLE).read_text(encoding="utf-8") == tfirst
    assert render_fixture(sf, capf, check=True) == 0

    # 3) a pre-existing unrelated key is preserved through the render
    sf2 = root / "b" / "settings.json"
    sf2.parent.mkdir()
    sf2.write_text('{"model": "x"}\n', encoding="utf-8")
    assert render_fixture(sf2, capf) == 0 and read_settings(sf2)["model"] == "x"

    # 4) S3: a FOREIGN group is kept byte-unchanged after the dispatcher's, and the fragment's own
    #    pre-dispatcher entry beside a foreign command is taken out of that group.
    sf3 = root / "c" / "settings.json"
    sf3.parent.mkdir()
    sf3.write_text(json.dumps({"hooks": {"PreToolUse": [
        {"matcher": "Workflow|Agent", "hooks": [{"type": "command", "command": "node other.js"},
                                                {"type": "command", "command": cmd}]}]}}) + "\n", encoding="utf-8")
    assert render_fixture(sf3, capf) == 0
    assert read_entries(sf3, "PreToolUse") == [("Workflow|Agent", [disp("PreToolUse")]),
                                               ("Workflow|Agent", ["node other.js"])], read_settings(sf3)

    # 5) malformed settings, or a malformed table -> exit 2
    sf4 = root / "d" / "settings.json"
    sf4.parent.mkdir()
    sf4.write_text("{ not json", encoding="utf-8")
    assert render_fixture(sf4, capf) == 2
    sf4.write_text("{}\n", encoding="utf-8")
    (sf4.parent / PACK_TABLE).write_text('{"schema": 1}\n', encoding="utf-8")
    assert render_fixture(sf4, capf) == 2

    # 6) --check on absent files -> drift (1), and nothing written
    sf5 = root / "e" / "settings.json"
    assert render_fixture(sf5, capf, check=True) == 1 and not sf5.exists() and not (sf5.parent / PACK_TABLE).exists()

    # 6b) --unwire: the row goes, an event left with no pack loses its dispatcher entry, a foreign group
    #     stays, --check then reports drift, and a second --unwire is a no-op exit 0.
    assert render_fixture(sf3, capf, unwire=True) == 0
    assert read_entries(sf3, "PreToolUse") == [("Workflow|Agent", ["node other.js"])], read_settings(sf3)
    assert read_table(sf3)["events"] == {}
    assert render_fixture(sf3, capf, check=True) == 1 and render_fixture(sf3, capf, unwire=True) == 0

    # 7) a SECOND pack on another event: one dispatcher entry per event, each pack its own row, the first
    #    pack's untouched; a re-run is byte-identical and both read wired.
    rf = dict(recall, hook_path=resolve_hook_path(recall["hook_path"]), interpreter="node", args=[],
              **dict({k: capf[k] for k in _PACK_FIELDS}, **{"class": "record", "failure": "open"}))
    sf6 = root / "f" / "settings.json"
    assert render_fixture(sf6, capf) == 0 and render_fixture(sf6, rf) == 0
    h6 = read_settings(sf6)["hooks"]
    # PINNED AS LITERALS, never as cap["matcher"]: the arm that has to fail when a shipped matcher narrows.
    assert [g["matcher"] for g in h6["PreToolUse"]] == ["Workflow|Agent"]
    assert [g["matcher"] for g in h6["PostToolUse"]] == ["Read"]
    assert list(read_table(sf6)["events"]) == ["PostToolUse", "PreToolUse"]  # by name, not call order (DW71 S2)
    wired = sf6.read_text(encoding="utf-8")
    assert render_fixture(sf6, rf) == 0 and sf6.read_text(encoding="utf-8") == wired
    assert render_fixture(sf6, rf, check=True) == 0 and render_fixture(sf6, capf, check=True) == 0

    # 7b) AC1: two packs on one event render ONE entry whose matcher is their union, rows in registration
    #     order, which with no fragment file is pack-name order (DW71 S2), never call order; a changed
    #     budget replaces the row, and --check against the old one reads drift.
    bash_frag = dict(capf, name="bash-pack", matcher="Bash", marker="bash-pack.js", hook_path="k/bash-pack.js")
    assert render_fixture(sf6, bash_frag) == 0
    assert read_entries(sf6, "PreToolUse") == [("Bash|Workflow|Agent", [disp("PreToolUse")])]
    assert [r["name"] for r in read_table(sf6)["events"]["PreToolUse"]] == ["bash-pack", "spawn-guard"]
    assert render_fixture(sf6, dict(capf, **{"budget-ms": 45000})) == 0
    rows = read_table(sf6)["events"]["PreToolUse"]
    assert [(r["name"], r["budget-ms"]) for r in rows] == [("bash-pack", 30000), ("spawn-guard", 45000)], rows
    assert render_fixture(sf6, capf, check=True) == 1

    # 7d) TOOL-dWellOiledMachine-45 AC8, as 79 S45 corrects it: a PreToolUse pack of budget-ms 600000 renders
    #     `"timeout": 610` on its event's entry, its sum plus 10, and the PostToolUse entry, whose packs stay under
    #     that event's default with the 10 added, carries none.
    sf7d = root / "f7d" / "settings.json"
    assert render_fixture(sf7d, dict(capf, **{"budget-ms": 600000})) == 0 and render_fixture(sf7d, rf) == 0
    h7d = read_settings(sf7d)["hooks"]
    assert h7d["PreToolUse"][0]["hooks"][0].get("timeout") == 610, h7d
    assert "timeout" not in h7d["PostToolUse"][0]["hooks"][0], h7d
    # 7e) TOOL-dWellOiledMachine-79 AC45: two packs of 300000 and 400000 budget-ms on one event render 710, the sum
    #     plus 10, never 410, the largest alone.
    sf7e = root / "f7e" / "settings.json"
    assert render_fixture(sf7e, dict(capf, **{"budget-ms": 300000})) == 0
    assert render_fixture(sf7e, dict(capf, name="spawn-guard-2", marker="spawn-guard-2.js",
                                     hook_path=".claude/hooks/spawn-guard-2.js", **{"budget-ms": 400000})) == 0
    h7e = read_settings(sf7e)["hooks"]
    assert h7e["PreToolUse"][0]["hooks"][0].get("timeout") == 710, h7e
    # 7f) TOOL-aFittedClock-1 AC1: each entry's time is compared with its OWN event's default, so 35 s of packs
    #     carry 45 on UserPromptSubmit and nothing on PreToolUse, and a time equal to the default is not written.
    for ev, packs, want in (("UserPromptSubmit", (20000, 15000), 45), ("PreToolUse", (20000, 15000), None),
                            ("UserPromptSubmit", (20000,), None), ("SessionEnd", (1000,), 11),
                            ("PreToolUse", (600000,), 610), ("PreToolUse", (300000, 400000), 710),
                            ("PreToolUse", (590000,), None)):
        rows7f = [{"matcher": "*", "budget-ms": b} for b in packs]
        got = render_dispatch_entries({}, {"events": {ev: rows7f}}, f"k/{DISPATCHER}", True, "")
        assert got["hooks"][ev][0]["hooks"][0].get("timeout") == want, (ev, packs, want, got)

    # 7c) TOOL-dWellOiledMachine-71 AC2: stop-guard's fragment then format-guard's, one call each, write the
    #     table and settings byte-identical to ONE call over both in fragment-path order, the Stop rows
    #     `format-guard, stop-guard` and each carrying its fragment path, last. RED against a set_pack_rows
    #     that appends in call order, which lists stop-guard first. The paths lie under the scratch root,
    #     outside the cwd, so each row keeps its own path in POSIX form.
    sgp, fgp = (root / "frags" / "s" / "stop-guard.fragment.json",
                root / "frags" / "f" / "format-guard.fragment.json")
    sg = dict(capf, name="stop-guard", event="Stop", matcher="*", marker="stop-guard.js", hook_path="k/stop-guard.js")
    fg = dict(capf, name="format-guard", event="Stop", matcher="*", marker="format-guard.js",
              hook_path="k/format-guard.js")
    sfa, sfb = root / "f7c-calls" / "settings.json", root / "f7c-once" / "settings.json"
    assert run(str(sfa), [(sg, str(sgp), sg["hook_path"])], False) == 0
    assert run(str(sfa), [(fg, str(fgp), fg["hook_path"])], False) == 0
    assert run(str(sfb), [(fg, str(fgp), fg["hook_path"]), (sg, str(sgp), sg["hook_path"])], False) == 0
    for name in ("settings.json", PACK_TABLE):
        assert (sfa.parent / name).read_bytes() == (sfb.parent / name).read_bytes(), name
    rows = read_table(sfa)["events"]["Stop"]
    assert [(r["name"], list(r)[-1], r["fragment"]) for r in rows] == [
        ("format-guard", "fragment", fgp.as_posix()), ("stop-guard", "fragment", sgp.as_posix())], rows

    # 8) a pack's OWN drift is read independently of another's
    sf7 = root / "g" / "settings.json"
    assert render_fixture(sf7, capf) == 0 and render_fixture(sf7, rf, check=True) == 1

    # 8b) S5, S7: `runtime.hook-failure = open` drops onFailure; `runtime.attended-judge` allowance or person
    #     writes the baseline's ask rules into the tracked settings, and classifier-or-person takes them out
    #     again while an ask rule of the target's own stays.
    sf8 = root / "h" / "settings.json"
    sf8.parent.mkdir()
    sf8.write_text(json.dumps({"permissions": {"ask": ["Read(secret/**)"]}}) + "\n", encoding="utf-8")
    policy.update({"runtime.hook-failure": "open", "runtime.attended-judge": "allowance"})
    try:
        assert render_fixture(sf8, capf) == 0
        s8 = read_settings(sf8)
        assert "onFailure" not in s8["hooks"]["PreToolUse"][0]["hooks"][0], s8
        assert s8["permissions"]["ask"] == ["Read(secret/**)"] + baseline, s8
        policy["runtime.attended-judge"] = "classifier-or-person"
        assert render_fixture(sf8, capf, check=True) == 1 and render_fixture(sf8, capf) == 0
        assert read_settings(sf8)["permissions"] == {"ask": ["Read(secret/**)"]}, read_settings(sf8)
    finally:
        policy.clear()

    # 11) the MERGE is refused when the hook script it would dispatch does not exist: the dispatcher would
    #     run `node` against nothing on every matching call, a failed pack.
    sf9, gone, there = root / "i" / "settings.json", root / "gone.js", root / "here.js"
    cfrag = root / "cap.fragment.json"
    cfrag.write_text(json.dumps(capf) + "\n", encoding="utf-8")
    assert main([str(sf9), "--fragment", str(cfrag), "--hook-path", str(gone)]) == 2 and not sf9.exists()
    assert main([str(sf9), "--fragment", str(cfrag), "--hook-path", str(gone), "--check"]) == 1, "--check is a report, not a merge"
    there.write_text("// stub\n", encoding="utf-8")
    assert main([str(sf9), "--fragment", str(cfrag), "--hook-path", str(there)]) == 0 and sf9.exists()
    assert main([str(sf9), "--fragment", str(cfrag), "--fragment", str(cfrag), "--hook-path", str(there)]) == 2

    card = resolve_shipped(here / "orientation-card.fragment.json",
                           here.parent / "skills" / "session-kickoff" / "orientation-card.fragment.json")
    replay = resolve_shipped(here / "orientation-replay.fragment.json",
                             here.parent / "skills" / "session-kickoff" / "orientation-replay.fragment.json")
    cw = resolve_shipped(here / "check-wiring.fragment.json")
    pm = resolve_sibling("process-monitor", "procmon-session.fragment.json")
    if card and replay:
        # 13) the card's two packs: bash with UNQUOTED argument tokens after the quoted path, `{here}`
        #     resolved and never surviving, one SessionStart entry whose matcher is the union.
        sf13 = root / "j" / "settings.json"
        assert main([str(sf13), "--fragment", str(card), "--fragment", str(replay)]) == 0
        eng = resolve_hook_path("{here}/manifest-check.sh", str(card))
        t13 = read_table(sf13)
        assert "{here}" not in json.dumps(t13)
        # PINNED AS LITERALS: the arms that must fail when a shipped matcher narrows or an argument is dropped.
        assert {r["name"]: (r["matcher"], r["command"]) for r in t13["events"]["SessionStart"]} == {
            "orientation-card": ("startup|clear", f'bash "${{CLAUDE_PROJECT_DIR}}/{eng}" --card --write'),
            "orientation-replay": ("resume|compact|fork", f'bash "${{CLAUDE_PROJECT_DIR}}/{eng}" --card --replay')}, t13
        assert read_entries(sf13, "SessionStart") == [("startup|clear|resume|compact|fork",[disp("SessionStart")])]
        # 14) a stale pre-dispatcher entry, wrong path AND another argument list, same marker and basename, is
        #     taken out in one run; its spelling survives nowhere.
        sf14 = root / "q" / "settings.json"
        sf14.parent.mkdir()
        stale = 'bash "${CLAUDE_PROJECT_DIR}/old/manifest-check.sh" --write --card --stale'
        sf14.write_text(json.dumps({"hooks": {"SessionStart": [
            {"matcher": "startup|clear", "hooks": [{"type": "command", "command": stale}]}]}}) + "\n", encoding="utf-8")
        assert main([str(sf14), "--fragment", str(card)]) == 0
        assert "--stale" not in sf14.read_text(encoding="utf-8")
        assert read_entries(sf14, "SessionStart") == [("startup|clear", [disp("SessionStart")])]
        # 14c) F5: a FOREIGN SessionStart hook carrying the bare marker as a substring (`--write-log`) but not
        #      the writer's basename survives byte-identical in its own group, after the dispatcher's.
        sf14c = root / "l" / "settings.json"
        sf14c.parent.mkdir()
        foreign = 'node "${CLAUDE_PROJECT_DIR}/vendor/mine.js" --write-log'
        sf14c.write_text(json.dumps({"hooks": {"SessionStart": [
            {"matcher": "startup", "hooks": [{"type": "command", "command": foreign}]}]}}) + "\n", encoding="utf-8")
        assert main([str(sf14c), "--fragment", str(card)]) == 0
        assert read_entries(sf14c, "SessionStart") == [("startup|clear", [disp("SessionStart")]),
                                                       ("startup", [foreign])], read_settings(sf14c)
    else:
        print("settings-merge selftest: SKIP arms 13-14 (card fragments) — the kickoff kit is not installed beside this script")

    four = [card, replay, cw, pm]
    if all(four):
        # 15) the four SessionStart packs in file order, in reverse and in file order again: the same rows
        #     each time, one SessionStart entry, its matcher's alternatives the same set.
        def run_order(order: list, tag: str):
            sf = root / f"m-{tag}" / "settings.json"
            for fr in order:
                assert main([str(sf), "--fragment", str(fr)]) == 0, fr
            ss = read_entries(sf, "SessionStart")
            assert len(ss) == 1 and ss[0][1] == [disp("SessionStart")], ss
            rows = {r["name"]: json.dumps(r, sort_keys=True) for r in read_table(sf)["events"]["SessionStart"]}
            return rows, frozenset(ss[0][0].split("|"))
        o1, o2, o3 = run_order(four, "a"), run_order(four[::-1], "b"), run_order(four, "c")
        assert o1 == o2 == o3, (o1, o2, o3)
        assert o1[1] == {"startup", "clear", "resume", "compact", "fork"} and len(o1[0]) == 4, o1
        # 16) a MATCHER-LESS group holding the check-wiring entry, the shape every tree had before the
        #     dispatcher, is emptied and dropped; a group it did NOT empty keeps its foreign command.
        cwp = resolve_hook_path("{here}/check-wiring.sh", str(cw))
        legacy = render_command(cwp, "bash", ["--session"])
        sf16 = root / "n" / "settings.json"
        sf16.parent.mkdir()
        sf16.write_text(json.dumps({"hooks": {"SessionStart": [
            {"hooks": [{"type": "command", "command": legacy}]}]}}) + "\n", encoding="utf-8")
        assert main([str(sf16), "--fragment", str(cw)]) == 0
        assert read_entries(sf16, "SessionStart") == [("startup|resume|clear", [disp("SessionStart")])]
        sf16b = root / "o" / "settings.json"
        sf16b.parent.mkdir()
        sf16b.write_text(json.dumps({"hooks": {"SessionStart": [
            {"matcher": "startup", "hooks": [{"type": "command", "command": "node other.js"},
                                             {"type": "command", "command": legacy}]}]}}) + "\n", encoding="utf-8")
        assert main([str(sf16b), "--fragment", str(cw)]) == 0
        assert read_entries(sf16b, "SessionStart") == [("startup|resume|clear", [disp("SessionStart")]),
                                                       ("startup", ["node other.js"])], read_settings(sf16b)
    else:
        print("settings-merge selftest: SKIP arms 15-16 (the four SessionStart fragments) — "
              + ", ".join(n for n, f in zip(("card", "replay", "check-wiring", "procmon-session"), four) if not f)
              + " not installed beside this script")

    # 17) EVERY tracked fragment, rendered together and read back through check-wiring's OWN `matchers_of`
    #     (the function's real bytes, lifted from the checker beside this script and run under bash with its
    #     settings resolver stubbed to the scratch file, the pack table beside it), must return the
    #     fragment's matcher. This reds when a marker is dash-leading and the checker's grep reads it as an
    #     option, or when a marker is not a substring under the checker's whitespace-stripped view.
    bash = scan_bash()[0] or None  # the bash sharing THIS filesystem, never the bare name (WSL's launcher)
    cwsh = here / "check-wiring.sh"
    try:
        # `encoding="utf-8"` EXPLICITLY: the machine locale is cp125x on the Windows nodes, UTF-8 in CI.
        frags = subprocess.run(["git", "ls-files", "*.fragment.json"], capture_output=True,
                               text=True, encoding="utf-8", check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        frags = None
    if frags is not None and cwsh.is_file() and bash:
        # A ZERO-FRAGMENT LISTING beside a shipped fragment is a broken selector, not a tidy tree.
        assert frags or not cw, "git lists no *.fragment.json while one ships beside this script"
        m = re.search(r"^matchers_of\(\) \{.*?^\}", cwsh.read_text(encoding="utf-8"), re.S | re.M)
        assert m, "check-wiring.sh no longer defines matchers_of() in the shape this arm lifts"
        # A FILE, not `bash -c`: on Windows the MSYS layer re-parses a multi-line argv into one line.
        lifted = root / "matchers_of.sh"
        # TOOL-dWellOiledMachine-993 S2: the view reads the table through `resolve_pack_table`, stubbed to the
        # answer of this selftest's swapped resolver, so the arm reads the table each fixture rendered.
        lifted.write_text('settings_json() { printf "%s\\n" "$SJ"; }\n'
                          + 'resolve_pack_table() { printf "%s\\n" "$PT"; }\n' + m.group(0)
                          + '\nmatchers_of "$1"\n', encoding="utf-8", newline="\n")
        loaded = [(load_fragment(Path(f)), f) for f in frags]
        sf = root / "p" / "settings.json"
        assert run(str(sf), [(fr, f, resolve_hook_path(fr["hook_path"], f)) for fr, f in loaded], False) == 0
        t17 = read_table(sf)
        assert sorted(r["name"] for rs in t17["events"].values() for r in rs) == sorted(fr["name"] for fr, _f in loaded), t17
        for ev in t17["events"]:
            assert [h["command"] for g in read_settings(sf)["hooks"][ev] for h in g["hooks"]] == [disp(ev)], ev
        for fr, f in loaded:
            # Forward-slashed: a backslashed Windows path handed to MSYS bash loses its separators.
            got = subprocess.run([bash, lifted.as_posix(), fr["marker"]], capture_output=True,
                                 text=True, encoding="utf-8",
                                 env=dict(os.environ, SJ=sf.as_posix(), PT=resolve_pack_table(str(sf)).as_posix()))
            assert got.returncode == 0, f"{f}: matchers_of exited {got.returncode}: {got.stderr}"
            assert fr["matcher"] in got.stdout.split("\n"), \
                f"{f}: matchers_of({fr['marker']!r}) returned {got.stdout!r}, not {fr['matcher']!r}"
    else:
        print("settings-merge selftest: SKIP arm 17 (matchers_of over every tracked fragment) — "
              + ("git is not available" if frags is None
                 else "no check-wiring.sh beside this script" if not cwsh.is_file()
                 else "no bash on PATH shares this filesystem"))


def check_fragment_arms(root, cap, capf, recall, resolve_sibling) -> None:
    """The selftest's fragment arms, which render nothing and so run in every install."""
    # 9) a fragment with no marker is REFUSED, not defaulted; the two OPTIONAL keys are refused when
    #    malformed (an interpreter outside the pair is a program name in a command Claude Code runs, an arg
    #    outside the closed class renders unquoted); and each pack field outside its set refuses (S1).
    whole = dict({"name": "x", "event": "E", "matcher": "M", "marker": "m", "hook_path": "h"},
                 **{k: capf[k] for k in _PACK_FIELDS})
    for broken in ({"name": "x", "event": "E", "matcher": "M", "hook_path": "h"},
                   dict(whole, marker=" "),
                   dict(whole, interpreter="perl"), dict(whole, interpreter=""),
                   dict(whole, args="--x"), dict(whole, args=["a b"]), dict(whole, args=["x;id"]),
                   dict(whole, args=['--x"']), dict(whole, args=[1]),
                   {k: v for k, v in whole.items() if k != "owner"}, dict(whole, owner="two words"),
                   dict(whole, **{"class": "maybe"}), dict(whole, failure="sometimes"),
                   dict(whole, **{"budget-ms": 0}), dict(whole, **{"budget-ms": True}),
                   dict(whole, **{"budget-ms": "30000"}), dict(whole, key="Not A Key"), dict(whole, key="runtime"),
                   dict(whole, witness={"record": "r"}), dict(whole, witness={"record": "r", "reader": "a\nb"}),
                   ["not", "an", "object"]):
        bf = root / "frag.json"
        bf.write_text(json.dumps(broken), encoding="utf-8")
        try:
            load_fragment(bf)
            raise AssertionError(f"accepted a bad fragment: {broken}")
        except ValueError:
            pass
    bf.write_text(json.dumps(dict(whole, witness={"record": "r", "reader": "x.py"})), encoding="utf-8")
    assert load_fragment(bf)["witness"] == {"record": "r", "reader": "x.py"}
    bf.write_text(json.dumps({k: v for k, v in whole.items() if k not in _PACK_FIELDS}), encoding="utf-8")
    assert load_fragment(bf, pack=False)["marker"] == "m", "--resolve-fragment reads without the pack fields"

    # 9b) TOOL-dWellOiledMachine-31 S1, S2: a refuse pack's `refusal`, each declaration that breaks it refused
    #     naming the file and the field; a sound one loads, prints one `refusal.<rule>=` line per rule, and its
    #     row carries it right after `key`.
    #     TOOL-dWellOiledMachine-49 S7: a self row without `remedy-call`, a call on another actor's row and a call
    #     of any other shape are refused naming `remedy-call`.
    call = {"tool": "Write", "input": {"file_path": "scratch/x"}}
    decl = [{"rule": "scratch-root", "remedy": "write under the scratchpad", "actor": "self", "remedy-call": call},
            {"rule": "run-lease", "remedy": "park the question", "actor": "build:dX"}]
    refusing = dict(whole, **{"class": "refuse"}, refusal=decl)
    bare = {k: v for k, v in decl[0].items() if k != "remedy-call"}
    for field, broken in (("remedy-call", dict(refusing, refusal=[bare])),
                          ("remedy-call", dict(refusing, refusal=[decl[0], dict(decl[1], **{"remedy-call": call})])),
                          ("remedy-call", dict(refusing, refusal=[dict(decl[0], **{"remedy-call": {"tool": "Write"}})])),
                          ("remedy-call", dict(refusing, refusal=[dict(decl[0], **{"remedy-call": "never"})])),
                          ("refusal", {k: v for k, v in refusing.items() if k != "refusal"}),
                          ("refusal", dict(refusing, refusal=[])),
                          ("actor", dict(refusing, refusal=[dict(decl[0], actor="boss")])),
                          ("actor", dict(refusing, refusal=[dict(decl[0], actor="build:")])),
                          ("remedy", dict(refusing, refusal=[dict(decl[0], remedy="a\nb")])),
                          ("remedy", dict(refusing, refusal=[dict(decl[0], remedy="x" * 201)])),
                          ("rule", dict(refusing, refusal=[decl[0], decl[0]])),
                          ("rule", dict(refusing, refusal=[dict(decl[0], rule="Bad")])),
                          ("refusal", dict(refusing, refusal=[{"rule": "x", "remedy": "y"}])),
                          ("refusal", dict(refusing, **{"class": "warn"}))):
        bf.write_text(json.dumps(broken), encoding="utf-8")
        try:
            load_fragment(bf)
            raise AssertionError(f"accepted a bad refusal declaration: {broken}")
        except ValueError as e:
            assert str(bf) in str(e) and f"field {field}" in str(e), e
    bf.write_text(json.dumps(refusing), encoding="utf-8")
    got9 = load_fragment(bf)
    assert got9["refusal"] == decl
    bf.write_text(json.dumps(dict(refusing, refusal=[dict(bare, **{"remedy-call": "none"}),
                                                     dict(decl[1], **{"remedy-call": "none"})])), encoding="utf-8")
    assert [d["remedy-call"] for d in load_fragment(bf)["refusal"]] == ["none", "none"]
    assert [ln for ln in render_pack_fields(got9).splitlines() if ln.startswith("refusal.")] == [
        "refusal.scratch-root=self · write under the scratchpad", "refusal.run-lease=build:dX · park the question"]
    row9 = list(build_pack_row(got9, "k/h.js"))
    assert row9[row9.index("key") + 1] == "refusal", row9

    # 9b2) TOOL-aSparedStart-1 S2, S3: a malformed `needs-env` is refused naming the file and the field; a sound
    #      one loads, prints one line, and its row carries it between `witness` and `fragment`. Absent, no key.
    for bad_env in ("gov_act", "1ACT", "", 7, "GOV ACT", "GOV_ACT\n"):
        bf.write_text(json.dumps(dict(whole, **{"needs-env": bad_env})), encoding="utf-8")
        try:
            load_fragment(bf)
        except ValueError as e:
            assert str(bf) in str(e) and "field needs-env" in str(e), e
        else:
            raise AssertionError(f"accepted a bad needs-env: {bad_env!r}")
    bf.write_text(json.dumps(dict(whole, witness={"record": "r", "reader": "x.py"}, **{"needs-env": "GOV_ACT"})),
                  encoding="utf-8")
    env9 = load_fragment(bf)
    assert "needs-env=GOV_ACT" in render_pack_fields(env9).splitlines(), render_pack_fields(env9)
    row_env = build_pack_row(env9, "k/h.js", str(bf))
    assert list(row_env)[-3:] == ["witness", "needs-env", "fragment"] and row_env["needs-env"] == "GOV_ACT", row_env
    assert "needs-env" not in row9 and "needs-env=" not in render_pack_fields(got9), row9

    # 9c) §8 F5: REFUSAL_ACTORS is the roles kit's `[return.refusal]` actors, both ways; a planted schema one
    #     actor longer differs, so the parity is a comparison that can fail.
    schema = resolve_sibling("roles", "role-schema.toml")
    if schema is not None:
        assert read_refusal_actors(schema) == REFUSAL_ACTORS, (read_refusal_actors(schema), REFUSAL_ACTORS)
    planted = root / "role-schema.toml"
    planted.write_text("[return.refusal]\nactors = [%s]\n" % ", ".join(
        json.dumps(a) for a in REFUSAL_ACTORS + ("reviewer",)), encoding="utf-8")
    assert read_refusal_actors(planted) != REFUSAL_ACTORS and len(read_refusal_actors(planted)) == len(REFUSAL_ACTORS) + 1
    assert main([str(root / "s8.json"), "--fragment", str(root / "nope.json")]) == 2

    # 9d) TOOL-dWellOiledMachine-82 AC4: `--resolve-legacy` prints the fragment's name over a settings file
    #     holding its OWN pre-dispatcher entry, and nothing over one holding only a dispatcher entry under the
    #     same event, nor over an absent file; each exits 0. An unreadable settings file exits 2.
    sg = root / "stop-guard.fragment.json"
    sg.write_text(json.dumps(dict({"name": "stop-guard", "event": "Stop", "matcher": "*", "marker": "stop-guard.js",
                                   "hook_path": "k/u/stop-guard.js"},
                                  **{k: capf[k] for k in _PACK_FIELDS})), encoding="utf-8")

    def write_stop_entry(name: str, command: str) -> Path:
        sf = root / name
        sf.write_text(json.dumps({"hooks": {"Stop": [{"matcher": "*", "hooks": [
            {"type": "command", "command": command}]}]}}), encoding="utf-8")
        return sf

    for sf, want in ((write_stop_entry("legacy.json", render_command("k/u/stop-guard.js")), "stop-guard"),
                     (write_stop_entry("dispatch.json", 'node "${CLAUDE_PROJECT_DIR}/k/rt/dispatch.js" Stop'), ""),
                     (root / "absent.json", "")):
        got = subprocess.run([sys.executable, str(Path(__file__).resolve()), str(sf), "--resolve-legacy", str(sg)],
                             capture_output=True, text=True, encoding="utf-8", cwd=root)
        assert got.returncode == 0 and got.stdout.strip() == want, (sf.name, got.returncode, got.stdout, got.stderr)
    (root / "broken.json").write_text("{", encoding="utf-8")
    assert main([str(root / "broken.json"), "--resolve-legacy", str(sg)]) == 2

    # 12) TOOL-dBoundRoles-25 S6: with no --fragment the render wires the roles kit's spawn-guard.fragment.json,
    #     read from its file. Beside a roles kit the default resolves and declares the pinned schema; in a
    #     settings-merge-only install no roles kit resolves, so a no-fragment run exits 2 and writes nothing.
    sf12 = root / "s12.json"
    try:
        shipped12 = resolve_default_fragment()
    except ValueError:
        shipped12 = None
    if shipped12 is not None:
        got12 = load_fragment(shipped12)
        assert {k: got12[k] for k in _FRAGMENT_KEYS} == dict(cap, hook_path="{here}/spawn-guard.js"), got12
        assert (got12["interpreter"], got12["args"]) == ("node", [])
    else:
        assert main([str(sf12)]) == 2 and not sf12.exists(), "a no-fragment run with no roles kit wired something"
        assert main([str(sf12), "--check"]) == 2 and not sf12.exists()

    # 10) the SHIPPED recall fragment parses and declares the schema check-wiring joins on. Skipped, not
    #     failed, in a project that did not adopt memory-recall.
    shipped = resolve_sibling("memory-recall", "recall-opened.fragment.json")
    if shipped is not None and shipped.is_file():
        got = load_fragment(shipped)
        assert {k: got[k] for k in _FRAGMENT_KEYS} == dict(recall, hook_path="{here}/recall-opened.js"), \
            f"shipped fragment drifted from the pinned schema: {got}"
        assert (got["interpreter"], got["args"]) == ("node", [])

    # 13) the command render: a bash fragment's arguments land as UNQUOTED tokens after the quoted path, and
    #     `{here}` never resolves with no fragment file to resolve it against.
    assert render_command("k/x.sh", "bash", ["--card", "--write"]) == 'bash "${CLAUDE_PROJECT_DIR}/k/x.sh" --card --write'
    assert render_command("k/x.js") == 'node "${CLAUDE_PROJECT_DIR}/k/x.js"'
    try:
        resolve_hook_path("{here}/x.sh")
        raise AssertionError("{here} resolved with no fragment file to resolve it against")
    except ValueError:
        pass
    # 13b) TOOL-aRepatriatedFork-36: an `adopter-owned` receipt row carrying the source of gov's engine row at
    #      the resolved path moves the hook to the target's own copy; the owned row alone joins to nothing.
    _cwd13 = Path.cwd()
    try:
        __import__("os").chdir(root)
        (root / ".governance").mkdir()
        (root / "k").mkdir()
        frag13 = root / "k" / "f.fragment.json"
        frag13.write_text("{}\n", encoding="utf-8")
        rows13 = [{"path": "k/h.js", "role": "engine", "source": "g/k/h.js"},
                  {"path": ".claude/hooks/h.js", "role": "adopter-owned", "source": "g/k/h.js"}]
        rcpt13 = root / ".governance" / "install.json"
        rcpt13.write_text(json.dumps({"files": rows13}) + "\n", encoding="utf-8")
        assert resolve_hook_path("{here}/h.js", str(frag13)) == ".claude/hooks/h.js"
        rcpt13.write_text(json.dumps({"files": rows13[1:]}) + "\n", encoding="utf-8")
        assert resolve_hook_path("{here}/h.js", str(frag13)) == "k/h.js"
        # 13c) every receipt spelling the retired awk reader split from this one, as RAW TEXT so the escapes
        #      reach the parser undecoded. A decoded path passing govkit's [[own]] grade resolves; every other
        #      owned row REFUSES, and so does an ambiguous join or an owned file named unlike the hook (S4).
        eng = '{"path": "k/h.js", "role": "engine", "source": "g/k/h.js"}'

        def build_owned_row(p: str, role: str = "adopter-owned") -> str:
            return '{"path": "%s", "role": "%s", "source": "g/k/h.js"}' % (p, role)
        accepted = {
            "compact one-line JSON": '{"files":[%s,%s]}' % (eng, build_owned_row(".claude/hooks/h.js")),
            "a \\u escape in the role": '{"files": [%s, %s]}' % (eng, build_owned_row(".claude/hooks/h.js", "\\u0061dopter-owned")),
            "a duplicated identical owned row": '{"files": [%s, %s, %s]}' % (eng, build_owned_row(".claude/hooks/h.js"), build_owned_row(".claude/hooks/h.js")),
        }
        refused = {
            "backslashes": build_owned_row("..\\\\..\\\\other\\\\h.js"),
            "a \\u escape to a non-ASCII name": build_owned_row(".claude/caf\\u00e9/h.js"),
            "an embedded quote": build_owned_row('.claude/h\\"x/h.js'),
            "a climbing path": build_owned_row("../other/h.js"),
            "a non-canonical path": build_owned_row(".claude/../hooks/h.js"),
            "an absolute path": build_owned_row("/abs/h.js"),
            "a drive letter": build_owned_row("C:/abs/h.js"),
            "a command substitution": build_owned_row("h/$(touch PWNED)/h.js"),
            "an owned file named differently from the hook": build_owned_row(".claude/hooks/my-h.js"),
        }
        for why, text in accepted.items():
            rcpt13.write_text(text + "\n", encoding="utf-8")
            assert resolve_hook_path("{here}/h.js", str(frag13)) == ".claude/hooks/h.js", why
        for why, row in refused.items():
            rcpt13.write_text('{"files": [%s, %s]}\n' % (eng, row), encoding="utf-8")
            try:
                got13 = resolve_hook_path("{here}/h.js", str(frag13))
                raise AssertionError(f"{why}: resolved to {got13!r} instead of refusing")
            except ValueError:
                pass
        rcpt13.write_text('{"files": [%s, %s, %s]}\n' % (eng, build_owned_row(".claude/hooks/h.js"),
                                                          build_owned_row("x/h.js")), encoding="utf-8")
        try:
            resolve_hook_path("{here}/h.js", str(frag13))
            raise AssertionError("two owned paths for one source resolved instead of refusing")
        except ValueError:
            pass
        # ...and the refusal reaches the render: the run exits 2 and writes nothing. Both files EXIST, so the
        # refusal is the only reason the run can exit 2 here.
        (root / "mine").mkdir()
        (root / "mine" / "my-h.js").write_text("//\n", encoding="utf-8")
        (root / "k" / "h.js").write_text("//\n", encoding="utf-8")
        frag13.write_text(json.dumps(dict({"name": "h", "event": "PostToolUse", "matcher": "Read",
                                           "marker": "h.js", "hook_path": "{here}/h.js"},
                                          **{k: capf[k] for k in _PACK_FIELDS})) + "\n", encoding="utf-8")
        rcpt13.write_text('{"files": [%s, %s]}\n' % (eng, build_owned_row("mine/my-h.js")), encoding="utf-8")
        sf13c = root / "s13c.json"
        assert main([str(sf13c), "--fragment", str(frag13)]) == 2 and not sf13c.exists()
        assert main(["--resolve-hook", "k/h.js"]) == 2
        # 17c) S3: the `[[foreign-hook]]` rows, each event, script, owner and why; a row lacking one refuses.
        (root / ".governance" / "deploy.toml").write_text(
            '[[foreign-hook]]\nevent = "PostToolUse"\nscript = "k/regen.js"\nowner = "TOOL-x-1"\nwhy = "a reason"\n',
            encoding="utf-8")
        assert [(r["event"], r["script"], r["owner"]) for r in read_foreign_rows(root)] == [("PostToolUse", "k/regen.js", "TOOL-x-1")]
        (root / ".governance" / "deploy.toml").write_text(
            '[[foreign-hook]]\nevent = "PostToolUse"\nscript = "k/regen.js"\nwhy = "no owner"\n', encoding="utf-8")
        try:
            read_foreign_rows(root)
            raise AssertionError("a [[foreign-hook]] row with no owner was read")
        except ValueError:
            pass
    finally:
        __import__("os").chdir(_cwd13)

    # 14b) the fragments shipped BEFORE the optional keys render the pre-1.4 shape: the interpreter default,
    #      the path, and nothing after.
    for older in (resolve_sibling("hooks", "scratch-guard.fragment.json"),
                  resolve_sibling("process-monitor", "procmon-hook.fragment.json"), shipped):
        if older is not None and older.is_file():
            fr = load_fragment(older)
            rp = resolve_hook_path(fr["hook_path"], str(older))
            assert render_command(rp, fr["interpreter"], fr["args"]) == f'node "${{CLAUDE_PROJECT_DIR}}/{rp}"', older

    # 17b) A FRAGMENT'S `purpose` (TOOL-dWellOiledMachine-22 AC4): a 121-byte string, an empty pending id and a
    #      number each refuse naming the file; a 120-byte string and a pending object load, and neither
    #      reaches the loaded fragment.
    for i, (purpose, ok) in enumerate((("x" * 121, False), ({"pending": ""}, False), (7, False),
                                       ("x" * 120, True), ({"pending": "TOOL-x-1"}, True))):
        pf = root / f"purpose-{i}.fragment.json"
        pf.write_text(json.dumps(dict(capf, purpose=purpose)), encoding="utf-8")
        try:
            got = load_fragment(pf)
        except ValueError as e:
            assert not ok and str(pf) in str(e), f"purpose {purpose!r}: {e}"
        else:
            assert ok and "purpose" not in got, f"purpose {purpose!r} loaded as {got!r}"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Idempotently wire hook fragments as packs behind the dispatcher in .claude/settings.json")
    p.add_argument("settings_file", nargs="?", default=".claude/settings.json")
    p.add_argument("--fragment", action="append", default=None)
    p.add_argument("--hook-path", default=None)
    p.add_argument("--check", action="store_true")
    p.add_argument("--unwire", action="store_true")
    p.add_argument("--resolve-fragment", default=None, metavar="F")
    p.add_argument("--resolve-pack", default=None, metavar="F")
    p.add_argument("--resolve-legacy", default=None, metavar="F")
    p.add_argument("--resolve-foreign", action="store_true")
    p.add_argument("--resolve-hook", default=None, metavar="P")
    p.add_argument("--resolve-target", dest="guards", action="store_const", const="resolve")
    p.add_argument("--install-guards", dest="guards", action="store_const", const="install")
    p.add_argument("--check-guards", dest="guards", action="store_const", const="check")
    p.add_argument("--selftest", action="store_true")
    a = p.parse_args(argv)
    if a.selftest:
        return _selftest()
    if a.unwire and (a.check or not a.fragment):
        print("settings-merge: --unwire takes --fragment and not --check; it removes those fragments' "
              "packs, and the default fragment is never removed by name", file=sys.stderr)
        return 2
    if a.hook_path and a.fragment and len(a.fragment) > 1:
        print("settings-merge: --hook-path overrides ONE fragment's hook_path; it was given with "
              f"{len(a.fragment)} fragments", file=sys.stderr)
        return 2
    try:
        if a.guards:
            return run_guard_verb(a.guards)
        if a.resolve_hook:
            # The owned-hook join's ONE reader, printed for check-wiring.sh (the round-1 fold, S3).
            print(resolve_owned_hook(a.resolve_hook))
            return 0
        if a.resolve_fragment:
            # A PRINT VERB, nothing else: the value the render would write, so a checker can read the
            # decision instead of re-deriving it beside this file. Twinned on check-wiring.sh.
            frag = load_fragment(Path(a.resolve_fragment), pack=False)
            print(resolve_hook_path(frag["hook_path"], a.resolve_fragment))
            return 0
        if a.resolve_pack:
            # TOOL-dWellOiledMachine-10 S1: the one parser that grades a pack, printed for check-wiring.sh.
            print(render_pack_fields(load_fragment(Path(a.resolve_pack))))
            return 0
        if a.resolve_legacy:
            # TOOL-dWellOiledMachine-82 S3: does the settings file hold F's OWN entry, the shape before the
            # dispatcher? `run` takes it out, so only a read before the merge sees it; `check_ours` is the join.
            frag = load_fragment(Path(a.resolve_legacy), pack=False)
            hp = resolve_hook_path(frag["hook_path"], a.resolve_legacy)
            hooks = _load(Path(a.settings_file)).get("hooks")
            groups = hooks.get(frag["event"]) if isinstance(hooks, dict) else None
            if any(isinstance(h, dict) and check_ours(h.get("command", ""), frag["marker"], hp)
                   for g in (groups if isinstance(groups, list) else ())
                   if isinstance(g, dict) and isinstance(g.get("hooks"), list) for h in g["hooks"]):
                print(frag["name"])
            return 0
        if a.resolve_foreign:
            # TOOL-dWellOiledMachine-10 S3: `<event> <script> <owner>` per declared foreign hook.
            for r in read_foreign_rows(Path.cwd()):
                print(f"{r['event']} {r['script']} {r['owner']}")
            return 0
        if not a.fragment:
            # TOOL-dBoundRoles-25 S6: no --fragment wires the roles kit's spawn guard, read from its file.
            a.fragment = [str(resolve_default_fragment())]
        frags = []
        for ff in a.fragment:
            frag = load_fragment(Path(ff))
            # RESOLVED ONCE, HERE, before anything reads it: the existence refusal below and the render
            # must agree on which file they are talking about.
            frags.append((frag, ff, resolve_hook_path(a.hook_path or frag["hook_path"], ff)))
    except ValueError as e:
        print(f"settings-merge: {e}", file=sys.stderr)
        return 2
    # Refuse to wire a script that is not there: the dispatcher would run `<interpreter> <missing>` on
    # every matching call, a failed pack. Resolved from the cwd, which the runbook fixes at the target
    # repo root. --check is exempt — it writes nothing — and so is --unwire: a rollback removes the
    # hook file before it unwires the pack.
    for frag, _ff, hook_path in frags:
        if not a.check and not a.unwire and not Path(hook_path).exists():
            print(f"settings-merge: refusing to wire {frag['name']} — {hook_path} does not exist "
                  f"(from {Path.cwd()}). Copy the hook there first (or pass --hook-path); wiring a "
                  f"missing script fails every matching call's pack.", file=sys.stderr)
            return 2
    return run(a.settings_file, frags, a.check, a.unwire)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
