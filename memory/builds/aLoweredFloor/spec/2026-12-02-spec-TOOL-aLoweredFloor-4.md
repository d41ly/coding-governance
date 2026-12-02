# TOOL-aLoweredFloor-4 — the leak shapes leg's broken-copy read holds beside its pool neighbours

**Status:** SPECCED · rev-1 · 2026-12-02 · node a · Tier-2 · base d6688718 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aLoweredFloor-4-1-probe.md](../build/2026-12-02-build-TOOL-aLoweredFloor-4-1-probe.md) | research | — |
| [2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md) | research | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 |
| [2026-12-02-prompt-TOOL-aLoweredFloor-4-revision.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-4-revision.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`leak shapes (every leftover ends within its bound)` passes alone and reds inside the merge bar's
pool, each time on the same three safety cases with `the broken copy spares` and a list of pids.
This unit names the cause by a probe, fixes the leg at that cause, and makes the red line carry
its own diagnosis, so the leg returns in the pool the verdict it returns alone.

## 2. Scope (IN)

- **S1** — The cause is named before any code. F1's probe runs the three red cases under load from
  a scratch copy whose red line prints each spared process's reading, and F1's mark records the
  option that reading picks. S2 to S5 are the design of option (a). Another pick is a rev of this
  spec before the build. NOT OBSERVED by a criterion: it is F1's resolution, and its output is
  kept in the unit's acceptance ledger.
- **S2** — `run_case` reads the broken copy's dry run through one new poll, `read_named`, to
  `SETTLE_BOUND_S`, until that dry run names every protected process with the reason `dry run`.
  At the bound the row reds. A broken copy that never names a protected process is red, as today.
  Observed by AC1, AC2, AC4 and AC6.
- **S3** — The red line names its cause. `render_spared` writes, for each protected process the
  last dry run did not name, whether the oracle still lists it, the dry run's own reason, and the
  healthy copy's verdict, rule and identity source. Observed by AC4.
- **S4** — A stub arm, `check_breaks`, stages the poll's rows inside the leg and compares the old
  one-read verdict with the new one row by row. The two differ on exactly one row, the read that
  settles. Observed by AC2 and AC3.
- **S5** — The three new names are re-rendered into the symbol map. Observed by AC7.
- **S6** — The leg is run alone before the change and after it, and both outputs are kept in the
  unit's acceptance ledger. Observed by AC5.
- **S7** — The leg holds beside its pool neighbours. Observed by AC6 under a staged load. Its
  observation in a real bar is NOT OBSERVED by a pass: §7 names the line the close reads.

## 3. Non-goals (OUT)

- A hold, a re-tier, an exclusive slot, a serial retry or a raised `ceiling` for the leg in
  `tools/gate-legs.json`. The leg stays in the pool at its tier.
- `SETTLE_BOUND_S`, `CALL_BOUND_S`, `TETHER_BOUND_S`, `RUN_WALL_S` and `SETUP_AT_ONCE`.
- Any row of `CASES`, `SHAPES` or `TRUTHS`: what a case plants, what its break edits, and the
  verdict it wants.
- `owner.py` and `tether.py`. If F1's probe names a rule of `owner.py` that protects a process
  under every copy, that is option (c) and a rev of this spec, never a silent widening.
- The healthy dry run's poll in `run_case`. It already settles.
- The shape row `monitor-until-loop`, red once in the three bars with `the shape's members did
  not end within 30 s`. It is a different row with a different message, and one reading. It is
  the main loop's to file as an ask if the close bar shows it again.
- TOOL-aTetheredBrood-48, TOOL-aTetheredBrood-49 and TOOL-aTetheredBrood-50, the open asks on
  other rows of this leg.
- `help/process-cleanup.md`. It names the leg only through `leak_shapes.py --list`, whose output
  this unit does not change.

### Edges

none

## 4. Design

### Where the code was read

The code was read at `2df20f37`, the head of the build branch. `leak_shapes.py` is blob `dad16624`,
`owner.py` and `tether.py` are the copies beside it, all under `tools/process-monitor/`.

| Fact | Where |
|---|---|
| The healthy dry run is polled to `SETTLE_BOUND_S` until it names the control and no protected process | `tools/process-monitor/leak_shapes.py@dad16624:1271` |
| The broken copy's dry run is read once | `tools/process-monitor/leak_shapes.py@dad16624:1282` |
| The red line names only the spared pids | `tools/process-monitor/leak_shapes.py@dad16624:1285` |
| A dry run row is parsed as `{pid: why}` from its five-cell lines | `tools/process-monitor/leak_shapes.py#Fixture.scan_dry_run` |
| No watcher runs until after the broken read: the watchers are added after `@ready` | `tools/process-monitor/leak_shapes.py@dad16624:1291` |
| A process whose environment no reader took reads UNSURE with no owner, by rule 8a | `tools/process-monitor/owner.py#derive_ownership` |
| An UNSURE row with no owner that is not a grace old is not printed by a dry run | `tools/process-monitor/tether.py#derive_counts` |
| The stub arms that already run inside the leg | `tools/process-monitor/leak_shapes.py#check_rereads`, `tools/process-monitor/leak_shapes.py#check_handoffs` |

The healthy poll's condition is that no protected process is named `dry run`. A process whose
identity was not read is not named, so that condition is met while a reading is still missing.
The broken read that follows asks the opposite, that every protected process is named, and it
asks once. That asymmetry is the lead F1's probe tests. It is a reading of the code, not a
diagnosis.

### The measured before-figure

All figures are PINNED, node a, 2026-12-02, from aDietedBar's leg table
`memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-legs.tsv` and its measurement
record `memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-bar-measurement.md`.

| Run | Seconds | Verdict | Cases broken | Red rows |
|---|---|---|---|---|
| whole bar | 216.0 | fail | 11 of 14 | the three cases, and the shape `monitor-until-loop` |
| push-shaped bar | 192.7 | fail | 11 of 14 | the three cases |
| final push-shaped bar | 191.0 | fail | 11 of 14 | the three cases |
| alone | not recorded | pass | 14 of 14 | none |

The three cases are `sibling-session`, `owner-alive` and `reused-owner-pid`. The three bars'
leg logs were read for this spec. In each of them `sibling-session` and `owner-alive` spared
five pids and `reused-owner-pid` spared one. The break of each of the three edits how `owner.py`
reads the owner's state, and each case's protected processes are started by a call of the live
fake owner (`tools/process-monitor/leak_shapes.py#add_protected`).

The after-figure this unit expects: in the pool the leg's last line reads `leak-shapes: ok`,
`14 case(s), 14 break(s)` and `0 red`. Its seconds are not expected to fall. A case that reds at
its broken read ends early, and a green case then watches its protected processes for the
fixtures' `PROCMON_OWNER_BOUND_S`, so the leg may run longer than 191.0 s. It stays under its
`ceiling` of 600 s. The figure is DERIVED at the close bar.

### The probe (F1)

`$S` is an absolute directory under the run's scratch. The cut copy was compiled when this spec
was written, at blob `dad16624`, and not run.

```bash
python - "$S" --case sibling-session owner-alive reused-owner-pid <<'EOF'
import os, subprocess, sys
kit = os.path.abspath("tools/process-monitor")
scratch, mode = sys.argv[1], sys.argv[2:]
src = open(os.path.join(kit, "leak_shapes.py"), encoding="utf-8").read()
helper = '''
PROBE = """
kit, common, root = sys.argv[1:4]
sys.path.insert(0, kit)
import json, owner, tether
rows = owner.read_process_table()
idents, blind = owner.read_identities(rows)
verdicts = owner.derive_ownership(rows, idents, owner.read_registry(common), {
    "common_dir": common, "keep": tether.read_owner_conf(root)["keep"], "self": os.getpid()}, blind)
print(json.dumps({p: [verdicts.get(int(p), ("no verdict", None, ""))[0], verdicts.get(int(p), ("", None, ""))[2],
                      (idents.get(int(p)) or {}).get("source", "no identity")] for p in sys.argv[4:]}))
"""


def probe_spared(fix, kit, protected, hit):
    spared = sorted(set(protected) - set(hit))
    listed = fix.oracle.read_members()
    proc = fix.run_gated(PROBE, kit, fix.common, fix.root, *map(str, spared), helper=True)
    broken = json.loads(proc.communicate(timeout=TETHER_BOUND_S)[0].strip().splitlines()[-1])
    healthy = fix.read_verdicts()[0]
    return "; ".join("%d %s: broken copy %s (%s) source %s, healthy copy %s (%s)" % (
        p, "listed" if listed.get(p, (None,))[0] == protected[p] else "ENDED", *broken[str(p)],
        *healthy.get(p, ("no verdict", None, ""))[::2]) for p in spared) + " of %d protected" % len(protected)


def run_case('''
cuts = (("KIT = os.path.dirname(os.path.abspath(__file__))", "KIT = %r" % kit),
        ("sorted(set(protected) - set(hit)))", "probe_spared(fix, kit, protected, hit))"),
        ("\ndef run_case(", helper))
for old, new in cuts:
    assert src.count(old) == 1, "the cut %r stands %d times" % (old, src.count(old))
    src = src.replace(old, new)
copy = os.path.join(scratch, "leak_shapes_probe.py")
with open(copy, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(src)
load = [subprocess.Popen([sys.executable, "-c", "while True: pass"]) for _ in range(os.cpu_count())]
try:
    code = subprocess.run([sys.executable, copy, *mode]).returncode
finally:
    for one in load:
        one.kill()
        one.wait()
print("load", len(load), "exit", code)
EOF
```

### The poll (S2)

One module function, placed after `check_settled`:

```python
def read_named(read, protected, render, bound=SETTLE_BOUND_S):
    """`read()`, a dry run's `{pid: why}`, again each tick until it names every pid of `protected`
    with the reason dry run; that read. At `bound` s a RowRed carries what `render` writes of the last."""
    return read_until(read, lambda named: all(named.get(p) == "dry run" for p in protected),
                      "the broken copy spares a protected process", render=render, bound=bound)
```

In `run_case`, the non-drill branch becomes:

```python
        read_named(lambda: fix.scan_dry_run(session, kit), protected,
                   lambda named: render_spared(fix, protected, named))
        fix.print_line("break of %s: the broken copy named the protected process %s with the reason dry run, "
                       "and ended nothing" % (case.guard, " ".join(map(str, sorted(protected)))))
```

The `hit` list and the one-read `raise RowRed("the broken copy spares %s" …)` are deleted. The
check after it, that every protected process and the control are still alive, stays as it is.

`all()` over an empty `protected` cannot be reached: `run_case` reds a fixture that holds no
protected process before the healthy poll.

The first read that names every protected process returns, so a case that is green today makes
the one read it makes today. A read that lacks a name costs one more `sweep --dry-run` per tick,
up to 30 s.

### The red line (S3)

One module function, placed beside `read_named`:

```python
def render_spared(fix, protected, named):
    """Each protected pid the dry run `named` gave no dry run reason: listed or ENDED by the oracle, the
    dry run's own reason, and the healthy copy's verdict, rule and identity source."""
    listed = fix.oracle.read_members()
    try:
        verdicts, idents = fix.read_verdicts()
    except RowSkipped:
        verdicts, idents = {}, {}
    return "; ".join("%d %s, the dry run says %r, the healthy copy reads %s (%s) from source %s" % (
        pid, "listed" if listed.get(pid, (None,))[0] == born else "ENDED", named.get(pid),
        *verdicts.get(pid, ("no verdict", None, "no read"))[::2], idents.get(pid, {}).get("source", "none"))
        for pid, born in sorted(protected.items()) if named.get(pid) != "dry run")
```

A blind healthy read is caught, so a red row never turns into NOT EXERCISED on its way out. The
row then reads `no verdict (no read)`.

The red row reads `the broken copy spares a protected process within 30 s; it last read` and
then one clause per spared pid. The row and its verdict are the ones the leg prints today. The
message gains the bound and the readings.

### The stub arm (S4)

`check_breaks`, placed after `check_handoffs` and called on the line after it in `main`, under
the same `args.check or args.shape` condition. It drives `read_named` over a stub read that
answers the row's worlds in order and stays on the last, with `bound=1` and
`render=lambda named: str(sorted(p for p in protected if named.get(p) != "dry run"))`.

| Row | Protected | The stub's reads | Old, one read | New | Reads |
|---|---|---|---|---|---|
| `named-at-once` | 7 | `{7: "dry run"}` | pass | pass | 1 |
| `settles` | 7 | `{}`, then `{7: "dry run"}` | red | pass | 2 |
| `never-named` | 7 | `{}` | red | red naming `[7]` | more than 1 |
| `other-reason` | 7 | `{7: "in its grace"}` | red | red naming `[7]` | more than 1 |
| `one-of-two` | 7 and 8 | `{7: "dry run"}` | red | red naming `[8]` | more than 1 |

The arm computes the old verdict itself, from the row's first read by today's expression,
`set(protected) - {p for p in protected if first.get(p) == "dry run"}`. A row is red when the
new verdict, the old verdict or the count of reads is not the row's, and the arm as a whole is
red when the old and new verdicts differ on any row but `settles`. Each row prints
`break-read <row>`, a TAB, and `ok: old <pass|red>, new <pass|red> after <n> read(s)` or `RED:`
and what it expected. It answers `[(row, red)]`, as `check_rereads` does.

The three red rows each wait out `bound=1`, and `settles` one tick, so the arm adds about 4 s
to every run of the leg (DERIVED from `SETTLE_TICK_S` and the bound).

These substrings are the anchors of the §6 probes. The builder keeps each one verbatim, standing
once in the file: `all(named.get(p) == "dry run" for p in protected)` and
`fh.write(text.replace(case.old, case.new))`.

### What the check does not check

- A broken copy that names a protected process for less than a tick and then stops is not
  caught either way: the poll returns at the first read that names them all. The healthy poll
  has the same tolerance.
- The poll does not read the healthy dry run again after the broken one passes. A process that
  both copies would name by then passes the case. The watch loop that follows reds it, because
  the healthy watcher would end it.
- A reading that stays missing for 30 s still reds the row. The line then says so, and that is a
  finding about the reader under load, not a flake of the poll.
- `render_spared` reads the healthy copy at the bound, later than the dry run it explains. Its
  verdict can differ from what the broken copy read.
- `check_breaks` proves the poll over stub reads. It does not start a process, and it does not
  prove that load is what delays a real reading. AC6 stages that, and the close observes it.
- AC6's load is CPU load from this unit's own processes. It is not the pool's neighbours, which
  also start processes and read the process table.

### Inventory

The functions `read_named`, `render_spared` and `check_breaks`, each graded by the lexicon's
`py.function` cell, which answered OK for all three through
`python tools/lexicon/lexicon.py --suggest <name> --as py.function`. The printed row prefix
`break-read`, for which the lexicon declares no cell.

### Files touched (estimate)

- `tools/process-monitor/leak_shapes.py`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator with `--write`

Also this unit's acceptance ledger in this build's `build/` folder.

### Alternatives rejected

- **A hold, an exclusive slot or a serial retry for the leg.** Each is a coverage or tier move.
  The brief refuses it, and the build README's first rule asks it of the owner with evidence.
- **Dropping an unread process from the protected set.** That is a loosened assertion: the case
  would stop asking the broken copy about a process it planted.
- **Tightening the healthy poll to wait for every identity instead.** It does not cover a
  reading that is missing on the later read only, and it adds a verdict read per tick to all
  fourteen cases. The broken read is where the one-read verdict stands.
- **Polling inside `Fixture.scan_dry_run`.** Its callers ask different conditions of the same
  read, so the condition belongs to the caller, as it does for the healthy poll.

## 5. Production-readiness checklist

- security: N/A — no write path, surface or grant changes. Every process the fixtures start
  stays inside its row's oracle.
- perf / scale: a green case makes the reads it makes today. The stub arm adds about 4 s to the
  leg, and a row at its bound adds up to 30 s. The leg's `ceiling` of 600 s is not edited.
- error / empty / loading states: a blind broken dry run is still NOT EXERCISED through
  `Fixture.scan_dry_run`. A blind healthy read inside `render_spared` is caught and printed as
  `no verdict (no read)`.
- observability: the red row names each spared pid's reading, which two builds lacked when they
  tried to diagnose this line.
- risks: the poll could pass a break that names a process only transiently. §4 states it, and
  the watch loop after the poll is the backstop. A poll bound over the fixtures' grace cannot
  end anything here, because no watcher runs before `@ready`.
- testing: `check_breaks` inside the leg, AC3's staged break of it, AC4's live planted violation
  and AC6's load run.
- migration: N/A — no stored shape changes.
- user docs: N/A — `help/process-cleanup.md` names only `leak_shapes.py --list`, which does not
  change.

## 6. Acceptance criteria

Each probe runs from the worktree root on node a. `$S` is an absolute directory under the run's
scratch. A probe that starts live fixtures runs only while no bar, lander or suite holds the node.
A fenced block under a bullet is run with its two-space indent removed.

`cut` writes a copy of `leak_shapes.py` into `$S` with one text replaced and its kit path pinned
to the real kit, runs the copy with the mode it is given, and leaves the original untouched:

```bash
cut() { python - "$S" "$@" <<'EOF'
import os, subprocess, sys
kit = os.path.abspath("tools/process-monitor")
scratch, old, new, mode = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
src = open(os.path.join(kit, "leak_shapes.py"), encoding="utf-8").read()
for a, b in (("KIT = os.path.dirname(os.path.abspath(__file__))", "KIT = %r" % kit), (old, new)):
    assert src.count(a) == 1, "the cut %r stands %d times" % (a, src.count(a))
    src = src.replace(a, b)
copy = os.path.join(scratch, "leak_shapes_cut.py")
with open(copy, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(src)
sys.exit(subprocess.run([sys.executable, copy, *mode]).returncode)
EOF
}
```

- **AC1** — When this probe runs, it prints `1 0` and exits 0: `run_case` calls `read_named`
  once, and the one-read red is gone.

  ```bash
  python - <<'EOF'
  import ast, sys
  src = open("tools/process-monitor/leak_shapes.py", encoding="utf-8").read()
  fn = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "run_case")
  calls = [ast.unparse(c.func) for c in ast.walk(fn) if isinstance(c, ast.Call)]
  print(calls.count("read_named"), src.count('"the broken copy spares %s"'))
  sys.exit(0 if (calls.count("read_named"), src.count('"the broken copy spares %s"')) == (1, 0) else 1)
  EOF
  ```

  Red when: the broken copy's dry run is still judged by one read, so the probe prints `0 1`.
- **AC2** — When
  `python -c "import sys; sys.path.insert(0, 'tools/process-monitor'); import leak_shapes; sys.exit(1 if [r for r in leak_shapes.check_breaks() if r[1]] else 0)"`
  runs, it prints five `break-read` lines, each `ok`, with `settles` reading
  `old red, new pass after 2 read(s)` and the other four reading the same verdict old and new.
  It exits 0.
  Red when: a row's old or new verdict is not its table row's, or the two differ on a row other
  than `settles`.
  figure: the five rows are PINNED by §4's table.
- **AC3** — When
  `cut 'all(named.get(p) == "dry run" for p in protected)' 'True' --shape wait-replacement` runs,
  its output holds `break-read never-named`, a TAB and `RED:`, and it exits 1.
  Red when: `check_breaks` is not called by `main`, or its rows cannot fail, so the copy prints
  no `RED:` on a `break-read` line.
  cost: about 45 s, one live shape beside the arm.
  permission: it starts live fixtures, so it is the main loop's to run.
- **AC4** — When
  `cut 'fh.write(text.replace(case.old, case.new))' 'fh.write(text)' --case reused-owner-pid`
  runs, the broken copy is the healthy kit, and the `case reused-owner-pid` line reads
  `RED: the broken copy spares a protected process within 30 s; it last read`, then a pid,
  `listed`, and `the healthy copy reads` with a verdict, a rule and a source. It exits 1.
  Red when: a break that breaks nothing passes through the poll, so the case reads `ok`, or the
  red line names a pid and no reading.
  cost: about 90 s, one live case and a dry run each tick.
  permission: it starts live fixtures, so it is the main loop's to run.
- **AC5** — When `python tools/process-monitor/leak_shapes.py --check` runs alone at the commit
  before this unit's and again at this unit's commit, both runs exit 0, both last lines read
  `leak-shapes: ok` with `14 case(s), 14 break(s)` and `0 red`, and both outputs stand in the
  unit's acceptance ledger.
  Red when: the change reds a row that is green alone today, or either output is missing.
  cost: about 5 min each.
  permission: the leg's own command, run alone, is the main loop's.
  figure: 14 is DERIVED from `CASES` at observation time.
- **AC6** — When this load probe runs, it prints `load <N> exit 0`, the three case lines read
  `ok`, and the last line reads `3 case(s), 3 break(s)`:

  ```bash
  python - <<'EOF'
  import os, subprocess, sys
  load = [subprocess.Popen([sys.executable, "-c", "while True: pass"]) for _ in range(os.cpu_count())]
  try:
      code = subprocess.run([sys.executable, "tools/process-monitor/leak_shapes.py", "--case",
                             "sibling-session", "owner-alive", "reused-owner-pid"]).returncode
  finally:
      for one in load:
          one.kill()
          one.wait()
  print("load", len(load), "exit", code)
  sys.exit(code)
  EOF
  ```

  Red when: a case reads `RED: the broken copy spares a protected process within 30 s`, and the
  line's readings say why.
  cost: about 4 min.
  permission: it starts live fixtures under load, so it is the main loop's to run.
  figure: N is DERIVED at observation time by `os.cpu_count()`.
  fixture: the same probe is F1's rung 1 when run before the change. If F1's rung 1 did not
  reproduce the red, this criterion cannot go red either, and S7 rests on the close's bar alone.
- **AC7** — When `grep -c '"id": "read_named"' memory/map/generated/symbols.json` runs, it
  prints `1`, and the same grep for `render_spared` and for `check_breaks` prints `1` each.
  Red when: the symbol map was not re-rendered after the edit.

## 7. Gates

The close runs the merge bar once, push-shaped with the self-tests held, through
`python tools/run-gates/profile_bar.py`. The mechanism counts as firing only from that run's own
output: the leg's log there ends `leak-shapes: ok` with `14 case(s), 14 break(s)` and `0 red`,
and the bar's row for the leg reads pass. A `spares` line in that log is this unit's red, and
its readings go to the owner with it. The legs below are the ones the two edited paths trip.

`leak shapes (every leftover ends within its bound)` · `process-monitor census selftest` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/leak_shapes.py · covers AC2 AC3 · the `break-read` rows of `check_breaks`, staged RED by cutting the poll's condition to `True` in a scratch copy, where `never-named` reds · none

## 8. Open questions

- **FACT-QUESTION · F1 — What spares the protected processes in the pool.** The three cases pass
  alone and red in every measured bar. The red line names pids only, so the cause is not on
  record. The probe below is the main loop's to run, once no bar holds the node. It writes one
  scratch copy of `leak_shapes.py` whose red line also prints, for each spared pid, whether the
  oracle still lists it, a second reading by the broken copy itself, and the healthy copy's
  reading. It builds no arm of this fork.

  The probe is the script under `### The probe (F1)` in section 4.

  Rung 1 is the command as written. Rung 2, taken only when rung 1 prints no `spares` line, is the same
  command with `--check` in place of the three case names.

  The observation that decides it is the `the broken copy spares` line of a red case:

  - (a) Every spared pid reads `listed`, and the broken copy's second reading is `LEFTOVER`, or
    `UNSURE` with a reason that opens `8a`. The one-read dry run met a reading that had not
    settled. The fix is §4 as written.
  - (b) A spared pid reads `ENDED`. The case protected a process that was ending. The fix is in
    `add_protected`'s poll, by a rev of this spec.
  - (c) A spared pid reads `listed`, and the broken copy's second reading is `KEPT`, `LIVE`,
    `FOREIGN`, or `UNSURE` with a reason that does not open `8a`. A rule holds in the pool that
    the case's break does not reach. The reason's leading rule number names it. The fix is
    written from that rule by a rev of this spec, and where it would be a hold, an exemption or
    a loosened assertion it is the owner's to approve.

  A line that mixes readings takes the last option it matches, (c) over (b) over (a).

  Liveness: the probe's negative is a run with no `spares` line. That run decides nothing. It is
  never read as option (a), and it does not say the leg is fixed. If neither rung reproduces the
  red, the fork goes to the owner with both outputs.

  Recommendation: (a), if the reading shows it. The lead in §4 and the leg's earlier reds under
  load, which read `8a no reader's answer for its environment could be taken`, both point there.
  The spared counts argue against it: five of five in two cases, in three bars of three, is
  steadier than a race usually is.

## 9. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 10. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "read a fixture's verdict again each tick until it settles within a bound"`
  ranked name-stem neighbours only, `read_text`, `read_policy_value` and `run_fixture_git` among
  them, and none places a read in time. The seam this unit extends is in the file itself:
  `read_until`, the poll TOOL-aTetheredBrood-46 made the factory of every deadline in
  `tools/process-monitor/leak_shapes.py`, and the stub arms `check_rereads` and `check_handoffs`,
  whose row shape `check_breaks` follows. That unit's spec states the gap this one closes, in its
  own words: the broken copy's dry run stays a single read. Its section on the cases also
  diagnosed an earlier `the broken copy spares` red of `nohup-live-session` as a shell that is
  alive under any copy, which is option (c)'s class and the reason F1 keeps it open.
- Recall terms used: leak_shapes read_settled read_until unread UNSURE broken copy spares dry run
  tether sweep SETTLE_BOUND_S REREADS oracle. The query was
  `python tools/memory-recall/query.py "why does leak shapes fail in the pool with the broken copy spares, and how was an unread environment settled before"`.
  It returned TOOL-aTetheredBrood-46, TOOL-aTetheredBrood-44, TOOL-aTetheredBrood-47 and
  TOOL-aTetheredBrood-50, and this build's brief. None of them disagrees with the code read at
  `2df20f37`.
