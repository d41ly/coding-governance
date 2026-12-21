**Serves:** journal TOOL-dWellOiledMachine-21
**Caused-by:** TOOL-dWellOiledMachine-21

# Brief: dWellOiledMachine's build run aligns spec 21 with the refusal shape unit 31 built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 21 was specced at base 0689e7fa against unit 31's rev-1 design. TOOL-dWellOiledMachine-31 is now built and
CLOSED (`bc2c0da11` and its red-fixes), and its built shape differs from what spec 21 assumes. A refusing pack
declares its `refusal` rows in its fragment, checked by `tools/settings-merge.py#check_refusal_fields` against
`tools/settings-merge.py#REFUSAL_ACTORS`; each hook source ends a refusal's reason with its own `rule — <rule>`
line; `tools/runtime/dispatch.js#renderRefusalLine` swaps that line for the `refusal —` line it writes; and
`tools/check-wiring.sh#check_packs` joins declared rules with the rule lines in the sources. `tools/hooks/agent-cap.js`,
which spec 21 names in its population and its Files touched, no longer exists. The base unit 21 renders through
does exist: `tools/playbook/instruction_units.py#render_units` and `tools/playbook/instruction_units.py#derive_unit_selection`,
`render_playbook.py --render-scope`, `tools/playbook/namespaces.toml` and `tools/playbook/renderers.toml`, with
`tools/roles/instructions.toml` and `tools/roles/templates/work-order.template.md` as a kit that already keeps its
text as units over a slot-line template. The spec's citations into the hook sources, the harness templates and the
workflows kit descriptor are bare line numbers, which have drifted. Revise spec 21 so it builds and commits from
its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-21.md`.

1. Edges, S5 and S8: state that the edge on TOOL-dWellOiledMachine-31 is built, and seam S5's rule line and S8's
   re-pointed source direction into the symbols unit 31 built, named by `path#symbol` after reading them in the
   tree. Where the spec assumed a shape unit 31 did not build, correct the spec to the built shape and say so in
   the revision-log line; keep the design otherwise.
2. S7 and §4: re-derive the population at this base, the refusal sites and rules unit 31 declared, the context
   and block texts, and the harness `agent()` prompt sites, and correct the §4 inventory and its PINNED counts.
   Drop `tools/hooks/agent-cap.js` and its suite wherever the spec names them.
3. Files touched names every path the change writes, renders included: each generated `messages.json` and
   `PROMPTS` region, each workflow `.js` rendered from its `.template.js`, `.claude/settings.json` and
   `.claude/hook-packs.json` if a fragment changes, `memory/map/generated/symbols.json` for any new or renamed
   symbol, a `tools/govkit/usage.toml` row and its `help/` anchor for any command S9's page shows, and
   `memory/LIVE.md`, `memory/backlog/TOOL.md` and the build README, which closing the spec moves. Name only paths
   that exist or that the unit creates. Section 7's leg line gains any leg whose guard a path in Files touched
   trips. Change nothing else on that line.
4. Re-cite every bare line citation the spec makes into code, a record or a kit descriptor as `path#symbol` (a
   function by its name), a section heading, or a blob-pinned line.
5. Bump `rev-3` to `rev-4` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 21 reads rev-4. The edge on unit 31 reads built, and S5 and S8 name the built symbols they extend by
`path#symbol`. §4's inventory matches this base and names no file that is gone. Files touched names every render
the change moves. No bare line citation remains. Section 9 ends with the rev-4 line, and both commands under Gates
print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No status word moved, no unit added, retired or superseded. No change to the slot-line
grammar, the renderer of record or the refusal fields unit 31 owns.

### Limitations

Write only spec 21. Commit nothing: the main loop commits, then dispatches unit 21.

### Reuse

Spec 31 rev-5, the sibling whose built shape this spec now extends; spec 71 rev-3's alignment over the same kind
of drift; spec 14 rev-7's F5, the form of a fork resolved inside the spec, should one arise.
