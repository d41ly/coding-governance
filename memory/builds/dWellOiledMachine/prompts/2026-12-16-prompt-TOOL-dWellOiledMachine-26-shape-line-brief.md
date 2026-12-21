**Serves:** journal TOOL-dWellOiledMachine-26
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 26 rev-8 — the `step` shape filled through unit 991's verb, and its citations moved to HEAD

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Revise spec TOOL-dWellOiledMachine-26 to rev-8 so it builds after unit 991. Its builder handed it back on 2026-12-16 because
S2 calls `handoff.py shape-line`, which no build had built. Unit 991, adopted ahead of it, builds that verb and closes ask
TOOL-dBoundRoles-116. F5's owner pick (a) stands; only the verb's home moves from an ask of dBoundRoles to unit 991.

### Items

1. S2 and §8 F5: name unit 991 as the builder of `handoff.py shape-line <head> --doc <path> --field <name>=<value>...`, add an
   `As built` note to F5 recording that the ask was filed as TOOL-dBoundRoles-116 on 2026-12-16 and is taken up by unit 991, and
   add 991 to §3's edges as a consumes-from. Keep F5's resolution (a) and the subprocess call; step.py still imports no sibling kit.
2. Move each stale citation to HEAD: `extract_microformat_shapes` is at `tools/roles/roles_lib.py:955`, `render_shape_line` at
   `tools/roles/handoff.py:2387`, the handoff verb list at `tools/roles/handoff.py:2667-2727`, and the charter fence at
   `coding-governance-agents.template.md:47-66`. Verify each against the file before writing it.
3. §4 Files touched: add the renders and checks the fence line moves, from unit 2's pass commit 942c274fc, which added the
   `next —` line to the same fence: `.governance/instructions.lock`, `tools/check-microformats.test.sh` and the codebase-map
   renders. Add `memory/guides/SESSION-KICKOFF.md`, whose `last-audit:` a template edit re-stamps.
4. Add a revision-log row for rev-8 naming this brief.

### Acceptance

Spec 26 reads rev-8 with its Status still DEFERRED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and every new figure is pinned.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No change to S1, S3, S4 or the acceptance criteria beyond the verb's home and the moved citations.
- No edit to spec 991, which a sibling spec pass writes.

### Limitations

Write only spec 26 under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 7's rev-7, revised to build after unit 975's `stage-rows` verb, as the shape to follow.
