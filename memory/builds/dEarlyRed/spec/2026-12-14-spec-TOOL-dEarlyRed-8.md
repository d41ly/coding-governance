# TOOL-dEarlyRed-8 — a cached hit at R judges a silent red leg as a live R run does, so it reads DEAD PROBE and never INHERITED

**Status:** CLOSED · rev-1 · 2026-12-14 · node d · Tier-2 · base 4fb28718 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-8-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-8-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-8-widen-7.md](../build/2026-12-14-build-TOOL-dEarlyRed-8-widen-7.md) | widen | — |
| [2026-12-14-build-TOOL-dEarlyRed-8-widen-8.md](../build/2026-12-14-build-TOOL-dEarlyRed-8-widen-8.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-19-build-TOOL-dEarlyRed-8-widen-15.md](../build/2026-12-19-build-TOOL-dEarlyRed-8-widen-15.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-8-widen-19.md](../build/2026-12-19-build-TOOL-dEarlyRed-8-widen-19.md) | widen | — |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13 |
| [2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief.md) | research | TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 |
| [2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md](../reviews/2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2.md) | diff-review | TOOL-dEarlyRed-3 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 |

<!-- /gen:spec-records -->

## 1. Goal

The cached `fail` branch of `derive_attribution` compares two run-record copies that each open with
a `# run-gates | leg NAME | exit RC` header, so neither is ever empty. A leg that reds with no output
at L and at R's cached run reads INHERITED there, while a live R run refuses the same leg as DEAD
PROBE under rule 5's empty-output guards (KF14). This unit drops the header from both copies and
applies those two guards before the comparison, so the cache and the R run give one answer. It
closes H1 of the closing review, findings 4 and 8.

## 2. Scope (IN)

- **S1** — In the cached `fail` branch of `derive_attribution`, L's run-record copy and the cached
  copy are each read from their second line, past the header, before either is normalised, as §4
  "The edit" states. Observed by AC1, AC2 and AC3.
- **S2** — The same branch applies rule 5's two guards after normalising and before `cmp`: R's
  cached body first, then L's, each leaving the verdict DEAD PROBE with §4's reason. Observed by AC1
  and AC3.
- **S3** — The cached branch reads the entry's `rc` field, which the R-side reason names. Observed
  by AC1.
- **S4** — The MIXED counts of the cached branch read those header-free copies, with no second
  `tail -n +2` of their own. Observed by AC3.
- **S5** — Docs: the cache table of `help/bar-attribution.md` gains the row for an output that
  normalises to nothing, and "The attribution cache" in `tools/run-gates/README.md` says the cached
  comparison is rule 5's, guards included, over header-free copies. Observed by AC4.
- **S6** — The shell-role rows of `tools/run-gates/run-gates.sh` and
  `tools/run-gates/run-gates.test.sh`, and any spawn-idiom row of either that the edit moves, are
  set to their measured counts through `ratchet.py widen` in the unit's pass. The growth is named
  here, so it owes widen records and no deviation record. Observed by AC5.
- **S7** — One sub-case of arm 7c in `tools/run-gates/run-gates.test.sh`, the `New arm:` line of
  §7, with `FLOOR_ASSERTIONS` raised by its assertions. NOT OBSERVED by a criterion of §6: a suite
  arm, observed red by a direct check and green at the close.

## 3. Non-goals (OUT)

- No change to the cached `ok` branch, to the R run, or to rules 1 to 3 of the classifier.
- No record or arm for M1 of the closing review. Dropping the header is also M1's fix, so AC2
  observes it once here; M1's own left-shift arm and its record are the review exit's batch.
- No change to the run record's header, to `write_redacted`, or to what `attr_cache.py` stores.
- No binding of a cache entry to its run record: that is TOOL-dEarlyRed-9's mechanism.
- No change to the summary's ` · <k> from the cache` count, which already counts every verdict the
  cache answered, a DEAD PROBE among them.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **hands-off** external — M1's own arm and record, to the closing review's exit batch.

## 4. Design

### What the code does today

Every leg's output reaches the run record through one printf: the header
`# run-gates | leg NAME | exit RC`, then the output (`tools/run-gates/run-gates.sh@40e740f0:4571`),
written by `write_redacted` to `$RUNDIR/<i>.out` (`tools/run-gates/run-gates.sh@40e740f0:4588`).
`attr_cache.py write` copies that file as the entry's `<key>.out`
(`tools/run-gates/attr_cache.py#write_entries`). The scratch copy `$WORK/<i>.out` carries no header.

The cached branch parses the entry's `status`, `run`, `root` and `out` fields and not `rc`
(`tools/run-gates/run-gates.sh@40e740f0:5436`). Its `fail` arm normalises both run-record copies
with `read_offender_set` and goes straight to `cmp -s` (`tools/run-gates/run-gates.sh@40e740f0:5451`).
Only the MIXED counts below it drop the header, through `tail -n +2`
(`tools/run-gates/run-gates.sh@40e740f0:5459`). The R run instead compares the headerless
`$WORK/<i>.out` with R's raw output, and refuses an empty side first: R's at
`tools/run-gates/run-gates.sh@40e740f0:5507`, then L's at `tools/run-gates/run-gates.sh@40e740f0:5510`.

Two defects follow from the header. A silent red at both ends gives two identical header-only
copies, so `cmp` matches and the leg reads INHERITED with 0 offenders, which the verdict table
passes, where the R run reads DEAD PROBE, which it blocks. And identical output with different
non-zero exits reads MIXED from the cache and INHERITED from the R run (M1).

### The edit

Inside the `fail` arm, before normalising:

1. `tail -n +2` of `$lout` to `$ATMP/<i>.cl.raw` and of `$cout` to `$ATMP/<i>.cr.raw`, and
   `read_offender_set` over those two, L's through this bar's normaliser and R's through
   `$ATMP/<i>.c.sed`, as today.
2. Where R's normalised body holds no non-space character: `A_WHY` is `R's output normalises to
   nothing while it exits <crc>, cached from run <crun>`, and the verdict stays DEAD PROBE.
3. Else where L's holds none: `A_WHY` is `L's output normalises to nothing while it exits <rc>
   (KF14)`, the R run's wording, and the verdict stays DEAD PROBE.
4. Else `cmp -s` as today: INHERITED on a match, otherwise MIXED with the set counts read from the
   two header-free copies, with no further `tail`.

`crc` is the entry's `rc` field, parsed beside the other four. The test is the R run's own,
`grep -q '[^[:space:]]'`. The R-side reason carries the cached run's id because the DEAD PROBE line
prints `A_WHY` and no cached-run suffix, which the attribution loop adds only to INHERITED and MIXED
(`tools/run-gates/run-gates.sh@40e740f0:5815`). `ATTR_CACHED` and `A_CRUN` move as today, since the
verdict is the cache's.

### Which verdict a pair now reads

| L's body | R's cached body | rc at L and at R | Before | After |
|---|---|---|---|---|
| empty | empty | same | INHERITED · offenders 0 | DEAD PROBE, R's reason |
| text | empty | any | MIXED | DEAD PROBE, R's reason |
| empty | text | any | MIXED | DEAD PROBE, L's reason |
| text | the same text | differ | MIXED · inherited n · own 0 | INHERITED |
| text | the same text | same | INHERITED | INHERITED |

The live R run reads the same verdict in every row, so whether the cache answered no longer decides
the verdict.

### What it does not check

That an entry was written by the runner: a planted entry is TOOL-dEarlyRed-9's. That R's exit code
is non-zero: a `fail` entry's status already says so.

### Rollout

Units 8 and 9 both write `tools/run-gates/run-gates.test.sh`, `tools/run-gates/README.md` and
`help/bar-attribution.md`, so unit 9 builds after this one. Unit 10's files are disjoint.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `help/bar-attribution.md`
- `memory/project/shell-role.txt`, the rows of the runner and its suite, through the widen door
- `memory/project/spawn-idiom-sites.txt`, only where the edit moves a row, through the widen door
- `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-8-1-acceptance-ledger.md` (new)
- `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-8.md`

### Alternatives rejected

- Comparing the cached copy against `$WORK/<i>.out`, which has no header. The cached side would
  still carry one, so both ends would need different handling; dropping one line from each keeps the
  two sides symmetric.
- Falling through to the live R run on an empty body. The R run reads DEAD PROBE for the same pair
  and costs a worktree and a leg run, which is what the cache exists to save.
- Comparing the exit codes as well. The R run never compares them, and two rules would disagree
  again.

## 5. Production-readiness checklist

- security — no new write path, read or input. The edit narrows an INHERITED verdict, the one that
  passes a landing, to the pairs the R run also reads INHERITED.
- perf / scale — two `tail` calls per cached `fail` hit, on a red bar only.
- error / empty / loading states — an empty body is now DEAD PROBE with a reason naming the side.
- observability — the R-side reason names the cached run id.
- risks — a leg whose real output is only whitespace now reads DEAD PROBE from the cache, as it
  already did from the R run.
- testing — one 7c sub-case in the run-gates suite, and the fixture probes of §6.
- migration — none: no stored format moves.
- user docs — `help/bar-attribution.md` and the run-gates README.

## 6. Acceptance criteria

The fixtures are built as arm 7c builds its own (`tools/run-gates/run-gates.test.sh@8fe72266:3078`),
each a repository under `%TEMP%/er8` holding the run-gates kit's runner, `lib-attribute.sh`,
`lib-verdict.sh`, `gate-profiles.txt` and `attr_cache.py`, one leg, and a commit A. A plain bar runs
at A, a commit B adds an unrelated text file, and the bar at B runs with `GATE_ATTRIBUTE` naming A.
Each criterion's steps run the runner in a fixture, which only the main loop runs.

- **AC1** — With the fixture's leg `silent`, whose script exits 0 on a detached `HEAD` and otherwise
  exits 1 printing nothing, the bar at B prints `GATE attr  silent  DEAD PROBE · R's output normalises to
  nothing` and names the cached run, and prints no `R worktree` line. At `4fb28718` the same steps
  print `INHERITED · offenders 0`, observed first.
  Red when: the cached branch compares header-only copies, so a silent red reads INHERITED.
  permission: the runner in a fixture, which only the main loop runs; the 7c sub-case of §7 is the
  same case.
  cost: two bars over a one-leg fixture, seconds.
- **AC2** — With the fixture's leg `exit`, whose script exits 0 on a detached `HEAD` and otherwise
  prints `bad` and exits with the code a tracked data file outside the script's folder holds, 2 at A,
  and a commit B that writes 1 there instead of adding a text file, the bar at B prints a `GATE attr` line for the leg reading `INHERITED`. At
  `4fb28718` the same steps print `MIXED · inherited 1 · own 0`, observed first.
  Red when: the header's exit code is still compared, so the cache and the R run disagree.
  permission: as AC1.
  cost: as AC1.
- **AC3** — When `git grep -n -e 'normalises to nothing' -e 'cmp -s' -e 'tail -n +2' --
  tools/run-gates/run-gates.sh` runs, inside `derive_attribution` and between the line holding
  `if [ "$cst" = fail ]` and the line holding `# ---- THE R RUN`, it prints two `tail -n +2`
  lines and then two `normalises to nothing` lines, all before the one `cmp -s` line, and no
  `tail -n +2` line after it.
  Red when: a guard sits after the comparison, or the MIXED counts still strip a header twice.
- **AC4** — When `git grep -n 'normalises to nothing' -- help/bar-attribution.md
  tools/run-gates/README.md` runs, each file prints at least one line.
  Red when: a page still describes the cached comparison without its guards.
- **AC5** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure .
  tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh` runs at the unit's commit, each
  count it prints equals the second field of that file's row of `memory/project/shell-role.txt`, and
  each row whose count moved names this unit's widen record in its last field.
  Red when: the growth lands with no raise, so the next bar reds on it.
  figure: both counts DERIVED by the measure mode at the unit's commit.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `docs` · `recall floor` · `recall floor arms`

`portability (shell lines only shrink)` grades the raised rows and the spawn-idiom leg the edited
lines. `docs` grades the help page. `run-gates canary` is a slow suite, run only on the owner's
typed opt-in, so its new sub-case is observed red by a direct check at the close.

New arm: tools/run-gates/run-gates.test.sh · covers AC1 · a 7c sub-case whose leg exits 1 silently on a branch checkout and 0 detached, a bar at A then the attributed bar at B; red against `4fb28718`, where the leg reads INHERITED · FLOOR_ASSERTIONS raised by the sub-case's assertions

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-8-spec-brief`, unit 8, closing H1 of
  `2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1`, grounded at `4fb28718`.

## 10. Reuse audit

The seam this unit extends is the cached branch of
`tools/run-gates/run-gates.sh#derive_attribution` itself, and the guards it applies are rule 5's own
two, copied in wording and test from the R run in the same function, with
`tools/run-gates/run-gates.sh#read_offender_set` and the one normaliser unchanged. No new function
is minted. `python tools/codebase-map/reuse_lookup.py "compare a cached failing leg output with the
current run and refuse an empty output"` ranked only generic names (`run`, `legs`, `leg`, `fail`,
`run_git`) and no comparison helper, so no existing seam fits beyond the function being repaired.
Every line cited in §4 was read at `6114e181`, where `tools/run-gates/run-gates.sh` is still blob
`40e740f0`, the blob the review pinned at `4fb28718`, so the review and source agree.
The recall query over the terms below had printed nothing after twenty minutes in this pass, so
no decision record it would surface is cited; M7's regrounding re-runs it from that line.
Recall terms used: derive_attribution cached fail branch DEAD PROBE KF14 normalises to nothing
INHERITED header run record.
