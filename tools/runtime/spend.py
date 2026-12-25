#!/usr/bin/env python3
"""spend.py — each build's spend, derived from its act records and trended; `build.spend-cap` read; the close's
unrecorded-spend refusal; and a set cap's ending (TOOL-dWellOiledMachine-51).

A BUILD'S SPEND IS DERIVED, never typed. `derive_build_spend(root, slug)` sums `Tokens-in` plus `Tokens-out`, and
`Wall`, over the build's act records, read through `ledgers.read_act_records` (`record find --kind act --all
--build <slug>`, every match in one read, each record's fields through `record show`). An act record whose
token field reads `withheld` or is absent is UNRECORDED. So is an act the build's process ledger names, the
`<slug>.procs` file of the git dir's driver sidecar whose `act` rows the supervisor writes, whose node-local pending
record reads `state: ended` (`act.read_act`) while no act record carries its `Act`.

`build.spend-cap` is `measured` or a count of tokens, read through the policy kit's `get` (`read_spend_cap`). A
refused read takes `measured` with one `spend — NOTE · <why>` line, so a read failure never invents a cap.

    python spend.py trend           one `spend — <slug> · <tokens> tokens · <wall> · <n> act(s)` row per build with
                                    act records, then over the builds the build index derives CLOSED one
                                    `spend — trend · <n> closed build(s) · p50 <x> · p90 <y>` line and, while the key
                                    reads `measured`, `build.spend-cap — measured · the evidence suggests <p90>; the
                                    owner sets it`. Setting the key stays the owner's write to the guarded policy file.
    python spend.py check <slug>    one `spend — unrecorded · <act> · <why>` line per unrecorded act, exit 1. Under
                                    `trace.cost = "none"`: `spend — cap unenforceable · trace.cost none`, exit 1, with
                                    a cap set, else `spend — not recorded · trace.cost none`, exit 0. The unattended
                                    driver's `--close` runs it and refuses on exit 1.
    python spend.py --fixture [--plant <break>]
                                    AC1 to AC3 over a scratch repository under the host temp directory, red under
                                    each planted break

A SET CAP ENDS THE BUILD. `act.write_act_record` runs `check_spend_cap(root, slug)` after each act record it
writes: under a count, a spend at or past it prints `spend — cap reached · <slug> · <tokens> of <cap>` and runs the
unattended driver's `--exhausted <slug> --by spend-cap` (TOOL-dWellOiledMachine-990), which reads
`flow.on-exhausted` and parks the build's ending. Under `measured` it does nothing.

WHAT IT DOES NOT CHECK: an act past the cap, since the cap is checked after the act that crosses it, so a build
overruns by at most one act; an act whose process-ledger row was reaped, which no pending read reaches; and a money
figure, since spend is tokens and wall time as `trace.cost` records them.
"""
import contextlib
import json
import math
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act  # noqa: E402
from bindings import FX_REMOTE, remove_tree  # noqa: E402  the fixtures' remote, and the tree removal
import hosts  # noqa: E402
import launch  # noqa: E402
import ledgers  # noqa: E402
import lifecycle  # noqa: E402

SAY = "spend"
CAP_KEY = "build.spend-cap"
MEASURED = "measured"
COUNT_RE = re.compile(r"[0-9]+")
STATUS_RE = re.compile(r"^\*\*Build status:\*\* (\S+)", re.M)
SIDECAR = "unattended"   # the git common dir's driver sidecar holding `<slug>.procs`, not a kit path
DRIVER_BOUND = 900   # seconds the driver's `--exhausted` may take, its own remote reads included
RECORD_BOUND = 600   # seconds one build's act-record read may take, `find` and every `show` together
READ_ERRORS = (ValueError, LookupError, OSError, subprocess.SubprocessError)


def read_spend_policy(key, root, default):
    """`(value, lines)`: `key` as the policy kit's `get` prints it, or `default` with one NOTE line where refused."""
    try:
        return act.read_act_policy(key, root), []
    except ValueError as exc:
        return default, ["%s — NOTE · %s reads %s: %s" % (SAY, key, default, exc)]


def read_spend_cap(root):
    """`(cap, lines)`: `build.spend-cap` as a count of tokens, or `measured`, which a refused read also takes (S1)."""
    value, lines = read_spend_policy(CAP_KEY, root, MEASURED)
    if COUNT_RE.fullmatch(value):
        return int(value), lines
    if value != MEASURED:
        lines.append("%s — NOTE · %s reads %r, neither measured nor a count, so it is read as measured"
                     % (SAY, CAP_KEY, value[:40]))
    return MEASURED, lines


def parse_token_count(value):
    """A token field's count, or None where it reads `withheld` or is absent."""
    text = str(value or "").strip()
    return int(text) if COUNT_RE.fullmatch(text) else None


def read_ledger_acts(root, slug):
    """The act ids the build's process ledger names, in order, each once; none where it has no ledger."""
    path = act.resolve_acts_dir(root).parents[1] / SIDECAR / ("%s.procs" % slug)
    try:
        text = path.read_bytes().decode("utf-8", "replace")
    except OSError:
        return []
    return list(dict.fromkeys(act.ACT_RE.findall(text)))


@contextlib.contextmanager
def set_record_bound():
    """`ledgers.RECORD_BOUND` at RECORD_BOUND for one read. The admission estimate's 30 s falls back to its ceiling
    when passed; a spend has no fallback, and a cold tag index's `find` measured 218 s on node a (PINNED 2026-12-16)."""
    # ponytail: a module global moved for the read's span, so a second thread reading act records in this process
    # meanwhile gets the longer bound; a bound argument on read_act_records once a second caller needs one
    saved = ledgers.RECORD_BOUND
    ledgers.RECORD_BOUND = max(saved, RECORD_BOUND)
    try:
        yield
    finally:
        ledgers.RECORD_BOUND = saved


def derive_build_spend(root, slug):
    """S2: `{slug, tokens, wall, acts, unrecorded}` over the build's act records, `unrecorded` a list of
    `(act, why)`. ValueError, LookupError or a subprocess error where a record read fails."""
    with set_record_bound():
        rows = ledgers.read_act_records(root, slug)
    tokens = wall = 0
    unrecorded = []
    for row in rows:
        counts = {k: parse_token_count(row.get(k)) for k in ("Tokens-in", "Tokens-out")}
        if None in counts.values():
            unrecorded.append((row["key"], " and ".join("%s %s" % (k, row.get(k) or "absent")
                                                         for k, n in counts.items() if n is None)))
            continue
        tokens += sum(counts.values())
        wall += ledgers.parse_wall_seconds(row.get("Wall")) or 0
    ended = [a for a in read_ledger_acts(root, slug) if (act.read_act(a, root) or {}).get("state") == "ended"]
    if ended:
        # ponytail: `Act` is no field read_act_records keeps, so each record is shown once more, and only when
        # an ended act needs matching; one read keeping `Act` once ledgers.ACT_FIELDS carries it
        recorded = set()
        for row in rows:
            for line in ledgers.run_record_cli(root, ["show", row["key"]], RECORD_BOUND).splitlines():
                m = ledgers.FIELD_RE.match(line.strip())
                if m and m.group(1) == "Act":
                    recorded.add(m.group(2).strip())
                    break
        unrecorded += [(a, "ended with no act record") for a in ended if a not in recorded]
    return {"slug": slug, "tokens": tokens, "wall": wall, "acts": len(rows), "unrecorded": unrecorded}


def render_spend_row(spend):
    return "%s — %s · %d tokens · %s · %d act(s)" % (SAY, spend["slug"], spend["tokens"], act.render_wall(spend["wall"]),
                                                    spend["acts"])


def derive_nearest_rank(values, q):
    """The nearest-rank `q` quantile of `values`, which hold at least one."""
    ordered = sorted(values)
    return ordered[max(1, math.ceil(q * len(ordered))) - 1]


def read_build_status(root, slug):
    """The status the build index rendered into the build's README, `**Build status:** <status>`; None where none."""
    path = pathlib.Path(root) / lifecycle.read_memory_root(root) / "builds" / slug / "README.md"
    try:
        m = STATUS_RE.search(path.read_bytes().decode("utf-8", "replace"))
    except OSError:
        return None
    return m[1] if m else None


def derive_spend_trend(root):
    """S3: `(0, lines)`: a row per build with act records, the trend over the CLOSED ones and the key's line."""
    builds = pathlib.Path(root) / lifecycle.read_memory_root(root) / "builds"
    rows, closed = [], []
    for folder in sorted(p for p in builds.iterdir() if p.is_dir()) if builds.is_dir() else []:
        # ponytail: a folder holding no act record's file, the record kind's home glob, is never queried, so the
        # trend pays one `find` per build with acts rather than one per build
        if not any(folder.glob("build/*-act-*.md")):
            continue
        spend = derive_build_spend(root, folder.name)
        if not spend["acts"]:
            continue
        rows.append(render_spend_row(spend))
        if read_build_status(root, folder.name) == "CLOSED":
            closed.append(spend["tokens"])
    cap, notes = read_spend_cap(root)
    lines = notes + rows
    if closed:
        p90 = derive_nearest_rank(closed, 0.9)
        lines.append("%s — trend · %d closed build(s) · p50 %d · p90 %d" % (SAY, len(closed),
                                                                          derive_nearest_rank(closed, 0.5), p90))
        evidence = "the evidence suggests %d" % p90
    else:
        lines.append("%s — trend · 0 closed build(s)" % SAY)
        evidence = "no closed build has act records yet"
    lines.append("%s — %s · %s; the owner sets it" % (CAP_KEY, MEASURED, evidence) if cap == MEASURED
                 else "%s — %d · set by the owner" % (CAP_KEY, cap))
    return 0, lines


def check_spend_recorded(root, slug):
    """S4: `(exit, lines)`: 1 with one `unrecorded` line per act whose spend went unrecorded, or with a cap set
    while `trace.cost` reads `none`; 0 otherwise."""
    cost, lines = read_spend_policy("trace.cost", root, "tokens+wall")
    cap, notes = read_spend_cap(root)
    lines += notes
    if cost == "none":
        if cap != MEASURED:
            return 1, lines + ["%s — cap unenforceable · trace.cost none" % SAY]
        return 0, lines + ["%s — not recorded · trace.cost none" % SAY]
    try:
        spend = derive_build_spend(root, slug)
    except READ_ERRORS as exc:   # deny by default: spend that cannot be read is not known to be recorded
        return 1, lines + ["%s — unrecorded · every act · the act records were not read: %s" % (SAY, exc)]
    lines += ["%s — unrecorded · %s · %s" % (SAY, a, why) for a, why in spend["unrecorded"]]
    return (1, lines) if spend["unrecorded"] else (0, lines + [render_spend_row(spend)])


def run_spend_driver(root, slug):
    """`(exit, lines)` of the unattended driver's `--exhausted <slug> --by spend-cap` run in `root`."""
    sh = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
    p = subprocess.run([hosts.resolve_bash(sh), str(sh), "--exhausted", slug, "--by", "spend-cap"], cwd=str(root),
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=DRIVER_BOUND)
    return p.returncode, (p.stdout + p.stderr).strip().splitlines()


def check_spend_cap(root, slug):
    """S5: `(exit, lines)`: under a count the build's spend reaching it prints `cap reached` and ends the build
    through the driver, whose exit and lines follow; under `measured` nothing. A read failure raises."""
    cap, lines = read_spend_cap(root)
    if cap == MEASURED:
        return 0, lines
    spend = derive_build_spend(root, slug)
    if spend["tokens"] < cap:
        return 0, lines
    lines.append("%s — cap reached · %s · %d of %d" % (SAY, slug, spend["tokens"], cap))
    rc, said = run_spend_driver(root, slug)
    return rc, lines + said


# ------------------------------------------------------------------------------------------ the fixture
#: the spec's builds fx, gy and hz, spelled as the slug grammar admits a build folder: three letters at least
FX, GY, HZ = "tFx", "tGy", "tHz"
FX_BUILDS = {FX: "CLOSED", GY: "CLOSED", HZ: "OPEN"}
#: each planted act `(build, name, usage, duration_ms)`: fx 41200 tokens over 1h12m, gy 88010 over 2h40m, hz 4000
#: over 1m00s and one act whose result carries no usage, so both token fields read `withheld`
FX_ACTS = ((FX, "a", {"input_tokens": 20000, "output_tokens": 600}, 2400000),
           (FX, "b", {"input_tokens": 20000, "output_tokens": 600}, 1920000),
           (GY, "a", {"input_tokens": 80000, "output_tokens": 8010}, 9600000),
           (HZ, "a", {"input_tokens": 3000, "output_tokens": 1000}, 60000),
           (HZ, "w", None, 60000))
FX_FURTHER = {"input_tokens": 1000, "output_tokens": 500}   # AC3's further act, 1500 tokens
#: each planted break, the arm's red: AC2 for a spend counting withheld fields as zero, AC3 for a cap check that
#: never runs `--exhausted`
PLANTS = {"withheld-zero": "a spend that counts withheld fields as zero",
          "cap-silent": "a cap check that never runs --exhausted"}


@contextlib.contextmanager
def set_plant(plant):
    g = globals()
    saved = {n: g[n] for n in ("parse_token_count", "run_spend_driver")}
    if plant == "withheld-zero":
        g["parse_token_count"] = lambda value: saved["parse_token_count"](value) or 0
    elif plant == "cap-silent":
        g["run_spend_driver"] = lambda root, slug: (0, [])
    try:
        yield
    finally:
        g.update(saved)


def run_fixture_git(repo, *args):
    p = subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args], cwd=str(repo),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    if p.returncode:
        raise ValueError("git %s exited %d: %s" % (" ".join(args[:2]), p.returncode, p.stderr.strip()[-300:]))
    return p.stdout.strip()


def write_fixture_files(repo, files):
    for rel, text in files.items():
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text, encoding="utf-8", newline="\n")


def write_fixture_act(repo, top, build, name, usage, ms):
    """One act's pending record, ended, and its act record through `act.write_act_record`: `(act, exit, lines)`."""
    a = act.derive_act_id("fx", "%s-%s" % (build, name), "2026-01-01")
    session = "fx-%s-%s" % (build, name)
    act.write_act_pending({"act": a, "item": "item.build.unit", "work-order": "k·task-sha none", "harness": "claude-code",
                           "session": session, "node": "fx", "cause": "k", "epoch": "none",
                           "transcript": "claude-code:%s" % session, "state": "ended"}, str(repo))
    result = top / ("%s.json" % a)
    result.write_text(json.dumps(dict({"duration_ms": ms}, **({"usage": usage} if usage else {}))), encoding="utf-8")
    rc, lines = act.write_act_record(a, str(result), build, str(repo))
    return a, rc, lines


def run_fixture(plant=None):
    """AC1 to AC3 over a scratch repository under the host temp directory: `spend: PASS`, exit 0, or one
    `spend: FAIL` line per failure, exit 1; 2 where the tree holds no driver conf to copy."""
    import tempfile
    bad, seen = [], []

    def check(case, ok, got=""):
        seen.append(case)
        print("%s: %s · %s%s" % (SAY, "ok" if ok else "FAIL", case, "" if ok else " · %s" % (got,)), flush=True)
        if not ok:
            bad.append(case)

    for k in [k for k in os.environ if k.startswith(("GIT_", "GOV_"))]:
        del os.environ[k]
    root = next((d for d in (HERE, *HERE.parents) if (d / ".git").exists()), None)
    confs = {n: root / n for n in (".unattended.conf", ".memory-tree.conf")} if root else {}
    if not confs or not all(p.is_file() for p in confs.values()):
        print("%s: fixture · unarmed · no tree above %s holds both driver confs to copy" % (SAY, HERE.as_posix()))
        return 2
    if plant:
        print("%s: fixture · plant %s · %s" % (SAY, plant, PLANTS[plant]))
    top = pathlib.Path(tempfile.mkdtemp(prefix="sp-"))   # a short name: git paths under it stay short on Windows
    repo = top / "r"
    try:
        with set_plant(plant):
            tree = launch.resolve_kit_dir("memory-tree", "gov_record.py", HERE)
            files = {".memory-tree.conf": confs[".memory-tree.conf"].read_text(encoding="utf-8"),
                     ".unattended.conf": confs[".unattended.conf"].read_text(encoding="utf-8")
                     + '\nSPEC_TOKENS_CLI=""\nRUN_CLAIMS="off"\n',
                     "%s/%s/record-kinds.toml" % (HERE.parent.name, tree.name):
                         (tree / "record-kinds.toml").read_text(encoding="utf-8"),
                     "memory/builds/%s/RUN.md" % HZ: "# %s run\n\n## Run facts\nphase: BUILDING\nbase: %s\n"
                                                     "witness: %s\nmode: slug\n" % (HZ, "0" * 40, "0" * 40)}

            def write_build(slug, status):
                unit, word = "TOOL-%s-1" % slug, "CLOSED" if status == "CLOSED" else "INPROGRESS"
                write_fixture_files(repo, {
                    "memory/builds/%s/README.md" % slug:
                        "---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: TOOL\nids: %s\n---\n\n"
                        "# %s\n\n<!-- gen:build-index -->\n**Build status:** %s · 1 unit(s)\n\n<!-- gen:build-units -->\n"
                        "| Unit | Status | Rev | Last change |\n|---|---|---|---|\n"
                        "| [%s — u](spec/2026-01-01-spec-%s.md) | %s | rev-1 | 2026-01-01 |\n"
                        "<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n" % (slug, unit, slug, status, unit, unit, word),
                    "memory/builds/%s/spec/2026-01-01-spec-%s.md" % (slug, unit):
                        "# %s — a unit\n\n**Status:** %s · rev-1 · 2026-01-01 · node a · Tier-2 · base 0123abcd\n"
                        % (unit, word)})

            def set_policy(text):
                """The policy file `text` committed with everything else and landed, since `get` reads the landed tip."""
                write_fixture_files(repo, {".governance/policy.toml": text})
                run_fixture_git(repo, "add", "-A")
                run_fixture_git(repo, "commit", "-q", "--no-verify", "--allow-empty", "-m", "policy")
                run_fixture_git(repo, "push", "-q", FX_REMOTE, "main")

            def read_run():
                return (repo / "memory" / "builds" / HZ / "RUN.md").read_text(encoding="utf-8")

            repo.mkdir()
            run_fixture_git(repo, "init", "-q", "--template=", "-b", "main")
            write_fixture_files(repo, files)
            for slug in FX_BUILDS:   # every unit open while its acts are planted: the record door needs an anchor
                write_build(slug, "OPEN")
            run_fixture_git(top, "init", "-q", "--bare", "--template=", str(top / "o.git"))
            run_fixture_git(repo, "remote", "add", FX_REMOTE, (top / "o.git").as_posix())
            set_policy('[trace]\ncost = "tokens+wall"\n')
            run_fixture_git(top / "o.git", "symbolic-ref", "HEAD", "refs/heads/main")
            run_fixture_git(repo, "fetch", "-q", FX_REMOTE)
            run_fixture_git(repo, "remote", "set-head", FX_REMOTE, "main")
            planted = [write_fixture_act(repo, top, *row) for row in FX_ACTS]
            check("the plant wrote each act record through write_act_record",
                  all(rc == 0 and any(ln.startswith("wrote ") for ln in lines) for _a, rc, lines in planted),
                  [(a, rc, lines[-3:]) for a, rc, lines in planted])
            for slug, status in FX_BUILDS.items():
                write_build(slug, status)
            set_policy('[trace]\ncost = "tokens+wall"\n')

            # AC1 — the trend, run as the command the page names
            p = subprocess.run([sys.executable, str(HERE / "spend.py"), "trend"], cwd=str(repo), capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=600)
            got = p.stdout.replace("\r", "").strip().splitlines()
            want = ["spend — %s · 41200 tokens · 1h12m · 2 act(s)" % FX, "spend — %s · 88010 tokens · 2h40m · 1 act(s)" % GY,
                    "spend — %s · 4000 tokens · 1m00s · 2 act(s)" % HZ,
                    "spend — trend · 2 closed build(s) · p50 41200 · p90 88010",
                    "build.spend-cap — measured · the evidence suggests 88010; the owner sets it"]
            check("AC1 trend under measured: a row per build, p50 and p90 of fx and gy only, the suggestion",
                  p.returncode == 0 and got == want, (p.returncode, got, p.stderr[-400:]))

            # AC2 — a withheld record and an ended act with no record refuse the check and the close
            orphan = act.derive_act_id("fx", "hz-orphan", "2026-01-01")
            act.write_act_pending({"act": orphan, "item": "item.build.unit", "work-order": "k·task-sha none",
                                   "harness": "claude-code", "session": "fx-orphan", "node": "fx", "cause": "k",
                                   "epoch": "none", "transcript": "claude-code:fx-orphan", "state": "ended"}, str(repo))
            procs = act.resolve_acts_dir(str(repo)).parents[1] / SIDECAR / ("%s.procs" % HZ)
            procs.parent.mkdir(parents=True, exist_ok=True)
            procs.write_text("".join("1 - 2 - - 2026-01-01T00:00:00Z claude act %s\n" % a
                                     for a in (planted[3][0], orphan)), encoding="utf-8")
            rc, lines = check_spend_recorded(str(repo), HZ)
            unrec = [ln for ln in lines if ln.startswith("spend — unrecorded · ")]
            check("AC2 check hz prints two unrecorded lines, the withheld record and the ended act, exit 1",
                  rc == 1 and len(unrec) == 2 and any(ln.endswith("Tokens-in withheld and Tokens-out withheld")
                                                      for ln in unrec)
                  and "spend — unrecorded · %s · ended with no act record" % orphan in unrec, (rc, lines))
            sh = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
            p = subprocess.run([hosts.resolve_bash(sh), str(sh), "--close", HZ], cwd=str(repo), stdin=subprocess.DEVNULL,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
            out = (p.stdout + p.stderr).replace("\r", "")
            check("AC2 --close hz refuses naming both lines",
                  p.returncode == 1 and "UNATTENDED check 121 FAILED" in out and out.count("spend — unrecorded · ") == 2
                  and "phase: LANDING" not in read_run(), (p.returncode, out[-1500:]))
            set_policy('[trace]\ncost = "none"\n\n[build]\nspend-cap = 5000\n')
            rc, lines = check_spend_recorded(str(repo), HZ)
            check("AC2 a cap set under trace.cost none prints cap unenforceable, exit 1",
                  rc == 1 and "spend — cap unenforceable · trace.cost none" in lines, (rc, lines))

            # AC3 — the same further act under measured ends nothing; under a cap of 5000 it ends the build
            set_policy('[trace]\ncost = "tokens+wall"\n')
            _a, rc, lines = write_fixture_act(repo, top, HZ, "m", FX_FURTHER, 60000)
            check("AC3 under measured the further act's write ends nothing",
                  rc == 0 and not any("cap reached" in ln for ln in lines) and "flow.on-exhausted" not in read_run(),
                  (rc, lines))
            wrote = next((ln.split()[1] for ln in lines if ln.startswith("wrote ")), None)
            if wrote:   # hz back at 4000 before the cap is set
                (repo / wrote).unlink()
            set_policy('[trace]\ncost = "tokens+wall"\n\n[build]\nspend-cap = 5000\n')
            _a, rc, lines = write_fixture_act(repo, top, HZ, "c", FX_FURTHER, 60000)
            rows = [ln for ln in read_run().splitlines()
                    if re.search(r" decision · item flow\.on-exhausted · reason ending (\S+) · .* · cause spend-cap · pick \1$", ln)]
            check("AC3 under a cap of 5000 the write prints cap reached at 5500 and the exhaustion row names its ending",
                  "spend — cap reached · %s · 5500 of 5000" % HZ in lines and len(rows) == 1, (rc, lines, rows))
    except (OSError, ValueError, LookupError, subprocess.SubprocessError) as exc:
        check("the fixture ran", False, exc)
    finally:
        remove_tree(top)
    print("%s: %s — %d case(s) · %d failed" % (SAY, "FAIL" if bad else "PASS", len(seen), len(bad)))
    return 1 if bad else 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"]:
        plant = argv[2] if argv[1:2] == ["--plant"] and len(argv) == 3 and argv[2] in PLANTS else None
        if argv != ["--fixture"] and plant is None:
            print("usage: python spend.py --fixture [--plant %s]" % "|".join(PLANTS), file=sys.stderr)
            return 2
        import spend   # the module `act` imports, so a plant patches the code the write runs
        return spend.run_fixture(plant)
    try:
        root = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=60).stdout.strip() or os.getcwd()
        if argv == ["trend"]:
            rc, lines = derive_spend_trend(root)
        elif len(argv) == 2 and argv[0] == "check":
            rc, lines = check_spend_recorded(root, argv[1])
        else:
            print("usage: python spend.py trend | check <slug> | --fixture [--plant <break>]", file=sys.stderr)
            return 2
    except READ_ERRORS as exc:
        print("%s — refused · %s" % (SAY, exc), file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
