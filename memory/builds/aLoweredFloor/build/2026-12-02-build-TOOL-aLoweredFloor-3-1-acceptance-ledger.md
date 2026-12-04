# TOOL-aLoweredFloor-3 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-3
**Caused-by:** TOOL-aLoweredFloor-3

No merge bar, no self-test suite, no pass leg and no runner ran in this pass, in the worktree or
in a fixture: a role pass may not launch the runner, so the fixture bars section 6 describes are
owed to the close. The criteria were observed on node a by a probe that cuts the key composition
out of the runner's source text and sources it, never the runner: the dirt walk, the row-reading
loop, `check_plain_guard`, `write_guard_slices`, `input_key`, `build_key_text`, `build_input_keys`
and the lineage block. It ran over a fixture repository made with `git init` under the user temp
directory, once over this tree's runner text and once over the text at `8736dcdf`, the commit this
pass started from. All 26 of its lines read PASS. The before and after reading of the eight legs
and the closing bar's reuse lines, S7's content, are the main loop's and are owed below.

**Evidences:** TOOL-aLoweredFloor-3
- AC1 — `KEY pa` — with the schema held at 4 in both texts, `pa`, whose script sits outside its
  guard, keyed differently under the two texts, and a leg guarding `ga/` and `fx/` keyed the same,
  as did the unguarded leg. A comment appended to `fx/a.sh` moved `pa`'s key and left `pb`'s, dirty
  and again once committed; under the base text `pa`'s key did not move. The bulk key and the
  per-leg key agreed for every leg, on the clean tree and the dirty one, a non-plain guard included.
  A file word carrying a glob byte gave its leg a dash and left every other key measured. OWED to
  the close: the `GATE ok    pa` and `GATE reuse pb` lines of a fixture bar.
- AC2 — `LIN` — the lineage block, over a ledger whose rows carry this run's keys, `full` 1, an
  ancestor head and another manifest blob in field 8, marked all eight legs for reuse; the base
  text's block marked none. With `pa`'s row hash changed, `pa`'s key moved and `pb`'s did not. OWED
  to the close: the four `GATE` lines and `reused` 2 of a fixture bar.
- AC3 — `grep -n '^REUSE_SCHEMA=' tools/run-gates/run-gates.sh` — it printed one line reading 5.
  No key computed under schema 4 equalled its schema 5 twin, and the block, given a ledger of keys
  the base text computed, marked nothing. OWED to the close: the fixture bar over a base-earned
  ledger.
- AC4 — `GATE FAIL` — OWED to the close: the row is observable only by fixture bars. Observed instead: the key move
  that makes `pa` execute after its script changes, under AC1, which is the term K4 stages. Arms
  K4, K5 and K6 are written and unrun.
- AC5 — `KEY ph` — the `history` leg's key moved with HEAD, the `clock` leg's with the day and the
  `base` leg's with the base, while `pb`'s key held in each case; the block after a commit left the
  history leg unmarked. OWED to the close: the fixture bar of arm K8.
- AC6 — `grep -n 'manifest_blob' tools/run-gates/README.md` — its two hits sit in the ledger's
  field list and the verdict-file table, none in the lineage paragraph.
  `grep -n 'argv' tools/run-gates/README.md` holds the key paragraph's line saying a guarded leg's
  key takes the files its argv names. `KIT_RUN_GATES_VERSION` reads 1.66; it read 1.65 at the
  commit this pass started from, TOOL-aLoweredFloor-6 having moved it from the spec's 1.64.
- AC7 — `tools/run-gates/profile_bar.py` — OWED to the close: each of the eight legs alone before
  and after, and the closing bar through that profiler with `GATE_REUSE_LINEAGE` exported. Read off the
  manifest: each of its 77 guarded rows names only plain file words, so none takes a dash.
- AC8 — `FLOOR_ASSERTIONS` — OWED to the owner's opted-in run: the evidence suite is a slow suite.
  The arms are written and `bash -n` clean, and the floor moved from 336 to 357, twenty-three new assertions
  less the two of the retired manifest-blob arm, counted by reading. The spec's 320 was the floor
  before TOOL-aLoweredFloor-6 raised it.
- gate — `lexicon naming predicates` — `python tools/lexicon/lexicon.py` exited 0 on `lexicon OK`.
  This unit mints no function.

What the arms do beyond the spec's table, for the close to read before it observes them:
- K6 runs six states, the unchanged tree and the five of K1 to K5, and compares each failing row
  cut before its tail, because the tail carries the leg's seconds.
- K8's base move also removes the earning records' headers. The lineage block compares the
  earning run's base with this run's before any key, so a moved `GATE_BASE` alone refuses every
  leg, `pb` included, and the arm's `pb` reuse could not hold.
- The fixture's remote is configured and answers nothing, so K8's remote leg executes because no
  remote is observed, not because none is configured.
- `check_lin_control` gains a two-argument form, a named sibling's reuse line in the lineage run.
  Its one-argument form reads `pa`'s key from a leg record, which a reused leg does not write and
  which moves by design in K4 and K7.

## 2026-12-04 — the owed suite arms, run by the main loop

The owner typed `slow suites: all` on 2026-12-04. The main loop ran the suites that this unit's
criteria name, on node a, at `4bcf07ff9`. No commit since then touches the runner or these suites:
the only tool file that moves after it is `tools/run-gates/run-gates.test.sh`.

- `run-gates evidence`: 426 assertions with one FAIL, `AC2 a leg inherited GATE_CAUSE, or the cause
  leg wrote no output`. The same FAIL prints at main `6dbd38193`, so it is not this unit's. Arms K1
  to K6 printed 15 `ok` lines and no FAIL.
- `run-gates gov canary`: FAIL over 81 assertions, on `map/features/gate-lint.md`'s claim of a
  `portability` leg. The same FAIL prints at main `6dbd38193`.
- `pre-push self-test`: `all cases ok`, its three lineage cases among them.

The wall of each run was not captured, so the suites' budget rows are not remeasured here.
