# Brief — dSummedRow: a ledger row both sides changed merges by its direction's declared rule, or conflicts

**Serves:** research TOOL-dSummedRow-1 TOOL-dSummedRow-2
**Caused-by:** TOOL-dSummedRow-1

## The prompt

> Fix the row-merge driver bug in coding-governance: `bash tools/memory-tree/merge-rows.sh` (wired as `merge.rows.driver`, routed by `.gitattributes` `merge=rows`, for example `memory/project/shell-role.txt`) kept one side's value when BOTH branches had raised the same registry row, and reported "0 row conflicts". Seen on node d, 2026-12-21, when dLightToll landed onto origin/main 7ed4584d: dSettledFork had raised the `unattended.test.sh` row to 18422 and dLightToll's branch added 25 lines on top of its 17914. The driver kept the branch's 17914 alone, and main's 18422 was lost. Only the bar caught it, and only because the kept value was too low; a kept value too high would have passed silently. The evidence is in `memory/builds/dLightToll/build/2026-12-21-build-TOOL-dLightToll-5-widen-11.md` and dLightToll's red-fix records.
>
> Done looks like this:
> - A row both sides changed never merges silently. The driver either reconciles it by a rule the registry declares, for example taking the max for a ceiling, or reports it as a row conflict and fails the merge.
> - Its suite has a fixture for both sides raising one row, seen red on the current driver first, and the class is gated per the charter's [class] and [left-shift] practices.
> - Every `merge=rows` registry is checked to have the right reconcile rule.
>
> This edits a shipped kit, so it is Tier-2. Open it as an unattended build through `/session-kickoff` and `/unattended --prompt`, land it with `GATE_JOBS=1 bash tools/push-main.sh` (on node d only one full bar may run at a time; check no other bar is running first), and report the landing.

The prompt arrived from the coordinating session as this session's task, recorded with `--request` as 6677f4ffb12d.

## Placement

request: 6677f4ffb12d
placed-utc: 2026-12-21T22:34:58Z
disposition: new
build: dSummedRow
playbook: none
reason: the owner's prompt asks for a new unattended Tier-2 build to fix the merge-rows ledger both-changed rule; no live build covers merge-rows, and the draft build dSummedRow holds this prompt verbatim under its brief's "## The prompt"
evidence: memory/builds/dSummedRow/prompts/2026-12-22-prompt-TOOL-dSummedRow-1-brief.md:6-17 — the owner's prompt and its request key 6677f4ffb12d; memory/builds/dSummedRow/prompts/2026-12-22-prompt-TOOL-dSummedRow-1-brief.md:15-15 — open as an u
observations: 2
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
A baseline ledger row both sides of a merge changed resolves by the reconcile rule its declared direction maps to, named on the driver's audit line, or is a row conflict that fails the merge; and a gate leg reds any `merge=rows` registry, or any ledger direction, that has no reconcile rule.

### Items
1. The driver kept one side's count when both branches raised the same `shell-role` row and reported no row conflict; a row both sides changed must reconcile by a declared rule or conflict, with a fixture for both sides raising one row seen red on the current driver first [planned TOOL-dSummedRow-1]
2. Every `merge=rows` registry is checked to have the right reconcile rule, and the class is gated per the charter's [class] and [left-shift] practices [planned TOOL-dSummedRow-2]
3. Land with `GATE_JOBS=1 bash tools/push-main.sh` after checking no other bar runs on node d, and report the landing [planned TOOL-dSummedRow-1 TOOL-dSummedRow-2]

### Acceptance
- A1 A ledger fixture where `%O` holds a shrink-only row at 17889, `%A` at 18422 and `%B` at 17914 merges to 18447 with `%A`'s sha and disposition, and the audit line counts one row reconciled by sum; at BASE the same fixture keeps 17914 and the audit line reads 0 row conflicts (seen red first).
- A2 Both sides lowering one shrink-only row from 5 to 2 and to 3 merges to 0; a row whose net change is zero with differing fields, and a row both sides added with differing counts, are row conflicts and the driver exits 1.
- A3 Under `ceiling` both sides lowering keeps the lower count; either side raising is a row conflict. Under `append-only` any both-changed row is a row conflict. `declared-set` reconciles by sum.
- A4 `merge-rows.py --check` reds when the rule table lacks a direction the ledger factory declares, or names one it does not, and when a tracked `merge=rows` ledger home's header names a direction with no rule; over the real tree it is green and names the count of registries it graded by class.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary through `GATE_JOBS=1 bash tools/push-main.sh`; the merge-rows suite run directly as the kit documents, outside any pass. The held self-tests are not run (no `GATE_SELFTESTS=1`) without the owner's typed `slow suites:` line, and any owed is named.

### Non-goals
- The generic bullet plane's both-changed rule, already a row conflict, and the instruction-manifest table envelope.
- `memory/project/code-purpose-pending.txt`, its `merge=ours` driver and `tools/push-main.sh`, which a sibling build owns.
- Re-measuring a ledger inside the driver: a merge driver reads three blobs and writes one.
- Changing the ledger header grammar or the `[[ledger]]` registration fields.

### Limitations
- Both units edit the shipped memory-tree kit, so both are Tier-2 and bump its version.
- The rule table is declared once, in the driver, keyed by the factory's `DIRECTIONS`; no second spelling.
- A sum is exact for a measured line count when the text merges cleanly, and a wrong sum reds the bar's exact count compare loudly, never silently.

### Reuse
- The seams: `tools/memory-tree/merge-rows.py` `resolve_rows` and `_resolve_lower_count` (the ledger rule this replaces), `check_ledger` and `build_ledger_plane` (the ledger class), `cmd_check` (the `--check` leg this extends), `tools/lib/legacy_ledger.py` `DIRECTIONS`, `parse_header` and `compare_counts` (the directions and what each compares), and `tools/memory-tree/merge-rows.test.sh` arms 1l and 1m.
- Records: `TOOL-dWitnessedBar-13` (the ledger merge class, "drained beats carried, the lower count wins"), `TOOL-dWitnessedBar-51` S31 (add/add lower count), `TOOL-dEarlyVerdict-7` (the `count = "measured"` kind shell-role declares), `TOOL-aHonedLegs-10`.
- Recall terms used: `merge-rows ledger lower count wins drained beats carried widen shell-role row conflict`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
