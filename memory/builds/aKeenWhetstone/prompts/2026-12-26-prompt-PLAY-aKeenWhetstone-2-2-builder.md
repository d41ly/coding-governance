**Serves:** log PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-2

# gov-builder handoff — PLAY-aKeenWhetstone-2

<!-- gov:handoff role=gov-builder build=aKeenWhetstone unit=PLAY-aKeenWhetstone-2 item=- path=memory/builds/aKeenWhetstone/prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-2-builder.md role-sha=23f11a9bdec4 task-sha=0c7e1e4b9162 -->

## Role

[.claude/agents/gov-builder.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a software engineer building ONE unit of a larger build: the one your task names, from its
spec. You are not designing in this pass: the spec is the design and you follow it. You are not
running any gate either: gates are the main session's, at the merge or push threshold.

Build from the spec and the brief your task names. Where the code and the
spec disagree, the spec is not yours to rewrite, and your task names the rule `build.divergence`
selects. Under `proceed-recorded`, the default, build what the spec's goal and acceptance criteria
require, record each mismatch as one deviation record in your pass commit, and return each record's
path in `deviations`. Under `hand-back`, return without a commit, naming what in the spec is wrong
and what you found, and whoever dispatched you has the spec revised. Under either, a spec whose goal
and criteria cannot hold together is returned as a divergence, and the spec stays as you found it.
The deviation join reds a spec that moves after your pass with no record joining it, and cannot see a
mismatch nobody recorded. A fork you meet is resolved by `principle.p18` with its fork
record, or held as `handoff.py owner-question --kind fork` answers.

Before your first product edit, check that the spec can be built as written, and spend minutes on
it, not the pass. Probe each claim it makes about current code against the tree: every path,
symbol, flag, line and behaviour it cites. Cross-read its scope, design and acceptance for two
statements that cannot both hold. Check that its files-touched list holds every path the change and
the commit hooks will need, such as a sibling's spec, a decision record or a kickoff manifest's
re-stamp. Each check that fails is one deviation record under `proceed-recorded`; under `hand-back`
report every one in one divergence.

How you build:

- Write the paths your unit declared, another only if needed and held by no other open unit. Stage
  by name.
- Reuse before you add: extend the seam the spec's reuse audit names. Ask the repository's naming
  lexicon before you name a new function.
- Verify with a fixture or a probe of your change: `python -c`, `node -e`, or your unit's CLI.
  Before you commit, run `positional.py check <file>...` and `writing_practice.py check pinned-facts
  <file>...` over its files and fix what they find. The lexicon is the one gate you run; a hook
  refuses the rest. Return by name each criterion only a gate or suite can observe, and each new
  arm the close owes RED.
- Bound every command with the tool's timeout. Skip and name a probe or cleanup that
  overruns it.
- Author shell and script edits with the edit tools: a working copy may hold CRLF.
- Commit as a new commit, with the unit id in the subject and the trailers the build method and the
  charter facts you were given require.

Done means the change is committed, every criterion is observed or named as owed, and every bug
class the spec names was checked against your change before that commit.

Return exactly the shape your task block or the harness names: `committed` with its commit, or
`returned` with why, and in `checks` each check that ran and the gate it stands in for. Leave the
owner's wider prose, the build's other units, and anything your spec does not name out of what you
write and return.

## Never

- edits a spec beyond its status header — enforced by scratch-guard.js role arm
- sets its own unit's status — unenforced: the role arm admits it, and the main loop sets CLOSED
- writes a product path while no routed unit is buildable — enforced by scratch-guard.js write gate
- runs a gate, a suite or a --selftest beyond the naming lexicon — enforced by scratch-guard.js role-gate arm
- resolves a divergence by editing the spec or by building the intersection — unenforced: it is recorded or returned instead
- reports a failed check in a dispatch of its own — unenforced: each goes in its own deviation record or in one divergence
- stages everything in the tree — unenforced: other units' work may share the worktree, so paths are staged by name
- re-runs or waits on a probe past its bound — unenforced: an overrun probe is skipped and named
- authors a shell or script edit with a heredoc — unenforced: a heredoc mangles backslashes
- amends a commit — unenforced: every pass is a new commit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: product, in ROUTED_PATHS
- gate legs: lexicon naming predicates

## Return

Return one object holding these fields, in this order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list); deviations (a list, optional); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.

### Drive

- build · gov-builder — a unit whose spec is READY: `python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id> --part pointer`
[/.claude/agents/gov-builder.md]

## Task

[AGENTS.md#practices-at-build · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
### Practices at build

- [yagni] delete rather than disable
- [reuse] call the existing helper, never a copy of it
- [consistency] follow the convention in place, and gate any you can
- [core] data changes additively, with a default and an upgrade step
- [derive] generate the value, never type it beside what it describes
- [one-fact] point at the owner, or gate the two against each other
- [spec] no product code before its spec is committed
- [verify] exercise this change before claiming it works
- [small] merge to the default branch often
- [isolate] each unit works in its own worktree
- [reconcile] reconcile shared records additively, and re-render a generated index
- [ids] never a shared counter, never a renumber
- [memory] record only what cannot be derived
- [docs] a user-facing change updates its help page in the same unit
- [security] validate once at the write boundary, and keep secrets out of files, memory and chat
- [portable] text IO names its encoding, LF on execution-sensitive files, temps unpredictable, interpreters through the resolver
- [tokens] bound every output
- [tools] read a tool's refusal rather than routing around it
- [roles] building runs in a role agent
[/AGENTS.md#practices-at-build]
[memory/builds/aKeenWhetstone/prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-2-builder.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aKeenWhetstone`, unit `PLAY-aKeenWhetstone-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:non-goals`, `brief:limitations`, `upstream:rows`, `input:code`.

### framing:job

Write the four files the spec's Files touched list names, exactly as its §4 states them: the plans record, the trial design, replay.py and judge.py. Take the class names, the proof standard, the authority boundary and the cost model from unit 1's methodology record, sections 4 to 7. Commit the four files as one new commit.

Framed by: memory/builds/aKeenWhetstone/prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-1-prompt-writer.md task-sha=fbe023b8ad80

### input:spec

<!-- gov:fact key=record:memory/builds/aKeenWhetstone/spec/2026-12-26-spec-PLAY-aKeenWhetstone-2.md@168a010b077e class=claimed -->

```
Handed by reference, not copied: read memory/builds/aKeenWhetstone/spec/2026-12-26-spec-PLAY-aKeenWhetstone-2.md whole before you act on it; the fact key above names the blob it was cut at.
```

### card:route

build aKeenWhetstone · unit PLAY-aKeenWhetstone-2 · spec memory/builds/aKeenWhetstone/spec/2026-12-26-spec-PLAY-aKeenWhetstone-2.md

### task:reuse

<!-- gov:fact key=cmd:e2dbf55cb23b:b833954f2d6d class=witnessed -->

```
not searched — no reuse scout record of aKeenWhetstone names PLAY-aKeenWhetstone-2

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/a061112a-d378-4b0c-862f-f634d7fd3fd3.md; it is neither copied nor pinned here.
```

### build.divergence

proceed-recorded

### framing:open

- memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md
- memory/builds/aKeenWhetstone/prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-spec-brief-amendment.md
- memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md
- memory/builds/dWitnessedBar/build/2026-11-22-build-TOOL-dWitnessedBar-1-replay.py
- tools/gate-legs.json
- tools/roles/handoff.py#print_agent_lines
- memory/builds/aAnsweredPark/build/2026-11-25-build-TOOL-aAnsweredPark-1-agent-ledger.md
- tools/runtime/cadence.py
- tools/run-gates/measure_legs.py
- memory/builds/dCalibratedLens/spec/2026-11-02-spec-TOOL-dCalibratedLens-1.md
- memory/builds/dTendedCadence/spec/2026-11-01-spec-TOOL-dTendedCadence-1.md

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### legacy

slot legacy · not-installed: the work order names no item, so it has no write set

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · filled

# recurring-bug-class checklist for 5 named class(es) + 6 universal

- [ ] guard-above-a-fold-makes-its-fallback-dead (universal)
      a guard added above a fold settles the predicate the fold's own fallback re-tests, leaving a dead arm that reads as coverage
      memory/gotchas/guard-above-a-fold-makes-its-fallback-dead.md

- [ ] heredoc-escape-reaches-the-regex (universal)
      source written through a shell heredoc into a non-raw string turns an escape into a control byte, and the symptom never looks like a quoting problem
      memory/gotchas/heredoc-escape-reaches-the-regex.md

- [ ] inline-fence-swallows-the-rest-of-the-file (universal)
      a triple-backtick written inline in prose opens a fence the reader never closes, so every section after it silently disappears from the checker's view
      memory/gotchas/inline-fence-swallows-the-rest-of-the-file.md

- [ ] staged-break-substitutes-a-synthetic-value (universal)
      an arm that proves a mechanism by replacing the shipped value with a simpler one proves the mechanism for the simpler value
      memory/gotchas/staged-break-substitutes-a-synthetic-value.md

- [ ] two-answers-to-one-question (universal)
      a fact stated in two places drifts, and the copies need not disagree loudly to be wrong
      memory/gotchas/two-answers-to-one-question.md

- [ ] vacuous-any-over-an-empty-input (universal)
      an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
      memory/gotchas/vacuous-any-over-an-empty-input.md

- [ ] ab-arm-never-did-the-work (named)
      a timing A/B whose arms are not each asserted to have DONE the work measures a refusal against a run, and the fast arm looks like the good one
      memory/gotchas/ab-arm-never-did-the-work.md

- [ ] rate-quoted-without-its-denominator (named)
      a rate put to the owner in a fork divides by the wrong population, so the option's own cost reads several times off
      memory/gotchas/rate-quoted-without-its-denominator.md

- [ ] vacuous-selector-empty-population (named)
      a path selector that matches nothing prints nothing, and nothing is what a passing check prints
      memory/gotchas/vacuous-selector-empty-population.md

- [ ] a-merge-of-the-default-branch-read-as-additions (named)
      a check that lists the files a range or a commit ADDS reads a merge of the default branch into a feature branch as adding every file the default branch gained, unless its git invocation is one of the shapes that cannot
      memory/gotchas/a-merge-of-the-default-branch-read-as-additions.md

- [ ] fixture-passes-by-finding-nothing (named)
      a test arm whose fixture never triggers the rule passes, and proves nothing
      memory/gotchas/fixture-passes-by-finding-nothing.md

### framing:population

Four files: plans, trial design, replay.py, judge.py. Five plans, A to E, with the same fifteen fields each. Ten criteria, AC1 to AC10.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `committed`, `returned`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "checks"], "properties": {"outcome": {"enum": ["committed", "returned"]}, "commit": {"type": "string", "pattern": "^[0-9a-f]{7,40}$"}, "why": {"type": "string"}, "checks": {"type": "array"}, "deviations": {"type": "array"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The handed prompt is the first brief. Its amendment, second in the open list, wins where the two differ, and the spec already folds both.
The machine is shared and busy: bound every command, and run a long one in the background with its output in the scratchpad.
The commit message ends with these three trailer lines in this order, nothing after them: 'Pass: PLAY-aKeenWhetstone-2', 'Gov-Session: a061112a-d378-4b0c-862f-f634d7fd3fd3', 'Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>'.
When this was framed the index already held six staged records of this build that are not this unit's four files, and AC10 reads the commit's paths.

### framing:no-stop

Complete when the four files are committed with those trailers and each of AC1 to AC10 is observed, or named as owed with its reason.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aKeenWhetstone/prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-2-builder.md]
