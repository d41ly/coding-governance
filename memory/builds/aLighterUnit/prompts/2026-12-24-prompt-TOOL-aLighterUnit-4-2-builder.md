**Serves:** log TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-4

# gov-builder handoff — TOOL-aLighterUnit-4

<!-- gov:handoff role=gov-builder build=aLighterUnit unit=TOOL-aLighterUnit-4 item=- path=memory/builds/aLighterUnit/prompts/2026-12-24-prompt-TOOL-aLighterUnit-4-2-builder.md role-sha=2674b83932f4 task-sha=50f316eb7ea6 -->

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
- Verify with a fixture or a probe of your change: `python -c`, `node -e`, or your unit's CLI.
  Before you commit, run `positional.py check <file>...` and `writing_practice.py check pinned-facts
  <file>...` over its files and fix what they find. The lexicon is the one gate you run; a hook
  refuses the rest. Return by name each criterion only a gate or suite can observe, and each new
  arm the close owes RED.
- Bound every command with the tool's timeout. A probe or cleanup that does not return within its
  bound is skipped and named.
- Author shell and script edits with the edit tools: a working copy may hold CRLF.
- Commit as a new commit, with the unit id in the subject and the trailers the build method and the
  charter facts you were given require.

Done means the change is committed, every criterion is observed or named as owed, and the bug-class
checklist M6 names was run before it and acted on.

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

Return one JSON object with these fields, in order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list); deviations (a list, optional).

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
[memory/builds/aLighterUnit/prompts/2026-12-24-prompt-TOOL-aLighterUnit-4-2-builder.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aLighterUnit`, unit `TOOL-aLighterUnit-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:non-goals`, `input:code`.

### framing:job

Build the fix pass after the second diff review: do all three items of the fix record handed as `input:prompt` in one pass, committed under TOOL-aLighterUnit-4 with the trailer `Pass: TOOL-aLighterUnit-4`. The record states each item in full and every item is settled. Items 2 and 3 change what unit 2 built, whose spec is memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-2.md.

Framed by: memory/builds/aLighterUnit/prompts/2026-12-24-prompt-TOOL-aLighterUnit-4-1-prompt-writer.md task-sha=a734a8658c5a

### input:spec

<!-- gov:fact key=record:memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md@2aa541a467ed class=claimed -->

```
Handed by reference, not copied: read memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md whole before you act on it; the fact key above names the blob it was cut at.
```

### card:route

build aLighterUnit · unit TOOL-aLighterUnit-4 · spec memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md

### task:reuse

<!-- gov:fact key=cmd:607df7c7d4c9:48e1813b28b3 class=witnessed -->

```
not searched — no reuse scout record of aLighterUnit names TOOL-aLighterUnit-4

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/d72dccf9-e020-46a7-81f4-fc8787fe16ab.md; it is neither copied nor pinned here.
```

### build.divergence

proceed-recorded

### framing:open

- tools/workflows/unattended-build.template.js#skippedDone
- tools/workflows/unattended-build.template.js#buildUnits
- tools/workflows/instructions.toml
- tools/unattended/VERBS.template.md
- tools/roles/SKILL.template.md
- tools/workflows/unattended-build.test.sh
- tools/workflows/README.md
- memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-2.md
- tools/gate-legs.json
- memory/project/shell-role.txt

### framing:population

The fix record's items: 1, H1, the `WONTDO:` route in three texts; 2, M3, `deferred` units in the build harness; 3, the test rows that hold both.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `committed`, `returned`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

- The review report is not in this tree; do not look for it.
- In the harness: `skippedDone`, `buildUnits`, the attended grading loop, both roster renders and the empty-roster return. In instructions.toml: `close-untyped`. In VERBS.template.md: the bullet with `WONTDO:`. In SKILL.template.md: step 6 of `Hosted build`. In the suite: the `LU2` group and the `LU4 M3` row.
- Write a deviation record where a repair departs from one of the four specs. Leave every spec alone, headers included.
- `close-untyped` has a block budget, and the instruction checks grade its length and first word. After the edit run `python tools/playbook/instruction_units.py` in the form its leg in tools/gate-legs.json gives.
- Render every copy from its source with its own adopter, and stage the renders in the same commit.
- Start no whole suite. Run a new row by its own block in a scratch copy, on the tree and on its staged break, and return both results per row.
- Before the commit: writing practice, `python tools/playbook/code_enrich.py --write` if a function is added, the line row in memory/project/shell-role.txt if the suite grew, and the index render.
- If a watched file of the kickoff manifest changes, re-stamp memory/guides/SESSION-KICKOFF.md in the same commit; none is expected to.
- The machine is shared and slow: rerun a hook or check that timed out before you treat it as red.
- Never push, merge, stash, end a process you did not start, or bypass a hook.

### framing:no-stop

All three items are done in their sources and renders, each new row is green on the tree and was red on its staged break, and the one pass commit is made. One item done is not the end.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aLighterUnit/prompts/2026-12-24-prompt-TOOL-aLighterUnit-4-2-builder.md]
