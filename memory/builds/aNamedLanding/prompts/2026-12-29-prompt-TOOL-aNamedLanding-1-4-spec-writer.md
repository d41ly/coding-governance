**Serves:** log TOOL-aNamedLanding-1
**Caused-by:** TOOL-aNamedLanding-1

# gov-spec-writer handoff — TOOL-aNamedLanding-1

<!-- gov:handoff role=gov-spec-writer build=aNamedLanding unit=TOOL-aNamedLanding-1 item=- path=memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-1-4-spec-writer.md role-sha=c53a4b9367cf task-sha=011ab2c74c8e -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the spec of one or more units of a larger build. A builder builds
from it alone, and a reviewer holds the diff to it.

Write one spec per unit, in the shape the spec format states, at the tier the kickoff engine
assigns. It owns the sections, the status header and what each holds: follow it.

Where the work order says it is complete, it decides which steps, checks and reading are owed, and
what you return.

How you design:

- One mechanism per spec: a separate document, gate, adopter or generated artifact is its own
  unit (M2).
- Make each unit functional, concise and flexible, and seam it into existing code rather than
  beside it. Run the reuse probes M5 names, and record the seam you extend, or "no existing seam
  fits" with the evidence and the recall terms.
- Each criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop sees it RED, then
  GREEN, at the close; a slow suite runs only on the owner's typed opt-in.
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs them. Where absent, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
  Where the work order says it is complete, its dispatcher runs them after you return.
- Where your task names the driver's `--check-specs`, run it before you return and fix every refusal
  for a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3), resolved by
  `principle.p18` with its fork record, or held as `handoff.py owner-question --kind fork --build <slug>` answers.

At a spec audit's disposal, a correction to an unbuilt sibling's spec rewrites that sibling's text,
with a rev bump and a revision-log line naming the repair unit and the review record by its file
stem.

A task whose Goal opens `FOLD:` names deviation records of a built unit: fold them into its spec,
CLOSED or not, with one rev bump, one section 9 line naming each record by its file stem, and each
section a record's `Departs from` names rewritten to its `After`; change no status and no
criterion's label or number.

Done means every unit you were handed is authored, already present or refused with its reason, and
every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names: `done`, every unit by its unit id as
the roster spells it in `authored`, `alreadyPresent` or `refused`, each refusal with its reason, and
a `summary`. Leave out the owner's wider prose and anything outside the units you were handed.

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
[memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-1-4-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aNamedLanding`, unit `TOOL-aNamedLanding-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `brief:limitations`, `input:code`.

### framing:job

FOLD: deviation records 6 to 10 of TOOL-aNamedLanding-1, made by the fix pass committed as 2274bab2a3, into its spec memory/builds/aNamedLanding/spec/2026-12-28-spec-TOOL-aNamedLanding-1.md. One bump, rev-3 to rev-4. Rewrite each section a record's `Departs from` names to its `After`, so a reader of the spec alone meets no statement the commit contradicts. The status word stays CLOSED.

Framed by: memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-1-3-prompt-writer.md task-sha=adf05f2e2a93

### brief:prompt

<!-- gov:fact key=record:memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md@e1e1f1ee3e06 class=claimed stale=tools/unattended/unattended.sh@a64bfc59683d -->

```
> do not switch sdr-governance to default branch and stop offering that. We will build in parallel to main and land on
> sdr-governance

— the owner, 2026-12-27, and on the file this build reads: "yes, add the landing-branch file to main when it's ready", 2026-12-28
```

### brief:goal

<!-- gov:fact key=record:memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md@e1e1f1ee3e06 class=claimed stale=tools/unattended/unattended.sh@a64bfc59683d -->

```
One small file on the remote's default branch names the branch builds land on, and every reader of the default branch follows it.
```

### brief:items

<!-- gov:fact key=record:memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md@e1e1f1ee3e06 class=claimed stale=tools/unattended/unattended.sh@a64bfc59683d -->

```
1. **TOOL-aNamedLanding-1** — the shared ladder and every other offline reader follow the declaration, and a gate stops a new direct
   read. Files: `tools/lib/resolve-remote.sh`, `tools/lib/resolve_remote.py` and each copy of their blocks, `tools/lib/gov-ref.sh`
   and its copies, `tools/lib/resolve-python.test.sh`, `.githooks/pre-push`, `.githooks/straggler-guard.sh`,
   `tools/check-wiring.sh`, `tools/runlog/model.py`, `tools/runtime/points.toml`, the offline sites of
   `tools/unattended/unattended.sh`, `tools/check-remote-literals.sh`, the help pages.
2. **TOOL-aNamedLanding-2** — the unattended kit's live reads follow it. Files: `tools/unattended/unattended.sh`,
   `lib-unattended.sh`, `check-unattended.sh`, the protocol template and its render.
3. **TOOL-aNamedLanding-3** — the pre-push hook refuses a push that changes the declaration. Files: `.githooks/pre-push` and its
   test.

**The declaration, for all three**

- The file is `.governance/landing-branch`, on the remote's default branch D. It holds one line, the short name of a branch.
- A trailing CR, and trailing newlines or none, are accepted, because a person writes it in a web editor. Anything else is a
  refusal naming the file and the ref: a second line, an empty file, or a name `git check-ref-format` refuses as a branch.
- No file means today's behaviour, byte for byte in what each tool prints.
- One hop: D's file is read and the named branch X is used. X's own copy of the file is not followed further. Where D is already X,
  because the clone's pointer names X and X carries the file merged from D, the hop answers X again.
- A name the remote does not hold is a refusal and never a fall back to D. Offline that is a missing tracking ref, and its remedy
  is a fetch.
- WHY ON D. A run can create any branch with one push, so a branch that names itself would let a run choose its own anchor. The
  limit, to state in the protocol and the help page: where D is not protected on the remote, a run holding the push credential can
  change the file there too, and only the local hook refuses it. That is the limit the anchor has today.

**Unit 1, what was found**

- The ladder has two canonical blocks and 25 files (PINNED, 2026-12-28) that carry a copy, held byte-identical by `resolve-python.test.sh`, whose truth
  table has 12 rows (PINNED, 2026-12-28). `RR_OBSERVED` and `observed` mean the branch the clone observes builds landing on, so the hop belongs there,
  and `RR_BRANCH` keeps `GOV_DEFAULT_BRANCH` first.
- The parse is one function of its own inside each block, given a revision, since units 2 and 3 read a commit and not a ref.
- `git show <rev>:.governance/...` can be mangled by a POSIX-emulation shell: `check-wiring.sh#write_trusted_hooks` says so and uses
  `ls-tree` and `cat-file`. The same holds here.
- Direct readers beside the ladder: `pre-push` where it sets `obs`; `straggler-guard.sh`, which reads a conf at `<remote>/HEAD`;
  `check-wiring.sh`, `resolve_default_ref` for the trusted hooks copy and the skill arm's `tip`; `gov-ref.sh`, whose message says
  the pointer is unset, with 4 copies; `model.py#read_refs`; the lander adapter's `probe` in `points.toml`, which also spells the
  remote by name; and in the driver `print_overlaps`, `check_cross_run_overlap`'s skip and the lease acquire that sets `ASHA`.
- A message that tells a person to run `git remote set-head` stays right where the pointer is unset.
- `check-remote-literals.sh` already bans a remote's name by shape. A read of `<remote>/HEAD` or an `ls-remote --symref` outside a
  ladder block is one more shape, with the files that may hold one named in the gate.
- Out of scope: `govkit.py#resolve_measurer_currency`, which asks about gov's own clone.

**Unit 2, what was found**

- Four live reads ask for the remote's HEAD: `observe_anchor`, `read_advertised_tip`, `lib-unattended.sh#read_advertised_head` and
  the observation in `check-unattended.sh`. Each parses the symref and the sha.
- The design: each reads HEAD as today, and where the advertised commit is in this clone, reads the declaration AT THAT SHA and
  never at a local ref. Declared, it asks once more, bounded the same way, for `refs/heads/<X>`, and that ref and sha are the answer.
  A tip this clone lacks is refused as today, since its file cannot be read.
- `GOV_DEFAULT_BRANCH` stays a cross-check that can only refuse, against the declared branch.
- The recorded anchor ref, `GATE_PUSH_BASE` and the landed observation then name X without a change of their own. Say in the spec
  where each was checked.
- With no declaration there is no second call.

**Unit 3, what was found**

- With X declared, the hook classifies a push to D as a push to any other branch, so no bar and no lander lock stands before it.
- The design: where a pushed ref is the remote's own default branch and the pushed commit's declaration differs from the one at the
  remote's tip git hands the hook, a file added, changed or removed, the push is refused, naming the file and saying that a person
  changes it on the remote. A push to D that leaves the file alone is not this guard's business.
- It says out loud what it is: a local hook, which `--no-verify` skips.
```

### brief:acceptance

<!-- gov:fact key=record:memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md@e1e1f1ee3e06 class=claimed stale=tools/unattended/unattended.sh@a64bfc59683d -->

```
- Unit 1: the truth table gains rows for a declared branch, a pointer on D and on X, a bad file and a missing tracking ref, each run
  by both canonicals. With the pointer put back to D, `policy.py`, `push-main.sh`, the pre-push classification and the trusted
  hooks copy name X. With no file every printed line is the base's.
- Unit 2: over a scratch adopter whose bare remote defaults to `main` and declares X, a run goes from `--preflight` through `--close`
  and `--land` to `--landed` on X, and `main` does not move. Without the file the same preflight refuses, as at the base. A run that
  pushes its own branch holding a file that names it is anchored on X all the same.
- Unit 3: a push to `main` that adds, changes or removes the file is refused, and one that leaves it alone passes.
- Each case is RED over 47e25dabd9.
```

### brief:gates

<!-- gov:fact key=record:memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md@e1e1f1ee3e06 class=claimed stale=tools/unattended/unattended.sh@a64bfc59683d -->

```
`remote ladder` parity in the resolve-python suite, `remote literals`, the lexicon, govkit selfcheck, the unattended kit gate. The held
suites run only on the owner's typed opt-in, so each new arm is observed RED and GREEN by a direct run of the arm.
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aNamedLanding/prompts/2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md@e1e1f1ee3e06 class=claimed stale=tools/unattended/unattended.sh@a64bfc59683d -->

```
- No change to which branch the remote calls its default, and no remedy or message that proposes changing it.
- No key in `.unattended.conf`, `deploy.toml` or the policy file, all of which a run can write.
- No second hop, no list of branches, no per-build landing branch.
- No file in this repository: gov lands on its own default branch.
```

### input:spec

<!-- gov:fact key=record:memory/builds/aNamedLanding/spec/2026-12-28-spec-TOOL-aNamedLanding-1.md@7a53bfb5e49d class=claimed stale=memory/map/generated/symbols.json@794160300456 -->

```
Handed by reference, not copied: read memory/builds/aNamedLanding/spec/2026-12-28-spec-TOOL-aNamedLanding-1.md whole before you act on it; the fact key above names the blob it was cut at.
```

### task:reuse

<!-- gov:fact key=cmd:5a09f1def7ee:610b88174a42 class=witnessed -->

```
not searched — no reuse scout record of aNamedLanding names TOOL-aNamedLanding-1

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/95d7775b-96d5-4219-a6f7-d8398fe0788d.md; it is neither copied nor pinned here.
```

### card:route

build aNamedLanding · unit TOOL-aNamedLanding-1 · spec memory/builds/aNamedLanding/spec/2026-12-28-spec-TOOL-aNamedLanding-1.md

### framing:open

- memory/builds/aNamedLanding/spec/2026-12-28-spec-TOOL-aNamedLanding-1.md
- memory/builds/aNamedLanding/build/2026-12-29-build-TOOL-aNamedLanding-1-deviation-6.md
- memory/builds/aNamedLanding/build/2026-12-29-build-TOOL-aNamedLanding-1-deviation-7.md
- memory/builds/aNamedLanding/build/2026-12-29-build-TOOL-aNamedLanding-1-deviation-8.md
- memory/builds/aNamedLanding/build/2026-12-29-build-TOOL-aNamedLanding-1-deviation-9.md
- memory/builds/aNamedLanding/build/2026-12-29-build-TOOL-aNamedLanding-1-deviation-10.md
- memory/builds/aNamedLanding/reviews/2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round1.md
- tools/lib/resolve-remote.sh#read_landing_sh
- tools/push-main.sh#check_landing_branch
- tools/hooks/annotations-read.js#readLandingRefs
- memory/builds/aNamedLanding/build/2026-12-28-build-TOOL-aNamedLanding-1-1-acceptance-ledger.md
- memory/TEMPLATE-SPEC.md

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

# recurring-bug-class checklist for 4 named class(es) + 6 universal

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

- [ ] vacuous-any-over-an-empty-input (universal)
      an any() or all() guard read as "something in the input was judged" is vacuous on an empty input, so the branch it guards runs on input it was never meant for
      memory/gotchas/vacuous-any-over-an-empty-input.md

- [ ] two-answers-to-one-question (named)
      a fact stated in two places drifts, and the copies need not disagree loudly to be wrong
      memory/gotchas/two-answers-to-one-question.md

- [ ] invariant-held-on-one-admission-path (named)
      an invariant one admission path enforces is silently absent on every other path into the same resource, and the spec that states it reads as covering them all
      memory/gotchas/invariant-held-on-one-admission-path.md

- [ ] vacuous-selector-empty-population (named)
      a path selector that matches nothing prints nothing, and nothing is what a passing check prints
      memory/gotchas/vacuous-selector-empty-population.md

- [ ] refusal-branch-with-no-arm (named)
      a coded refusal or decline branch has no suite arm that reaches it, so the branch can be collapsed with every arm green
      memory/gotchas/refusal-branch-with-no-arm.md

### framing:population

The five records and the sections each departs from: 6, §4 The parse, §4 The hop, §5, §6 AC1; 7, §2 S1, §4 The readers, §4 Inventory; 8, §2 S4, §4 The readers; 9, §4 The readers, §4 Files touched; 10, §7.

### row contract

Per member of the population, in its order, one row: `<member id> · <evidence of search> · <verdict> · <one-line reason>`. The verdict is one of `done`, the set your return's `outcome` declares, or `undecided`, the escape, where your evidence of search decides none of them.

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "authored", "alreadyPresent", "refused", "summary"], "properties": {"outcome": {"enum": ["done"]}, "authored": {"type": "array"}, "alreadyPresent": {"type": "array"}, "refused": {"type": "array"}, "summary": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### framing:added

The review items this pass repaired are H1, M1, M2, M4, M6, M7 and M8; M3 and M5 belong to TOOL-aNamedLanding-2 and stay out.
Statements of rev-3 the commit makes wrong, found by reading both, to check against the code: AC1's figure, 25 rows as 12 and 13, where the suite now compares 27; the row count 12 to 25 on the first New arm line of §7; the §5 testing line, that the shell drops a NUL byte and no row covers it; the §5 perf line, four git processes with a file, where the shell parser now runs cat-file twice; the sentence of §4 The readers that every other caller of a ladder copy needs no edit; S4's count of four readers; and the §4 table of new rows, which lacks the two NUL rows.
The commit also touched help/landing.md, help/annotations.md and suites §7 does not name; leg names are in tools/gate-legs.json.
A later commit, 46379bd37a, is unit 2's fix pass and is not folded here.
Section 9 gains one line naming the five records by file stem. Reopen no design choice and add no requirement beyond what a record or a repaired review item says.
Edit that one file and nothing else, except a generated file your role has you re-render: two other spec writers work beside you, each on another file. Do not commit, stage, push, run a self-test suite or a gate bar, or run a verb of tools/unattended/unattended.sh that writes the run's state.

### framing:no-stop

Complete when all five records are folded, every figure the commit made wrong is corrected, the status line reads CLOSED at rev-4, section 9 holds its one new line, no criterion's label or number has changed, and your own spec checks are clean over the file.

Incomplete means a member of the population, its full list included, left with no row: the task is not done while one is left.
[/memory/builds/aNamedLanding/prompts/2026-12-29-prompt-TOOL-aNamedLanding-1-4-spec-writer.md]
