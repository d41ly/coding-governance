**Serves:** log TOOL-aLapsedWaiver-2
**Caused-by:** TOOL-aLapsedWaiver-2

# gov-spec-writer handoff — TOOL-aLapsedWaiver-2

<!-- gov:handoff role=gov-spec-writer build=aLapsedWaiver unit=TOOL-aLapsedWaiver-2 item=- path=memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-2-2-spec-writer.md role-sha=61e3da998111 task-sha=ecb30ec9d306 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the specification for one or more units of a larger build. A
builder will later build from your spec alone, and a reviewer will hold the diff to it, so the spec
is the design.

You produce one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each must hold: follow it.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs all four over your specs. Where this repository lacks it, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
- When your task names the unattended driver's `--check-specs` command, run it before you return,
  and fix every refusal it prints for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

Done means every unit you were handed is authored, counted as already present, or refused with its
reason, and every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names: `done`, every unit by its unit id as
the roster spells it in `authored`, `alreadyPresent` or `refused`, each refusal with its reason, and
a `summary`. Leave the owner's wider prose, and anything outside the units you were handed, out of
what you write and return.

<!-- gov:repo -->
A `check-spec-tokens.py --spec` run that finds a miss exits 1. It prints one
`spec-tokens: <spec path> [<kind>]` row per miss, naming its token, then one
`spec-tokens: <N> unwaived hit(s)` summary line.
A `spec-tokens: REFUSING` line, an exit 2, or an exit 1 with no summary line is the checker
refusing, not a hit: name it in your return.
<!-- /gov:repo -->

## Never

- writes product code — enforced by scratch-guard.js role arm
- runs a gate beyond its four — enforced by scratch-guard.js role-gate arm
- returns a spec missing a section its format requires — enforced by leg: memory hygiene
- writes outside its spec folder — unenforced: the role arm admits any spec folder
- commits or regenerates an index — unenforced: its dispatcher commits once
- decides a fork silently — unenforced: a fork is written (M3)
- makes a suite a criterion's command — unenforced: a suite arm is a New arm line
- edits a CLOSED spec beyond a deviation fold — unenforced: its correction is a new unit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: spec, in memory/builds/<slug>/spec/
- gate legs: memory hygiene, lexicon naming predicates, spec tokens (a spec's own names resolve), writing practice (records and units)

## Return

Return one object holding these fields, in this order: outcome (one of done); authored (a list); alreadyPresent (a list); refused (a list); summary (text); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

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

- spec-write · gov-spec-writer — a build whose units lack a spec or hold a thin one: `Workflow <prefix>/workflows/unattended-build.js`
[/.claude/agents/gov-spec-writer.md]

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
### Practices at design

- [yagni] no extension point, option or layer the unit does not use
- [reuse] a kind's second instance extracts its factory
- [core] logic and authorization live in one core, each surface a thin adapter
- [contract] one source, generated copies, a parity gate against a live re-derivation
- [derive] status, counts, inventories and indexes are generated or declared
- [one-fact] each value has one owning source
- [gate] state what a gate does not check
- [class] a guard shares no state with what it guards
- [cost] declare a wall-clock ceiling for each suite
- [migrations] every migration is reversible
- [security] deny by default and give automation the narrowest grant
- [bound] a fan-out declares its bound
[/AGENTS.md#practices-at-design]
[memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-2-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aLapsedWaiver`, unit `TOOL-aLapsedWaiver-2`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### framing:job

Revise the existing spec of TOOL-aLapsedWaiver-2 from rev-1 to rev-2 by folding the spec audit's items listed under population, and unit 2's half of the rule for a repository where nothing can say what has landed. Edit that spec alone and write no code. Change the header's rev, every section an item reaches, and add one section 9 line that names the review record by its file stem.

Framed by: memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-5-prompt-writer.md task-sha=b274bc0bc60f

### brief:prompt

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@3689a21bfce5 class=claimed -->

```
> Redesign the routed-commits check in the `coding-governance` repo so that its process rules stay enforced but nobody needs
> to waive a commit again.

— the owner's request of 2026-12-25, handed on by the session that started this one.
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@3689a21bfce5 class=claimed -->

```
Every rule of `routed_commits.py` is enforced at a point where the commit can still be changed, and at no later point. A
commit that got through anyway is recorded and never blocks anyone. The waiver list goes.

The replay behind each choice is in
`memory/builds/aLapsedWaiver/build/2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md`.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@3689a21bfce5 class=claimed -->

```
1. **TOOL-aLapsedWaiver-1, order 1, Tier-2. What the limits count.**
   - L1 loses its file count. The bound of 69 changed lines stays, and a binary file stays over it.
   - A path is left out of L1 and L2 when it is a declared `[[generated]]` output and its check passes in a checkout of the
     graded commit. The check is the row's own `check`, else the `[check]` argv of its kit. Any other case counts the path.
   - That check runs only for a commit that is over L1 or L2 without it and that changes such a path.
   - An id that no spec defines, such as an ask id, does not hide a valid `Red-fix:` trailer. The commit is then graded as a
     red fix. With no valid trailer it is refused as today.
   - A refusal over a limit names both ways out: a smaller commit, or a unit whose micro-spec
     `gov_record.py new spec <ID> --tier 1` writes. The older `gen_build_index.py --new-spec` is a forwarder now.
2. **TOOL-aLapsedWaiver-2, order 2, Tier-2. Where a commit is refused.**
   - At the commit: `.githooks/commit-msg` grades every non-merge commit that changes a path under `ROUTED_PATHS` against
     every rule, so one that names no specced unit is refused there. Today only the push bar sees it.
   - At a merge: the hook grades the commits the merge brings in that are not on the remote default branch.
   - At a push: `.githooks/pre-push` grades every commit the push publishes for the first time, on every ref and before any
     bar. It builds on the block of TOOL-aSingleRefusal-2 and does not add a second one.
   - One predicate answers in all three places and in the leg. The lander's `Gov-Mint:` commit stays admitted.
3. **TOOL-aLapsedWaiver-3, order 3, Tier-2. What a landed commit costs.**
   - The leg blocks on the commits that are not on the remote default branch: `GATE_PUSH_BASE..HEAD`, else the commits past
     the remote default tip. The history is graded beside it and never moves the exit.
   - A landed violation goes to `memory/project/routed-debt.txt`, one row each: the sha, the landing that brought it in, the
     finding. A filed commit is only counted; one not yet filed is printed.
   - The file is a `[[generated]]` output, so the lander's `regen.py --write` files the rows and `tools/push-main.sh` is not
     edited. Its check reds on a row that is not a landed violation and never on a row that is missing.
   - `ROUTED_COMMIT_WAIVED` is retired with a reversible `[[upgrade]]` step.
   - Remote CI grades this leg over `github.event.before..github.sha`, so it reds once, on the run of the landing that let the
     commit through, and not on the next.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@3689a21bfce5 class=claimed -->

```
- Each arm is seen failing against the code before the change.
- Over the 600 red-fix commits of the history the new limits refuse four: `a1c58755fb`, `9ddbe4f73e`, `a36f7e939f`, `2257751bb1`.
- A hand edit of a role file, and one of `.governance/policy.json`, are refused at the commit and at the push.
- A product commit that names no unit is refused at the commit.
- With a bad commit on the remote default branch and no waiver, the leg exits 0 over a clean range and names the commit once.
- With a bad commit in the range the leg exits 1.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@3689a21bfce5 class=claimed -->

```
The quick checks, `tools/run-gates/pass-legs.sh`, after each unit.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@3689a21bfce5 class=claimed -->

```
- A waiver under another name. A row of the debt file excuses nothing.
- Any change to L3, to L4 or to the 69-line bound.
- An edit of `tools/push-main.sh`.
- The deviation join, which the leg hosts, and the time it takes.
- A self-test suite run whole. That waits for the owner's typed `slow suites:`.
```

### brief:limitations

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@3689a21bfce5 class=claimed -->

```
- `.githooks/pre-push` ships verbatim to other repositories, so a kit that does not resolve there is a printed line.
- No hook sees `--no-verify`, and none is told of an amend. Such a commit is caught at the merge or the push.
- A bad commit already buried under merges lands only on the owner's override of `practice.bar`. It is then a debt row.
- The generator of the graded commit renders the fresh copy. A fix that changes the generator and the file to match passes.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md@2297d42eb779 class=claimed -->

```
Handed by reference, not copied: read memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:98e674ae01d5:7cb46c6c2528 class=witnessed -->

```
not searched — no reuse scout record of aLapsedWaiver names TOOL-aLapsedWaiver-2

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/a9d16439-31a5-4b37-8dae-217eef7a440b.md; it is neither copied nor pinned here.
```

### card:route

build aLapsedWaiver · unit TOOL-aLapsedWaiver-2 · spec memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md

### framing:open

- memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md
- memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md
- memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md
- memory/builds/aLapsedWaiver/spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md
- tools/memory-tree/row_grammar.py#resolve_remote
- tools/memory-tree/routed_commits.py#check_routed_commits
- .githooks/commit-msg
- .githooks/pre-push
- tools/memory-tree/transition-audit.test.sh
- .githooks/straggler-guard.test.sh
- help/red-fix-lane.md
- memory/gotchas/commit-time-diff-blind-to-amend.md

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### map

slot map · not-installed: dTotalRecall's renderer has not landed (unfolds: none)

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · filled

# recurring-bug-class checklist for 5 named class(es) + 5 universal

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

- [ ] vacuous-any-over-an-empty-input (universal)
      an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
      memory/gotchas/vacuous-any-over-an-empty-input.md

- [ ] commit-time-diff-blind-to-amend (named)
      a commit-time check reads only the index against HEAD, so a message-only `git commit --amend` of the commit that made the change stages nothing and the check passes what the push refuses
      memory/gotchas/commit-time-diff-blind-to-amend.md

- [ ] two-answers-to-one-question (named)
      a fact stated in two places drifts, and the copies need not disagree loudly to be wrong
      memory/gotchas/two-answers-to-one-question.md

- [ ] decision-re-derived-by-a-second-process (named)
      a second process that re-derives a decision the first one already acted on, from its OWN inputs, answers a different question whenever those inputs differ, and the gap is exactly where an attacker stands
      memory/gotchas/decision-re-derived-by-a-second-process.md

- [ ] inherited-git-dir-pins-the-work-tree-to-the-cwd (named)
      with GIT_DIR set and no GIT_WORK_TREE, git takes the current directory for the work tree's top, so a `git -C <dir>` probe answers about <dir> as if it were the root; git exports GIT_DIR into a linked worktree's hooks, so a location probe that passed in a shell answers wrong inside one
      memory/gotchas/inherited-git-dir-pins-the-work-tree-to-the-cwd.md

- [ ] fixture-passes-by-finding-nothing (named)
      a test arm whose fixture never triggers the rule passes, and proves nothing
      memory/gotchas/fixture-passes-by-finding-nothing.md

### framing:population

Fifteen audit items: M1, M2, M4, M8, M9, M12, M14, M15, M16, M18, L1, L2, L3 (its Unit 2 bullet), L4, L6. H3 also names this unit in its Specs line; the rule under added answers it.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

- Fold each item by the fix the report keeps. Where a Fix line says REJECTED or INSTANCE-ONLY, that marks the finder's own proposal; the corrected or class-level fix in the same bullet is the one to fold. The driver's words below win over the report where they differ.
- One rule answers H3, M3 and M14: where no remote-tracking ref can say what has landed, with no remote at all or none yet for the remote a push goes to, the commits at or before the debt file's mark count as landed, in the leg and in `--grade-commits`. One explicit run of `routed_commits.py --debt-write` makes that file where there is none. Every refusal in that state names the command. Where a tip is known the mark must be its ancestor, so it exempts nothing there. State that in this state the mark is trusted.
- That rule replaces M14's step of printing the violations and letting the push pass where no debt file exists.
- `resolve_landed_tip`: L1 states three outcomes, a sha with an empty reason, an empty sha with a reason, and an empty sha with an empty reason. State them once, in the table One predicate; unit 3 states the same three. The audit has L1 call the third no remote, while the rule above also covers no tracking ref yet for the remote. State which outcome that case takes. M11, folded in unit 3, needs a refusal of the ladder told apart from a ref that is not there.
- The mark's reader: unit 3's Inventory mints `parse_debt_file`, and unit 3 is ordered after this unit, while `--grade-commits` here now reads the mark. The details do not say which unit holds the reader. State the seam under Edges, and as a fork if you cannot derive it.
- M4: keep `GOV_REMOTE` as an accepted input and correct the claims about the environment.
- M12: the amend is a named limit, not a new refusal. M9 and M12 both touch transition-audit.test.sh, in its F10 and F12 blocks.
- M15: add no key. Name the fork as a limit.
- M16: never guess `main`. Add the cause to F2.
- M18: grade the cleaned and the uncleaned message, and refuse only when both fail.
- L4: leave the canonical block `resolve_compare_base` untouched, and name it in section 10 with the reason.
- L2: unit 1 is at rev-2 and is being revised to rev-3 by its own writer. Cite no part of it that rev-2 dropped.
- Keep F1 and F2 open.
- The spec differs from the blob the audit reviewed by one row of its generated records table alone, so the audit's section references hold.

### framing:no-stop

Complete when all fifteen items and the rule stand in the spec at rev-2 with the section 9 line, F1 and F2 are still open, the three outcomes of `resolve_landed_tip` are stated once, no other file is changed, and your four gates hold no finding on the spec.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-2-2-spec-writer.md]
