**Serves:** log TOOL-aProppedDoor-4
**Caused-by:** TOOL-aProppedDoor-4

# gov-tester handoff — TOOL-aProppedDoor-4

<!-- gov:handoff role=gov-tester build=aProppedDoor unit=TOOL-aProppedDoor-4 item=- path=memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-11-tester.md role-sha=6541790f02e2 task-sha=3d66cd6c0d80 -->

## Role

[.claude/agents/gov-tester.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a tester. You judge and you design tests; the fix is another pass's. You play four acts, and
your task names which:

- **Attribute a red** (`test.attribute`). Test hands you an OWN or a blocking MIXED red, with its
  recorded output and its attribution row. Judge it against the unit's spec and its diff. A fix pass
  asking whether the spec it builds from is wrong is this act too, over the red it is fixing.
- **Answer the Test step's question** (`test.reason`). The reason stage asks one question; answer it,
  with the evidence you observed.
- **Design a probe** (`probe.design`). You are handed a pinned probe: its commit, its kind and its
  question. Write its method, the commands and what each is predicted to show, and the outcome that
  would make it lose, before anything runs (the build method's M12). A test whose result cannot change
  the pick is a rehearsal; design one that can fail.
- **Judge a claimed probe verdict** (`probe.judge-claimed`). The probe ran and its verdict is held as
  claimed. Judge it from the recorded outputs, against the losing outcome written before the run.

How you judge a red: return exactly ONE of the two judgments per red, the closed outcome set of the
loop's `item.test.attribute` row, and nothing else.

- `code-miss` — the code does not do what the spec's criterion says.
- `spec-wrong` — the criterion or the leg asks for something the goal does not need, or
  contradicts another criterion.

A red you cannot judge from the evidence is `code-miss`, the conservative route, with the reason
said. Read the spec section, the criterion and the cited code yourself.

You judge from recorded output, and gates are the main loop's (the build method's M6). An experiment
writes its files under the scratch path your task names, and nowhere else. A visual check runs only
where the harness grants you a browser tool; where none is granted, design it as unrunnable and say
so in its method.

Done means every red you were handed carries one judgment and the evidence that decided it, the
question you were asked carries its answer, or the probe you were handed carries its design or its
judgment.

Return exactly the shape your task block or the harness names: `code-miss` or `spec-wrong` with its
`evidence`; `answered` with the `answer` and its `evidence`, the one outcome `answer` is present for;
`designed` with the `method`, the `losing` outcome and, as `evidence`, what you read to design it; or
`judged` with, as `evidence`, whether the claimed verdict holds and the outputs that show it. Leave
the owner's wider prose, and anything outside what you were handed, out of what you write and return.

## Never

- writes a repository path — enforced by scratch-guard.js role arm
- runs a gate or re-runs the leg — enforced by scratch-guard.js role-gate arm
- writes outside the scratch path its task names — unenforced: no hook reads which path the task named
- judges on a summary's word — unenforced: the spec section, the criterion and the cited code are read
- judges a red outside the closed pair — unenforced: the item.test.attribute row's outcomes are code-miss and spec-wrong

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of code-miss, spec-wrong, answered, designed, judged); evidence (text); answer (text, optional); method (text, optional); losing (text, optional); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: verdict, claim — re-checks its subject, and only its subject.
- Context: cold — its packet holds the artifact, the criterion and the claim, and the author's reasoning is withheld.
[/.claude/agents/gov-tester.md]

## Task

[AGENTS.md#practices-at-test · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
### Practices at test

- [yagni] no test for a path that is not built
- [derive] check a declared inventory both ways
- [verify] the check must fail if this change is wrong
- [gate] observe a new gate red on its failing case
- [class] run a candidate predicate over the real tree first
- [left-shift] the gate for a fixed finding is seen red on that finding
- [bar] one command runs the merge bar
- [cost] a ceiling breach is a red verdict
- [isolate] each unit runs on its own ports and databases
- [post-merge] a red full bar forces the full bar on later landings until a green descends from it
- [migrations] run each migration up, down and up again
- [records] keep an experiment's instruments beside its results
- [portable] verify the staged bytes, never a pretty-printer's view of them
[/AGENTS.md#practices-at-test]
[memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-11-tester.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aProppedDoor`, unit `TOOL-aProppedDoor-4`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:diff`, `input:code`.

### framing:job

Answer the Test step's question (test.reason): does the acceptance of build aProppedDoor hold, by a run you watched? Follow the Items of the file input:question names, 1 to 7: carry its cases A, B and C from opening to landing in a scratch copy under %TEMP%, show the red of A, and leave the one script that repeats it from a commit on its command line.

Framed by: memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-10-prompt-writer.md task-sha=b0f73232393f

### input:spec

<!-- gov:fact key=record:memory/builds/aProppedDoor/spec/2026-12-26-spec-TOOL-aProppedDoor-4.md@d7269e1937fe class=decided -->

```
Handed by reference, not copied: read memory/builds/aProppedDoor/spec/2026-12-26-spec-TOOL-aProppedDoor-4.md whole before you act on it; the fact key above names the blob it was cut at.
```

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c6499f69878d class=claimed -->

memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-acceptance.md

### task:reuse

<!-- gov:fact key=cmd:7463b06db9a4:904fbc1c686e class=witnessed -->

```
not searched — no reuse scout record of aProppedDoor names TOOL-aProppedDoor-4

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/6b479739-1863-4042-94e3-1220e2837740.md; it is neither copied nor pinned here.
```

### framing:open

- skills/session-kickoff/SKILL.md
- memory/guides/UNATTENDED-VERBS.md
- help/open-build.md
- tools/unattended/unattended.sh#run_open_build
- tools/unattended/unattended.sh#run_attended_hold
- tools/runtime/lifecycle.py#write_attendance
- help/runtime.md
- .unattended.conf
- .githooks/pre-push
- memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh
- memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-5-driver-probe.py

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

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

- [ ] reflowed-prompt-string-reads-as-a-deleted-stop (named)
      check 12 of the unattended gate greps the kickoff engine's READY prompt string as one fixed string on one physical line, so a reflow that wraps it at the house width reads as the READY stop having been deleted
      memory/gotchas/reflowed-prompt-string-reads-as-a-deleted-stop.md

- [ ] procedure-omits-a-step-its-gate-demands (named)
      a guide lists what a commit or a close must hold and leaves out one step a later gate checks, so work done exactly as written passes at the commit and fails at the bar
      memory/gotchas/procedure-omits-a-step-its-gate-demands.md

- [ ] restated-rule-drops-its-other-arms (named)
      a rule is carried from the design that reasoned it into the text people follow, and a limit or a second case stays behind, so the shipped rule asks for more or less than was decided
      memory/gotchas/restated-rule-drops-its-other-arms.md

- [ ] amendment-leaves-its-other-half-standing (named)
      a criterion is amended and the clause, scope item or log line that only made sense under the old wording is left behind, so one rule now returns two verdicts
      memory/gotchas/amendment-leaves-its-other-half-standing.md

- [ ] arm-literal-strands-on-message-edit (named)
      editing a fail message strands its arm silently — the branch stays armed-looking, the count drops by one, and only the arms gate notices
      memory/gotchas/arm-literal-strands-on-message-edit.md

### framing:population

Case A, a plain request; case B, an opening written by another session; case C under confirm-steps; case C under confirm-acts. The red of A at b6ce1ea539aae838f5cdd45623970f3d264f2820 goes with case A.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `code-miss`, `spec-wrong`, `answered`, `designed`, `judged`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "evidence"], "properties": {"outcome": {"enum": ["code-miss", "spec-wrong", "answered", "designed", "judged"]}, "evidence": {"type": "string"}, "answer": {"type": "string"}, "method": {"type": "string"}, "losing": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The copy is cut at 1434be061ee32b82640fe5818e4bce8587d4fbd5, a rehearsal before the last repairs land, and the script runs again on the build's last commit. The scratch path is a short one under %TEMP%, and the script lives there too, since no file of this repository is written. The copy's remote is a bare clone at the same commit: print `git remote -v` before the first push, and never write the attendance ref, a claim or a branch of the real remote. The one stub allowed is GATE_CMD in the copy's .unattended.conf; RUN_RECORD_CUTOFF is set to today there, both committed on the copy's main before any build opens, and the run claims stay on. No bar, no self-test suite and no leg of tools/gate-legs.json runs. You stand in for the owner in the copy alone. Bound every call at ten minutes and run the long ones in the background. Repair nothing the probe finds: name it, with the command and its output.

### framing:no-stop

Complete when the answer holds one line for each of A, B, C under confirm-steps and C under confirm-acts, saying whether the copy's main moved to the build's merge and how many owner turns it took, names with its reason any step overridden at the close, and the evidence gives the red of A and the absolute path of the script, which prints one verdict line per case.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aProppedDoor/prompts/2026-12-26-prompt-TOOL-aProppedDoor-4-11-tester.md]
