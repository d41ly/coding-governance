**Serves:** journal TOOL-dWellOiledMachine-73
**Caused-by:** TOOL-dWellOiledMachine-38

# Brief: dWellOiledMachine's build run amends spec 73 before its dispatch, after unit 38 closed

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec 73 was aligned at `0689e7fa`, before unit 38 built the card's home in the session binding (`ecdd65510`,
CLOSED). Its S3 and AC3 make the pass edit spec 38, and a CLOSED spec is frozen
(`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`); the builder role may move
only the status and date cells of the spec its card routes (`tools/hooks/scratch-guard.js`, its role arm), which is
the defect that handed unit 77 back. Amend spec 73 so every part of it is buildable by its own pass, on the code unit
38 built.

### Items

1. S3: the narrowing moves off spec 38. State it in spec 73's own §5 and in `help/orientation-card.md`, which §4
   already lists: after this unit the legacy home `<git-common-dir>/orientation/<sid>.md` is retired only where the
   runtime kit is installed. S3 no longer edits spec 38; finding 50 is closed by this unit's own pass.
2. AC3: drop its spec-38 clause and observe the page instead, a grep of `help/orientation-card.md` for the legacy
   home's line beside the existing grep, with its red the page or the engine leaving the fallback unstated.
3. §4 Files touched: drop `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-38.md`. Add
   `memory/map/generated/symbols.json` only if S1 or S2 adds or moves a symbol.
4. Re-align S1, S2, S3's Readers line and §4 Evidence to HEAD: read `tools/runtime/session_binding.py` (its card
   verbs, built by unit 38), `skills/session-kickoff/manifest-check.sh` (its card store and the once-per-run resolve
   of `session_binding.py`), and `tools/hooks/scratch-guard.js#readCard`, and replace each stale citation, the
   `READER NOT IN TREE` mark included, with the symbol unit 38 built. Where unit 38 already built part of S1 or S2,
   say so and narrow the item to what is left.
5. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
6. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; cite a guide's
   section by its alias tag, never a bare `M<n>`; pin every figure with (PINNED 2026-12-07) or DERIVED.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 73 reads one revision higher with S3 carried in its own §5 and in `help/orientation-card.md`, AC3 observing the
page and the engine with no spec-38 clause, spec 38 out of Files touched, S1, S2 and §4 Evidence citing the code unit
38 built at HEAD, and both commands under Gates printing no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 73. No change to its design beyond where S3's line lands, AC3, and the re-alignment to unit
38's built code.
