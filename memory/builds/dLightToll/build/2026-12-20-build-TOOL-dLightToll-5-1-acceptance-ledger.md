# TOOL-dLightToll-5 — acceptance ledger

**Serves:** log TOOL-dLightToll-5
**Caused-by:** TOOL-dLightToll-5

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon's `--suggest`. Every
observation below is the builder's probe of this unit's own code on 2026-12-20, node d, from base
`43921b22`, over fixture F at `%TEMP%/dlt5`. The nine new arms, seven in `tools/check-spec-tokens.test.sh` and
two in `tools/unattended/unattended.test.sh`, did not run: their RED-first observation, their GREEN run and
each whole suite's run are owed at the close. The probes staged the same breaks on copies of the checker.

## Timings

The whole tree, wall time in seconds. "The base's" checker is `43921b22`'s, run from `tools/` beside the
same packet door, so the two differ in this unit alone; it and the new one ran in turn.

| Run | Readings |
|---|---|
| the base's checker, plain | 47.5 51.9 |
| the new checker, plain | 25.4 28.9 31.7 36.4 |
| the new checker, `SPEC_TOKENS_PACKETS_OF=dLightToll` | 6.1 11.8 |

**Evidences:** TOOL-dLightToll-5
- AC1 — `2 live chain run(s) · 2 packet(s) checked` — exit 1, the hits `tA met` then `tB met`; the base's checker, and a copy with a pool of one worker, printed `packet: tA alone`.
- AC2 — `SPEC_TOKENS_PACKETS_OF` — scoped to `tA`, exit 1, the line's tail as written, one hit, `runs` holding `tA` alone; scoped to `tOne`, exit 0 and no `runs` file. A copy without the scope test checked 2 packets and exited 1. An empty value checked both.
- AC3 — `STALE WAIVER` — scoped to `tOne` with the `tB` row committed, exit 0 and no such line; with `green.tB` and no scope, the line printed. A copy that leaves the unchecked slugs out of `seen_waived` printed it under the scope.
- AC4 — `--input-key` — after the run scoped to `tB` it printed nothing, exited 1 and `runs` held one line; after the one scoped to `tOne` it printed a 40-hex key and exited 0. A copy without the `packet` line printed a key and `runs` held two lines, as the base's does for both packets.
- AC5 — `run_spec_token_check` — `.git/scope` held `tA` twice; with the base's driver, `unset` twice.
- AC6 — `check_spec_token_hits` — `tA` 1 and 1, `tB` 1 and 1, `tOne` 0 and 0, over the unscoped output and the scoped one. Through the whole check with the real checker, `tB` red refused, `tOne` was admitted and then skipped on its key, and `tB` green printed the not-recorded line on each of two calls.
- AC7 — `cmp` — the base's stdout, from the archive and from `tools/`, and the new one's were the same 3688 bytes, exit 0. (PINNED, node d, 2026-12-20)
- AC8 — `0 packet(s) checked · only dLightToll's, by SPEC_TOKENS_PACKETS_OF` — the one line `diff` named against AC7's output, over 2 live runs. The table above holds the times.
- AC9 — `grep -c` — 1 in each copy of the verbs guide, and `cmp` found them identical.
- seen-red — `spec-tokens self-test` — red `7e4a6e2c26` — green `7e4a6e2c26` — the seven packet-scope arms, by direct check over copies of `tools/`: all passed clean; a pool of one worker failed the side-by-side arm, the scope test dropped failed five, the unchecked slugs kept out of `seen_waived` failed the waiver arm, and the `packet` line dropped failed the keying arm
- seen-red — `unattended driver selftest shard 3/8` — red `7e4a6e2c26` — green `7e4a6e2c26` — the two packet-scope arms, by direct check in a scratch repository with the driver sourced: both passed clean; the variable cut from either call failed the first, and a checker that ignores the scope failed the verdict pair
