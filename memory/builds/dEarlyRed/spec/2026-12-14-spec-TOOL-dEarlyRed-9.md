# TOOL-dEarlyRed-9 — an attribution cache entry is admitted only when the run record that earned it still vouches for it, so a planted entry cannot pass an own regression as INHERITED

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 4fb28718 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-9-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-9-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-9-deviation-17.md](../build/2026-12-14-build-TOOL-dEarlyRed-9-deviation-17.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-9-widen-9.md](../build/2026-12-14-build-TOOL-dEarlyRed-9-widen-9.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief.md) | research | TOOL-dEarlyRed-8 TOOL-dEarlyRed-10 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md) | log | TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md) | research | TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md) | diff-review | TOOL-dEarlyRed-3 TOOL-dEarlyRed-8 TOOL-dEarlyRed-10 |

<!-- /gen:spec-records -->

## 1. Goal

`attr_cache.py read` admits any well-formed entry whose `.out` exists, and trusts its caller. The
key is computable from the tree and the store is an ordinary directory, so a session that writes one
entry and a copy of its own red output turns its regression into INHERITED with no run at R, where
before TOOL-dEarlyRed-5 INHERITED always needed a live R run. This unit binds each entry to the run
record that earned it: the entry carries the leg's index and a digest of its output, and `read`
counts a miss unless that run's own header, per-leg row and output agree with it. It closes H2 of
the closing review, finding 3, within this build's files, and files the class-level half as an ask.

## 2. Scope (IN)

- **S1** — `attr_cache.py write` adds two fields to every entry, `index` and `digest`, as §4 "The
  entry" states, and writes no entry for a leg whose run-record output copy it cannot read.
  Observed by AC1.
- **S2** — `attr_cache.py read` admits an entry only when `check_entry_bound` finds the run record
  it names and every comparison of §4 "The binding" holds, for the `--key` and the `--row` forms
  alike; any other entry reads as a miss, exit 1 printing nothing. Observed by AC1, AC2, AC3, AC4,
  AC5 and AC6.
- **S3** — The run record is found by `resolve_run_record` in git's own layout, the common dir's
  `gate-run/<run>` and each linked worktree's, never from a path an entry spells. Observed by AC5
  and AC6.
- **S4** — The module's docstring states the binding and what it does not check, in place of the
  sentence that it trusts its caller for the run. Observed by AC8.
- **S5** — An ask in `memory/builds/dEarlyRed/BACKLOG.md`, filed through
  `gov_record.py new ask`, naming `tools/hooks/scratch-guard.js` and the three verdict stores
  under the git common dir, as §4 "The ask" states. Observed by AC9.
- **S6** — Docs: "The attribution cache" in `tools/run-gates/README.md` and "What the cache answers"
  in `help/bar-attribution.md` say an entry is admitted only while its run record is retained and
  agrees with it. Observed by AC8.
- **S7** — The codebase map's `memory/map/generated/symbols.json` is re-rendered for the new functions
  of §4 "Inventory". Observed by AC8.
- **S8** — The shell-role row of `tools/run-gates/run-gates.test.sh`, and any spawn-idiom row of it
  the arm moves, are set to their measured counts through `ratchet.py widen` in the unit's pass. The
  growth is named here, so it owes widen records and no deviation record. Observed by AC10.
- **S9** — A third case of arm 7c in `tools/run-gates/run-gates.test.sh`, the `New arm:` line of §7,
  with `FLOOR_ASSERTIONS` raised by its assertions. 7c's fixture setup, which TOOL-dEarlyRed-8 copied
  once for the second case, becomes the suite functions `build_cache_fixture`, which takes the leg's
  name and script, and `add_cache_b`. All three cases call both, and the two earlier cases keep their
  assertions unchanged. NOT OBSERVED by a criterion of §6: a suite arm, observed red by a direct check
  and green at the close.

## 3. Non-goals (OUT)

- No edit to `tools/hooks/scratch-guard.js`. It is a sibling session's file under the build
  README's never-edit list, so its half of the fix is S5's ask.
- No binding for the reuse cache `gate-cache/` or the per-tree verdicts. They are other stores of
  the same class, named in the ask, and each needs its own unit.
- No change to `tools/run-gates/run-gates.sh`. The runner already passes the run record's directory
  and the root to `write`, and reads `read`'s exit code alone, so the binding lives in the module.
  The brief's estimate listed the runner; reading it showed no line to change.
- No change to the run-record sweep, `GATE_RUN_KEEP`. An entry whose run record was swept misses,
  which costs the saving and never a verdict; keeping records alive for the cache is a follow-up.
- No secret or signature. Nothing in this repository holds a key a session cannot read.
- No change to the key or its salt. A version-1 entry lacks the two new fields, so it is malformed
  and misses, and the 30-day prune removes it.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **hands-off** external — scratch-guard denying agent writes to the three verdict stores under the
  git common dir, filed as S5's ask for the session that owns the hook.

## 4. Design

### What the code does today

`write_entries` reads each leg's status, rc and output copy from the run record through
`read_leg_row`, copies a failed leg's output beside the entry, and writes the fields `status`, `rc`,
`run`, `root` and `when` (`tools/run-gates/attr_cache.py#write_entries`). `read_entry` parses them,
checks a failed entry's `.out` exists, and prints them (`tools/run-gates/attr_cache.py#read_entry`).
The docstring says the module trusts its caller that the sha's tree is the tree the bar graded
(`tools/run-gates/attr_cache.py@04878175:43`). The runner calls `write` with `--run "$RUNDIR"`
and `--root "$ROOT"` (`tools/run-gates/run-gates.sh@40e740f0:6451`) and takes any exit 0 from
`read` as a hit (`tools/run-gates/run-gates.sh@40e740f0:5431`).

Every run record already holds what a binding needs. Its `header` carries `head`, `tree_clean` and
`worktree` (`tools/run-gates/run-gates.sh@40e740f0:4089` and `:4116`). Each leg's `<i>.leg` row
carries its status and rc, and `<i>.out` the same redacted bytes the cache copies
(`tools/run-gates/run-gates.sh@40e740f0:4588`). The record lives at `<git dir>/gate-run/<run id>/`
(`tools/run-gates/run-gates.sh@40e740f0:2850`): the common dir's own for the main worktree, and
`<common>/worktrees/<name>/gate-run/` for a linked one, the two places the tail sweep already reads
(`tools/run-gates/run-gates.sh@40e740f0:6779`). The post-merge bar copies its scratch worktree's
record to `<common>/gate-run/<run id>` before the worktree goes (`tools/run-gates/post-merge.sh#write_run_record`).

### The entry

Two fields join the five, in this order after them: `index`, the leg's index in the run, digits;
and `digest`, the sha256 hex of the run record's output copy the leg row names, `<i>.retry.out`
where the retry's row was read, else `<i>.out`, for every status. `parse_entry` requires all seven.
A failed leg's cached `.out` is that same file's bytes, as today.

### The binding

`check_entry_bound(common, sha, entry, key)` returns None when the entry is bound, else the reason,
which `read` never prints. In order:

| # | Check | A failure reads |
|---|---|---|
| 1 | `run` matches `\A[A-Za-z0-9][A-Za-z0-9._-]*\Z` and `index` is digits | a miss |
| 2 | `resolve_run_record` finds a directory with a `header` | a miss: the record was swept, or never existed |
| 3 | the header's `head` is `--sha`, its `tree_clean` is `yes`, its `worktree` is the entry's `root` | a miss |
| 4 | `read_leg_row(<record>, index)` reads a row whose status and rc are the entry's | a miss |
| 5 | `derive_output_digest` of the output copy that row names is the entry's `digest` | a miss |
| 6 | for a `fail` entry, `derive_output_digest` of its cached `.out` is the entry's `digest` | a miss |

`resolve_run_record(common, run)` tries `<common>/gate-run/<run>`, then each
`<common>/worktrees/*/gate-run/<run>` in sorted order, and returns the first directory holding a
`header`. Check 1 is what keeps a `run` value from naming a path outside those two shapes.
`derive_output_digest(path)` is the sha256 hex of the file's bytes, None when it cannot be read. An
I/O failure other than a missing file is the module's `StoreError`, exit 2, as today.

### What the binding buys, and what it does not check

Before this unit one planted file and its `.out` passed a leg. After it, a plant must also forge a
run record whose header names the sha, a clean tree and the entry's root, with a leg row and an
output copy that agree, in a directory the runner's own layout names. The store and the run records
are still ordinary directories under the common dir, so a session willing to forge both still
passes: closing that is the class-level fix, scratch-guard denying agent writes to every verdict
store, which is S5's ask. A record swept by `GATE_RUN_KEEP`, five runs per worktree (PINNED at
`tools/run-gates/run-gates.sh@40e740f0:2814`), takes its entries with it, so the cache answers only
while the run that earned it is retained.

### The ask

Filed with `python tools/memory-tree/gov_record.py new ask --build dEarlyRed --family TOOL`, which
mints the id, never typed by hand. Its text names `tools/hooks/scratch-guard.js` and the stores
`gate-cache/`, `gate-attr-cache/` and `gate-run/` under the git common dir, and its `accept` clause
reads: an agent's write-tool and shell writes into each of the three are denied as writes into
`suite-grants/` are, each denial seen red first in the hook's suite.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `check_entry_bound` | function: the binding | `tools/run-gates/attr_cache.py` |
| `resolve_run_record` | function: the run record's directory | `tools/run-gates/attr_cache.py` |
| `derive_output_digest` | function: sha256 of one file | `tools/run-gates/attr_cache.py` |
| `build_cache_fixture` | function: arm 7c's fixture, shared by its three cases | `tools/run-gates/run-gates.test.sh` |
| `add_cache_b` | function: the fixture's commit B | `tools/run-gates/run-gates.test.sh` |
| `index`, `digest` | entry fields | `gate-attr-cache` entries |

### Rollout

Units 8 and 9 both write `tools/run-gates/run-gates.test.sh`, `tools/run-gates/README.md` and
`help/bar-attribution.md`, so this unit builds after TOOL-dEarlyRed-8. Entries written before it
land miss until a clean bar at the same sha writes them again.

### Files touched (estimate)

- `tools/run-gates/attr_cache.py`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `help/bar-attribution.md`
- `memory/builds/dEarlyRed/BACKLOG.md` (new), through the ask door
- `memory/map/generated/symbols.json`
- `memory/project/shell-role.txt`, the suite's row, through the widen door
- `memory/project/spawn-idiom-sites.txt`, only where the arm moves a row, through the widen door
- `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-9-1-acceptance-ledger.md` (new)
- `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-9.md`

### Alternatives rejected

- Storing the run record's absolute path in the entry and reading it. A planted entry would then
  name a planted directory anywhere on disk; the git layout is a set the runner, not the entry,
  defines.
- Signing entries with a key. No store in this repository is out of a session's reach, so the key
  would sit beside what it signs.
- Re-running the leg at R whenever the cache answers INHERITED. That is the cost TOOL-dEarlyRed-5
  removed.
- Editing scratch-guard here. It is a sibling session's file.

## 5. Production-readiness checklist

- security — narrows a trusted read: an entry no retained run record vouches for is a miss. The
  read resolves no path from entry text beyond a shape-checked run id inside the git layout.
- perf / scale — per red leg, a header, one leg row and one or two files hashed; outputs are capped
  by the runner's redaction copy and are small.
- error / empty / loading states — a swept or absent run record, a malformed entry or a mismatch is
  a miss, and the leg runs at R as before; an I/O failure is exit 2, as today.
- observability — none added: a miss is silent by the read verb's contract, and the attributed line
  then shows the R run.
- risks — the cache hits less often, only while the earning run is retained; a verdict never moves
  the unsafe way.
- testing — the module probes of §6, and a third case of the run-gates suite's arm 7c.
- migration — version-1 entries miss and age out under the 30-day prune.
- user docs — `help/bar-attribution.md` and the run-gates README.

## 6. Acceptance criteria

`M` is `python tools/run-gates/attr_cache.py`, run from the repository root. `D` is a scratch
directory under `D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er9`, holding a fake common
dir `common/` whose run record `common/gate-run/r1/` holds a `header` with `head` forty `a`s,
`tree_clean` `yes` and `worktree` naming `D`, a leg row `0.leg` reading `x TAB fail TAB 1 TAB 2 TAB 0
TAB 0 TAB - TAB 0` and an output copy `0.out` reading `bad`; and `legs` holding one line
`0 TAB h1 TAB bash US tools/x.sh`. `W` is `M write --common D/common --sha` forty `a`s
`--run D/common/gate-run/r1 --root D --legs D/legs`, and `R` is `M read` with the same common dir
and sha and the key `derive_entry_key("h1", "-")`.

- **AC1** — When `W` runs and then `R`, `R` exits 0 printing `status` TAB `fail`, `rc` TAB `1`,
  `index` TAB `0`, a `digest` line equal to the sha256 of `0.out`, and an `out` line.
  Red when: the writer stores no binding, or a bound entry misses.
- **AC2** — When `common/gate-run/r1` is moved aside after `W` and `R` runs, it exits 1 printing
  nothing. At `4fb28718` the same step exits 0, observed first.
  Red when: an entry with no run record is admitted, the defect H2 names.
- **AC3** — When, one at a time and each restored after, the leg row's rc is set to `2`, a byte is
  appended to the run record's `0.out`, a byte is appended to the entry's cached `.out`, and the
  header's `head` is set to forty `b`s, `R` exits 1 printing nothing each time.
  Red when: any one comparison of §4 "The binding" is skipped.
- **AC4** — When the entry is rewritten without its `index` and `digest` lines, the version-1 shape,
  and `R` runs, it exits 1.
  Red when: an old, unbound entry is admitted.
- **AC5** — When the run record is moved to `common/worktrees/w/gate-run/r1` and `R` runs, it exits
  0.
  Red when: a linked worktree's run record is not found, so its entries never hit.
- **AC6** — When the entry's `run` line is set to `../gate-run/r1` and `R` runs, it exits 1.
  Red when: an entry's text steers the read to a path outside the run-record layout.
- **AC7** — In a fixture repository built as arm 7c builds its own
  (`tools/run-gates/run-gates.test.sh@8fe72266:3078`), a plain bar at commit A, then the fixture's
  run-record directories under `.git/gate-run/` removed, then a commit B adding a text file and the
  bar at B with `GATE_ATTRIBUTE` naming A: the leg's `GATE attr` line reads `OWN · green at R` and
  an `R worktree` line prints. With the run records left in place the same steps read `INHERITED`
  with ` · 1 from the cache`. At `4fb28718` the removal changes nothing and the leg reads
  `INHERITED`, observed first.
  Red when: the planted-shape entry still attributes from the cache, or a bound one no longer does.
  permission: the steps run the runner in a fixture, which only the main loop runs; the arm of §7 is
  the same case.
  cost: three bars over a one-leg fixture, seconds.
- **AC8** — When `git grep -n 'check_entry_bound' -- tools/run-gates/attr_cache.py
  memory/map/generated/symbols.json` and `git grep -n 'run record' -- tools/run-gates/README.md
  help/bar-attribution.md` run, each file prints at least one line, and `git grep -n 'trusts its
  caller' -- tools/run-gates/attr_cache.py` prints nothing.
  Red when: the docs, the map or the docstring still describe an unbound cache.
- **AC9** — When `git grep -n -e 'scratch-guard.js' -e 'gate-attr-cache' --
  memory/builds/dEarlyRed/BACKLOG.md` runs, one ask row prints both, and its row carries an
  `accept` clause.
  Red when: the class-level half is not filed.
- **AC10** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure .
  tools/run-gates/run-gates.test.sh` runs at the unit's commit, the count it prints equals the
  second field of that file's row of `memory/project/shell-role.txt`, and a moved row names this
  unit's widen record in its last field.
  Red when: the arm's growth lands with no raise, so the next bar reds on it.
  figure: the count DERIVED by the measure mode at the unit's commit.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `docs` · `codebase-map coverage + freshness` · `govkit selftest` · `recall floor` · `recall floor arms`

`lexicon naming predicates` grades the new function names. `codebase-map coverage +
freshness` grades the re-rendered symbols. `run-gates canary` is a slow suite, run only on the
owner's typed opt-in, so its new arm is observed red by a direct check at the close.

New arm: tools/run-gates/run-gates.test.sh · covers AC7 · arm 7c's third case, a `build_cache_fixture` fixture whose bar at A leaves an entry, then its run records removed before the attributed bar at B, which reads OWN · green at R through an R worktree; red against `4fb28718`, where it reads INHERITED from the cache · FLOOR_ASSERTIONS raised by the arm's assertions

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief`, unit 9, closing H2 of
  `2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1`, grounded at `4fb28718`.
- rev-2 · 2026-12-19 · §2 S7, S9 · §4 Inventory · §5 · §7 · folded
  `2026-12-14-build-TOOL-dEarlyRed-9-deviation-17`: the arm is a third case of 7c, whose fixture is the
  factory all three cases call. §7 also names `govkit selftest`, whose guard reads the suite.

## 10. Reuse audit

The seams this unit extends: `tools/run-gates/attr_cache.py#read_entry`, where the binding is one
call before it returns; `tools/run-gates/attr_cache.py#read_leg_row`, which the writer already uses
to pick a leg's row and output copy and which the binding calls unchanged, so one rule picks the
retry; and the run record's own `header` and per-leg files, which the runner already writes and
the tail sweep already finds through the same two-place git layout. `python
tools/codebase-map/reuse_lookup.py "bind a cached verdict entry to the run record that wrote it
with an output digest"` ranked generic names (`run`, `records`, `run_git`, `digest` in
`tools/run-gates/gate-fingerprint.sh`, `read_record` in four kits) and no run-record reader in the
run-gates kit's Python; `gate-fingerprint.sh`'s `digest` is a shell function a copy-installed Python
module cannot call, so `derive_output_digest` is minted, three lines over `hashlib`. The brief's
estimate named `tools/run-gates/run-gates.sh`; the source disagrees, as §3 says, and the runner is
left out. Every line cited in §4 was read at `6114e181`, where the two files are still the blobs
the review pinned at `4fb28718`.
The recall query was not run over the terms below in this pass: its run over TOOL-dEarlyRed-8's
terms printed nothing in twenty minutes, so no decision record is cited, and M7's regrounding
runs it from that line.
Recall terms used: attr_cache gate-attr-cache gate-run run record header leg row digest planted entry
INHERITED scratch-guard.
