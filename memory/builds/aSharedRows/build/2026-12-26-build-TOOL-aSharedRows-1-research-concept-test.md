**Serves:** research TOOL-aSharedRows-1
**Caused-by:** TOOL-aSharedRows-1

# Concept test and design — one copy of the tag index's rows for every version that gives them

kind: research-return

Node `a`, 2026-12-26, against its live index and 32 worktrees. The scripts are in the sibling record
`-1-concept-test-instruments.md`. Every write went to a private copy.

## 1. What makes the file grow

- The file went from 688 MB to 19 GB between 2026-12-24 and 2026-12-25. (PINNED, 2026-12-26)
- The 32 worktrees derived 15 distinct version sets, and 19 about half an hour later. All were live, so `--gc` could
  collect none of them. (PINNED, 2026-12-26)
- The extractors of `tag_index`, `record_extract` and `instruction_units` share one import closure,
  53 files (PINNED, 2026-12-26), so an edit to any one of them gives every extractor a new version. The files that differ most between the worktrees are
  `render_playbook.py` (10 variants), `gov_tag.py` (7) and `positional.py` (5). (PINNED, 2026-12-26)
- Three stored versions were compared blob by blob, tag, kind, lines and text: 274,903 pairs identical, 0 different. The
  identical pairs held 2,182,322 rows. (PINNED, 2026-12-26)
- What this does not show: that two versions never differ. Three versions were stored, all from one day.

## 2. The candidates, and the test each could lose

| Candidate | It loses if | Result |
|---|---|---|
| Automatic `--gc` alone | the live versions alone exceed the drive | LOST: 19 live versions at about 0.55 GB each (PINNED, 2026-12-26) |
| A cap on stored versions | a live worktree's rows leave and it parses again | LOST: each eviction costs that worktree a rebuild of about 145 s (PINNED, 2026-12-26) |
| A narrower import closure | an edit outside it changes an answer unseen | not tested: it changes the version rule, which the owner left out |
| Rows keyed by content | answers differ, the whole-view read is over twice as slow, or a further version costs over a tenth of today's | HELD |

## 3. The layout tested

- `blob_row(rows, tag, kind, line, end_line, text)`, `rows` a digest of the blob, the extractor and its rows.
- `blob_parsed(blob, extractor, version, rows)`: the freshness ledger, now also saying which rows a version is served.
- `path_row(named, path, blob, extractor, tag, kind, line)`, `named` a digest of the path, the blob, the extractor and the
  named rows. It is not the blob's digest, since an extractor's own function names the path and may change alone.
- `path_named(extractor, version, conf, path, blob, named)`: which named rows a version is served, in place of the
  `parsed` marker rows.
- Both ledgers are `WITHOUT ROWID`. A whole-view read starts from the reading worktree's versions in `path_named`.

It is a test layout, not the design: the spec may key or name it otherwise, and says why where it does.

## 4. The measurements

| Measure | Per-version layout | Shared layout |
|---|---|---|
| Three versions stored (PINNED, 2026-12-26) | 1685 MB | 504 MB |
| Size after one, two and three versions (PINNED, 2026-12-26) | not measured apart | 410, 446 and 478 MB, trees aside |
| Whole-view read, warm, nine reads (PINNED, 2026-12-26) | 2.75 to 3.41 s | 2.68 to 4.20 s |

All nine reads, three version sets over three trees, gave equal rows. With one row of the shared copy moved by one line,
the comparison reported a difference, so it can fail.

## 5. What dropping a version cost under the old layout

Deleting one version's rows from a private copy took 41 to 48 s (PINNED, 2026-12-26), and the freed pages were used again by the next version
stored: the file stayed at 1345 to 1347 MB over two rounds with no VACUUM. (PINNED, 2026-12-26) `read_live_versions` over
the 32 worktrees took 22 s. (PINNED, 2026-12-26)
