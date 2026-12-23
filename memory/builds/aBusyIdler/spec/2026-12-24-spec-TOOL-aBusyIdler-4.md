# TOOL-aBusyIdler-4 — the first-commit reader starts its rename walk at the oldest touch, not at HEAD

**Status:** OPEN · rev-1 · 2026-12-24 · node a · Tier-1 · base c98353bda3 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md](../build/2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md) | research | TOOL-aBusyIdler-3 |
| [2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md](../build/2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6 |
| [2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6 |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-4-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-4-2-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

`read_first_commit_date` dates a run record with a `git log --follow` walk from HEAD, and git cannot
prune such a walk, so every commit is read. This unit starts the walk at the commit that first touched
the record. The same date comes out in about 40% of the time (PINNED 2026-12-24, section 4).

## 2. Scope (IN)

- **S1** — `read_first_commit_date` in `tools/unattended/lib-unattended.sh` first finds the oldest
  commit that touches the path, with the pruned `--full-history` read the function already uses for
  its floor. It then starts the `--follow --diff-filter=A` walk at that commit. A path that no commit
  touches starts no walk and still prints nothing, unless the floor gives a date, as today.
  Observed by AC1, AC2 and AC3.
- **S2** — The `tenancy` branch takes that commit as its own first touch and no longer reads it a
  second time. Observed by AC1.
- **S3** — The comment above the function says where the walk starts, and names the two histories of
  section 4 on which the answer differs from a walk from HEAD. Observed by AC3 and AC4.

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
No commit newer than the oldest touch can hold an older add of the same path, so that part of the walk
is waste.

### The change

These three lines replace the first walk and the `if` block that sets `_fd_own`:

```bash
_fd_o=$(GIT log --full-history --format=%H -- "$_fd_p" 2>/dev/null | tail -1)
[ -z "$_fd_o" ] || _fd_d=$(GIT log --follow --diff-filter=A --format=%cs "$_fd_o" -- "$_fd_p" 2>/dev/null | tail -1)
[ "${_fd_p##*/}" = RUN.md ] || [ "${2:-}" != tenancy ] || _fd_own=$_fd_o
```

`_fd_o` joins the `local` line, and `_fd_d` now starts there as an empty value, because the walk may be
skipped. Everything below the block stays.

### Where the two walks can differ

A walk from HEAD changes its path at the newest add it meets. The new walk sees only the oldest touch
and what came before it. So the answers differ only where the path was added again after that touch, or
where a commit outside the ancestry of that touch holds an older add. A scratch repository showed the
first kind in two shapes (observed 2026-12-24):

| History of the path | From HEAD | From the oldest touch |
|---|---|---|
| added, removed, then added again as a copy of an older file | the older file's date | the path's own first add |
| first entered inside a merge commit, removed, then added again | the date of the second add | nothing, which a caller reads as NEW |

The second kind was reasoned from how git walks and not observed. No tracked record is of either kind:
all 156 records gave one date from both walks at `75f55f8e7e` (PINNED 2026-12-24). The records held 56
distinct dates, and 17 were dated earlier than their own first touch, so the rename step was exercised.
F1 asks whether to close the table's two rows.

### Measurement

The before figures come from the two raw walks, run side by side over all 156 records (PINNED 2026-12-24)
with three workers, on a node that other sessions were using. They leave the floor out.

| Records | From HEAD: median, max | Oldest touch and walk: median, max |
|---|---|---|
| 135 live `RUN.md` | 2.1 s, 27.1 s | 1.2 s, 11.6 s |
| 21 archives | 7.4 s, 35.4 s | 4.3 s, 12.1 s |
| all, summed (PINNED 2026-12-24) | 741 s | 276 s |

The live record of `dFurnishedOrders` took 5.4 s before and 1.2 s after. Under heavier load the research
record `2026-12-23-build-TOOL-aBusyIdler-3-research-claim-and-dispatch.md` measured 9.6 to 17.0 s before
and 6.1 to 6.9 s after, and expects 0.1 to 0.4 minutes saved per unit (PINNED 2026-12-23).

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
`memory/builds/aBusyIdler/build/verb_times.py` over `.git/runlog/driver.log`. A saving of a few seconds is inside that spread. So the unit's ledger reports
the same median for the first run after landing, and no criterion grades it.

### Rollout

The unit is built only on a main that holds `dFurnishedOrders`. The base's copy of the function is read
again there first. The change is one function, and undoing it is one revert.

### Files touched (estimate)

- `tools/unattended/lib-unattended.sh`
- `memory/project/shell-role.txt`

The library loses one code line, and the ledger row for it is lowered in the same commit. The pass commit
also carries the unit's own records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **Drop `--follow`.** An archive would then date to its rotation. That moves 17 records (PINNED
  2026-12-24).
- **Keep the date in a cache.** It would be a second home for a fact git holds, with its own way to go
  stale.

## 5. Acceptance criteria

- **AC1** — When the program of section 4 runs in the unit's worktree, `cmp` prints nothing and the
  program prints `same date on <n> reads`, where `<n>` is twice the count of tracked `RUN.md` and
  `RUN.*.md` files, renamed ones included. More than one distinct date is counted.
  Red when: the walk loses `--follow`, which moves the archives that were renamed, or the oldest touch is
  read as the newest.
  cost: about 620 reads one after another, so 20 to 50 minutes on a busy node. Run it in the background.
  figure: `<n>` is DERIVED at the observation. It was 312 at `75f55f8e7e`.
- **AC2** — When the same run of the program ends, the `first.live` median is at most three quarters of
  the `landed.live` median, and `first.archive` is at most three quarters of `landed.archive`. The ledger
  records all four lines.
  Red when: the walk still starts at HEAD. With both readers unchanged a run over two build folders gave
  no gain (observed 2026-12-24).
  figure: the ratio is PINNED here, against a measured 0.57 and 0.58. The medians are DERIVED.
- **AC3** — When `read_first_commit_date` of the new library runs in a scratch repository, a record added
  on 2026-01-01 and renamed to an archive on 2026-02-01 reads `2026-01-01`. A path with no commit prints
  nothing and exits 0 under `set -u`. The two histories of section 4's table read as its last column says.
  Red when: `_fd_d` is not given its empty start, or the comment names a difference that is not there.
- **AC4** — When `grep -n "oldest touch" tools/unattended/lib-unattended.sh` runs, it finds the comment
  above the function, and that comment names both rows of section 4's table. `git diff --name-only` of
  the unit names no caller and no file of `tools/drift-audit/`.
  Red when: the comment still says only that the walk takes the oldest add, or a caller was edited.

## 6. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `unattended kit gate` · `routed-commits selftest` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `drift-audit selftest` · `recall floor` · `recall floor arms`

This unit adds and moves no arm. The arms of `tools/unattended/check-unattended.test.sh` that date a
renamed archive, a rotated live record and a twice-rotated folder already hold the reader's answers, and
`tools/drift-audit/selftest.py` holds them against the Python port. Both suites are slow, so their runs
are owed until the owner types `slow suites:`. AC1 and AC3 observe the same behaviour directly. No gate
checks the speed after this unit lands.

## 7. Open questions

- **F1 — where does the rename walk start?**
  (a) At the oldest touch, as section 4 is written and as the unit was asked for. The two histories of the
  table then read differently from today. The `tenancy` read saves one git call.
  (b) At every commit that adds the path: the first read gains `--diff-filter=A`, loses `tail -1`, and all
  its commits are handed to the walk.
  In the scratch repository of section 4 it gave the date of the walk from HEAD for both histories. It gave
  the same date on each tracked record too, at the same cost.
  Summed over them: 296 s, against 284 s for (a) and 721 s from HEAD, two workers (PINNED 2026-12-24).
  Recommendation: (b). If it is picked, S1 and S3 name the adds, S2 is dropped because the oldest touch may
  be a merge and not an add, and AC3 expects the answer of the walk from HEAD for both histories.

## 8. Revision log

- rev-1 · 2026-12-24 · initial draft.

## 9. Reuse audit

The seam is `tools/unattended/lib-unattended.sh#read_first_commit_date`, changed in place. The read of the
oldest touch is the one its floor and `tenancy` branches already make. No reuse scout record names this
unit. The callers were read at the base: `check_landed_facts_due`, `print_abort_notice`, `run_settle` and
two sites of `tools/unattended/check-unattended.sh`. Each takes a date or nothing, so none changes.

`gotchas.py --for-paths` over the library selects these classes, among others:

- `fixture-passes-by-finding-nothing` — AC1 counts its reads and its distinct dates.
- `two-answers-to-one-question` — the Python port keeps the old walk, and its self-test compares the two.

Recall terms used: read_first_commit_date --follow diff-filter=A tenancy floor rotation archive RUN.md oldest add full-history first touch grandfather
