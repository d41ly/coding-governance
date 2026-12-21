**Serves:** log TOOL-dWellOiledMachine-13
**Caused-by:** TOOL-dWellOiledMachine-13

# gov-spec-writer handoff — TOOL-dWellOiledMachine-13

<!-- gov:handoff role=gov-spec-writer build=dWellOiledMachine unit=TOOL-dWellOiledMachine-13 item=- path=memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-2-spec-writer.md role-sha=f481a5bda682 task-sha=bcf1d9475b44 -->

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
### Practices at design

- [yagni] no extension point, option or layer the unit does not use
- [reuse] a kind's second instance extracts its factory
- [core] logic and authorization live in one core, each surface a thin adapter
- [contract] one source, generated copies, a parity gate against a live re-derivation
- [derive] status, counts, inventories and indexes are generated or declared
- [one-fact] each value has one owning source
- [gate] state what a gate does not check
- [class] a guard shares no state with what it guards
- [cost] declare a wall-clock ceiling for each suite
- [migrations] every migration is reversible
- [security] deny by default and give automation the narrowest grant
- [bound] a fan-out declares its bound
[/AGENTS.md#practices-at-design]

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-13 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-13.md
- brief: memory/builds/dWellOiledMachine/README.md
[/.claude/orientation-card.md]
[memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dWellOiledMachine`, unit `TOOL-dWellOiledMachine-13`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.

### framing:job

Revise the one spec that `brief:items` names so it builds from its own text at the base `brief:goal` describes. Do the six steps of `brief:items` in order. Hold to `brief:non-goals` and write within `allowance`.

Framed by: memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-1-prompt-writer.md task-sha=8cd125284757

### brief:prompt

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md@9f99151054e0 class=claimed -->

```
> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md@9f99151054e0 class=claimed -->

```
Unit 13 was specced at base 0689e7fa. Since then unit 20 built the point registry and its
`runtime points registry` leg, unit 22 bounded every point row's purpose, unit 16 moved `scan_secrets` into
`tools/runtime/redaction.py`, and unit 17 built `tools/runtime/grants.py#check_adapter_grant`, which grades
every `[[adapter]]` row. `python tools/check-spec-tokens.py --spec` reds spec 13 today: its files-touched
list names `tools/runtime/hosts.py`, which the `runtime points registry` leg guards, and its section 7 leg
line does not name that leg. Revise spec 13 so it builds from its own text at this base.
```

### brief:items

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md@9f99151054e0 class=claimed -->

```
The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-13.md`.

1. Section 7: append the `runtime points registry` leg to the leg line, so the spec-tokens guards join
   reads clean. Change nothing else on that line.
2. S3 and Edges: cite `scan_secrets` where it lives at this base, `tools/runtime/redaction.py#scan_secrets`,
   and state that the consumes-from edges on units 20 and 17 are built.
3. S1 and S2: state that S1's `[[point]]` row carries a string purpose within the byte bound
   `tools/runtime/points.py#check_points` enforces, and that S2's `[[adapter]]` rows pass
   `tools/runtime/grants.py#check_adapter_grant` as written. Keep S1's and S2's design as it is.
4. Re-cite every bare line citation the spec makes into code, the unattended kit's README or the policy
   catalogue, as `path#symbol`, a heading anchor, the catalogue key's own name, or a blob-pinned line.
5. Bump the spec's rev once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no
   finding.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md@9f99151054e0 class=claimed -->

```
Spec 13 reads one rev higher. Its section 7 leg line names `runtime points registry`. S3 cites
`redaction.py#scan_secrets`. S1 and S2 name the purpose bound and the grant check their rows pass. No bare
line citation into code remains. Section 9 ends with the new rev line, and both commands under Gates print
no finding.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md@9f99151054e0 class=claimed -->

```
`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-built-base-brief.md@9f99151054e0 class=claimed -->

```
No code. No other spec. No status word moved, no unit added, retired or superseded. Do not change the
design of S1 to S7, the acceptance criteria or the forks beyond what items 2 to 4 align with the code.
```

### task:reuse

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@9448a172dca4 class=claimed -->

```
each spec's §10 names its seam (reuse-scout records under build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a..d.md).
```

### card:route

<!-- gov:fact key=record:card/e60f74ec-91c8-4520-be9d-4395b8b3fc51@9448a172dca4 class=claimed -->

```
- build: dWellOiledMachine
- unit: TOOL-dWellOiledMachine-13 · spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-13.md
- brief: memory/builds/dWellOiledMachine/README.md
```

### framing:population

The single spec at the path in `card:route`. It is unit TOOL-dWellOiledMachine-13 and is the only unit you are handed.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:no-stop

The job is complete when every observation in `brief:acceptance` holds for spec 13. Both commands under `brief:gates` must print no finding over that spec. Then return the unit in `authored` in the shape `return` names.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dWellOiledMachine/prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-13-2-spec-writer.md]
