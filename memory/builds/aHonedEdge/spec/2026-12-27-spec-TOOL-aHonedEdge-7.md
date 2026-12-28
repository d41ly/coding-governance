# TOOL-aHonedEdge-7 — the grader leaves no folder behind in a copy's git folder

**Status:** CLOSED · rev-1 · 2026-12-27 · node a · Tier-1 · base a030d58b · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-7-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-7-acceptance-ledger.md) | log | — |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-prompt-TOOL-aHonedEdge-7-spec-brief.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-7-spec-brief.md) | research | — |
| [2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md](../reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md) | diff-review | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 |

<!-- /gen:spec-records -->

## 1. Goal

`run_command` of `tools/improve/prove.py` deletes the files a command left in the copy's `.git` and keeps the folders that
held them. A later command that lists `.git` then differs between the two copies, and a commit that changed nothing reads
`behaviour-changed`. After this unit a run leaves the folders of `.git` as it found them.

## 2. Scope (IN)

- **S1** — After a run, a copy's `.git` holds the folders it held before the run and no other, `objects` apart. A folder
  that the run made goes, and one that it took away comes back empty. Observed by AC1, AC2 and AC4.
- **S2** — What a reading reports as left behind stays: each file by its name, and no folder. Observed by AC3 and AC4.
- **S3** — One arm in `check_runs` of `tools/improve/selftest.py`, for S1 and S2. Observed by AC5.

## 3. Non-goals (OUT)

- A verdict rule, a bound, a count, a verdict line, a key of `--json`, or the first two values of `scan_copy`.
- Files of `.git` that a run changed or deleted, and anything under `objects`. They stay as they are today.
- A link to a folder inside `.git`. The walk does not enter one, so it is neither reported nor removed, as today.
- The regrading of the trial. TOOL-aHonedEdge-4 does it, by the rule that
  `memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-7-spec-brief.md` fixed beforehand.
- An edit of the spec of TOOL-aHonedEdge-1, which is closed.

## 4. Design

`scan_copy` already walks `.git` and skips `objects`. It returns a third value, the set of folders that walk entered. Its
one caller is `run_command`, which reads the first two values by position, so `left` is computed as before.

`run_command` does two more things after the loop that deletes the fresh files:

1. Each folder in the second scan and not in the first is removed with `remove_tree`, which the file already carries. In
   sorted order a parent goes first, and `remove_tree` answers True for a child that went with it. Everything under such a
   folder is the run's own, because a file from before the run lies in a folder from before the run.
2. Each folder in the first scan and not in the second is made again with `os.makedirs(name, exist_ok=True)`.

`remove_tree` never raises and answers False when it failed. That answer raises `Refused` with the folder's path under the
copy. A fresh file that cannot be deleted already ends the grading with exit 2, and a folder that stays would bring this
defect back in silence.

A probe on 2026-12-27 ran the arm's commands over the fixture's bench with today's code. The old copy's listing was
`['HEAD', 'config', 'index', 'logs', 'objects', 'refs']`, and the new one's also held `planted`. The two listings were
equal before the writer ran, so the writer alone makes the difference.

### The arm

It runs three commands with `prove.run_command` in the bench that `check_runs` already has:

1. The lister, `print(sorted(os.listdir('.git')))`, on the old side. This is the kept reading.
2. The writer on the new side. It makes `.git/planted/deep`, writes `row` in it and removes `.git/refs/tags`, a folder
   that `git init` makes and that is empty here.
3. The lister on the new side.

Its assertions: the writer exits 0 and its `left` is `['.git/planted/deep/row']`; `scan_difference` of the two
listings is None; the folders of the new copy's `.git` are the same before and after the writer. The arm lists those
folders with `rglob` and not with `scan_copy`, so that it does not share the code it checks. `run_new_side` turns a
`scan_difference` into `behaviour-changed`, so None there is what keeps such a commit from being refused.

The arm stands in `check_runs`, before the timeout case. A part of its own would change what the budget row of the suite
says about its parts.

### Files touched (estimate)

`tools/improve/prove.py` · `tools/improve/selftest.py`

`memory/map/generated/symbols.json`, only if the builder adds a definition. The design adds none.

### Bug classes

- `swallowed-delegate-reads-as-clean` — `remove_tree` answers False and raises nothing, so its answer has to be read
- `fixture-passes-by-finding-nothing` — a writer that failed would leave the listings equal, so the arm reads its exit and
  the file it left

### Alternatives rejected

- `os.rmdir` from the deepest folder up. It fails on a link inside a new folder, where today's code grades the commit.
- Removing each empty folder after a run. `git init` makes empty ones, and `refs/tags` would go from one copy alone.
- Building the copies again for each command. It costs a checkout per command.

## 5. Acceptance criteria

The builder observes these with a probe in the scratch folder. It imports `selftest` from `tools/improve`, takes
`selftest.build_fixture()["bench"]` and calls `prove.run_command` with the lister and the writer of §4. `python -B` keeps
bytecode out of the tree. The fixture took 62 seconds on node a on 2026-12-27, PINNED, and the runs about one.

- **AC1** — When the lister runs on the old side, the writer on the new side and the lister on the new side,
  `prove.scan_difference` of the two listings is None.
  Red when: a folder the writer made stays; today the difference names `planted` on stdout line 1.
- **AC2** — When the writer has run on the new side, the folders that `rglob` finds in that copy's `.git` are the set it
  found before. `.git/refs/tags`, which was empty, and `.git/refs/heads`, which was not, are both there.
  Red when: only new folders are handled, or each empty folder is removed.
- **AC3** — When the writer runs, its reading's `left` is `['.git/planted/deep/row']`.
  Red when: a folder is named as left behind, or the file goes with its folder before it is reported.
- **AC4** — When a command makes an empty folder `.git/bare` and nothing else, its `left` is `[]` and the folder is gone.
  With `prove.remove_tree` replaced by a stand-in that answers False, the same command raises `prove.Refused`, and the
  text names `.git/bare`.
  Red when: only the folders of reported files are removed, or a removal that failed is passed over.
- **AC5** — When `selftest.check_runs` is called with a function that prints the name of each assertion that does not hold,
  it prints nothing. With `prove.py` as it was before the repair, the same call prints the arm's assertions on the listing
  and on the folders, and no other.
  Red when: the arm passes on the code before the repair, or an assertion that `check_runs` holds today fails.

## 6. Gates

`improve selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

The close runs these. The leg `improve selftest` waits for the owner's typed opt-in.

New arm: tools/improve/selftest.py · covers AC1 AC2 AC3 · the call of AC5 over `prove.py` as it was before the repair · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-27 · initial draft.
