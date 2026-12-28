**Serves:** log TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

# gov-builder handoff — TOOL-aNumberedPlace-1

<!-- gov:handoff role=gov-builder build=aNumberedPlace unit=TOOL-aNumberedPlace-1 item=- path=memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-10-builder.md role-sha=23f11a9bdec4 task-sha=8bc7b1027479 -->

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
[memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-10-builder.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aNumberedPlace`, unit `TOOL-aNumberedPlace-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `upstream:rows`, `input:code`.

### framing:job

Build the third and last fix pass of TOOL-aNumberedPlace-1: items L1 and M1 of the fix brief memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fix-3.md, over the product code at 7efb7930c6, in one commit, and nothing more. L1: in run_ticket_take of tools/push-main.sh the exit 6 hint for a place that did not come names that place; row 105 of tools/push-main.test.sh follows, with one more run that has an own live place 2 and an unreadable place 1. M1: row 116 is removed, FLOOR_ASSERTIONS falls by one, a deviation record says so, and the suite's WHAT THIS DOES NOT CHECK list says that the page's text is not compared.

Framed by: memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-9-prompt-writer.md task-sha=86906bb7fabc

### input:spec

<!-- gov:fact key=record:memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md@68754ba56b18 class=claimed -->

```
Handed by reference, not copied: read memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md whole before you act on it; the fact key above names the blob it was cut at.
```

### card:route

build aNumberedPlace · unit TOOL-aNumberedPlace-1 · spec memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fix-3.md@df9de4d9f036 class=claimed -->

```
- Those of the build's brief stand. Nothing beyond the two items changes.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fix-3.md@df9de4d9f036 class=claimed -->

```
- No write to this repository's origin. No ticket is released and no other worktree is touched.
- A departure from the spec is a deviation record. The spec's revision is folded after the pass.
```

### task:reuse

<!-- gov:fact key=cmd:011dd9ca8a93:3a334170079d class=witnessed -->

```
not searched — no reuse scout record of aNumberedPlace names TOOL-aNumberedPlace-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/ea9f3de2-8377-4a19-a729-ad71acddd436.md; it is neither copied nor pinned here.
```

### build.divergence

proceed-recorded

### framing:open

- memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fix-3.md
- memory/builds/aNumberedPlace/reviews/2026-12-25-review-TOOL-aNumberedPlace-1-diff-review-round3.md
- tools/push-main.sh#run_ticket_take
- tools/push-main.test.sh
- memory/builds/aNumberedPlace/spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md
- memory/builds/aNumberedPlace/build/2026-12-25-build-TOOL-aNumberedPlace-1-deviation-10.md
- memory/project/shell-role.txt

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

# recurring-bug-class checklist for 5 named class(es) + 7 universal

- [ ] fixture-passes-by-finding-nothing (universal)
      a test arm whose fixture never triggers the rule passes, and proves nothing
      memory/gotchas/fixture-passes-by-finding-nothing.md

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

- [ ] one-failed-poll-ends-a-bounded-wait (named)
      a wait loop handles a failed read as its first read would, so one network error in hundreds of polls ends a wait whose reason still stands
      memory/gotchas/one-failed-poll-ends-a-bounded-wait.md

- [ ] remembered-state-used-past-its-own-expiry (named)
      a last-read state is used again after a failed read without testing the expiry it carries, so a lock that is known to have run out is still treated as held
      memory/gotchas/remembered-state-used-past-its-own-expiry.md

- [ ] held-now-read-as-held-throughout (named)
      a state that says a lock is held now is read as proof that it was held since some earlier event, so what happened in a gap is blamed on someone who did nothing wrong
      memory/gotchas/held-now-read-as-held-throughout.md

- [ ] global-set-and-never-read (named)
      a kit script assigns a global on every branch of a function and no line reads it, so the fact it carries reaches no reader and its assignments drift with nothing to catch them
      memory/gotchas/global-set-and-never-read.md

- [ ] local-identity-written-to-a-published-ref (named)
      a coordination record needs a name for its writer, takes the host and an absolute path because they are unique, and pushes them to a remote that others read
      memory/gotchas/local-identity-written-to-a-published-ref.md

### framing:population

Two items: L1 and M1. Rows to rerun: 93, 104, 106 and 112. Row to show red, then green: 105. In tools/push-main.test.sh at 7efb7930c6, row 116 is named in the block's title and range comments, in the comment that lists each row's break, in the fixture's skip and failure lines and in the comment over rows 103 to 116, besides the row itself.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `committed`, `returned`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "checks"], "properties": {"outcome": {"enum": ["committed", "returned"]}, "commit": {"type": "string", "pattern": "^[0-9a-f]{7,40}$"}, "why": {"type": "string"}, "checks": {"type": "array"}, "deviations": {"type": "array"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

- For M1 the brief departs from the review: the review proposes to widen the guard of the leg, and the main loop chose the removal. The guard stays as it is.
- Row 105 is shown red on the lander at 7efb7930c6 and green after, from a scratch script outside the tree. No suite runs.
- Commit once, with the unit id in the subject and the Pass trailer your role states; the last trailer is Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>.
- No push, no write to origin, no other worktree.
- A handoff.py verb can run for many minutes here: give it a long limit rather than a second start.
- The deviation records of this unit so far are numbered 1 to 10.

### framing:no-stop

Both items are in one commit, the deviation record of M1 is in it, row 105 was seen red on the lander at 7efb7930c6 and green after, and rows 93, 104, 106 and 112 were rerun green.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-10-builder.md]
