**Serves:** journal TOOL-dWellOiledMachine-1011
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 1011 — the gate sweep's suite reds: expectations this build's own changes left stale, two texts main merged, and one merge arm

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Seven suites red over this branch at `ce47cf6a0` under Python 3.15, each for a narrow reason found by running it: the
settings-merge selftest, the leg-factory selftest, the runtime selftest, the runtime session-binding fixtures, the loop
budget fixtures, the spec-audit opt-in pack, the roles render selftest, and one playbook render arm.
A red the run caused is the run's work, so the close's bar does not meet them. Each leg's command is its `argv` row in
`tools/gate-legs.json`.

### Items

1. Write spec 1011: the order the roster names, Tier-2, base `0fa8c8abffedf9fbe8ac6a5a88c5bcc81630cbc6`, status SPECCED,
   `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings carry.
2. Re-run each leg by its own command, under the Python the bar resolves, and scope the reds it prints at HEAD. A leg that
   reds only in a throwaway clone, or under load, is named and left out.
3. What the sweep found, to check and not to trust:
- session-binding `resume-tick-env` reads the launcher block out of `tools/unattended/resume-tick.sh`, now a stub; the
   block lives in `tools/runtime/resume-tick.sh`.
- settings-merge pins a `SessionStart` matcher without `fork`. leg-factory reds only because the live tree's conform reds,
   which unit 1010 owns. roles render arm 25 omits the `### task:reuse` heading. playbook's arm is
   `--plant exclude-instance` against a refusal worded by the policy file. The spec-audit pack no longer names `reviewDir`.
- The runtime selftest's cadence cases and the loop budget's seven cases are refused `no-binding`, and that suite took 669 s alone on this node against a 300 s ceiling (2026-12-19): the fixture takes a lease
   with no session bound. Say whether the fixture binds one, as `tools/runtime/session_binding.py` fixtures do.
- Main's `proceed-recorded` text sits inline in two prompts of `tools/workflows/unattended-unit.js`, and its one phrase on
   the house index is missing from `tools/workflows/orient-counterfactual.js`. Both move into the region's units in
   `tools/workflows/instructions.toml`, with no rendered prompt losing a word.
- `tools/memory-tree/check-memory-hygiene.sh` check 12 now reads the index and both parents while a merge is committed. It
   owes one arm: a merge that brings in the lookup's deletion, red against a read of HEAD alone.
4. List in Files touched every file the repair writes, the rendered leg table, the kickoff manifest's re-stamp, kit
   READMEs and any map render included. Units 1000 to 1008 build first, then 1012, and write some of the same files.

### Acceptance

- Spec 1011 is written with status SPECCED, and names for each leg above the cause and the fix.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no slow suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- No change to what a leg counts as a finding, unless the spec shows the leg itself is wrong.

### Limitations

Write only spec 1011 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Other spec writers work beside you on
the sibling units, so touch no file of theirs, and where a finding belongs to a sibling, say so. Do not commit: the
main loop commits it with its records.

### Reuse

Each leg's own remedy line, its registry and that registry's verb. Specs 995, 996 and 998 for how this run cleared its
earlier gate reds.
