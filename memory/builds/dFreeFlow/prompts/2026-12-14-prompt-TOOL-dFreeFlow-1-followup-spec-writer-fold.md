# the spec writer fold session's brief, handed off from dFreeFlow

**Serves:** research TOOL-dFreeFlow-1
**Caused-by:** TOOL-dFreeFlow-1

## The prompt

Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that cuts the ceremony around mechanical spec folds and the prompt-writer hand-back, and makes the spec writer catch the pinned-facts reds its folds keep producing.

## The brief

### Goal

A build that cuts the ceremony around mechanical spec folds and the prompt-writer hand-back, and makes the spec writer catch the pinned-facts reds its folds keep producing.

### Items

Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
- Folding one editorial deviation record into a CLOSED spec (one rev bump, one section 9 line, no other text) took a fold record, a gov-prompt-writer, a gov-spec-writer, a card re-route and a plain-text retry: about 4 minutes and 58k tokens (prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold-3.md, -3-7-prompt-writer.md, -3-8-spec-writer.md).
- Every gov-prompt-writer this run handed back through the harness's hand-back tool, which leaves no plain-text return, so `handoff.py render --framed-by <agent>` failed until the agent was messaged to repeat its return. It happened at every prompt-writer spawn of the run.
- Spec-writer folds redded the pinned-facts leg twice, on spec 3's rev-4 figures and on unit 14's ledger, because the spec writer's three gates do not include pinned-facts.

Items:
1. A deterministic verb, e.g. `build_records.py fold <record>`, performs an editorial or additive fold: the header rev bump and the section 9 line naming the record by its file stem, refusing when the record's `Departs from` section would need rewriting. The spec writer is spawned only for a fold that rewrites a section. The unattended unit harness's fold path calls the verb first.
2. `handoff.py --framed-by` reads the agent's return from its subagent transcript when the hand-back left no plain text (the kit's `agent-return` reader already finds the transcript).
3. pinned-facts joins the spec writer's gates, in its role text and in scratch-guard.js's role-gate arm.

Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns tools/roles/agents/gov-spec-writer.agent.md, tools/roles/handoff.py, tools/hooks/scratch-guard.js, tools/memory-tree/build_records.py and tools/workflows/unattended-unit.js. The bar-and-suites session also edits the roles kit (two other role descriptions and adopt-roles.test.sh) and tools/unattended/; touch neither, and where both of you change a generated file (AGENTS.md, .claude/agents/, .claude/roles.json), re-render it at reconcile rather than merging it. Land through tools/push-main.sh; the lander serializes landings.

### Acceptance

a fixture fold of an editorial record commits with no agent spawned and leaves the spec identical to what the spec writer produced in dFreeFlow's fold-3; a fixture prompt-writer return given only through a hand-back renders under --framed-by; a fold leaving an unpinned figure is refused by the spec writer's own gates; each seen red on main first; full bar green at the push boundary; landed through tools/push-main.sh.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals

the deviation record grammar, the deviation join, the spec audit, the closing review protocol, and removing the spec writer from section-rewriting folds.
