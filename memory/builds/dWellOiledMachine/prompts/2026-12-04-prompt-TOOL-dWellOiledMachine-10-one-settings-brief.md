**Serves:** journal TOOL-dWellOiledMachine-10
**Caused-by:** TOOL-dWellOiledMachine-1

# Brief: dWellOiledMachine's build run corrects unit 10's baseline to extend unit 1's one settings mapping

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

TOOL-dWellOiledMachine-1 rev-8 (§8 F7) observed on `claude` 2.1.332 that two `--settings` flags do not compose: the
binary keeps the later one and drops the earlier one's grant, in either order. Unit 1 therefore renders a launch's grant as
exactly one `--settings` mapping from the work order's `permissions` field. TOOL-dWellOiledMachine-10 S7 and AC7 have
`launch_act` add the permission baseline as a second `--settings <file>`, which would cancel every act's grant. Correct
unit 10's spec, an unbuilt sibling, so its baseline extends unit 1's one mapping.

### Items

Revise `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-10.md`, and no other spec.

1. Read unit 1 rev-8 (`spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md`): S2, §4 "The launch" and §8 F7, for the
   work order's `permissions` field and the one `--settings` mapping `build_headless_argv` renders.
2. Rewrite unit 10 S7 so `tools/runtime/baseline.settings.json` stays the one source of the gated tools' `ask` list,
   and `launch_act` merges that list into the single settings mapping it already renders, never a second `--settings`.
   State the merge rule for a tool both the act's grant allows and the baseline asks, decided by M3 against unit 10 S8
   (the PermissionRequest decision as the gated tools' only allow path).
3. Rewrite AC7 to observe the merged mapping: one `--settings` on the argv, carrying the baseline's `ask` list and the
   act's own grant. Re-check §4 Files touched and the §3 edge with unit 1 for the new shape.
4. Leave every `**Carries:**` line and quoted clause token byte-identical, the status word as it stands, and every owner
   resolution. Nothing parks: a fork resolves by M3 and the README's rungs; a rung 5 or 6 choice cites its ruling
   (ER:240, ER:388, ER:328) and carries `widens:` and `relaxes:`.
5. Bump `rev-<n>` once and add one revision-log line naming this brief,
   `2026-12-04-prompt-TOOL-dWellOiledMachine-10-one-settings-brief`.
6. Run `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12
   --spec <path>`, and leave both printing no hit.

### Acceptance

`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades unit 10 READY; the token checker and
hygiene check 12 print no hit; no line of unit 10 has `launch_act` emit a second `--settings`.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and hygiene check 12. No merge bar or suite: the bar runs once, at the
close.

### Non-goals

No code. No spec beyond unit 10; unit 1 is being built and is read only. No owner resolution re-opened; no status word
moves; no unit is added or retired.

### Limitations

Write only unit 10's spec file. Commit nothing: the main loop commits the pass.

### Reuse

Unit 1 rev-8's `permissions` work-order field and `build_headless_argv(..., settings=None)`.
