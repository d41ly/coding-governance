# TOOL-aHonedLegs-3 — the deviation join strips its texts in one awk process and runs its pickaxe logs concurrently

**Status:** CLOSED · rev-1 · 2026-12-02 · node a · Tier-1 · base d2b98b96 · streams tooling · order 1 · closes TOOL-aHonedLegs-1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aHonedLegs-3-1-acceptance-ledger.md](../build/2026-12-02-build-TOOL-aHonedLegs-3-1-acceptance-ledger.md) | log | — |
| [2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md](../build/2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md) | research | TOOL-aHonedLegs-4 TOOL-aHonedLegs-5 |
| [2026-12-03-build-TOOL-aHonedLegs-3-agent-ledger.md](../build/2026-12-03-build-TOOL-aHonedLegs-3-agent-ledger.md) | log | TOOL-aHonedLegs-4 TOOL-aHonedLegs-5 |
| [2026-12-02-prompt-TOOL-aHonedLegs-3-brief.md](../prompts/2026-12-02-prompt-TOOL-aHonedLegs-3-brief.md) | research | — |
| [2026-12-03-review-TOOL-aHonedLegs-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aHonedLegs-3-closing-diff-review-round1.md) | diff-review | TOOL-aHonedLegs-4 TOOL-aHonedLegs-5 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `routed commits name a specced unit` spends nearly all of its wall inside the deviation
join it hosts. A profile of `python tools/memory-tree/routed_commits.py` at `d10208f4a` counted
16182 awk processes and 1102 `git log -S` processes in a wall of 1635.0 s (PINNED, measured
2026-12-02 09:35Z beside a running bar, quoted in the unit's brief). This unit starts one awk
process per run and runs the pickaxe logs under a bounded worker count, and every line the leg
prints, and its exit, stay byte-identical.

## 2. Scope (IN)

- **S1** — `extract_authored_set(texts)` in `tools/memory-tree/deviation_join.py` strips every text
  of a set that is not yet stripped through ONE awk process running the kit's `GEN_REGION_AWK`
  unchanged, behind one prepended rule that resets the program's state at each document boundary.
  `read_population` calls it once, over the `before` and `after` of every graded revision, ahead of
  the loop that calls `check_material`. Observed by AC1 and AC3.
- **S2** — `extract_authored` keeps its signature and its one-process path, and reads the same
  store the batch fills. The store is a module dict that `set_gen_strip` clears, in place of the
  `functools.lru_cache` on `extract_authored`. Observed by AC1.
- **S3** — `read_row_commits(root, requests)` runs one `read_row_commit` per request under a
  bounded worker count and returns the answers in request order. `read_population` collects the
  ledger arm's and the rescope arm's requests, calls it once, and builds its members in the order
  it builds them today. Observed by AC2 and AC3.
- **S4** — `run_git` in `tools/memory-tree/routed_commits.py` takes a lock around its one
  `GIT_SPAWNS[0] += 1`, so concurrent callers lose no count. Nothing else in that file moves.
  Observed by AC2.
- **S5** — Two arms in `run_plant_arms`, `check_strip_parity` and `check_pickaxe_parity`, each
  comparing the old path against the new one. Observed by AC1 and AC2.
- **S6** — The `routed_commits.py` row of `tools/memory-tree/README.md` says what the armed join
  spawns after this unit. Observed by AC6.

## 3. Non-goals (OUT)

- No cache of a verdict or of a strip output across runs. Nothing is stored, so nothing is stale.
- No change to which commits a pickaxe reads, to its argv, or to `GEN_REGION_AWK`.
- No de-duplication of pickaxe requests: one command per request, as today, so the count of git
  processes is unchanged.
- No hold, guard, waiver, exemption, ceiling move or narrowed population.
- No edit of the grading in `tools/memory-tree/routed_commits.py`, of `tools/gate-legs.json`, or of
  the acceptance matrix, which is a later unit of this build.
- No reimplementation of the awk program or of git's pickaxe in Python.
- No bump of `KIT_MEMORY_TREE_VERSION`: `tools/memory-tree/check-verdict-epoch.sh` states the
  lander mints it, and this build lands nothing.

## 4. Design

### What is there today

`tools/memory-tree/deviation_join.py#extract_authored` starts one awk per distinct text, and
`functools.lru_cache` holds each output for the process. Its one caller is
`tools/memory-tree/deviation_join.py#check_material`, called once per graded revision by
`tools/memory-tree/deviation_join.py#read_population`.
`tools/memory-tree/deviation_join.py#read_row_commit` starts one `git log --reverse -S` per call,
and `read_population` calls it inline for each ledger line and each rescope row.
`tools/memory-tree/deviation_join.py#read_host_lines` calls `measure_join` once per run, so
`read_population` runs once per run.

The program, at `tools/unattended/lib-unattended.sh@0405c6bb2f926cfd8d8d5157aa96348112adbcbe:1276`,
keeps one variable, `g`, the depth of open generated regions. It reads no record number and no
other state.

### The batch strip

`extract_authored_set(texts)` takes the texts the store does not hold and works in four steps.

1. Under the identity strip it stores each body, its `**Status:**` line removed, and starts no
   process, as `extract_authored` does today.
2. It draws a fresh token, `secrets.token_hex(16)`, per call. A text whose body contains the token
   is stripped by `extract_authored`'s own process.
3. It starts one process, `[awk, "-v", "dj_mark=<token>", STRIP_WRAP + prog]`. `STRIP_WRAP` is the
   module constant `$0 == dj_mark { g = 0; print; next } `. For each text it writes the body, a
   newline where the body is non-empty and does not end in one, then the token and a newline.
4. It cuts the output at each `<token>\n` and stores segment `i` as the output of text `i`.

Awk ends every record it prints with a newline, so a body with no final newline prints the same
bytes in its own process and in the batch, and an empty body prints nothing in both.

The population is large: an upper bound over every tracked spec's revisions is 29847 distinct
texts in 744371626 bytes (DERIVED: `design_lib.read_spec_revisions` over
`git ls-files 'memory/builds/*/spec/*-spec-*.md'`, read 2026-12-02 at `958edb8a`). The input is
therefore never joined into one buffer. A helper thread writes the texts to the process's stdin
one at a time and closes it, the calling thread reads stdout, and stderr goes to a temporary file,
so no pipe blocks on another. A write that fails because the process died is swallowed, and the
exit code reports it.

Three outcomes keep today's answers.

| Outcome | Result |
|---|---|
| exit 0, one segment per text and nothing after the last token | each segment is stored |
| exit 0, any other segment count | every text of the set is stripped by its own process, as today |
| non-zero exit | `Unmeasured`, `the generated-region strip exited <rc>: <stderr>`, the shape today |

The reset names `g` because that is the program's whole state. A later `GEN_REGION_AWK` that keeps
a second variable is not reset by `STRIP_WRAP`; `check_strip_parity` reds on it only where its
fixture set drives that variable, which is stated here as what the arm does not check.

### The concurrent pickaxe

`read_row_commits(root, requests)` takes `[(row, path)]` and returns one answer per request, in
order, through `concurrent.futures.ThreadPoolExecutor.map` over `read_row_commit`. The worker count
is `min(PICKAXE_JOBS_MAX, os.cpu_count() or 1)`, and `PICKAXE_JOBS_MAX` is 8. An exception a worker
raises surfaces from the call, the first by request order.

`read_population` makes three moves. The ledger loop appends its member with no `sha` and records
the request beside the member. The rescope loop records each row's request beside the row. One
`read_row_commits` call over the ledger requests followed by the rescope requests then fills each
`sha`, before the `read_blobs` call that reads the rescope rows' shas. Members keep their order.

`tools/memory-tree/routed_commits.py#run_git` counts each spawn with `GIT_SPAWNS[0] += 1`, which is
a read, an add and a store, and its self-test compares those counts for equality at
`tools/memory-tree/routed_commits.py@c7a79bbd8fd1bb3c27b7cad75bb61d4743c3e6d5:1130`. A module-level
`threading.Lock`, `GIT_SPAWN_LOCK`, held for that one statement keeps the count exact. This is the
runner's counter and none of the leg's grading, which the brief's non-goal names.

### The two arms

Both return `(held, what, detail)` and are appended by `run_plant_arms` beside
`check_blob_reader`.

`check_strip_parity()` strips a fixed set both ways and compares the outputs byte for byte: each
text through `extract_authored` from an empty store, then the set through `extract_authored_set`
from an empty store. It restores the store it found. The set, in this order:

| # | Text |
|---|---|
| 1 | one closed generated region between authored lines |
| 2 | a nested region, closed |
| 3 | a region opened and never closed |
| 4 | an authored text holding no region, directly after 3 |
| 5 | CRLF line ends around a region |
| 6 | no final newline |
| 7 | the empty text |
| 8 | a `**Status:**` line and a region only |

Texts 3 and 4 in a row are what a missing reset reds: 4 prints nothing while 3's region is open.
The arm also holds only when at least one stripped output differs from its body, so a strip that
strips nothing cannot pass it. Under the fixture's named skip, where the strip is the identity,
`run_plant_arms` does not append this arm, as it runs no `STRIP_PLANTS` plant there.

`check_pickaxe_parity()` builds the fixture repository with the `rotated` plant, reads every
`RESCOPE` row of each `RUN*.md` in the first fixture build's folder with that folder as its path,
and compares `[read_row_commit(root, row, path) ...]` with `read_row_commits(root, requests)`. It
holds only when the two lists are equal, hold at least three answers, none of them None, and at
least two distinct shas, so an answer handed to the wrong row changes the list.

### Inventory

| Name | Kind | Where |
|---|---|---|
| `extract_authored_set` | function | `tools/memory-tree/deviation_join.py` |
| `read_row_commits` | function | `tools/memory-tree/deviation_join.py` |
| `check_strip_parity` | function | `tools/memory-tree/deviation_join.py` |
| `check_pickaxe_parity` | function | `tools/memory-tree/deviation_join.py` |
| `STRIP_WRAP` | constant | `tools/memory-tree/deviation_join.py` |
| `PICKAXE_JOBS_MAX` | constant | `tools/memory-tree/deviation_join.py` |
| `AUTHORED` | module dict, the strip store | `tools/memory-tree/deviation_join.py` |
| `GIT_SPAWN_LOCK` | lock | `tools/memory-tree/routed_commits.py` |

### Files touched (estimate)

- `tools/memory-tree/deviation_join.py`
- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/README.md`

`tools/memory-tree/README.md@1da5c218a7782f3452861a3983a11ea90c59a7b4:28` names
`deviation_join.py` as render code of the as-built view, so a commit changing it re-renders the
view through `gen_build_index.py --write`. This unit changes no byte the view renders, so that
write leaves the view as it is.

### Alternatives rejected

- A cache of strip outputs or pickaxe answers in `tools/memory-tree/history_store.py`. A pickaxe
  answer depends on the commit graph's simplification, so no cheap key is sound, and the batch
  removes the awk cost without one.
- Several awk processes over fixed-size chunks through `subprocess.run`. It needs no helper thread,
  and it leaves a process count that grows with the population.
- The strip in Python. It would be a second copy of `GEN_REGION_AWK`, which the join reads from the
  unattended kit so that hygiene check 23 and the join strip one way.

## 5. Acceptance criteria

- **AC1** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import deviation_join as d; print(d.check_strip_parity()[0])"`
  runs at the repository root, it prints `True`.
  Red when: the same probe with `d.STRIP_WRAP = '$0 == dj_mark { print; next } '` set before the
  call, the reset removed, prints `False`.
- **AC2** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import deviation_join as d, routed_commits as r; n = r.GIT_SPAWNS[0]; print(d.check_pickaxe_parity()[0], r.GIT_SPAWNS[0] - n)"`
  runs twice, it prints `True` and the same count both times.
  Red when: the same probe with `d.read_row_commits` replaced by a function returning the real
  answers reversed prints `False`.
  cost: one fixture repository built per run, tens of seconds.
- **AC3** — When `python tools/memory-tree/deviation_join.py --fixture --plant rotated --policy report`
  and the same command with `--plant gen-text` run after the change, each prints the bytes, and
  exits with the code, that it printed before the unit's first edit.
  Red when: a member's `sha` moves to another row's, or a stripped text changes.
  cost: about 40 s per run (DERIVED, the spec writer's estimate); the builder captures both outputs under the run's scratch directory
  before its first edit.
- **AC4** — When `python tools/memory-tree/routed_commits.py` runs over this repository at one
  commit with the old and with the new `deviation_join.py`, with and without `GATE_PUSH_BASE`, the
  two outputs of each pair are byte-identical and the exit codes equal.
  Red when: one line of either pair differs.
  cost: the old runs took 1635.0 s and 1447.7 s (PINNED, 2026-12-02, contended, the brief's profile).
  permission: the main loop's observation; a builder pass does not run the leg.
- **AC5** — When the main loop's profile wrapper counts the processes `python tools/memory-tree/routed_commits.py`
  starts after the change, it counts one awk process, and the same count of `git log -S` processes
  as before.
  Red when: the awk count grows with the texts, or the pickaxe count moves.
  permission: the main loop's observation, from the wrapper that produced the brief's profile.
  figure: the pickaxe count is DERIVED at observation time against the old run at the same commit;
  it was 1102 at `d10208f4a`.
- **AC6** — When `grep -c "one awk process" tools/memory-tree/README.md` runs, it prints 1 or more.
  Red when: the `routed_commits.py` row still says only that its spawns grow with the revisions.

## 6. Gates

`routed commits name a specced unit` · `routed-commits selftest` · `memory hygiene` · `gate-leg conformance` · `lexicon naming predicates` · `portability (the interpreter floor, run for real)` · `harness arms (fail branches armed or pinned)` · `policy fixtures`

New arm: tools/memory-tree/deviation_join.py · covers AC1 · the probe sets `STRIP_WRAP` to the rule without `g = 0` and `check_strip_parity` returns False · none
New arm: tools/memory-tree/deviation_join.py · covers AC2 · the probe replaces `read_row_commits` with one returning the answers reversed and `check_pickaxe_parity` returns False · none

Both arms run inside `routed_commits.py --selftest`, the leg `routed-commits selftest`, through
`run_plant_arms`. The close runs the bar once, and the main loop observes each arm RED by its
probe before it.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

`python tools/codebase-map/reuse_lookup.py "run many subprocess commands concurrently under a
bounded worker count"` and `"strip generated regions from many texts in one awk process"` name no
shared pool or batch helper, so no existing seam fits a new shared primitive, and none is built.
The unit extends the join's own functions in place: `tools/memory-tree/deviation_join.py`'s
`extract_authored`, `set_gen_strip`, `read_row_commit`, `read_population` and `run_plant_arms`,
with its fixture builder. `concurrent.futures.ThreadPoolExecutor` is used directly, as
`tools/run-gates/regen.py` and `tools/policy/check_policy.py` use it. The decision-record query
below was started at writing time and had printed no answer when this spec was written, so no
prior record is cited from it; regrounding re-runs it from the terms line.

Recall terms used: deviation join extract_authored GEN_REGION_AWK strip awk spawn pickaxe
read_row_commit concurrent batch routed-commits wall
