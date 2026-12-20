# TOOL-dSettledFork-1 — acceptance ledger

**Serves:** log TOOL-dSettledFork-1
**Made-by:** lease-dSettledFork
**Caused-by:** TOOL-dSettledFork-1

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-20, node d, from base `f65d57729d`. `FX` is
`python tools/loop/position.py --fixture --plant`. The new variants and the two new plants were written first
and run over the base engine and the base driver, which is the red reading quoted; the green one followed the
change. The two `New arm:` lines of the spec are owed a RED-first observation at the close: the arms of
`unattended.test.sh` marked `TOOL-dSettledFork-1 AC5`, `AC6` and `AC7`, with the exhaustion and fork-row arms
whose expected tail moved. `unattended.test.sh`, `runlog-writer.test.sh` and `gate-guard.test.sh` are owed whole.

**Evidences:** TOOL-dSettledFork-1
- AC1 — `parked-decisions` — over the base engine every variant but `answered` and `deferred-alone` printed `awaiting`, `picked` and `unanswered` among them; after, `picked` prints `act · none` with a next item, `unanswered` `act` with its tag, `withheld`, `overruled` and `unknown-class` each `act` with their own tag, `legacy-then-pick` `act · none`, and the line ends `held`.
- AC2 — `owner-decision` — base MISSED on `answer awaiting`; after, `act`, `interrupt — owner-decision · decision · item which-way · answer item.parked.2026-01-01t00-00-00z`, `held`.
- AC3 — `parked-kinds` — `hold-live · awaiting`, the five others `act`, `held` on the base and after.
- AC4 — `names-unit` — `act · … · next step.build TOOL-tPos-2`; `names-every-unit` `awaiting`, three tags, `next none`; `policy-build` `awaiting`, `next none`; `safety-build` `act`; `names-deferred` `act`, three tags, `next step.test TOOL-tPos-1`.
- AC5 — `park-tails` — the base driver refused `--pick` as an unknown flag and wrote a bare row; after, ` · pick go left` and ` · withheld safety` written once each, the repeat `already parked, unchanged`, and eight malformed calls exit 1 with no row and the bytes unchanged, `held`.
- AC6 — `park-policy` — `--pick` exits 1 naming `run.on-owner-question answers park-item`, a bare park writes ` · withheld policy`, `held`; the base driver wrote the bare row with no tail.
- AC7 — `print_pick_lines` — `--status` printed `parked 1 · noted 1` and `pick — which-way · go left · because`; the grep prints the definition, one call in `verb_status` and two in `verb_landed`; `--landed` over a scratch LANDING record of three rows, picked, withheld and untailed, printed the one `pick — which port · the lower one · two fit` line after `phase LANDED` under LANDER_MODE primary and in-place alike.
- AC8 — `derive_exhausted_tail` — cut out with `read_exhausted_row` by `sed -n`: `close-incomplete`, `land-green` and `descope` end ` · pick` and the ending, `park-for-owner` ends ` · withheld policy`, each row reads back its ending, and `ROW_RE`'s last group ends in the tail.
- AC9 — `withheld policy` — the grep prints both fork-row texts; of the park calls the second grep prints, those with neither flag are the missing-item refusal, the refusal helper, the bare park under `park-item`, the prefix of a recipe an arm matches, and one comment.
- AC10 — `--withheld` — the grep prints a line in each of the four files, the driver's `--park` header line among them; `gen_map.py --check` exited 0; no page says a newly parked decision stops the run.
- seen-red — `loop position fixtures` — red `720fb8920c` — green `720fb8920c` — in a scratch clone, `read_open_decisions` with its pick arm replaced by `if False:`; `position.py --fixture --plant parked-decisions` exited 1, MISSED on `picked` reading open, and exited 0 once restored
