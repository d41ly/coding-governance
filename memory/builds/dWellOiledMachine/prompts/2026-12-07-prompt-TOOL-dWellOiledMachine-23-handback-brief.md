**Serves:** journal TOOL-dWellOiledMachine-23
**Caused-by:** TOOL-dWellOiledMachine-23

# Brief: dWellOiledMachine's build run amends spec 23 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 23's builder handed the unit back before any write (run wf_80e4d18e-a14): S9, the §4 Inventory and Files
touched, and AC8 place the `runtime hook-cap fixtures` leg as a `[[gate_leg]]` row of `tools/runtime/kit.toml` that
runs the kit's withheld fixture folder, and three checks at HEAD refuse that. The descriptor's own header comment
says a leg running a withheld path is an `[[exempt_leg]]` row of the deployer's registry, never a `[[gate_leg]]`;
`govkit selfcheck` reds a descriptor leg whose argv names a path no rule writes (`tools/govkit/govkit.py#silenced_legs`),
so every adopter's `apply` would withhold it; and shipping the fixtures instead breaks the runtime self-test's
`project-owned` equality. Amend spec 23 so its leg is declared where the kit's own rule puts it, and close the two
gaps the builder named.

### Items

1. S9 and §4 Inventory: the leg is an `[[exempt_leg]]` row of `tools/govkit/registry.toml`, beside the
   `runtime selftest` row, carrying a `why`, `subject = "kit"`, `enforces = ["principle.p27"]` (F4's pick stands) and
   the argv `python {prefix}/runtime/conformance.py run --replay {prefix}/runtime/fixtures/hook-cap`, made with
   `tools/run-gates/leg_factory.py new ... --exempt <why>`; read `leg_factory.py` at HEAD for the exact flags and
   cite them. The fixture files stay in `tools/runtime/kit.toml`'s `project-owned` list.
2. AC8: grep `tools/govkit/registry.toml` for the `[[exempt_leg]]` row instead of `kit.toml` for a `[[gate_leg]]`
   row, with its red the row absent or a `[[gate_leg]]` row naming the leg.
3. §4 Files touched: add `tools/govkit/registry.toml`; keep `tools/runtime/kit.toml` for the fixture list only, and
   keep `tools/gate-legs.json` as the render `leg_factory.py --write` produces.
4. S2 and AC1: state how the hook reaches the map, as the builder read it: the engine runs `gov_map.py` through
   `resolve_kit_file memory-tree gov_map.py` under a bound and prints its stdout, rather than reading a cache file
   whose tree key the spec does not define. Check that `resolve_kit_file` and `gov_map.py` exist at HEAD and cite
   them by symbol.
5. S6: name the transcript record the cap is measured from: an `attachment` record whose `type` is
   `hook_additional_context` and `hookEvent` is `SessionStart`, its `content` a list of strings, counted as the UTF-8
   bytes of that content; the `hook_success` attachment beside it carries the raw stdout and is not the delivered
   text. Read one of this node's session transcripts to confirm the shape, and pin what you read (PINNED 2026-12-07).
6. Re-align any citation of `skills/session-kickoff/manifest-check.sh` to HEAD, where unit 38 (`ecdd65510`) moved the
   card into the session binding.
7. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
8. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; cite a guide's
   section by its alias tag, never a bare `M<n>`; pin every figure with (PINNED 2026-12-07) or DERIVED.
9. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 23 reads one revision higher with the leg an `[[exempt_leg]]` row of the registry in S9, the Inventory, Files
touched and AC8, S2 and AC1 naming how the hook runs the map verb, S6 naming the transcript record it measures,
`manifest-check.sh` cited as at HEAD, and both commands under Gates printing no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 23. No change to its design beyond the leg's home, the map read, the measured record and the
re-alignment named here.
