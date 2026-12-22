**Serves:** journal TOOL-dWellOiledMachine-98
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: wave 4a of the amendment tree's spec passes — the spec-95 edits of units 98 to 101 and 108 become supersessions in their own specs

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The run applies the amendment tree's spec passes top-down before any of its builds (records commit f219dc3bc), and
waves 1 to 3 have landed (fe079c7c5, 26dbb147a, b1b9c4771). Wave 4 applies units 98 to 108 to their targets. One of
those targets, spec 95, is CLOSED at d2c7b8609, so P19 freezes it. Units 98, 99, 100 and 101, and part of 108, ask
for rev bumps of spec 95, and seven specs load the `check_amended_before_built` predicate from spec 95's path, where
it was never written. This run already decided the rule: a correction a unit owes a sibling spec that has since
CLOSED is carried in the unit's own spec as a supersession, never written into the frozen spec. Spec 98 already
holds the predicate's full text at column 0, so spec 98 becomes its one home. Waves 4b and 4c then apply units 102
to 108 to specs 96 and 97, reading the text this wave settles.

### Items

1. Specs 98, 99, 100 and 101, and the spec-95 items of spec 108: rewrite each item that edits spec 95 as a
   supersession carried in the unit's own spec. Scope and Design state what spec 95 would have said, and say it is
   recorded here because spec 95 is CLOSED. Each criterion that greps spec 95 for the amended text reads the unit's
   own spec instead. A criterion that checks ordering by ancestry keeps its commits: 24ceb3147 is unit 95's
   amendment, and it is an ancestor of all four of unit 90's build commits (cd9a7e690, 01fb6edd9, 9a3f2457e and
   eba3fa9b6), which the main loop read with `git merge-base --is-ancestor`.
2. Spec 98 is the predicate's one home. Every loader that reads `check_amended_before_built` from spec 95's path
   reads it from spec 98's path instead. Today those loaders sit in specs 98, 101, 103, 104, 107, 108 and 112, as
   the `sed -n '/^check_amended_before_built() {/,/^}/p'` form or the `<spec 95>` placeholder. Find every one with
   grep across specs 98 to 126.
3. Do not edit spec 108's edits to specs 96 and 97. Waves 4b and 4c apply those.
4. Give each spec you edit one rev bump, with one §9 line naming this wave, the supersession rule and
   TOOL-dWellOiledMachine-95 CLOSED at d2c7b8609. Leave every status word as it is.

### Acceptance

- `grep -c "spec-TOOL-dWellOiledMachine-95.md)" <spec>` prints 0 over every spec in 98 to 126.
- `grep -c "^check_amended_before_built() {"` prints 1 over spec 98.
- Each loader, run from the repository root against spec 98, defines the function (`type check_amended_before_built`).
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on every spec you edited.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on every spec you edited.

### Gates

The spec-token checker and hygiene check 12 over every spec you edited. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec, spec 95 included (P19).
- No edit to specs 96 and 97: waves 4b and 4c own them.
- No change to any item outside the spec-95 edits and the predicate's home.

### Limitations

Write only specs 98 to 126, and only for items 1 and 2. Do not commit: the main loop commits the wave with its records.

### Reuse

Spec 98's §4 already holds the predicate's text: point the loaders at it rather than copying it.
