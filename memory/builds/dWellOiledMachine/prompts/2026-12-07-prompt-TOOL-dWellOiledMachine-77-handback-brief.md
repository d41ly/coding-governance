**Serves:** journal TOOL-dWellOiledMachine-77
**Caused-by:** TOOL-dWellOiledMachine-77

# Brief: dWellOiledMachine's build run amends spec 77 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 77's builder handed the unit back before any edit (run wf_3adcdb3a-dce): S4 and AC4 make the pass edit spec 12,
which went CLOSED at `ea0f78762` after spec 77 was aligned. A CLOSED spec is frozen (BUILD-METHOD M4), and the
builder role may move only the status and date cells of the spec its card routes (`tools/hooks/scratch-guard.js`,
its role arm). Amend spec 77 so every part of it is buildable by its own pass, with the corrected security line
carried where that pass can write it.

### Items

1. S4: the corrected security line moves off spec 12. State S1's rule and its limit (a headless session a person
   starts by hand, outside every launcher, binds `owner: yes`, since that person is the owner) in spec 77's own §5
   risks line, and have S5's `help/runtime.md` session-binding section carry the limit beside the `machine` value.
   S4 no longer edits spec 12; finding 63 is closed by this unit's own pass.
2. AC4: re-point it to an observation this pass makes, a grep of `help/runtime.md` for the limit's line, with its
   red the page naming no limit.
3. §4 Files touched: drop `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-12.md`; add
   `memory/map/generated/symbols.json` (the gen_map re-render, since S1's fixture plant adds a symbol).
4. S1: name `tools/runtime/session_binding.py#FIELD_CHECKS` as gaining `machine` for the `owner` field, and cite
   `bind` by its symbol at HEAD, `tools/runtime/session_binding.py#run_bind`, which unit 12 built.
5. §4 Evidence: the tick's launcher is four statements and S2 makes it five; S2 also re-counts the launcher's own
   comment in `tools/unattended/resume-tick.sh` (its `# THE LAUNCHER: four statements` line). Add
   `tools/runtime/act.py#build_act_launch` to the population as a `launch_act` caller that carries `GOV_ACT`, so
   the verdict is unchanged.
6. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
7. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number; pin every figure
   with (PINNED 2026-12-07) or DERIVED.
8. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 77 reads one revision higher with S4 carried in its own §5 and in S5's page section, AC4 observing
`help/runtime.md`, spec 12 out of Files touched and `memory/map/generated/symbols.json` in it, S1 naming
`FIELD_CHECKS` and `run_bind`, §4 Evidence re-counted with `build_act_launch` in the population, and both commands
under Gates printing no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 77. No change to its design beyond where S4's line lands and the folds named here.
