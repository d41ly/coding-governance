**Serves:** log TOOL-dUnclaimedCitation-2
**Caused-by:** TOOL-dUnclaimedCitation-2

# Acceptance ledger — TOOL-dUnclaimedCitation-2, the `claims` column is denied off the `log` row, every walk note is advisory, and the AC6 arms stand on breaks that reach them

Node `d`, 2026-12-03. The pass started from `805eef636`, which is BASE `0db9b58a` plus this build's
records only: `git diff --stat 0db9b58a HEAD -- tools/` printed nothing, so every BASE reading below
was taken on BASE's code. Each probe is the body §4 of the spec gives, or of TOOL-dUnclaimedCitation-1
§4 for P1 and P2, run from the repository root with a scratch copy of that body, first on the untouched
tree and then on the working tree holding the unit's whole change, before its commit. No merge bar, no
self-test suite and no gate leg but the naming lexicon ran in this pass, so every arm of §7 stays owed.

**Evidences:** TOOL-dUnclaimedCitation-2

- AC1 — `row spec:` — the spec's `python -c` printed a first list of one red opening `row spec: the
  column`, naming `CLAIMS_KINDS` and no red for the `log` row, a second list `[]` and a third `[]`. On
  the untouched tree it printed `[]`, `['memory/builds/*/spec/*.md']` and `[]`. The plant
  `claims-on-spec` was added before the `check_row` change: `record_kinds.py --fixture --plant
  claims-on-spec` exited 0 with no red on BASE's `check_row`, and exited 1 with the one `row spec` red
  at the head; `--plant claims-unknown` still reds `row log` naming `'all'`. OWED: the plant read red
  through `record_kinds.py --selftest`, a slow suite that runs only on the owner's `slow suites:` opt-in.
- AC2 — `foreign False` — probe P1 at the head, each break of §4 applied by replacing
  `record_kinds.read_own_slug_homes` (B1) or `corpus_ids.read_claim_homes` (B2 to B5) in the probe's own
  process, read: B1 `no-column foreign False`, B2 `no-registry foreign False`, B3 `no-registry note
  True`, B4 `unreadable foreign False`, B5 `unreadable note False`; with no break every line read as at
  the head. These are probe readings of the path, not of the `arm(...)` literals. OWED: the five AC6
  arms of `corpus_ids.py --selftest`, each seen red under its staged break, at the close.
- AC3 — `rc 1 printed 2 keyed 0 keys 1` — probe P4 printed exactly that with the change. On the
  untouched tree it printed `rc 1 printed 2 keyed 2 keys 3`. OWED: the new `--offenders` arm of the
  corpus-ids self-test seen red at BASE, at the close.
- AC4 — `memory/HYGIENE.md` — probe P6 counted 2 in `tools/memory-tree/HYGIENE.template.md` and 2 in
  `memory/HYGIENE.md`, the same two edits in each; at BASE each counted 0.
- AC5 — `check_column_docs` — probe P5 printed `head []` and a `base` line of two reds, one opening
  `record_kinds.py docstring:` and one opening `README.md:`, each naming `claims`. OWED: the column
  parity arm of `record_kinds.py --selftest`, a slow suite, on the owner's opt-in.
- AC6 — `files 21 foreign 318 claimed 0` — probe P2 over the real tree printed exactly that with the
  change, and `python tools/memory-tree/corpus_ids.py --check | grep -c 'is claimed by'` printed 0; the
  `--check` run exited 0 and printed only the check 15 advisory and the id-harvest leg-rows advisory.

The seen-red lines below were observed by the main loop at the close by direct check. The plant arm
was observed through the `record_kinds.py --fixture --plant claims-on-spec` CLI in a detached scratch
worktree of `5a6d5e028`, with `CLAIMS_KINDS` widened to admit `spec` and then restored. The parity arm
was observed through probe P5 with `805eef636`'s texts. Neither suite ran. `record_kinds.py
--selftest` runs only under the `slow suites:` opt-in, and so does the held `corpus-ids selftest`
(ceiling 2690s, DERIVED from `tools/gate-legs.json`). So the plant and parity `arm(...)` literals, the five AC6 arms on breaks B1 to B5 and
the `--offenders` arm all stay owed to that run. As §7 requires, no probe reading is filed as a
`corpus-ids selftest` seen-red.

- seen-red — `record-kinds` — red `5a6d5e028` — green `5a6d5e028` — the plant `claims-on-spec`, by direct check: with `CLAIMS_KINDS = ("log", "spec")` staged, `--fixture --plant claims-on-spec` printed `record-kinds: green` and exited 0; restored, it printed the one `row spec` red and exited 1
- seen-red — `record-kinds` — red `805eef636` — green `5a6d5e028` — the column parity arm, by direct check: probe P5 read two reds naming `claims` on `805eef636`'s docstring and README, and `[]` at the head
