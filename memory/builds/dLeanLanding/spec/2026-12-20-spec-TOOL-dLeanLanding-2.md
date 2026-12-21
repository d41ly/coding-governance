# TOOL-dLeanLanding-2 — the bar names the unit of every warned file from one history walk

**Status:** CLOSED · rev-2 · 2026-12-21 · node d · Tier-2 · base 8350e9ec · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLeanLanding-2-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLeanLanding-2-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLeanLanding-2-deviation-1.md](../build/2026-12-20-build-TOOL-dLeanLanding-2-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dLeanLanding-2-deviation-2.md](../build/2026-12-20-build-TOOL-dLeanLanding-2-deviation-2.md) | deviation | — |
| [2026-12-20-build-TOOL-dLeanLanding-2-widen-2.md](../build/2026-12-20-build-TOOL-dLeanLanding-2-widen-2.md) | widen | — |
| [2026-12-20-build-TOOL-dLeanLanding-2-widen-3.md](../build/2026-12-20-build-TOOL-dLeanLanding-2-widen-3.md) | widen | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md) | log | TOOL-dLeanLanding-1 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 TOOL-dLeanLanding-5 |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-request.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-request.md) | research | TOOL-dLeanLanding-1 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md) | research | TOOL-dLeanLanding-1 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 |
| [2026-12-21-prompt-TOOL-dLeanLanding-2-fold-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-2-fold-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-2-fold.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-2-fold.md) | research | — |
| [2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md](../reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md) | diff-review | TOOL-dLeanLanding-1 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 |

<!-- /gen:spec-records -->

## 1. Goal

The bar answers every warned subject's `grown by` unit from one Python process, which loads the
spec paths once and walks each subject's history in a small pool. Today it starts one process per
distinct subject, and each loads the whole spec map again: 126 subjects cost about six minutes a
bar, green bars included (DERIVED, the design record
`2026-12-20-build-TOOL-aDietedBar-2-landing-cost-design`, section 5 U2).

## 2. Scope (IN)

- **S1** — A many-path form of the routed-commits walk, `read_newest_units(repo, rev_range, paths)`,
  which loads the conf, the families and the spec map once and answers each path in its own walk.
  Observed by AC1.
- **S2** — Each path keeps its own outcome: a unit, no unit, or its own failure. One bad path spoils
  no other. Observed by AC2.
- **S3** — `scan_leg_warnings` starts one Python process for all its distinct subjects, which travel
  in a file, one per line, and come back one answer line each. Observed by AC3.
- **S4** — Beside an older memory-tree kit, whose module has no many-path form, the same one
  process asks the old single-path verb once per subject, so every answer is today's. Observed by
  AC4.
- **S5** — The `GATE warn` lines, `WARN_N` and the `warn.<k>` rows are byte-identical to today's on
  every path: a kit that does not resolve, a shared load that refuses, and a process that answers
  nothing included. Observed by AC3, AC5, AC6 and AC7.
- **S6** — The run-gates README, the memory-tree README and `help/size-caps.md` say one process
  answers every subject. Observed by AC8.

## 3. Non-goals (OUT)

- No change to which legs' output is read, to the marker grammar, or to the warning text.
- No change to the `--newest-unit <range> [<path>]` verb or to `read_newest_unit`'s answers. The
  attended lander reads that verb.
- No new command-line verb. The runner reaches the kit in-process, as it does today.
- No change to the deviation join, whose own pool is the precedent this unit follows. It is outside
  this build's write set.
- No edit under `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`. This unit needs none.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **hands-off** external — U5 to U7 of the design record, which the owner has not ruled on.
- **consumes-from** external — `commit_trailers.read_commits` and `derive_attribution`, the kit's one
  trailer reader, unchanged.

## 4. Design

### Where the code was read

Every citation was read at BASE `8350e9ec`.

| Fact | Where |
|---|---|
| One Python process per distinct subject, cached in `seen`, the answer read from stdout | `tools/run-gates/run-gates.sh#scan_leg_warnings` |
| The kit is found by the inline resolver, from `KITDIR`, never by literal | `tools/run-gates/run-gates.sh#RKD_PROGRAM` |
| The scan runs after the retries and before the attribution and the watchers' removal | `tools/run-gates/run-gates.sh#run_attribution`, `#remove_wall_watcher` |
| The verb: `--newest-unit <range> [<path>]`, exit 0 with the unit or nothing, a Refusal printed as `routed-commits REFUSED — <why>` at exit 2 | `tools/memory-tree/routed_commits.py#main` |
| Each call loads the conf, the families, the `ls-tree` and the spec map, then walks one path | `tools/memory-tree/routed_commits.py#read_newest_unit` |
| The spec map is one batched blob read | `tools/memory-tree/routed_commits.py#load_spec_paths` |
| Every git call is counted under a lock, so threads may share the runner | `tools/memory-tree/routed_commits.py#run_git` |
| The deviation join walks git logs under `min(PICKAXE_JOBS_MAX, CPUs)` threads | `tools/memory-tree/deviation_join.py#read_row_commits` |
| The deviation join is imported lazily, at call time, inside the function that uses it | `tools/memory-tree/routed_commits.py#check_deviation_join` |
| The memory-tree kit refuses at import where its directory is not inside a git repository | `tools/memory-tree/id_grammar.py#repo_root` |
| The suite slices the function alone, with the resolver beside it | `tools/run-gates/run-gates.test.sh`, block 9e3 |

### The many-path form (S1, S2)

`read_newest_unit` splits into its two halves, and both forms call them:

```python
def load_unit_specs(repo):
    """`(id_map, id_re)` for the tree at HEAD, or None where the conf declares no family."""

def read_path_unit(repo, rev_range, path, id_map, id_re) -> str:
    """The first id a spec defines, walking the non-merge commits of `rev_range` touching `path`
    newest first; '' when none does. A log that cannot be read is a Refusal, as today."""

def read_newest_units(repo, rev_range, paths) -> list:
    """One answer per entry of `paths`, in order: a unit id, '' for none, or the exception that
    path's walk raised. The shared load runs once, and its Refusal is raised from the call."""
```

`read_newest_unit(repo, rev_range, path)` becomes `load_unit_specs` then `read_path_unit`, with the
same answers, the same Refusals and the same git calls as today. Where `load_unit_specs` answers
None, every path of the many-path form answers `''`, as each single call does today.

Each path is walked by its own `git log --no-merges <range> -- :(literal)<path>`, today's argv, in a
thread pool of `min(deviation_join.PICKAXE_JOBS_MAX, os.cpu_count() or 1)` workers.
`read_newest_units` imports the deviation join at call time, as `check_deviation_join` and
`run_selftest` already import it lazily, so the kit's most concurrent git logs stay one fact.
`main` holds no import of that module. Every leg has ended when the scan runs, so the bound
does not read `GATE_JOBS`. The watchers that still run are sleeping loops. The design record's probe
answered 126 subjects in 4.5 s at a bound of 8 (DERIVED,
`2026-12-20-build-TOOL-aDietedBar-2-warn-walk.py`).

A worker catches any exception its path raises and returns it as that path's answer, so one path's
Refusal or error never reaches another's.

### How the subjects travel, and how the answers come back (S3)

The runner's function keeps its first loop and its print loop, and puts one pass between them:

1. It reads `$WORK/warn.rows` once to collect each distinct non-empty subject, in order of first
   sight, into an indexed array. A subject holds no TAB and no newline, since the marker line is cut
   at both.
2. Where there is at least one, it prints them one per line into ONE
   `"$PYBIN" -B -c "$RKD_PROGRAM"'<program>' "$KITDIR"`, run from `$ROOT`, its stdout into
   `$WORK/warn.units`. This is the held selection's idiom, rows on stdin and answers in a scratch
   file the loop reads (`tools/run-gates/run-gates.sh@46be78bb:3448`). Stdin carries the subjects,
   so a space in a path is one byte of its line, and no argument list grows with the count.
3. It reads `$WORK/warn.units`. Each line is `<k><TAB><answer>`, `k` the subject's 1-based place on
   stdin. The answer is today's `got`: a unit id, or `-<TAB><why>`. A line whose `k` is not a place
   in the array is skipped. A subject with no line reads `-<TAB>the attribution did not run`,
   today's text for a process that printed nothing.

The print loop then reads `got` from `seen`, as today, and prints each `GATE warn` line and
`WARN_KEYS` row unchanged. The empty subject still reads `the marker names no subject` with no
process. The function stays self-contained: the program stays inline, and it reads no helper outside
the slice the suite cuts.

### The program's answers (S4, S5)

The program reads stdin's bytes as UTF-8, with `errors="replace"`, split on `\n`. It prints each
answer through `sys.stdout.reconfigure(encoding="utf-8", errors="replace")`, as today. Each row of
this table gives every subject the answer today's per-subject process gives in that case:

| Case | Answer |
|---|---|
| `resolve_kit_dir` raises LookupError | `-<TAB>no memory-tree kit to attribute it: <exc, whitespace squeezed>` |
| the import of `routed_commits` raises | `-<TAB>the attribution failed: <exc, squeezed>` |
| the module has `read_newest_units` | the next three rows |
| the `rev-parse --show-toplevel` `main` runs, or the shared load, raises a Refusal | `-<TAB>the attribution failed: routed-commits REFUSED — <exc>`, squeezed |
| either raises any other exception | `-<TAB>the attribution failed: <exc, squeezed>` |
| a path's answer | a unit as itself; `''` as `-<TAB>no commit touching it names a specced unit`; a Refusal and any other exception as the two rows above |
| the module has no `read_newest_units` | per subject, today's call of `routed_commits.main([... "--newest-unit", "HEAD", subject])` under `redirect_stdout`, and today's three branches on its status and output |

The refused text is built from `routed_commits.SAY`, as `main` prints it. The last row is the older
kit: one process still, today's single-path verb once per subject, and every answer today's. No path
of the table names a unit no walk returned.

### What it does not check

- A subject whose bytes are not UTF-8. Today it travels as an argument; here it is decoded with
  `errors="replace"`, so its walk names a path that may not exist and reads `-`.
- That the named unit grew the file, as today.
- A subject another process changes in git between the walks of two threads. Every walk reads HEAD
  as it stands, as today's processes each did.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `read_newest_units` | Python function | the lexicon's `py.function` cell, verb `read` |
| `load_unit_specs` | Python function | the lexicon's `py.function` cell, verb `load` |
| `read_path_unit` | Python function | the lexicon's `py.function` cell, verb `read` |
| `$WORK/warn.units` | a work-dir file of one bar | none |

### Shared files with the other unit of order 1

`TOOL-dLeanLanding-1` regenerates `memory/map/generated/symbols.json` too, for its new shell
functions. Both units write that one generated file, so the main loop sequences the two renders.

### Files touched (estimate)

- `tools/memory-tree/routed_commits.py`
- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `tools/memory-tree/README.md`
- `help/size-caps.md`
- `memory/map/generated/symbols.json`, rendered by the codebase-map kit's generator with `--write`
- `memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-2-1-acceptance-ledger.md`

### Alternatives rejected

- **One `git log` naming every path, its `--name-only` list mapped to each path.** A path-limited
  log simplifies history at merges where the path is unchanged on one side, so a side branch's
  commit can be pruned for one path's walk and kept in a whole walk. The answers can differ from
  today's, which S5 forbids.
- **Answer the subjects in a serial loop in the one process.** Correct, and the one process already
  saves most of the cost, but each walk then waits for the last. The deviation join's pool is the
  kit's existing answer to the same wait.
- **A new verb, `--newest-units <range>`, reading paths on stdin.** The runner imports the kit
  in-process, so a verb would add a parse and an exit-status contract nobody reads. YAGNI.
- **Detect the older kit by its usage refusal.** An unknown-argument exit is exit 2, the same as a
  Refusal, so the runner could not tell them apart. `getattr` on the module asks the question
  directly.

## 5. Production-readiness checklist

- **security** — Subjects reach git as one `:(literal)` pathspec each, as today, never as an option:
  each follows its own `--`. No subject is written to a tracked file.
- **perf / scale** — One Python start and one spec-map load per bar with a warning, and one
  `git log` per distinct subject under at most eight at once. A bar with no warning starts nothing,
  as today.
- **error / empty / loading states** — Each case of the answers table is today's text, so an operator
  reads the same line for the same cause.
- **observability** — None new. The `GATE warn` line is the record, unchanged.
- **risks** — A per-subject failure that leaked to every subject would hide good answers; the worker
  catches per path, and AC2 reds on a leak. An older kit must never name a wrong unit; AC4 runs one.
- **testing** — The two new arms in section 7, and the probes in section 6, which run the BASE slice
  and this one over one fixture.
- **migration** — None. The older kit's path is the fallback row of the answers table.
- **user docs** — The two kit READMEs and `help/size-caps.md` (S6).

## 6. Acceptance criteria

The commands run from the worktree root, with these names set:

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
W=$(pwd)
SCRATCH=<the run's scratch directory, outside the repository>
R=<a short path under %TEMP%, such as %TEMP%/ll2>
git show 8350e9ec:tools/run-gates/run-gates.sh > "$SCRATCH/base-run-gates.sh"
mkdir -p "$R/base" && git archive 8350e9ec tools | tar -x -C "$R/base"
git init -q "$R/base"
```

`$R/base` is a git repository so that BASE's memory-tree kit imports there: outside one, it refuses
at import, and every subject would read `the attribution failed` under either runner.

**Fixture X** is a repository at `$R/x` built by `routed_commits.build_fixture` with
`set_fixture_conf`: `init`; the two specs `SPEC1` and `SPEC2`; `TOOL-tFix-1: grows the guide`
touching the guide, src/guide.md; `TOOL-tFix-1: a spaced name` touching src/a b.md;
`TOOL-tFix-9: unspecced` touching the unspecced file, src/none.txt; and
`TOOL-tFix-2: newest, elsewhere` touching src/other.txt.

**The slice probe** `$SCRATCH/u2-slice.sh <runner file> <kit dir>` cuts `scan_leg_warnings` and
`RKD_PROGRAM` out of the runner file as block 9e3 cuts them. It plants work-dir copies for two
passing legs, `sizer` and `budget`, each marker's detail `d`. Their subjects are the guide in
both, then src/a b.md, the unspecced file, `roster slot x` and an empty subject. It sets `WORK`,
`names`, `total`, `ROOT=$R/x`, `KITDIR` to the kit dir, and `PYBIN` to `$SCRATCH/countpy.sh`, which
appends one line to `$SCRATCH/pystarts` and runs `$PY`. It runs the function and prints its stdout,
then `WARN_N` and `WARN_KEYS`. `$SCRATCH/pystarts` is removed before each run.

- **AC1** — When a probe imports `routed_commits` from `tools/memory-tree` and calls
  `read_newest_units(X, "HEAD", P)`, with P the guide, the spaced name, the unspecced file and the
  subject `roster slot x`, in that order, it returns `TOOL-tFix-1`, `TOOL-tFix-1` and two empty
  strings, and that list equals `[read_newest_unit(X, "HEAD", p) for p in P]`.
  Red when: a path is answered from another path's walk, or the spaced path is split.
- **AC2** — When the same probe sets `routed_commits.read_commits` to a wrapper that raises
  `ValueError("planted")` for the walk of the unspecced file alone, the call returns a Refusal for that
  entry whose text is `the commit log cannot be read: planted`, and the other three entries equal
  AC1's.
  Red when: the call raises, or one failure turns every entry into a failure.
- **AC3** — When the slice probe runs the worktree runner and then `$SCRATCH/base-run-gates.sh`, both
  with `KITDIR=$W/tools/run-gates`, `diff` of the two outputs is empty, and `wc -l < "$SCRATCH/pystarts"`
  reads 1 for the worktree and 4 for BASE. The worktree's output holds a `GATE warn` line for the
  leg `sizer` naming the guide and `grown by TOOL-tFix-1`, and a line for the unspecced file ending
  `no commit touching it names a specced unit; grown by -)`.
  Red when: the scan starts a process per subject, or a `GATE warn` line or `warn.<k>` row differs.
  figure: 4 is the count of distinct non-empty subjects (DERIVED).
- **AC4** — When the slice probe runs the worktree runner with `KITDIR=$R/base/tools/run-gates`,
  whose sibling memory-tree kit is BASE's and has no `read_newest_units`, its output equals AC3's,
  and `$SCRATCH/pystarts` reads 1.
  Red when: an older kit names a unit the single-path verb does not, or prints a failure for every
  subject.
- **AC5** — When both runners run the slice with `KITDIR` an empty directory under `$SCRATCH`, their
  outputs are equal, every `GATE warn` line holds `no memory-tree kit to attribute it:`, and the
  counts read 1 and 4.
  Red when: an absent kit reads differently from today, or one subject's answer is missing.
- **AC6** — When `.memory-tree.conf` is moved out of `$R/x` and both runners run the slice with
  `KITDIR=$W/tools/run-gates`, their outputs are equal, and each subject reads
  `the attribution failed: routed-commits REFUSED — no .memory-tree.conf at`.
  Red when: a shared refusal reads as no unit, or as a different text.
- **AC7** — When `$SCRATCH/countpy.sh` exits 1 before it runs python, both runners' outputs are
  equal, and each non-empty subject reads `the attribution did not run`.
  Red when: a process that answers nothing leaves a subject without a line, or with a unit.
- **AC8** — When `grep -n "read_newest_units" tools/run-gates/README.md tools/memory-tree/README.md`
  and `grep -n "one python process" help/size-caps.md tools/run-gates/README.md` run, each file
  names the one process and the many-path form.
  Red when: a page still says one python spawn per distinct subject.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `routed-commits selftest` · `policy fixtures` · `govkit selftest` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `docs`

New arm: `tools/memory-tree/routed_commits.py` · covers AC1 AC2 · its `--selftest` gains an arm over the `newestpath` fixture with a spaced path added, asserting the many-path answers equal the single-path ones and that a planted failure of one walk leaves the others; its failing case is the function absent, an AttributeError; at BASE it is red, since the module has no such function · the suite's recorded count, where one is declared
New arm: `tools/run-gates/run-gates.test.sh` · covers AC3 AC4 · a block 9e4 after 9e3, over a stub memory-tree kit under `$HV` whose module has `read_newest_units` returning planted answers, then a second stub without it whose `main` prints a unit, asserting one python start through a counting `PYBIN`, the planted unit on both, and a planted per-path failure on one subject only; its failing case is the scan's single call replaced by today's per-subject call, which starts one process per subject; at BASE the start count reads one per subject and is red · none

Both suites are slow, so the main loop observes each arm RED and GREEN at the close by the probes in
section 6 over the staged break, and runs a suite itself only on the owner's typed opt-in.

## 8. Open questions

- **F1** — One `git log` for every path, or one per path?
  Options. (a) One per path, today's argv, in a bounded pool. (b) One whole log with `--name-only`,
  mapped to each path. (c) One per path, serially. Veto 1 discards (b): history simplification makes
  a path-limited walk differ from a whole one at merges, so S5's identity can fail.
  RESOLVED (agent, 2026-12-20, delegated): (a), the design record's probe having matched all 126
  subjects with it.
  options: (a) > (c) · pick: (a) · admitted-by: principle.p18
- **F2** — How does the runner tell an older kit?
  Options. (a) `getattr(routed_commits, "read_newest_units", None)`, then today's single-path call
  per subject in the same process. (b) Call a new verb and read an unknown-argument exit as an older
  kit. Veto 1 discards (b): exit 2 is also a Refusal, so a refusing new kit would be read as an old
  one.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F3** — What bounds the pool?
  Options. (a) The deviation join's `PICKAXE_JOBS_MAX` capped by the CPU count, imported at call
  time, one fact for the kit's concurrent logs. (b) A new constant of the same value in this module.
  (c) The bar's width, `JOBS`. (c) would run serially under `GATE_JOBS=1`, a rollback for one leg's
  contention that has no bearing after every leg has ended. (b) is a second copy of one fact.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from `2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief`'s
  unit 2 and the design record's U2, grounded at `8350e9ec`.
- rev-2 · 2026-12-21 · §4 · §6 · folded `2026-12-20-build-TOOL-dLeanLanding-2-deviation-1` (AC4's BASE
  tree is a git repository) and `2026-12-20-build-TOOL-dLeanLanding-2-deviation-2` (the lazy import's
  precedent is `check_deviation_join`, not `main`).

## 10. Reuse audit

No reuse scout record names this unit, so the probes ran here. The seams extended are
`tools/memory-tree/routed_commits.py#read_newest_unit` and its verb, split into the shared load and
the per-path walk that both forms call; `tools/run-gates/run-gates.sh#scan_leg_warnings`, whose
per-subject cache `seen` is now filled from one process; and the bounded pool of
`tools/memory-tree/deviation_join.py#read_row_commits`, whose bound this unit imports. For the
per-path isolation of S2 no existing seam fits: that pool surfaces the first worker's exception from
the whole call, by its own docstring, which is the spoiling S2 forbids. The design
record's `2026-12-20-build-TOOL-aDietedBar-2-warn-walk.py` is the measured shape of the many-path
form. The recall query below returned `TOOL-dWitnessedBar-29`, which built the warning scan and the
path form of the verb, and `TOOL-aSparedSpawn-3`, the tail release, both read.

Recall terms used: `leak shapes GATE_JOBS contention serial retry pool width turnstile exclusive gates-green definition of done held ask auto-file newest unit warn attribution`.
