# TOOL-aLoweredFloor-4 — the leak shapes leg reads its broken copy over the row's own members, so the launcher above the bar no longer decides three cases

**Status:** CLOSED · rev-2 · 2026-12-02 · node a · Tier-2 · base d6688718 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aLoweredFloor-4-1-probe.md](../build/2026-12-02-build-TOOL-aLoweredFloor-4-1-probe.md) | research | — |
| [2026-12-02-build-TOOL-aLoweredFloor-4-2-acceptance-ledger.md](../build/2026-12-02-build-TOOL-aLoweredFloor-4-2-acceptance-ledger.md) | journal | — |
| [2026-12-02-build-TOOL-aLoweredFloor-4-3-acceptance-ledger.md](../build/2026-12-02-build-TOOL-aLoweredFloor-4-3-acceptance-ledger.md) | journal | — |
| [2026-12-02-build-TOOL-aLoweredFloor-4-red-fix-3.md](../build/2026-12-02-build-TOOL-aLoweredFloor-4-red-fix-3.md) | red-fix | — |
| [2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md](../build/2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md) | journal | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 |
| [2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md) | research | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 |
| [2026-12-02-prompt-TOOL-aLoweredFloor-4-revision.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-4-revision.md) | research | — |
| [2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md) | diff-review | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 |

<!-- /gen:spec-records -->

## 1. Goal

`leak shapes (every leftover ends within its bound)` reds on three safety cases whenever the bar is
started by a native program, and passes when a shell starts it. The cause is a process above the
whole bar, which the cases never planted. This unit limits the broken copy's dry run to the
processes of its own row, so the leg returns one verdict whoever starts the bar, and its red line
names the reading that spared a process.

## 2. Scope (IN)

- **S1** — The broken copy's dry run in `run_case` reads a process table limited to the row's
  oracle members and the reading helper itself. The healthy dry run, the watchers and every other
  read keep the whole table. Observed by AC1, AC6 and AC7.
- **S2** — One helper source, `MEMBERS_ONLY`, limits the table of the kit it is handed. It is the
  only place the limit is written, and the dry run and the red line's reading both run under it.
  Observed by AC2 and AC3.
- **S3** — A stub arm, `check_members_only`, starts that helper with this process as its one
  member, and reds when the helper lists any other process. Observed by AC2 and AC3.
- **S4** — The red line names its cause. `render_spared` writes, for each protected process the
  broken dry run did not name, whether the oracle lists it, the dry run's reason, the broken
  copy's verdict, reason and identity source, and the healthy copy's verdict and reason. Where the
  broken reason names a process by closing step 2, the line adds that process's image and its own
  reading. Observed by AC4 and AC5.
- **S5** — The two new function names are re-rendered into the symbol map. Observed by AC8.
- **S6** — The three cases are run under a native parent before the change and after it, and both
  outputs are kept in the unit's acceptance ledger. Observed by AC6.

## 3. Non-goals (OUT)

- A hold, a re-tier, an exclusive slot, a serial retry, an exemption or a raised `ceiling` for the
  leg in `tools/gate-legs.json`. The leg stays in the pool at its tier.
- `owner.py` and `tether.py`. Rule 8 and closing step 2 read as they do today. Whether rule 8
  should give a stub above a Git Bash child that child's verdict changes what the kit ends in
  production, so it is the owner's question and not this unit's fix. The edge below hands it off.
- Any row of `CASES`, `SHAPES` or `TRUTHS`: what a case plants, how it starts it, what its break
  edits, and the verdict it wants.
- `tools/run-gates/profile_bar.py` and the runner's re-exec in `tools/run-gates/run-gates.sh`.
  A change there would only move the stub out of this leg's sight.
- The one-read poll of rev-1, with `read_named` and `check_breaks`. Five probes under load and in
  a full pool never reproduced a red it would have cured, so it is not owed.
- The healthy dry run's poll in `run_case`, and `Fixture.check_dry_run`, which needs the whole
  table to see a process named outside the oracle.
- The shape row `monitor-until-loop`, red once in four bars with `the shape's members did not end
  within 30 s (PINNED)`. It is another row with another message. It is the main loop's to file as an ask
  if the close bar shows it again.
- TOOL-aTetheredBrood-48, TOOL-aTetheredBrood-49 and TOOL-aTetheredBrood-50, the open asks on
  other rows of this leg.
- `help/process-cleanup.md`. It names the leg only through `leak_shapes.py --list`, whose output
  this unit does not change.

### Edges

- **hands-off** external — In production a leftover that stands under a Git Bash stub left by an
  `exec` beneath a native parent is held `UNSURE` by closing step 2 for as long as that stub
  lives. §4 measures it. Whether rule 8 of `owner.py` should cover that stub is asked of the
  owner as a backlog ask, which the main loop files with this spec's evidence.

## 4. Design

### Where the code was read

The code was read at `4f234f56`, the head of the build branch. The blobs are
`tools/process-monitor/leak_shapes.py` at `dad16624`, `tools/process-monitor/owner.py` at
`a75a7b4f`, `tools/process-monitor/tether.py` at `4db00d70` and `tools/run-gates/run-gates.sh` at
`2f2ce0a6`.

| Fact | Where |
|---|---|
| Rule 8 takes an unread row with no msys pid for a stub only when a child reads `windows` and carries an msys pid | `tools/process-monitor/owner.py@a75a7b4f:949` |
| Every other unread row is `UNSURE` by rule 8a | `tools/process-monitor/owner.py@a75a7b4f:951` |
| Closing step 2 turns a `LEFTOVER` into the verdict of the nearest `KEPT`, `LIVE` or `UNSURE` row above it | `tools/process-monitor/owner.py@a75a7b4f:967` |
| The walk above a row follows every live parent edge to the top of the table | `tools/process-monitor/owner.py#scan_kin` |
| A row with no evidence of this repository's owners, read from a real environment, is `FOREIGN` by rule 1, and `FOREIGN` holds nothing in step 2 | `tools/process-monitor/owner.py@a75a7b4f:930` |
| A Git Bash image that the shell's list lacks reads `unread` with no msys pid | `tools/process-monitor/owner.py@a75a7b4f:753` |
| A sweep takes its table and its identities through `owner.read_process_table`, looked up at call time | `tools/process-monitor/tether.py#build_readers`, `tools/process-monitor/owner.py#read_identities` |
| The runner replaces itself by `exec` when its `$0` does not open with a slash | `tools/run-gates/run-gates.sh@2f2ce0a6:117` |
| The profiler starts the runner as `[bash, RUNNER]`, a path that opens with a drive letter | `tools/run-gates/profile_bar.py@738be99f:520` |
| The broken copy's dry run is one `sweep --dry-run` of the scratch kit | `tools/process-monitor/leak_shapes.py@dad16624:1282` |
| The red line names only the spared pids | `tools/process-monitor/leak_shapes.py@dad16624:1285` |
| A planted process is started by a starter that has ended, and a live owner's call is not | `tools/process-monitor/leak_shapes.py#Fixture.add_plant`, `tools/process-monitor/leak_shapes.py#Fixture.run_call` |
| The oracle lists every live member of the row's job, owners included, helpers and console hosts left out | `tools/process-monitor/leak_shapes.py#JobOracle.read_members` |
| The stub arms that already run inside the leg | `tools/process-monitor/leak_shapes.py#check_rereads`, `tools/process-monitor/leak_shapes.py#check_handoffs` |

### The cause

A Git Bash process that calls `exec` on another Git Bash program is replaced in place when its
Windows parent is itself a Git Bash process. When its Windows parent is a native program, the
old process stays alive as a stub so that parent can wait on it. That stub is a `bash.exe` under
Git's `usr` folder that the shell's process list lacks, so it reads `unread` with no msys pid.
Its child is a Git Bash process, not a native one, so rule 8 does not take it for a stub and rule
8a answers `UNSURE`.

The profiler is a native program. It starts Git's `bin/bash.exe`, a native wrapper, which starts
the runner, and the runner's first act is the `exec` cited above. The stub that `exec` leaves
stands above every process of the bar.

The chain was measured by a read-only probe on node a on 2026-12-02 (PINNED). The probe printed
the reader's own ancestry with each row's identity source and verdict, once started from a shell
and once started as `[bash, "-c", 'exec bash -c "$1"', "_", <the reader>]` by a native python.

| Start | Row above the reader | Source | msys pid | Verdict |
|---|---|---|---|---|
| native python, wrapper, `exec` | the `usr` `bash.exe` that called `exec` | `unread` | none | `UNSURE`, `8a no reader's answer for its environment could be taken` |
| native python, wrapper, `exec` | Git's `bin/bash.exe` wrapper | `windows` | none | read from its own environment |
| shell, `exec` | no stub: the `exec` replaced the process | — | — | — |
| either | the `usr` `bash.exe` waiting on a native python | `unread` | none | rule 8, its native child's verdict |

**Why a shell-started bar does not meet the hold.** Two different stubs stand above a bar. The
one both starts share is the stub that waits on a native child, and rule 8 gives it that child's
verdict. The wrapper `bin/bash.exe` is native and readable, and it carries no evidence of the
fixture's registry, so it is `FOREIGN` by rule 1. The stub that reads `UNSURE` exists only under
a native parent, because only there does `exec` leave one. Probe 4 of the probe record ran the
same one-leg bar from a shell and was green.

**Why three cases.** In the healthy copy the protected processes of `sibling-session`,
`owner-alive` and `reused-owner-pid` are `LIVE` by rule 3. Each break makes them `LEFTOVER`, and
step 2 then walks above them. They are the three cases whose protected processes are started by
a call of a live owner, so they keep a live parent chain through the worker to the top of the
table. Every other case plants through `Fixture.add_plant`, whose starter has ended, or ends the
shell above its process, so the walk finds nothing above.

The judgement is pure, so the cause was also read without a process. Six synthetic rows were
handed to `derive_ownership`: a native python, an unread `bash.exe` with no msys pid, a Git Bash
child, a native python, a second native python as the reader, and a process of a registered
session whose owner is gone. Over all six rows the last reads `UNSURE`, `step 2 process 2 above
it is UNSURE`. Over the reader and that process alone it reads `LEFTOVER`, `6a the owner of its
session is gone` (PINNED, node a, 2026-12-02).

### The measured before-figure

| Run | Started by | Verdict | Red rows |
|---|---|---|---|
| three bars of aDietedBar's leg table | the profiler | fail, 11 of 14 breaks | the three cases |
| bar `20261202T105051Z-330` | the profiler | fail | the three cases |
| probe 4, a one-leg bar | a shell | pass, 3 breaks, 125 s (PINNED) | none |
| probe 5, the leg in a 234-leg bar | a shell | pass, 14 breaks, 324 s (PINNED) | none |
| probe 6, the three cases as a one-leg bar | the profiler | fail, 37 s (PINNED) | the three cases |
| probe 7, probe 6 again | the profiler | fail, 52 s (PINNED) | the three cases |

All figures are PINNED, node a, 2026-12-02. The first row is from
`memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-legs.tsv`. The others are from
`memory/builds/aLoweredFloor/build/2026-12-02-build-TOOL-aLoweredFloor-4-1-probe.md`. UNVERIFIED:
that each of the first four bars was started by the profiler. The probe record reads them so,
and this spec did not re-read their launch.

The after-figure this unit expects: the leg's log in a bar started by
`tools/run-gates/profile_bar.py` ends `leak-shapes: ok` with `14 case(s), 14 break(s)` and
`0 red`. It is DERIVED at the close bar. The leg's seconds are not expected to fall. A case that
reds at its broken read ends early, so a green leg runs longer than the red one did.

### The limit (S1, S2)

One helper source, placed beside `MODULE`. It runs after `GATE`, which imports `os` and `sys`.

```python
# The kit's process table, limited to the pids handed in and this process. It goes before another source.
MEMBERS_ONLY = """
kit, inside = sys.argv[1], {os.getpid(), *map(int, filter(None, sys.argv[2].split(",")))}
sys.path.insert(0, kit)
import owner
whole = owner.read_process_table
owner.read_process_table = lambda *a, **k: [r for r in whole(*a, **k) if r["winpid"] in inside]
del sys.argv[1:3]
"""
```

`tether.py` and `owner.py` both reach the table through the module attribute, so one assignment
limits the sweep's table, the identity read's second table and every later read of that process.
The helper imports `owner` from the kit it is handed, which for the broken read is the scratch
copy, so the break is still the code that judges.

`Fixture.run_tether` and `Fixture.scan_dry_run` each gain one keyword, `inside=None`:

```python
    def run_tether(self, *argv, kit=KIT, env=None, inside=None):
        lead = (MODULE,) if inside is None else (MEMBERS_ONLY + MODULE, kit, ",".join(map(str, inside)))
        proc = self.run_gated(*lead, os.path.join(kit, "tether.py"), *argv, "--root", self.root, env=env,
                              helper=True)
```

`scan_dry_run` passes its `inside` through to `run_tether` and is otherwise unchanged. In
`run_case`, the non-drill branch becomes:

```python
        inside = sorted(fix.oracle.read_members())
        named = fix.scan_dry_run(session, kit, inside)
        hit = [pid for pid in protected if named.get(pid) == "dry run"]
        if set(protected) - set(hit):
            raise RowRed("the broken copy spares " + render_spared(fix, kit, protected, named, inside))
```

The assertion is the one the leg makes today: every protected process is named with the reason
`dry run`. The members are read once, before the dry run. No process of the row starts between
that read and `@ready`, because the watchers are added after it.

The limit cuts the worker out of the table, so the live owner has no row above it, and the walk
of step 2 ends inside the row. Everything the cases plant is a member, so every rule a break
edits still reads the rows it reads today.

### The red line (S4)

A second source, placed beside `MEMBERS_ONLY` and run after it, prints the broken copy's reading
of every row it was left:

```python
READING = """
import json, tether
common, root = sys.argv[1:3]
rows = owner.read_process_table()
idents, blind = owner.read_identities(rows)
verdicts = owner.derive_ownership(rows, idents, owner.read_registry(common), {
    "common_dir": common, "keep": tether.read_owner_conf(root)["keep"], "self": os.getpid()}, blind)
print(json.dumps({r["winpid"]: [r["image"], *verdicts.get(r["winpid"], ("no verdict", None, "no read"))[::2],
                                (idents.get(r["winpid"]) or {}).get("source", "none")] for r in rows}))
"""
```

One module function, placed before `run_case`:

```python
def render_spared(fix, kit, protected, named, inside):
    """Each protected pid the broken dry run `named` gave no dry run reason: listed or ENDED by the oracle,
    the dry run's reason, the reading of `kit` over `inside`, the healthy copy's verdict and reason, and
    the process a step 2 reason names, with its image and its own reading."""
    listed, none = fix.oracle.read_members(), ["?", "no verdict", "no read", "none"]
    proc = fix.run_gated(MEMBERS_ONLY + READING, kit, ",".join(map(str, inside)), fix.common, fix.root,
                         helper=True)
    try:
        broken = json.loads(proc.communicate(timeout=TETHER_BOUND_S)[0].strip().splitlines()[-1])
    except (subprocess.TimeoutExpired, ValueError, IndexError):
        proc.kill()
        broken = {}
    try:
        healthy = fix.read_verdicts()[0]
    except RowSkipped:
        healthy = {}
    out = []
    for pid, born in sorted(protected.items()):
        if named.get(pid) == "dry run":
            continue
        above = re.search(r"step 2 process ([0-9]+) above", broken.get(str(pid), none)[2])
        out.append("%d %s, the dry run says %r, the broken copy reads %s, the healthy copy reads %s (%s)%s" % (
            pid, "listed" if listed.get(pid, (None,))[0] == born else "ENDED", named.get(pid),
            "%s %s (%s) source %s" % tuple(broken.get(str(pid), none)),
            *healthy.get(pid, ("no verdict", None, "no read"))[::2],
            "; above it %s reads %s %s (%s) source %s" % (above.group(1), *broken.get(above.group(1), none))
            if above else ""))
    return "; ".join(out)
```

A reading that cannot be taken never turns the red row into NOT EXERCISED or into a second
error. The row then reads `no verdict (no read)`.

These substrings are the anchors of the §6 probes. The builder keeps each one verbatim, standing
once in the file: `if r["winpid"] in inside]` and `fh.write(text.replace(case.old, case.new))`.

### The stub arm (S3)

`check_members_only`, placed after `check_pool_tops` and called on the line after it in `main`,
under the same `args.check or args.shape` condition. It starts no fixture:

```python
def check_members_only():
    """One `(row, red)`: MEMBERS_ONLY before a tail that prints its pid and the table it is left, started
    with this process as its one member. It may list this process and itself, and nothing else."""
    tail = 'print(os.getpid(), *sorted(r["winpid"] for r in owner.read_process_table()))\n'
    out = subprocess.run([sys.executable, "-c", "import os, sys\n" + MEMBERS_ONLY + tail, KIT, str(os.getpid())],
                         capture_output=True, text=True, timeout=CALL_BOUND_S).stdout.split()
    want = sorted({os.getpid(), int(out[0])}) if out and out[0].isdigit() else None
    red = "" if want and out[1:] == [str(p) for p in want] else \
        "expected this process and the helper, and read %s" % (" ".join(out[1:]) or "nothing")
    print("members-only limits\t%s" % ("RED: " + red if red else "ok: %d process(es) listed" % len(want)))
    return [("limits", red)]
```

It answers `[(row, red)]`, as `check_rereads` does. It costs one python start and one table
read, about a second (DERIVED at AC2).

The arm is what guards the limit in a shell-started bar. There no stub stands above the leg, so
a helper that stopped limiting would leave all fourteen cases green.

### What the check does not check

- The broken copy is no longer asked about the world above the row. A break that would spare a
  protected process only because of a row outside the oracle is read as naming it. That is the
  world every case was written in: under a shell start every row above the leg is `FOREIGN` or
  takes a `FOREIGN` child's verdict, and holds nothing.
- The healthy dry run and the watchers still read the whole table. A healthy copy that ended a
  protected process because of a row outside the row's members still reds the case.
- `check_members_only` proves the helper limits the table of one process. It does not prove
  that the limit clears a hold. AC6 observes that, and only on a host where a native parent
  leaves the stub.
- AC6's start is this spec's own scaffold, not the profiler. The close's bar through the
  profiler is the observation of the real launch.
- A process of the row that starts after the members are read is outside the limit. None starts
  there today.
- `render_spared` reads both copies after the dry run it explains. Its verdicts can differ from
  what the dry run read.
- On a POSIX host `exec` leaves no stub, so the limit changes no verdict there. The POSIX half
  of the leg is not run on node a.

### Inventory

The functions `check_members_only` and `render_spared`, each graded by the lexicon's
`py.function` cell, which answered OK for both through
`python tools/lexicon/lexicon.py --suggest <name> --as py.function`. The module constants
`MEMBERS_ONLY` and `READING`, the keyword `inside`, and the printed row prefix `members-only`,
for which the lexicon declares no cell.

### Files touched (estimate)

- `tools/process-monitor/leak_shapes.py`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator with `--write`

Also this unit's acceptance ledger in this build's `build/` folder.

### Alternatives rejected

Each candidate is listed with the test it could lose.

- **A change to rule 8 so a stub above a Git Bash child takes that child's verdict.** It would
  lose if a production process that is held today were then ended. It changes what the kit ends
  for every adopter, which the brief gives to the owner and never to a silent pick. It is not
  needed to make the leg launcher-proof, so it is the edge of §3 and not a fork of this unit.
  Not tested here: testing it means building it.
- **The fixture starting the live owner with no process above it.** It would lose on three
  readings of the code, and did. `run_case` keeps the owner's `Popen` for its asks and for the
  check that the live session itself was not ended, and a cut-off owner has no such handle. On
  Linux the worker is a subreaper (`tools/process-monitor/leak_shapes.py#TreeOracle`), so an
  orphaned owner is handed back to the worker and stays under the same chain. And it changes how
  a case starts what it plants, which is a non-goal. Rejected by reading, not built.
- **Reading `derive_ownership` over the members directly, in place of a dry run.** It would lose
  nothing on the three cases, and it loosens the assertion: the case would stop asking the sweep
  whether it names the process. Rejected for that.
- **Limiting the healthy dry run as well.** `Fixture.check_dry_run` aborts the run when a sweep
  names a process outside the oracle, and a limited table cannot see one.
- **A hold, an exclusive slot or a serial retry for the leg.** Each is a coverage or tier move.
  The brief refuses it, and the build README's first rule asks it of the owner with evidence.
- **The one-read poll of rev-1.** Probes 1 to 5 of the probe record ran the cases under 16 CPU
  hogs, under a bar's environment and inside a 234-leg pool, and none printed a `spares` line.

## 5. Production-readiness checklist

- security: N/A — no write path, surface or grant changes. The limit lives in a helper the leg
  starts for its own scratch copy. No shipped module is edited.
- perf / scale: the stub arm adds about a second to the leg. The broken read costs what it costs
  today plus one job listing. The leg's `ceiling` of 600 s (PINNED) is not edited.
- error / empty / loading states: a blind broken dry run is still NOT EXERCISED through
  `Fixture.scan_dry_run`. A reading `render_spared` cannot take prints `no verdict (no read)`.
- observability: the red row names each spared process's reading under both copies and the
  process that held it, which two builds lacked when they tried to diagnose this line.
- risks: one of the eleven other cases could read differently over the members alone. AC7 is
  the observation, and it runs before the close.
- testing: `check_members_only` inside the leg, AC3's staged break of it, AC4's stub probe of
  the red line, AC5's live planted violation and AC6's run under a native parent.
- migration: N/A — no stored shape changes.
- user docs: N/A — `help/process-cleanup.md` names only `leak_shapes.py --list`, which does not
  change.

## 6. Acceptance criteria

Each probe runs from the worktree root on node a. `$S` is an absolute directory under the run's
scratch. A probe that starts live fixtures runs only while no bar, lander or suite holds the node.
A fenced block under a bullet is run with its two-space indent removed.

`cut` writes a copy of `leak_shapes.py` into `$S` with one text replaced and its kit path pinned
to the real kit, and leaves the original untouched. With the mode `arm` it calls the copy's
`check_members_only` alone. With any other mode it runs the copy with that mode:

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
arm = ("import sys; sys.path[:0] = [%r, %r]; import leak_shapes_cut as cut; "
       "sys.exit(1 if [r for r in cut.check_members_only() if r[1]] else 0)" % (kit, scratch))
sys.exit(subprocess.run([sys.executable, "-c", arm] if mode == ["arm"] else [sys.executable, copy, *mode]).returncode)
EOF
}
```

- **AC1** — When this probe runs, it prints `1 1 0` and exits 0: `run_case` hands the members to
  the broken dry run, calls `render_spared` once, and leaves the healthy read whole.

  ```bash
  python - <<'EOF'
  import ast, sys
  src = open("tools/process-monitor/leak_shapes.py", encoding="utf-8").read()
  fn = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "run_case")
  calls = [c for c in ast.walk(fn) if isinstance(c, ast.Call)]
  got = (sum(ast.unparse(c.func) == "fix.scan_dry_run" and len(c.args) == 3 for c in calls),
         sum(ast.unparse(c.func) == "render_spared" for c in calls),
         sum(ast.unparse(c.func) == "fix.check_dry_run" and len(c.args) != 1 for c in calls))
  print(*got)
  sys.exit(0 if got == (1, 1, 0) else 1)
  EOF
  ```

  Red when: the broken dry run still reads the whole table, so the probe prints `0 0 0`.
- **AC2** — When
  `python -c "import sys; sys.path.insert(0, 'tools/process-monitor'); import leak_shapes; sys.exit(1 if [r for r in leak_shapes.check_members_only() if r[1]] else 0)"`
  runs, it prints `members-only limits`, a TAB and `ok: 2 process(es) listed`, and exits 0.
  Red when: the helper lists a process that is neither the caller nor itself, or lists nothing.
  figure: 2 is PINNED by the arm's design, the caller and the helper.
- **AC3** — When `cut 'if r["winpid"] in inside]' ']' arm` runs, its output holds
  `members-only limits`, a TAB and `RED: expected this process and the helper`, and it exits 1.
  Red when: the arm cannot fail, so a helper that limits nothing still prints `ok`.
- **AC4** — When this probe runs, it prints one line that holds `7 listed`, `the broken copy
  reads python.exe UNSURE (step 2 process 2 above it is UNSURE) source windows`, `the healthy
  copy reads LIVE (3 a live ancestry to its owner)` and `above it 2 reads bash.exe UNSURE (8a
  stub) source unread`, and exits 0.

  ```bash
  python - <<'EOF'
  import json, sys, types
  sys.path.insert(0, "tools/process-monitor")
  import leak_shapes
  told = json.dumps({"7": ["python.exe", "UNSURE", "step 2 process 2 above it is UNSURE", "windows"],
                     "2": ["bash.exe", "UNSURE", "8a stub", "unread"]})
  fix = types.SimpleNamespace(
      common="c", root="r", oracle=types.SimpleNamespace(read_members=lambda: {7: (1, "python.exe")}),
      run_gated=lambda *a, **k: types.SimpleNamespace(communicate=lambda timeout: (told + "\n", None)),
      read_verdicts=lambda: ({7: ("LIVE", None, "3 a live ancestry to its owner")}, {}))
  line = leak_shapes.render_spared(fix, "kit", {7: 1}, {}, [7])
  print(line)
  want = ("7 listed", "the broken copy reads python.exe UNSURE (step 2 process 2 above it is UNSURE) source windows",
          "the healthy copy reads LIVE (3 a live ancestry to its owner)",
          "above it 2 reads bash.exe UNSURE (8a stub) source unread")
  sys.exit(0 if all(w in line for w in want) else 1)
  EOF
  ```

  Red when: the line names a pid and no reading, or drops the process step 2 names.
- **AC5** — When
  `cut 'fh.write(text.replace(case.old, case.new))' 'fh.write(text)' --case reused-owner-pid`
  runs, the broken copy is the healthy kit, and the `case reused-owner-pid` line reads
  `RED: the broken copy spares`, then a pid, `listed`, `the broken copy reads` with an image, a
  verdict, a reason and a source, and `the healthy copy reads` with a verdict and a reason. It
  exits 1.
  Red when: a break that breaks nothing passes over the limited table, so the case reads `ok`.
  cost: about 60 s (DERIVED), one live case.
  permission: it starts live fixtures, so it is the main loop's to run.
- **AC6** — When this probe runs at the commit before this unit's, the three `case` lines read
  `RED: the broken copy spares` and it prints `under-stub exit 1`. When it runs at this unit's
  commit, the three lines read `ok`, the last leg line reads `3 case(s), 3 break(s)` and it
  prints `under-stub exit 0`. Both outputs stand in the unit's acceptance ledger.

  ```bash
  python - <<'EOF'
  import subprocess, sys
  sys.path.insert(0, "tools/process-monitor")
  import owner
  inner = "'%s' tools/process-monitor/leak_shapes.py --case sibling-session owner-alive reused-owner-pid; exit $?" % (
      sys.executable.replace("\\", "/"))
  code = subprocess.run([owner.resolve_shell()[0], "-c", 'exec bash -c "$1"', "_", inner]).returncode
  print("under-stub exit", code)
  sys.exit(code)
  EOF
  ```

  Red when: after the change a case still reads `the broken copy spares`, and the line's
  readings say what held it.
  cost: about 1 min red and about 3 min green.
  permission: it starts live fixtures, so it is the main loop's to run.
  fixture: the scaffold was run on node a with a reader in the leg's place, and the stub above
  it read `UNSURE` by rule 8a. It was not run with the leg. If the run before the change is
  green, the scaffold does not reproduce the red, this criterion cannot go red, and S1 rests on
  the close's bar alone.
- **AC7** — When `python tools/process-monitor/leak_shapes.py --check` runs alone at this unit's
  commit, it exits 0, its output holds `members-only limits`, a TAB and `ok`, and its last line
  reads `leak-shapes: ok` with `14 case(s), 14 break(s)` and `0 red`. The output stands in the
  unit's acceptance ledger.
  Red when: one of the eleven other cases reads differently over the members alone, or the arm
  is not called by `main`.
  cost: about 5 min.
  permission: the leg's own command, run alone, is the main loop's.
  figure: 14 is DERIVED from `CASES` at observation time.
- **AC8** — When `grep -c '"id": "check_members_only"' memory/map/generated/symbols.json` runs,
  it prints `1`, and the same grep for `render_spared` prints `1`.
  Red when: the symbol map was not re-rendered after the edit.

## 7. Gates

The close runs the merge bar once, push-shaped with the self-tests held, through
`python tools/run-gates/profile_bar.py`. The mechanism counts as firing only from that run's own
output: the leg's log there ends `leak-shapes: ok` with `14 case(s), 14 break(s)` and `0 red`,
and the bar's row for the leg reads pass. A `spares` line in that log is this unit's red, and
its readings go to the owner with it. The legs below are the ones the two edited paths trip.

`leak shapes (every leftover ends within its bound)` · `process-monitor census selftest` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/leak_shapes.py · covers AC2 AC3 · the `members-only` row of `check_members_only`, staged RED by cutting the helper's filter out of a scratch copy, where the helper lists the whole table · none

## 8. Open questions

- **FACT-QUESTION · F1 — What spares the protected processes.** The three cases passed alone and
  redded in every measured bar, and the red line named pids only. The probe was a scratch copy of
  `leak_shapes.py` whose red line also printed each spared pid's reading under both copies. The
  options were (a) a reading that had not settled, (b) a protected process that was ending, and
  (c) a rule that holds the process under any copy, which the case's break does not reach.

  Liveness: the probe's negative was a run with no `spares` line. Probes 1 to 5 were that
  negative, and they decided nothing.

  - RESOLVED (agent, 2026-12-02): (c). Probes 6 and 7 of the record
    `2026-12-02-build-TOOL-aLoweredFloor-4-1-probe` printed the line. Every spared pid read
    `listed`, and the broken copy read `UNSURE (step 2 process 29904 above it is UNSURE)`, a
    reason that does not open `8a`. The process above is a `bash.exe` with no readable
    environment and no msys pid, `UNSURE` by rule 8a under both copies. The rule is closing
    step 2, and §4 is rewritten from it. The fix is not a hold, an exemption or a loosened
    assertion, and it does not edit `owner.py`, so no fork is left for the owner here. The
    production question it uncovers is the edge of §3.
    options: (c) · pick: (c) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-02 · initial draft.
- rev-2 · 2026-12-02 · §1 §2 §3 §4 §5 §6 §7 §8 §10 · F1 resolved (c) on the probe record
  `2026-12-02-build-TOOL-aLoweredFloor-4-1-probe`, by the revision brief
  `2026-12-02-prompt-TOOL-aLoweredFloor-4-revision`. The design is rewritten for the measured
  cause: the broken dry run reads the row's own members. The one-read poll, `read_named` and
  `check_breaks` leave the spec. S1 to S6 and AC1 to AC8 are renumbered and rewritten, the arm
  becomes `check_members_only`, and the red line gains the process step 2 names.

## 10. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "run a helper whose process table is limited to the fixture's own members"`
  ranked name-stem neighbours only, `run_commit`, `build_fixture` and `run_arms` among them, and
  none limits a process table. The seam this unit extends is in the file itself:
  `Fixture.run_gated` and `Fixture.run_tether`, through which every helper of a row already
  runs, the helper source `MODULE`, which `MEMBERS_ONLY` goes before, and the stub arms
  `check_rereads` and `check_handoffs`, whose answer shape `check_members_only` follows.
  `build_readers` in `tools/process-monitor/tether.py` says its reads are injected so a probe can
  drive a tick over tables of its own, and this unit uses the module attribute those reads
  resolve. The brief's reuse list also names `add_protected`, `build_broken_kit`, `scan_kin` and
  `set_protected`. Each was read, and none is edited.
- Recall terms used: owner.py rule 8 stub unread msys_pid set_protected step 2 UNSURE leak_shapes
  broken copy spares scan_kin launcher. The query was
  `python tools/memory-recall/query.py "why does a leftover under a Git Bash exec stub read UNSURE by step 2 when the bar is started by a native program"`.
  It returned TOOL-aTetheredBrood-21, TOOL-aTetheredBrood-41, TOOL-aTetheredBrood-3 and
  TOOL-aTetheredBrood-50, and this build's probe record and revision brief. TOOL-aTetheredBrood-3
  states that a stub takes its native child's final verdict, which agrees with the code read at
  `4f234f56`. None of them names a stub above a Git Bash child.
