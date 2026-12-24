# Brief — aDatedDelegate: one fix pass after round 1 of the closing review

**Serves:** research TOOL-aDatedDelegate-1
**Caused-by:** TOOL-aDatedDelegate-1

## The prompt

> Fix a disagreement between two pieces of gov's landing machinery, in the `coding-governance` repo.

Those are the words of the session that started this one. The closing review,
`memory/builds/aDatedDelegate/reviews/2026-12-24-review-TOOL-aDatedDelegate-1-diff-review-round1.md`, found no blocker and
no high, four medium items and two low ones. A finding below a blocker is closed in a fix pass with a record and no unit
(TOOL-aCountedHours-17).

## The brief

### Goal

No form of a second `DELEGATES` assignment reads as a shorter list, and every rule of `read_delegates` has an arm that goes
red without it. Closes M1, M2, M3 and L1 whole, and M4 and L2 as far as this unit's own change reaches.

### Items

1. M1: `read_delegates` in `tools/govkit/govkit.py` counts every `DELEGATES=` or `DELEGATES+=` on a line that is no comment,
   wherever it stands on the line, as the review's fix spells it. The comment above the filter says so.
2. M1 and L1: the AC3 forms of `check_mint_verb` gain a good line followed by `[ -f x ] && DELEGATES=...`, one followed by
   `export DELEGATES=...`, and one followed by an indented assignment.
3. M2: two more cases with the same assertion on both verbs: `gate.sh` unlinked, and `gate.sh` holding a byte that is not
   UTF-8.
4. M3: the fixture creates the file above the repository that its third word names, so only the `..` rule passes it over.
5. M4: the guard of the `govkit selftest` row in `tools/govkit/registry.toml` gains `{prefix}/memory-tree/check-verdict-epoch.sh`
   and `{prefix}/check-spec-tokens.py`, and `tools/gate-legs.json` is rendered by `python tools/run-gates/leg_factory.py --write`.
6. L2: the `purpose` of the `kit epoch` row in the same registry says shipped or delegate bytes, rendered the same way.

### Acceptance

- Over the committed `govkit.py` of `04aeaa1041`, the two new mid-line forms go red and every other arm stays green.
- Over a scratch copy whose `except` branch returns an empty `why`, the two cases of item 3 go red.
- Over a scratch copy without the `..` test, the AC2 arms go red.
- Over the committed code, `check_mint_verb` and `check_own_delegates` called alone end with no failure.
- `check_selftest_guard_inputs`, called alone, no longer names `check-verdict-epoch.sh`.

### Gates

`govkit selftest`, by the functions named above, called alone · `lexicon naming predicates`.

### Non-goals

- The four older misses that `check_selftest_guard_inputs` names: `lexicon/kit.toml`, `runtime/dispatch.js`,
  `runtime/harnesses/claude-code.toml` and `unattended/resume-tick.sh`. They stood at the base and are reported.
- The same old wording in `tools/runtime/points.toml`, `tools/push-main.sh` and the two texts under `tools/run-gates/`. Each
  is another kit's, and a deviation record names them.

### Limitations

- `tools/gate-legs.json` is on the kickoff manifest's `watch:` line, so the commit must carry the manifest's re-stamp. The main
  session has already written it, with the L2 wording, into `memory/guides/SESSION-KICKOFF.md`: stage that file, do not edit it.
- Never run the whole `tools/govkit/selftest.py`. Bump no version. Do not touch `tools/push-main.sh`. No merge and no push.

### Reuse

The `for form, text in` loop of `check_mint_verb` and its two-verb assertion.

## Drawn from the session

> a shorter list with an empty `why`
— agent, the closing review's M1, 2026-12-24

## Owner confirmation

Asked: nothing. The session that started this one gave the whole task.
Answer: the task's own words, "Do not weaken the gate or drop the delegate without a recorded reason".
