# Brief — dPinnedCorpus: the recall floor arms over a pinned corpus, and the selftest's undeclared arms

**Serves:** research TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3
**Caused-by:** TOOL-dPinnedCorpus-1

## The prompt

> Open and carry one gov build for these open backlog asks, all on the memory-recall kit: TOOL-dEasedEffort-3 (BLOCKER) … TOOL-dGroundRules-100 (HIGH) … TOOL-dCalibratedLens-50 (HIGH) … Find the cause of the 0.75 baseline: the fixture question set against the records corpus, or the arm's own derived pin. Fix it at its cause, never by lowering the floor without a recorded owner decision. Done means: `test_recall_floor.py` exits 0 at your head, the three asks close by their accept lines, and the build lands per the charter.

## The brief

### Goal
`python tools/memory-recall/test_recall_floor.py` exits 0 because its single-pair arms grade `check-recall.py` over the records corpus as it stood at one pinned revision, not over the moving tree; and the memory-recall selftest declares every arm it runs, so its held job stops dying on `80 arms declared, 83 ran`.

### Items
1. `extract.py --rev` reads every blob of the revision through one batched `git cat-file --batch` process instead of one `git show` per file, with output byte-identical to the unbatched path (TOOL-dPinnedCorpus-1).
2. `test_recall_floor.py` extracts its base corpus with `--rev` at a pinned full sha, `57c61cf9a2…` (2026-12-16 on main), where h=10 R=12 and all 26 arms are green; the pin is a named constant with its reason (TOOL-dPinnedCorpus-2).
3. `selftest.py`'s `order` list gains `test_unborn_head_refuses`, `test_conf_change_frees_the_old_copy` and `test_query_without_playbook_kit_refuses`, and `SELFTEST_ARMS` moves 81 -> 83 with its provenance line (TOOL-dPinnedCorpus-3).

### Acceptance
1. An extraction at one revision is byte-identical batched and unbatched on all five output files, and the batched run spawns one git process for the blobs.
2. `test_recall_floor.py` exits 0, 26/26, at the head; at BASE e0f261ed it exits 1, 22/26.
3. A static count of `@check`-decorated functions in `selftest.py` equals `len(order)` equals `SELFTEST_ARMS`, 83; the suite run itself is owed to the owner's `slow suites:` opt-in.

### Gates
recall floor arms · recall floor · memory-recall kit selftest (held; owed without the owner's opt-in) · the full bar at the push boundary.

### Non-goals
No change to `RECALL_FLOOR` in `.memory-tree.conf`, to the arms' 0.81 pin or to any literal they assert. No change to `check-recall.py`, `bench.py`, `query.py`, the served path or `recall-fixture.json`. No leg guard edit in `tools/gate-legs.json`. No other build's records beyond the three ask rows.

### Limitations
The memory-recall selftest is a slow suite: only the owner's typed `slow suites:` starts it. Role work runs in role agents. A builder works in its own scratch clone when a sibling worktree refuses its writes.

### Reuse
The seam is `extract.py --rev`, the measurement path pinned to a sha, read through `id_grammar.corpus_files(repo, rev)`; the batched blob read shape exists in `tools/codebase-map/map_diff.py` and `tools/drift-audit/drift_report.py`. Prior records: TOOL-aWalkedCorpus-3 (the floor and its derived pin), TOOL-aTunedCompass-2 S7 (h and R re-derived with the literals), TOOL-dTotalRecall-21 and TOOL-dTotalRecall-43 (the arms the order list lacks). Recall terms: recall floor arms literal normalised pin derived corpus moves h R retirement headroom.

## Drawn from the session

> Question 8 (TOOL-aWrittenMethod-6) ranks 6th under bare records:fts5 at e0f261ed, so h=9; at 16191ff7 h=10 but the floor-alone and plumbing arms fail because the holds-now view carries the DECISIONS homes; at 3d6c1702, c9e179d5 and 57c61cf9 all 26 arms are green over a batched `--rev` extraction.
— agent, 2026-12-23 probes over `extract.py --rev` (`rev_extract.py`, `arms_at.py`, kept in this build's measurement record)

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: Open and carry one gov build for these open backlog asks … Done means: `test_recall_floor.py` exits 0 at your head, the three asks close by their accept lines, and the build lands per the charter. (the task the owner's starting session handed this session, 2026-12-23)
