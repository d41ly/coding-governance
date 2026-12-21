**Serves:** journal TOOL-dWellOiledMachine-68
**Caused-by:** TOOL-dWellOiledMachine-68

# Brief: dWellOiledMachine's build run aligns spec 68 with the base unit 14 built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 68 was specced at base 0689e7fa. Since then unit 14 built the `{skill_home}` token, `GOV_SKILL_HOME`
and `tools/runtime/harness.py#check_install_targets`, and re-pointed five Skill rows and their adopters.
Spec 14 is CLOSED at rev-7, and its hands-off edge to unit 68 says unit 68's AC1 observes the check
exiting 0 over the whole tree. At this base `python tools/runtime/harness.py --check-targets` refuses
exactly the six values unit 68 re-points, in `tools/runlog/kit.toml` and `tools/unattended/kit.toml`.
Spec 68's S4 and AC3 edit spec 14, which is CLOSED, and its citations into code are bare line numbers that
have drifted. Revise spec 68 so it builds from its own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-68.md`.

1. AC1 and its siblings: spell the check as `python tools/runtime/harness.py --check-targets`, wherever
   the spec runs it. State in §4 Evidence that at this base it refuses the six values S1 and S2 re-point,
   and no other value.
2. S4 and AC3: a CLOSED spec is never edited, so spec 14 is not edited at this unit's pass. Resolve this
   by the build method's fork rule, `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`:
   S4 states the corrected count in spec 68's own §4 Evidence, from `git grep -n 'to = ".claude/' -- '*kit.toml'`
   at this base, and spec 14 leaves Files touched. AC3 observes that count in spec 68 against that
   command's output. Record the fork in section 8 as a RESOLVED open question, in the form spec 14's F5 uses,
   naming this brief by its file stem.
3. S3: name the seam the five adopters unit 14 re-pointed already use, the `${GOV_SKILL_HOME:-.claude/skills}`
   default, citing one adopter by path and variable name. Name `tools/govkit/govkit.py#run_target_argv`,
   which exports `GOV_SKILL_HOME` to an adopter spawn. Keep S3's design as it is.
4. Re-cite every bare line citation the spec makes into code, a kit descriptor, an adopter or spec 14 as
   `path#symbol`, a section heading, or a blob-pinned line. Spec 14's S7 and S8 are cited by section, and
   govkit's token resolution by its function name.
5. Bump `rev-2` to `rev-3` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.

### Acceptance

Spec 68 reads rev-3. AC1 names `tools/runtime/harness.py --check-targets`. S4 and AC3 read spec 68's own
§4, and Files touched does not name spec 14. Section 8 holds the RESOLVED fork. No bare line citation into
code remains. Section 9 ends with the rev-3 line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec, spec 14's included. No status word moved, no unit added, retired or superseded. No
change to S1 to S3 or AC1 and AC2 beyond what items 1 to 4 state.

### Limitations

Write only spec 68. Commit nothing: the main loop commits, then dispatches unit 68.

### Reuse

Spec 14 rev-7's F5, the form of a fork resolved inside the spec.
