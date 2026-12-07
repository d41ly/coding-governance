**Serves:** journal TOOL-dWellOiledMachine-67
**Caused-by:** TOOL-dWellOiledMachine-67

# Brief: dWellOiledMachine's build run amends spec 67 after its hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 67's builder handed its spec back unbuilt (run wf_09d43427-5e6). S1 puts the `preset-session-id` branch in
`tools/runtime/launch.py#launch_act`, but unit 32 (CLOSED, 6636914f9) built the act's session branch in
`tools/runtime/act.py#build_act_launch`, which wraps `launch_act` and holds the PRESET map that still refuses
`returned` and reads the stream on `no`. `launch_act` is the shared launcher of
`tools/runtime/conformance.py#run_probe`, whose live run is the only path that measures `preset-session-id`, of
`tools/runtime/spike.py`, and of `tools/runtime/selftest.py#test_launch`, whose scratch kit holds no `harness.py`. A
branch there would refuse the measuring run on the shipped `unmeasured` rows and raise ImportError in that
scratch kit. Amend spec 67 so its branch lands where the act's session is decided.

### Items

1. S1: the branch goes in `tools/runtime/act.py#build_act_launch`, replacing unit 32's PRESET map: `yes` launches
   with the preset id; `returned`, with a `start-event` row of the form `<type>:<field>`, launches pending; every
   other value refuses with `LaunchRefused("launch — refused · preset-session-id <value> · the act's session cannot
   be known")`, or names `start-event` when that row is missing. `tools/runtime/launch.py#launch_act` stays
   unchanged, and the sentence about an import inside its body is dropped.
2. S2: `start-event` is already a member of `tools/runtime/harness.py#CAPABILITY_NAMES` since unit 32; what is left
   is the seeded `unmeasured` row in each shipped table, `tools/runtime/harnesses/claude-code.toml` and
   `tools/runtime/harnesses/codex.toml`.
3. §4 Files touched drops `tools/runtime/launch.py`; §4 Evidence and §10 are re-taken against base `ebb4a9b3f`,
   naming `build_act_launch` as the seam and `act.py` as present.
4. S4's AC2 label notes that `act.py`'s fixture already numbers its cases with unit 32's AC1 to AC6, so this unit's
   cases take labels that do not collide. AC1 to AC4 otherwise stand.
5. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
6. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; pin every figure
   with (PINNED 2026-12-07) or DERIVED. Cite the build method's fork rule by its alias tag,
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`.
7. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 67 reads one revision higher with its branch in `act.py#build_act_launch`, `launch.py` out of Files touched,
Evidence and Reuse re-taken at `ebb4a9b3f`, and both commands under Gates printing no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 67. No change to its design beyond the placement and the stale evidence named here.
