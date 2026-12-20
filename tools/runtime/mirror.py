#!/usr/bin/env python3
"""mirror.py — the memory-mirror point's relay, reads and census (TOOL-dWellOiledMachine-44).

`memory.mirror` names an `[[adapter]]` row at `point.memory-mirrors` in `points.toml` beside this file, or
`none`, its default. It is read by `policy.py get` as a bounded subprocess (`secret_scan.read_policy_value`);
a refusal reads as `none`, the why carried. The adapter is the row's `run` argv, a leading `python` swapped for
this interpreter and a bare file resolved beside the registry; it reads one JSON request per line and writes
one JSON answer per line (`mirror_standin.py` documents the five verbs), bounded at MIRROR_BOUND_SECONDS.

    python mirror.py relay      every feed event after `<git-common-dir>/gov/mirror.seq`'s, with its payload,
                                put to the mirror; under `none` the relay file is removed and nothing is sent
    python mirror.py get <ref-prefix>    held refs/gov/* events this clone lacks: `\\x01<ref>\\t<commit>` then
                                its message, the shape `git log --format=%x01%S%x09%H%n%B` prints
    python mirror.py scan <path-prefix>  held record events this clone lacks, one JSON object per line
    python mirror.py rebuild    `reset`, then every feed event from seq 1 through the relay's payload and scan
    python mirror.py check      the store's `dump` against the feed less what the scan withholds; exit 1 naming
                                each `missing` or `extra` pair or path
    python mirror.py --check-readers     the census (S8); exit 1 naming each read outside MIRROR_READERS
    python mirror.py --fixture [--plant <case>]   the acceptance plants, a bare remote and two clones under %TEMP%

Exit 3 from get, scan, rebuild and check: the mirror is absent, `mirror absent (<why>)` on stdout.

THE RELAY (S4): the relay file `<git-common-dir>/gov/mirror.relay` holds this command's argv, one argument per
line, and the `gov_feed_sh` block's two appenders start it detached after each append while it exists (S5),
so a ref write and a landing's records reach the mirror without waiting for the node tick, which runs the
relay once more as the catch-up. One relay runs per node under `mirror.lock`; a relay finding it held waits at
most MIRROR_LOCK_WAIT seconds, then exits 0, the holder or the tick sending what it would have. Each event's
payload is `message` (`git log -1 --format=%B`) for a refs/gov/* event, `path` and `bytes` (base64) for a
record event, and it passes `scan_payload` under `mirror` first: a payload naming a class is withheld,
printing `mirror — withheld · <key> · token-shape`. `mirror.seq` moves past an event once sent or withheld.

THE READS (S6): `read_mirrored` answers only the events whose commit this clone lacks, so a mirror never
overrides what the node holds; the four readers, MIRROR_READERS, run `get` or `scan` as a subprocess and
print ` · mirror absent (<why>)` on stderr where it answers nothing. No verdict reads it: the census reds a
`read_mirrored` call outside this file and a `get` or `scan` run outside MIRROR_READERS.

WHAT THIS DOES NOT CHECK: a read spelled through a variable naming this file, which the census's line match
cannot see; `check`'s `extra` on a store another node also feeds names that node's events; an event lost
between the feed append and a relay that crashed before the tick runs again.
"""
from __future__ import annotations

import base64
import json
import os
import pathlib
import random
import re
import shutil
import string
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import points  # noqa: E402  the registry reader
import hosts  # noqa: E402  the kit's one bash rule
from bindings import FX_REMOTE, remove_tree  # noqa: E402  the fixtures' remote, and the tree removal
from launch import resolve_kit_dir  # noqa: E402  the kit's inline sibling resolver
from lifecycle import Refused, read_memory_root, resolve_kickoff_engine  # noqa: E402
from secret_scan import read_policy_value, scan_payload  # noqa: E402  the policy read and the mirror population

SAY = "mirror"
POINT = "point.memory-mirrors"
#: Seconds a read or a send waits on the adapter before it answers from git alone (PINNED 2026-12-16).
MIRROR_BOUND_SECONDS = 5
#: Seconds a relay waits on another relay's `mirror.lock` (PINNED 2026-12-16).
MIRROR_LOCK_WAIT = 5
MIRROR_LOCK_STALE = 300   # seconds after which a relay lock is a crashed relay's and is broken
PUT_BATCH = 50   # puts per adapter call, each call under MIRROR_BOUND_SECONDS
#: The four readers' files (S6): record show and record find, the mail notice, the card's pointers.
MIRROR_READERS = ("record_find.py", "unattended.sh", "manifest-check.sh")
#: The verdict reads the fixture runs with the mirror on and off (S8): kit home, anchor, arguments.
MIRROR_VERDICTS = (("runtime", "next.py", ("{slug}",)), ("unattended", "unattended.sh", ("--plan", "{slug}")),
                   ("unattended", "unattended.sh", ("--status", "{slug}")), ("unattended", "unattended.sh", ("--claims",)))
READ_RE = re.compile(r"mirror\.py\W+(get|scan)\b")
CODE_SUFFIXES = (".py", ".sh", ".js")
ZERO = "0" * 40
GIT_BOUND = 120


class MirrorAbsent(Exception):
    """The mirror answers nothing: `none`, a refused read, an adapter that cannot start, fails or is slow."""


def run_git(repo, *args, data=None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=str(repo), input=data, capture_output=True, timeout=GIT_BOUND)


def read_git_text(repo, *args) -> str:
    p = run_git(repo, *args)
    return p.stdout.decode("utf-8", "replace") if p.returncode == 0 else ""


def resolve_repo(start=".") -> pathlib.Path:
    top = read_git_text(start, "rev-parse", "--show-toplevel").strip()
    if not top:
        raise MirrorAbsent("no git repository here")
    return pathlib.Path(top)


def resolve_gov_dir(repo) -> pathlib.Path:
    """`<git-common-dir>/gov`, made where absent."""
    common = read_git_text(repo, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
    if not common:
        raise MirrorAbsent("no git common dir resolves here")
    d = pathlib.Path(common) / "gov"
    d.mkdir(parents=True, exist_ok=True)
    return d


def read_mirror_name() -> str:
    """The adapter `memory.mirror` names in the repository at the cwd; MirrorAbsent under `none` or a refusal."""
    value, why = read_policy_value("memory.mirror")
    if value is None:
        raise MirrorAbsent(f"memory.mirror not read: {why}")
    if value == "none":
        raise MirrorAbsent("memory.mirror is none")
    return value


def read_adapter_argv(name) -> list:
    """The `run` argv of the row `name` at POINT, `python` swapped for this interpreter and a bare file found
    beside the registry, since a bare `python` can be the MS-Store stub."""
    try:
        _points, adapters = points.read_points()
    except (OSError, ValueError) as exc:
        raise MirrorAbsent(f"the point registry does not read: {exc}") from None
    row = next((a for a in adapters if a.get("point") == POINT and a.get("name") == name), None)
    run = row.get("run") if row else None
    if not (isinstance(run, list) and run and all(isinstance(x, str) for x in run)):
        raise MirrorAbsent(f"no [[adapter]] row {name} at {POINT} carries a run argv")
    argv = [sys.executable if run[0] == "python" else run[0]]
    for arg in run[1:]:
        beside = HERE / arg
        argv.append(str(beside) if "/" not in arg and "\\" not in arg and beside.is_file() else arg)
    return argv


def run_adapter(argv, requests) -> list:
    """One answer per request; MirrorAbsent where the adapter cannot start, exits non-zero, outlasts
    MIRROR_BOUND_SECONDS or answers a request not ok."""
    data = "".join(json.dumps(r, sort_keys=True) + "\n" for r in requests).encode("utf-8")
    try:
        p = subprocess.run(argv, input=data, capture_output=True, timeout=MIRROR_BOUND_SECONDS)
    except subprocess.TimeoutExpired:
        raise MirrorAbsent(f"the adapter outlasted {MIRROR_BOUND_SECONDS}s") from None
    except OSError as exc:
        raise MirrorAbsent(f"the adapter did not start: {exc}") from None
    if p.returncode != 0:
        err = p.stderr.decode("utf-8", "replace").strip().splitlines()
        raise MirrorAbsent(f"the adapter exited {p.returncode}{': ' + err[-1] if err else ''}")
    try:
        answers = [json.loads(ln) for ln in p.stdout.decode("utf-8", "replace").splitlines() if ln.strip()]
    except ValueError:
        raise MirrorAbsent("the adapter answered a line that is no JSON") from None
    if len(answers) != len(requests):
        raise MirrorAbsent(f"the adapter answered {len(answers)} of {len(requests)} request(s)")
    bad = next((a for a in answers if not (isinstance(a, dict) and a.get("ok"))), None)
    if bad is not None:
        raise MirrorAbsent(f"the adapter refused: {bad.get('why') if isinstance(bad, dict) else bad}")
    return answers


def read_adapter() -> list:
    return read_adapter_argv(read_mirror_name())


def check_commits_held(repo, commits) -> set:
    """The commits of `commits` this clone holds."""
    want = sorted(set(commits))
    if not want:
        return set()
    p = run_git(repo, "cat-file", "--batch-check", data="".join(c + "\n" for c in want).encode())
    return {c for c, ln in zip(want, p.stdout.decode("utf-8", "replace").splitlines()) if not ln.endswith("missing")}


def read_mirrored(kind, key, repo) -> list:
    """S6: the held events `get` (kind) under the ref prefix `key`, or `scan` under the path prefix, whose
    commit this clone lacks; MirrorAbsent where the mirror answers nothing. Called only inside this file."""
    events = run_adapter(read_adapter(), [{"verb": kind, "prefix": key}])[0].get("events") or []
    events = [e for e in events if isinstance(e, dict) and e.get("commit") and e["commit"] != ZERO
              and not (kind == "scan" and e.get("path") in (None, "-"))]
    held = check_commits_held(repo, [e["commit"] for e in events])
    return [e for e in events if e["commit"] not in held]


# ---- the feed and the payload -----------------------------------------------------------------------------
def resolve_driver() -> pathlib.Path:
    return resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"


def read_feed(repo, start) -> list:
    """Every feed event at or after seq `start`, through the driver's `--feed print --from`."""
    try:
        drv = resolve_driver()
        bash = hosts.resolve_bash(str(drv))
    except LookupError as exc:
        raise MirrorAbsent(f"no bash or no unattended driver to read the feed: {exc}") from None
    p = subprocess.run([bash, str(drv), "--feed", "print", "--from", str(start)], cwd=str(repo),
                       capture_output=True, timeout=GIT_BOUND, stdin=subprocess.DEVNULL,
                       env={**os.environ, "GOV_RUNLOG": "0"})
    if p.returncode != 0:
        raise MirrorAbsent(f"--feed print exited {p.returncode}")
    out = []
    for ln in p.stdout.decode("utf-8", "replace").splitlines():
        f = ln.rstrip("\r").split("\t")
        if len(f) == 6 and f[0].isdigit():
            out.append(dict(zip(("seq", "ref", "kind", "blob", "commit", "seen"), f), seq=int(f[0])))
    return out


def derive_record_path(repo, root, ev) -> str:
    """S1's `path`: the first entry of `git ls-tree -r <commit>` under the memory root whose object is the
    event's blob; `-` for a deletion."""
    if ev["blob"] == "-":
        return "-"
    for ln in read_git_text(repo, "-c", "core.quotePath=false", "ls-tree", "-r", ev["commit"], "--", f"{root}/").splitlines():
        meta, _, path = ln.partition("\t")
        if meta.split()[-1:] == [ev["blob"]]:
            return path
    return "-"


def derive_payload(repo, root, ev) -> tuple:
    """(the put request, the payload text the scan reads, the event's key) for one feed event."""
    if ev["kind"] == "record":
        path = derive_record_path(repo, root, ev)
        raw = b"" if path == "-" else run_git(repo, "cat-file", "blob", ev["blob"]).stdout
        return ({"verb": "put", "event": ev, "path": path, "bytes": base64.b64encode(raw).decode("ascii")},
                raw.decode("utf-8", "replace"), path)
    msg = "" if ev["commit"] == ZERO else read_git_text(repo, "log", "-1", "--format=%B", ev["commit"])
    return {"verb": "put", "event": ev, "message": msg}, msg, ev["ref"]


def derive_sends(repo, events) -> tuple:
    """([(seq, request or None for withheld)], [withheld keys]) for `events`, each payload scanned first."""
    root, out, withheld = read_memory_root(repo), [], []
    for ev in events:
        req, text, key = derive_payload(repo, root, ev)
        if scan_payload("mirror", text):
            print(f"{SAY} — withheld · {key} · token-shape", flush=True)
            out.append((ev["seq"], None))
            withheld.append(key)
        else:
            out.append((ev["seq"], req))
    return out, withheld


def write_seq(gov, n) -> None:
    tmp = gov / f"mirror.seq.{os.getpid()}.tmp"
    tmp.write_text(f"{n}\n", encoding="utf-8")
    os.replace(tmp, gov / "mirror.seq")


def read_seq(gov) -> int:
    try:
        return int((gov / "mirror.seq").read_text(encoding="utf-8").strip() or 0)
    except (OSError, ValueError):
        return 0


def write_relay_lock(gov) -> bool:
    lock = gov / "mirror.lock"
    end = time.monotonic() + MIRROR_LOCK_WAIT
    while True:
        try:
            lock.mkdir()
            return True
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > MIRROR_LOCK_STALE:   # ponytail: age, not a pid probe
                    lock.rmdir()
                    continue
            except OSError:
                continue
            if time.monotonic() > end:
                return False
            time.sleep(0.1)


def write_mirror_puts(gov, argv, sends) -> int:
    """Put `sends` in batches, `mirror.seq` moved past each batch once the adapter answered it; -> the count sent."""
    sent = 0
    for i in range(0, len(sends), PUT_BATCH):
        batch = sends[i:i + PUT_BATCH]
        reqs = [r for _s, r in batch if r is not None]
        if reqs:
            run_adapter(argv, reqs)
        write_seq(gov, batch[-1][0])
        sent += len(reqs)
    return sent


def run_mirror_relay(repo, extra=()) -> int:
    """S4: the relay. `extra` follows the adapter's argv, the fixture's `--lose-every`; -> the exit."""
    gov = resolve_gov_dir(repo)
    relay = gov / "mirror.relay"
    try:
        argv = read_adapter() + list(extra)
    except MirrorAbsent as exc:
        relay.unlink(missing_ok=True)
        return 0 if "is none" in str(exc) else print_absent(exc, 0)
    line = "".join(a + "\n" for a in (sys.executable, str(pathlib.Path(__file__).resolve()), "relay"))
    if not relay.is_file() or relay.read_text(encoding="utf-8") != line:
        relay.write_text(line, encoding="utf-8", newline="\n")
    if not write_relay_lock(gov):
        return 0   # another relay holds it: it, or the next tick, sends what this one would have
    try:
        for _round in range(3):   # a relay that waited out this one's lock exited 0: send what it would have
            sends, withheld = derive_sends(repo, read_feed(repo, read_seq(gov) + 1))
            if not sends:
                break
            sent = write_mirror_puts(gov, argv, sends)
            print(f"{SAY} — relayed {sent} · withheld {len(withheld)} · seq {sends[-1][0]}", flush=True)
    except MirrorAbsent as exc:
        return print_absent(exc, 1)
    finally:
        (gov / "mirror.lock").rmdir()
    return 0


def run_rebuild(repo) -> int:
    """S7: `reset`, then every feed event from seq 1 through the relay's payload and scan."""
    gov = resolve_gov_dir(repo)
    argv = read_adapter()
    if not write_relay_lock(gov):
        raise MirrorAbsent(f"the relay lock stayed held for {MIRROR_LOCK_WAIT}s")
    try:
        run_adapter(argv, [{"verb": "reset"}])
        write_seq(gov, 0)
        sends, withheld = derive_sends(repo, read_feed(repo, 1))
        sent = write_mirror_puts(gov, argv, sends)
    finally:
        (gov / "mirror.lock").rmdir()
    print(f"{SAY} — rebuilt · sent {sent} · withheld {len(withheld)}")
    return 0


def run_check(repo) -> int:
    """S7: the store's `dump` against the feed less each withheld event; 1 on any difference."""
    dump = run_adapter(read_adapter(), [{"verb": "dump"}])[0].get("events") or []
    root, want_pairs, want_paths = read_memory_root(repo), set(), {}
    for ev in read_feed(repo, 1):
        req, text, key = derive_payload(repo, root, ev)
        if scan_payload("mirror", text):
            continue
        if ev["kind"] == "record":
            want_paths[key] = ev["blob"]
        else:
            want_pairs.add((ev["ref"], ev["commit"]))
    have_pairs = {(e.get("ref"), e.get("commit")) for e in dump if e.get("kind") != "record"}
    have_paths = {e.get("path"): e.get("blob") for e in dump if e.get("kind") == "record"}
    found = [f"missing {r} {c}" for r, c in sorted(want_pairs - have_pairs)]
    found += [f"extra {r} {c}" for r, c in sorted(have_pairs - want_pairs)]
    for path in sorted(set(want_paths) | set(have_paths)):
        if want_paths.get(path) != have_paths.get(path):
            if path in want_paths:
                found.append(f"missing {path} {want_paths[path]}")
            if path in have_paths:
                found.append(f"extra {path} {have_paths[path]}")
    for f in found:
        print(f"{SAY} — {f}")
    print(f"{SAY} — check · {len(want_pairs)} pair(s) · {len(want_paths)} path(s) · {len(found)} difference(s)")
    return 1 if found else 0


def print_absent(exc, rc) -> int:
    print(f"mirror absent ({exc})", flush=True)
    return rc


def print_mirrored(kind, key, repo) -> int:
    """The CLI's `get` and `scan`: S6's answers, in the shape each reader parses."""
    for e in read_mirrored(kind, key, repo):
        if kind == "get":
            msg = str(e.get("message") or "")
            sys.stdout.write(f"\x01{e.get('ref')}\t{e['commit']}\n{msg}{'' if msg.endswith(chr(10)) else chr(10)}")
        else:
            sys.stdout.write(json.dumps({k: e.get(k) for k in ("path", "commit", "blob", "bytes")}, sort_keys=True) + "\n")
    return 0


# ---- the census (S8) ----------------------------------------------------------------------------------------
def check_mirror_readers(root) -> int:
    """Every `read_mirrored` call outside this file and every `get` or `scan` run of it outside MIRROR_READERS,
    in `root`'s tracked code, red; -> 0, or 1 on a red or on no read at all (`unarmed`)."""
    files = [f for f in read_git_text(root, "ls-files", "-z").split("\0")
             if f.endswith(CODE_SUFFIXES) or f.startswith(".githooks/")]
    reds, reads, where = [], 0, set()
    for rel in files:
        name = rel.rsplit("/", 1)[-1]
        if name == "mirror.py":
            continue
        try:
            text = (pathlib.Path(root) / rel).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for n, ln in enumerate(text.splitlines(), 1):
            if "read_mirrored(" in ln:
                reds.append(f"{rel}:{n} · calls read_mirrored outside mirror.py")
            if READ_RE.search(ln):
                if name in MIRROR_READERS:
                    reads += 1
                    where.add(rel)
                else:
                    reds.append(f"{rel}:{n} · runs mirror.py get or scan outside {' '.join(MIRROR_READERS)}")
    for r in reds:
        print(f"{SAY} — red · {r}")
    print(f"{SAY} — {reads} mirror read(s) in {len(where)} file(s)" if reads else f"{SAY} — unarmed")
    return 1 if reds or not reads else 0


# ---- the fixture (section 6) --------------------------------------------------------------------------------
FX = "tFx"   # the fixture's build: a slug the build-folder grammar admits, which `fx` is not
FY = "tFy"   # the sending build
FX_A, FX_B = "fx-a", "fx-b"   # the two clones' sessions
#: Every key the driver NOTEs on stderr when undeclared, declared, so a verdict's output is its answer alone.
FX_CONF = ('MEMORY_ROOT=memory\nRUN_CLAIMS="on"\nUNITS_REGION_CUTOFF="2026-08-19"\nPROMPT_BRIEF_CUTOFF="2099-01-01"\n'
           'PROMPT_BRIEF_SKELETON_CUTOFF="2099-01-01"\nLANDER="echo land"\nLANDER_MODE="primary"\n'
           'BYPASS_BAN="--no-verify"\nGATE_CMD="true"\nGATE_BOUND="3600"\nGATE_WALL="21600"\nUNIT_STALL_BOUND="1800"\n'
           'TASK_STALL_BOUND="5400"\nRESUME_STALE_BOUND="5400"\nWIRING_CHECK="true"\nKEEPALIVE_CREATE="CronCreate"\n'
           'KEEPALIVE_DELETE="CronDelete"\n')
LEAKS = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_PREFIX", "GOV_REMOTE",
         "GOV_DEFAULT_BRANCH", "GOVFEED_DIR", "CLAUDE_CODE_SESSION_ID")


def run_fx(cwd, argv, session=None, node=None, timeout=180, check=False) -> subprocess.CompletedProcess:
    env = dict(os.environ, GOV_RUNLOG="0")
    if session:
        env["CLAUDE_CODE_SESSION_ID"] = session
    if node:
        env["GOV_NODE"] = node
    p = subprocess.run([str(a) for a in argv], cwd=str(cwd), capture_output=True, env=env, timeout=timeout,
                       stdin=subprocess.DEVNULL)
    p.out = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    p.err = p.stderr.decode("utf-8", "replace").replace("\r\n", "\n")
    if check and p.returncode != 0:
        raise RuntimeError(f"{' '.join(map(str, argv))} exited {p.returncode}: {(p.out + p.err).strip()[-300:]}")
    return p


def run_fx_git(cwd, *args) -> str:
    return run_fx(cwd, ["git", *args], check=True).out.strip()


def write_fx_file(path, text) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def set_fx_mirror(clone, value) -> None:
    """`memory.mirror = <value>` as the clone reads it at its landed revision, the remote's main, by a `git replace`
    of that commit with one differing in the policy file alone, so its sha, HEAD and every other byte a verdict
    reads stay put; `stand-in`, the fixture's base value, removes the replacement."""
    tip = run_fx_git(clone, "rev-parse", f"refs/remotes/{FX_REMOTE}/main")
    run_fx(clone, ["git", "replace", "-d", tip])
    if value == "stand-in":
        return
    b = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=str(clone), capture_output=True, check=True,
                       input=f'[memory]\nmirror = "{value}"\n'.encode()).stdout.decode().strip()
    idx = pathlib.Path(tempfile.mkdtemp(prefix="mi")) / "index"
    env = dict(os.environ, GIT_INDEX_FILE=str(idx))
    try:
        for argv in (["read-tree", tip], ["update-index", "--add", "--cacheinfo", f"100644,{b},.governance/policy.toml"]):
            subprocess.run(["git", *argv], cwd=str(clone), env=env, check=True, capture_output=True)
        tree = subprocess.run(["git", "write-tree"], cwd=str(clone), env=env, check=True,
                              capture_output=True).stdout.decode().strip()
    finally:
        remove_tree(idx.parent)
    who = run_fx_git(clone, "log", "-1", "--format=%an%n%ae%n%aI%n%cn%n%ce%n%cI", tip).split("\n")
    env = dict(os.environ, **dict(zip(("GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_AUTHOR_DATE", "GIT_COMMITTER_NAME",
                                       "GIT_COMMITTER_EMAIL", "GIT_COMMITTER_DATE"), who)))
    parents = [x for p in run_fx_git(clone, "log", "-1", "--format=%P", tip).split() for x in ("-p", p)]
    c = subprocess.run(["git", "commit-tree", tree, *parents, "-m", run_fx_git(clone, "log", "-1", "--format=%B", tip)],
                       cwd=str(clone), env=env, check=True, capture_output=True).stdout.decode().strip()
    run_fx_git(clone, "replace", tip, c)


def build_mirror_fixture(top) -> tuple:
    """A bare remote and clones `a` and `b`, RUN_CLAIMS on, the two builds' folders, `memory.mirror` set to
    `stand-in`, each clone's session bound to its node; -> (a, b)."""
    run_fx_git(top, "init", "-q", "--bare", "-b", "main", "r.git")
    a = top / "a"
    run_fx_git(top, "init", "-q", "-b", "main", "a")
    for k, v in (("user.email", "fx@example.invalid"), ("user.name", "fx"), ("core.autocrlf", "false")):
        run_fx_git(a, "config", k, v)
    write_fx_file(a / ".unattended.conf", FX_CONF)
    write_fx_file(a / ".governance" / "policy.toml", '[memory]\nmirror = "stand-in"\n')
    for slug in (FX, FY):
        spec = f"2026-01-01-spec-TOOL-{slug}-1.md"
        write_fx_file(a / "memory" / "builds" / slug / "README.md", (
            f"---\nslug: {slug}\nopened: 2026-01-01\nids: TOOL-{slug}-1\n---\n\n# {slug}\n\n<!-- gen:build-index -->\n"
            f"**Build status:** OPEN · 1 unit(s)\n\n<!-- gen:build-units -->\n| Unit | Status | Rev | Last change |\n"
            f"|---|---|---|---|\n| [TOOL-{slug}-1 — a unit](spec/{spec}) | INPROGRESS | rev-1 | 2026-01-01 |\n"
            f"<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n"))
        write_fx_file(a / "memory" / "builds" / slug / "spec" / spec,
                      f"# TOOL-{slug}-1 — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · order 1\n")
        write_fx_file(a / "memory" / "builds" / slug / "RUN.md", (
            f"# {slug} — run state\n\n<!-- run:generated -->\n<!-- /run:generated -->\n\n## Mandate\n"
            f"<!-- run:mandate -->\nbuild every unit\n<!-- /run:mandate -->\n\n## Run facts\nphase: BUILDING\n\n## Parked\n"))
    run_fx_git(a, "add", "-A")
    run_fx_git(a, "commit", "-q", "--no-verify", "-m", "base")
    run_fx_git(a, "remote", "add", FX_REMOTE, "../r.git")
    run_fx_git(a, "push", "-q", "--no-verify", FX_REMOTE, "main")
    run_fx_git(a, "remote", "set-head", FX_REMOTE, "-a")
    run_fx_git(top, "clone", "-q", "r.git", "b")
    b = top / "b"
    for k, v in (("user.email", "fx@example.invalid"), ("user.name", "fx"), ("core.autocrlf", "false")):
        run_fx_git(b, "config", k, v)
    # the kickoff engine finds a sibling kit only in the tree it runs in, so B indexes copies of the two the
    # card lookup's mirror read reaches: this kit and the policy kit its `memory.mirror` read runs
    gov = resolve_repo(HERE)
    for kit in (HERE, resolve_kit_dir("policy", "policy.py", HERE)):
        rel = pathlib.Path(kit).resolve().relative_to(gov)
        shutil.copytree(kit, b / rel, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
        run_fx_git(b, "add", "-f", rel.as_posix())
    binder = HERE / "session_binding.py"
    run_fx(a, [sys.executable, binder, "set", FX_A, "node", "a"], check=True)
    run_fx(b, [sys.executable, binder, "set", FX_B, "node", "b"], check=True)
    return a, b


def run_fx_mirror(clone, *args) -> subprocess.CompletedProcess:
    return run_fx(clone, [sys.executable, pathlib.Path(__file__).resolve(), *args])


def run_fx_driver(clone, session, node, *args) -> subprocess.CompletedProcess:
    drv = resolve_driver()
    return run_fx(clone, [hosts.resolve_bash(str(drv)), drv, *args], session=session, node=node)


def add_fx_mail(a, subject, body="a body\n") -> str:
    """One question from A's session to build:tFx through the driver's `--mail post`; -> its id."""
    f = a.parent / "body.txt"
    write_fx_file(f, body)
    p = run_fx_driver(a, FX_A, "a", "--mail", "post", FY, "--to", f"build:{FX}", "--kind", "question",
                      "--subject", subject, "--default", "no", f)
    m = re.search(r"^mail — posted ([0-9a-f]{12}) ", p.out, re.M)
    if not m:
        raise RuntimeError(f"--mail post did not post: {(p.out + p.err).strip()[-300:]}")
    return m[1]


def read_fx_dump() -> list:
    argv = read_adapter_argv("stand-in")
    return run_adapter(argv, [{"verb": "dump"}])[0].get("events") or []


def check_fx_store(pred, seconds=60) -> bool:
    """Whether the store's dump satisfies `pred` within `seconds`: the detached relay is asynchronous."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        try:
            if pred(read_fx_dump()):
                return True
        except MirrorAbsent:
            pass
        time.sleep(0.5)
    return False


def run_fx_lookup(b, origin_away=True) -> subprocess.CompletedProcess:
    """B's card lookup, its origin pointed at a missing path first so the lookup's own fetch cannot answer."""
    engine = resolve_kickoff_engine(resolve_repo(HERE))
    url = run_fx_git(b, "remote", "get-url", FX_REMOTE)
    if origin_away:
        run_fx_git(b, "remote", "set-url", FX_REMOTE, str(b.parent / "away.git"))
    try:
        return run_fx(b, [hosts.resolve_bash(str(engine)), engine, "--card", "--lookup", "--build", FX,
                          "--session", FX_B], session=FX_B, node="b")
    finally:
        run_fx_git(b, "remote", "set-url", FX_REMOTE, url)


def add_fx_card(a, text) -> str:
    """A card published on A through the driver's `--card-ref write`; -> the commit's first eight digits."""
    f = a.parent / "card.msg"
    write_fx_file(f, f"gov-card {FX}\n\nstep: building\nby: {FX_A}\n{text.splitlines()[0]}\n{text}")
    p = run_fx_driver(a, FX_A, "a", "--card-ref", "write", FX, "--message", f)
    m = re.search(r"^card-ref — builds/\S+/card · ([0-9a-f]{8})", p.out, re.M)
    if not m:
        raise RuntimeError(f"--card-ref write did not write: {(p.out + p.err).strip()[-300:]}")
    return m[1]


def run_plant_lossy(top):
    a, _b = build_mirror_fixture(top)
    for i in range(10):
        add_fx_mail(a, f"lossy {i}")
    here = os.getcwd()
    os.chdir(a)   # the policy read reads the repository at the cwd
    try:
        rc = run_mirror_relay(a, ("--lose-every", "2"))
    finally:
        os.chdir(here)
    c1 = run_fx_mirror(a, "check")
    missing = re.findall(r"^mirror — missing (refs/gov/mail/\S+) ([0-9a-f]{40})$", c1.out, re.M)
    run_fx_mirror(a, "rebuild")
    c2 = run_fx_mirror(a, "check")
    dump = read_fx_dump()
    pairs = {(e["ref"], e["commit"]) for e in dump}
    ok = rc == 0 and c1.returncode == 1 and len(missing) == 5 and c2.returncode == 0 and len(dump) == 10 \
        and len(pairs) == 10 and len({e["ref"] for e in dump}) == 1
    return ok, (f"lossy check exit {c1.returncode} naming {len(missing)} missing; after rebuild exit {c2.returncode}, "
                f"{len(dump)} event(s), {len(pairs)} pair(s) on {len({e['ref'] for e in dump})} ref(s)")


def run_plant_cross_node(top):
    a, b = build_mirror_fixture(top)
    run_fx_mirror(a, "relay")   # the first relay writes the relay file; every append after it starts one
    mid = add_fx_mail(a, "cross node")
    held = check_fx_store(lambda d: any(mid in (e.get("message") or "") for e in d))
    n = run_fx_driver(b, FX_B, "b", "--mail", "notice", FX, "--local")
    named = bool(re.search(rf"{mid} \(via mirror: cross node\)", n.out))
    c8 = add_fx_card(a, f"card — {FX} · step building · published - · by {FX_A}\n## route\n- build: {FX}")
    held2 = check_fx_store(lambda d: any(e.get("commit", "").startswith(c8) for e in d))
    lk = run_fx_lookup(b)
    printed = bool(re.search(rf"^card — {FX} · .*via mirror.*re-keyed into {FX_B}\.md", lk.out, re.M))
    return held and named and held2 and printed, (
        f"relayed without a tick: mail {held}, card {held2}; notice: {n.out.strip()[:200]}; "
        f"lookup: {' | '.join(ln for ln in lk.out.splitlines() if ln.startswith('card — '))[:240]}")


def check_fx_absent(top, how):
    a, b = build_mirror_fixture(top)
    run_fx_mirror(a, "relay")
    mid = add_fx_mail(a, "absent")
    add_fx_card(a, f"card — {FX} · step building · published - · by {FX_A}\n## route\n- build: {FX}")
    if how == "none":
        set_fx_mirror(b, "none")
    else:
        broken = top / "broken"
        write_fx_file(broken, "a file where the store's directory would be\n")
        os.environ["GOV_MIRROR_DIR"] = str(broken)
    try:
        t0 = time.monotonic()
        n = run_fx_driver(b, FX_B, "b", "--mail", "notice", FX, "--local")
        lk = run_fx_lookup(b)
        slow = time.monotonic() - t0
        absent = " · mirror absent (" in n.err and " · mirror absent (" in lk.err
        unmarked = "via mirror" not in n.out + lk.out and n.returncode == 0 and lk.returncode == 0
        f = run_fx_driver(b, FX_B, "b", "--mail", "notice", FX)   # fetched: the local answer, no mark
        fetched = mid in f.out and "via mirror" not in f.out
    finally:
        os.environ["GOV_MIRROR_DIR"] = str(top / "store")
    return absent and unmarked and fetched, (
        f"absent noted {absent}, unmarked {unmarked}, fetched {fetched}, both reads in {slow:.1f}s; "
        f"notice err: {n.err.strip()[-160:]}")


def run_plant_absent(top):
    return check_fx_absent(top, "none")


def run_plant_broken(top):
    return check_fx_absent(top, "broken")


def run_plant_verdicts(top):
    a, b = build_mirror_fixture(top)
    lack = run_fx_git(a, "commit-tree", run_fx_git(a, "rev-parse", "HEAD^{tree}"), "-m", "a commit B lacks")
    rec = f"memory/builds/{FX}/build/2026-01-01-build-TOOL-{FX}-1-lacked.md"
    run_adapter(read_adapter_argv("stand-in"), [
        {"verb": "put", "event": {"seq": 1, "ref": f"refs/gov/mail/{FY}/a/{FX_A}", "kind": "mail",
                                  "blob": "-", "commit": lack, "seen": "-"},
         "message": f"gov-mail {FY}/0123456789ab\n\nid: 0123456789ab\nbuild: {FY}\nto: build:{FX}\nkind: question\n"
                    f"subject: planted\nanswers: none\n"},
        {"verb": "put", "event": {"seq": 2, "ref": "refs/heads/main", "kind": "record", "blob": "0" * 39 + "1",
                                  "commit": lack, "seen": "-"},
         "path": rec, "bytes": base64.b64encode(b"# TOOL-tFx-1 planted\n").decode()}])
    outs = {}
    run_fx_git(b, "reflog", "expire", "--expire=now", "--all")   # a fetch's age is the clock's, not the mirror's
    for value in ("none", "stand-in"):
        set_fx_mirror(b, value)
        for home, anchor, args in MIRROR_VERDICTS:
            tool = resolve_kit_dir(home, anchor, HERE) / anchor
            argv = ([sys.executable] if anchor.endswith(".py") else ["bash"]) + [tool, *(x.format(slug=FX) for x in args)]
            p = run_fx(b, argv, session=FX_B, node="b")
            outs.setdefault(" ".join([anchor, *args]), []).append((p.returncode, p.out))
    diff = [k for k, (x, y) in outs.items() if x != y]
    scratch = top / "census"
    write_fx_file(scratch / "next.py", (HERE / "next.py").read_text(encoding="utf-8") + "\nread_mirrored('get', 'x', '.')\n")
    run_fx_git(top, "init", "-q", "census")
    run_fx_git(scratch, "add", "next.py")
    planted = run_fx(top, [sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import mirror; "
                           "sys.exit(mirror.check_mirror_readers(sys.argv[2]))", HERE, scratch])
    tree = run_fx_mirror(HERE.parent, "--check-readers")
    ok = not diff and planted.returncode == 1 and "next.py:" in planted.out and tree.returncode == 0
    said = " · ".join(f"{k} exit {v[0][0]} {len(v[0][1].splitlines())} line(s)" for k, v in outs.items())
    return ok, (f"{len(outs) - len(diff)} of {len(outs)} verdict output(s) byte-equal ({said}){' · differ: ' + ', '.join(diff) if diff else ''}; "
                f"planted copy exit {planted.returncode}; tree: {tree.out.strip().splitlines()[-1:]}")


def run_plant_token(top):
    a, _b = build_mirror_fixture(top)
    token = "AKIA" + "".join(random.choice(string.ascii_uppercase + string.digits) for _ in range(16))
    ref = f"refs/gov/mail/{FY}/a/{FX_A}"
    msg = (f"gov-mail {FY}/0123456789ab\n\nid: 0123456789ab\nbuild: {FY}\nto: build:{FX}\nkind: question\n"
           f"subject: planted\nanswers: none\n\naws_access_key_id {token}\n")
    tree = run_fx_git(a, "mktree")
    env = dict(os.environ, GIT_AUTHOR_NAME="gov-claim", GIT_AUTHOR_EMAIL="gov-claim@invalid",
               GIT_COMMITTER_NAME="gov-claim", GIT_COMMITTER_EMAIL="gov-claim@invalid")
    c = subprocess.run(["git", "commit-tree", tree, "-m", msg], cwd=str(a), env=env, capture_output=True,
                       check=True).stdout.decode().strip()
    run_fx_git(a, "push", "-q", "--no-verify", FX_REMOTE, f"{c}:{ref}")
    run_fx_driver(a, FX_A, "a", "--mail", "notice", FX)   # the fetch sights the commit into A's feed
    r1 = run_fx_mirror(a, "relay")
    dump = read_fx_dump()
    r2 = run_fx_mirror(a, "relay")
    ck = run_fx_mirror(a, "check")
    ok = f"withheld · {ref} · token-shape" in r1.out and not any(token in json.dumps(e) for e in dump) \
        and "withheld" not in r2.out and "relayed" not in r2.out and ck.returncode == 0
    return ok, f"first relay: {r1.out.strip()[:160]}; store {len(dump)} event(s); second relay: {r2.out.strip()[:80] or 'nothing'}; check exit {ck.returncode}"


def run_plant_record_relay(top):
    a, b = build_mirror_fixture(top)
    run_fx_mirror(a, "relay")
    rel = f"memory/builds/{FX}/build/2026-01-01-build-TOOL-{FX}-1-relayed.md"
    write_fx_file(a / rel, "# TOOL-tFx-1 relayed\n\nA record landed on node A.\n")
    run_fx_git(a, "add", rel)
    run_fx_git(a, "commit", "-q", "--no-verify", "-m", "a record")
    run_fx_git(a, "push", "-q", "--no-verify", FX_REMOTE, "main")
    c = run_fx_git(a, "rev-parse", "HEAD")
    feed = pathlib.Path(run_fx_git(a, "rev-parse", "--path-format=absolute", "--git-common-dir")) / "gov-feed.log"
    drv = resolve_driver()
    # the lander's one call on a landing's success, made through the driver's library, which carries the block
    library = (drv.parent / "lib-unattended.sh").as_posix()
    run_fx(a, [hosts.resolve_bash(str(drv)), "-c", f'. "{library}" >/dev/null 2>&1; add_record_events refs/heads/main {c}'],
           check=True)
    line = next((ln.split("\t") for ln in feed.read_text(encoding="utf-8").splitlines()
                 if ln.split("\t")[2:3] == ["record"] and ln.split("\t")[4:5] == [c]), None)
    held = check_fx_store(lambda d: any(e.get("kind") == "record" and e.get("path") == rel for e in d))
    key = pathlib.PurePosixPath(rel).stem
    rec_tool = resolve_kit_dir("memory-tree", "gov_record.py", HERE) / "gov_record.py"
    show = run_fx(b, [sys.executable, rec_tool, "show", key])
    seq = read_seq(pathlib.Path(run_fx_git(a, "rev-parse", "--path-format=absolute", "--git-common-dir")) / "gov")
    ck = run_fx_mirror(a, "check")
    ok = bool(line) and held and "A record landed on node A." in show.out \
        and show.out.rstrip().endswith(f"· via mirror {rel}@{c[:8]}") and seq == int(line[0]) and ck.returncode == 0
    return ok, (f"record line {line[0] if line else 'absent'}; store held it {held}; mirror.seq {seq}; "
                f"show: {show.out.strip()[-120:] or show.err.strip()[-120:]}; check exit {ck.returncode}")


PLANTS = {"lossy": run_plant_lossy, "cross-node": run_plant_cross_node, "absent": run_plant_absent,
          "broken": run_plant_broken, "verdicts": run_plant_verdicts, "token": run_plant_token,
          "record-relay": run_plant_record_relay}


def run_mirror_fixture(plant=None) -> int:
    """Each plant, or the one named, in its own short-named directory under %TEMP%; 0 when each holds."""
    names = [plant] if plant else list(PLANTS)
    for name in LEAKS:
        os.environ.pop(name, None)
    root, failed = pathlib.Path(tempfile.mkdtemp(prefix="gm")), 0
    gcfg = root / "gitconfig"
    gcfg.write_text("", encoding="utf-8")
    os.environ.update(GIT_CONFIG_GLOBAL=str(gcfg), GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
    try:
        for i, name in enumerate(names):
            top = root / str(i)
            top.mkdir()
            os.environ["GOV_MIRROR_DIR"] = str(top / "store")
            try:
                ok, detail = PLANTS[name](top)
            except (MirrorAbsent, Refused, OSError, ValueError, LookupError, RuntimeError,
                    subprocess.SubprocessError) as exc:
                ok, detail = False, f"the plant did not complete: {exc}"
            print(f"{'PASS' if ok else 'FAIL'} {name} — {detail}", flush=True)
            failed += not ok
    finally:
        time.sleep(1)   # a detached relay still writing would hold a file open on Windows
        remove_tree(root)
    print(f"{SAY}: fixture · {len(names) - failed} of {len(names)} plant(s) held")
    return 1 if failed else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8")
    if argv == ["--fixture"]:
        return run_mirror_fixture()
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in PLANTS:
        return run_mirror_fixture(argv[2])
    if argv == ["--check-readers"]:
        try:
            return check_mirror_readers(resolve_repo())
        except MirrorAbsent as exc:
            print(f"{SAY}: {exc}", file=sys.stderr)
            return 2
    verbs = {"relay": 1, "rebuild": 1, "check": 1, "get": 2, "scan": 2}
    if not argv or verbs.get(argv[0]) != len(argv):
        print(f"{SAY}: usage: relay | get <ref-prefix> | scan <path-prefix> | rebuild | check | --check-readers | "
              f"--fixture [--plant {'|'.join(PLANTS)}]", file=sys.stderr)
        return 2
    try:
        repo = resolve_repo()
        if argv[0] == "relay":
            return run_mirror_relay(repo)
        if argv[0] in ("get", "scan"):
            return print_mirrored(argv[0], argv[1], repo)
        return run_rebuild(repo) if argv[0] == "rebuild" else run_check(repo)
    except MirrorAbsent as exc:
        return print_absent(exc, 3)
    except (OSError, subprocess.SubprocessError) as exc:
        return print_absent(f"{type(exc).__name__}: {exc}", 3)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
