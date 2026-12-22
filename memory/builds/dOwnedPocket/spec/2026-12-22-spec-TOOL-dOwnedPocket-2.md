# TOOL-dOwnedPocket-2 — the closing diff review's round 1 batched: rule D fails closed on an unreadable merge-base registry and on a git timeout, and the selftest reds every rule-D term

**Status:** CLOSED · rev-2 · 2026-12-22 · node d · Tier-2 · base 7f73595e · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-dOwnedPocket-1-runlog-b96f47dc.md](../build/2026-12-22-build-TOOL-dOwnedPocket-1-runlog-b96f47dc.md) | log | TOOL-dOwnedPocket-1 |
| [2026-12-22-build-TOOL-dOwnedPocket-2-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dOwnedPocket-2-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-dOwnedPocket-2-deviation-1.md](../build/2026-12-22-build-TOOL-dOwnedPocket-2-deviation-1.md) | deviation | — |
| [2026-12-22-build-TOOL-dOwnedPocket-2-deviation-2.md](../build/2026-12-22-build-TOOL-dOwnedPocket-2-deviation-2.md) | deviation | — |
| [2026-12-22-build-TOOL-dOwnedPocket-2-widen-1.md](../build/2026-12-22-build-TOOL-dOwnedPocket-2-widen-1.md) | widen | — |
| [2026-12-22-build-TOOL-dOwnedPocket-2-widen-2.md](../build/2026-12-22-build-TOOL-dOwnedPocket-2-widen-2.md) | widen | — |
| [2026-12-22-build-TOOL-dOwnedPocket-2-widen-3.md](../build/2026-12-22-build-TOOL-dOwnedPocket-2-widen-3.md) | widen | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-2-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-2-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-2-2-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-2-2-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-2-3-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-2-3-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-2-4-builder.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-2-4-builder.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-2-fold-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-2-fold-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dOwnedPocket-2-fold-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dOwnedPocket-2-fold-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review of `TOOL-dOwnedPocket-1`,
`memory/builds/dOwnedPocket/reviews/2026-12-22-review-TOOL-dOwnedPocket-1-diff-review-round1.md`,
confirmed nine findings in four items. This unit fixes all four. Rule D in
`tools/memory-tree/record_kinds.py#read_branch_pockets` must fail closed when a merge-base registry
exists but cannot be read (M1). A git timeout must print a red line rather than crash the leg (L2).
The selftest must gain an arm that reds on each rule-D term its spec claims (M2), including the
fail-closed branches no fixture reaches today (L1).

## 2. Scope (IN)

- **S1** — M1, ids 1, 2, 5 and 11, the class fix. `read_branch_pockets` reads both registry batches,
  the branch tips' and the merge-bases', through `tools/memory-tree/tree_lib.py#read_batch_objects`,
  which reports each object's kind. A registry the rev does not hold declares no segment. A registry
  that is not a blob, is not UTF-8 or does not parse declares none, and the branch adds nothing.
  Observed by AC1, AC2, AC3 and AC4.
- **S2** — L2, id 3, the class fix. `tools/memory-tree/record_kinds.py#run_git` turns a
  `subprocess.TimeoutExpired` into a completed process with exit 124 and a stderr naming the timeout.
  Every caller then fails closed through the handler it already has. The `git for-each-ref` call of
  `read_branch_pockets` moves inside its `try`, so a git that cannot start prints
  `branches unread` too. Observed by AC6, AC8 and AC9.
- **S3** — M1's left-shift gate and L1's parse term. Four fixture plants vary the registry at the
  merge-base of branch `b`: `pocket-base-absent`, `pocket-base-not-utf8`, `pocket-base-not-blob` and
  `pocket-base-not-toml`. Observed by AC1, AC2, AC3 and AC4.
- **S4** — M2's id 8 and L1's exit-1 term. The plant `pocket-orphan` makes branch `b` share no
  history with `main`, so `git merge-base` exits 1. Observed by AC5.
- **S5** — L1, id 9, and L2's left-shift gate. Three plants inject a git fault into the pocket arm's
  own calls while the fixture's check runs: `pocket-refs-unstartable`, `pocket-base-refused` and
  `pocket-base-timeout`. Observed by AC6, AC7 and AC8.
- **S6** — M2, ids 4 and 7. `tools/memory-tree/record_kinds.py#run_selftest` requires the green run and
  `pocket-registered` to count `0 another branch's` and to print no `pocket · branches` line. It runs
  `shows` on a red plant too, and `pocket-owned` gains a `shows` row for its exempt `foreign`.
  Observed by AC10.
- **S7** — The docstrings of `run_git` and `read_branch_pockets` state the new behaviour. Observed by
  AC11.
- **S8** — This repository's own common dir still passes the record-kinds check at the build tip.
  Observed by AC12.

## 3. Non-goals (OUT)

- Any edit to the `TOOL-dOwnedPocket-1` spec. It is CLOSED and stays frozen, so its S2 text that marks
  the fail-closed path NOT OBSERVED is not rewritten. This spec's S3 to S5 observe that path instead.
- Changing `tools/memory-tree/tree_lib.py#read_blobs_at` or any of its other callers. It keeps folding a
  missing path, a non-blob and non-UTF-8 bytes into one None, which its docstring states.
- An arm on the `0 merge-base(s)` count, or on the dropping of a branch none of whose segments
  matches. The acceptance ledger of `TOOL-dOwnedPocket-1` names that gap, and no confirmed finding of
  the review does.
- Extracting one shared `subprocess.run` stand-in. Three selftests of the kit swap it inline today,
  `tools/memory-tree/routed_commits.py#run_selftest` among them, each in its own shape. This unit
  touches only `tools/memory-tree/record_kinds.py`, so the extraction is a follow-up unit.
- The gotchas-checklist entries that the review's left-shift lines name. Those belong to the review's
  dispositions, which the main loop records.
- `tools/memory-tree/README.md`. Its `--check` row and its "What it does not check" sentence describe
  the rule and its limits, and neither moves: the fix makes the code match what the text already says.
- Editing `KIT_MEMORY_TREE_VERSION`. The lander mints it at the push boundary
  (`tools/push-main.sh@a997008885a5:27`).
- A `help/` page. No page under `help/` describes the record-kinds pocket arm.

### Edges

- **consumes-from** external — the code of TOOL-dOwnedPocket-1, committed at `e2ef995b`: rule D in
  `read_branch_pockets`, the branch read in `check_pockets`, the three branch plants and
  `write_fixture_commit`. This unit corrects that code. That unit is CLOSED and its spec is frozen, so it
  cannot write the hands-off line back that a sibling edge would need.

## 4. Design

### M1 — the merge-base registry told apart from an absent one

Today the nested `derive_blob_segments` parses `blobs[(rev, reg_rel)] or ""`
(`tools/memory-tree/record_kinds.py@99b9cabf5d8e:1264`). `read_blobs_at` returns None for a missing
path, a non-blob and non-UTF-8 bytes alike (`tools/memory-tree/tree_lib.py#read_blobs_at`), so all
three parse as an empty registry. The guard `if base is None` at
`tools/memory-tree/record_kinds.py@99b9cabf5d8e:1284` then never fires for an unreadable merge-base
registry, and every segment the branch declares counts as added.

The fix reads both batches through `read_batch_objects`, which yields `(name, kind, body)` with
`kind` None only for a name git answers `missing` or `ambiguous`
(`tools/memory-tree/tree_lib.py#read_batch_objects`). `tools/memory-tree/design_lib.py` already calls it
directly, so this is an existing seam. The nested helper becomes `derive_blob_segments(kind, body)`:

| `kind` and `body` | Result | Effect at a branch tip | Effect at a merge-base |
|---|---|---|---|
| `kind` None, the path is absent | `[]` | declares nothing | every segment of the branch is added |
| `kind` not `blob` | None | declares nothing | the branch adds nothing |
| a blob that is not UTF-8 | None | declares nothing | the branch adds nothing |
| a blob that does not parse | None | declares nothing | the branch adds nothing |
| a blob that parses | its segments | as today | as today |

The tip side keeps `or []`, so a tip whose registry is unreadable declares nothing, as today. The
merge-base side keeps `if base is None: continue`, which now fires for every row of the table but the
first and the last. Bytes are decoded as `tools/memory-tree/record_kinds.py#read_record_kinds` decodes
them, with `bytes.decode("utf-8")` and no CRLF fold, so the merge-base read agrees with the working-tree
read about what "does not parse" means. That agreement is what finding 11 asked for.

`read_batch_objects` leaves a name holding a line feed or a carriage return to its caller. A ref
from `git for-each-ref` and a merge-base sha never hold one, so the only carrier is `reg_rel`. Where
`reg_rel` holds either character, `read_branch_pockets` returns `branches unread` with no pair.

### L2 — a git timeout becomes a red line

`run_git` calls `subprocess.run` with `timeout=120`
(`tools/memory-tree/record_kinds.py@99b9cabf5d8e:301`) and catches nothing, so a slow git raises
`subprocess.TimeoutExpired`, which is not an `OSError`. The fix catches it in `run_git` and returns
`subprocess.CompletedProcess(argv, 124, "", "git <args> timed out after <s> s")`. Any partial output is
dropped, so a cut answer is never read as a whole one. Exit 124 is the code GNU `timeout` uses, and it
lies outside `(0, 1)`, the two exits `read_branch_pockets` admits from `git merge-base`. Exit 1 would
read a timed-out merge-base as no shared history and exempt the entry, so the code must not be 0 or 1.

Each `run_git` caller then takes its existing non-zero or empty-output path:

| Caller | What a timeout now gives |
|---|---|
| `read_tracked`, `read_git_stdout`, `read_root` | `RecordKindsError` naming the refusal |
| `check_writer_programs` | the `writer` arm's unarmed line |
| `check_purpose_cell`, `read_readme_h1`, `run_purpose_review` | the path read as untracked, a red or a refusal |
| `read_branch_pockets`, `git for-each-ref` | `branches unread: git for-each-ref refused: ...` |
| `read_branch_pockets`, `git merge-base` | the branch skipped, so it adds nothing |
| `write_kind_schema_plant`, `write_fixture_commit`, `build_fixture` | the fixture's own refusal, or a later red |

The `git for-each-ref` call moves inside the `try` that already wraps the batch reads and the
merge-bases. A git that cannot start then prints `branches unread: <why>` instead of escaping
`check_pockets`, whose own handler covers only the common-dir listing.

### The plants

Every new plant builds the green fixture of `build_fixture`, committed on `main`, and creates the
common-dir entry `foreign`. `FIXTURE_POCKETS` gains each plant mapped to `("foreign",)`. Each plant
joins `PLANTS` and exactly one of `want` or the exit-0 group, so the existing "a PLANTS member in no
table" check covers it.

**The merge-base plants** share one step sequence, driven by a new table `FIXTURE_BASE_BREAKS` that maps
each plant to the state of the registry at the fork point:

1. `main` puts the registry in the plant's state and commits.
2. Branch `b` forks there, writes the green registry plus the `foreign` row, and commits.
3. `main` writes the green registry bytes back and commits, so its tip is the green fixture.

| Plant | Registry state at the fork point | Expected |
|---|---|---|
| `pocket-base-absent` | the file removed | exit 0, `pocket · foreign · another branch's · b row foreign` |
| `pocket-base-not-utf8` | the green bytes plus a comment line holding byte `0xFF` | exit 1, a red naming `pocket foreign` |
| `pocket-base-not-blob` | a directory at the registry's path, holding one file | exit 1, a red naming `pocket foreign` |
| `pocket-base-not-toml` | the green text plus a line `[[record-kind` | exit 1, a red naming `pocket foreign` |

`pocket-base-absent` is the discriminating partner of the other three. A fix that maps every unread
body to None, the missing path included, passes the three red plants and reds this one.

**The orphan plant**, `pocket-orphan`: branch `b` is made by `git checkout --orphan b`, and it commits
the whole tree with the `foreign` row added. `git merge-base HEAD b` exits 1, so every segment `b`
declares is added. Expected: exit 0 and `pocket · foreign · another branch's · b row foreign`.

**The fault plants** build `pocket-foreign`'s commits, then run the check with one git fault planted.
A new table `FIXTURE_GIT_FAULTS` maps each plant to the argv head it matches and the fault. A new
function `build_git_fault(real_run, argv_head, fault)` returns a stand-in for `subprocess.run`. The
stand-in applies the fault to a call whose argv opens `git -C <root>` followed by `argv_head`, and
passes every other call to `real_run`. `run_fixture` swaps `subprocess.run` for it around
`check_record_kinds` alone and restores it in a `finally`, as
`tools/memory-tree/routed_commits.py#run_selftest` swaps its log stub.

| Plant | `argv_head` | Fault | Expected |
|---|---|---|---|
| `pocket-refs-unstartable` | `for-each-ref`, `--format=%(refname)`, `refs/heads` | raises `OSError` | exit 1, a red naming `pocket foreign`, a `pocket · branches unread: ` line |
| `pocket-base-refused` | `merge-base`, `HEAD` | returns exit 128 and a planted stderr | exit 1, a red naming `pocket foreign` |
| `pocket-base-timeout` | `merge-base`, `HEAD` | raises `subprocess.TimeoutExpired` | exit 1, a red naming `pocket foreign` |

The fault sits beneath `run_git`, so `pocket-base-timeout` exercises `run_git`'s own conversion. That
plant would pass a conversion to exit 128 as well. It reds a conversion to exit 0 or 1, and a missing
one, which crashes the fixture.

### The selftest tables

- `want` gains `("pocket foreign",)` for `pocket-base-not-utf8`, `pocket-base-not-blob`,
  `pocket-base-not-toml`, `pocket-refs-unstartable`, `pocket-base-refused` and `pocket-base-timeout`.
- `shows` gains `pocket-base-absent` and `pocket-orphan`, each testing for the exact
  `another branch's` line above. It gains `pocket-refs-unstartable`, testing for a line opening
  `record-kinds: pocket · branches unread: `. It gains `pocket-owned`, testing for both
  `record-kinds: pocket · foreign · another branch's · b row foreign` and a count line holding
  `1 another branch's · 1 unmatched`.
- The `pocket-registered` lambda also requires a line holding `· 0 another branch's ·`, and no line
  holding ` pocket · branches`.
- The green run's check, the `plant is None` branch, gains the same two terms beside
  `stream-plan fence 1 graded`.
- The `shows` test leaves the `if`/`elif` chain for an `else` that the chain reaches once the plant's
  exit check passed. That `else` runs the green run's terms when `plant is None`, then `shows` for every
  plant `shows` holds, red plants included. Before the unit the `want` arm is
  `if plant in want and not (...)`, so a red plant whose exit check passes already falls through every
  later `elif` to the `shows` test; no plant sat in both tables, so nothing showed it
  (`tools/memory-tree/record_kinds.py@99b9cabf5d8e:2797` to `:2806`). The `else` keeps that outcome
  explicit.
- The run list `table` is deduplicated with `dict.fromkeys`. `pocket-owned` now sits in both `shows`
  and `want`, and without the dedup its fixture would run twice.

### Inventory

| Identifier | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `build_git_fault(real_run, argv_head, fault)` | function | `py.function` | OK, leads with `build` |
| `run_faulted(argv, *args, **kwargs)` | nested function in `build_git_fault`, the stand-in it returns | `py.function` | OK, leads with `run` |
| `derive_blob_segments(kind, body)` | nested function, its signature changed | `py.function` | OK, leads with `derive` |
| `test_no_branch_read(lines)` | nested function in `run_selftest` | `py.function` | OK, leads with `test` |
| `write_fixture_file(rel, text)` | nested function in `build_fixture`, its behaviour changed | `py.function` | name unchanged, not re-graded |
| `FIXTURE_BASE_BREAKS` | module constant | none declared | not graded |
| `FIXTURE_GIT_FAULTS` | module constant | none declared | not graded |
| the eight plant names of the tables above | fixture plants | none declared | not graded |

Each lexicon answer is `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, run on
2026-12-22. The lexicon declares no `py.constant` cell, so the constants are not graded.
`run_faulted` is nested because a stand-in for `subprocess.run` that raises cannot be a lambda.
`test_no_branch_read` holds the two terms, a count line holding `· 0 another branch's ·` and no line
holding ` pocket · branches`, that both the green run's check and the `pocket-registered` lambda call,
so they are one helper rather than a copy. `write_fixture_file` writes bytes as they are and encodes a
str as UTF-8, so `pocket-base-not-utf8`'s byte `0xFF` reaches the file.
`read_branch_pockets` imports `read_batch_objects` from `tree_lib` beside `read_blobs_at`. If no caller
of `read_blobs_at` is left in `record_kinds.py`, that import goes.

### Rollout

One build pass commits everything. Before the fixes are written, with the plants and their table rows in
place, the builder runs each new plant against the code as it stands at `7f73595e`. Those runs are
working-tree observations, recorded in the acceptance ledger, because a builder dispatch orders a single
commit, which is the reason deviation 1 of `TOOL-dOwnedPocket-1` records. The fixes land live: each
one either removes an exemption that a read failure granted or turns a crash into a red.

### Migration

N/A — the arm reads and stores nothing new, and no registry row or record changes shape.

### Files touched (estimate)

- `tools/memory-tree/record_kinds.py`, which holds `run_git`, `read_branch_pockets`, the plants, the
  fixture tables, `run_fixture`, `run_selftest` and the two docstrings.

### The docstring text

`run_git`'s docstring keeps "never raising on a non-zero exit". It gains a sentence saying a timeout is
exit 124 with the timeout named on stderr and no output, so that every caller's non-zero path is its
timeout path. `read_branch_pockets`' docstring replaces "none where it does not parse" with words saying
none where it is not a blob, is not UTF-8 or does not parse. It adds that only a registry the merge-base
does not hold counts as absent.

### Alternatives rejected

- **Probing `git cat-file -e <sha>:<reg_rel>` when the body is None.** The review's second option. It
  costs a spawn per such branch, and it reads a git that fails the probe as an absent registry. An
  absent registry adds every segment, so a git failure would grant the exemption, which inverts the
  fail-closed rule. Rejected under `[security]`'s deny by default.
- **Reporting the kind from `read_blobs_at`.** That changes the return shape of a reader with callers
  across the kit, for a distinction one caller needs. `read_batch_objects` already reports it.
- **A PATH shim that makes `git` fail.** A shim script named `git` is not found by `subprocess` on
  Windows, where the run's node d works, so the plant could not be seen red there. The in-process
  stand-in has precedent in the kit and works on every platform.
- **An injectable git runner parameter on `read_branch_pockets`.** That adds a parameter only the
  fixture sets, and it would not exercise `run_git`'s own timeout conversion. `[yagni]`.
- **Recording merge-base exit 1 as NOT OBSERVED.** The review offered this beside the orphan plant. The
  plant costs one fixture run and makes the term red-able, which `[gate]` asks for.

## 5. Production-readiness checklist

- security — No new write path and no new surface. Every change narrows the exemption. An unreadable
  merge-base registry, a git that cannot start and a git that times out each deny it, where today the
  first grants it and the last two crash. The fault stand-in is swapped in only inside `run_fixture`,
  around the fixture's own check, and always restored, so the live `--check` never runs under it.
- perf / scale — There is no new git spawn: `read_batch_objects` is the same single
  `git cat-file --batch` that `read_blobs_at` runs. The held selftest gains eight fixture runs. One
  fixture run took 2.87 s (PINNED, 2026-12-22, at 1c84be33, `TOOL-dOwnedPocket-1` section 5), so the
  added cost is about 23 s (DERIVED: eight runs at that figure), against the `memory-hygiene self-test` leg's ceiling of 4800 s (DERIVED,
  `tools/gate-legs.json`, that leg's row).
- error / empty / loading states — A missing registry at a merge-base keeps today's meaning, which is
  every segment added. A refused, unstartable or timed-out git prints a `branches unread` line, or skips
  the branch, and reds as BASE does.
- observability — A timeout now prints its line, naming the git verb and the seconds, where today it
  prints a traceback and loses every other arm's output.
- risks — The selftest's fault plants inject the fault in-process, so they do not exercise a real slow
  git or a real missing binary. A real timeout reaches the same `except` clause, and the plants observe
  that clause. A conversion of the timeout to exit 128 passes `pocket-base-timeout` as well as 124 does,
  and both are safe.
- testing — Eight new plants and four tightened predicates in `record_kinds.py --selftest`, run by the
  held suite `tools/memory-tree/check-memory-hygiene.test.sh`. Each plant is also run directly in AC1 to
  AC8. The tightened predicates are observed on staged breaks in AC10.
- migration — N/A: no stored shape changes.
- user docs — N/A: no `help/` page describes the arm, and the memory-tree README's text does not move
  (section 3).

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-base-not-utf8` runs
  at the build tip, it exits 1 with a line opening `record-kinds: RED pocket foreign`. Before the M1
  fix is written, it exits 0 and prints `record-kinds: pocket · foreign · another branch's · b row foreign`.
  Red when: the merge-base batch still folds a non-UTF-8 body into an empty registry.
- **AC2** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-base-not-blob` runs at
  the build tip, it exits 1 with a line opening `record-kinds: RED pocket foreign`. Before the M1 fix is
  written, it exits 0 with the `another branch's` line.
  Red when: a non-blob at the merge-base reads as an absent registry.
- **AC3** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-base-not-toml` runs, it
  exits 1 with a line opening `record-kinds: RED pocket foreign`.
  Red when: a merge-base registry that does not parse adds segments, the L1 term no plant reached.
- **AC4** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-base-absent` runs, it
  exits 0 and prints `record-kinds: pocket · foreign · another branch's · b row foreign`.
  Red when: the fix maps a registry the merge-base does not hold to None, so a branch whose fork
  point predates the registry adds nothing.
- **AC5** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-orphan` runs, it exits
  0, prints `record-kinds: pocket · foreign · another branch's · b row foreign` and prints
  `record-kinds: pocket · branches · 2 read · 1 merge-base(s)`.
  Red when: `git merge-base` exit 1 is no longer admitted beside exit 0, as with `(0, 1)` narrowed to
  `(0,)`.
- **AC6** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-refs-unstartable`
  runs at the build tip, it exits 1 with a line opening `record-kinds: RED pocket foreign` and a line
  opening `record-kinds: pocket · branches unread: `. Before the L2 fix is written, it ends in a
  traceback naming `OSError`.
  Red when: the `git for-each-ref` call sits outside the `try`, or the `OSError` handler returns pairs.
- **AC7** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-base-refused` runs, it
  exits 1 with a line opening `record-kinds: RED pocket foreign`.
  Red when: the merge-base filter admits an exit outside 0 and 1, so a refused merge-base adds segments.
- **AC8** — When `python tools/memory-tree/record_kinds.py --fixture --plant pocket-base-timeout` runs at
  the build tip, it exits 1 with a line opening `record-kinds: RED pocket foreign`. Before the L2 fix is
  written, it ends in a traceback naming `TimeoutExpired`.
  Red when: `run_git` lets the timeout escape, or turns it into exit 0 or 1.
- **AC9** — When this probe runs from the repository root, it prints `124 True` on its last line:
  `python -c "import subprocess, sys; sys.path.insert(0, 'tools/memory-tree'); import record_kinds as r; subprocess.run = lambda *a, **k: (_ for _ in ()).throw(subprocess.TimeoutExpired(a[0], 120)); p = r.run_git('.', 'status'); print(p.returncode, 'timed out' in p.stderr)"`.
  Red when: `run_git` raises, or returns exit 0 or 1, or names no timeout.
- **AC10** — Three breaks are staged together in the working tree. The `if unmatched` guard of
  `check_pockets` is removed, so branches are always read. `(0, 1)` in `read_branch_pockets` is narrowed
  to `(0,)`. `check_pockets` drops every exemption when more than one entry is unmatched. When
  `python tools/memory-tree/record_kinds.py --selftest` then runs, it prints `selftest FAIL` lines
  naming `green`, `pocket-registered`, `pocket-owned` and `pocket-orphan`. Restored, it prints
  `selftest PASS`. The builder records the pair as the seen-red line of `memory-hygiene self-test`.
  Red when: any of the four is not named under the breaks, which is the M2 gap.
  cost: about 3.5 minutes per run, DERIVED from the 71 plants after the unit times the pinned 2.87 s of
  one fixture run. The 71 is DERIVED: the 63 members of `PLANTS` at `7f73595e` plus the eight new ones.
- **AC11** — When
  `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import record_kinds as r; print(r.run_git.__doc__); print(r.read_branch_pockets.__doc__)"`
  runs, the first docstring names exit 124 for a timeout. The second names a registry that is not a
  blob or is not UTF-8 as adding nothing.
  Red when: the docstring of `read_branch_pockets` still says only "none where it does not parse".
- **AC12** — When `python tools/memory-tree/record_kinds.py --check` runs in this repository at the build
  tip, it exits 0 and its `pocket` count line reads `0 unmatched`.
  Red when: the `run_git` change or the batch read through `read_batch_objects` changes what the live
  arms read.
  fixture: the live common dir, shared by every worktree on node d, so its entries can change while the
  run is underway.

## 7. Gates

`record-kinds` · `memory hygiene` · `lexicon naming predicates` · `memory-hygiene self-test`

The `memory-hygiene self-test` leg is held. It runs only on the owner's typed `slow suites:` opt-in, so
it stays owed at this run's close unless the owner types it. Each plant it would run is observed
directly by AC1 to AC8, and the tightened predicates by AC10's direct `--selftest` runs.

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC10 · `record_kinds.py --selftest` runs the eight new plants and the tightened pocket predicates; the staged breaks are the M1 fold put back, the `if unmatched` guard removed, `(0, 1)` narrowed to `(0,)`, `pocket-owned`'s exemption dropped and the timeout left uncaught · none

What the new arm does not check: a real slow git or a real missing binary, since the faults are planted
in-process; the `0 merge-base(s)` count; and which exit code a timeout maps to, beyond its being neither
0 nor 1.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, promoted from the closing diff review's round 1,
  2026-12-22-review-TOOL-dOwnedPocket-1-diff-review-round1: M1 (ids 1, 2, 5 and 11), M2 (ids 4, 7 and
  8), L1 (id 9) and L2 (id 3), batched.
- rev-2 · 2026-12-22 · §4 The selftest tables · folds `2026-12-22-build-TOOL-dOwnedPocket-2-deviation-1`:
  the `shows` test moves into an `else` after the exit checks, and the run list is deduplicated.
- rev-2 · 2026-12-22 · §4 Inventory · folds `2026-12-22-build-TOOL-dOwnedPocket-2-deviation-2`: the nested
  `run_faulted` and `test_no_branch_read`, and `write_fixture_file` writing bytes as they are.

## 10. Reuse audit

No reuse scout record of dOwnedPocket names this unit. The reuse scout's record for the unit it
corrects, `memory/builds/dOwnedPocket/build/2026-12-22-build-TOOL-dOwnedPocket-1-reuse-scout.md`, names
the seam `tools/memory-tree/record_kinds.py`, and this unit extends that same file. Its seams were
probed again for this unit's three mechanisms on 2026-12-22:

- The kind-reporting blob read extends `tools/memory-tree/tree_lib.py#read_batch_objects`, the kit's one
  parser of the `git cat-file --batch` stream. `tools/memory-tree/design_lib.py` already calls it
  directly. `read_blobs_at` is the reader over it and stays unchanged.
- The timeout conversion extends `tools/memory-tree/record_kinds.py#run_git`, the module's one git
  spawn. The shape follows `tools/memory-tree/legacy_ledger.py`'s `_run_git`, which catches
  `(OSError, subprocess.TimeoutExpired)` and returns exit 127. That function is private to its module
  and returns a tuple, so it is a precedent and not a callable seam.
- The fault stand-in follows the inline `subprocess.run` swap of
  `tools/memory-tree/routed_commits.py#run_selftest`. The kit holds three such inline swaps, each in its
  own shape (PINNED, 2026-12-22, at 7f73595e, `grep -n "subprocess.run = "` over
  `tools/memory-tree/*.py`: `gen_build_index.py`, `history_store.py` and `routed_commits.py`). Extracting one shared stand-in would touch files outside this unit, so section 3 names it
  as a follow-up.
- The plants extend `PLANTS`, `FIXTURE_POCKETS`, the step sequence in `build_fixture` and the `want` and
  `shows` tables, beside the three branch plants of `TOOL-dOwnedPocket-1`.

Recall terms used: `read_batch_objects read_blobs_at missing blob kind merge-base registry TimeoutExpired run_git subprocess.run stub planted refusal fixture plant`
