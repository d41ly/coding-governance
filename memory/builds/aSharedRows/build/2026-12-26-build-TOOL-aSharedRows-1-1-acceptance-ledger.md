# TOOL-aSharedRows-1 — acceptance ledger

**Serves:** journal TOOL-aSharedRows-1
**Made-by:** owner
**Caused-by:** TOOL-aSharedRows-1

No merge bar, no self-test suite and no gate leg ran in this pass. The plants were run one by one through
`gov_tag.py --fixture`. AC7 to AC10 ran in a clone of this branch under the scratch directory on node a, which held
its own index and was removed after the readings. The node's own index was not opened for writing by hand.

**Evidences:** TOOL-aSharedRows-1
- AC1 — `equal answers stored once, and each served its own` — `shared-rows` exits 0; step 1 prints `blob_row and path_row [11, 11] before the second build, [11, 11] after`. Red with the version added to the key: `[16, 11] after`, exit 1.
- AC2 — `step 2: 1 blobs gained rows, 1 of 3 .tags blobs differ; held` — the three dumps equal those of the worktrees' own builds from nothing. Red with the rows left out of `derive_row_key`: 0 blobs gained rows and a dump differs, exit 1.
- AC3 — `page and leaf resolve to [1, 0] for one and [0, 1] for two; held` — `blob_row` stays at its count and `path_row` gains one. Red with `m.named=p.named` taken out of `POINT_JOIN`, `[1, 1]` for both, and with `path_named` holding a key made without the names, exit 1 each.
- AC4 — `dead versions left with the build that added one` — `dead-on-build` exits 0; step 5 prints `collected: 28 rows of 3 versions` at 40d75ecdce, and printed 20 at 2d35755081, before the step stored a dead conf's rows, and `0 of 24 rows written again`, and the write lock was free at every live read. Red with the live read inside the write block, and with the collection before the write, `8 of 24 rows written again`, exit 1 each.
- AC5 — `tag-index — collected nothing: worktree` — steps 4, 6, 7 and 8 hold, and step 9, added at 40d75ecdce, names each of three mis-shaped registries. Red with the `TagError` uncaught, exit 2; with the stored pairs read last, step 6; with the build's own pairs left out, step 7; with the outside-kit refusal out of `read_live_versions`, step 8; exit 1 each.
- AC6 — `only replaced edits left, and nothing lost` — each of the nineteen plants of the criterion exits 0, and so do `charter-warm`, `extractor-removed`, `memory-records` and `git-env`. Red with `path_named` kept by `remove_released_rows`, `released-rows` step 1; and with the rows no ledger names kept, `two-versions` prints `--gc left 6 rows of its version`; exit 1 each.
- AC7 — `## 1. Goal` — `gov_record.py show TOOL-aSharedRows-1#section.goal` prints this spec's goal in the clone, and the grep over `record_find.py` prints nothing.
- AC8 — `where doc.build-method` — the pages in use went from 145,915 to 158,536, 8.6 percent, against a bound of 15 percent, and the SHA-256 of `index-s3.db` was the same before and after both builds (PINNED, 2026-12-26). A first version under the BASE took 186,646 pages (PINNED, 2026-12-26).
- AC9 — `answers compared 61076 · empty leaves 0 · differing 0` — the view's 742,321 rows, `leaf` and `refs` for all 30,452 defined tags, 8,194 lines of `check`, and three readings of `scan_records` are equal (PINNED, 2026-12-26). PARTLY OWED: `subtree` was read for every tag with a descendant, 9, and for 153 of those with none, not for all, since each reads the view whole; the rest follow from the equal view rows. The probe reds with one `path_row` line moved by one.
- AC10 — `VIEW_ROWS` — medians of five reads in alternation, each index holding two versions: 2.125 s under the BASE and 1.992 s under this unit, a ratio of 0.94 against a bound of 1.5 (PINNED, 2026-12-26). A view read filtered to few rows is slower than under the BASE: `read_rows` with a `LIKE` 0.48 s then 0.95 s, `read_defined` 0.66 s then 0.99 s (PINNED, 2026-12-26).
- AC11 — `path_named` — the first grep prints 3 and the second 1, and the third prints nothing.
- seen-red — `tags bundle selftest` — red `2d35755081` — green `2d35755081` — the `shared-rows` arm, in a scratch copy: the version added to the key, the rows left out of it, and `m.named=p.named` taken out of `POINT_JOIN`, each red alone
- seen-red — `tags bundle selftest` — red `2d35755081` — green `2d35755081` — the `dead-on-build` arm, in a scratch copy: the collection inside the write block, before the write, the `TagError` uncaught, the stored pairs read last, the build's own pairs not live, and no outside-kit refusal, each red alone
- seen-red — `tags bundle selftest` — red `40d75ecdce` — green `40d75ecdce` — the `shared-rows` arm after the review's round 1, in a scratch copy: `l.version=w.version` taken out of `BLOB_JOIN`, then out of `TEXT_JOIN`, each red alone at step 4
- seen-red — `tags bundle selftest` — red `40d75ecdce` — green `40d75ecdce` — the `dead-on-build` arm after the review's round 1, in a scratch copy: the registry's shape check removed, the build's own conf key not live, and the dead conf keys not cleared, each red alone
