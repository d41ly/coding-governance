# TOOL-aLighterUnit-3 — a unit takes two commits: its pass, and one records commit

**Status:** CLOSED · rev-3 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 3 · closes TOOL-aCountedHours-6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aLighterUnit-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-agent-ledger.md) | log | TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-4 |
| [2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs.md](../build/2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs.md) | research | TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-4 |
| [2026-12-23-build-TOOL-aLighterUnit-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aLighterUnit-3-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aLighterUnit-3-deviation-10.md](../build/2026-12-23-build-TOOL-aLighterUnit-3-deviation-10.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-3-deviation-8.md](../build/2026-12-23-build-TOOL-aLighterUnit-3-deviation-8.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-3-deviation-9.md](../build/2026-12-23-build-TOOL-aLighterUnit-3-deviation-9.md) | deviation | — |
| [2026-12-23-build-TOOL-aLighterUnit-3-widen-2.md](../build/2026-12-23-build-TOOL-aLighterUnit-3-widen-2.md) | widen | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-1-brief.md) | research | TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-4 |
| [2026-12-23-prompt-TOOL-aLighterUnit-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-3-2-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-3-2-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-3-3-researcher.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-3-3-researcher.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-3-4-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-3-4-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-3-5-builder.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-3-5-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-3-6-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-3-6-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLighterUnit-3-7-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aLighterUnit-3-7-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md) | diff-review | TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-4 |
| [2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md) | diff-review | TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-4 |

<!-- /gen:spec-records -->

## 1. Goal

A unit made 2.9 commits in one build and 5.7 in another, and each paid the hooks and an index write (PINNED 2026-12-22, ask 6).
The texts order them one by one: the specs, the dispatch, the fold, the status, late records. This unit joins everything that
is not the pass itself into one records commit between two passes, and has the builder run the bug-class checklist before its
commit, so what it finds needs no second one.

## 2. Scope (IN)

- **S1** — The method's M6, the verbs guide, the build Skill and two help pages name the two commits and what each holds.
  Observed by AC1.
- **S2** — The unit harness's `fold` order puts the fold into the next records commit, not into a commit of its own. Observed
  by AC2.
- **S3** — The build harness takes `commitSpecs: false`, so the specs ride the records commit too. Observed by AC3.
- **S4** — The builder runs the bug-class checklist over the files it is about to commit. Observed by AC1 and AC4.
- **S5** — A joined records commit passes the hooks that grade every commit. Observed by AC5.

## 3. Non-goals (OUT)

- The commits a fix pass makes, and those a landing makes.
- The commits that open a build and close it: the first unit's records commit opens it, the closing one ends it.
- `tools/unattended/pass-tree.sh`. A pass built in a worktree of its own still gets the merge commit that tool writes. The
  tool makes it, no text orders it, and it stays.
- A gate that counts commits.

### Edges

- **consumes-from** `TOOL-aLighterUnit-1` — M8's text as that unit leaves it, and the fix pass as the exception.
- **consumes-from** `TOOL-aLighterUnit-2` — the harness is called several times in a build, so its spec commit would recur.
- **hands-off** `TOOL-aLighterUnit-4` — the records commit, which carries the CLOSED status once the builder prompt leaves it.

## 4. Design

### The two commits

| Commit | Holds | What needs it |
|---|---|---|
| records, `Pass: none`, between two passes | the last unit's fold and CLOSED status, its late records and agent ledger lines; the next unit's spec, INPROGRESS status, dispatch row, brief row and prompt files; the rendered indexes | `check-pass-order.sh` wants the spec in a commit before the code; `check-brief-recorded.sh` wants the brief row in the tree of the pass commit; a pass in its own worktree starts from a commit, `passBase`, and `pass-tree.sh --merge` wants a clean tree |
| pass, `Pass: <unit-id>` | code, docs, the unit's deviation, widen and acceptance records, the kickoff stamp | check 23 and the pass-order leg read a unit's build commit by that trailer |

The list ends there. Four cases stand beside it, and the guide names them:

- A pass in a worktree of its own also gets the merge commit `pass-tree.sh --merge` makes.
- Where a spec audit is declared, the harness commits the specs itself, because the audit reads them at `HEAD`.
- Two units started together share one records commit. Each is folded and closed in the next one.
- The last unit's fold and status ride the build's closing records commit, which must land before `--close`.

The subject is `records(<unit>): folded and closed; <next unit> dispatched`. Under `Pass: none` no gate reads the ids as a pass.
The changes are staged before the next `--plan` and `--dispatch`, which read tracked files, and committed before the pass
starts. The commit is made while no pass is being built in the run's own tree, and before the next `pass-tree.sh --merge`.
A direct spawn's framed prompt is cut after this commit and is not in it: the commit re-renders the spec's record table, and
the spawn guard refuses an older frame.

### The harnesses

**`fold`** in `tools/workflows/unattended-unit.js` keeps its listing, the fold verb first, and its three exits. These parts
change:

| Part | New words |
|---|---|
| opening | "Fold this pass's deviation records into its spec just before the next records commit, or before the build's close where no dispatch follows" |
| exit 0 | "Where it exits 0, the spec it changed rides that records commit." |
| the spec writer's route, its end | "and spawn it in the background, beside the next dispatch. When it returns, the spec and the fold record ride the next records commit." |
| `foldCommit`, once at the end | "The records commit renders the build index with `gen_build_index.py --write`, stages the build README with the rest, and ends in the trailer block `Pass: none` beside `Co-Authored-By:`." |

**`commitSpecs`** is a new optional argument of the build harness. With `false`, the spec commit stage does not run and logs
that the caller commits, as it does today for pinned `subjects`. `nextAction` then opens: "Stage the authored specs, run the
bug-class checklist over them, and commit them with the records commit that dispatches the first of their units; read their
paths with `dispatch.resolvePathsWith` once they are staged." Any value but a boolean is refused, and so is `false` beside
`specAudit`. The guide tells a run with no declared audit to pass `false`. Without the argument nothing changes. The spec
writers' prompt names who commits in three cases: this program's commit stage, or the caller when it pinned `subjects` or
passed `commitSpecs: false`.

**The checklist.** A new constant, `PASS_CHECKLIST`, is the resolver's own verb pinned at the commit the pass starts from:
`gotchas.py --for-paths --base HEAD`. It travels as `dispatch.args.checklist`. The constant `CHECKLIST` stays for the spec
commit's fallback. The builder's order `unit.harness.unattended-unit.orders.p5` becomes: "Before that commit, run
`{checklist}` followed by every FILE path it writes, and act on what it names. Return committed:false with a `why` rather than
a commit you cannot stand behind." The two prebuild texts end "Your commit order runs it again over what you wrote." in place
of "The checklist after your commit still runs as well."

A probe on 2026-12-23 ran that verb over `tools/loop/loop.toml` from this branch: it printed 8 classes and exited 0.

### The new words

M6, whose first paragraph, code block and note on the range become:

> **A unit takes two commits**, fix passes aside: its pass commit, the unit id in the subject
> (`passes-committed`), and one RECORDS commit between passes, `Pass: none`,
> holding the last unit's fold and CLOSED status and the next one's specs, dispatch and briefs. Before the
> pass commit, run the bug-class checklist over the files it writes and act on it:
>
> `python {{KIT_DIR}}/gotchas.py --for-paths --base HEAD <file>...`
>
> **It exits 0 whenever it prints a checklist**: the reading is beside its row in `{{KIT_DIR}}/README.md`.

The command keeps its fenced block. M8 names its own command, since M6 no longer holds it:

| Before | After |
|---|---|
| "the M6 checklist over `<BASE>..HEAD`, ALWAYS that full range" | "`gotchas.py --for-diff <BASE>..HEAD`, ALWAYS that full range" |
| "would not select it, and the probe costs seconds." | "would not select it." |

DERIVED on a scratch copy: M6 is 17 bytes shorter and M8 29. With units 1 and 2 the template goes from 31664 to 31534.

- **The verbs guide**, a bullet before "Run the bug-class checklist": "**A unit takes two commits**, fix passes aside", then
  the two rows, the four cases and the order to cut a direct spawn's framed prompt after the records commit, in prose.
- **The verbs guide**, the checklist bullet: "**Run the bug-class checklist before every pass commit**, over the files it
  writes: the memory-tree kit's `gotchas.py --for-paths --base HEAD <file>...`. Its stdout IS the checklist and it exits 0
  whenever it prints one, so finish it rather than reading its status; fix a class already violated before you commit." Its
  last sentence, on an adopter without that kit, stays.
- **The verbs guide**, on `fold`: "is acted on as it says, in the next records commit, or before `--close` where no dispatch
  follows: launching the spec writer is the act, and waiting on it is not, except before `--close`, where the commit carrying
  the fold lands first."
- **The build Skill**, hosted build. Step 1 adds: "One records commit carries this edit, the fold and CLOSED status of the
  unit before it, and the prompt files, under `Pass: none`. A direct spawn's framed prompt is cut after this commit, which
  re-renders the spec's record table: the spawn guard refuses an older frame". Step 5 reads: "on `committed: true`, set the
  returned unit's spec to CLOSED and its date to today, an edit touching nothing else, and act on a `fold` the return carries
  as it says. Both go in the next records commit, or in the build's closing one where no dispatch follows".
- **The unattended Skill**, its verb block: the `gotchas.py` line takes the new spelling.
- **The builder role**: "the bug-class checklist M6 names was run before it and acted on." It is shorter than today's line.
  The role has 2 bytes free (DERIVED: its file against its budget).
- **`help/deviation-close.md`**, "The fold order after a pass", and **`help/parallel-passes.md`**, "How a run starts two
  units", state the records commit and the four cases. The harness README and the memory-tree README's note on `--for-diff`
  follow: the range form reads a commit, the path form serves before one.
- **`help/deviation-close.md`**, "Answering an ask", tells the owner to undo a fold by hand in the spec and not to revert the
  commit that carries it, which also holds the next unit's dispatch. The text `write_deviation_asks` in
  `tools/unattended/unattended.sh` puts into the ask still names a fold commit, and is left as it is.

### Inventory

One argument, `commitSpecs`, and one constant, `PASS_CHECKLIST`. No function, flag or key.

### Rollout

Sources are edited and their copies rendered: the harness, the prompt units, the method, the guide, both Skills and the
builder role. The kickoff note takes a new `last-audit`. A run already going keeps the order it was handed. Rollback is a
revert of the pass commit.

### Files touched (estimate)

- `tools/workflows/unattended-build.template.js`
- `tools/workflows/unattended-build.js`
- `tools/workflows/unattended-unit.js`
- `tools/workflows/instructions.toml`
- `tools/workflows/unattended-build.test.sh`
- `tools/workflows/README.md`
- `tools/memory-tree/BUILD-METHOD.template.md`
- `tools/memory-tree/README.md`
- `memory/guides/BUILD-METHOD.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/unattended/SKILL.template.md`
- `.claude/skills/unattended/SKILL.md`
- `tools/unattended/adopt-unattended.test.sh`
- `tools/roles/SKILL.template.md`
- `.claude/skills/build/SKILL.md`
- `tools/roles/agents/gov-builder.agent.md`
- `.claude/agents/gov-builder.md`
- `help/deviation-close.md`
- `help/parallel-passes.md`
- `memory/guides/SESSION-KICKOFF.md`
- `.claude/roles.json`, the role index, which holds the hash of the builder role
- `memory/project/shell-role.txt`, the line row of the longer `tools/workflows/unattended-build.test.sh`, widened
- `memory/LIVE.md` and `memory/builds/aLighterUnit/README.md`, the build's own index rows, rendered over the new records

### Alternatives rejected

- **Everything in the pass commit.** The pass would then carry the spec it is built from, which the pass-order leg refuses,
  and a pass in its own worktree has no commit to start from.
- **Let the harness's spec commit carry the rest.** That agent runs before `--dispatch` and `--brief` write their rows.
- **Keep the checklist after the commit.** What it finds then costs a second pass commit.

## 5. Production-readiness checklist

- security — N/A: no new write path. The hooks grade the joined commit as they grade each one today.
- perf / scale — One or two hook runs and index writes fewer for each unit.
- error / empty / loading states — A fold the verb cannot make goes to the spec writer, and rides the records commit after.
- observability — The subject names what was closed and what was dispatched.
- risks — A session that dies between two passes leaves a fold uncommitted. The next run finds the records by the listing the
  `fold` order gives, and a second fold answers that nothing is owed.
- testing — Both harnesses under a stub agent, a replay in a scratch clone, and arms in two suites.
- migration — N/A: `commitSpecs` is optional.
- user docs — `help/deviation-close.md` and `help/parallel-passes.md`.

## 6. Acceptance criteria

The harness probes load the script in node with a stub agent that writes no file.

- **AC1** — When `grep -c "A unit takes two commits"` runs over `memory/guides/BUILD-METHOD.md` and
  `memory/guides/UNATTENDED-VERBS.md`, each answers 1. `grep -rn "for-diff HEAD~1"` over the method, the guide, both Skills
  and the builder role, source and render, prints nothing. By `wc -c` the method is no larger than unit 2 left it.
  Red when: a text still orders the checklist after the commit, or the list of two is missing from one of them.
- **AC2** — When `tools/workflows/unattended-unit.js` returns from a committed pass whose spec lies in the build folder, `fold`
  contains `next records commit` and `Pass: none`, still names `build_records.py fold` before `--input spec=`, and contains no
  `commit those two alone` and no `commit those three alone`.
  Red when: the fold is still a commit of its own, or the verb no longer comes first.
- **AC3** — When the build harness runs with `commitSpecs` false and a writer that authors one spec, no agent of the stage
  `commit` starts and `nextAction` names the records commit. Without the argument the commit agent starts as at base. With
  `false` beside `specAudit` the call throws before any agent.
  Red when: the spec commit is made anyway, or an audited build loses it.
- **AC4** — When the hand-out is read, `dispatch.args.checklist` ends in `--for-paths --base HEAD`, and the builder's prompt
  holds `Before that commit`.
  Red when: the builder is told to check a commit it has made.
- **AC5** — When a scratch clone of this branch under a short `%TEMP%` path, with the hooks on and a planted live run, makes one
  joined records commit, `git commit` exits 0 and `git log -1 --format=%B` shows `Pass: none`. The commit closes one planted
  unit after a fold, dispatches the next, and adds its brief and the rendered build README. The same commit with a
  `Pass:` trailer naming the closed unit is the control: `python tools/unattended/commit_trailers.py message <file>` prints
  that id for it, and no id for the joined one.
  Red when: a hook refuses the joined commit, or a reader takes it for a pass.

## 7. Gates

The legs over the touched files run after the pass, and the bar once, at the close. No pass runs a suite. The main loop reads
the legs `brief-recorded` and the pass-order history over this build's own records commits at the close.

`memory hygiene` · `lexicon naming predicates` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `docs`

New arm: tools/workflows/unattended-build.test.sh · covers AC2 AC3 AC4 · the `fold` words, `commitSpecs` in its three cases and the hand-out's checklist, staged by the harnesses of the base; the FF3, FF14 and QF5 rows that pin the old fold words, the two rows that pin the old checklist, the PV-AC12 row that reads it out of the Skill, and the `CHILD_PB` row that pins the last sentence of the pre-build text move with them, and the QF2 row stays as it was · FLOOR_ASSERTIONS up by the added assertions
New arm: tools/unattended/adopt-unattended.test.sh · covers AC1 · the three rows that pin the checklist line of the rendered Skill take the new spelling, staged by the Skill of the base · none

## 8. Open questions

- **F1 — how do the specs reach the records commit?** (a) An argument that leaves the commit to the caller. (b) The harness
  never commits specs. (c) The spec commit stays a third commit.
  RESOLVED (agent, 2026-12-23, delegated): (a). (b) breaks the audit, which reads specs at `HEAD`, and (c) misses the ask's
  end in a build that starts its units one by one.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — is the spec checked for bug classes when its commit stage is off?** (a) The caller runs the checklist over the staged
  specs. (b) No.
  RESOLVED (agent, 2026-12-23, delegated): (a). It costs one command and keeps what the stage did.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aLighterUnit-1-brief` and
  `2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs`.
- rev-2 · 2026-12-23 · §4 The new words, Files touched · §7 the New arm line · folds three deviation records, two additive and
  one editorial: `2026-12-23-build-TOOL-aLighterUnit-3-deviation-8`, `2026-12-23-build-TOOL-aLighterUnit-3-deviation-9` and
  `2026-12-23-build-TOOL-aLighterUnit-3-deviation-10`.
- rev-3 · 2026-12-23 · §4 The two commits, The harnesses, The new words · folds one additive deviation record of the fix pass,
  the prompt cut after the records commit, step 5 closing the unit and the third case of who commits: `2026-12-23-build-TOOL-aLighterUnit-4-deviation-16`.

## 10. Reuse audit

The seam is the records commit `pass-tree.sh` already asks for between a dispatch and its harness call, with `Pass: none`, the
fold verb of `tools/memory-tree/build_records.py`, and the path form of `gotchas.py` that the prebuild step uses. Landed
commits that joined such parts pass today: `5d16367ae0` folds two units and carries their prompts, `341f2725da` revises one
spec and sets another to INPROGRESS. No existing seam fits the skipped spec commit: pinned `subjects` skip it, and are refused
where no audit is declared. No scout ran for this build.

Recall terms used: fix pass, promote, minors batch, spec horizon, parents, in flight, MISSING, records commit, fold,
attribution, trailer, status header, hand-back
