**Serves:** journal TOOL-dWellOiledMachine-982
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 982 — the roles kit's `handoff.py run-state` verb, adopted ahead of unit 43

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 43's builder handed its pass back at HEAD `0cf1d69d7` (run `wf_9d86d316-066`). Spec 43's S3, S5, S7, AC4 and
AC5 read a session's `Workflow` runs and whether each has its saved result through `handoff.py run-state`. That
is the verb §8 F4 of spec 43 resolved (owner, 2026-10-29) to ask of dBoundRoles. The verb does not exist, and the
ask was never filed. It is now filed as TOOL-dBoundRoles-114.

`tools/roles/handoff.py` already parses a session file in `load_session_calls`, which returns each `Agent` and
`Workflow` call and the notification status that names it, through `NOTIFICATION_RE`. Unit 975 built
`stage-rows` and `agents --json` the same way, as thin verbs over parsers the roles kit already holds. This unit,
TOOL-dWellOiledMachine-982, adopted as a discovery (M10), builds `run-state` the same way, ahead of unit 43.

### Items

1. Write the spec for unit 982 at order 36, ordered before unit 43, at the tier the kickoff engine assigns to a
   new read verb on a shared kit. Its status header carries `closes TOOL-dBoundRoles-114`.
2. The verb is `handoff.py run-state --session <file> [--from <byte>]`. It prints one JSON line per `Workflow`
   call in the session, holding its run id and its notification status, and a last line holding the byte
   offset read to. Read `load_session_calls`, its `cache_dir` resume, and `print_agent_objects` at HEAD, and
   state how the run id is found for a call. Decide from the code whether `--from` reuses the session cache's
   offset or slices the file. If the code does not decide it, write a fork (M3).
3. Make the acceptance criteria direct probes: a fixture plant over a scratch session file holding two
   `Workflow` calls, one notified and one not, read whole and then from a middle offset.
4. Files touched: `tools/roles/handoff.py`, its help page, and `memory/map/generated/symbols.json` if a
   symbol moves.

### Acceptance

Spec 982 is written with status SPECCED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the
`**Derived:**` line its siblings 975 and 981 carry.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec.
- No write in dBoundRoles' folder. TOOL-dBoundRoles-114 is closed by this spec's `closes` verb.
- No change to the `agents` or `stage-rows` verbs.

### Limitations

Write only spec 982 under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 975, the same adoption of a roles-kit read verb, as the shape to follow.
