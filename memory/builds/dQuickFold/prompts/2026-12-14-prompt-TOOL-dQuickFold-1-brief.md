# Brief — dQuickFold: a fold verb with no agent, the prompt writer's hand-back read, and pinned-facts in the spec writer's gates

**Serves:** research TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4
**Caused-by:** TOOL-dQuickFold-1

## The prompt

> # the spec writer fold session's brief, handed off from dFreeFlow
>
> **Serves:** research TOOL-dFreeFlow-1
> **Caused-by:** TOOL-dFreeFlow-1
>
> ## The prompt
>
> Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that cuts the ceremony around mechanical spec folds and the prompt-writer hand-back, and makes the spec writer catch the pinned-facts reds its folds keep producing.
>
> ## The brief
>
> ### Goal
>
> A build that cuts the ceremony around mechanical spec folds and the prompt-writer hand-back, and makes the spec writer catch the pinned-facts reds its folds keep producing.
>
> ### Items
>
> Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
> - Folding one editorial deviation record into a CLOSED spec (one rev bump, one section 9 line, no other text) took a fold record, a gov-prompt-writer, a gov-spec-writer, a card re-route and a plain-text retry: about 4 minutes and 58k tokens (prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold-3.md, -3-7-prompt-writer.md, -3-8-spec-writer.md).
> - Every gov-prompt-writer this run handed back through the harness's hand-back tool, which leaves no plain-text return, so `handoff.py render --framed-by <agent>` failed until the agent was messaged to repeat its return. It happened at every prompt-writer spawn of the run.
> - Spec-writer folds redded the pinned-facts leg twice, on spec 3's rev-4 figures and on unit 14's ledger, because the spec writer's three gates do not include pinned-facts.
>
> Items:
> 1. A deterministic verb, e.g. `build_records.py fold <record>`, performs an editorial or additive fold: the header rev bump and the section 9 line naming the record by its file stem, refusing when the record's `Departs from` section would need rewriting. The spec writer is spawned only for a fold that rewrites a section. The unattended unit harness's fold path calls the verb first.
> 2. `handoff.py --framed-by` reads the agent's return from its subagent transcript when the hand-back left no plain text (the kit's `agent-return` reader already finds the transcript).
> 3. pinned-facts joins the spec writer's gates, in its role text and in scratch-guard.js's role-gate arm.
>
> Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns tools/roles/agents/gov-spec-writer.agent.md, tools/roles/handoff.py, tools/hooks/scratch-guard.js, tools/memory-tree/build_records.py and tools/workflows/unattended-unit.js. The bar-and-suites session also edits the roles kit (two other role descriptions and adopt-roles.test.sh) and tools/unattended/; touch neither, and where both of you change a generated file (AGENTS.md, .claude/agents/, .claude/roles.json), re-render it at reconcile rather than merging it. Land through tools/push-main.sh; the lander serializes landings.
>
> ### Acceptance
>
> a fixture fold of an editorial record commits with no agent spawned and leaves the spec identical to what the spec writer produced in dFreeFlow's fold-3; a fixture prompt-writer return given only through a hand-back renders under --framed-by; a fold leaving an unpinned figure is refused by the spec writer's own gates; each seen red on main first; full bar green at the push boundary; landed through tools/push-main.sh.
>
> ### Gates
>
> The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.
>
> ### Non-goals
>
> the deviation record grammar, the deviation join, the spec audit, the closing review protocol, and removing the spec writer from section-rewriting folds.

The prompt arrived as the `--prompt` value of `/unattended`, a path: `memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-session-spec-writer-fold.md` on branch `branch/silly-heisenberg-a9d159`, read in the worktree `vigilant-einstein-2d0f7d`. Its bytes are quoted above.

## Placement

request: ed618d09a05d
placed-utc: 2026-12-14T13:59:33Z
disposition: new
build: dQuickFold
playbook: none
reason: The request asks to open and run a new unattended build with its own goal (a no-agent fold verb, the prompt-writer hand-back read, pinned-facts in the spec writer's gates); dFreeFlow, where the problem came from, has already landed, and the
evidence: .git/requests/ed618d09a05d.md:8-8 — the request opens a build (request.py key over it prints ed618d09a05d); .git/requests/ed618d09a05d.md:30-32 — acceptance is fixtures seen red on main, the full bar green and a landing through push-mai
observations: 4
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
A mechanical spec fold, an editorial or additive deviation record's rev bump and section 9 line, is done by a deterministic `build_records.py` verb with no agent spawned, and the unit harness's fold order calls it first; `handoff.py` reads a prompt writer's return off its hand-back when it left no plain text; and the spec writer's own gates include pinned-facts.

### Items
1. A deterministic verb, `build_records.py fold <record>`, performs an editorial or additive fold: the header rev bump and the section 9 line naming the record by its file stem, refusing when the record's `Departs from` section would need rewriting [planned TOOL-dQuickFold-1]
2. The unattended unit harness's fold order calls that verb first, and spawns the spec writer only for a fold the verb refuses [planned TOOL-dQuickFold-2]
3. `handoff.py --framed-by` reads the agent's return from its subagent transcript when the hand-back left no plain text: the `SubagentHandback` tool call's `message` is the return [planned TOOL-dQuickFold-3]
4. pinned-facts joins the spec writer's gates, in its role text and in the role-gate arm's allowlist that scratch-guard.js reads [planned TOOL-dQuickFold-4]

### Acceptance
Definition of done:
- D1 A fixture fold of dFreeFlow's editorial deviation record 15 against TOOL-dFreeFlow-3 at rev-4 commits with no agent spawned and leaves the spec identical to the spec writer's fold-3 output at `103e3e831`, the generated records region apart.
- D2 The verb refuses a record whose `Departs from` sections would need rewriting, naming the record and that the spec writer folds it; it never edits a section body.
- D3 The unit harness's fold order names the verb first, and the spec writer's render only for the verb's refusal.
- D4 A fixture prompt-writer transcript whose last assistant turn is a `SubagentHandback` call with no text renders under `handoff.py render --framed-by <id>`; the same fixture is refused on main.
- D5 The spec writer's gates name the leg pinned-facts runs in, its role text tells it to run pinned-facts over each spec it writes, and the role-gate arm admits that run for `gov-spec-writer`, refusing it on main; a fold leaving an unpinned figure is red under the spec writer's own gates.
- D6 Kit READMEs and `help/` pages for each changed surface are current.

Testing criteria: each of D1, D2, D4 and D5 observed red on main first, then green; the full bar green at the push boundary; landed through `tools/push-main.sh`.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals
- The deviation record grammar, the deviation join, the spec audit and the closing review protocol.
- Removing the spec writer from section-rewriting folds.
- The roles kit's `adopt-roles.test.sh` and the role files the bar-and-suites session edits, and `tools/unattended/`.
- A new gate manifest row.

### Limitations
- File ownership is exclusive across four sibling sessions: this build writes `tools/roles/agents/gov-spec-writer.agent.md`, `tools/roles/handoff.py`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/build_records.py` and `tools/workflows/unattended-unit.js`, plus its kits' READMEs, `help/` pages and its own build folder; generated files both sides change (`AGENTS.md`, `.claude/agents/`, `.claude/roles.json`) are re-rendered at reconcile, never merged.
- The spec writer's role carries a byte budget the roles checker grades; its text change stays inside it or its spec says how the budget moves.
- The role-gate arm reads a role's allowlist from the role index, which renders from the role's `gates:` field, and a `gates:` name must be a gate manifest leg name.
- Landing is serialized by the lander, one sibling at a time.

### Reuse
- Seams: `tools/memory-tree/build_records.py` (`read_record`, `write_record`, the `deviation` kind and its closed `Hand-off` set), `tools/workflows/unattended-unit.js` (the `fold` order, TOOL-dFreeFlow-3 S4), `tools/roles/handoff.py` (`load_agent_transcript`, the one walk every reader of an agent transcript takes; `read_framing`), `tools/hooks/scratch-guard.js` (`checkRoleGate`, `checkGateLeg`), `tools/roles/roles_lib.py` (`check_gate_names`), `tools/playbook/writing_practice.py check pinned-facts`.
- Records: TOOL-dFreeFlow-3, TOOL-dFreeFlow-14, TOOL-dBoundRoles-4, TOOL-dBoundRoles-43, TOOL-aOrientedCast-11.
- Recall terms used: `fold deviation record spec rev bump section 9 revision log spec writer FOLD`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
