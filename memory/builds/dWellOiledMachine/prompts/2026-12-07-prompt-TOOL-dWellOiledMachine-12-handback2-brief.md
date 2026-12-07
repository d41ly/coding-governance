**Serves:** journal TOOL-dWellOiledMachine-12
**Caused-by:** TOOL-dWellOiledMachine-12

# Brief: dWellOiledMachine's build run amends spec 12 after its second hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 12's builder built rev-8 whole and observed every acceptance criterion, then handed it back uncommitted (run
wf_5698ba96-8d0): the commit's hooks refuse paths spec 12 never declared, and the dispatch check refuses any
widening while `tools/check-spec-tokens.py` reds the spec on a leg its §7 line omits. The pass is saved and will be
re-applied. Amend spec 12 so its next dispatch declares every path its commit carries and its text matches the code
its pass verified.

### Items

1. §7 Gates: name the leg `runtime session-binding fixtures`, which S11 creates, on the leg line beside the legs
   already named, as spec 39's gates line does since 42a3a1ae3.
2. §4 Files touched: add each path the commit hooks required, with its reason: `memory/map/features/runtime.md`
   (the dossier claims the gate-legs key `runtime session-binding fixtures` and the harness-hooks keys
   `PreCompact tools/runtime/session-binding.sh` and `SessionStart tools/runtime/session-binding.sh`);
   `memory/guides/SESSION-KICKOFF.md` (the manifest's `last-audit` re-stamp, since the commit stages watched files);
   `.lexicon.conf` (the verb-offender pin re-measured, three arrivals: `hold_lock`, the name S2 and two siblings'
   hands-off rows fix, and `wrong_shell_at` and `refuse_wrong_shell` in the inline `refuse_wrong_shell` block of
   `tools/runtime/session-binding.sh`); `tools/run-gates/selftest-budgets.txt` and
   `tools/govkit/subject-pins.tsv` (the new held leg's budget row and subject pin).
3. S9 and AC7: at this base the overlay's level-0 adopter rules are scoped `reader.every`, so a unit slot selects
   them with no runtime row. State that the pointer's section leaves out units the slot reaches only through
   `reader.every`, which is how the pass built it, so that with no row the live pointer renders unchanged.
4. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
5. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; pin every figure
   with (PINNED 2026-12-07) or DERIVED.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 12 reads one revision higher with `runtime session-binding fixtures` on its §7 leg line, the five paths in §4
Files touched with their reasons, S9 and AC7 naming the `reader.every` exclusion, and both commands under Gates
printing no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 12. No change to its design beyond the declarations and the exclusion named here.
