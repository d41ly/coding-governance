**Serves:** journal TOOL-dWellOiledMachine-977
**Caused-by:** TOOL-dWellOiledMachine-21

# Brief: dWellOiledMachine's build run adopts the tag-index loader fix as TOOL-dWellOiledMachine-977

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 21 (CLOSED, `db3975404`) added `tools/playbook/instruction_units.py` as a tag-index extractor. The loader
`load_extractors` in `tools/playbook/tag_index.py` runs `spec.loader.exec_module(mod)` without first registering
the module in `sys.modules`. The extractor module's `@dataclass` with string annotations then raises
`AttributeError: 'NoneType' object has no attribute '__dict__'` inside `dataclasses`. As a result,
`python tools/memory-tree/gov_record.py show TOOL-dWellOiledMachine-34` and
`python tools/memory-tree/gov_record.py find --kind spec --build dWellOiledMachine` both crash at HEAD. Unit 34's
builder (run wf_9c9b7cbd-244) observed the crash (PINNED 2026-12-13). The write gate refuses a fix pass on CLOSED
unit 21's files (run wf_bbafaff2-d0c), so this build adopts the fix as TOOL-dWellOiledMachine-977 (by
`doc.build-method#m10-if-the-run-is-unattended`). Its `--rescope add` row is in `RUN.md`.

### Items

1. Write spec TOOL-dWellOiledMachine-977, ordered 32, as a micro-spec. The change is mechanical, and its root
   cause sits in the shared loader that every extractor routes through.
   - Files touched: `tools/playbook/tag_index.py`, and nothing else.
   - Scope: one line in `load_extractors` that registers the module under its spec name before `exec_module`. The
     builder's patch is `C:/Temp/claude/s/555623870651/scratchpad/TOOL-dWellOiledMachine-21-tag_index-sysmodules.patch`,
     and `git apply --check` passes on it at `dc6308540`.
   - Acceptance: every criterion carries a command a pass runs without a suite. Use a direct call of
     `load_extractors` over the namespace rows that name the `instruction_units` extractor, which raises at HEAD and
     returns the callables after the fix. Do NOT use a full `gov_record.py show` or `find`: with the fix applied
     in memory, `show` ran past a 900 s (PINNED 2026-12-13) timeout inside `record_find.scan_records`, the served view's record scan
     (PINNED 2026-12-13). That scan's cost is a separate defect, not this unit's.
   - Gates: the legs `tools/playbook/tag_index.py` trips, from `tools/gate-legs.json` and the spec-token checker.
     A `New arm:` line goes only where an existing suite gains a case. If no suite gains one, state that the
     direct check stands alone.
   - Record in §9 and §10 that the defect is TOOL-dWellOiledMachine-21's and that this unit carries its repair.
     §8 names the record-scan cost as out of scope.
2. Edges: `consumes-from` TOOL-dWellOiledMachine-21, which is CLOSED. Spec 21 is frozen and gains no reciprocal
   edge.

### Acceptance

Spec TOOL-dWellOiledMachine-977 exists and is READY to build. Every criterion carries its command, and §7 names
every leg its file trips. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to spec 21, which is CLOSED.
- No change to `record_find.py` or the served view's scan.
