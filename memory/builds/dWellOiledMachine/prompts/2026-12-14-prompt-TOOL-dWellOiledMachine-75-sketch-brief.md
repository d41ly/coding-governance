**Serves:** journal TOOL-dWellOiledMachine-75
**Caused-by:** TOOL-dWellOiledMachine-75

# Brief: spec 75's corrected sketch carried by spec 75 itself, since spec 4 is CLOSED and frozen

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec 75's S2 asks spec 4 to take a rev bump at unit 75's pass, so that spec 4's §4 sketch line reads
`any error -> exit 1, a failed pack`. AC4 observes that line by a grep over spec 4. Spec 4 went CLOSED at
`7347fd686`, and a CLOSED spec is frozen (P19: built work is never rewritten in place), so neither can be built as
written. The main loop resolved this fork by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority: spec 75 carries the corrected sketch line itself and
supersedes spec 4's §4 sketch line, and spec 4 is not edited. Unit 75's pass `5aaf0ad8e` built S1 and S3. This
revision rewrites S2 and AC4 so that the unit's builder can observe AC4 and close the unit.

### Items

1. Rewrite S2 so that it states the corrected sketch line, `any error -> exit 1, a failed pack`, as carried by
   this spec. S2 also states that this line supersedes spec 4's §4 sketch line (`any error -> exit 2, the
   dispatcher refuses the prompt`), that spec 4 is CLOSED and not edited, and it cites P19 and this M3 decision.
   Keep the finding 60 citation.
2. Rewrite AC4 so that it observes the line by `grep -n "exit 1, a failed pack"` over spec 75, together with unit
   75's acceptance ledger naming spec 4 §4 and finding 60. AC4's `Red when:` names the case where spec 75 no longer
   carries the corrected line.
3. Drop spec 4's path from §4 Files touched, since this unit no longer writes it. Add `help/runtime.md`, which the
   pass `5aaf0ad8e` declared and wrote for the intake section's failed-pack text.
4. Bump the rev to rev-5 and the date to 2026-12-14, keep the status INPROGRESS, and record the revision in §9,
   citing this brief.

### Acceptance

`python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-75.md`
and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` each exit 0, and
`grep -n "exit 1, a failed pack"` over spec 75 prints S2's line.

### Gates

The spec-token checker and hygiene check 12 over spec 75. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to spec 4 or to any other spec.
- No change to S1 or S3, which the pass `5aaf0ad8e` built as written.

### Limitations

Write only spec 75, at `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-75.md`.

### Reuse

Spec 4's rev-8 revision of §8 F3 is the shape to follow: an item re-pointed in place, with the revision recorded in
§9 citing its brief.
