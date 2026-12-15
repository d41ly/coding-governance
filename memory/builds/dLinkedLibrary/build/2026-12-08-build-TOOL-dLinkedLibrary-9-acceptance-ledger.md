# TOOL-dLinkedLibrary-9 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-9
**Caused-by:** TOOL-dLinkedLibrary-9

No merge bar, no self-test suite and no gate leg ran in this pass but the naming lexicon's `--suggest`.
The pass replayed the staged diff of run `wf_b74b1be7-3a5` over its product paths, then added what rev-6
names: the check leg's chunk `records`, both legs claimed in `memory/map/features/memory-tree-hygiene.md`,
their rows in `tools/govkit/subject-pins.tsv` and the selftest leg's row in
`tools/run-gates/selftest-budgets.txt`. Its probes ran on 2026-12-08 on node a from base
`ebc836b25ebc07303e7003061652676ec09ff13a`, each the criterion's own fixture command or an in-process call
of the function it names, the fixture repositories built under the system temp directory and removed after.
The origin check's plants ran under `python`; the `record find` and docs probes under `python3`, since
under the first they refuse at base, as the build brief records. Every line marked OWED is the main loop's
at the close, as are the legs of the spec's Gates section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-9
- AC1 — `written-predates` — `python record_origin.py --fixture --plant written-predates` printed one red line naming `memory/builds/dNew/build/2026-01-01-build-notes.md` with `stored written · derived not-written` and `decided by <sha8> (dOld)`, exit 1; `--plant written-same-build` exited 0 (DERIVED). The New arm's failing case was staged: with `tools/memory-tree/record_origin.py#derive_origin` patched in process to answer `written` always, `written-predates` exited 0, which the selftest reds (DERIVED). OWED: the `record origin selftest` arm seen RED and GREEN.
- AC2 — `reconstructed-unresolved` — `--plant reconstructed-ok` exited 0; `--plant reconstructed-unresolved` exited 1 naming `reconstructed@00000000 names no commit` (DERIVED). OWED: the arm.
- AC3 — `imported-memory` — `--plant imported-ok` exited 0; `--plant imported-memory` exited 1 naming `memory/DECISIONS.md is under the memory root` (DERIVED). OWED: the arm.
- AC4 — `reconstructed-but-written` — the plant exited 1 naming `stored reconstructed@<sha8> notes.md · derived written` (DERIVED). OWED: the arm.
- AC5 — `unarmed` — `--plant unarmed` printed `origin — unarmed: 0 of 1 records carry an origin line`, exit 0 (DERIVED). OWED: `python record_origin.py --check` over this repository, which the role hook refused once the pass declared it the `record origin (stored origin against history)` leg's argv; its first run, at the close, observes the repository half and measures the leg's ceiling row.
- AC6 — `--rank` — `python record_origin.py --rank reconstructed@abcdef12 notes.md imported:adr-1.md written` printed `written`, `imported:adr-1.md`, `reconstructed@abcdef12 notes.md`, exit 0; `--rank written bogus` exited 2 naming `'bogus'`; `--plant of` printed rank `2` beside the `reconstructed@` record and `unrecorded` rank `0` beside the other (DERIVED). The rank function is `tools/memory-tree/record_origin.py#derive_origin_rank`. OWED: the arm.
- AC7 — `unrecorded` — `python3 tools/memory-tree/record_find.py --fixture --plant origin` printed three `find` rows of six fields each, the fourth `reconstructed@0123abcd notes.md` for the `origin-a` record and `unrecorded` for `origin-b` and the deviation record (DERIVED). OWED: the `memory-hygiene self-test` arm's `run_find_plant origin` line seen RED on the origin field dropped from the row, and GREEN.
- AC8 — `origin <value>` — the same plant's two `show` calls each printed `origin reconstructed@0123abcd notes.md` and `origin unrecorded` as their first line, and it ended `record-find: fixture origin · exit 0` (DERIVED). OWED: the arm.
- AC9 — `adopt.md#what-origin-means-on-a-record` — `grep -n "unrecorded" help/record-origin.md` finds the section "How the check derives an origin", which names both legs and links that anchor; `python3 tools/govkit/docs_leg.py --fingerprints` printed `script:tools/memory-tree/record_origin.py` with the page `help/record-origin.md` (DERIVED). OWED: the `docs` leg.
- AC10 — `practice.derive` — `tools/gate-legs.json` read at the pass tip carries `record origin (stored origin against history)` with `enforces` `practice.derive`, chunk `records` and `reads.history`, and `record origin selftest` with `practice.gate` and chunk `selftests`; `python tools/run-gates/leg_factory.py --list` names both in `tools/memory-tree/kit.toml`; `python3 tools/run-gates/owed_rows.py --base ebc836b25` owed no row and deferred both legs' `tools/run-gates/ceiling-evidence.txt` rows to a measured run (DERIVED). OWED: `leg_factory.py --check`, `run-gates gov canary`, `govkit selftest` and `codebase-map gate coverage`, which read those rows.
