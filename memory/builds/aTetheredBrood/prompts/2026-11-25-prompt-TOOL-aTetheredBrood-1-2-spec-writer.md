**Serves:** journal TOOL-aTetheredBrood-1
**Caused-by:** TOOL-aTetheredBrood-1

# gov-spec-writer handoff — TOOL-aTetheredBrood-1

<!-- gov:handoff role=gov-spec-writer build=aTetheredBrood unit=TOOL-aTetheredBrood-1 item=- path=memory/builds/aTetheredBrood/prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-2-spec-writer.md role-sha=91ec0ce505aa task-sha=d86fa81650b7 -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the specification for one or more units of a larger build. You are
not writing any code right now. A builder will later build from your spec alone, and a reviewer will
hold the diff to it, so the spec is the design.

You produce one spec per unit, in the shape the spec format states, at the tier
the kickoff engine assigns. That file owns the sections, the status header and what each section
must hold: follow it as written, never a memory of it.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is a separate
  unit (the build method's M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Verify every claim about current code by reading that code, and cite where you read it in the
  form the spec format's writing rules give. A claim you did not verify is a claim you do not make.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close (M6, M8). Never the merge bar, a gate-runner prefix or a self-test suite.
- You may run the naming lexicon over your specs, and grade each spec you wrote with memory
  hygiene's spec-format check as `check-memory-hygiene.sh --only 12 --spec <path>`. The whole-tree
  gate reads tracked files only, so it never grades a spec you have not committed, and it grades
  every other spec for minutes. Where this repository has it, run the spec-token checker as
  `check-spec-tokens.py --spec <path>` over each spec you wrote. Fix every finding either check
  names before you return. You run no other gate.
- When your task names the unattended driver's `--check-specs` command, run it before you return;
  it prints each refusal `--dispatch` would make from your specs, in its words, and you fix every
  one naming a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3). Never decide one
  silently.

You are not building. You write no product code and touch no file outside the spec folder you were
handed. You do not commit and do not regenerate any index: whoever dispatched you commits once,
after every writer returns. At a spec audit's disposal, a correction to an unbuilt sibling's spec
rewrites that sibling's text, with a rev bump and a revision-log line naming the repair unit and
the review record by its file stem, and a CLOSED sibling stays frozen.

Done means every unit you were handed is authored, counted as already present, or refused with its
reason, and every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names, every unit named by its unit id as
the roster spells it. Leave the owner's wider prose, and anything outside the units you were handed,
out of what you write and return.

## House rules

A `check-spec-tokens.py --spec` run that finds a miss exits 1. It prints one
`spec-tokens: <spec path> [<kind>]` row per miss, naming its token, then one
`spec-tokens: <N> unwaived hit(s)` summary line.
A `spec-tokens: REFUSING` line, an exit 2, or an exit 1 with no summary line is the checker
refusing, not a hit: name it in your return.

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

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: aTetheredBrood
- unit: TOOL-aTetheredBrood-1 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md
- unit: TOOL-aTetheredBrood-2 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md
- unit: TOOL-aTetheredBrood-3 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md
- unit: TOOL-aTetheredBrood-4 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md
- unit: TOOL-aTetheredBrood-5 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md
- unit: TOOL-aTetheredBrood-6 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
- unit: TOOL-aTetheredBrood-7 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md
- brief: memory/builds/aTetheredBrood/README.md
[/.claude/orientation-card.md]
[memory/builds/aTetheredBrood/prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-2-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aTetheredBrood`, unit `TOOL-aTetheredBrood-1`.
Not supplied, optional: `input:code`.

### brief:prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg with a declared ceiling, within the bar's budget, so a new leak shape in gov's scripts turns it red.

### brief:goal

The builder returned without a commit, verbatim, every live figure PINNED to node a on 2026-11-25:

> DIVERGENCE: TOOL-aTetheredBrood-1 rev-2 cannot be built as written. I probed every claim before any product edit and changed no repository path. Findings 1 to 4 block the build. Findings 5 to 9 are smaller; fold them in the same revision. Every live figure below was observed on node a on 2026-11-25.
>
> (1) Section 4, "The scan", against AC10.
> - The vocabulary says `py-breakaway` is covered by no row, "so the first use in a gov script is red". tools/process-monitor/tether.py's detached start (landed by unit 3, after the base the counts were taken on) uses `subprocess.CREATE_BREAKAWAY_FROM_JOB`. tether.py is in the population of S8, so `--scan` on the tree exits 1 and AC10's exit 0 is impossible.
> - An AST read of every tracked Python source under tools/, skills/ and .githooks found this as the only use of an uncovered `py-` word. A grep found no use of the other uncovered words.
> - The spec must either move `py-breakaway` to the covered words and name the row that claims it, such as `native-detached` or a new row, or state a declared exemption for the watcher's own start.
> - It should also say that `py-fork` is the attribute of `os` alone, because breakpoints.py and deviation_join.py hold unrelated names `fork`. And `start_new_session` in gov is mostly a dict key, in loop_lib.py, loop_witness.py (twice) and regen.py. A keyword-only AST read finds 1 of the 5.
>
> (2) Section 4, "The safety cases": the named guard does not turn 5 of the 14 cases red under one exact edit. Each row below was run as a live fixture and judged by a broken copy with `sweep --dry-run`.
> - `sibling-session`: removing rule 3 names nothing, because authority still spares the process. One edit that works is `return ALIVE if row["start"] == start else GONE` to `return GONE` in owner.py, which removes rule 3's operand and the own-session rule together. All 5 processes were then named.
> - `owner-alive`: removing rule 3 never makes the native grandchild a target, because 7b on its Git Bash parents, 7c and step 2 hold it. One edit that works is `at = derive_owner_state(table, record["owner_pid"], record["owner_start"]) if record else None` to `at = GONE if record else None`, with `--session`.
> - `unregistered-session`: removing rule 1's test names nothing, because the row falls to 8a with no owner. One edit that works replaces the two-line `pair = [r for r in sessions if r["session"] == ident["session"] and r["owner_pid"] == ident["owner_pid"]]` with `pair = list(sessions)`.
> - `outside-roots`: same cause. One edit that works makes the early `return None, False` of derive_record return `max(sessions, key=lambda r: r["owner_start"], default=None), False`.
> - `reused-owner-pid`: dropping the creation-time comparison only spares processes, so it names nothing. One arrangement that works: a live process registered under the session, an archived record of the same session and pid with an older start, and the edit `return max(mine, key=lambda r: r["owner_start"]), False` to `min`.
> - `reused-target-pid`: removing the first check in run_end still answers `reused`, because run_one re-reads the start. One edit that works is in WindowsPin.read_start, `return owner.read_start(self.handle)` to `return __import__("unittest.mock").mock.ANY`. The healthy kit answered reused and the process lived; the broken copy ended it. POSIX needs its own text, in PosixPin.read_start.
> - The other 8 breaks worked as the spec names them, and each old text occurs exactly once: live-background-call 7b, older-live-call 7c, other-repository, graphical-program, kept-name, nohup-live-session, listener, kept-descendant.
> - The spec must define "names the protected process" as a dry-run line whose reason is `dry run`, meaning a target. The healthy sweep already prints the `older-live-call` process as UNSURE under `--session`.
>
> (3) Section 4, "The runner", step 2: the fake owner must NOT carry the session id in its own environment; only its calls may. With it, the owner row reaches rule 2 as KEPT, and step 2 of the judgement protects its whole tree. The working breaks above for sibling-session, owner-alive and reused-owner-pid then named nothing.
>
> (4) Section 4, shape `kill-shell-only`, verdict LEFTOVER.
> - Ending the started process, which is Git's bin/bash.exe wrapper and what the research run ended, leaves 4 processes that read LIVE by rule 7b while the session lives. Nothing would end them inside the bound.
> - Ending the call's session leader, the usr/bin/bash child, leaves 3 that read LEFTOVER by 7d.
> - The spec must say `kill-shell` ends the leader and not the wrapper. Otherwise it must state `alive` LIVE and end the session too.
>
> (5) Section 4, "The runner", step 1 says two conf keys are set. `kept-name` needs a third, PROCMON_KEEP.
>
> (6) Data model and post-merge row. `alive` is "the verdict expected while the session still lives", yet `post-merge-detached` states LIVE after its session ends. The field needs wording that covers both. For the exit, hang-stop, stop and kill-shell rows it should say that `alive` equals `verdict`.
>
> (7) Safety-case order. The watcher prunes a gone owner's record once the bound has passed and no verdict names it (`run_pass` and `remove_spent`). A broken copy run after the bound then has no record to name by. The spec must say the runner keeps a copy of the records and restores them before the dry run, with the fixture's watcher ended first, or that the break runs before the bound. For `kept-descendant` the control is the LEFTOVER parent itself, so parent and child are both replanted.
>
> (8) Truth case `planted-counts` and AC9. Three leftovers, one kept and one unsure never read as 3/1/1 before they are ended. `derive_counts` puts an un-ended leftover into unsure, so `sweep --dry-run` and `status` both answered found 5 = ended 0 + kept 1 + unsure 4, the three leftovers carrying the reason `dry run` or `in its grace`. The spec must state 0, 1 and 4 with three of the four named as leftovers. A fifth process carrying PROCMON_OWNERS with a live unregistered launcher gives the one true unsure, rule 4d, with no extra oracle member. `heartbeat-missing` should also say the heartbeat file is removed and the record aged, or accept the stale line, since an ended watcher with its file left reads `stale`.
>
> (9) Files touched (estimate) omits the build's generated README.md, the spec's own header and the acceptance ledger. The dispatch covers the last two and not README.md.

### brief:items

1. Findings 1 to 4, which block: the scan's vocabulary, the five safety breaks, the fake owner's environment, and `kill-shell-only`. Take the edit each finding says worked, as observed, in each case stating which landed guard it removes.
2. `py-breakaway`: a covered word claimed by `native-detached`, whose fixture starts its child with the same flag where the job admits it, since the watcher's own start uses it and ends by its own life.
3. Findings 5 to 9: the third conf key, the field's wording, the order of a break against pruning, the counts as they read, and the write set. The generated build README is rendered by the pass.
4. The `leaks` values the builder observed replace every UNVERIFIED one, `setsid` and `native-new-session` excepted.

### brief:acceptance

Spec 1 carries a rev bump and a revision-log line naming this record and passes the spec-format check. No safety case loses its protected process, its control or its break, and T3 keeps every case the prompt names.

### brief:gates

The spec-format check over the spec.

### brief:non-goals

Any other change of design, scope or acceptance; any code; any other unit's spec.

### input:spec

memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md

### task:reuse

tools/process-monitor census.py, scope.py, reap.py and the procmon hook; scratch-guard.js checkPollWait and scanCommandHeads; the gate runner's teardown reap; the unattended process ledger.

### card:route

- build: aTetheredBrood
- unit: TOOL-aTetheredBrood-1 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md
- unit: TOOL-aTetheredBrood-2 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md
- unit: TOOL-aTetheredBrood-3 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md
- unit: TOOL-aTetheredBrood-4 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md
- unit: TOOL-aTetheredBrood-5 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md
- unit: TOOL-aTetheredBrood-6 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
- unit: TOOL-aTetheredBrood-7 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md
- brief: memory/builds/aTetheredBrood/README.md
[/memory/builds/aTetheredBrood/prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-2-spec-writer.md]
