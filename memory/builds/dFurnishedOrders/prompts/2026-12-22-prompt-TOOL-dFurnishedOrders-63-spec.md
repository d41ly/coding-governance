# Spec: a refused commit reaches the refusal journal

**Serves:** research TOOL-dFurnishedOrders-63
**Caused-by:** TOOL-dFurnishedOrders-13

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The unit is an adoption under the unattended protocol's adoption rule: the run found the defect while building unit TOOL-dFurnishedOrders-13, and recorded it with `--rescope --act add`.

## The brief

### Goal

SPEC: write `memory/builds/dFurnishedOrders/spec/2026-12-22-spec-TOOL-dFurnishedOrders-63.md`, a micro-spec for one mechanical fix in `.githooks/commit-msg`.

What was seen: unit 13's first commit was refused by the unattended driver's commit check, and the hook also printed `load_python: command not found`. `write_refusal_exit` calls `load_python`, and the driver's refusal calls `write_refusal_exit check-commit 1` before the hook reaches the line that defines `load_python`. The call fails, so the refusal is never handed to `breaker.py refusal`, while the commit is still refused. The hook got its journal in TOOL-dWellOiledMachine-49.

### Items

1. Scope is that ordering defect: whatever a refusing exit needs is defined before the first refusing exit. The refusal's exit status and its printed text stay as they are.
2. Name every refusing exit of the hook and which side of the definition it sits on today, each cited by symbol, so the fix covers the class and not the one exit seen.
3. The acceptance observes a refusal by the driver's check, in a scratch repository, reaching the journal, and names the command. Name the suite that already covers this hook for the new arm; the arm is declared on a `New arm:` line and runs at the close.
4. The status line follows the build's other specs: INPROGRESS never, OPEN state as the spec format spells it, streams tooling, order 34, node a. `**Carries:**` is what the spec format states for a unit that carries no clause.
5. Edit the one spec file only, commit nothing and render no index: the main loop does both. Another unit is building in this same tree, so read committed code only, with `git show HEAD:<path>`.

### Acceptance

The spec passes `check-spec-tokens.py --spec`, memory hygiene's check 12 and the writing-practice leg, holds every section its tier requires, and leaves no open fork.

### Gates

None in the pass beyond the role's four. The bar runs once, at the close.

### Non-goals

No code, no other spec, no change to `breaker.py`, to the driver's check or to any other hook.

### Limitations

Items 4 and 5.
