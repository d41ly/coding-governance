# Revision — aHoistedArms: TOOL-aHoistedArms-1 diverged at its builder, second time

**Serves:** research TOOL-aHoistedArms-1
**Caused-by:** TOOL-aHoistedArms-1

## The prompt

> DIVERGENCE: two things the spec asks for cannot both hold, and one figure the spec calls measured cannot be measured inside a pass.

The first line of TOOL-aHoistedArms-1's builder's `why`, returned `diverged: true` at `24bb54d7f` on spec rev-4; the whole `why` is the Goal below. The owner's go for this build stands.

## The brief

### Goal
DIVERGENCE: two things the spec asks for cannot both hold, and one figure the spec calls measured cannot be measured inside a pass.

(1) §4 "What the new leg owes" vs AC8. The leg row in tools/gate-legs.json must have a `guard` listing the checker and its three inputs, and the kit row in tools/unattended/kit.toml is a `[[gate_leg]]` with `{kit}/` paths in the same form. AC8 then requires `grep -c 'check-driver-populations.sh'` to read 1 in both files. A guard that names the checker puts the file name on a second line in gate-legs.json (argv plus guard) and on a second line in kit.toml (argv plus guard). Built as §4 says, both counts read 2. The spec has to change one side: either AC8 counts the argv line only (for example `grep -c '"{prefix}/unattended/check-driver-populations.sh"$'`, or reads "at least 1"), or §4 names a guard that leaves the checker out.

(2) The selftest-budgets.txt row in §4 is "its first measured reading x1.5, floored at 60". A builder pass may run no `*.test.sh` suite, so no reading can be taken. §4 has to allow an ESTIMATE basis: the checker is run 12 times at about 1 s each, so 12 s x1.5, floored at 60, with the reading owed at the close. (Both figures DERIVED from the builder's own AC10 run at 24bb54d7f.)

(3) A smaller point in AC11. `grep -E '^FLOOR_(ASSERTIONS|SHARD_1|SHARD_2)='` also prints the shadowed `FLOOR_ASSERTIONS=675` line at about line 19702, which nobody lowers. The criterion should say that line is expected, or anchor on the effective pin.

Every other claim I probed holds against the tree at 24bb54d7f.

### Items
1. Unit 1, TOOL-aHoistedArms-1, Tier-2: one checker under `tools/unattended/` that reads the three populations as text from the driver, the suite and the kit's `.unattended.conf.example`, with no fixture, no driver run and no suite run. The populations are exactly the suite's three arms today: `unattended.test.sh` around the `has no row in the parity table` line (the verbs of `verbs_all` plus `--overlaps` against `PARITY_ROWS`), around `_rf_usage=` (the usage-table probe against `_rf_matrix`, with its `--attest` liveness line), and around `every conf key the driver reads is defaulted in its init block` (with its plausible-count liveness line). A prototype of the first population, about 3 s on node `a` (PINNED, 2026-11-17), ran the suite's own loop over `git show <rev>:<path>` of both files; it reds at `78cc7c112` (`--check-specs` has no row) and is green at `92a9228b2`.
2. The checker is a leg in `tools/gate-legs.json` with `pass_leg: true`, so `pass-legs.sh` runs it after a unit pass's commit, plus every row the new leg owes: its kit's `[[gate_leg]]` in `tools/unattended/kit.toml`, the codebase-map claim, the canary's guard, the arms floor, the lexicon. Each refusal names the population, the member and the file to edit.
3. One fact in one place: the suite's three text-comparison copies are deleted in unit 1, and the checker is their only reader. The suite keeps every behavioural arm: the parity rows still execute, and the matrix still drives each verb in `_rf_matrix`.
4. Unit 2, TOOL-aHoistedArms-2, Tier-1: `KEEPALIVE_INTERVAL=""` joins the driver's init block, where the `${KEEPALIVE_INTERVAL:-undeclared}` read in the wake path keeps its output unchanged.
5. Unit 3, TOOL-aHoistedArms-3, Tier-1: `run_hostile_verb` gains `record-round` and `wake` cases, and `_rf_matrix` names both, so the matrix drives each with the three hostile forms and grades it like its other verbs; any verb that refuses the one-line form for a reason of the value itself goes in `_rf_exempt` with that reason, measured, not typed.
6. Name each new file, function and flag through `python tools/lexicon/lexicon.py --suggest`.
7. Each spec states what its check does not check.

### Acceptance
- The new leg reds on each of three staged breaks: a verb's row dropped from `PARITY_ROWS`, a free-text verb dropped from `_rf_matrix`, a conf key's default dropped from the init block. It reds at `78cc7c112` on the parity population, and it is green at the build's tip, all in seconds on node `a`.
- The suite's matrix region (`--shard 2/8`) prints no FAIL line for `--record-round` or `--wake`, run once by the main loop on a frozen clone.
- The wake path prints the same cadence line before and after unit 2.

### Gates
The new leg, run directly. The unattended kit's legs that read the files touched. `check-arms` over the driver suite where its arms move. The merge bar once at the close, without the self-test suites.

### Non-goals
- Moving any behavioural arm out of the suite.
- TOOL-aTrimmedWait-15, -16 and -17, and every other red the suite prints.
- Any other suite's arms.
- A kit version bump by hand.
