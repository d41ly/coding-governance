**Serves:** journal TOOL-dWellOiledMachine-991
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 991 — `handoff.py shape-line`, adopted ahead of unit 26

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec TOOL-dWellOiledMachine-26's S2 fills the charter fence's `step —` shape through a roles-kit verb, `handoff.py shape-line`,
run as a bounded subprocess, and its §8 F5 (owner, 2026-10-29) chose that verb over carrying a second filler or importing the
roles kit. The ask was never filed and the verb does not exist: `tools/roles/handoff.py`'s subparsers at HEAD are render, facts,
harness-args, stage-rows, stage-efforts, shape-digest, role-efforts, check, roster, agents, check-return, check-return-file,
owner-question, route-refusal, agent-return, run-state and send. Unit 26's builder handed the unit back unbuilt on 2026-12-16 for
this reason. The ask is now filed as TOOL-dBoundRoles-116. This unit, TOOL-dWellOiledMachine-991, adopted as a discovery (M10),
builds the verb ahead of unit 26, as unit 975 built `stage-rows` ahead of its reader.

### Items

1. Write the spec for unit 991, ordered before unit 26, at the tier the kickoff engine assigns to a new verb on a shared kit. Its
   status header carries `closes TOOL-dBoundRoles-116`.
2. `python handoff.py shape-line <head> --doc <path> --field <name>=<value>...` reads the micro-format fence of the doc through
   `tools/roles/roles_lib.py#extract_microformat_shapes`, fills the shape whose head keyword is `<head>` through
   `tools/roles/handoff.py#render_shape_line`, prints the filled line and exits 0. It exits 2 naming the doc when the doc is
   missing or holds no fence, the head when no shape has that head keyword, and the field when a required field is absent or a
   given field is not in the shape. Read both functions at HEAD and state how optional trailing fields are taken; if the code does
   not decide a case, write a fork (M3).
3. Make the acceptance criteria direct probes: a filled `next —` line from the repository's own AGENTS.md, a missing doc, an
   unknown head and an unknown field each refused with exit 2 and the naming text, and the verb listed in the module's usage text.
4. Files touched: `tools/roles/handoff.py`, its help page under `help/`, and `memory/map/generated/symbols.json` if a symbol
   moves. Run `check-spec-tokens.py --spec` and name in §7 every leg §4 trips, among them the roles kit's own fixtures.

### Acceptance

Spec 991 is written with status SPECCED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the `**Derived:**`
line its sibling 975 carries.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec, and no edit to spec 26: a sibling spec pass revises it.
- No write in dBoundRoles' folder. TOOL-dBoundRoles-116 is closed by this spec's `closes` verb.
- No other `handoff.py` verb changes, and `render_shape_line` and `extract_microformat_shapes` keep their signatures.

### Limitations

Write only spec 991 under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 975, the same adoption of a roles-kit verb ahead of the unit that reads it, as the shape to follow.
