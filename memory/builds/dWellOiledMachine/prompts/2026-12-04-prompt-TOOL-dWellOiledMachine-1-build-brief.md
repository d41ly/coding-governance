**Serves:** journal TOOL-dWellOiledMachine-1
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: dWellOiledMachine's build run — each roster unit built from its spec

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Build the one unit your handoff names from its spec, as the build run of dWellOiledMachine, the Runtime build of
the dClosedLoop chain. The run builds every carried roster unit and defers none again, so that ask
TOOL-dWellOiledMachine-62 closes and the build's 63 owned gaps close with it.

### Items

1. Build exactly what the unit's spec states: its scope, its files touched, its design and its acceptance criteria.
2. Observe each acceptance criterion with the command the spec names, and record the observation.
3. To diverge from the spec, hand the divergence back; never build a different design than the spec states.

### Acceptance

Every acceptance criterion of the unit's spec observed with its own command, and the pass committed with the unit
id in its subject and a `Pass: <unit-id>` trailer.

### Gates

The unit spec's own gates section; no merge bar and no self-test suite in a pass. The bar runs once, at the close.
The unattended kit's own self-test suites are WAIVED for this build's landing (the README's build-level rules, owner
2026-10-20): a criterion they would observe is amended citing that rule.

### Non-goals

No unit outside the handoff's one. No edit to the build README's goal. No write in another build's folder beyond an
ask row in its `BACKLOG.md` and the shared renders.

### Limitations

Writes stay in this build's folder and the paths the pass declared with `--dispatch --writes`. A fork found while
building is resolved by the build method's `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority` as the spec's own open questions were, or handed back. Every commit ends
with the charter's `Co-Authored-By:` trailer.

### Reuse

The unit spec's reuse section names the seam it extends; the reuse-scout records
`memory/builds/dWellOiledMachine/build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md` to `-d.md` map
each unit to the code it touches.
