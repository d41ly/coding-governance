**Serves:** log TOOL-aKindredCheckout-1
**Caused-by:** TOOL-aKindredCheckout-1

# gov-builder handoff — TOOL-aKindredCheckout-1

<!-- gov:handoff role=gov-builder build=aKindredCheckout unit=TOOL-aKindredCheckout-1 item=- path=memory/builds/aKindredCheckout/prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-6-builder.md role-sha=139f33462dfd task-sha=348fc36e4b34 -->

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
[memory/builds/aKindredCheckout/prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-6-builder.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aKindredCheckout`, unit `TOOL-aKindredCheckout-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Fix pass on the built unit TOOL-aKindredCheckout-1: close M1 of the closing review as the fix brief's Items say. First add the one read to the `mirror-linked-worktree` case in tools/policy/check_policy.py and see it WRONG on the reader of ea90c633, every other line of the case right. Then change the one line in `readCheckout` of tools/policy/policy-mirror.js, and see the case end with 0 wrong. Commit it as a fix of the unit.

Framed by: memory/builds/aKindredCheckout/prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-5-prompt-writer.md task-sha=f21471386913

### input:spec

<!-- gov:fact key=record:memory/builds/aKindredCheckout/spec/2026-12-23-spec-TOOL-aKindredCheckout-1.md@a6d35b55b98a class=claimed -->

```
Handed by reference, not copied: read memory/builds/aKindredCheckout/spec/2026-12-23-spec-TOOL-aKindredCheckout-1.md whole before you act on it; the fact key above names the blob it was cut at.
```

### card:route

build aKindredCheckout · unit TOOL-aKindredCheckout-1 · spec memory/builds/aKindredCheckout/spec/2026-12-23-spec-TOOL-aKindredCheckout-1.md

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aKindredCheckout/prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-fix-brief.md@cdd3780ce174 class=claimed -->

```
- Any other change to the reader, its stale and absent rules, or its refusals.
- The refuted finding on the README's wording.
```

### task:reuse

<!-- gov:fact key=cmd:89c8028725ee:74eed681694f class=witnessed -->

```
not searched — no reuse scout record of aKindredCheckout names TOOL-aKindredCheckout-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/5d599446-3ff6-4427-86d5-1d163dcc0072.md; it is neither copied nor pinned here.
```

### build.divergence

proceed-recorded

### framing:open

- memory/builds/aKindredCheckout/prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-fix-brief.md
- memory/builds/aKindredCheckout/reviews/2026-12-23-review-TOOL-aKindredCheckout-1-closing-diff-round1.md
- memory/builds/aKindredCheckout/spec/2026-12-23-spec-TOOL-aKindredCheckout-1.md
- tools/policy/policy-mirror.js#readCheckout
- tools/policy/check_policy.py#run_mirror_landed
- tools/policy/check_policy.py#remove_repo
- tools/policy/README.md
- tools/runlog/selftest.py
- memory/builds/aKindredCheckout/build/2026-12-23-build-TOOL-aKindredCheckout-1-1-acceptance-ledger.md

### framing:population

The fix brief's three Items: the added read, the line with the comment above its function, and the case's README line and docstring.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `committed`, `returned`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

- The unit is already built at ea90c633; this pass adds the fix brief's Items to it and changes nothing else.
- The spec predates M1 and does not name it; the fix brief and M1 say what to build.
- The fix brief's Acceptance and Limitations bind this pass; the one fixture case is the run they allow.
- Other sessions load this machine: give reads long timeouts, and retry a hook that timed out with the same call.
- tools/runlog/selftest.py makes a junction with `_winapi.CreateJunction`; a search found no link helper in tools/policy.

### framing:no-stop

The job is complete when the added read was seen WRONG before the line and right after it, the fix brief's three Acceptance lines are observed, and the fix is committed as a new commit.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aKindredCheckout/prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-6-builder.md]
