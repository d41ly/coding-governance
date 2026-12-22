# TOOL-dWellOiledMachine-27 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-27
**Caused-by:** TOOL-dWellOiledMachine-27

No merge bar and no self-test suite ran in this pass. Each criterion was observed through the unit's own CLIs over
scratch fixtures, on node a (win32), with this pass's change applied.
The base was `49519c70`, on 2026-12-14. <!-- PINNED 2026-12-14 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S2: a mail message names a request ref by spelling `refs/gov/requests/<key>` anywhere in its commit message.
  The mail post writes no request-ref key, so that spelling is the one place a ref can be named. The first one
  found is the receipt's `proof`.
- S3: `check_intake_ratifies(receipt, repo)` returns None where the receipt ratifies, else the reason. This is
  the `check_` shape `check_cause_target` already uses. `ratifies` prints each reason on stderr, and a key with
  no record prints `intake — <key> · none` and exits 1, as `show` does.
- S3: `unattended.sh --request-check` prints `request — <key> · proven` on 0, because `check_request_proof`
  prints nothing then. It prints `not read: <why>` on 2, and refuses a clone that does not declare exactly one
  remote, as `--request-publish` does.
- S4: a request with no intake record at all is not refused on the intake's account. The fact reads receipts,
  and the placement fixtures, along with every request recorded before intake existed, carry none.
- S5: a `Caused-by` may name three native classes, `CAUSE_NATIVES`: `intake-key`, `act` and `session`. These are
  the three S5 names. Admitting every `[[native]]` row would let `made-by-stand-in`'s `owner` resolve as a cause.
  A resolving native cause is a root of the orphan walk.
- S5: only a claim that carries a `content-key:` line is graded. A claim with none, such as the slug claim
  `--new-build` writes, is graded through its build's README, whose writer now writes `caused-by:`.
- S5: `--placed-build`'s README writes `caused-by: <request key>` beside `--new-build`'s.
  `--new-build` writes the claim's `content-key`, else the session's id.
- S5: the shipped `root-until` is the date of this pass. <!-- PINNED 2026-12-14 -->

**Evidences:** TOOL-dWellOiledMachine-27
- AC1: `python intake.py fixture --case origins`, from the runtime kit's folder, printed four `ok` lines, the
  last `the message filed again exits 2 with no new receipt`, and `intake: PASS — 0 failed`.
  The check count was 4. <!-- DERIVED -->
- AC2: `python intake.py fixture --case proof` built a bare remote and planted two request refs under the
  gov-claim identity. A ref whose text `secret_scan.py request-text` rendered printed `ratifies · mailbox`
  through the real `unattended.sh --request-check`. A ref with its `proof` line planted wrong printed
  `does not ratify · mailbox` with `unproven: proof` on stderr. The case passed.
- AC3: `python intake.py fixture --case act-proposes` filed an act's `intake` with `proof=none`, and `ratifies`
  printed `does not ratify · mailbox` (exit 1). <!-- PINNED 2026-12-14 -->
  The real `placement.py check` over a `new` block printed `placement: refused — new · intake mailbox does not ratify` (exit 1). <!-- PINNED 2026-12-14 -->
  Over a `breakpoint` block it printed no intake refusal. Its own refusal was `names no build`, a fact
  `check_breakpoint` owns. The fixture plants no live build, so a breakpoint pass with every fact holding was
  not observed here.
- AC4: `python intake.py fixture --case drain` ran the memory-tree kit's `check_causes` over that kit's fixture
  tree, with the `build-readme` row carrying the shipped `root-until`. A README opened the day before passed
  with no cause. One opened on the date red with `names no caused-by`. One opened on the date naming a planted
  intake key passed.
  The day before was 2026-12-13 and the date was 2026-12-14. <!-- PINNED 2026-12-14 -->
- AC5: `python intake.py fixture --case intake-keys` read the `intake-key` row with
  `gen_build_index:PLACED_REQUEST_KEY` and `record_causes:--print-intake-keys`. `--print-intake-keys` printed
  the planted local key and the planted `refs/gov/requests/` key (exit 0) in one clone, and exited 3 in a clone
  holding neither. Over this repository it also exited 3 (no intake record here). <!-- PINNED 2026-12-14 -->
- AC6: `grep -n "origin=cadence" help/runtime.md` prints the prose line naming the three origins and which ratify,
  and the `origin=cadence` receipt line of the new section's text block.
- AC7: `python tools/playbook/edge_grammar.py --native-classes` printed
  `native intake-key gen_build_index:PLACED_REQUEST_KEY record_causes:--print-intake-keys dWellOiledMachine`
  (tab-separated) and nine rows in all, exit 0. <!-- PINNED 2026-12-14 -->
- The whole `python intake.py fixture` ran eleven cases in about 39 s and printed `intake: PASS — 0 failed`. <!-- PINNED 2026-12-14 -->
  The arm's bound is 300 s. <!-- PINNED 2026-12-14 -->
- S2: `position.write_mail_intakes` was probed over a scratch clone holding a `render_fixture_mail` intake commit
  that names `refs/gov/requests/0a1b2c3d4e5f`. It filed `origin=mailbox sender=s-other tag=z message=m-17
  proof=0a1b2c3d4e5f`, the body as the text, and printed nothing. A second call skipped the message. An
  unreadable commit printed one `intake not filed` line.
- The planted breaks were probed once each as a check of the fixture: `--plant no-origin` (origins),
  `--plant accept-forged` (proof) and `--plant drop-native-row` (intake-keys) each printed `intake: FAIL`.
  The arm's formal RED-first observation is still owed at the close.
- Fix pass: `tools/memory-tree/README.md`'s admitted-columns paragraph now names `root-until`, the date from which
  `record_causes.py` grades a kind's records. A `python -c` probe called `check_column_docs` on the module
  docstring and that README directly, and it returned no reds.
  Reds over the fixed README: 0. <!-- PINNED 2026-12-14 -->
  With the README's `root-until` un-backticked, it returned one red, naming `root-until` in `README.md`.
  Reds over the un-backticked README: 1. <!-- PINNED 2026-12-14 -->

Owed at the close:
- New arm `tools/runtime/selftest.py` (AC1, AC2, AC5): `test_intake` runs `origins`, `proof` and `intake-keys`
  under `no-origin`, `accept-forged` and `drop-native-row`. Each must be observed RED, then GREEN.
- The legs in §7: `govkit acceptance matrix`, `playbook render selftest`, `policy fixtures`, `memory hygiene`,
  `driver populations`, `scratch-guard self-test`, `tier2-review self-test`, `runtime selftest` and
  `runtime points registry`.
- `record_kinds.py --selftest`, whose column-parity arm the fix pass above turns green. A role pass runs no
  `--selftest`, so the run is the close's.
- `.claude/skills/unattended/SKILL.md` renders 11622 bytes CR-stripped against its row of 11495 in <!-- DERIVED -->
  `tools/template-size-limits.txt`. At the base it already rendered 11586, before this pass's 36-byte <!-- DERIVED -->
  `--request-check` line. A run's raise owes a `memory/DECISIONS.md` row, by that file's term 4, and that file is
  outside this pass's dispatch, so the row was not raised.
- Check 26 of `check-unattended.sh` wants `--request-check` on a non-comment line of `unattended.test.sh`. That
  suite is outside the dispatch and is waived for this build's landing. `--request-publish` has no line there either.
