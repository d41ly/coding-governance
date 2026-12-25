# TOOL-aBusyIdler-4 — the first-commit reader starts its rename walk at the commits that add the path, not at HEAD

**Status:** CLOSED · rev-6 · 2026-12-25 · node a · Tier-1 · base c98353bda3 · streams tooling · order 3 · ratified 2026-12-24

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md](../build/2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md) | research | TOOL-aBusyIdler-3 |
| [2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md](../build/2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-5 |
| [2026-12-24-build-TOOL-aBusyIdler-4-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aBusyIdler-4-1-acceptance-ledger.md) | log | — |
| [2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md) | log | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-5 |
| [2026-12-25-build-TOOL-aBusyIdler-4-2-acceptance-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-2-acceptance-ledger.md) | log | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-3-acceptance-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-3-acceptance-ledger.md) | log | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-deviation-10.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-deviation-10.md) | deviation | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-deviation-11.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-deviation-11.md) | deviation | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-deviation-12.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-deviation-12.md) | deviation | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-deviation-13.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-deviation-13.md) | deviation | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-deviation-9.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-deviation-9.md) | deviation | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-red-fix-1.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-red-fix-1.md) | red-fix | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-widen-4.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-widen-4.md) | widen | — |
| [2026-12-25-build-TOOL-aBusyIdler-4-widen-5.md](../build/2026-12-25-build-TOOL-aBusyIdler-4-widen-5.md) | widen | — |
| [2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-5 |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-4-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-4-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-5-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-5-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-6-builder.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-6-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-2-builder.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-2-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-3-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-3-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-4-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-4-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-5-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-5-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-6-builder.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-6-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-7-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-7-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-8-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-8-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-fix-brief-2.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-fix-brief-2.md) | research | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-4-fix-brief.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-4-fix-brief.md) | research | — |
| [2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md) | diff-review | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 |
| [2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md](../reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md) | diff-review | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 |

<!-- /gen:spec-records -->

## 1. Goal

`read_first_commit_date` dates a run record with a `git log --follow` walk from HEAD, and git cannot
prune such a walk, so every commit is read. This unit starts the walk at the commits that add the
record's path. The same date comes out in about 37% of the time (PINNED 2026-12-24, section 4).

## 2. Scope (IN)

- **S1** — `read_first_commit_date` in `tools/unattended/lib-unattended.sh` first lists every commit
  that adds the path, with a pruned `--full-history --diff-filter=A` read. It hands all of them to the
  `--follow --diff-filter=A` walk as its starting points. A path that no commit adds is still walked
  from HEAD, as today. Observed by AC1, AC2 and AC3.
- **S3** — The comment above the function says that the walk starts at every commit that adds the path,
  and why neither the oldest touch nor the oldest add alone would do. It says that this walk and the walk
  from HEAD can differ wherever the path has more than one add, or where a merge joins a line of history
  that lacks the path. It names three shapes seen to differ and calls no list complete. Observed by AC3
  and AC4.

## 3. Non-goals (OUT)

- Several units in one `--dispatch` call. The research rejected it: units are seldom dispatched together.
- The per-spec cache of the spec-token checker, which the research rejected too.
- The packet render, which TOOL-aCountedHours-18 owns.
- One read per spec in `tools/check-spec-tokens.py`. Its saving was never measured.
- `tools/drift-audit/drift_report.py#read_first_commit_date`. The Python port keeps its walk from HEAD.
  It runs in a report and not in a dispatch, and its self-test compares its dates with this library's.
- The floor, the `nofloor` and `tenancy` meanings, `check_landed_facts_due`, every caller and every
  cutoff. No refusal, rule, budget or timeout changes.

## 4. Design

### Where the time goes

`--dispatch` reaches the reader through `tools/unattended/unattended.sh#check_chain_dispatch`,
`read_spec_exit_rule` and `check_landed_facts_due`. With `--follow` the path may change on the way, so
git compares every commit with its parent. Without it git skips the commits that leave the path alone.
Until the walk meets a commit that adds the path, it has no other name to follow and prints nothing. The
commits it reads before that point are waste.

### The change

This line replaces the first walk, the one that sets `_fd_d`:

```bash
_fd_d=$(GIT log --full-history --diff-filter=A --format=%H -- "$_fd_p" 2>/dev/null | GIT log --stdin --follow --diff-filter=A --format=%cs -- "$_fd_p" 2>/dev/null | tail -1)
```

Everything else in the function stays, the `tenancy` read of `_fd_own` included. That read needs the
oldest touch, which may be a merge and not an add. The commits go through `--stdin`, as
`tools/unattended/unattended.sh` already hands commits to `git log`, so no word splitting is involved.

With nothing on `--stdin`, `git log` starts at HEAD (observed 2026-12-24, git 2.56.1). A path that no
commit adds therefore gets today's walk and today's answer, for today's cost and the pruned read.

### Where the two walks can differ

A walk from HEAD changes its path at the newest add it meets. The new walk starts at every add, so that
no add is lost. Starting at the oldest touch alone would lose an add made after that touch. A scratch
repository held two histories where that matters, and on both the new walk reads as HEAD does. The line
above was run in it through the whole function (observed 2026-12-24):

| History of the path | From HEAD | From every add | From the oldest touch, not built |
|---|---|---|---|
| added, removed, then added again as a copy of an older file | the older file's date | the same | the path's own first add |
| first entered inside a merge commit, removed, then added again | the date of the second add | the same | nothing, which a caller reads as NEW |

It is still not the walk from HEAD. The two can differ wherever the path has more than one add, or where a
merge joins a line of history that lacks the path. The new walk's date can then be earlier or later than
HEAD's, and no caller is promised either. The comment above the function says so. It names the three
shapes below, which were seen to differ, and there may be others:

- **A merge joins a line that lacks the path and holds a similar file.** The walk from HEAD follows that
  file too and can print its date. The new walk never enters a line that no add of the path descends from.
  The smallest case is one line that adds `q` on 2026-01-19, another that adds the same text as `p` on
  2026-01-10, and a merge. For `q` the walk from HEAD reads 2026-01-10, and the new walk reads 2026-01-19,
  its own add. The oldest-touch walk reads the same as the new one.
- **A merge joins two lines that both add the path**, each by renaming a different file. HEAD read
  2026-01-10 and the new walk 2026-01-01. With the dates of the two sources swapped, HEAD read 2026-01-01
  and the new walk 2026-01-05.
- **The path is removed and added again with commit dates out of order**, with no merge. HEAD read
  2026-01-01 and the new walk 2026-01-05. `git log --stdin` takes its starting commits by committer date
  and not by ancestry.

The dates of the last two shapes are those of item 5 of the closing review, round 1, whose skeptic
observed them in a scratch repository. Of 236 paths in 250 random histories with many merges and copies,
20 read differently (PINNED 2026-12-24). HEAD gave an earlier date, a later one or nothing. So a record of
such a shape could change sides of a cutoff, and AC1 is what shows that no tracked record does.

No tracked record shows a difference. At `8cabe0a122` all 156 records (PINNED 2026-12-24) gave one date
from both walks. They held 56 distinct dates, and 17 were dated earlier than their own first touch, so
the rename step was exercised. No record was added twice, so only the scratch repository and the arms of
section 6 exercise the two histories.

### Measurement

The before figures come from the two raw walks, run side by side over all 156 records (PINNED 2026-12-24)
with three workers, on a node that other sessions were using. They leave the floor out.

| Records | From HEAD: median, max | List of adds and walk: median, max |
|---|---|---|
| 135 live `RUN.md` | 3.3 s, 21.1 s | 1.4 s, 4.2 s |
| 21 archives | 8.6 s, 35.5 s | 4.5 s, 7.4 s |
| all, summed (PINNED 2026-12-24) | 788 s | 293 s |

The live record of `dFurnishedOrders` took 5.4 s before and 1.8 s after (PINNED 2026-12-24). The research
record `2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md` expects 0.1 to 0.4 minutes
saved per unit (PINNED 2026-12-23). It measured a walk from the oldest touch, which costs about the same.
One run of all three walks over the records, with two workers, summed to these times:

- from every add, 296 s (PINNED 2026-12-24)
- from the oldest touch, 284 s (PINNED 2026-12-24)
- from HEAD, 721 s (PINNED 2026-12-24)

The instrument for the after figure is this program. It runs from the repository root under bash 5, with
the parent of the unit's commit as its argument. It takes the landed reader out of that commit, renames
it, and times both readers on each record, changing which goes first:

```bash
base=$1; lib=tools/unattended/lib-unattended.sh; out=$(mktemp -d); n=0
. "$lib"
eval "$(git show "$base:$lib" | sed -n '/^read_first_commit_date() {/,/^}/p' | sed 's/^read_first/read_landed/')"
declare -F read_landed_commit_date >/dev/null || { echo "no landed reader at $base"; exit 2; }
while IFS= read -r p; do
  case $p in */RUN.md) kind=live; modes="default nofloor" ;; *) kind=archive; modes="default tenancy" ;; esac
  for m in $modes; do
    n=$((n + 1)); order="landed first"; [ $((n % 2)) = 0 ] || order="first landed"
    for f in $order; do
      t=${EPOCHREALTIME/./}; d=$("read_${f}_commit_date" "$p" "$m"); t=$(( (${EPOCHREALTIME/./} - t) / 1000 ))
      echo "$p $m $d" >> "$out/$f"; echo "$t" >> "$out/$f.$kind"
    done
  done
done < <(git ls-files | grep -E '(^|/)RUN(\..+)?\.md$')
cmp "$out/landed" "$out/first" && echo "same date on $n reads, $(cut -d' ' -f3 "$out/first" | sort -u | wc -l) distinct dates, $(grep -c ' $' "$out/first") empty"
for s in landed.live first.live landed.archive first.archive; do
  sort -n "$out/$s" | awk -v s="$s" '{ v[NR] = $1; t += $1 } END { printf "%s: %d reads, median %d ms, max %d ms, total %d s\n", s, NR, v[int((NR + 1) / 2)], v[NR], t / 1000 }'
done
```

The two modes per record cover all three. `tenancy` reads a live `RUN.md` as the default does, and
`nofloor` reads an archive as the default does.

The driver's own figure is a median `--dispatch` of 55.2 s over 141 calls (PINNED 2026-12-24) of
`dFurnishedOrders`, with a ninetieth percentile of 105.8 s. It comes from
`memory/builds/aBusyIdler/build/2026-12-23-build-TOOL-aBusyIdler-1-verb-times.py` over `.git/runlog/driver.log`. A saving of a few seconds is inside that spread. So the unit's ledger reports
the same median for the first run after landing, and no criterion grades it.

### Rollout

The unit is built on local main at `03cbee4b6b`, without waiting for `dFurnishedOrders`: the owner lifted
that wait on 2026-12-24. The branch of that build changes nothing in the library (observed 2026-12-24 at
`4e4acaa11c`). The change is one function and the `GIT` wrapper of the same file, and undoing it is a
revert of the unit's commits.

The wrapper pins `log.showSignature=false` for each read through it. With that setting on and a signed
add, the first `git log` would hand signature text to the second, and the reader would print nothing. The
pin covers both logs and the kit's other reads through the wrapper.

### Files touched (estimate)

- `tools/unattended/lib-unattended.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/unattended/unattended.test.sh`
- `memory/project/shell-role.txt`

In the library each changed code line replaces one, so its row in the shell-line ledger stays as it is. The
new arms add lines to `tools/unattended/check-unattended.test.sh`, so the row of that suite is widened, by
the record `2026-12-25-build-TOOL-aBusyIdler-4-widen-4.md` and after it by
`2026-12-25-build-TOOL-aBusyIdler-4-widen-5.md`. Each pass commit also carries the unit's own records and
the indexes the pre-commit hook asks for.

### Alternatives rejected

- **Start at the oldest touch.** It was the first draft. It costs the same and changes the answer on both
  histories of the table (F1).
- **Drop `--follow`.** An archive would then date to its rotation. That moves 17 records (PINNED
  2026-12-24).
- **Keep the date in a cache.** It would be a second home for a fact git holds, with its own way to go
  stale.

## 5. Acceptance criteria

- **AC1** — When the program of section 4 runs in the unit's worktree, `cmp` prints nothing and the
  program prints `same date on <n> reads`, where `<n>` is twice the count of tracked `RUN.md` and
  `RUN.*.md` files, renamed ones included. More than one distinct date is counted.
  Red when: the walk loses `--follow`, which moves the archives that were renamed, or a tracked record
  has the merge shape of section 4 and its date moves.
  cost: about 620 reads one after another, so 20 to 50 minutes on a busy node. Run it in the background.
  figure: `<n>` is DERIVED at the observation. It was 312 at `75f55f8e7e`.
- **AC2** — When the same run of the program ends, the `first.live` median is at most three quarters of
  the `landed.live` median, and `first.archive` is at most three quarters of `landed.archive`. The ledger
  records all four lines.
  Red when: the walk still starts at HEAD. With both readers unchanged a run over two build folders gave
  no gain (observed 2026-12-24).
  figure: the ratio is PINNED here, against a measured 0.42 and 0.52. The medians are DERIVED.
- **AC3** — When `read_first_commit_date` of the new library runs in a scratch repository, it gives the
  answer of the walk from HEAD, `git log --follow --diff-filter=A --format=%cs -- <path> | tail -1`, on
  each of these paths, and exits 0 under `set -u`:
  - a record added on 2026-01-01 and renamed to an archive on 2026-02-01 reads `2026-01-01`;
  - a path added on 2026-02-01, removed, and added again on 2026-04-01 as a copy of a file added on
    2026-01-01 reads `2026-01-01`;
  - a path that entered inside a merge commit on 2026-02-01, was removed, and was added again on
    2026-04-01 reads `2026-04-01`;
  - a path with no commit prints nothing.
  Red when: the walk starts at the oldest touch, which reads `2026-02-01` on the second path and nothing
  on the third, or at the oldest add alone, which reads `2026-02-01` on the second (observed 2026-12-24).
- **AC4** — When `grep -n "every commit that adds the path" tools/unattended/lib-unattended.sh` runs, it
  finds the comment above the function, and that comment names both histories of section 4's table as the
  reason. It says that the two walks can differ wherever the path has more than one add, or where a merge
  joins a line of history that lacks the path, and it names the three shapes below the table as seen to
  differ. `git diff --name-only` of the unit names no caller and no file of `tools/drift-audit/`.
  Red when: the comment still says only that the walk takes the oldest add, as it does today, or it calls
  one shape the only difference left, or a caller was edited.

## 6. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `unattended kit gate` · `routed-commits selftest` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `drift-audit selftest` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms`

The suite `tools/unattended/check-unattended.test.sh` gains five assertions beside its tFloor arm: the two
histories of AC3, a third history whose path two parallel lines each add, a signed add, and the probe that
its signature prints. The arm of `tools/unattended/unattended.test.sh` that matches the whole `GIT` line
moves with that line.

New arm: `tools/unattended/check-unattended.test.sh` · covers AC3 · the walk started at the oldest touch, which fails both histories of AC3, and `tail -1` after the list of adds, which fails the first · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_1`, each up by two
New arm: `tools/unattended/check-unattended.test.sh` · covers none · the wrapper without its `log.showSignature` pin, over a signed add · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_1`, each up by two more
New arm: `tools/unattended/check-unattended.test.sh` · covers none · `head -1` after the list of adds, a walk from the newest add alone, over a path that two parallel lines each add · `FLOOR_ASSERTIONS` and `FLOOR_SHARD_1`, each up by one more
New arm: `tools/unattended/unattended.test.sh` · covers none · the library of `f21855a5a1`, whose `GIT` line has no such pin · none

The older arms date a renamed archive, a rotated live record and a twice-rotated folder, and
`tools/drift-audit/selftest.py` holds the reader against the Python port. Each of those fixtures holds a
path with one add, where the oldest add and every add are the same start, so none of them holds what this
unit added. No arm pins a date of the three shapes of section 4. The suites are slow, so their runs are
owed until the owner types `slow suites:`. AC1 and AC3 observe the reader's dates directly, and no
criterion observes the pin. No gate checks the speed after this unit lands.

## 7. Open questions

- **F1 — where does the rename walk start?**
  (a) At the oldest touch, as the unit was first asked for. The two histories of section 4's table then
  read differently from today. The `tenancy` read saves one git call.
  (b) At every commit that adds the path. Both histories read as they do from HEAD, and so does each tracked
  record, at about the same cost as (a). The merge shape of section 4 differs from HEAD under (a) and (b)
  alike. It was found after the pick.
  Recommendation: (b).
  RESOLVED (owner, 2026-12-24): (b). The walk starts at every commit that adds the path.

## 8. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · sections 1, 2, 4, 5, 6, 7 and 9 · section 7, F1 · the owner picked (b), so the title,
  S1, S3, AC1 to AC4, the code block, the table and the figures follow it. S2 is gone: the `tenancy` read
  needs the oldest touch, which may be a merge. The ledger row and the two recall legs it brought are gone
  too, because the change keeps the count of code lines.
- rev-3 · 2026-12-24 · section 4 · the timing instrument's file is renamed to the dated form; nothing else moves.
- rev-4 · 2026-12-24 · section 4 · the owner lifted the wait for `dFurnishedOrders`, so the rollout names the base it is built on.
- rev-5 · 2026-12-25 · sections 2, 4, 5, 6 and 9 · S3, AC4 · round 1 of the closing review found more
  differences between the walks than one, no arm for the every-add start, and a reader that signature text
  silences. The new paths of section 4 bring three guarded legs into section 6. Folds
  `2026-12-25-build-TOOL-aBusyIdler-4-deviation-9`,
  `2026-12-25-build-TOOL-aBusyIdler-4-deviation-10`, `2026-12-25-build-TOOL-aBusyIdler-4-deviation-11` and
  `2026-12-25-build-TOOL-aBusyIdler-4-deviation-12`.
- rev-6 · 2026-12-25 · section 4 and section 6 · item 2 of round 2 of the closing review found that no arm refused a
  walk from the newest add alone, so a third history joins the arms, with its floors and its widen record.
  Folds `2026-12-25-build-TOOL-aBusyIdler-4-deviation-13`.

## 9. Reuse audit

The seam is `tools/unattended/lib-unattended.sh#read_first_commit_date`, changed in place, with the
`GIT` wrapper of the same file, which pins `log.showSignature=false` for each read through it. The list
of adds is the pruned `--full-history` read its floor and `tenancy` branches already make, narrowed to
adds. No reuse scout record names this unit. The callers were read at the base: `check_landed_facts_due`, `print_abort_notice`, `run_settle` and
two sites of `tools/unattended/check-unattended.sh`. Each takes a date or nothing, so none changes.

`gotchas.py --for-paths` over the library selects these classes, among others:

- `fixture-passes-by-finding-nothing` — AC1 counts its reads and its distinct dates.
- `two-answers-to-one-question` — the Python port keeps the walk from HEAD, so the two can
  differ wherever the path has more than one add, or where a merge joins a line that lacks it, and the
  date can then be earlier or later (section 4). The port's self-test compares them over its own fixture.

Recall terms used: read_first_commit_date --follow diff-filter=A tenancy floor rotation archive RUN.md oldest add full-history first touch grandfather
