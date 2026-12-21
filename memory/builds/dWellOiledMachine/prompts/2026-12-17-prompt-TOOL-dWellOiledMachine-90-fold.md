**Serves:** research TOOL-dWellOiledMachine-90
**Caused-by:** TOOL-dWellOiledMachine-90

# Brief: unit 90's first pass folded — three deviation records into spec 90 rev-10, ahead of its second pass

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

FOLD: unit 90's first pass (`cd9a7e690`) wrote three deviation records, and this revision folds them into spec 90 ahead
of the unit's second pass:
`memory/builds/dWellOiledMachine/build/2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-904.md`,
`memory/builds/dWellOiledMachine/build/2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-905.md` and
`memory/builds/dWellOiledMachine/build/2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-906.md`.
Deviation 904 names five paths that Files touched did not list. Deviation 905 names seven items whose premise HEAD no
longer holds (its title says six, but it lists S6, S21, S34, S48, S51, S53 and S54). Deviation 906 names the eleven
items the first pass left unbuilt: S9, S18, S19, S31, S32, S37, S40, S43, S46, S47 and S50. Unit 90's fix-pass loop
is not terminal, so a second pass of unit 90 builds those eleven. Spec 90 stays INPROGRESS until that pass closes it.

### Items

1. Deviation 904: add `tools/gate-legs.json`, `tools/runtime/witnesses.toml`,
   `tools/runtime/stall-recorder.fragment.json`, `tools/runtime/returns-block.js` and
   `memory/guides/SESSION-KICKOFF.md` to Files touched, each with the item that needs it, as the record gives.
2. Deviation 905: mark S6, S21, S34, S48, S51, S53 and S54 withdrawn, leaving their text in place. Each Mark line
   states the HEAD fact the record gives as the reason, and, for S48 and S54, names TOOL-dWellOiledMachine-94 S17 and
   S20, which re-specify them. Narrow or mark each acceptance criterion that observes only a withdrawn item.
3. Mark every item the first pass built (S16, S17, S23, S24, S25, S28, S29, S35, S38, S41, S45, S49, S52 and S55) and
   every item it found already at HEAD (S3, S4, S5, S10, S14, S20, S22, S39 and S44) as `built in cd9a7e690`, as the
   acceptance ledger `memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-90-acceptance-ledger.md`
   records them.
4. Deviation 906: the eleven open items keep their design. Re-check each against the tree at `cd9a7e690` and, where
   the tree no longer matches the text, state the tree's form, so that the second pass builds what is there.
5. Repair the two lines rev-9 left stale: §1's count of 55 findings, and §5's observability line that names S2.
6. Take a rev bump to rev-10, dated 2026-12-17, keeping the status word INPROGRESS, with a §9 line citing this fold
   record and the three deviation records.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on spec 90.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on spec 90.
- Every one of the eleven open items still carries its own acceptance criterion.

### Gates

The spec-token checker and hygiene check 12 over spec 90. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than spec 90.
- No new item, and no change to a built item's design.

### Limitations

Write only spec 90.

### Reuse

Spec 90 rev-9's Mark-line grammar for a withdrawn item; the acceptance ledger for what was built.
