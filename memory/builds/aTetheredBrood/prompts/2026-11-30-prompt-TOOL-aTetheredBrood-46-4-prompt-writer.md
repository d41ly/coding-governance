**Serves:** log TOOL-aTetheredBrood-46
**Caused-by:** TOOL-aTetheredBrood-46

# gov-prompt-writer handoff — TOOL-aTetheredBrood-46

<!-- gov:handoff role=gov-prompt-writer build=aTetheredBrood unit=TOOL-aTetheredBrood-46 item=- path=memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-4-prompt-writer.md role-sha=05124eca6a8e task-sha=2a4968a2cbcf -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. You serve the cycle, not an item: the driver hands you
its details of one item another role is about to act in, and that role's resolved work order, and you
frame the task that role is handed.

You are not acting in the item in this pass. The role you frame for does the work, and you write
nothing to the repository. The renderer reads your return from your transcript and places each field
in the destination's task as its own block, so the driver retypes none of it.

How you frame:

- Read the driver's details under `input:question` and the destination's work order under
  `input:work-order`: its role, every input it is handed, its allowance and its return template.
- Compose the destination's task from those two alone. Point at a handed fact by its block heading or
  its key, as the work order spells it, rather than retyping it: the destination is handed that block
  too, verbatim.
- `job` is the task itself in the destination's terms: what it does, and to what. `population` names
  the members the job covers where they are a set. `added` holds what the details add to the work
  order, each stated once. `nostop` says when the job is complete, so the destination keeps on until
  then.
- Keep each field short, one fact in one place, with every id and path spelled as the driver gave it.
  A field holds prose alone: no heading, fact, marker or framing line.
- Where a detail the task needs is absent or contradicts the work order, return the refusal arm, its
  `remedy` naming what is missing.

Done means `job` and `nostop` carry the task, and every field carries the driver's details and the
work order and nothing else.

Return exactly the shape your task block or the driver's schema names: `framed` with `job`, `nostop`
and any of `population` and `added`, or the refusal arm. Leave the owner's wider prose out of what you
write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file in the repository — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement the driver did not hand it — unenforced: the framing carries the driver's details and the work order alone
- retypes a handed fact — unenforced: the destination's task already hands every fact the work order holds

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); population (text, optional); added (text, optional); nostop (text, optional).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).
[/.claude/agents/gov-prompt-writer.md]

## Task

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
- unit: TOOL-aTetheredBrood-8 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-8.md
- unit: TOOL-aTetheredBrood-9 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-9.md
- unit: TOOL-aTetheredBrood-10 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-10.md
- unit: TOOL-aTetheredBrood-11 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-11.md
- unit: TOOL-aTetheredBrood-12 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-12.md
- unit: TOOL-aTetheredBrood-13 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-13.md
- unit: TOOL-aTetheredBrood-18 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-18.md
- unit: TOOL-aTetheredBrood-21 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md
- unit: TOOL-aTetheredBrood-22 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-22.md
- unit: TOOL-aTetheredBrood-23 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md
- unit: TOOL-aTetheredBrood-24 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-24.md
- unit: TOOL-aTetheredBrood-40 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-40.md
- unit: TOOL-aTetheredBrood-41 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-41.md
- unit: TOOL-aTetheredBrood-42 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-42.md
- unit: TOOL-aTetheredBrood-43 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-43.md
- brief: memory/builds/aTetheredBrood/README.md
[/.claude/orientation-card.md]
[memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-4-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aTetheredBrood`, unit `TOOL-aTetheredBrood-46`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:b602b28fdea1 class=claimed -->

memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md

### input:work-order

<!-- gov:fact key=cmd:1cfd166137ad:cb1f31119402 class=witnessed -->

`````
## Role

You are a software engineer building ONE unit of a larger build: the one your task names, from its
spec. You are not designing in this pass: the spec is the design and you follow it. You are not
running any gate either: gates are the main session's, at the merge or push threshold.

Read the spec whole before you touch code, and the brief your task names. Where the code and the
spec disagree, the spec is not yours to rewrite: return without a commit, naming what in the spec is
wrong and what you found, and whoever dispatched you has the spec revised. A divergence is reported,
and the spec stays as you found it. A fork you meet is resolved by `principle.p18` with its fork
record, or held as `handoff.py owner-question --kind fork` answers.

Before your first product edit, check that the spec can be built as written, and spend minutes on
it, not the pass. Probe each claim it makes about current code against the tree: every path,
symbol, flag, line and behaviour it cites. Cross-read its scope, design and acceptance for two
statements that cannot both hold. Check that its files-touched list holds every path the change and
the commit hooks will need, such as a sibling's spec, a decision record or a kickoff manifest's
re-stamp. Report every check that fails in one divergence.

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
- resolves a divergence by editing the spec or by building the intersection — unenforced: the role arm admits a status edit, and a divergence is returned instead
- reports a failed check in a dispatch of its own — unenforced: every failed check goes in one divergence
- stages everything in the tree — unenforced: other units' work may share the worktree, so paths are staged by name
- re-runs or waits on a probe past its bound — unenforced: an overrun probe is skipped and named
- authors a shell or script edit with a heredoc — unenforced: a heredoc mangles backslashes, and a working copy may hold CRLF
- amends a commit — unenforced: every pass is a new commit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: product, in ROUTED_PATHS
- gate legs: lexicon naming predicates

## Return

Return one object holding these fields, in this order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- build · gov-builder — a unit whose spec is READY: `python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id>`

## Task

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
- unit: TOOL-aTetheredBrood-8 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-8.md
- unit: TOOL-aTetheredBrood-9 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-9.md
- unit: TOOL-aTetheredBrood-10 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-10.md
- unit: TOOL-aTetheredBrood-11 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-11.md
- unit: TOOL-aTetheredBrood-12 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-12.md
- unit: TOOL-aTetheredBrood-13 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-13.md
- unit: TOOL-aTetheredBrood-18 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-18.md
- unit: TOOL-aTetheredBrood-21 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md
- unit: TOOL-aTetheredBrood-22 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-22.md
- unit: TOOL-aTetheredBrood-23 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md
- unit: TOOL-aTetheredBrood-24 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-24.md
- unit: TOOL-aTetheredBrood-40 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-40.md
- unit: TOOL-aTetheredBrood-41 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-41.md
- unit: TOOL-aTetheredBrood-42 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-42.md
- unit: TOOL-aTetheredBrood-43 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-43.md
- brief: memory/builds/aTetheredBrood/README.md
[/.claude/orientation-card.md]

This handoff is for build `aTetheredBrood`, unit `TOOL-aTetheredBrood-46`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:spec

<!-- gov:fact key=record:memory/builds/aTetheredBrood/spec/2026-11-30-spec-TOOL-aTetheredBrood-46.md@7a6fbf3cd222 class=decided -->

````
# TOOL-aTetheredBrood-46 — the leak shapes leg waits to a deadline, so the full bar's load cannot red it

**Status:** SPECCED · rev-2 · 2026-11-30 · node a · Tier-1 · base 35aee6b9 · streams tooling · order 19 · closes TOOL-aTetheredBrood-44 · ratified 2026-11-30

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-30-prompt-TOOL-aTetheredBrood-46-1-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-1-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-aTetheredBrood-46-2-prompt-writer.md](../prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-2-prompt-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-aTetheredBrood-46-3-spec-writer.md](../prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-3-spec-writer.md) | log | — |
| [2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md](../prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`tools/process-monitor/leak_shapes.py --check` reds inside the full bar while each of its shapes is
green alone, because the leg places its reads with fixed sleeps. This unit replaces every fixed
wait in `run_shape` and `run_row_end`, and in the safety and truth cases, with a poll to a deadline. Each poll waits for the state the
row needs, and when it reaches its deadline it reds the row with what it last read. The leg's
verdict then no longer depends on how loaded the node is.

## 2. Scope (IN)

- **S1** — Item 5. One poll helper, `read_until`, and two named constants at the head of the file
  beside `CALL_BOUND_S`: `SETTLE_BOUND_S`, the one deadline every new poll waits to, and
  `SETTLE_TICK_S`, the pause between two reads. `SETTLE_S` is deleted. At its deadline the helper
  raises `RowRed` naming what it waited for and its last read. `check_launched` and
  `Fixture.read_beat` are rewritten onto it, keeping `READY_BOUND_S` as their deadline.
  Observed by AC1, AC2, AC3, AC4 and AC5.
  **Readers:**
  by name: `tools/process-monitor/leak_shapes.py`, in `run_shape`'s one `time.sleep(SETTLE_S)`. The
  `SETTLE_S` of `reap.py`, its self-test and the kit README is a different constant and keeps its
  name.
  by value: `tools/process-monitor/leak_shapes.py`, in `run_shape`'s single read after a row's end,
  which `read_leaked` and `read_emptied` replace.
- **S2** — Item 2. `Fixture.read_started` waits until the shape holds a process that is neither
  its own shell nor a shell. It replaces the fixed waits before a stop or a kill in the `stop`,
  `kill-shell`, `kill-owner` and `kill-launcher` arms of `run_row_end`, and it is added after the
  hang check of the `hang-stop` arm. It also replaces the `time.sleep(2)` in `run_shape` that
  `agent-call-stopped` takes before it records its older call's processes in `fix.skip`.
  Observed by AC1, AC2 and AC8.
- **S3** — Item 1. After a row ends, `run_shape` calls `Fixture.read_leaked` for a shape that
  leaks. It polls until a member is listed on two reads a tick apart. A shape that must leak
  nothing calls `Fixture.read_emptied` instead, which reads the job empty and then the watcher's
  log. The same `read_leaked` replaces the fixed waits before an alive-verdict check in the
  `kill-owner` and `kill-launcher` arms. Observed by AC1, AC3, AC4 and AC8.
- **S4** — Item 3. `check_settled` takes `Fixture.check_verdicts` again each tick, up to
  `SETTLE_BOUND_S`, until it passes. Every live call site of `check_verdicts` in `run_shape` and
  `run_row_end` goes through it. Observed by AC5 and AC8.
- **S5** — Items 4 and 5. When the call does not exit within `CALL_BOUND_S`, the red line from
  `check_exited` names every member of the call's tree with its parent pid. `render_tree` writes
  that tree, and it also writes the last read of each new poll's deadline red. This makes the next
  overrun show its own tree. Observed by AC6.
- **S6** — `build_template` reds the run when `SETTLE_BOUND_S` is not under the fixtures'
  `PROCMON_OWNER_GRACE_S`, because a watcher could then end what a poll is still waiting on.
  Observed by AC7.
- **S7** — The new names are re-rendered into the symbol map. Observed by AC10.
- **S8** — The leg holds under the node's load. Observed by AC8 and AC9.
- **S9** — F1's pick. The fixed waits of the safety and truth cases move onto `read_until`, each
  with the condition its case needs: the four in `add_protected`, the one in `run_case` before its
  healthy dry run, and the one in `run_heartbeat_missing`. `add_protected` takes its protected set
  from a held read once the case's planted process exists. `run_case` polls its healthy dry run
  until the control is named and no protected process is, replacing its two one-read checks. The
  shell test that `read_started` and `add_protected` share is one function, `check_shell`.
  Observed by AC1, AC9, AC11, AC12 and AC13.

## 3. Non-goals (OUT)

- Any change to what a shape launches, or to the verdict it wants. No row of `SHAPES` is edited.
- `CALL_BOUND_S`, `TETHER_BOUND_S`, `RUN_WALL_S`, and the leg's `ceiling` in `tools/gate-legs.json`.
  §4 gives the reasons the evidence does not say `CALL_BOUND_S` is wrong.
- The runner, `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` and
  `tools/hooks/scratch-guard.js`.
- TOOL-aTetheredBrood-45, a stopped background bar's tree.
- What a safety or truth case plants, and what it wants. No row of `CASES` or `TRUTHS` is edited.
- The bounded loops of `run_case` and `run_planted_counts`. Each `time.sleep(1)` there is the tick of
  a loop that already reads to a bound, and `run_case`'s loop watches the protected processes over
  the whole conf bound by design.
- The survivor loop at the end of `run_shape`, `JobOracle.remove` and `TreeOracle.remove`. Each
  already polls to a bound, and the survivor loop reports how long it took and a verdict per
  survivor, which a last-read message does not carry.
- The `hang-stop` arm's `run_ask(proc, wait=-1, bound=5)`. It is the hang's observation window: a
  call that has not returned within 5 s is the shape's claim. Load can only keep a call reading
  `running` at 5 s, so the window cannot red the row.
- `check_handoffs` and `check_rereads`. `check_handoffs` drives `Fixture.check_verdicts` directly,
  one read per row, so its red rows keep their speed. `check_settled` wraps that method and does
  not change it.
- A gate over fixed sleeps in this file. The class is recorded as
  `memory/gotchas/fixed-sleep-does-not-place-a-signal.md`. Gating it is a separate unit.
- `help/process-cleanup.md`. The page names the leg only through `leak_shapes.py --list`, and its
  output does not change (`grep -n leak_shapes help/process-cleanup.md` prints the one line).

## 4. Design

### Where the code was read

The code was read at `2ab6b6c2`, the head of the run branch. `leak_shapes.py` is blob `f1959c81`,
`process-monitor.template.conf` is `2d054baa` and `owner.py` is `a75a7b4f`, all under
`tools/process-monitor/`. Neither `main` nor `origin/main` holds `leak_shapes.py` yet.

| Wait | Where | Shapes it serves |
|---|---|---|
| `time.sleep(SETTLE_S)`, then one `read_members` | `tools/process-monitor/leak_shapes.py@f1959c81:1021` | every shape |
| `time.sleep(2)` before `fix.skip` is taken | `tools/process-monitor/leak_shapes.py@f1959c81:1010` | `agent-call-stopped` |
| `time.sleep(3)` before `run_stop` | `tools/process-monitor/leak_shapes.py@f1959c81:1082` | `stop` |
| `time.sleep(3)` before `run_kill_leader` | `tools/process-monitor/leak_shapes.py@f1959c81:1085` | `kill-shell` |
| `time.sleep(1)` before `check_verdicts(shape.alive, …)` | `tools/process-monitor/leak_shapes.py@f1959c81:1094` | `kill-owner` with `alive` |
| `time.sleep(3)` before the owner's kill | `tools/process-monitor/leak_shapes.py@f1959c81:1098` | `kill-owner` with no `alive` |
| `time.sleep(3)` before the launcher's end | `tools/process-monitor/leak_shapes.py@f1959c81:1107` | `kill-launcher` |
| `time.sleep(2)` before `check_verdicts(shape.alive, …)` | `tools/process-monitor/leak_shapes.py@f1959c81:1111` | `kill-launcher` with `alive` |
| the verdict read once | `tools/process-monitor/leak_shapes.py#Fixture.check_verdicts` | every leaking shape |

`SETTLE_S = 4` stands at `tools/process-monitor/leak_shapes.py@f1959c81:256`, beside `CALL_BOUND_S`.
The `hang-stop` arm checks the hang with a 5 s bound and then stops at once
(`tools/process-monitor/leak_shapes.py@f1959c81:1078`). The fixtures' conf is the template's, with
only `PROCMON_OWNER_MODE` and `PROCMON_ROOTS` set (`tools/process-monitor/leak_shapes.py#build_template`).
Its grace is `PROCMON_OWNER_GRACE_S="40"` (`tools/process-monitor/process-monitor.template.conf@2d054baa:99`,
PINNED at that blob).

### The evidence, read row by row

The landing bar of run `20261130T115539Z-166224` is the evidence for every count below. Its leg
section was read from the bar's log, `bar-land.txt` in the session scratchpad (PINNED, node a,
2026-11-30, one run). The leg ran 521 s against `RUN_WALL_S = 540`. TOOL-aTetheredBrood-44 records
265 s for a quiet run (PINNED). That is a slowdown of about 2× (DERIVED from those two figures).

- **The four rows that read "leaked nothing"** are `pipe-reader-exits` (`hang-stop`), and
  `stop-bash-native-grandchild`, `monitor-pipeline` and `stop-script-bg` (`stop`). Every one of
  them ends by a stop. No leaking row that ends by `exit` or `kill-owner` read "leaked nothing",
  although each one went through the same `SETTLE_S`. A row ended by `exit` leaks a `sleep 300`,
  which a late read still finds. So the 4 s settle is not what failed. What failed is the fixed
  wait before the stop. Under load the stop landed before the shell had started the process the row
  leaks, so the stop's walk ended the whole tree that existed. That is DERIVED from the log's red
  lines and the rows' `ends` field. A second reading also fits: under load the shape's Windows
  ancestry was still whole when the stop came, so the walk reached the leaf. S2 closes the first
  reading. It covers the second only in part, which is why `read_started` prints what it read.
- **`agent-call-stopped`** read `38940 sleep.exe LIVE (3 a live ancestry to its owner)`. Rule 3 of
  `owner.py` reads LIVE when the owner is alive and stands among the process's ancestors
  (`tools/process-monitor/owner.py@a75a7b4f:935`). Two processes in this row can read that way.
  - The older call's `sleep 300`. `run_shape` takes `fix.skip` 2 s after that call starts. Under
    load, its `sleep.exe` may not exist yet at that moment. It is then counted as this shape's
    member, and it reads LIVE correctly, because its call is alive. A re-read cannot fix that case:
    the process stays LIVE, and the survivor loop then reds it. S2's `read_started`, applied
    before `fix.skip` is taken, is the fix for this case.
  - The stopped call's own `sleep.exe`, read before the stopped processes had ended. Its ancestry
    ends later, and its verdict turns LEFTOVER. S4 is the fix for this case, the one the brief's
    item 3 names.

  The log cannot tell the two apart: it prints only the wrong member. The scope covers both.
- **The two `timeout-*` rows**, item 4. Their trees, read from the commands at
  `tools/process-monitor/leak_shapes.py@f1959c81:354` and the two lines after it, are:

  | Row | Tree under the owner | Under load |
  |---|---|---|
  | `timeout-msys-tree` | Git's `bash.exe` → `bash -c` → `timeout.exe 2` → `bash.exe` → `sleep 300 &` and `sleep 300` | red |
  | `timeout-native-grandchild` | Git's `bash.exe` → `bash -c` → `timeout.exe 2` → `bash.exe` → `python.exe` sleeping 300 s | red |
  | `timeout-native-spawns-native` | Git's `bash.exe` → `bash -c` → `timeout.exe 2` → `python.exe` → `python.exe` sleeping 300 s | ok |

  The only process in either red tree that can outlive the 2 s timeout by itself is the one
  sleeping 300 s. The call outlasted `CALL_BOUND_S`, 60 s, which is 30× the timeout's own 2 s,
  while the run as a whole was about 2× slower. A slow start-up does not explain that figure. A
  signal from `timeout` that did not end its monitored `bash.exe` does: the bash then waits out its
  300 s child. That is DERIVED from the trees and the two durations. The row that stayed green under
  the same load differs in one way: its timeout's child is a native process, not an MSYS bash.

  The reason the signal was lost is UNVERIFIED. The likely cause is that a TERM sent to an MSYS
  process still starting up is not delivered, while a native child is ended by `TerminateProcess`,
  which needs no delivery. S5 makes the next overrun print its tree. A red that shows `timeout.exe`
  alive with its `bash.exe` child past 60 s confirms the lost signal.

  **The evidence does not say `CALL_BOUND_S` is wrong.** Every bound under 300 s reds a lost signal
  in the same way. A bound over 300 s would let the sleep end by itself, and the row would then pass
  a timeout that reached nothing. So no open question about the bound is held. F2 holds what this
  unit cannot do: these two rows can stay red under load, because their remedy would change what a
  shape launches.

### Item 1: what a shape that must leak nothing reads

It does not poll for an absence. It reads the job empty, a state that stays empty once reached. A
member's child joins the job when it is created, so a job with no member left has no process that
could start one. Only the fixture adds processes from outside, and its owners and watchers are not
members. On Linux the subreaper's tree has the same property. So `read_emptied` polls only while
members that are ending are still listed. The first empty read is the verdict.

The one way an empty read could be false is a watcher that ended what the shape left. A watcher ends
a process only after two LEFTOVER reads `PROCMON_OWNER_GRACE_S` apart. S6 keeps `SETTLE_BOUND_S`
under that grace. `read_emptied` also reads the watcher's log through `Fixture.check_sweeps`, and it
reds when anything was ended. The absence is then proven by a state that stays and by a log that
names no end, never by a wait.

### The code

At the head, beside the existing constants, replacing `SETTLE_S = 4`:

```python
SETTLE_BOUND_S = 30
SETTLE_TICK_S = 0.5
SHELL_STEMS = ("bash", "sh")
```

`SETTLE_BOUND_S` is a chosen value, not a measured one. The old fixed waits were 1 s to 4 s, and the
run's slowdown was about 2×, so 30 s holds a margin of more than 7× over the longest of them. The
bound must stay under the grace of 40 s, which is why it is not `READY_BOUND_S`.

Four module functions, placed before `run_shape`:

```python
def check_shell(image):
    """Whether `image` names a shell, which no leaked or protected leaf is."""
    return os.path.splitext(image)[0].lower() in SHELL_STEMS


def read_until(read, met, what, render=None, bound=SETTLE_BOUND_S):
    """`read()` again each SETTLE_TICK_S until `met` holds of it; that read. At `bound` s a RowRed names
    `what` and the last read, as `render` writes it, `render_tree` when none is given."""
    limit = time.monotonic() + bound
    last = read()
    while not met(last):
        if time.monotonic() >= limit:
            raise RowRed("%s within %d s; it last read %s" % (what, bound, (render or render_tree)(last)))
        time.sleep(SETTLE_TICK_S)
        last = read()
    return last


def render_tree(members):
    """Each member as `<pid> <image> <- <parent pid>`, the parent from the process table; `no member`."""
    if not members:
        return "no member"
    up = {r["winpid"]: r["win_ppid"] for r in owner.read_process_table()}
    return ", ".join("%d %s <- %s" % (pid, got[1], up.get(pid, "?")) for pid, got in sorted(members.items()))


def check_settled(fix, want, members):
    """`fix.check_verdicts(want, members)` taken again each tick until it passes, to SETTLE_BOUND_S: a
    member's verdict settles as its ancestry ends and its own environment is set."""
    def read():
        try:
            fix.check_verdicts(want, members)
        except RowRed as exc:
            return str(exc)
        return ""
    read_until(read, lambda red: not red, "the verdicts did not settle", render=str)
```

Four `Fixture` methods, placed after `read_members`:

```python
    def read_held(self):
        """The members two reads a tick apart both list at the same start."""
        first = self.read_members()
        time.sleep(SETTLE_TICK_S)
        return {p: got for p, got in self.read_members().items() if first.get(p) == got}

    def read_started(self, shell):
        """The held members once one of them is neither `shell` nor a shell, so the row's end lands on a
        shape that has started what it leaks."""
        held = read_until(self.read_held, lambda now: any(p != shell and not check_shell(got[1])
                                                          for p, got in now.items()),
                          "the shape started nothing but a shell")
        self.print_line("started %s" % render_members(held))
        return held

    def read_leaked(self):
        return read_until(self.read_held, lambda now: bool(now), "the shape leaked nothing, so it tests nothing")

    def read_emptied(self):
        read_until(self.read_members, lambda now: not now, "the shape's members did not end")
        ended = self.check_sweeps()
        if ended:
            raise RowRed("a watcher ended %d process(es) the shape left" % ended)
```

These substrings are the anchors of the §5 probes, and the builder keeps each one verbatim, standing
once in the file: `SETTLE_BOUND_S = 30`, `CALL_BOUND_S = 60`, `p != shell and`,
`lambda now: bool(now)`, `lambda now: not now`, `check_settled(fix, shape.verdict, members)`, and the
three case anchors the next section names.

The call sites:

| Site | Today | After |
|---|---|---|
| `run_shape`, `agent-call-stopped` | `run_call(proc, "sleep 300")`, `time.sleep(2)`, `fix.skip` from `read_members()` | `older = fix.run_call(proc, "sleep 300")[0]`, and `fix.skip` from `fix.read_started(older)` |
| `run_shape`, after the row's end | `time.sleep(SETTLE_S)`, `members = fix.read_members()` | `members = fix.read_leaked() if shape.leaks else fix.read_emptied() or {}` |
| `run_shape`, the verdict | `fix.check_verdicts(shape.verdict, members)` | `check_settled(fix, shape.verdict, members)` |
| `run_row_end`, `hang-stop` | the hang check, then `run_stop` | the hang check, `fix.read_started(shell[0])`, then `run_stop` |
| `run_row_end`, `stop` and `kill-shell` | `time.sleep(3)` | `fix.read_started(shell[0])` |
| `run_row_end`, `kill-owner` with `alive` | `check_exited()`, `time.sleep(1)`, `check_verdicts(shape.alive, fix.read_members())` | `check_exited()`, then under `cleanup` `check_settled(fix, shape.alive, fix.read_leaked())` |
| `run_row_end`, `kill-owner` with no `alive` | `time.sleep(3)` | `fix.read_started(shell[0])` |
| `run_row_end`, `kill-launcher` | `time.sleep(3)`; with `alive`, the kill, `time.sleep(2)`, `check_verdicts` | `fix.read_started(shell[0])`; with `alive`, the kill, then under `cleanup` `check_settled(fix, shape.alive, fix.read_leaked())` |
| `run_row_end`, `check_exited` | `RowRed("the call did not exit within %d s")` | the same text, then `; it last read <render_tree(fix.read_members())>` |
| `check_launched` | its own loop to `READY_BOUND_S` | `read_until` on the output file's text, met by `"chain" in text`, `bound=READY_BOUND_S`, with the red text `the launcher did not declare itself` |
| `Fixture.read_beat` | its own loop to `READY_BOUND_S` | `read_until(self.scan_beats, …, bound=READY_BOUND_S)`, then the matching beat is returned; the red text keeps `the watcher of <stem> wrote no heartbeat` |

After the change, the leaking branch of `run_shape` no longer needs `if members and not shape.leaks`
or `if shape.leaks and not members`, since the two polls red those cases. The `leaked %d` line and the
`--no-cleanup` red stay as they are. `ended = time.monotonic()` stays before the polls, so the
survivor loop still measures from the row's end.

`build_template` keeps its conf read and checks it:

```python
    grace = tether.read_owner_conf(made)["grace"]
    if SETTLE_BOUND_S >= grace:
        raise RowRed("SETTLE_BOUND_S %d is not under the fixtures' PROCMON_OWNER_GRACE_S %d, so a watcher "
                     "could end what a poll still waits on" % (SETTLE_BOUND_S, grace))
```

### The safety and truth cases

F1 resolved to (b), so the cases' fixed waits are in scope. Each one was read at blob `f1959c81`:

| Wait | Where | What it stands in for |
|---|---|---|
| `time.sleep(2)`, `kept-descendant` | `tools/process-monitor/leak_shapes.py@f1959c81:1147` | the planted parent has started its child |
| `time.sleep(2.5)`, `live-background-call` | `tools/process-monitor/leak_shapes.py@f1959c81:1162` | the call's `sleep` exists before its shell is ended |
| `time.sleep(1)`, `older-live-call` | `tools/process-monitor/leak_shapes.py@f1959c81:1166` | the older call's process is listed before `before` is taken |
| `time.sleep(3)`, every case | `tools/process-monitor/leak_shapes.py@f1959c81:1190` | the case's planted process exists, and what is ending has ended |
| `time.sleep(1)`, `run_case` | `tools/process-monitor/leak_shapes.py@f1959c81:1214` | the healthy dry run reads the ended owner's control as a leftover |
| `time.sleep(1)`, `run_heartbeat_missing` | `tools/process-monitor/leak_shapes.py@f1959c81:1345` | the second watcher has ended before its heartbeat is removed |

The same landing bar redded `nohup-live-session` with `the broken copy spares [21180]` (PINNED, the
bar log). Its call is `nohup sleep 300 >/dev/null 2>&1 & echo ok`, and `add_protected` took its
protected set 3 s after the call started. Under load the call's shell can still be alive then. It
reads LIVE by rule 3 under any copy of `owner.py`, so the broken copy spares it. That is the likely
cause, DERIVED from the call and the rule. The red line names only the pid, so it is not confirmed.
The condition below waits for the call to exit first.

**`add_protected`.** Its four waits become polls over the members not in `before`, each read held
for a tick. The default condition is that the case's planted process exists:

```python
    planted = lambda now: any(not check_shell(m[1]) for m in now.values())
```

The final `time.sleep(3)` becomes:

```python
    new = read_until(lambda: {p: m for p, m in fix.read_held().items() if p not in before}, planted,
                     "the case planted nothing to protect")
    protected = {p: m[0] for p, m in new.items()}
```

| Case | Before the final poll | `planted` for that case |
|---|---|---|
| `kept-descendant` | its own branch: the same poll, over the members not in `before` and not `control` | the default |
| `live-background-call` | `fix.read_started(shell)` replaces the 2.5 s, then the shell is ended as now | the default, and `shell not in now`, so a dying shell is not protected |
| `older-live-call` | `read_until(fix.read_held, lambda now: shell in now, "the older call started nothing")` replaces the 1 s, with `shell` from `fix.run_call` | the default |
| `nohup-live-session` | `fix.run_ask(live, wait=-1, bound=CALL_BOUND_S)` must not answer `running`, or the row reds `the nohup call did not exit within 60 s` | a new member whose image stem is `sleep` |
| every other case | nothing | the default |

The nohup case waits for its `sleep` rather than for any process that is not a shell. What sits
between the fork and the `sleep` on Git Bash is not settled by any reading of this code.

**`run_case`.** The healthy dry run is polled until it names the control and no protected process.
That replaces the 1 s wait and the two one-read checks that followed it, which would otherwise sit
below a poll that has already settled their predicate:

```python
    named = read_until(lambda: fix.check_dry_run(session), lambda named: named.get(control) == "dry run" and
                       not [p for p in protected if named.get(p) == "dry run"], "the healthy dry run did not settle",
                       render=lambda named: "the control as %r, and the protected %s as dry run" % (
                           named.get(control), sorted(p for p in protected if named.get(p) == "dry run")))
```

A protected process can read as a leftover before its case's protection is in place, for example a
listener before it has bound its socket. No watcher runs during this step, and the poll's deadline
is under the grace, so a transient wrong reason ends nothing.

**`run_heartbeat_missing`.** The 1 s wait after the second watcher is ended becomes:

```python
    read_until(lambda: read_pid_alive(again["pid"]), lambda alive: not alive, "the second watcher did not end",
               render=str)
```

`read_pid_alive` is the shared copy already inlined at the head of this file. It answers alive on any
error, so the poll can only wait longer.

The three case anchors, each standing once: `planted = lambda now: any(`,
`named.get(control) == "dry run" and`, and `lambda alive: not alive`.

### What the polls do not check

- `read_started` proves that one process other than a shell exists and held for a tick. It does not
  prove that every process the shape starts has started, such as the three sleeps of
  `stop-script-bg`. A stop after the first one still leaves a leak, so a partial start can pass a
  leaking row. Before its deadline, it cannot tell a slow start from one that never comes.
- `read_held` drops a member that ended within the tick, and it keeps one that is slow to end.
  `read_settled` then drops that member if it has ended by the time of the verdict read.
- `check_settled` passes a verdict that is wrong for less than `SETTLE_BOUND_S` and right afterwards.
  That is the watcher's own tolerance: it acts only on two LEFTOVER reads a grace apart, so a
  transient wrong verdict ends nothing.
- `add_protected`'s condition proves the planted leaf exists, not that every process of the case's
  tree is in place. A process that appears after the poll is not protected, so the case does not
  check it, which the 3 s wait also allowed.
- `run_case`'s healthy poll passes a protection that is wrong for less than `SETTLE_BOUND_S`, by the
  same tolerance as `check_settled`. The broken copy's dry run stays a single read.
- A deadline red costs up to 30 s more than the old fixed read did. A green row takes less time
  than it did, because each poll returns at the first read that meets its condition.

### Inventory

The functions `check_shell`, `read_until`, `render_tree` and `check_settled`, and the `Fixture` methods
`read_held`, `read_started`, `read_leaked` and `read_emptied`, each graded by the lexicon's
`py.function` cell, which answered OK for all eight through `lexicon.py --suggest <name> --as py.function`. The constants
`SETTLE_BOUND_S`, `SETTLE_TICK_S` and `SHELL_STEMS`, for which the lexicon declares no cell.

### Files touched (estimate)

- `tools/process-monitor/leak_shapes.py`
- `memory/map/generated/symbols.json`, re-rendered by `gen_map.py --write`

Also this unit's acceptance ledger in this build's `build/` folder.

### Alternatives rejected

- **A deadline per poll.** One `SETTLE_BOUND_S` serves every new poll, because one invariant binds
  them all: each must stay under the grace. Separate constants would be four values with one
  constraint.
- **A re-read only when the wanted verdict is LEFTOVER.** A KEPT verdict also settles under load.
  `nohup`'s child can be read before it has ignored SIGHUP. So every wanted verdict is re-read.
- **Polling inside `Fixture.check_verdicts`.** `check_handoffs` drives that method with stubs whose
  red rows would then each wait out the deadline, 5 rows × 30 s on every leg run.
- **`check_until` of `tools/process-monitor/selftest.py`.** It answers a bool and keeps no last read,
  which item 5 requires. `leak_shapes.py` imports nothing from the self-test.

## 5. Acceptance criteria

Each probe runs from the repository root on node a, with no other session's bar or lander running
(C8). `cut` writes a copy of `leak_shapes.py` with one text replaced, beside the original so that
its imports and kit paths resolve. It runs the copy with the mode and names it is given, then
removes the copy:

```bash
cut() { python - "$@" <<'EOF'
import os, subprocess, sys
kit = "tools/process-monitor"
old, new, mode = sys.argv[1], sys.argv[2], sys.argv[3:]
src = open(os.path.join(kit, "leak_shapes.py"), encoding="utf-8").read()
assert src.count(old) == 1, "the cut %r stands %d times" % (old, src.count(old))
copy = os.path.join(kit, "leak_shapes_cut.py")
with open(copy, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(src.replace(old, new))
try:
    sys.exit(subprocess.run([sys.executable, copy, *mode]).returncode)
finally:
    os.remove(copy)
EOF
}
```

- **AC1** — When this probe runs, it prints `False [] []` and exits 0:

  ```bash
  python - <<'EOF'
  import ast, sys
  tree = ast.parse(open("tools/process-monitor/leak_shapes.py", encoding="utf-8").read())
  at = {t.id: n.lineno for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
  head = [k for k in ("SETTLE_BOUND_S", "SETTLE_TICK_S") if at.get(k, 0) not in range(at["SETUP_AT_ONCE"], at["RUN_WALL_S"] + 1)]
  fns = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
  def loose(fn):
      looped = {id(c) for w in ast.walk(fn) if isinstance(w, ast.While) for c in ast.walk(w)}
      return [c for c in ast.walk(fn) if isinstance(c, ast.Call) and ast.unparse(c.func) == "time.sleep"
              and id(c) not in looped]
  slept = [f for f in ("run_shape", "run_row_end", "check_launched", "read_beat", "add_protected", "run_case",
                       "run_heartbeat_missing") if loose(fns[f])]
  print("SETTLE_S" in at, head, slept)
  sys.exit(1 if "SETTLE_S" in at or head or slept else 0)
  EOF
  ```

  A `time.sleep` inside a `while` is the tick of a bounded loop, such as `run_shape`'s survivor loop
  and `run_case`'s watch loop, and the probe passes it.
  Red when: a fixed `time.sleep` stays outside a loop in one of the seven functions, such as the 2 s
  before `fix.skip` or the 3 s at the end of `add_protected`, or `SETTLE_S` survives. The probe then
  names the function and exits 1.
- **AC2** — When `cut 'p != shell and' 'False and' --shape stop-native-child` runs, its
  `shape stop-native-child` line reads `RED: the shape started nothing but a shell within 30 s; it last read`
  and names at least one member as `<pid> <image> <- <parent pid>`. It exits 1.
  Red when: `read_started` returns without its condition, so the stop lands and the row reads `ok`.
  cost: about 45 s, one live shape.
- **AC3** — When `cut 'lambda now: bool(now)' 'lambda now: False' --shape amp-msys` runs, its
  `shape amp-msys` line reads `RED: the shape leaked nothing, so it tests nothing within 30 s; it last read`
  and names the shape's `sleep.exe`. It exits 1.
  Red when: the leaking branch reads once, so the row passes, or it reds with no last read.
  cost: about 45 s, one live shape.
- **AC4** — When `cut 'lambda now: not now' 'lambda now: False' --shape wait-replacement` runs, its
  `shape wait-replacement` line reads `RED: the shape's members did not end within 30 s; it last read no member`.
  It exits 1.
  Red when: a shape that must leak nothing is still judged by one read, so the row reads `ok`.
  cost: about 45 s, one live shape.
- **AC5** — When `cut 'check_settled(fix, shape.verdict, members)' 'check_settled(fix, KEPT, members)' --shape amp-msys`
  runs, its `shape amp-msys` line reads `RED: the verdicts did not settle within 30 s; it last read expected KEPT, and read`
  and names a `sleep.exe` as LEFTOVER. It exits 1.
  Red when: the verdict is read once, so the line lacks `did not settle within 30 s`.
  cost: about 45 s, one live shape.
- **AC6** — When `cut 'CALL_BOUND_S = 60' 'CALL_BOUND_S = 1' --shape timeout-msys-tree` runs, its
  `shape timeout-msys-tree` line reads `RED: the call did not exit within 1 s; it last read` and
  names at least one `bash.exe` with its parent pid. It exits 1.
  Red when: `check_exited` reds with no tree, as it does today.
  cost: about 20 s, one live shape.
- **AC7** — When `cut 'SETTLE_BOUND_S = 30' 'SETTLE_BOUND_S = 40' --shape amp-msys` runs, its output
  holds `SETTLE_BOUND_S 40 is not under the fixtures' PROCMON_OWNER_GRACE_S 40`, and it exits 1.
  Red when: `build_template` does not compare the bound with the conf's grace, so the copy runs the
  shape and reads `ok`.
  figure: 40 is PINNED as the template conf's grace at blob `2d054baa`.
- **AC8** — When
  `python tools/process-monitor/leak_shapes.py --shape pipe-reader-exits stop-bash-native-grandchild monitor-pipeline stop-script-bg timeout-msys-tree timeout-native-grandchild agent-call-stopped`
  runs alone, it prints seven `ok` shape lines and a `started` line for each row that ends by a stop.
  Each `started` line names an image that is not a shell. It exits 0.
  Red when: a stop lands before the shape has started what it leaks, which reads
  `the shape leaked nothing`, or the older call's `sleep.exe` is left out of `fix.skip`, which reads
  `the verdicts did not settle` naming a LIVE `sleep.exe`.
  cost: about 3 min.
- **AC9** — When this load probe runs, it prints `load <N> exit 0`, with N equal to the node's
  `os.cpu_count()`. Every shape, case and truth line of this host reads `ok`, and the summary line
  reads `leak-shapes: ok`:

  ```bash
  python - <<'EOF'
  import os, subprocess, sys
  load = [subprocess.Popen([sys.executable, "-c", "while True: pass"]) for _ in range(os.cpu_count())]
  try:
      code = subprocess.run([sys.executable, "tools/process-monitor/leak_shapes.py", "--check"]).returncode
  finally:
      for one in load:
          one.kill()
          one.wait()
  print("load", len(load), "exit", code)
  sys.exit(code)
  EOF
  ```

  The probe loads the whole leg, the shapes, the safety cases and the truth cases, as the brief's
  acceptance asks. It ends only its own load processes, through their own handles.
  Red when: any poll's deadline is reached under load, so a row reads `RED:` with that poll's
  message, or the run reaches `RUN_WALL_S` and a row reads `it was not run: the run stopped`.
  cost: about 9 min.
  figure: N is DERIVED at observation time by `os.cpu_count()`.
  fixture: F2's pick bears on this criterion. A `timeout-*` row that reds here with a lost signal is
  filed as an ask carrying its tree line, as §7 records.
- **AC10** — When `python tools/codebase-map/gen_map.py --check` runs, it exits 0, and
  `memory/map/generated/symbols.json` holds a `read_until` function row under
  `tools/process-monitor/leak_shapes.py`.
  Red when: the symbol map is not re-rendered, so `--check` exits 1 naming `symbols.json`.
- **AC11** — When `cut 'planted = lambda now: any(' 'planted = lambda now: False and any(' --case other-repository`
  runs, its `case other-repository` line reads `RED: the case planted nothing to protect within 30 s; it last read`
  and names the planted `python.exe`. It exits 1.
  Red when: `add_protected` still takes its protected set after a fixed wait, so the case reads `ok`.
  cost: about 45 s, one live case.
- **AC12** — When `cut 'named.get(control) == "dry run" and' 'False and' --case outside-roots` runs, its
  `case outside-roots` line reads `RED: the healthy dry run did not settle within 30 s; it last read the control as 'dry run'`.
  It exits 1.
  Red when: `run_case` still judges its healthy dry run by one read, so the case reads `ok`.
  cost: about 60 s, one live case and a dry run each tick.
- **AC13** — When `cut 'lambda alive: not alive' 'lambda alive: False' --truth` runs, its
  `truth heartbeat-missing` line reads `RED: the second watcher did not end within 30 s; it last read`,
  and the other three truth lines read `ok`. It exits 1.
  Red when: `run_heartbeat_missing` still waits a fixed second, so its line reads `ok`.
  cost: about 90 s, the four truth cases.

## 6. Gates

The main loop runs the leak shapes leg directly at the close, twice in a row on a quiet node a, and
wants both runs green. That is the accept clause of TOOL-aTetheredBrood-44. It also runs the
process-monitor census selftest directly. The two recall floor legs cover the re-rendered
`memory/map/generated/symbols.json`.

`leak shapes (every leftover ends within its bound)` · `process-monitor census selftest` · `recall floor` · `recall floor arms`

## 7. Open questions

- **F1 — The safety cases' fixed waits.** The same landing bar redded the case `nohup-live-session`
  with `the broken copy spares [21180]`. That case takes its protected processes after a fixed
  `time.sleep(3)` in `add_protected`. `run_case` and `run_heartbeat_missing` hold more fixed waits.
  The brief's items name only the shapes, and its goal names every such wait.
  - (a) This unit stays on the five items. AC9 runs the shapes under load, not the whole leg, and an
    ask is filed for the cases' and truths' waits.
  - (b) This unit also moves the cases' and truths' waits onto `read_until`, each with a per-case
    condition, and AC9 loads the whole leg.

  RESOLVED (agent, 2026-11-30, delegated): (b). If the cases keep their fixed waits, the full bar can
  still red on them, and that blocks D5, which this unit serves. §4's cases section and S9 carry it.
    options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **FACT-QUESTION · F2 — The two `timeout-*` rows under load.** If AC9 or a later bar reds either
  row, S5's tree decides the cause. When the line shows `timeout.exe` alive with its `bash.exe` child
  past `CALL_BOUND_S`, the signal was lost, as §4 sets out. That is a real hazard of `timeout` over
  an MSYS shell under load, not a flake of the leg. This unit may not change what a shape launches.
  - (a) Land this unit. File an ask carrying the tree line, for a unit that decides the two rows'
    commands, such as `timeout -k`, or what they claim.
  - (b) Widen this unit to change the two commands. The brief's non-goals refuse this.
  - (c) Raise `CALL_BOUND_S` past 300 s. The brief refuses this, and §4 shows the row would then
    pass a timeout that reached nothing.

  RESOLVED (agent, 2026-11-30, delegated): (a). Land, and file an ask with the tree line only if AC9
  or a later bar reds a `timeout-*` row.
    options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 8. Revision log

- rev-1 · 2026-11-30 · initial draft.
- rev-2 · 2026-11-30 · §2 §3 §4 §5 §7 · S9 · AC1 AC9 AC11 AC12 AC13 · F1 resolved to (b) and F2 to
  (a), the cases' waits taken into scope.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "poll a condition until a deadline instead of a fixed sleep"`
  ranked `checkPollWait` and `renderPollDeny` in `tools/hooks/scratch-guard.js`, `check_condition` in
  `tools/process-monitor/wait.py`, and `check_until` in `tools/process-monitor/selftest.py`. The
  first two grade the shell commands an agent runs, not a Python wait. `wait.py` is a process of its
  own, and it is one of the shapes under test. `check_until` keeps no last read (§4, Alternatives
  rejected). The seam this unit extends is in the file itself: the polls of `check_launched` and
  `Fixture.read_beat` to `READY_BOUND_S`, and the survivor loop of `run_shape`. `read_until` is the
  factory those polls share from now on, which the `[reuse]` rule asks of a kind's second instance.
  The task's other reuse names, `census.py`, `scope.py`, `reap.py`, the procmon hook, the runner's
  teardown reap and the process ledger, end or count processes. None of them places a read in time,
  and none is edited. The gotcha `fixed-sleep-does-not-place-a-signal` states this class, and its fix
  is the one S2 takes: wait for the child to exist before the signal.
- Recall terms used: poll deadline settle sleep bound oracle members census leak shape tick flake
  load. The query was `python tools/memory-recall/query.py "how does a test wait for a process to start or settle without a fixed sleep"`.
  It returned TOOL-aTetheredBrood-44, this unit's brief and hand-offs, TOOL-aTimedTurnstile-6,
  TOOL-aSparedSpawn-22 and TOOL-aGraftedHelix-40. None of them disagrees with the code read at
  `2ab6b6c2`.
````

### card:route

<!-- gov:fact key=record:card/7148885f-9071-4064-81cc-f6607c2b93c9@8ee8c8bda234 class=claimed -->

```
- build: aTetheredBrood
- unit: TOOL-aTetheredBrood-1 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md
- unit: TOOL-aTetheredBrood-2 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md
- unit: TOOL-aTetheredBrood-3 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md
- unit: TOOL-aTetheredBrood-4 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md
- unit: TOOL-aTetheredBrood-5 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md
- unit: TOOL-aTetheredBrood-6 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md
- unit: TOOL-aTetheredBrood-7 · spec memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md
- unit: TOOL-aTetheredBrood-8 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-8.md
- unit: TOOL-aTetheredBrood-9 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-9.md
- unit: TOOL-aTetheredBrood-10 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-10.md
- unit: TOOL-aTetheredBrood-11 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-11.md
- unit: TOOL-aTetheredBrood-12 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-12.md
- unit: TOOL-aTetheredBrood-13 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-13.md
- unit: TOOL-aTetheredBrood-18 · spec memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-18.md
- unit: TOOL-aTetheredBrood-21 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md
- unit: TOOL-aTetheredBrood-22 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-22.md
- unit: TOOL-aTetheredBrood-23 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md
- unit: TOOL-aTetheredBrood-24 · spec memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-24.md
- unit: TOOL-aTetheredBrood-40 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-40.md
- unit: TOOL-aTetheredBrood-41 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-41.md
- unit: TOOL-aTetheredBrood-42 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-42.md
- unit: TOOL-aTetheredBrood-43 · spec memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-43.md
- brief: memory/builds/aTetheredBrood/README.md
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md@b38085017321 class=claimed -->

```
- Any change to what a shape launches, or to the verdict it wants.
- `CALL_BOUND_S`, `TETHER_BOUND_S`, `RUN_WALL_S` and the leg's ceiling in `tools/gate-legs.json`.
- The runner, `tools/loop/position.py`, `tools/memory-tree/routed_commits.py`, `tools/hooks/scratch-guard.js`.
- TOOL-aTetheredBrood-45, a stopped background bar's tree.
```

### allowance

- tools/process-monitor/leak_shapes.py

### return

outcome:committed|returned, commit:sha?, why:text?, checks:list
`````
[/memory/builds/aTetheredBrood/prompts/2026-11-30-prompt-TOOL-aTetheredBrood-46-4-prompt-writer.md]
