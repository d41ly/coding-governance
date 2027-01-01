# TOOL-aForeignRunner-3 — a cold brief-recorded run costs a batch, not a process per unit

**Status:** CLOSED · rev-3 · 2026-12-30 · node a · Tier-2 · base 391f0ab1 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-30-build-TOOL-aForeignRunner-1-causes.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md) | research | TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 |
| [2026-12-30-build-TOOL-aForeignRunner-1-runlog-72b06bdd.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-runlog-72b06bdd.md) | log | TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 |
| [2026-12-30-build-TOOL-aForeignRunner-3-1-acceptance-ledger.md](../build/2026-12-30-build-TOOL-aForeignRunner-3-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-TOOL-aForeignRunner-3-deviation-2.md](../build/2026-12-30-build-TOOL-aForeignRunner-3-deviation-2.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-3-deviation-3.md](../build/2026-12-30-build-TOOL-aForeignRunner-3-deviation-3.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-3-deviation-6.md](../build/2026-12-30-build-TOOL-aForeignRunner-3-deviation-6.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-3-reuse-scout-a.md](../build/2026-12-30-build-TOOL-aForeignRunner-3-reuse-scout-a.md) | research | — |
| [2026-12-30-build-TOOL-aForeignRunner-3-seen-red.md](../build/2026-12-30-build-TOOL-aForeignRunner-3-seen-red.md) | journal | — |
| [2026-12-30-build-TOOL-aForeignRunner-3-widen-3.md](../build/2026-12-30-build-TOOL-aForeignRunner-3-widen-3.md) | widen | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md) | research | TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-1-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-2-spec-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-3-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-4-spec-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-4-spec-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-5-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-5-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-6-reuse-scout.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-6-reuse-scout.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-fold-2.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-fold-2.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-fold.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-fold.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-spec-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-spec-brief.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-3-unit-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-unit-brief.md) | research | — |
| [2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md](../reviews/2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md) | diff-review | TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 |

<!-- /gen:spec-records -->

## 1. Goal

A runner's clone holds no verdict store, so `brief-recorded` regrades every closed unit there and outruns its
declared ceiling. After this unit a cold run starts no process per unit on the common path, and every line it prints stays as
it is.

## 2. Scope (IN)

- **S1** — `build_commit` in `tools/unattended/lib-unattended.sh` visits only the commits that name the unit, where the
  caller declares `_BC_CANDS`. The place of each in the memoised range list decides the order, the cap and
  `TRUNCATED`. Observed by AC2.
- **S2** — `read_commit_paths` in the same file fills `_BC_FILES` with the file list of many commits from one
  `git show --stdin`. `build_commit` reads a commit's list there before it starts a `git show`. Observed by AC2 and AC4.
- **S3** — `check_build_paths` holds the test of a file list against the record surface, once, for both reads. It runs in
  bash where the surface is spelled in plain path characters, and through today's `grep` pair otherwise. Observed by AC2
  and AC3.
- **S4** — `tools/unattended/check-brief-recorded.sh` declares both caches. Before it grades, it reads the run-state
  claim, the last brief row and the brief's blob of every unit the store did not answer, in two batches. Its first pass
  reads `opened:` in bash. Observed by AC1 and AC3.
- **S5** — A batch that fails, or that leaves a commit or a unit out, answers nothing for it, and today's read of that
  one item runs. Observed by AC4 and AC5.
- **S6** — `tools/unattended/check-pass-order.sh` declares both caches too, and changes nothing else. Observed by AC6.
- **S7** — New arms in three suites, listed in §7. Observed by AC2, AC4, AC5 and AC6, which the arms repeat.

## 3. Non-goals (OUT)

- No ceiling and no timeout moves, and the workflow file is not touched.
- The verdict store stays as it is: its key fields, its body grammar and what may be stored. No store travels between
  runners.
- No outcome, count or printed line of either leg changes.
- The driver declares no cache. It can commit between two calls, so its reads stay today's.
- The other per-build reads of the first pass stay: `base:`, the claim at HEAD and the CLOSED ids.
- The branches for a unit built after its run finished stay as they are. Eight units take them, by the same record §4
  cites.
- No kit version is raised here. The lander does that at the push.

### Edges

none

## 4. Design

### What a cold run costs, measured

All PINNED on node a on 2026-12-30, over HEAD's history of 17426 commits. The rows marked C are from
`2026-12-30-build-TOOL-aForeignRunner-1-causes`, measured at `0ac52fdf`.

| Fact | Value | Kind |
|---|---|---|
| build READMEs · builds graded · closed units | 309 · 102 · 2130 | PINNED |
| units with no build commit in range | 241 | PINNED |
| distinct commits naming one of those units | 3441 | PINNED |
| one `git show --stdin` over all 3441 | 0.5 s, 2.1 MB, every commit answered | PINNED |
| its lists against one `git show` per commit, 77 commits, 19 of them merges | 0 differ | PINNED |
| places indexed over the 102 ranges | 911696, at 6 µs each, about 6 s | PINNED |
| run-state records at the build commits | 1889 records, 94.7 MB | PINNED |
| one `cat-file --batch` and one `awk` over them | 1.3 s | PINNED |
| a 289159-byte record through the coprocess, and through `git show` | 615 ms, and 93 ms | PINNED |
| `opened:` read through `sed` and `head`, once per README | 76 ms each, about 23 s | PINNED |
| one `declare -p _SUBJ` over the 17426 subjects, its output dropped | 13 ms | PINNED |
| one `rev-list --reverse` over a range | about 0.1 s | PINNED |
| C · a whole cold run | 1979 s: the walk 723, the grading 659, the run-state reads 427 | PINNED |
| C · its first pass, the subject cache and the store | 136 s, 12 s and 13 s | PINNED |
| forks of the leg over a fixture of 4 units, and of 12 | 117, and 221: 13 a unit | PINNED |

**The bound.** The fork count of a cold run does not depend on the number of units. What is left is the first pass
without its `opened:` pipeline, the subject cache, the store, two `rev-list`s a range, the index and the batches. The rows
add up to about 180 s on this node (DERIVED). A runner on which all of that takes three times as long needs about 540 s,
six tenths of the leg's declared ceiling (DERIVED). AC3 observes the bound as a count over a fixture, and no clock decides
it.

### `_BC_CANDS`, the candidate map

An associative array the caller declares: unit id to the commits whose attribution tokens carry it, in any order. The two
legs already build it beside `_SUBJ`, as `BR_CANDS` and `PO_CANDS`, and each is renamed to it. `build_commit` honours it
only where `_SUBJ` and `_BC_MEMO` are declared too, because all three rest on a HEAD that does not move.

`build_commit` finds each cache by its exact name, once per call and before the walk, with
`compgen -A arrayvar -X '!<name>' <name>`: the two old ones, this map and `_BC_FILES`. `compgen` completes a prefix, and
the `-X` filter drops every longer name, so an array named as a cache with a suffix opts into nothing. It lists an array
only where it was declared with a value, an empty one included, so a caller opts in with `declare -A <name>=()`, and a
bare `declare -A <name>` does not opt in. `declare -p`, which asked for the two old ones before, prints the whole array to
answer. That costs the 13 ms of the table for the subjects and more for the memo's lists, on every call this unit exists
to make cheap.

1. The range list comes from `_BC_MEMO`, under today's key, which `check-pass-order.sh` also reads. Where the index of
   step 2 is of that same key and covered, the memo is not read, since even asking it for a key copies the list. An empty
   memo is one its caller reset, so there the list is read afresh, and a fresh list drops the index.
2. The list is indexed once per key into `_BC_AT`, commit to place, with the length beside it. One index is held, for the
   last key asked. Units come grouped by build, so an index serves a whole build.
3. While it indexes, a commit that `_SUBJ` lacks marks the key as not covered. That is a range outside HEAD's
   history, whose commits the map cannot hold. The whole walk runs there, as today.
4. The unit's candidates that have a place are visited in the order of their places. The place is the `_bc_n` of today's
   walk, so a place past the cap answers `TRUNCATED`.
5. A visit asks today's two questions: the whole-token match, and the file list.
6. When the candidates run out and the list is longer than the cap, the answer is `TRUNCATED`. That is the sentinel today's
   walk reaches.

### `_BC_FILES`, the file lists

`read_commit_paths <sha>…` runs one `GIT show --pretty=format:%H%x09 --name-only --stdin` over the distinct commits it is
given, and nothing at all for none, because `git show` with an empty list shows HEAD. It finds `_BC_FILES` by the same
filtered `compgen`, and returns with nothing read where the caller has not opted in. It must be `show`: `log` prints no
diff for a merge, where `show` prints the combined one that `build_commit` reads today.

- A line that ends in a raw tab opens a commit. Git quotes a path that holds a tab, so no path can read as one.
- The output is captured whole and split in memory, with globbing off. A `read` loop on a pipe takes one byte per call,
  about 2 ms for each KB here (PINNED 2026-12-30).
- On a non-zero status nothing is kept. On zero, each commit that printed its line gets an entry, an empty one where it
  changed nothing. An answer short of commits was cut, so the last list it opened is dropped too. A commit without an
  entry is read alone, as today. A cut inside the very last list, by a `git` that exits 0, is not seen.

### `check_build_paths`

It answers whether a list holds a path outside the record surface. That surface is today's: the build folder, every
build's `BACKLOG.md` and `README.md`, and the prefixes from `GENERATED_INDEXES` and `SHARED_RECORDS`. Those are
regular expressions to `grep` now, so a dot in one matches any character. Bash tests one joined expression per path, and
only where the build folder and each prefix hold nothing but letters, digits, `_`, `.`, `/` and `-`, which mean the same to
both engines. Any other value takes the `grep` pair, fed from the list.

### The leg's prefetch

It runs once, after the store's lookup and before the grading loop, over the units with no hit:

| Batch | Asked for | Kept, by unit |
|---|---|---|
| `read_commit_paths` | every candidate of every such unit | the lists, by commit |
| — | `build_commit` over the run's range, in the main shell | the pick |
| `cat-file --batch`, into one `awk` | `<pick>:<run-state file>` | base, phase and witness, and the last brief row |
| `cat-file --batch-check` | `<pick>:<path of that row>` | the object id, where it is a blob |

- The `awk` program carries `CLAIM_AWK`'s rules, spelled once: the program that reads one record and the one that reads a
  batch share that text. It finds the row as `grep -F` and `tail -1` do, the last line holding
  ` brief · item <id> · reason `.
- It frames objects by their byte size, so it runs under `LC_ALL=C` and with `BINMODE=3`. Without the second, GNU awk on
  this node drops the CR of a CRLF line (`KICK-aFullMint-2`), and the count would run into the next object.
- Where an object header is due, a line ending in ` missing` is an absent object: it is skipped and the program goes on.
  Any other line that is no header ends the program.
- It prints a unit's six lines only once the object is whole: the unit's number, the claim's three values, the row, and
  the number again. The reader keeps nothing before the sixth, and nothing where its number is not the unit's. A stream
  cut short, or a filter killed inside a row, therefore leaves its units unanswered, and never one half read.
- A `--batch-check` answer that is not a blob is not trusted. Today's `ls-tree` runs, because it reads a path that ends in
  a slash or opens with a dot in its own way. The names go in on stdin, so no shell rewrites `<commit>:<path>`.
- The grading loop takes each kept answer where it is set, and today's read where it is not. A stored body that
  does not parse is regraded by today's reads.
- A unit graded at a later commit reads that commit's record as today, and not the batch's row.
- The probe behind the base, for a unit with no row, is `build_commit` again, so it starts no process past the range's
  one `rev-list`.
- With no miss, no batch runs, so a warm run costs what it costs now, less the `opened:` reads.
- `opened:` is the first README line that opens with it, its leading white space dropped, as `sed` and `head` give it. Bash
  reads it, except a value that ends in a CR, which goes to the `sed` and `head` pipeline it had. On Windows `sed` drops
  that CR and the README is graded, and elsewhere the CR stays and the README is skipped, so each platform keeps its answer.

The leg's bytes and the library's are part of the store's key, so the first run on every node after this lands is cold.

### `check-pass-order.sh`

It renames its map, calls `read_commit_paths` for the units with no hit, and keeps every other read. Three of its six
forks a unit go. The probe behind the anchor alternates with the range walk there, so a folder-anchored build can index
one range twice. An index costs less than the walk it replaces.

### The parity probe

The criteria run this script, kept in the run's scratch. It reads each answer twice over real history, first with no new
cache and then with both.

```bash
#!/usr/bin/env bash
# <scratch>/bc_parity.sh <stride> — build_commit's answers read both ways over this repository's closed units
. tools/unattended/unattended.sh; set +eu
declare -A _SUBJ=() _BC_MEMO=() cands=(); units=(); a=(); d=0; tr=0; un=0
while read -r c rest; do _SUBJ[$c]=" $rest "
  for t in $rest; do case $t in [A-Z]*-*[0-9]) case ${cands[$t]} in *" $c") ;; *) cands[$t]+=" $c" ;; esac ;; esac; done
done < <(read_attribution_tokens HEAD)
G=$(sed -n 's/^GENERATED_INDEXES="\(.*\)"$/\1/p' .unattended.conf); G=$(resolve_generated_indexes "$PWD" "$G" memory)
R=$(sed -n 's/^SHARED_RECORDS="\(.*\)"$/\1/p' .unattended.conf)
for r in memory/builds/*/README.md; do b=${r%/README.md}
  base=$(sed -n 's/^base: *//p' "$b/RUN.md" 2>/dev/null | head -1); git cat-file -e "$base^{commit}" 2>/dev/null || base=""
  for i in $(grep ' CLOSED ' "$r" | grep -oE "[A-Z]+-${b##*/}-[0-9]+" | sort -u); do units+=("$i $b $base"); done
done
s=(); for ((k=0; k<${#units[@]}; k+=${1:-1})); do s+=("${units[k]}"); done; units=("${s[@]}")
run_walk() { # -> OUT, both windows' answers for one unit
  build_commit "${3:+$3..}HEAD " "$1" "$2" "$G" "$R" >/dev/null; OUT=$_BC_OUT
  build_commit "${3:-HEAD}" "$1" "$2" "$G" "$R" 400 "" >/dev/null; OUT+=" $_BC_OUT"; }
for u in "${units[@]}"; do run_walk $u; a+=("$OUT"); done
declare -A _BC_CANDS=() _BC_FILES=(); w=()
for u in "${units[@]}"; do _BC_CANDS[${u%% *}]=${cands[${u%% *}]}; w+=(${cands[${u%% *}]}); done
declare -F read_commit_paths >/dev/null && read_commit_paths "${w[@]}"
for k in "${!units[@]}"; do run_walk ${units[k]}; case $OUT in *TRUNCATED) tr=$((tr+1)) ;; " "*) un=$((un+1)) ;; esac
  [ "$OUT" = "${a[k]}" ] || { d=$((d+1)); echo "differ: ${units[k]} · ${a[k]} · $OUT"; }; done
echo "compared ${#units[@]} · unbuilt $un · truncated $tr · batched ${#_BC_FILES[@]} · differ $d"
```

### The fork fixture

`<scratch>/setup.sh <units>` builds one repository in its working directory. It holds one build whose closed units were
each built during the run, with a brief, each commit at its own committer second.

```bash
n=$1; d=memory/builds/tCold; git init -q -b main .; git config user.email t@t.test; git config user.name t; git config core.autocrlf false
mkdir -p $d/prompts src
printf 'MEMORY_ROOT=memory\nBRIEF_RECORDED_CUTOFF="2026-01-01"\nPASS_ORDER_CUTOFF="2026-01-01"\nSHARED_RECORDS="memory/DECISIONS.md"\n' > .unattended.conf
{ printf -- '---\nslug: tCold\nopened: 2026-06-01\n---\n# tCold\n<!-- gen:build-units -->\n'
  for ((i=1;i<=n;i++)); do printf '| [TOOL-tCold-%s — u](spec/s.md) | 1 | 2 | CLOSED | rev-1 | 2026-06-01 |\n' $i; done
  printf '<!-- /gen:build-units -->\n'; } > $d/README.md
t=1780000000; run_commit() { t=$((t+60)); git add -A; GIT_COMMITTER_DATE="@$t +0000" git commit -q --no-verify -m "$1"; }
run_commit base; b=$(git rev-parse HEAD)
printf '# tCold\n## Run facts\nbase: %s\nphase: BUILDING\nwitness: %s\n## Parked\n' $b $b > $d/RUN.md; run_commit "run state"
for ((i=1;i<=n;i++)); do printf 'brief %s\n' $i > $d/prompts/b$i.md; h=$(git hash-object $d/prompts/b$i.md)
  printf '2026-06-02T00:00:00Z brief · item TOOL-tCold-%s · reason %s %s\n' $i ${h:0:12} $d/prompts/b$i.md >> $d/RUN.md
  printf '%s\n' $i > src/f$i.sh; run_commit "TOOL-tCold-$i builds its part"; done
```

`<scratch>/cold.txt` holds two rows for the fork counter, ids `cold-4` and `cold-12`, tab-separated: `<id>`, the running
bash as `major.minor`, `1`, `bash <scratch>/setup.sh <units>`, the command that runs the leg from `$ROOT`, `1`,
`abcdef12` and `seeded`. `<scratch>/order.txt` holds the same two over `check-pass-order.sh`, ids `order-4` and
`order-12`. Their ceiling of 1 is there to be passed: the counter then prints its count and its sites.

### Inventory

In the library `read_commit_paths` and `check_build_paths`, and the caches `_BC_CANDS`, `_BC_FILES` and `_BC_AT`. In the
leg at most one function for the prefetch, `read_unit_batches`. Functions are graded by the `sh.function` cell of
`.lexicon.conf`. No conf key, no verb, no check number and no file.

### Files touched (estimate)

- `tools/unattended/lib-unattended.sh` — the walk, the two functions and the notes above `build_commit`
- `tools/unattended/check-brief-recorded.sh` — the map's name, the prefetch, the grading loop's reads and `opened:`
- `tools/unattended/check-pass-order.sh` — the map's name and one call
- `tools/unattended/check-brief-recorded.test.sh` — arms
- `tools/unattended/check-pass-order.test.sh` — an arm
- `tools/unattended/check-unattended.test.sh` — arms beside the walk memo's, and the floor
- `memory/project/shell-role.txt` — the rows of the shell files that grow, through a widen record in this build's
  `build/` folder
- `memory/map/generated/symbols.json` — rendered

### Bug classes

- `one-unreadable-item-voids-the-batch-verdict` — a bad object must cost its own unit a read, and never the run its answer.
- `fallback-fabricates-the-passing-value` — an empty file list reads as "touched only records", so the unit reads
  unbuilt. An entry exists only where the batch named the commit.
- `row-driver-emits-a-plausible-file-with-rows-missing` — a batch cut short looks like a short answer.
- `conf-value-interpolated-into-a-regex` — the surface's prefixes are conf values, and two engines read them.
- `id-matched-as-a-substring` — the row is found by its whole field, both separators included.
- `hot-path-reads-its-input-twice` — the grading loop must not read again what the prefetch kept.
- `process-creation-is-the-suite-cost` — a `$(…)` for each unit is a process too.

### Alternatives rejected

- The run-state reads through the coprocess the leg holds — lost to F1's measurement ·
  `tools/unattended/lib-unattended.sh`
- The candidates taken in the map's own order, reversed — lost to dates that run backwards along ancestry, where the
  range's order differs · `tools/unattended/check-brief-recorded.sh`
- The verdict store carried between runners as a CI cache — lost to scope, since it edits the workflow file and leaves a
  first run red · `.github/workflows/remote-ci.yml`

## 5. Production-readiness checklist

- security — no new input and no new write. Commit names, paths and ids reach git on stdin, never on a command line,
  and git's replace and graft pins hold for each batch through `GIT`.
- perf / scale — the table in §4. The lists, the places and the rows stay in memory: a few MB at today's history.
- error / empty / loading states — each batch that fails or falls short leaves today's read in its place. No candidate,
  no miss and an empty commit each have a stated answer above.
- observability — the summary lines are unchanged. A batch that always failed would show as time only, and AC3's count
  and the arms are what notice it.
- risks — a pick that changes silently is the one that matters, since it can grade a unit unbuilt. AC1 and AC2 compare
  every line and a stride of the picks over real history.
- testing — the probe, the fork count, the whole-output comparison and the arms.
- migration — none. Every stored verdict misses once, because the leg's bytes are in the key.
- user docs — N/A — no option, output or file that a user reads changes.

## 6. Acceptance criteria

`<scratch>` is the run's scratch directory. The clone sits on a short path, `%TEMP%/fr3`.

- **AC1** — When the leg runs cold over this repository twice, once with the kit of the base and once with this unit's,
  `cmp <scratch>/base.txt <scratch>/new.txt` finds no difference and both exit codes are the same. Both runs are in one
  fresh clone of this branch. The first follows `git checkout 391f0ab1 -- tools/unattended`, which leaves HEAD where it is,
  the second `git checkout HEAD -- tools/unattended`, and `.git/history-verdicts` is removed before each.
  Red when: any unit's outcome, any count or any named commit moves.
  - cost: the base side takes about 33 minutes here, by the record §4 cites. This unit's side should take about three.
  - permission: the command is the leg's own, which a role agent is refused. The main loop runs it.
- **AC2** — When `bash <scratch>/bc_parity.sh 40` runs from the repository's root, its last line reads `differ 0`, with
  `batched`, `unbuilt` and `truncated` each above 0.
  Red when: a candidate is visited out of its place, the cap is read against the candidates' count, or a range outside
  HEAD's history is answered from the map. At the base `batched` reads 0.
  - cost: over two minutes at the base, for 77 units (PINNED 2026-12-30).
  - figure: the counts are derived at the run.
- **AC3** — When `bash tools/gate-lint/fork-count.sh <scratch>/cold.txt . --sites` runs, `cold-4` and `cold-12` print the
  same `measured` number, and it is at most 90.
  Red when: any read of the common path starts a process per unit. The base prints 117 and 221 (PINNED 2026-12-30).
- **AC4** — When AC2's command runs with a `git` first on `PATH` that exits 128 on a `show` with `--stdin` and passes
  every other call on, the last line reads `batched 0` and `differ 0`. With one that prints the first half of that
  output and exits 1, it reads the same.
  Red when: a failed batch leaves an entry, empty or cut, and a built unit reads as unbuilt.
- **AC5** — When `check-brief-recorded.sh` runs over a fixture that holds every outcome, with each batch in turn failing, answering
  nothing with exit 0, and cut in half, each output equals the output with no batch failing. One fixture record is CRLF, one
  unit has two rows, and one row's path ends in a slash.
  Red when: a missing answer is read as an absent record, an absent row or an absent path.
  - permission: this is the leg's own command over a fixture, which a role agent is refused. The main loop runs the arms'
    block.
- **AC6** — When `bash tools/gate-lint/fork-count.sh <scratch>/order.txt . --sites` runs, no site in
  `lib-unattended.sh` counts more for `order-12` than for `order-4`, and the two totals differ by 24.
  Red when: `check-pass-order.sh` declares one cache and not the other. The base prints 95 and 143, which differ by 48
  (PINNED 2026-12-30).

## 7. Gates

`brief-recorded` · `pass-order history` · `unattended kit gate` · `routed-commits selftest` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/unattended/check-unattended.test.sh · covers AC2 AC4 · the visits taken in the map's order, the cap read against the count of candidates, the not-covered mark dropped, an entry kept from a failed batch, and the `-X` filter dropped from a cache's test · the suite's assertion floor, raised by the arms' count
New arm: tools/unattended/check-brief-recorded.test.sh · covers AC3 AC5 · one read put back into the loop, `BINMODE` dropped, a missing answer read as empty, the claim and the row kept at the fifth line, an `awk` put back for each unit, and the map declared under another name · none
New arm: tools/unattended/check-pass-order.test.sh · covers AC6 · the call of `read_commit_paths` taken out, a process put into `build_commit`'s visit, and the map declared under another name · none

The first line's arms read each answer with the caches and without, over a merge commit, a commit naming two units, a
unit whose earlier candidate touches only records, a capped walk that truncates, one that ends exactly at its cap, a base
that HEAD does not reach, a surface prefix that is no plain path, and a batch that fails. One more declares arrays named as
the caches with a suffix. The second counts `git` calls through a stub on `PATH`, over a fixture of two sizes, as the walk
memo's arm does.

The second and the third also count every fork of their leg over two sizes, through the gate-lint kit's `fork-count.sh`,
which `measure_leg_cost` in `tools/unattended/fixture-kits.sh` runs. In the second the two totals are equal. In the third
no site of the library grows, and the leg's own sites do, which proves the reading can move. The same trace shows that
every walk took the candidate map and visited only commits naming its unit. Where no gate-lint kit resolves, both suites
print a skip line, and neither the count nor the walk is observed.

The main loop sees each arm RED at its staged break and GREEN after, by a direct run of its block. The suites wait for the
owner's typed opt-in.

## 8. Open questions

- **FACT-QUESTION · F1 — Which read feeds the claim and the brief row: the coprocess and bash, or one batch and `awk`?**
  The brief settled the first, for a target of no process per unit. Both meet that target, so the time decides.
  - (a) one `cat-file --batch` into one `awk`, for all units.
  - (b) `read_bh_blob` for each unit, and the record read in bash.
  - Probe: a large record read both ways, and the total size of the records at the build commits. The observation that
    decides it is the total time.
  - Liveness: it can go the other way. A small record, of 4958 bytes (PINNED 2026-12-30), took 12 ms through the
    coprocess and 68 ms through `git show` (PINNED 2026-12-30).
  - Observed: the largest record took 615 ms through the coprocess, because `read` takes a pipe byte by byte, and 93 ms
    through `git show`, both PINNED 2026-12-30. At that rate the 94.7 MB cost about 199 s here (DERIVED), and three
    times that on the runner of §4. Option (a) read them all in 1.3 s (PINNED 2026-12-30).

  RESOLVED (agent, 2026-12-30, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — What does `check-pass-order.sh` take in this unit?**
  - (a) both caches: a renamed map and one call.
  - (b) the candidate map alone, which leaves one `git show` and two `grep`s for each candidate.
  - (c) neither, which leaves two ways to read one predicate among the legs that share it.
  - It passes today under its own, larger ceiling, so nothing forces this. (a) costs a few lines, and AC2 already compares the
    shared function.

  RESOLVED (agent, 2026-12-30, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-30 · initial draft.
- rev-2 · 2026-12-30 · two deviations of the built unit folded into §4 and §10, by
  `2026-12-30-build-TOOL-aForeignRunner-3-deviation-2` and `2026-12-30-build-TOOL-aForeignRunner-3-deviation-3`: an
  `opened:` value ending in a CR keeps the pipeline it had, and each cache is found by name with `compgen -A arrayvar`.
- rev-3 · 2026-12-30 · one more deviation of the built unit folded into §4, §7 and §10, by
  `2026-12-30-build-TOOL-aForeignRunner-3-deviation-6`: a unit's batch answer ends in its own number, each cache opts in
  by its exact name, and two suites count every fork and read the walks. Three loose sentences of §4 made to say what the
  code does: the last list of a short answer, the memo skipped where the index answers, and the ` missing` line.

## 10. Reuse audit

The seam is `build_commit` in `tools/unattended/lib-unattended.sh` with its two opt-in caches, `_SUBJ` and `_BC_MEMO`. The
new caches opt in the same way, and `build_commit` now finds all four by exact name with a filtered `compgen -A arrayvar`,
so an array declared with no value does not opt in. §4 holds why `declare -p` is too dear for that. No reuse scout ran for this unit,
so the finding rests on reading that function, both legs and the coprocess verbs whole. The candidate maps and the batched short-sha read with its fallback are already in the legs
(`TOOL-dQuietDisk-2`, `TOOL-dQuietDisk-3`), and the counting `git` stub is in the walk memo's arm (`TOOL-aSparedSpawn-11`).
No existing seam fits a batched read of file lists: nothing in the kit reads more than one commit's list at a time.

Recall terms used: build_commit, _BC_MEMO, _SUBJ, candidates, brief-recorded, pass-order, cat-file, batch, coprocess,
verdict-store, cold.
