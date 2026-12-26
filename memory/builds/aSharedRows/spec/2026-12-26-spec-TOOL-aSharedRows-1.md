# TOOL-aSharedRows-1 — the tag index stores each set of rows once, and each extractor version records which sets it is served

**Status:** CLOSED · rev-2 · 2026-12-26 · node a · Tier-2 · base 141c5bbc · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aSharedRows-1-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aSharedRows-1-1-acceptance-ledger.md) | journal | — |
| [2026-12-26-build-TOOL-aSharedRows-1-concept-test-instruments.md](../build/2026-12-26-build-TOOL-aSharedRows-1-concept-test-instruments.md) | research | — |
| [2026-12-26-build-TOOL-aSharedRows-1-deviation-1.md](../build/2026-12-26-build-TOOL-aSharedRows-1-deviation-1.md) | deviation | — |
| [2026-12-26-build-TOOL-aSharedRows-1-deviation-2.md](../build/2026-12-26-build-TOOL-aSharedRows-1-deviation-2.md) | deviation | — |
| [2026-12-26-build-TOOL-aSharedRows-1-deviation-3.md](../build/2026-12-26-build-TOOL-aSharedRows-1-deviation-3.md) | deviation | — |
| [2026-12-26-build-TOOL-aSharedRows-1-research-concept-test.md](../build/2026-12-26-build-TOOL-aSharedRows-1-research-concept-test.md) | research | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-2-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-3-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-3-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-4-builder.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-4-builder.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-5-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-5-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-6-builder.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-6-builder.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-7-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-7-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-8-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-8-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-brief.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-fix-round1.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-fix-round1.md) | research | — |
| [2026-12-26-prompt-TOOL-aSharedRows-1-fold.md](../prompts/2026-12-26-prompt-TOOL-aSharedRows-1-fold.md) | research | — |
| [2026-12-26-review-TOOL-aSharedRows-1-diff-review-round1.md](../reviews/2026-12-26-review-TOOL-aSharedRows-1-diff-review-round1.md) | diff-review | — |
| [2026-12-26-review-TOOL-aSharedRows-1-diff-review-round2.md](../reviews/2026-12-26-review-TOOL-aSharedRows-1-diff-review-round2.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

The node's tag index keeps a full copy of its rows for every extractor version, and the copies are the same.
After this unit a set of rows is stored once, under a key derived from its content. Each version keeps two
ledgers that say which sets it is served. A version whose answers are the same adds ledger rows alone, and one
whose answers differ for some files adds rows for those files alone. The build that adds a version also
collects the versions no live worktree derives. A worktree is still served only what its own extractors gave.

## 2. Scope (IN)

- **S1** — `SCHEMA` in `tools/playbook/tag_index.py` holds the layout of section 4's Data model, and
  `INDEX_SCHEMA` is 4, so the layout has a file of its own name. The older file is neither read nor written.
  Observed by AC1 and AC8.
- **S2** — `_write_parsed` and `_write_path_rows` store a set of rows only where its key holds none, and
  write one ledger row for each blob and for each named path. A new function, `derive_row_key`, makes both keys.
  Observed by AC1, AC2 and AC3.
- **S3** — `VIEW_JOIN`, `POINT_JOIN` and `read_text_of` reach the rows through the reading worktree's ledger
  rows. Two new constants, `TEXT_JOIN` and `BLOB_JOIN`, hold the joins to a blob's rows, so no other file spells
  the layout to be served from it. Observed by AC2, AC9 and AC10.
- **S4** — `tools/memory-tree/record_find.py` builds its record query and its two reads by blob from those
  constants. `RECORD_ROWS` becomes a function, `derive_record_query`, since the module may load `tag_index` at
  call time only. Observed by AC7 and AC9.
- **S5** — `remove_released_rows` and `remove_unheld_rows` clear the ledgers beside the rows, and a new
  function, `remove_unnamed_rows`, clears the rows no ledger names. Observed by AC6.
- **S6** — `build_index` runs `remove_dead_versions` after its commit when it added a version, under the rules
  of section 4's Collection. Observed by AC4 and AC5.
- **S7** — `read_live_versions` holds the refusal of a kit outside the repository, which `run_gc` holds today,
  so a build is under it too. Observed by AC5.
- **S8** — `read_index_rows`, the dump the plants compare, prints each version's rows through its ledgers, both
  ledgers, and any row no ledger names. Observed by AC2 and AC6.
- **S9** — Two new plants, `shared-rows` and `dead-on-build`, in `tools/playbook/gov_tag.py`, each with its row in
  `SELFTEST_ROWS` of `tools/playbook/tag_bundle.py`. The standing plants that write or count the row tables are
  re-keyed as section 4 lists. Observed by AC1, AC4 and AC6.
- **S10** — The module docstring of `tag_index.py`, the index paragraph of `tools/playbook/README.md` and
  `help/tags.md` state the layout and when a dead version is collected. Observed by AC11.

## 3. Non-goals (OUT)

- A narrower import closure, or any change to how a version is derived. A new version still parses every blob once.
- A size cap, or the eviction of a version a live worktree derives.
- A VACUUM, and a move of the old file's rows into the new one.
- Deleting the older schema's file. Worktrees on older code still use it, and the owner removes it by hand.
- Sweeping the rows of a replaced edit in a build. They wait for `--gc`, as TOOL-aPrunedIndex-3 settled.
- Collecting in `build_overlay`, or in a build that adds no version.
- The tables other kits keep on the same file: `fts_*`, `leg_row`, `code_facts`, `code_tree`, `code_purpose`.
- A faster `read_live_versions`.
- Any write to the live `index-s3.db`. Measurements run in a clone, whose git directory holds its own index.

### Edges

- **consumes-from** external — `import_walk.derive_closure_version` of memory-tree, whose answer stays the version.
- **hands-off** external — the removal of `index-s3.db`, the owner's by hand once no worktree on older code runs.

## 4. Design

### Evidence

The research record `2026-12-26-build-TOOL-aSharedRows-1-research-concept-test` compared three stored versions
and found every one of 274,903 pairs identical. (PINNED, 2026-12-26) It does not show that two versions never
differ, so nothing here assumes it. A key is taken from the rows a version really gave.

The writers and readers of the row tables were read at the base:

- `tools/playbook/tag_index.py@b4bbb19e7a53bfdc05145cf510f1bee6ed77fe04:1001-1047` writes them.
- `tools/playbook/tag_index.py@b4bbb19e7a53bfdc05145cf510f1bee6ed77fe04:1149-1178` sweeps them.
- `tools/playbook/tag_index.py@b4bbb19e7a53bfdc05145cf510f1bee6ed77fe04:1324-1354` serves them.
- `tools/memory-tree/record_find.py@45e25822f3f591ba2d8770c54308b0ec9e80491a:335-339` and `:572-580` join them.

A grep over `tools/` found no other SQL on them outside fixtures. `tag_bundle.py` reads through `POINT_ROWS`
and `read_text_of`, and needs no edit but its two rows.

### Data model

```sql
CREATE TABLE IF NOT EXISTS blob_row(rows BLOB NOT NULL, tag TEXT, kind TEXT, line INTEGER, end_line INTEGER, text TEXT);
CREATE INDEX IF NOT EXISTS blob_row_key ON blob_row(rows);
CREATE TABLE IF NOT EXISTS path_row(named BLOB NOT NULL, path TEXT, blob TEXT, extractor TEXT, tag TEXT, kind TEXT, line INTEGER);
CREATE INDEX IF NOT EXISTS path_row_key ON path_row(path, blob);
CREATE INDEX IF NOT EXISTS path_row_tag ON path_row(tag);
CREATE INDEX IF NOT EXISTS path_row_named ON path_row(named);
CREATE TABLE IF NOT EXISTS blob_parsed(blob TEXT NOT NULL, extractor TEXT NOT NULL, version TEXT NOT NULL,
    rows BLOB NOT NULL, PRIMARY KEY(blob, extractor, version)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS path_named(extractor TEXT NOT NULL, version TEXT NOT NULL, conf TEXT NOT NULL,
    path TEXT NOT NULL, blob TEXT NOT NULL, named BLOB NOT NULL,
    PRIMARY KEY(extractor, version, conf, path, blob)) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS path_named_key ON path_named(path, blob);
```

`tree_path`, `dirty_path` and `tree_built` are unchanged. The `parsed` marker rows leave `path_row`, since a
`path_named` row says the same thing, and so does the index `path_row_version`.

`derive_row_key(*parts)` answers the first half of the SHA-256 over `json.dumps(parts)`, as raw bytes.

- `blob_row.rows` is the key of the blob, the extractor and its rows, in the order the extractor gave them.
- `path_row.named` is the key of the path, the blob, the extractor and the named rows, in that same order.

What each input is for:

- The rows are in the key, so a version that answers otherwise has another key. That is what keeps a worktree
  from being served an answer its own code did not give.
- The order is in the key because `read_text_of` serves the first matching row. A version that only reorders its
  rows stores a second copy, which costs space and no answer.
- The blob is in the first key, and the path and the blob are in the second, so no key is shared across blobs.
  A released blob's rows can then leave without asking who else names them.
- The path rows have a key of their own because the extractor's own function names the path, and it can change alone.
- The conf key is not an input. Two confs that give one path the same names share its rows.

It is the tested layout but for three things. The key is raw bytes, where the test held as many hex
characters, so it has twice the bits in the same space. It is over JSON and not `repr`, so two Python versions derive one key.
`path_named_key` is added, and the next heading says what it is for and costs.

### Writing

`_write_parsed` runs the extractor as today and makes the rows tuples. It derives the key, inserts the rows where
`SELECT 1 FROM blob_row WHERE rows=?` finds none, and inserts the `blob_parsed` row. A run that yields nothing
writes the ledger row alone. `_write_path_rows` keeps its signature. It skips a pair `path_named` holds at the
extractor, version and conf, else reads the blob's rows through `blob_parsed` ordered by `rowid`, names them as
today, and stores them the same way. A set of rows is written whole and cleared whole, each inside one
transaction, so finding one row of a key proves the set.

### Reading

```sql
-- VIEW_JOIN: the reading worktree's ledger range first, so a stored version it does not derive costs nothing
FROM view_version w CROSS JOIN view_conf c
CROSS JOIN path_named m ON m.extractor=w.extractor AND m.version=w.version AND m.conf=c.conf
CROSS JOIN view_path v ON v.path=m.path AND v.blob=m.blob CROSS JOIN path_row p ON p.named=m.named
-- POINT_JOIN: one tag or one path, from that name's own index
FROM path_row p JOIN view_path v ON p.path=v.path AND p.blob=v.blob JOIN view_version w ON p.extractor=w.extractor
JOIN view_conf c JOIN path_named m ON m.extractor=p.extractor AND m.version=w.version AND m.conf=c.conf
 AND m.path=p.path AND m.blob=p.blob AND m.named=p.named
-- TEXT_JOIN: after either join, the blob row a path row was named from
JOIN blob_parsed l ON l.blob=p.blob AND l.extractor=p.extractor AND l.version=w.version
JOIN blob_row b ON b.rows=l.rows AND b.kind=p.kind AND b.line=p.line
-- BLOB_JOIN: the served rows of one blob, the caller naming `l.blob`
FROM blob_parsed l JOIN view_version w ON l.extractor=w.extractor AND l.version=w.version JOIN blob_row b ON b.rows=l.rows
```

The alias `p` and `_VIEW_COLUMNS` stay, so no caller's `WHERE` moves. `m.named=p.named` in `POINT_JOIN` is what keeps
another version's differing row out. `read_text_of` reads `BLOB_JOIN` ordered by `b.rowid`.

`derive_record_query` in `record_find.py` answers today's column list over `POINT_JOIN` and `TEXT_JOIN`, with
`WHERE p.kind=?` last, so its three callers append as they do now. The two reads of `read_section` by blob take
`BLOB_JOIN`. The read there of every path that holds a record blob keeps its statement: it asks the whole index.

`EXPLAIN QUERY PLAN` was read over these joins on an empty file on 2026-12-26, with SQLite 3.49.1. The view join
searches `path_named` by its primary key on the three leading columns, then `path_row` through `path_row_named`.
The point join starts at `path_row_tag` or `path_row_key`. (PINNED, 2026-12-26)

### Sweeping

`remove_released_rows` keeps its two filters over `released`. After the first it deletes the pairs from `path_row`
and `path_named`. After the second it deletes from `blob_row` the keys `blob_parsed` holds for those blobs, and
then the blobs from `blob_parsed`. Every version's ledger rows for a released pair leave together, so no
ledger is left naming rows that are gone.

`remove_unnamed_rows(con)` deletes the `path_row` rows whose `named` is in no `path_named` row and the `blob_row`
rows whose `rows` is in no `blob_parsed` row, and answers how many. `remove_unheld_rows` deletes the `path_named` and
`blob_parsed` rows nothing holds, by today's conditions, then calls it.

`path_named_key` lets the released sweep seek its pairs. Without it the sweep would walk every stored version,
which TOOL-aPrunedIndex-3 removed. It was priced by writing one version's 93,472 path pairs and 93,408 blob pairs,
read from the live file, into a scratch file. (PINNED, 2026-12-26)

| Ledgers of one version | Size |
|---|---|
| without `path_named_key` (PINNED, 2026-12-26) | 32 MB |
| with it (PINNED, 2026-12-26) | 52 MB |
| a version under today's layout, from the research record's three (PINNED, 2026-12-26) | 562 MB |

### Collection

`build_index` learns inside its write block, before it writes a path row, whether it adds a version: an extractor
of `pairs` has no `path_named` row at its version. That is one seek of the primary key per extractor. When it
does, it calls `remove_dead_versions(con, root, ctx["kit"], ctx)` after the block has committed. The `ctx` argument
is new and defaults to none, which is `--gc`. The function runs in this order:

1. Read the stored (extractor, version) pairs from both ledgers, and the stored conf keys.
2. With `ctx`, return at once when every stored pair is the build's own. A first build reads no worktree.
3. Call `read_live_versions`, with no lock held. With `ctx`, add the build's own pairs, digest and conf key to the
   answer, since the module files on disk may have been edited after the process read them.
4. With `ctx`, return when no stored pair is dead.
5. Take the write lock. Delete from both ledgers the pairs of step 1 that are not live, from `path_named` the conf
   keys of step 1 that are not live, and from `tree_built` every digest that is not live. Call `remove_unnamed_rows`.
6. Without `ctx`, call `remove_dead_holders` and `remove_unheld_rows`, as today.

`blob_parsed` is searched by blob, so its dead pairs leave in one statement over a temp table, `dead_version`, and
not in one scan per pair.

Why the snapshot of step 1: the live read is long, and another worktree can store a new version during it. That
version is in neither answer, so it is left alone. `tree_built` takes no snapshot on purpose. Dropping a fresh
digest costs its worktree one walk of a tree that parses nothing. Keeping one whose ledger rows left would serve
that worktree an empty view as fresh.

Why after the commit: a build that collected first would delete the rows only its dead predecessor names and then
write the same rows again. In a repository of one worktree that is the whole file at every edit.

The build catches the `TagError` of either half and prints one line on stderr, and its own answer stands:

```
tag-index — collected nothing: <the reason>
tag-index — collected: <n> rows of <m> versions
```

The second is printed when a version was collected, and nothing is printed when none was dead. `read_live_versions`
drops the `--gc:` that opens its messages, since two callers now print them. It refuses first of all a `kit_rel` that is
absolute or starts with `..`, in the words of `run_gc`'s refusal, which leaves `run_gc`. Without that a build by such
a kit would read one registry for every worktree and collect the others' versions. `read_namespaces` refuses, with a
`TagError`, a `namespace` that is not a list of tables, so a worktree whose registry has that shape cannot be read.

A build killed between its commit and the collection leaves the dead versions until the next version is added, or
until `--gc`. No answer depends on a collection.

### What does not change

- `--gc` still collects what its help page says and refuses what it says. Its row count is of the rows it deletes,
  so it is smaller where versions share rows.
- Rows that tie on tag, path and line have no promised order, as today.
- A process still reading at a version its worktree has edited away can lose its rows to a collection. `--gc` has
  that window today. A build opens it more often, though never before it has parsed the tree at the new version.

### The plants

**`shared-rows`** runs three linked worktrees over one tree, their extractor edits uncommitted. The registry of that
tree already holds the extractor of step 3.

1. The first builds. The second carries `fixture_tags.py` with one comment line added, and builds. `blob_row` and
   `path_row` hold as many rows as before, above zero, and both ledgers hold rows at the second's version.
2. The third carries `THIRD_EXTRACTOR` and builds. The blobs of the `blob_row` keys it added are exactly the `.tags`
   blobs holding a `layer.memory` line, a set that is not empty, and other `.tags` blobs gained none.
3. That extractor names a path and gives a tag relative to the name. One worktree edits its naming half alone.
   `blob_row` gains no row, `path_row` gains some, and each worktree resolves its own name and not the other's.
4. The second then carries `RETOLD_EXTRACTOR`, which gives the same tag, kind and line another end line and another
   text, and stores its rows last. `read_text_of`, and `VIEW_JOIN` with `TEXT_JOIN`, serve the first and the second
   each its own text alone.
5. Each worktree's dump equals the dump of its own build from nothing. The last line ends
   `equal answers stored once, and each served its own`.

**`dead-on-build`** grades the collection. A wrapper around `ti.read_live_versions` counts its calls and, at each
one, takes and rolls back `BEGIN IMMEDIATE` on a second connection with no timeout.

| Step | What moves | What must hold |
|---|---|---|
| 1 | the first build of an empty index | no call |
| 2 | a second worktree builds at `EDITED_EXTRACTOR` | one call, both versions stored, nothing printed |
| 3 | the second is removed and pruned, and the first commits a guide and builds | no call, the dead version still stored |
| 4 | a third, holding a registry in HEAD, none on disk and `THIRD_EXTRACTOR` uncommitted, a version no build has stored, stands by; the first builds with a comment line added | the build answers, one `collected nothing` line names the third, and every ledger row stored before is still there |
| 5 | the third's registry is restored; the first builds under a conf naming another charter, a conf key no live worktree derives once that conf is restored, and then builds with a second comment line added | one `collected` line that counts three dead versions, the first build's among them, no ledger row at a dead version, no `path_named` row at the dead conf key, which held rows of extractors whose versions live, no row a ledger does not name, and the shared rows keep their `rowid` |
| 6 | the first builds at another version, and a fourth worktree stores one of its own once the live read has its answer and before it returns | the fourth's ledger rows stay, and its next build parses 0 blobs |
| 7 | the first's context is derived under a conf naming a charter no other worktree's names; its module file is then edited and its conf restored, and that context builds | its own ledger rows stay, those at its conf key among them |
| 8 | a context of a kit copied outside the repository builds at a version of its own | one `collected nothing` line, every other version stored |
| 9 | the third's registry is given a `namespace` that is a table, then a list of strings, then a number, and the first builds at a new version after each | each build answers with one `collected nothing` line that names the third, and every ledger row stored before is still there |

In every step the call took the second connection's lock, which it could not while the build held it. After steps 5
and 6 the live dump equals a build from nothing. The last line ends `dead versions left with the build that added one`.

**The standing plants** keep what they prove. The `INSERT`s into, counts of and joins over the row tables in `schema`,
`two-versions`, `outside-kit`, `gc-predates`, `released-rows` and `released-cost` move to the ledgers, and a count
that took three tables takes the two ledgers and asks that no row is unnamed. `memory-records` joins the blob rows
through `TEXT_JOIN`, and `extractor-removed` counts the removed extractor's rows through `blob_parsed`. Each exits 0.
Three need more:

- `gc-predates` builds its third worktree while the fourth cannot be read, so the build collects nothing and step
  3's `--gc` is still what clears the dead rows.
- `dead-versions` writes its dead pad to `path_named`. Its red control was a dropped `path_row_version`, which is
  gone, so the control reads `path_named` whole and must pass twice its count before the pad. The reopen arm drops
  `path_row_named`.
- `named-probe` cannot drop a primary key, so the same whole read proves each of its pads. Its reopen arm drops
  `path_named_key`.

`other-tree-unpathed` in `record_find.py` deletes from `path_row` by blob and stands unedited.

### Inventory

| Name | Kind | Naming cell |
|---|---|---|
| `derive_row_key`, `remove_unnamed_rows`, `derive_record_query` | functions | `py.function`, answered OK by `lexicon.py --suggest` |
| `TEXT_JOIN`, `BLOB_JOIN` | constants | none grades them |
| `path_named`, `dead_version` | tables, the second temporary | none grades them |
| `path_named_key`, `path_row_named` | SQL indexes, the second a new shape under a standing name | none grades them |
| `shared-rows`, `dead-on-build` | plants | none grades them |

### Migration

None moves a row. The new name is a new file, built on first use. Going back is checking out the older code, which
reads its own file. The first command on the new code pays one full build, and recall, the memory legs and the code
record each fill their own tables again at their next use. `playbook-render` and `memory-tree` are read together
here, as they are today: a mix of old and new stops with an error naming the missing column or constant.

### Rollout

The builder's own commands, a commit hook among them, open `index-s4.db` in the node's shared git directory as soon as
the edit stands. No session outside this worktree reads that name before the landing. A file made by an earlier draft
of `SCHEMA` carries the same number, so nothing rebuilds it. The builder deletes `index-s4.db` after each change to
`SCHEMA`, and once more before the closing gates. On 2026-12-26 no branch of the repository held a schema other
than 3. (PINNED, 2026-12-26)

### Files touched (estimate)

- `tools/playbook/tag_index.py`, `tools/playbook/gov_tag.py`, `tools/playbook/tag_bundle.py`
- `tools/memory-tree/record_find.py`
- `tools/playbook/README.md`, `help/tags.md`
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write` for the new functions
- `memory/builds/aSharedRows/build/2026-12-26-build-TOOL-aSharedRows-1-1-acceptance-ledger.md`, one line per criterion

### Bug classes

- `content-key-omits-a-supplied-input` — a key that leaves out the rows or the path serves one version another's answer.
- `two-answers-to-one-question` — the layout spelled in two kits is what made `record_find.py` part of this unit.
- `fixture-passes-by-finding-nothing` — an equal count proves nothing over a table that holds no row.
- `staged-break-runs-stale-bytecode` — the plants' breaks edit a module and run it again.
- `adopter-migration-sweep` — an adopter can hold one of the two kits at the prior version.

### Alternatives rejected

- Collecting on `--gc` alone, a cap on versions, and a narrower closure. The research record tests or drops each.
- A key of the blob and the extractor alone. It assumes what the research could not show, that answers never differ.
- The released sweep without `path_named_key`, by seeking each pair at each stored version, conf and extractor. It
  saves 20 MB a version and makes every commit's sweep cost what is stored. (PINNED, 2026-12-26)
- A table of small ids for the version, or for the path and blob. It would shrink the ledgers further and put a join in
  every read. The ledgers are already under a tenth of what a version costs today.
- Collecting before the build's own write, for the reason section 4 gives under Collection.
- Sparing a dead version for some minutes, so a running reader keeps its rows. The brief asks that the build which adds
  a version collects those no live worktree derives.

## 5. Production-readiness checklist

- security: N/A — no new input, grant or egress. The file stays derived and uncommitted, and every value is bound.
- perf / scale: a further version costs its ledgers, sized in section 4. A whole view is one range of the primary key
  per extractor. A build that adds a version pays the live read outside the lock, which the research record timed at
  22 s over 32 worktrees (PINNED, 2026-12-26), then one walk of the ledgers and the row tables inside it.
- error / empty / loading states: a run that yields nothing has a ledger row and no rows. A worktree that cannot be
  read, a locked file and a kit outside the repository each leave the build whole and collect nothing.
- observability: the two stderr lines of a build's collection, and `--gc`'s own line.
- risks: a version served another's rows, which `shared-rows` reds; a ledger left naming cleared rows, which the
  dumps of `released-rows` and `dead-on-build` red; a file left by a draft layout, which Rollout answers.
- testing: the two new plants, the re-keyed ones and the clone measurements of AC8, AC9 and AC10. The two plants run
  under the 300 s ceiling of `tags bundle selftest`, which is not raised. (PINNED, 2026-12-26)
- migration: none, as section 4 says.
- user docs: `help/tags.md` and the kit page, as S10 says.

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/gov_tag.py --fixture --plant shared-rows` runs, step 1 prints equal and
  non-zero counts of `blob_row` and `path_row` before and after the second worktree's build, and it exits 0.
  Red when: the version is an input of `derive_row_key`, so the second build adds a copy.
- **AC2** — When the same plant reaches step 2, the blobs that gained rows are exactly those whose answers differ, and
  each worktree's dump equals that of its own build from nothing.
  Red when: the rows are left out of `derive_row_key`, so the third worktree is served the first's rows and its dump
  differs.
- **AC3** — When the same plant reaches step 3, `blob_row` gains no row, `path_row` gains some, and each worktree
  resolves its own name alone.
  Red when: `path_named` holds the blob's key in place of the named rows' own, or `POINT_JOIN` lacks
  `m.named=p.named`, so a worktree resolves the other's name.
- **AC4** — When `python tools/playbook/gov_tag.py --fixture --plant dead-on-build` runs, steps 1, 2, 3 and 5 hold: only a
  build that adds a version reads the worktrees, with no write lock held, and the dead version's rows leave while the
  shared ones keep their `rowid`.
  Red when: `build_index` collects inside its write block, so the second connection is refused the lock, or it
  collects before it writes, so the shared rows are written again under new ids.
- **AC5** — When the same plant reaches steps 4, 6, 7 and 8, the build whose neighbour cannot be read exits 0 with one
  `tag-index — collected nothing:` line naming it and no ledger row gone, a version stored during the live read stays,
  the build's own version stays, and a kit outside the repository collects nothing.
  Red when: the `TagError` leaves `build_index`, or the stored pairs are read after the live ones, or the build's own
  pairs are not added to the live set, or the refusal of an outside kit is not in `read_live_versions`.
- **AC6** — When `python tools/playbook/gov_tag.py --fixture --plant <case>` runs for `new-extractor`,
  `extractor-edit`, `tagless`, `schema`, `helper-edit`, `held-open`, `queued-writers`, `two-versions`,
  `served-across`, `outside-kit`, `gc-predates`, `dead-versions`, `named-probe`, `released-rows`, `released-cost`,
  `dirty-revert`, `worktree-recreate`, `worktree-spelling` and `charter-dirty`, each exits 0.
  Red when: `remove_released_rows` leaves `path_named` rows of a cleared pair, so a text that comes back is served no
  row and the dumps differ, or `--gc` leaves a row that no ledger names.
- **AC7** — When `python tools/memory-tree/gov_record.py show TOOL-aSharedRows-1#section.goal` runs in a clone of this
  branch, it prints this spec's goal. When `grep -nE "version=w\.version|RECORD_ROWS" tools/memory-tree/record_find.py`
  runs, it prints nothing.
  Red when: a read of `record_find.py` still spells the layout, so it names a column that is gone.
- **AC8** — When a clone of this repository under the scratch directory holds an `index-s3.db` the BASE code built, and
  the unit's code then builds the same tree from nothing, and then a second worktree of the clone, whose
  `tag_index.py` carries one uncommitted comment line more, runs `gov_tag.py where doc.build-method`, the pages in use
  grow by at most 15 percent of what they were after the first build. The SHA-256 of `index-s3.db` is unchanged.
  Red when: a version copies its rows, so the growth is near the whole, or the new layout opens the old name.
  fixture: `git clone` gives the clone a git directory of its own, so the node's index is not opened. Pages in use are
  `PRAGMA page_count` less `PRAGMA freelist_count`.
  figure: the bound is PINNED from section 4's 52 MB over the research record's 410 MB; the growth is DERIVED at
  observation time. (PINNED, 2026-12-26)
  cost: about 2 GB of scratch disk and three full builds of some 145 s each. (PINNED, 2026-12-26)
- **AC9** — When one probe loads the BASE `tag_index.py`, `gov_tag.py` and `record_find.py` and then the unit's under
  one worktree path of that clone, so both derive one version, the answers are equal: the served view rows less the
  `parsed` ones, `resolve_address` under `leaf` and `subtree` and `read_refs` for every defined tag of the view, the
  lines of `check` less its build counts, and the rows of `scan_records` for no filter, for a kind and for a `section.`
  tag. Rows tying on tag, path and line compare as a set.
  Red when: a join loses or doubles a row, and the probe is seen to red with one `path_row` line moved by one.
- **AC10** — When that probe reads `VIEW_ROWS` whole five times under each source in alternation, each index holding two
  versions, the unit's median is at most 1.5 times the BASE's.
  Red when: the planner starts at `path_row` in place of `path_named`, so the read walks every version's rows.
  figure: the bound is PINNED from the research record, whose slowest shared read was 1.5 times the fastest
  per-version one; the medians are DERIVED at observation time. (PINNED, 2026-12-26)
- **AC11** — When `grep -c "path_named" tools/playbook/README.md` and `grep -c "collected nothing" help/tags.md` run, each
  prints 1 or more. When `grep -nE "path_row_version|plain build collects no" tools/playbook/README.md
  tools/playbook/tag_index.py` runs, it prints nothing.
  Red when: a page still says that a build never collects, or names the index that left.

## 7. Gates

`tags (the resolver's checks)` · `tags bundle selftest` · `tags positional selftest` · `policy fixtures` · `loop checklist tags` · `govkit selftest` · `playbook render selftest` · `record door fixtures` · `memory-recall kit selftest` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)`

A suite of the line that the node holds as slow runs on the owner's typed opt-in alone.

New arm: tools/playbook/tag_bundle.py · covers AC1 AC2 AC3 · the `shared-rows` row; staged red with the version added to the key, with the rows left out of it, and with `m.named=p.named` taken out of `POINT_JOIN` · none
New arm: tools/playbook/tag_bundle.py · covers AC4 AC5 · the `dead-on-build` row; staged red with the collection inside the write block, with it before the write, with the `TagError` uncaught, with the stored pairs read last, with the build's own pairs left out of the live set, and with the outside-kit refusal left in `run_gc` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-26 · §4 · fold: The plants re-key `memory-records` and `extractor-removed`, give the third worktree of
  `dead-on-build` an extractor of its own, and hold the new step 4 of `shared-rows` and steps 5, 7 and 9 of
  `dead-on-build`; Collection says which registry shape `read_namespaces` refuses, per
  2026-12-26-build-TOOL-aSharedRows-1-deviation-1,
  2026-12-26-build-TOOL-aSharedRows-1-deviation-2,
  2026-12-26-build-TOOL-aSharedRows-1-deviation-3.

## 10. Reuse audit

No reuse scout record names this unit, so the probe was made by reading. The seams extended are all in
`tools/playbook/tag_index.py`: `_write_parsed`, `_write_path_rows`, `build_index`, `VIEW_JOIN`, `POINT_JOIN`,
`read_text_of`, `read_live_versions`, `remove_dead_versions`, `remove_released_rows`, `remove_unheld_rows` and
`read_index_rows`. The build's collection is `--gc`'s own function under one more argument, never a second one. The plants
reuse `read_dump`, `print_equal`, `read_step_count` and `run_gc` of `tools/playbook/gov_tag.py`. For a store keyed by
content that several versions point into, no existing seam fits: `leg_row`, `code_facts` and `fts_digest` each keep
one copy per version, as the row tables do today.

Recall answered PLAY-dOrderedCharter-51, whose F2 keeps rows apart per version, TOOL-aPrunedIndex-3 and -4,
TOOL-aQueuedIndex-1 and KICK-dKeptSession-87. This unit keeps the promise of that F2, that a worktree is served its own
version's rows alone, and moves it from the rows to the ledgers.

Recall terms used: tag index gc blob_row path_row blob_parsed extractor version worktree collect dead versions shared sweep
