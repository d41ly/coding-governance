# TOOL-dRedeemedHarness-6 — acceptance ledger

**Serves:** journal TOOL-dRedeemedHarness-6
**Caused-by:** TOOL-dRedeemedHarness-6

This pass ran no merge bar and no self-test suite. Each probe is a scratch script that takes the helper
definitions out of the changed suite and drives the shipped harnesses with them.

**Evidences:** TOOL-dRedeemedHarness-6
- AC1 — the changed `run_wf` over `unattended-build.js` — none of the three `label:` lines held ` #`, and the
  `scratch:`, `fan:`, `closes:`, `one dead writer`, `GH33` and `OC27` assertions of the probe all printed `ok`.
  The same script with the old pattern and the old unit harness printed 51 `FAIL` lines.
- AC2 — the changed `run_wf` over `unattended-unit.js` with an empty returns map, in each mode — `RESULT` opens
  with `{"identity":"tBFix · A-tBFix-1 · build",`. Over the file at HEAD it opens with `{"exit":`.
- AC3 — the same runner — the record prompt at two blockers and the zero-blocker one under `specTarget` `highs`
  each end their command at the count, before `` `Return` ``, and the synthesis prompt holds its new needle.
- AC4 — `--render` in a scratch layout — exit 2, `answered 'abc' for runtime.agents-in-flight`, and no harness
  written. With the old stub the slug-class refusal came first.
- AC5 — `adopt-unattended.sh` in two scratch layouts — the rendered Skill names `scripts/rt/run.py` and
  `scripts/rt/next.py` once each, and `--check` exits 0. Under `q r/` it exits 2, names the citation and writes no
  Skill. With `render_kit_cites` taken out the first count was 0, and with `check_kit_cites` taken out it wrote one.
- AC6 — the changed `DBR90_JS` over both templates — no line. With the record call wrapped, the two expected lines
  and no other. With all three wrapped, it named the commit, the record and the disposal.
- AC7 — `DBR90_JS` over a copy with `git commit` planted in `subjects-rest` — `subjects is re-run and names git write`.
  The check at HEAD printed nothing over that copy. The arm's own run in the suite is owed.
