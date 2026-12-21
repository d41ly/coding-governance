**Serves:** journal TOOL-dWellOiledMachine-28
**Caused-by:** TOOL-dWellOiledMachine-28

# Brief: spec 28 moves the unattended kit's fourth hook, mail-notice, into the runtime kit with the other three

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 28's builder handed the unit back unbuilt on 2026-12-16, at `743a2a017`, with one blocking defect in spec 28
rev-7.

A fourth hook landed in the unattended kit after the spec's base `0689e7fa`: `tools/unattended/mail-notice.js` and
`tools/unattended/mail-notice.fragment.json`, at `d1ca8c5c5` (KICK-dKeptSession-21), which is no ancestor of the base.
It is a live PostToolUse pack on matcher `*`, and it loads `run-lease.js` from its own directory
(`tools/unattended/mail-notice.js#lease`) and the driver `unattended.sh` from its own directory too. S1 and AC1 move
`run-lease.js` out of `tools/unattended/`, which breaks that hook; S1 drops `settings-merge` from the unattended kit's
`requires` and the adopter's fragment loop because the kit "ships no fragment", and it still ships mail-notice's;
§4 Evidence calls the three hooks "the kit's only hook files", which is false at HEAD.

The main loop resolved the fork by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority. Of
(a) mail-notice moves into the runtime kit as a fourth pack and (b) mail-notice stays in `tools/unattended/` and finds
`run-lease.js` through `resolveKitDir('runtime', ...)` with the kit keeping `settings-merge` and its fragment loop, (a)
is the lower rung: it keeps every other claim of S1 true (the kit ships no fragment, `settings-merge` leaves its
`requires`, the fragment loop goes), it rides the same move the other three packs take, and the driver lookup it needs
is the one F3 (a)'s `driver.sh` already gives the moved packs. (b) would keep a hook and a fragment in a kit this unit
dissolves, and add a cross-kit lookup the other packs do not need.

The builder also found stale citations: the regenerated legacy-homes file is `memory/project/legacy-homes.txt` (rows
94-98), not `tools/policy/legacy-homes.txt`; the moved hooks' commands sit in `.claude/hook-packs.json` (lines 220,
346 and 377), `.claude/settings.json` routing every event through `dispatch.js`; resume-tick.sh's KIT_DIR, DRIVER and
lib derivation and its HELD row have moved; `check_fragment_wiring`, `remove_wired_fragments` and
`run_fragment_merges` have moved in their files; and the selftest-budgets and pooled-evidence rows have moved.

### Items

1. S1 moves mail-notice with the other three: `tools/runtime/mail-notice.js` and its fragment
   `tools/runtime/mail-notice.fragment.json`, the fragment's `hook_path` and `owner` re-pointed to the runtime kit,
   and the hook's driver lookup going through F3 (a)'s `driver.sh` as the other moved packs' does; its
   `run-lease.js` require then resolves beside it. §4 Evidence names four hook files.
2. AC1's pattern gains `mail-notice`, so it prints 0 only when all four have left `tools/unattended/`, and an
   acceptance criterion observes that mail-notice still fires: its own fixture or a direct probe of the moved
   hook against a planted mail row, by the command the spec names.
3. §4 Files touched gains the two moved mail-notice paths, `memory/project/legacy-homes.txt` in place of
   `tools/policy/legacy-homes.txt`, and `memory/guides/SESSION-KICKOFF.md` for its `last-audit:` re-stamp, which the
   edits to `.unattended.conf` and `.memory-tree.conf` owe.
4. Every stale citation above is corrected, and every citation of a code file by line that a `path#symbol` form can
   name moves to that form.
5. Record the fork as an §8 entry, RESOLVED (main loop, 2026-12-16, M3) to (a), bump the rev to rev-8 and the date to
   2026-12-16, keep the status DEFERRED, and record the revision in §9 citing this brief.

### Acceptance

The following checks pass over spec 28:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-28.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-28.md` exits 0.
- `grep -n "mail-notice" memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-28.md` prints S1, AC1, the new criterion and the Files touched rows.
- `grep -n "tools/policy/legacy-homes.txt" memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-28.md` prints nothing.

### Gates

The spec-token checker and hygiene check 12, over spec 28. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec: KICK-dKeptSession-21's spec is another build's and closed.
- No change to what mail-notice does: only where it lives and how it finds the driver and the lease.

### Limitations

Write only spec 28, at `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-28.md`.

### Reuse

Spec 81's rev-5 is the shape to follow: a hand-back resolved by the main loop's M3 decision, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.
