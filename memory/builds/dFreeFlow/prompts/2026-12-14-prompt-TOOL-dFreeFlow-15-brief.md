# TOOL-dFreeFlow-15 — positional grades a handed record's copy at its source, not in every handoff rendered from it

**Serves:** research TOOL-dFreeFlow-15
**Caused-by:** TOOL-dFreeFlow-13

## The prompt

TOOL-dFreeFlow-13's pass legs redded `positional` on four rendered handoffs, the prompt-writer and spec-writer
handoffs of TOOL-dFreeFlow-13 and -14. Each red is a citation the handoff copied, fenced, from the promotion
brief it was handed. The briefs are fixed at 7a24a8ef0; the handoffs cannot be: a spawned handoff is the record
of what its agent was sent, its marker pins the task's sha, and the next handoff's `Framed by:` line pins that
sha again. Adopted under `doc.build-method#m10-if-the-run-is-unattended` as a discovery of this run.

## The brief

### Goal

ADDED: `positional` grades a handed record's text where the record lives, never in the copy a rendered handoff
carries. A line inside the fenced block that a `<!-- gov:fact key=record:<path>@<blob> ... -->` line heads, in a
file under a build's `prompts/` folder whose first line is a `gov:handoff` marker, is not read as a file:line or
section citation, the way the symbol reader already reads only unfenced lines. The source record stays graded,
so the citation is still red exactly once, where it can be fixed.

### Items

1. The four handoffs `2026-12-14-prompt-TOOL-dFreeFlow-13-1-prompt-writer`, `-13-2-spec-writer`, `-14-1-prompt-writer` and
   `-14-2-spec-writer` stop redding `positional`, with no edit to them [planned TOOL-dFreeFlow-15]
2. A planted handoff whose handed block's source carries the same citation still reds once, at the source; a
   citation in the handoff outside every handed block still reds [planned TOOL-dFreeFlow-15]

### Acceptance

Definition of done: both items hold, the positional kit's own fixture or self-test plants each case, and its
docs state what the skip does not check. Testing criteria: `python tools/playbook/positional.py check` over the
tree at 7df155b76 reds the four handoffs and is green on them after; each new plant is observed red first at the
close.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suites of every kit touched, each run directly as its kit documents and outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`).

### Non-goals

- The `deviation.approval` and `deviation.gate` policy keys, dDeclaredLoop, and every other deferred chain build's roster or design.
- Any dClosedLoop design record, its spec, or its clause ids.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The spec audit, the closing review protocol and the prompt-writer cycle, except where unit 1 measures a clear drag and the build adds a unit for it.
- Gate ceilings, held self-tests, Claude Code itself, and other repositories.
