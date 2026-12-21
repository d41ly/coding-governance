#!/usr/bin/env python3
"""progress.py — the progress ledger per item instance (I14, TOOL-dWellOiledMachine-46): what each act of an
instance produced, so a loop that is only active is told from one making progress.

    python progress.py replay <record>... [--write]   the two detectors over gov's recorded run logs, each
                                                       would-be stop and whether its unit later closed

THE LEDGER is `<git-common-dir>/gov/progress/<slug>.tsv`, node-local and never committed: one TAB row per
`record_progress(slug, key, act, kind, outcome)`, its fields FIELDS: `t`, the instance `key`, the `act`, the `kind`
(`exit` and `reap` are an act's; `relaunch` and `routed` the supervisor's), the `witness` (the newest commit since
the act's launch recording a transition of the build, else `-`), the `unit-commit` (the unit branch's tip where it
moved since the launch through witnessed commits only, else `-`), the `digest` (the first 12 hex of SHA-256 over the
canonical JSON of the return's `findings`, else `-`), the `rule` (a refused return's `rule`, else `-`), the `wait`
(an open wait of the build inside its deadline at the act's end, else `-`) and `new`. An act's row is `new: yes`
where its witness differs from the instance's last recorded one, its unit commit moved, or its digest differs from
the act before's; a refusal, an unchanged digest, a first digest and a moved transcript are `no`. A take-over
starts its count from this node's own rows, never another node's ledger. An unreadable ledger reads as empty, its
line printed.

THE DETECTORS, journal-only while DETECTORS_ROUTE is False: an act whose digest, or whose refusal rule, equals the
act before's on its instance journals `repeat` with `of=digest` or `of=rule`; once the instance's act rows reading
`new: no` since its last `new: yes`, less those naming a wait, reach `runtime.no-progress` (the policy kit's `get`,
a refusal taking the catalogue default 3 with its line printed), it journals `no-progress` with `count=`, once per
instance and count. Both carry `route=none`; the flip is the owner's, read off the replay's record.

THE COUNTS the supervisor reads: `measure_relaunches`, the instance's `relaunch` rows since its last `new: yes`, its
lifetime count against RESUME_ATTEMPTS; `check_reaped_twice`, two `reap` rows with no `new: yes` between;
`check_routed`, a `routed` row, after which nothing more launches on the key.

THE ROUTE, `route_to_producer(slug, key, cause)`: the build's state from the loop kit's `position.py <slug> --json`;
from `building`, `testing` or `deploying` the backward row BACKWARD_ROWS names, recorded by `loop_transition.py
record` on the build branch's tip, whose backward move draws `route-back`; from `planning`, `designing` or no move,
`budget.py draw --cause re-dispatch`, its exit 3 `exhausted` read as a draw made. Either verb's success writes the
`routed` row. No park and no owner item.

WAIT_RENEW_SECONDS is how often the supervisor renews its build lease on an open wait inside its deadline.

`replay` takes each Timeline `dispatch` row of a unit as one act of its instance, and a commit whose subject names
the unit, after that dispatch and up to the next, read through `git log --grep`, as its new witness; it prints each
unit the no-progress detector would mark at `runtime.no-progress`, and whether its spec reads CLOSED at HEAD, a
false positive where it does. `--write` records the totals as
`memory/builds/dWellOiledMachine/build/<date>-build-TOOL-dWellOiledMachine-46-progress-replay.md`.

WHAT IT DOES NOT CHECK: another node's acts; that a findings list is the act's whole verdict; a reaped act's own
exit row, which counts beside its reap row, so a long act with no witness until its end counts twice.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import journal  # noqa: E402  the runtime journal and the git common dir it resolves
import owner_items  # noqa: E402  run_kit_verb, a sibling kit's verb as a bounded process
import waits  # noqa: E402  the build's waits and their deadline check

SAY = "progress"
FIELDS = ("t", "key", "act", "kind", "witness", "unit-commit", "digest", "rule", "wait", "new")
ACT_KINDS = ("exit", "reap")
KINDS = ACT_KINDS + ("relaunch", "routed")
#: S4: the detectors journal and route nothing until the owner reads the replay's record and flips this.
DETECTORS_ROUTE = False
#: S8: the supervisor renews its build lease on an open wait inside its deadline at most this often.
WAIT_RENEW_SECONDS = 3600
NO_PROGRESS_KEY = "runtime.no-progress"
NO_PROGRESS_DEFAULT = 3   # the policy kit's catalogue default, taken where `get` refuses
#: TOOL-dDeclaredLoop-13's backward build row from each state that has one: (row, its item, its outcome).
BACKWARD_ROWS = {"building": ("B8", "item.build.unit-pass", "spec-wrong"),
                 "testing": ("B16", "item.test.attribute", "spec-wrong"),
                 "deploying": ("B17", "item.deploy.current", "stale")}
#: The states with no backward row, where the route is the budget's draw alone; `none` is a build no move names.
DRAW_STATES = ("planning", "designing", "none")
LOOP_TIMEOUT_S = 600
REPLAY_RECORD = "memory/builds/dWellOiledMachine/build/{date}-build-TOOL-dWellOiledMachine-46-progress-replay.md"
TIMELINE_ROW_RE = re.compile(r"^\| *([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}Z) *\| *[^|]*\| *dispatch *\| *([A-Z]+-[A-Za-z0-9]+-[0-9]+) *\|")


# ------------------------------------------------------------------------------------------ the ledger
def resolve_ledger_path(slug, repo=None) -> pathlib.Path:
    common_git_dir = journal.resolve_journal_root(repo).parent  # the journal's root is <git-common-dir>/runlog
    return common_git_dir / "gov" / "progress" / f"{slug}.tsv"


def render_cell(value) -> str:
    text = re.sub(r"[\t\r\n]+", " ", str(value if value is not None else "")).strip()[:200]
    return text or "-"


def read_progress(slug, repo=None) -> list:
    """Every row of `slug`'s ledger as a dict of FIELDS, in file order; [] where it is absent or unreadable."""
    try:
        text = resolve_ledger_path(slug, repo).read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return []
    except (OSError, ValueError) as exc:
        print(f"{SAY} — {slug} · ledger unread, so it reads as empty · {exc}"[:400], flush=True)
        return []
    return [dict(zip(FIELDS, cells)) for cells in (ln.split("\t") for ln in text.splitlines()) if len(cells) == len(FIELDS)]


def derive_new(prior, row) -> bool:
    """S1: whether `row`, one act's, is progress over `prior`, its instance's rows before it."""
    if row["kind"] not in ACT_KINDS or row["rule"] != "-":
        return False
    acts = [r for r in prior if r["kind"] in ACT_KINDS]
    last_witness = next((r["witness"] for r in reversed(acts) if r["witness"] != "-"), "-")
    last_unit = next((r["unit-commit"] for r in reversed(acts) if r["unit-commit"] != "-"), "-")
    if row["witness"] not in ("-", last_witness) or row["unit-commit"] not in ("-", last_unit):
        return True
    before = read_act_before(prior, row)
    return before is not None and row["digest"] not in ("-", before["digest"])


def read_act_before(prior, row):
    """The act before `row`'s on its instance: the last `exit` row of another act, since a reap row carries no
    return; None where none is."""
    return next((r for r in reversed(prior) if r["kind"] == "exit" and r["act"] != row["act"]), None)


def read_since_progress(rows, key) -> list:
    """The rows of instance `key` after its last `new: yes` row."""
    mine = [r for r in rows if r["key"] == key]
    last = max((i for i, r in enumerate(mine) if r["new"] == "yes"), default=-1)
    return mine[last + 1:]


def measure_stalled_acts(rows, key) -> int:
    """S3: the instance's act rows reading `new: no` since its last `new: yes`, less those naming an open wait."""
    return sum(1 for r in read_since_progress(rows, key) if r["kind"] in ACT_KINDS and r["wait"] == "-")


def measure_relaunches(rows, key) -> int:
    """S5: the instance's relaunches over its life, reset only by a `new: yes` row."""
    return sum(1 for r in read_since_progress(rows, key) if r["kind"] == "relaunch")


def check_reaped_twice(rows, key) -> bool:
    """S6: two `reap` rows of the instance with no `new: yes` row between them."""
    return sum(1 for r in read_since_progress(rows, key) if r["kind"] == "reap") >= 2


def check_routed(rows, key) -> bool:
    return any(r["key"] == key and r["kind"] == "routed" for r in rows)


def record_progress(slug, key, act, kind, outcome, repo=None) -> dict:
    """S1: one row appended to `slug`'s ledger for `act` of instance `key`, its `new` derived, then the two detectors
    over it (S2, S3) -> the row. `outcome` maps any of `witness`, `unit-commit`, `digest`, `rule` and `wait`."""
    if kind not in KINDS:
        raise ValueError(f"the kind {kind!r} is none of {', '.join(KINDS)}")
    rows = read_progress(slug, repo)
    row = {"t": str(int(time.time())), "key": render_cell(key), "act": render_cell(act), "kind": kind,
           **{f: render_cell((outcome or {}).get(f)) for f in FIELDS[4:9]}}
    prior = [r for r in rows if r["key"] == row["key"]]
    row["new"] = "yes" if derive_new(prior, row) else "no"
    path = resolve_ledger_path(slug, repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\t".join(row[f] for f in FIELDS) + "\n")
    if kind in ACT_KINDS:
        write_detector_lines(slug, prior, row, rows + [row], repo)
    return row


# ------------------------------------------------------------------------------------------ the detectors
def write_progress_journal(cls, fields, repo):
    try:
        journal.write_journal_line(cls, {k: str(v) for k, v in fields.items()}, root=repo)
    except (OSError, ValueError) as exc:
        print(f"{SAY} — journal refused · {cls} · {exc}"[:400], flush=True)


def write_detector_lines(slug, prior, row, rows, repo):
    """S2 and S3 over `row`, just appended: a `repeat` line where its digest or rule equals the act before's, and a
    `no-progress` line once per instance and count where the stalled count reaches `runtime.no-progress`."""
    route = "none"
    before = read_act_before(prior, row)
    if before is not None:
        of = next((f for f in ("digest", "rule") if row[f] != "-" and row[f] == before[f]), None)
        if of:
            write_progress_journal("repeat", {"act": row["act"], "slug": slug, "key": row["key"], "of": of,
                                              "route": route}, repo)
            print(f"{SAY} — {slug} · repeat · {row['key']} · of={of}", flush=True)
    count = measure_stalled_acts(rows, row["key"])
    if not count or count < read_no_progress(repo):
        return None
    path = journal.resolve_journal_root(repo) / journal.PRODUCER_FILES["runtime"]
    if any(ln.fields.get("class") == "no-progress" and ln.fields.get("slug") == slug and ln.fields.get("key") == row["key"]
           and ln.fields.get("count") == str(count) for ln in journal.read_journal(path).lines):
        return None
    if DETECTORS_ROUTE:
        route = "producer" if route_to_producer(slug, row["key"], "no-progress", repo) == 0 else "refused"
    write_progress_journal("no-progress", {"act": row["act"], "slug": slug, "key": row["key"], "count": count,
                                           "route": route}, repo)
    print(f"{SAY} — {slug} · no-progress · {row['key']} · count={count} · route={route}", flush=True)
    return count


def read_no_progress(repo) -> int:
    """`runtime.no-progress` through the policy kit's `get` as a bounded process; a refusal, or a value that is no
    count, takes the catalogue default 3, its line printed."""
    try:
        rc, out, err = owner_items.run_kit_verb("policy", "policy.py", ["get", NO_PROGRESS_KEY], repo or ".")
    except owner_items.Refused as exc:
        rc, out, err = 2, "", str(exc)
    if rc == 0 and out.strip().isdigit():
        return int(out.strip())
    why = owner_items.read_last_line(err or out, f"exit {rc}")
    print(f"{SAY} — {NO_PROGRESS_KEY} unread, so its catalogue default {NO_PROGRESS_DEFAULT} holds · {why}"[:400],
          flush=True)
    return NO_PROGRESS_DEFAULT


def read_open_wait(slug, repo, fetch=True):
    """An `open` wait of `slug` that `check_deadline_passed` reads rc 1 on its declaration commit, inside its
    deadline -> the wait, else None. `fetch` reads the build's waits from the remote first; else the cache."""
    try:
        if fetch:
            waits.read_node(repo, [f"+{waits.WAIT_NS}/{slug}/*:{waits.CACHE_NS}waits/{slug}/*"])
        found = [w for w in waits.read_waits(repo, slug) if w["state"] == "open"]
        if not found:
            return None
        triples = [x for w in found for x in (w["ref"], w["tip"], w["deadline-seconds"])]
        rc, out = waits.run_sourced_driver(repo, waits.SIGHT_SH, "--", *triples)
    except waits.Refused as exc:
        print(f"{SAY} — {slug} · waits unread · {exc}"[:400], flush=True)
        return None
    inside = {m[1] for m in re.finditer(r"^deadline ([0-9a-f]+) [0-9]+ 1$", out, re.M)} if rc == 0 else set()
    return next((w for w in found if w["tip"] in inside), None)


# ------------------------------------------------------------------------------------------ the route
def route_to_producer(slug, key, cause, repo=None) -> int:
    """S7: instance `key` of `slug` routed back to its producer -> 0 routed, its `routed` row written; 1 the verb
    refused; 2 the build's state unread or one no route leaves."""
    repo = pathlib.Path(repo or ".")
    rc, out, err = run_loop_verb("position.py", [slug, "--json"], repo)
    try:
        state = str(json.loads(out).get("state") or "none")
    except ValueError:
        print(f"{SAY} — {slug} · not routed · {key} · the build's state is unread · "
              f"{owner_items.read_last_line(err or out, f'exit {rc}')}"[:400], flush=True)
        return 2
    tag = key.split("@", 1)[0]
    if state in BACKWARD_ROWS:
        row, item, outcome = BACKWARD_ROWS[state]
        tip = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(repo), capture_output=True, encoding="utf-8",
                             errors="replace", stdin=subprocess.DEVNULL, timeout=120).stdout.strip()
        rc, out, err = run_loop_verb("loop_transition.py", ["record", "--build", slug, "--from", state, "--item", item,
                                                            "--outcome", outcome, "--witness", tip or "HEAD"], repo)
        made, how = rc == 0, f"{row} {state} · {item} {outcome}"
    elif state in DRAW_STATES:
        rc, out, err = run_loop_verb("budget.py", ["draw", "--build", slug, "--cause", "re-dispatch", "--item", tag],
                                     repo)
        made, how = rc in (0, 3), f"draw re-dispatch · {state}"
    else:
        print(f"{SAY} — {slug} · not routed · {key} · no route leaves the state {state}", flush=True)
        return 2
    said = owner_items.read_last_line(out + err, f"exit {rc}")
    if not made:
        print(f"{SAY} — {slug} · not routed · {key} · {how} · exit {rc} · {said}"[:400], flush=True)
        return 1
    record_progress(slug, key, "none", "routed", {}, repo)
    print(f"{SAY} — {slug} · routed · {key} · {how} · {cause} · {said}"[:400], flush=True)
    return 0


def run_loop_verb(anchor, argv, repo):
    """(exit, stdout, stderr) of the loop kit's `anchor`, a bounded process; 2 naming why where it does not run."""
    try:
        return owner_items.run_kit_verb("loop", anchor, argv, repo, timeout=LOOP_TIMEOUT_S)
    except owner_items.Refused as exc:
        return 2, "", str(exc)


# ------------------------------------------------------------------------------------------ the replay
def read_runlog_acts(path) -> dict:
    """{unit: [dispatch epoch, ...]} of one run record's Timeline; ValueError where it holds no dispatch row."""
    acts = {}
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        m = TIMELINE_ROW_RE.match(line)
        if m:
            at = datetime.datetime.strptime(m[1], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
            acts.setdefault(m[2], []).append(int(at.timestamp()))
    if not acts:
        raise ValueError("its Timeline holds no dispatch row")
    return {u: sorted(ts) for u, ts in acts.items()}


def read_unit_commits(unit, repo) -> list:
    """The commit times of every commit whose subject names `unit`, read through `git log --grep`."""
    out = subprocess.run(["git", "log", "--all", "--format=%ct%x09%s", "-F", f"--grep={unit}"], cwd=str(repo),
                         capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                         timeout=120).stdout
    named = re.compile(rf"(?<![\w-]){re.escape(unit)}(?![0-9])")
    return sorted(int(t) for t, _s, subj in (ln.partition("\t") for ln in out.splitlines())
                  if t.isdigit() and named.search(subj))


def check_unit_closed(slug, unit, repo) -> bool:
    """Whether the spec whose H1 names `unit`, under `slug`'s spec folder, reads CLOSED at HEAD."""
    for spec in sorted((pathlib.Path(repo) / "memory" / "builds" / slug / "spec").glob("*.md")):
        text = spec.read_text(encoding="utf-8", errors="replace")
        if re.match(rf"# {re.escape(unit)}(?![0-9])", text):
            return re.search(r"^\*\*Status:\*\* CLOSED\b", text, re.M) is not None
    return False


def derive_replay_marks(acts, commits, limit) -> int:
    """The count at which the no-progress detector marks an instance whose acts are `acts` and whose witnesses are
    `commits`, both epochs; 0 where it never would."""
    count = 0
    for i, at in enumerate(acts):
        end = acts[i + 1] if i + 1 < len(acts) else float("inf")
        count = 0 if any(at < c <= end for c in commits) else count + 1
        if count >= limit:
            return count
    return 0


def run_replay(paths, write=False, repo=None) -> int:
    """S4: the detectors over each run record -> 0, or 2 where no record parsed."""
    repo = pathlib.Path(repo or ".")
    limit = read_no_progress(repo)
    marked, false_pos, read = [], 0, 0
    for path in paths:
        rel = pathlib.Path(path).as_posix()
        m = re.search(r"(?:^|/)builds/([^/]+)/build/[^/]*-runlog-[^/]*\.md$", rel)
        try:
            if not m:
                raise ValueError("it is no memory/builds/<slug>/build/*-runlog-*.md record")
            acts = read_runlog_acts(repo / path)   # a relative record path is the repository's
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            print(f"replay — unread · {rel} · {exc}")
            continue
        read += 1
        for unit, times in sorted(acts.items()):
            count = derive_replay_marks(times, read_unit_commits(unit, repo), limit)
            if not count:
                continue
            closed = check_unit_closed(m[1], unit, repo)
            false_pos += closed
            marked.append((rel, unit, len(times), closed))
            print(f"replay — {rel} · {unit} · no-progress at count {count} of {len(times)} act(s) · "
                  f"{'false positive: its spec reads CLOSED' if closed else 'a true stop: its spec is not CLOSED'}")
    print(f"replay — {read} record(s) read of {len(paths)} · {len(marked)} instance(s) marked · {false_pos} false "
          f"positive(s) · runtime.no-progress {limit}")
    if write and read:
        write_replay_record(repo, paths, read, marked, false_pos, limit)
    return 0 if read else 2


def write_replay_record(repo, paths, read, marked, false_pos, limit):
    date = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    target = pathlib.Path(repo) / REPLAY_RECORD.format(date=date)
    rows = "\n".join(f"| `{p}` | {u} | {n} | {'yes' if c else 'no'} |" for p, u, n, c in marked) or "| — | — | — | — |"
    target.write_text(
        "**Serves:** research TOOL-dWellOiledMachine-46\n"
        "**Caused-by:** TOOL-dWellOiledMachine-46\n\n"
        "# TOOL-dWellOiledMachine-46 — the progress detectors replayed over the recorded run logs\n\n"
        f"`python progress.py replay --write` over {len(paths)} run record(s), {read} read, at "
        f"`runtime.no-progress` {limit}, each Timeline `dispatch` row of a unit one act and a commit whose subject "
        "names the unit its witness. <!-- DERIVED -->\n\n"
        f"Instances marked: {len(marked)}. False positives, a unit whose spec later read CLOSED: {false_pos}. "
        "<!-- DERIVED -->\n\n"
        "| Record | Unit | Acts | Later CLOSED |\n|---|---|---|---|\n" + rows + "\n\n"
        "`DETECTORS_ROUTE` stays False: whether this many false positives are tolerable is the owner's call.\n",
        encoding="utf-8", newline="\n")
    print(f"replay — wrote {target.relative_to(repo).as_posix()}")


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(prog="progress.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    rp = sub.add_parser("replay")
    rp.add_argument("records", nargs="+")
    rp.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)
    return run_replay(args.records, args.write)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
