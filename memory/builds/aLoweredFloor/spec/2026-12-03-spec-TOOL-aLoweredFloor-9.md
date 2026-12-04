# TOOL-aLoweredFloor-9 — `--prove-paths` counts every read it cannot see as a gap, and its refusing side is gated

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-2 · base d6688718 · streams tooling · order 7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aLoweredFloor-9-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-aLoweredFloor-9-1-acceptance-ledger.md) | journal | — |
| [2026-12-03-prompt-TOOL-aLoweredFloor-9-brief.md](../prompts/2026-12-03-prompt-TOOL-aLoweredFloor-9-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`py_reads.py --prove-paths` can write a PROVEN row for a leg that read state outside its declared
set: a read outside the root is dropped, a read of the git dir from a linked worktree is dropped,
and a forked child is never recorded. This unit makes each of those a gap, runs the traced leg in
an environment no `GATE_*` or `GIT_*` name retargets, and gates the verb's refusing side. It closes
items M2, M3, M4 and M6 of the closing review
`2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`.

## 2. Scope (IN)

- **S1** — `run_prove_paths` builds ONE environment from the caller's, holding no `GATE_*` or
  `GIT_*` name. Its git calls and the traced leg both start from it. Observed by AC4.
- **S2** — The trace's row translation moves out of `run_prove_paths` into a module-level
  `derive_trace_rows`. A `read` or `list` row outside the root is a gap of kind `read` naming the
  absolute path, unless it sits under an admitted place: `sys.prefix`, `sys.base_prefix`, the system
  temp directory, or the null device itself. Observed by AC1 and AC2.
- **S3** — `run_prove_paths` resolves the git dir and the common git dir once. `derive_trace_rows`
  grades a `read` or `list` row under either as a gap of kind `read` naming the path relative to that
  git dir, before any other rule, so the main checkout and a linked worktree print the same gap.
  Observed by AC1 and AC3.
- **S4** — `TRACE_HOOK` records `os.fork` and `os.forkpty` as a `spawn` row whose argv is the event
  name, and `scan_trace_gaps` grades it through its existing spawn arm as a gap of kind `spawn`.
  Observed by AC1 and AC5.
- **S5** — `py_reads.py`'s selftest gains one plant for each of S2, S3 and S4, with their passing
  cases. Observed by AC1.
- **S6** — `tools/run-gates/run-gates.evidence.test.sh` gains nine arms over the `pp` fixture: six
  refusing arms, one environment arm and two `--paths-check` arms. `FLOOR_ASSERTIONS` rises by 9.
  Observed by AC7 and AC8.
- **S7** — The `--prove-paths` section of `tools/run-gates/README.md` states the stripped
  environment, the out-of-root and git-dir gaps and the fork row, and `KIT_RUN_GATES_VERSION`
  moves. Observed by AC6.
- **S8** — The unit's acceptance ledger records what the pass observed, and that each new arm's run
  is owed to the owner's slow-suite opt-in. NOT OBSERVED: the ledger is the record that answers
  this spec's criteria, graded by memory hygiene's ledger check and not by a criterion here.

## 3. Non-goals (OUT)

- No manifest row gains `reads.paths`. Unit 7's sets stay off, tracked as `TOOL-aLoweredFloor-11`.
- No change to which git forms `check_git_admitted` admits.
- No change to `tools/run-gates/pass_legs.py`, and none to the runner's logic. The only runner
  byte that moves is the `KIT_RUN_GATES_VERSION` line.
- No change to `PATHS_REASONS`, which belongs to TOOL-aLoweredFloor-10.
- No new gap kind. Every new gap is a `read` or a `spawn`, so `scan_trace_gaps`'s closed kinds and
  the README's gap table keep their rows.
- No change to `read_tracked_sources`'s own git environment, which the static walk uses.
- No end-to-end fork run. This Windows node has no `os.fork`; the hook's arm is exercised through
  `sys.audit`.
- No run of the bar, a pass leg or a suite by the pass that builds this unit.

### Edges

- **consumes-from** external — unit 7's built code: the verbs `--prove-paths` and
  `--paths-check`, the trace hook, `scan_trace_gaps` and the `pp` fixture of arms P1 to P5. It is
  on the branch already, so it is a precondition and not a sibling's pending handoff.
- **consumes-from** external — the post-merge full bar, which runs with no reuse mode and is the one
  execution that sees a read no trace saw.

## 4. Design

### Where the code was read

All of `py_reads.py` at blob `4ae8e33b5365`, the same blob at `18ba23293` and at the branch tip
`f2bdee7ed`.

| Fact | Where |
|---|---|
| The traced leg's environment is the caller's, nothing dropped | `tools/run-gates/py_reads.py@4ae8e33b5365:695-696` |
| The git calls' environment drops `GIT_*` only | `tools/run-gates/py_reads.py@4ae8e33b5365:676-680` |
| The inner `derive_rel` and the branch that drops an out-of-root row | `tools/run-gates/py_reads.py@4ae8e33b5365:711-735` |
| The hook's event arms, with no `os.fork` arm | `tools/run-gates/py_reads.py@4ae8e33b5365:468-491` |
| `rev-parse` over location flags is admitted, `--git-dir` and `--git-common-dir` among them | `tools/run-gates/py_reads.py#check_git_admitted`, `tools/run-gates/py_reads.py@4ae8e33b5365:434-435` |
| A spawn that is neither Python nor an admitted git form is a `spawn` gap naming its words | `tools/run-gates/py_reads.py#scan_trace_gaps` |
| A gap removes the leg's row | `tools/run-gates/py_reads.py@4ae8e33b5365:748-749` |
| The selftest's plants and its scratch tool root | `tools/run-gates/py_reads.py#run_selftest` |
| The `pp` fixture's setup and its proving run | `tools/run-gates/run-gates.evidence.test.sh@8d8354e2f559:2226-2242` |
| `other` is a file in the lineage scratch, so `other/b` cannot exist there | `tools/run-gates/run-gates.evidence.test.sh@8d8354e2f559:2246` |
| `gb/f` is tracked in the lineage scratch and outside `pp`'s set | `tools/run-gates/run-gates.evidence.test.sh#build_lin_repo` |
| `FLOOR_ASSERTIONS=372`, one count per executed `ok` or `nope` pair | `tools/run-gates/run-gates.evidence.test.sh@8d8354e2f559:371`, `:438-439` |
| The README's `--prove-paths` section and gap table | `tools/run-gates/README.md@2a356f7bd53a:502-522` |
| `KIT_RUN_GATES_VERSION=1.68` | `tools/run-gates/run-gates.sh@107fa894e339:46` |
| `py_reads.py` and the evidence suite are withheld from adopters; the README ships | `tools/run-gates/kit.toml`, the `project-owned` rules naming each |
| The leg's interpreter is the prover's own, so its prefixes are the prover's | `tools/run-gates/measure_legs.py#derive_leg_argv` |

A probe on node `a` under Python 3.15.2 loaded the hook into a child that imported `decimal` and
called `sys.audit('os.fork')` [PINNED, measured 2026-12-03 by a scratch script, not kept]. The
trace held `read` rows for `.pyc` files and `list` rows under `sys.prefix`, so every proof reads
outside the root, and held no row for the fork event. The same probe measured
`tempfile.gettempdir()` as `C:\Temp`, and `os.path.relpath` of the traced null device against
`os.path.realpath(os.devnull)` as `.` although the two differ in case.

### The environment (S1)

```python
clean = {k: v for k, v in os.environ.items() if not k.startswith(("GATE_", "GIT_"))}
```

`read_git` passes `clean` where it passes `genv` today, and the traced leg's environment is `clean`
plus `PYTHONDONTWRITEBYTECODE`, the trace variable and `PYTHONPATH`, as today. The strip fixes the
named instance; S2 makes every other retargeting variable harmless, since any read it moves outside
the root becomes a gap.

### The row translation (S2, S3)

`derive_rel(path, base)` moves to module level: `path` relative to `base` after `os.path.realpath`
of both, `.` being `base` itself, or None outside it or on another drive. It is the inner function's
body with `base` as a parameter.

`derive_trace_rows(blocks, root, git_dirs, admitted)` returns `(rows, code, gaps)`. `rows` and
`code` are what the loop at the cited lines builds today. `gaps` are `(kind, detail)` pairs in the
shape `scan_trace_gaps` returns. Spawn and module rows are translated as today. A `read` or `list`
row takes the first of these rules that holds.

| Rule | Outcome |
|---|---|
| under an entry of `git_dirs`, tried in order | gap `read`, detail the path relative to that entry |
| inside `root` | a row, root-relative, as today |
| under or equal to an entry of `admitted` | dropped |
| otherwise | gap `read`, detail the absolute real path |

The git-dir rule comes first because a main checkout's git dir is inside the root and a fixture's
git dir is under the temp directory; either later rule would hide it. The root rule comes before the
admitted rule because a scratch root sits under the temp directory.

`run_prove_paths` resolves `git_dirs` with one `read_git("rev-parse", "--git-dir",
"--git-common-dir")` call. Each line is joined onto the root when relative, and the git dir is listed
before the common dir. In a linked worktree the git dir sits under the common dir, so a read of
`<common>/worktrees/<name>/HEAD` and a main checkout's read of `.git/HEAD` both print
`prove-paths: gap · read · HEAD`. A non-zero exit or a line count other than two is a Refusal,
exit 2, before the leg runs.

`admitted` is `(sys.prefix, sys.base_prefix, tempfile.gettempdir(), os.devnull)`. The null device
holds no bytes, so a read of it cannot carry state a key misses. A `subprocess` call with
`DEVNULL` opens it, so without it every leg that silences an admitted git spawn would be unprovable.

`run_prove_paths` passes `gaps` from `derive_trace_rows` ahead of those `scan_trace_gaps` returns.
The `observed` lines still list root-relative reads and listings only.

### The fork row (S4)

`TRACE_HOOK` gains one arm:

```python
elif event in ("os.fork", "os.forkpty"):
    _ROWS[("spawn", json.dumps({"argv": [event], "exe": None, "cwd": os.getcwd()}))] = 1
```

The row is written by the parent, which raised the event, so a child that leaves through
`os._exit` cannot lose it. `scan_trace_gaps` reads the head `os.fork` as neither Python nor git and
returns `("spawn", "os.fork")`, or `("spawn", "os.forkpty")`. That the interpreter raises these two
events under these names on a POSIX node is the audit-events table's claim, UNVERIFIED here.

### The selftest plants (S5)

Each plant runs in `run_selftest`'s scratch directory, with a scratch root and an `admitted` list
the plant passes, so the system temp directory that holds the scratch does not admit the plant.

| Plant | Expectation |
|---|---|
| a read outside the root and outside every admitted entry | gap `read` with the absolute path |
| a read under an admitted entry | no gap and no row |
| a read of the traced spelling of the null device, with `os.devnull` admitted | no gap and no row |
| a read under a git dir inside the root | gap `read · HEAD` |
| a read under a git dir outside the root | the same gap |
| a child interpreter loaded with `render_trace_hook()` that calls `sys.audit('os.fork')` and `sys.audit('os.forkpty')`, its block through `derive_trace_rows` and `scan_trace_gaps` | gaps `spawn · os.fork` and `spawn · os.forkpty` |

The last plant starts one child interpreter, the selftest's only spawn.

### The arms (S6)

A new block after P1 to P5 builds its own lineage scratch. The `pp` setup at the cited lines is
lifted into a shell function `build_pp_repo`, which both blocks call: the scratch, the three copied
siblings, the reader, the helper, `gp/f`, the two rows and the committed proof row. Each refusing arm
makes its change, commits it, checks the committed record holds a `pp` row, runs the verb, asserts,
and returns with `git reset --hard HEAD~1`, which restores the proven state for the next arm.

| Arm | Change | Asserts beside exit 1, `prove-paths: UNPROVEN pp` and no `pp` row after |
|---|---|---|
| R1 | the reader also opens `gb/f` | `prove-paths: gap · read · gb/f` |
| R2 | the reader also lists the root | `prove-paths: gap · list · .` |
| R3 | the reader spawns `git ls-files` with no pathspec | a `spawn` gap naming `ls-files` |
| R4 | the reader spawns `bash -c true` | a `spawn` gap naming `bash` |
| R5 | the row also declares `unused/` | `prove-paths: gap · dead path · unused/` |
| R6 | `gp/f` holds `broken` | the UNPROVEN line names `the leg exited 1` |

R1 reads `gb/f` in place of the review's `other/b`, since `other` is a file in this scratch.

R7 rewrites the reader to open `os.environ.get("GATE_LEGS") or "gp/f"`, commits it, proves it with
`GATE_LEGS` unset, then proves it again with `GATE_LEGS` exported to a file under `$tmp` holding
`fine`. It asserts the second run printed either an UNPROVEN line or a PROVEN line identical to the
first. A leg that read the override would print one read fewer, since the override is admitted by
the temp rule and `gp/f` goes unread.

R8 appends a byte to the reader, commits it, and asserts `--paths-check` prints
`paths: pp · unproven · proof stale`. R9 deletes the `pp` row from the record and asserts
`paths: pp · unproven · no proof row`. Each first asserts `paths: pp · proven` on the restored state,
in the same pair.

Nine pairs, so `FLOOR_ASSERTIONS` rises by 9 from the value the pass reads, with a `RAISED` comment
naming this unit [DERIVED, one per arm R1 to R9].

### The README (S7)

The `--prove-paths` section says the leg runs with every `GATE_*` and `GIT_*` name dropped. The
gap table's `read` row adds a file read or directory listed outside the repository, other than
under the interpreter's prefixes, the system temp directory or the null device, and any read under
the git dir or the common git dir. The `spawn` row adds `os.fork` and `os.forkpty`. The README
ships, so `KIT_RUN_GATES_VERSION` moves one minor step from the value the pass reads.

### What this does not check

- A read that a variable retargets into an admitted place. The temp rule drops it, so S1's strip
  is the guard for the `GATE_*` and `GIT_*` names and nothing guards another name's move into the
  temp directory.
- A read of state another process left under the temp directory or the prefixes.
- A system file the standard library opens outside the prefixes, a time zone or certificate file
  on a POSIX node. It is a gap, so such a leg stays unproven; it is never read as covered.
- A forked child on a node where the events do not fire under these names. The plant raises the
  event itself.
- Anything the trace did not see open, as unit 7's spec lists.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `derive_trace_rows`, module-level `derive_rel` | functions of `py_reads.py` | `py.function`, answered OK by the lexicon's `--suggest` |
| `build_pp_repo` | function of the evidence suite | `sh.function`, answered OK by the lexicon's `--suggest` |
| R1 to R9 | arm labels of the evidence suite | none |

### Rollout

On by default: the next `--prove-paths` run applies every rule. No row exists in
`tools/run-gates/paths-proof.txt`, so no proof goes stale and no key moves.

This unit writes `tools/run-gates/py_reads.py`, which TOOL-aLoweredFloor-10 and
TOOL-aLoweredFloor-12 also write, and the evidence suite, the README and the version line, which
TOOL-aLoweredFloor-8, -10 and -12 also write. It is sequenced and never dispatched beside any of
them.

### Files touched (estimate)

- `tools/run-gates/py_reads.py`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/README.md`
- `tools/run-gates/run-gates.sh`, the version line only
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, since the runner is a watched path

The acceptance ledger goes under the build's `build/` folder.

### Alternatives rejected

- **Strip `GATE_*` and `GIT_*` alone.** The review judged it instance-only: `CODEBASE_MAP_ROOT`,
  `PROCMON_ROOT`, `GOV_SETTINGS_JSON`, `SPEC_TOKENS_CACHE` and `FX_AGENT_ROOT` would still retarget
  a read out of the root unseen.
- **An out-of-root gap with nothing admitted.** The probe above saw every traced import read and
  list under `sys.prefix`, so no leg could prove.
- **New absolute row kinds graded inside `scan_trace_gaps`.** Its plants would still feed it
  synthetic rows, so the translation the review found unexercised would stay unexercised.
- **A fork detected by counting blocks.** A forked child leaving through `os._exit` writes none, and
  one that exits normally masks an untraced Python spawn, the review's own reason.

## 5. Production-readiness checklist

- security: the traced leg now runs in a narrower environment, and the verb writes nothing new. A
  proof stays a claim about one run.
- perf / scale: one `git rev-parse` per proving run, and one child interpreter per selftest run.
- error / empty / loading states: a failed git-dir lookup is a Refusal, exit 2, before the leg runs.
- observability: each new gap prints as a `prove-paths: gap` line with its path.
- risks: more legs end UNPROVEN. That costs the saving and never a verdict, and no leg is proven
  today.
- testing: AC1 to AC6 are probes and selftest plants of the unit's own code. AC7 reads the suite's
  floor, and AC8 is the close's arm run.
- migration: N/A — the proof record's shape does not move, and it holds no row.
- user docs: no page under `help/` describes `--prove-paths`; a search of `help/` for
  `prove-paths`, `paths-proof`, `reads.paths` and `py_reads` finds none. The kit README is the
  operator's reference and S7 keeps it current.

## 6. Acceptance criteria

The fixture probes run in a scratch repository `$F` at a short name under `%TEMP%`, made by
`git init`, with `GOV_NODE` set to `f`. It holds copies of `py_reads.py`, `held_halves.py`,
`measure_legs.py` and `profile_bar.py` under `$F/tools/run-gates/`, and a one-row manifest
`$F/tools/gate-legs.json` for the leg `pp`: argv `python fx/reader.py`, ceiling 60, `reads.paths`
`fx/` and `gp/`. The reader imports `fx/helper.py`, opens `gp/f` and lists `gp/`. Each probe runs
twice: once with `py_reads.py` taken from `git show 18ba23293:tools/run-gates/py_reads.py`, where it
is red, and once from the working tree, where it is green.

- **AC1** — When `python tools/run-gates/py_reads.py --selftest` runs, it exits 0 and its count line
  includes a held plant for each row of section 4's plant table.
  Red when: `derive_trace_rows` drops a read outside the root and every admitted entry, or the hook
  records no row for `os.fork`.
- **AC2** — When the reader also opens this worktree's `AGENTS.md` by its absolute path, and
  `python tools/run-gates/py_reads.py --prove-paths pp` runs in `$F`, it exits 1 and prints
  `prove-paths: UNPROVEN pp` and a `prove-paths: gap · read · ` line naming that file.
  Red when: the verb prints `prove-paths: PROVEN pp`, as it does at `18ba23293`.
  fixture: the worktree sits outside `C:\Temp` and both prefixes on node `a`, PINNED in section 4.
- **AC3** — When the reader also spawns `git rev-parse --git-common-dir` and opens `HEAD` under the
  directory it prints, `python tools/run-gates/py_reads.py --prove-paths pp` run in a linked
  worktree of `$F`, made by `git worktree add`, and in `$F` itself each exit 1 and print the same
  line `prove-paths: gap · read · HEAD`.
  Red when: the linked worktree's run prints PROVEN, as it does at `18ba23293`.
- **AC4** — When the reader opens `os.environ.get("GATE_LEGS") or "gp/f"`, the
  `python tools/run-gates/py_reads.py --prove-paths pp` run with `GATE_LEGS` exported to a file under
  the scratchpad prints the same `prove-paths: PROVEN pp` line as the run with it unset.
  Red when: the exported run counts one read fewer, as it does at `18ba23293`.
- **AC5** — When a child interpreter loads `render_trace_hook()` as its `sitecustomize.py`, with
  `PY_READS_TRACE` set, and calls `sys.audit('os.fork')` and `sys.audit('os.forkpty')`, its trace
  block holds a `spawn` row whose argv is `["os.fork"]` and one whose argv is `["os.forkpty"]`.
  Red when: the block holds neither, as the probe of section 4 saw at `18ba23293`.
- **AC6** — When `grep -c 'os.fork' tools/run-gates/README.md` runs it prints at least 1, and so do
  `grep -c 'common git dir' tools/run-gates/README.md` and `grep -c 'GIT_\*' tools/run-gates/README.md`.
  `git diff HEAD~1 -- tools/run-gates/run-gates.sh` holds one added `KIT_RUN_GATES_VERSION=` line at
  the unit's commit.
  Red when: the README still says the gaps are inside the repository only, or the shipped README
  moved under an unmoved version.
- **AC7** — When `git diff HEAD~1 -- tools/run-gates/run-gates.evidence.test.sh` runs at the unit's
  commit, the `FLOOR_ASSERTIONS=` line it adds is 9 above the line it removes, and a `RAISED` comment
  beside it names TOOL-aLoweredFloor-9.
  Red when: the arms land and the floor does not move, so a deleted arm is unseen.
  figure: 9 is DERIVED, one per arm R1 to R9.
- **AC8** — When the close runs the arms section 7 declares, R1 to R6 each print their `ok` line
  for exit 1, `prove-paths: UNPROVEN pp`, the named gap and no `pp` row in `paths-proof.txt` after a
  committed one; R7 prints its `ok` line for the matching PROVEN lines; R8 and R9 print theirs for
  `proof stale` and `no proof row`.
  Red when: `run_prove_paths` writes the row whatever its gaps, which reds R1 to R6.
  permission: the suite is slow and runs only from the main loop, on the owner's typed opt-in.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC8 · R1 to R6, staged RED by making `run_prove_paths` write the row whatever its gaps · FLOOR_ASSERTIONS raised by 9 for all nine arms
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC8 · R7, staged RED by restoring the caller's environment for the traced leg · none beyond the line above
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC8 · R8 and R9, staged RED by making `read_path_proofs` read every row proven · none beyond the line above

The pass verifies with AC1 to AC7. The close observes each arm RED on its staged break and GREEN
restored, then runs the bar once. The evidence suite is slow and runs only on the owner's typed
opt-in, which the owner left owed on 2026-12-03.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft from the brief
  `2026-12-03-prompt-TOOL-aLoweredFloor-9-brief`, items 1 to 7. Grounded at `f2bdee7ed`.

## 10. Reuse audit

The seams extended are `tools/run-gates/py_reads.py`'s own: the inner `derive_rel`, lifted to
module level, the loop of `run_prove_paths` that becomes `derive_trace_rows`, the existing
`GIT_`-free environment of its git calls, `scan_trace_gaps`'s spawn arm, and `run_selftest`'s
plants. The suite reuses the `pp` fixture of arms P1 to P5, lifted into `build_pp_repo`.
`python tools/codebase-map/reuse_lookup.py "classify a traced read outside the repository root or
under the git dir as a gap"` ranked name stems only, `read`, `git` and `root`, and no classifier of
traced paths; its `read_clean_env` hits build clean environments for fixtures in other kits and are
not reachable from this withheld module. The recall probe returned the closing review's items M2 and
M3, the brief, TOOL-aLoweredFloor-11, and the gotcha `memory/gotchas/inherited-env-retargets-a-check.md`,
whose class S1 and S2 close. The records and the code agree on every term cited here.

Recall terms used: `python tools/memory-recall/query.py "a path proof that drops reads outside the root or under the git dir, and an environment that retargets a checked leg" --terms "prove-paths py_reads trace hook out-of-root gap git-common-dir linked worktree os.fork GATE_LEGS inherited env"`
