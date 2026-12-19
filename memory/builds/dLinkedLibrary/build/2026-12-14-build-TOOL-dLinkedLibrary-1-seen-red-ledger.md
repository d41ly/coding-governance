**Serves:** journal TOOL-dLinkedLibrary-1
**Caused-by:** TOOL-dLinkedLibrary-1

# TOOL-dLinkedLibrary-1 — seen-red ledger for the legs this build owes

Each line below is a leg this build owes a seen-red observation, per `tools/memory-tree/seen_red.py --build dLinkedLibrary`. The break is one site, applied in a scratch worktree, the leg's direct check run red, the site restored, and the same check run green. A held self-test suite is never run whole inside the run, so each such line names the arm it ran alone, and the suite itself is owed to VERIFYING.

Owed to VERIFYING and not observed here: `corpus-ids selftest`, `gotchas selftest`, `row-grammar selftest` and `marker contracts`, whose arms run only inside their whole suite; `code record`, whose check reads the committed record, so an uncommitted break is invisible to it; `record origin (stored origin against history)`, whose real-tree population is 0 records carrying an origin line, so it has nothing to grade. `run-gates canary` is owed only by the never-built arm of WONTDO unit TOOL-dLinkedLibrary-56, ask TOOL-dLinkedLibrary-111.

**Evidences:** TOOL-dLinkedLibrary-1
- seen-red — `loop definition fixtures` — red `fe6968f6f` — green `fe6968f6f` — the needs rule's declared-tag test disabled in `loop_lib.py`, so `adopt-need` and `needs-unresolved` fail the selftest
- seen-red — `build-index selftest` — red `fe6968f6f` — green `14ce5fa00` — `library_views --fixture` plants `holds-now`, `holds-now-empty`, `research-empty`, `orphan-view` and `views-off` FAIL at the head, the holds-now count line's `DERIVED` tail unexpected and a cp1252 child's dash unread; all pass at the fix
- seen-red — `codebase-map kit selftest` — red `1f7e6ad6b` — green `bfb0b7ed6` — the installed gate naming no `annotations.json`, so the gate-coverage arms red, and then its template one row short, so the byte-identity arm red (closing review round 2); each arm passes called directly at the fix, and the e2e README arm stays red on ask TOOL-dLinkedLibrary-110
- seen-red — `adopt instructions selftest` — red `1f7e6ad6b` — green `e6373e5db` — the `rule` plant crashing in `tag_index.load_extractors`, an extractor module run outside `sys.modules`; the plant holds at the fix
- seen-red — `annotations selftest` — red `f4d5ea235` — green `f4d5ea235` — `SPAN_VERDICTS` emptied in `annotations.py`, so the `span-unterminated` plant prints `unclosed` in place of its verdict
- seen-red — `annotations` — red `f4d5ea235` — green `f4d5ea235` — a `record_origin.py` docstring citing the untracked `memory/builds/dNew/`, which the resolve arm names
- seen-red — `retrofit progress selftest` — red `f4d5ea235` — green `f4d5ea235` — `read_period_start` answering the seed commit always, so `two-populations` reads its drain from the seed
- seen-red — `runlog selftest` — red `f4d5ea235` — green `f4d5ea235` — a same-build follow counted as cross-build in `follow_through.py`, the `same-build` plant's direct check (the suite awaits VERIFYING)
- seen-red — `govkit selftest` — red `f4d5ea235` — green `f4d5ea235` — `find_block`'s exact-match test, so a malformed-only pair returns None; `check_malformed_only_block` called alone (the suite awaits VERIFYING)
- seen-red — `drift-audit selftest` — red `f4d5ea235` — green `f4d5ea235` — Signal 2's note-head filter dropped, so a `refs=` on a note line counts; `test_note_refs_not_evidence` called after its signal-map prerequisite (the suite awaits VERIFYING)
- seen-red — `memory-hygiene self-test` — red `f4d5ea235` — green `f4d5ea235` — the origin field dropped from `run_find`'s row; the suite's `run_find_plant origin` line run alone (the suite awaits VERIFYING)
- seen-red — `micro-format gate selftest` — red `f4d5ea235` — green `f4d5ea235` — the gate's region definition guard disabled, so the lib-less stripped copy fails without naming the absent block; the suite's arm run alone (the suite awaits VERIFYING)
- seen-red — `python resolver (behaviour + inline parity + idiom ban)` — red `f4d5ea235` — green `f4d5ea235` — one byte added in drift's `scan_words_py` copy; the suite's parity predicate run alone over that row (the suite awaits VERIFYING)
- seen-red — `codebase-map coverage + freshness` — red `f4d5ea235` — green `f4d5ea235` — a `## Gaps` section planted in the agent-cap dossier, which `test_dossier_holds_no_prose` refuses
- seen-red — `record origin selftest` — red `f4d5ea235` — green `f4d5ea235` — `derive_origin` answering `written` always, so the `written-predates` plant's record passes the check
- seen-red — `adopt program selftest` — red `f4d5ea235` — green `f4d5ea235` — `derive_ratify_listing` dropping the split candidates, so the `split` plant lists 5 of its 7; the plant run alone (the suite awaits VERIFYING)
- seen-red — `annotations-read self-test` — red `f4d5ea235` — green `f4d5ea235` — `readCallPaths` skipping a pathless Grep, so the AC23 arm sees nothing pushed; the suite's setup and that arm run alone (the suite awaits VERIFYING)
- seen-red — `manifest-check self-test` — red `f4d5ea235` — green `f4d5ea235` — the `derive_retrofit_line` call moved after the `recent —` print, so a card written over a stub progress read orders the retrofit cell last; that arm's probe run alone (the suite awaits VERIFYING)
- seen-red — `playbook render wiring` — red `f4d5ea235` — green `f4d5ea235` — one principle line of the rendered charter region edited by hand, so the region no longer matches its render
