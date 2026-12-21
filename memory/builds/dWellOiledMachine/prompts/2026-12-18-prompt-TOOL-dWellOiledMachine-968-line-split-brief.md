**Serves:** journal TOOL-dWellOiledMachine-968
**Caused-by:** TOOL-dWellOiledMachine-968

# Brief: unit 968's hand-back — R4's unit cap admits a line split at a sentence boundary, and the three gaps it leaves are ruled

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 968's first pass (workflow run `wf_37555c0d-fff`, 2026-12-18) handed back without a commit. Its §4 migration rule R4 caps a
unit at 600 bytes (PINNED 2026-12-06) of whole lines, while AC5 and R7 let a prompt line change only as an R3 value line
or an R4 code span. Several of tier2-review's fixed prompt lines carry more fixed text than one unit holds: the builder
measured them over the suite's stubs at `2513c881`, and its trace is saved as
`C:/Temp/claude/s/555623870651/scratchpad/968/base.trace`, beside the probe that made it,
`C:/Temp/claude/s/555623870651/scratchpad/968/prompt-trace.js`. No build can hold R4, R7 and AC5 at once.

The main loop decided the fork by BUILD-METHOD M3 on 2026-12-18, option (a) of the three the hand-back named. A fixed prompt
line longer than R4's cap is split at a sentence boundary into consecutive units, and AC5 and R7 admit exactly that change.
§5 states the growth: one line per in-line value, plus one line per forced split. Option (b), raising the unit cap for
harness units, changes a governance constant its owner holds, which an unattended run may not do. Option (c), a unit
holding part of a line, changes spec 21's renderer, which spec 968's §3 excludes.

### Items

1. Revise spec 968's §4 migration rule so that R4 admits a sentence-boundary split where its cap forces one. AC5 and R7
   name that split as the third admitted change, and §5 states the growth. Keep the cap as `#BUDGET_BYTES` grades it.
2. Rule on the three gaps the hand-back named, each in §4 as a rule and in §8 as a resolved fork:
   - **(1)** A branch whose text holds a value renders its whole host line as its own section, so its value lines follow
     that line and never split it. The finder identity, the probe's diff key path, `keyDirHow`, the grades clause and
     the ` run=` value are the cases the builder found.
   - **(2)** The copy-marker closers (`ROUND>>>`, `TWIN>>>`, `WALK TABLE>>>`, `APPENDIX>>>`) keep their bytes, because the
     synthesis copies between them and the suite asserts them. State how such a unit is typed without changing a byte
     of the marker.
   - **(3)** The find and verify texts open with renderBrief's fragment. State how R3 admits the fragment's section
     before the units of the section around it.
3. Re-check AC4 to AC7 against the revised rule. Each must still name a command that can read red. Give each New arm its
   staging under the revision.
4. Read specs 969 to 973, which consume the rule through their edges. Where one restates R4, R7 or AC5's admitted
   changes, align it to the revision with one rev bump and one §9 line each. Leave a spec that only points at 968's §4
   as it is.

### Acceptance

- Spec 968 holds no rule that contradicts another rule or a criterion. A sentence-boundary split is the one change R4's
  cap adds, and AC5 admits it.
- Each of the three gaps has a rule in §4 and a resolved fork in §8, with its `options:` line and `admitted-by:`.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`
  each exit 0 on every spec written.

### Gates

The spec-token checker and hygiene check 12 over every spec written. No code is written, and no suite runs.

### Non-goals

- No change to spec 21's renderer, to `#BUDGET_BYTES`, or to any CLOSED spec (P19).
- No edit to `tools/`.
- No change to the prompts' wording beyond the forced splits and the value lines R3 already adds.

### Limitations

Write only specs 968 to 973 under `memory/builds/dWellOiledMachine/spec/`. Each status word stays DEFERRED. Do not
commit: the main loop commits them with their records.

### Reuse

Spec 968's own §4 evidence and its §8 F1 to F4 set the pattern. `tools/playbook/instruction_units.py#check_statement` and
`#BUDGET_BYTES` grade a unit's type and size.
