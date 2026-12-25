# Fix record — aLighterUnit: two findings of the second diff review, in one pass

**Serves:** journal TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-4

## The brief

### Goal

One fix pass repairs H1 and M3 of the second closing diff review, dated 2026-12-24. The session that ran the review commits its report,
so this record states each item in full. The review found no blocker, so by the method's M4 the two take a fix pass and no spec. The
pass is committed under TOOL-aLighterUnit-4, and it also repairs what unit 2 built.

### Items

1. **H1, a builder's own words can retire a unit that closes a finding.** An untyped builder may return `committed: false` with a `why`
   that opens `WONTDO:`, and the main loop then sets the unit to WONTDO and goes on. The verbs guide says elsewhere that a promoted
   finding is never RETIRED. The route is therefore closed to three kinds of unit: one promoted from a review finding, one added for a
   closing-review BLOCKER, and one reopened for a fix pass. Say so in the three texts that carry the route:
   - `tools/unattended/VERBS.template.md`, the bullet on a child whose `why` opens `WONTDO:`. For those units the return is any other
     `committed:false`, which stops the loop, and the spec keeps its status;
   - `tools/roles/SKILL.template.md`, step 6 of `Hosted build`. For those units the main loop stops and brings the `why` to the owner;
   - `tools/workflows/instructions.toml`, the unit `close-untyped`. The builder of such a unit does not open its `why` with `WONTDO:`; it
     returns `committed:false` with the plain reason. A builder that cannot tell which kind its unit is gives the plain reason too.
2. **M3, a deferred unit still stops an attended build, or is handed out.** `tools/workflows/unattended-build.template.js` reads `deferred`
   only where it decides which units are held. The attended grading loop and both roster renders never read it. With unit 1 done, unit 2
   deferred and unit 3 with no spec, attended mode throws on unit 2 when it grades FORKED or THIN, and hands it out when it is READY.
   - Leave the `deferred` ids out of `buildUnits`, as `skippedDone` is left out, before the attended loop and both roster renders.
     Return them as `setAside` on every exit. Keep them in `allUnits` for the placement check.
   - In the return over an empty roster, make the log line, the note, the `chainRecord` stop clause and the comment about `later` depend
     on `setAside` and `later`. Say that every unit is terminal only when both are empty. Otherwise name the units set aside and the
     units held.
   - Name `setAside` where the header comment and `tools/workflows/README.md` list what the harness returns.
3. **The rows that hold both.** In `tools/workflows/unattended-build.test.sh`:
   - beside the `LU4 M3` row, one row for each of the three texts, wanting the exclusion beside the `WONTDO:` opening;
   - in the `LU2` group, attended, unit 2 deferred at FORKED, at THIN and at READY. Each wants no throw and a roster of unit 3 alone;
   - one more `LU2` row with every other unit done, wanting a note that names the deferred unit.
   Raise the suite's assertion floor and its line row to match. Each new row is seen red on its staged break, in a scratch copy, by
   running that row's own block and never the whole suite.

Items M1, M2, M4 to M6, L1 and L2 of that review are not in this pass. They follow the push.

### Constraints

The builder edits no spec. Where a repair departs from the specs of units 1 to 4, it writes a deviation record, and the spec writer
folds it after the pass. Text files near a size limit take a clause, not a paragraph. Every generated copy is rendered from its source.
Not to touch: `tools/workflows/tier2-review.js`, `tools/roles/handoff.py`, `tools/hooks/`, `tools/unattended/unattended.sh`,
`tools/unattended/check-unattended.sh`, any kit version and any other build's folder.

### Acceptance

Each item reads as stated in its source and its render, each new row is green on the tree and was red on its break, and the quick checks
pass. No whole suite is started: the owner has not typed the opt-in.

### Assumptions

None is open. The review left the driver's own refusal of such a retirement as an option, and this pass does not build it: the driver
belongs to another session.
