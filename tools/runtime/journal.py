#!/usr/bin/env python3
"""journal.py — the journal grammar's canonical home, the runtime's own producer, and the journals'
retention (TOOL-dWellOiledMachine-16).

The grammar every journal producer writes and every reader parses is the `journal_grammar_py` block
below, and THIS file is its canonical copy. The runlog kit is copy-installed without this kit, so it
carries the block inline, byte-identical, held so by its parity row; the kit's README states the
grammar, and no docstring restates it.

`write_journal_line(cls, fields, root=None)` appends one runtime line, `p=runtime ev=once
class=<cls>` and the caller's fields, to `<git common dir>/runlog/runtime.log`, and refuses before
any byte is written. `write_retained_lines(path, cutoff)` drops one producer file's lines older than
`cutoff`. A shell or JavaScript producer runs the same function through its resolved interpreter:

    python journal.py write <class> <key=value>...        # exit 0 written, 2 refused naming the rule
    python journal.py prune [--repo <root>] [--now <epoch>]
    python journal.py read [--producer <p>] [--class <c>] [--key <k=v>]... [--since <epoch>] [--last <n>]

`read` prints the matching lines of the cwd clone's producer files, every producer where none is
named, through `read_journal`, so no reader parses a line itself (TOOL-dWellOiledMachine-34 S7); a
file's refused lines are counted on stderr, `journal — unreadable · <file> · <n> line(s)`.

ponytail: one writer behind a CLI, no native shell or JavaScript twin, until a hook's latency budget
measures the interpreter spawn as too slow.
"""
from __future__ import annotations

import argparse
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field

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

# >>> journal_grammar_py — canonical copy: journal.py in the runtime kit (byte-identical; gated)
# The grammar versions this reader knows. A set, so a v2 reader can keep reading v1 lines.
GRAMMAR_VERSIONS = frozenset({"1"})
# The byte cap on one line, NOT counting its terminating LF. Small enough that a producer's single
# `printf >>` stays one write, which is what keeps concurrent appends from interleaving in practice.
MAX_LINE_BYTES = 2048
EVENTS = frozenset({"start", "end", "once"})
PAIRED_EVENTS = frozenset({"start", "end"})
REQUIRED_KEYS = ("t", "p", "ev")
# The location contract (spec S2): one file per producer, under `runlog` in the git COMMON dir, so a
# linked worktree and the primary tree of one clone write and read the same files.
JOURNAL_DIR = "runlog"
PRODUCER_FILES = {"driver": "driver.log", "gates": "gates.log", "pushes": "pushes.log",
                  "runtime": "runtime.log", "health": "health.log"}

# Compiled ONCE, at import. The parser calls only these objects' methods, so reading a journal of any
# length compiles nothing per line — the self-test counts that by patching `re.compile`.
_KEY_RE = re.compile(r"[a-z][a-z0-9_]*(?:\.[A-Za-z0-9_]+)?")
_TIME_RE = re.compile(r"[0-9]+(?:\.[0-9]{1,6})?")
# Keys already graded, so the regex runs once per DISTINCT key rather than once per field. Bounded,
# because the keys come from a file anybody can write and an unbounded cache is a memory leak with an
# attacker-chosen size.
_KEYS_OK: set[str] = set()
_KEYS_OK_CAP = 4096
_UNESCAPES = {"\\": "\\", "t": "\t", "n": "\n", "r": "\r"}
# The longest a line may be in CHARACTERS before its byte length can exceed the cap: UTF-8 spends at
# most four bytes on one character, so a shorter string cannot be over and is never encoded to check.
_CHARS_ALWAYS_UNDER = MAX_LINE_BYTES // 4


@dataclass(frozen=True, slots=True)
class JournalLine:
    """One parsed line. `fields` keeps the line's own key order, unknown keys included."""
    fields: dict
    lineno: int = 0


@dataclass(frozen=True)
class Journal:
    """What `read_journal` found. `state` is `absent`, `empty`, `read` or `unreadable`.

    `bad` is `len(refusals)`, set once by the builder so the count and the reasons cannot disagree.
    """
    path: str
    state: str
    lines: list = field(default_factory=list)
    refusals: list = field(default_factory=list)
    bad: int = 0
    note: str = ""


def _build_journal(path: str, state: str, lines: list, refusals: list, note: str = "") -> Journal:
    return Journal(path=path, state=state, lines=lines, refusals=refusals, bad=len(refusals),
                   note=note)


# ---------------------------------------------------------------------------------- one value

def _parse_value(raw: str) -> str:
    """Undo the four escapes. Any other byte after a backslash, or a lone trailing one, is refused."""
    if "\\" not in raw:
        return raw
    out = []
    i, size = 0, len(raw)
    while i < size:
        j = raw.find("\\", i)
        if j < 0:
            out.append(raw[i:])
            break
        out.append(raw[i:j])
        if j + 1 >= size:
            raise ValueError("a value ends in a lone backslash, which escapes nothing")
        ch = _UNESCAPES.get(raw[j + 1])
        if ch is None:
            raise ValueError(f"a value carries the unknown escape \\{raw[j + 1]}; only \\\\ \\t \\n "
                             "\\r exist")
        out.append(ch)
        i = j + 2
    return "".join(out)


def _render_value(value: str) -> str:
    """Escape the four bytes the grammar escapes. The backslash goes FIRST, or it re-escapes the rest."""
    if "\\" in value:
        value = value.replace("\\", "\\\\")
    return value.replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


def _check_key(key: str) -> bool:
    if key in _KEYS_OK:
        return True
    if _KEY_RE.fullmatch(key) is None:
        return False
    if len(_KEYS_OK) < _KEYS_OK_CAP:
        _KEYS_OK.add(key)
    return True


# ---------------------------------------------------------------------------------- one line

def parse_line(raw: str, lineno: int = 0) -> JournalLine:
    """Parse one line, given WITHOUT its LF. Raises ValueError naming the rule the line breaks."""
    if "\r" in raw:
        raise ValueError("an unescaped CR, which the grammar writes as \\r")
    if "\n" in raw:
        raise ValueError("an unescaped LF, so this is two lines or a torn one")
    if len(raw) > _CHARS_ALWAYS_UNDER and len(raw.encode("utf-8")) > MAX_LINE_BYTES:
        raise ValueError(f"over the {MAX_LINE_BYTES}-byte line cap")
    parts = raw.split("\t")
    head = parts[0]
    if not head.startswith("v="):
        raise ValueError("field 1 is not v=<grammar version>")
    if head[2:] not in GRAMMAR_VERSIONS:
        raise ValueError(f"an unknown grammar version {head!r}; this reader knows "
                         f"{sorted(GRAMMAR_VERSIONS)}")
    fields: dict[str, str] = {}
    for part in parts:
        key, sep, value = part.partition("=")
        if not sep:
            raise ValueError(f"a field with no '=' ({part[:40]!r}), so the line is torn or not "
                             "this grammar")
        if not _check_key(key):
            raise ValueError(f"a key outside the key grammar: {key[:40]!r}")
        if key in fields:
            raise ValueError(f"the key {key!r} twice, which is two lines run together")
        fields[key] = _parse_value(value)
    for key in REQUIRED_KEYS:
        if not fields.get(key):
            raise ValueError(f"the required key {key!r} is missing or empty")
    if _TIME_RE.fullmatch(fields["t"]) is None:
        raise ValueError(f"t={fields['t'][:40]!r} is not epoch seconds with a '.' radix and at "
                         "most six fraction digits")
    ev = fields["ev"]
    if ev not in EVENTS:
        raise ValueError(f"an unknown event ev={ev[:40]!r}; the events are {sorted(EVENTS)}")
    if ev in PAIRED_EVENTS and not fields.get("n"):
        raise ValueError(f"an ev={ev} line with no nonce n, so it can pair with nothing")
    return JournalLine(fields=fields, lineno=lineno)


def check_line(raw: str) -> str | None:
    """The verdict on one line: None when it conforms, else the reason `parse_line` would raise."""
    try:
        parse_line(raw)
    except ValueError as exc:
        return str(exc)
    return None


def render_line(fields: dict) -> str:
    """The kit's REFERENCE writer: escape every value and fit the line under the cap. No LF appended.

    The truncation order it implements is the runtime kit's README's, stated there and nowhere else,
    because it is the half of the grammar a shell producer is most likely to get wrong and one
    statement of it is what that producer is graded against.
    """
    items = [[str(k), _render_value(str(v))] for k, v in fields.items()]
    if not items or items[0][0] != "v":
        raise ValueError("field 1 must be v")
    for key, _ in items:
        if not _check_key(key):
            raise ValueError(f"a key outside the key grammar: {key[:40]!r}")

    def measure_bytes() -> int:
        return len("\t".join(f"{k}={v}" for k, v in items).encode("utf-8"))

    size = measure_bytes()
    while size > MAX_LINE_BYTES:
        # The highest index across every family; on a tie the LATER field, so the drop is the one a
        # reader would least miss. A non-digit suffix (`sess.<NAME>`) is a name, never an index.
        best, top = -1, -1
        for i, (key, _) in enumerate(items):
            _, dot, suffix = key.partition(".")
            if dot and suffix.isdigit() and int(suffix) >= top:
                best, top = i, int(suffix)
        if best < 0:
            break
        base = items[best][0].partition(".")[0]
        del items[best]
        more = f"{base}_more"
        for pair in items:
            if pair[0] == more:
                try:
                    pair[1] = str(int(pair[1]) + 1)
                except ValueError:
                    raise ValueError(f"{more}={pair[1]!r} is not a count, so a drop cannot be "
                                     "added to it") from None
                break
        else:
            items.append([more, "1"])
        size = measure_bytes()
    protected = set(("v", "n") + REQUIRED_KEYS)
    while size > MAX_LINE_BYTES:
        cands = [i for i, (k, v) in enumerate(items)
                 if k not in protected and not k.endswith("_more") and v]
        if not cands:
            raise ValueError("the required fields alone are over the line cap")
        idx = max(cands, key=lambda i: len(items[i][1].encode("utf-8")))
        raw = items[idx][1].encode("utf-8")
        cut = raw[:max(0, len(raw) - (size - MAX_LINE_BYTES))].decode("utf-8", "ignore")
        while cut.endswith("\\") and (len(cut) - len(cut.rstrip("\\"))) % 2 == 1:
            cut = cut[:-1]
        items[idx][1] = cut
        size = measure_bytes()
    return "\t".join(f"{k}={v}" for k, v in items)


# ---------------------------------------------------------------------------------- a journal

def read_journal(path) -> Journal:
    """Read one producer file. Never raises: every outcome is a named `state` or a counted refusal.

    Read as BYTES and split on LF alone, so a lone CR stays inside the line that carries it and is
    refused there, and a torn multi-byte character fails one line's decode instead of the file's.
    """
    p = pathlib.Path(path)
    shown = p.as_posix()
    try:
        data = p.read_bytes()
    except FileNotFoundError:
        return _build_journal(shown, "absent", [], [])
    except OSError as exc:
        return _build_journal(shown, "unreadable", [], [], f"{type(exc).__name__}: {exc}")
    if not data:
        return _build_journal(shown, "empty", [], [])
    chunks = data.split(b"\n")
    tail = chunks.pop()
    lines: list[JournalLine] = []
    refusals: list[tuple[int, str]] = []
    for lineno, chunk in enumerate(chunks, 1):
        # No byte-cap test here: `parse_line` owns the cap, and a second copy of it in this loop was
        # a branch no arm could turn red, because the first one always caught the line anyway.
        try:
            text = chunk.decode("utf-8")
        except UnicodeDecodeError:
            refusals.append((lineno, "not UTF-8, which a torn multi-byte write leaves behind"))
            continue
        try:
            lines.append(parse_line(text, lineno))
        except ValueError as exc:
            refusals.append((lineno, str(exc)))
    if tail:
        refusals.append((len(chunks) + 1, "torn: the final line has no terminating LF"))
    return _build_journal(shown, "read", lines, refusals)


# ---------------------------------------------------------------------------------- locations

def resolve_journal_root(start=None) -> pathlib.Path:
    """`<git common dir>/runlog` for the clone holding `start` (default: the cwd). ONE git call.

    `--path-format=absolute` is load-bearing: the bare `--git-common-dir` prints a RELATIVE `.git` in
    the primary tree, and `--git-dir` in a linked worktree names `.git/worktrees/<name>`, which would
    split one clone's journal in two.
    """
    cwd = None if start is None else str(start)
    try:
        out = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                             cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                             errors="replace")
    except OSError as exc:
        raise ValueError(f"runlog: git could not be run, so no journal root resolves: {exc}") from exc
    common = out.stdout.strip()
    if out.returncode != 0 or not common:
        raise ValueError(f"runlog: not inside a git work tree, so no journal root resolves: "
                         f"{cwd or '(the current directory)'}")
    return pathlib.Path(common) / JOURNAL_DIR
# <<< journal_grammar_py


# The CLOSED set of event classes a runtime line carries (S3). A producer adds its class here first; a class no
# unit writes is not listed (TOOL-dWellOiledMachine-79 S12 dropped budget-spent, deadline-passed, cycle, secret-hit).
JOURNAL_CLASSES = ("no-progress", "repeat", "breaker-open",
                   "refusal", "stall", "compaction", "map-read-outside-slice", "hook-failure",
                   # the supervisor's (TOOL-dWellOiledMachine-6 S12), each line keyed by act=
                   "act-launch", "act-adopt", "act-killed", "act-exit", "relaunch", "limit-hold",
                   # the node ledgers' refused read (TOOL-dWellOiledMachine-53 S3), keyed by act= or session= and file=
                   "ledger-refused")
# Every runtime line names the act or the session it is about, so a reader can find it by key.
SCOPE_KEYS = ("act", "session")
PRODUCER = "runtime"
# The fields the writer sets itself; a caller's field of the same name is refused, never merged.
WRITER_KEYS = ("v", "t", "p", "ev", "class")
RETENTION_KEY = "runtime.journal"
# The catalogue's default for `runtime.journal`, taken when the read is refused, never `all`. The
# kit's self-test holds it equal to the policy kit's catalogue row.
RETENTION_DEFAULT_DAYS = 60
GET_BOUND = 60  # seconds `policy.py get` may take before the read counts as refused
DAY_SECONDS = 86400


def write_journal_line(cls, fields, root=None):
    """Append ONE runtime line to `runtime.log` in the clone holding `root` (default: the cwd).

    -> the line written, without its LF. Raises ValueError, writing nothing, for a class outside
    JOURNAL_CLASSES, a key outside the grammar or one the writer sets, or a line carrying neither
    `act` nor `session`: the write boundary validates once. Values are escaped by `render_line`; a
    secret in one is the caller's to redact first.
    """
    if cls not in JOURNAL_CLASSES:
        raise ValueError(f"the class {cls!r} is outside JOURNAL_CLASSES: {', '.join(JOURNAL_CLASSES)}")
    for key in fields:
        if key in WRITER_KEYS:
            raise ValueError(f"the key {key!r} is the writer's own, never a caller's field")
        if not _check_key(str(key)):
            raise ValueError(f"a key outside the key grammar: {str(key)[:40]!r}")
    if not any(str(fields.get(k) or "") for k in SCOPE_KEYS):
        raise ValueError("a runtime line carries act or session, and this one carries neither")
    line = render_line({"v": "1", "t": f"{time.time():.6f}", "p": PRODUCER, "ev": "once", "class": cls,
                        **{str(k): str(v) for k, v in fields.items()}})
    reason = check_line(line)
    if reason is not None:
        raise ValueError(f"the rendered line fails the grammar: {reason}")
    path = resolve_journal_root(root) / PRODUCER_FILES[PRODUCER]
    path.parent.mkdir(parents=True, exist_ok=True)
    # ONE write of the whole line, appended: what keeps concurrent producers' lines from interleaving.
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT | getattr(os, "O_BINARY", 0), 0o644)
    try:
        os.write(fd, (line + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    return line


def check_old_line(chunk, cutoff):
    """True when one raw line parses and its `t` is before `cutoff`. A line that does not parse has
    no readable `t`, so it cannot be judged old and is kept."""
    try:
        fields = parse_line(chunk.decode("utf-8")).fields
    except (UnicodeDecodeError, ValueError):
        return False
    return float(fields["t"]) < cutoff


def write_retained_lines(path, cutoff):
    """Rewrite one producer file keeping every line whose `t` is at or after `cutoff` and every line
    that does not parse, a torn final line included, through a temp file and `os.replace`.

    -> (pruned, total), or None when the file is absent. Nothing is rewritten when nothing is pruned.
    ponytail: one rename, as the health log's trim: an append racing it can lose that one line; a lock
    file if a lost line is ever observed.
    """
    p = pathlib.Path(path)
    try:
        data = p.read_bytes()
    except FileNotFoundError:
        return None
    chunks = data.split(b"\n")
    tail = chunks.pop()
    keep = [c + b"\n" for c in chunks if not check_old_line(c, cutoff)]
    pruned = len(chunks) - len(keep)
    if pruned:
        fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=p.name + ".", suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as out:
                out.write(b"".join(keep) + tail)
            os.replace(tmp, p)
        except BaseException:
            pathlib.Path(tmp).unlink(missing_ok=True)
            raise
    return pruned, len(chunks) + (1 if tail else 0)


def read_retention(root):
    """-> (days, note): `runtime.journal` as `policy.py get` prints it in the repository at `root`,
    the policy kit found by the inlined resolver. `days` is None under `all`. A refused read, an exit
    other than 0, an overrun or no policy kit, is the catalogue default, its reason in `note`."""
    try:
        kit = resolve_kit_dir("policy", "policy.py", pathlib.Path(__file__).parent)
    except LookupError as exc:
        return RETENTION_DEFAULT_DAYS, f"no policy kit: {exc}"
    try:
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", RETENTION_KEY], cwd=root,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=GET_BOUND)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return RETENTION_DEFAULT_DAYS, f"policy.py get did not finish: {exc}"
    value = p.stdout.strip()
    if p.returncode != 0:
        why = (p.stderr or "").strip().splitlines()[-1:] or [f"policy.py get exited {p.returncode}"]
        return RETENTION_DEFAULT_DAYS, why[0]
    if value == "all":
        return None, ""
    if not value.isdigit():
        return RETENTION_DEFAULT_DAYS, f"policy.py get printed {value[:40]!r}, neither all nor a day count"
    return int(value), ""


def run_prune(root, now):
    """Apply `runtime.journal` to every producer file of the clone at `root`. -> the exit status."""
    days, note = read_retention(root)
    if note:
        print(f"journal — retention read refused · {note} · the default {RETENTION_DEFAULT_DAYS} day(s) applies")
    if days is None:
        print(f"journal — kept · {RETENTION_KEY} is all, so nothing is pruned")
        return 0
    base = resolve_journal_root(root)
    cutoff = now - days * DAY_SECONDS
    for name in PRODUCER_FILES.values():
        got = write_retained_lines(base / name, cutoff)
        if got is not None:
            print(f"journal — pruned · {name} · {got[0]} of {got[1]} line(s)")
    return 0


def read_producer_lines(producers, cls=None, keys=(), since=None, last=None, root=None):
    """-> (lines, notes): the lines of `producers`' files in the clone holding `root` (default: the
    cwd) whose `class` is `cls` where given, which carry every `(key, value)` of `keys`, and whose `t`
    is at or after `since` where given, each re-rendered by `render_line`, ordered by `t` (file order
    within one `t`), the newest `last` where given. `notes` names each file's refused lines, never
    one of them: a reader parses no line itself (TOOL-dWellOiledMachine-34 S7)."""
    base = resolve_journal_root(root)
    found, notes = [], []
    for name in producers:
        j = read_journal(base / PRODUCER_FILES[name])
        if j.bad:
            notes.append(f"journal — unreadable · {PRODUCER_FILES[name]} · {j.bad} line(s)")
        for ln in j.lines:
            f = ln.fields
            if cls is not None and f.get("class") != cls:
                continue
            if any(f.get(k) != v for k, v in keys):
                continue
            if since is not None and float(f["t"]) < since:
                continue
            found.append((float(f["t"]), render_line(f)))
    found.sort(key=lambda pair: pair[0])
    lines = [text for _t, text in found]
    if last is not None:
        lines = lines[-last:] if last else []
    return lines, notes


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(prog="journal.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    w = sub.add_parser("write", help="append one runtime line; exit 2 naming the rule a refused one breaks")
    w.add_argument("cls", metavar="class")
    w.add_argument("pairs", nargs="*", metavar="key=value")
    pr = sub.add_parser("prune", help=f"drop every producer file's lines older than {RETENTION_KEY}")
    pr.add_argument("--repo", default=".")
    pr.add_argument("--now", type=float, default=None, help="the epoch the retention counts back from")
    rd = sub.add_parser("read", help="print the matching lines of the producer files, through read_journal")
    rd.add_argument("--producer", choices=sorted(PRODUCER_FILES), default=None)
    rd.add_argument("--class", dest="cls", default=None)
    rd.add_argument("--key", action="append", default=[], metavar="key=value")
    rd.add_argument("--since", type=float, default=None, help="the epoch the oldest line printed may carry")
    rd.add_argument("--last", type=int, default=None, help="print only the newest n matching lines")
    args = ap.parse_args(argv)
    try:
        if args.verb == "prune":
            return run_prune(args.repo, time.time() if args.now is None else args.now)
        if args.verb == "read":
            keys = []
            for pair in args.key:
                key, sep, value = pair.partition("=")
                if not sep or not _check_key(key):
                    raise ValueError(f"--key {pair[:40]!r} is not key=value")
                keys.append((key, value))
            if args.last is not None and args.last < 0:
                raise ValueError(f"--last {args.last} is below 0")
            lines, notes = read_producer_lines([args.producer] if args.producer else list(PRODUCER_FILES),
                                               args.cls, keys, args.since, args.last)
            for note in notes:
                print(note, file=sys.stderr)
            for line in lines:
                print(line)
            return 0
        fields = {}
        for pair in args.pairs:
            key, sep, value = pair.partition("=")
            if not sep:
                raise ValueError(f"{pair[:40]!r} is not key=value")
            if key in fields:
                raise ValueError(f"the key {key!r} twice")
            fields[key] = value
        print(write_journal_line(args.cls, fields))
        return 0
    except (OSError, ValueError) as exc:
        print(f"journal — refused · {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
