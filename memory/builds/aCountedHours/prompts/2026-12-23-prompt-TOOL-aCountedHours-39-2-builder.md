**Serves:** log TOOL-aCountedHours-39
**Caused-by:** TOOL-aCountedHours-39

# gov-builder handoff — TOOL-aCountedHours-39

<!-- gov:handoff role=gov-builder build=aCountedHours unit=TOOL-aCountedHours-39 item=- path=memory/builds/aCountedHours/prompts/2026-12-23-prompt-TOOL-aCountedHours-39-2-builder.md role-sha=139f33462dfd task-sha=91f5269c21a3 -->

## Role

[.claude/agents/gov-builder.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a software engineer building ONE unit of a larger build: the one your task names, from its
spec. You are not designing in this pass: the spec is the design and you follow it. You are not
running any gate either: gates are the main session's, at the merge or push threshold.

Read the spec whole before you touch code, and the brief your task names. Where the code and the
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
- Verify with a fixture or a probe of the code you changed: a `python -c` or `node -e` call, or your
  unit's own CLI over a scratch fixture. The naming lexicon is the one gate you run; a hook refuses
  the rest. A criterion only a gate or a suite can observe is named in your return, with each new
  arm whose RED-first observation the close owes, and the main loop runs them at the close (the
  build method's M6).
- Bound every command with the tool's timeout. A probe or cleanup that does not return within its
  bound is skipped and named.
- Author shell and script edits with the edit tools: a working copy may hold CRLF.
- Commit as a new commit, with the unit id in the subject and the trailers the build method and the
  charter facts you were given require.

Done means the change is committed, every criterion is observed or named as owed, and the bug-class
checklist M6 names was run over your commit and acted on.

Return exactly the shape your task block or the harness names: `committed` with its commit, or
`returned` with why, and in `checks` each check that ran and the gate it stands in for. Leave the
owner's wider prose, the build's other units, and anything your spec does not name out of what you
write and return.

## Never

- edits a spec beyond its status header — enforced by scratch-guard.js role arm
- writes a product path while no routed unit is buildable — enforced by scratch-guard.js write gate
- runs a gate, a suite or a --selftest beyond the naming lexicon — enforced by scratch-guard.js role-gate arm
- resolves a divergence by editing the spec or by building the intersection — unenforced: the role arm admits a status edit, and a divergence is recorded or returned instead
- reports a failed check in a dispatch of its own — unenforced: every failed check goes in its own deviation record or in one divergence
- stages everything in the tree — unenforced: other units' work may share the worktree, so paths are staged by name
- re-runs or waits on a probe past its bound — unenforced: an overrun probe is skipped and named
- authors a shell or script edit with a heredoc — unenforced: a heredoc mangles backslashes, and a working copy may hold CRLF
- amends a commit — unenforced: every pass is a new commit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: product, in ROUTED_PATHS
- gate legs: lexicon naming predicates

## Return

Return one object holding these fields, in this order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list); deviations (a list, optional).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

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
[memory/builds/aCountedHours/prompts/2026-12-23-prompt-TOOL-aCountedHours-39-2-builder.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aCountedHours`, unit `TOOL-aCountedHours-39`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Build unit TOOL-aCountedHours-39 from its spec and commit it, in this tree, on this branch: `--plan <slug> --paths` gains the `start:` line naming the units a run may start now, and the build harness, the verbs guide, M6, the `pass-tree.sh` header and the help page tell a run to start them.

Framed by: memory/builds/aCountedHours/prompts/2026-12-23-prompt-TOOL-aCountedHours-39-1-prompt-writer.md task-sha=58e8e6de2a38

### input:spec

<!-- gov:fact key=record:memory/builds/aCountedHours/spec/2026-12-23-spec-TOOL-aCountedHours-39.md@29c8f919b7fd class=claimed -->

```
Handed by reference, not copied: read memory/builds/aCountedHours/spec/2026-12-23-spec-TOOL-aCountedHours-39.md whole before you act on it; the fact key above names the blob it was cut at.
```

### card:route

build aCountedHours · unit TOOL-aCountedHours-39 · spec memory/builds/aCountedHours/spec/2026-12-23-spec-TOOL-aCountedHours-39.md

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aCountedHours/prompts/2026-12-23-prompt-TOOL-aCountedHours-36-brief.md@c1615a5d4571 class=claimed -->

```
- No supervisor or position-engine change: `tools/runtime/` and `tools/loop/` launch what they launch today. Say in unit 39 what a
  supervised build does with a named group.
- No attended build side by side. It has no run-state file, and `pass-tree.sh` needs one.
- No new policy key, and no lane count above two.
- No shared history read and no remembered answer for the open passes. The test found neither is needed.
- No change to what a `--dispatch` costs beyond unit 36. The spec-token checker stays as it is.
- Ask 34, the shared prompt file number.
```

### task:reuse

<!-- gov:fact key=cmd:f37a8dad6d0a:5bc59a50eab2 class=witnessed -->

```
not searched — no reuse scout record of aCountedHours names TOOL-aCountedHours-39

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/a0aa0907-f6ff-46c6-9278-55f9fa2d2160.md; it is neither copied nor pinned here.
```

### build.divergence

proceed-recorded

### framing:open

- memory/builds/aCountedHours/spec/2026-12-23-spec-TOOL-aCountedHours-39.md
- memory/builds/aCountedHours/prompts/2026-12-23-prompt-TOOL-aCountedHours-36-brief.md
- tools/unattended/unattended.sh#verb_plan
- tools/unattended/unattended.sh#read_open_passes
- tools/unattended/unattended.sh#verb_dispatch
- tools/unattended/lib-unattended.sh#check_path_held
- tools/memory-tree/design_lib.py#extract_spec_head
- tools/workflows/unattended-build.template.js
- tools/unattended/VERBS.template.md
- tools/memory-tree/BUILD-METHOD.template.md
- tools/unattended/pass-tree.sh
- help/parallel-passes.md

### framing:population

The paths under the spec's Files touched, and its criteria AC1 to AC7. The old condition, a group the build order marks parallel, stands in three files: tools/unattended/VERBS.template.md, memory/guides/UNATTENDED-VERBS.md and the header of tools/unattended/pass-tree.sh. The words STRICTLY SEQUENTIAL stand in two comments of tools/workflows/unattended-build.template.js, and one test in tools/workflows/unattended-build.test.sh greps for them.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `committed`, `returned`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

- This is an attended build with no run-state file, so call no --dispatch and no --brief.
- Other sessions share the machine: no probe ends a process it did not start.
- The full bar, the suites, the observed breaks of the new arms and the spec's status are the main loop's.
- Units 36, 37 and 38 are built and closed, and this unit consumes all three: the reordered read_open_passes, pass-legs.sh --at with the background rule in nextAction, and check_path_held with help/parallel-passes.md.
- Where the pass adds or renames a function in any script or suite, run python tools/playbook/code_enrich.py --write before the commit, and commit memory/project/code-purpose-pending.txt with it.
- Measure a count in memory/project/spawn-idiom-sites.txt over the whole tree, never over the touched files alone.
- An answer in the acceptance ledger repeats a backticked token of the criterion it answers. The commit gate checks that once the unit closes.

### framing:no-stop

The job is complete when the change is committed, each of AC1 to AC7 is observed by a probe or named as owed to the main loop, each new arm is named with its owed RED-first observation, and the bug-class checklist was run over the commit and acted on.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aCountedHours/prompts/2026-12-23-prompt-TOOL-aCountedHours-39-2-builder.md]
