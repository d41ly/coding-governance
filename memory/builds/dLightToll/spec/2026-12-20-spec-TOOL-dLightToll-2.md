# TOOL-dLightToll-2 — a record's roster ids are a blob-keyed leg row, parsed once per blob

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 5de5f342 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md) | log | TOOL-dLightToll-1 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-baseline.md](../build/2026-12-20-build-TOOL-dLightToll-1-baseline.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-timings.md](../build/2026-12-20-build-TOOL-dLightToll-1-timings.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-2-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-2-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLightToll-2-deviation-3.md](../build/2026-12-20-build-TOOL-dLightToll-2-deviation-3.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-2-deviation-4.md](../build/2026-12-20-build-TOOL-dLightToll-2-deviation-4.md) | deviation | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-brief.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-prompt-TOOL-dLightToll-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-fold.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md](../reviews/2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md) | diff-review | TOOL-dLightToll-1 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |

<!-- /gen:spec-records -->

## 1. Goal

`gen_build_index.py` reads and scans every tracked record for ids on every run, to derive each
build's roster. Store that scan per blob beside the memory legs' other rows, so an index run parses
only the records whose bytes moved and every roster stays the one it is today.

## 2. Scope (IN)

- **S1** — The reader, in `tools/memory-tree/tree_lib.py`. `extract_roster_ids` moves there unchanged
  from `gen_build_index.py`. Three functions join it: `build_roster_re(families)`, the id pattern's one
  builder; `derive_roster_params(root)`, the reader's key; and `extract_roster_row(text, id_re)`, its
  product. Observed by AC1, AC2 and AC4.
- **S2** — The row `"roster-ids"` in `LEG_READERS`, spelling those two functions. `build_leg_rows`, the
  table's one writer, then fills it with no edit of its own. Observed by AC2.
- **S3** — `rosters` in `tools/memory-tree/gen_build_index.py` reads its records through `read_rows_at`
  under `roster-ids` when the families it was passed give the pattern the row is keyed on. With any
  other families, or where the root's conf gives no pattern, it scans each file itself, as today.
  Its signature, its path filters and its return value do not change. Observed by AC1, AC2 and AC4.
- **S4** — `build_roster_id_re` and `extract_roster_ids` stay importable from `gen_build_index.py`.
  The first becomes a call of `build_roster_re` that turns its refusal into `Problem` with the same
  words. Observed by AC5.
- **S5** — `read_rows_at` treats a stored payload that is not a JSON object as a row it does not hold,
  and parses the file. This covers every reader in `LEG_READERS`. Observed by AC3.
- **S6** — `rosters` adds its counts to `LEG_COUNTS` under `roster-ids`, so `--check` names how many
  records were served and how many parsed, as it does for the two readers it already announces.
  Observed by AC6.
- **S7** — The arms of §7, in `test_leg_rows` and the roster arms of `gen_build_index.py`. Observed by
  AC2 to AC6, whose probes make the same observations directly.

## 3. Non-goals (OUT)

- Any other scan in `gen_build_index.py`: its README regions, its library views and its spec reads
  are other units' or stay as they are.
- A change to the id grammar, to the `missing:` form, or to which paths a roster reads.
- `check_staged_render` reading rows. It compares two blobs of a few staged files and keeps calling
  `extract_roster_ids` on each.
- Building or refreshing the tag index from an index run. A leg only reads it, so a fresh clone
  parses every record and says so.
- An edit to `tools/playbook/tag_index.py`, which `dGradedGrowth` owns and which needs none.
- A new table, file or schema number.

### Edges

- **consumes-from** external — the leg rows of TOOL-dTotalRecall-23, CLOSED: the `leg_row` table, its
  writer `build_leg_rows` and its read `read_rows_at`. Without them there is nowhere to keep a row.
- **hands-off** external — the main loop's timing of a whole index write after a one-record change,
  taken once the build's last unit is in. This unit alone does not reach the build's bound.

## 4. Design

### What the code does today

| Fact | Where |
|---|---|
| `rosters` opens every tracked file under the memory root, less `LIVE.md`, `ledger/` and, in builds mode, `backlog/` | `tools/memory-tree/gen_build_index.py#rosters` |
| The per-file half is already a function of the text and the pattern alone | `tools/memory-tree/gen_build_index.py#extract_roster_ids` |
| An empty family set is a `Problem`, raised before the slug grammar is read | `tools/memory-tree/gen_build_index.py#build_roster_id_re` |
| The policy checker reads both functions off `gen_build_index` and catches its `Problem` | `tools/policy/check_policy.py@67d42e06:834`, `tools/policy/check_policy.py@67d42e06:867` |
| A row is served only at the reader's current version: its module closure's bytes, then its params' key | `tools/memory-tree/tree_lib.py#load_leg_reader` |
| A path that differs from HEAD, or that git's index does not hold, is parsed from the working tree | `tools/memory-tree/tree_lib.py#read_rows_at` |
| A stored payload goes straight to `json.loads`, so a torn one raises | `tools/memory-tree/tree_lib.py@960458c6:1435` |
| The slug class is read from the repository the kit sits in, not from `root` | `tools/memory-tree/tree_lib.py#read_slug_class` |

Measured on node d over this tree's 18775 tracked memory files, one run each:

- `rosters` took 7.1 s (PINNED, 2026-12-20).
- A served read of as many rows of the `unfenced-head` reader took 1.3 s (PINNED, 2026-12-20).

### Data model

One row per blob at one version. The product is

```json
{"ids": {"<slug>": ["<id>", "..."]}}
```

Each list is sorted and holds an id once. A blob that is not UTF-8 gives `{"undecodable": true}`, as
the other readers do. The row holds nothing of a path, because one blob can sit at two paths: the
path filters and the rule that a build's README is skipped for its own slug stay in `rosters`.

The ids are grouped by the slug the pattern captured, so `rosters` never splits an id to find its
build. The id sort key `_roster_sort_key` stays in `gen_build_index.py`.

### The key

`derive_roster_params(root)` reads `FAMILIES` from the root's `.memory-tree.conf` through
`parse_conf`, builds the pattern with `build_roster_re`, and returns `(pattern text, pattern)`. The
pattern text holds the family list and the slug class, the two inputs of the scan that are not code.
The code is in the version already, since `tree_lib.py` and the modules it imports are the reader's
closure. So a changed family, a changed slug grammar or an edited scan each miss every old row.

A root with no conf raises `OSError` there, and one with no family raises `ValueError`.
`build_leg_rows` already skips a reader whose params raise.

### Serving `rosters`

1. Build the pattern from the caller's families, through `build_roster_id_re`, so the empty-set
   refusal comes first, as today.
2. Collect the paths that pass the filters.
3. Ask `derive_roster_params(root)` for the stored pattern. When its text equals the caller's, read
   the paths with `read_rows_at(root, paths, "roster-ids")` and add the counts to `LEG_COUNTS`.
4. When it differs, or raises `OSError` or `ValueError`, read each path with `read_text_or_none` and
   pass the text to `extract_roster_row` with the caller's pattern.
5. Fold the products: for each path and slug, skip the build's own README, else add the ids. A
   product with no `ids` field, undecodable or unreadable, adds none, as a file that is not text adds
   none today.

Step 4 is what keeps a caller's own families answered: the selftest passes families over a folder
that holds no conf at all.

### The refusal

`build_roster_re` raises `ValueError` with today's text when the set is empty, before it reads the
slug class. `build_roster_id_re` catches that and `id_grammar.ConfError`, and raises
`Problem(str(exc))`. `read_slug_grammar` converts the same `ConfError` today, so both refusals keep
their type and their words.

### A torn payload

`read_rows_at` parses a payload inside a `try` that catches `TypeError` and `ValueError`, and serves
the result only when it is a `dict`. Anything else falls through to the parse of the file and counts
as `parsed`. Every product in `LEG_READERS` is an object, so no sound row is refused.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `build_roster_re` | function, `tree_lib.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `derive_roster_params` | function, `tree_lib.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `extract_roster_row` | function, `tree_lib.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `roster-ids` | reader name, a key of `LEG_READERS` | none |

### Files touched (estimate)

- `tools/memory-tree/tree_lib.py`
- `tools/memory-tree/gen_build_index.py`
- `memory/map/generated/symbols.json`, re-rendered because two symbols change file

### Rollout

One commit. After it, the tag index holds no row at the new version until a command that builds the
index runs over the commit's tree, so the first index runs parse every record and cost what they cost
today. The rows add 7.9 MB of payload (PINNED, 2026-12-20) to the node's index file.

### Alternatives rejected

- **Store a flat id list and split each id for its slug,** as the prototype does. It repeats the id
  grammar in `rosters`, and the grouped form costs a tenth more bytes.
- **Serve the row whatever families the caller passed,** as the prototype does. A caller with another
  family set would be answered from the conf's.
- **Hand `read_rows_at` the caller's pattern as an extra argument.** It puts a second way to key a row
  into a function three readers share, for callers that exist only in a selftest.
- **Leave the new reader out of the `leg rows:` lines,** as the prototype does. The line is one per
  reader a run read, and it is how a cold run is told from a served one. It goes to stderr and changes
  no line already printed.

## 5. Production-readiness checklist

- **security** — No new write path. The rows are written by the tag index's existing writer, from blobs
  already in the repository, into a file under the git common dir.
- **perf / scale** — The scan becomes linear in the records that changed. The served read is linear in
  the tracked records, at the cost §4 measures, and adds one `git ls-files` and one `git diff` to a run. A
  cold index build scans each blob once more, about 6 s (PINNED, 2026-12-20).
- **error / empty / loading states** — An absent index, a torn payload and a row of another version
  each parse the file. An empty family set is still refused.
- **observability** — `--check` prints `leg rows: roster-ids` with its two counts on stderr.
- **risks** — `read_rows_at` trusts `git diff` to name an edited file, so a file marked
  `assume-unchanged` is served from its committed blob. A tracked symlink would be served from its
  target's name rather than its target's text; this tree holds none. A hand-written row at the
  current version holding wrong ids is served, as it is for every reader.
- **testing** — The arms in §7, each seen red first.
- **migration** — None. An old row of no reader at the new version is never read.
- **user docs** — N/A — no command or output a user reads changes; `help/tags.md` already describes the
  rows and the `leg rows:` lines.

## 6. Acceptance criteria

The probes are Python run with `python -B` from the worktree root, with `tools/memory-tree` first on
`sys.path` and no `GIT_*` variable set. `tl` is `tree_lib` and `g` is `gen_build_index`. The fixture is
the repository `tl.write_leg_fixture` writes under the system temp folder, its index built by
`tl.build_fixture_index`. The direct answer is the union of `g.extract_roster_ids` over each file that
passes the filters, built in the probe.

- **AC1** — When a probe calls `g.rosters` over this repository, its answer equals the direct answer
  with `skip_backlog` true and again with it false, and `g.LEG_COUNTS` shows `parsed` at 0 for
  `roster-ids`. Every artifact of `g.plan` is then equal three ways: with rows, with
  `tl.read_leg_payloads` replaced by one answering None, and against the tracked file it renders.
  Red when: the row loses an id, a path filter moves into the row, or no row was filled.
  - cost: two `plan` runs and one index build, several minutes.
  - fixture: the unit's own commit with a clean tree, its rows filled by
    `python tools/playbook/gov_tag.py where doc.build-method`.
- **AC2** — When the fixture's rosters are read, the answer equals the direct answer and is not empty,
  with each committed unchanged record counted under `index`. It stays equal with the index file moved
  aside, `absent` then true. After `ARCH-tOne-30` is appended to a record and left uncommitted, the
  `tOne` roster holds it. `leg_row` holds a `roster-ids` row for each memory blob of the tree.
  Red when: `LEG_READERS` has no `roster-ids` row, or a changed path is served from its committed blob.
- **AC3** — When a record's `roster-ids` row is replaced by one of version `000000000000` citing
  `ARCH-tOne-77`, `g.rosters` does not return that id. When it is replaced at the current version by
  the payload `{"ids": {`, and then by `3`, the answer is unmoved and that record counts as parsed. As
  the control, the same `ARCH-tOne-77` payload at the current version is returned.
  Red when: the version is left out of the row's query, or the payload reaches `json.loads` unguarded.
  At the base the torn payload raises `JSONDecodeError` from `read_rows_at` (seen 2026-12-20 on an
  `unfenced-head` row).
- **AC4** — When a fixture record cites `OTHR-tOne-5`, `g.rosters` called with the families `{"OTHR"}`
  returns that id alone while the rows are keyed on `ARCH`. Once the fixture's conf declares both
  families, a call with both returns both ids and `index` reads 0. With the conf file deleted, a call
  with `{"ARCH"}` still equals the direct answer.
  Red when: the row is read without comparing the two patterns, or the family list is left out of
  `derive_roster_params`' key.
- **AC5** — When `g.build_roster_id_re(set())` and `g.rosters` with an empty set are called, each raises
  `g.Problem` whose text equals the base's, `build-index: FAMILIES is empty, so no id can be recognised
  and every roster would render empty — which is also what a clean corpus looks like`.
  `g.extract_roster_ids` is `tl.extract_roster_ids`.
  Red when: the `ValueError` escapes unconverted, or a name is no longer on `gen_build_index`.
- **AC6** — When `gen_build_index.py --check` runs inside the fixture repository, it exits 0 and its
  stderr holds one `leg rows: roster-ids` line. Its other lines equal those of a run with the index
  moved aside, `leg rows:` lines left out.
  Red when: `rosters` drops the counts.

## 7. Gates

`memory hygiene` · `build-index selftest` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `govkit selftest` · `tier2-review self-test` · `policy fixtures`

New arm: tools/memory-tree/gen_build_index.py · covers AC2 AC3 · `test_leg_rows` gains a roster read over its fixture with a stale row, a torn row and an uncommitted edit; staged by leaving the version out of the row query, then by removing the payload guard · none
New arm: tools/memory-tree/gen_build_index.py · covers AC4 AC5 · `test_leg_rows` gains one arm of the second-family call, the widened conf and the conf-less root, and the refusal's text alone stands beside the roster arms; staged by serving the row with no pattern compare, then by the refusal no longer raised as a `Problem` · none
New arm: tools/memory-tree/gen_build_index.py · covers AC6 · the existing `TOOL-dTotalRecall-23` AC6 and AC4 arms gain the `roster-ids` line and reader in their expected text; staged by dropping the counts · none

The second-family call, the widened conf and the conf-less root stand in `test_leg_rows` because its
fixture has a tag index. The roster arms run over a fixture with none, where every read parses, so an
index count of 0 after a widened conf would hold whatever the key.

No pass runs a self-test suite of this list. The main loop sees each arm red and then green by a direct
call of its function, and a held suite waits for the owner's typed `slow suites:` line, its run named
owed until then.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from `2026-12-20-prompt-TOOL-dLightToll-1-brief` item 2 and the
  prototype in `2026-12-20-build-TOOL-dLightToll-1-baseline`, grounded at `5de5f342`.
- rev-2 · 2026-12-20 · §4 · §7 · folds `2026-12-20-build-TOOL-dLightToll-2-deviation-3`, the
  unguarded parse's pin names the `json.loads` call and not the loop head above it, and
  `2026-12-20-build-TOOL-dLightToll-2-deviation-4`, the AC4 arm stands in `test_leg_rows`, where a
  tag index exists, and the refusal arms alone stand beside the roster arms.

## 10. Reuse audit

The seams extended are `LEG_READERS`, `read_rows_at` and `build_leg_rows` in
`tools/memory-tree/tree_lib.py`, and `extract_roster_ids`, which TOOL-aTrimmedHook-1 already factored
out as the per-file half of `rosters`. The brief's Reuse section names the first three, and
`2026-10-25-build-TOOL-dTotalRecall-1-reuse-scout-b` is the scout record that led to them. No existing
seam fits better: `history_store.py` keys an item on a commit range, and this scan is of one blob.

Two probes read the real tree on 2026-12-20. Scanning the 18775 blobs at HEAD through `read_blobs_at`
gave the same rosters as today's read of the working files. Patching the design over the leg fixture
gave today's rosters on the states of AC2 to AC4, with two limits: no record cited an `OTHR` id, and
the torn payloads raised because the guard of S5 was left out.

`gen_build_index.py --asks --path` over the two files lists no open ask for this scan.

Recall terms used: rosters leg_row LEG_READERS read_rows_at roster-ids blob-keyed gen_build_index build_leg_rows extract_roster_ids tag_index FAMILIES slug_class
