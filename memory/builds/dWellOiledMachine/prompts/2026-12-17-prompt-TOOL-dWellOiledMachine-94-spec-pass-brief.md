**Serves:** journal TOOL-dWellOiledMachine-94
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: wave 5c of the amendment tree's spec passes — unit 94 carries its edits of CLOSED specs 33, 72, 83 and 90 as supersessions, and the criteria waves 5a and 5b left stale are settled

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Wave 5b (the commit before this brief's) applied unit 97's edits to spec 94 and turned specs 96 and 97's edits of
CLOSED specs into supersessions. Its writer named what is still left. Spec 94 is itself an amending unit: its items
edit specs 33, 72, 83 and 90 ("Spec 90 takes a rev bump whose AC6 …", S15, S16, S18, S19, S21, S26, S36 and others),
and all four are CLOSED (33 at rev-10, 72 at rev-3, 83 at rev-5, 90 at rev-10). This run's rule is the supersession:
the correction is carried in the amending unit's own spec, never written into the frozen spec (P19), and where it
corrects code the CLOSED unit already built, the amending unit's spec carries that code in its own Files touched.
Spec 94's own criteria that grep those specs for amended text (AC2, AC15, AC17, AC19 and others), and 97 AC5, AC10
and AC11, which depend on those edits, cannot hold as written. 94 AC29's claim-push call site is not found at HEAD.
Separately, waves 5a and 5b changed fixture outputs and supersession targets, and left these criteria stale: 107 AC2
and 115 AC14 expect `unamended [91 92 93 94]` where the re-copied fixture now prints `unamended [94]`; 108 AC10
expects the walk spelled in spec 90; 108 AC2 and AC5 read spec 93, and 108 AC9 reads spec 90, for amendments that
cannot land; 105 AC3 expects subjects naming unit 97 on specs 91 to 93.

### Items

1. Spec 94: rewrite every item that edits spec 33, 72, 83 or 90 as a supersession in spec 94. State what the
   frozen spec would have said and that it is recorded here because that spec is CLOSED. Read the code each
   correction concerns: where built code is affected, name the file and line and carry the change in spec 94's
   Files touched and criteria; where only spec text is affected, the criterion reads spec 94 instead.
2. Spec 94's criteria, and 97 AC5, AC10 and AC11, follow item 1: every criterion that greps a CLOSED spec for
   amended text reads the superseding spec instead, or observes the built code, with the M3 record where the spec
   format puts resolved forks.
3. 94 AC29: find the claim-push call site at HEAD by reading the code it names. Re-point the criterion at where it
   lives, or record by M3 why the criterion changes.
4. The stale criteria named in the goal (107 AC2, 115 AC14, 108 AC2, AC5, AC9 and AC10, 105 AC3): settle each by
   M3, one decision per criterion, so that each answers as its spec expects at the new head or at its unit's pass.
   Never leave a criterion that can only read red.
5. Give each spec you edit one rev bump, with one §9 line naming wave 5c and the items applied. Leave every status
   word as it is.

### Acceptance

- No criterion in specs 94, 97, 105, 107, 108 and 115 expects an amendment landed in a CLOSED spec (33, 72, 83, 90,
  91, 93, 95) or in WONTDO spec 92.
- Every fixture these specs run prints the counts its spec names, run from the repository root.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on every spec you edited.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on every spec you edited.

### Gates

The spec-token checker and hygiene check 12 over every spec you edited. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec, nor to WONTDO spec 92 (P19).
- No change to the predicate in spec 98.
- No edit to `tools/`: the code corrections are specified here and built by unit 94.

### Limitations

Write only specs 94, 97, 105, 107, 108 and 115. Do not commit: the main loop commits the wave with its records.

### Reuse

Waves 5a and 5b's F-entries in specs 96, 97, 103 and 106 show the supersession form this run uses.
