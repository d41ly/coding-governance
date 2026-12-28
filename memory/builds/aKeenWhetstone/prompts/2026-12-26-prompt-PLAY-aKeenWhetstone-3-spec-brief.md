# Spec brief — PLAY-aKeenWhetstone-3: the trial run and the comparison the owner decides from

**Serves:** research PLAY-aKeenWhetstone-3
**Caused-by:** PLAY-aKeenWhetstone-3

Tier 2. Order 3, consumes from units 1 and 2. The main loop runs the instruments and starts the three arms, because
an arm is an agent and a judge run is long; it leaves the raw outputs in the build folder. The builder of this unit
reads those outputs and writes the comparison.

## What the unit makes

Under `memory/builds/aKeenWhetstone/build/`, named `2026-12-26-build-PLAY-aKeenWhetstone-3-<n>-<name>`:

1. `replay.json`, `trial-T.json`, `trial-W.json`, `trial-M.json` — raw instrument output, unedited, plus each arm's
   patches as one `.patch` file per arm, so a verdict can be re-run.
2. `comparison.md` — what the owner reads.

## The comparison, in this order

1. The answer in at most ten lines: the recommended plan, why, what it costs, what it does not do.
2. One table scoring all five plans on every measure of unit 2's design, each figure naming its raw file.
3. Which losing conditions each plan met, applied as written. A condition is never moved after the results are in;
   where one proves badly drawn, that is said beside the verdict it gave.
4. What the live trial found in real code: each proven improvement with its file, class, before and after, and each
   rejected one with why. None is landed; each proven one is listed so the owner can ask for it.
5. How the owner's two questions come out: how the process runs beside gov's standard purpose and the dClosedLoop
   chain, and what makes it fast and efficient. Each answer rests on figures from this record.
6. The recommended plan as a build sequence: small steps, each useful alone, the first one buildable before the
   Maintain and Review builds of the chain land, each step's own stop rule.
7. The decisions only the owner can make, each with the default the run would take.
8. What the trial does not show.

## Limits

No figure without a raw file behind it. No product code. The recommendation is the run's; the choice is the owner's.
