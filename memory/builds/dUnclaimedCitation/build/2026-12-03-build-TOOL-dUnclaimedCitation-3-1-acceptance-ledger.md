**Serves:** log TOOL-dUnclaimedCitation-3
**Caused-by:** TOOL-dUnclaimedCitation-3

# Acceptance ledger — TOOL-dUnclaimedCitation-3, a corpus-ids arm reaches the `CLAIMS_KINDS` name test, and the class is recorded as the gotcha `filter-term-no-fixture-reaches`

Node `d`, 2026-12-04. The pass started from `96d807a5d`, which is the spec's base `3cacadbf` plus this
build's records only. Each probe is the body §4 of the spec gives, or of TOOL-dUnclaimedCitation-1 §4
for P2, run from the repository root with a scratch copy of that body, on the working tree holding the
unit's whole change before its commit. No merge bar, no self-test suite and no gate leg but the naming
lexicon ran in this pass, so the `New arm:` of §7 stays owed.

**Evidences:** TOOL-dUnclaimedCitation-3

- AC1 — `spec row PRESENT · log row ABSENT` — probe P1 printed exactly that before and after the change.
  Under the staged break, a copy of `tools/memory-tree/record_kinds.py` with the text
  `r.get("name") in CLAIMS_KINDS and ` removed, it printed `spec row ABSENT · log row ABSENT`, and once
  the copy was dropped it printed the head's line again. The break copy had to be imported BEFORE
  `corpus_ids`: that module puts its own directory first on `sys.path` at import, so a copy placed
  first on `sys.path` and imported after it is shadowed and the break reads `spec row PRESENT · log row
  ABSENT`, a probe that never staged its break. The arm's own code was read the same way: its block,
  cut from `cmd_selftest` by its two comment heads and run with the suite's helpers, printed `arm ok`
  with its label, and `arm FAIL` with `got: spec row ABSENT · log row ABSENT` under the break copy.
  These are probe readings, not a `corpus-ids selftest` run. OWED: the arm `check 13: claims on a row
  outside CLAIMS_KINDS gives no own-slug home, so a foreign-slug spec anchor still collides` seen red
  through `corpus_ids.py --selftest` under the staged break in a scratch worktree of the build head, at
  the close; that suite is held and runs only on the owner's `slow suites:` opt-in.
- AC2 — `filter-term-no-fixture-reaches (path)` — `gotchas.py --for-diff ec543e4b9..5a6d5e028 | grep -c`
  printed 1 with the record, and 0 with the record moved aside. `gotchas.py --check` exited 0,
  printing only the universal-gotchas budget warn and the check 19 advisory, both present before.
- AC3 — `filter-term-no-fixture-reaches.md` — the `grep -c` over the generated map printed 1, and
  `gen_map.py --check` exited 0. The generator also re-rendered the dossier's card, whose
  `gotcha-classes` count moved from 23 to 24.
- AC4 — `files 21 foreign 318 claimed 0` — probe P2 over the real tree printed exactly that with the
  change, `corpus_ids.py --check | grep -c 'is claimed by'` printed 0, and `git diff --stat 3cacadbf
  HEAD -- tools/memory-tree/record_kinds.py` printed nothing.
