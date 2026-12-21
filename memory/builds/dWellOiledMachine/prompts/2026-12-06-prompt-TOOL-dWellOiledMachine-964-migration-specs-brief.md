**Serves:** journal TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-21
**Caused-by:** TOOL-dWellOiledMachine-21

# Brief: dWellOiledMachine's build run authors the ten migration units split off unit 21

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec 21 rev-6 keeps the message infrastructure and one exemplar, gate-guard's lease refusal, and hands the rest of
the migration off to ten units this run added under
`doc.build-method#m2-the-spec-set-decompose-detect-classify-act` (the `rescope · item add` rows in `RUN.md`):
TOOL-dWellOiledMachine-964 to TOOL-dWellOiledMachine-967 move each kit's hook texts onto `renderRefusal` and
`renderMessage` (hooks, roles, unattended, workflows), and TOOL-dWellOiledMachine-968 to TOOL-dWellOiledMachine-973
move each harness script's `agent()` prompts into its rendered `PROMPTS` region (tier2-review, unattended-build,
drift-audit-code, drift-audit-state, unattended-unit, orient-counterfactual). Each id is MISSING. Author each spec, so
a builder builds it from its own text once unit 21 is built.

### Items

1. One spec per id, `memory/builds/dWellOiledMachine/spec/2026-12-06-spec-<id>.md`, in the shape
   `memory/TEMPLATE-SPEC.md` gives, Tier-2, status `DEFERRED`, `rev-1`, base the current HEAD, stream tooling, and an
   `order` after unit 21's that puts every hook unit before every harness unit.
2. Each spec's scope is exactly its kit's or script's rows of spec 21's section 4 population, read from spec 21 rev-6
   and re-checked in the tree, and each moves those texts onto the interface spec 21 S1 to S6 defines, by the rules its
   section 8 F10 to F13 settle: site keys with every value a slot, `renderRefusal` against `renderMessage`, the slot
   rule, and a section per run-time variant. A spec restates none of that interface; it cites spec 21's sections.
3. Edges: each consumes-from TOOL-dWellOiledMachine-21, which is unbuilt and ordered first, and names nothing it
   does not read. Each harness unit's spec says its script may drive this build, so its pass changes no prompt's
   meaning: the rendered prompt keeps its text wherever the statement grammar allows, and any word the grammar
   forces is named in the spec with the reason.
4. Files touched names every path the unit writes: the source, its kit's `instructions.toml` and `messages.json` or
   its `PROMPTS` region, a harness's `.template.js` and its render, every suite that asserts a moved text (for
   example `tools/workflows/tier2-review.test.sh` and `tools/workflows/unattended-build.test.sh` for their scripts),
   `memory/map/generated/symbols.json` where a symbol moves, and `memory/LIVE.md`, `memory/backlog/TOOL.md` and the
   build README. Section 7's leg line is derived with `python tools/check-spec-tokens.py --legs-for <spec>`.
5. Every acceptance criterion is an observation a pass makes without a suite: a grep over the source that no literal
   message text remains for its rows, a render check, or a probe of one refusal. A suite arm the unit moves is a
   `New arm:` line. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` over each spec, and leave both printing
   no finding.

### Acceptance

Each id in your population has a spec at its path, rev-1, DEFERRED, consuming from unit 21, whose scope is exactly
its rows of spec 21's population, whose Files touched names every path it writes, and over which both commands
under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, per spec. No merge bar or suite: the bar
runs once, at the close.

### Non-goals

No code. No edit to spec 21 or any other existing spec. No unit added, retired or superseded beyond the ten. No change
to the interface spec 21 defines.

### Limitations

Write only the specs of the ids your population names. Commit nothing: the main loop commits spec 21 and the ten
specs together.

### Reuse

Spec 21 rev-6's section 4 population and its F10 to F13; spec 962, the precedent for a unit this run added.
