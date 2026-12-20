# TOOL-dLightToll-1 — the carries join reads each chain spec's revision history from a stored tally, extended by the revisions made since

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 5de5f342 · streams tooling · order 1 · closes TOOL-aPiecewiseGrade-9

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLightToll-1-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-1-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md) | log | TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-baseline.md](../build/2026-12-20-build-TOOL-dLightToll-1-baseline.md) | research | TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-deviation-1.md](../build/2026-12-20-build-TOOL-dLightToll-1-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-1-deviation-2.md](../build/2026-12-20-build-TOOL-dLightToll-1-deviation-2.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-1-timings.md](../build/2026-12-20-build-TOOL-dLightToll-1-timings.md) | research | TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-widen-7.md](../build/2026-12-20-build-TOOL-dLightToll-1-widen-7.md) | widen | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-1-prompt-writer.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-1-prompt-writer.md) | log | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-2-spec-writer.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-2-spec-writer.md) | log | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-brief.md) | research | TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-prompt-TOOL-dLightToll-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-fold.md) | research | TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md](../reviews/2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md) | diff-review | TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |

<!-- /gen:spec-records -->

## 1. Goal

Every index write and every whole-tree spec-token run reads the text of every revision of every chain
spec, though the carries join uses only two counts of it. This unit stores those counts at a commit and
extends them by the revisions made since, so the read costs what moved. Every finding, count and
refusal stays the one the whole read gives.

## 2. Scope (IN)

- **S1** — `read_carried_tallies(root, paths, memory_root="memory")` in
  `tools/memory-tree/design_lib.py`. For each path it answers how many revisions were read and in how
  many of them each clause id was carried, as `read_spec_revisions` and `parse_binding_lines` with
  `strict=False` would count them. Observed by AC1 and AC2.
- **S2** — The stored form. The tally of every spec under the revision pathspec is one item of the
  `carried-clauses` leg of the history store, keyed as §4 states. A run extends it with one symmetric
  difference log and one blob batch, and stores a new item on a cold read or past `TALLY_STEP`
  revisions. Observed by AC3 and AC4.
- **S3** — What is a miss. An item that is stale, torn, foreign or not a tally, a tip git cannot log
  from, a revision blob the object store lacks, and an impossible count are each a miss, read cold.
  Observed by AC4, AC5, AC6 and AC7.
- **S4** — The whole read. With the store off, which `tests.history-verdicts` at `regraded` makes it,
  or when a git call of the cold read fails, the answer is counted from `read_spec_revisions`, whose
  refusals are then the caller's, word for word. Observed by AC8.
- **S5** — The dispatch record stays replayable and stays free of HEAD's sha on a warm read, so the
  driver's spec-token cache keeps its key across a commit that moves no spec. Observed by AC9.
- **S6** — `read_carries_specs` and `scan_carries` in `tools/check-spec-tokens.py` read the tally in
  place of the revision texts, and the `stopped` finding keeps its text. Observed by AC2 and AC10.
- **S7** — `read_batch_objects` in `tools/memory-tree/tree_lib.py`, the batch stream parser now inside
  `read_blobs_at`, which calls it. Observed by AC11.
- **S8** — The prose that says the carries join reads `read_spec_revisions`, in the two modules'
  docstrings and the kit README, says what it reads now. Observed by AC12.

## 3. Non-goals (OUT)

- No change to `read_spec_revisions`'s answer, or to `tools/memory-tree/deviation_join.py`, which
  needs the texts and keeps calling it.
- No edit of `tools/memory-tree/history_store.py`. Its store block is a gated copy in three kits.
- No refresh of an item's age on a hit, which is the open ask TOOL-dQuietDisk-29.
- No tally for the packet instrument under `memory/builds/dClosedLoop/build/`, which reads its own
  history and is frozen.
- No change to the spec-token checker's packet join or to the driver, which are sibling units.
- No store for the design, the view or the statuses. Each is read once a run, in the working tree.

### Edges

none

## 4. Design

### Where the code was read

| Fact | Where |
|---|---|
| The join's one history read, whose texts it keeps per path | `tools/check-spec-tokens.py#read_carries_specs` |
| The only use of those texts: the ids each carried, and how many there are | `tools/check-spec-tokens.py@286a3213:1478` |
| The whole read: one log at HEAD, one batch, a deleted or non-UTF-8 text as None | `tools/memory-tree/design_lib.py#read_spec_revisions` |
| A subprocess started by `Popen` makes the input record unreplayable | `tools/check-spec-tokens.py@286a3213:405` |
| `BatchReader` starts its process by `Popen` | `tools/memory-tree/history_store.py@40eeb4d4:495` |
| HEAD is left out of the dispatch key on purpose | `tools/unattended/unattended.sh@c66e403d:19362` |
| An item under another key's header, or of another length, is None | `tools/memory-tree/history_store.py#parse_item` |
| Every git read pins the graft file to nothing and strips inherited git variables | `tools/memory-tree/tree_lib.py#read_git_output` |
| The suite table naming each function that holds a glob pathspec | `tools/memory-tree/gen_build_index.py@b4663d47:8965` |

### Why a tally can be extended

A revision is a non-merge commit and a path it changed, read against that commit's own first parent.
Whether a commit is a revision of a path depends on the commit alone. So the revisions at HEAD are the
revisions at the tip, less those only the tip reaches, plus those only HEAD reaches.
`git log --left-right <tip>...HEAD` lists exactly those two sets, marked `<` and `>`. A count is a sum
over revisions, so it follows by subtraction and addition, whichever way the branch moved.

### Data model

An answer row is `{"n": <revisions read>, "ids": {<clause id>: <revisions carrying it>}}`. A path with
no revision answers `{}`, which is falsy as an empty revision list was, so the suite's fixtures that
hand `scan_carries` an empty list stay as they are.

The item body is the JSON object of those rows for every path the pathspec matched, chain spec or not,
keys sorted, with no row whose `n` is zero and no id whose count is zero. Holding every spec keeps the
item right when a build joins the chain.

| Key part | What it guards |
|---|---|
| the leg `carried-clauses` and the working bytes of `design_lib.py` and `tree_lib.py` | the parse and the fence rule, by the store's own code digest |
| the tip's full sha | the history counted |
| the pathspec, which spells the memory root | the population |
| `derive_history_state` of the git common dir | the shallow and graft state |

`derive_history_state(common)` is the SHA-256 over the bytes of `shallow` and `info/grafts` under the
common dir, `absent` standing for a file that is not there. The common dir is `store.root.parents[2]`,
so no git call is added.

### The read

`resolve_revision_paths(paths, memory_root)` holds what opens `read_spec_revisions` today: the
de-duplicated POSIX paths, the one `:(glob)` pathspec and the refusal of a path outside it. Both
readers call it first, so the pathspec is spelled once and the refusal is one text. An empty `paths`
answers `{}` and starts nothing.

`read_carried_tallies` then runs these steps:

1. Open the store with `history_store.resolve_store`, the two code paths above as its grading code.
   Where it is not `stored`, answer from `derive_whole_tallies`.
2. Take the candidate tips: this worktree's, then the shared one, read through a second
   `HistoryStore` over the same root, leg and code whose scope is `shared`. Try each in turn. An item
   that misses, or whose body `parse_tallies` refuses, passes to the next.
3. Log `<tip>...HEAD` with the flags of §4's argv below, and fold the revisions in. A git call that
   fails, a blob that is missing, a count below zero or an id counted more often than its path passes
   to the next candidate. With `TALLY_STEP` revisions or fewer, this is the answer.
4. Past the step, or with no candidate left, resolve `HEAD^{commit}` to a sha FIRST and log to that
   sha: from the tip that served, or whole. Write the item, this worktree's tip and the shared tip,
   then `remove_aged`. An item is never written from a read that met a missing blob.
5. A git call of step 4 that fails answers from `derive_whole_tallies`, which raises the refusal
   `read_spec_revisions` raises.

The sha is resolved before the log in step 4 because HEAD can move between two calls, and an item
under the wrong tip would be a wrong count for ever. It is resolved nowhere else because
`SPEC_TOKENS_INPUTS` records every call and its output, so a sha read on a warm run would move the
dispatch key at every commit. The prototype resolves it on every run; this unit does not.

```
git --no-replace-objects log -z --full-history --no-merges --no-renames --raw --no-abbrev
    --left-right --format=%x1e%m%x1f <tip>...HEAD -- <pathspec>
```

Each raw entry gives the new blob id and the path. An entry whose new id is all zeros is a deletion
and is no revision read, as today. `add_revision_tallies` reads the distinct blob ids through one
`read_batch_objects` call and parses each once. A blob that is not UTF-8, or an object that is no
blob, is no revision read, as today. A text without `**Carries:**` in it carries nothing and skips the
parse.

`derive_whole_tallies(root, paths, memory_root)` counts the `after` texts of `read_spec_revisions`,
each distinct text parsed once. It is the fallback and the independent answer the arms compare with.

### The batch reader

`read_batch_objects(root, names)` runs one `git cat-file --batch` through `read_git_output` and yields
`(name, kind, body)` in the order asked, `kind` None for a missing or ambiguous object. It raises the
`OSError` texts `read_blobs_at` raises. `read_blobs_at` keeps its off-batch read of a name holding a
line feed, its decode and its answer. A generator holds one body at a time beside the stream. It is
`subprocess.run` underneath, never `BatchReader`, whose `Popen` would leave every dispatch unkeyed.

### The join

`read_carries_specs` calls `read_carried_tallies` and hands its row as the third element of each
tuple. `scan_carries` tests the row, then names each id of `ids` that is neither carried now nor
released, in sorted order, with `ids[cid]` and `n` where the two counts stood.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `read_carried_tallies`, `resolve_revision_paths`, `read_stored_tallies`, `add_revision_tallies`, `derive_whole_tallies`, `derive_history_state`, `parse_tallies` | functions in `design_lib.py` | the lexicon's `py.function` cell (`--suggest`: OK for each) |
| `read_batch_objects` | function in `tree_lib.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `TALLY_STEP` | constant in `design_lib.py`, 256 | none, no cell is declared |
| `carried-clauses` | history store leg | the store's `LEG_RE` |
| `shared` | tip scope of that leg | none |

### Migration

None. With no item the first run is cold and writes one. An edit to either code path moves the key, so
the next run is cold once per repository.

### What it does not check

A forged item under a right header, which needs write access to the git dir. A change of git's own log
configuration, `log.showRoot` say, between the run that stored and the run that reads. A replace ref
over a spec blob: the log reads none today, and a stored item is of the blob ids the log names.

### Files touched (estimate)

- `tools/memory-tree/design_lib.py`
- `tools/memory-tree/tree_lib.py`
- `tools/memory-tree/gen_build_index.py`
- `tools/memory-tree/README.md`
- `tools/check-spec-tokens.py`
- `tools/check-spec-tokens.test.sh`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's `--write` in the same
  commit, with the rows of the eight functions the Inventory names and of the suite's
  `read_tally_key`

The codebase-map coverage and freshness leg has a precommit form that compares the rendered map with
the tracked one, so a commit that adds a function to a mapped module moves the map with it.

In `gen_build_index.py` only the suite's `probes23` table moves: its `design_lib.read_spec_revisions`
row becomes `design_lib.resolve_revision_paths`, the function that now holds the pathspec.

### Alternatives rejected

- **One item per chain spec.** The log is one call over every spec, so the items would cost more reads
  and save none.
- **One shared tip and no other.** Two worktrees more than a step apart would each move it at every
  run, pay the long difference each time and move each other's dispatch key. A tip per worktree, with
  the shared one to start from, ends that for one more small file.
- **`BatchReader` for the blobs.** It is the store module's own reader, and the input record above
  refuses a run that used it.
- **`(commit, path)` requests to `read_blobs_at`.** They resolve a tree per revision and cannot tell a
  missing blob from one that is not UTF-8, which S3 needs.
- **Skip the coverage when no chain spec moved.** The design and the statuses can move without a spec
  revision, and the checker's leg needs the answer whatever moved.

## 5. Production-readiness checklist

- **security** — No new surface. The item holds clause ids and counts from tracked specs, is written
  under the git common dir as the store's other legs are, and is parsed as JSON, never run.
- **perf / scale** — Each figure is one run on node d on 2026-12-20, at 2807755708.
  The whole read took 13.0 s over 1601 chain specs (PINNED 2807755708).
  The parse of what it read took 3.2 s more (PINNED 2807755708).
  A cold tally's log took 2.4 s over 32483 revisions (PINNED 2807755708).
  Its blobs and their parse took 12.2 s and 815 MB of batch output (PINNED 2807755708).
  A warm read is the store's 0.8 s of policy and git dir reads (PINNED 2807755708).
  Its log adds 0.1 s (PINNED 2807755708), and the item is 325 kB (PINNED 2807755708).
- **error / empty / loading states** — A store failure is a miss and never a red. A git failure ends
  in the whole read's own refusal. No path asked is no call made.
- **observability** — The store's own stderr note where its switch does not read. Nothing new on
  stdout, which must stay byte-identical.
- **risks** — A wrong stored count would give a wrong `stopped` finding on every later run. The key,
  the sha resolved before the log, the missing-blob rule and the impossible-count rule are the guards,
  and `regraded` is the way to check an answer.
- **testing** — The New arms in §7, each seen red first by a direct check.
- **migration** — None, as §4 says.
- **user docs** — None under `help/`: no command, option or message a reader uses changes. The kit
  README and the docstrings are S8.

## 6. Acceptance criteria

The probes are Python scripts in the run's scratch directory that import `design_lib`, `tree_lib` and
`history_store` from `tools/memory-tree`, and load the checker by path. `whole` means
`derive_whole_tallies` over the same arguments, and the first criterion checks `whole` itself.

Fixture R is a repository under `%TEMP%/dlt1` whose files match the revision pathspec. Spec `s1`
carries clause A at its first commit, A and B at its second, and neither at its third. Spec `s2` is
added at the second commit and carries B. A and B are well-formed `**Carries:**` lines. The store is
emptied, by removing R's `.git/history-verdicts`, before each criterion that says cold.

- **AC1** — When a probe calls `read_carried_tallies` on R, cold and then again, each call answers
  `s1` as `n` 3 with A 2 and B 1, and `s2` as `n` 1 with B 1. An empty path list answers `{}` with no
  child process started, and a path R never held answers `{}` for that path.
  Red when: a deletion or a merge is counted, or a count is taken per commit and not per path.
- **AC2** — When a probe in this repository loads the checker of `git archive 5de5f342 tools`,
  unpacked under `%TEMP%/dlt1b` with that commit's `.memory-tree.conf` and `.governance` unpacked
  beside it and `git init` run in the folder, and the built one, `json.dumps` of
  `derive_carries_coverage` over this worktree is the same string from the base's, from a cold built
  run and from a warm built run. For every path `scan_chain_specs` keeps, `read_carried_tallies` equals `whole`.
  Red when: one row, one finding or one order differs.
  cost: about two minutes on node d, the base's run and the cold run among it.
  fixture: the conf and the `git init` are what let the base code load, since `repo_root` in
  `tools/memory-tree/id_grammar.py` anchors on its own file and raises `ConfError` outside a git
  repository.
- **AC3** — When `subprocess.run` is wrapped to record argv over a warm call on R after one further
  commit to `s1`, exactly one `log` is recorded, its range holds `...`, and at most one
  `cat-file --batch` whose input names one blob. No item is written. With `TALLY_STEP` set to 0 in the
  probe, the same call writes a second item and both tips, and its answer is the same.
  Red when: a warm call logs from the root, or an item is written on every call.
- **AC4** — When R has an item at its third commit and the branch then moves, `read_carried_tallies`
  equals `whole` after each of: `git reset --hard HEAD~1`, an amended last commit, a switch to a
  branch cut at the first commit, and a merge of two branches that each changed `s1`. In a linked
  worktree of R with no tip of its own, the first call logs a `...` range and equals `whole`.
  Red when: the `<` side is added or ignored, which the reset shows.
- **AC5** — When the item of R's tip is put back under its own key's path with a changed count, once
  under another key's header and once cut short by a byte, and when its body is `[]`,
  `{"<path>": {"n": 1, "ids": {"<A>": 2}}}` or not JSON under a right header, the call equals `whole`.
  With `history_store.parse_item` replaced in the probe by one that returns the body unread, the
  changed count reaches the answer.
  Red when: the last step does not move the answer, so the planted item was never reached.
- **AC6** — When a probe writes a well-formed item and both tips under a full sha R does not hold, the
  call answers `whole` and the tips then name HEAD. When it writes an item at R's third commit whose
  `s1` row says `n` 1 and R is then reset to its first commit, the call equals `whole`.
  Red when: a failed range log raises, or a count below zero is answered.
- **AC7** — When the loose object of an `s1` blob on the `<` side is moved out of R's object store,
  the call equals `whole` and not the item plus the rest. When one on HEAD's side is moved out, a cold
  call writes no item, and after the object is put back the next call equals `whole`. When R is cloned
  with `git clone --depth 1` over a `file://` address, read, and then given `git fetch --unshallow`,
  the next call equals `whole`.
  Red when: the shallow state is left out of the key, and the clone's short count is answered after
  the history arrives.
- **AC8** — When `history_store.read_policy_mode` is replaced in the probe by one answering
  `regraded`, a call on R equals AC1's answer, calls `read_spec_revisions` once and leaves no
  `carried-clauses` folder. When `paths` names a file outside every `spec/` folder, and when the
  repository has no commit, the `DesignRefusal` text equals the one `read_spec_revisions` raises for the same call.
  Red when: a refusal is worded apart, or the switch is not read.
- **AC9** — When a probe started with `SPEC_TOKENS_INPUTS` set loads the checker and calls
  `read_carried_tallies` on a warm R, the record holds no `popen` line and no `rev-parse` argv naming
  `HEAD`. `check-spec-tokens.py --input-key` over that record prints one digest before and after
  `git commit --allow-empty`, and another after a commit that changes `s1`.
  Red when: HEAD's sha is read on a warm run, so the digest moves at the empty commit.
- **AC10** — When a probe hands `scan_carries` a spec that carries nothing, is derived from a
  decision, and has the row `{"n": 3, "ids": {"<A>": 2}}`, its one `stopped` finding reads
  `stopped carrying <A>, which 2 of the 3 revision(s) read carried, with no move, retirement or
  deferral recorded`. With the row `{}`, and with `[]`, there is none.
  Red when: the counts are swapped or an empty row raises.
- **AC11** — When a probe asks `read_blobs_at` of R for a text blob, a missing path, a directory and a
  blob that is not UTF-8, the answer equals the base module's, and an `ast` walk of `tree_lib.py`
  finds the constant `--batch` in `read_batch_objects` alone.
  Red when: a second copy of the stream parser stands.
- **AC12** — When `grep -n "read_carried_tallies" tools/check-spec-tokens.py
  tools/memory-tree/design_lib.py tools/memory-tree/README.md` runs, each file names it, the first two
  in a docstring. `grep -c ':(glob){memory_root}/builds/\*/spec' tools/memory-tree/design_lib.py`
  counts the one line in `resolve_revision_paths`.
  Red when: a docstring still says the carries join reads `read_spec_revisions`.
- **AC13** — When a probe times `derive_carries_coverage` over this worktree five times warm, at the
  base and as built, the built median is under half the base's, and both sets of readings go in the
  acceptance ledger with the node.
  Red when: the history is still read whole.
  figure: DERIVED at observation time, both medians from one sitting.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `build-index selftest` · `memory-hygiene self-test` · `policy fixtures` · `govkit selftest` · `tier2-review self-test` · `spec-tokens self-test` · `recall floor` · `recall floor arms`

New arm: `tools/check-spec-tokens.test.sh` · covers AC1 AC3 AC4 · over the `carries-revs` fixture, cold, warm, reset and amended answers each equal `derive_whole_tallies`; its failing case is the `<` side added · none
New arm: `tools/check-spec-tokens.test.sh` · covers AC5 AC6 AC7 · the planted stale, torn, malformed, unreachable-tip and shallow items; its failing case is `parse_item` returning the body unread, and the history state left out of the key · none
New arm: `tools/check-spec-tokens.test.sh` · covers AC8 · the `AC12 one reader` probe moves: it asserts that under `regraded` `read_carries_specs` reaches `read_spec_revisions` with the fixture's path; its failing case is the switch not read · none
New arm: `tools/check-spec-tokens.test.sh` · covers AC9 · the warm input record's digest across an empty commit; its failing case is a `rev-parse HEAD` on the warm path · none
New arm: `tools/memory-tree/gen_build_index.py` · covers none · the `probes23` row `design_lib.resolve_revision_paths`, whose probe empties the fixture's store and answers only when `read_spec_revisions` and `read_carried_tallies` both read a revision; its failing case is the row left under its old name, which the table arm prints as stale · none

The held self-test suites do not run in this build without the owner's typed opt-in. Each new arm is
seen RED and then GREEN by a direct check, and each suite's run is named owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from the brief's item 1 and the prototype in
  `2026-12-20-build-TOOL-dLightToll-1-baseline`, grounded at `5de5f342`.
- rev-2 · 2026-12-20 · §4 · §6 · §7 · AC2 · folds `2026-12-20-build-TOOL-dLightToll-1-deviation-1`,
  Files touched gains the re-rendered `memory/map/generated/symbols.json` and the leg line the two
  recall floor legs whose guard that path trips, and
  `2026-12-20-build-TOOL-dLightToll-1-deviation-2`, AC2's base archive gains its commit's conf and a
  `git init` so the base code loads.

## 10. Reuse audit

No scout record serves this build. The brief names the seams, and each was read in the code. The seams
extended: `tools/memory-tree/history_store.py#resolve_store` with `HistoryStore`'s item and tip calls,
its second reader in this kit after `tools/memory-tree/routed_commits.py#read_routed_commits`;
`tools/memory-tree/design_lib.py#read_spec_revisions`, whose path rule both readers now share; and
`tools/memory-tree/tree_lib.py#read_blobs_at`, whose stream parser becomes `read_batch_objects`. No
existing seam fits the count itself: `tools/memory-tree/routed_commits.py#read_blob_batch` parses the
same stream, but that module raises its own refusal and is a host of this one's callers, so importing
it here would be a cycle. The recall probe found TOOL-aPiecewiseGrade-9, the ask this closes, and
TOOL-dQuietDisk-29, which §3 leaves open. `gen_build_index.py --asks --path` over the two modules
listed no other ask on this read.

Recall terms used: carries coverage revision history cache blob store history_store tip stopped read_spec_revisions per-spec memo
