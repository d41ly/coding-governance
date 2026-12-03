# Revision — aHoistedArms: TOOL-aHoistedArms-1 diverged at its builder

**Serves:** research TOOL-aHoistedArms-1
**Caused-by:** TOOL-aHoistedArms-1

## The prompt

> DIVERGENCE: spec memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md rev-3 cannot be built as written. Four checks failed, all found before the first write.

The first line of TOOL-aHoistedArms-1's builder's `why`, returned `diverged: true` at `d80ddc1d6`; the whole `why` is the Goal below. The owner's go for this build stands.

## The brief

### Goal
DIVERGENCE: spec memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md rev-3 cannot be built as written. Four checks failed, all found before the first write.

(1) S8's **Readers** by-value half and §4 "The suite edits". S8 says "NO VALUE READERS — ... no floor or count outside them reads their values". That is false. Each deleted arm increments the suite's `n`: the parity loop runs `n=$((n+1))` once per verb, which is 34 verbs plus `--overlaps` = 35 at HEAD; the usage probe has 1 liveness line plus 17 usage verbs = 18; the init-block arm has 2 `same` calls. `n` is read by FLOOR_ASSERTIONS=3406, FLOOR_SHARD_1=737 and FLOOR_SHARD_2=229 (tools/unattended/unattended.test.sh, near lines 20111, 20259 and 20302).
- The init-block arm (line 2327) and the parity loop (line 2520) are both in region one: the init arm in the block opened at line 992 and closed at the "region 1 continues" seam, the loop in the block opened at line 2438. The matrix probe (line 4615) is in the region-two block opened at line 3666.
- So the deletion lowers the executed count by 55 unsharded, 37 in shard 1 and 18 in shard 2. FLOOR_SHARD_1 is a counted pin ("RAISED 734 -> 737 ... counted"), so the deletion reds the suite at the close.
- §4 "The suite edits" must name each floor LOWERED with its count and its basis. The parity figure depends on the population, so it should be pinned (PINNED) in §4. The Readers line must name these floors as value readers of `n`.

(2) Files touched and §7. memory/project/spawn-idiom-sites.txt carries the row `tools/unattended/unattended.test.sh printf-subst 23`. The deleted liveness line `case " $(printf '%s ' $_rf_usage)"` is one printf-subst site, and that registry must match the scanner's counts exactly. So the same commit must move the row 23 -> 22. That path is not in Files touched, and §7 names only the loop-scan shell-hygiene leg, not the spawn-idiom leg.

(3) §4 "What the new leg owes", kit runner row. In tools/unattended/run-unattended-gates.sh, run_one reads `BUDGET_<label>` (lines 546-547) and fails when it is unset (lines 555-559: "A MISSING BUDGET IS ITSELF A FAILURE"). The row must also name a `BUDGET_driver_populations=<n>` declaration with its basis, beside BUDGET_brief_recorded, as well as the `run_one ... checks` line.

(4) §4 Output contradicts S4 and §5. §5 risks says a reformat of either suite assignment "is an exit 2 naming it". S4 says each population has a liveness refusal. But §4 lists only three probes: the parity block or verb lines, the usage probe without `attest`, and fewer than 8 keys. A missing or renamed `_rf_matrix=` line would therefore print 17 exit-1 misses, not an exit 2. §4 must either add a matrix-line refusal (and AC5 a fourth edit) or §5 must drop the claim.

Every other cited path, blob line, symbol and fixture checked out against the tree. Nothing was written and the tree is clean.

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
