# Brief — aHoistedArms: the driver suite's derived-population arms as a fast static bar leg

**Serves:** research TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 TOOL-aHoistedArms-3
**Caused-by:** TOOL-aHoistedArms-1

## The prompt

> Lift the driver suite's derived-population arms out of `tools/unattended/unattended.test.sh` into a fast static leg of the merge bar, so a verb added to the driver without its rows reds in seconds at the pass instead of hours at the close.

> Arms in scope, all text comparisons over the driver and the suite:
> - the parity arm's verb-coverage loop: every verb in `VERBS_SLUG`/`VERBS_INLINE` (via `verbs_all` in `tools/unattended/unattended.sh`) has a row in `PARITY_ROWS`, around the `has no row in the parity table` FAIL line;
> - the hostile-value matrix's usage-table probe (`_rf_matrix` vs the `#   unattended.sh --<verb> ... <text|id|...>` usage lines);
> - the init-block conf-key default check (`every conf key the driver reads is defaulted in its init block`).

> Go through `/session-kickoff` as a new build. The spec says whether the suite keeps its copies or delegates to the new checker (one fact in one place). The leg is declared in `tools/gate-legs.json`. Done looks like this: the new leg is seen red on a staged break for each population (a verb dropped from the parity rows, a free-text verb left out of the matrix, a conf key left undefaulted), and green on main. Today the second and third already red on main (asks TOOL-aTrimmedWait-14), so the spec decides whether they land repaired, pinned or deferred.

The task came from the session that started this one, on the owner's behalf; the passages are quoted whole.

## The brief

### Goal
A verb added to `tools/unattended/unattended.sh` without its parity row, a free-text verb left out of the hostile-value matrix, or a conf key the driver reads left undefaulted reds in seconds on a pass leg of the bar, and all three populations are green on main.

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

### Limitations
- The driver suite runs only from the main loop, never inside a pass, and only its matrix region, on a frozen clone.
- TOOL-aTrimmedWait-14 lives on branch `branch/speedups-9c2e63`, not on main, and no record here cites it by id.

### Reuse
- No seam fits: `reuse_lookup.py` returned only name-stem matches (`rows`, `check`). The logic carried is the three arm bodies in `tools/unattended/unattended.test.sh` and the prototype `parity_static.sh`.
- Prior records: TOOL-aSmoothedDispatch-10 (the `--record-round` matrix miss), TOOL-cBriefedPilot-35 and TOOL-cSettledDocket-5 (a leg over a derived population).
- Recall terms used: parity table verb row derived population arm static leg suite cost hostile-value matrix init block default.

## Drawn from the session

> usage pop: abort attest brief close dispatch handoff hold park preflight propose record-piece record-round record-set rescope resume review wake · MATRIX MISS record-round · MATRIX MISS wake · checked=52 undefaulted: KEEPALIVE_INTERVAL
— agent, the suite's two arm bodies run as text at `8eda4a5a0`

## Owner confirmation

Asked: Declare `spec-audit:` for build aHoistedArms (one Tier-2 unit: a fast static bar leg for the unattended driver suite's three derived-population arms; no open design fork)?
Answer: No (Recommended)

Asked: READY — aHoistedArms (Tier-2, one unit, base 8eda4a5a0). The plan: a fast static leg checks the three populations. The suite's three copies are deleted. KEEPALIVE_INTERVAL gets a default. --record-round and --wake are pinned in the checker until hostile-value cases exist. Nothing gets pushed. Say go and I'll start, or adjust a field.
Answer: Go, and repair the matrix
