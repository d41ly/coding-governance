**Serves:** journal TOOL-dWellOiledMachine-16
**Caused-by:** TOOL-dWellOiledMachine-1

# Brief: dWellOiledMachine's build run names unit 1's `runtime selftest` leg in every live spec that touches the runtime kit

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

TOOL-dWellOiledMachine-1 landed the `runtime selftest` leg, guarded by the runtime kit's directory. The spec-token
checker's guards join now reds every live spec whose `### Files touched` names a path under `tools/runtime/` and
whose `## 7. Gates` leg line does not name that leg, and `--dispatch` refuses a unit while any live spec reds:
unit 16's dispatch was refused on exactly this hit. Add the leg to each such spec so every unit of the build
dispatches against a gates section that names what its own write set trips.

### Items

The specs to revise are listed one id per line in
`C:/Temp/claude/s/555623870651/scratchpad/rt-sweep.txt`, each
`memory/builds/dWellOiledMachine/spec/*-spec-TOOL-dWellOiledMachine-<n>.md`. The list is DERIVED: every spec of
this build not CLOSED, WONTDO or SUPERSEDED whose `### Files touched` names a `tools/runtime/` path and whose §7 leg
line lacks `` `runtime selftest` ``. Re-derive it at HEAD before writing, and revise exactly the specs it yields.

1. In each, append `` · `runtime selftest` `` to the §7 leg line, the first line of backticked leg names under
   `## 7. Gates`. A spec whose §7 states its legs another way gets the leg added in that spec's own form. Touch
   nothing else in §7: no `New arm:` line moves.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every clause
   token a carried clause quotes, every open-questions resolution and every status word byte-identical.
3. Bump only `rev-<n>` in each status header, once, and add one line at the end of its revision log in that log's
   existing form: `- rev-<n> · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief
   2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.`
4. Run `python tools/check-spec-tokens.py --spec <path>` on each revised spec and leave it printing no hit.

### Acceptance

`python tools/check-spec-tokens.py --spec <path>` prints no hit for any revised spec, and no spec of this build
that names a `tools/runtime/` path in its files touched lacks the leg on its §7 line.

### Gates

`python tools/check-spec-tokens.py --spec <path>` per revised spec. No merge bar, suite or gate beyond the role's
allowlist: the bar runs once, at the close.

### Non-goals

No code. No spec outside the derived list. No fork re-opened, no status word moved, no unit added, retired or
superseded.

### Limitations

Write only the listed spec files. Commit nothing: the main loop commits the sweep as one pass. A scripted edit is
fine: read its result back on a sample before returning.

### Reuse

Unit 1 rev-8's §7, which names the leg the same way.
