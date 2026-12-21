**Serves:** journal TOOL-dWellOiledMachine-97
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: wave 5b of the amendment tree's spec passes — units 96 and 97 carry their edits of CLOSED specs as supersessions, retire their edits of WONTDO spec 92, and land their edits of spec 94

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Wave 5a settled the ordering predicate in spec 98 (content attribution through the target's §9, and a loaded
launcher) and every ordering criterion in specs 98 to 126 whose built unit is 90, 91, 92 or 93. It left the bottom of
the amendment tree to this wave: specs 94, 96 and 97. Unit 96 edits CLOSED spec 93 (96 S3 and S4). Unit 97 edits
CLOSED specs 90 (through 94 S14), 91 and 93, the retired spec 92 (WONTDO, RUN.md's rescope entry of
2026-12-13T08:29:02Z), and spec 94, which is not built. This run's rule for a CLOSED target is the supersession: the
correction is carried in the amending unit's own spec, never written into the frozen spec (P19). When the correction
touches code the CLOSED unit already built, the amending unit's spec carries that code change in its own Files
touched, so its build lands it. Wave 5a's 103 F1 and 106 F1 name the code owed: `tools/memory-tree/design_lib.py:685`
for 96's spec-93 parse, `tools/runtime/stall-recorder.test.sh:330` for 97 S4 (spec 91), and
`tools/check-spec-tokens.py:951` and `:954` against `tools/memory-tree/design_lib.py:620` and `:623` for 97 S15
(spec 93). Read those specs' F-entries before you design.

### Items

1. Spec 96: rewrite S3 and S4, which edit spec 93, as a supersession in spec 96. State what spec 93 would have said,
   say it is recorded here because spec 93 is CLOSED at 4ab47571e, and carry the built-code correction 103 F1
   names in spec 96's Files touched and criteria, so unit 96's build lands it. Each criterion that greps spec 93 for
   the amended text reads spec 96 instead.
2. Spec 97: rewrite each item that edits spec 90, 91 or 93 the same way, with the built-code corrections 106 F1
   names in spec 97's Files touched and criteria. Retire each item and criterion that edits spec 92 as moot, citing
   RUN.md's rescope entry of 2026-12-13T08:29:02Z. Unit 97 then has code to build: state it as plainly as any code
   unit's spec does.
3. Spec 94: apply every edit unit 97 makes to it (97 S1 to S3, S7, S8, S10 to S13, S16, S18, S19 and any other item
   naming spec 94) exactly as 97's Scope and Design state them, in roster order where two land on one passage, with
   M3 folds recorded on the §9 line where HEAD has moved. Spec 94's §9 line names TOOL-dWellOiledMachine-97 in full,
   since the predicate in spec 98 finds the amendment by that name.
4. Specs 96 and 97 carry copies of the scratch-history fixtures of specs 104 and 107. Re-copy each byte for byte
   from its source at HEAD, and check with `diff` that the copy matches.
5. Specs 115 and 121 still name `<Fixture of spec 95>` (115 AC9, 121's §4 table); the fixture lives in spec 101.
   Point them there.
6. After items 1 to 5, check that 103 AC1 and 106 AC1, which grep 96 AC5 and 97 AC15, still answer as their specs
   expect. If either no longer does, correct that criterion in spec 103 or 106.
7. Give each spec you edit one rev bump, with one §9 line naming wave 5b and the units applied. Leave every status
   word as it is.

### Acceptance

- `grep -c "spec-TOOL-dWellOiledMachine-9[0-3].md"` over specs 96 and 97 counts only reads of a CLOSED spec's
  frozen text, never a criterion that expects an amendment landed in it.
- The two fixture copies in specs 96 and 97 `diff` clean against their sources in specs 104 and 107, and each, run
  from the repository root as its spec states, prints the counts its spec names.
- `check_amended_before_built 97 105 94`, loaded from spec 98, exits 0, and `check_amended_before_built 94 97 94`
  answers as 106 AC2 expects at the new head.
- `grep -c "Fixture of spec 95"` prints 0 over specs 115 and 121.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on every spec you edited.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on every spec you edited.

### Gates

The spec-token checker and hygiene check 12 over every spec you edited. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec (90, 91, 93, 95) nor to WONTDO spec 92 (P19).
- No change to the predicate in spec 98.
- No edit to `tools/`: the code corrections are specified here and built by units 96 and 97.

### Limitations

Write only specs 94, 96, 97, 103, 106, 115 and 121. Do not commit: the main loop commits the wave with its records.

### Reuse

Wave 5a's F-entries in specs 103 and 106 already name the built code owed; spec 98's §4 is the predicate's one home.
