# Brief — aCountedHours: the closing review's fixes to the two-line start and the frame command

**Serves:** research TOOL-aCountedHours-29 TOOL-aCountedHours-30
**Caused-by:** TOOL-aCountedHours-25

## The prompt

> Build a prompt-writer fix first. But what's with the rest of the proposed fixes?

— the owner, 2026-12-22. The closing diff review of units 25 to 27 confirmed 12 items, and these two units repair them.

## The brief

### Goal

Every confirmed item of `memory/builds/aCountedHours/reviews/2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1.md` is repaired: H1 to H3, M1 to M6, L1 and L2, L3.
That report holds each item's place, defect, fix and gate. Read it whole. Where a fix is judged
INSTANCE-ONLY, build the class-level fix the report gives beside it.

### Items

1. **TOOL-aCountedHours-29, order 4, Tier-2. The hook side, in `tools/hooks/` alone.** Items H1, H2, M1, M5, L3.
   - H1: `checkFrameCaller` admits a `gov-prompt-writer` only where the work order named after `frame` is
     the one its own transcript opens with, path and marker line both, and refuses where that transcript
     cannot be read. Reuse the lookup `readWorkOrderAllowance` already makes. The report also proposes
     refusing `handoff.py render` to a prompt writer. Take that part only if the binding leaves a route
     open, and say in the spec which.
   - H2: recognise each launch form the report lists, by its five class-level steps, and keep the `grep`
     near-miss admitted. Any form left out is named in the header's list of escapes.
   - M1: the two guards read the marker line's ending alike, and a prompt holding one marker and no
     `## Task` line fails closed.
   - M5, L3: the rows the report asks for.
2. **TOOL-aCountedHours-30, order 5, Tier-2. The renderer side, in `tools/roles/` and the texts it feeds.**
   Items H3, M2, M3, M4, M6, L1, L2.
   - H3: `input:spec-drift` is filled only for a destination whose `writes` is `product`. Inside the block, the
     commits of the spec's own unit, and the deletions they made, stand under their own heading and are never
     staleness. The role text says so inside its budget, by replacing words.
   - M2: every printed or documented spawn command carries `--part pointer`, and a standing check counts the
     commands it read.
   - M3, M4, M6, L2: each row the report asks for, able to fail for the defect it names.
   - L1: the kit README says what `derive_destination_args` really records.

### Acceptance

- A prompt writer naming another prompt writer's valid work order is refused, and its own is admitted.
- Each launch form in H2 is refused to `gov-builder` and to the main session.
- A framing for `gov-spec-writer` over a drifted spec carries no drift block. One for `gov-builder` does, and
  the unit's own commits are not under `gone since` or among the commits counted as drift.
- Each new row is seen red on the staged break the report names, by a direct check.

### Gates

`scratch-guard self-test` · `spawn-guard self-test` · `roles render selftest` · `roles catalogue` ·
`roles render wiring` · `roles adopter self-test` · `memory hygiene`. The full bar runs once, at the end.

### Non-goals

- Any new feature. A behaviour the report does not name stays as it is.
- The harness route, `prompts.author` and its default.
- Folding the deviation records of units 25 to 27, which the main loop does after both units.
- Closing the escapes the header already names: a renamed copy, or a verb assembled at run time.

### Limitations

- The branch of dFurnishedOrders changes `handoff.py`, `spawn-guard.js`, `roles_lib.py` and every role file, and is
  not merged. Edits to shared functions stay small.
- The `gov-prompt-writer` block measures 6102 of its 6144 bytes (PINNED 2026-12-22).
- A fixture repository goes under %TEMP%, never in the worktree.

### Reuse

- `tools/hooks/scratch-guard.js`: `scanCommandHeads`, `readWorkOrderAllowance`, `readPointedTask`, the `SG7_PRELOAD` rows.
- `tools/roles/render_agents.py`: `check_frame_cases`, `check_orienting_arm`, `check_frame_arm`.
- Classes: `caller-checked-but-not-its-argument`, `command-guard-reads-one-spelling`, `own-commit-read-as-drift`,
  `remedy-offered-before-the-check-that-refuses-it`, `observed-by-claim-no-arm-discharges`.
- Recall terms used: spawn guard, frame, prompt-writer, marker, task-sha, write allowance, spec drift, scanCommandHeads.

## Owner confirmation

Asked: Should the specs get an adversarial review before any code is written?
Answer: No, go straight to code
