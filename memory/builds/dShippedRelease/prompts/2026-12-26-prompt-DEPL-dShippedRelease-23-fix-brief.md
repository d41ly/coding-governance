# Fix brief: unit 23's budget row and its guarded path

**Serves:** research DEPL-dShippedRelease-23
**Caused-by:** DEPL-dShippedRelease-23

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `2ded29917a` and the builder's own return name the findings below.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-23`, which is built at `2ded29917a` and merged into the run's branch: repair the two findings below in one commit, and nothing else of the spec.

### Items

1. **`every held leg is budgeted, every budget row resolves` is red.** The row `loop item kind` of `tools/run-gates/selftest-budgets.txt` carries a `plants=` token three below what `tools/loop/loop_items.py#PLANTS` holds. Re-price it by the row's own proxy method, name this unit in it, and set the token. Do not time the suite.
2. **The new agent file is unguarded.** `tools/policy/guarded-paths.txt` needs the line `.claude/agents/gov-deployer.md`, in its place among the other agent files. The policy guard refused that line to the pass branch because it was not the run's branch, and you are on the run's branch. It asks for a staged change record whose Unit is `kit.policy`: write it through `build_records.py new change`, as `memory/builds/dBoundRoles/build/2026-11-22-build-TOOL-dBoundRoles-6-change-5.md` is written. If the guard still refuses, leave the line out, say its refusal word for word in your return, and route around nothing.

### Acceptance

The token equals `len(loop_items.PLANTS)`, read by import. The guard's own function reads the new file as guarded, or its refusal is in your return.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, and no kit's `adopt-*.sh --check`.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-23`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
