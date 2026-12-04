**Serves:** log TOOL-dUnclaimedCitation-1
**Caused-by:** TOOL-dUnclaimedCitation-1

# Acceptance ledger — TOOL-dUnclaimedCitation-1, check 13 reads a foreign-slug anchor in a prompts record as a citation

Node `d`, 2026-12-03. The pass started from `fc19436e4`, which is BASE `d44a3aa46` plus this build's
records only: `git diff --stat d44a3aa46 fc19436e4 -- tools/` printed nothing, so every BASE reading
below was taken on BASE's code. Each probe is the body §4 of the spec gives, run from the repository
root with the scratch copy of that body, first on the untouched tree and then on the working tree
holding the unit's whole change, before its commit. No merge bar, no self-test suite and no gate leg
but the naming lexicon ran in this pass.

**Evidences:** TOOL-dUnclaimedCitation-1

- AC1 — `foreign False` — probe P1 against `tools/memory-tree/corpus_ids.py` printed its `rule`
  line as `foreign False genuine True slugless True orphan False note False`. On the untouched tree
  the same line read `foreign True`. OWED: the corpus-ids self-test's foreign arm seen red on BASE
  and green at the head, by the main loop at the close.
- AC2 — `genuine True` — probe P1's `rule` line read `genuine True` and `slugless True` both on
  the untouched tree and with the change. OWED: the genuine and slugless arms seen red on the staged
  break that drops every anchor in an own-slug home, at the close.
- AC3 — `files 21 foreign 318 claimed 0` — probe P2 over the real tree printed exactly that with
  the change, reading `walk`'s `def_builds`. On the untouched tree it printed
  `files 21 foreign 318 claimed 318`, so the population is not empty.
- AC4 — `python tools/memory-tree/corpus_ids.py --check | grep -c 'is claimed by'` — printed 0 at
  the head `70cd73525` and 78 at BASE `d44a3aa46`, the command of spec rev-3, run by the main loop. The
  `--check` run exited 0; its only other lines were the check 15 advisory and the id-harvest leg-rows
  advisory.
- AC5 — `defs same True cites same True orphans same True def_builds moved True` — probe P3
  printed exactly that, swapping the rows `record_kinds.read_record_kinds` returns, and every line of
  probe P1 read `orphan False`. OWED: the defined arm seen red on the staged break that moves the
  rule above `defs.setdefault`, at the close.
- AC6 — `no-column` — probe P1's `no-column`, `no-registry` and `unreadable` lines each read
  `foreign True`, and only the `unreadable` line read `note True`. P1 builds the registry at the
  path `record_kinds.derive_kit_rel()` names. OWED: the no-column, no-registry and unreadable arms
  seen red on the staged break that reads an absent `claims` as `own-slug`, at the close.
- AC7 — `['memory/builds/*/prompts/*.md']` — the spec's `python -c` printed a first list of one red,
  opening `row log: the column`, naming `'all'` and no red for `own-slug`, and a second list `['memory/builds/*/prompts/*.md']`. OWED: the record-kinds
  plant `claims-unknown` read red through `record_kinds.py --selftest`, a slow suite that runs only
  on the owner's `slow suites:` opt-in.
- AC8 — `grep -c "own-slug" tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md` — printed 1
  for each file, both at line 389, inside check 13's entry, and the paragraph is the same text in
  both files.

The seen-red lines below were observed by the main loop at the close, in detached scratch worktrees of
`70cd73525` and `ec543e4b9`, through probe P1 with each staged break applied and then restored. Each is a
probe reading of the path its arm guards, not an observation of the `arm(...)` literal: the held suites
did not run, since they run only on the owner's `slow suites:` opt-in, so every arm's own red stays owed
to that run. The no-registry and unreadable lines were added after the closing review's item 2 showed
the spec's declared AC6 break cannot reach those paths; each names the break that does.

- seen-red — `corpus-ids selftest` — red `d44a3aa46` — green `70cd73525` — the foreign arm: P1's `rule` line read `foreign True` at BASE and `foreign False` at the head
- seen-red — `corpus-ids selftest` — red `70cd73525` — green `70cd73525` — the genuine and slugless arms: dropping every anchor in an own-slug home read `genuine False slugless False`; restored, both read True
- seen-red — `corpus-ids selftest` — red `70cd73525` — green `70cd73525` — the defined arm: the rule moved to also gate `defs` read `orphan True`; restored, `orphan False`
- seen-red — `corpus-ids selftest` — red `70cd73525` — green `70cd73525` — the no-column arm: an absent `claims` read as `own-slug` read `foreign False` on the no-column line; restored, `foreign True`
- seen-red — `corpus-ids selftest` — red `70cd73525` — green `70cd73525` — the unreadable arm: the note dropped read `note False` on the unreadable line; restored, `note True`
- seen-red — `record-kinds` — red `d44a3aa46` — green `70cd73525` — the record-kinds plant `claims-unknown`: at BASE the spec's AC7 `python -c` read two "is no column" reds and no reader; at the head, one red naming `'all'`
- seen-red — `corpus-ids selftest` — red `ec543e4b9` — green `ec543e4b9` — the no-registry arm, probe P1 only: `read_claim_homes` returning the prompts glob on the no-row path read `foreign False` on the no-registry line; restored, `foreign True`
- seen-red — `corpus-ids selftest` — red `ec543e4b9` — green `ec543e4b9` — the unreadable arm, probe P1 only: the same glob returned on the parse-error path read `foreign False` on the unreadable line; restored, `foreign True`
- seen-red — `corpus-ids selftest` — red `ec543e4b9` — green `ec543e4b9` — the no-registry note arm, probe P1 only: a note returned on the no-row path read `note True` on the no-registry line; restored, `note False`
