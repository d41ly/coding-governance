**Serves:** log TOOL-dMendedMail-17
**Caused-by:** TOOL-dMendedMail-17

# gov-builder handoff — TOOL-dMendedMail-17

<!-- gov:handoff role=gov-builder build=dMendedMail unit=TOOL-dMendedMail-17 item=- path=memory/builds/dMendedMail/prompts/2026-12-24-prompt-TOOL-dMendedMail-17-4-builder.md role-sha=59de6019c4fb task-sha=182c0825c1ec -->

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

- Write only the paths your unit declared, and stage them by name: other units' work may share the
  worktree.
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

- build · gov-builder — a unit whose spec is READY: `python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id>`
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
[memory/builds/dMendedMail/prompts/2026-12-24-prompt-TOOL-dMendedMail-17-4-builder.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `dMendedMail`, unit `TOOL-dMendedMail-17`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Build TOOL-dMendedMail-17 from the spec at `input:spec`, which is final: follow it. Work in this order: S1 with its render; then the evidence write, in a fresh clone of the tree with S1 in it, as the spec's section 4 says; then S3; then the map render and the last-audit re-stamp. Run AC1 to AC7 as written, AC5's one plant included, then commit the pass on the unit's branch.

Framed by: memory/builds/dMendedMail/prompts/2026-12-24-prompt-TOOL-dMendedMail-17-3-prompt-writer.md task-sha=387e8f5341e0

### input:spec

<!-- gov:fact key=record:memory/builds/dMendedMail/spec/2026-12-24-spec-TOOL-dMendedMail-17.md@53ffc67d2656 class=decided -->

```
Handed by reference, not copied: read memory/builds/dMendedMail/spec/2026-12-24-spec-TOOL-dMendedMail-17.md whole before you act on it; the fact key above names the blob it was cut at.
```

### card:route

build dMendedMail · unit TOOL-dMendedMail-17 · spec memory/builds/dMendedMail/spec/2026-12-24-spec-TOOL-dMendedMail-17.md

### brief:non-goals

<!-- gov:fact key=record:memory/builds/dMendedMail/prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md@bb547c2c22bd class=claimed -->

```
The other held reds of run 51049694464 (loop factories, loop review bounds, the unattended and runtime
suites that also plant `fy`); the `{prefix}` locator defect that left every held-red ask unlocated at
R4; any change to the slug grammar itself.
```

### task:reuse

<!-- gov:fact key=cmd:dd749af703e4:d11ef2039527 class=witnessed -->

```
not searched — no reuse scout record of dMendedMail names TOOL-dMendedMail-17

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/996a34a3-bb3a-4da3-95fb-d3892aca78f1.md; it is neither copied nor pinned here.
```

### build.divergence

proceed-recorded

### framing:population

Scope items S1, S2 (the evidence write) and S3, the map render and the last-audit re-stamp; acceptance criteria AC1 to AC7.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `committed`, `returned`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### framing:added

Work in your own clone, never the session's worktree: the tree is D:/tmp/claude/s/372874890130/scratchpad/b17/.claude/worktrees/u17, a linked worktree of a scratch clone on branch unit/dMendedMail-17, cut at the commit that set this spec INPROGRESS. Every read, edit, probe and commit happens there, by absolute path; the evidence write alone runs in its fresh clone. The pre-commit hook runs in that tree and takes four to five minutes: give the commit call a ten-minute timeout, and never bypass the hook. The pass commit carries the unit's code, any deviation record, the spec's status set to CLOSED, and the build README and indexes re-rendered by `python tools/memory-tree/gen_build_index.py --write`. Its subject holds the unit id and its trailer is `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`. The build already holds deviation records 1 to 14 and widen records 1 to 3: number a new deviation record from 15 and a new widen record from 4. If a file's line-count row has to grow, raise it with its own tool. Do not run any whole held suite or the merge bar; the gate legs are the main loop's to run at the merge. Write each edit with the Edit tool, never through a heredoc or a script; a file its own tool renders is written by that tool. Push nothing: the main loop fetches and merges the branch.

### framing:no-stop

Keep on until S1, the evidence write, S3, the map render and the last-audit re-stamp are done, AC1 to AC7 are each reported with the command and what it printed, and the pass commit has landed on unit/dMendedMail-17 through its hook. Then hand back the branch name and the commit sha.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/dMendedMail/prompts/2026-12-24-prompt-TOOL-dMendedMail-17-4-builder.md]
