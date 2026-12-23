# TOOL-aLighterUnit-2 — acceptance ledger

**Serves:** log TOOL-aLighterUnit-2
**Caused-by:** TOOL-aLighterUnit-2

No merge bar, self-test suite or gate leg ran in the pass. Every observation is the builder's, on 2026-12-23, node a, over
this tree at base `c78ab45c87` with the pass's edits and renders in place. For AC1 to AC5 the new `LU2` group of the suite
and the five changed fixtures were cut out and run alone against `tools/workflows/unattended-build.js` under the suite's
stub agent: 37 of 37 `LU2` assertions held, and 37 of 37 of the older ones (PINNED 2026-12-23).

**Evidences:** TOOL-aLighterUnit-2
- AC1 — `deriveLaterUnits` — one writer, for the unit of order 1; `later` names the other two and what each waits for.
- AC2 — `inFlight` — with the first in flight the second gets a writer and the third is held; with the first DONE and the
  second in flight the third gets one. The units with a spec that are not DONE stand in `roster`.
- AC3 — `parents` — the third is ordered beside an unstarted second. Seven bad arguments throw before any agent.
- AC4 — `nextAction` — it names `inFlight` where `later` holds a unit, and is the sentence of the base where every unit has
  a spec.
- AC5 — `skippedTerminal` — an unattended DONE unit stands there and not in `roster`, on both returns that hand one out.
- AC6 — `memory/guides/BUILD-METHOD.md` — the first grep answered 1 and the second printed nothing. The file is 31565
  bytes, 31606 at base (PINNED 2026-12-23). The verbs guide and the build Skill each name `inFlight`.

Seen red: 31 of the 37 on the base render, 15 with the filter returning no held unit, 9 with the DONE filter read in
attended mode alone. The five that no such break reaches went red on breaks of their own: the parents list ignored, the closing
sentence added to every hand-out, the units in flight left out of the roster, the placement check blind to the held units, and
the short return taken over a promoted unit.

What this does not check: the legs section 7 names, the suite as a whole, and a real call of the harness.
