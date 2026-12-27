# TOOL-aSkippedRung-2 — acceptance ledger

**Serves:** log TOOL-aSkippedRung-2
**Made-by:** owner
**Caused-by:** TOOL-aSkippedRung-2

No self-test suite and no full bar ran. `check-wiring self-test` and `govkit selftest` are owed. Every observation is of
2026-12-26 on node a, in scratch repositories outside this tree, by a scratch script that cuts the fixture and the two new
arms out of `tools/check-wiring.test.sh`.

- The main loop ran the arms over the check at 68a732ab90, 10 of 10 ok, and over the check of ac1974b5, where 7 failed. The
  three that passed there guard what did not move.
- End to end: `check-wiring.sh --check` in a fresh default install made from ff05716b37 printed `ok` on every packs line,
  `46 refusal rule(s) over 12 refusing pack(s)`. At ac1974b5 it printed 15 `UNWIRED  packs` lines there.

- The fix pass f3f23df5fd, 2026-12-27: the builder ran the real-pack arm 4 of 4 ok, its two loss cases failing over the check of
  ff05716b37, and the stub arms 17 of 17 ok. The main loop ran the finished check over gov, the default install and a clone of
  SDR at 8247878, `ok` on each, and saw `breaker-open` and `write-tool` named once their lines were gone.
- The pass legs over f3f23df5fd: 26 of 28 green. `build README slot contract` was red for a row the records commit adds.
  `playbook render wiring` is red at 444ea8d955 too, for a charter render this build does not touch.

**Evidences:** TOOL-aSkippedRung-2
- AC1 — `check-wiring.sh --check` — the three real packs read ok, every declared rule counted.
- AC2 — `check-wiring.sh --check` — the composing stub read ok in each of the four spellings.
- AC3 — `check-wiring.sh --check` — one line for the rule taken out, the same line with it quoted in a sibling, and one line a
  rule with no composed line.
- AC4 — `check-wiring.sh --check` — `stray-rule` named, and `held-past-hold` named once `inflight.py` no longer held it.
- AC5 — `grep -n -i 'compos' tools/check-wiring.sh help/runtime.md` — the comment, both costs and the page's sentence.
- seen-red — `check-wiring self-test` — red `f3f23df5fd` — green `f3f23df5fd` — the check of ac1974b5, then of ff05716b37, copied over the changed one
